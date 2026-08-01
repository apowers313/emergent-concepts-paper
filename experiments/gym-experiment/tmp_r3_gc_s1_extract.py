# One-off extraction for the round-3 GC seed-1 structured summary.
# Reads runs/r3-gridcreatures-s1/{events,timing}.jsonl only.
import json, collections

RUN = "runs/r3-gridcreatures-s1"

fires_by_win = collections.Counter()
rearb = collections.Counter()
ctx_bif = 0
novelty_first2k = 0
novelty_last2k = 0
ctx_acq_by_win = collections.Counter()
last_tick = 0
with open(RUN + "/events.jsonl") as f:
    for line in f:
        ev = json.loads(line)
        t = ev.get("tick", 0)
        last_tick = max(last_tick, t)
        tag = ev.get("ev")
        w = (t - 1) // 1000
        if tag == "context_monitor_fired":
            fires_by_win[w] += 1
        elif tag == "context_rearbitration":
            rearb[ev.get("verdict")] += 1
            if ev.get("verdict") == "bifurcate":
                ctx_bif += 1
        elif tag == "novelty_won":
            if t <= 2000:
                novelty_first2k += 1
            if t > 18000:
                novelty_last2k += 1
        elif tag == "context_acquired":
            ctx_acq_by_win[w] += 1

wall = 0.0
first_tps = None
last_tps = None
with open(RUN + "/timing.jsonl") as f:
    for line in f:
        row = json.loads(line)
        wall += row["seconds"]
        if first_tps is None:
            first_tps = row["ticks_per_sec"]
        last_tps = row["ticks_per_sec"]

print("last_tick", last_tick)
print("ctx_fires_by_window", [fires_by_win.get(i, 0) for i in range(20)])
print("ctx_acquired_by_window", [ctx_acq_by_win.get(i, 0) for i in range(20)])
print("ctx_rearb_verdicts", dict(rearb))
print("ctx_bifurcations", ctx_bif)
print("novelty_first2k", novelty_first2k, "novelty_last2k", novelty_last2k)
print("wall_seconds", round(wall, 1))
print("tps_first", first_tps, "tps_last", last_tps)
