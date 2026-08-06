# judge-ru-census.py -- adversarial judge's OWN census for the R10
# runner-up consolidation variant (independent of tmp/ruvar-census.py).
# Per run: structural events (hoist/merge/dissolution/eviction) labeled
# by ground truth at three grains (kind = truth 'kind' field, subkind =
# object_id prefix before '#', individual = majority object_id),
# challenge_died split by kind relation, final standing parents from
# ontology.json with kind composition, consolidation fire shapes.
# Usage: PYTHONHASHSEED=0 python3 judge-ru-census.py RUN_DIR ...
# ASCII only. Read-only over run artifacts.
import collections
import json
import os
import sys


def census(run_dir):
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    commit = {}
    hoists, merges, dissolutions, evictions, deaths = [], [], [], [], []
    shapes = collections.Counter()
    starved = 0
    for line in open(os.path.join(run_dir, "events.jsonl")):
        e = json.loads(line)
        ev = e.get("ev")
        if ev == "match_committed":
            commit[(e["tick"], e["token_idx"])] = e["concept_id"]
        elif ev == "hoist":
            hoists.append(e)
        elif ev == "merge":
            merges.append(e)
        elif ev == "dissolution":
            dissolutions.append(e)
        elif ev == "eviction":
            evictions.append(e)
        elif ev == "challenge_died":
            deaths.append(e)
        elif ev == "consolidation_fired":
            shapes[e["shape"]] += 1
            if e.get("starved"):
                starved += 1

    kind_votes = collections.defaultdict(collections.Counter)
    sub_votes = collections.defaultdict(collections.Counter)
    ind_votes = collections.defaultdict(collections.Counter)
    for line in open(os.path.join(run_dir, "truth.jsonl")):
        t = json.loads(line)
        for tok in t["tokens"]:
            cid = commit.get((t["tick"], tok["idx"]))
            if cid is None:
                continue
            kind_votes[cid][tok["kind"]] += 1
            sub_votes[cid][tok["object_id"].split("#")[0]] += 1
            ind_votes[cid][tok["object_id"]] += 1

    def lab(votes, c):
        v = votes.get(c)
        return v.most_common(1)[0][0] if v else None

    print("== %s  consolidation=%r routes=%r" % (
        os.path.basename(run_dir), cfg.get("consolidation"),
        cfg.get("routes")))
    print("   fire shapes: %s  (starved %d)" % (dict(shapes), starved))

    for e in hoists:
        a, b = e["child_a"], e["child_b"]
        ka, kb = lab(kind_votes, a), lab(kind_votes, b)
        ia, ib = lab(ind_votes, a), lab(ind_votes, b)
        rel = ("CROSS-KIND" if ka != kb else
               ("same-kind cross-individual" if ia != ib
                else "same-individual"))
        print("   HOIST t%d parent %d <- %d(%s=%s) + %d(%s=%s)  [%s]"
              % (e["tick"], e["parent_id"], a, ka, ia, b, kb, ib, rel))
    for e in merges:
        s, x = e["survivor_id"], e["absorbed_id"]
        ss, sx = lab(sub_votes, s), lab(sub_votes, x)
        i_s, i_x = lab(ind_votes, s), lab(ind_votes, x)
        rel = ("K15-DIRTY(subkind %s vs %s)" % (ss, sx) if ss != sx
               else ("same-subkind cross-individual %s|%s" % (i_s, i_x)
                     if i_s != i_x else "same-individual %s" % i_s))
        print("   MERGE t%d %d <- %d  [%s]" % (e["tick"], s, x, rel))
    for e in dissolutions:
        print("   DISSOLUTION t%d parent %d child %d" % (
            e["tick"], e["parent_id"], e["child_id"]))
    for e in evictions:
        print("   EVICTION t%d parent %d child %d" % (
            e["tick"], e["parent_id"], e["child_id"]))

    drel = collections.Counter()
    for e in deaths:
        ka, kb = lab(kind_votes, e["a_id"]), lab(kind_votes, e["b_id"])
        ia, ib = lab(ind_votes, e["a_id"]), lab(ind_votes, e["b_id"])
        drel["cross-kind" if ka != kb else
             ("same-kind cross-ind" if ia != ib else "same-ind")] += 1
    print("   challenge_died %d  %s" % (len(deaths), dict(drel)))

    onto = json.load(open(os.path.join(run_dir, "ontology.json")))
    n_parents, n_cross = 0, 0
    for cid, c in onto["concepts"].items():
        ch = c.get("child_ids") or []
        if not ch:
            continue
        n_parents += 1
        kids = set()
        for k in ch:
            kk = lab(kind_votes, k)
            if kk:
                kids.add(kk)
        pk = lab(kind_votes, int(cid))
        tag = "cross-kind" if len(kids) > 1 else "single-kind"
        if len(kids) > 1:
            n_cross += 1
        print("   FINAL PARENT %s children %s kinds %s parent-commit-kind %s [%s]"
              % (cid, ch, sorted(kids), pk, tag))
    print("   final parents %d (cross-kind-children %d)" % (n_parents,
                                                            n_cross))
    print()


for d in sys.argv[1:]:
    census(d)
