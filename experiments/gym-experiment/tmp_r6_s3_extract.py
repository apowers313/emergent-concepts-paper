# Round 6 headline run extraction: gridcreatures 20k seed 3 (as-written).
# Pulls the structured-summary fields from the run's metrics.jsonl
# (cumulative record written by src.analysis). ASCII only. Throwaway.
import json
import sys

RUN = sys.argv[1]

rows = [json.loads(l) for l in open(RUN + "/metrics.jsonl")]
cum = rows[-1]
assert "verdicts" in cum, "last metrics row is not the cumulative record"

m = cum["matching"]
cm = cum["context_matching"]
ci = cum.get("context_inscope", {})
pf = cum["prediction_final_quarter"]
counts = cum["counts"]
base = cum["baselines"]["appearance_only"]

# bold = rungs L1+L2 over scored channels, final quarter (prior-round
# convention, IC record lines 1573-1574 / 2282 / 2344).
br = pf.get("by_rung", {})
bold_n = sum(v["n"] for r, v in br.items() if r in ("L1", "L2"))
bold_conf = sum(round(v["n"] * v["success"]) for r, v in br.items()
                if r in ("L1", "L2") and v["success"] is not None)
tot_n = sum(v["n"] for v in br.values())
bold_share = bold_n / tot_n if tot_n else None
bold_succ = bold_conf / bold_n if bold_n else None

out = {
    "run_dir": RUN,
    "completed_ticks": cum["observed_last_tick"],
    "configured_ticks": cum["configured_ticks"],
    "coverage_complete": cum["coverage_complete"],
    "concept_count": cum["final_n_concepts"],
    "context_count": cum["final_n_contexts"],
    "purity": m["purity"],
    "inverse_purity": m["inverse_purity"],
    "ari": m["ari"],
    "kmeans_baseline_ari": base["kmeans"]["ari"],
    "context_purity_matchrate": cm["rate"],
    "context_inscope_purity": ci.get("purity_resolved"),
    "context_ari_vs_types": ci.get("ari_vs_types_descriptive"),
    "pred_success_last_quarter": pf["success"],
    "pred_n_scored_fq": pf["n_scored"],
    "bold_pred_share": bold_share,
    "bold_pred_success": bold_succ,
    "by_rung_fq": br,
    "monitor_fired": counts["monitor_fired"],
    "context_monitor_fired": counts["context_monitor_fired"],
    "bifurcations": counts["bifurcation"],
    "merges": counts["merge"],
    "context_merges": counts["context_merge"],
    "novelty_won": counts["novelty_won"],
    "context_acquired": counts["context_acquired"],
    "distinct_individuals": cum["distinct_individuals_attended"],
    "true_kind_count": cum["true_kind_count"],
    "verdicts": cum["verdicts"],
}
print(json.dumps(out, indent=1))

# Phase-conditioned rows, final quarter (directive 6): per-channel x
# phase, then per-kind x phase for the motion channel(s).
ps = cum["prediction_final_quarter_phase_split"]
print("\n== by_channel_phase (final quarter) ==")
for ch, phases in sorted(ps["by_channel_phase"].items()):
    for ph, d in sorted(phases.items()):
        print("  %-8s %-6s n=%-5d success=%s" % (ch, ph, d["n"],
              ("%.3f" % d["success"]) if d["success"] is not None else "n/a"))
print("n_unjoined:", ps["n_unjoined"])
print("\n== by_kind_phase_channel (final quarter) ==")
for kind, phases in sorted(ps["by_kind_phase_channel"].items()):
    for ph, chans in sorted(phases.items()):
        for ch, d in sorted(chans.items()):
            print("  %-10s %-6s %-8s n=%-5d success=%s" % (kind, ph, ch,
                  d["n"],
                  ("%.3f" % d["success"]) if d["success"] is not None
                  else "n/a"))

# Cumulative phase split too (for the night-loss quantification).
ps_c = cum["prediction_phase_split"]
print("\n== by_kind_phase_channel (cumulative) ==")
for kind, phases in sorted(ps_c["by_kind_phase_channel"].items()):
    for ph, chans in sorted(phases.items()):
        for ch, d in sorted(chans.items()):
            print("  %-10s %-6s %-8s n=%-5d success=%s" % (kind, ph, ch,
                  d["n"],
                  ("%.3f" % d["success"]) if d["success"] is not None
                  else "n/a"))

# Context birth trajectory per window + persistence-baseline rows.
wins = rows[:-1]
print("\ncontext_creation per window:",
      [w.get("context_creation") for w in wins])
print("concept_creation per window:",
      [w.get("concept_creation") for w in wins])
print("live contexts per window:", [w.get("n_contexts") for w in wins])
print("live concepts per window:", [w.get("n_concepts") for w in wins])
print("novelty_won per window:", [w.get("novelty_won") for w in wins])
print("context_monitor_fired per window:",
      [w.get("context_monitor_fired") for w in wins])
print("mean candidates scored per window:",
      [w.get("mean_candidates_scored") for w in wins])

pbase = cum["baselines"]["persistence"]
print("\nmoving channels:", pbase.get("moving_channels"))
print("persistence per_channel:")
for chan, v in sorted(pbase.get("per_channel", {}).items()):
    print("  %-8s %s" % (chan, json.dumps(v)))

