"""Round-7 mule rerun (post-BUG-14) summary probe.

Read-only over runs/<run-id>/: events.jsonl, timing.jsonl, ontology.json.
Reports, per the round-7 mule mission:
  - monitor_fired / rearbitration / bifurcation / merge / rollup timeline
    with verdicts and per-1k-window counts;
  - transform registry size (live vs total incl. absorbed; top concepts)
    and transform_acquired per-1k trend;
  - throughput trend (timing.jsonl);
  - novelty wins per 1k (the re-encounter probe covers the join to truth).
Usage: python3 tmp_r7_mule20k_summary.py <run-id>
ASCII only.
"""

import json
import os
import sys
from collections import Counter, defaultdict

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def main(run):
    d = os.path.join(RUNS, run)
    evs = []
    with open(os.path.join(d, "events.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                evs.append(json.loads(line))
    print("=" * 70)
    print("RUN", run)
    census = Counter(e["ev"] for e in evs)
    print("-- event census --")
    for k, v in sorted(census.items()):
        print("  %-24s %d" % (k, v))

    last_tick = max(e["tick"] for e in evs)
    print("last tick observed in events: %d" % last_tick)

    # windows
    def wins(evname):
        h = Counter(e["tick"] // 1000 for e in evs if e["ev"] == evname)
        return " ".join("%d" % h.get(w, 0)
                        for w in range(0, last_tick // 1000 + 1))

    for name in ("novelty_won", "monitor_fired", "rearbitration",
                 "bifurcation", "merge", "transform_acquired",
                 "context_monitor_fired"):
        if census.get(name):
            print("per-1k %-22s %s" % (name, wins(name)))

    # fire / verdict timeline
    print("-- monitor fires + rearbitration verdicts --")
    fires = [e for e in evs if e["ev"] == "monitor_fired"]
    rearbs = dict(((e["tick"], e["chain_id"]), e) for e in evs
                  if e["ev"] == "rearbitration")
    for e in fires:
        r = rearbs.get((e["tick"], e["chain_id"]))
        print("  fire t=%-6d chain=%-5d concept=%-4d W=%.2f -> %s"
              % (e["tick"], e["chain_id"], e["concept_id"], e["W"],
                 ("%s %s->%s (s_inc=%.2f s_win=%.2f s_shadow=%.2f)"
                  % (r["verdict"], r["from_concept"], r["to_concept"],
                     r["s_incumbent"], r["s_winner"], r["s_shadow"]))
                 if r else "NO REARBITRATION EVENT"))
    verd = Counter(e["verdict"] for e in evs if e["ev"] == "rearbitration")
    print("rearbitration verdicts:", dict(verd))
    rollups = [e for e in evs if "rollup" in e["ev"]]
    print("rollup events: %d %s" % (
        len(rollups),
        [(e["ev"], e["tick"]) for e in rollups[:10]]))

    # merges
    print("-- merges (all) --")
    for e in evs:
        if e["ev"] == "merge":
            print("  t=%-6d survivor=%-4d absorbed=%-4d lambda=%.2f "
                  "theta_m=%.2f eta=%.2f"
                  % (e["tick"], e["survivor_id"], e["absorbed_id"],
                     e["lambda"], e["theta_m"], e["eta"]))

    # transform registry from ontology
    dump = json.load(open(os.path.join(d, "ontology.json")))
    con = dump["concepts"]
    live_ids = [k for k, v in con.items() if v.get("alias_of") is None]
    def n_tr(v):
        tr = v.get("transforms")
        if tr is None:
            return 0
        return sum(len(x) if isinstance(x, list) else 1
                   for x in tr.values()) if isinstance(tr, dict) else len(tr)
    live_tr = {k: n_tr(con[k]) for k in live_ids}
    tot_tr = {k: n_tr(v) for k, v in con.items()}
    print("-- transform registry --")
    print("concepts in dump: %d  live: %d" % (len(con), len(live_ids)))
    print("transform entries: live-concepts %d  all-concepts %d"
          % (sum(live_tr.values()), sum(tot_tr.values())))
    top = sorted(tot_tr.items(), key=lambda x: -x[1])[:6]
    print("top concepts by transforms:", top)

    # throughput
    print("-- throughput (timing.jsonl) --")
    rows = []
    with open(os.path.join(d, "timing.jsonl")) as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    print("  " + " ".join("%d:%.1f" % (r["window_end_tick"],
                                       r["ticks_per_sec"]) for r in rows))


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
