"""matching.py -- token-vs-concept scoring and the argmax (spec Section 3).

Implements interfaces.py Section 9 exactly: the symmetric LLR scorer of
spec 3.1 (present gains + expected-but-absent terms; unknown-to-both types
cancel EXACTLY and therefore never appear), correlation weights consumed
from the per-token weight pass (spec 3.2), the full interpretation weights
(tempered floored incumbent priors, fast-path priming, count-ladder
deltas, relation terms against anchored tokens, track-continuation w_id
per IC-6), and the reserved generative novelty hypothesis.

NOVELTY (spec 3.1, ledger "Novelty LIKELIHOOD = 0"): the novelty
hypothesis is exactly the structure one-shot acquisition would create
(birth table row 5). By the symmetric construction every likelihood term
of that structure cancels against the background -- present features score
q_f * P0_f on both sides, absent types (1 - q_f) on both sides -- so the
novelty likelihood is IDENTICALLY 0 and only the prior and valence terms
appear: w(g, nu) = log p_new + log(1 + |v|/v0), with the decayed
first-attendance Good-Turing prior p_new = (N1~+1)/(n~+2) read from the
concept attendance ledger (spec E4). ROUND-3 BUG-6: with an active
context X, the scan uses the LOCALIZED ledger state instead -- novelty
mass log p_new|X and the context-localized tempered prior
log[(1-p_new|X)(a~_{C,X} + 2*pi(C))/(n~_X+2)] per spec 8.2 mechanism (i)
/ E4 (graph.local_scan_state / local_prior_weight_at; falls back exactly
to the global ledger when no active context or no context mass; R3-F1).

CANDIDATE RETRIEVAL (IC-5): reference FULL SCAN over all live (non-alias)
concepts, fast-path candidates scored first. Spec 3.4's positive-set
index is exact -- "changes WHO is examined, provably never WHAT wins" --
so the full scan is decision-identical to it by construction.
SUBLINEARITY IS NOT UNDER TEST in this experiment (mission brief, IC-5);
n_candidates_scored is logged as the matching-cost metric.

ASCII only. Python 3.10. Learner side: imports nothing from gyms/,
gym_api, harness, or analysis.
"""

from __future__ import annotations

import math
from typing import Optional

from .edges import NGSummary, absent_term, present_gain
from .interfaces import (
    FeatureMap,
    Interpretation,
    LearnerToken,
    RelationObs,
    Track,
)


class Matcher:
    """Reference full-scan matcher (interfaces Section 9; spec 3; IC-5).

    Constructed on the ontology and background; per-tick state the
    binding signatures do not carry (the active context for priming /
    ladders / relation edges, and the valence unit v0) is supplied by
    the learner through the private setters below (recorded as M1 in
    implementation-choices.md).
    """

    def __init__(self, ontology, background) -> None:
        self.ontology = ontology
        self.background = background
        self._active_context_id: Optional[int] = None  # M1 plumbing
        self._v0: float = 1.0                          # M1 plumbing (IC-7)

    # -- private plumbing (M1): learner-side per-tick state ------------

    def _set_active_context(self, context_id: Optional[int]) -> None:
        """Learner sets the committed context each tick; consumed by the
        priming term, count-ladder deltas, and relation terms."""
        self._active_context_id = context_id

    def _set_v0(self, v0: float) -> None:
        """Valence unit from LearnerConfig (IC-7)."""
        self._v0 = v0

    # -- the symmetric LLR (spec 3.1) ----------------------------------

    def llr(self, concept, features: FeatureMap,
            weights: dict[str, float]) -> float:
        """LLR(C; g) = sum_{f in g, e in E_A(C)} w_f(G) * G_e(x_f)
                     + sum_{e in E_A(C), f not in g} w_f^abs * O_e

        Active edges only (w_e >= 1/2; the boundary ties toward active,
        spec ledger). Types present in g with NO edge on C, and types
        unknown to both, cancel EXACTLY between the concept and novelty
        hypotheses (spec 3.1 open-world semantics) and contribute no
        term. Inactive edges are treated as non-edges (spec 3.1 declared
        approximation).
        """
        bg = self.background
        present = {f: v for f, (p, v) in features.items() if p}
        active = [(f, e) for f, e in concept.feature_edges.items()
                  if e.w_e >= 0.5]
        absent_types = [f for f, _ in active if f not in present]
        total = 0.0
        for ftype, edge in active:
            if ftype in present:
                gain = present_gain(edge, present[ftype], bg.q_f(ftype),
                                    bg.log_p0(ftype), bg.sigma_f(ftype))
                total += weights.get(ftype, 1.0) * gain
            else:
                co_absent = [g for g in absent_types if g != ftype]
                w_abs = bg.co_absence_weight(ftype, co_absent)
                total += w_abs * absent_term(edge, bg.q_f(ftype))
        return total

    # -- the full interpretation set (spec 3.1, 2 step 4) --------------

    def interpretations(
        self,
        token: LearnerToken,
        weights: dict[str, float],
        tracks: list[Track],
        fast_path_concepts: list[int],
        anchored: list[tuple[int, Interpretation]],
        relations: list[RelationObs],
        valence: float,
    ) -> tuple[list[Interpretation], int]:
        """Ranked interpretation set for one token (spec 3.1):

          w(g, fresh C) = log[(1-p_new)(a~_C+1)/Z]   (tempered prior)
                        [+ log(crit(K->C)/q_C)]      (fast-path priming)
                        + LLR(C; g)                  (features)
                        + delta-w_count(r)           (count ladder, 4.3)
                        + sum_h w_rel(g, h)          (relations vs anchors)
          w(g, track t) = w(g, concept of t) + w_id(g, t)   (IC-6)
          w(g, nu)      = log p_new + log(1 + |v|/v0)

        Returns (interpretations sorted by descending weight,
        n_candidates_scored).
        """
        onto = self.ontology
        ledger = onto.concept_ledger
        # BUG-2 hoist (round 2): p_new and Z are per-scan constants (the
        # ledger is never mutated inside one scan; graph.scan_state), so
        # they are read ONCE here instead of once per candidate inside
        # prior_weight. With the ledger's epoch-cached Z this makes the
        # scan O(N) in live concepts instead of O(N^2).
        # BUG-6 (round 3): with an ACTIVE CONTEXT the scan prices every
        # candidate and the novelty mass with the context-LOCALIZED
        # ledger state (p_new|X, a~_{C,X}, local normalizer n~_X + 2)
        # per spec 8.2 mechanism (i) / E4 per-context ledgers; where
        # spec 3.1's scoring equation writes the global Z, 8.2(i)/E4
        # govern (recorded spec tension, R3-F1). With no active context
        # -- or a context with no ledger mass yet -- the expressions
        # reduce exactly to the global ledger (the spec's fallback).
        ctx = None
        ctx_id: Optional[int] = None
        if self._active_context_id is not None:
            ctx = onto.contexts.get(self._active_context_id)
            if ctx is not None:
                ctx_id = self._active_context_id
        if ctx_id is not None:
            p_new_x, n_x, p_new, z_scan = ledger.local_scan_state(ctx_id)
        else:
            p_new, z_scan = ledger.scan_state()
            p_new_x, n_x = p_new, 0.0

        # Anchored tokens' committed concepts (novelty-anchored tokens
        # carry concept_id None and anchor nothing).
        anchored_concept: dict[int, int] = {}
        for tok_idx, interp in anchored:
            if interp.concept_id is not None:
                anchored_concept[tok_idx] = onto.resolve(interp.concept_id)

        scored: dict[int, Interpretation] = {}
        n_scored = 0

        def score_concept(cid: int, via_fast: bool) -> Optional[Interpretation]:
            nonlocal n_scored
            rid = onto.resolve(cid)
            if rid in scored:
                return scored[rid]
            concept = onto.concepts.get(rid)
            if concept is None or concept.alias_of is not None:
                return None
            n_scored += 1
            comp: dict[str, float] = {}
            if ctx_id is not None:
                comp["prior"] = ledger.local_prior_weight_at(
                    rid, ctx_id, p_new_x, n_x, p_new, z_scan)
            else:
                comp["prior"] = ledger.prior_weight_at(rid, p_new, z_scan)
            comp["llr"] = self.llr(concept, token.features, weights)
            comp["priming"] = self._priming(ctx, rid) if via_fast else 0.0
            comp["count"] = self._count_delta(ctx, rid, anchored_concept)
            comp["relations"] = self._relation_terms(ctx, rid,
                                                     anchored_concept,
                                                     relations)
            weight = (comp["prior"] + comp["priming"] + comp["llr"]
                      + comp["count"] + comp["relations"])
            interp = Interpretation(kind="concept", weight=weight,
                                    concept_id=rid, track_id=None,
                                    via_fast_path=via_fast,
                                    components=comp)
            scored[rid] = interp
            return interp

        # Fast-path candidates first (spec 3.3: proposed, never
        # filtering; their exact scores are computed like any other) ...
        for cid in fast_path_concepts:
            score_concept(cid, True)
        # ... then the reference full scan (IC-5): the slow path ALWAYS
        # runs; exactness admits no exception (spec 3.3/3.4).
        for concept in onto.live_concepts():
            score_concept(concept.concept_id, False)

        out: list[Interpretation] = [i for i in scored.values()]

        # Track continuations: w(g, concept of t) + w_id(g, t); track
        # capacity 1 is enforced by the scene layer, not here (spec 3.1).
        fast_set = {onto.resolve(c) for c in fast_path_concepts}
        for track in tracks:
            base = score_concept(track.concept_id,
                                 onto.resolve(track.concept_id) in fast_set)
            if base is None:
                continue
            w_id = self._w_id(token, track)
            comp = dict(base.components)
            comp["w_id"] = w_id
            out.append(Interpretation(kind="track",
                                      weight=base.weight + w_id,
                                      concept_id=base.concept_id,
                                      track_id=track.chain_id,
                                      via_fast_path=base.via_fast_path,
                                      components=comp))

        # The generative novelty hypothesis: likelihood identically 0 by
        # the symmetric construction (module docstring); prior + valence
        # only. Unlimited pool, price 0 (spec ledger). Novelty mass is
        # the LOCALIZED p_new|X when an active context exists (BUG-6;
        # spec E4 "per-context ledgers ... localize the novelty rate").
        out.append(Interpretation(
            kind="novelty",
            weight=(math.log(p_new_x)
                    + math.log(1.0 + abs(valence) / self._v0)),
            concept_id=None, track_id=None, via_fast_path=False,
            components={"p_new": p_new, "p_new_x": p_new_x, "n_x": n_x}))

        out.sort(key=lambda i: i.weight, reverse=True)
        return out, n_scored

    # -- component terms -----------------------------------------------

    def _priming(self, ctx, concept_id: int) -> float:
        """Fast-path priming log(crit(K->C)/q_C) (spec 3.1, 3.3).
        Round 5 R1 (ruling #11): crit(K->C) is the DERIVED membership
        criteriality -- the noisy-OR over the active context's
        aggregated relations involving C (ContextNode.derived_member_
        crit) -- replacing the M-3 rung-1 ladder read (ladders no
        longer carry membership). No aggregated relation involving C
        -> no priming term."""
        if ctx is None:
            return 0.0
        crit = ctx.derived_member_crit(concept_id)
        if crit is None:
            return 0.0
        return (math.log(crit)
                - math.log(self.background.q_C(concept_id)))

    def _count_delta(self, ctx, concept_id: int,
                     anchored_concept: dict[int, int]) -> float:
        """delta-w_count(r): the increment of the spec 4.3 ladder term
        for this token being the r-th instance of C in the snapshot,
        r = 1 + already-anchored instances of C. Counts beyond the top
        rung are unscored (open-world normalization, spec 4.3)."""
        if ctx is None:
            return 0.0
        ladder = ctx.member_ladders.get(concept_id)
        if not ladder:
            return 0.0
        n_anchored = sum(1 for c in anchored_concept.values()
                         if c == concept_id)
        r = 1 + n_anchored
        return (self._w_count(ladder, r) - self._w_count(ladder, r - 1))

    def _w_count(self, ladder, k: int) -> float:
        """Multiplicity-only ladder term (round 5 R1; ruling #11 demotes
        ladders from membership -- rung 1 never scores):
        w_mult(k) = sum_{2<=j<=k} log(theta_j/q_j)
                  + [k >= 1 and rung k+1 exists]
                        log((1-theta_{k+1})/(1-q_{k+1}))
        (spec 4.3), thetas from ladder rung criterialities, q_j from the
        base duplication ladder."""
        bg = self.background
        if k <= 0 or not ladder:
            return 0.0
        total = 0.0
        for j in range(2, min(k, len(ladder)) + 1):
            total += (math.log(ladder[j - 1].crit())
                      - math.log(bg.q_dup(j)))
        if k + 1 <= len(ladder):
            total += (math.log(1.0 - ladder[k].crit())
                      - math.log(1.0 - bg.q_dup(k + 1)))
        return total

    def _relation_terms(self, ctx, concept_id: int,
                        anchored_concept: dict[int, int],
                        relations: list[RelationObs]) -> float:
        """sum over anchored tokens h of w_rel(g, h) (spec 3.1, 4.3):
        each relation observation between this token and an anchored
        token scores its VALUE under the active context's pooled
        relation ValueEdge for (C, D, type) vs the relation-type base
        measure -- spec 4.1: "Value terms -> relation ValueEdges:
        pairwise distance/orientation values scored by their Student-t
        predictives against relation-type base measures". VALUE RATIO
        ONLY, provenance-mixed and bounded like G_e:

          w_rel = log[ w_e * St_e(x)/P0_rel(x) + (1 - w_e) ]

        R3-M2: the dormant round-1 code scored present_gain with a
        crit/q_f presence factor, but q_f(relation type) reads the
        PER-BOUND-TOKEN presence counter that sculpt_token never
        increments for relation names, so q_f(rel) ~ 1/T and every
        relation paid a spurious +log(crit*T) (~7.5 nats at T = 2000,
        x ~14 relations/token = +60..+150 per token, measured in
        tmp_r3_bug6_attrib.py) -- a unit mismatch, not a spec term.
        Relation PRESENCE likelihoods live at the context tier (4.1
        count ladders / q_C), not per token (M-2 unchanged).
        Relations with no edge are unexplained extras -- free (open
        world); expected-but-absent relations are context-level work
        (contexts.py), not per-token (M2)."""
        if ctx is None or not relations:
            return 0.0
        bg = self.background
        total = 0.0
        for rel in relations:
            if rel.i in anchored_concept:
                other = anchored_concept[rel.i]
            elif rel.j in anchored_concept:
                other = anchored_concept[rel.j]
            else:
                continue  # no anchored endpoint yet (IC-10)
            edge = (ctx.relation_edges.get((concept_id, other, rel.name))
                    or ctx.relation_edges.get((other, concept_id, rel.name)))
            if edge is None or edge.w_e < 0.5 or edge.ng is None:
                continue
            log_ratio = (edge.ng.logpdf(rel.value, bg.sigma_f(rel.name))
                         - bg.log_p0(rel.name))
            w_e = edge.w_e
            total += math.log(w_e * math.exp(log_ratio) + (1.0 - w_e))
        return total

    def _w_id(self, token: LearnerToken, track: Track) -> float:
        """w_id(g, t) = sum over shared value channels of
        log St(d; T_t) - log St(d; B_delta) (spec 3.1; IC-6: ALL
        value-carrying types shared by token and last observation, no
        privileged position channel). T_t = the track's asserted
        transform predictive for the channel; persistence when none --
        the delta birth row founded on the identity delta,
        NG(0, 1, 1, 2*sigma_f^2) (M4, no new constants). B_delta =
        Uniform(2*R_f) (spec E1)."""
        bg = self.background
        total = 0.0
        for ftype, (present, value) in token.features.items():
            if not present or value is None:
                continue
            last = track.last_features.get(ftype)
            if last is None or not last[0] or last[1] is None:
                continue
            d = value - last[1]
            sigma_d = math.sqrt(2.0) * bg.sigma_f(ftype)
            asserted = track.asserted_transforms.get(ftype)
            ng = asserted.channels.get(ftype) if asserted is not None else None
            if ng is None:
                ng = NGSummary(mu=0.0, kappa=1.0, alpha=1.0,
                               beta=2.0 * bg.sigma_f(ftype) ** 2)
            total += ng.logpdf(d, sigma_d) - bg.log_p0_delta(ftype)
        return total
