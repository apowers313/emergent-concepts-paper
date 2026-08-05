"""wave3-cure-census.py -- the decisive full-merge census (wave-3 cure
round; registry Q-1 / charter 6.2 D2).

Per run dir: consolidation shapes (certified full_merge / hoist /
dissolution / deferred, starved split), per-channel certificate states,
one-sided certificates (the wave-2 n_a=0/n_b=7 exhibit class), and the
K15 sub-kind cleanliness of every CERTIFIED full merge (concept ->
majority ground-truth label via the match_committed x truth join;
label = object_id prefix before '#').

Usage: python3 wave3-cure-census.py RUN_DIR [RUN_DIR ...]
ASCII only. Read-only over run artifacts.
"""

import collections
import json
import os
import sys


def census(run_dir):
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    routes = cfg.get("routes", cfg.get("learner", {}).get("routes", ""))
    shapes = collections.Counter()
    certs = collections.Counter()
    one_sided = 0
    full_merges = []          # (tick, tier, a, b) certified fires
    commit = {}               # (tick, token_idx) -> concept_id
    nominated = 0
    closed = collections.Counter()
    ep = os.path.join(run_dir, "events.jsonl")
    for line in open(ep):
        e = json.loads(line)
        ev = e["ev"]
        if ev == "pair_nominated":
            nominated += 1
        elif ev == "consolidation_fired":
            key = e["shape"] + ("/starved" if e.get("starved") else "")
            shapes[key] += 1
            if e["shape"] == "full_merge":
                full_merges.append((e["tick"], e.get("tier", "concept"),
                                    e["a_id"], e["b_id"]))
        elif ev == "pair_channel_certified":
            certs[e["state"]] += 1
            if (e.get("n_events_a", -1) == 0
                    or e.get("n_events_b", -1) == 0):
                one_sided += 1
        elif ev == "pair_monitor_closed":
            closed[e["reason"]] += 1
        elif ev == "match_committed":
            commit[(e["tick"], e["token_idx"])] = e["concept_id"]

    # concept -> majority ground-truth sub-kind label (truth join).
    votes = collections.defaultdict(collections.Counter)
    tp = os.path.join(run_dir, "truth.jsonl")
    if os.path.exists(tp):
        for line in open(tp):
            t = json.loads(line)
            for tok in t["tokens"]:
                cid = commit.get((t["tick"], tok["idx"]))
                if cid is None:
                    continue
                label = tok["object_id"].split("#")[0]
                votes[cid][label] += 1
    label_of = {c: v.most_common(1)[0][0] for c, v in votes.items()}

    k15_dirty = []
    for tick, tier, a, b in full_merges:
        if tier != "concept":
            continue
        la, lb = label_of.get(a), label_of.get(b)
        if la is not None and lb is not None and la != lb:
            k15_dirty.append((tick, a, la, b, lb))

    print("== %s  (routes=%r)" % (os.path.basename(run_dir), routes))
    print("   nominated %d  closed %s" % (nominated, dict(closed)))
    print("   shapes: %s" % dict(shapes))
    print("   certificates: %s  one-sided: %d" % (dict(certs), one_sided))
    print("   CERTIFIED FULL MERGES: %d" % len(full_merges))
    for tick, tier, a, b in full_merges[:20]:
        print("     tick %-6d %s pair (%d=%s, %d=%s)" % (
            tick, tier, a, label_of.get(a, "?"), b, label_of.get(b, "?")))
    if len(full_merges) > 20:
        print("     ... %d more" % (len(full_merges) - 20))
    print("   K15 sub-kind-dirty certified merges: %d %s" % (
        len(k15_dirty), k15_dirty if k15_dirty else ""))
    return len(full_merges), len(k15_dirty)


if __name__ == "__main__":
    total = dirty = 0
    for rd in sys.argv[1:]:
        m, d = census(rd)
        total += m
        dirty += d
    print("TOTAL certified full merges: %d   K15-dirty: %d" % (
        total, dirty))
