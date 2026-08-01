# Round-3 ObjectWorld 20k seed-2 structured-summary probe.
# Usage: python3 tmp_r3_ow20k_s2_summary.py runs/r3-ow-20k-s2
# Parses report.md (analysis must have been run first) plus raw JSONL
# for the fields the round-3 structured summary needs. ASCII only.

import json
import re
import sys
import os
import collections


def main(run_dir):
    out = {}

    # --- events.jsonl ---
    novelty_ticks = []
    ctx_rearb = collections.Counter()
    counts = collections.Counter()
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
        elif ev == "context_rearbitration":
            ctx_rearb[e.get("verdict")] += 1

    out["completed_ticks"] = last_tick
    out["creation_first_2k"] = sum(1 for t in novelty_ticks if t <= 2000)
    out["creation_last_2k"] = sum(
        1 for t in novelty_ticks if t > last_tick - 2000)
    out["novelty_won_total"] = counts["novelty_won"]
    out["monitor_fired"] = counts["monitor_fired"]
    out["bifurcations"] = counts["bifurcation"]
    out["merges"] = counts["merge"]
    out["context_monitor_fired"] = counts["context_monitor_fired"]
    out["context_acquired_total"] = counts["context_acquired"]
    out["context_rearb_verdicts"] = dict(ctx_rearb)
    out["context_bifurcations"] = ctx_rearb.get("bifurcate", 0)

    # novelty wins per 1k-tick window (creation trend)
    per_1k = collections.Counter()
    for t in novelty_ticks:
        per_1k[(t - 1) // 1000] += 1
    nwin = (last_tick + 999) // 1000
    out["novelty_per_1k"] = [per_1k.get(i, 0) for i in range(nwin)]
    ctx_per_1k = collections.Counter()
    for line in open(os.path.join(run_dir, "events.jsonl")):
        e = json.loads(line)
        if e.get("ev") == "context_acquired":
            ctx_per_1k[(e["tick"] - 1) // 1000] += 1
    out["context_acq_per_1k"] = [ctx_per_1k.get(i, 0) for i in range(nwin)]

    # --- timing.jsonl ---
    timing = [json.loads(l) for l in open(os.path.join(run_dir,
                                                       "timing.jsonl"))]
    out["wall_seconds"] = round(sum(t["seconds"] for t in timing), 1)
    out["ticks_per_sec_first_window"] = timing[0]["ticks_per_sec"]
    out["ticks_per_sec_last_window"] = timing[-1]["ticks_per_sec"]

    # --- metrics.jsonl ---
    p_new_traj = []
    n_concepts_traj = []
    n_contexts_traj = []
    cand_traj = []
    for line in open(os.path.join(run_dir, "metrics.jsonl")):
        d = json.loads(line)
        if d.get("window") == "cumulative":
            continue
        p_new_traj.append(d.get("p_new"))
        n_concepts_traj.append(d.get("n_concepts"))
        n_contexts_traj.append(d.get("n_contexts"))
        cand_traj.append(d.get("mean_candidates_scored"))
    out["p_new_trajectory"] = [round(p, 3) if p is not None else None
                               for p in p_new_traj]
    out["n_concepts_trajectory"] = n_concepts_traj
    out["n_contexts_trajectory"] = n_contexts_traj
    out["mean_candidates_trajectory"] = [
        round(c, 1) if c is not None else None for c in cand_traj]
    out["concept_count"] = n_concepts_traj[-1]
    out["context_count"] = n_contexts_traj[-1]

    # --- report.md ---
    rpt = open(os.path.join(run_dir, "report.md")).read()
    out["verdict_lines"] = [l.strip("- ").strip() for l in rpt.splitlines()
                            if re.match(r"^- (COLLAPSE|FRAGMENTATION|"
                                        r"EXPLOSION|PREDICTION FAILURE|"
                                        r"UNUSABILITY|BASELINE NOT BEATEN)",
                                        l)]
    m = re.search(r"vs (\d+) distinct individuals attended", rpt)
    out["distinct_individuals"] = int(m.group(1)) if m else None

    # cumulative matching table
    m = re.search(r"\| purity \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", rpt)
    out["purity"] = float(m.group(1))
    m = re.search(r"\| ari \| ([\d.-]+) \| ([\d.-]+) \| ([\d.-]+) \|", rpt)
    out["ari"] = float(m.group(1))
    out["kmeans_baseline_ari"] = float(m.group(2))
    out["nearest_centroid_ari"] = float(m.group(3))

    # context headline
    m = re.search(r"headline rate: ([\d.]+) over \d+ ticks "
                  r"\((\d+) contexts, ARI ([\d.-]+)\)", rpt)
    out["context_match_rate"] = float(m.group(1))
    out["context_matched_distinct"] = int(m.group(2))
    out["context_ari"] = float(m.group(3))

    # prediction
    m = re.search(r"final-quarter success ([\d.]+) over (\d+) scored", rpt)
    out["pred_success_last_quarter"] = float(m.group(1))
    m = re.search(r"cumulative success ([\d.]+) over (\d+) scored", rpt)
    out["pred_success_cumulative"] = float(m.group(1))
    total_scored_cum = int(m.group(2))

    # per-rung
    rungs = {r[0]: (float(r[1]), int(r[2])) for r in
             re.findall(r"(L\d) ([\d.]+) \(n=(\d+)\)", rpt)}
    bold_n = sum(n for k, (s, n) in rungs.items() if k in ("L1", "L2"))
    all_n = sum(n for k, (s, n) in rungs.items())
    bold_succ = (sum(s * n for k, (s, n) in rungs.items()
                     if k in ("L1", "L2")) / bold_n) if bold_n else 0.0
    out["rungs"] = {k: {"success": s, "n": n}
                    for k, (s, n) in sorted(rungs.items())}
    out["bold_pred_share"] = round(bold_n / all_n, 4) if all_n else 0.0
    out["bold_pred_success"] = round(bold_succ, 4)

    # per-channel table: channel | learner | persistence | moving | waiver
    wins, losses, ties, unresolved = [], [], [], []
    for mm in re.finditer(r"\| (\w+) \| (n/a|[\d.]+) \| ([\d.]+) \| "
                          r"(yes|no) \|", rpt):
        ch, lr, pb, moving = mm.group(1), mm.group(2), mm.group(3), \
            mm.group(4)
        if moving != "yes":
            continue
        if lr == "n/a":
            unresolved.append(ch)
            continue
        lrf, pbf = float(lr), float(pb)
        if lrf > pbf:
            wins.append("%s %.3f>%.3f" % (ch, lrf, pbf))
        elif lrf < pbf:
            losses.append("%s %.3f<%.3f" % (ch, lrf, pbf))
        else:
            ties.append("%s %.3f" % (ch, lrf))
    out["channels_win"] = wins
    out["channels_lose"] = losses
    out["channels_tie"] = ties
    out["channels_unresolved"] = unresolved

    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
