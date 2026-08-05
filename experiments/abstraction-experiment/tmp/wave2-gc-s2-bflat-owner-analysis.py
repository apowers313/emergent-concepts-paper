# Wave-2 run-owner analysis probe: wave2-gridcreatures-t16000-s2-bflat
# (B-FLAT twin, registered row 10 of waves/wave2-registration.md).
# Pure read-only analysis over retained artifacts; PYTHONHASHSEED=0.
# Output retained in the run dir as owner-analysis.txt (run-owner
# summary: NOT evidence per charter 2.4; evaluator re-derives).
import json
import os
import sys
import collections

RUN = sys.argv[1] if len(sys.argv) > 1 else (
    "runs/wave2-gridcreatures-t16000-s2-bflat")


def main():
    out = []
    p = out.append
    p("owner-analysis: %s" % RUN)

    # ---- timing / cost trend ----------------------------------------
    windows = [json.loads(l) for l in open(os.path.join(RUN, "timing.jsonl"))]
    total_s = sum(w["seconds"] for w in windows)
    p("windows=%d last_tick=%d total_timed_seconds=%.1f" % (
        len(windows), windows[-1]["window_end_tick"], total_s))
    p("pace t/s first->last: " + " ".join(
        "%.1f" % w["ticks_per_sec"] for w in windows))
    p("live_concepts trajectory: " + " ".join(
        str(w["live_concepts"]) for w in windows))
    p("live_contexts trajectory: " + " ".join(
        str(w["live_contexts"]) for w in windows))
    p("relationship_nodes trajectory: " + " ".join(
        str(w["relationship_nodes"]) for w in windows))
    p("live_transforms trajectory: " + " ".join(
        str(w["live_transforms"]) for w in windows))
    par = [(w["window_end_tick"], w["concept_parents"], w["context_parents"])
           for w in windows if w["concept_parents"] or w["context_parents"]]
    p("windows with nonzero parents (tick, concept_parents, "
      "context_parents): %s" % (par if par else "NONE (b-flat guarantee)"))

    # ---- events census ----------------------------------------------
    ev_counts = collections.Counter()
    prov = collections.Counter()
    first_emission_prov = {}
    consolidation_shapes = collections.Counter()
    consolidation_first_tick = {}
    merge_verdicts = collections.Counter()
    ctx_acq_ticks = []
    resolved = collections.Counter()  # (status) over channels
    spawn_events = 0
    monitor_fired = 0
    last_tick = 0
    for line in open(os.path.join(RUN, "events.jsonl")):
        e = json.loads(line)
        ev = e["ev"]
        ev_counts[ev] += 1
        last_tick = max(last_tick, e.get("tick", 0))
        if ev == "prediction_emitted":
            chs = e.get("channels") or []
            for ch in chs:
                prov[ch.get("provenance", "MISSING")] += 1
            cid = e.get("chain_id")
            if cid is not None and cid not in first_emission_prov:
                first_emission_prov[cid] = any(
                    ch.get("provenance") == "inherited" for ch in chs)
        elif ev == "prediction_resolved":
            for ch in e.get("channels") or []:
                resolved[ch.get("status", "?")] += 1
        elif ev == "consolidation_fired":
            shape = e.get("shape", "?")
            key = (shape, bool(e.get("starved")))
            consolidation_shapes[key] += 1
            consolidation_first_tick.setdefault(shape, e.get("tick"))
        elif ev == "merge_test":
            merge_verdicts[(e.get("tier"), e.get("verdict"))] += 1
        elif ev == "context_acquired":
            ctx_acq_ticks.append(e.get("tick", 0))
        elif ev in ("monitor_fired", "context_monitor_fired"):
            monitor_fired += 1
        elif ev == "pair_monitor_opened":
            spawn_events += 1
    p("event census: %s" % sorted(
        ev_counts.items(), key=lambda kv: -kv[1]))
    p("last event tick: %d" % last_tick)
    tot_ch = sum(prov.values())
    p("prediction channel provenance: %s (inherited share %.6f of %d)" % (
        sorted(prov.items(), key=lambda kv: -kv[1]),
        (prov.get("inherited", 0) / tot_ch) if tot_ch else 0.0, tot_ch))
    n_chain = len(first_emission_prov)
    n_first_inh = sum(1 for v in first_emission_prov.values() if v)
    p("chains with inherited channels on FIRST emission: %d/%d" % (
        n_first_inh, n_chain))
    p("consolidation_fired shapes ((shape, starved) -> n): %s" %
      (sorted(consolidation_shapes.items())
       if consolidation_shapes else "NONE"))
    p("first tick per consolidation shape: %s" %
      (consolidation_first_tick if consolidation_first_tick else "NONE"))
    p("CERTIFIED FULL MERGES: %d" % sum(
        n for (shape, st), n in consolidation_shapes.items()
        if shape == "full_merge"))
    p("merge_test verdicts by (tier, verdict): %s" %
      sorted(merge_verdicts.items()))
    p("monitor fired events (identity+context): %d" % monitor_fired)
    p("prediction_resolved channel statuses: %s" %
      sorted(resolved.items(), key=lambda kv: -kv[1]))

    # context acquisition rate per 2000 ticks
    if ctx_acq_ticks:
        span = max(1, last_tick)
        buckets = collections.Counter(t // 2000 for t in ctx_acq_ticks)
        p("context_acquired total=%d per-2000-tick buckets=%s" % (
            len(ctx_acq_ticks),
            [buckets.get(i, 0) for i in range(span // 2000 + 1)]))
    else:
        p("context_acquired total=0")

    # ---- ontology ---------------------------------------------------
    onto_path = os.path.join(RUN, "ontology.json")
    if os.path.exists(onto_path):
        onto = json.load(open(onto_path))
        keys = sorted(onto.keys())
        p("ontology top-level keys: %s" % keys)
        for k in ("harness_wall_cap_seconds", "truncated", "completed_ticks",
                  "ticks", "wall_seconds"):
            if k in onto:
                p("ontology[%s] = %s" % (k, onto[k]))
        for k in ("concepts", "contexts"):
            if k in onto and isinstance(onto[k], (list, dict)):
                items = (onto[k].values()
                         if isinstance(onto[k], dict) else onto[k])
                items = list(items)
                n_parent = sum(1 for c in items
                               if isinstance(c, dict) and c.get("parent_link"))
                p("ontology %s: n=%d with parent_link=%d" % (
                    k, len(items), n_parent))
    txt = "\n".join(out) + "\n"
    open(os.path.join(RUN, "owner-analysis.txt"), "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
