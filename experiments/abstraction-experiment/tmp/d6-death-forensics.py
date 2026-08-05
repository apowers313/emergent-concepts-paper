"""D-6 forensics: who emitted the dying channels, and what happened
around the death tick. Streams events.jsonl once. ASCII only.

Reports, for each channel of interest:
 - per-window (concept_id, rung) emission counts
 - transform_acquired events mentioning the channel
 - the last 5 emissions of the channel (tick, chain, concept, rung)
 - all rearbitration / bifurcation / merge / split / monitor_fired
   events for the concepts that ever emitted the channel, near death
"""
import json
import sys
from collections import defaultdict, deque

path = sys.argv[1]
CHANS = sys.argv[2].split(",") if len(sys.argv) > 2 else [
    "curl", "speed", "shape", "size", "hue", "hx", "hy"]
WINDOW = 10000

by_cw = defaultdict(lambda: defaultdict(int))  # ch -> win -> n
by_crw = defaultdict(lambda: defaultdict(int))  # ch -> (win,cid,rung) -> n
last5 = {c: deque(maxlen=5) for c in CHANS}
tacq = []
concepts_of = defaultdict(set)  # ch -> concept ids that emitted it
struct = []  # structural events (tick, ev, concept ids)

with open(path) as f:
    for line in f:
        ev = json.loads(line)
        tag = ev["ev"]
        t = ev.get("tick", 0)
        if tag == "prediction_emitted":
            w = t // WINDOW
            for ch in ev.get("channels", []):
                c = ch["type"]
                if c not in last5:
                    continue
                by_cw[c][w] += 1
                by_crw[c][(w, ev.get("concept_id"), ev.get("rung"))] += 1
                last5[c].append((t, ev.get("chain_id"),
                                 ev.get("concept_id"), ev.get("rung")))
                concepts_of[c].add(ev.get("concept_id"))
        elif tag == "transform_acquired":
            tacq.append(ev)
        elif tag in ("rearbitration", "bifurcation", "merge", "split",
                     "monitor_fired", "hoist", "devolve", "eviction",
                     "adoption", "dissolution"):
            struct.append((t, tag, {k: v for k, v in ev.items()
                                    if "id" in k or k == "winner_id"}))

for c in CHANS:
    print("== channel", c)
    print("  emitters (concept ids):", sorted(x for x in concepts_of[c]
                                              if x is not None))
    print("  last 5 emissions:", list(last5[c]))
    print("  per-window (win_start, concept, rung) -> n:")
    for (w, cid, rung), n in sorted(by_crw[c].items()):
        print("    %7d cid=%-6s %s %d" % (w * WINDOW, cid, rung, n))
print()
print("== transform_acquired events (all):")
for ev in tacq:
    print("  ", json.dumps(ev))
print()
print("== structural events count by type:")
cnt = defaultdict(int)
for t, tag, _ in struct:
    cnt[tag] += 1
print("  ", dict(cnt))
print("== structural events near curl death (14000-20000):")
for t, tag, ids in struct:
    if 14000 <= t <= 20000:
        print("  ", t, tag, ids)
print("== structural events near 50000-58000:")
for t, tag, ids in struct:
    if 50000 <= t <= 58000:
        print("  ", t, tag, ids)
