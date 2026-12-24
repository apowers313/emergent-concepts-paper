# Round 7 TF-7 attribution probe: r7-gc-50k-s4-solo (GC 50k seed 4,
# as-written, SOLO box). Reporting only. Joins the new per-window
# structure-mass rows (timing.jsonl, R7-TF7-1) with per-window matching
# candidates (metrics.jsonl) and the round-6 contended twin
# (r6-gridcreatures-s4) to attribute the wall-cost decay:
# architecture (cumulative structure mass) vs box contention.
# ASCII only.

import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(HERE, "runs", "r7-gc-50k-s4-solo")
R6 = os.path.join(HERE, "runs", "r6-gridcreatures-s4")


def load_jsonl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def pearson(xs, ys):
    n = len(xs)
    if n < 3:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return None
    return sxy / math.sqrt(sxx * syy)


def linfit(xs, ys):
    """OLS slope/intercept/R^2 for y ~ a + b x."""
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else None
    return a, b, r2


def main():
    timing = load_jsonl(os.path.join(RUN, "timing.jsonl"))
    out = {"run": os.path.basename(RUN), "n_windows": len(timing)}

    ticks = [r["window_end_tick"] for r in timing]
    secs = [r["seconds"] for r in timing]
    tps = [r["ticks_per_sec"] for r in timing]
    out["total_wall_seconds"] = round(sum(secs), 1)
    out["tps_first_last_min"] = (tps[0], tps[-1], min(tps))

    # Full windowed table (per 1k): tick, tps, structure rows.
    out["windows"] = [
        {"tick": r["window_end_tick"], "tps": r["ticks_per_sec"],
         "sec": r["seconds"],
         "concepts": r.get("live_concepts"),
         "contexts": r.get("live_contexts"),
         "transforms": r.get("live_transforms"),
         "total_transforms": r.get("total_transforms"),
         "rel_nodes": r.get("relationship_nodes"),
         "timeline": r.get("timeline_entries")}
        for r in timing]

    # Attribution fits: per-window seconds vs tick (linear per-window
    # cost growth == quadratic cumulative wall) and vs each structure
    # count. On a solo box, contention is absent by construction; the
    # question is WHICH mass the cost tracks.
    a, b, r2 = linfit(ticks, secs)
    out["sec_vs_tick"] = {"slope_per_1k_window": round(b * 1000, 4),
                          "intercept": round(a, 3), "r2": round(r2, 4)}
    for key in ("live_transforms", "timeline_entries",
                "relationship_nodes", "live_contexts", "live_concepts"):
        xs = [r.get(key) for r in timing]
        if any(x is None for x in xs):
            out["sec_vs_" + key] = None
            continue
        rho = pearson(xs, secs)
        aa, bb, rr = linfit(xs, secs)
        out["sec_vs_" + key] = {
            "pearson_r": round(rho, 4) if rho is not None else None,
            "slope_sec_per_unit": round(bb, 6),
            "r2": round(rr, 4) if rr is not None else None,
            "first_last": (xs[0], xs[-1])}

    # Candidates per window from metrics.jsonl (written by analysis).
    mpath = os.path.join(RUN, "metrics.jsonl")
    if os.path.exists(mpath):
        rows = load_jsonl(mpath)
        wins = [r for r in rows if "mean_candidates_scored" in r]
        cands = [r["mean_candidates_scored"] for r in wins]
        cands = [c for c in cands if c is not None]
        if cands:
            out["candidates_per_window"] = {
                "first": round(cands[0], 2), "last": round(cands[-1], 2),
                "min": round(min(cands), 2), "max": round(max(cands), 2),
                "mean": round(sum(cands) / len(cands), 2)}
            # windowed sample every 5
            out["candidates_sampled"] = [
                (w.get("window_end_tick", w.get("window", i)),
                 round(c, 1))
                for i, (w, c) in enumerate(zip(wins, cands))][::5]
            rho = pearson(cands, secs[:len(cands)])
            out["sec_vs_candidates_pearson"] = (
                round(rho, 4) if rho is not None else None)
        cum = rows[-1]
        out["cumulative_keys"] = {
            "structure_mass": cum.get("structure_mass"),
            "learner_cost": cum.get("learner_cost"),
            "verdicts": cum.get("verdicts"),
            "final_n_concepts": cum.get("final_n_concepts"),
            "final_n_contexts": cum.get("final_n_contexts"),
            "counts": cum.get("counts")}

    # Round-6 contended twin comparison (same gym/seed/ticks, r6 build,
    # 10-18 sibling runs): shape comparison of the tps decay.
    r6t = load_jsonl(os.path.join(R6, "timing.jsonl"))
    r6tps = [r["ticks_per_sec"] for r in r6t]
    out["r6_contended_twin"] = {
        "tps_first_last_min": (r6tps[0], r6tps[-1], min(r6tps)),
        "total_wall_seconds": round(sum(r["seconds"] for r in r6t), 1),
        "solo_over_r6_tps_ratio_by_window": [
            round(s / c, 2) for s, c in zip(tps, r6tps)][::5]}

    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
