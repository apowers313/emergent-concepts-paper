# Round 6 headline extraction: r6-gridcreatures-s2 (as-written, 20k, seed 2).
# Pulls the structured-summary fields from metrics.jsonl + report.md.
# Bold prediction = rung L1 (exact (C,K)-keyed transform argmax); share is
# L1 n over all rung-attributed resolved channels (cumulative), success is
# the L1 success rate. Night-motion rows = per-kind x phase speed-channel
# (the GC motion channel) final-quarter successes for the phase-dependent
# kinds (snapper night-active, fuzzit day-active, burrower late/night)
# vs the warden patroller control, plus the per-channel day/night pivot.
import json, sys

run = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/r6-gridcreatures-s2"
rows = [json.loads(l) for l in open(run + "/metrics.jsonl")]
last = rows[-1]

out = {}
out["completed_ticks"] = last["observed_last_tick"]
out["coverage_complete"] = last["coverage_complete"]
out["concept_count"] = last["final_n_concepts"]
out["context_count"] = last["final_n_contexts"]
m = last["matching"]
out["purity"] = m["purity"]
out["ari"] = m["ari"]
out["kmeans_baseline_ari"] = last["baselines"]["appearance_only"]["kmeans"]["ari"]
ci = last["context_inscope"]
out["context_inscope"] = ci
out["pred_success_last_quarter"] = last["prediction_final_quarter"]["success"]
br = last["prediction"]["by_rung"]
tot = sum(v["n"] for v in br.values())
l1 = br.get("L1", {"n": 0, "success": 0.0})
out["bold_pred_share"] = l1["n"] / tot if tot else 0.0
out["bold_pred_success"] = l1["success"]
out["by_rung"] = br
c = last["counts"]
out["monitor_fired"] = c.get("monitor_fired", 0)
out["context_monitor_fired"] = c.get("context_monitor_fired", 0)
out["bifurcations"] = c.get("bifurcation", 0)
out["merges"] = c.get("merge", 0)
out["context_merge"] = c.get("context_merge", 0)
out["novelty_won"] = c.get("novelty_won", 0)
out["context_acquired"] = c.get("context_acquired", 0)
out["verdicts"] = last["verdicts"]

ps = last.get("prediction_final_quarter_phase_split") or {}
bcp = ps.get("by_channel_phase", {})
bkp = ps.get("by_kind_phase_channel") or {}
out["phase_by_channel"] = bcp
out["phase_by_kind_raw_keys"] = list(bkp)[:10]
out["phase_by_kind"] = bkp

# per-window trend condensed
trend = []
for r in rows:
    if r.get("window") is None or "verdicts" in r:
        continue
    mt = r.get("matching") or {}
    pd = r.get("prediction") or {}
    cm = r.get("context_matching") or {}
    trend.append({
        "w": r["window"], "new_concepts": r.get("concept_creation"),
        "new_contexts": r.get("context_creation"),
        "n_concepts": r.get("n_concepts"), "n_contexts": r.get("n_contexts"),
        "purity": mt.get("purity"), "ari": mt.get("ari"),
        "ctx_rate": cm.get("rate"), "pred": pd.get("success"),
        "monitor": r.get("monitor_fired"), "merge": r.get("merge"),
        "mean_cand": r.get("mean_candidates_scored"),
    })
out["windows_seen"] = len(trend)
out["trend_all"] = trend
print(json.dumps(out, indent=1))
