# Round-3 extraction probe for runs/r3-ow-20k-s3 (objectworld, 20k, seed 3).
# Reads metrics.jsonl / timing.jsonl / events.jsonl / report.md and prints a
# JSON blob with everything the structured summary needs. Read-only.
import json
import os
import re
import sys

RUN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "runs", "r3-ow-20k-s3")

out = {"run_dir": RUN}

# ---- config ----
with open(os.path.join(RUN, "config.json")) as f:
    cfg = json.load(f)
out["config"] = cfg

# ---- metrics.jsonl ----
windows = []
summary = None
with open(os.path.join(RUN, "metrics.jsonl")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if "tick_hi" in rec:
            windows.append(rec)
        else:
            summary = rec
out["n_windows"] = len(windows)
if summary is not None:
    out["summary"] = {
        "observed_last_tick": summary.get("observed_last_tick"),
        "configured_ticks": summary.get("configured_ticks"),
        "coverage_complete": summary.get("coverage_complete"),
        "distinct_individuals_attended":
            summary.get("distinct_individuals_attended"),
        "final_n_concepts": summary.get("final_n_concepts"),
        "final_n_contexts": summary.get("final_n_contexts"),
        "late_context_rematch_rate":
            summary.get("late_context_rematch_rate"),
        "cum_matching": summary.get("matching"),
        "cum_context_matching": summary.get("context_matching"),
        "baseline_keys": sorted((summary.get("baselines") or {}).keys()),
        "baselines": summary.get("baselines"),
    }
if windows:
    last = windows[-1]
    out["completed_tick_hi"] = last["tick_hi"]
    out["concept_count"] = last["n_concepts"]
    out["context_count"] = last["n_contexts"]
    out["p_new_trajectory"] = [round(w["p_new"], 3) for w in windows]
    out["concept_creation_per_window"] = [w["concept_creation"] for w in windows]
    out["context_creation_per_window"] = [w["context_creation"] for w in windows]
    out["n_concepts_per_window"] = [w["n_concepts"] for w in windows]
    out["n_contexts_per_window"] = [w["n_contexts"] for w in windows]
    out["window_ari"] = [round(w["matching"]["ari"], 3) for w in windows]
    out["window_purity"] = [round(w["matching"]["purity"], 3) for w in windows]
    out["window_ctx_rate"] = [round(w["context_matching"]["rate"], 3)
                              for w in windows]
    out["window_ctx_ari"] = [round(w["context_matching"]["ari"], 3)
                             for w in windows]
    out["creation_first_2k"] = sum(w["concept_creation"] for w in windows
                                   if w["tick_hi"] <= 2000)
    tick_end = last["tick_hi"]
    out["creation_last_2k"] = sum(w["concept_creation"] for w in windows
                                  if w["tick_lo"] > tick_end - 2000)
    out["mean_candidates_first_window"] = windows[0].get(
        "mean_candidates_scored")
    out["mean_candidates_last_window"] = last.get("mean_candidates_scored")
    # any keys present
    out["window_keys"] = sorted(windows[0].keys())

# ---- timing.jsonl ----
timing = []
tp = os.path.join(RUN, "timing.jsonl")
if os.path.exists(tp):
    with open(tp) as f:
        for line in f:
            line = line.strip()
            if line:
                timing.append(json.loads(line))
if timing:
    out["wall_seconds"] = round(sum(t["seconds"] for t in timing), 1)
    out["ticks_per_sec_first_window"] = timing[0]["ticks_per_sec"]
    out["ticks_per_sec_last_window"] = timing[-1]["ticks_per_sec"]
    out["tps_per_window"] = [t["ticks_per_sec"] for t in timing]

# ---- events.jsonl: counts, context bifurcations, distinct individuals ----
counts = {}
ctx_verdicts = {}
individuals = set()
last_event_tick = 0
with open(os.path.join(RUN, "events.jsonl")) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        ev = json.loads(line)
        tag = ev.get("ev")
        counts[tag] = counts.get(tag, 0) + 1
        t = ev.get("tick")
        if isinstance(t, int) and t > last_event_tick:
            last_event_tick = t
        if tag == "context_rearbitration":
            v = ev.get("verdict")
            ctx_verdicts[v] = ctx_verdicts.get(v, 0) + 1
        elif tag == "match_committed":
            ind = ev.get("true_individual", ev.get("individual",
                         ev.get("true_id")))
            if ind is not None:
                individuals.add(ind)
out["event_counts"] = counts
out["context_rearbitration_verdicts"] = ctx_verdicts
out["context_bifurcations"] = ctx_verdicts.get("bifurcate", 0)
out["last_event_tick"] = last_event_tick
out["distinct_individuals_from_commits"] = (len(individuals)
                                            if individuals else None)
out["monitor_fired"] = counts.get("monitor_fired", 0)
out["bifurcations"] = counts.get("bifurcation", 0)
out["merges"] = counts.get("merge", 0)
out["context_monitor_fired"] = counts.get("context_monitor_fired", 0)
out["novelty_won"] = counts.get("novelty_won", 0)
out["context_acquired"] = counts.get("context_acquired", 0)

# context monitor fires per quarter (falling-over-time check)
if windows:
    tick_end = windows[-1]["tick_hi"]
    q = max(1, tick_end // 4)
    fires_q = [0, 0, 0, 0]
    ctx_acq_q = [0, 0, 0, 0]
    with open(os.path.join(RUN, "events.jsonl")) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            ev = json.loads(line)
            tag = ev.get("ev")
            if tag in ("context_monitor_fired", "context_acquired"):
                t = ev.get("tick", 0)
                idx = min(3, (t - 1) // q)
                if tag == "context_monitor_fired":
                    fires_q[idx] += 1
                else:
                    ctx_acq_q[idx] += 1
    out["context_monitor_fires_by_quarter"] = fires_q
    out["context_acquired_by_quarter"] = ctx_acq_q

# ---- report.md ----
rp = os.path.join(RUN, "report.md")
if os.path.exists(rp):
    with open(rp) as f:
        rep = f.read()
    out["verdict_lines"] = [ln.strip("- ").strip() for ln in rep.splitlines()
                            if re.match(r"^- (COLLAPSE|FRAGMENTATION|EXPLOSION"
                                        r"|PREDICTION FAILURE|UNUSABILITY"
                                        r"|BASELINE NOT BEATEN):", ln)]
    m = re.search(r"final concepts (\d+) vs (\d+) distinct individuals "
                  r"attended \(ratio ([0-9.]+)\)", rep)
    if m:
        out["final_concepts_vs_individuals"] = {
            "concepts": int(m.group(1)), "individuals": int(m.group(2)),
            "ratio": float(m.group(3))}
    # cumulative matching table rows
    for name in ("purity", "inverse_purity", "ari"):
        m = re.search(r"\| " + name + r" \| ([0-9.]+) \| ([0-9.]+) \| "
                      r"([0-9.]+) \|", rep)
        if m:
            out["cum_" + name] = {"learner": float(m.group(1)),
                                  "kmeans": float(m.group(2)),
                                  "nearest_centroid": float(m.group(3))}
    m = re.search(r"headline rate: ([0-9.]+) over (\d+) ticks \((\d+) "
                  r"contexts, ARI ([0-9.-]+)\)", rep)
    if m:
        out["context_headline"] = {"rate": float(m.group(1)),
                                   "ticks": int(m.group(2)),
                                   "contexts_matched": int(m.group(3)),
                                   "ari": float(m.group(4))}
    m = re.search(r"final-quarter success ([0-9.]+) over (\d+)", rep)
    if m:
        out["pred_success_last_quarter"] = float(m.group(1))
    m = re.search(r"cumulative success ([0-9.]+) over (\d+)", rep)
    if m:
        out["pred_success_cumulative"] = float(m.group(1))
    m = re.search(r"Per rung \(cumulative\): (.*)", rep)
    if m:
        rungs = {}
        for rm in re.finditer(r"(L\d) ([0-9.]+) \(n=(\d+)\)", m.group(1)):
            rungs[rm.group(1)] = {"success": float(rm.group(2)),
                                  "n": int(rm.group(3))}
        out["rungs"] = rungs
        bold_n = sum(v["n"] for k, v in rungs.items() if k in ("L1", "L2"))
        tot_n = sum(v["n"] for v in rungs.values())
        if tot_n:
            out["bold_pred_share"] = round(bold_n / tot_n, 4)
        if bold_n:
            out["bold_pred_success"] = round(
                sum(v["success"] * v["n"] for k, v in rungs.items()
                    if k in ("L1", "L2")) / bold_n, 4)
    # per-channel table (learner vs persistence, final quarter)
    chan = {}
    for cm in re.finditer(r"\| (\w+) \| (n/a|[0-9.]+) \| (n/a|[0-9.]+) \| "
                          r"(yes|no) \| ", rep):
        name, lrn, per, moving = cm.groups()
        chan[name] = {"learner": None if lrn == "n/a" else float(lrn),
                      "persistence": None if per == "n/a" else float(per),
                      "moving": moving == "yes"}
    out["per_channel_final_qtr"] = chan
    win = [c for c, v in chan.items() if v["moving"] and v["learner"]
           is not None and v["persistence"] is not None
           and v["learner"] > v["persistence"]]
    lose = [c for c, v in chan.items() if v["moving"] and v["learner"]
            is not None and v["persistence"] is not None
            and v["learner"] < v["persistence"]]
    tie = [c for c, v in chan.items() if v["moving"] and v["learner"]
           is not None and v["persistence"] is not None
           and v["learner"] == v["persistence"]]
    unresolved = [c for c, v in chan.items() if v["moving"]
                  and (v["learner"] is None or v["persistence"] is None)]
    out["channels_win"] = sorted(win)
    out["channels_lose"] = sorted(lose)
    out["channels_tie"] = sorted(tie)
    out["channels_unresolved"] = sorted(unresolved)

print(json.dumps(out, indent=2))
