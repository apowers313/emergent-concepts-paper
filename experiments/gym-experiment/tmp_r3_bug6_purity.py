# Round-3 BUG-6 purity drill-down: per-concept kind mix, per-object
# concept spread, and score-component attribution of wrong-kind wins.
# Usage: python3 tmp_r3_bug6_purity.py <run_dir>
# ASCII only.

import json
import sys
from collections import Counter, defaultdict

run = sys.argv[1]

obj_at = {}
kind_at = {}
for line in open(run + "/truth.jsonl"):
    t = json.loads(line)
    for tok in t["tokens"]:
        obj_at[(t["tick"], tok["idx"])] = tok["object_id"]
        kind_at[(t["tick"], tok["idx"])] = tok["kind"]

concept_kind = defaultdict(Counter)
concept_obj = defaultdict(set)
obj_concepts = defaultdict(set)
kind_of_obj = {}
for line in open(run + "/events.jsonl"):
    e = json.loads(line)
    if e["ev"] != "match_committed":
        continue
    key = (e["tick"], e["token_idx"])
    k = kind_at.get(key)
    o = obj_at.get(key)
    if k is None:
        continue
    concept_kind[e["concept_id"]][k] += 1
    concept_obj[e["concept_id"]].add(o)
    obj_concepts[o].add(e["concept_id"])
    kind_of_obj[o] = k

print("concepts with commits:", len(concept_kind))
print("top 15 concepts by commits (kind mix):")
rows = sorted(concept_kind.items(), key=lambda kv: -sum(kv[1].values()))
for cid, cnt in rows[:15]:
    tot = sum(cnt.values())
    mix = ", ".join("%s:%d" % (k, n) for k, n in cnt.most_common(4))
    print("  concept %5d  commits %6d  objects %4d  [%s]"
          % (cid, tot, len(concept_obj[cid]), mix))

# distribution: largest concept share of all commits
tot_commits = sum(sum(c.values()) for c in concept_kind.values())
big = sum(rows[0][1].values())
print("largest concept share of commits: %.3f" % (big / max(1, tot_commits)))

# per-kind: how many concepts serve each kind (majority assignment)
kind_concepts = Counter()
for cid, cnt in concept_kind.items():
    kind_concepts[cnt.most_common(1)[0][0]] += 1
print("concepts per majority kind:", dict(kind_concepts))

# objects per concept / concepts per object
spread = Counter(len(v) for v in obj_concepts.values())
print("concepts-per-object histogram:", dict(sorted(spread.items())))
