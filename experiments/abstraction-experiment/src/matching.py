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

HIERARCHY EXTENSION (Stage C, IMPL-4; AMD 4.1, 5.1, 9.1 item 5; arch
Section 2 step 3): when hierarchy structure exists (any live concept
carries a parent_link or child_ids), the candidate scan becomes
roots-plus-parents with bound-and-verify DESCENT -- a parent's children
are scored only when parent score + descent bound could still matter
(the bound is Hierarchy.descent_bound when IMPL-1's hierarchy.py is
landed; the staged fallback is +inf = always descend, trivially
admissible -- FILL-23; sublinearity is NOT under test, IC-5 carried).
Scores read EFFECTIVE structure and factorize exactly per AMD 4.1:
LLR(child) = LLR(parent) + sum over the child's override channels of
[term_child - term_parent]; one parent evaluation is shared by all
siblings. Per surviving parent the reserved side gains the FRESH-CHILD
rung (AMD 5.1): w = log p_new_P + LLR(P; g) + log(1 + |v|/v0); a
fresh_child interpretation NEVER commits at token grain (AMD 5.2 --
learner.py routes it to the kind). Co-activation pair admissibility
(AMD 3/3.1, SM-8) is computed here from the same ranked list. With no
hierarchy structure the flat scan below runs byte-identically.

ASCII only. Python 3.10. Learner side: imports nothing from gyms/,
gym_api, harness, or analysis.
"""

from __future__ import annotations

import heapq
import math
from typing import Any, Optional

from .edges import NGSummary, absent_term, present_gain
from .interfaces import (
    FeatureMap,
    Interpretation,
    LearnerToken,
    RelationObs,
    Track,
)


# =========================================================================
# Hierarchy walk helpers (AMD 4.1; contract fields of interfaces
# Section 7: parent_link / child_ids -- getattr-guarded so the module
# works against the carried graph.py until IMPL-1 lands the fields)
# =========================================================================


def parent_id_of(ontology, concept_id: int) -> Optional[int]:
    """Resolved parent id of a concept, or None for roots. A parent
    link that resolves to the node ITSELF (a merge aliased the parent
    into the child before re-accounting re-points the link, AMD 7.3 /
    SM-14 territory) reads as root -- the walk must never cycle."""
    rid = ontology.resolve(concept_id)
    c = ontology.concepts.get(rid)
    link = getattr(c, "parent_link", None) if c is not None else None
    if link is None:
        return None
    pid = ontology.resolve(link.parent_id)
    if pid == rid:
        return None
    return pid


def ancestors_of(ontology, concept_id: int) -> list[int]:
    """Resolved ancestor chain, nearest first; cycle-guarded."""
    out: list[int] = []
    seen = {ontology.resolve(concept_id)}
    pid = parent_id_of(ontology, concept_id)
    while pid is not None and pid not in seen:
        out.append(pid)
        seen.add(pid)
        pid = parent_id_of(ontology, pid)
    return out


def is_ancestor_pair(ontology, a_id: int, b_id: int) -> bool:
    """AMD 3.1 admissibility input: ancestor pairs are EXCLUDED from
    the peer sameness test (their evidence bases overlap); they route
    to the dissolution monitor / placement machinery."""
    a = ontology.resolve(a_id)
    b = ontology.resolve(b_id)
    return a in ancestors_of(ontology, b) or b in ancestors_of(ontology, a)


def live_children_of(ontology, concept_id: int) -> list[int]:
    """Resolved live children still parented at concept_id."""
    rid = ontology.resolve(concept_id)
    c = ontology.concepts.get(rid)
    ids = getattr(c, "child_ids", None) if c is not None else None
    if not ids:
        return []
    out: list[int] = []
    for k in ids:
        rk = ontology.resolve(k)
        node = ontology.concepts.get(rk)
        if node is None or node.alias_of is not None or rk == rid:
            continue
        if parent_id_of(ontology, rk) == rid and rk not in out:
            out.append(rk)
    return out


def effective_active_edges(ontology, concept_id: int
                           ) -> dict[str, tuple[int, Any]]:
    """channel -> (holder_id, edge): the node's OWN active edges plus,
    for every channel it does not actively hold, the NEAREST ancestor's
    active edge (AMD 4.1 resolution order; an override SHADOWS the
    ancestor edge). INACTIVE (w_e < 1/2) edges are non-edges for
    resolution, per spec 3.1's inactive-as-non-edge semantics applied
    to the inheritance walk (FILL-22)."""
    out: dict[str, tuple[int, Any]] = {}
    rid = ontology.resolve(concept_id)
    for nid in [rid] + ancestors_of(ontology, rid):
        node = ontology.concepts.get(nid)
        if node is None:
            continue
        for ftype, edge in node.feature_edges.items():
            if ftype not in out and edge.w_e >= 0.5:
                out[ftype] = (nid, edge)
    return out


def coactivation_pair(ontology, interps: list[Interpretation],
                      nov_w: float
                      ) -> Optional[tuple[int, int, bool]]:
    """AMD 3 co-activation event read off the ranked interpretation
    list: winner and runner-up BOTH individually outscore the reserved
    novelty hypothesis (the flat reserved rung nov_w -- FILL-24, the
    zero-delta reading shared with the confusion machinery). Top two
    distinct concepts ONLY (SM-8 bounds the spawn rate). Returns
    (winner_id, runner_up_id, is_ancestor_pair) or None; ancestor
    pairs are the caller's cue to route to the dissolution monitor
    (AMD 3.1), never a peer monitor."""
    ranked: list[int] = []
    seen: set[int] = set()
    for it in interps:  # already sorted by descending weight
        if it.kind not in ("concept", "track") or it.concept_id is None:
            continue
        if it.weight <= nov_w:
            continue
        rid = ontology.resolve(it.concept_id)
        if rid in seen:
            continue
        seen.add(rid)
        ranked.append(rid)
        if len(ranked) == 2:
            break
    if len(ranked) < 2:
        return None
    a, b = ranked
    return (a, b, is_ancestor_pair(ontology, a, b))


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
        self._hierarchy: Optional[Any] = None          # Stage C plumbing
        self._hier_enabled: bool = True                # b-flat twin gate
        # REM-5(b) per-tick derived-membership cache (wave-1 D-4):
        # ContextNode.derived_member_crit iterates ALL of the active
        # context's relation edges per candidate scored (measured 14% of
        # OW b-flat wall time); the noisy-OR products for every member
        # are computed once per tick here instead. Value-identical: the
        # per-concept factor sequence is the same subsequence of the
        # same dict-ordered edge iteration, and relation edges are only
        # sculpted AFTER the scan phase (tick steps 5-6), never during
        # it. None = no active context (priming term 0, carried).
        self._prime_crit: Optional[dict[int, float]] = None

    # -- private plumbing (M1): learner-side per-tick state ------------

    def _set_active_context(self, context_id: Optional[int]) -> None:
        """Learner sets the committed context each tick; consumed by the
        priming term, count-ladder deltas, and relation terms."""
        self._active_context_id = context_id
        self._prime_crit = None
        if context_id is None:
            return
        ctx = self.ontology.contexts.get(context_id)
        if ctx is None:
            return
        prod: dict[int, float] = {}
        for (ca, cb, _rt), agg in ctx.relation_edges.items():
            if agg.w_e < 0.5:
                continue
            f = max(1.0 - agg.presence.crit(), 1e-12)
            endpoints = (ca,) if ca == cb else (ca, cb)
            for cid in endpoints:
                prod[cid] = prod.get(cid, 1.0) * f
        self._prime_crit = {
            cid: min(max(1.0 - p, 1e-12), 1.0 - 1e-12)
            for cid, p in prod.items()}

    def _set_v0(self, v0: float) -> None:
        """Valence unit from LearnerConfig (IC-7)."""
        self._v0 = v0

    def _set_hierarchy(self, hierarchy: Optional[Any]) -> None:
        """IMPL-1's Hierarchy instance when landed (descent_bound
        consumer); None keeps the staged +inf fallback (FILL-23)."""
        self._hierarchy = hierarchy

    def _set_hier_enabled(self, enabled: bool) -> None:
        """KPI W9 b-flat ablation twin: False pins the flat scan even
        if hierarchy structure were present (learner sets this from
        LearnerConfig.mode)."""
        self._hier_enabled = enabled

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

    # -- effective-structure scoring (AMD 4.1; Stage C) ----------------

    def _llr_over_active(self, active: list[tuple[str, Any]],
                         features: FeatureMap,
                         weights: dict[str, float]) -> float:
        """The spec 3.1 LLR over an explicit ACTIVE edge list -- the
        same math as llr(), applied to an effective edge set (own +
        nearest-ancestor holders, AMD 4.1). llr() itself is untouched
        so the flat path stays byte-identical."""
        bg = self.background
        present = {f: v for f, (p, v) in features.items() if p}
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

    def effective_llr(self, concept_id: int, features: FeatureMap,
                      weights: dict[str, float]) -> float:
        """LLR through effective structure: the node's own active edges
        plus inherited holders (AMD 4.1). For roots this equals llr()
        exactly."""
        eff = effective_active_edges(self.ontology, concept_id)
        active = [(f, e) for f, (_hid, e) in eff.items()]
        return self._llr_over_active(active, features, weights)

    def _child_llr_delta(self, child: Any,
                         parent_eff: dict[str, tuple[int, Any]],
                         features: FeatureMap,
                         weights: dict[str, float]) -> float:
        """AMD 4.1 factorization: LLR(child) - LLR(parent) = sum over
        the child's OWN active (override) channels c of
        [term_child(c) - term_parent(c)], with term_parent(c) = 0 when
        no ancestor actively holds c. The SUBTRACTION FORM is the
        invariant (the child's override REPLACES the parent's term on
        that channel); one parent evaluation is shared by all siblings.
        Co-absence weights are computed against each side's own
        effective absent set (the parent evaluation is shared, so
        inherited channels keep the parent's terms verbatim -- the
        draft's stated sharing)."""
        bg = self.background
        present = {f: v for f, (p, v) in features.items() if p}
        own = [(f, e) for f, e in child.feature_edges.items()
               if e.w_e >= 0.5]
        child_channels = set(parent_eff) | {f for f, _ in own}
        child_absent = [f for f in child_channels if f not in present]
        parent_absent = [f for f in parent_eff if f not in present]
        total = 0.0
        for ftype, edge in own:
            if ftype in present:
                gain = present_gain(edge, present[ftype], bg.q_f(ftype),
                                    bg.log_p0(ftype), bg.sigma_f(ftype))
                t_child = weights.get(ftype, 1.0) * gain
            else:
                co_absent = [g for g in child_absent if g != ftype]
                t_child = (bg.co_absence_weight(ftype, co_absent)
                           * absent_term(edge, bg.q_f(ftype)))
            holder = parent_eff.get(ftype)
            if holder is None:
                t_parent = 0.0
            else:
                _hid, pedge = holder
                if ftype in present:
                    pgain = present_gain(pedge, present[ftype],
                                         bg.q_f(ftype), bg.log_p0(ftype),
                                         bg.sigma_f(ftype))
                    t_parent = weights.get(ftype, 1.0) * pgain
                else:
                    co_absent = [g for g in parent_absent if g != ftype]
                    t_parent = (bg.co_absence_weight(ftype, co_absent)
                                * absent_term(pedge, bg.q_f(ftype)))
            total += t_child - t_parent
        return total

    def _descent_bound(self, parent_id: int) -> float:
        """B_P (AMD 9.1 item 5) via IMPL-1's Hierarchy when landed;
        staged fallback +inf = always descend (trivially admissible;
        FILL-23 -- sublinearity is not under test, IC-5 carried)."""
        h = self._hierarchy
        if h is not None and hasattr(h, "descent_bound"):
            return h.descent_bound(parent_id)
        return float("inf")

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

        # Stage C: hierarchy structure present and enabled? (Flat
        # ontologies -- and the b-flat twin -- take the carried scan
        # below, byte-identically.)
        hier_active = self._hier_enabled and any(
            getattr(c, "parent_link", None) is not None
            or getattr(c, "child_ids", None)
            for c in onto.live_concepts())

        # Effective-LLR memo (AMD 4.1): one parent evaluation shared by
        # all siblings; children cost only their override deltas.
        eff_llr_memo: dict[int, float] = {}
        eff_edges_memo: dict[int, dict[str, tuple[int, Any]]] = {}

        def eff_edges_of(rid: int) -> dict[str, tuple[int, Any]]:
            if rid not in eff_edges_memo:
                eff_edges_memo[rid] = effective_active_edges(onto, rid)
            return eff_edges_memo[rid]

        def eff_llr(rid: int) -> float:
            # Iterative over the (cycle-guarded) ancestor chain, so an
            # alias loop mid-re-accounting can never recurse.
            if rid in eff_llr_memo:
                return eff_llr_memo[rid]
            chain = [rid] + ancestors_of(onto, rid)  # nearest-first
            i = len(chain) - 1
            top = chain[i]
            if top in eff_llr_memo:
                val = eff_llr_memo[top]
            else:
                node = onto.concepts.get(top)
                val = 0.0 if node is None else self._llr_over_active(
                    [(f, e) for f, e in node.feature_edges.items()
                     if e.w_e >= 0.5],
                    token.features, weights)
                eff_llr_memo[top] = val
            while i > 0:
                i -= 1
                nid = chain[i]
                if nid in eff_llr_memo:
                    val = eff_llr_memo[nid]
                    continue
                node = onto.concepts.get(nid)
                if node is not None:
                    val = val + self._child_llr_delta(
                        node, eff_edges_of(chain[i + 1]),
                        token.features, weights)
                eff_llr_memo[nid] = val
            return eff_llr_memo[rid]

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
            if hier_active:
                comp["llr"] = eff_llr(rid)
            else:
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
            note_weight(weight)
            return interp

        # Running top-two over scored CONCEPT interpretations (distinct
        # resolved ids by construction: scored is keyed by rid). The
        # descent prune compares against best_two[1]: it only ever
        # GROWS as more candidates are scored, so a prune decided
        # against the running second is decided against a lower bound
        # of the final second -- conservative, always sound.
        best_two = [float("-inf"), float("-inf")]

        def note_weight(w: float) -> None:
            if w > best_two[0]:
                best_two[1] = best_two[0]
                best_two[0] = w
            elif w > best_two[1]:
                best_two[1] = w

        # Fast-path candidates first (spec 3.3: proposed, never
        # filtering; their exact scores are computed like any other) ...
        for cid in fast_path_concepts:
            score_concept(cid, True)
        if not hier_active:
            # ... then the reference full scan (IC-5): the slow path
            # ALWAYS runs; exactness admits no exception (spec 3.3/3.4).
            for concept in onto.live_concepts():
                score_concept(concept.concept_id, False)
        else:
            # Hierarchy scan (arch Section 2 step 3; AMD 9.1 item 5):
            # roots + parents, DESCENDING into a parent's children only
            # when the descent bound could still place a descendant at
            # winner or runner-up grain (runner-up fidelity is
            # load-bearing: co-activation reads it, so the prune
            # compares against the SECOND-best, not the best). Track
            # concepts are scored on demand below regardless.
            #
            # REM-5(a): a descendant's FULL weight is prior + priming +
            # LLR + count + relations; B_P bounds only the LLR gain, so
            # the prune adds a per-scan HEADROOM cap over the non-LLR
            # components of any descent-reached candidate:
            #   priming   = 0 exactly (descent candidates are scored
            #               via_fast=False; fast-path candidates were
            #               already scored exactly above);
            #   prior    <= log(1 - p_new_scan): both prior forms are
            #               log[(1-p_new)*share] with share <= 1 (the
            #               z_g guard globally; a_loc <= n~_X and
            #               pi <= 1 locally);
            #   count    <= max ladder-rung delta of the ACTIVE
            #               context (exact per-scan maximum; 0 with no
            #               context or no ladders);
            #   relations<= sum over this token's anchored-endpoint
            #               relations of max(0, log(St_peak/P0)) (St
            #               peak <= 0.3989/sigma by the beta floor).
            # A pruned parent's FRESH-CHILD rung (log p_new_P +
            # LLR(P) + valence term) is covered by the same bound via
            # max(., val_term): log p_new_P <= 0. Everything the ranked
            # list's consumers read deeper than rank 2 (runner-up with
            # a distinct id, confusion pairs, best non-track binding
            # option) is preserved because scored is keyed by resolved
            # id: pruned candidates sit strictly below the second-best
            # DISTINCT-id concept weight.
            p_new_eff = min(p_new_x, 1.0 - 1e-12)
            prior_cap = math.log(1.0 - p_new_eff)
            count_ub = 0.0
            if ctx is not None:
                for ladder in ctx.member_ladders.values():
                    if not ladder:
                        continue
                    for r in range(1, len(ladder) + 2):
                        d = (self._w_count(ladder, r)
                             - self._w_count(ladder, r - 1))
                        if d > count_ub:
                            count_ub = d
            rel_ub = 0.0
            bg = self.background
            for rel in relations:
                if rel.i in anchored_concept or rel.j in anchored_concept:
                    try:
                        lm = (math.log(0.3989 / bg.sigma_f(rel.name))
                              - bg.log_p0(rel.name))
                    except KeyError:
                        continue
                    if lm > 0.0:
                        rel_ub += lm
            val_term = math.log(1.0 + abs(valence) / self._v0)
            headroom = max(prior_cap + count_ub + rel_ub, val_term)

            frontier: list[tuple[float, int]] = []
            for concept in onto.live_concepts():
                rid = concept.concept_id
                if getattr(concept, "parent_link", None) is not None:
                    continue  # reached only by descent
                it = score_concept(rid, False)
                if it is not None and live_children_of(onto, rid):
                    heapq.heappush(frontier, (-it.weight, rid))
            while frontier:
                _negw, pid = heapq.heappop(frontier)
                p_it = scored.get(pid)
                if p_it is None:
                    continue
                bound = self._descent_bound(pid)
                if (p_it.components["llr"] + bound + headroom
                        < best_two[1]):
                    continue  # no descendant (nor its fresh-child
                    # rung) can reach the top two
                for kid in live_children_of(onto, pid):
                    it = score_concept(kid, False)
                    if it is not None and live_children_of(onto, kid):
                        heapq.heappush(frontier, (-it.weight, kid))

        out: list[Interpretation] = [i for i in scored.values()]

        # FRESH-CHILD rungs (AMD 5.1 / DECISION 7-8): one reserved
        # interpretation per surviving parent, w = log p_new_P +
        # LLR(P; g) + log(1 + |v|/v0). p_new_P is the per-parent
        # localized novelty mass (LocalizedNovelty, IMPL-1) with the
        # enclosing scope as the young/staged fallback (AMD 5.1).
        # Inserted AFTER the concept interpretations so an exact tie
        # with P resolves to P under the stable sort (ties never write
        # into a child, AMD 5.2 rule 3).
        if hier_active:
            p_new_under = getattr(ledger, "p_new_under", None)
            for rid in sorted(scored):
                if scored[rid].kind != "concept":
                    continue
                if not live_children_of(onto, rid):
                    continue
                if callable(p_new_under):
                    p_new_p = p_new_under(rid)
                else:
                    p_new_p = p_new_x  # enclosing scope (AMD 5.1)
                out.append(Interpretation(
                    kind="fresh_child",
                    weight=(math.log(p_new_p) + eff_llr(rid)
                            + math.log(1.0 + abs(valence) / self._v0)),
                    concept_id=None, track_id=None, via_fast_path=False,
                    parent_id=rid,
                    components={"p_new_P": p_new_p,
                                "llr": eff_llr_memo.get(rid, 0.0)}))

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
        # REM-5(b): per-tick cache of the noisy-OR (see __init__);
        # falls back to the node method if the cache was not primed
        # for this context (e.g. direct calls outside the tick loop).
        if (self._prime_crit is not None
                and ctx.context_id == self._active_context_id):
            crit = self._prime_crit.get(concept_id)
        else:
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


# =========================================================================
# Self-test (Stage C, IMPL-4): factorization identity, fresh-child rung,
# co-activation admissibility, and the documents' worked numbers (AMD 4.2
# attendance-gap counterexample; SMD 2.6/7.1-7.2 equivalence clock and
# the opposite-rotation guard case, arithmetic reproduced).
# =========================================================================

if __name__ == "__main__":
    import sys

    from .background import Background
    from .edges import BetaCount, ValueEdge
    from .graph import Concept, Ontology
    from .interfaces import ExtractorSpec, InheritanceLink, RelationSpec

    def check(name, cond):
        status = "ok" if cond else "FAIL"
        print("  [%s] %s" % (status, name))
        return cond

    ok = True
    print("matching.py self-test")

    # ---- build a 1-parent 2-child hierarchy --------------------------
    exts = [ExtractorSpec("f_shared", 0.0, 10.0, 0.2),
            ExtractorSpec("f_over", 0.0, 10.0, 0.2),
            ExtractorSpec("f_extra", 0.0, 10.0, 0.2)]
    bg = Background(exts, [])
    for _ in range(20):
        bg.sculpt_token(["f_shared", "f_over"])
    onto = Ontology()

    def mk_edge(mu):
        return ValueEdge(presence=BetaCount(a=8.0, b=2.0),
                         ng=NGSummary(mu=mu, kappa=6.0, alpha=3.0,
                                      beta=3.0 * 0.2 ** 2 * 3.0),
                         w_e=0.9)

    p_id, a_id, b_id = (onto.new_concept_id(), onto.new_concept_id(),
                        onto.new_concept_id())
    P = Concept(concept_id=p_id)
    P.feature_edges["f_shared"] = mk_edge(5.0)
    A = Concept(concept_id=a_id)
    A.feature_edges["f_over"] = mk_edge(2.0)
    B = Concept(concept_id=b_id)
    B.feature_edges["f_over"] = mk_edge(8.0)
    for child in (A, B):
        child.parent_link = InheritanceLink(parent_id=p_id,
                                            created_by="fresh_child")
    P.child_ids = [a_id, b_id]
    P.parent_link = None
    P.kind_records = []
    for c in (P, A, B):
        onto.concepts[c.concept_id] = c
    for cid in (p_id, a_id, b_id):
        onto.concept_ledger.on_created(cid)
        # Mature attendance so the tempered priors, not the novelty
        # mass, decide the concept ordering (the AMD 4.2 regime).
        for _ in range(30):
            onto.concept_ledger.on_first_binding(cid, None)

    m = Matcher(onto, bg)
    tok = LearnerToken(features={"f_shared": (True, 5.05),
                                 "f_over": (True, 2.02)})
    weights = bg.token_weights(["f_shared", "f_over"])

    # 1. AMD 4.1 factorization identity (all-present token: exact).
    direct_a = m.effective_llr(a_id, tok.features, weights)
    fact_a = (m.effective_llr(p_id, tok.features, weights)
              + m._child_llr_delta(A, effective_active_edges(onto, p_id),
                                   tok.features, weights))
    ok &= check("factorization LLR(child) = LLR(parent) + override delta"
                " (|%.2e|)" % (direct_a - fact_a),
                abs(direct_a - fact_a) < 1e-9)
    # ... and the walk resolves inheritance: A reads f_shared through P.
    eff_a = effective_active_edges(onto, a_id)
    ok &= check("effective edges: child inherits f_shared from P, "
                "overrides f_over",
                eff_a["f_shared"][0] == p_id and eff_a["f_over"][0] == a_id)

    # 2. Hierarchy scan end-to-end + fresh-child rung (AMD 5.1).
    interps, n_scored = m.interpretations(tok, weights, [], [], [], [], 0.0)
    fresh = [i for i in interps if i.kind == "fresh_child"]
    p_new = onto.concept_ledger.p_new()
    ok &= check("scan scored all three nodes (staged +inf bound)",
                n_scored == 3)
    ok &= check("exactly one fresh-child rung (P is the only parent)",
                len(fresh) == 1 and fresh[0].parent_id == p_id)
    want_w = (math.log(p_new) + m.effective_llr(p_id, tok.features, weights)
              + math.log(1.0))
    ok &= check("fresh-child weight = log p_new_P + LLR(P;g) + valence",
                abs(fresh[0].weight - want_w) < 1e-9)
    winner = interps[0]
    ok &= check("argmax lands at child A on the A-like token",
                winner.kind == "concept" and winner.concept_id == a_id)

    # 3. Co-activation admissibility (AMD 3.1 / SM-8).
    nov_w = next(i.weight for i in interps if i.kind == "novelty")
    pair = coactivation_pair(onto, interps, nov_w - 1e-9)
    ok &= check("co-activation pair is top-two-only", pair is not None)
    if pair is not None:
        pa, pb, anc = pair
        ok &= check("ancestor pair correctly flagged (routes to "
                    "dissolution monitor): %s" % (anc,),
                    anc == is_ancestor_pair(onto, pa, pb))
    ok &= check("is_ancestor_pair(P, A) is True",
                is_ancestor_pair(onto, p_id, a_id))
    ok &= check("is_ancestor_pair(A, B) is False (siblings)",
                not is_ancestor_pair(onto, a_id, b_id))

    # 4. AMD 4.2 worked counterexample arithmetic (DECISION 22): the
    # tempered-prior gap of mature children (a~ = 100) over a newborn
    # parent (a~ ~ 1) is Delta_max = log(101/2) ~ 3.9 nats -- the
    # bootstrap trap the MOD-1 apportionment (acquisition.py) closes.
    ok &= check("Delta_max = log(101/2) ~ 3.92 nats (AMD 4.2)",
                abs(math.log(101.0 / 2.0) - 3.9220) < 5e-4)

    # 5. SMD worked numbers (the clocks my nomination feed relies on;
    # wealth machinery itself is IMPL-3's). Gaussian-case figures.
    #   True duplicates (SMD 7.1): mu_A=0.138, mu_B=0.141, s=0.08,
    #   truth=0.14 -> negligible drift, band ~0.030, margins ~+1.80,
    #   equivalence clock t* ~ 27 (~30 with dedup grain), guards 4-6.
    s = 0.08
    dmu = 0.141 - 0.138
    e_d = (dmu / s ** 2) * (0.14 - 0.1395)
    sd_d = dmu / s
    band = 0.798 * sd_d
    margin = (-math.log(math.sqrt(2 * math.pi) * s)
              - 0.5 * (1.0 + ((0.14 - 0.1395) / s) ** 2)) - math.log(0.5)
    ok &= check("duplicates: E[d] ~ +0.0002 (%.4f)" % e_d,
                abs(e_d - 0.000234) < 1e-4)
    ok &= check("duplicates: sd[d] = 0.0375, band ~ 0.030",
                abs(sd_d - 0.0375) < 1e-6 and abs(band - 0.030) < 1e-3)
    ok &= check("duplicates: margins ~ +1.80 nats/event (%.2f)" % margin,
                abs(margin - 1.80) < 0.01)
    g_eq = 0.798 ** 2 / 2.0

    def crossing_time(rate):
        t = 1.0
        for _ in range(200):
            t = (6.91 + 0.5 * math.log(t)) / rate  # boundary + mixture
        return t

    t_star = crossing_time(g_eq)
    t_guard = crossing_time(margin)
    ok &= check("equivalence clock t* ~ 27 events/stream (%.1f; ~30 "
                "dedup events in world terms, SMD 2.7)" % t_star,
                25.0 <= t_star <= 30.0)
    ok &= check("guard wealths clear in ~4-6 events (%.1f)" % t_guard,
                4.0 <= t_guard <= 6.0)
    #   Opposite rotation (SMD 7.2 / notes-math 4.4, the clockwise vs
    #   counterclockwise MUST-NOT-merge case): +0.14 vs -0.14 at
    #   s=0.08 -> drift +6.1 >= band (W_plus stalls: null true), guard
    #   margin ~ -3.8 nats/event kills B's challenge in ~2 events.
    e_d_rot = (0.28 / s ** 2) * 0.14
    sd_rot = 0.28 / s
    rho = e_d_rot / sd_rot
    ok &= check("rotation: E[d] ~ +6.1 nats/event (%.2f), sd 3.5"
                % e_d_rot,
                abs(e_d_rot - 6.125) < 1e-6 and abs(sd_rot - 3.5) < 1e-9)
    ok &= check("rotation: standardized drift %.2f >= 0.798 -> "
                "directional null TRUE, consolidation stalls" % rho,
                rho >= 0.798)
    m_b = ((-math.log(math.sqrt(2 * math.pi) * s) - 0.5 * 3.5 ** 2)
           - math.log(0.5))
    ok &= check("rotation: guard margin ~ -3.8 nats/event (%.2f), "
                "challenge dead in ~2 events" % m_b,
                abs(m_b + 3.8) < 0.05 and 6.91 / -m_b < 2.0)
    g_d = (rho - 0.798) ** 2 / 2.0
    t_dist = crossing_time(g_d)
    ok &= check("rotation: distinctness clock ~20-25 events (%.1f; "
                "mixture-only figure)" % t_dist,
                15.0 <= t_dist <= 25.0)

    print("matching.py self-test: %s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
