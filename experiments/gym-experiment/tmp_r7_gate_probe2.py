#!/usr/bin/env python3
"""Round-7 gate probe, part 2: first DECISION divergence r6 vs r7
(ignoring the BUG-15 logged fields lam/lambda/theta_m/eta on merge
events and monitor W floats), plus corrected merge-field census."""
import itertools
import json
import os

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load(rid):
    out = []
    with open(os.path.join(RUNS, rid, "events.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def strip(e):
    e = dict(e)
    if e.get("ev") == "merge":
        for k in ("lam", "lambda", "theta_m", "eta"):
            e.pop(k, None)
    # monitor wealth floats change legitimately under BUG-14
    for k in ("W", "boundary", "w_end"):
        e.pop(k, None)
    return e


for pair in (("r6-gc-800-s1", "r7-gc-800-s1"),
             ("r6-mi-800-s1", "r7-mi-800-s1"),
             ("r6-mule-800-s1", "r7-mule-800-s1")):
    a, b = pair
    ea, eb = load(a), load(b)
    print("== %s (%d lines) vs %s (%d lines)" % (a, len(ea), b, len(eb)))
    n_field_only = 0
    first = None
    for i, (x, y) in enumerate(itertools.zip_longest(ea, eb)):
        if x == y:
            continue
        if x is not None and y is not None and strip(x) == strip(y):
            n_field_only += 1
            continue
        first = (i, x, y)
        break
    print("  divergences that are ONLY logged-field/W diffs before first "
          "decision diff: %d" % n_field_only)
    if first is None:
        print("  NO decision divergence in the overlapping stream")
    else:
        i, x, y = first
        print("  first decision divergence at line %d tick r6=%s r7=%s:"
              % (i, (x or {}).get("tick"), (y or {}).get("tick")))
        print("    r6: %s" % (json.dumps(x)[:240] if x else None))
        print("    r7: %s" % (json.dumps(y)[:240] if y else None))

# corrected merge-field census (field name is "lambda" in the stream)
for rid in ("r7-gc-800-s1", "r7-mi-800-s1", "r7-mule-800-s1"):
    for e in load(rid):
        if e["ev"] == "merge":
            lam = e.get("lambda", e.get("lam"))
            print("%s merge t=%s lambda=%.3f theta_m=%.3f eta=%.3f" % (
                rid, e.get("tick"), lam, e.get("theta_m"), e.get("eta")))
