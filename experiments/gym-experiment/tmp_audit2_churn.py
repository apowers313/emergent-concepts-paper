"""Round-2 mechanism audit probe: A-1 re-acquisition churn + A-5
procyclicality, measured from run artifacts (events.jsonl, truth.jsonl,
ontology.json). No learner code touched.

Per run:
  - spawns (novelty_won) joined to truth object_id: redundant vs new-object
  - concepts per distinct individual (live concepts at end, aliases excluded)
  - per-window (1000 ticks): spawns, new individuals, merges, mean p_new,
    implied theta_m = log(1/p_new), spawn tests with runner-up, merge yield
  - merge event Lambda/eta/theta_m distributions over time

Usage: python3 tmp_audit2_churn.py <run_dir> [window]
"""
from __future__ import annotations

import json
import math
import os
import statistics
import sys
from collections import Counter, defaultdict


def main() -> None:
    run_dir = sys.argv[1]
    win = int(sys.argv[2]) if len(sys.argv) > 2 else 1000

    # truth: (tick, idx) -> object_id; first-seen tick per object
    tok_obj = {}
    first_seen = {}
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            t = json.loads(line)
            for tk in t["tokens"]:
                tok_obj[(t["tick"], tk["idx"])] = tk["object_id"]
                first_seen.setdefault(tk["object_id"], t["tick"])

    spawns = []          # (tick, object_id, had_runner_up, best_score, nov_score)
    merges = []          # (tick, lambda, theta_m, eta)
    p_new_by_tick = {}
    obj_first_spawn_tick = {}
    spawn_count_per_obj = Counter()
    concept_obj = {}     # concept_id -> object_id at spawn
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            ev = e["ev"]
            if ev == "novelty_won":
                oid = tok_obj.get((e["tick"], e["token_idx"]))
                spawns.append((e["tick"], oid,
                               e["best_existing_id"] is not None,
                               e["best_existing_score"], e["score_novelty"]))
                if oid is not None:
                    spawn_count_per_obj[oid] += 1
                    obj_first_spawn_tick.setdefault(oid, e["tick"])
                    concept_obj[e["new_concept_id"]] = oid
            elif ev == "merge":
                merges.append((e["tick"], e["lambda"], e["theta_m"], e["eta"]))
            elif ev == "tick_summary":
                p_new_by_tick[e["tick"]] = e["p_new"]

    last_tick = max(p_new_by_tick)
    n_obj = len(first_seen)
    redundant = sum(1 for t, o, _, _, _ in spawns
                    if o is not None and obj_first_spawn_tick.get(o, 10**9) < t)
    print("run %s  ticks observed %d" % (run_dir, last_tick))
    print("distinct individuals in truth: %d" % n_obj)
    print("spawns: %d  redundant (object already spawned a concept): %d (%.1f pct)"
          % (len(spawns), redundant, 100.0 * redundant / max(1, len(spawns))))
    print("merges applied: %d" % len(merges))

    # live concepts at end
    ont_path = os.path.join(run_dir, "ontology.json")
    if os.path.exists(ont_path):
        o = json.load(open(ont_path))
        live = [c for c in o["concepts"].values() if not c.get("alias_of")]
        alias = [c for c in o["concepts"].values() if c.get("alias_of")]
        print("concept nodes %d = live %d + aliases %d"
              % (len(o["concepts"]), len(live), len(alias)))
        # live concepts per object (via spawn join; bifurcation concepts lack it)
        live_obj = Counter()
        unknown = 0
        for c in live:
            oid = concept_obj.get(c["concept_id"])
            if oid is None:
                unknown += 1
            else:
                live_obj[oid] += 1
        multi = sum(1 for v in live_obj.values() if v > 1)
        dist = Counter(live_obj.values())
        print("live concepts joined to a spawn object: %d (unjoined %d)"
              % (sum(live_obj.values()), unknown))
        print("objects with a live concept: %d; with >1: %d; max per object: %d"
              % (len(live_obj), multi, max(live_obj.values() or [0])))
        print("live-concepts-per-object histogram: %s"
              % dict(sorted(dist.items())))
        print("live concepts / distinct individuals = %.3f"
              % (len(live) / max(1, n_obj)))
        led = o["concept_ledger"]
        print("ledger: n~ %.1f  N1~ %.1f  p_new %.3f  Z %.1f"
              % (led["n_tilde"], led["n1_tilde"], led["p_new"], led.get("Z", -1)))

    # per-window table
    def w(t):
        return (t - 1) // win
    sp_w = Counter(w(t) for t, _, _, _, _ in spawns)
    red_w = Counter(w(t) for t, o, _, _, _ in spawns
                    if o is not None and obj_first_spawn_tick.get(o, 10**9) < t)
    newobj_w = Counter(w(t) for t in first_seen.values())
    mg_w = Counter(w(t) for t, _, _, _ in merges)
    pn_w = defaultdict(list)
    for t, p in p_new_by_tick.items():
        pn_w[w(t)].append(p)
    print("\nwindow  spawns  redund  newobj  merges  merge/spawn  p_new(mean)  theta_m")
    for wi in range(w(last_tick) + 1):
        pn = statistics.mean(pn_w[wi]) if pn_w[wi] else float("nan")
        th = math.log(1.0 / pn) if pn and pn > 0 else float("nan")
        s = sp_w.get(wi, 0)
        print("%5d  %6d  %6d  %6d  %6d  %10.3f  %10.3f  %8.4f"
              % (wi, s, red_w.get(wi, 0), newobj_w.get(wi, 0), mg_w.get(wi, 0),
                 mg_w.get(wi, 0) / max(1, s), pn, th))

    # merge Lambda/eta over quarters
    if merges:
        qs = 4
        qlen = (last_tick + qs - 1) // qs
        print("\nmerge-event stats by quarter (tick span %d):" % qlen)
        for q in range(qs):
            rows = [m for m in merges if q * qlen < m[0] <= (q + 1) * qlen]
            if not rows:
                print("  q%d: none" % (q + 1))
                continue
            lam = [r[1] for r in rows]
            eta = [r[3] for r in rows]
            th = [r[2] for r in rows]
            print("  q%d: n %5d  Lambda med %8.2f  theta_m med %7.4f  eta med %7.3f  eta>0: %d"
                  % (q + 1, len(rows), statistics.median(lam),
                     statistics.median(th), statistics.median(eta),
                     sum(1 for x in eta if x > 0)))


if __name__ == "__main__":
    main()
