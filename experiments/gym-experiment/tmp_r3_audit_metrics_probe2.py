# Round-3 metrics-audit probe (adversarial auditor, metrics lens).
# Re-derives F1-A cure-criteria trajectories and localization numbers
# from run artifacts. One pass per run; ASCII output only.
import json, os, sys
from collections import Counter, defaultdict

BASE = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs"
RUNS = [
    ("ow-s1", "r3-objectworld-s1-t20000", 20000),
    ("ow-s2", "r3-ow-20k-s2", 20000),          # events-only (no metrics.jsonl)
    ("ow-s3", "r3-ow-20k-s3", 20000),
    ("gc-s1", "r3-gridcreatures-s1", 20000),
    ("gc-s2", "gridcreatures-s2-t20000-20260801-074238", 20000),
    ("gc-s3", "r3-gc-20k-s3", 20000),
    ("gc-s4", "r3-gc-50k-s4", 50000),
]

out = {}
for tag, d, ticks in RUNS:
    rd = os.path.join(BASE, d)
    res = {"dir": d, "ticks": ticks}
    W = ticks // 1000
    # --- metrics.jsonl windowed series ---
    mpath = os.path.join(rd, "metrics.jsonl")
    if os.path.exists(mpath):
        ctx_ari, ctx_n_eff, n_ctx, ctx_create, cmf, pnew, cand, mon = [], [], [], [], [], [], [], []
        with open(mpath) as f:
            for line in f:
                m = json.loads(line)
                cm = m.get("context_matching", {})
                ctx_ari.append(round(cm.get("ari", float("nan")), 3))
                ctx_n_eff.append(cm.get("n_contexts"))
                n_ctx.append(m.get("n_contexts"))
                ctx_create.append(m.get("context_creation"))
                cmf.append(m.get("context_monitor_fired"))
                pnew.append(round(m.get("p_new", float("nan")), 3))
                cand.append(round(m.get("mean_candidates_scored", float("nan")), 1))
                mon.append(m.get("monitor_fired"))
        res["ctx_ari_windows"] = ctx_ari
        res["ctx_eff_windows"] = ctx_n_eff
        res["n_contexts_windows"] = n_ctx
        res["context_creation_windows"] = ctx_create
        res["context_monitor_fired_windows"] = cmf
        res["p_new_windows"] = pnew
        res["mean_candidates_windows"] = cand
        res["monitor_fired_windows"] = mon
    # --- timing.jsonl ---
    tpath = os.path.join(rd, "timing.jsonl")
    if os.path.exists(tpath):
        tps, secs = [], 0.0
        with open(tpath) as f:
            for line in f:
                t = json.loads(line)
                tps.append(t["ticks_per_sec"])
                secs += t["seconds"]
        res["tps_first"], res["tps_last"], res["wall_seconds"] = tps[0], tps[-1], round(secs, 1)
        res["last_window_end"] = None
    # --- events.jsonl single pass ---
    epath = os.path.join(rd, "events.jsonl")
    nov = 0
    ctx_acq_ticks = []
    cmf_ticks = []
    rearb = Counter()
    ctx_rearb = Counter()
    committed_ctx_lastq = set()
    committed_ctx_all = set()
    indiv = set()
    merges = 0
    monitor_fired = 0
    lastq_lo = ticks - ticks // 4
    last_tick = 0
    with open(epath) as f:
        for line in f:
            e = json.loads(line)
            ev = e.get("ev")
            tk = e.get("tick", 0)
            if tk > last_tick:
                last_tick = tk
            if ev == "novelty_won":
                nov += 1
            elif ev == "context_acquired":
                ctx_acq_ticks.append(tk)
            elif ev == "context_monitor_fired":
                cmf_ticks.append(tk)
            elif ev == "context_rearbitration":
                ctx_rearb[e.get("verdict")] += 1
            elif ev == "rearbitration":
                rearb[e.get("verdict")] += 1
            elif ev == "context_matched":
                cid = e.get("context_id", e.get("context"))
                committed_ctx_all.add(cid)
                if tk > lastq_lo:
                    committed_ctx_lastq.add(cid)
            elif ev == "merge":
                merges += 1
            elif ev == "monitor_fired":
                monitor_fired += 1
    res["last_event_tick"] = last_tick
    res["novelty_won"] = nov
    res["merges"] = merges
    res["concept_monitor_fired"] = monitor_fired
    res["context_acquired_total"] = len(ctx_acq_ticks)
    # context acquisitions per quarter
    q = ticks // 4
    res["ctx_acq_by_quarter"] = [sum(1 for t in ctx_acq_ticks if lo < t <= lo + q)
                                 for lo in range(0, ticks, q)]
    # context detector fires per quarter
    res["ctx_fires_by_quarter"] = [sum(1 for t in cmf_ticks if lo < t <= lo + q)
                                   for lo in range(0, ticks, q)]
    res["ctx_fires_total"] = len(cmf_ticks)
    res["ctx_rearb_verdicts"] = dict(ctx_rearb)
    res["concept_rearb_verdicts"] = dict(rearb)
    res["effective_contexts_last_quarter"] = len(committed_ctx_lastq)
    res["effective_contexts_all"] = len(committed_ctx_all)
    out[tag] = res

print(json.dumps(out, indent=1))
