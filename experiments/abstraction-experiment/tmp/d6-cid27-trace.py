"""D-6: trace concept 27 (the curl emitter) and chain 133 around the
curl death at 16625; also dump merge events and post-16625 emissions
by cid 27 or of curl-truth objects. ASCII only."""
import json
import sys
from collections import defaultdict

path = sys.argv[1]

merges = []
c27 = defaultdict(int)  # (win, rung, chanset) -> n
c27_last = 0
chain133 = []
commits_133 = []
mon27 = []
emit_after = defaultdict(int)  # (cid, rung, chans) for ticks 16000-25000

with open(path) as f:
    for line in f:
        ev = json.loads(line)
        tag = ev["ev"]
        t = ev.get("tick", 0)
        if tag == "merge" or tag == "merge_test":
            merges.append(ev)
        elif tag == "prediction_emitted":
            if ev.get("concept_id") == 27:
                chans = ",".join(c["type"] for c in ev["channels"])
                c27[(t // 10000, ev["rung"], chans)] += 1
                c27_last = max(c27_last, t)
            if 16500 <= t <= 17200:
                chans = ",".join(c["type"] for c in ev["channels"])
                emit_after[(ev.get("concept_id"), ev["rung"], chans)] += 1
        elif tag == "match_committed":
            if ev.get("chain_id") == 133 or ev.get("concept_id") == 27:
                if len(commits_133) < 5 or t >= 16500:
                    commits_133.append((t, ev.get("chain_id"),
                                        ev.get("concept_id")))
        elif tag in ("monitor_fired", "rearbitration", "bifurcation"):
            if (ev.get("concept_id") == 27 or ev.get("chain_id") == 133
                    or ev.get("winner_id") == 27):
                mon27.append((t, tag, ev))

print("== merge/merge_test events:")
for ev in merges:
    print("  ", json.dumps(ev)[:300])
print()
print("== cid27 emissions by (win, rung, channel set):")
for k in sorted(c27):
    print("  ", k, c27[k])
print("  last cid27 emission tick:", c27_last)
print()
print("== monitor/rearb/bifurcation events touching cid27 or chain133:")
for t, tag, ev in mon27[:40]:
    print("  ", t, tag, json.dumps(ev)[:240])
print()
print("== commits of chain133/cid27 (first 5 + >=16500):")
for row in commits_133[:60]:
    print("  ", row)
print()
print("== emissions 16500-17200 by (cid, rung, chans):")
for k in sorted(emit_after, key=lambda x: (x[0] is None, x)):
    print("  ", k, emit_after[k])
