"""Round-4 fixer-1 self-test: BUG-11 resolution namespace, BUG-12
re-keying, and the context-merge backstop math (run once from
tmp/gym-experiment). ASCII only."""

import math
import sys

from src.graph import Ontology, Concept, ContextNode
from src.edges import BetaCount, NGSummary, ValueEdge
from src import merge as mg
from src.journal import Journal
from src.background import Background
from src.interfaces import ExtractorSpec, RelationSpec

FAIL = 0


def check(name, ok):
    global FAIL
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL += 1


def mk_background():
    ex = [ExtractorSpec(name="lum", lo=0.0, hi=1.0, sigma_f=0.05),
          ExtractorSpec(name="hue", lo=0.0, hi=1.0, sigma_f=0.05)]
    rel = [RelationSpec(name="dist", lo=0.0, hi=10.0, sigma_f=0.1)]
    return Background(ex, rel)


def mk_edge(mu, n, sigma=0.05, absent=0):
    ng = NGSummary.birth(mu, sigma)
    for _ in range(n - 1):
        ng.update(mu, sigma)
    return ValueEdge(presence=BetaCount(1.0 + n, 1.0 + absent), ng=ng,
                     w_e=0.9)


# --- 1. BUG-11: resolution namespaces never cross ---------------------
onto = Ontology()
for _ in range(3):
    kid = onto.new_context_id()
    onto.contexts[kid] = ContextNode(context_id=kid)
for _ in range(5):
    cid = onto.new_concept_id()
    onto.concepts[cid] = Concept(concept_id=cid)
# Concept 3 merged away into concept 5; context 3 is alive. The round-3
# bug rewrote context id 3 -> 5 through the concept table.
onto.concepts[3].alias_of = 5
check("resolve_context ignores concept aliases",
      onto.resolve_context(3) == 3)
check("resolve still follows concept aliases", onto.resolve(3) == 5)
# Context alias chain follows the context table only.
onto.contexts[2].alias_of = 3
check("resolve_context follows context aliases",
      onto.resolve_context(2) == 3)
check("resolve ignores context aliases for concept ids",
      onto.resolve(2) == 2)

# --- 2. BUG-12: concept merge re-keys context stores ------------------
bg = mk_background()
onto2 = Ontology()
ka = ContextNode(context_id=onto2.new_context_id())
onto2.contexts[ka.context_id] = ka
c1 = Concept(concept_id=onto2.new_concept_id())
c2 = Concept(concept_id=onto2.new_concept_id())
onto2.concepts[c1.concept_id] = c1
onto2.concepts[c2.concept_id] = c2
ka.member_ladders[c1.concept_id] = [BetaCount(10.0, 2.0)]
ka.member_ladders[c2.concept_id] = [BetaCount(6.0, 3.0), BetaCount(3.0, 2.0)]
# Round 5 R1: relation entries are RelAggregation edges over registered
# RelationshipNodes (ruling #11 restructure).
from src.graph import RelAggregation as _RelAgg
_ve = mk_edge(1.0, 4, 0.1)
_rel = onto2.new_relationship("dist", (c1.concept_id, c2.concept_id),
                              _ve.ng)
ka.relation_edges[(c1.concept_id, c2.concept_id, "dist")] = _RelAgg(
    rel=_rel, presence=_ve.presence, w_e=_ve.w_e)
ev = mg.apply_merge(onto2, c1.concept_id, c2.concept_id, Journal(), 10)
lad = ka.member_ladders
check("absorbed member key gone", c2.concept_id not in lad)
check("survivor ladder pooled (a = 10+6-1)",
      abs(lad[c1.concept_id][0].a - 15.0) < 1e-9
      and abs(lad[c1.concept_id][0].b - 4.0) < 1e-9)
check("deeper rung carried", len(lad[c1.concept_id]) == 2
      and abs(lad[c1.concept_id][1].a - 3.0) < 1e-9)
rel_keys = list(ka.relation_edges)
check("relation key re-keyed to survivor self-pair",
      rel_keys == [(c1.concept_id, c1.concept_id, "dist")])

# --- 3. Context Lambda math -------------------------------------------
# Sanity of the closed forms first.
check("beta ML at innate (1,1) is 0",
      abs(mg._log_ml_beta(1.0, 1.0)) < 1e-12)
ng_birth = NGSummary.birth(0.5, 0.05)
check("NG ML at birth state == log_p0",
      abs(mg._log_ml_ng_summary(ng_birth, 0.05 ** 2, bg.log_p0("lum"))
          - bg.log_p0("lum")) < 1e-9)


def mk_ctx(onto_, lum_mu, n):
    node = ContextNode(context_id=onto_.new_context_id())
    onto_.contexts[node.context_id] = node
    node.scene_edges["lum"] = mk_edge(lum_mu, n)
    node.member_ladders[1] = [BetaCount(1.0 + n, 1.0)]
    return node


onto3 = Ontology()
onto3.concepts[1] = Concept(concept_id=1)
# Identical near-duplicate pair: pooling should win (Lambda < 0).
kd1 = mk_ctx(onto3, 0.80, 12)
kd2 = mk_ctx(onto3, 0.80, 12)
lam_dup = mg.lambda_context_split_vs_pooled(onto3, kd1, kd2, bg)
# Divergent pair (day lum 0.9 vs night lum 0.1): split should win.
ks1 = mk_ctx(onto3, 0.90, 12)
ks2 = mk_ctx(onto3, 0.10, 12)
lam_split = mg.lambda_context_split_vs_pooled(onto3, ks1, ks2, bg)
print("  lam_dup=%.2f lam_split=%.2f" % (lam_dup, lam_split))
check("duplicate pair Lambda < 0 (merge-favored)", lam_dup < 0.0)
check("divergent pair Lambda >> 0 (split holds)", lam_split > 5.0)
check("no shared channels -> defer (None)",
      mg.lambda_context_split_vs_pooled(
          onto3, ContextNode(context_id=901), ContextNode(context_id=902),
          bg) is None)

# --- 4. apply_context_merge + test wiring -----------------------------
onto4 = Ontology()
onto4.concepts[1] = Concept(concept_id=1)
inc = mk_ctx(onto4, 0.80, 40)   # incumbent, bigger store
dup = mk_ctx(onto4, 0.80, 3)    # redundant fresh birth
onto4.context_ledger.on_created(inc.context_id)
onto4.context_ledger.on_first_binding(inc.context_id, None)
onto4.context_ledger.on_first_binding(inc.context_id, None)
onto4.context_ledger.on_created(dup.context_id)
onto4.context_ledger.on_first_binding(dup.context_id, None)
# transforms keyed to each context on concept 1
tr_cls = type("T", (), {})
from src.interfaces import Transform
onto4.concepts[1].transforms[(inc.context_id, "speed")] = Transform(
    transform_type="speed", presence=BetaCount(8.0, 1.0),
    channels={"lum": NGSummary.birth(0.02, 0.07)})
onto4.concepts[1].transforms[(dup.context_id, "speed")] = Transform(
    transform_type="speed", presence=BetaCount(2.0, 1.0),
    channels={"lum": NGSummary.birth(0.02, 0.07)})
dup.successors[(None, inc.context_id)] = BetaCount(3.0, 1.0)
dup.successors[("a", dup.context_id)] = BetaCount(2.0, 1.0)  # self-loop
hys = mg.PairHysteresis()
mev = mg.context_merge_test(onto4, dup.context_id, inc.context_id, bg,
                            hys, 0.0, 1.0, Journal(), 50, "near_spawn")
check("near-spawn duplicate context MERGES", mev is not None)
if mev is not None:
    check("incumbent survives", mev.survivor_id == inc.context_id)
    check("absorbed is alias", onto4.contexts[dup.context_id].alias_of
          == inc.context_id)
    check("resolve_context follows the merge",
          onto4.resolve_context(dup.context_id) == inc.context_id)
    check("transform re-keyed+pooled onto survivor ctx",
          (dup.context_id, "speed") not in onto4.concepts[1].transforms
          and abs(onto4.concepts[1].transforms[
              (inc.context_id, "speed")].presence.a - 9.0) < 1e-9)
    check("self-loop successor re-keyed",
          ("a", inc.context_id) in inc.successors)
    check("event tagged context_merge", mev.ev == "context_merge"
          and mev.route == "near_spawn")
    check("no NaN in lam/theta/eta",
          all(map(math.isfinite, (mev.lam, mev.theta_m, mev.eta))))

# Fresh-evidence rule: split-created pair skipped same-tick.
onto5 = Ontology()
onto5.concepts[1] = Concept(concept_id=1)
parent = mk_ctx(onto5, 0.8, 10)
child = mk_ctx(onto5, 0.8, 10)
child.provenance = "split"
child.provenance_counterpart = parent.context_id
child.provenance_tick = 99
check("split pair skipped at provenance tick",
      mg.context_merge_test(onto5, child.context_id, parent.context_id,
                            bg, mg.PairHysteresis(), 0.0, 1.0, Journal(),
                            99, "near_spawn") is None)
check("split pair testable on later evidence",
      mg.context_merge_test(onto5, child.context_id, parent.context_id,
                            bg, mg.PairHysteresis(), 0.0, 1.0, Journal(),
                            100, "confusion") is not None)
# Generalized guard (R4-F1-10): split-born child vs a NON-parent rival
# is also skipped at the birth tick, testable later.
onto6 = Ontology()
onto6.concepts[1] = Concept(concept_id=1)
rival = mk_ctx(onto6, 0.8, 10)
child2 = mk_ctx(onto6, 0.8, 2)
child2.provenance = "split"
child2.provenance_counterpart = 999  # parent is someone else
child2.provenance_tick = 50
check("split newborn vs non-parent skipped at birth tick",
      mg.context_merge_test(onto6, child2.context_id, rival.context_id,
                            bg, mg.PairHysteresis(), 0.0, 1.0, Journal(),
                            50, "near_spawn") is None)
check("split newborn vs non-parent testable after evidence",
      mg.context_merge_test(onto6, child2.context_id, rival.context_id,
                            bg, mg.PairHysteresis(), 0.0, 1.0, Journal(),
                            51, "confusion") is not None)

print("---")
print("FAILURES: %d" % FAIL)
sys.exit(1 if FAIL else 0)
