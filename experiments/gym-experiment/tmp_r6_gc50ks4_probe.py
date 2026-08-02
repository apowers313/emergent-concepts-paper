# Round 6 run-owner probe: r6-gridcreatures-s4 (GC 50k seed 4, as-written).
# Reporting only; derives the structured-summary fields from run artifacts.
# Conventions inherited from R3-GC4-2 / RO-GC3-3:
#   bold = rungs L1+L2 over scored channels (cumulative by_rung);
#   quarters from analysis prediction_first/final_quarter blocks.
# ASCII only.

import json
import os
import sys

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "runs", "r6-gridcreatures-s4")


def last_metrics_row(path):
    last = None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                last = line
    return json.loads(last)


def main():
    m = last_metrics_row(os.path.join(RUN, "metrics.jsonl"))
    cfg = json.load(open(os.path.join(RUN, "config.json")))

    out = {}
    out["config_mode"] = (cfg.get("config_mode"),
                          cfg.get("learner", {}).get("mode"))
    out["completed_ticks"] = m["observed_last_tick"]
    out["configured_ticks"] = m["configured_ticks"]
    out["concept_count"] = m["final_n_concepts"]
    out["context_count"] = m["final_n_contexts"]
    out["purity"] = m["matching"]["purity"]
    out["ari"] = m["matching"]["ari"]
    out["kmeans_ari"] = m["baselines"]["appearance_only"]["kmeans"]["ari"]
    out["context_purity"] = m["context_inscope"]["purity_resolved"]
    out["ctx_effective"] = m["context_inscope"]["n_effective_contexts"]
    out["ctx_labels"] = m["context_inscope"]["n_labels"]
    out["pred_success_cum"] = m["prediction"]["success"]
    out["pred_success_last_quarter"] = m["prediction_final_quarter"]["success"]
    out["pred_success_first_quarter"] = m["prediction_first_quarter"]["success"]

    rung = m["prediction"]["by_rung"]
    n_scored = m["prediction"]["n_scored"]
    bold_n = sum(rung[r]["n"] for r in ("L1", "L2") if r in rung)
    bold_c = sum(rung[r]["n"] * rung[r]["success"]
                 for r in ("L1", "L2") if r in rung)
    out["bold_pred_share"] = bold_n / n_scored if n_scored else 0.0
    out["bold_pred_success"] = bold_c / bold_n if bold_n else 0.0
    out["by_rung"] = {r: (rung[r]["n"], round(rung[r]["success"], 4))
                      for r in sorted(rung)}

    c = m["counts"]
    out["monitor_fired"] = c["monitor_fired"]
    out["context_monitor_fired"] = c["context_monitor_fired"]
    out["bifurcations"] = c["bifurcation"]
    out["merges"] = c["merge"]
    out["novelty_won"] = c["novelty_won"]
    out["context_acquired"] = c["context_acquired"]
    out["context_merge"] = c["context_merge"]
    out["rearbitration"] = c["rearbitration"]
    out["verdicts"] = m["verdicts"]

    # Phase-conditioned rows (directive 6): final-quarter per-channel and
    # per-kind x phase; motion channel = speed (the only per-tick motion
    # magnitude channel); tint/light listed as the other moving channels.
    ph = m.get("prediction_final_quarter_phase_split", {})
    out["phase_by_channel"] = {
        ch: {p: (v["n"], round(v["success"], 4))
             for p, v in phases.items()}
        for ch, phases in ph.get("by_channel_phase", {}).items()}
    out["phase_by_kind"] = {
        k: {p: {ch: (v["n"], round(v["success"], 4))
                for ch, v in chans.items()}
            for p, chans in phases.items()}
        for k, phases in ph.get("by_kind_phase_channel", {}).items()}

    # Persistence baseline final-quarter per channel, for the loss framing.
    per_ch = m["baselines"].get("persistence", {}).get("per_channel", {})
    out["persistence_final_quarter"] = {
        ch: round(v.get("success_final_quarter", float("nan")), 4)
        for ch, v in per_ch.items()} if per_ch else {}

    # Creation trend: novelty_won and context_acquired per 5k block.
    nov_blocks = {}
    ctx_blocks = {}
    cmf_blocks = {}
    with open(os.path.join(RUN, "events.jsonl")) as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            t = e.get("tick")
            if t is None:
                continue
            b = (t - 1) // 5000
            k = e.get("event")
            if k == "novelty_won":
                nov_blocks[b] = nov_blocks.get(b, 0) + 1
            elif k == "context_acquired":
                ctx_blocks[b] = ctx_blocks.get(b, 0) + 1
            elif k == "context_monitor_fired":
                cmf_blocks[b] = cmf_blocks.get(b, 0) + 1
    out["novelty_won_per_5k"] = [nov_blocks.get(i, 0) for i in range(10)]
    out["context_acquired_per_5k"] = [ctx_blocks.get(i, 0) for i in range(10)]
    out["context_monitor_fired_per_5k"] = [cmf_blocks.get(i, 0)
                                           for i in range(10)]

    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
