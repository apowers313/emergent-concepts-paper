"""contexts: the context-level argmax and the context identity monitor
(spec Section 4; arch module contexts.py; interfaces Section 11).

Same machinery one level up (spec 4.1): at snapshot close the "token" is
the set of matched concept instances with their measured pairwise
relations; the candidates are Contexts; the "features" are memberships
(count ladders, spec 4.3) and relations (pooled relation ValueEdges,
presence AND value).

Ruling #11 (contexts aggregate Relationship nodes only; membership is
DERIVED, never a direct Concept-Context membership edge): the
member_ladders of ContextNode are read here as the Beta criteriality
living on the Context-to-Relationship aggregation -- rung j is "a j-th
instance is present given j-1 are" (spec 4.3) -- and the match includes
relation presence AND value, exactly as the ruling requires. Ruling #10
(contexts re-match as themselves): K_act is scored as an ordinary
candidate; "keep K_act" is simply the argmax retaining it.

The context identity monitor (spec 4.2) is the same e-process species as
monitors.py's IdentityMonitor; the increment MATH (challenger-mixture
scoring per spec 6.1) is owned by the caller and the monitors module --
ContextMonitor here is the accumulation hook: per-tenure deduplicated
wealth (IC-11: dedup key = (event kind, type) per tenure) against the
declared boundary B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0))
(spec 6.2), alpha_s0 spent per CONTEXT TENURE.

Implementation choices recorded as IC-19 in implementation-choices.md.

ASCII only. Python 3.10. Learner-side: never imports gym_api, gyms/,
harness, or analysis.
"""

from __future__ import annotations

import math
from typing import Optional

from .interfaces import LearnerConfig, RelationObs, Verdict


def _edge_terms():
    """Lazy import of the single-source scoring terms (spec 3.1) from
    edges.py; lazy so src.contexts imports during staged builds before
    edges.py exists (IC-19f)."""
    from .edges import absent_term, present_gain

    return present_gain, absent_term


def _theta(rung) -> float:
    """Smoothed hazard of a ladder rung: crit = a/(a+b), counts include
    the innate Beta(1,1) (spec 4.3). Computed from fields so any
    BetaCount-shaped object scores identically."""
    return rung.a / (rung.a + rung.b)


class ContextMatcher:
    """Context-level argmax (spec 4.1): membership count-ladder terms,
    pooled relation LLRs, transition term from the previous context's
    smoothed successor distribution, per-context ledger priors, nu_K."""

    def __init__(self, ontology, background) -> None:
        self.ontology = ontology
        self.background = background
        # v0 per IC-7 default; learner.py may overwrite this attribute
        # from its LearnerConfig (IC-19d).
        self.v0 = LearnerConfig().v0

    # -- score pieces ----------------------------------------------------

    def _member_counts(
        self, verdicts: list[Verdict]
    ) -> tuple[dict[int, int], dict[int, int]]:
        """(concept_id -> multiplicity k_C, token_idx -> concept_id),
        aliases resolved, tokens without a concept skipped."""
        counts: dict[int, int] = {}
        tok2c: dict[int, int] = {}
        for v in verdicts:
            cid = v.interpretation.concept_id
            if cid is None:
                continue
            cid = self.ontology.resolve(cid)
            tok2c[v.token_idx] = cid
            counts[cid] = counts.get(cid, 0) + 1
        return counts, tok2c

    def _observed_relations(
        self, relations: list[RelationObs], tok2c: dict[int, int]
    ) -> dict[tuple[int, int, str], list[float]]:
        """Group measured relations by canonical pooled key
        (min(ca,cb), max(ca,cb), relation_type) -- same-concept pairs
        pool automatically (spec 4.3 POOLED RELATIONS)."""
        obs: dict[tuple[int, int, str], list[float]] = {}
        for r in relations:
            ca = tok2c.get(r.i)
            cb = tok2c.get(r.j)
            if ca is None or cb is None:
                continue
            key = (min(ca, cb), max(ca, cb), r.name)
            obs.setdefault(key, []).append(r.value)
        return obs

    def _w_count(self, context, cid: int, k: int) -> float:
        """Count-ladder term, spec 4.3 verbatim:
        w_count(k) = sum_{j<=k} log(theta_j/q_j)
                   + [rung k+1 exists] * log((1-theta_{k+1})/(1-q_{k+1}))
        Counts beyond the top rung are unscored (open-world, declared).
        Base rates: rung 1 against the per-concept snapshot background
        q_C (the spec 4.1 substitution q_f -> q_C); rungs j >= 2 against
        the global base duplication ladder q_j (IC-19a)."""
        ladder = context.member_ladders.get(cid, [])
        if not ladder:
            return 0.0  # no aggregation structure: unscored (open world)
        total = 0.0
        for j in range(1, min(k, len(ladder)) + 1):
            qj = self._q_rung(cid, j)
            total += math.log(_theta(ladder[j - 1]) / qj)
        if k < len(ladder):  # rung k+1 exists (k = 0 gives the absent term)
            qj = self._q_rung(cid, k + 1)
            total += math.log((1.0 - _theta(ladder[k])) / (1.0 - qj))
        return total

    def _q_rung(self, cid: int, j: int) -> float:
        if j == 1:
            return self.background.q_C(cid)
        return self.background.q_dup(j)

    def _relation_terms(
        self,
        context,
        obs_rel: dict[tuple[int, int, str], list[float]],
        counts: dict[int, int],
    ) -> float:
        """Pooled relation LLRs: presence AND value (ruling #11).
        Present: every pooled measured value scores the spec 3.1 present
        gain on the context's relation ValueEdge. Expected-but-absent
        (both endpoint concepts present, relation unmeasured): the exact
        absent term. An endpoint concept absent from the scene leaves the
        edge unscorable -- occlusion degrades through the count ladder,
        never disqualifies (spec 4.1). Measured relations with no edge
        are free extras (open world; the escape locus acquires them)."""
        present_gain, absent_term = _edge_terms()
        bg = self.background
        total = 0.0
        for key, edge in context.relation_edges.items():
            if edge.w_e < 0.5:
                continue  # inactive edges are non-edges (spec 3.1)
            ca, cb, rtype = key
            q_r = bg.q_f(rtype)
            values = obs_rel.get(key)
            if values:
                lp0 = bg.log_p0(rtype)
                sig = bg.sigma_f(rtype)
                for x in values:
                    total += present_gain(edge, x, q_r, lp0, sig)
            elif counts.get(ca, 0) > 0 and counts.get(cb, 0) > 0:
                total += absent_term(edge, q_r)
        return total

    def _transition_terms(
        self, previous_context: Optional[int], previous_action: Optional[str]
    ) -> tuple[dict[int, float], float]:
        """The SINGLE smoothed successor distribution of spec 4.1 with
        escape mass: P_trans(K) = a_(act,K) / (sum a + 1) over the
        previous context's successor edges for this action (Beta counts
        include the innate (1,1)); the one unit of escape mass prices
        every successor WITHOUT an edge -- incumbent or nu_K alike, so
        H_new is never charged a term incumbents are not (IC-19b).
        Returns ({successor_id: log P}, escape log P). No predecessor or
        no edges for this action -> ({}, 0.0): no structure, no term."""
        if previous_context is None:
            return {}, 0.0
        prev_id = self.ontology.resolve(previous_context)
        prev = self.ontology.contexts.get(prev_id)
        if prev is None:
            return {}, 0.0
        masses = {
            succ: bc.a
            for (act, succ), bc in prev.successors.items()
            if act == previous_action
        }
        if not masses:
            return {}, 0.0
        total = sum(masses.values()) + 1.0  # one unit of escape mass
        terms = {succ: math.log(a / total) for succ, a in masses.items()}
        return terms, math.log(1.0 / total)

    def _prior(self, context_id: int, p_new_prev: float) -> float:
        """log[(1 - p_new|prev) * (a~_K + 1)/Z_K] (spec 4.1), computed
        from the public ledger prior_weight (which uses the GLOBAL
        p_new, spec 3.1) by exchanging the (1 - p_new) factor for the
        hierarchically smoothed one (IC-19c)."""
        ledger = self.ontology.context_ledger
        base = ledger.prior_weight(context_id)
        return base - math.log(1.0 - ledger.p_new()) + math.log(1.0 - p_new_prev)

    # -- the argmax ------------------------------------------------------

    def argmax_context(
        self,
        verdicts: list[Verdict],
        relations: list[RelationObs],
        previous_context: Optional[int],
        previous_action: Optional[str],
        valence: float,
    ) -> tuple[Optional[int], float, float, int]:
        """Returns (winning context id or None if nu_K won, winning
        score, novelty score, n_candidates_scored) (spec 4.1).

        S(K) = prior + transition + sum w_count + sum relation LLRs
        S(nu_K) = log p_new|prev + log(1 + |v|/v0) + escape transition

        Reference full scan over all non-alias contexts (the IC-5
        semantics one level up). Ties break toward the previous context,
        then the smaller id (determinism); an existing context beats
        nu_K on an exact tie (the declared boldness convention)."""
        ledger = self.ontology.context_ledger
        p_new_global = ledger.p_new()
        if previous_context is not None:
            p_new_prev = ledger.p_new_in_context(
                self.ontology.resolve(previous_context))
        else:
            p_new_prev = p_new_global

        counts, tok2c = self._member_counts(verdicts)
        obs_rel = self._observed_relations(relations, tok2c)
        trans, escape = self._transition_terms(previous_context, previous_action)

        prev_resolved = (self.ontology.resolve(previous_context)
                         if previous_context is not None else None)
        candidate_ids = sorted(
            kid for kid, node in self.ontology.contexts.items()
            if node.alias_of is None)
        # score the previous context first (tie preference, ruling #10)
        if prev_resolved in candidate_ids:
            candidate_ids.remove(prev_resolved)
            candidate_ids.insert(0, prev_resolved)

        best_id: Optional[int] = None
        best_score = -math.inf
        n_scored = 0
        for kid in candidate_ids:
            node = self.ontology.contexts[kid]
            score = self._prior(kid, p_new_prev)
            score += trans.get(kid, escape)
            for cid in node.member_ladders:
                score += self._w_count(node, cid, counts.get(cid, 0))
            score += self._relation_terms(node, obs_rel, counts)
            n_scored += 1
            if score > best_score:
                best_score = score
                best_id = kid

        s_nu = (math.log(p_new_prev)
                + math.log(1.0 + abs(valence) / self.v0)
                + escape)

        if best_id is not None and best_score >= s_nu:
            return best_id, best_score, s_nu, n_scored
        return None, s_nu, s_nu, n_scored


class ContextMonitor:
    """Per-tenure context identity monitor (spec 4.2; IC-11): the same
    e-process species as monitors.IdentityMonitor. The caller computes
    each evidence increment (member arrival/departure, relation
    resolution) with the spec 6.1 mixture semantics owned by the
    monitors module; this hook accumulates wealth with per-tenure
    deduplication and spends alpha_s0 per CONTEXT TENURE. Firing reopens
    the context decision (re-run the 4.1 argmax); it never evicts by
    itself, and in the spec 6.3 same-tick discipline it is processed
    FIRST."""

    def __init__(self, context_id: int, alpha_s0: float) -> None:
        self.context_id = context_id
        self.alpha_s0 = alpha_s0
        self.W = 0.0
        self._seen: set[tuple[str, str]] = set()

    def update(self, event_kind: str, type_key: str, llr: float) -> None:
        """Accumulate one evidence increment; deduplicated per tenure by
        (event kind, type) -- the direct analog of rule R4 (IC-11)."""
        key = (event_kind, type_key)
        if key in self._seen:
            return
        self._seen.add(key)
        self.W += llr

    def _boundary(self, valence: float, v0: float) -> float:
        """B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)) (spec 6.2)."""
        return max(
            0.0,
            math.log(1.0 / self.alpha_s0) - math.log(1.0 + abs(valence) / v0),
        )

    def fired(self, valence: float, v0: float) -> bool:
        return self.W >= self._boundary(valence, v0)

    def reset_tenure(self, context_id: int) -> None:
        """A committed context spell is one chain: new tenure, fresh
        wealth, fresh dedup set, alpha spent per tenure (spec 4.2)."""
        self.context_id = context_id
        self.W = 0.0
        self._seen.clear()
