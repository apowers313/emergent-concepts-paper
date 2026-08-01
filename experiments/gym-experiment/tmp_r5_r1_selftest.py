"""Round-5 remediation R1 selftest: ruling #11 Relationship structure.

Checks (ASCII, deterministic, no RNG):
  1.  acquire_context births first-class RelationshipNodes registered in
      Ontology.relationships; aggregation Beta (2,1); NG on the node.
  2.  Derived membership: derived_members / derived_member_crit noisy-OR.
  3.  Multiplicity-only ladders: rung 1 never scores; k=0 scores 0.
  4.  Missing-participant pricing: unmeasured aggregated relation scores
      the aggregation absent term REGARDLESS of endpoint presence.
  5.  Priming derived from relations (matching.Matcher._priming).
  6.  Concept merge re-references RelationshipNode args; collision pools
      and drops the absorbed node from the registry.
  7.  Context merge: moved aggregation keeps its node; pooled pair drops
      the absorbed node.
  8.  Detector views: FrozenContextView/LiveContextView/Shadow member
      crits derived from relations; _null_covers derived for members.
  9.  Shadow bifurcation materialization mints registered nodes.
  10. Context Lambda: rung-1-only overlap defers (no membership channel);
      relation channels adjudicate.
  11. Ontology.dump serializes the relationships registry and rel_id
      references on aggregation edges.

Run: python3 tmp_r5_r1_selftest.py   (from tmp/gym-experiment)
"""

import math
import sys

sys.path.insert(0, ".")

from src.interfaces import (ExtractorSpec, RelationSpec, RelationObs,
                            Interpretation, Verdict, LearnerConfig)
from src.background import Background
from src.graph import Ontology, Concept, ContextNode, RelAggregation
from src.edges import BetaCount, NGSummary, ValueEdge, absent_term
from src.journal import Journal
from src import acquisition, merge
from src.contexts import (ContextMatcher, ContextMonitor, ShadowContext,
                          FrozenContextView, LiveContextView, score_event)
from src.matching import Matcher
from src.monitors import _materialize_context_from_shadow

FAILS = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAILS.append(name)
    print("%s %s %s" % (tag, name, detail))


def mk_background():
    ex = [ExtractorSpec(name="hue", lo=0.0, hi=1.0, sigma_f=0.02),
          ExtractorSpec(name="size", lo=0.0, hi=1.0, sigma_f=0.02)]
    rel = [RelationSpec(name="dist", lo=0.0, hi=20.0, sigma_f=0.5)]
    return Background(ex, rel)


def mk_verdict(idx, cid):
    return Verdict(token_idx=idx,
                   interpretation=Interpretation(
                       kind="concept", weight=0.0, concept_id=cid),
                   chain_id=idx + 1)


def fresh_world():
    onto = Ontology()
    bg = mk_background()
    jr = Journal()
    for cid in (1, 2, 3):
        onto.concepts[cid] = Concept(concept_id=cid)
        onto._next_concept_id = cid + 1
        onto.concept_ledger.on_created(cid)
        onto.concept_ledger.on_first_binding(cid, None)
    return onto, bg, jr


# -- 1 + 2: context birth mints registered RelationshipNodes ------------
onto, bg, jr = fresh_world()
verdicts = [mk_verdict(0, 1), mk_verdict(1, 2)]
rels = [RelationObs(i=0, j=1, name="dist", value=7.0)]
node = acquisition.acquire_context(verdicts, rels, onto, bg, jr, tick=1)
key = (1, 2, "dist")
check("1a context birth aggregates a RelationshipNode",
      key in node.relation_edges)
agg = node.relation_edges[key]
check("1b aggregation is RelAggregation with (2,1) presence",
      isinstance(agg, RelAggregation)
      and (agg.presence.a, agg.presence.b) == (2.0, 1.0))
check("1c node registered, args referenced, NG on node",
      agg.rel.rel_id in onto.relationships
      and onto.relationships[agg.rel.rel_id] is agg.rel
      and agg.rel.args == (1, 2) and agg.rel.relation_type == "dist"
      and agg.rel.ng is not None and abs(agg.rel.ng.mu - 7.0) < 1e-12)
check("1d agg.ng property proxies the node value law",
      agg.ng is agg.rel.ng)
check("2a derived members = union of args",
      node.derived_members() == [1, 2])
crit1 = node.derived_member_crit(1)
check("2b derived crit = aggregation crit (one relation)",
      abs(crit1 - 2.0 / 3.0) < 1e-12, "crit=%.6f" % crit1)
# add a second relation involving concept 1
rel2 = onto.new_relationship("dist", (1, 3), NGSummary.birth(3.0, 0.5))
node.relation_edges[(1, 3, "dist")] = RelAggregation(
    rel=rel2, presence=BetaCount(3.0, 1.0), w_e=0.9)
want = 1.0 - (1.0 - 2.0 / 3.0) * (1.0 - 3.0 / 4.0)
check("2c noisy-OR over two relations",
      abs(node.derived_member_crit(1) - want) < 1e-12)
check("2d membership derived: concept 3 participates via (1,3) only",
      node.derived_members() == [1, 2, 3]
      and node.derived_member_crit(2) == 2.0 / 3.0)

# -- 3 + 4: argmax terms -------------------------------------------------
cm = ContextMatcher(onto, bg)
# ladder with 1 rung for concept 1: multiplicity-only => k=1 scores 0
node.member_ladders[1] = [BetaCount(5.0, 1.0)]
check("3a 1-rung ladder, k=1 scores 0 (rung 1 demoted)",
      cm._w_count(node, 1, 1) == 0.0)
check("3b k=0 scores 0 (membership absence is relation-side)",
      cm._w_count(node, 1, 0) == 0.0)
node.member_ladders[1].append(BetaCount(3.0, 2.0))
w2 = cm._w_count(node, 1, 2)
want2 = math.log((3.0 / 5.0) / bg.q_dup(2))
check("3c k=2 scores rung-2 multiplicity",
      abs(w2 - want2) < 1e-12, "w=%.4f want=%.4f" % (w2, want2))
w1 = cm._w_count(node, 1, 1)
want1 = math.log((1.0 - 3.0 / 5.0) / (1.0 - bg.q_dup(2)))
check("3d k=1 scores rung-2 absence (multiplicity)",
      abs(w1 - want1) < 1e-12)

# missing participant: concept 2 absent from the snapshot -> the (1,2)
# and (1,3) relations are unmeasured -> aggregation absent terms fire,
# priced against each RelationshipNode's own base rate q_r (R5-R1b).
counts_present = {1: 1}   # only concept 1 present
s_now = bg.n_snapshots()
rt = cm._relation_terms(node, {}, counts_present)
want_rt = (absent_term(agg, agg.rel.q_r(s_now))
           + absent_term(node.relation_edges[(1, 3, "dist")],
                         node.relation_edges[(1, 3, "dist")]
                         .rel.q_r(s_now)))
check("4a missing participants priced via relation absence (1-p_r)",
      abs(rt - want_rt) < 1e-12, "rt=%.4f want=%.4f" % (rt, want_rt))
rt_empty = cm._relation_terms(node, {}, {})
check("4b pricing applies even with ALL endpoints missing",
      abs(rt_empty - want_rt) < 1e-12)

# -- 5: priming derived --------------------------------------------------
m = Matcher(onto, bg)
p = m._priming(node, 1)
want_p = (math.log(node.derived_member_crit(1))
          - math.log(bg.q_C(1)))
check("5a priming = log(derived crit / q_C)", abs(p - want_p) < 1e-12)
check("5b no relations involving concept -> no priming",
      m._priming(node, 99) == 0.0)

# -- 6: concept merge re-references args --------------------------------
onto.contexts[node.context_id] = node
ev = merge.apply_merge(onto, 3, 1, jr, tick=2)  # absorb 1 into 3
check("6a keys re-keyed off the absorbed id",
      (1, 2, "dist") not in node.relation_edges
      and (2, 3, "dist") in node.relation_edges)
check("6b RelationshipNode args re-referenced",
      node.relation_edges[(2, 3, "dist")].rel.args == (2, 3))
# (1,3,dist) became (3,3,dist) self-pair
check("6c self-pair canonicalized",
      (3, 3, "dist") in node.relation_edges
      and node.relation_edges[(3, 3, "dist")].rel.args == (3, 3))
# collision pooling: build two keys that collide after a merge
onto2, bg2, jr2 = fresh_world()
v2 = [mk_verdict(0, 1), mk_verdict(1, 3), mk_verdict(2, 2)]
r2 = [RelationObs(i=0, j=1, name="dist", value=4.0),
      RelationObs(i=2, j=1, name="dist", value=6.0)]
node2 = acquisition.acquire_context(v2, r2, onto2, bg2, jr2, tick=1)
onto2.contexts[node2.context_id] = node2
n_before = len(onto2.relationships)
dropped_rel = node2.relation_edges[(1, 3, "dist")].rel
merge.apply_merge(onto2, 2, 1, jr2, tick=2)  # (1,3,d) -> (2,3,d) collides
check("6d collision pools and drops one node from the registry",
      len(onto2.relationships) == n_before - 1
      and dropped_rel.rel_id not in onto2.relationships
      and (2, 3, "dist") in node2.relation_edges
      and node2.relation_edges[(2, 3, "dist")].presence.a == 3.0)

# -- 7: context merge registry maintenance ------------------------------
onto3, bg3, jr3 = fresh_world()
va = [mk_verdict(0, 1), mk_verdict(1, 2)]
ra = [RelationObs(i=0, j=1, name="dist", value=5.0)]
ka = acquisition.acquire_context(va, ra, onto3, bg3, jr3, tick=1)
vb = [mk_verdict(0, 1), mk_verdict(1, 2), mk_verdict(2, 3)]
rb = [RelationObs(i=0, j=1, name="dist", value=5.5),
      RelationObs(i=1, j=2, name="dist", value=2.0)]
kb = acquisition.acquire_context(vb, rb, onto3, bg3, jr3, tick=2)
shared_absorbed_rel = kb.relation_edges[(1, 2, "dist")].rel
moved_rel = kb.relation_edges[(2, 3, "dist")].rel
n_before = len(onto3.relationships)
merge.apply_context_merge(onto3, ka.context_id, kb.context_id, jr3, 3)
check("7a pooled shared key drops absorbed node",
      shared_absorbed_rel.rel_id not in onto3.relationships
      and len(onto3.relationships) == n_before - 1)
check("7b moved key keeps its node",
      moved_rel.rel_id in onto3.relationships
      and ka.relation_edges[(2, 3, "dist")].rel is moved_rel)
check("7c absorbed context aliased and emptied",
      kb.alias_of == ka.context_id and not kb.relation_edges)

# -- 8: detector views ---------------------------------------------------
onto4, bg4, jr4 = fresh_world()
v4 = [mk_verdict(0, 1), mk_verdict(1, 2)]
r4 = [RelationObs(i=0, j=1, name="dist", value=7.0)]
k4 = acquisition.acquire_context(v4, r4, onto4, bg4, jr4, tick=1)
jr4.commit_episode({})  # founding writes become committed state
frozen = FrozenContextView(onto4, k4.context_id, jr4)
check("8a frozen member crit derived",
      abs(frozen.member_crit(1) - 2.0 / 3.0) < 1e-9
      and frozen.member_crit(3) is None)
live = LiveContextView(k4, onto4)
check("8b live member crit derived",
      abs(live.member_crit(2) - 2.0 / 3.0) < 1e-9)
mon = ContextMonitor(k4.context_id, -2, 1e-3, onto4, jr4, bg4)
check("8c null covers member iff a relation involves it",
      mon._null_covers(("member_arr", 1, None))
      and not mon._null_covers(("member_arr", 3, None)))
sarr = score_event(frozen, ("member_arr", 1, None), bg4)
want_s = math.log((2.0 / 3.0) / bg4.q_C(1))
check("8d member_arr scored from derived crit",
      abs(sarr - want_s) < 1e-9)
sh = ShadowContext()
r_first = sh.score_and_update(("member_arr", 1, None), bg4)
check("8e shadow member before any relation scores 0", r_first == 0.0)
sh.score_and_update(("relation", (1, 2, "dist"), 7.0), bg4)
r_second = sh.score_and_update(("member_dep", 1, None), bg4)
want_dep = math.log((1.0 - 2.0 / 3.0) / (1.0 - bg4.q_C(1)))
check("8f shadow member derived after relation founds",
      abs(r_second - want_dep) < 1e-9,
      "r=%.4f want=%.4f" % (r_second, want_dep))

# -- 9: shadow materialization mints registered nodes -------------------
n_before = len(onto4.relationships)
newk = _materialize_context_from_shadow(sh, onto4, 5, k4.context_id)
check("9a materialized context has registered RelationshipNodes",
      len(onto4.relationships) == n_before + 1
      and (1, 2, "dist") in newk.relation_edges
      and newk.relation_edges[(1, 2, "dist")].rel.rel_id
      in onto4.relationships)
check("9b materialized ladders are multiplicity bookkeeping",
      1 in newk.member_ladders)

# -- 10: Lambda ----------------------------------------------------------
# rung-1-only overlap (no shared relation/scene/transform channel): defer
ca = ContextNode(context_id=101)
cb = ContextNode(context_id=102)
ca.member_ladders[1] = [BetaCount(10.0, 2.0)]
cb.member_ladders[1] = [BetaCount(8.0, 3.0)]
lam = merge.lambda_context_split_vs_pooled(onto4, ca, cb, bg4)
check("10a rung-1-only overlap defers (membership not a Lambda channel)",
      lam is None)
# shared relation channel adjudicates
for c, val in ((ca, 5.0), (cb, 5.2)):
    rel = onto4.new_relationship("dist", (1, 2),
                                 NGSummary.birth(val, 0.5))
    c.relation_edges[(1, 2, "dist")] = RelAggregation(
        rel=rel, presence=BetaCount(6.0, 2.0), w_e=0.9)
lam2 = merge.lambda_context_split_vs_pooled(onto4, ca, cb, bg4)
check("10b shared relation channel adjudicates",
      lam2 is not None and math.isfinite(lam2), "lam=%s" % lam2)
# multiplicity rungs (>= 2) still enter the basis
ca.member_ladders[1].append(BetaCount(5.0, 1.0))
cb.member_ladders[1].append(BetaCount(2.0, 4.0))
lam3 = merge.lambda_context_split_vs_pooled(onto4, ca, cb, bg4)
check("10c rung-2 multiplicity still in the basis",
      lam3 is not None and abs(lam3 - lam2) > 1e-9)

# -- 11: dump ------------------------------------------------------------
d = onto4.dump()
check("11a relationships registry serialized",
      "relationships" in d and len(d["relationships"]) > 0)
some_ctx = d["contexts"][str(k4.context_id)]
entry = some_ctx["relation_edges"]["1|2|dist"]
check("11b aggregation serializes rel_id reference + presence",
      "rel_id" in entry and "presence" in entry
      and str(entry["rel_id"]) in d["relationships"])
check("11c node serialization carries type/args/ng",
      d["relationships"][str(entry["rel_id"])]["relation_type"] == "dist"
      and d["relationships"][str(entry["rel_id"])]["args"] == [1, 2])

print()
if FAILS:
    print("FAILED: %d -> %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL PASS (%s checks)" % "37-ish")
