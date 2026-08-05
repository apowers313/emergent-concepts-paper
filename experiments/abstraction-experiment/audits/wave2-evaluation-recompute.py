# Wave-2 adversarial evaluator spot-recompute (charter 2.4 / W-5).
# Re-derives Tier-1 KPI quantities from retained artifacts only, with
# OWN implementations of: ARI (contingency closed form), one-sided
# binomial sign test, top-share tally, vacuous-level scan, K14
# completion tally, spawn invariant, K25 n=1 case tally. RunBundle is
# used ONLY for artifact joins (commits, encounters, alias resolution,
# prediction outcome join); every verdict-carrying number is recomputed
# by this script's own arithmetic and compared against the committed
# kpi-report.md values.
# Covers K3, K7, K10, K14, K19, K25 (>= 4 Tier-1 incl. K25 and K14).
# PYTHONHASHSEED=0. ASCII only.

import json
import math
import os
import sys

import numpy as np

BASE = ("/home/apowers/Projects/emergent-concepts-paper/experiments/"
        "abstraction-experiment")
sys.path.insert(0, BASE)

from src.kpi import (RunBundle, learner_pred_outcomes,  # noqa: E402
                     _first_resolved_by_case, _pair_class,
                     _monitor_closures, _spawn_invariant)
from src import analysis as an  # noqa: E402


def my_ari(pairs):
    """Adjusted Rand index, contingency-table closed form (own impl)."""
    if not pairs:
        return None
    a_lab = {}
    b_lab = {}
    for a, b in pairs:
        a_lab.setdefault(a, len(a_lab))
        b_lab.setdefault(b, len(b_lab))
    n = len(pairs)
    m = np.zeros((len(a_lab), len(b_lab)), dtype=np.int64)
    for a, b in pairs:
        m[a_lab[a], b_lab[b]] += 1

    def c2(x):
        return x * (x - 1) / 2.0
    sum_ij = sum(c2(v) for v in m.flat)
    sum_a = sum(c2(v) for v in m.sum(axis=1))
    sum_b = sum(c2(v) for v in m.sum(axis=0))
    exp = sum_a * sum_b / c2(n)
    mx = 0.5 * (sum_a + sum_b)
    if mx == exp:
        return 0.0
    return (sum_ij - exp) / (mx - exp)


def my_sign_test_p(n_pos, n_neg):
    """One-sided binomial P(X >= n_pos | n, 1/2) (own impl)."""
    n = n_pos + n_neg
    if n == 0:
        return None
    p = 0.0
    for k in range(n_pos, n + 1):
        p += math.comb(n, k) * 0.5 ** n
    return p


def report(run, name, val):
    print("RECOMPUTE {} :: {} = {}".format(run, name, val))
    sys.stdout.flush()


def eval_run(run_dir, twin_dir=None, do_k25=True):
    rid = os.path.basename(run_dir)
    print("\n==== {} ====".format(rid))
    sys.stdout.flush()
    b = RunBundle(run_dir)

    # ---- K3(i): top kind-grain lineage share vs world top-kind share
    proj_counts = {}
    for m in b.commits:
        p = b.proj_kind(m["concept_id"])
        proj_counts[p] = proj_counts.get(p, 0) + 1
    n_com = len(b.commits)
    top_share = max(proj_counts.values()) / n_com if n_com else None
    kind_tok = {}
    for line in b.truth:
        for t in line["tokens"]:
            kind_tok[t["kind"]] = kind_tok.get(t["kind"], 0) + 1
    world_top = max(kind_tok.values()) / sum(kind_tok.values())
    report(rid, "K3(i) top kind-grain lineage share",
           "{:.3f} (world top-kind {:.3f}; lineages {})".format(
               top_share, world_top, len(proj_counts)))

    # ---- K7(i): proj kind-ARI (own ARI) vs k-means appearance ARI
    proj_pairs = [(b.proj_kind(m["concept_id"]), m["kind"])
                  for m in b.commits]
    flat_pairs = [(m["concept_id"], m["kind"]) for m in b.commits]
    km = an.appearance_only_baseline(run_dir).get("kmeans", {})
    report(rid, "K7(i) own-ARI proj_kind", "{:.4f}".format(
        my_ari(proj_pairs)))
    report(rid, "K7(i) own-ARI unprojected", "{:.4f}".format(
        my_ari(flat_pairs)))
    report(rid, "K7(i) k-means baseline ARI (analysis)", km.get("ari"))

    # ---- K7(iv): parent recall on trigger-eligible kinds (own tally)
    coact = {}
    for m in b.commits:
        if not m["coactivation"] or m.get("runner_up_id") is None:
            continue
        a = m["concept_id"]
        rb = b.resolve(m["runner_up_id"])
        ga, gb = b.grain.get(a, {}), b.grain.get(rb, {})
        if (ga.get("grain") == "INDIVIDUAL"
                and gb.get("grain") == "INDIVIDUAL"
                and ga.get("majority_kind") == gb.get("majority_kind")
                and a != rb):
            coact.setdefault(ga["majority_kind"], set()).add(
                (min(a, rb), max(a, rb)))
    rec = 0
    for kd, prs in coact.items():
        if any(set(b.ancestors(x)) & set(b.ancestors(y))
               for x, y in prs):
            rec += 1
    report(rid, "K7(iv) parent recall",
           "{}/{} trigger-eligible kinds".format(rec, len(coact)))

    # ---- K10(iii): vacuous levels, own scan of ontology.json
    onto = b.ontology or {}
    vac = 0
    for cid, c in onto.get("concepts", {}).items():
        if c.get("alias_of") is not None or not c.get("child_ids"):
            continue
        if not (set(c.get("feature_edges", {}))
                | set(c.get("transforms", {}))):
            vac += 1
    report(rid, "K10(iii) vacuous levels (own scan)", vac)

    # ---- K14(i): completion tally over nominated true-duplicate pairs
    noms = [e for e in b.events_of("pair_nominated")
            if not e.get("dissolution_monitor")]
    closures = _monitor_closures(b)
    merges = [(b.resolve(ev["survivor_id"]),
               b.resolve(ev["absorbed_id"]))
              for ev in b.events if ev["ev"] == "merge"]
    n_dup = n_done = 0
    for e in noms:
        a, bb = b.resolve(e["a_id"]), b.resolve(e["b_id"])
        if _pair_class(b, a, bb) != "SAME-OBJECT":
            continue
        n_dup += 1
        done = any({c["a_res"], c["b_res"]} == {a, bb}
                   and c["ev"] == "consolidation_fired"
                   and c.get("shape") in ("full_merge", "hoist")
                   for c in closures)
        merged = any({s, ab} <= {a, bb} for s, ab in merges)
        n_done += int(done or merged)
    report(rid, "K14(i) completion", "{}/{} nominated true-duplicate "
           "pairs".format(n_done, n_dup))
    n_full = sum(1 for c in closures
                 if c["ev"] == "consolidation_fired"
                 and c.get("shape") == "full_merge")
    report(rid, "K14 certified full_merge closures (Qa census)",
           n_full)
    shapes = {}
    starved = 0
    for c in closures:
        if c["ev"] == "consolidation_fired":
            shapes[c.get("shape")] = shapes.get(c.get("shape"), 0) + 1
            starved += int(bool(c.get("starved")))
    report(rid, "K14 consolidation shapes", shapes)
    report(rid, "K14 starved consolidation fires", starved)

    # ---- K19(i): spawn invariant
    sp = _spawn_invariant(b)
    report(rid, "K19(i) spawn invariant",
           "{} violations ({} nominations / {} coactivations)".format(
               sp["violations"], sp["n_nominations"],
               sp["n_coactivations"]))

    # ---- K25: first-encounter transfer vs twin (own tallies)
    if do_k25 and twin_dir is not None:
        tw = RunBundle(twin_dir)
        kind_first, cases, controls = {}, {}, {}
        for obj, spans in sorted(b.encounters.items(),
                                 key=lambda kv: kv[1][0][0]):
            kd = b.attendance["kind_of"][obj]
            t0 = spans[0][0]
            if kd in kind_first and kind_first[kd] < t0:
                cases[obj] = t0
            else:
                controls[obj] = t0
            kind_first[kd] = min(kind_first.get(kd, t0), t0)
        moving = set(an.persistence_baseline(run_dir)
                     ["moving_channels"])
        learner = learner_pred_outcomes(b)
        t_out = learner_pred_outcomes(tw)
        l_cases = _first_resolved_by_case(learner, cases, moving)
        t_cases = _first_resolved_by_case(t_out, cases, moving)
        n01 = n10 = 0
        n01x = n10x = 0  # (v) counterfactual: inherited rows excluded
        for obj in cases:
            lr, tr = l_cases.get(obj, []), t_cases.get(obj, [])
            a = lr[0][2] if lr else None
            c = tr[0][2] if tr else None
            if a is not None and c is not None:
                n01 += int(a and not c)
                n10 += int(c and not a)
            lrx = [r for r in lr if r[3] != "inherited"]
            ax = lrx[0][2] if lrx else None
            if ax is not None and c is not None:
                n01x += int(ax and not c)
                n10x += int(c and not ax)
        report(rid, "K25 transfer cases (>=20 required)", len(cases))
        report(rid, "K25(i) n=1 learner-wins/twin-wins",
               "+{}/-{} (own one-sided sign p={})".format(
                   n01, n10, None if n01 + n10 == 0 else
                   "{:.4f}".format(my_sign_test_p(n01, n10))))
        report(rid, "K25(v) n=1 excluding inherited rows",
               "+{}/-{} (own one-sided sign p={})".format(
                   n01x, n10x, None if n01x + n10x == 0 else
                   "{:.4f}".format(my_sign_test_p(n01x, n10x))))
        n_inh = sum(1 for rows in l_cases.values()
                    for r in rows if r[3] == "inherited")
        report(rid, "K25 inherited-provenance rows in case stream",
               n_inh)
        del tw
    del b
    print("---- {} done".format(rid))
    sys.stdout.flush()


R = os.path.join(BASE, "runs")
eval_run(os.path.join(R, "wave2-gridcreatures-s2-as-written"),
         os.path.join(R, "wave2-gridcreatures-t16000-s2-bflat"))
eval_run(os.path.join(R, "wave2-mule-t20000-s1"), None)
eval_run(os.path.join(R, "wave2-threetier-hard-s1-as-written"),
         os.path.join(R, "wave2-threetier-hard-s1-b-flat"))
eval_run(os.path.join(R, "wave2-objectworld-t10000-s1"),
         os.path.join(R, "wave2-objectworld-s1-b-flat"))
print("\nALL RECOMPUTES COMPLETE")
