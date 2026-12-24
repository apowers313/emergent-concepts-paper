# Round-3 probe: structured summary numbers for runs/r3-gc-20k-s3
# (GC 20k seed 3, F1-A + BUG-6/7/9 build). Reads events.jsonl and
# timing.jsonl directly; report.md numbers are cross-checked by the
# calling agent, not trusted blindly. ASCII only.

import json
import os
import sys
from collections import Counter, defaultdict

RUN = sys.argv[1] if len(sys.argv) > 1 else "runs/r3-gc-20k-s3"

events_path = os.path.join(RUN, "events.jsonl")

novelty_ticks = []
ctx_acquired_ticks = []
ctx_fire_ticks = []
ctx_rearb = Counter()
ctx_bifurc_ticks = []
concept_rearb = Counter()
monitor_fired = 0
bifurcations = 0
merges = 0
last_tick = 0
n_concepts_final = 0
n_contexts_final = 0
p_new_by_tick = {}
p_new_ctx_by_tick = {}
ctx_count_by_tick = {}
concept_count_by_tick = {}

with open(events_path) as f:
    for line in f:
        ev = json.loads(line)
        t = ev.get("tick", 0)
        tag = ev.get("ev")
        if t > last_tick:
            last_tick = t
        if tag == "novelty_won":
            novelty_ticks.append(t)
        elif tag == "context_acquired":
            ctx_acquired_ticks.append(t)
        elif tag == "context_monitor_fired":
            ctx_fire_ticks.append(t)
        elif tag == "context_rearbitration":
            ctx_rearb[ev.get("verdict", "?")] += 1
            if ev.get("verdict") == "bifurcate":
                ctx_bifurc_ticks.append(t)
        elif tag == "monitor_fired":
            monitor_fired += 1
        elif tag == "rearbitration":
            concept_rearb[ev.get("verdict", "?")] += 1
            if ev.get("verdict") == "bifurcate":
                bifurcations += 1
        elif tag == "bifurcation":
            bifurcations += 1
        elif tag == "merge":
            merges += 1
        elif tag == "tick_summary":
            n_concepts_final = ev.get("n_concepts", n_concepts_final)
            n_contexts_final = ev.get("n_contexts", n_contexts_final)
            if t % 2000 == 0 or t == 1:
                p_new_by_tick[t] = ev.get("p_new")
                p_new_ctx_by_tick[t] = ev.get("p_new_ctx")
                ctx_count_by_tick[t] = ev.get("n_contexts")
                concept_count_by_tick[t] = ev.get("n_concepts")

first2k = sum(1 for t in novelty_ticks if t <= 2000)
last2k = sum(1 for t in novelty_ticks if t > last_tick - 2000)

# context count trajectory: n_contexts at each 2k boundary
# fires per quarter (falling test)
q = last_tick // 4


def per_quarter(ticks):
    return [sum(1 for t in ticks if q * i < t <= q * (i + 1))
            for i in range(4)]


timing = []
with open(os.path.join(RUN, "timing.jsonl")) as f:
    for line in f:
        timing.append(json.loads(line))

out = {
    "last_tick": last_tick,
    "novelty_won_total": len(novelty_ticks),
    "creation_first_2k": first2k,
    "creation_last_2k": last2k,
    "novelty_per_quarter": per_quarter(novelty_ticks),
    "concept_count_final": n_concepts_final,
    "context_count_final": n_contexts_final,
    "context_acquired_total": len(ctx_acquired_ticks),
    "context_acquired_ticks": ctx_acquired_ticks,
    "context_fires_total": len(ctx_fire_ticks),
    "context_fires_per_quarter": per_quarter(ctx_fire_ticks),
    "context_rearb_verdicts": dict(ctx_rearb),
    "context_bifurcations": len(ctx_bifurc_ticks),
    "context_bifurc_ticks": ctx_bifurc_ticks,
    "concept_rearb_verdicts": dict(concept_rearb),
    "monitor_fired": monitor_fired,
    "monitor_fires_per_quarter": None,
    "bifurcations": bifurcations,
    "merges": merges,
    "context_count_by_tick": ctx_count_by_tick,
    "concept_count_by_tick": concept_count_by_tick,
    "p_new_trajectory": p_new_by_tick,
    "p_new_ctx_trajectory": p_new_ctx_by_tick,
    "wall_seconds": round(sum(w["seconds"] for w in timing), 1),
    "tps_first_window": timing[0]["ticks_per_sec"] if timing else None,
    "tps_last_window": timing[-1]["ticks_per_sec"] if timing else None,
}
print(json.dumps(out, indent=1))
