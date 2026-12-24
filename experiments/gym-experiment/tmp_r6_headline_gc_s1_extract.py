# Round 6 headline run extraction: r6-gridcreatures-s1 (GC 20k seed 1,
# --config as-written). Pulls the structured-summary numbers from
# metrics.jsonl + events.jsonl. ASCII only. Throwaway probe.
import json
import sys

RUN = "runs/r6-gridcreatures-s1"

rows = [json.loads(l) for l in open(RUN + "/metrics.jsonl")]
cums = [r for r in rows if r.get("window") == "cumulative"]
c = cums[-1]

print("observed_last_tick", c["observed_last_tick"])
print("coverage_complete", c["coverage_complete"])
print("final_n_concepts", c["final_n_concepts"])
print("final_n_contexts", c["final_n_contexts"])
print("true_kind_count", c["true_kind_count"])
print("distinct_individuals", c["distinct_individuals_attended"])

m = c["matching"]
print("matching_purity", round(m["purity"], 4), "inverse", round(m["inverse_purity"], 4),
      "ari", round(m["ari"], 4), "n_clusters", m["n_clusters"], "n_classes", m["n_classes"])
km = c["baselines"]["appearance_only"].get("kmeans", {})
print("kmeans_ari", round(km.get("ari", float("nan")), 4), "kmeans_purity",
      round(km.get("purity", float("nan")), 4))

ci = c["context_inscope"]
print("context_inscope_purity", round(ci["purity_resolved"], 4),
      "n_eff_contexts", ci["n_effective_contexts"], "n_labels", ci["n_labels"],
      "ari_vs_types_descr", round(ci["ari_vs_types_descriptive"], 4),
      "rematch", round(ci["rematch_consistency"], 4))
cm = c["context_matching"]
print("context_matching", json.dumps({k: (round(v, 4) if isinstance(v, float) else v)
                                      for k, v in cm.items()})[:300])

pf = c["prediction_final_quarter"]
print("pred_fq_success", round(pf["success"], 4), "n_scored", pf["n_scored"],
      "n_expired", pf["n_expired"])
br = pf.get("by_rung", {})
tot = sum(v["n"] for v in br.values())
bold_n = sum(br[r]["n"] for r in ("L1", "L2") if r in br)
bold_conf = sum(br[r]["n"] * br[r]["success"] for r in ("L1", "L2") if r in br)
print("by_rung", json.dumps({k: {"n": v["n"], "s": round(v["success"], 4)}
                             for k, v in sorted(br.items())}))
print("bold_share", round(bold_n / tot, 4) if tot else None,
      "bold_success", round(bold_conf / bold_n, 4) if bold_n else None)

# phase-conditioned per-kind motion rows (final quarter), directive 6
ph = c["prediction_final_quarter_phase_split"]
bk = ph.get("by_kind_phase_channel", {})
print("phase_unjoined", ph.get("n_unjoined"))
print("--- per-kind x phase, speed channel (final quarter) ---")
for kind in sorted(bk):
    for phase in sorted(bk[kind]):
        ch = bk[kind][phase].get("speed")
        if ch:
            print("KIND {} {} speed: n {} success {}".format(
                kind, phase, ch["n"], round(ch["success"], 4)))
print("--- per-channel x phase (final quarter) ---")
for chan, phases in sorted(ph.get("by_channel_phase", {}).items()):
    for phase, v in sorted(phases.items()):
        print("CHAN {} {}: n {} success {}".format(
            chan, phase, v["n"], round(v["success"], 4)))

cnt = c["counts"]
print("counts", json.dumps(cnt))

print("--- verdicts ---")
for v in c["verdicts"]:
    print(v)

# creation trend per 1k window
wins = [r for r in rows if r.get("window") != "cumulative"]
print("concept_creation_per_window", [w["concept_creation"] for w in wins])
print("context_creation_per_window", [w["context_creation"] for w in wins])
print("n_concepts_per_window", [w["n_concepts"] for w in wins])
print("n_contexts_per_window", [w["n_contexts"] for w in wins])
print("monitor_fires_per_window", [w["monitor_fired"] for w in wins])
print("ctx_monitor_fires_per_window", [w["context_monitor_fired"] for w in wins])
print("merges_per_window", [w["merge"] for w in wins])
print("mean_candidates_per_window", [round(w["mean_candidates_scored"], 1) for w in wins])
print("window_pred_success", [
    (round(w["prediction"]["success"], 3) if w["prediction"].get("success") is not None
     else None) for w in wins])
