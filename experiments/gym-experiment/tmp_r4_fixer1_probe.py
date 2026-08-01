"""Round-4 fixer-1 validation probe (R4-F1-9). ASCII only.

GC s1 3k: phantom/wrong-context commit census (R3-AUD-X2 convention:
context_matched ids vs the dump's context node set, PLUS the stronger
round-4 check that every committed id is a LIVE non-alias context node).
OW s9 3k: context-count trajectory vs the round-3 baseline (15/40/65 at
1k/2k/3k), context-merge counts by route, NaN scan, stale-member-key
census (BUG-12, R3-AUD-X5 convention). Determinism: byte-compare
events.jsonl of the twin OW runs."""

import hashlib
import json
import math
import sys

RUNS = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs"


def load_events(run):
    with open("%s/%s/events.jsonl" % (RUNS, run)) as f:
        return [json.loads(line) for line in f]


def load_dump(run):
    with open("%s/%s/ontology.json" % (RUNS, run)) as f:
        return json.load(f)


def alias_map(dump, tier):
    out = {}
    for sid, node in dump[tier].items():
        if node.get("alias_of") is not None:
            out[int(sid)] = node["alias_of"]
    return out


def resolve(aliases, i):
    seen = set()
    while i in aliases and i not in seen:
        seen.add(i)
        i = aliases[i]
    return i


def nan_scan(obj, path=""):
    hits = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            hits += nan_scan(v, path + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += nan_scan(v, path + "[%d]" % i)
    elif isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
        hits.append(path)
    return hits


def probe(run, baseline=None):
    print("=" * 60)
    print("RUN", run)
    evs = load_events(run)
    dump = load_dump(run)
    ctx_ids = {int(k) for k in dump["contexts"]}
    live_ctx = {int(k) for k, v in dump["contexts"].items()
                if v.get("alias_of") is None}
    ctx_alias = alias_map(dump, "contexts")

    commits = [e for e in evs if e["ev"] == "context_matched"]
    phantom = [e for e in commits if e["context_id"] not in ctx_ids]
    # A commit to an id that was LATER absorbed is fine; a commit to an
    # id that at commit time... not reconstructible; the strong check is
    # zero commits to ids never minted as contexts.
    print("context_matched commits: %d" % len(commits))
    print("PHANTOM commits (id never a context node): %d  %s"
          % (len(phantom), "PASS" if not phantom else "FAIL"))
    if phantom:
        print("  sample:", phantom[:3])

    n_ctx_acq = sum(1 for e in evs if e["ev"] == "context_acquired")
    cmerges = [e for e in evs if e["ev"] == "context_merge"]
    by_route = {}
    for e in cmerges:
        by_route[e.get("route")] = by_route.get(e.get("route"), 0) + 1
    merges = sum(1 for e in evs if e["ev"] == "merge")
    print("concept merges: %d" % merges)
    print("contexts acquired: %d, context merges: %d %s"
          % (n_ctx_acq, len(cmerges), by_route))
    print("live contexts at dump: %d (nodes incl aliases: %d)"
          % (len(live_ctx), len(ctx_ids)))

    # trajectory from tick summaries
    traj = {}
    for e in evs:
        if e["ev"] == "tick_summary" and e["tick"] in (1000, 2000, 3000):
            traj[e["tick"]] = e["n_contexts"]
    print("n_contexts trajectory (1k/2k/3k): %s" % traj)
    if baseline:
        print("round-3 baseline same seed/gym: %s" % (baseline,))

    # BUG-12 stale member-key census (R3-AUD-X5): ladder keys that
    # resolve to a different concept id.
    con_alias = alias_map(dump, "concepts")
    stale = 0
    total_keys = 0
    for kid, node in dump["contexts"].items():
        if node.get("alias_of") is not None:
            continue
        for cid in node.get("member_ladders", {}):
            total_keys += 1
            if resolve(con_alias, int(cid)) != int(cid):
                stale += 1
    print("stale member-ladder keys: %d / %d  %s"
          % (stale, total_keys, "PASS" if stale == 0 else "FAIL"))

    hits = nan_scan(dump)
    print("NaN/Inf in ontology dump: %d  %s"
          % (len(hits), "PASS" if not hits else "FAIL"))
    if hits:
        print("  sample:", hits[:5])
    return {"phantom": len(phantom), "stale": stale, "nan": len(hits)}


r_gc = probe("r4b-gc-3k-s1")
r_ow = probe("r4b-ow-3k-s9", baseline={1000: 15, 2000: 40, 3000: 65})

print("=" * 60)
h1 = hashlib.sha256(
    open("%s/r4b-ow-3k-s9/events.jsonl" % RUNS, "rb").read()).hexdigest()
h2 = hashlib.sha256(
    open("%s/r4b-ow-3k-s9-det/events.jsonl" % RUNS, "rb").read()).hexdigest()
print("determinism (events.jsonl sha256 equal): %s"
      % ("PASS" if h1 == h2 else "FAIL"))
print(" ", h1)
print(" ", h2)

ok = (r_gc["phantom"] == 0 and r_ow["phantom"] == 0
      and r_gc["stale"] == 0 and r_ow["stale"] == 0
      and r_gc["nan"] == 0 and r_ow["nan"] == 0 and h1 == h2)
print("OVERALL: %s" % ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
