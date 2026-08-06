"""RU-VAR-1 confirmation census: consolidation shapes, formation
timeline, parent census with ground-truth kinds, K15 sub-kind-dirty
merges, refutations. Read-only over run artifacts. ASCII."""
import collections
import json
import os
import sys


def census(run_dir):
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    shapes = collections.Counter()
    fires = []            # (tick, shape, a, b)
    hoists = []           # (tick, parent, a, b, fired_by)
    merges = []           # (tick, surv, absd)
    dissolutions = []
    challenge_died = 0
    nominated = 0
    closed = collections.Counter()
    commit = {}
    for line in open(os.path.join(run_dir, "events.jsonl")):
        e = json.loads(line)
        ev = e["ev"]
        if ev == "pair_nominated" and e.get("tier") == "concept":
            nominated += 1
        elif ev == "consolidation_fired" and e.get("tier") == "concept":
            shapes[e["shape"] + ("/starved" if e.get("starved")
                                 else "")] += 1
            fires.append((e["tick"], e["shape"], e["a_id"], e["b_id"]))
        elif ev == "hoist" and e.get("tier") == "concept":
            hoists.append((e["tick"], e["parent_id"], e["child_a"],
                           e["child_b"], e.get("fired_by", "?")))
        elif ev == "merge":
            merges.append((e["tick"], e["survivor_id"],
                           e["absorbed_id"]))
        elif ev == "dissolution" and e.get("tier") == "concept":
            dissolutions.append((e["tick"], e["parent_id"]))
        elif ev == "challenge_died" and e.get("tier") == "concept":
            challenge_died += 1
        elif ev == "pair_monitor_closed" and e.get("tier") == "concept":
            closed[e["reason"]] += 1
        elif ev == "match_committed":
            commit[(e["tick"], e["token_idx"])] = e["concept_id"]

    votes = collections.defaultdict(collections.Counter)
    for line in open(os.path.join(run_dir, "truth.jsonl")):
        t = json.loads(line)
        for tok in t["tokens"]:
            cid = commit.get((t["tick"], tok["idx"]))
            if cid is None:
                continue
            votes[cid][tok["object_id"].split("#")[0]] += 1
    label = {c: v.most_common(1)[0][0] for c, v in votes.items()}

    # K15: sub-kind-dirty MONITOR-ROUTE merges (this variant's merges
    # all fire from the RU verdict path = consolidation_fired events).
    dirty = [(tk, a, label.get(a), b, label.get(b))
             for tk, a, b in merges
             if label.get(a) is not None and label.get(b) is not None
             and label.get(a) != label.get(b)]

    # Final parent census from ontology.json.
    ont = json.load(open(os.path.join(run_dir, "ontology.json")))
    parents = []
    cross_kind = 0
    for cid, c in ont["concepts"].items():
        if c.get("alias_of") is not None:
            continue
        kids = c.get("child_ids") or []
        live_kids = [k for k in kids
                     if str(k) in ont["concepts"]
                     and ont["concepts"][str(k)].get("alias_of") is None]
        if not live_kids:
            continue
        klabels = sorted({label.get(k, "?") for k in live_kids})
        if len([x for x in klabels if x != "?"]) > 1:
            cross_kind += 1
        parents.append((int(cid), label.get(int(cid), "?"),
                        sorted(live_kids), klabels))

    print("== %s  (consolidation=%s routes=%r)" % (
        os.path.basename(run_dir), cfg.get("consolidation", "pairwise"),
        cfg.get("routes", "")))
    print("   concept nominations %d  closures %s  challenge_died %d"
          % (nominated, dict(closed), challenge_died))
    print("   verdict fires: %s" % dict(shapes))
    print("   monitor/verdict hoists (timeline):")
    for tk, p, a, b, by in hoists:
        if by == "monitor":
            print("     tick %-6d parent %d <- (%d=%s, %d=%s)"
                  % (tk, p, a, label.get(a, "?"), b, label.get(b, "?")))
    rec = [h for h in hoists if h[4] == "record"]
    print("   record-route hoists: %d" % len(rec))
    print("   full merges: %d" % len(merges))
    for tk, s, a in merges:
        print("     tick %-6d survivor %d=%s absorbed %d=%s"
              % (tk, s, label.get(s, "?"), a, label.get(a, "?")))
    print("   K15 sub-kind-dirty merges: %d %s" % (len(dirty), dirty))
    print("   dissolutions: %d %s" % (len(dissolutions), dissolutions))
    print("   FINAL live parents: %d  (cross-kind spurious: %d)"
          % (len(parents), cross_kind))
    for cid, lab, kids, klabels in sorted(parents):
        print("     parent %d=%s children %s kinds %s"
              % (cid, lab, kids, klabels))
    pp = ont.get("learner_state", {}).get("pair_pool", {})
    print("   pool: %s" % {k: pp[k] for k in sorted(pp)})
    print()


for rd in sys.argv[1:]:
    census(rd)
