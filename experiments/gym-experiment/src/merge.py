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
    InstanceRecord,
    Journal,
    MergeEvent,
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

    return MergeEvent(tick=tick, survivor_id=survivor_id,
                      absorbed_id=absorbed_id)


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
                    journal: Journal, tick: int) -> Optional[MergeEvent]:
    """Immediately after a spawn, run the merge test once against the
    argmax runner-up on the founding token -- by construction the most
    confusable existing structure (spec 8.3, ledger). Reversals pay with
    fresh evidence: a split-created pair has accrued none at spawn time,
    so the test is skipped (spec 8.3, MM-18). Survivor = larger ledger
    mass, ordered by prior_weight (monotone in a~_C, MM-19). eta is the
    PAIR's own hysteresis state (spec 8.3; BUG-1 fix): a never-tested
    pair -- every fresh spawn vs its runner-up -- carries eta = 0."""
    a_id = ontology.resolve(new_concept_id)
    b_id = ontology.resolve(runner_up_id)
    if a_id == b_id:
        return None
    ca = ontology.concepts[a_id]
    cb = ontology.concepts[b_id]
    if _split_created_pair(ca, cb):
        return None
    lam = lambda_split_vs_pooled(ca, cb, background)
    state = hysteresis.pair(a_id, b_id)
    state.observe(lam)
    eta = state.eta()
    p_new = ontology.concept_ledger.p_new()
    if merge_verdict(lam, p_new, valence, v0, eta) != "merge":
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
    in bifurcation) with ledger bookkeeping. Private: interfaces.py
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
    ontology.concept_ledger.on_created(new_c.concept_id)
    ontology.concept_ledger.on_first_binding(new_c.concept_id, None)
    return SplitEvent(tick=tick, concept_id=concept_id,
                      new_concept_id=new_c.concept_id, lam=lam)
