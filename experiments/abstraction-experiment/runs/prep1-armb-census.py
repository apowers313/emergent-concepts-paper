"""PREP-1 confirmation census (SCREEN-1 arm b vs arm a control).

Oracle-checked, from artifacts only (charter 2.4 discipline):
  - concept -> ground-truth object attribution by majority over the
    (match_committed x truth.jsonl) join;
  - pair-monitor census per oracle pair class (SAME-KIND-DIFF-IND,
    SAME-OBJECT lineage via pair_oracle.json, CROSS-KIND);
  - the previously-starved kind pairs' per-stream event counts,
    before (arm a) and after (arm b);
  - every merge / hoist / dissolution oracle-checked (members'
    ground-truth individual ids; SAME-OBJECT pairs labeled -- they
    are dedup, NEVER a kind parent);
  - contamination watch: second-stream events vs the stream owner's
    own commit supply.

Run:  PYTHONHASHSEED=0 python3 runs/prep1-armb-census.py
"""

import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = {
    "arm-a": os.path.join(HERE, "prep1-threetier-t4000-s1-rabcde-arma"),
    "arm-b": os.path.join(HERE, "prep1-threetier-t4000-s1-rabcde-armb"),
}


def load(run_dir):
    events = [json.loads(l) for l in
              open(os.path.join(run_dir, "events.jsonl"))]
    truth = {}
    for l in open(os.path.join(run_dir, "truth.jsonl")):
        line = json.loads(l)
        for t in line["tokens"]:
            truth[(line["tick"], t["idx"])] = (t["object_id"], t["kind"])
    oracle = json.load(open(os.path.join(run_dir, "pair_oracle.json")))
    onto = json.load(open(os.path.join(run_dir, "ontology.json")))
    return events, truth, oracle, onto


def resolve_fn(onto):
    alias = {}
    for cid, c in onto["concepts"].items():
        if c.get("alias_of") is not None:
            alias[int(cid)] = int(c["alias_of"])

    def resolve(cid):
        seen = set()
        while cid in alias and cid not in seen:
            seen.add(cid)
            cid = alias[cid]
        return cid
    return resolve


def attribution(events, truth):
    """concept (RAW id) -> Counter(object_id); plus commits per raw id."""
    att = defaultdict(Counter)
    for ev in events:
        if ev["ev"] != "match_committed":
            continue
        key = (ev["tick"], ev["token_idx"])
        if key not in truth:
            continue
        att[ev["concept_id"]][truth[key][0]] += 1
    return att


def modal_obj(att, cid):
    c = att.get(cid)
    if not c:
        return None
    return c.most_common(1)[0][0]


def pair_class(oa, ob, oracle):
    if oa is None or ob is None:
        return "UNATTRIBUTED"
    if oa == ob:
        return "SAME-CONCEPT-OBJECT"
    lineage = {frozenset((p["a"], p["b"])): p["pair_class"]
               for p in oracle.get("lineage_pairs", [])}
    lp = lineage.get(frozenset((oa, ob)))
    if lp:
        return lp  # SAME-OBJECT re-encounter/molt lineage
    ka = oracle["objects"][oa]["kind"]
    kb = oracle["objects"][ob]["kind"]
    # lineage roots may also join the same object across ids
    ra = oracle["objects"][oa]["lineage_root"]
    rb = oracle["objects"][ob]["lineage_root"]
    if ra == rb:
        return "SAME-OBJECT"
    if ka == kb:
        return "SAME-KIND-DIFF-IND"
    ga = oracle["objects"][oa].get("group_chain", [])
    gb = oracle["objects"][ob].get("group_chain", [])
    shared = [g for g in ga[1:] if g in gb[1:]]
    if shared:
        return "SAME-FAMILY(%s)" % shared[0]
    return "CROSS-KIND"


def main():
    for arm, run_dir in RUNS.items():
        events, truth, oracle, onto = load(run_dir)
        res = resolve_fn(onto)
        att = attribution(events, truth)
        print("=" * 72)
        print("%s  (%s)" % (arm, os.path.basename(run_dir)))
        print("=" * 72)

        def label(cid):
            o = modal_obj(att, cid)
            n = sum(att.get(cid, Counter()).values())
            return "%d[%s,%d commits]" % (cid, o, n)

        # ---- pair monitors, concept tier ----
        pairs = {}
        for ev in events:
            if ev["ev"] == "pair_nominated" and ev["tier"] == "concept" \
                    and not ev.get("dissolution_monitor"):
                key = (min(ev["a_id"], ev["b_id"]),
                       max(ev["a_id"], ev["b_id"]))
                pairs.setdefault(key, {
                    "nominated": 0, "fires": [], "cert": Counter(),
                    "cert_n": {}, "closed": None, "class": None})
                pairs[key]["nominated"] += 1
        for ev in events:
            if ev.get("tier") != "concept":
                continue
            key = (min(ev.get("a_id", -1), ev.get("b_id", -1)),
                   max(ev.get("a_id", -1), ev.get("b_id", -1)))
            if key not in pairs:
                continue
            p = pairs[key]
            if ev["ev"] == "consolidation_fired":
                p["fires"].append((ev["tick"], ev["shape"],
                                   bool(ev.get("starved"))))
            elif ev["ev"] == "pair_channel_certified":
                p["cert"][ev["state"]] += 1
                p["cert_n"][ev["channel"]] = (ev.get("n_events_a"),
                                              ev.get("n_events_b"))
            elif ev["ev"] == "pair_monitor_closed":
                p["closed"] = (ev["tick"], ev["reason"],
                               ev.get("n_events_a"),
                               ev.get("n_events_b"))
        cls_count = Counter()
        for (a, b), p in sorted(pairs.items()):
            oa, ob = modal_obj(att, a), modal_obj(att, b)
            p["class"] = pair_class(oa, ob, oracle)
            cls_count[p["class"]] += 1
        print("concept-tier peer pairs nominated: %d" % len(pairs))
        for k, v in sorted(cls_count.items()):
            print("  %-24s %d" % (k, v))

        starved_fires = sum(1 for p in pairs.values()
                            for f in p["fires"] if f[2])
        nonstarved = sum(1 for p in pairs.values()
                         for f in p["fires"] if not f[2])
        print("consolidation fires: %d starved / %d non-starved"
              % (starved_fires, nonstarved))

        # ---- the kind pairs of the primary bar ----
        print("\nSAME-KIND-DIFF-IND pairs (the starved class):")
        for (a, b), p in sorted(pairs.items()):
            if p["class"] != "SAME-KIND-DIFF-IND":
                continue
            cn = p["cert_n"]
            na = max((v[0] or 0) for v in cn.values()) if cn else None
            nb = max((v[1] or 0) for v in cn.values()) if cn else None
            print("  pair (%s, %s)" % (label(a), label(b)))
            print("    certificates %s; per-channel stream counts at "
                  "certification max (a=%s, b=%s)"
                  % (dict(p["cert"]) or "{}", na, nb))
            fires = Counter((f[1], "starved" if f[2] else "fed")
                            for f in p["fires"])
            print("    fires: %s   closed: %s"
                  % (dict(fires) or "{}", p["closed"]))

        # ---- SAME-OBJECT lineage pairs (dedup class) ----
        print("\nSAME-OBJECT / lineage pairs (dedup class, not kind):")
        for (a, b), p in sorted(pairs.items()):
            if "SAME-OBJECT" not in p["class"]:
                continue
            print("  pair (%s, %s) certs %s fires %d closed %s"
                  % (label(a), label(b), dict(p["cert"]) or "{}",
                     len(p["fires"]), p["closed"]))

        # ---- structural edits, oracle-checked ----
        print("\nstructural edits (oracle-checked):")
        for ev in events:
            if ev["ev"] == "merge":
                a, b = ev.get("survivor_id"), ev.get("absorbed_id")
                if a is None:
                    ks = [k for k in ev if k.endswith("_id")]
                    print("  merge fields:", ks, ev)
                    continue
                oa, ob = modal_obj(att, a), modal_obj(att, b)
                print("  t%-5d MERGE survivor=%s absorbed=%s class=%s"
                      % (ev["tick"], label(a), label(b),
                         pair_class(oa, ob, oracle)))
            elif ev["ev"] == "hoist":
                pid = ev.get("parent_id")
                kids = ev.get("child_ids") or [ev.get("a_id"),
                                               ev.get("b_id")]
                kids = [k for k in kids if k is not None]
                objs = [modal_obj(att, k) for k in kids]
                cls = (pair_class(objs[0], objs[1], oracle)
                       if len(objs) == 2 else str(objs))
                print("  t%-5d HOIST parent=%d children=%s class=%s "
                      "shared=%s fired_by=%s"
                      % (ev["tick"], pid,
                         [label(k) for k in kids], cls,
                         ev.get("shared_channels",
                                ev.get("shared")), ev.get("fired_by")))
            elif ev["ev"] in ("dissolution", "eviction"):
                print("  t%-5d %s %s" % (ev["tick"], ev["ev"].upper(),
                                         {k: ev[k] for k in ev
                                          if k.endswith("_id")}))

        # ---- surviving parents at end of run, oracle-checked ----
        print("\nfinal parents (ontology.json):")
        any_parent = False
        for cid, c in sorted(onto["concepts"].items(), key=lambda x:
                             int(x[0])):
            if c.get("alias_of") is not None or not c.get("child_ids"):
                continue
            kids = [res(k) for k in c["child_ids"]]
            kids = sorted(set(kids))
            objs = [modal_obj(att, k) for k in kids]
            cls = (pair_class(objs[0], objs[1], oracle)
                   if len(objs) == 2 else str(objs))
            any_parent = True
            print("  parent %s children %s -> members %s CLASS=%s"
                  % (cid, kids, objs, cls))
        if not any_parent:
            print("  (none)")

        # ---- contamination watch (arm b): second-stream fill vs own
        #      commit supply on the kind pairs ----
        commits = {cid: sum(cnt.values()) for cid, cnt in att.items()}
        print("\ncontamination watch (stream fill vs own commits):")
        for (a, b), p in sorted(pairs.items()):
            if p["class"] not in ("SAME-KIND-DIFF-IND",):
                continue
            cn = p["cert_n"]
            na = max((v[0] or 0) for v in cn.values()) if cn else 0
            nb = max((v[1] or 0) for v in cn.values()) if cn else 0
            print("  (%d,%d): commits a=%d b=%d; certified per-channel "
                  "stream events a=%d b=%d"
                  % (a, b, commits.get(a, 0), commits.get(b, 0),
                     na, nb))
        print()


if __name__ == "__main__":
    main()
