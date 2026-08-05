"""REM-5(b) unit check: Journal.committed_view with the incremental
index must equal the wave-1 linear-scan semantics under interleaved
record / drop / rollback / commit. Reference reimplemented here from
the wave-1 code (first pre wins, chronological; created = any tag)."""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from src.journal import Journal  # noqa: E402


def reference_view(j, structure_id):
    pre = {}
    for entry in j._entries:
        if entry["structure"] != structure_id:
            continue
        if entry["key"] not in pre:
            pre[entry["key"]] = entry["pre"]
    created = any(sid == structure_id for _, sid in j._created)
    return {"created": created, "pre": pre}


rng = random.Random(7)
j = Journal()
structures = list(range(1, 9))
chains = list(range(100, 106))
fails = 0
for step in range(4000):
    op = rng.random()
    if op < 0.65:
        j.record_edge(rng.choice(chains), rng.choice(structures),
                      ("edge", rng.randint(0, 5)),
                      (float(rng.randint(1, 9)), 1.0), None)
    elif op < 0.72:
        j.record_created(rng.choice(chains), rng.choice(structures))
    elif op < 0.80:
        j._drop_chain(rng.choice(chains),
                      rng.choice([None, rng.choice(structures)]))
    elif op < 0.85:
        sid = rng.choice(structures)
        keys = [("edge", rng.randint(0, 5))]
        j.rollback_chain_keys(rng.choice(chains), sid, keys)
    elif op < 0.88:
        j.commit_episode({c: rng.random() < 0.3 for c in chains})
    else:
        sid = rng.choice(structures)
        got = j.committed_view(sid)
        ref = reference_view(j, sid)
        if got != ref:
            fails += 1
            print("MISMATCH at step", step, "sid", sid)
            print(" got:", got)
            print(" ref:", ref)
            break
# final sweep
for sid in structures:
    if j.committed_view(sid) != reference_view(j, sid):
        fails += 1
        print("MISMATCH final sweep sid", sid)
print("journal index check:", "PASS" if fails == 0 else "FAIL")
sys.exit(1 if fails else 0)
