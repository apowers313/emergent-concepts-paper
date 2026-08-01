"""Round-2 probe: WHY do redundant spawns keep happening (A-1 residual)?

Measures, from artifacts only:
  1. merge pairs: same-object vs cross-object (join both concepts to the
     object that spawned them);
  2. for each redundant spawn: gap since the object was last attended
     (re-appearance vs continuous-presence churn), and best_existing_score;
  3. incumbent margin trend: for committed matches, score - score_novelty
     distribution per quarter (how close incumbents run to the bar);
  4. multi-concept objects: spawn tick of their extra live concepts
     (recent treadmill vs stable duplicates).

Usage: python3 tmp_audit2_spawnwhy.py <run_dir>
"""
from __future__ import annotations

import json
import os
import statistics
import sys
from collections import Counter, defaultdict


def q(t, last, n=4):
    return min(n - 1, (t - 1) * n // last)


def main() -> None:
    run_dir = sys.argv[1]

    tok_obj = {}
    seen_ticks = defaultdict(list)   # object -> attended ticks (in truth)
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            t = json.loads(line)
            for tk in t["tokens"]:
                tok_obj[(t["tick"], tk["idx"])] = tk["object_id"]
                seen_ticks[tk["object_id"]].append(t["tick"])

    concept_obj = {}
    spawn_tick = {}
    obj_spawn_ticks = defaultdict(list)
    redundant_rows = []   # (tick, gap_since_last_seen, best_score)
    merge_rows = []       # (tick, survivor_obj, absorbed_obj)
    match_margin = defaultdict(list)  # quarter -> score - score_novelty
    last_tick = 0
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            ev = e["ev"]
            last_tick = max(last_tick, e["tick"])
            if ev == "novelty_won":
                oid = tok_obj.get((e["tick"], e["token_idx"]))
                concept_obj[e["new_concept_id"]] = oid
                spawn_tick[e["new_concept_id"]] = e["tick"]
                if oid is not None:
                    if obj_spawn_ticks[oid]:
                        prev = [x for x in seen_ticks[oid] if x < e["tick"]]
                        gap = e["tick"] - prev[-1] if prev else -1
                        redundant_rows.append(
                            (e["tick"], gap, e["best_existing_score"]))
                    obj_spawn_ticks[oid].append(e["tick"])
            elif ev == "merge":
                merge_rows.append((e["tick"],
                                   concept_obj.get(e["survivor_id"]),
                                   concept_obj.get(e["absorbed_id"])))
                # alias resolution: absorbed structure folds into survivor;
                # keep concept_obj as-is (spawn-object identity).
            elif ev == "match_committed":
                match_margin[q(e["tick"], 20000)].append(
                    e["score"] - e["score_novelty"])

    print("run %s" % run_dir)
    same = sum(1 for _, a, b in merge_rows
               if a is not None and b is not None and a == b)
    cross = sum(1 for _, a, b in merge_rows
                if a is not None and b is not None and a != b)
    unk = len(merge_rows) - same - cross
    print("merges: %d  same-object %d (%.1f pct)  cross-object %d  unjoined %d"
          % (len(merge_rows), same,
             100.0 * same / max(1, same + cross), cross, unk))

    gaps = [g for _, g, _ in redundant_rows if g >= 0]
    print("\nredundant spawns: %d  gap-since-last-attended:" % len(redundant_rows))
    if gaps:
        gs = sorted(gaps)
        for name, v in [("p10", gs[len(gs)//10]), ("median", gs[len(gs)//2]),
                        ("p90", gs[9*len(gs)//10]), ("max", gs[-1])]:
            print("  %s %d" % (name, v))
        print("  gap==1 (object attended previous tick): %d (%.1f pct)"
              % (sum(1 for g in gaps if g <= 1),
                 100.0 * sum(1 for g in gaps if g <= 1) / len(gaps)))
        print("  gap>100: %d (%.1f pct)"
              % (sum(1 for g in gaps if g > 100),
                 100.0 * sum(1 for g in gaps if g > 100) / len(gaps)))

    bs = [b for _, _, b in redundant_rows if b is not None]
    print("\nbest_existing_score at redundant spawns by quarter:")
    for qi in range(4):
        rows = [b for t, _, b in redundant_rows
                if b is not None and q(t, 20000) == qi]
        if rows:
            print("  q%d: n %5d  mean %7.2f  median %7.2f" %
                  (qi + 1, len(rows), statistics.mean(rows),
                   statistics.median(rows)))

    print("\ncommitted-match margin (score - score_novelty) by quarter:")
    for qi in range(4):
        rows = match_margin.get(qi, [])
        if rows:
            rs = sorted(rows)
            print("  q%d: n %6d  median %7.2f  p10 %7.2f  frac<2 nats %.3f"
                  % (qi + 1, len(rows), rs[len(rs)//2], rs[len(rs)//10],
                     sum(1 for x in rows if x < 2.0) / len(rows)))

    # multi-concept objects: age of extra live concepts
    ont_path = os.path.join(run_dir, "ontology.json")
    if os.path.exists(ont_path):
        o = json.load(open(ont_path))
        live_by_obj = defaultdict(list)
        for c in o["concepts"].values():
            if c.get("alias_of"):
                continue
            oid = concept_obj.get(c["concept_id"])
            if oid is not None:
                live_by_obj[oid].append(spawn_tick.get(c["concept_id"], -1))
        extras = []
        for oid, ticks in live_by_obj.items():
            if len(ticks) > 1:
                ticks.sort()
                extras.extend(ticks[1:])
        if extras:
            es = sorted(extras)
            print("\nextra live concepts on multi-concept objects: %d" % len(extras))
            print("  spawn-tick p10 %d median %d p90 %d (run end %d)"
                  % (es[len(es)//10], es[len(es)//2], es[9*len(es)//10], last_tick))
            frac_late = sum(1 for t in es if t > last_tick * 0.75) / len(es)
            print("  fraction spawned in final quarter: %.3f" % frac_late)


if __name__ == "__main__":
    main()
