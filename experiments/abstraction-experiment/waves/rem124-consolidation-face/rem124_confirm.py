"""REM-1/2/4/7 confirmation analysis: consolidation shapes, starved
deferrals, certified full merges on true-duplicate (same-object)
pairs, and vacuous-parent pressure vs the wave-1 first-2000-tick
baseline."""
import json
import sys
from collections import Counter, defaultdict

run = sys.argv[1]
# concept -> majority generative object (match_committed x truth join)
tok_obj = {}
with open(run + "/truth.jsonl") as f:
    for line in f:
        r = json.loads(line)
        tok_obj[r["tick"]] = {
            t["idx"]: t["object_id"] for t in r.get("tokens", [])}
votes = defaultdict(Counter)
shapes = Counter()
starved_def = 0
starved_hoists = 0
merges = []
hoist_evs = 0
certs = Counter()
closed = Counter()
with open(run + "/events.jsonl") as f:
    for line in f:
        if '"ev": "match_committed"' in line:
            r = json.loads(line)
            oid = tok_obj.get(r["tick"], {}).get(r["token_idx"])
            if oid is not None:
                votes[r["concept_id"]][oid] += 1
        elif '"ev": "consolidation_fired"' in line:
            r = json.loads(line)
            shapes[(r["tier"], r["shape"])] += 1
            if r["shape"] == "deferred" and r.get("starved"):
                starved_def += 1
            if r["shape"] == "hoist" and r.get("starved"):
                starved_hoists += 1
            if r["shape"] == "full_merge":
                merges.append(r)
        elif '"ev": "hoist"' in line:
            hoist_evs += 1
        elif '"ev": "pair_channel_certified"' in line:
            r = json.loads(line)
            certs[r["state"]] += 1
        elif '"ev": "pair_monitor_closed"' in line:
            r = json.loads(line)
            closed[r["reason"]] += 1
owner = {c: v.most_common(1)[0][0] for c, v in votes.items()}
print("run:", run)
print("consolidation_fired shapes:", dict(shapes))
print("starved deferrals:", starved_def,
      "| starved hoists (must be 0):", starved_hoists)
print("executed hoist events:", hoist_evs)
print("channel certificates:", dict(certs))
print("monitor closures:", dict(closed))
print("certified FULL MERGES:", len(merges))
for m in merges:
    a, b = m["a_id"], m["b_id"]
    oa, ob = owner.get(a), owner.get(b)
    kind = ("SAME-OBJECT (true duplicate)" if oa is not None
            and oa == ob else "objects: %s vs %s" % (oa, ob))
    print("  tick %5d %s pair (%d, %d) -> %s"
          % (m["tick"], m["tier"], a, b, kind))
