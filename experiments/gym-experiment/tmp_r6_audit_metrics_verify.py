# Round-6 adversarial metrics audit: independent verification probe.
# Reads metrics.jsonl / events.jsonl / timing.jsonl / ontology.json for the
# 10 headline runs and re-derives the numbers quoted in the round-6 run
# matrix, so the audit does not take the run owners' word.
import json, os, sys

BASE = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs"

RUNS = {
    "gc-s1": "r6-gridcreatures-s1",
    "gc-s2": "r6-gridcreatures-s2",
    "gc-s3": "gridcreatures-s3-t20000-20260802-094502",
    "gc-s4": "r6-gridcreatures-s4",
    "ow-s1": "r6-objectworld-s1",
    "ow-s2": "r6-objectworld-s2",
    "ow-s3": "r6-objectworld-s3",
    "mi-s1": "mule-insight-s1-t20000-20260802-094516",
    "mi-s2": "r6-mi-20k-s2",
    "mule-s1": "r6-mule-20k-s1",
}

def last_metrics(run):
    path = os.path.join(BASE, run, "metrics.jsonl")
    rows = [json.loads(l) for l in open(path)]
    return rows[-1]

def event_counts(run, kinds):
    counts = {k: 0 for k in kinds}
    path = os.path.join(BASE, run, "events.jsonl")
    with open(path) as f:
        for line in f:
            for k in kinds:
                if '"ev": "%s"' % k in line or '"ev":"%s"' % k in line:
                    counts[k] += 1
    return counts

def main():
    out = {}
    KINDS = ["monitor_fired", "rearbitration", "bifurcation", "merge",
             "context_merge", "context_rearbitration", "novelty_won",
             "context_acquired", "rollup_fired", "split",
             "context_monitor_fired", "transform_acquired"]
    for tag, run in RUNS.items():
        m = last_metrics(run)
        cfg = json.load(open(os.path.join(BASE, run, "config.json")))
        rec = {
            "run": run,
            "config_mode": cfg.get("config_mode"),
            "observed_last_tick": m.get("observed_last_tick"),
            "configured": m.get("configured_ticks"),
            "coverage_complete": m.get("coverage_complete"),
            "n_concepts": m.get("final_n_concepts"),
            "n_contexts": m.get("final_n_contexts"),
            "true_kinds": m.get("true_kind_count"),
            "distinct_individuals": m.get("distinct_individuals_attended"),
        }
        mt = m.get("matching") or {}
        rec["ari"] = mt.get("ari")
        rec["purity"] = mt.get("purity")
        rec["inverse_purity"] = mt.get("inverse_purity")
        bl = m.get("baselines") or {}
        app = (bl.get("appearance_only") or {}).get("kmeans") or {}
        rec["kmeans_ari"] = app.get("ari")
        pf = m.get("prediction_final_quarter") or {}
        pq = m.get("prediction_first_quarter") or {}
        rec["pred_final_q"] = pf.get("success")
        rec["pred_first_q"] = pq.get("success")
        ci = m.get("context_inscope") or {}
        rec["ctx_purity"] = ci.get("purity_resolved") or ci.get("purity")
        rec["ctx_rematch"] = ci.get("rematch_consistency")
        rec["verdicts"] = [v.split(":")[0] + ":" +
                           ("OK" if ": OK" in v else
                            "FAIL" if ": FAIL" in v else
                            "INSUF" if "INSUFFICIENT" in v else "?")
                           for v in (m.get("verdicts") or [])]
        rec["events"] = event_counts(run, KINDS)
        out[tag] = rec

    # GC phase-conditioned speed rows (directive 6), final quarter
    print("=== per-run verification ===")
    for tag, rec in out.items():
        print(json.dumps({tag: rec}, indent=1))

    print("=== GC phase-conditioned speed rows (final quarter) ===")
    for tag in ["gc-s1", "gc-s2", "gc-s3", "gc-s4"]:
        m = last_metrics(RUNS[tag])
        ps = m.get("prediction_final_quarter_phase_split") or {}
        bcp = ps.get("by_channel_phase") or {}
        rows = {}
        for key, agg in bcp.items():
            if key.startswith("speed"):
                rows[key] = {"n": agg.get("n"), "s": round(agg.get("success", -1), 3)}
        print(tag, json.dumps(rows))
        bk = ps.get("by_kind_phase_channel") or {}
        kinds_rows = {}
        for key, agg in bk.items():
            if "speed" in key:
                kinds_rows[key] = {"n": agg.get("n"), "s": round(agg.get("success", -1), 3)}
        print(tag, "per-kind:", json.dumps(kinds_rows))

    # timing decay + candidate growth
    print("=== timing / candidates trajectories ===")
    for tag in ["gc-s4", "ow-s1", "ow-s3", "mule-s1"]:
        run = RUNS[tag]
        tpath = os.path.join(BASE, run, "timing.jsonl")
        if os.path.exists(tpath):
            trows = [json.loads(l) for l in open(tpath)]
            tps = [round(r.get("ticks_per_sec", r.get("tps", -1)), 2) for r in trows]
            print(tag, "tps first/last:", tps[0], tps[-1], "n_windows", len(tps))
        wrows = [json.loads(l) for l in open(os.path.join(BASE, run, "metrics.jsonl"))]
        cands = []
        for r in wrows[:-1]:
            w = r.get("window") or {}
            c = w.get("mean_candidates_scored")
            if c is not None:
                cands.append(round(c, 1))
        print(tag, "mean candidates per window:", cands[:3], "...", cands[-3:])

    # mule transform registry size
    print("=== mule transform registry ===")
    dump = json.load(open(os.path.join(BASE, RUNS["mule-s1"], "ontology.json")))
    concepts = dump.get("concepts") or {}
    total_tf = 0
    per_c = {}
    for cid, c in concepts.items():
        tf = c.get("transforms") or {}
        per_c[cid] = len(tf)
        total_tf += len(tf)
    print("live concepts:", len(concepts), "total transform entries:", total_tf)
    print("top-5 concepts by transforms:",
          sorted(per_c.items(), key=lambda kv: -kv[1])[:5])

    # mule-insight: monitor wealth ceiling from wealth replay
    wpath = os.path.join(BASE, "r6-mi-wealth-replay-s1", "wealth.jsonl")
    if os.path.exists(wpath):
        maxw = -1e9
        n_ev = 0
        for line in open(wpath):
            r = json.loads(line)
            w = r.get("W", r.get("w"))
            if w is not None:
                n_ev += 1
                if w > maxw:
                    maxw = w
        print("=== mi-s1 wealth replay ===")
        print("wealth events:", n_ev, "max W:", round(maxw, 3), "boundary 6.908")

main()
