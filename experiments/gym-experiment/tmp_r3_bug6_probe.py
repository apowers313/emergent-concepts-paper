# Round-3 BUG-6 validation probe (fixer A). Compares an objectworld run
# against the same window of round-2's ow-20k-s3-r2 on: p_new trajectory,
# novelty wins per distinct attended individual, redundant spawn share,
# live concept / context counts, candidate-set size, match purity.
# Usage: python3 tmp_r3_bug6_probe.py <run_dir> [max_tick]
# ASCII only.

import json
import sys
from collections import Counter, defaultdict

run = sys.argv[1]
max_tick = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9

# truth: (tick, idx) -> object_id, kind
obj_at = {}
kind_at = {}
attended = set()
for line in open(run + "/truth.jsonl"):
    t = json.loads(line)
    if t["tick"] > max_tick:
        break
    for tok in t["tokens"]:
        obj_at[(t["tick"], tok["idx"])] = tok["object_id"]
        kind_at[(t["tick"], tok["idx"])] = tok["kind"]
        attended.add(tok["object_id"])

novelty = []          # (tick, object_id)
merges = 0
seen_objects = set()
redundant = 0
p_new_w = defaultdict(list)   # window -> p_new samples
conc_w = {}                   # window -> last n_concepts
ctx_w = {}
cand_w = defaultdict(list)
concept_kind = defaultdict(Counter)
last_tick = 0
match_n = 0
W = 200
for line in open(run + "/events.jsonl"):
    e = json.loads(line)
    tick = e.get("tick", 0)
    if tick > max_tick:
        break
    last_tick = max(last_tick, tick)
    ev = e["ev"]
    if ev == "novelty_won":
        oid = obj_at.get((tick, e["token_idx"]))
        novelty.append((tick, oid))
        if oid in seen_objects:
            redundant += 1
        if oid is not None:
            seen_objects.add(oid)
    elif ev == "match_committed":
        oid = obj_at.get((tick, e["token_idx"]))
        if oid is not None:
            seen_objects.add(oid)
        k = kind_at.get((tick, e["token_idx"]))
        if k is not None:
            concept_kind[e["concept_id"]][k] += 1
        match_n += 1
    elif ev == "merge":
        merges += 1
    elif ev == "tick_summary":
        w = (tick - 1) // W
        p_new_w[w].append(e["p_new"])
        conc_w[w] = e["n_concepts"]
        ctx_w[w] = e["n_contexts"]
        cand_w[w].append(e["total_candidates_scored"])

print("run:", run, " through tick", last_tick)
print("distinct individuals attended:", len(attended))
print("novelty wins:", len(novelty), " redundant (object already bound before):",
      redundant, "(%.1f%%)" % (100.0 * redundant / max(1, len(novelty))))
print("novelty wins per attended individual: %.3f"
      % (len(novelty) / max(1, len(attended))))
print("merges:", merges, " match_committed:", match_n)

# purity: majority-kind share of match commitments
maj = sum(c.most_common(1)[0][1] for c in concept_kind.values())
tot = sum(sum(c.values()) for c in concept_kind.values())
print("match purity (majority kind): %.3f over %d commits"
      % (maj / max(1, tot), tot))

print("window(ticks)  p_new(mean)  concepts  contexts  cand/tick(mean)")
for w in sorted(p_new_w):
    pw = p_new_w[w]
    cw = cand_w[w]
    print("%5d-%5d      %.3f      %5d     %4d      %8.1f"
          % (w * W + 1, (w + 1) * W, sum(pw) / len(pw),
             conc_w[w], ctx_w[w], sum(cw) / len(cw)))
