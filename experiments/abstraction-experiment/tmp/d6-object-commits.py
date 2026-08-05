"""D-6: per-object commit timeline: which concept serves each true
object per 10k window; which kinds map to the curl emitters. Streams
truth.jsonl + events.jsonl in parallel keyed by (tick, token_idx).
ASCII only."""
import json
import sys
from collections import defaultdict

run = sys.argv[1]

tok_truth = {}
with open(run + "/truth.jsonl") as f:
    for line in f:
        row = json.loads(line)
        for i, t in enumerate(row["tokens"]):
            tok_truth[(row["tick"], i)] = (t["object_id"], t["kind"])

# object -> win -> concept -> n
tl = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
with open(run + "/events.jsonl") as f:
    for line in f:
        if '"match_committed"' not in line:
            continue
        ev = json.loads(line)
        key = (ev["tick"], ev.get("token_idx"))
        tr = tok_truth.get(key)
        if tr is None:
            continue
        obj, kind = tr
        tl[(kind, obj)][ev["tick"] // 10000][ev["concept_id"]] += 1

for (kind, obj) in sorted(tl):
    print("==", kind, obj)
    for w in sorted(tl[(kind, obj)]):
        row = tl[(kind, obj)][w]
        parts = " ".join("c%d=%d" % (c, n) for c, n in sorted(row.items()))
        print("   %6d  %s" % (w * 10000, parts))
