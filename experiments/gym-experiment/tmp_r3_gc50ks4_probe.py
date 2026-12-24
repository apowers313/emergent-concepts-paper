# Round-3 probe for the gridcreatures 50k seed-4 run (run owner agent).
# Computes structured-summary fields not directly in report.md, plus the
# F1-A cure-criteria trajectories: context count stability, context ARI,
# context detector fires over time, context-tier bifurcation verdicts,
# p_new / p_new_ctx trajectory, light-channel learner vs persistence.
# Conventions follow R2-GC4-1 / tmp_r2_gc20k_s2_probe.py. ASCII only.
# Read-only over the run dir.

import json
import sys
from collections import defaultdict, Counter


def load_jsonl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def main(run_dir):
    events = load_jsonl(run_dir + "/events.jsonl")
    truth = load_jsonl(run_dir + "/truth.jsonl")
    timing = load_jsonl(run_dir + "/timing.jsonl")
    metrics = load_jsonl(run_dir + "/metrics.jsonl")

    cum = None
    for row in metrics:
        if row.get("window") == "cumulative":
            cum = row

    last_tick = 0
    for ev in events:
        t = ev.get("tick", 0)
        if t > last_tick:
            last_tick = t
    for row in truth:
        t = row.get("tick", 0)
        if t > last_tick:
            last_tick = t

    counts = Counter(ev["ev"] for ev in events)

    # distinct individuals attended (truth object_ids over tokens)
    individuals = set()
    for row in truth:
        for tok in row.get("tokens", []):
            individuals.add(tok["object_id"])

    # concept creations (novelty_won) in first/last 2000 observed ticks
    first_hi = min(2000, last_tick)
    last_lo = max(1, last_tick - 2000 + 1)
    cre_first = cre_last = 0
    for ev in events:
        if ev["ev"] == "novelty_won":
            t = ev["tick"]
            if 1 <= t <= first_hi:
                cre_first += 1
            if last_lo <= t <= last_tick:
                cre_last += 1

    # bold (L1+L2) share/success over resolved (confirmed|failed) channels,
    # rung joined via (emit tick + 1, chain_id)
    rung_of = {}
    for ev in events:
        if ev["ev"] == "prediction_emitted":
            rung_of[(ev["tick"] + 1, ev["chain_id"])] = ev["rung"]
    bold_conf = bold_fail = all_conf = all_fail = 0
    rung_resolved = defaultdict(lambda: [0, 0])
    for ev in events:
        if ev["ev"] != "prediction_resolved":
            continue
        rung = rung_of.get((ev["tick"], ev["chain_id"]))
        for ch in ev["channels"]:
            st = ch["status"]
            if st == "confirmed":
                all_conf += 1
                rung_resolved[rung][0] += 1
            elif st == "failed":
                all_fail += 1
                rung_resolved[rung][1] += 1
            else:
                continue
            if rung in ("L1", "L2"):
                if st == "confirmed":
                    bold_conf += 1
                else:
                    bold_fail += 1
    n_res = all_conf + all_fail
    bold_n = bold_conf + bold_fail

    # context-tier machinery: verdicts, fires falling, count stability
    ctx_verdicts = Counter()
    for ev in events:
        if ev["ev"] == "context_rearbitration":
            ctx_verdicts[ev.get("verdict", "?")] += 1
    nblocks = (last_tick + 4999) // 5000
    ctx_fires_5k = [0] * nblocks
    ctx_acq_5k = [0] * nblocks
    concept_fires_5k = [0] * nblocks
    for ev in events:
        if ev["ev"] == "context_monitor_fired":
            ctx_fires_5k[min((ev["tick"] - 1) // 5000, nblocks - 1)] += 1
        elif ev["ev"] == "context_acquired":
            ctx_acq_5k[min((ev["tick"] - 1) // 5000, nblocks - 1)] += 1
        elif ev["ev"] == "monitor_fired":
            concept_fires_5k[min((ev["tick"] - 1) // 5000, nblocks - 1)] += 1

    # n_contexts / n_concepts / p_new trajectory sampled from tick_summary
    traj = []
    want = set(range(5000, last_tick + 1, 5000))
    want.add(last_tick)
    for ev in events:
        if ev["ev"] == "tick_summary" and ev["tick"] in want:
            traj.append({"tick": ev["tick"],
                         "n_concepts": ev.get("n_concepts"),
                         "n_contexts": ev.get("n_contexts"),
                         "p_new": round(ev.get("p_new", -1), 3),
                         "p_new_ctx": round(ev.get("p_new_ctx", -1), 3)})

    # effective contexts: distinct contexts committed in context_matched,
    # overall and in the last quarter
    ctx_used = Counter()
    ctx_used_lastq = Counter()
    q_lo = last_tick - last_tick // 4
    for ev in events:
        if ev["ev"] == "context_matched":
            cid = ev.get("context_id")
            ctx_used[cid] += 1
            if ev["tick"] > q_lo:
                ctx_used_lastq[cid] += 1

    # per-channel final-quarter learner vs persistence from cumulative row
    chan_rows = []
    if cum:
        per = cum["baselines"]["persistence"]["per_channel"]
        learner = cum["prediction_final_quarter"]["by_type"]
        for name in sorted(per):
            p = per[name]
            l = learner.get(name)
            chan_rows.append({
                "channel": name,
                "moving": p["moving"],
                "learner_final_qtr": round(l["success"], 3) if l else None,
                "persistence_final_qtr": round(p["success_final_quarter"], 3),
            })

    out = {
        "last_observed_tick": last_tick,
        "event_counts": dict(sorted(counts.items())),
        "distinct_individuals": len(individuals),
        "distinct_individuals_attended_analysis":
            cum.get("distinct_individuals_attended") if cum else None,
        "creation_first_2k": cre_first,
        "creation_last_2k": cre_last,
        "bold_pred_share": round(bold_n / n_res, 4) if n_res else None,
        "bold_pred_success":
            round(bold_conf / bold_n, 4) if bold_n else None,
        "resolved_by_rung": {str(k): {"n": v[0] + v[1],
                                      "success": round(v[0] / (v[0] + v[1]), 4)}
                             for k, v in sorted(rung_resolved.items(),
                                                key=lambda kv: str(kv[0]))},
        "monitor_fired_concept": counts.get("monitor_fired", 0),
        "monitor_fired_context": counts.get("context_monitor_fired", 0),
        "concept_fires_by_5k": concept_fires_5k,
        "context_fires_by_5k": ctx_fires_5k,
        "context_acquired_by_5k": ctx_acq_5k,
        "context_verdicts": dict(ctx_verdicts),
        "context_bifurcations": ctx_verdicts.get("bifurcate", 0),
        "bifurcations_concept": counts.get("bifurcation", 0),
        "rearbitrations_concept": counts.get("rearbitration", 0),
        "merges": counts.get("merge", 0),
        "contexts_acquired_total": counts.get("context_acquired", 0),
        "contexts_ever_matched": len(ctx_used),
        "contexts_matched_last_quarter": len(ctx_used_lastq),
        "context_share_last_quarter":
            {str(k): round(v / sum(ctx_used_lastq.values()), 3)
             for k, v in ctx_used_lastq.most_common(8)},
        "trajectory_5k": traj,
        "per_channel_final_quarter": chan_rows,
        "ticks_per_sec_first_window":
            timing[0]["ticks_per_sec"] if timing else None,
        "ticks_per_sec_last_window":
            timing[-1]["ticks_per_sec"] if timing else None,
        "wall_seconds_sum_windows":
            round(sum(w["seconds"] for w in timing), 1),
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"))
