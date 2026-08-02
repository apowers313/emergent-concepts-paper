"""Round-6 mechanism audit probe (item 1): did the as-written config
really run in every headline run?

Checks, per run dir, from artifacts only:
  - config.json records config_mode "as-written" at BOTH levels;
  - ZERO invented-mechanism events anywhere in events.jsonl:
    context_rearbitration, context_merge, edge_acquired with edge_kind
    scene/scene_delta;
  - zero scene/scene_delta edges in dumped contexts (ontology.json);
  - zero context aliases (detector/merge machinery byproducts);
  - spec 4.2 context monitor ACTIVE: context_monitor_fired events
    present (count + per-quarter trend) and every context birth is a
    nu_K argmax win (context_acquired), never a fire-tick birth side
    effect (fires may only reopen the argmax).
ASCII only, read-only. Usage: python3 tmp_audit6_config.py
"""

import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")

HEADLINE = [
    "r6-gridcreatures-s1",
    "r6-gridcreatures-s2",
    "gridcreatures-s3-t20000-20260802-094502",
    "r6-gridcreatures-s4",
    "r6-objectworld-s1",
    "r6-objectworld-s2",
    "r6-objectworld-s3",
    "mule-insight-s1-t20000-20260802-094516",
    "r6-mi-20k-s2",
    "r6-mule-20k-s1",
]

FORBIDDEN_EV = ("context_rearbitration", "context_merge")


def main():
    total_fail = 0
    for run in HEADLINE:
        d = os.path.join(RUNS, run)
        fails = []
        cfg = json.load(open(os.path.join(d, "config.json")))
        top = cfg.get("config_mode")
        lrn = (cfg.get("learner") or {}).get("mode")
        if top != "as-written" or lrn != "as-written":
            fails.append("config_mode top=%r learner=%r" % (top, lrn))

        ev_counts = Counter()
        scene_edge_acq = 0
        ctx_births = []
        ctx_fires = []
        last_tick = 0
        with open(os.path.join(d, "events.jsonl")) as f:
            for line in f:
                e = json.loads(line)
                ev = e["ev"]
                ev_counts[ev] += 1
                tk = e.get("tick", 0)
                if tk > last_tick:
                    last_tick = tk
                if ev == "edge_acquired" and e.get("edge_kind") in (
                        "scene", "scene_delta"):
                    scene_edge_acq += 1
                elif ev == "context_acquired":
                    ctx_births.append(tk)
                elif ev == "context_monitor_fired":
                    ctx_fires.append(tk)
        for ev in FORBIDDEN_EV:
            if ev_counts.get(ev, 0):
                fails.append("forbidden event %s x%d" % (ev, ev_counts[ev]))
        if scene_edge_acq:
            fails.append("scene edge_acquired x%d" % scene_edge_acq)

        onto = json.load(open(os.path.join(d, "ontology.json")))
        n_scene_edges = 0
        n_ctx_alias = 0
        for kid, node in (onto.get("contexts") or {}).items():
            if node.get("alias_of") is not None:
                n_ctx_alias += 1
            n_scene_edges += len(node.get("scene_edges") or {})
            n_scene_edges += len(node.get("scene_delta_edges") or {})
        if n_scene_edges:
            fails.append("scene edges in dump x%d" % n_scene_edges)
        if n_ctx_alias:
            fails.append("context aliases x%d" % n_ctx_alias)

        # fire-tick birth check: a context_acquired on the SAME tick as a
        # context_monitor_fired is legal only if the reopened argmax ran
        # the NEXT snapshot (R6-C-2); same-tick co-occurrence is flagged
        # for manual reading, not auto-failed.
        fire_set = set(ctx_fires)
        same_tick_births = [t for t in ctx_births if t in fire_set]

        q = max(1, last_tick // 4)
        fires_q = Counter(min(3, (t - 1) // q) for t in ctx_fires)
        ok = "OK " if not fails else "FAIL"
        total_fail += len(fails)
        print("%s %-42s last_tick=%-6d ctx_births=%-3d ctx_fires=%-5d "
              "fires/qtr=%s same_tick_births=%d"
              % (ok, run, last_tick, len(ctx_births), len(ctx_fires),
                 [fires_q.get(i, 0) for i in range(4)],
                 len(same_tick_births)))
        for x in fails:
            print("      FAIL: %s" % x)
        # monitor active check (spec 4.2 present in as-written)
        if not ctx_fires and ev_counts.get("context_matched", 0) > 1000:
            print("      NOTE: zero context_monitor_fired over %d "
                  "context_matched -- monitor silent (check wealth "
                  "supply)" % ev_counts.get("context_matched", 0))
    print("TOTAL FAILURES:", total_fail)


if __name__ == "__main__":
    main()
