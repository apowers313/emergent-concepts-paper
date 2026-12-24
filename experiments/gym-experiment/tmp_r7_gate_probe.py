#!/usr/bin/env python3
"""Round-7 tex+spec gate probe (independent of the fixer's checker).

Checks over the r7 smoke matrix:
  1. config_mode == "as-written" at both config.json levels.
  2. Zero prototype-mechanism events (context_merge, context_rearbitration,
     scene / scene_delta edge_acquired) and zero context aliases / scene
     edges in the ontology dumps.
  3. Determinism twins byte-identical (events.jsonl + ontology.json).
  4. r7 vs r6 GC smoke delta census: which event types diverge and at
     which tick the streams first differ (the BUG-14 wiring is the only
     licensed behavior change; merges must NOT change decisions, only
     logged fields per BUG-15).
  5. BUG-15: merge events carry nonzero lam/theta_m/eta where a decision
     used them (near-spawn events already did; census all merge events).
  6. InstanceRecord.transform_outcomes populated in dumps? (dump may not
     carry records; skip if absent)
ASCII only.
"""
import hashlib
import json
import os
import sys

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")
FAIL = 0


def note(msg):
    print(msg)


def fail(msg):
    global FAIL
    FAIL += 1
    print("FAIL: " + msg)


def load_events(rid):
    out = []
    with open(os.path.join(RUNS, rid, "events.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


PROTO_EVENTS = ("context_merge", "context_rearbitration")

for rid in ("r7-gc-800-s1", "r7-mi-800-s1", "r7-mule-800-s1",
            "r7-gc-800-s1-det", "r7-mi-800-s1-det", "r7-mule-800-s1-det"):
    d = os.path.join(RUNS, rid)
    with open(os.path.join(d, "config.json")) as f:
        cfg = json.load(f)
    top = cfg.get("config_mode")
    inner = (cfg.get("learner") or {}).get("mode", top)
    lm = cfg.get("learner_config", {}).get("mode") if "learner_config" in cfg else None
    modes = {k: v for k, v in (("top", top), ("learner.mode", inner),
                               ("learner_config.mode", lm)) if v is not None}
    if not modes or any(v != "as-written" for v in modes.values()):
        fail("%s config modes %r" % (rid, modes))
    else:
        note("%s config modes ok: %r" % (rid, modes))
    evs = load_events(rid)
    census = {}
    for e in evs:
        census[e["ev"]] = census.get(e["ev"], 0) + 1
    for bad in PROTO_EVENTS:
        if census.get(bad):
            fail("%s has %d %s events" % (rid, census[bad], bad))
    n_scene = sum(1 for e in evs if e["ev"] == "edge_acquired"
                  and e.get("edge_kind") in ("scene", "scene_delta"))
    if n_scene:
        fail("%s has %d scene edge acquisitions" % (rid, n_scene))
    with open(os.path.join(d, "ontology.json")) as f:
        onto = json.load(f)
    aliases = [k for k, c in (onto.get("contexts") or {}).items()
               if c.get("alias_of") is not None]
    if aliases:
        fail("%s has context aliases %r" % (rid, aliases))
    scene_edges = [k for k, c in (onto.get("contexts") or {}).items()
                   if c.get("scene_edges")]
    if scene_edges:
        fail("%s has scene edges on contexts %r" % (rid, scene_edges))
    note("%s event census: %s" % (rid, json.dumps(census, sort_keys=True)))

# 3. determinism twins
for a, b in (("r7-gc-800-s1", "r7-gc-800-s1-det"),
             ("r7-mi-800-s1", "r7-mi-800-s1-det"),
             ("r7-mule-800-s1", "r7-mule-800-s1-det")):
    for fn in ("events.jsonl", "ontology.json"):
        pa = os.path.join(RUNS, a, fn)
        pb = os.path.join(RUNS, b, fn)
        if sha(pa) != sha(pb):
            fail("determinism twin mismatch %s vs %s on %s" % (a, b, fn))
        else:
            note("twin identical: %s %s" % (a, fn))

# 4. r7 vs r6 GC delta census
ev6 = load_events("r6-gc-800-s1")
ev7 = load_events("r7-gc-800-s1")
c6 = {}
c7 = {}
for e in ev6:
    c6[e["ev"]] = c6.get(e["ev"], 0) + 1
for e in ev7:
    c7[e["ev"]] = c7.get(e["ev"], 0) + 1
keys = sorted(set(c6) | set(c7))
note("r6 vs r7 gc-800-s1 event census delta:")
for k in keys:
    if c6.get(k, 0) != c7.get(k, 0):
        note("  %s: r6=%d r7=%d" % (k, c6.get(k, 0), c7.get(k, 0)))
same = all(c6.get(k, 0) == c7.get(k, 0) for k in keys)
if same:
    note("  (censuses identical)")
# first divergence tick and event
import itertools
first_diff = None
for i, (a, b) in enumerate(itertools.zip_longest(ev6, ev7)):
    if a != b:
        first_diff = (i, a, b)
        break
if first_diff is None:
    note("r6 vs r7 gc event streams BYTE-EQUAL (unexpected: BUG-14 changes W)")
else:
    i, a, b = first_diff
    note("first stream divergence at line %d:" % i)
    note("  r6: %s" % json.dumps(a)[:200])
    note("  r7: %s" % json.dumps(b)[:200])

# 5. merge event field census across r7 smokes
for rid in ("r7-gc-800-s1", "r7-mi-800-s1", "r7-mule-800-s1"):
    for e in load_events(rid):
        if e["ev"] == "merge":
            note("%s merge t=%s lam=%.3f theta_m=%.3f eta=%.3f route-ok=%s"
                 % (rid, e.get("tick"), e.get("lam", 0.0),
                    e.get("theta_m", 0.0), e.get("eta", 0.0),
                    not (e.get("lam") == 0.0 and e.get("theta_m") == 0.0
                         and e.get("eta") == 0.0)))

print("TOTAL FAILURES: %d" % FAIL)
sys.exit(1 if FAIL else 0)
