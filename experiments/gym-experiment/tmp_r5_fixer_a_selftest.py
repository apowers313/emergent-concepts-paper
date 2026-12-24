"""Round-5 fixer-A self-test (run once from tmp/gym-experiment):
(1) BUG-13 -- FrozenConceptView gives re-arbitration real committed
    structure (rounds 1-4 scored the committed_view mask DICT, i.e.
    prior-only incumbents/rivals);
(2) context-merge fresh-evidence Lambda (R4-V-4 GC re-lock cure): a
    detector-born pair adjudicates on post-split streams only via the
    SplitEvidenceRegistry snapshots.
ASCII only."""

import math
import sys

from src.graph import Ontology, Concept, ContextNode
from src.edges import BetaCount, NGSummary, ValueEdge
from src import merge as mg
from src import monitors as mon
from src.journal import Journal
from src.background import Background
from src.interfaces import (ExtractorSpec, RelationSpec, InstanceRecord,
                            Track, Transform)

FAIL = 0


def check(name, ok):
    global FAIL
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL += 1


def mk_background():
    ex = [ExtractorSpec(name="lum", lo=0.0, hi=1.0, sigma_f=0.05),
          ExtractorSpec(name="hue", lo=0.0, hi=1.0, sigma_f=0.05),
          ExtractorSpec(name="size", lo=0.0, hi=1.0, sigma_f=0.05)]
    rel = [RelationSpec(name="dist", lo=0.0, hi=10.0, sigma_f=0.1)]
    return Background(ex, rel)


def mk_edge(mu, n, sigma=0.05, absent=0):
    ng = NGSummary.birth(mu, sigma)
    for _ in range(n - 1):
        ng.update(mu, sigma)
    return ValueEdge(presence=BetaCount(1.0 + n, 1.0 + absent), ng=ng,
                     w_e=0.9)


bg = mk_background()

print("=== 1. BUG-13: FrozenConceptView =====================================")

onto = Ontology()
cid = onto.new_concept_id()
c = Concept(concept_id=cid)
onto.concepts[cid] = c
c.feature_edges["hue"] = mk_edge(0.30, 30)
c.feature_edges["size"] = mk_edge(0.70, 30)
t = Transform(transform_type="speed", presence=BetaCount(9.0, 2.0),
              channels={"lum": NGSummary.birth(0.02, 0.07)})
c.transforms[(4, "speed")] = t
onto.concept_ledger.on_created(cid)
for _ in range(10):
    onto.concept_ledger.on_first_binding(cid, None)

journal = Journal()

# The chain's records: 5 instances matching the incumbent's structure.
records = [InstanceRecord(tick=100 + i, chain_id=7,
                          features={"hue": (True, 0.30 + 0.01 * (i % 2)),
                                    "size": (True, 0.70)})
           for i in range(5)]
c.instances = list(records)
events = mon._record_events(records)

# Old behavior: committed_view mask dict scores ZERO structure.
old_view = journal.committed_view(cid)
s_old = mon._score_concept(old_view, events, bg)
check("old path scored the mask dict structureless (0.0)",
      s_old == 0.0 and isinstance(old_view, dict))

# New behavior: FrozenConceptView carries the committed edges.
view = mon.FrozenConceptView(c, journal.committed_view(cid))
s_new = mon._score_concept(view, events, bg)
print("  committed-view edge-term score over the record: %.2f nats" % s_new)
check("frozen view scores edge terms (>> 0)", s_new > 20.0)
check("frozen view keeps transforms", (4, "speed") in view.transforms)

# Masking: an uncommitted overlay this episode is masked back out.
pre = c.feature_edges["hue"].presence.observe(True)
journal.record_edge(7, cid, ("feature", "hue", "presence",
                             c.feature_edges["hue"].presence), pre, True)
pre_ng = c.feature_edges["hue"].ng.update(0.90, 0.05)
journal.record_edge(7, cid, ("feature", "hue", "ng",
                             c.feature_edges["hue"].ng), pre_ng, 0.90)
view2 = mon.FrozenConceptView(c, journal.committed_view(cid))
check("overlay presence masked to pre-state",
      (view2.feature_edges["hue"].presence.a,
       view2.feature_edges["hue"].presence.b) == pre)
check("overlay NG masked to pre-state",
      abs(view2.feature_edges["hue"].ng.mu - pre_ng[0]) < 1e-12
      and abs(view2.feature_edges["hue"].ng.kappa - pre_ng[1]) < 1e-12)
check("live edge keeps the overlay",
      c.feature_edges["hue"].presence.a == pre[0] + 1.0)
# Edge founded this episode is dropped from the frozen view.
c.feature_edges["glow"] = mk_edge(0.5, 1)
journal.record_edge(7, cid, ("feature", "glow"), None, 0.5)
view3 = mon.FrozenConceptView(c, journal.committed_view(cid))
check("edge founded this episode dropped from frozen view",
      "glow" not in view3.feature_edges and "glow" in c.feature_edges)
journal.rollback_chain(7)
del c.feature_edges["glow"]

# End-to-end rearbitrate: a record that MATCHES the incumbent must
# RETAIN (rounds 1-4: prior-only incumbent lost to the shadow ->
# bifurcate on well-matched chains too).
track = Track(chain_id=7, concept_id=cid,
              last_features=records[-1].features, last_tick_seen=104)
r = mon.rearbitrate(track, onto, bg, Journal(), 105)
prior = onto.concept_ledger.prior_weight(cid)
print("  s_incumbent=%.2f (prior %.2f + structure %.2f) s_shadow=%.2f"
      % (r.s_incumbent, prior, r.s_incumbent - prior, r.s_shadow))
check("incumbent score includes structure terms",
      r.s_incumbent - prior > 20.0)
check("well-matched chain RETAINS", r.verdict == "retain")

# Rival scoring: live rival structure is scored (not the mask dict).
c2id = onto.new_concept_id()
c2 = Concept(concept_id=c2id)
onto.concepts[c2id] = c2
c2.feature_edges["hue"] = mk_edge(0.90, 30)
s_rival = mon._score_concept(c2, events, bg)
check("rival live structure scored (nonzero)", s_rival != 0.0)

print("=== 2. Fresh-evidence context Lambda =================================")


def mk_ctx_pair(n_inc, n_new, new_mu, ladder_mass):
    """Incumbent (lum 0.9, big) vs detector newborn (lum new_mu, small)
    with heavy SHARED same-rate member ladders (the R4-V-4 driver)."""
    o = Ontology()
    for j in (1, 2, 3, 4):
        o.concepts[j] = Concept(concept_id=j)
    inc = ContextNode(context_id=o.new_context_id())
    o.contexts[inc.context_id] = inc
    inc.scene_edges["lum"] = mk_edge(0.90, n_inc)
    for j in (1, 2, 3, 4):
        inc.member_ladders[j] = [BetaCount(1.0 + ladder_mass,
                                           1.0 + ladder_mass * 0.25)]
    new = ContextNode(context_id=o.new_context_id())
    o.contexts[new.context_id] = new
    new.provenance = "split"
    new.provenance_counterpart = inc.context_id
    new.provenance_tick = 500
    new.scene_edges["lum"] = mk_edge(new_mu, n_new)
    for j in (1, 2, 3, 4):
        new.member_ladders[j] = [BetaCount(1.0 + n_new,
                                           1.0 + n_new * 0.25)]
    return o, inc, new


def accrue(node, mu, n, ladder_n):
    """Post-split accrual: n scene observations at mu, ladder_n member
    confirmations per ladder."""
    e = node.scene_edges["lum"]
    for _ in range(n):
        e.presence.observe(True)
        e.ng.update(mu, 0.05)
    for lad in node.member_ladders.values():
        for _ in range(ladder_n):
            lad[0].observe(True)


# GC-shaped genuine split: mature day incumbent, detector-born night
# newborn (small store), heavy shared same-rate member ladders (the
# R4-V-4 negative-Lambda driver).
o5, inc5, new5 = mk_ctx_pair(2000, 20, 0.10, 2000)
lam_full = mg.lambda_context_split_vs_pooled(o5, inc5, new5, bg)
reg = mg.SplitEvidenceRegistry()
reg.register(o5, new5.context_id, 500)
snap_a, snap_b = reg.entry_for_pair(inc5, new5)
check("registry orientation: partner side gets its snapshot, split-born "
      "side prices full store", snap_a is not None and snap_b is None)
snap_a2, snap_b2 = reg.entry_for_pair(new5, inc5)
check("orientation swap mirrors", snap_a2 is None and snap_b2 is not None)
snap_inc = reg._entries[new5.context_id]["partners"][inc5.context_id]

# (a) First deferred test, partner untouched since the split (the exact
# R4-V-4 moment: newborn's first episode commit): DEFER, not merge.
lam_first = mg.lambda_context_split_vs_pooled(o5, inc5, new5, bg,
                                              snap_inc, None)
print("  genuine split: lam_full=%.1f lam_first_commit=%s"
      % (lam_full, lam_first))
check("first-commit test defers (partner has no post-split stream)",
      lam_first is None)

# (b) Partner accrues fresh DAY evidence after the split: the fresh
# contest is day-stream vs night-store -- split protected.
accrue(inc5, 0.90, 30, 30)
lam_fresh = mg.lambda_context_split_vs_pooled(o5, inc5, new5, bg,
                                              snap_inc, None)
print("  after day accrual: lam_fresh=%.1f" % lam_fresh)
check("fresh-evidence Lambda protects the genuine split (> 0)",
      lam_fresh > 0.0)

# (c) Redundant detector birth: newborn's store matches the partner's
# fresh stream -- still merge-able on fresh evidence.
o6, inc6, new6 = mk_ctx_pair(2000, 20, 0.90, 2000)
snap_inc6 = mg.snapshot_context_basis(o6, inc6)
accrue(inc6, 0.90, 30, 30)
lam_fresh_dup = mg.lambda_context_split_vs_pooled(o6, inc6, new6, bg,
                                                  snap_inc6, None)
print("  redundant birth: lam_fresh=%.2f" % lam_fresh_dup)
check("redundant newborn still merge-able on fresh evidence (< 0)",
      lam_fresh_dup < 0.0)

# Reduction: both snapshots None == the round-4 full-store Lambda.
o7, inc7, new7 = mk_ctx_pair(2000, 20, 0.10, 2000)
check("no snapshots reduces exactly to full-store Lambda",
      abs(mg.lambda_context_split_vs_pooled(o7, inc7, new7, bg,
                                            None, None)
          - mg.lambda_context_split_vs_pooled(o7, inc7, new7, bg))
      < 1e-9)

# entry_for_pair activation and deactivation.
sa, sb = reg.entry_for_pair(new5, inc5)
check("entry_for_pair: split side None, partner side snapshot",
      sa is None and sb is snap_inc)
# Round-5 amendment: the entry SURVIVES a survivor-side provenance
# overwrite (spec E8: created-by tags "survive aliasing and transitive
# merges"; GC s1 t156 lost its protection through exactly this).
new5.provenance = "merge"
sa, sb = reg.entry_for_pair(new5, inc5)
check("entry survives survivor-side provenance overwrite",
      sa is None and sb is snap_inc)
new5.provenance = "split"

# Snapshot re-keying across a concept merge (BUG-12 discipline on the
# frozen copy): concept 2 absorbed into 1 -> snapshot ladders pool.
o5.concepts[2].alias_of = 1
rs = mg._resolve_snapshot(o5, snap_inc)
check("snapshot ladder keys resolve and pool across concept merge",
      2 not in rs["ladders"]
      and abs(rs["ladders"][1][0][0] - (2001.0 + 2001.0 - 1.0)) < 1e-9)
o5.concepts[2].alias_of = None

# End-to-end context_merge_test with the registry (partner accrued, so
# the genuine pair adjudicates -- and holds).
hyst = mg.PairHysteresis()
for node, o in ((inc5, o5), (new5, o5)):
    o.context_ledger.on_created(node.context_id)
    o.context_ledger.on_first_binding(node.context_id, None)
for _ in range(20):
    o5.context_ledger.on_first_binding(inc5.context_id, None)
ev = mg.context_merge_test(o5, inc5.context_id, new5.context_id, bg,
                           hyst, 0.0, 1.0, Journal(), 600, "confusion",
                           reg)
check("genuine day/night pair NOT merged through the registry path",
      ev is None and new5.alias_of is None)
# Redundant pair merges through the same path (fresh hysteresis: pair
# ids collide across the two synthetic ontologies).
o6.context_ledger.on_created(inc6.context_id)
o6.context_ledger.on_first_binding(inc6.context_id, None)
for _ in range(20):
    o6.context_ledger.on_first_binding(inc6.context_id, None)
o6.context_ledger.on_created(new6.context_id)
o6.context_ledger.on_first_binding(new6.context_id, None)
reg6 = mg.SplitEvidenceRegistry()
reg6._entries[new6.context_id] = {"tick": 500,
                                  "partners": {inc6.context_id: snap_inc6}}
hyst6 = mg.PairHysteresis()
ev6_first = mg.context_merge_test(o6, inc6.context_id, new6.context_id,
                                  bg, hyst6, 0.0, 1.0, Journal(),
                                  600, "confusion", reg6)
check("registry pair's FIRST observation only caches Lambda (defers)",
      ev6_first is None and new6.alias_of is None
      and hyst6.pair(inc6.context_id,
                     new6.context_id).cached_lambda() is not None)
ev6 = mg.context_merge_test(o6, inc6.context_id, new6.context_id, bg,
                            hyst6, 0.0, 1.0, Journal(),
                            601, "confusion", reg6)
check("redundant pair merges on the second observation",
      ev6 is not None and new6.alias_of == inc6.context_id)
check("absorbed newborn's registry entry discarded",
      new6.context_id not in reg6._entries)

print("---")
print("FAILURES: %d" % FAIL)
sys.exit(1 if FAIL else 0)
