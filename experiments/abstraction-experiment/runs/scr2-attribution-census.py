"""SCREEN-2 attribution-matrix census (oracle-checked, artifacts only).

Censuses every cell of the SCREEN-1/PREP-2 attribution matrix on the
three-level world.  Charter 2.4 discipline: NOTHING here reads a
run-owner summary; every number is recomputed from
events.jsonl / truth.jsonl / ontology.json / pair_oracle.json /
hierarchy_truth.json.

Reported per cell (the brief's census list):
  1. GENUINE KIND PARENTS -- a surviving parent whose children's
     committed instances attribute to TWO DIFFERENT ground-truth
     INDIVIDUALS (different lineage_root) of the SAME ground-truth
     kind.  Members' ground-truth ids and kinds are printed, together
     with the hoist's shared/override channel split checked against
     hierarchy_truth's kind-level shared/divergent channels (the
     "kind constants hoisted, size offset left as a child override"
     requirement).
  2. DUPLICATE-LINEAGE parents -- members share a lineage_root
     (molt / scheduled re-encounter).  These are dedup, NOT kind
     parents; counted separately and excluded from (1).
  3. SUPERORDINATE parents -- members span >= 2 distinct kinds that
     share a super-kind in group_chain (the orbiter/walker/stander
     families).
  4. CROSS-KIND-SPURIOUS parents -- members span kinds with no shared
     super-kind.
  5. Parents formed but later dissolved / emptied, with tick.
  6. Max hierarchy depth in the final ontology (true depth on this
     world = 2 levels of parent above a leaf: kind and super-kind).
  7. Co-activation set-size histogram (n_above_novelty on
     match_committed) -- the author's N-ary note.
  Plus: consolidation fires (starved / non-starved), merges
  oracle-classed, and per-cell wall/throughput.

Run:  PYTHONHASHSEED=0 python3 runs/scr2-attribution-census.py
      [run_dir ...]        (default: every runs/scr2-* directory)
"""

import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


# ----------------------------------------------------------------- io

def load(run_dir):
    ev = []
    with open(os.path.join(run_dir, "events.jsonl")) as fh:
        for line in fh:
            ev.append(json.loads(line))
    truth = {}
    with open(os.path.join(run_dir, "truth.jsonl")) as fh:
        for line in fh:
            rec = json.loads(line)
            for t in rec["tokens"]:
                truth[(rec["tick"], t["idx"])] = (t["object_id"],
                                                  t["kind"])
    oracle = json.load(open(os.path.join(run_dir, "pair_oracle.json")))
    htruth = json.load(open(os.path.join(run_dir,
                                         "hierarchy_truth.json")))
    onto = json.load(open(os.path.join(run_dir, "ontology.json")))
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    timing = []
    tpath = os.path.join(run_dir, "timing.jsonl")
    if os.path.exists(tpath):
        timing = [json.loads(l) for l in open(tpath)]
    return ev, truth, oracle, htruth, onto, cfg, timing


def objects_of(oracle):
    """pair_oracle 'objects' is a list of [id, record] pairs."""
    objs = oracle["objects"]
    if isinstance(objs, list):
        return {k: v for k, v in objs}
    return objs


def alias_resolver(onto):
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


# ------------------------------------------------------- attribution

def attribution(events, truth, resolve):
    """resolved concept id -> Counter(ground-truth object id)."""
    att = defaultdict(Counter)
    raw = defaultdict(Counter)
    for e in events:
        if e["ev"] != "match_committed":
            continue
        key = (e["tick"], e["token_idx"])
        if key not in truth:
            continue
        obj = truth[key][0]
        raw[e["concept_id"]][obj] += 1
        att[resolve(e["concept_id"])][obj] += 1
    return att, raw


def modal(counter):
    if not counter:
        return None, 0, 0.0
    obj, n = counter.most_common(1)[0]
    tot = sum(counter.values())
    return obj, tot, (n / tot if tot else 0.0)


# ----------------------------------------------------- classification

def genuine_kind_pairs(objs, OBJ):
    """All (a, b) member pairs that are SAME kind, DIFFERENT
    individual (different lineage_root) -- the primary bar's pair."""
    known = sorted({o for o in objs if o is not None and o in OBJ})
    out = []
    for i in range(len(known)):
        for j in range(i + 1, len(known)):
            a, b = known[i], known[j]
            if (OBJ[a]["kind"] == OBJ[b]["kind"] and
                    OBJ[a]["lineage_root"] != OBJ[b]["lineage_root"]):
                out.append((a, b))
    return out


def classify_members(objs, OBJ):
    """objs = list of ground-truth object ids (one per parent member).

    Returns (class_label, detail).
    """
    known = [o for o in objs if o is not None and o in OBJ]
    if len(known) < len(objs):
        pass  # unattributed members are reported but do not vote
    distinct = sorted(set(known))
    if len(distinct) == 0:
        return "UNATTRIBUTED", ""
    if len(distinct) == 1:
        return "SINGLE-INDIVIDUAL", distinct[0]
    roots = {OBJ[o]["lineage_root"] for o in distinct}
    kinds = {OBJ[o]["kind"] for o in distinct}
    if len(roots) == 1:
        return "DUPLICATE-LINEAGE", sorted(roots)[0]
    if len(kinds) == 1:
        return "GENUINE-KIND", sorted(kinds)[0]
    # more than one kind: is there a shared super-kind?
    chains = [set(OBJ[o].get("group_chain", [])[1:]) for o in distinct]
    shared = set.intersection(*chains) if chains else set()
    if shared:
        return "SUPERORDINATE", sorted(shared)[0]
    return "CROSS-KIND-SPURIOUS", "+".join(sorted(kinds))


# -------------------------------------------------- hierarchy walking

def final_hierarchy(onto, resolve):
    """Return (children_of, parent_of) over LIVE resolved concepts."""
    live = {int(cid) for cid, c in onto["concepts"].items()
            if c.get("alias_of") is None}
    children_of = {}
    parent_of = {}
    for cid, c in onto["concepts"].items():
        cid = int(cid)
        if cid not in live:
            continue
        kids = [resolve(int(k)) for k in (c.get("child_ids") or [])]
        kids = sorted({k for k in kids if k in live and k != cid})
        children_of[cid] = kids
        for k in kids:
            parent_of[k] = cid
    return live, children_of, parent_of


def leaves_under(root, children_of, seen=None):
    if seen is None:
        seen = set()
    if root in seen:
        return []
    seen.add(root)
    kids = children_of.get(root) or []
    if not kids:
        return [root]
    out = []
    for k in kids:
        out.extend(leaves_under(k, children_of, seen))
    return out


def max_depth(children_of, parent_of):
    """Max number of parent EDGES on any root-to-leaf chain."""
    roots = [c for c in children_of
             if c not in parent_of and children_of.get(c)]
    best = 0

    def walk(n, d, seen):
        nonlocal best
        best = max(best, d)
        if n in seen:
            return
        seen = seen | {n}
        for k in children_of.get(n) or []:
            walk(k, d + 1, seen)
    for r in roots:
        walk(r, 0, set())
    return best


# ------------------------------------------------------ kind payload

def kind_channel_truth(htruth):
    """kind name -> (shared channel set, divergent channel set)."""
    out = {}
    for lev in htruth["levels"]:
        name = lev["level_name"]
        if ":" not in name:
            continue
        tier, val = name.split(":", 1)
        out[(tier, val)] = (set(lev.get("shared_channels") or {}),
                            set(lev.get("divergent_channels") or {}))
    return out


def payload_exact(hoist_ev, tier, val, ktruth):
    """True iff every truth-shared channel of the level is hoisted to
    the parent AND every truth-divergent channel is left as a child
    override (the primary bar's 'kind constants hoisted, individual
    size offset left as a child override' clause)."""
    if hoist_ev is None or (tier, val) not in ktruth:
        return False
    shared_t, divergent_t = ktruth[(tier, val)]
    got_shared = {c.split(":", 1)[1] for c in
                  (hoist_ev.get("shared_channels") or [])
                  if c.startswith("f:")}
    got_over = {c.split(":", 1)[1] for c in
                (hoist_ev.get("override_channels") or [])
                if c.startswith("f:")}
    return (not (shared_t - got_shared) and
            not (divergent_t & got_shared) and
            not (divergent_t - got_over))


def payload_check(hoist_ev, tier, val, ktruth):
    """Did the hoist lift the kind constants and leave the individual
    trait as a child override?"""
    if hoist_ev is None:
        return "NO-HOIST-EVENT (record route: shared payload uncertified)"
    key = (tier, val)
    if key not in ktruth:
        return "no truth level for %s:%s" % (tier, val)
    shared_t, divergent_t = ktruth[key]
    got_shared = {c.split(":", 1)[1] for c in
                  (hoist_ev.get("shared_channels") or [])
                  if c.startswith("f:")}
    got_over = {c.split(":", 1)[1] for c in
                (hoist_ev.get("override_channels") or [])
                if c.startswith("f:")}
    missing = sorted(shared_t - got_shared)
    wrong = sorted(divergent_t & got_shared)
    over_ok = sorted(divergent_t & got_over)
    over_missing = sorted(divergent_t - got_over)
    return ("hoisted-shared=%s override=%s | truth shared=%s "
            "divergent=%s || CONSTANTS-MISSING=%s "
            "DIVERGENT-WRONGLY-HOISTED=%s DIVERGENT-AS-OVERRIDE=%s "
            "DIVERGENT-NEITHER=%s"
            % (sorted(got_shared), sorted(got_over),
               sorted(shared_t), sorted(divergent_t),
               missing or "none", wrong or "none",
               over_ok or "none", over_missing or "none"))


# ------------------------------------------------------------- cell

def census(run_dir):
    events, truth, oracle, htruth, onto, cfg, timing = load(run_dir)
    OBJ = objects_of(oracle)
    resolve = alias_resolver(onto)
    att, raw_att = attribution(events, truth, resolve)
    ktruth = kind_channel_truth(htruth)
    live, children_of, parent_of = final_hierarchy(onto, resolve)

    def lab(cid):
        ctr = att.get(cid) or Counter()
        obj, n, pur = modal(ctr)
        kind = OBJ[obj]["kind"] if obj in OBJ else "?"
        top = ",".join("%s:%d" % (o, k) for o, k in ctr.most_common(3))
        return ("c%d[%s/%s n=%d purity=%.2f {%s}]"
                % (cid, obj, kind, n, pur, top))

    hoists = [e for e in events if e["ev"] == "hoist"]
    hoist_by_parent = {}
    for e in hoists:
        hoist_by_parent.setdefault(e["parent_id"], e)
    dissolutions = [e for e in events if e["ev"] == "dissolution"]
    evictions = [e for e in events if e["ev"] == "eviction"]
    merges = [e for e in events if e["ev"] == "merge"]
    fires = [e for e in events if e["ev"] == "consolidation_fired"
             and e.get("tier") == "concept"]

    # ---- surviving parents ----
    parents = [c for c in sorted(children_of) if children_of[c]]
    rows = []
    for p in parents:
        kids = children_of[p]
        leaf = sorted(set(leaves_under(p, children_of)))
        members = [m for m in leaf if m != p]
        objs = [modal(att.get(m) or Counter())[0] for m in members]
        cls, detail = classify_members(objs, OBJ)
        he = hoist_by_parent.get(p)
        route = "monitor-hoist" if he else "record/other"
        c = onto["concepts"].get(str(p), {})
        pl_created_by = set()
        for k in kids:
            kc = onto["concepts"].get(str(k), {})
            plink = kc.get("parent_link") or {}
            if plink.get("parent_id") == p:
                pl_created_by.add(plink.get("created_by"))
        rows.append({
            "parent": p, "kids": kids, "members": members,
            "objs": objs, "class": cls, "detail": detail,
            "hoist": he, "route": route,
            "created_by": sorted(x for x in pl_created_by if x),
            "provenance": c.get("provenance"),
            "gk_pairs": genuine_kind_pairs(objs, OBJ),
        })

    counts = Counter(r["class"] for r in rows)
    n_gk_pair = sum(1 for r in rows if r["gk_pairs"])
    for r in rows:
        tier = ("kind" if r["class"] == "GENUINE-KIND"
                else "super_kind" if r["class"] == "SUPERORDINATE"
                else None)
        r["payload_exact"] = (
            payload_exact(r["hoist"], tier, r["detail"], ktruth)
            if tier else False)
    n_pbar = sum(1 for r in rows
                 if r["class"] == "GENUINE-KIND" and r["payload_exact"])
    n_sbar = sum(1 for r in rows
                 if r["class"] == "SUPERORDINATE" and r["payload_exact"])

    # ---- parents formed then lost ----
    lost = []
    for e in hoists:
        p = e["parent_id"]
        if p not in children_of or not children_of.get(p):
            end = None
            for d in dissolutions:
                if d.get("parent_id") == p:
                    end = ("dissolution", d["tick"])
            if end is None:
                for v in evictions:
                    if v.get("parent_id") == p:
                        end = ("eviction/emptied", v["tick"])
            lost.append((e["tick"], p, e.get("child_a"),
                         e.get("child_b"), end))
    # parents that survive but shrank below 2 members
    shrunk = [r for r in rows if len(r["members"]) < 2]

    # ---- co-activation histogram ----
    coact = Counter()
    for e in events:
        if e["ev"] == "match_committed":
            coact[e.get("n_above_novelty")] += 1

    # ---- merges, oracle-classed ----
    merge_rows = []
    for e in merges:
        a, b = e.get("survivor_id"), e.get("absorbed_id")
        if a is None or b is None:
            continue
        oa = modal(raw_att.get(a) or Counter())[0]
        ob = modal(raw_att.get(b) or Counter())[0]
        cls, detail = classify_members([oa, ob], OBJ)
        # A merge is SANCTIONED only over one individual's lineage.
        # Anything else -- same kind different individual, same family
        # different kind, cross-kind -- is a FALSE merge.
        false_merge = cls not in ("SINGLE-INDIVIDUAL",
                                  "DUPLICATE-LINEAGE", "UNATTRIBUTED")
        merge_rows.append((e["tick"], a, b, oa, ob, cls, false_merge))

    starved = sum(1 for e in fires if e.get("starved"))
    fed = len(fires) - starved
    shapes = Counter(e.get("shape") for e in fires)

    wall = sum(t.get("seconds", 0.0) for t in timing)
    ticks = timing[-1]["window_end_tick"] if timing else None
    tps_first = timing[0].get("ticks_per_sec") if timing else None
    tps_last = timing[-1].get("ticks_per_sec") if timing else None

    # ---- structural churn per 2000-tick window ----
    churn = defaultdict(Counter)
    for e in events:
        if e["ev"] in ("hoist", "dissolution", "eviction", "merge",
                       "adoption"):
            churn[(e["tick"] - 1) // 2000][e["ev"]] += 1
    churn_win = []
    for w in range(0, ((ticks or 0) + 1999) // 2000):
        cc = churn.get(w, Counter())
        churn_win.append(sum(cc.values()))

    # ---- individual purity of committed leaves ----
    leaves = sorted({m for r in rows for m in r["members"]}) or []
    all_leaf = [c for c in live if not (children_of.get(c))]
    pur_rows = []
    for c in all_leaf:
        ctr = att.get(c) or Counter()
        n = sum(ctr.values())
        if n < 50:
            continue
        # lineage-collapsed purity: commits of the same lineage_root
        # count as the same individual
        lin = Counter()
        for o, k in ctr.items():
            lin[OBJ[o]["lineage_root"] if o in OBJ else o] += k
        pur_rows.append((c, n, lin.most_common(1)[0][1] / n))
    tot_n = sum(r[1] for r in pur_rows) or 1
    purity_w = sum(r[1] * r[2] for r in pur_rows) / tot_n
    mongrels = [r for r in pur_rows if r[2] < 0.9]

    return {
        "run_dir": run_dir,
        "arm": cfg["learner"].get("arm"),
        "levers": cfg["learner"].get("levers") or "none",
        "ticks": ticks, "wall_s": wall,
        "live_concepts": len([c for c in live
                              if c not in children_of or
                              True]),
        "n_parents": len(rows), "counts": counts, "rows": rows,
        "n_gk_pair": n_gk_pair, "n_pbar": n_pbar,
        "n_sbar": n_sbar,
        "n_false_merges": sum(1 for m in merge_rows if m[6]),
        "lost": lost, "shrunk": shrunk,
        "max_depth": max_depth(children_of, parent_of),
        "coact": coact, "merges": merge_rows,
        "fires_starved": starved, "fires_fed": fed,
        "shapes": shapes, "n_hoists": len(hoists),
        "n_dissolutions": len(dissolutions),
        "lab": lab, "ktruth": ktruth, "OBJ": OBJ,
        "n_live": len(live),
        "churn_win": churn_win, "purity_w": purity_w,
        "n_scored_leaves": len(pur_rows), "mongrels": mongrels,
        "tps_first": tps_first, "tps_last": tps_last,
    }


def report(c):
    lab = c["lab"]
    OBJ = c["OBJ"]
    print("=" * 74)
    print("CELL arm=%s levers=%s   (%s)"
          % (c["arm"], c["levers"], os.path.basename(c["run_dir"])))
    print("=" * 74)
    print("ticks=%s  wall=%.0fs  live concepts=%d  hoists=%d  "
          "dissolutions=%d" % (c["ticks"], c["wall_s"], c["n_live"],
                               c["n_hoists"], c["n_dissolutions"]))
    print("consolidation fires: %d starved / %d non-starved   shapes=%s"
          % (c["fires_starved"], c["fires_fed"], dict(c["shapes"])))
    print("max hierarchy depth (parent edges, final ontology): %d"
          % c["max_depth"])
    print("surviving parents: %d   %s"
          % (c["n_parents"], dict(c["counts"])))
    print("structural churn per 2k window (hoist+dissolution+eviction+"
          "merge+adoption): %s" % c["churn_win"])
    print("lineage-collapsed individual purity of committed leaves "
          "(n>=50): %.4f over %d leaves; %d below 0.90 %s"
          % (c["purity_w"], c["n_scored_leaves"], len(c["mongrels"]),
             ["c%d:%.2f" % (m[0], m[2]) for m in c["mongrels"]]))
    print("throughput: first window %s tps -> last window %s tps"
          % (c["tps_first"], c["tps_last"]))

    for want in ("GENUINE-KIND", "SUPERORDINATE", "CROSS-KIND-SPURIOUS",
                 "DUPLICATE-LINEAGE", "SINGLE-INDIVIDUAL",
                 "UNATTRIBUTED"):
        sel = [r for r in c["rows"] if r["class"] == want]
        if not sel:
            continue
        print("\n  -- %s parents (%d) --" % (want, len(sel)))
        for r in sel:
            print("    parent c%d  route=%s created_by=%s prov=%s"
                  % (r["parent"], r["route"], r["created_by"],
                     r["provenance"]))
            print("      members: %s"
                  % ", ".join(lab(m) for m in r["members"]))
            kinds = [OBJ[o]["kind"] if o in OBJ else "?"
                     for o in r["objs"]]
            roots = [OBJ[o]["lineage_root"] if o in OBJ else "?"
                     for o in r["objs"]]
            print("      ground-truth individuals=%s kinds=%s "
                  "lineage_roots=%s" % (r["objs"], kinds, roots))
            if want in ("GENUINE-KIND", "SUPERORDINATE"):
                tier = ("kind" if want == "GENUINE-KIND"
                        else "super_kind")
                print("      payload: %s"
                      % payload_check(r["hoist"], tier, r["detail"],
                                      c["ktruth"]))
            if r["gk_pairs"]:
                print("      GENUINE-KIND MEMBER PAIRS PRESENT: %s"
                      % r["gk_pairs"])
                if want != "GENUINE-KIND":
                    print("      payload: %s"
                          % payload_check(
                              r["hoist"], "kind",
                              OBJ[r["gk_pairs"][0][0]]["kind"],
                              c["ktruth"]))
            if r["hoist"]:
                print("      hoist t%d fired_by=%s"
                      % (r["hoist"]["tick"],
                         r["hoist"].get("fired_by")))

    if c["lost"]:
        print("\n  -- parents FORMED then LOST (%d) --" % len(c["lost"]))
        for (t, p, a, b, end) in c["lost"]:
            print("    hoist t%-6d parent c%d over (c%s, c%s) -> %s"
                  % (t, p, a, b, end or "absent from final ontology"))
    if c["shrunk"]:
        print("\n  -- surviving parents with < 2 live members (%d) --"
              % len(c["shrunk"]))
        for r in c["shrunk"]:
            print("    parent c%d members=%s" % (r["parent"],
                                                 r["members"]))

    if c["merges"]:
        print("\n  -- merges, oracle-classed (%d; %d FALSE) --"
              % (len(c["merges"]), c["n_false_merges"]))
        for (t, a, b, oa, ob, cls, false) in c["merges"]:
            print("    t%-6d survivor c%d[%s] absorbed c%d[%s]  %s%s"
                  % (t, a, oa, b, ob, cls,
                     "  <== FALSE MERGE" if false else ""))
    else:
        print("\n  -- merges: none --")

    tot = sum(c["coact"].values()) or 1
    print("\n  -- co-activation set size (n_above_novelty) histogram --")
    for k in sorted(c["coact"], key=lambda x: (x is None, x)):
        print("    |set|=%-4s %8d  %5.1f%%"
              % (k, c["coact"][k], 100.0 * c["coact"][k] / tot))
    print()


def main():
    args = sys.argv[1:]
    if args:
        dirs = args
    else:
        dirs = sorted(os.path.join(HERE, d) for d in os.listdir(HERE)
                      if d.startswith("scr2-tt-") and
                      os.path.isdir(os.path.join(HERE, d)))
    cells = []
    for d in dirs:
        try:
            c = census(d)
        except Exception as exc:  # report, do not hide
            print("!! %s FAILED: %r" % (d, exc))
            continue
        cells.append(c)
        report(c)

    # ---------------- compact matrix ----------------
    print("=" * 118)
    print("SCREEN-2 ATTRIBUTION MATRIX -- threetier, seed 1, 8000 ticks")
    print("=" * 118)
    hdr = ("%-8s %-11s %6s %6s %6s %6s %6s %6s %6s %6s %6s %6s %6s %6s "
           "%6s %6s %6s"
           % ("arm", "levers", "GENKD", "PBAR", "GKPAIR", "SUPER",
              "SBAR", "XKIND", "DUPLIN", "SINGL", "PARENT", "LOST",
              "DEPTH", "MERGE", "FALSEM", "FIRE-S", "FIRE-F"))
    print(hdr)
    print("-" * len(hdr))
    for c in cells:
        print("%-8s %-11s %6d %6d %6d %6d %6d %6d %6d %6d %6d %6d %6d "
              "%6d %6d %6d %6d"
              % (c["arm"], c["levers"],
                 c["counts"].get("GENUINE-KIND", 0),
                 c["n_pbar"], c["n_gk_pair"],
                 c["counts"].get("SUPERORDINATE", 0), c["n_sbar"],
                 c["counts"].get("CROSS-KIND-SPURIOUS", 0),
                 c["counts"].get("DUPLICATE-LINEAGE", 0),
                 c["counts"].get("SINGLE-INDIVIDUAL", 0),
                 c["n_parents"], len(c["lost"]), c["max_depth"],
                 len(c["merges"]), c["n_false_merges"],
                 c["fires_starved"], c["fires_fed"]))
    print("\nGENKD = surviving parent over >= 2 DIFFERENT ground-truth "
          "individuals (different lineage_root) of the SAME kind.")
    print("DUPLIN = parent over one individual's lineage "
          "(molt / re-encounter duplicate) -- dedup, NOT a kind "
          "parent.")
    print("GKPAIR = surviving parents containing AT LEAST ONE genuine "
          "kind member pair (superset of GENKD; a mixed parent that "
          "also spans kinds counts here but not in GENKD).")
    print("LOST = parents hoisted during the run that are absent or "
          "childless in the final ontology.")
    print("PBAR = GENKD parents that ALSO pass the payload check "
          "(every kind constant hoisted, every divergent channel -- "
          "the size offset -- left as a child override).  SBAR = the "
          "same check at the super-kind level.")
    print("FALSEM = merges whose two sides are not the same "
          "individual/lineage (K15 guard counterpart).")


if __name__ == "__main__":
    main()
