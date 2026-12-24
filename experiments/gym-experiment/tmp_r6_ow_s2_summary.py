# Round-6 headline ObjectWorld structured-summary probe (as-written config).
# Usage: python3 tmp_r6_ow_s2_summary.py runs/r6-objectworld-s2
# Reads metrics.jsonl (cumulative row; analysis must have been run first),
# events.jsonl, timing.jsonl, and report.md. ASCII only. Adapted from
# tmp_r3_ow20k_s2_summary.py, switched to metrics.jsonl-first extraction
# (R6 fields: in-scope context purity, phase-conditioned night motion rows,
# bold share from cumulative by_rung).

import collections
import json
import os
import re
import sys

MOTION_CHANNELS = ("pos_x", "pos_y", "heading_cos", "heading_sin")


def _observed_last_quarter(run_dir, last_tick):
    """Truncation fallback (recorded choice): the analysis pins the
    prediction 'final quarter' to the CONFIGURED span, so a truncated
    run has n_scored = 0 there. Recompute the same aggregates over the
    OBSERVED last quarter (tick >= last_tick - last_tick//4, the same
    span the UNUSABILITY clause uses) with the analysis module's own
    functions -- same pairing, same expired exclusion, same phase
    tagging. Returns (agg, phase_split)."""
    from src import analysis as an
    config, events, truth = an._load_run(run_dir)
    sigma, _, _ = an._registry_maps(config)
    resolve = an._alias_resolver(events)
    matches = an._join_matches(events, truth, resolve)
    rows = an._prediction_rows(events, sigma)
    an._tag_phase_kind(rows, matches, truth)
    lo = last_tick - max(last_tick // 4, 1)
    sub = [r for r in rows if r["tick"] >= lo]
    return an._prediction_agg(sub), an._prediction_phase_split(sub)


def main(run_dir):
    out = {"run_dir": run_dir}

    config = json.load(open(os.path.join(run_dir, "config.json")))
    out["gym"] = config["gym_name"]
    out["seed"] = config["gym_seed"]
    out["config_mode"] = config.get("config_mode")

    # --- events.jsonl ---
    counts = collections.Counter()
    novelty_ticks = []
    ctx_ticks = []
    last_tick = 0
    for line in open(os.path.join(run_dir, "events.jsonl")):
        e = json.loads(line)
        ev = e.get("ev")
        counts[ev] += 1
        t = e.get("tick", 0)
        if isinstance(t, (int, float)) and t > last_tick:
            last_tick = int(t)
        if ev == "novelty_won":
            novelty_ticks.append(e["tick"])
        elif ev == "context_acquired":
            ctx_ticks.append(e["tick"])
    out["completed_ticks"] = last_tick
    out["monitor_fired"] = counts["monitor_fired"]
    out["context_monitor_fired"] = counts["context_monitor_fired"]
    out["bifurcations"] = counts["bifurcation"]
    out["merges"] = counts["merge"]
    out["context_merges"] = counts["context_merge"]
    out["context_rearbitrations"] = counts["context_rearbitration"]
    out["novelty_won_total"] = counts["novelty_won"]
    out["context_acquired_total"] = counts["context_acquired"]

    nwin = (last_tick + 999) // 1000
    per_1k = collections.Counter((t - 1) // 1000 for t in novelty_ticks)
    out["novelty_per_1k"] = [per_1k.get(i, 0) for i in range(nwin)]
    cper_1k = collections.Counter((t - 1) // 1000 for t in ctx_ticks)
    out["context_acq_per_1k"] = [cper_1k.get(i, 0) for i in range(nwin)]

    # --- timing.jsonl ---
    timing = [json.loads(l) for l in open(os.path.join(run_dir,
                                                       "timing.jsonl"))]
    out["wall_seconds"] = round(sum(t["seconds"] for t in timing), 1)
    out["ticks_per_sec_first_window"] = timing[0]["ticks_per_sec"]
    out["ticks_per_sec_last_window"] = timing[-1]["ticks_per_sec"]

    # --- metrics.jsonl ---
    cum = None
    n_concepts_traj = []
    n_contexts_traj = []
    cand_traj = []
    for line in open(os.path.join(run_dir, "metrics.jsonl")):
        d = json.loads(line)
        if d.get("window") == "cumulative":
            cum = d
            continue
        n_concepts_traj.append(d.get("n_concepts"))
        n_contexts_traj.append(d.get("n_contexts"))
        cand_traj.append(d.get("mean_candidates_scored"))
    out["n_concepts_trajectory"] = n_concepts_traj
    out["n_contexts_trajectory"] = n_contexts_traj
    out["mean_candidates_trajectory"] = [
        round(c, 1) if c is not None else None for c in cand_traj]
    out["concept_count"] = cum["final_n_concepts"]
    out["context_count"] = cum["final_n_contexts"]
    out["distinct_individuals"] = cum.get("distinct_individuals_attended")
    out["true_kind_count"] = cum.get("true_kind_count")

    out["purity"] = round(cum["matching"]["purity"], 4)
    out["ari"] = round(cum["matching"]["ari"], 4)
    base = cum["baselines"]["appearance_only"]
    out["kmeans_baseline_ari"] = round(base["kmeans"]["ari"], 4)

    ci = cum["context_inscope"]
    out["context_purity"] = (round(ci["purity_resolved"], 4)
                             if ci.get("purity_resolved") is not None
                             else None)
    out["context_effective"] = ci.get("n_effective_contexts")
    out["context_ari_vs_types_descriptive"] = ci.get(
        "ari_vs_types_descriptive")

    pf = cum["prediction_final_quarter"]
    ph = cum.get("prediction_final_quarter_phase_split") or {}
    if pf.get("success") is None:
        # Truncated run: configured final quarter unobserved.
        pf, ph = _observed_last_quarter(run_dir, last_tick)
        out["pred_quarter_note"] = (
            "configured final quarter unobserved (truncated run); "
            "recomputed over OBSERVED last quarter ticks %d-%d"
            % (last_tick - max(last_tick // 4, 1), last_tick))
    out["pred_success_last_quarter"] = round(pf["success"], 4)
    rungs = pf.get("by_rung", {})
    bold_n = sum(v["n"] for k, v in rungs.items() if k in ("L1", "L2"))
    all_n = sum(v["n"] for v in rungs.values())
    bold_c = sum(v["n"] * v["success"] for k, v in rungs.items()
                 if k in ("L1", "L2") and v["success"] is not None)
    out["rungs_final_quarter"] = rungs
    out["bold_pred_share"] = round(bold_n / all_n, 4) if all_n else 0.0
    out["bold_pred_success"] = round(bold_c / bold_n, 4) if bold_n else 0.0

    # --- phase-conditioned night motion rows (R6-T-2; final quarter) ---
    rows = []
    bkpc = ph.get("by_kind_phase_channel") or {}
    for kind in sorted(bkpc):
        for phase in sorted(bkpc[kind]):
            for chan in sorted(bkpc[kind][phase]):
                if chan not in MOTION_CHANNELS:
                    continue
                cell = bkpc[kind][phase][chan]
                if phase == "night":
                    rows.append("%s/%s/%s n=%d succ=%.3f" % (
                        kind, phase, chan, cell["n"], cell["success"]))
    # channel-level night rows as backstop/summary
    chrows = []
    bcp = ph.get("by_channel_phase") or {}
    for chan in MOTION_CHANNELS:
        cell = (bcp.get(chan) or {}).get("night")
        if cell:
            chrows.append("%s night n=%d succ=%.3f" % (
                chan, cell["n"], cell["success"]))
        # contrast: pooled non-night motion for the same channel
        other_n = sum(v["n"] for p, v in (bcp.get(chan) or {}).items()
                      if p != "night")
        other_c = sum(v["confirmed"] for p, v in (bcp.get(chan) or {}).items()
                      if p != "night")
        if other_n:
            chrows.append("%s non-night n=%d succ=%.3f" % (
                chan, other_n, other_c / other_n))
    out["night_motion_channel_rows"] = chrows
    out["night_motion_kind_rows"] = rows

    # --- report.md verdict lines ---
    rpt_path = os.path.join(run_dir, "report.md")
    verdicts = []
    if os.path.exists(rpt_path):
        rpt = open(rpt_path).read()
        verdicts = [l.strip("- ").strip() for l in rpt.splitlines()
                    if re.match(r"^- (COLLAPSE|FRAGMENTATION|EXPLOSION|"
                                r"PREDICTION|UNUSABILITY|BASELINE|"
                                r"CONTEXT IN-SCOPE)", l)]
    out["verdict_lines"] = verdicts

    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
