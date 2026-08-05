"""REM-3 confirmation, sharp form: for every object whose FIRST world
appearance is after tick 200 (kind familiar by then), find the first
prediction emitted by the chain committed to it on its first-encounter
ticks, and report whether that FIRST prediction carries inherited-
provenance channels. ASCII only."""
import json
import sys
from collections import defaultdict

run = sys.argv[1]

tok_truth = {}
first_seen = {}
kind_of = {}
with open(run + "/truth.jsonl") as f:
    for line in f:
        row = json.loads(line)
        for i, t in enumerate(row["tokens"]):
            tok_truth[(row["tick"], i)] = t["object_id"]
            kind_of[t["object_id"]] = t["kind"]
            first_seen.setdefault(t["object_id"], row["tick"])

# chain -> committed object at each tick; first emission per chain
chain_commits = defaultdict(list)   # chain -> [(tick, obj)]
emissions = defaultdict(list)       # chain -> [(tick, provs)]
with open(run + "/events.jsonl") as f:
    for line in f:
        if '"match_committed"' in line:
            ev = json.loads(line)
            obj = tok_truth.get((ev["tick"], ev.get("token_idx")))
            if obj is not None:
                chain_commits[ev["chain_id"]].append((ev["tick"], obj))
        elif '"prediction_emitted"' in line:
            ev = json.loads(line)
            provs = [(c["type"], c.get("provenance", "own"),
                      c.get("holder_id")) for c in ev.get("channels", [])]
            emissions[ev["chain_id"]].append((ev["tick"], provs))

# object -> the chain serving its FIRST encounter (first commit at
# first_seen tick), then that chain's first emission
late_objects = sorted(o for o, t0 in first_seen.items() if t0 > 200)
n_total = n_inh_first_tick = 0
examples = []
for obj in late_objects:
    t0 = first_seen[obj]
    serving = None
    for cid, commits in chain_commits.items():
        for tick, o in commits:
            if o == obj and tick <= t0 + 1:
                serving = (cid, tick)
                break
        if serving:
            break
    if not serving:
        continue
    cid, tick0 = serving
    ems = [e for e in emissions.get(cid, []) if e[0] >= tick0]
    if not ems:
        continue
    n_total += 1
    first_tick, provs = ems[0]
    inh = [(ft, h) for ft, pv, h in provs if pv == "inherited"]
    if inh and first_tick <= t0 + 1:
        n_inh_first_tick += 1
        if len(examples) < 12:
            examples.append((obj, kind_of[obj], t0, cid, first_tick, inh))

print("late-first-appearance objects (first_seen > 200):",
      len(late_objects))
print("with a serving chain + first-tick emission found:", n_total)
print("whose FIRST-TICK emission carries INHERITED channels:",
      n_inh_first_tick)
for obj, kind, t0, cid, ft, inh in examples:
    print("  %-18s kind=%-8s first_seen=%-5d chain=%-5d emit_tick=%-5d"
          % (obj, kind, t0, cid, ft), inh[:5])
