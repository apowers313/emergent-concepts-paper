"""merge.py -- event-driven absorption with re-accounting and the
retrospective split test (spec 8.3, 6.5; arch module merge.py;
interfaces.py Section 15).

Public surface (binding contract): lambda_split_vs_pooled, Hysteresis,
merge_verdict, apply_merge, near_spawn_test. The retrospective split
test of spec 6.5 has no public entry point in interfaces.py; it is
provided as the private _retrospective_split (MM-12).

ROUND-2 DEVIATION FROM interfaces.py (recorded, MM-20): the contract
encoded BUG-1 -- one Hysteresis with observe(lam)/eta() and no pair
identity. Spec 8.3 requires Lambda caching and eta PER PAIR, so
near_spawn_test/_retrospective_split now take a PairHysteresis registry;
the per-pair state object keeps the contract's observe/eta surface.

Sibling learner modules (edges.py, monitors.py helpers) are imported
lazily so `import src.merge` succeeds during the parallel staged build
(MM-1). All choices forced by the interfaces are recorded in
implementation-choices.md entries MM-1..MM-12.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from math import lgamma
from typing import Any, Optional

from .interfaces import (
    AdoptionEvent,
    Background,
    ChannelHoisted,
    ChannelMarginal,
    Concept,
    ContextMergeEvent,
    DevolveEvent,
    DissolutionEvent,
    EvictionEvent,
    HoistEvent,
    InstanceRecord,
    Journal,
    MergeEvent,
    MergeTestEvent,
    Ontology,
    SplitEvent,
    ThreeWayResult,
)

# Abstraction-core siblings (hierarchy.py imports merge.py lazily only,
# so this top-level import is acyclic).
from .hierarchy import (
    EtaAccumulator,
    InheritanceLink,
    StructureTransaction,
    holds_own,
    subtree_records,
)

# IC-7 instance-retention horizon (LearnerConfig.retained_cap default).
_RETAINED_CAP = 64


def _edges():
    """Lazy sibling import (MM-1)."""
    from . import edges
    return edges


# =========================================================================
# Closed-form conjugate marginal likelihoods over records (spec 8.3)
# =========================================================================


def _log_beta_binomial(k: int, n: int) -> float:
    """Beta(1,1) presence marginal over n records with k presences:
    k!(n-k)!/(n+1)! (birth-table innate prior, spec 8.3 composition)."""
    return lgamma(k + 1.0) + lgamma(n - k + 1.0) - lgamma(n + 2.0)


def _value_chain(values: list[float], sigma: float, log_p0: float) -> float:
    """Exact conjugate marginal of a value sequence under the declared
    novelty prior (kappa0 = 0: founding datum priced by the base
    measure), computed prequentially by chain rule: birth row then
    verbatim tex updates with the beta floor (spec 5.2, 8.3)."""
    if not values:
        return 0.0
    ed = _edges()
    total = log_p0
    ng = ed.NGSummary.birth(values[0], sigma)
    for x in values[1:]:
        total += ng.logpdf(x, sigma)
        ng.update(x, sigma)
    return total


def _log_ml(records: list[InstanceRecord], background: Background) -> float:
    """log marginal likelihood of a record set under birth-table priors,
    spanning the FULL monitor event space the records carry: feature
    presences and values AND transform outcomes (spec 8.3; relations are
    absent from InstanceRecord, MM-13)."""
    n = len(records)
    if n == 0:
        return 0.0
    recs = sorted(records, key=lambda r: (r.tick, r.chain_id))
    total = 0.0
    ftypes = sorted({f for r in recs for f, (p, _v) in r.features.items() if p})
    for ftype in ftypes:
        k = 0
        values: list[float] = []
        for rec in recs:
            present, val = rec.features.get(ftype, (False, None))
            if present:
                k += 1
                if val is not None:
                    values.append(val)
        total += _log_beta_binomial(k, n)
        try:
            total += _value_chain(values, background.sigma_f(ftype),
                                  background.log_p0(ftype))
        except KeyError:
            pass
    ttypes = sorted({t for r in recs for t in r.transform_outcomes})
    for ttype in ttypes:
        deltas = [r.transform_outcomes[ttype] for r in recs
                  if ttype in r.transform_outcomes]
        total += _log_beta_binomial(len(deltas), n)
        try:
            sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
            total += _value_chain(deltas, sigma_d,
                                  background.log_p0_delta(ttype))
        except KeyError:
            pass
    return total


def _lambda_records(recs_a: list[InstanceRecord],
                    recs_b: list[InstanceRecord],
                    background: Background) -> float:
    """Lambda = log ML_split - log ML_pooled over two record groups."""
    pooled = recs_a + recs_b
    return (_log_ml(recs_a, background) + _log_ml(recs_b, background)
            - _log_ml(pooled, background))


def _log_ml_families(records: list[InstanceRecord],
                     background: Background) -> dict[str, float]:
    """Round 9 (T-7 evidence logging): per-evidence-family decomposition
    of _log_ml -- the identical record basis and conjugate forms, summed
    per family instead of into one total. PURE reporting math: reads
    only, no RNG, no learner state; NEVER called on a decision path
    (_log_ml above stays the decision form so its float summation order
    is byte-untouched). Families: feature = presence beta-binomial +
    value chains; transform = behavioral outcome beta-binomial + delta
    chains; relation = identically 0.0 (relations are absent from
    InstanceRecord, MM-13 -- printed so the absence is visible)."""
    fam = {"feature": 0.0, "relation": 0.0, "transform": 0.0}
    n = len(records)
    if n == 0:
        return fam
    recs = sorted(records, key=lambda r: (r.tick, r.chain_id))
    ftypes = sorted({f for r in recs
                     for f, (p, _v) in r.features.items() if p})
    for ftype in ftypes:
        k = 0
        values: list[float] = []
        for rec in recs:
            present, val = rec.features.get(ftype, (False, None))
            if present:
                k += 1
                if val is not None:
                    values.append(val)
        fam["feature"] += _log_beta_binomial(k, n)
        try:
            fam["feature"] += _value_chain(
                values, background.sigma_f(ftype),
                background.log_p0(ftype))
        except KeyError:
            pass
    ttypes = sorted({t for r in recs for t in r.transform_outcomes})
    for ttype in ttypes:
        deltas = [r.transform_outcomes[ttype] for r in recs
                  if ttype in r.transform_outcomes]
        fam["transform"] += _log_beta_binomial(len(deltas), n)
        try:
            sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
            fam["transform"] += _value_chain(
                deltas, sigma_d, background.log_p0_delta(ttype))
        except KeyError:
            pass
    return fam


def lambda_families(recs_a: list[InstanceRecord],
                    recs_b: list[InstanceRecord],
                    background: Background) -> dict[str, float]:
    """Round 9 (T-7): Lambda decomposed per evidence family (split minus
    pooled, per family). The families sum to Lambda up to float
    re-association. Pure logging math -- see _log_ml_families."""
    fa = _log_ml_families(list(recs_a), background)
    fb = _log_ml_families(list(recs_b), background)
    fp = _log_ml_families(list(recs_a) + list(recs_b), background)
    return {k: fa[k] + fb[k] - fp[k] for k in sorted(fa)}


def lambda_split_vs_pooled(a: Concept, b: Concept,
                           background: Background) -> float:
    """Lambda over the pair's retained instance records (spec 8.3)."""
    return _lambda_records(list(a.instances), list(b.instances), background)


# =========================================================================
# Hysteresis and the verdict rule (spec 8.3, ledger)
# =========================================================================


class Hysteresis:
    """ONE pair's self-measured hysteresis state (spec 8.3): the cached
    Lambda plus eta = running mean absolute per-encounter increment of
    THIS pair's Lambda. 0.0 until the pair has two Lambda observations
    (MM-14, now per pair).

    ROUND-2 BUG-1 FIX: round 1 held a single module-global instance of
    this class and fed EVERY pair's Lambda into one sequence, so eta
    measured cross-pair Lambda dispersion (median 160.6 nats on the
    round-1 OW probe) instead of the per-pair fluctuation scale (order
    a few nats), suppressing every merge-eligible test. Spec 8.3 pins
    both quantities per pair: "Lambda is cached per pair and updated
    incrementally from new instances only" and "eta = the running mean
    absolute per-encounter increment of Lambda". Instances of this
    class are now held per unordered pair by PairHysteresis below; the
    observe(lam)/eta() surface of interfaces.py Section 15 is kept on
    the per-pair state."""

    def __init__(self) -> None:
        self._prev: Optional[float] = None
        self._sum_abs = 0.0
        self._count = 0

    def observe(self, lam: float) -> None:
        if self._prev is not None:
            self._sum_abs += abs(lam - self._prev)
            self._count += 1
        self._prev = lam

    def eta(self) -> float:
        if self._count == 0:
            return 0.0
        return self._sum_abs / self._count

    def cached_lambda(self) -> Optional[float]:
        """The pair's cached Lambda (spec 8.3 'Lambda is cached per
        pair'); None before the first test."""
        return self._prev


class PairHysteresis:
    """Registry of per-pair Hysteresis states keyed by the unordered
    RESOLVED concept-id pair (spec 8.3; round-2 BUG-1 fix -- replaces
    learner.py's single global Hysteresis). Retrospective split tests
    (spec 6.5) key on the self-pair (C, C): the recurring entity under
    repeated reopenings is the concept itself, its would-be split
    partner being freshly materialized each firing (MM-20, round 2).
    Stale entries for absorbed (aliased) ids are never consulted again
    because callers resolve ids before lookup; they are retained as
    inert history."""

    def __init__(self) -> None:
        self._pairs: dict[tuple[int, int], Hysteresis] = {}

    def pair(self, a_id: int, b_id: int) -> Hysteresis:
        key = (min(a_id, b_id), max(a_id, b_id))
        state = self._pairs.get(key)
        if state is None:
            state = Hysteresis()
            self._pairs[key] = state
        return state


def merge_verdict(lam: float, p_new: float, valence: float, v0: float,
                  eta: float) -> str:
    """theta_m = log(1/p_new) - log(1 + |v|/v0); MERGE iff Lambda <
    theta_m - eta, SPLIT iff Lambda > theta_m + eta, else KEEP -- the
    dead zone (spec 8.3, ledger)."""
    theta_m = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    if lam < theta_m - eta:
        return "merge"
    if lam > theta_m + eta:
        return "split"
    return "keep"


# =========================================================================
# Merge mechanics with re-accounting (spec 8.3)
# =========================================================================


def _floor_sigma2(ontology: Ontology, ftype: str,
                  *extra_edges: Any) -> Optional[float]:
    """Recover sigma_f^2 for a channel from the floor invariant
    beta/alpha >= sigma_f^2 (equality at birth and at the plasticity
    floor): min over the channel's edges (MM-15). apply_merge has no
    Background handle in the contract, so this derived recovery -- exact
    whenever any edge of the channel is fresh or floored, otherwise a
    conservative overestimate -- replaces it."""
    best: Optional[float] = None
    candidates = list(extra_edges)
    for concept in ontology.live_concepts():
        edge = concept.feature_edges.get(ftype)
        if edge is not None:
            candidates.append(edge)
    for edge in candidates:
        ng = getattr(edge, "ng", None)
        if ng is None or ng.kappa < 1.0 or ng.alpha <= 0.0:
            continue
        ratio = ng.beta / ng.alpha
        if best is None or ratio < best:
            best = ratio
    return best


def _pool_ng_group(ngs: list[Any]) -> Any:
    """Conjugate NG pooling of one delta channel across a rival group:
    sufficient-statistic sums with the parallel-axis correction, then
    the beta floor -- the IC-P2 convention of prediction._pool_by_type,
    reused verbatim so merge and prediction pool identically (PR-2).
    beta0 (= 2*sigma_f^2, the delta birth beta) is recovered from the
    floor invariant beta/alpha >= beta0 with equality at birth and at
    the floor (MM-15 analogue: apply_merge has no Background handle):
    min beta/alpha over the group, exact whenever any member is fresh
    or floored, otherwise a conservative overestimate."""
    ed = _edges()
    ngs = [n for n in ngs if n.kappa and n.kappa > 0 and n.alpha > 0]
    if not ngs:
        return None
    if len(ngs) == 1:
        return ngs[0]
    beta0 = min(n.beta / n.alpha for n in ngs)
    kap = sum(n.kappa for n in ngs)
    mu = sum(n.kappa * n.mu for n in ngs) / kap
    alpha = 0.5 + kap / 2.0
    ss = sum(max(0.0, 2.0 * (n.beta - beta0)) for n in ngs)
    ss += sum(n.kappa * (n.mu - mu) ** 2 for n in ngs)
    beta = max(beta0 + 0.5 * ss, alpha * beta0)
    return ed.NGSummary(mu=mu, kappa=kap, alpha=alpha, beta=beta)


def _pool_transforms(surv: Concept, absd: Concept) -> None:
    """MM-16 transform pooling at merge, post-IG-4b (fixes OD-5).

    Rival discriminators in the dict key ((ctx, "speed"), (ctx,
    "speed#2"), ...) are per-concept allocation order and carry NO
    cross-concept identity, so copying the absorbed concept's
    transforms by key silently identifies unrelated rivals and leaves
    duplicates. Instead, group both concepts' transforms by (context,
    Transform.transform_type) -- the semantic unit MM-16's "shared
    transform" denotes, and the unit InstanceRecord.transform_outcomes
    itself is keyed by. A group present in only one concept moves over
    unchanged (rival structure preserved). A group present in BOTH is
    pooled into a single transform: presence a and b add with one
    innate Beta(1,1) retained (MM-16), delta channels pool conjugately
    (_pool_ng_group). Collapsing a shared group is the only
    threshold-free pooling (any rival-to-rival matching rule would be a
    tuned similarity test); rivals re-emerge via spec 5.1 on the next
    misprediction, paying with fresh evidence (PR-2)."""
    ed = _edges()
    transform_cls = None
    # groups[(ctx, ttype)] = [(origin, transform), ...] in stable order.
    groups: dict[tuple[int, str], list[tuple[str, Any]]] = {}
    order: list[tuple[int, str]] = []
    for origin, concept in (("surv", surv), ("absd", absd)):
        for key in sorted(concept.transforms):
            t = concept.transforms[key]
            if transform_cls is None:
                transform_cls = type(t)
            g = (key[0], t.transform_type)
            if g not in groups:
                groups[g] = []
                order.append(g)
            groups[g].append((origin, t))
    merged: dict[tuple[int, str], Any] = {}
    for g in order:
        ctx, ttype = g
        ts = [t for (_o, t) in groups[g]]
        origins = {o for (o, _t) in groups[g]}
        if origins != {"surv", "absd"}:
            pooled_list = ts  # one-sided group: keep rivals as they are
        else:
            a = 1.0 + sum(t.presence.a - 1.0 for t in ts)
            b = 1.0 + sum(t.presence.b - 1.0 for t in ts)
            channels: dict[str, Any] = {}
            for ch in sorted({c for t in ts for c in t.channels}):
                ng = _pool_ng_group([t.channels[ch] for t in ts
                                     if ch in t.channels])
                if ng is not None:
                    channels[ch] = ng
            # Carry the members' latest lazy-decay stamp: a fresh
            # BetaCount would read as untouched-since-event-0 and the
            # spec 8.2 presence decay (round-2 BUG-3 fix) would collapse
            # the pooled counts to founding on first touch.
            pooled_presence = ed.BetaCount(a, b)
            pooled_presence.last_touch_event = max(
                t.presence.last_touch_event for t in ts)
            pooled = transform_cls(
                transform_type=ttype,
                presence=pooled_presence,
                channels=channels,
                last_used_tick=max(t.last_used_tick for t in ts))
            pooled_list = [pooled]
        # Re-key with the acquisition convention: bare type, then #2...
        for t in pooled_list:
            key = (ctx, ttype)
            n = 1
            while key in merged:
                n += 1
                key = (ctx, "%s#%d" % (ttype, n))
            merged[key] = t
    surv.transforms = merged
    absd.transforms = {}


def apply_merge(ontology: Ontology, survivor_id: int, absorbed_id: int,
                journal: Journal, tick: int) -> MergeEvent:
    """Merge mechanics (spec 8.3): Beta counts add per shared edge
    (observed counts; one innate (1,1) retained, MM-16); NG rebuilt by
    replaying the tex update over pooled retained instances (falling back
    to the survivor's summary when retention holds no values); instance
    stores union (FIFO cap, IC-7); the absorbed node becomes an ALIAS;
    ledger re-accounting via merge_reaccount (spawn reclassified
    non-novel, N1~ restored); the merge is stamped as the survivor's
    action-provenance tag (E8, MM-17). Transforms pool per (context,
    semantic type) via _pool_transforms (MM-16 post-IG-4b; OD-5 fix,
    PR-2). lam/theta_m/eta on the returned event are filled by the
    caller (near_spawn_test)."""
    ed = _edges()
    survivor_id = ontology.resolve(survivor_id)
    absorbed_id = ontology.resolve(absorbed_id)
    surv = ontology.concepts[survivor_id]
    absd = ontology.concepts[absorbed_id]

    pooled = sorted(surv.instances + absd.instances,
                    key=lambda r: (r.tick, r.chain_id))

    for ftype, edge_a in absd.feature_edges.items():
        edge_s = surv.feature_edges.get(ftype)
        if edge_s is None:
            surv.feature_edges[ftype] = edge_a
            continue
        edge_s.presence.a += edge_a.presence.a - 1.0
        edge_s.presence.b += edge_a.presence.b - 1.0
        edge_s.w_e = max(edge_s.w_e, edge_a.w_e)
        values = []
        for rec in pooled:
            present, val = rec.features.get(ftype, (False, None))
            if present and val is not None:
                values.append(val)
        if values and (edge_s.ng is not None or edge_a.ng is not None):
            sigma2 = _floor_sigma2(ontology, ftype, edge_s, edge_a)
            if sigma2 is not None:
                sigma = math.sqrt(sigma2)
                ng = ed.NGSummary.birth(values[0], sigma)
                for x in values[1:]:
                    ng.update(x, sigma)
                edge_s.ng = ng

    _pool_transforms(surv, absd)

    for pair, w in absd.pair_wealth.items():
        surv.pair_wealth[pair] = surv.pair_wealth.get(pair, 0.0) + w

    surv.instances = pooled[-_RETAINED_CAP:]
    absd.instances = []
    absd.alias_of = survivor_id

    # Action-provenance tag of the merge (spec E8; fresh-evidence rule).
    surv.provenance = "merge"
    surv.provenance_counterpart = absorbed_id
    surv.provenance_tick = tick

    # Critical re-accounting (spec 8.3): spawn reclassified non-novel,
    # N1~ restored -- p_new tracks the world, not the churn.
    ontology.concept_ledger.merge_reaccount(survivor_id, absorbed_id)

    # BUG-12 fix (round 4): re-key context-tier references to the
    # absorbed concept (member ladders, pooled relation edges) onto the
    # survivor. Spec 8.3's alias semantics ("references follow the
    # absorbed node") were enforced on live observations but never on
    # STORED keys, so long-lived contexts held 10-12 dead member keys of
    # 17-21 (GC s1 round 3), paying expected-but-absent penalties for
    # departed members every snapshot and feeding the F1-A detector
    # false membership evidence.
    _rekey_context_references(ontology, survivor_id, absorbed_id)

    return MergeEvent(tick=tick, survivor_id=survivor_id,
                      absorbed_id=absorbed_id)


def _pool_beta_into(dst: Any, src: Any) -> None:
    """Beta counts add per shared edge with ONE innate (1,1) retained
    (spec 8.3 mechanics); the pooled counter carries the members' latest
    lazy-decay stamp (the _pool_transforms convention, round 2)."""
    dst.a += src.a - 1.0
    dst.b += src.b - 1.0
    dst.last_touch_event = max(dst.last_touch_event, src.last_touch_event)


def _pool_value_edge_into(dst: Any, src: Any) -> None:
    """Pool one ValueEdge into another (round 4): presence counts add
    minus one innate; NG channels pool conjugately (_pool_ng_group, the
    PR-2 convention); w_e = max (the apply_merge feature-edge
    convention); latest decay stamp carried."""
    _pool_beta_into(dst.presence, src.presence)
    dst.w_e = max(dst.w_e, src.w_e)
    if src.ng is not None:
        if dst.ng is None:
            dst.ng = src.ng
        else:
            pooled = _pool_ng_group([dst.ng, src.ng])
            if pooled is not None:
                dst.ng = pooled
    dst.last_touch_event = max(dst.last_touch_event, src.last_touch_event)


def _rekey_context_references(ontology: Ontology, survivor_id: int,
                              absorbed_id: int) -> None:
    """Re-key-on-event (round 4 BUG-12 choice, recorded in
    implementation-choices.md R4-F1-2): every ContextNode's
    member_ladders and relation_edges keyed by the absorbed concept id
    are re-keyed to the survivor, pooling where the survivor key already
    exists. Chosen over resolve-on-read because (i) the context argmax
    and the detector iterate ladder/edge DICT KEYS, so resolve-on-read
    would need per-snapshot on-the-fly pooling of colliding resolved
    keys inside every scoring pass (order-dependent, hot-path cost) and
    would double-score members whose old and new keys both resolve to
    one survivor; (ii) merges are rare events, snapshots are the hot
    path; (iii) expected-but-absent semantics require each member key
    scored exactly once. Pooling conventions are spec 8.3's own (counts
    add, one innate retained; NG conjugate pooling)."""
    for node in ontology.contexts.values():
        ladder_a = node.member_ladders.pop(absorbed_id, None)
        if ladder_a is not None:
            ladder_s = node.member_ladders.get(survivor_id)
            if ladder_s is None:
                node.member_ladders[survivor_id] = ladder_a
            else:
                for j, rung in enumerate(ladder_a):
                    if j < len(ladder_s):
                        _pool_beta_into(ladder_s[j], rung)
                    else:
                        ladder_s.append(rung)
        stale = [k for k in node.relation_edges
                 if absorbed_id in (k[0], k[1])]
        for k in stale:
            edge_a = node.relation_edges.pop(k)
            ca = survivor_id if k[0] == absorbed_id else k[0]
            cb = survivor_id if k[1] == absorbed_id else k[1]
            nk = (min(ca, cb), max(ca, cb), k[2])
            # Round 5 R1: concept merges RE-REFERENCE the
            # RelationshipNode's argument Concepts in place (ruling
            # #11; the BUG-12 lesson built in -- rel_id is
            # merge-stable, args follow the survivor).
            edge_a.rel.args = (nk[0], nk[1])
            edge_s = node.relation_edges.get(nk)
            if edge_s is None:
                node.relation_edges[nk] = edge_a
            else:
                # Two nodes now denote one relation: pool (presence
                # counts add, NG conjugate pool; base-rate counters
                # add, earliest birth kept -- R5-R1b) and drop the
                # absorbed RelationshipNode from the registry.
                _pool_value_edge_into(edge_s, edge_a)
                edge_s.rel.m_meas += edge_a.rel.m_meas
                edge_s.rel.birth_S = min(edge_s.rel.birth_S,
                                         edge_a.rel.birth_S)
                ontology.drop_relationship(edge_a.rel.rel_id)


def _split_created_pair(a: Concept, b: Concept) -> bool:
    """True when the pair was created by a split/bifurcation of one from
    the other (action-provenance tags, spec E8)."""
    return ((a.provenance == "split"
             and a.provenance_counterpart == b.concept_id)
            or (b.provenance == "split"
                and b.provenance_counterpart == a.concept_id))


def near_spawn_test(ontology: Ontology, new_concept_id: int,
                    runner_up_id: int, background: Background,
                    hysteresis: PairHysteresis, valence: float, v0: float,
                    journal: Journal, tick: int,
                    test_log: Optional[list] = None) -> Optional[MergeEvent]:
    """Immediately after a spawn, run the merge test once against the
    argmax runner-up on the founding token -- by construction the most
    confusable existing structure (spec 8.3, ledger). Reversals pay with
    fresh evidence: a split-created pair has accrued none at spawn time,
    so the test is skipped (spec 8.3, MM-18). Survivor = larger ledger
    mass, ordered by prior_weight (monotone in a~_C, MM-19). eta is the
    PAIR's own hysteresis state (spec 8.3; BUG-1 fix): a never-tested
    pair -- every fresh spawn vs its runner-up -- carries eta = 0.

    test_log (round 9, T-7 LOGGING ONLY): when a list is passed, one
    MergeTestEvent is appended per test -- evaluated or deferred --
    before any MergeEvent. Appending is the only effect; every decision
    line above is untouched."""
    a_id = ontology.resolve(new_concept_id)
    b_id = ontology.resolve(runner_up_id)
    if a_id == b_id:
        if test_log is not None:
            test_log.append(MergeTestEvent(
                tick=tick, route="near_spawn", a_id=a_id, b_id=b_id,
                verdict="deferred", reason="pair_resolved_identical"))
        return None
    ca = ontology.concepts[a_id]
    cb = ontology.concepts[b_id]
    if _split_created_pair(ca, cb):
        if test_log is not None:
            test_log.append(MergeTestEvent(
                tick=tick, route="near_spawn", a_id=a_id, b_id=b_id,
                verdict="deferred", reason="split_pair_fresh_evidence"))
        return None
    lam = lambda_split_vs_pooled(ca, cb, background)
    state = hysteresis.pair(a_id, b_id)
    state.observe(lam)
    eta = state.eta()
    p_new = ontology.concept_ledger.p_new()
    raw = merge_verdict(lam, p_new, valence, v0, eta)
    if test_log is not None:
        test_log.append(MergeTestEvent(
            tick=tick, route="near_spawn", a_id=a_id, b_id=b_id,
            lam=lam,
            theta_m=(math.log(1.0 / p_new)
                     - math.log(1.0 + abs(valence) / v0)),
            eta=eta,
            verdict="merged" if raw == "merge" else "refused",
            raw_verdict=raw,
            lam_families=lambda_families(list(ca.instances),
                                         list(cb.instances), background)))
    if raw != "merge":
        return None
    pw_a = ontology.concept_ledger.prior_weight(a_id)
    pw_b = ontology.concept_ledger.prior_weight(b_id)
    if pw_b >= pw_a:  # ties favor the incumbent runner-up
        survivor, absorbed = b_id, a_id
    else:
        survivor, absorbed = a_id, b_id
    ev = apply_merge(ontology, survivor, absorbed, journal, tick)
    ev.lam = lam
    ev.theta_m = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    ev.eta = eta
    return ev


# =========================================================================
# Retrospective split test (spec 6.5 firing consequence; private, MM-12)
# =========================================================================


def _retrospective_split(ontology: Ontology, concept: Concept,
                         seed_chain_ids: set[int], background: Background,
                         hysteresis: PairHysteresis, valence: float, v0: float,
                         journal: Journal, tick: int) -> Optional[SplitEvent]:
    """The merge machinery run in reverse on a rollup firing (spec 6.5):
    partition seed = instances of positive-terminal-wealth encounters vs
    the rest (seed_chain_ids from ConceptRollup._note_chain); SPLIT iff
    Lambda > theta_m + eta (the symmetric boundary of 8.3's dead zone).
    Either verdict resets W_C to 0 and spends alpha. A split materializes
    the new concept from the seed instances' records (record replay, as
    in bifurcation); ledger bookkeeping is the caller's (LC-4). Private:
    interfaces.py
    declares no public entry point for this test (MM-12). Hysteresis
    keys on the self-pair (C, C) -- the concept under repeated
    reopenings (MM-20, round-2 BUG-1 fix)."""
    concept_id = ontology.resolve(concept.concept_id)
    concept = ontology.concepts[concept_id]
    seed = [r for r in concept.instances if r.chain_id in seed_chain_ids]
    rest = [r for r in concept.instances if r.chain_id not in seed_chain_ids]
    concept.W_C = 0.0  # either verdict resets and spends alpha (spec 6.5)
    if not seed or not rest:
        return None  # no adjudicable partition: defer (MM-12)
    lam = _lambda_records(seed, rest, background)
    state = hysteresis.pair(concept_id, concept_id)
    state.observe(lam)
    eta = state.eta()
    p_new = ontology.concept_ledger.p_new()
    if merge_verdict(lam, p_new, valence, v0, eta) != "split":
        return None
    from .monitors import _materialize_from_records
    new_c = _materialize_from_records(sorted(seed, key=lambda r: r.tick),
                                      ontology, background, type(concept),
                                      tick, concept_id)
    new_c.instances = sorted(seed, key=lambda r: r.tick)[-_RETAINED_CAP:]
    concept.instances = rest
    # Ledger birth accounting for new_c is the CALLER's (LC-4; R5-G-1
    # fix). NOTE: this private path is currently uncalled -- the live
    # rollup route is learner._retrospective_split (LC-9).
    return SplitEvent(tick=tick, concept_id=concept_id,
                      new_concept_id=new_c.concept_id, lam=lam)


# =========================================================================
# Context-merge backstop: spec 8.3 one level up (round 4; IC-F1-20(v)
# promoted to REQUIRED by the round-3 audit -- OW context explosion
# 392-397 nodes for 6 situation types with no absorber).
# =========================================================================
#
# Contexts retain no instance records (spec E5/E6: their record stores
# ARE the summaries), so the closed-form conjugate marginal likelihoods
# of 8.3 are computed FROM the summary stores directly ("the summaries
# ARE the replay of R", spec 5.2 note). Evidence basis mirrors the pinned
# 8.3 rule (span the full monitor event space): multiplicity count-
# ladder rungs (j >= 2 only, R5-R1), RELATIONSHIP channels (aggregation
# presence Beta + RelationshipNode NG value law, ruling #11), scene
# value/delta ValueEdges, and
# (C, K)-keyed transform posteriors. Episodic successor edges are NOT in
# the basis (the context detector does not score them as evidence).
# Channels present in only ONE context of the pair contribute 0 (the
# open-world convention of spec 3.1: unknown-to-one cancels -- we cannot
# reconstruct the other side's absence stream from its stores); a pair
# with NO shared channel has no adjudicable overlap and the test DEFERS
# (the MM-12 "no adjudicable partition" convention), which also blocks
# the degenerate merge of structurally disjoint contexts. All choices
# recorded as R4-F1-3..7 in implementation-choices.md.


def _log_ml_beta(a: float, b: float) -> float:
    """log marginal likelihood of the Bernoulli stream summarized by
    Beta counts (a, b) under the innate Beta(1,1) prior: log B(a, b)
    (log B(1,1) = 0). Exact for integer streams; decayed non-integer
    counts read as effective evidence (the stores ARE the record)."""
    return lgamma(a) + lgamma(b) - lgamma(a + b)


def _lambda_beta_pair(ca: Any, cb: Any) -> float:
    """Lambda contribution of one shared Beta channel: split MLs minus
    the pooled ML (counts add, one innate (1,1) retained -- spec 8.3)."""
    split = _log_ml_beta(ca.a, ca.b) + _log_ml_beta(cb.a, cb.b)
    pooled = _log_ml_beta(ca.a + cb.a - 1.0, ca.b + cb.b - 1.0)
    return split - pooled


def _log_ml_ng_summary(ng: Any, beta0: float, log_p0: float) -> float:
    """log marginal likelihood of the value stream summarized by an
    NGSummary grown from the birth row (x1, 1, 1, beta0) with the first
    datum priced by the base measure (the kappa0 = 0 convention of spec
    5.2, exactly as _value_chain prices records):

      log ML = log_p0 + lgamma(alpha) - alpha*log(beta)
               - 0.5*log(kappa) + log(beta0)
               - 0.5*(kappa - 1)*log(2*pi)

    (conjugate NG normalizer ratio Z(post)/Z(birth), n = kappa data).
    Sanity: at the birth state (alpha=1, beta=beta0, kappa=1) this is
    exactly log_p0. Decay/floor make stored summaries approximate
    conjugate posteriors; accepted (the summaries ARE the record)."""
    if ng is None or ng.kappa <= 0.0 or ng.alpha <= 0.0 or ng.beta <= 0.0:
        return 0.0
    return (log_p0 + lgamma(ng.alpha) - ng.alpha * math.log(ng.beta)
            - 0.5 * math.log(ng.kappa) + math.log(beta0)
            - 0.5 * (ng.kappa - 1.0) * math.log(2.0 * math.pi))


def _lambda_value_edge_pair(ea: Any, eb: Any, beta0: float,
                            log_p0: float) -> float:
    """Lambda contribution of one shared ValueEdge channel: presence
    Beta pair plus the NG value pair (pooled NG via _pool_ng_group, the
    PR-2 convention). The split hypothesis pays log_p0 for each side's
    founding datum, the pooled for one -- the same founding asymmetry
    the concept-tier _lambda_records carries per shared value channel."""
    total = _lambda_beta_pair(ea.presence, eb.presence)
    if ea.ng is not None and eb.ng is not None:
        pooled = _pool_ng_group([ea.ng, eb.ng])
        total += (_log_ml_ng_summary(ea.ng, beta0, log_p0)
                  + _log_ml_ng_summary(eb.ng, beta0, log_p0)
                  - _log_ml_ng_summary(pooled, beta0, log_p0))
    return total


# -------------------------------------------------------------------------
# Fresh-evidence stream pricing (round 5; spec 8.3 "REVERSALS PAY WITH
# FRESH EVIDENCE" made real for the context tier). A merge that would
# undo a detector (split-route) birth "may be decided only on evidence
# accrued after the earlier action" -- rounds 1-4 enforced only a
# same-tick skip and then ran the FULL-LIFETIME store Lambda, so the
# incumbent's pre-split history (thousands of effective observations)
# adjudicated the reversal and re-absorbed every GC day/night newborn at
# its first commit (R4-V-4, Lambda -109).
#
# FORM, with its derivation recorded: the first construction tried --
# conditioning both hypotheses on the pre-split data as informative
# priors and pricing the post-split streams by conjugate normalizer
# ratios -- is PROVABLY A NO-OP: with conjugate summaries the pooled
# posterior of (prior at T + post-T data) equals the pool of the current
# summaries, so Z(then)/Z(innate) multiplies split and pooled sides
# identically and Lambda is unchanged (verified numerically to 1e-12
# before discarding). The fresh-evidence rule therefore requires the
# CONCEPT-TIER form: the concept tier's Lambda runs over the pair's
# BOUNDED RETAINED RECORDS priced from birth-table priors -- pre-split
# history enters neither as evidence nor as prior. The store-based
# analog: build each side's EFFECTIVE POST-SPLIT STORE from
# sufficient-statistic differences (current summary minus birth-tick
# snapshot; one innate Beta(1,1) restored; NG rebuilt as a birth-grown
# summary of the fresh stream) and run the EXISTING full-store Lambda
# formulas on those effective stores. The split-born side has no
# pre-split store, so its effective store IS its store (its founding
# materialization is the chain record that fired the detector -- the
# 5.3 certificate evidence in store form, exactly what the concept
# tier's newborn contributes as records). A channel with no fresh
# stream on EITHER side is skipped (spec 3.1 unknown-to-one cancels);
# a pair with NO adjudicable fresh channel DEFERS (the MM-12
# convention) -- the test simply waits until the partner has accrued
# post-split evidence, which replaces any tuned deferral window. With
# no snapshot the effective store is the full store, so non-split pairs
# and the argmax near-spawn route reduce EXACTLY to the round-4 test.
# -------------------------------------------------------------------------


def _lambda_beta_counts(fa: tuple, fb: tuple) -> float:
    """_lambda_beta_pair over bare (a, b) count tuples."""
    split = _log_ml_beta(fa[0], fa[1]) + _log_ml_beta(fb[0], fb[1])
    pooled = _log_ml_beta(fa[0] + fb[0] - 1.0, fa[1] + fb[1] - 1.0)
    return split - pooled


def _fresh_beta(now: Any, then: Optional[tuple]) -> Optional[tuple]:
    """Effective post-snapshot Beta state (a, b) with one innate (1,1)
    restored; None when no fresh presence mass has accrued (negative
    increments under interleaved lazy decay clamp to zero -- decayed
    counts are accepted as effective evidence, R4-F1-5). `now` is a
    BetaCount or a bare (a, b) tuple."""
    na, nb = (now if isinstance(now, tuple) else (now.a, now.b))
    if then is None:
        return (na, nb)  # whole store is the fresh stream
    da = max(0.0, na - then[0])
    db = max(0.0, nb - then[1])
    if da + db <= 1e-9:
        return None
    return (1.0 + da, 1.0 + db)


def _fresh_ng(now: Any, then4: Optional[tuple], beta0: float) -> Any:
    """Effective post-snapshot NG summary: the fresh value stream's
    sufficient statistics (n, mean, SS) recovered by conjugate-update
    inversion, rebuilt as a birth-grown summary (novelty prior kappa0=0,
    alpha0=1/2, beta0), so _log_ml_ng_summary prices it exactly as the
    concept tier prices fresh records. None when no fresh data. The
    beta floor and lazy decay make the inversion approximate; SS is
    clamped at 0 (recorded, same acceptance as R4-F1-5)."""
    ed = _edges()
    if now is None or now.kappa <= 0.0:
        return None
    if then4 is None or then4[1] <= 0.0:
        return now  # whole store is the fresh stream
    mu_t, k_t, _a_t, b_t = then4
    n = now.kappa - k_t
    if n <= 1e-9:
        return None
    sum_x = now.kappa * now.mu - k_t * mu_t
    xbar = sum_x / n
    corr = k_t * n / (k_t + n) * (xbar - mu_t) ** 2
    ss = max(0.0, 2.0 * (now.beta - b_t) - corr)
    alpha = 0.5 + 0.5 * n
    return ed.NGSummary(mu=xbar, kappa=n, alpha=alpha,
                        beta=max(beta0 + 0.5 * ss, alpha * beta0))


def _lambda_value_edge_fresh(ea: Any, eb: Any,
                             then_a: Optional[tuple],
                             then_b: Optional[tuple],
                             beta0: float, log_p0: float
                             ) -> tuple[float, bool]:
    """(Lambda contribution, scored?) of one shared ValueEdge channel
    over the sides' effective post-snapshot stores. then_x = ((a, b),
    ng4 | None) at the governing split tick, or None (full store).
    Reduces exactly to _lambda_value_edge_pair when both thens are
    None. A sub-channel (presence / value) with no fresh stream on
    either side is skipped; scored = False when nothing adjudicates."""
    fa = _fresh_beta(ea.presence, None if then_a is None else then_a[0])
    fb = _fresh_beta(eb.presence, None if then_b is None else then_b[0])
    nga = None if ea.ng is None else _fresh_ng(
        ea.ng, None if then_a is None else then_a[1], beta0)
    ngb = None if eb.ng is None else _fresh_ng(
        eb.ng, None if then_b is None else then_b[1], beta0)
    total = 0.0
    scored = False
    if fa is not None and fb is not None:
        total += _lambda_beta_counts(fa, fb)
        scored = True
    if nga is not None and ngb is not None:
        pooled = _pool_ng_group([nga, ngb])
        total += (_log_ml_ng_summary(nga, beta0, log_p0)
                  + _log_ml_ng_summary(ngb, beta0, log_p0)
                  - _log_ml_ng_summary(pooled, beta0, log_p0))
        scored = True
    return total, scored


def _type_pooled_transform(concept: Concept, kid: int, ttype: str
                           ) -> Optional[tuple]:
    """ALL rivals of semantic type ttype keyed to context kid on this
    concept, POOLED (presence adds with one innate retained; channels
    via _pool_ng_group -- the PR-2 convention). Returns ((a, b),
    {ch: NGSummary}) or None.

    Round-5 amendment to the R4-F1-4 strongest-per-type convention,
    driven by decomposition evidence: the (day, night) context pair in
    GC s2 was held apart ONLY by its transform Lambda term (+250..272
    nats -- exactly spec 8.3's pin that realized transform gain is what
    keeps behaviorally split pairs above the merge boundary), and that
    term CRASHED to +121 in a single episode when the strongest-per-
    type SELECTION flipped (fresh rivals / presence decay), instantly
    merging the pair (lam -71). The pooled total posterior moves
    smoothly under rival churn; no thresholds involved."""
    ts = [tr for tk, tr in concept.transforms.items()
          if tk[0] == kid and tr.transform_type == ttype]
    if not ts:
        return None
    a = 1.0 + sum(t.presence.a - 1.0 for t in ts)
    b = 1.0 + sum(t.presence.b - 1.0 for t in ts)
    channels: dict[str, Any] = {}
    for ch in sorted({c for t in ts for c in t.channels}):
        ng = _pool_ng_group([t.channels[ch] for t in ts
                             if ch in t.channels])
        if ng is not None:
            channels[ch] = ng
    return (a, b), channels


def snapshot_context_basis(ontology: Ontology, node: Any) -> dict:
    """Frozen copy of one context's Lambda-basis stores (the R4-F1-4
    basis: member ladders, relation / scene / scene-delta ValueEdges,
    strongest (C, K)-keyed transform per (concept, semantic type))."""

    def edge_state(e: Any) -> tuple:
        ng4 = None
        if e.ng is not None and e.ng.kappa > 0.0:
            ng4 = (e.ng.mu, e.ng.kappa, e.ng.alpha, e.ng.beta)
        return ((e.presence.a, e.presence.b), ng4)

    snap: dict[str, Any] = {
        "ladders": {cid: [(r.a, r.b) for r in ladder]
                    for cid, ladder in node.member_ladders.items()},
        "relation": {k: edge_state(e)
                     for k, e in node.relation_edges.items()},
        "scene": {k: edge_state(e) for k, e in node.scene_edges.items()},
        "scene_delta": {k: edge_state(e)
                        for k, e in node.scene_delta_edges.items()},
        "transforms": {},
    }
    kid = node.context_id
    for concept in ontology.live_concepts():
        ttypes = sorted({tr.transform_type
                         for tk, tr in concept.transforms.items()
                         if tk[0] == kid})
        for ttype in ttypes:
            pooled = _type_pooled_transform(concept, kid, ttype)
            if pooled is None:
                continue
            (a, b), channels = pooled
            snap["transforms"][(concept.concept_id, ttype)] = (
                (a, b),
                {ch: (ng.mu, ng.kappa, ng.alpha, ng.beta)
                 for ch, ng in channels.items() if ng.kappa > 0.0})
    return snap


def _pool_snap_beta(x: tuple, y: tuple) -> tuple:
    """Counts add, one innate (1,1) retained (spec 8.3)."""
    return (x[0] + y[0] - 1.0, x[1] + y[1] - 1.0)


def _pool_snap_ng4(x4: Optional[tuple], y4: Optional[tuple]
                   ) -> Optional[tuple]:
    ed = _edges()
    if x4 is None:
        return y4
    if y4 is None:
        return x4
    p = _pool_ng_group([
        ed.NGSummary(mu=x4[0], kappa=x4[1], alpha=x4[2], beta=x4[3]),
        ed.NGSummary(mu=y4[0], kappa=y4[1], alpha=y4[2], beta=y4[3])])
    if p is None:
        return None
    return (p.mu, p.kappa, p.alpha, p.beta)


def _resolve_snapshot(ontology: Ontology, snap: Optional[dict]
                      ) -> Optional[dict]:
    """Re-key a birth-time snapshot through the CONCEPT alias table so
    it matches the live stores' keys after concept merges (the BUG-12
    re-key-on-event discipline applied to the frozen copy); colliding
    resolved keys pool with the spec 8.3 conventions."""
    if snap is None:
        return None
    out: dict[str, Any] = {
        "ladders": {}, "relation": {},
        "scene": dict(snap["scene"]),
        "scene_delta": dict(snap["scene_delta"]),
        "transforms": {},
    }
    for cid, rungs in snap["ladders"].items():
        rid = ontology.resolve(cid)
        cur = out["ladders"].get(rid)
        if cur is None:
            out["ladders"][rid] = [tuple(r) for r in rungs]
            continue
        merged = []
        for j in range(max(len(cur), len(rungs))):
            if j < len(cur) and j < len(rungs):
                merged.append(_pool_snap_beta(cur[j], tuple(rungs[j])))
            elif j < len(cur):
                merged.append(cur[j])
            else:
                merged.append(tuple(rungs[j]))
        out["ladders"][rid] = merged
    for (a, b, rt), st in snap["relation"].items():
        ra, rb = ontology.resolve(a), ontology.resolve(b)
        nk = (min(ra, rb), max(ra, rb), rt)
        cur = out["relation"].get(nk)
        if cur is None:
            out["relation"][nk] = st
        else:
            out["relation"][nk] = (_pool_snap_beta(cur[0], st[0]),
                                   _pool_snap_ng4(cur[1], st[1]))
    for (cid, tt), st in snap["transforms"].items():
        nk = (ontology.resolve(cid), tt)
        cur = out["transforms"].get(nk)
        if cur is None:
            out["transforms"][nk] = st
        else:
            chans = dict(cur[1])
            for ch, ng4 in st[1].items():
                chans[ch] = _pool_snap_ng4(chans.get(ch), ng4)
            out["transforms"][nk] = (_pool_snap_beta(cur[0], st[0]), chans)
    return out


class SplitEvidenceRegistry:
    """PROTOTYPE (round 6, R6-C-4: context-merge support machinery;
    exercised only under --config prototype -- in as-written config
    contexts never merge and no detector births occur, so nothing is
    ever registered). Round 5: per detector-born (split-route) context,
    the Lambda-basis
    snapshots of every context live at the birth tick, so any later
    merge test involving the newborn can price fresh (post-split)
    streams only (spec 8.3 reversals-pay-with-fresh-evidence). Entries
    deactivate when the node's provenance stops being "split" (a later
    merge stamps the survivor "merge" -- the latest action is then no
    longer the split) and are discarded when the newborn is absorbed."""

    def __init__(self) -> None:
        self._entries: dict[int, dict[str, Any]] = {}

    def register(self, ontology: Ontology, newborn_id: int,
                 tick: int) -> None:
        partners: dict[int, dict] = {}
        for kid, node in sorted(ontology.contexts.items()):
            if node.alias_of is not None or kid == newborn_id:
                continue
            partners[kid] = snapshot_context_basis(ontology, node)
        self._entries[newborn_id] = {"tick": tick, "partners": partners}

    def discard(self, kid: int) -> None:
        self._entries.pop(kid, None)

    def entry_for_pair(self, ka: Any, kb: Any
                       ) -> tuple[Optional[dict], Optional[dict]]:
        """(then-snapshot for side a, then-snapshot for side b): the
        prior states for the fresh-evidence Lambda. The split-born side
        gets None (its whole store is post-action); the partner gets its
        snapshot at the split tick (None if unborn then = whole store
        fresh, which prices identically). Both None when no live split
        entry applies -- the full-store Lambda, unchanged. With two
        split-born members the LATEST action governs (its reversal is
        the one at stake).

        Round-5 amendment (GC decomposition evidence): an entry stays
        active while its NODE lives, regardless of the provenance tag.
        Spec E8/8.3 say the action-provenance tag records CREATED-BY
        and "survives aliasing and transitive merges"; apply_context_
        merge stamps the SURVIVOR "merge", which is participation, not
        creation -- consulting the tag here deactivated the protection
        the moment the newborn absorbed its first shard (GC s1 t156:
        night newborn absorbed a shard, lost its tag, and every later
        test ran full-store). Entry lifecycle: created at the split,
        discarded when the newborn itself is absorbed."""
        cands = []
        for node, other in ((ka, kb), (kb, ka)):
            e = self._entries.get(node.context_id)
            if e is not None:
                cands.append((e["tick"], node.context_id,
                              other.context_id, e))
        if not cands:
            return None, None
        cands.sort(key=lambda c: (c[0], c[1]))
        _t, s_id, p_id, e = cands[-1]
        p_snap = e["partners"].get(p_id)
        if s_id == ka.context_id:
            return None, p_snap
        return p_snap, None


def _strongest_transform(concept: Concept, kid: int,
                         ttype: str) -> Optional[Any]:
    """Strongest (largest a+b) transform of semantic type ttype keyed to
    context kid on this concept (the MM-6 concept-marginal convention
    applied per (C, K); rival discriminators in the dict key carry no
    cross-context identity)."""
    best = None
    for tkey, tr in concept.transforms.items():
        if tkey[0] != kid or tr.transform_type != ttype:
            continue
        if best is None or (tr.presence.a + tr.presence.b) > (
                best.presence.a + best.presence.b):
            best = tr
    return best


def lambda_context_split_vs_pooled(ontology: Ontology, ka: Any, kb: Any,
                                   background: Background,
                                   snap_a: Optional[dict] = None,
                                   snap_b: Optional[dict] = None
                                   ) -> Optional[float]:
    """Lambda = log ML_split - log ML_pooled over the pair's SHARED
    record-store channels (module-section conventions above). snap_a /
    snap_b (round 5): each side's Lambda-basis snapshot at the governing
    split tick -- when present, only that side's POST-SNAPSHOT stream is
    priced (fresh-evidence rule); None prices the full store, and with
    both None this is exactly the round-4 full-store Lambda. Returns
    None when the pair shares no channel OR when a snapshot applies and
    no fresh stream has accrued yet on any shared channel (both defer,
    the MM-12 no-adjudicable-partition convention)."""
    sa = _resolve_snapshot(ontology, snap_a)
    sb = _resolve_snapshot(ontology, snap_b)
    total = 0.0
    shared = 0

    def then_of(snap: Optional[dict], section: str, key: Any) -> Any:
        return None if snap is None else snap[section].get(key)

    # Round 5 R1: ladder channels enter the basis at MULTIPLICITY rungs
    # only (j >= 2); rung 1 was membership semantics (ruling #11 --
    # membership evidence is the relation channels below). The shared
    # rung-1 Betas of same-participant pairs were near-identical across
    # regimes and contributed only pooling bonus.
    for cid in sorted(set(ka.member_ladders) & set(kb.member_ladders)):
        la, lb = ka.member_ladders[cid], kb.member_ladders[cid]
        ta_l = then_of(sa, "ladders", cid) or []
        tb_l = then_of(sb, "ladders", cid) or []
        for j in range(1, min(len(la), len(lb))):
            fa = _fresh_beta(la[j], ta_l[j] if sa is not None
                             and j < len(ta_l) else None)
            fb = _fresh_beta(lb[j], tb_l[j] if sb is not None
                             and j < len(tb_l) else None)
            if fa is None or fb is None:
                continue  # no fresh stream on a side: skip (defers)
            total += _lambda_beta_counts(fa, fb)
            shared += 1

    for key in sorted(set(ka.relation_edges) & set(kb.relation_edges)):
        rtype = key[2]
        try:
            sigma = background.sigma_f(rtype)
            lp0 = background.log_p0(rtype)
        except KeyError:
            continue
        lam_c, scored = _lambda_value_edge_fresh(
            ka.relation_edges[key], kb.relation_edges[key],
            then_of(sa, "relation", key), then_of(sb, "relation", key),
            sigma * sigma, lp0)
        if scored:
            total += lam_c
            shared += 1

    for ftype in sorted(set(ka.scene_edges) & set(kb.scene_edges)):
        try:
            sigma = background.sigma_f(ftype)
            lp0 = background.log_p0(ftype)
        except KeyError:
            continue
        lam_c, scored = _lambda_value_edge_fresh(
            ka.scene_edges[ftype], kb.scene_edges[ftype],
            then_of(sa, "scene", ftype), then_of(sb, "scene", ftype),
            sigma * sigma, lp0)
        if scored:
            total += lam_c
            shared += 1

    for ftype in sorted(set(ka.scene_delta_edges)
                        & set(kb.scene_delta_edges)):
        try:
            sigma = background.sigma_f(ftype)
            lp0 = background.log_p0_delta(ftype)
        except KeyError:
            continue
        lam_c, scored = _lambda_value_edge_fresh(
            ka.scene_delta_edges[ftype], kb.scene_delta_edges[ftype],
            then_of(sa, "scene_delta", ftype),
            then_of(sb, "scene_delta", ftype),
            2.0 * sigma * sigma, lp0)
        if scored:
            total += lam_c
            shared += 1

    # (C, K)-keyed transform posteriors (the 8.3 behavior pin one level
    # up: without them, contexts split on regime dynamics would re-merge
    # on appearance overlap and cycle against the detector). Round 5:
    # per side, ALL rivals of the semantic type pooled
    # (_type_pooled_transform) -- the strongest-per-type selection made
    # this family collapse ~150 nats on a single selection flip.
    kid_a, kid_b = ka.context_id, kb.context_id
    for concept in ontology.live_concepts():
        ttypes = sorted({tr.transform_type
                         for tkey, tr in concept.transforms.items()
                         if tkey[0] in (kid_a, kid_b)})
        for ttype in ttypes:
            ta = _type_pooled_transform(concept, kid_a, ttype)
            tb = _type_pooled_transform(concept, kid_b, ttype)
            if ta is None or tb is None:
                continue
            (pa, cha), (pb, chb) = ta, tb
            tkey = (concept.concept_id, ttype)
            then_a = then_of(sa, "transforms", tkey)
            then_b = then_of(sb, "transforms", tkey)
            fa = _fresh_beta(pa, None if then_a is None else then_a[0])
            fb = _fresh_beta(pb, None if then_b is None else then_b[0])
            if fa is not None and fb is not None:
                total += _lambda_beta_counts(fa, fb)
                shared += 1
            for ch in sorted(set(cha) & set(chb)):
                try:
                    sigma = background.sigma_f(ch)
                    lp0 = background.log_p0_delta(ch)
                except KeyError:
                    continue
                beta0 = 2.0 * sigma * sigma
                nga = _fresh_ng(cha[ch],
                                None if then_a is None
                                else then_a[1].get(ch), beta0)
                ngb = _fresh_ng(chb[ch],
                                None if then_b is None
                                else then_b[1].get(ch), beta0)
                if nga is None or ngb is None:
                    continue
                pooled = _pool_ng_group([nga, ngb])
                total += (_log_ml_ng_summary(nga, beta0, lp0)
                          + _log_ml_ng_summary(ngb, beta0, lp0)
                          - _log_ml_ng_summary(pooled, beta0, lp0))
                shared += 1

    if shared == 0:
        return None  # no adjudicable (fresh) overlap: defer
    return total


def _split_created_context_pair(a: Any, b: Any) -> bool:
    """Context-tier fresh-evidence guard (spec 8.3 / E8 one level up):
    True when one of the pair was bifurcated from the other."""
    return ((a.provenance == "split"
             and a.provenance_counterpart == b.context_id)
            or (b.provenance == "split"
                and b.provenance_counterpart == a.context_id))


def _rekey_transforms_for_context_merge(concept: Concept, survivor_kid: int,
                                        absorbed_kid: int) -> None:
    """Re-key one concept's (absorbed_kid, *) transforms to the survivor
    context, pooling per SEMANTIC type where the survivor context
    already holds the type (the _pool_transforms conventions: presence
    adds with one innate retained, channels pool conjugately, rival
    structure preserved for one-sided groups, #n discrimination on
    key collision)."""
    moved = sorted(k for k in concept.transforms if k[0] == absorbed_kid)
    if not moved:
        return
    for old_key in moved:
        tr = concept.transforms.pop(old_key)
        partner = _strongest_transform(concept, survivor_kid,
                                       tr.transform_type)
        if partner is not None:
            _pool_beta_into(partner.presence, tr.presence)
            for ch, ng in tr.channels.items():
                if ch in partner.channels:
                    pooled = _pool_ng_group([partner.channels[ch], ng])
                    if pooled is not None:
                        partner.channels[ch] = pooled
                else:
                    partner.channels[ch] = ng
            partner.last_used_tick = max(partner.last_used_tick,
                                         tr.last_used_tick)
            continue
        key = (survivor_kid, tr.transform_type)
        n = 1
        while key in concept.transforms:
            n += 1
            key = (survivor_kid, "%s#%d" % (tr.transform_type, n))
        concept.transforms[key] = tr


def apply_context_merge(ontology: Ontology, survivor_id: int,
                        absorbed_id: int, journal: Journal,
                        tick: int) -> ContextMergeEvent:
    """Merge mechanics one level up (spec 8.3; round 4): member ladders
    pool rung-wise; relation / scene / scene-delta ValueEdges pool per
    key; episodic successor edges move (self-loops re-keyed, shared keys
    pool); significance pools; every live concept's (K_abs, *) transform
    keys re-key to the survivor; the absorbed node becomes an ALIAS
    (resolve_context follows it, BUG-11 discipline); ledger
    re-accounting on the CONTEXT ledger (spawn reclassified non-novel)
    AND the concept ledger's per-context localization bucket transfers
    (merge_context_bucket), preserving sum_C a~_{C,X} = n~_X. The E8
    provenance tag stamps the survivor. lam/theta_m/eta on the returned
    event are filled by the caller."""
    survivor_id = ontology.resolve_context(survivor_id)
    absorbed_id = ontology.resolve_context(absorbed_id)
    surv = ontology.contexts[survivor_id]
    absd = ontology.contexts[absorbed_id]

    for cid, ladder_a in sorted(absd.member_ladders.items()):
        ladder_s = surv.member_ladders.get(cid)
        if ladder_s is None:
            surv.member_ladders[cid] = ladder_a
        else:
            for j, rung in enumerate(ladder_a):
                if j < len(ladder_s):
                    _pool_beta_into(ladder_s[j], rung)
                else:
                    ladder_s.append(rung)

    # Relation aggregations (round 5 R1): a moved aggregation keeps its
    # RelationshipNode; a pooled pair keeps the survivor's node (pooled
    # value law) and the absorbed node leaves the registry.
    for key in sorted(absd.relation_edges, key=str):
        edge_a = absd.relation_edges[key]
        edge_s = surv.relation_edges.get(key)
        if edge_s is None:
            surv.relation_edges[key] = edge_a
        else:
            _pool_value_edge_into(edge_s, edge_a)
            edge_s.rel.m_meas += edge_a.rel.m_meas
            edge_s.rel.birth_S = min(edge_s.rel.birth_S,
                                     edge_a.rel.birth_S)
            ontology.drop_relationship(edge_a.rel.rel_id)

    for store_name in ("scene_edges", "scene_delta_edges"):
        store_a = getattr(absd, store_name)
        store_s = getattr(surv, store_name)
        for key in sorted(store_a, key=str):
            edge_a = store_a[key]
            edge_s = store_s.get(key)
            if edge_s is None:
                store_s[key] = edge_a
            else:
                _pool_value_edge_into(edge_s, edge_a)

    for (act, succ), bc in sorted(absd.successors.items(),
                                  key=lambda kv: (str(kv[0][0]), kv[0][1])):
        succ = ontology.resolve_context(succ)
        if succ == absorbed_id:
            succ = survivor_id  # self-loop follows the merge
        key = (act, succ)
        existing = surv.successors.get(key)
        if existing is None:
            surv.successors[key] = bc
        else:
            _pool_beta_into(existing, bc)

    if absd.significance is not None:
        if surv.significance is None:
            surv.significance = absd.significance
        else:
            _pool_value_edge_into(surv.significance, absd.significance)

    for concept in ontology.live_concepts():
        _rekey_transforms_for_context_merge(concept, survivor_id,
                                            absorbed_id)

    absd.member_ladders = {}
    absd.relation_edges = {}
    absd.scene_edges = {}
    absd.scene_delta_edges = {}
    absd.successors = {}
    absd.significance = None
    absd.alias_of = survivor_id

    surv.provenance = "merge"
    surv.provenance_counterpart = absorbed_id
    surv.provenance_tick = tick

    ontology.context_ledger.merge_reaccount(survivor_id, absorbed_id)
    ontology.concept_ledger.merge_context_bucket(survivor_id, absorbed_id)

    return ContextMergeEvent(tick=tick, survivor_id=survivor_id,
                             absorbed_id=absorbed_id)


def context_merge_test(ontology: Ontology, a_id: int, b_id: int,
                       background: Background, hysteresis: PairHysteresis,
                       valence: float, v0: float, journal: Journal,
                       tick: int, route: str,
                       split_registry: Optional[SplitEvidenceRegistry]
                       = None) -> Optional[ContextMergeEvent]:
    """PROTOTYPE (round 6, R6-C-4): the context-tier merge backstop is
    NOT part of the theory as written (spec 4.2: "contexts currently
    have no merge machinery") -- the learner calls this only under
    --config prototype. The 8.3 test one level up: per-pair cached
    Lambda + per-pair eta
    (the SAME PairHysteresis machinery on a SEPARATE registry -- context
    ids collide numerically with concept ids, so the registries never
    mix, BUG-11 discipline); theta_m = log(1/p_new_ctx) - log(1+|v|/v0)
    from the CONTEXT ledger; MERGE iff Lambda < theta_m - eta. Survivor
    = larger context-ledger mass via prior_weight, ties favoring b_id
    (the incumbent runner-up at near-spawn). Fresh-evidence rule: a
    split-created pair is tested only on evidence accrued after the
    split -- at the context tier the accruing unit is the post-split
    snapshot, so the test is skipped iff tick <= provenance_tick (and
    always at near-spawn, where the pair is same-tick by construction).
    Returns the ContextMergeEvent on MERGE, else None. Defers (None,
    no Lambda observation) when the pair shares no channel."""
    a_id = ontology.resolve_context(a_id)
    b_id = ontology.resolve_context(b_id)
    if a_id == b_id:
        return None
    ka = ontology.contexts.get(a_id)
    kb = ontology.contexts.get(b_id)
    if ka is None or kb is None:
        return None
    if _split_created_context_pair(ka, kb):
        newest = max(ka.provenance_tick, kb.provenance_tick)
        if tick <= newest:
            return None
    # Generalized fresh-evidence guard (R4-F1-10): a SPLIT-born context
    # carries a same-tick 5.3 certificate (the shadow out-predicted the
    # frozen incumbent on real evidence); merging it away against ANY
    # partner before it accrues post-split evidence reverses that split
    # on zero new evidence -- spec 8.3's "reversals pay with fresh
    # evidence" applied to the newborn itself, not only the (parent,
    # child) pair. The store-based Lambda is also structurally
    # merge-biased for a one-snapshot shadow store (split advantage
    # scales with the newborn's data mass), so a same-tick verdict
    # could only ever ratify absorption.
    for node in (ka, kb):
        if node.provenance == "split" and tick <= node.provenance_tick:
            return None
    # Round 5 (R4-V-4 cure): a pair whose merge would reverse a
    # detector-route split is adjudicated on POST-SPLIT streams only,
    # via the birth-tick snapshots in the SplitEvidenceRegistry; the
    # round-4 build ran the full-lifetime store Lambda here and the
    # incumbent's pre-split history re-absorbed every GC day/night
    # newborn at its first commit (Lambda -109).
    snap_a = snap_b = None
    if split_registry is not None:
        snap_a, snap_b = split_registry.entry_for_pair(ka, kb)
    lam = lambda_context_split_vs_pooled(ontology, ka, kb, background,
                                         snap_a, snap_b)
    if lam is None:
        return None  # no shared channel / no fresh stream yet (defer)
    state = hysteresis.pair(a_id, b_id)
    first_obs = state.cached_lambda() is None
    state.observe(lam)
    eta = state.eta()
    # Round 5 (decomposition evidence, GC s1 t278): a REVERSAL verdict
    # requires the pair's self-measured dead zone to EXIST. eta is
    # "the running mean absolute per-encounter increment of Lambda"
    # (spec 8.3) -- undefined before two observations -- and the first
    # adjudicable fresh-evidence observation of a split-reversal pair
    # only CACHES Lambda ("Lambda is cached per pair"), issuing no
    # verdict. Without this, the day/night newborn was re-absorbed on
    # a thin first fresh stream (lam -8.19, light evidence +3.5 nats,
    # eta = 0). Ordinary pairs (no registry entry) keep the round-4
    # first-observation convention: near-spawn absorption of redundant
    # spawns is first-observation by construction and the OW backstop
    # depends on it. Threshold-free: uses only eta-definedness.
    if (snap_a is not None or snap_b is not None) and first_obs:
        return None
    p_new = ontology.context_ledger.p_new()
    if merge_verdict(lam, p_new, valence, v0, eta) != "merge":
        return None
    pw_a = ontology.context_ledger.prior_weight(a_id)
    pw_b = ontology.context_ledger.prior_weight(b_id)
    if pw_b >= pw_a:  # ties favor the incumbent runner-up
        survivor, absorbed = b_id, a_id
    else:
        survivor, absorbed = a_id, b_id
    ev = apply_context_merge(ontology, survivor, absorbed, journal, tick)
    ev.lam = lam
    ev.theta_m = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    ev.eta = eta
    ev.route = route
    if split_registry is not None:
        split_registry.discard(ev.absorbed_id)  # dead id: entry inert
    return ev


# =========================================================================
# =========================================================================
# ABSTRACTION CORE (interfaces Section 19; AMD 2, 3.1, 5.3, 6, 7;
# AMD 10.2/10.7 one tier up). Owner: ABSTRACTION CORE (hierarchy.py,
# graph.py, merge.py).
#
# VERDICT ROUTING per FILL-2 (SMD SM-1(b) reversibility asymmetry):
# three_way_comparison COMPUTES and never executes (executed=False on
# every returned result). REVERSIBLE executors here (apply_hoist,
# apply_devolve, apply_channel_hoist) may be fired from record verdicts
# or monitor certificates; DESTRUCTIVE executors (apply_dissolution)
# fire ONLY on a Section-21 monitor certificate -- the caller enforces
# the gate, and a record dissolution verdict is logged pressure.
#
# Record-tier channel keys (FILL-11): "f:<type>" and "t:<type>" at the
# concept tier (InstanceRecord carries no context key); TenureRecord
# keys verbatim at the context tier ("agg:<ca>|<cb>|<rt>",
# "tx:<cid>:<type>", "rung:<cid>:<j>", "succ:<action>:<dest>").
# =========================================================================
# =========================================================================


_LAST_TXN: list[StructureTransaction] = []


def last_transaction() -> Optional[StructureTransaction]:
    """The most recent founding transaction (rollback exercise: AMD 7.3
    item 5 -- the self-test rolls one back against a full dump)."""
    return _LAST_TXN[-1] if _LAST_TXN else None


def _log2sumexp(a: float, b: float) -> float:
    """logsumexp of two terms (AMD 2.2 smooth maximum)."""
    m = max(a, b)
    return m + math.log(math.exp(a - m) + math.exp(b - m))


def _placement_log_weights(price: float) -> tuple[float, float]:
    """SCR-MOD-1 (SCREEN-1 prerequisite correction, AUTHOR-FLAGGED):
    the pricing-consistent placement prior of the H_part marginal,
    (log w_shared, log w_override).

    THE DEFECT (measured shape, final-report 3.5 fabrication engine):
    under the DECISION-2 uniform (1/2, 1/2) placement prior, H_part's
    per-channel contribution relative to H_sep is
    logsumexp(ml_pool - ml_sep, 0) - log 2, which rewards AGREEMENT
    without bound (a truly shared channel's pooling gain grows ~
    (1/2) log n) while capping DISAGREEMENT at log 2 = 0.693 nats per
    channel, however violent the divergence. At maturity ONE shared
    channel therefore pays for arbitrarily many disagreeing channels
    and founds a parent over a mostly-disagreeing pair.

    THE CORRECTION, derived from the construction's own pricing (no
    new constants): choosing OVERRIDE for a channel is not a free coin
    flip -- it RETAINS one child-unique law that the SHARED placement
    deduplicates (AMD 2.4: override channels keep both children's
    edges; shared channels live once at P). One retained extra law is
    one unit of novel structure, and the theory prices a unit of novel
    structure at exactly the node price the same comparison already
    charges: log(1/p_new) - log(1 + |v|/v0). So the placement prior
    odds are (override : shared) = exp(-price) : 1, normalized:

        w_shared   = 1 / (1 + e^-price)
        w_override = e^-price / (1 + e^-price)

    A disagreeing channel now costs ~price nats (the price of the
    structure its escape asserts) instead of a flat 0.693, and the
    cost scales with the number of disagreeing channels: founding a
    parent over m divergent channels must fund ~(m+1) novelty
    purchases. DECISION 2's uniform prior is recovered EXACTLY at
    price = log 2 (a world where structure costs log 2); the form is
    still a proper Bayesian model average (FILL-6's stated virtue),
    only the placement prior changed."""
    lz = _log2sumexp(0.0, -price)  # log(1 + e^-price)
    return -lz, -price - lz


# -------------------------------------------------------------------------
# Per-channel conjugate marginals over record sets (AMD 2.2 / 10.2)
# -------------------------------------------------------------------------


def _ctx_value_family(channel: str) -> Optional[tuple[str, bool]]:
    """(value type, is_delta) for a context channel, None = presence
    only. agg:<ca>|<cb>|<rt> -> relation type rt; tx:<cid>:<type> ->
    delta type; succ / rung carry no value law."""
    if channel.startswith("agg:"):
        return (channel.rsplit("|", 1)[1], False)
    if channel.startswith("tx:"):
        return (channel.rsplit(":", 1)[1], True)
    return None


def ml_record_channel(records: list, channel: str, background: Background,
                      tier: str = "concept") -> float:
    """log marginal likelihood of ONE channel over a record set, from
    the declared founding priors (AMD 2.2): Beta(1,1) presence
    beta-binomial + the exact prequential value chain (_value_chain:
    birth row then verbatim floored tex updates, kappa0 = 0 base-
    measure first datum). The same algebra as _log_ml, decomposed per
    channel so the three-way comparison, P_c, and D_i all read one
    form."""
    n = len(records)
    if n == 0:
        return 0.0
    if tier == "concept":
        recs = sorted(records, key=lambda r: (r.tick, r.chain_id))
        if channel.startswith("f:"):
            ftype = channel[2:]
            k = 0
            values: list[float] = []
            for r in recs:
                present, val = r.features.get(ftype, (False, None))
                if present:
                    k += 1
                    if val is not None:
                        values.append(val)
            total = _log_beta_binomial(k, n)
            try:
                total += _value_chain(values, background.sigma_f(ftype),
                                      background.log_p0(ftype))
            except KeyError:
                pass
            return total
        if channel.startswith("t:"):
            ttype = channel[2:]
            deltas = [r.transform_outcomes[ttype] for r in recs
                      if ttype in r.transform_outcomes]
            total = _log_beta_binomial(len(deltas), n)
            try:
                sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
                total += _value_chain(deltas, sigma_d,
                                      background.log_p0_delta(ttype))
            except KeyError:
                pass
            return total
        # SCR2-FILL-2 (lever "basis", AUTHOR-FLAGGED): the widened
        # concept-tier evidence basis -- relational participation
        # ("r:<type>": presence beta-binomial + the exact value chain
        # at the relation type's declared scale, the f: form) and
        # context participation ("k:<ctx>": presence only, the rung
        # form). Data live as capture-time attributes on the instance
        # record (populated ONLY under the lever; absent attributes
        # price as absent -- the conservative undercount for legacy or
        # materialized records, ledgered). Off-lever record sets carry
        # no r:/k: channels, so this branch is unreachable there.
        if channel.startswith("r:"):
            rtype = channel[2:]
            k = 0
            values: list[float] = []
            for r in recs:
                vals = (getattr(r, "_rel_values", None) or {}).get(
                    rtype, [])
                if vals:
                    k += 1
                    values.extend(vals)
            total = _log_beta_binomial(k, n)
            try:
                total += _value_chain(values, background.sigma_f(rtype),
                                      background.log_p0(rtype))
            except KeyError:
                pass
            return total
        if channel.startswith("k:"):
            try:
                kid = int(channel[2:])
            except ValueError:
                return 0.0
            k = sum(1 for r in recs
                    if getattr(r, "_ctx_part", None) == kid)
            return _log_beta_binomial(k, n)
        return 0.0
    # ---- context tier: records are TenureRecords (AMD 10.2, R4 grain)
    recs = sorted(records, key=lambda r: (r.start_tick, r.context_id))
    if channel.startswith("rung:"):
        base, js = channel.rsplit(":", 1)
        j = int(js)
        elig = [r for r in recs if r.count_rungs.get(base, 0) >= j - 1]
        if not elig:
            return 0.0
        k = sum(1 for r in elig if r.count_rungs.get(base, 0) >= j)
        return _log_beta_binomial(k, len(elig))
    k = 0
    values = []
    for r in recs:
        vals = list(r.values.get(channel, []))
        vals += list(r.transform_outcomes.get(channel, []))
        present = bool(r.presences.get(channel, False)) or bool(vals)
        if present:
            k += 1
        values.extend(vals)
    total = _log_beta_binomial(k, n)
    fam = _ctx_value_family(channel)
    if fam is not None and values:
        vtype, is_delta = fam
        try:
            if is_delta:
                total += _value_chain(
                    values, math.sqrt(2.0) * background.sigma_f(vtype),
                    background.log_p0_delta(vtype))
            else:
                total += _value_chain(values, background.sigma_f(vtype),
                                      background.log_p0(vtype))
        except KeyError:
            pass
    return total


def _background_ml_channel(records: list, channel: str,
                           background: Background,
                           tier: str = "concept") -> float:
    """The background-law marginal for a CHILD-UNIQUE override channel
    (AMD 6): presences priced at the background presence rate q_f,
    values at the base measure -- what the observations would fetch if
    the child's structure did not exist."""
    n = len(records)
    if n == 0:
        return 0.0
    if tier == "concept" and channel.startswith("f:"):
        ftype = channel[2:]
        k = 0
        n_vals = 0
        for r in records:
            present, val = r.features.get(ftype, (False, None))
            if present:
                k += 1
                if val is not None:
                    n_vals += 1
        try:
            q = background.q_f(ftype)
            lp0 = background.log_p0(ftype)
        except KeyError:
            return 0.0
        return (k * math.log(q) + (n - k) * math.log(1.0 - q)
                + n_vals * lp0)
    if tier == "concept" and channel.startswith("t:"):
        ttype = channel[2:]
        deltas = [1 for r in records if ttype in r.transform_outcomes]
        k = len(deltas)
        try:
            q = background.q_f(ttype)
            lp0 = background.log_p0_delta(ttype)
        except KeyError:
            return 0.0
        return k * math.log(q) + (n - k) * math.log(1.0 - q) + k * lp0
    if tier == "concept" and channel.startswith("r:"):
        # SCR2-FILL-2 (lever "basis"): the AMD 6 background law for a
        # relational-participation channel -- presences at the relation
        # type's background rate, values at its base measure (exactly
        # the f: form).
        rtype = channel[2:]
        k = 0
        n_vals = 0
        for r in records:
            vals = (getattr(r, "_rel_values", None) or {}).get(rtype, [])
            if vals:
                k += 1
                n_vals += len(vals)
        try:
            q = background.q_f(rtype)
            lp0 = background.log_p0(rtype)
        except KeyError:
            return 0.0
        return (k * math.log(q) + (n - k) * math.log(1.0 - q)
                + n_vals * lp0)
    if tier == "concept" and channel.startswith("k:"):
        # Context participation carries no background presence rate;
        # the fam-None convention below (0.5 either way) applies.
        try:
            kid = int(channel[2:])
        except ValueError:
            return 0.0
        k = sum(1 for r in records
                if getattr(r, "_ctx_part", None) == kid)
        return k * math.log(0.5) + (n - k) * math.log(0.5)
    # Context tier: base measure per value, q from the relation type.
    fam = _ctx_value_family(channel)
    k = 0
    n_vals = 0
    for r in records:
        vals = list(r.values.get(channel, []))
        vals += list(r.transform_outcomes.get(channel, []))
        if bool(r.presences.get(channel, False)) or vals:
            k += 1
        n_vals += len(vals)
    if fam is None:
        return k * math.log(0.5) + (n - k) * math.log(0.5)
    vtype, is_delta = fam
    try:
        q = background.q_f(vtype)
        lp0 = (background.log_p0_delta(vtype) if is_delta
               else background.log_p0(vtype))
    except KeyError:
        return 0.0
    return k * math.log(q) + (n - k) * math.log(1.0 - q) + n_vals * lp0


def record_channels(recs_a: list, recs_b: list,
                    tier: str = "concept") -> list[str]:
    """The union channel roster of two record sets (AMD 2.2)."""
    chans: set[str] = set()
    if tier == "concept":
        for r in list(recs_a) + list(recs_b):
            for t, (p, _v) in r.features.items():
                if p:
                    chans.add("f:" + t)
            for t in r.transform_outcomes:
                chans.add("t:" + t)
            # SCR2-FILL-2 (lever "basis"): relational participation and
            # context participation channels, enumerated from the
            # capture-time attributes (absent off-lever -- the default
            # roster is byte-identical).
            rv = getattr(r, "_rel_values", None)
            if rv:
                for t, vals in rv.items():
                    if vals:
                        chans.add("r:" + t)
            kid = getattr(r, "_ctx_part", None)
            if kid is not None:
                chans.add("k:%d" % kid)
    else:
        for r in list(recs_a) + list(recs_b):
            chans |= set(r.presences) | set(r.values)
            chans |= set(r.transform_outcomes)
            for base, cnt in r.count_rungs.items():
                for j in range(2, cnt + 1):
                    chans.add("%s:%d" % (base, j))
    return sorted(chans)


# -------------------------------------------------------------------------
# Pair state, admissibility, and the three-way comparison (AMD 2, 3.1,
# 5.3; FILL-6 placement marginal)
# -------------------------------------------------------------------------


@dataclass
class PairComparisonState:
    """Persistent per-pair incremental state (AMD 3; interfaces Section
    19): cached per-channel marginals, three per-boundary self-measured
    EtaAccumulators (AMD 7.2: per pair AND per boundary, never shared
    -- the BUG-1 lesson), fresh-evidence provenance. Keyed (tier,
    min_id, max_id); follows aliases (AMD 7.3 item 8) via
    PairStateRegistry. The adopt hypothesis shares H_part's marginal
    (AMD 5.3), so adopt boundaries read the part accumulators.
    _prev_diffs holds the last score differences per boundary (private:
    the per-encounter increments the etas measure)."""

    a_id: int
    b_id: int
    tier: str = "concept"
    channels: dict[str, ChannelMarginal] = field(default_factory=dict)
    eta_sep_pool: EtaAccumulator = field(default_factory=EtaAccumulator)
    eta_sep_part: EtaAccumulator = field(default_factory=EtaAccumulator)
    eta_pool_part: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0
    _prev_diffs: dict[str, float] = field(default_factory=dict)


class PairStateRegistry:
    """PairComparisonState registry keyed by (tier, min, max) RESOLVED
    ids (AMD 3 persistent per-pair state; AMD 7.3 item 8: hysteresis
    and provenance state follows aliasing and transitive moves --
    callers resolve before lookup, stale entries are inert history,
    exactly the PairHysteresis discipline)."""

    def __init__(self) -> None:
        self._pairs: dict[tuple[str, int, int], PairComparisonState] = {}

    def pair(self, tier: str, a_id: int, b_id: int) -> PairComparisonState:
        key = (tier, min(a_id, b_id), max(a_id, b_id))
        st = self._pairs.get(key)
        if st is None:
            st = PairComparisonState(a_id=key[1], b_id=key[2], tier=tier)
            self._pairs[key] = st
        return st


def _hier_node(ontology: Ontology, nid: int, tier: str):
    if tier == "concept":
        return ontology.concepts.get(ontology.resolve(nid))
    return ontology.contexts.get(ontology.resolve_context(nid))


def _hier_resolve(ontology: Ontology, nid: int, tier: str) -> int:
    if tier == "concept":
        return ontology.resolve(nid)
    return ontology.resolve_context(nid)


def _ancestor_ids(ontology: Ontology, nid: int, tier: str) -> list[int]:
    out: list[int] = []
    node = _hier_node(ontology, nid, tier)
    seen: set[int] = set()
    while node is not None and node.parent_link is not None:
        pid = _hier_resolve(ontology, node.parent_link.parent_id, tier)
        if pid in seen:
            break
        seen.add(pid)
        out.append(pid)
        node = _hier_node(ontology, pid, tier)
    return out


def pair_admissibility(ontology: Ontology, a_id: int, b_id: int,
                       tier: str = "concept") -> str:
    """AMD 3.1 pair classes: "ancestor" (EXCLUDED -- routes to the
    dissolution monitor / placement machinery), "sibling" (admitted on
    the override-channel basis, DECISION 17), "cross_parented"
    (sep/pool only, H_part pressure logged, DECISION 18),
    "root_parent" (the 5.3 four-way argmax), "root_root" (admitted as
    written)."""
    ra = _hier_resolve(ontology, a_id, tier)
    rb = _hier_resolve(ontology, b_id, tier)
    anc_a = _ancestor_ids(ontology, ra, tier)
    anc_b = _ancestor_ids(ontology, rb, tier)
    if ra in anc_b or rb in anc_a:
        return "ancestor"
    ga = _hier_node(ontology, ra, tier)
    gb = _hier_node(ontology, rb, tier)
    pa = anc_a[0] if anc_a else None
    pb = anc_b[0] if anc_b else None
    if pa is not None and pa == pb:
        return "sibling"
    if pa is None and pb is None:
        a_par = bool(ga.child_ids)
        b_par = bool(gb.child_ids)
        if a_par != b_par:
            return "root_parent"
        return "root_root"
    return "cross_parented"


def _common_ancestor_holds(ontology: Ontology, parent_id: int,
                           channel: str, tier: str) -> bool:
    """Does the common parent (or any of its ancestors) hold the
    channel? Shared channels live once there and cancel from every
    hypothesis of a sibling comparison (AMD 3.1)."""
    for nid in [parent_id] + _ancestor_ids(ontology, parent_id, tier):
        node = _hier_node(ontology, nid, tier)
        if node is not None and holds_own(node, channel, tier):
            return True
    return False


def _eta_for(state: PairComparisonState, x: str, y: str) -> float:
    """The self-measured dead-zone width of one pairwise boundary
    (AMD 2.3: three etas per pair; adopt shares part's marginal so
    adopt boundaries read the part accumulators, AMD 5.3)."""
    a, b = sorted((x.replace("adopt", "part"), y.replace("adopt", "part")))
    if (a, b) == ("pool", "sep"):
        return state.eta_sep_pool.eta()
    if (a, b) == ("part", "sep"):
        return state.eta_sep_part.eta()
    if (a, b) == ("part", "pool"):
        return state.eta_pool_part.eta()
    return 0.0  # degenerate (part vs adopt: adoption dominates anyway)


def three_way_comparison(a_id: int, b_id: int, ontology: Ontology,
                         background: Background,
                         state: PairComparisonState,
                         valence: float, v0: float,
                         tier: str = "concept") -> ThreeWayResult:
    """AMD 2 (concept tier) / AMD 10.2 (context tier) under the AMD 3.1
    admissibility rules. Scores (AMD 2.3):

      S_sep  = sum_c ml_sep(c)                      (2 nodes, baseline)
      S_pool = sum_c ml_pool(c) + price             (1 node: credit)
      S_part = sum_c logsumexp(ml_pool + log w_shared,
                               ml_sep + log w_override) - price
               (FILL-6: the placement MARGINAL, never the per-channel
               argmax; SCR-MOD-1 AMENDS DECISION 2's uniform (1/2,1/2)
               structural prior to the PRICING-CONSISTENT prior
               (override : shared) = e^-price : 1 -- see
               _placement_log_weights; uniform is the price = log 2
               special case)
      S_adopt = log ML_part (root-parent pairs only; no price; 5.3)

    price = log(1/p_new) - log(1 + |v|/v0) from the tier's own ledger.
    Verdict = argmax with per-boundary self-measured dead zones; the
    incumbent (H_sep, the standing structure) is retained inside its
    dead zones; when the incumbent is third-placed and the two
    challengers sit within their mutual eta, the REVERSIBLE verdict is
    taken (part/adopt over pool -- AMD 2.3 / DECISION 11). Ancestor
    pairs are REJECTED (verdict "sep", no channels scored -- route to
    dissolution). Cross-parented pairs run sep/pool only; a would-be
    H_part win stays visible as s_part pressure (DECISION 18).
    Partition: SHARED iff ml_pool(c) >= ml_sep(c) (AMD 2.4).
    executed is ALWAYS False here (FILL-2: executors set it)."""
    ra = _hier_resolve(ontology, a_id, tier)
    rb = _hier_resolve(ontology, b_id, tier)
    klass = pair_admissibility(ontology, ra, rb, tier)
    if klass == "ancestor":
        return ThreeWayResult(a_id=ra, b_id=rb, tier=tier, verdict="sep",
                              executed=False)
    recs_a = subtree_records(ontology, ra, tier)
    recs_b = subtree_records(ontology, rb, tier)
    chans = record_channels(recs_a, recs_b, tier)
    if klass == "sibling":
        # Override-channel basis (AMD 3.1 / DECISION 17): keep channels
        # either sibling holds itself, or that no common ancestor holds
        # (shared channels live once at P and cancel exactly).
        ga = _hier_node(ontology, ra, tier)
        gb = _hier_node(ontology, rb, tier)
        pid = _ancestor_ids(ontology, ra, tier)[0]
        chans = [c for c in chans
                 if holds_own(ga, c, tier) or holds_own(gb, c, tier)
                 or not _common_ancestor_holds(ontology, pid, c, tier)]

    ledger = (ontology.concept_ledger if tier == "concept"
              else ontology.context_ledger)
    p_new = ledger.p_new()
    price = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    # SCR-MOD-1: pricing-consistent placement prior (uniform DECISION-2
    # prior = the price = log 2 special case).
    lw_shared, lw_over = _placement_log_weights(price)
    marginals: list[ChannelMarginal] = []
    s_sep = 0.0
    s_pool_ml = 0.0
    s_part_ml = 0.0
    for c in chans:
        ml_a = ml_record_channel(recs_a, c, background, tier)
        ml_b = ml_record_channel(recs_b, c, background, tier)
        ml_p = ml_record_channel(list(recs_a) + list(recs_b), c,
                                 background, tier)
        cm = ChannelMarginal(channel=c, ml_sep=ml_a + ml_b, ml_pool=ml_p)
        marginals.append(cm)
        state.channels[c] = cm
        s_sep += cm.ml_sep
        s_pool_ml += cm.ml_pool
        s_part_ml += _log2sumexp(cm.ml_pool + lw_shared,
                                 cm.ml_sep + lw_over)

    s_pool = s_pool_ml + price
    s_part = s_part_ml - price
    s_adopt = s_part_ml if klass == "root_parent" else None

    # Self-measured per-boundary etas: observe the per-evaluation
    # increment of each score difference (AMD 7.2).
    for key, diff, acc in (("sep_pool", s_pool - s_sep, state.eta_sep_pool),
                           ("sep_part", s_part - s_sep, state.eta_sep_part),
                           ("pool_part", s_part - s_pool,
                            state.eta_pool_part)):
        prev = state._prev_diffs.get(key)
        if prev is not None:
            acc.observe(diff - prev)
        state._prev_diffs[key] = diff

    scores = {"sep": s_sep, "pool": s_pool, "part": s_part}
    allowed = ["sep", "pool", "part"]
    if klass == "cross_parented":
        allowed = ["sep", "pool"]  # DECISION 18: H_part pressure only
    if s_adopt is not None:
        scores["adopt"] = s_adopt
        allowed.append("adopt")
    incumbent = "sep"
    cleared = [k for k in allowed if k != incumbent
               and scores[k] > scores[incumbent]
               + _eta_for(state, incumbent, k)]
    if not cleared:
        verdict = incumbent
    else:
        cleared.sort(key=lambda k: scores[k], reverse=True)
        verdict = cleared[0]
        if len(cleared) >= 2:
            k1, k2 = cleared[0], cleared[1]
            if abs(scores[k1] - scores[k2]) <= _eta_for(state, k1, k2):
                # Third-placed incumbent: the reversible edit wins
                # (AMD 2.3 / DECISION 11; adoption is also reversible).
                rank = {"adopt": 3, "part": 2, "sep": 1, "pool": 0}
                verdict = k1 if rank[k1] >= rank[k2] else k2

    shared = [cm.channel for cm in marginals if cm.ml_pool >= cm.ml_sep]
    override = [cm.channel for cm in marginals if cm.ml_pool < cm.ml_sep]
    return ThreeWayResult(
        a_id=ra, b_id=rb, tier=tier, s_sep=s_sep, s_pool=s_pool,
        s_part=s_part, s_adopt=s_adopt, verdict=verdict,
        channels=marginals, shared=shared, override=override,
        price=price, executed=False)


def three_way_prequential(a_id: int, b_id: int, tier: str, klass: str,
                          marginals: list[ChannelMarginal],
                          ledger: Any, state: PairComparisonState,
                          valence: float, v0: float) -> ThreeWayResult:
    """RU-VAR-1 (--consolidation runnerup): the SAME AMD 2.3 three-way
    comparison principle -- identical price (log(1/p_new) tempered by
    valence), identical FILL-6 placement marginal, identical
    per-boundary self-measured dead zones and the DECISION-11
    reversible tie-break -- evaluated over CALLER-SUPPLIED channel
    marginals at the runner-up cadence. Under RU-FILL-2 (route (ii),
    superseding the original forward-log-loss-sum proxies whose
    self-fit asymmetry was measured sep-biased in R11/R12): ml_pool =
    the REFIT pooled predictive, the exact conjugate marginal over
    both streams' recorded outcomes (ml_record_channel on the union
    record set -- the certified path's pooled hypothesis exactly);
    ml_sep = the same refit on each stream's own recorded outcomes
    (RU-FILL-1/RU-FILL-2). Ancestor pairs never reach this path
    (nomination routes them to the dissolution monitor) and adopt is
    not scored (root-parent pairs are ancestor pairs at nomination;
    the executor has no adopt shape). The verdict block below mirrors
    three_way_comparison's verbatim. executed is ALWAYS False here
    (FILL-2: executors set it)."""
    p_new = ledger.p_new()
    price = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    # SCR-MOD-1: the same pricing-consistent placement prior as
    # three_way_comparison (this function mirrors it verbatim).
    lw_shared, lw_over = _placement_log_weights(price)
    s_sep = 0.0
    s_pool_ml = 0.0
    s_part_ml = 0.0
    for cm in marginals:
        state.channels[cm.channel] = cm
        s_sep += cm.ml_sep
        s_pool_ml += cm.ml_pool
        s_part_ml += _log2sumexp(cm.ml_pool + lw_shared,
                                 cm.ml_sep + lw_over)

    s_pool = s_pool_ml + price
    s_part = s_part_ml - price

    for key, diff, acc in (("sep_pool", s_pool - s_sep, state.eta_sep_pool),
                           ("sep_part", s_part - s_sep, state.eta_sep_part),
                           ("pool_part", s_part - s_pool,
                            state.eta_pool_part)):
        prev = state._prev_diffs.get(key)
        if prev is not None:
            acc.observe(diff - prev)
        state._prev_diffs[key] = diff

    scores = {"sep": s_sep, "pool": s_pool, "part": s_part}
    allowed = ["sep", "pool", "part"]
    if klass == "cross_parented":
        allowed = ["sep", "pool"]  # DECISION 18: H_part pressure only
    incumbent = "sep"
    cleared = [k for k in allowed if k != incumbent
               and scores[k] > scores[incumbent]
               + _eta_for(state, incumbent, k)]
    if not cleared:
        verdict = incumbent
    else:
        cleared.sort(key=lambda k: scores[k], reverse=True)
        verdict = cleared[0]
        if len(cleared) >= 2:
            k1, k2 = cleared[0], cleared[1]
            if abs(scores[k1] - scores[k2]) <= _eta_for(state, k1, k2):
                rank = {"part": 2, "sep": 1, "pool": 0}
                verdict = k1 if rank[k1] >= rank[k2] else k2

    shared = [cm.channel for cm in marginals if cm.ml_pool >= cm.ml_sep]
    override = [cm.channel for cm in marginals if cm.ml_pool < cm.ml_sep]
    return ThreeWayResult(
        a_id=a_id, b_id=b_id, tier=tier, s_sep=s_sep, s_pool=s_pool,
        s_part=s_part, s_adopt=None, verdict=verdict,
        channels=list(marginals), shared=shared, override=override,
        price=price, executed=False)


# -------------------------------------------------------------------------
# Founding replays (AMD 2.4 / DECISION 4, pinned)
# -------------------------------------------------------------------------


def sequential_floored_replay(values: list[float], sigma_f: float):
    """The pinned founding replay (AMD 2.4 / DECISION 4): the verbatim
    tex update datum-by-datum in record order WITH the beta floor
    enforced at every step, from the declared founding priors (birth
    row = one update of the novelty prior on the first datum). The
    closed form (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) is the
    no-floor-contact special case; where they disagree this sequential
    replay wins. Empty input returns the novelty prior itself."""
    ed = _edges()
    if not values:
        return ed.NGSummary.novelty_prior(sigma_f)
    ng = ed.NGSummary.birth(values[0], sigma_f)
    for x in values[1:]:
        ng.update(x, sigma_f)
    return ng


def _channel_presence_values(recs: list, ftype: str
                             ) -> tuple[int, int, list[float]]:
    """(presents, n, values in record order) of one feature channel."""
    k = 0
    values: list[float] = []
    for r in recs:
        present, val = r.features.get(ftype, (False, None))
        if present:
            k += 1
            if val is not None:
                values.append(val)
    return k, len(recs), values


def _pool_transform_group(ts: list) -> Any:
    """Pool one (context, semantic type) group of transforms into a
    single Transform (the _pool_transforms shared-branch conventions:
    presence adds with one innate retained, channels pool conjugately,
    latest decay stamp carried -- the store IS the replay)."""
    ed = _edges()
    if len(ts) == 1:
        return ts[0]
    a = 1.0 + sum(t.presence.a - 1.0 for t in ts)
    b = 1.0 + sum(t.presence.b - 1.0 for t in ts)
    channels: dict[str, Any] = {}
    for ch in sorted({c for t in ts for c in t.channels}):
        ng = _pool_ng_group([t.channels[ch] for t in ts if ch in t.channels])
        if ng is not None:
            channels[ch] = ng
    pres = ed.BetaCount(a, b)
    pres.last_touch_event = max(t.presence.last_touch_event for t in ts)
    return type(ts[0])(transform_type=ts[0].transform_type, presence=pres,
                       channels=channels,
                       last_used_tick=max(t.last_used_tick for t in ts))


def _insert_transform(target: Any, ctx: int, tr: Any) -> tuple:
    """Insert with the acquisition #n key discrimination; returns the
    key used (for undo)."""
    key = (ctx, tr.transform_type)
    n = 1
    while key in target.transforms:
        n += 1
        key = (ctx, "%s#%d" % (tr.transform_type, n))
    target.transforms[key] = tr
    return key


def _move_transforms_of_type(txn: StructureTransaction, target: Any,
                             sources: list, ttype: str,
                             target_ctx: Optional[int] = None,
                             source_ctxs: Optional[set] = None) -> None:
    """Journaled move of every rival of semantic type ttype from the
    source nodes to target, pooled per context group (AMD 2.4 shared-
    transform re-key: the common behavior lives once, at the parent).
    target_ctx re-keys the CONTEXT slot (context-tier hoist, AMD 10.7
    item 11); source_ctxs restricts which context keys move. A group
    the target already holds pools into the target's strongest partner
    of the semantic type (the _rekey_transforms_for_context_merge
    convention: evidence conserved, no stale key)."""
    groups: dict[int, list] = {}
    for node in sources:
        for key in sorted(node.transforms):
            tr = node.transforms[key]
            if tr.transform_type != ttype:
                continue
            if source_ctxs is not None and key[0] not in source_ctxs:
                continue
            if node is target:
                continue
            node.transforms.pop(key)
            txn.add_undo(lambda n=node, k=key, t=tr:
                         n.transforms.__setitem__(k, t))
            ctx = target_ctx if target_ctx is not None else key[0]
            groups.setdefault(ctx, []).append(tr)
    for ctx in sorted(groups):
        pooled = _pool_transform_group(groups[ctx])
        partner = _strongest_transform(target, ctx, ttype)
        if partner is not None:
            pre = ((partner.presence.a, partner.presence.b,
                    partner.presence.last_touch_event),
                   {ch: (ng.mu, ng.kappa, ng.alpha, ng.beta)
                    for ch, ng in partner.channels.items()},
                   partner.last_used_tick)
            _pool_beta_into(partner.presence, pooled.presence)
            for ch, ng in pooled.channels.items():
                if ch in partner.channels:
                    p = _pool_ng_group([partner.channels[ch], ng])
                    if p is not None:
                        partner.channels[ch] = p
                else:
                    partner.channels[ch] = ng
            partner.last_used_tick = max(partner.last_used_tick,
                                         pooled.last_used_tick)
            txn.add_undo(lambda t=partner, s=pre:
                         _restore_transform(t, s))
        else:
            used = _insert_transform(target, ctx, pooled)
            txn.add_undo(lambda t=target, k=used:
                         t.transforms.pop(k, None))


def _restore_transform(tr: Any, snap: tuple) -> None:
    ed = _edges()
    (pa, pb, stamp), chans, last_used = snap
    tr.presence.a = pa
    tr.presence.b = pb
    tr.presence.last_touch_event = stamp
    tr.channels = {ch: ed.NGSummary(mu=v[0], kappa=v[1], alpha=v[2],
                                    beta=v[3])
                   for ch, v in chans.items()}
    tr.last_used_tick = last_used


def _snap_value_edge(e: Any) -> tuple:
    ng4 = None
    if e.ng is not None:
        ng4 = (e.ng.mu, e.ng.kappa, e.ng.alpha, e.ng.beta)
    return ((e.presence.a, e.presence.b,
             getattr(e.presence, "last_touch_event", 0)),
            ng4, e.w_e, getattr(e, "last_touch_event", 0))


def _restore_value_edge(e: Any, snap: tuple) -> None:
    ed = _edges()
    (pa, pb, pstamp), ng4, w_e, stamp = snap
    e.presence.a = pa
    e.presence.b = pb
    if hasattr(e.presence, "last_touch_event"):
        e.presence.last_touch_event = pstamp
    if ng4 is None:
        e.ng = None
    else:
        e.ng = ed.NGSummary(mu=ng4[0], kappa=ng4[1], alpha=ng4[2],
                            beta=ng4[3])
    e.w_e = w_e
    if hasattr(e, "last_touch_event"):
        e.last_touch_event = stamp


# -------------------------------------------------------------------------
# apply_hoist (AMD 2.4 founding transaction; AMD 10.2 one tier up)
# -------------------------------------------------------------------------


def apply_hoist(result: ThreeWayResult, ontology: Ontology,
                background: Background, journal: Journal, tick: int,
                fired_by: str = "record") -> HoistEvent:
    """Found parent P over (A, B) per AMD 2.4, atomic and journaled:

    - SHARED feature/relation channels: P's presence Beta replayed from
      the pooled presence/absence tally (a = 1 + presents, b = 1 +
      absents); NG by the pinned SEQUENTIAL FLOORED REPLAY of the
      pooled values in record order; the children's edges REMOVED
      (journaled moves with exercised inverse -- the evidence lives
      once, on P). Provenance weight w_e = max over the children's
      moved edges (the codebase's pooling convention; FILL-12).
    - SHARED transform channels: re-keyed to P (concept tier) / to
      (X, SK) (context tier, item 11), pooled per context group; the
      store-summarized stream IS the replay (spec 5.2 note).
    - OVERRIDE channels: untouched; P holds NO edge there.
    - Inheritance links P -> A, P -> B founded at (2,1),
      sculpting-exempt; P born with EMPTY instance and kind-level
      stores (lazy union, DECISION 21).
    - Ledger: +1 node from THIS one call site (on_created), then the
      MOD-1 CONSERVED attendance apportionment (DECISION 22 remedy
      (ii), amending FILL-7/AMD 7.3 item 4: each child transfers half
      its decayed attendance mass to P under the DECISION-2 uniform
      placement prior; totals exactly preserved).
    - Sibling pairs (DECISION 17): P is founded as an INTERMEDIATE
      parent under the common parent; A and B re-parent under P.
    - fired_by="monitor": the SM-23 certificate pin -- result.shared/
      override arrive certificate-bound and are executed verbatim.

    Re-accounting checklist (AMD 7.3): items marked on the returned
    last_transaction(); item 6 / SM-14 is completed by the caller
    (PairMonitorPool.on_structure_moved -- monitors are IMPL-3 state
    this executor cannot reach)."""
    tier = result.tier
    ed = _edges()
    ra = _hier_resolve(ontology, result.a_id, tier)
    rb = _hier_resolve(ontology, result.b_id, tier)
    ga = _hier_node(ontology, ra, tier)
    gb = _hier_node(ontology, rb, tier)
    txn = StructureTransaction("hoist", tick)
    _LAST_TXN.append(txn)
    ledger = (ontology.concept_ledger if tier == "concept"
              else ontology.context_ledger)
    txn.snapshot_ledger(ledger)

    if tier == "concept":
        prev_next = ontology._next_concept_id
        pid = ontology.new_concept_id()
        txn.add_undo(lambda: setattr(ontology, "_next_concept_id",
                                     prev_next))
        parent = type(ga)(concept_id=pid)
        ontology.concepts[pid] = parent
        txn.add_undo(lambda: ontology.concepts.pop(pid, None))
    else:
        prev_next = ontology._next_context_id
        pid = ontology.new_context_id()
        txn.add_undo(lambda: setattr(ontology, "_next_context_id",
                                     prev_next))
        parent = type(ga)(context_id=pid)
        ontology.contexts[pid] = parent
        txn.add_undo(lambda: ontology.contexts.pop(pid, None))
    parent.provenance = "hoist"
    parent.provenance_counterpart = None
    parent.provenance_tick = tick

    recs_a = subtree_records(ontology, ra, tier)
    recs_b = subtree_records(ontology, rb, tier)
    pooled_recs = list(recs_a) + list(recs_b)
    if tier == "concept":
        pooled_recs.sort(key=lambda r: (r.tick, r.chain_id))
    else:
        pooled_recs.sort(key=lambda r: (r.start_tick, r.context_id))

    for chan in result.shared:
        if tier == "concept" and (chan.startswith("r:")
                                  or chan.startswith("k:")):
            # SCR2-FILL-2 (lever "basis"): relational/context
            # participation channels are EVIDENCE-ONLY at the concept
            # tier -- no committed structure exists to move (relation
            # aggregation lives on the context tier); the records that
            # carry them ride with the children as always.
            continue
        if tier == "concept" and chan.startswith("f:"):
            ftype = chan[2:]
            k, n, values = _channel_presence_values(pooled_recs, ftype)
            pres = ed.BetaCount(1.0 + k, 1.0 + (n - k))
            child_edges = [g.feature_edges.get(ftype) for g in (ga, gb)]
            child_edges = [e for e in child_edges if e is not None]
            ng = None
            if values:
                try:
                    ng = sequential_floored_replay(
                        values, background.sigma_f(ftype))
                except KeyError:
                    ng = None
            w_e = max((e.w_e for e in child_edges), default=0.5)
            stamp = max((e.last_touch_event for e in child_edges),
                        default=0)
            pres.last_touch_event = max(
                (e.presence.last_touch_event for e in child_edges),
                default=0)
            parent.feature_edges[ftype] = ed.ValueEdge(
                presence=pres, ng=ng, w_e=w_e, last_touch_event=stamp)
            txn.add_undo(lambda p=parent, f=ftype:
                         p.feature_edges.pop(f, None))
            for g in (ga, gb):
                old = g.feature_edges.pop(ftype, None)
                if old is not None:
                    txn.add_undo(lambda n_=g, f=ftype, o=old:
                                 n_.feature_edges.__setitem__(f, o))
        elif tier == "concept" and chan.startswith("t:"):
            _move_transforms_of_type(txn, parent, [ga, gb], chan[2:])
        elif chan.startswith("agg:"):
            from .hierarchy import _agg_key
            key = _agg_key(chan)
            ea = ga.relation_edges.pop(key, None)
            eb = gb.relation_edges.pop(key, None)
            if ea is not None:
                txn.add_undo(lambda k=key, e=ea, s=_snap_value_edge(ea):
                             (_restore_value_edge(e, s),
                              ga.relation_edges.__setitem__(k, e)))
            if eb is not None:
                txn.add_undo(lambda k=key, e=eb:
                             gb.relation_edges.__setitem__(k, e))
            keep = ea if ea is not None else eb
            if keep is None:
                continue
            if ea is not None and eb is not None:
                _pool_value_edge_into(ea, eb)
                ea.rel.m_meas += eb.rel.m_meas
                ea.rel.birth_S = min(ea.rel.birth_S, eb.rel.birth_S)
                # AMD 10.2 species pin (FILL-28): the retired
                # Relationship node becomes an ALIAS of the pool
                # survivor, so concept-side rel_id references follow
                # (7.3 item 3 at the correct tier); exact inverse
                # journaled (un-pool, un-alias).
                pooled_rel = eb.rel
                ontology.alias_relationship(pooled_rel.rel_id,
                                            ea.rel.rel_id)
                txn.add_undo(lambda r=pooled_rel:
                             setattr(r, "alias_of", None))
            parent.relation_edges[key] = keep
            txn.add_undo(lambda k=key: parent.relation_edges.pop(k, None))
        elif chan.startswith("tx:"):
            _tag, cid_s, ttype = chan.split(":", 2)
            concept = ontology.concepts.get(ontology.resolve(int(cid_s)))
            if concept is not None:
                _move_transforms_of_type(
                    txn, concept, [concept], ttype, target_ctx=pid,
                    source_ctxs={ra, rb})
        elif chan.startswith("succ:"):
            from .hierarchy import _succ_key
            key = _succ_key(chan)
            merged = None
            for g in (ga, gb):
                bc = g.successors.pop(key, None)
                if bc is None:
                    continue
                txn.add_undo(lambda n_=g, k=key, b=bc:
                             n_.successors.__setitem__(k, b))
                if merged is None:
                    merged = bc
                else:
                    _pool_beta_into(merged, bc)
            if merged is not None:
                parent.successors[key] = merged
                txn.add_undo(lambda k=key: parent.successors.pop(k, None))
        elif chan.startswith("rung:"):
            # Store grain: ladders are per-concept units; the first
            # shared rung channel of a member moves the whole ladder,
            # pooled rung-wise (documented simplification).
            base = chan.rsplit(":", 1)[0]
            try:
                cid = int(base.split(":", 1)[1])
            except ValueError:
                continue
            if cid in parent.member_ladders:
                continue  # already moved by an earlier rung channel
            pooled_ladder: list = []
            for g in (ga, gb):
                ladder = g.member_ladders.pop(cid, None)
                if ladder is None:
                    continue
                txn.add_undo(lambda n_=g, c=cid, l=ladder:
                             n_.member_ladders.__setitem__(c, l))
                for j, rung in enumerate(ladder):
                    if j < len(pooled_ladder):
                        _pool_beta_into(pooled_ladder[j], rung)
                    else:
                        pooled_ladder.append(rung)
            if pooled_ladder:
                parent.member_ladders[cid] = pooled_ladder
                txn.add_undo(lambda c=cid:
                             parent.member_ladders.pop(c, None))

    # Sibling H_part founds an INTERMEDIATE parent (DECISION 17).
    grand = None
    if ga.parent_link is not None and gb.parent_link is not None:
        gpa = _hier_resolve(ontology, ga.parent_link.parent_id, tier)
        gpb = _hier_resolve(ontology, gb.parent_link.parent_id, tier)
        if gpa == gpb:
            grand = gpa
    if grand is not None:
        gnode = _hier_node(ontology, grand, tier)
        old_children = list(gnode.child_ids)
        gnode.child_ids = [c for c in gnode.child_ids
                           if _hier_resolve(ontology, c, tier)
                           not in (ra, rb)] + [pid]
        txn.add_undo(lambda n_=gnode, o=old_children:
                     setattr(n_, "child_ids", o))
        parent.parent_link = InheritanceLink(
            parent_id=grand, created_tick=tick, created_by="hoist",
            counterpart=None)

    old_pa, old_pb = ga.parent_link, gb.parent_link
    ga.parent_link = InheritanceLink(parent_id=pid, created_tick=tick,
                                     created_by=fired_by
                                     if fired_by != "monitor" else "hoist",
                                     counterpart=rb)
    gb.parent_link = InheritanceLink(parent_id=pid, created_tick=tick,
                                     created_by=fired_by
                                     if fired_by != "monitor" else "hoist",
                                     counterpart=ra)
    txn.add_undo(lambda: (setattr(ga, "parent_link", old_pa),
                          setattr(gb, "parent_link", old_pb)))
    parent.child_ids = sorted([ra, rb])

    if journal is not None:
        journal.record_created(0, pid)

    # Ledger: ONE creation increment from ONE call site (item 4), then
    # the MOD-1 conserved apportionment (DECISION 22 remedy (ii)).
    ledger.on_created(pid)
    # INT-MOD-2 (integration fix): a hoist parent is founded from the
    # children's ESTABLISHED evidence, never a first-sight spawn -- it
    # takes no founding attendance, so holding full singleton (N1~)
    # mass breaks the ledger invariant N1~ <= n~ (measured: p_new grew
    # past 1 and prior_weight took log of a negative number, threetier
    # tick 1251). The hold is removed at birth by the ledger's own
    # exact-inverse (_remove_n1_contribution at the creation stamp);
    # Z-membership and the MOD-1 apportioned mass are unchanged.
    ent = ledger._structures.get(pid)
    if ent is not None:
        ledger._remove_n1_contribution(ent)
    ledger.apportion_to_parent(pid, [ra, rb])

    txn.mark_na("1:retrieval_index",
                "full-scan matcher; edges live once by the moves above")
    txn.mark("2:transform_keys", "shared types re-keyed to the parent")
    txn.mark("3:context_references",
             "children retain identity; no reference moves")
    txn.mark("4:attendance_ledger",
             "on_created once + MOD-1 conserved apportionment")
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark_na("6:monitor_nulls",
                "deferred-to-caller: PairMonitorPool.on_structure_moved")
    txn.mark("7:decay_clocks",
             "pooled edges carry latest stamps; retired copies removed")
    txn.mark("8:hysteresis_provenance",
             "per-pair state keyed by resolved ids; provenance stamped")
    if tier == "context":
        txn.mark("9:timeline_aliases", "children live; resolve-on-read")
        txn.mark("10:successor_rekey",
                 "shared succ channels pooled at the kind; destinations "
                 "never re-pointed")
        txn.mark("11:context_slot_keys", "tx channels re-keyed to (X, SK)")
        txn.mark_na("12:index_postings", "no inverted index in this build")
        txn.mark("13:localized_masses_valence",
                 "children keep sub-ledgers and significance; SK born "
                 "with neither")

    return HoistEvent(
        tick=tick, tier=tier, parent_id=pid, child_a=ra, child_b=rb,
        shared_channels=list(result.shared),
        override_channels=list(result.override),
        s_sep=result.s_sep, s_pool=result.s_pool, s_part=result.s_part,
        price=result.price, fired_by=fired_by)


# -------------------------------------------------------------------------
# Channel re-placement: devolve and re-hoist (AMD 7.1)
# -------------------------------------------------------------------------


def apply_devolve(parent_id: int, channel: str, ontology: Ontology,
                  journal: Journal, tick: int,
                  background: Optional[Background] = None) -> DevolveEvent:
    """AMD 7.1 DEVOLVE (P_c < -eta_c, reversible): the parent's edge on
    c pushes down to the children that actually carry it -- each
    receiving child's edge is refounded by the pinned sequential
    floored replay over ITS OWN records on the channel; the parent's
    copy is removed (journaled). Children without record mass on c
    simply stop reading the channel."""
    ed = _edges()
    tier = "concept"  # concept-tier executor (context devolve: AMD 10.7)
    pid = ontology.resolve(parent_id)
    parent = ontology.concepts[pid]
    ftype = channel[2:] if channel.startswith("f:") else channel
    txn = StructureTransaction("devolve", tick)
    _LAST_TXN.append(txn)
    receiving: list[int] = []
    for cid in sorted(parent.child_ids):
        child = ontology.concepts.get(ontology.resolve(cid))
        if child is None:
            continue
        recs = subtree_records(ontology, child.concept_id, tier)
        k, n, values = _channel_presence_values(recs, ftype)
        if k == 0:
            continue
        pres = ed.BetaCount(1.0 + k, 1.0 + (n - k))
        ng = None
        if values and background is not None:
            try:
                ng = sequential_floored_replay(values,
                                               background.sigma_f(ftype))
            except KeyError:
                ng = None
        pedge = parent.feature_edges.get(ftype)
        w_e = pedge.w_e if pedge is not None else 0.5
        child.feature_edges[ftype] = ed.ValueEdge(presence=pres, ng=ng,
                                                  w_e=w_e)
        txn.add_undo(lambda c_=child, f=ftype:
                     c_.feature_edges.pop(f, None))
        receiving.append(child.concept_id)
    old = parent.feature_edges.pop(ftype, None)
    if old is not None:
        txn.add_undo(lambda f=ftype, o=old:
                     parent.feature_edges.__setitem__(f, o))
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark("7:decay_clocks", "parent copy removed; children found fresh")
    return DevolveEvent(tick=tick, tier="concept", parent_id=pid,
                        channel=channel, receiving_children=receiving)


def apply_channel_hoist(parent_id: int, channel: str, ontology: Ontology,
                        background: Background, journal: Journal,
                        tick: int, p_c: float = 0.0,
                        eta_c: float = 0.0) -> ChannelHoisted:
    """AMD 7.1 RE-HOIST of one channel (P_c > +eta_c, reversible; the
    hair example): the parent gains the pooled posterior (sequential
    floored replay over ALL children's records plus the parent's
    kind-level store); children's copies retire; each child's retained
    records on c are then replayed PREQUENTIALLY against the
    leave-one-out pooled posterior (AMD 7.1 / DECISION 6), and any
    child whose replay clears +eta_c founds its override immediately by
    the pinned replay -- the hairless founder's absence evidence funds
    its no-hair override the moment the flip comes."""
    ed = _edges()
    pid = ontology.resolve(parent_id)
    parent = ontology.concepts[pid]
    ftype = channel[2:] if channel.startswith("f:") else channel
    txn = StructureTransaction("channel_hoist", tick)
    _LAST_TXN.append(txn)

    child_recs: dict[int, list] = {}
    for cid in sorted(parent.child_ids):
        rcid = ontology.resolve(cid)
        child_recs[rcid] = subtree_records(ontology, rcid, "concept")
    pooled_recs: list = list(parent.kind_records)
    for recs in child_recs.values():
        pooled_recs.extend(recs)
    pooled_recs.sort(key=lambda r: (r.tick, r.chain_id))
    k, n, values = _channel_presence_values(pooled_recs, ftype)
    try:
        sigma = background.sigma_f(ftype)
    except KeyError:
        sigma = None
    pres = ed.BetaCount(1.0 + k, 1.0 + (n - k))
    ng = (sequential_floored_replay(values, sigma)
          if values and sigma is not None else None)
    old_parent_edge = parent.feature_edges.get(ftype)
    w_e = 0.5
    stamps = [0]
    for cid, recs in child_recs.items():
        child = ontology.concepts[cid]
        e = child.feature_edges.get(ftype)
        if e is not None:
            w_e = max(w_e, e.w_e)
            stamps.append(e.last_touch_event)
    pres.last_touch_event = max(stamps)
    parent.feature_edges[ftype] = ed.ValueEdge(
        presence=pres, ng=ng, w_e=w_e, last_touch_event=max(stamps))
    if old_parent_edge is not None:
        txn.add_undo(lambda f=ftype, o=old_parent_edge:
                     parent.feature_edges.__setitem__(f, o))
    else:
        txn.add_undo(lambda f=ftype: parent.feature_edges.pop(f, None))

    overrides_founded: list[int] = []
    for cid, recs in sorted(child_recs.items()):
        child = ontology.concepts[cid]
        old = child.feature_edges.pop(ftype, None)
        if old is not None:
            txn.add_undo(lambda c_=child, f=ftype, o=old:
                         c_.feature_edges.__setitem__(f, o))
        # Leave-one-out prequential replay (AMD 7.1 / DECISION 6): the
        # child's own chain scored against the pooled posterior built
        # from everyone ELSE's records.
        ck, cn, cvalues = _channel_presence_values(recs, ftype)
        own_ids = {id(r) for r in recs}
        others = [r for r in pooled_recs if id(r) not in own_ids]
        ok, on, ovalues = _channel_presence_values(others, ftype)
        gain = 0.0
        # Presence side: prequential local Beta chain vs the static
        # leave-one-out presence predictive.
        loo_crit = (1.0 + ok) / (2.0 + on)
        la, lb = 1.0, 1.0
        for r in recs:
            present, _val = r.features.get(ftype, (False, None))
            p_local = la / (la + lb)
            p_inh = loo_crit
            if present:
                gain += math.log(p_local) - math.log(p_inh)
                la += 1.0
            else:
                gain += math.log(1.0 - p_local) - math.log(1.0 - p_inh)
                lb += 1.0
        # Value side (holders only).
        if cvalues and ovalues and sigma is not None:
            loo_ng = sequential_floored_replay(ovalues, sigma)
            local = None
            for x in cvalues:
                if local is None:
                    gain += (background.log_p0(ftype)
                             - loo_ng.logpdf(x, sigma))
                    local = ed.NGSummary.birth(x, sigma)
                else:
                    gain += (local.logpdf(x, sigma)
                             - loo_ng.logpdf(x, sigma))
                    local.update(x, sigma)
        if gain > eta_c:
            opres = ed.BetaCount(1.0 + ck, 1.0 + (cn - ck))
            ong = (sequential_floored_replay(cvalues, sigma)
                   if cvalues and sigma is not None else None)
            child.feature_edges[ftype] = ed.ValueEdge(
                presence=opres, ng=ong, w_e=w_e)
            txn.add_undo(lambda c_=child, f=ftype:
                         c_.feature_edges.pop(f, None))
            overrides_founded.append(cid)
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark("7:decay_clocks",
             "pooled edge carries latest stamp; retired copies removed")
    txn.mark("8:hysteresis_provenance", "per-channel eta owned by caller")
    return ChannelHoisted(tick=tick, tier="concept", parent_id=pid,
                          channel=channel, p_c=p_c, eta_c=eta_c,
                          overrides_founded=overrides_founded)


# -------------------------------------------------------------------------
# Adoption and eviction (AMD 5.3; REVERSIBLE) -- interfaces Section 19
# signatures, implemented at integration (the IMPL-2 drop omitted them;
# integration-log 2026-08-04).
# -------------------------------------------------------------------------


def apply_adoption(root_id: int, parent_id: int, result: ThreeWayResult,
                   ontology: Ontology, journal: Journal,
                   tick: int) -> AdoptionEvent:
    """AMD 5.3 adoption (S_adopt wins the root-parent four-way): root I
    becomes P's child; channels pooling with P's read through P (I's
    copies journal-moved -- pooled into P's edge where P holds the
    channel, moved to P where it does not, the apply_hoist SHARED-
    channel convention); divergent channels stay as I's overrides,
    untouched. No node created or destroyed, no price. Ledger: no
    global change; I registers in P's localized-novelty sub-ledger
    (on_child_created -- the fresh-child call, reused). Both tiers
    (AMD 10.3: root-kind context pairs run the 5.3 four-way in which
    adoption dominates); the context branch reuses the apply_hoist
    channel conventions verbatim (agg pooling with the FILL-28
    relationship alias, tx re-keying, succ pooling, whole-ladder rung
    moves per FILL-13) with sources = [I], target = P."""
    tier = result.tier
    rid = _hier_resolve(ontology, root_id, tier)
    pid = _hier_resolve(ontology, parent_id, tier)
    root = _hier_node(ontology, rid, tier)
    parent = _hier_node(ontology, pid, tier)
    txn = StructureTransaction("adoption", tick)
    _LAST_TXN.append(txn)
    ledger = (ontology.concept_ledger if tier == "concept"
              else ontology.context_ledger)
    txn.snapshot_ledger(ledger)

    for channel in sorted(result.shared):
        if tier == "concept" and channel.startswith("f:"):
            ftype = channel[2:]
            edge = root.feature_edges.pop(ftype, None)
            if edge is None:
                continue
            txn.add_undo(lambda f=ftype, e=edge:
                         root.feature_edges.__setitem__(f, e))
            pe = parent.feature_edges.get(ftype)
            if pe is None:
                parent.feature_edges[ftype] = edge
                txn.add_undo(lambda f=ftype:
                             parent.feature_edges.pop(f, None))
            else:
                snap = _snap_value_edge(pe)
                _pool_value_edge_into(pe, edge)
                txn.add_undo(lambda e=pe, s=snap:
                             _restore_value_edge(e, s))
        elif tier == "concept" and channel.startswith("t:"):
            _move_transforms_of_type(txn, parent, [root], channel[2:])
        elif channel.startswith("agg:"):
            from .hierarchy import _agg_key
            key = _agg_key(channel)
            edge = root.relation_edges.pop(key, None)
            if edge is None:
                continue
            txn.add_undo(lambda k=key, e=edge, s=_snap_value_edge(edge):
                         (_restore_value_edge(e, s),
                          root.relation_edges.__setitem__(k, e)))
            pe = parent.relation_edges.get(key)
            if pe is None:
                parent.relation_edges[key] = edge
                txn.add_undo(lambda k=key:
                             parent.relation_edges.pop(k, None))
            else:
                snap = _snap_value_edge(pe)
                pre_m, pre_b = pe.rel.m_meas, pe.rel.birth_S
                _pool_value_edge_into(pe, edge)
                pe.rel.m_meas += edge.rel.m_meas
                pe.rel.birth_S = min(pe.rel.birth_S, edge.rel.birth_S)
                # AMD 10.2 pin (FILL-28): retired node -> alias.
                pooled_rel = edge.rel
                ontology.alias_relationship(pooled_rel.rel_id,
                                            pe.rel.rel_id)
                txn.add_undo(lambda e=pe, s=snap, r=pooled_rel,
                             m=pre_m, b=pre_b:
                             (_restore_value_edge(e, s),
                              setattr(e.rel, "m_meas", m),
                              setattr(e.rel, "birth_S", b),
                              setattr(r, "alias_of", None)))
        elif channel.startswith("tx:"):
            _tag, cid_s, ttype = channel.split(":", 2)
            concept = ontology.concepts.get(ontology.resolve(int(cid_s)))
            if concept is not None:
                _move_transforms_of_type(
                    txn, concept, [concept], ttype, target_ctx=pid,
                    source_ctxs={rid})
        elif channel.startswith("succ:"):
            from .hierarchy import _succ_key
            key = _succ_key(channel)
            bc = root.successors.pop(key, None)
            if bc is None:
                continue
            txn.add_undo(lambda k=key, b=bc:
                         root.successors.__setitem__(k, b))
            pb = parent.successors.get(key)
            if pb is None:
                parent.successors[key] = bc
                txn.add_undo(lambda k=key:
                             parent.successors.pop(k, None))
            else:
                pre = (pb.a, pb.b)
                _pool_beta_into(pb, bc)
                txn.add_undo(lambda b=pb, s=pre:
                             (setattr(b, "a", s[0]),
                              setattr(b, "b", s[1])))
        elif channel.startswith("rung:"):
            # Store grain (FILL-13): whole-ladder atomic move, pooled
            # rung-wise into the parent's ladder where one exists.
            base = channel.rsplit(":", 1)[0]
            try:
                mcid = int(base.split(":", 1)[1])
            except ValueError:
                continue
            ladder = root.member_ladders.pop(mcid, None)
            if ladder is None:
                continue
            txn.add_undo(lambda c=mcid, l=ladder:
                         root.member_ladders.__setitem__(c, l))
            pl = parent.member_ladders.get(mcid)
            if pl is None:
                parent.member_ladders[mcid] = ladder
                txn.add_undo(lambda c=mcid:
                             parent.member_ladders.pop(c, None))
            else:
                pre_l = [(r.a, r.b) for r in pl]
                for j, rung in enumerate(ladder):
                    if j < len(pl):
                        _pool_beta_into(pl[j], rung)
                    else:
                        pl.append(rung)
                txn.add_undo(lambda l=pl, s=pre_l:
                             (l.__delitem__(slice(len(s), None)),
                              [(setattr(r, "a", ab[0]),
                                setattr(r, "b", ab[1]))
                               for r, ab in zip(l, s)]))

    old_link = root.parent_link
    root.parent_link = InheritanceLink(
        parent_id=pid, created_tick=tick, created_by="adoption",
        counterpart=None)
    txn.add_undo(lambda o=old_link: setattr(root, "parent_link", o))
    old_children = list(parent.child_ids)
    parent.child_ids = old_children + [rid]
    txn.add_undo(lambda o=old_children:
                 setattr(parent, "child_ids", o))
    on_child = getattr(ledger, "on_child_created", None)
    if callable(on_child):
        on_child(pid, rid)

    txn.mark_na("1:retrieval_index", "full-scan matcher")
    txn.mark("2:transform_keys", "pooling types re-keyed to the parent")
    txn.mark("3:context_references", "I keeps its identity; no moves")
    txn.mark("4:attendance_ledger",
             "no node change; sub-ledger registration only")
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark_na("6:monitor_nulls", "caller: PairMonitorPool follows ids")
    txn.mark("7:decay_clocks", "pooled edges carry latest stamps")
    txn.mark("8:hysteresis_provenance", "pair state keyed by resolved ids")
    return AdoptionEvent(tick=tick, tier=tier, parent_id=pid,
                         child_id=rid,
                         s_adopt=(result.s_adopt or 0.0),
                         s_sep=result.s_sep)


def apply_eviction(child_id: int, ontology: Ontology, journal: Journal,
                   tick: int, background: Optional[Background] = None,
                   m_i: float = 0.0,
                   eta_evict: float = 0.0) -> EvictionEvent:
    """AMD 5.3 eviction to ROOT (M_i < -eta_evict): the inheritance
    link is removed; every channel the child read through an ancestor
    where its own records carry mass is refounded as an own edge by
    the pinned sequential floored replay over the child's records (the
    apply_devolve receiving-child convention); channels without record
    mass simply stop being read. Destination ROOT, always. The
    parent's copies are untouched (its other children still read
    them)."""
    ed = _edges()
    tier = "concept"
    cid = _hier_resolve(ontology, child_id, tier)
    child = ontology.concepts[cid]
    link = child.parent_link
    if link is None:
        return EvictionEvent(tick=tick, tier=tier, parent_id=0,
                             child_id=cid, m_i=m_i, eta_evict=eta_evict)
    pid = _hier_resolve(ontology, link.parent_id, tier)
    txn = StructureTransaction("eviction", tick)
    _LAST_TXN.append(txn)

    # Inherited channels the child's own records exercise: refound.
    inherited: dict[str, Any] = {}
    nid = pid
    seen: set[int] = set()
    while nid is not None and nid not in seen:
        seen.add(nid)
        node = ontology.concepts.get(nid)
        if node is None:
            break
        for ftype, edge in node.feature_edges.items():
            if (ftype not in inherited
                    and ftype not in child.feature_edges
                    and edge.w_e >= 0.5):
                inherited[ftype] = edge
        nid = (_hier_resolve(ontology, node.parent_link.parent_id, tier)
               if node.parent_link is not None else None)
    recs = subtree_records(ontology, cid, tier)
    for ftype in sorted(inherited):
        k, n, values = _channel_presence_values(recs, ftype)
        if k == 0:
            continue
        pres = ed.BetaCount(1.0 + k, 1.0 + (n - k))
        ng = None
        if values and background is not None:
            try:
                ng = sequential_floored_replay(values,
                                               background.sigma_f(ftype))
            except KeyError:
                ng = None
        child.feature_edges[ftype] = ed.ValueEdge(
            presence=pres, ng=ng, w_e=inherited[ftype].w_e)
        txn.add_undo(lambda f=ftype:
                     child.feature_edges.pop(f, None))

    parent = ontology.concepts.get(pid)
    if parent is not None:
        old_children = list(parent.child_ids)
        parent.child_ids = [c for c in parent.child_ids
                            if _hier_resolve(ontology, c, tier) != cid]
        txn.add_undo(lambda o=old_children:
                     setattr(parent, "child_ids", o))
    child.parent_link = None
    txn.add_undo(lambda o=link: setattr(child, "parent_link", o))

    txn.mark_na("1:retrieval_index", "full-scan matcher")
    txn.mark_na("2:transform_keys", "own transforms keep their keys")
    txn.mark("3:context_references", "child keeps its identity")
    txn.mark("4:attendance_ledger",
             "no node change; child's own attendance stays its own")
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark_na("6:monitor_nulls", "caller: PairMonitorPool follows ids")
    txn.mark("7:decay_clocks", "refounded edges enter fresh")
    txn.mark("8:hysteresis_provenance",
             "W_over/M_i state dropped by the caller (fresh evidence)")
    return EvictionEvent(tick=tick, tier=tier, parent_id=pid,
                         child_id=cid, m_i=m_i, eta_evict=eta_evict)


# -------------------------------------------------------------------------
# Child dissolution (AMD 6; DESTRUCTIVE, certificate-gated per FILL-2)
# -------------------------------------------------------------------------


def dissolution_statistic(child_id: int, ontology: Ontology,
                          background: Background,
                          tier: str = "concept") -> float:
    """D_i (AMD 6): sum over the child's override channels of
    [ml_sep(child vs siblings-through-P) - ml_pool], the same channel
    algebra as AMD 2.2 over the child's records against its SIBLINGS'
    evidence read through P (disjoint stores; P's kind-level store on
    the sibling side -- never a parent union containing the child).
    CHILD-UNIQUE channels (no sibling mass, no parent edge) price the
    child's chain against the background law: what the override
    structure earns over background. Defined over RECORDS only --
    override edge state and M_i never enter (AMD 4.4(b))."""
    cid = _hier_resolve(ontology, child_id, tier)
    child = _hier_node(ontology, cid, tier)
    if child is None or child.parent_link is None:
        return 0.0
    pid = _hier_resolve(ontology, child.parent_link.parent_id, tier)
    parent = _hier_node(ontology, pid, tier)
    child_recs = subtree_records(ontology, cid, tier)
    sib_recs: list = []
    for sid in sorted(parent.child_ids):
        rsid = _hier_resolve(ontology, sid, tier)
        if rsid == cid:
            continue
        sib_recs.extend(subtree_records(ontology, rsid, tier))
    sib_recs.extend(parent.kind_records if tier == "concept"
                    else parent.kind_tenures)
    channels = [c for c in record_channels(child_recs, sib_recs, tier)
                if holds_own(child, c, tier)]
    d_i = 0.0
    for c in channels:
        ml_child = ml_record_channel(child_recs, c, background, tier)
        sib_touched = any(
            _record_touches(r, c, tier) for r in sib_recs)
        parent_holds = holds_own(parent, c, tier)
        if sib_touched or parent_holds:
            ml_sib = ml_record_channel(sib_recs, c, background, tier)
            ml_pool = ml_record_channel(child_recs + sib_recs, c,
                                        background, tier)
            d_i += (ml_child + ml_sib) - ml_pool
        else:
            d_i += ml_child - _background_ml_channel(
                child_recs, c, background, tier)
    return d_i


def _record_touches(rec: Any, channel: str, tier: str) -> bool:
    if tier == "concept":
        if channel.startswith("f:"):
            return rec.features.get(channel[2:], (False, None))[0]
        if channel.startswith("t:"):
            return channel[2:] in rec.transform_outcomes
        return False
    if channel.startswith("rung:"):
        base = channel.rsplit(":", 1)[0]
        return base in rec.count_rungs
    return (bool(rec.presences.get(channel, False))
            or channel in rec.values or channel in rec.transform_outcomes)


def dissolution_licensed(child_id: int, ontology: Ontology,
                         background: Background, eta: float,
                         valence: float, v0: float,
                         tier: str = "concept") -> tuple[float, bool]:
    """(D_i, licensed): DISSOLVE iff D_i < price - eta (AMD 6), price =
    log(1/p_new) - log(1 + |v|/v0) from the tier's ledger. eta is the
    (child, parent) boundary's own self-measured width; the caller
    enforces the fresh-evidence rule, the eviction-precedence rule
    (hierarchy.dissolution_blocked), and FILL-2's certificate gate --
    a licensed record verdict is PRESSURE, not execution."""
    ledger = (ontology.concept_ledger if tier == "concept"
              else ontology.context_ledger)
    price = (math.log(1.0 / ledger.p_new())
             - math.log(1.0 + abs(valence) / v0))
    d_i = dissolution_statistic(child_id, ontology, background, tier)
    return d_i, d_i < price - eta


def apply_dissolution(child_id: int, ontology: Ontology,
                      journal: Journal, tick: int,
                      certificate_pair: tuple[int, int] = (0, 0),
                      tier: str = "concept") -> DissolutionEvent:
    """AMD 6 execution, DESTRUCTIVE: fires ONLY on the child-vs-parent
    dissolution monitor's consolidation certificate (Section 21;
    FILL-2) -- the CALLER holds the gate; this executor performs the
    transaction. The child's records fold into the parent's kind-level
    store (the lazy union keeps reading them, now at P); its overrides
    replay into parent channels where they carried mass (pooled where
    the parent holds the channel, moved where it does not -- evidence
    conserved); its transforms re-key to the parent, pooled per
    (context, semantic type); identity becomes an ALIAS (episodic and
    context references survive by resolve-on-read plus the BUG-12
    re-key); ledger -1 node (merge_reaccount: spawn reclassified
    non-novel, N1~ restored); localized novelty folds into the
    enclosing scope (item 4/13). A child that itself has children
    re-parents them to P (the tree stays valid). A parent left with
    fewer than two children DEVOLVES to the last child by journal
    inversion (AMD DECISION 10). tier is EXPLICIT (concept and context
    ids collide numerically -- the BUG-11 lesson; never inferred)."""
    cid = _hier_resolve(ontology, child_id, tier)
    child = _hier_node(ontology, cid, tier)
    pid = _hier_resolve(ontology, child.parent_link.parent_id, tier)
    parent = _hier_node(ontology, pid, tier)
    txn = StructureTransaction("dissolution", tick)
    _LAST_TXN.append(txn)

    if tier == "concept":
        ledger = ontology.concept_ledger
        txn.snapshot_ledger(ledger)
        # Records fold ONCE into P's kind-level store (AMD 6 / 8).
        old_kind = list(parent.kind_records)
        parent.kind_records = old_kind + list(child.instances) \
            + list(child.kind_records)
        txn.add_undo(lambda o=old_kind: setattr(parent, "kind_records", o))
        old_inst = child.instances
        old_ckind = child.kind_records
        child.instances = []
        child.kind_records = []
        txn.add_undo(lambda a=old_inst, b=old_ckind:
                     (setattr(child, "instances", a),
                      setattr(child, "kind_records", b)))
        # Overrides replay into parent channels where they carried mass.
        for ftype in sorted(child.feature_edges):
            edge = child.feature_edges.pop(ftype)
            txn.add_undo(lambda f=ftype, e=edge:
                         child.feature_edges.__setitem__(f, e))
            pe = parent.feature_edges.get(ftype)
            if pe is None:
                parent.feature_edges[ftype] = edge
                txn.add_undo(lambda f=ftype:
                             parent.feature_edges.pop(f, None))
            else:
                snap = _snap_value_edge(pe)
                _pool_value_edge_into(pe, edge)
                txn.add_undo(lambda e=pe, s=snap:
                             _restore_value_edge(e, s))
        # Transforms re-key to the parent (item 2), pooled per group.
        ttypes = sorted({tr.transform_type
                         for tr in child.transforms.values()})
        for ttype in ttypes:
            _move_transforms_of_type(txn, parent, [child], ttype)
        # Orphaned grandchildren re-parent to P.
        for gcid in list(child.child_ids):
            gnode = ontology.concepts.get(ontology.resolve(gcid))
            if gnode is None:
                continue
            old_link = gnode.parent_link
            gnode.parent_link = InheritanceLink(
                parent_id=pid, created_tick=tick, created_by="hoist",
                counterpart=cid)
            txn.add_undo(lambda n_=gnode, o=old_link:
                         setattr(n_, "parent_link", o))
            parent.child_ids.append(gnode.concept_id)
        # Hierarchy unlink + alias.
        old_children = list(parent.child_ids)
        parent.child_ids = [c for c in parent.child_ids
                            if ontology.resolve(c) != cid]
        txn.add_undo(lambda o=old_children:
                     setattr(parent, "child_ids", o))
        old_link = child.parent_link
        child.parent_link = None
        child.child_ids = []
        child.alias_of = pid
        txn.add_undo(lambda o=old_link:
                     (setattr(child, "parent_link", o),
                      setattr(child, "alias_of", None)))
        # Ledger -1 node + localized fold + context re-keys (3, 4, 13).
        ledger.merge_reaccount(pid, cid)
        ledger.fold_into_parent_scope(cid, pid)
        _rekey_context_references(ontology, pid, cid)
    else:
        ledger = ontology.context_ledger
        txn.snapshot_ledger(ledger)
        txn.snapshot_ledger(ontology.concept_ledger)
        old_kind = list(parent.kind_tenures)
        parent.kind_tenures = old_kind + list(child.tenure_records) \
            + list(child.kind_tenures)
        txn.add_undo(lambda o=old_kind: setattr(parent, "kind_tenures", o))
        child.tenure_records = []
        child.kind_tenures = []
        for key in sorted(child.relation_edges, key=str):
            edge = child.relation_edges.pop(key)
            pe = parent.relation_edges.get(key)
            if pe is None:
                parent.relation_edges[key] = edge
            else:
                _pool_value_edge_into(pe, edge)
                pe.rel.m_meas += edge.rel.m_meas
                pe.rel.birth_S = min(pe.rel.birth_S, edge.rel.birth_S)
                # AMD 10.2 pin (FILL-28): retired node -> alias.
                ontology.alias_relationship(edge.rel.rel_id,
                                            pe.rel.rel_id)
        for cid2, ladder in sorted(child.member_ladders.items()):
            pl = parent.member_ladders.get(cid2)
            if pl is None:
                parent.member_ladders[cid2] = ladder
            else:
                for j, rung in enumerate(ladder):
                    if j < len(pl):
                        _pool_beta_into(pl[j], rung)
                    else:
                        pl.append(rung)
        child.member_ladders = {}
        for (act, succ), bc in sorted(child.successors.items(),
                                      key=lambda kv: (str(kv[0][0]),
                                                      kv[0][1])):
            succ = ontology.resolve_context(succ)
            if succ == cid:
                succ = pid
            key = (act, succ)
            existing = parent.successors.get(key)
            if existing is None:
                parent.successors[key] = bc
            else:
                _pool_beta_into(existing, bc)
        child.successors = {}
        if child.significance is not None:
            if parent.significance is None:
                parent.significance = child.significance
            else:
                _pool_value_edge_into(parent.significance,
                                      child.significance)
            child.significance = None
        for concept in ontology.live_concepts():
            _rekey_transforms_for_context_merge(concept, pid, cid)
        old_children = list(parent.child_ids)
        parent.child_ids = [c for c in parent.child_ids
                            if ontology.resolve_context(c) != cid]
        txn.add_undo(lambda o=old_children:
                     setattr(parent, "child_ids", o))
        child.parent_link = None
        child.alias_of = pid
        ledger.merge_reaccount(pid, cid)
        ontology.concept_ledger.merge_context_bucket(pid, cid)

    txn.mark_na("1:retrieval_index", "full-scan matcher")
    txn.mark("2:transform_keys", "child transforms re-keyed to the parent")
    txn.mark("3:context_references", "BUG-12 re-key / alias resolution")
    txn.mark("4:attendance_ledger",
             "merge_reaccount once + localized fold")
    txn.mark("5:journal_inverse", "exercised StructureTransaction inverse")
    txn.mark_na("6:monitor_nulls",
                "deferred-to-caller: PairMonitorPool.on_structure_moved")
    txn.mark("7:decay_clocks", "pooled edges carry latest stamps")
    txn.mark("8:hysteresis_provenance",
             "pair states resolve through the alias")
    if tier == "context":
        txn.mark("9:timeline_aliases",
                 "timeline references resolve through resolve_context")
        txn.mark("10:successor_rekey",
                 "child successor edges moved; self-loops re-pointed")
        txn.mark("11:context_slot_keys",
                 "_rekey_transforms_for_context_merge on every concept")
        txn.mark_na("12:index_postings", "no inverted index in this build")
        txn.mark("13:localized_masses_valence",
                 "merge_context_bucket fold; significance pooled on-tier")

    # AMD DECISION 10: a parent below two children devolves to the last.
    live_children = [c for c in parent.child_ids
                     if _hier_node(ontology, c, tier) is not None]
    dev_parent_id = dev_into_id = None
    dev_channels = None
    if len(live_children) == 1:
        # REM8-FILL-1 emit-side closure (gate-r5 R-2): record the fold
        # on the dissolution event -- pure logging, captured from the
        # parent's stores BEFORE the devolve empties them, in the
        # FILL-11 channel-key vocabulary (the FILL-35 enumeration).
        dev_parent_id = pid
        dev_into_id = _hier_resolve(ontology, live_children[0], tier)
        dev_channels = _devolved_channel_list(parent, tier)
        _devolve_parent_to_last_child(ontology, pid, live_children[0],
                                      txn, tick, tier)

    return DissolutionEvent(tick=tick, tier=tier, parent_id=pid,
                            child_id=cid,
                            certificate_pair=certificate_pair,
                            devolved_parent_id=dev_parent_id,
                            devolved_into_id=dev_into_id,
                            devolved_channels=dev_channels)


def _devolved_channel_list(parent, tier: str) -> list[str]:
    """The channels the DECISION-10 devolve folds into the last child,
    enumerated from the parent's stores in the FILL-11 channel-key
    vocabulary (mirrors the FILL-35 enumeration in shadow_monitors).
    Read-only; used only for the additive dissolution-event fields."""
    chans: set = set()
    if tier == "concept":
        for ftype in getattr(parent, "feature_edges", {}) or {}:
            chans.add("f:%s" % ftype)
        for tr in (getattr(parent, "transforms", {}) or {}).values():
            chans.add("t:%s" % tr.transform_type)
    else:
        for rkey in getattr(parent, "relation_edges", {}) or {}:
            if isinstance(rkey, tuple) and len(rkey) == 3:
                chans.add("agg:%s|%s|%s" % rkey)
            else:
                chans.add("agg:%s" % (rkey,))
        for skey in getattr(parent, "successors", {}) or {}:
            chans.add("succ:%s:%s" % (skey[0], skey[1]))
        for mid, ladder in (getattr(parent, "member_ladders", {})
                            or {}).items():
            for j in range(2, len(ladder) + 1):
                chans.add("rung:%s:%d" % (mid, j))
    return sorted(chans)


def _devolve_parent_to_last_child(ontology: Ontology, pid: int,
                                  last_id: int, txn: StructureTransaction,
                                  tick: int, tier: str) -> None:
    """AMD DECISION 10: the parent's structure devolves to the last
    child by journal inversion -- the child takes the parent's place
    (including the parent's own parent link, if any); the parent
    becomes an alias of the child; ledger -1 node."""
    parent = _hier_node(ontology, pid, tier)
    last = _hier_node(ontology, _hier_resolve(ontology, last_id, tier),
                      tier)
    lid = last.concept_id if tier == "concept" else last.context_id
    if tier == "concept":
        for ftype in sorted(parent.feature_edges):
            edge = parent.feature_edges.pop(ftype)
            le = last.feature_edges.get(ftype)
            if le is None:
                last.feature_edges[ftype] = edge
            else:
                _pool_value_edge_into(le, edge)
        ttypes = sorted({tr.transform_type
                         for tr in parent.transforms.values()})
        for ttype in ttypes:
            _move_transforms_of_type(txn, last, [parent], ttype)
        old_kind = list(last.kind_records if last.child_ids
                        else last.instances)
        if last.child_ids:
            last.kind_records = old_kind + list(parent.kind_records)
        else:
            last.instances = sorted(
                old_kind + list(parent.kind_records),
                key=lambda r: (r.tick, r.chain_id))[-_RETAINED_CAP:]
        parent.kind_records = []
        last.parent_link = parent.parent_link  # takes the parent's place
        parent.parent_link = None
        parent.child_ids = []
        parent.alias_of = lid
        if last.parent_link is not None:
            gnode = ontology.concepts.get(
                ontology.resolve(last.parent_link.parent_id))
            if gnode is not None:
                gnode.child_ids = [lid if ontology.resolve(c) == pid
                                   else c for c in gnode.child_ids]
        ontology.concept_ledger.merge_reaccount(lid, pid)
        ontology.concept_ledger.fold_into_parent_scope(pid, None)
        _rekey_context_references(ontology, lid, pid)
    else:
        for key in sorted(parent.relation_edges, key=str):
            edge = parent.relation_edges.pop(key)
            le = last.relation_edges.get(key)
            if le is None:
                last.relation_edges[key] = edge
            else:
                _pool_value_edge_into(le, edge)
                le.rel.m_meas += edge.rel.m_meas
                le.rel.birth_S = min(le.rel.birth_S, edge.rel.birth_S)
                # AMD 10.2 pin (FILL-28): retired node -> alias.
                ontology.alias_relationship(edge.rel.rel_id,
                                            le.rel.rel_id)
        for cid2, ladder in sorted(parent.member_ladders.items()):
            pl = last.member_ladders.get(cid2)
            if pl is None:
                last.member_ladders[cid2] = ladder
            else:
                for j, rung in enumerate(ladder):
                    if j < len(pl):
                        _pool_beta_into(pl[j], rung)
                    else:
                        pl.append(rung)
        parent.member_ladders = {}
        last.kind_tenures = list(last.kind_tenures) \
            + list(parent.kind_tenures)
        parent.kind_tenures = []
        for concept in ontology.live_concepts():
            _rekey_transforms_for_context_merge(concept, lid, pid)
        last.parent_link = parent.parent_link
        parent.parent_link = None
        parent.child_ids = []
        parent.alias_of = lid
        ontology.context_ledger.merge_reaccount(lid, pid)
        ontology.concept_ledger.merge_context_bucket(lid, pid)


# =========================================================================
# __main__ self-test: the source documents' worked numbers (AMD 2.3/2.4
# founding states and timing; the SMD ~30-event equivalence clock and
# the 3.2 clockwise/counterclockwise guard case, read at the RECORD
# tier this module owns; the AMD 7.1 hair example; rollback liveness).
# =========================================================================


class _TestBackground:
    """Test-only background stub at the spec's worked constants:
    R_f / sigma_f = 50 (so log P0 = -log(50 sigma)), deltas over 2 R_f.
    Learner modules never see gyms; this stub exists only under
    __main__."""

    def __init__(self, sigmas: dict) -> None:
        self._sigmas = dict(sigmas)

    def sigma_f(self, ftype: str) -> float:
        if ftype not in self._sigmas:
            raise KeyError(ftype)
        return self._sigmas[ftype]

    def log_p0(self, ftype: str) -> float:
        return -math.log(50.0 * self.sigma_f(ftype))

    def log_p0_delta(self, ftype: str) -> float:
        return -math.log(100.0 * self.sigma_f(ftype))

    def q_f(self, ftype: str) -> float:
        return 0.5


def _selftest() -> int:
    import json

    from . import edges as ed
    from . import hierarchy as hy
    from .graph import Concept, InstanceRecord, Ontology
    from .journal import Journal as RealJournal

    failures = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal failures
        tag = "ok" if cond else "FAIL"
        if not cond:
            failures += 1
        print("  [%s] %s%s" % (tag, name,
                               (" -- " + detail) if detail else ""))

    def rec(tick: int, chain: int, feats: dict, tx: Optional[dict] = None
            ) -> InstanceRecord:
        return InstanceRecord(
            tick=tick, chain_id=chain,
            features={t: (True, v) for t, v in feats.items()},
            transform_outcomes=dict(tx or {}))

    def fresh_ontology(p_new_target: float = 0.05) -> Ontology:
        ont = Ontology()
        # Set the concept ledger so p_new = 0.05 exactly (the AMD 2.3
        # worked illustration): (N1~+1)/(n~+2) = 2/40.
        ont.concept_ledger._n_raw = 38.0
        ont.concept_ledger._n1_raw = 1.0
        return ont

    def concept_with(ont: Ontology, recs: list, edges_on: dict,
                     tx_types: Optional[list] = None) -> Concept:
        c = Concept(concept_id=ont.new_concept_id())
        ont.concepts[c.concept_id] = c
        c.instances = list(recs)
        for ftype, values in edges_on.items():
            sigma = bg.sigma_f(ftype)
            c.feature_edges[ftype] = ed.ValueEdge(
                presence=ed.BetaCount(1.0 + len(recs), 1.0),
                ng=sequential_floored_replay(values, sigma), w_e=0.8)
        from .graph import Transform
        for ttype, deltas in (tx_types or []):
            tr = Transform(transform_type=ttype)
            tr.presence = ed.BetaCount(1.0 + len(deltas), 1.0)
            tr.channels[ttype] = sequential_floored_replay(
                deltas, math.sqrt(2.0) * bg.sigma_f(ttype))
            c.transforms[(0, ttype)] = tr
        return c

    # curl's declared sigma_f is chosen so the DELTA chain's noise
    # floor (sqrt(2) * sigma_f) is the SMD 3.2 case's 0.08 -- the
    # +-0.14 pair then sits at the worked 3.5-sigma separation.
    bg = _TestBackground({"hue": 0.1, "size": 0.1,
                          "curl": 0.08 / math.sqrt(2.0), "hair": 0.1})

    print("merge.py abstraction-core self-test")

    # ---- 1. Sequential floored replay vs the AMD 2.4 closed form ----
    ng = sequential_floored_replay([1.0, 2.0, 3.0], 0.5)
    # No-floor-contact closed form: (xbar, n, 1/2 + n/2, sigma^2 + S/2)
    # = (2.0, 3, 2.0, 0.25 + 1.0).
    check("2.4 closed form (no floor contact)",
          abs(ng.mu - 2.0) < 1e-9 and abs(ng.kappa - 3.0) < 1e-9
          and abs(ng.alpha - 2.0) < 1e-9 and abs(ng.beta - 1.25) < 1e-9,
          "ng=(%.3f, %.1f, %.2f, %.3f)" % (ng.mu, ng.kappa, ng.alpha,
                                           ng.beta))
    ng0 = sequential_floored_replay([], 0.5)
    check("empty replay = the novelty prior",
          ng0.kappa == 0.0 and abs(ng0.beta - 0.25) < 1e-12)

    # ---- 2. AMD 2.3 worked founding-grain numbers ----
    # One shared close-valued channel at founding grain: the second
    # datum is priced by the warm one-datum posterior instead of the
    # base measure: saving ~ log[St(x2)/P0(x2)] ~ +2.5 nats at
    # R/sigma = 50 (2.3's worked figure), plus the presence-pooling
    # term; net of the log 2 placement tax ~ +1.8.
    ont = fresh_ontology()
    p_new = ont.concept_ledger.p_new()
    check("worked p_new = 0.05", abs(p_new - 0.05) < 1e-12)
    a = concept_with(ont, [rec(1, 1, {"hue": 0.50, "size": 1.00})],
                     {"hue": [0.50], "size": [1.00]})
    b = concept_with(ont, [rec(2, 2, {"hue": 0.55, "size": 1.05})],
                     {"hue": [0.55], "size": [1.05]})
    st = PairComparisonState(a_id=a.concept_id, b_id=b.concept_id)
    res = three_way_comparison(a.concept_id, b.concept_id, ont, bg, st,
                               0.0, 1.0)
    hue = next(cm for cm in res.channels if cm.channel == "f:hue")
    value_saving = hue.ml_pool - hue.ml_sep
    check("founding-grain pooling saving ~ +2.5..2.8/channel",
          2.0 < value_saving < 3.4,
          "ml_pool - ml_sep = %.2f (2.3 worked ~ +2.5 value + ~0.3 "
          "presence)" % value_saving)
    lw_s, lw_o = _placement_log_weights(res.price)
    part_net = (_log2sumexp(hue.ml_pool + lw_s, hue.ml_sep + lw_o)
                - hue.ml_sep)
    check("net H_part gain per shared channel ~ value saving minus "
          "the ~0.05 priced-prior tax (SCR-MOD-1)",
          1.9 < part_net < 3.3, "net = %.2f" % part_net)
    check("price = log(1/p_new) ~ 3.0",
          abs(res.price - math.log(20.0)) < 1e-9,
          "price = %.3f" % res.price)
    check("close pair at founding grain pools (true-duplicate corner)",
          res.verdict == "pool" and set(res.shared) >= {"f:hue", "f:size"},
          "verdict=%s s_sep=%.2f s_pool=%.2f s_part=%.2f"
          % (res.verdict, res.s_sep, res.s_pool, res.s_part))

    # ---- 3. The SMD ~30-event equivalence clock, record-tier analog --
    # A truly interchangeable pair: after ~30 deduplicated events per
    # stream the pair-level consolidation trigger arms (SMD 2.6). At
    # the record tier this module owns, the analog claim is that ~30
    # retained events per side make the pooling advantage dwarf the
    # node price -- the record comparison agrees with the wealth
    # verdict on the same evidence depth.
    ont = fresh_ontology()
    recs_a = [rec(i, 1, {"hue": 0.50 + 0.03 * math.sin(i),
                         "size": 1.00 + 0.03 * math.cos(i)})
              for i in range(30)]
    recs_b = [rec(100 + i, 2, {"hue": 0.50 + 0.03 * math.sin(i + 0.5),
                               "size": 1.00 + 0.03 * math.cos(i + 0.5)})
              for i in range(30)]
    a = concept_with(ont, recs_a, {"hue": [0.5], "size": [1.0]})
    b = concept_with(ont, recs_b, {"hue": [0.5], "size": [1.0]})
    st = PairComparisonState(a_id=a.concept_id, b_id=b.concept_id)
    res = three_way_comparison(a.concept_id, b.concept_id, ont, bg, st,
                               0.0, 1.0)
    check("~30-event interchangeable pair: pool wins with margin",
          res.verdict == "pool"
          and res.s_pool - res.s_sep > res.price,
          "s_pool - s_sep = %.1f nats over price %.1f (30 events/side)"
          % (res.s_pool - res.s_sep, res.price))

    # ---- 4. The SMD 3.2 opposite-behavior guard case ----
    # curl +0.14 vs -0.14 at noise 0.08 (a 3.5-sigma separation that
    # must NOT merge); appearance channels equal. SMD: appearance
    # certifies SHARED, the behavior channel certifies DIVERGENT, and
    # the execution rule HOISTS -- sub-kind structure extracted, never
    # suppressed, never merged. Record-tier verdict must agree: H_part,
    # curl in the override set.
    ont = fresh_ontology()
    recs_a = [rec(i, 1, {"hue": 0.50, "size": 1.00},
                  {"curl": +0.14 + 0.02 * math.sin(i)})
              for i in range(10)]
    recs_b = [rec(100 + i, 2, {"hue": 0.50, "size": 1.00},
                  {"curl": -0.14 + 0.02 * math.sin(i)})
              for i in range(10)]
    a = concept_with(ont, recs_a, {"hue": [0.5], "size": [1.0]},
                     [("curl", [+0.14])])
    b = concept_with(ont, recs_b, {"hue": [0.5], "size": [1.0]},
                     [("curl", [-0.14])])
    st = PairComparisonState(a_id=a.concept_id, b_id=b.concept_id)
    res = three_way_comparison(a.concept_id, b.concept_id, ont, bg, st,
                               0.0, 1.0)
    curl = next(cm for cm in res.channels if cm.channel == "t:curl")
    div_rate = (curl.ml_sep - curl.ml_pool) / 20.0
    check("guard case: verdict is HOIST (part), never pool",
          res.verdict == "part" and res.s_part > res.s_pool,
          "verdict=%s s_sep=%.1f s_pool=%.1f s_part=%.1f"
          % (res.verdict, res.s_sep, res.s_pool, res.s_part))
    check("guard case: curl lands in the override set",
          "t:curl" in res.override
          and {"f:hue", "f:size"} <= set(res.shared))
    check("divergence prices ~ a nat per observation (2.3 worked)",
          0.3 < div_rate < 4.0, "%.2f nats/observation" % div_rate)

    # ---- 4b. SCR-MOD-1 asymmetry correction (SCREEN-1 prerequisite):
    # a MATURE pair sharing ONE channel while disagreeing violently on
    # the rest. Under the DECISION-2 uniform placement prior the shared
    # channel's unbounded pooling gain outruns the flat log-2-per-
    # channel disagreement cap and founds a parent; under the priced
    # prior each disagreeing channel costs ~price (the structure its
    # override escape retains) and the founding is refused.
    ont4b = fresh_ontology()
    recs_a4b = [rec(i, 1, {"hue": 0.50, "size": 1.00, "hair": 0.20,
                           "curl": 0.10})
                for i in range(100)]
    recs_b4b = [rec(500 + i, 2,
                    {"hue": 0.50, "size": 3.00, "hair": 0.80,
                     "curl": 0.90})
                for i in range(100)]
    a4b = concept_with(ont4b, recs_a4b, {"hue": [0.5], "size": [1.0],
                                         "hair": [0.2], "curl": [0.1]})
    b4b = concept_with(ont4b, recs_b4b, {"hue": [0.5], "size": [3.0],
                                         "hair": [0.8], "curl": [0.9]})
    st4b = PairComparisonState(a_id=a4b.concept_id, b_id=b4b.concept_id)
    res4b = three_way_comparison(a4b.concept_id, b4b.concept_id, ont4b,
                                 bg, st4b, 0.0, 1.0)
    s_part_old = sum(_log2sumexp(cm.ml_pool, cm.ml_sep) - math.log(2.0)
                     for cm in res4b.channels) - res4b.price
    check("SCR-MOD-1 exhibit: the OLD uniform prior would found a "
          "parent here (1 shared vs 3 divergent channels, n=100)",
          s_part_old > res4b.s_sep and s_part_old > res4b.s_pool,
          "old s_part=%.1f s_sep=%.1f s_pool=%.1f"
          % (s_part_old, res4b.s_sep, res4b.s_pool))
    check("SCR-MOD-1: the priced prior refuses the mostly-disagreeing "
          "parent (verdict != part)",
          res4b.verdict != "part" and res4b.s_part < res4b.s_sep,
          "verdict=%s s_sep=%.1f s_pool=%.1f s_part=%.1f"
          % (res4b.verdict, res4b.s_sep, res4b.s_pool, res4b.s_part))

    # ---- 5. apply_hoist founding states (AMD 2.4, exact) ----
    journal = RealJournal()
    # Give the children attendance mass so the MOD-1 apportionment is
    # observable: 10 events each.
    led = ont.concept_ledger
    for cid in (a.concept_id, b.concept_id):
        entry = led._register(cid, n1_held=False)
        entry["a_raw"] = 10.0
        entry["att"] = 10
    total_before = sum(
        led._decayed(e["a_raw"], e["a_stamp"])
        for e in led._structures.values())
    ev = apply_hoist(res, ont, bg, journal, tick=500)
    parent = ont.concepts[ev.parent_id]
    pooled_vals = [0.5] * 20  # hue: identical on both sides
    want = sequential_floored_replay(pooled_vals, bg.sigma_f("hue"))
    got = parent.feature_edges["hue"].ng
    check("parent NG = sequential floored replay of pooled values",
          got is not None and abs(got.mu - want.mu) < 1e-12
          and abs(got.kappa - want.kappa) < 1e-12
          and abs(got.beta - want.beta) < 1e-12,
          "kappa=%.0f mu=%.3f" % (got.kappa, got.mu))
    check("parent presence = 1 + pooled tallies",
          parent.feature_edges["hue"].presence.a == 21.0
          and parent.feature_edges["hue"].presence.b == 1.0)
    check("children lost shared channels, kept overrides",
          "hue" not in a.feature_edges and "hue" not in b.feature_edges
          and any(t.transform_type == "curl"
                  for t in a.transforms.values())
          and any(t.transform_type == "curl"
                  for t in b.transforms.values()))
    check("inheritance links founded (2,1), sculpting-exempt species",
          a.parent_link is not None
          and a.parent_link.parent_id == ev.parent_id
          and a.parent_link.presence.a == 2.0
          and a.parent_link.presence.b == 1.0
          and b.parent_link is not None)
    check("parent born with empty stores (lazy union, DECISION 21)",
          not parent.instances and not parent.kind_records
          and parent.child_ids == sorted([a.concept_id, b.concept_id]))
    total_after = sum(
        led._decayed(e["a_raw"], e["a_stamp"])
        for e in led._structures.values())
    p_att = led._decayed(led._structures[ev.parent_id]["a_raw"],
                         led._structures[ev.parent_id]["a_stamp"])
    check("MOD-1 apportionment: conserved, parent gets half-masses",
          abs(total_before - total_after) < 1e-9
          and abs(p_att - 10.0) < 1e-9,
          "parent a~=%.1f, total %.1f -> %.1f"
          % (p_att, total_before, total_after))
    hier = hy.Hierarchy(ont)
    check("effective structure reads through the parent",
          hier.effective_edge(a.concept_id, "hue")[0] == ev.parent_id
          and hier.sculpt_target(a.concept_id, "hue") == ev.parent_id)
    check("re-accounting checklist complete at the concept tier",
          all(it in last_transaction().checklist
              for it in hy.REACCOUNT_ITEMS[:8]),
          str(sorted(last_transaction().checklist)))

    # ---- 6. Rollback liveness (AMD 7.3 item 5), full-dump equality ---
    ont2 = fresh_ontology()
    a2 = concept_with(ont2, [rec(1, 1, {"hue": 0.50})], {"hue": [0.50]})
    b2 = concept_with(ont2, [rec(2, 2, {"hue": 0.55})], {"hue": [0.55]})
    st2 = PairComparisonState(a_id=a2.concept_id, b_id=b2.concept_id)
    res2 = three_way_comparison(a2.concept_id, b2.concept_id, ont2, bg,
                                st2, 0.0, 1.0)
    dump0 = json.dumps(ont2.dump(), sort_keys=True)
    apply_hoist(res2, ont2, bg, RealJournal(), tick=10)
    check("hoist changed the ontology",
          json.dumps(ont2.dump(), sort_keys=True) != dump0)
    last_transaction().rollback()
    check("rollback restores the pre-hoist dump EXACTLY",
          json.dumps(ont2.dump(), sort_keys=True) == dump0)

    # ---- 7. Dissolution: D_i, precedence inputs, executor, and the
    #         below-two-children devolution (AMD 6, DECISION 10) ----
    ont3 = fresh_ontology()
    p3 = Concept(concept_id=ont3.new_concept_id())
    ont3.concepts[p3.concept_id] = p3
    p3.feature_edges["hue"] = ed.ValueEdge(
        presence=ed.BetaCount(21.0, 1.0),
        ng=sequential_floored_replay([0.5] * 20, 0.1), w_e=0.8)
    a3 = concept_with(ont3, [rec(i, 1, {}, {"curl": +0.14})
                             for i in range(8)], {},
                      [("curl", [0.14])])
    b3 = concept_with(ont3, [rec(50 + i, 2, {}) for i in range(8)], {})
    for child in (a3, b3):
        child.parent_link = InheritanceLink(parent_id=p3.concept_id)
    p3.child_ids = [a3.concept_id, b3.concept_id]
    for cid in (p3.concept_id, a3.concept_id, b3.concept_id):
        ont3.concept_ledger._register(cid, n1_held=False)
    d_a, lic_a = dissolution_licensed(a3.concept_id, ont3, bg, 0.0,
                                      0.0, 1.0)
    d_b, lic_b = dissolution_licensed(b3.concept_id, ont3, bg, 0.0,
                                      0.0, 1.0)
    check("divergent child is NOT dissolution-licensed",
          not lic_a and d_a > 0.0, "D_i=%.1f" % d_a)
    check("never-diverged child IS licensed (D_i = 0 < price - eta)",
          lic_b and d_b == 0.0, "D_i=%.1f price=%.2f" % (d_b,
          math.log(1.0 / ont3.concept_ledger.p_new())))
    n_structs_before = len(ont3.concept_ledger._structures)
    ev_d = apply_dissolution(b3.concept_id, ont3, RealJournal(), 100,
                             certificate_pair=(b3.concept_id,
                                               p3.concept_id))
    check("dissolution: alias + records folded into the kind store",
          b3.alias_of == p3.concept_id or b3.alias_of == a3.concept_id,
          "alias_of=%s" % b3.alias_of)
    check("DECISION 10: parent below two children devolved to last",
          p3.alias_of == a3.concept_id
          and ont3.resolve(b3.concept_id) == a3.concept_id
          and a3.parent_link is None
          and "hue" in a3.feature_edges,
          "resolve(B)=%d" % ont3.resolve(b3.concept_id))
    check("ledger nodes decremented",
          len(ont3.concept_ledger._structures) < n_structs_before)

    # ---- 8. The AMD 7.1 hair example: re-hoist with replay-founded
    #         override for the hairless founder ----
    ont4 = fresh_ontology()
    p4 = Concept(concept_id=ont4.new_concept_id())
    ont4.concepts[p4.concept_id] = p4
    founder = concept_with(ont4, [rec(i, 1, {"size": 1.0})
                                  for i in range(8)], {})
    hairy1 = concept_with(ont4, [rec(20 + i, 2, {"size": 1.0,
                                                 "hair": 0.30})
                                 for i in range(8)], {})
    hairy2 = concept_with(ont4, [rec(40 + i, 3, {"size": 1.0,
                                                 "hair": 0.32})
                                 for i in range(8)], {})
    for child in (founder, hairy1, hairy2):
        child.parent_link = InheritanceLink(parent_id=p4.concept_id)
    p4.child_ids = [founder.concept_id, hairy1.concept_id,
                    hairy2.concept_id]
    for c, vals in ((hairy1, [0.30] * 8), (hairy2, [0.32] * 8)):
        c.feature_edges["hair"] = ed.ValueEdge(
            presence=ed.BetaCount(9.0, 1.0),
            ng=sequential_floored_replay(vals, 0.1), w_e=0.8)
    p_early = hy.placement_statistic(p4.concept_id, "f:hair", ont4, bg)
    ev_h = apply_channel_hoist(p4.concept_id, "f:hair", ont4, bg,
                               RealJournal(), 200, p_c=p_early)
    check("hair hoists: parent holds the pooled presence chain",
          "hair" in p4.feature_edges
          and p4.feature_edges["hair"].presence.a == 17.0
          and p4.feature_edges["hair"].presence.b == 9.0,
          "(a,b)=(%.0f,%.0f)" % (p4.feature_edges["hair"].presence.a,
                                 p4.feature_edges["hair"].presence.b))
    check("hairy children retire their copies",
          "hair" not in hairy1.feature_edges
          and "hair" not in hairy2.feature_edges)
    check("the hairless founder's absences fund its no-hair override",
          ev_h.overrides_founded == [founder.concept_id]
          and "hair" in founder.feature_edges
          and founder.feature_edges["hair"].presence.a == 1.0
          and founder.feature_edges["hair"].presence.b == 9.0,
          "overrides_founded=%s" % ev_h.overrides_founded)
    # And the reverse edit exists: devolve pushes a channel back down.
    ev_dev = apply_devolve(p4.concept_id, "f:hair", ont4, RealJournal(),
                           300, background=bg)
    check("devolve pushes the channel to the carriers only",
          sorted(ev_dev.receiving_children)
          == sorted([hairy1.concept_id, hairy2.concept_id])
          and "hair" not in p4.feature_edges)

    # ---- 9. Admissibility routing (AMD 3.1) ----
    check("ancestor pair rejected from the sameness test",
          pair_admissibility(ont4, founder.concept_id, p4.concept_id)
          == "ancestor")
    check("sibling pair admitted on the override basis",
          pair_admissibility(ont4, hairy1.concept_id, hairy2.concept_id)
          == "sibling")
    root = concept_with(ont4, [rec(90, 9, {"size": 1.0})], {})
    check("root-parent pair routes to the 5.3 four-way argmax",
          pair_admissibility(ont4, root.concept_id, p4.concept_id)
          == "root_parent")
    st9 = PairComparisonState(a_id=root.concept_id, b_id=p4.concept_id)
    res9 = three_way_comparison(root.concept_id, p4.concept_id, ont4,
                                bg, st9, 0.0, 1.0)
    check("adoption dominates H_part (S_adopt = S_part + price)",
          res9.s_adopt is not None
          and abs(res9.s_adopt - (res9.s_part + res9.price)) < 1e-9)

    # ---- 10. SCR2-FILL-2 (lever "basis"): widened concept basis ----
    plain_a = [rec(1, 1, {"hue": 0.2}), rec(2, 1, {"hue": 0.21})]
    plain_b = [rec(3, 2, {"hue": 0.2})]
    check("SCR2 basis: off-lever roster carries no r:/k: channels",
          record_channels(plain_a, plain_b) == ["f:hue"])
    wide_a = [rec(1, 1, {"hue": 0.2}), rec(2, 1, {"hue": 0.21})]
    wide_b = [rec(3, 2, {"hue": 0.2})]
    wide_a[0]._rel_values = {"hair": [0.5]}     # capture-time attrs
    wide_a[0]._ctx_part = 7
    wide_b[0]._rel_values = {"hair": [0.52, 0.48]}
    wide_b[0]._ctx_part = 7
    roster10 = record_channels(wide_a, wide_b)
    check("SCR2 basis: lever-captured records add r:/k: to the roster",
          roster10 == ["f:hue", "k:7", "r:hair"])
    ml_r = ml_record_channel(wide_a + wide_b, "r:hair", bg)
    ml_k = ml_record_channel(wide_a + wide_b, "k:7", bg)
    check("SCR2 basis: r: channel prices presence + value chain "
          "(finite, ml=%.3f)" % ml_r,
          math.isfinite(ml_r) and ml_r != 0.0)
    check("SCR2 basis: k: channel prices presence only "
          "(beta-binomial, ml=%.3f)" % ml_k,
          abs(ml_k - (_log_beta_binomial(2, 3))) < 1e-12)
    bml_r = _background_ml_channel(wide_a + wide_b, "r:hair", bg)
    check("SCR2 basis: background law finite for r: (%.3f)" % bml_r,
          math.isfinite(bml_r))
    # The hoist executor skips evidence-only channels (no committed
    # structure to move) without touching the rest of the payload.
    ont10 = fresh_ontology()
    c10a = concept_with(ont10, wide_a, {"hue": [0.2, 0.21]})
    c10b = concept_with(ont10, wide_b, {"hue": [0.2]})
    res10 = ThreeWayResult(a_id=c10a.concept_id, b_id=c10b.concept_id,
                           tier="concept",
                           shared=["f:hue", "r:hair", "k:7"],
                           override=[], verdict="part", executed=True)
    ev10 = apply_hoist(res10, ont10, bg, RealJournal(), 400)
    parent10 = ont10.concepts[ev10.parent_id]
    check("SCR2 basis: hoist lifts committed structure and skips the "
          "evidence-only r:/k: channels",
          "hue" in parent10.feature_edges
          and "hue" not in c10a.feature_edges
          and all(not k.startswith(("r:", "k:"))
                  for k in parent10.feature_edges))

    print("merge.py abstraction-core self-test: %d failure(s)" % failures)
    return failures


if __name__ == "__main__":
    import sys
    sys.exit(1 if _selftest() else 0)
