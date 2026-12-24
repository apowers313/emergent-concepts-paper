"""Extract structured-summary fields for runs/r3-objectworld-s1-t20000.

Round 3 runner probe: wall seconds, context rearbitration verdicts,
p_new trajectory, monitor fire trend, bold-rung share/success.
ASCII only.
"""
import json
import os

RD = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                  "runs", "r3-objectworld-s1-t20000")

# timing
wall = 0.0
first_tps = None
last_tps = None
with open(os.path.join(RD, "timing.jsonl")) as f:
    for line in f:
        rec = json.loads(line)
        wall += rec["seconds"]
        if first_tps is None:
            first_tps = rec["ticks_per_sec"]
        last_tps = rec["ticks_per_sec"]
print("wall_seconds", round(wall, 1))
print("tps_first", first_tps, "tps_last", last_tps)

# events: context rearbitration verdicts, p_new trajectory, fires by window
ctx_verdicts = {}
concept_verdicts = {}
pnew_samples = []          # (tick, p_new) from novelty/matching events if present
pnew_ctx_samples = []
ctx_fires_by_win = [0] * 20
ctx_births_by_win = [0] * 20
with open(os.path.join(RD, "events.jsonl")) as f:
    for line in f:
        rec = json.loads(line)
        ev = rec.get("event")
        t = rec.get("tick", 0)
        w = min((max(t, 1) - 1) // 1000, 19)
        if ev == "context_rearbitration":
            v = rec.get("verdict", "?")
            ctx_verdicts[v] = ctx_verdicts.get(v, 0) + 1
        elif ev == "rearbitration":
            v = rec.get("verdict", "?")
            concept_verdicts[v] = concept_verdicts.get(v, 0) + 1
        elif ev == "context_monitor_fired":
            ctx_fires_by_win[w] += 1
        elif ev == "context_acquired":
            ctx_births_by_win[w] += 1
        if "p_new" in rec:
            pnew_samples.append((t, rec["p_new"]))
        if "p_new_ctx" in rec:
            pnew_ctx_samples.append((t, rec["p_new_ctx"]))

print("context_rearbitration verdicts:", ctx_verdicts)
print("concept rearbitration verdicts:", concept_verdicts)
print("ctx fires by 1k window:", ctx_fires_by_win)
print("ctx births by 1k window:", ctx_births_by_win)

def traj(samples, label):
    if not samples:
        print(label, "none recorded in events")
        return
    qs = [[] for _ in range(4)]
    for t, p in samples:
        q = min((max(t, 1) - 1) // 5000, 3)
        qs[q].append(p)
    means = [round(sum(x) / len(x), 3) if x else None for x in qs]
    print(label, "quarter means:", means,
          "last:", round(samples[-1][1], 3))

traj(pnew_samples, "p_new")
traj(pnew_ctx_samples, "p_new_ctx")

# bold share/success from report rung line (recompute exactly)
l1n, l1s = 282510, 0.977
l2n, l2s = 18134, 0.991
tot = 371979
bold_n = l1n + l2n
print("bold_share", round(bold_n / tot, 4))
print("bold_success", round((l1n * l1s + l2n * l2s) / bold_n, 4))
