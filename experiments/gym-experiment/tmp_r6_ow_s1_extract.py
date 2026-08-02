"""Round-6 headline run owner: structured-summary extractor for
runs/r6-objectworld-s1 (OW 20k seed 1, --config as-written).

Reads metrics.jsonl (per-window rows + final cumulative row) and
timing.jsonl; emits the fields for the run owner's structured summary.
Definitions follow the established audit conventions:
  - bold = non-persistence rungs (L1..L5; in practice L1+L2), share of
    scored channels and pooled success (round-2/3 audit convention).
  - context_purity = IN-SCOPE purity over situation labels
    (alias-resolved), the round-5 ruling-#10 row.
  - phase rows = round-6 directive-6 phase-conditioned final-quarter
    split, restricted to MOVING channels (OW motion channels:
    pos_x, pos_y, speed, heading_cos, heading_sin).
ASCII only. Read-only over run artifacts.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    HERE, "runs", "r6-objectworld-s1")

MOTION = ["pos_x", "pos_y", "speed", "heading_cos", "heading_sin"]

with open(os.path.join(RUN, "metrics.jsonl")) as f:
    rows = [json.loads(ln) for ln in f if ln.strip()]
wins = [r for r in rows if "tick_lo" in r]
m = rows[-1]
assert "verdicts" in m, "last row is not the cumulative row"

out = {}
out["observed_last_tick"] = m["observed_last_tick"]
out["configured_ticks"] = m["configured_ticks"]
out["coverage_complete"] = m["coverage_complete"]
out["final_n_concepts"] = m["final_n_concepts"]
out["final_n_contexts"] = m["final_n_contexts"]
out["true_kind_count"] = m["true_kind_count"]
out["distinct_individuals_attended"] = m["distinct_individuals_attended"]

mt = m["matching"]
out["purity"] = mt["purity"]
out["ari"] = mt["ari"]
out["kmeans_ari"] = m["baselines"]["appearance_only"]["kmeans"]["ari"]
out["kmeans_purity"] = m["baselines"]["appearance_only"]["kmeans"]["purity"]
out["clusters_used"] = mt.get("n_clusters")

out["context_inscope"] = m["context_inscope"]
out["context_matching"] = m["context_matching"]
out["late_context_rematch_rate"] = m.get("late_context_rematch_rate")

pf = m["prediction_final_quarter"]
out["pred_success_final_quarter"] = pf["success"]
out["pred_n_final_quarter"] = pf["n_scored"]

pr = m["prediction"]
rungs = pr["by_rung"]
bold_n = sum(v["n"] for k, v in rungs.items() if k != "L6")
bold_succ = sum(v["n"] * v["success"] for k, v in rungs.items() if k != "L6")
out["bold_share"] = bold_n / pr["n_scored"] if pr["n_scored"] else 0.0
out["bold_success"] = bold_succ / bold_n if bold_n else 0.0
out["by_rung"] = rungs
out["pred_cumulative_success"] = pr["success"]
out["expired_fraction"] = pr["expired_fraction"]

out["counts"] = m["counts"]
out["verdicts"] = m["verdicts"]
out["tracking"] = m.get("tracking")

# phase-conditioned motion rows, final quarter
ph = m.get("prediction_final_quarter_phase_split", {})
bcp = ph.get("by_channel_phase", {})
motion_rows = {}
for ch in MOTION:
    if ch in bcp:
        motion_rows[ch] = {
            phase: {"n": d["n"], "success": round(d["success"], 3)}
            for phase, d in sorted(bcp[ch].items())
        }
out["motion_phase_rows_final_quarter"] = motion_rows
phases = sorted({p for ch in bcp.values() for p in ch})
out["phases_observed"] = phases

# per-window trend: contexts, candidates, purity/ARI, prediction
trend = []
for r in wins:
    trend.append({
        "w": r["window"],
        "ticks": "{}-{}".format(r["tick_lo"], r["tick_hi"]),
        "new_c": r["concept_creation"],
        "new_k": r["context_creation"],
        "n_concepts": r["n_concepts"],
        "n_contexts": r["n_contexts"],
        "p_new": round(r["p_new"], 3),
        "purity": round(r["matching"]["purity"], 3) if r["matching"].get("purity") is not None else None,
        "ari": round(r["matching"]["ari"], 3) if r["matching"].get("ari") is not None else None,
        "ctx_rate": round(r["context_matching"]["rate"], 3) if r["context_matching"].get("rate") is not None else None,
        "pred": round(r["prediction"]["success"], 3) if r["prediction"].get("success") is not None else None,
        "mon": r["monitor_fired"],
        "ctx_mon": r["context_monitor_fired"],
        "bif": r["bifurcation"],
        "merge": r["merge"],
        "ctx_merge": r["context_merge"],
        "mean_cand": round(r["mean_candidates_scored"], 1),
        "max_cand": r["max_candidates_scored"],
    })
out["trend"] = trend

# timing
with open(os.path.join(RUN, "timing.jsonl")) as f:
    tim = [json.loads(ln) for ln in f if ln.strip()]
out["timing_first"] = tim[0] if tim else None
out["timing_last"] = tim[-1] if tim else None
out["throughput_by_window"] = [t["ticks_per_sec"] for t in tim]
out["total_seconds"] = sum(t["seconds"] for t in tim)

print(json.dumps(out, indent=1))
