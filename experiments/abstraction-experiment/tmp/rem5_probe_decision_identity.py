"""REM-5(a) decision-identity probe: the bounded descent prune must be
decision-identical to the reference full scan (FILL-23 admissibility).

Arm A: current build (real subtree bound, prune active).
Arm B: same build with Hierarchy.descent_bound patched to +inf (the
       FILL-23 reference semantics: never prune, score everything).

Compare events.jsonl per line as JSON with the COST-METRIC fields
masked (n_candidates_scored, total_candidates_scored -- these lawfully
differ: they are the quantity the prune reduces), truth.jsonl and
ontology.json byte-compared. PYTHONHASHSEED=0. ASCII only.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
os.environ["PYTHONHASHSEED"] = "0"

from src import harness  # noqa: E402
from src.hierarchy import Hierarchy  # noqa: E402

GYM = "gridcreatures"
TICKS = "800"
SEED = "1"
RUNS = os.path.join(ROOT, "runs")

RUN_A = "rem5-probe-gc800-s1-bounded"
RUN_B = "rem5-probe-gc800-s1-refscan"

MASK = ("n_candidates_scored", "total_candidates_scored")


def launch(run_id):
    harness.main(["--gym", GYM, "--ticks", TICKS, "--seed", SEED,
                  "--config", "as-written", "--run-id", run_id,
                  "--runs-dir", RUNS])


launch(RUN_A)

_orig = Hierarchy.descent_bound
Hierarchy.descent_bound = lambda self, parent_id: float("inf")
launch(RUN_B)
Hierarchy.descent_bound = _orig


def masked_lines(path):
    out = []
    with open(path) as f:
        for line in f:
            d = json.loads(line)
            for k in MASK:
                d.pop(k, None)
            out.append(json.dumps(d, sort_keys=True))
    return out


fails = 0
ea = masked_lines(os.path.join(RUNS, RUN_A, "events.jsonl"))
eb = masked_lines(os.path.join(RUNS, RUN_B, "events.jsonl"))
if ea == eb:
    print("[ok] events.jsonl decision-identical over %d lines "
          "(cost-metric fields masked)" % len(ea))
else:
    fails += 1
    ndiff = sum(1 for x, y in zip(ea, eb) if x != y)
    print("[FAIL] events differ: %d/%d lines (+len %d vs %d)"
          % (ndiff, min(len(ea), len(eb)), len(ea), len(eb)))
    for i, (x, y) in enumerate(zip(ea, eb)):
        if x != y:
            print("first diff line", i)
            print("A:", x[:400])
            print("B:", y[:400])
            break

for name in ("truth.jsonl", "ontology.json"):
    pa = os.path.join(RUNS, RUN_A, name)
    pb = os.path.join(RUNS, RUN_B, name)
    with open(pa, "rb") as f:
        ba = f.read()
    with open(pb, "rb") as f:
        bb = f.read()
    if ba == bb:
        print("[ok] %s byte-identical" % name)
    else:
        fails += 1
        print("[FAIL] %s differs" % name)

# Prune effectiveness: candidates scored per commit, both arms.
def total_scored(run_id):
    tot = n = 0
    with open(os.path.join(RUNS, run_id, "events.jsonl")) as f:
        for line in f:
            d = json.loads(line)
            if d.get("ev") == "tick_summary":
                tot += d.get("total_candidates_scored", 0)
                n += 1
    return tot, n


ta, na = total_scored(RUN_A)
tb, nb = total_scored(RUN_B)
print("candidates scored: bounded %d vs refscan %d over %d ticks "
      "(reduction %.1f%%)" % (ta, tb, na,
                              100.0 * (1.0 - ta / tb) if tb else 0.0))
print("PROBE %s" % ("PASS" if fails == 0 else "FAIL"))
sys.exit(1 if fails else 0)
