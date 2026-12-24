"""Round-7 adversarial audit verification probe (auditor-owned).

Re-derives, from artifacts only (no learner replay -- BUG-16 does not
apply, but PYTHONHASHSEED=0 is exported by the launch line anyway):

  [MI]   r7-mi-20k-s1 headline + r7-mi-20k-s1-probe wealth twin:
         event censuses, novelty ticks, bifurcation/merge lineage,
         concept-by-subkind commit census (truth join), final live set,
         monitor-supply growth vs chain length, boundary crossings,
         fire->verdict census, fires on sub-kind-pure vs mixed bindings.
  [MULE] r7-mule-20k-s1 + probe twin: novelty ticks, fires by quarter,
         verdict census, behavior-key census, zero-commit live concepts,
         transform totals, merge lambda census.
  [GC]   r7-gc-50k-s4-solo: timing.jsonl throughput + structure-mass
         correlations (including the vs-window-index confound check),
         metrics.jsonl candidate trajectory.

ASCII only. Run once: python3 tmp_r7_audit_verify.py
"""
import json
import math
import os

RUNS = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs"


def lines(path):
    with open(path) as f:
        for ln in f:
            ln = ln.strip()
            if ln:
                yield json.loads(ln)


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return float("nan")
    return sxy / math.sqrt(sxx * syy)


def subkind(obj_id):
    # object_id like "glider-ccw#1" / "drifter#0"
    return obj_id.split("#")[0]


def audit_mi():
    print("=" * 70)
    print("[MI] r7-mi-20k-s1")
    run = os.path.join(RUNS, "r7-mi-20k-s1")
    # truth: tick -> token idx -> object_id
    tok2obj = {}
    for t in lines(os.path.join(run, "truth.jsonl")):
        tok2obj[t["tick"]] = {tk["idx"]: tk["object_id"]
                              for tk in t["tokens"]}
    ev_counts = {}
    novelty_ticks = []
    bifs = []          # (tick, parent, child)
    merges = []        # (tick, survivor, absorbed, lambda)
    verdicts = {}
    fires = []         # (tick, chain, concept)
    commits = {}       # cid -> {subkind: n}
    commits_ind = {}   # cid -> {object_id: n}
    chain_obj = {}     # chain -> {obj: n} (sanity: chains stay 1 object)
    for e in lines(os.path.join(run, "events.jsonl")):
        k = e["ev"]
        ev_counts[k] = ev_counts.get(k, 0) + 1
        if k == "novelty_won":
            novelty_ticks.append(e["tick"])
        elif k == "bifurcation":
            bifs.append((e["tick"], e["parent_concept"], e["new_concept"]))
        elif k == "merge":
            merges.append((e["tick"], e["survivor_id"], e["absorbed_id"],
                           e.get("lambda")))
        elif k == "rearbitration":
            verdicts[e["verdict"]] = verdicts.get(e["verdict"], 0) + 1
        elif k == "monitor_fired":
            fires.append((e["tick"], e["chain_id"], e["concept_id"]))
        elif k == "match_committed":
            obj = tok2obj.get(e["tick"], {}).get(e["token_idx"])
            if obj is None:
                continue
            cid = e["concept_id"]
            sk = subkind(obj)
            commits.setdefault(cid, {})
            commits[cid][sk] = commits[cid].get(sk, 0) + 1
            commits_ind.setdefault(cid, {})
            commits_ind[cid][obj] = commits_ind[cid].get(obj, 0) + 1
            ch = e.get("chain_id")
            if ch is not None:
                chain_obj.setdefault(ch, {})
                chain_obj[ch][obj] = chain_obj[ch].get(obj, 0) + 1
    print("event counts:", dict(sorted(ev_counts.items())))
    print("novelty ticks:", novelty_ticks)
    print("rearbitration verdicts:", verdicts)
    print("bifurcations:", bifs)
    print("merges (tick, surv, abs, lambda):")
    for m in merges:
        print("   ", m)
    children = {c for _, _, c in bifs}
    absorbed = {a for _, _, a, _ in merges}
    print("bifurcation children never absorbed:",
          sorted(children - absorbed))
    lam_zero = [m for m in merges if m[3] is not None
                and abs(m[3]) < 1e-12]
    print("merges with lambda == 0.0:", lam_zero)
    # ontology live set
    onto = json.load(open(os.path.join(run, "ontology.json")))
    concepts = onto.get("concepts", onto)
    live, alias = [], []
    if isinstance(concepts, dict):
        items = concepts.items()
    else:
        items = [(c.get("id"), c) for c in concepts]
    for cid, c in items:
        cid = int(cid)
        if c.get("alias_of") or c.get("absorbed_into"):
            alias.append(cid)
        else:
            live.append(cid)
    print("live concepts:", sorted(live))
    print("alias/absorbed:", sorted(alias))
    print("concept commit census (subkind / top-individual share):")
    for cid in sorted(commits, key=lambda c: -sum(commits[c].values())):
        tot = sum(commits[cid].values())
        inds = commits_ind[cid]
        top_ind, top_n = max(inds.items(), key=lambda kv: kv[1])
        mixed = len([s for s, n in commits[cid].items()
                     if n >= 0.10 * tot]) > 1
        print("  c%-3d %-6s commits %6d  %s  top-ind %s %.3f%s" % (
            cid, "LIVE" if cid in live else "alias", tot,
            dict(sorted(commits[cid].items())), top_ind, top_n / tot,
            "  <-- POOLED-MIXED" if mixed else ""))
    zero_commit_live = [c for c in live if c not in commits]
    print("live concepts with ZERO commits:", zero_commit_live)
    # fires: was the fired binding sub-kind-consistent with the concept's
    # majority commits BEFORE the fire tick? cheap approx: use total-run
    # census majority (report anyway).
    # chains stay single-object?
    multi = [ch for ch, objs in chain_obj.items() if len(objs) > 1]
    print("chains touching >1 object:", multi[:10], "count", len(multi))
    # probe twin wealth stream
    probe = os.path.join(RUNS, "r7-mi-20k-s1-probe")
    key_kinds = {}
    mon = {}   # chain -> dict(n_events, ticks(set), maxW, endW, concept)
    for w in lines(os.path.join(probe, "wealth.jsonl")):
        kk = w["key"][0].split("#")[0]
        key_kinds[kk] = key_kinds.get(kk, 0) + 1
        ch = w["chain"]
        m = mon.setdefault(ch, {"n": 0, "ticks": set(),
                                "maxW": -1e9, "endW": None})
        m["n"] += 1
        m["ticks"].add(w["tick"])
        m["maxW"] = max(m["maxW"], w["W"])
        m["endW"] = w["W"]
    print("probe wealth key-kind census:", dict(sorted(key_kinds.items())))
    multi_tick = sum(1 for m in mon.values() if len(m["ticks"]) > 1)
    print("monitors with events on >1 tick: %d / %d" % (multi_tick,
                                                        len(mon)))
    # chain length via commits per chain
    chain_len = {ch: sum(objs.values()) for ch, objs in chain_obj.items()}
    buckets = [(1, 9), (10, 49), (50, 199), (200, 999), (1000, 10**9)]
    for lo, hi in buckets:
        ns = [mon[ch]["n"] for ch in mon
              if lo <= chain_len.get(ch, 0) <= hi]
        if ns:
            print("  len %5d-%-7d n=%3d mean_events %7.1f max %d" % (
                lo, hi, len(ns), sum(ns) / len(ns), max(ns)))
    glider_chains = [ch for ch, objs in chain_obj.items()
                     if next(iter(objs)).startswith("glider")]
    xs = [chain_len[ch] for ch in glider_chains if ch in mon]
    ys = [mon[ch]["n"] for ch in glider_chains if ch in mon]
    if xs:
        print("glider corr(len, n_events) = %.3f (n=%d)" % (
            pearson(xs, ys), len(xs)))
    boundary = math.log(1.0 / 1e-3)
    crossed = [ch for ch in glider_chains
               if ch in mon and mon[ch]["maxW"] >= boundary]
    print("glider chains that ever crossed boundary %.3f: %d" % (
        boundary, len(crossed)))
    allmax = max((m["maxW"] for m in mon.values()), default=None)
    print("max W any chain:", allmax)
    neg_end = [m["endW"] for m in mon.values() if m["endW"] is not None]
    neg_end.sort()
    print("endW percentiles (min/25/50/75/max): %.1f / %.1f / %.1f / "
          "%.1f / %.1f" % (neg_end[0], neg_end[len(neg_end) // 4],
                           neg_end[len(neg_end) // 2],
                           neg_end[3 * len(neg_end) // 4], neg_end[-1]))


def audit_mule():
    print("=" * 70)
    print("[MULE] r7-mule-20k-s1")
    run = os.path.join(RUNS, "r7-mule-20k-s1")
    ev_counts = {}
    novelty_ticks = []
    fire_ticks = []
    verdicts = {}
    merges = []
    commits = {}
    for e in lines(os.path.join(run, "events.jsonl")):
        k = e["ev"]
        ev_counts[k] = ev_counts.get(k, 0) + 1
        if k == "novelty_won":
            novelty_ticks.append(e["tick"])
        elif k == "monitor_fired":
            fire_ticks.append(e["tick"])
        elif k == "rearbitration":
            verdicts[e["verdict"]] = verdicts.get(e["verdict"], 0) + 1
        elif k == "merge":
            merges.append((e["tick"], e["survivor_id"], e["absorbed_id"],
                           e.get("lambda")))
        elif k == "match_committed":
            cid = e["concept_id"]
            commits[cid] = commits.get(cid, 0) + 1
    print("event counts:", dict(sorted(ev_counts.items())))
    print("novelty ticks:", sorted(novelty_ticks))
    print("novelty after tick 1000:",
          [t for t in novelty_ticks if t > 1000])
    q = 20000 // 4
    by_q = [sum(1 for t in fire_ticks if q * i < t <= q * (i + 1))
            for i in range(4)]
    print("monitor fires by quarter:", by_q, "total", len(fire_ticks))
    print("rearbitration verdicts:", verdicts)
    print("merges:", merges)
    onto = json.load(open(os.path.join(run, "ontology.json")))
    concepts = onto.get("concepts", onto)
    if isinstance(concepts, dict):
        items = list(concepts.items())
    else:
        items = [(c.get("id"), c) for c in concepts]
    live = [int(cid) for cid, c in items
            if not (c.get("alias_of") or c.get("absorbed_into"))]
    n_tf_live = 0
    n_tf_all = 0
    for cid, c in items:
        ntf = len(c.get("transforms", {}))
        n_tf_all += ntf
        if int(cid) in live:
            n_tf_live += ntf
    print("live concepts: %d %s" % (len(live), sorted(live)))
    print("transform entries: live %d / all-nodes %d" % (n_tf_live,
                                                         n_tf_all))
    print("live concepts with ZERO commits:",
          [c for c in live if commits.get(c, 0) == 0])
    probe = os.path.join(RUNS, "r7-mule-20k-s1-probe")
    key_kinds = {}
    mon_ticks = {}
    for w in lines(os.path.join(probe, "wealth.jsonl")):
        kk = w["key"][0].split("#")[0]
        key_kinds[kk] = key_kinds.get(kk, 0) + 1
        mon_ticks.setdefault(w["chain"], set()).add(w["tick"])
    multi = sum(1 for s in mon_ticks.values() if len(s) > 1)
    print("probe wealth key-kind census:", dict(sorted(key_kinds.items())))
    print("monitors with events on >1 tick: %d / %d" % (multi,
                                                        len(mon_ticks)))


def audit_gc():
    print("=" * 70)
    print("[GC] r7-gc-50k-s4-solo")
    run = os.path.join(RUNS, "r7-gc-50k-s4-solo")
    rows = list(lines(os.path.join(run, "timing.jsonl")))
    tps = [r["ticks_per_sec"] for r in rows]
    secs = [r["seconds"] for r in rows]
    print("timing windows: %d; tps first %.2f last %.2f min %.2f" % (
        len(rows), tps[0], tps[-1], min(tps)))
    print("total wall %.1f s" % sum(secs))
    idx = list(range(1, len(rows) + 1))
    for field in ("live_transforms", "relationship_nodes",
                  "timeline_entries", "live_contexts", "live_concepts"):
        vals = [r[field] for r in rows]
        print("  %-19s %6d -> %6d  corr(wall)=%.3f" % (
            field, vals[0], vals[-1], pearson(secs, vals)))
    print("  corr(wall, window index) = %.3f" % pearson(
        secs, [float(i) for i in idx]))
    # least-squares slope of seconds per window vs index
    n = len(idx)
    mx = sum(idx) / n
    my = sum(secs) / n
    sl = (sum((x - mx) * (y - my) for x, y in zip(idx, secs))
          / sum((x - mx) ** 2 for x in idx))
    ss_tot = sum((y - my) ** 2 for y in secs)
    pred = [my + sl * (x - mx) for x in idx]
    ss_res = sum((y - p) ** 2 for y, p in zip(secs, pred))
    print("  linear fit: slope %.3f s/window, R2 %.3f" % (
        sl, 1 - ss_res / ss_tot))
    # candidates from metrics.jsonl per-window
    cands = []
    for m in lines(os.path.join(run, "metrics.jsonl")):
        if "mean_candidates" in m:
            cands.append(m["mean_candidates"])
        elif isinstance(m.get("window"), dict) and \
                "mean_candidates" in m["window"]:
            cands.append(m["window"]["mean_candidates"])
    if cands:
        print("mean candidates: first %.1f last %.1f max %.1f" % (
            cands[0], cands[-1], max(cands)))
    else:
        print("mean candidates: not found in metrics.jsonl "
              "(check schema)")


if __name__ == "__main__":
    audit_mi()
    audit_mule()
    audit_gc()
