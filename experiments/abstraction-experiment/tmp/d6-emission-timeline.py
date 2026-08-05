"""D-6 probe: per-channel prediction emission timeline (FIXER 2).

Streams events.jsonl; per WINDOW ticks reports, for each channel type:
emitted count, resolved confirmed/failed/expired counts, and rung mix.
Also records the LAST emission tick per channel and last 10 emission
records for channels that die. ASCII only.
"""
import json
import sys
from collections import defaultdict

path = sys.argv[1]
WINDOW = int(sys.argv[2]) if len(sys.argv) > 2 else 5000

emit_w = defaultdict(lambda: defaultdict(int))      # win -> ch -> n
rung_w = defaultdict(lambda: defaultdict(int))      # win -> (ch,rung) -> n
res_w = defaultdict(lambda: defaultdict(int))       # win -> (ch,status) -> n
last_emit = {}
first_emit = {}
max_tick = 0

with open(path) as f:
    for line in f:
        ev = json.loads(line)
        t = ev.get("tick", 0)
        if t > max_tick:
            max_tick = t
        tag = ev["ev"]
        if tag == "prediction_emitted":
            w = t // WINDOW
            for ch in ev.get("channels", []):
                c = ch["type"]
                emit_w[w][c] += 1
                rung_w[w][(c, ev.get("rung", "?"))] += 1
                last_emit[c] = t
                first_emit.setdefault(c, t)
        elif tag == "prediction_resolved":
            w = t // WINDOW
            for ch in ev.get("channels", []):
                res_w[w][(ch["type"], ch["status"])] += 1

chans = sorted(first_emit)
print("max_tick", max_tick)
print("channel first_emit last_emit  (dead = last < max-%d)" % WINDOW)
for c in chans:
    dead = " DEAD" if last_emit[c] < max_tick - WINDOW else ""
    print("  %-12s %7d %8d%s" % (c, first_emit[c], last_emit[c], dead))
print()
wins = sorted(emit_w)
hdr = "win_start " + " ".join("%10s" % c for c in chans)
print(hdr)
for w in wins:
    row = "%9d " % (w * WINDOW)
    for c in chans:
        row += " %10d" % emit_w[w].get(c, 0)
    print(row)
print()
print("rung mix per window (channel:rung=n, only moving channels)")
moving = [c for c in chans if c in ("curl", "hx", "hy", "speed", "x", "y",
                                    "vx", "vy", "heading")]
for w in wins:
    parts = []
    for (c, r), n in sorted(rung_w[w].items()):
        if c in moving:
            parts.append("%s:%s=%d" % (c, r, n))
    print("%9d  %s" % (w * WINDOW, " ".join(parts)))
print()
print("resolution status per window (moving channels)")
for w in wins:
    parts = []
    for (c, s), n in sorted(res_w[w].items()):
        if c in moving:
            parts.append("%s:%s=%d" % (c, s, n))
    print("%9d  %s" % (w * WINDOW, " ".join(parts)))
