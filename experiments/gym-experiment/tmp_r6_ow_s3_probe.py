# Round-6 run-owner probe for r6-objectworld-s3 (headline as-written run).
# Reads metrics.jsonl / timing.jsonl / ontology.json / events.jsonl and prints
# the structured-summary numbers plus the context-accumulation trajectory and
# its cost (candidates scored, throughput), per the round-6 brief.
# ASCII only. Read-only.

import json
import sys

RUN = sys.argv[1] if len(sys.argv) > 1 else (
    "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/"
    "runs/r6-objectworld-s3")

rows = [json.loads(l) for l in open(RUN + "/metrics.jsonl")]
cum = [r for r in rows if r.get("window") == "cumulative"][-1]
wins = [r for r in rows if r.get("window") != "cumulative"]

print("=== headline numbers ===")
print("ticks:", cum["ticks"], "of", cum["configured_ticks"],
      "coverage_complete:", cum["coverage_complete"])
m = cum["matching"]
print("concepts final:", cum["final_n_concepts"],
      "contexts final:", cum["final_n_contexts"],
      "distinct individuals:", cum["distinct_individuals_attended"],
      "true kinds:", cum["true_kind_count"])
print("matching: n=%d purity=%.4f inv_purity=%.4f ari=%.4f clusters=%d" %
      (m["n"], m["purity"], m["inverse_purity"], m["ari"], m["n_clusters"]))
km = cum["baselines"]["appearance_only"]["kmeans"]
print("kmeans baseline: purity=%.4f ari=%.4f" % (km["purity"], km["ari"]))
ci = cum["context_inscope"]
cm = cum["context_matching"]
print("context: purity_resolved=%.4f eff_contexts=%d ari_vs_types=%.4f "
      "rate=%.4f" % (ci["purity_resolved"], ci["n_effective_contexts"],
                     ci["ari_vs_types_descriptive"], cm["rate"]))
pf = cum["prediction_final_quarter"]
if pf.get("n_scored"):
    print("prediction final quarter: n=%d success=%.4f expired_frac=%.4f" %
          (pf["n_scored"], pf["success"], pf["expired_fraction"]))
    br = pf["by_rung"]
    n_scored = pf["n_scored"]
    n_bold = br.get("L1", {}).get("n", 0)
    s_bold = br.get("L1", {}).get("success", float("nan"))
    print("bold (L1) final quarter: n=%d share=%.4f success=%.4f" %
          (n_bold, n_bold / max(1, n_scored), s_bold))
    print("by_rung FQ:", json.dumps(br))
else:
    print("prediction final quarter: UNOBSERVED (configured-span quarter; "
          "see tmp_r6_ow_s3_lastq.py for observed-span quarter)")
p = cum["prediction"]
print("prediction cumulative: n=%d success=%.4f by_rung=%s" %
      (p["n_scored"], p["success"], json.dumps(p["by_rung"])))
c = cum["counts"]
print("counts:", json.dumps(c))

print()
print("=== verdict lines ===")
for v in cum["verdicts"]:
    print(" -", v)

print()
print("=== context accumulation trajectory (per 1000-tick window) ===")
print("win tick_hi n_ctx ctx_birth n_con con_birth p_new  ari    "
      "mean_cand max_cand t/s")
try:
    timing = {json.loads(l)["window_end_tick"]: json.loads(l)
              for l in open(RUN + "/timing.jsonl")}
except Exception:
    timing = {}
for w in wins:
    t = timing.get(w["tick_hi"], {})
    mc = w.get("mean_candidates_scored")
    xc = w.get("max_candidates_scored")
    print("%3d %7d %5d %9d %5d %9d %.3f %6.3f %9s %8s %s" %
          (w["window"], w["tick_hi"], w["n_contexts"],
           w["context_creation"], w["n_concepts"], w["concept_creation"],
           w.get("p_new", float("nan")),
           w["matching"]["ari"] if w["matching"].get("ari") is not None
           else float("nan"),
           ("%.1f" % mc) if mc is not None else "-",
           str(xc) if xc is not None else "-",
           ("%.2f" % t["ticks_per_sec"]) if t else "-"))

print()
print("=== phase-conditioned motion rows (final quarter) ===")
pps = cum.get("prediction_final_quarter_phase_split", {})
motion = ("pos_x", "pos_y", "speed", "heading_cos", "heading_sin")
bcp = pps.get("by_channel_phase", {})
for ch in motion:
    if ch in bcp:
        parts = []
        for ph in sorted(bcp[ch]):
            d = bcp[ch][ph]
            parts.append("%s n=%d s=%.3f" % (ph, d["n"], d["success"]))
        print("channel %-11s | %s" % (ch, " | ".join(parts)))
print("-- per kind x phase (motion channels pooled) --")
bkpc = pps.get("by_kind_phase_channel", {})
for kind in sorted(bkpc):
    for ph in sorted(bkpc[kind]):
        n = conf = 0
        for ch, d in bkpc[kind][ph].items():
            if ch in motion:
                n += d["n"]
                conf += d["confirmed"]
        if n:
            print("kind %-10s phase %-8s motion n=%4d success=%.3f" %
                  (kind, ph, n, conf / n))
print("n_unjoined:", pps.get("n_unjoined"))

print()
print("=== context tier detail (ontology dump) ===")
onto = json.load(open(RUN + "/ontology.json"))
ctxs = onto.get("contexts", {})
print("contexts in dump (live):", len(ctxs))
# events: context commit share per context over last quarter
lo = cum["ticks"] * 3 // 4
share = {}
births = []
merges = 0
for line in open(RUN + "/events.jsonl"):
    ev = json.loads(line)
    if ev.get("ev") == "context_acquired":
        births.append(ev["tick"])
    elif ev.get("ev") == "context_merge":
        merges += 1
    elif ev.get("ev") == "context_matched" and ev["tick"] > lo:
        share[ev["context_id"]] = share.get(ev["context_id"], 0) + 1
tot = sum(share.values())
top = sorted(share.items(), key=lambda kv: -kv[1])[:10]
print("context births total:", len(births), "context merges:", merges)
print("last-quarter matched-context commit share (top 10 of %d):" %
      len(share))
for cid, n in top:
    print("  ctx %4d  n=%5d  share=%.3f" % (cid, n, n / max(1, tot)))
q = cum["ticks"] // 4
qb = [0, 0, 0, 0]
for t in births:
    qb[min(3, (t - 1) // max(1, q))] += 1
print("context births by quarter:", qb)
