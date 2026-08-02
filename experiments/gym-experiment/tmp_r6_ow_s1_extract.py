"""Round-6 headline run owner: structured-summary extractor for
runs/r6-objectworld-s1 (OW 20k seed 1, --config as-written).

Reads metrics.jsonl (last cumulative row) + events.jsonl; emits the
fields for the run owner's structured summary. Definitions follow the
established audit conventions:
  - bold = non-persistence rungs (L1..L5; in practice L1+L2), share of
    scored channels and pooled success (round-2/3 audit convention).
  - context_purity = IN-SCOPE purity over situation labels
    (alias-resolved), the round-5 ruling-#10 row.
  - phase rows = the round-6 directive-6 phase-conditioned final-quarter
    split, restricted to MOVING channels (motion channels for OW:
    pos_x, pos_y, speed, heading_cos, heading_sin).
ASCII only. Read-only over run artifacts.
"""
import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(HERE, "runs", "r6-objectworld-s1")

MOTION = ["pos_x", "pos_y", "speed", "heading_cos", "heading_sin"]

with open(os.path.join(RUN, "metrics.jsonl")) as f:
    rows = [json.loads(ln) for ln in f if ln.strip()]
m = rows[-1]

out = {}
out["observed_last_tick"] = m["observed_last_tick"]
out["configured_ticks"] = m["configured_ticks"]
out["coverage_complete"] = m["coverage_complete"]
out["final_n_concepts"] = m["final_n_concepts"]
out["final_n_contexts"] = m["final_n_contexts"]
out["true_kind_count"] = m["true_kind_count"]
out["distinct_individuals_attended"] = m["distinct_individuals_attended"]

mt = m["matching"]
out["purity"] = mt["learner"]["purity"]
out["ari"] = mt["learner"]["ari"]
out["kmeans_ari"] = mt["kmeans"]["ari"]

ci = m["context_inscope"]
out["context_inscope"] = ci
out["context_matching"] = m["context_matching"]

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

out["counts"] = m["counts"]
out["verdicts"] = m["verdicts"]

# phase-conditioned motion rows, final quarter
ph = m.get("prediction_final_quarter_phase_split", {})
chan = ph.get("by_channel_phase") or ph.get("channels") or ph
motion_rows = []
if isinstance(chan, dict):
    for key in sorted(chan.keys()):
        motion_rows.append((key, chan[key]))
out["phase_split_raw_keys"] = list(ph.keys()) if isinstance(ph, dict) else str(type(ph))

# window trend: contexts, candidates, throughput
trend = []
for r in rows:
    w = r.get("window")
    if w:
        trend.append({
            "ticks": w.get("ticks"),
            "new_concepts": w.get("new_concepts"),
            "new_contexts": w.get("new_contexts"),
            "n_concepts": w.get("n_concepts"),
            "n_contexts": w.get("n_contexts"),
            "purity": w.get("purity"),
            "ari": w.get("ari"),
            "ctx_rate": w.get("context_rate", w.get("ctx_rate")),
            "pred": w.get("pred_success"),
            "mean_cand": w.get("mean_candidates", w.get("mean_cand")),
            "max_cand": w.get("max_candidates", w.get("max_cand")),
        })
out["n_windows"] = len(trend)
out["trend_first"] = trend[0] if trend else None
out["trend_last"] = trend[-1] if trend else None
out["trend"] = trend

print(json.dumps(out, indent=1))
