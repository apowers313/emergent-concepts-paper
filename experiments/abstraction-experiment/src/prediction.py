"""prediction: transform selection, fallback ladder, outcome resolution.

Implements spec 7.1 (bold argmax over (Concept, Context)-keyed transforms),
spec 7.2 (the six-rung fallback ladder ending in the persistence transform;
trigger = graph emptiness only, never a numeric threshold), and spec 7.3
(outcome resolution: ONE likelihood computation per channel feeding two
ledgers -- the sculpt journal and the monitors). The single confirm rule is
IC-2: the used transform's Student-t predictive vs the delta background,
LLR > 0, threshold-free. Instance-end expiry is IC-18. Spec 7.4's
intention machinery is out of scope (IC-8); the habit transition term
lives in contexts.py, so this module exposes no habit surface (Case D:
with no active goal the machinery costs nothing and changes nothing).

Wave-1 remediation (REM-3 / D-2, FILL-36): the L4 parent-inheritance
rung is IMPLEMENTED (abstraction draft lines 33/441: "prediction looks
up (child, context), then (parent, context), and so on, before the
generic fallback" -- the wave-1 build carried a stub "empty until
reification, IC-13" from the previous campaign), and every emitted
channel carries the W10 provenance tag own | inherited | fallback
(+ holder_id for inherited). Wave-1 remediation (D-6, FILL-37):
fallback-ladder totality is PER CHANNEL -- rungs below the primary each
cover only the value-carrying channels no higher rung asserted, so a
channel's emission cannot die merely because the concept acquired a
transform on some OTHER channel (the spec's dog-chase passage: L1-L3
empty FOR THE RELATION CHANNEL, falling through L4 to L6).

Module-local spec-forced choices are recorded in implementation-choices.md
under "prediction.py" as IC-P1..IC-P9.

Monitor feeding (spec 7.3 ledger (b)) is wiring: the per-channel
llr_vs_background in PredictionResolved IS the one computed likelihood;
learner.py hands it to the chain/context monitors (stage 5).

Escape-locus acquisition of a transform for an UNCOVERED delta type
(spec 5.1) is acquisition.py's job at snapshot close; this module only
scores the channels a prediction actually asserted.

ASCII only. Python 3.10.
"""

from __future__ import annotations

import math
from typing import Any, Optional

from .edges import BetaCount, NGSummary
from .interfaces import (
    FeatureMap,
    PredictedChannel,
    PredictionEmitted,
    PredictionResolved,
    ResolvedChannel,
    Track,
    Transform,
)
from .matching import ancestors_of

# Structural transform-type names (symbols, not thresholds).
PERSISTENCE_TYPE = "PERSIST"       # spec 7.2 L6: the terminal zero-knowledge symbol
WORLD_PRIOR_TYPE = "WORLD_PRIOR"   # spec 7.2 L5: sculpted type-level world prior


# -------------------------------------------------------------------------
# Conjugate-math duck calls (IC-P8): prefer the object's own edges.py
# implementation; when a method is an interfaces.py stub (returns None),
# fall back to the identical declared formula (spec 1.1 / 8.1) so this
# module is exact before edges.py lands.
# -------------------------------------------------------------------------


def _crit(presence: Any) -> float:
    """Smoothed criteriality a/(a+b), counts including the innate
    endowment (spec 7.1, 1.1)."""
    c = presence.crit()
    if c is None:
        c = presence.a / (presence.a + presence.b)
    return float(c)


def _predictive_scale2(ng: Any, sigma_d: float) -> float:
    """Student-t predictive scale^2 = beta*(kappa+1)/(alpha*kappa)
    (spec 1.1)."""
    s2 = ng.predictive_scale2(sigma_d)
    if s2 is None:
        s2 = ng.beta * (ng.kappa + 1.0) / (ng.alpha * ng.kappa)
    return float(s2)


def _logpdf(ng: Any, x: float, sigma_d: float) -> float:
    """Student-t posterior predictive log-density: df = 2*alpha, location
    mu, scale^2 = beta*(kappa+1)/(alpha*kappa) (spec 1.1, 3.1)."""
    v = ng.logpdf(x, sigma_d)
    if v is None:
        df = 2.0 * ng.alpha
        s2 = ng.beta * (ng.kappa + 1.0) / (ng.alpha * ng.kappa)
        z2 = (x - ng.mu) ** 2 / (df * s2)
        v = (math.lgamma((df + 1.0) / 2.0) - math.lgamma(df / 2.0)
             - 0.5 * math.log(df * math.pi * s2)
             - ((df + 1.0) / 2.0) * math.log(1.0 + z2))
    return float(v)


def _sculpt_presence(presence: Any, confirmed: bool) -> tuple[float, float]:
    """a += 1 on confirm / b += 1 on fail (spec 7.3); returns the
    pre-update (a, b) as the invertible journal record (spec E7)."""
    pre = (presence.a, presence.b)
    presence.observe(confirmed)
    if (presence.a, presence.b) == pre:  # interfaces stub: apply verbatim
        if confirmed:
            presence.a = pre[0] + 1.0
        else:
            presence.b = pre[1] + 1.0
    return pre


def _sculpt_ng(ng: Any, x: float, sigma_d: float
               ) -> tuple[float, float, float, float]:
    """Verbatim tex NG update then the beta floor beta >= alpha*sigma_d^2
    (spec 8.1); returns the pre-update tuple (spec E7)."""
    pre = (ng.mu, ng.kappa, ng.alpha, ng.beta)
    ng.update(x, sigma_d)
    if (ng.mu, ng.kappa, ng.alpha, ng.beta) == pre:  # interfaces stub
        mu, kappa, alpha, beta = pre
        ng.mu = (kappa * mu + x) / (kappa + 1.0)
        ng.kappa = kappa + 1.0
        ng.alpha = alpha + 0.5
        ng.beta = beta + kappa * (x - mu) ** 2 / (2.0 * (kappa + 1.0))
        ng.beta = max(ng.beta, ng.alpha * sigma_d * sigma_d)
    return pre


def _rank_key(t: Any, metric: float) -> tuple[float, float, int]:
    """Selection order: metric (smoothed criteriality, possibly context-
    weighted), ties by larger evidence a+b, then recency (spec 7.1 and
    the ledger's declared tie-break convention)."""
    return (metric, t.presence.a + t.presence.b, t.last_used_tick)


class Predictor:
    """Bold argmax transform selection per matched (C, K) instance and
    the six-rung fallback ladder; trigger = graph emptiness only."""

    def __init__(self, ontology: Any, background: Any) -> None:
        self.ontology = ontology
        self.background = background
        # L2's context-match weights: the Section 4 log-scores from the
        # most recent context argmax, supplied by learner.py (IC-P4).
        self._context_scores: dict[int, float] = {}
        # Optional sculpt-journal hook, supplied by learner.py (IC-P7).
        self._journal: Any = None

    # -- learner.py wiring hooks (private; see IC-P4 / IC-P7) -------------

    def _note_context_scores(self, scores: dict[int, float]) -> None:
        """Record this snapshot's context-match log-scores (spec 4.1);
        they are the SAME likelihoods L2 weights by (spec 7.2 L2 -- no
        new similarity machinery)."""
        self._context_scores = dict(scores)

    def _set_journal(self, journal: Any) -> None:
        """Attach the sculpt journal so resolution's credits/debits are
        recorded invertibly (spec E7); pass-through in early stages."""
        self._journal = journal

    # -- public contract (interfaces.py Section 13) ------------------------

    def select(self, concept: Any, context_id: Optional[int]
               ) -> tuple[Optional[Transform], str]:
        """Argmax over smoothed criteriality within transform type, ties
        by larger a+b then recency (spec 7.1); returns (transform or
        None, rung in L1..L6). None with rung L6 means the persistence
        transform (structural, materialized per track by emit). Per
        spec 7.1 non-exclusive types ALL fire at L1/L3/L5; this method
        returns the top-ranked type winner to satisfy the contract
        signature, and emit() asserts the full per-type set (IC-P1)."""
        winners, rung = self._select_full(concept, context_id)
        if not winners:
            return None, rung
        best = max(winners, key=lambda t: _rank_key(t, _crit(t.presence)))
        return best, rung

    def emit(self, track: Track, context_id: Optional[int],
             tick: int) -> PredictionEmitted:
        """Point-delta prediction (Student-t predictive means) with
        pred_scale per channel, carried solely to price the error at
        resolution (spec 7.1); becomes the track's open prediction
        (spec 2 step 7). Prediction is TOTAL, and totality is PER
        CHANNEL (spec 7.2 L6; FILL-37 / wave-1 D-6): the assertion
        list is built in ladder order -- the primary rung's winners,
        then the L4 inherited winners (below own rungs), then the L5
        world prior, then L6 persistence -- and every value-carrying
        channel is asserted by the FIRST transform that covers it.
        The event's rung stays the primary rung; per-channel W10
        provenance (own | inherited | fallback, holder_id) carries the
        source (FILL-36)."""
        concept = self._concept_of(track)
        winners, rung = self._select_full(concept, context_id)
        ranked = sorted(
            winners, key=lambda t: _rank_key(t, _crit(t.presence)),
            reverse=True)
        # Per-channel completion in ladder order (FILL-37): each rung
        # below the primary covers only channels no higher rung took.
        if rung in ("L1", "L2", "L3"):
            ranked.extend(self._inherited_winners(concept, context_id))
        if rung != "L5":
            stats = getattr(self.background, "world_delta_stats", None)
            if stats:
                ranked.append(self._world_prior_transform(stats))
        ranked.append(self._persistence_transform(track))

        channels: list[PredictedChannel] = []
        used: dict[str, Transform] = {}
        for t in ranked:
            for ftype in sorted(t.channels):
                if ftype in used:
                    # Types are disjoint channels (spec 7.1); on a
                    # collision the higher-ranked / higher-rung winner
                    # keeps it.
                    continue
                if (getattr(t, "fallback_rung", None)
                        and not self._value_carrying(track, ftype)):
                    # Generic fallbacks (L5/L6) span all types; assert
                    # only the channels this instance actually carries
                    # (IC-P5).
                    continue
                ng = t.channels[ftype]
                sigma_d = self._sigma_delta(ftype)
                if sigma_d is None or not ng.kappa or ng.kappa <= 0:
                    continue
                channels.append(PredictedChannel(
                    type=ftype,
                    predicted_delta=float(ng.mu),
                    pred_scale=math.sqrt(_predictive_scale2(ng, sigma_d)),
                    provenance=getattr(t, "prov_tag", "own"),
                    holder_id=getattr(t, "holder_id_tag", None)))
                used[ftype] = t
                if not getattr(t, "synthetic", False):
                    t.last_used_tick = tick

        track.asserted_transforms = used
        pred = PredictionEmitted(
            tick=tick,
            chain_id=track.chain_id,
            concept_id=(concept.concept_id if concept is not None
                        else track.concept_id),
            context_id=(context_id if context_id is not None else -1),
            rung=rung,
            channels=channels)
        track.open_prediction = pred
        return pred

    def resolve(self, track: Track, observed: FeatureMap,
                tick: int) -> PredictionResolved:
        """ONE likelihood computation per channel feeding (a) the sculpt
        journal -- confirm a += 1 + tex NG update with the beta floor,
        fail b += 1 debit, on the USED stored transform -- and (b) the
        monitors, via the returned llr_vs_background (spec 7.3). Confirm
        rule = IC-2: LLR vs the delta background > 0, threshold-free.
        Channels whose delta cannot be observed (feature absent or
        valueless at either end) expire (IC-P6)."""
        out = PredictionResolved(tick=tick, chain_id=track.chain_id,
                                 channels=[])
        pred = track.open_prediction
        if pred is None:
            return out
        for ch in pred.channels:
            last = track.last_features.get(ch.type)
            now = observed.get(ch.type)
            if (last is None or not last[0] or last[1] is None
                    or now is None or not now[0] or now[1] is None):
                out.channels.append(
                    ResolvedChannel(type=ch.type, status="expired"))
                continue
            delta = float(now[1]) - float(last[1])
            sigma_d = self._sigma_delta(ch.type)
            ll_bg = self.background.log_p0_delta(ch.type)
            if ll_bg is None:  # stub-runtime guard; real Background answers
                ll_bg = 0.0
            t = track.asserted_transforms.get(ch.type)
            ng = t.channels.get(ch.type) if t is not None else None
            if ng is not None and ng.kappa and ng.kappa > 0 \
                    and sigma_d is not None:
                ll_t = _logpdf(ng, delta, sigma_d)
            else:
                # kappa0 = 0: the predictive IS the base measure (spec 1.1).
                ll_t = ll_bg
            llr = ll_t - ll_bg
            confirmed = llr > 0.0  # IC-2, threshold-free
            if (t is not None and not getattr(t, "synthetic", False)
                    and t.transform_type != PERSISTENCE_TYPE):
                # BUG-10 fix (round 4): mutated state object appended to
                # the edge key so rollback is real (IC-F1-11 defect;
                # descriptor heads unchanged -- IC-F1-8's frozen-view
                # masking still matches on the 4-element head).
                # FILL-36(c) / AMD 4.3: an INHERITED channel's sculpt
                # lands on the HOLDER's transform and is journaled under
                # the holder -- the update is thereby shared with every
                # descendant.
                node_id = pred.concept_id
                if (ch.provenance == "inherited"
                        and ch.holder_id is not None):
                    node_id = ch.holder_id
                pre_p = _sculpt_presence(t.presence, confirmed)
                if self._journal is not None:
                    self._journal.record_edge(
                        track.chain_id, node_id,
                        ("transform_presence", pred.context_id,
                         t.transform_type, ch.type, t.presence),
                        pre_p, confirmed)
                if confirmed and ng is not None and sigma_d is not None:
                    pre_ng = _sculpt_ng(ng, delta, sigma_d)
                    if self._journal is not None:
                        self._journal.record_edge(
                            track.chain_id, node_id,
                            ("transform_ng", pred.context_id,
                             t.transform_type, ch.type, ng),
                            pre_ng, delta)
            out.channels.append(ResolvedChannel(
                type=ch.type,
                status="confirmed" if confirmed else "failed",
                observed_delta=delta,
                llr_vs_background=llr))
        track.open_prediction = None
        return out

    def expire(self, track: Track, tick: int) -> PredictionResolved:
        """Instance end with the prediction open: all channels status =
        expired, excluded from success/failure rates (IC-18)."""
        out = PredictionResolved(tick=tick, chain_id=track.chain_id,
                                 channels=[])
        pred = track.open_prediction
        if pred is not None:
            for ch in pred.channels:
                out.channels.append(
                    ResolvedChannel(type=ch.type, status="expired"))
            track.open_prediction = None
        return out

    # -- the ladder (spec 7.2; private) ------------------------------------

    def _select_full(self, concept: Any, context_id: Optional[int]
                     ) -> tuple[list[Transform], str]:
        """First structurally non-empty rung; within it the winning
        transforms (per-type at L1/L3/L5, the single explicit argmax at
        L2 per spec 7.2). Empty list with rung L6 = persistence."""
        transforms = concept.transforms if concept is not None else {}

        if context_id is not None:
            # L1: transforms keyed to exactly (C, K). "Most-refined
            # context first" is inert here: no context-refinement
            # lineage exists in this build (IC-P3), so the exact key is
            # the single consultable context.
            exact = [t for (ctx, _tt), t in transforms.items()
                     if ctx == context_id]
            if exact:
                return self._tag(self._per_type_winners(exact),
                                 "own"), "L1"

            # L2: context-marginalization over other contexts K',
            # weighted by the Section 4 context-match likelihoods; THE
            # RUNG ENDS IN AN ARGMAX -- one transform, no mixing.
            others = [(ctx, t) for (ctx, _tt), t in transforms.items()
                      if ctx != context_id]
            if others:
                weights = self._context_weights(
                    sorted({ctx for ctx, _ in others}))
                best: Optional[Transform] = None
                best_key: Optional[tuple[float, float, int]] = None
                for ctx, t in others:
                    key = _rank_key(
                        t, weights.get(ctx, 0.0) * _crit(t.presence))
                    if best is None or key > best_key:
                        best, best_key = t, key
                return self._tag([best], "own"), "L2"
        elif transforms:
            # L3: the concept-marginal transform pool (aggregate Beta
            # counts across all contexts). Reached when no context is
            # committed (IC-P3); with a committed context L1/L2 already
            # exhausted every stored transform.
            pooled = self._pool_by_type(transforms)
            if pooled:
                return self._tag(pooled, "own"), "L3"

        # L4: parent inheritance (FILL-36; abstraction draft lines
        # 33/441 -- "(child, context), then (parent, context), and so
        # on, before the generic fallback"). Was a stub in wave 1
        # (D-2); child overrides win automatically because L1-L3 fire
        # first.
        inherited = self._inherited_winners(concept, context_id)
        if inherited:
            return inherited, "L4"

        # L5: sculpted type-level world prior (background delta
        # statistics; duck attribute, absent until background.py grows
        # it -- IC-P5).
        stats = getattr(self.background, "world_delta_stats", None)
        if stats:
            return [self._world_prior_transform(stats)], "L5"

        # L6: the persistence transform (materialized per track by emit).
        return [], "L6"

    def _per_type_winners(self, transforms: list[Transform]
                          ) -> list[Transform]:
        """Group by TransformType; within a type argmax over smoothed
        criteriality, ties by larger a+b then recency; non-exclusive
        types all fire (spec 7.1)."""
        winners: dict[str, Transform] = {}
        for t in transforms:
            cur = winners.get(t.transform_type)
            if cur is None or (_rank_key(t, _crit(t.presence))
                               > _rank_key(cur, _crit(cur.presence))):
                winners[t.transform_type] = t
        return [winners[k] for k in sorted(winners)]

    @staticmethod
    def _tag(ts: list[Transform], prov: str,
             holder: Optional[int] = None) -> list[Transform]:
        """Stamp the W10 per-channel provenance on selected transforms
        AT SELECTION TIME (FILL-36(b)) -- every selection path stamps,
        so a holder's transform later consulted through a different
        rung can never carry a stale tag."""
        for t in ts:
            t.prov_tag = prov
            t.holder_id_tag = holder
        return ts

    def _inherited_winners(self, concept: Any,
                           context_id: Optional[int]
                           ) -> list[Transform]:
        """L4 (spec 7.2; abstraction draft 4.1: "prediction looks up
        (child, context), then (parent, context), and so on, before
        the generic fallback"): walk the alias-resolved ancestor chain
        nearest-first; per ancestor consult the exact (A, K) per-type
        winners first (the draft's "(parent, context)" lookup, spec
        7.1 argmax and tie-breaks), then the ancestor's concept-
        marginal per-type pool (REM-3 "pool per TransformType" -- the
        child's own L1->L3 order applied at the ancestor). The NEAREST
        ancestor holding a semantic type wins it: the most specific
        transform the evidence supports. Transforms carry no
        provenance weight, so FILL-22's active-holder (w_e >= 1/2)
        test has no transform analog -- any stored transform counts as
        held (the hierarchy.holds_own convention). Flat concepts (no
        parent_link) return [] immediately: the carried behavior, and
        the B-FLAT ablation's guarantee (FILL-36(a))."""
        if concept is None or getattr(concept, "parent_link",
                                      None) is None:
            return []
        concepts = getattr(self.ontology, "concepts", None) or {}
        winners: dict[str, Transform] = {}
        for aid in ancestors_of(self.ontology, concept.concept_id):
            node = concepts.get(aid)
            if node is None or not getattr(node, "transforms", None):
                continue
            ranked: list[Transform] = []
            if context_id is not None:
                exact = [t for (ctx, _tt), t in node.transforms.items()
                         if ctx == context_id]
                ranked.extend(self._per_type_winners(exact))
            have = {t.transform_type for t in ranked}
            ranked.extend(t for t in self._pool_by_type(node.transforms)
                          if t.transform_type not in have)
            for t in self._tag(ranked, "inherited", aid):
                winners.setdefault(t.transform_type, t)
        return [winners[k] for k in sorted(winners)]

    def _world_prior_transform(self, stats: Any) -> Transform:
        """spec 7.2 L5: the sculpted type-level world prior as one
        synthetic transform (IC-P5); provenance = fallback."""
        t = Transform(
            transform_type=WORLD_PRIOR_TYPE,
            presence=BetaCount(1.0, 1.0),
            channels={k: stats[k] for k in sorted(stats)})
        t.synthetic = True
        t.fallback_rung = "L5"
        return self._tag([t], "fallback")[0]

    def _context_weights(self, consulted: list[int]) -> dict[int, float]:
        """Normalized weights over the consulted contexts from the last
        context argmax's log-scores (spec 7.2 L2). Contexts with no
        recorded score weigh 0; if none were scored, uniform (IC-P4)."""
        scored = {k: self._context_scores[k] for k in consulted
                  if k in self._context_scores}
        if not scored:
            u = 1.0 / len(consulted)
            return {k: u for k in consulted}
        mx = max(scored.values())
        raw = {k: math.exp(s - mx) for k, s in scored.items()}
        z = sum(raw.values())
        return {k: r / z for k, r in raw.items()}

    def _pool_by_type(self, transforms: dict[tuple[int, str], Transform]
                      ) -> list[Transform]:
        """Aggregate Beta counts across contexts per type -- a single
        innate (1,1) plus the summed observed counts -- and exact
        conjugate NG pooling of the delta channels (sufficient-statistic
        sums with the parallel-axis correction, then the beta floor);
        one synthetic pooled transform per type (IC-P2)."""
        by_type: dict[str, list[Transform]] = {}
        for t in transforms.values():
            # Group by the SEMANTIC type, not the dict key: same-type
            # rivals carry discriminated keys (IG-4).
            by_type.setdefault(t.transform_type, []).append(t)

        pooled: list[Transform] = []
        for ttype in sorted(by_type):
            ts = by_type[ttype]
            a = 1.0 + sum(t.presence.a - 1.0 for t in ts)
            b = 1.0 + sum(t.presence.b - 1.0 for t in ts)
            channels: dict[str, NGSummary] = {}
            chan_types = sorted({c for t in ts for c in t.channels})
            for ftype in chan_types:
                sigma_d = self._sigma_delta(ftype)
                if sigma_d is None:
                    continue
                beta0 = sigma_d * sigma_d  # delta novelty beta0 = 2*sigma_f^2
                ngs = [t.channels[ftype] for t in ts
                       if ftype in t.channels
                       and t.channels[ftype].kappa
                       and t.channels[ftype].kappa > 0]
                if not ngs:
                    continue
                kap = sum(n.kappa for n in ngs)
                mu = sum(n.kappa * n.mu for n in ngs) / kap
                alpha = 0.5 + kap / 2.0
                ss = sum(max(0.0, 2.0 * (n.beta - beta0)) for n in ngs)
                ss += sum(n.kappa * (n.mu - mu) ** 2 for n in ngs)
                beta = max(beta0 + 0.5 * ss, alpha * sigma_d * sigma_d)
                channels[ftype] = NGSummary(
                    mu=mu, kappa=kap, alpha=alpha, beta=beta)
            t = Transform(
                transform_type=ttype,
                presence=BetaCount(a, b),
                channels=channels,
                last_used_tick=max(t.last_used_tick for t in ts))
            t.synthetic = True
            pooled.append(t)
        return pooled

    def _persistence_transform(self, track: Track) -> Transform:
        """spec 7.2 L6: the identity transform as the terminal
        zero-knowledge symbol -- structural, not part of any base
        measure, never sculpted. One channel per value-carrying feature
        of the track's last observation, each priced by the delta birth
        row (0, 1, 1, 2*sigma_f^2): df = 2, predictive scale = 2*sigma_f
        (IC-P2)."""
        channels: dict[str, NGSummary] = {}
        for ftype in sorted(track.last_features):
            if not self._value_carrying(track, ftype):
                continue
            sigma_d = self._sigma_delta(ftype)
            if sigma_d is None:
                continue
            channels[ftype] = NGSummary(
                mu=0.0, kappa=1.0, alpha=1.0, beta=sigma_d * sigma_d)
        t = Transform(transform_type=PERSISTENCE_TYPE,
                      presence=BetaCount(1.0, 1.0),
                      channels=channels)
        t.synthetic = True
        t.fallback_rung = "L6"
        return self._tag([t], "fallback")[0]

    # -- small lookups ------------------------------------------------------

    def _concept_of(self, track: Track) -> Optional[Any]:
        """Alias-resolved concept node of the track's committed concept
        (spec 8.3); None if the ontology cannot produce it (then the
        ladder is empty and persistence fires)."""
        cid = track.concept_id
        resolved = self.ontology.resolve(cid)
        if resolved is not None:
            cid = resolved
        concepts = getattr(self.ontology, "concepts", None)
        if not concepts:
            return None
        return concepts.get(cid)

    def _sigma_delta(self, ftype: str) -> Optional[float]:
        """Delta noise floor: a delta is a difference of two readings,
        variance 2*sigma_f^2 (spec ledger), so sigma_d =
        sqrt(2)*sigma_f."""
        s = self.background.sigma_f(ftype)
        if s is None:
            return None
        return math.sqrt(2.0) * float(s)

    @staticmethod
    def _value_carrying(track: Track, ftype: str) -> bool:
        f = track.last_features.get(ftype)
        return f is not None and bool(f[0]) and f[1] is not None


# -------------------------------------------------------------------------
# Self-test (REM-3 / D-6): L4 inheritance, W10 provenance, per-channel
# ladder totality. Run: python3 -m src.prediction
# -------------------------------------------------------------------------


def _selftest() -> int:
    from .interfaces import Concept, InheritanceLink

    class _Onto:
        def __init__(self) -> None:
            self.concepts: dict[int, Any] = {}

        def resolve(self, cid: int) -> int:
            seen = set()
            while cid in self.concepts and cid not in seen:
                seen.add(cid)
                nxt = self.concepts[cid].alias_of
                if nxt is None:
                    return cid
                cid = nxt
            return cid

    class _Bg:
        def sigma_f(self, ftype: str) -> float:
            return 0.1

        def log_p0_delta(self, ftype: str) -> float:
            return -1.0

    fails = 0

    def check(name: str, cond: bool) -> None:
        nonlocal fails
        print("  [%s] %s" % ("ok" if cond else "FAIL", name))
        fails += 0 if cond else 1

    onto = _Onto()
    parent = Concept(concept_id=1)
    parent.transforms[(7, "hx")] = Transform(
        transform_type="hx", presence=BetaCount(9.0, 1.0),
        channels={"hx": NGSummary(mu=0.5, kappa=5.0, alpha=2.5,
                                  beta=0.1)})
    child = Concept(concept_id=2,
                    parent_link=InheritanceLink(parent_id=1))
    parent.child_ids.append(2)
    onto.concepts = {1: parent, 2: child}
    pred = Predictor(onto, _Bg())

    # 1. first-tick L4 inheritance for a fresh child of a familiar kind
    tr = Track(chain_id=1, concept_id=2,
               last_features={"hx": (True, 0.2), "hue": (True, 0.3)})
    p = pred.emit(tr, 7, 1)
    by = {c.type: c for c in p.channels}
    check("fresh child emits at L4 on its FIRST tick", p.rung == "L4")
    check("hx channel provenance = inherited, holder = parent",
          by["hx"].provenance == "inherited" and by["hx"].holder_id == 1)
    check("inherited hx asserts the parent's pooled delta (mu = 0.5)",
          abs(by["hx"].predicted_delta - 0.5) < 1e-12)
    check("uncovered hue completes as fallback persistence (FILL-37)",
          by["hue"].provenance == "fallback"
          and by["hue"].predicted_delta == 0.0)

    # 2. resolution sculpts the HOLDER's transform (AMD 4.3)
    a0 = parent.transforms[(7, "hx")].presence.a
    res = pred.resolve(tr, {"hx": (True, 0.7), "hue": (True, 0.3)}, 2)
    st = {c.type: c.status for c in res.channels}
    check("inherited hx resolves confirmed (delta 0.5 on mu 0.5)",
          st.get("hx") == "confirmed")
    check("confirm sculpts the holder's presence (a += 1)",
          parent.transforms[(7, "hx")].presence.a == a0 + 1.0)
    check("child holds no own transform after inherited use",
          not child.transforms)

    # 3. own override wins automatically (L1 before L4)
    child.transforms[(7, "hx")] = Transform(
        transform_type="hx", presence=BetaCount(3.0, 1.0),
        channels={"hx": NGSummary(mu=-0.4, kappa=2.0, alpha=1.5,
                                  beta=0.06)})
    p2 = pred.emit(tr, 7, 3)
    by2 = {c.type: c for c in p2.channels}
    check("own override wins at L1 (draft 4.1: overrides win "
          "automatically)", p2.rung == "L1"
          and by2["hx"].provenance == "own"
          and abs(by2["hx"].predicted_delta + 0.4) < 1e-12)
    del child.transforms[(7, "hx")]

    # 4. no committed context: L4 pools the ancestor per type
    p3 = pred.emit(tr, None, 4)
    by3 = {c.type: c for c in p3.channels}
    check("context-free L4 pools the ancestor (inherited, synthetic)",
          p3.rung == "L4" and by3["hx"].provenance == "inherited"
          and by3["hx"].holder_id == 1)

    # 5. per-channel totality on a FLAT concept (the D-6 signature):
    #    an hx-only concept must still assert hue via persistence.
    flat = Concept(concept_id=3)
    flat.transforms[(7, "hx")] = Transform(
        transform_type="hx", presence=BetaCount(5.0, 1.0),
        channels={"hx": NGSummary(mu=0.1, kappa=3.0, alpha=2.0,
                                  beta=0.08)})
    onto.concepts[3] = flat
    tf = Track(chain_id=2, concept_id=3,
               last_features={"hx": (True, 0.0), "hue": (True, 0.5)})
    p4 = pred.emit(tf, 7, 5)
    by4 = {c.type: c for c in p4.channels}
    check("flat concept: own hx at L1 AND hue asserted via fallback "
          "(wave-1 dropped it -- D-6)",
          p4.rung == "L1" and by4["hx"].provenance == "own"
          and "hue" in by4 and by4["hue"].provenance == "fallback")

    # 6. flat concept never inherits (B-FLAT guarantee)
    check("flat concept: no inherited winners",
          pred._inherited_winners(flat, 7) == [])

    print("prediction.py self-test: %s"
          % ("PASS" if fails == 0 else "%d failure(s)" % fails))
    return fails


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(1 if _selftest() else 0)
