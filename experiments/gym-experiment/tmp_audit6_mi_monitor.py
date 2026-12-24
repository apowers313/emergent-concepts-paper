"""Round-6 mechanism audit probe (item 2): mule-insight identity-monitor
evidence chain, end-to-end, from artifacts.

Questions verified against the runs (s1 = mule-insight-s1-t20000-*,
s2 = r6-mi-20k-s2):
  (a) does any behavior/transform evidence EVER reach an identity
      monitor?  (wealth.jsonl event-key census, s1 replay)
  (b) per-monitor n_events ceiling vs chain length (the R4 dedup
      freeze), max wealth vs boundary log(1/alpha_s0);
  (c) do chains ever COMPLETE in the in-view regime (rollup 6.5 needs
      w_end of completed chains)  -- chain span census from events;
  (d) zero monitor_fired / rearbitration / bifurcation / rollup_fired /
      split counts (both seeds);
  (e) concept-to-individual pooling census (does the ruling-#13 pooled
      parent ever exist);
  (f) the counterfactual: per-chain behavioral surprise supply -- from
      prediction_resolved events, per chain: n resolutions, n failed,
      distinct (channel) types, distinct (channel, delta-sign) buckets
      -- i.e. what R4(b) dedup WOULD have admitted had behavior been
      wired to the monitor.
ASCII only, read-only. Usage: python3 tmp_audit6_mi_monitor.py
"""

import json
import math
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")

S1 = "mule-insight-s1-t20000-20260802-094516"
S2 = "r6-mi-20k-s2"
WEALTH = os.path.join(RUNS, "r6-mi-wealth-replay-s1", "wealth.jsonl")


def load_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def truth_kinds(run):
    """object_id -> (kind, subkind); token join maps per tick."""
    tick_tok = {}
    for t in load_jsonl(os.path.join(RUNS, run, "truth.jsonl")):
        tick_tok[t["tick"]] = {tok["idx"]: tok["object_id"]
                               for tok in t["tokens"]}
    return tick_tok


def main():
    # ---- (a)+(b): wealth log census (s1 instrumented replay) ----
    print("=" * 72)
    print("(a)+(b) wealth.jsonl census -- s1 replay (sha-verified twin)")
    monitors = {}   # (chain, concept, birth_tick) keyed by chain
    key_kinds = Counter()
    per_mon = defaultdict(lambda: {"n": 0, "W": 0.0, "maxW": -1e9,
                                   "keys": set(), "birth": None,
                                   "last_tick": 0})
    n_births = 0
    for row in load_jsonl(WEALTH):
        ch = row["chain"]
        m = per_mon[ch]
        if row.get("birth"):
            n_births += 1
            m["birth"] = row["tick"]
            continue
        key_kinds[row["key"][0]] += 1
        m["n"] = row["n_events"]
        m["W"] = row["W"]
        m["maxW"] = max(m["maxW"], row["W"])
        m["keys"].add(tuple(row["key"]))
        m["last_tick"] = row["tick"]
    print("monitor births:", n_births, " monitors with events:",
          len([m for m in per_mon.values() if m["n"]]))
    print("event-key KIND census over all monitor events:", dict(key_kinds))
    n_ev_hist = Counter(m["n"] for m in per_mon.values())
    print("n_events per monitor histogram:", dict(sorted(n_ev_hist.items())))
    top = sorted(per_mon.items(), key=lambda kv: -kv[1]["maxW"])[:5]
    print("top monitors by max W (boundary log(1/alpha)=%.3f):"
          % math.log(1000.0))
    for ch, m in top:
        print("  chain %-4d n_events=%-2d maxW=%+.3f finalW=%+.3f "
              "birth_tick=%s last_event_tick=%s"
              % (ch, m["n"], m["maxW"], m["W"], m["birth"], m["last_tick"]))

    # ---- (c)-(f): per-seed event censuses ----
    for run in (S1, S2):
        print("=" * 72)
        print("run", run)
        tick_tok = truth_kinds(run)
        ev_counts = Counter()
        chain_span = {}          # chain -> [first_tick, last_tick, commits]
        chain_obj = defaultdict(Counter)
        chain_res = defaultdict(lambda: {"n": 0, "failed": 0,
                                         "types": set(), "buckets": set()})
        concept_obj = defaultdict(Counter)
        last_tick = 0
        for e in load_jsonl(os.path.join(RUNS, run, "events.jsonl")):
            ev = e["ev"]
            ev_counts[ev] += 1
            tk = e.get("tick", 0)
            last_tick = max(last_tick, tk)
            if ev in ("match_committed", "novelty_won"):
                ch = e["chain_id"]
                cid = e.get("concept_id", e.get("new_concept_id"))
                sp = chain_span.setdefault(ch, [tk, tk, 0])
                sp[1] = tk
                sp[2] += 1
                oid = tick_tok.get(tk, {}).get(e["token_idx"])
                if oid is not None:
                    chain_obj[ch][oid] += 1
                    concept_obj[cid][oid] += 1
            elif ev == "prediction_resolved":
                ch = e.get("chain_id")
                for c in e.get("channels", []):
                    st = c.get("status")
                    if st == "expired":
                        continue
                    r = chain_res[ch]
                    r["n"] += 1
                    if st == "failed":
                        r["failed"] += 1
                    r["types"].add(c["type"])
                    d = c.get("observed_delta")
                    if d is not None:
                        r["buckets"].add((c["type"],
                                          1 if d > 0 else (-1 if d < 0
                                                           else 0)))
        print("counts:", {k: ev_counts.get(k, 0) for k in (
            "monitor_fired", "rearbitration", "bifurcation",
            "rollup_fired", "split", "merge", "novelty_won")})
        spans = sorted(chain_span.values(), key=lambda s: -s[2])
        lens = sorted(s[2] for s in spans)
        n = len(lens)
        print("chains: %d  commits median %d p90 %d max %d" % (
            n, lens[n // 2], lens[int(n * 0.9)], lens[-1]))
        completed = [s for s in chain_span.values() if s[1] < last_tick]
        print("chains COMPLETED before end-of-run: %d / %d "
              "(rollup 6.5 accrues only at chain end)" % (len(completed), n))
        comp_commits = sorted(s[2] for s in completed)
        if comp_commits:
            print("  completed-chain commits median %d max %d"
                  % (comp_commits[len(comp_commits) // 2],
                     comp_commits[-1]))
        # (e) pooling census on live concepts
        onto = json.load(open(os.path.join(RUNS, run, "ontology.json")))
        live = [int(k) for k, v in onto["concepts"].items()
                if v.get("alias_of") is None]
        pooled = 0
        for cid in sorted(live):
            cnt = concept_obj.get(cid, Counter())
            tot = sum(cnt.values())
            if tot == 0:
                continue
            top_share = cnt.most_common(1)[0][1] / tot
            n_obj = len(cnt)
            if n_obj > 1 and top_share < 0.9:
                pooled += 1
            print("  concept %-3d commits=%-6d individuals=%d top_share=%.3f"
                  % (cid, tot, n_obj, top_share))
        print("live concepts genuinely POOLING >1 individual "
              "(top share < 0.9): %d / %d" % (pooled, len(live)))
        # (f) counterfactual behavioral evidence supply per chain
        glider = [ch for ch, c in chain_obj.items()
                  if c and c.most_common(1)[0][0].startswith("glider")]
        tb = [len(chain_res[ch]["types"]) for ch in glider
              if chain_res[ch]["n"]]
        bb = [len(chain_res[ch]["buckets"]) for ch in glider
              if chain_res[ch]["n"]]
        fails = [chain_res[ch]["failed"] for ch in glider
                 if chain_res[ch]["n"]]
        nres = [chain_res[ch]["n"] for ch in glider if chain_res[ch]["n"]]
        if tb:
            print("glider chains with resolutions: %d" % len(tb))
            print("  resolutions/chain median %d max %d ; FAILED/chain "
                  "median %d max %d" % (
                      sorted(nres)[len(nres) // 2], max(nres),
                      sorted(fails)[len(fails) // 2], max(fails)))
            print("  R4(b)-admissible behavior events IF wired: distinct "
                  "types/chain median %d max %d ; distinct (type,sign) "
                  "buckets median %d max %d" % (
                      sorted(tb)[len(tb) // 2], max(tb),
                      sorted(bb)[len(bb) // 2], max(bb)))


if __name__ == "__main__":
    main()
