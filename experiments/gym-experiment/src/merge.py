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
from math import lgamma
from typing import Any, Optional

from .interfaces import (
    Background,
    Concept,
    ContextMergeEvent,
    InstanceRecord,
    Journal,
    MergeEvent,
    MergeTestEvent,
    Ontology,
    SplitEvent,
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
