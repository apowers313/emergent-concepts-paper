"""contexts: the context-level argmax and the context identity monitor
(spec Section 4; arch module contexts.py; interfaces Section 11).

Same machinery one level up (spec 4.1): at snapshot close the "token" is
the set of matched concept instances with their measured pairwise
relations; the candidates are Contexts; the "features" are the
aggregated RELATIONSHIPS (first-class RelationshipNodes, ruling #11 --
presence via the aggregation Beta AND value via the node's NG law) plus
multiplicity count ladders (spec 4.3, rungs >= 2 only).

Ruling #11 (round 5 remediation R1 -- the flattening the fidelity audit
found is REVERSED here): contexts aggregate first-class
RelationshipNodes; the Beta presence/criteriality lives on the
Context-to-Relationship aggregation edge (graph.RelAggregation);
membership is DERIVED -- a Concept participates iff the Context
aggregates a relation involving it (graph.ContextNode.derived_members)
-- and a MISSING participant is priced through its relations' absence
terms (1 - p_r) on the aggregation edges, never through a membership
ladder. Count ladders are demoted to spec-4.3 MULTIPLICITY evidence
only (rung 1 never scored as membership). Ruling #10 (contexts
re-match as themselves): K_act is scored as an ordinary candidate;
"keep K_act" is simply the argmax retaining it.

ROUND 3 (F1-A, proposals/f1-evaluation.md): this module now also owns

  - part A scene evidence in the argmax: per-feature-TYPE SceneValue and
    SceneDelta ValueEdges on contexts, scored with the spec 3.1 G_e/O_e
    forms against the scene-level backgrounds q_sf/q_sdf;
  - the context-tier DETECTOR (the spec 6.1 e-process species one level
    up, REPLACING the round-1 accumulate-only ContextMonitor): null =
    the active context FROZEN at chain start (relationship
    aggregations, scene edges, (*, K_act) transforms; journal overlays
    masked; membership DERIVED from relations, R5-R1); challenger
    mixture = episodic successors at frozen ledger masses + a
    prequential SHADOW context (virtual mass 1) + background (mass 1);
    Z_mix frozen at chain start; chain = tenure intersect episode;
    dedup key (kind, key, bucket) with bucket width max(Delta_f,
    sigma_f) (IC-F1-4, an implementation choice filling spec 6.1's
    undefined bucket -- NOT claimed as ruled); pre-commit spending on
    the chain-opening snapshot; boundary B(v) of spec 6.2, alpha_s0
    spent per CHAIN (IC-F1-5, amending the ledger's per-tenure line).

Implementation choices recorded as IC-19 (round 1) and IC-F1-* (round 3)
in implementation-choices.md.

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
        """Count-ladder term, MULTIPLICITY ONLY (round 5 R1; ruling #11
        demotes ladders from membership -- rung 1 and the k = 0 absence
        term were membership semantics and are gone; membership evidence
        now flows exclusively through the relationship aggregation):

        w_mult(k) = sum_{2<=j<=k} log(theta_j/q_j)
                  + [k >= 1 and rung k+1 exists]
                        * log((1-theta_{k+1})/(1-q_{k+1}))

        Counts beyond the top rung are unscored (open-world, declared).
        Base rates: the global base duplication ladder q_j (IC-19a);
        rungs j >= 2 only, so q_C never enters."""
        ladder = context.member_ladders.get(cid, [])
        if k <= 0 or not ladder:
            return 0.0  # membership pricing is relation-side (R5-R1)
        total = 0.0
        for j in range(2, min(k, len(ladder)) + 1):
            qj = self.background.q_dup(j)
            total += math.log(_theta(ladder[j - 1]) / qj)
        if k < len(ladder):  # rung k+1 exists (k >= 1 here)
            qj = self.background.q_dup(k + 1)
            total += math.log((1.0 - _theta(ladder[k])) / (1.0 - qj))
        return total

    def _relation_terms(
        self,
        context,
        obs_rel: dict[tuple[int, int, str], list[float]],
        counts: dict[int, int],
    ) -> float:
        """Pooled relation LLRs: presence AND value (ruling #11).
        Present: every pooled measured value scores the VALUE-ONLY form

          w_rel = log[w_e * St_e(x)/P0_rel(x) + (1 - w_e)]

        (round 3, IC-F1-18 -- the R3-M2 unit-mismatch fix applied at the
        context tier, [D] by spec 4.1's substitution table: 'Value terms
        -> relation ValueEdges: pairwise distance/orientation values
        scored by their Student-t predictives against relation-type base
        measures'; presence terms are the COUNT-LADDER terms. The
        round-1 present_gain call charged crit/q_f(relation type) where
        q_f(rel) ~ 1/T because sculpt_token never counts relation names:
        a spurious +log(crit*T) ~ +7..+10 nats PER MEASURED VALUE, the
        dominant component of the measured A-2 incumbent wall, and it
        made context re-match insensitive to fit -- observed as
        mixed-blob context lock in the round-3 800-tick probe).
        Expected-but-absent (aggregated relation unmeasured this
        snapshot): the exact absent term on the AGGREGATION edge,
        bounded, REGARDLESS of whether the endpoint concepts are
        present -- round 5 R1: this IS ruling #11's derived-membership
        pricing ("a missing participant is priced through its
        relations' absence terms (1 - p_r), not a membership edge").
        The round-1..4 build skipped relations with a missing endpoint
        and priced the missing member through the ladder's rung-1
        absence instead -- the direct inversion of the ruling
        (tex-fidelity audit, ruling #11 items 1-2); the ladder path is
        gone. Occlusion still degrades, never disqualifies: absent
        terms are bounded below by log(1 - w_e). Measured relations
        with no aggregation are free extras (open world; the escape
        locus acquires them)."""
        present_gain, absent_term = _edge_terms()
        bg = self.background
        s_now = bg.n_snapshots()
        total = 0.0
        for key, edge in context.relation_edges.items():
            if edge.w_e < 0.5:
                continue  # inactive edges are non-edges (spec 3.1)
            rtype = key[2]
            # R5-R1b: the base rate is the RELATIONSHIP's own snapshot
            # measurement rate q_r (counter on the RelationshipNode --
            # the Feature-node base-rate analogy; q_C form). This
            # replaces q_f(relation type), whose per-token counter
            # sculpt_token never increments for relation names (the
            # R3-M2 unit mismatch): crit and q_r are now the SAME unit
            # (snapshot rates), so the full symmetric spec 3.1 form is
            # honest -- presence AND value for measured relations,
            # bounded (1 - p_r)-style absence for unmeasured ones.
            q_r = edge.rel.q_r(s_now)
            values = obs_rel.get(key)
            if values:
                # Measured: the full symmetric spec 3.1 form -- presence
                # gain log(crit/q_r) once per snapshot (presence is a
                # per-snapshot statement) inside the w_e mixture, plus
                # the value ratio; additional pooled same-key
                # measurements score value-only. (Value-only was RUN
                # and rejected: r5r1c collapsed GC seed 1 to a single
                # day+night blob.) crit and q_r are the same unit
                # (snapshot rates), so the R3-M2 unit mismatch that
                # forced rounds 3-5 to value-only does not apply.
                lp0 = bg.log_p0(rtype)
                sig = bg.sigma_f(rtype)
                total += present_gain(edge, values[0], q_r, lp0, sig)
                for x in values[1:]:
                    total += _w_rel_value(edge.w_e, edge.ng, x, lp0, sig)
            else:
                # Unmeasured aggregated relation: the aggregation's
                # absent term (1 - p_r semantics) against q_r --
                # ruling #11's derived-membership pricing: a MISSING
                # PARTICIPANT is priced exactly through its relations'
                # absence terms, never through a ladder. Two rival
                # forms were RUN and REJECTED (runs r5r1c-gc-*,
                # r5r1d-gc-*, recorded R5-R1 in implementation-
                # choices.md): (i) value-only scoring collapsed GC
                # seed 1 to one day+night blob; (ii) pricing each
                # missing member ONCE by the noisy-OR complement
                # log(1 - derived_crit) - log(1 - q_C) re-ignited the
                # context birth treadmill (GC s3: 200+ births) -- the
                # composed penalty is far sharper than the per-
                # relation absent terms it summarizes because
                # absent_term is w_e-bounded and this is not.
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
        # BUG-11 fix (round 4): context ids resolve through the CONTEXT
        # alias table, never the concept table.
        prev_id = self.ontology.resolve_context(previous_context)
        prev = self.ontology.contexts.get(prev_id)
        if prev is None:
            return {}, 0.0
        # Successor ids resolve through the context alias table too;
        # edges pointing at merged-away successors pool onto the
        # survivor, one innate unit retained per pooled group (the spec
        # 8.3 counts-add convention; round 4).
        masses: dict[int, float] = {}
        for (act, succ), bc in prev.successors.items():
            if act != previous_action:
                continue
            succ = self.ontology.resolve_context(succ)
            if succ in masses:
                masses[succ] += bc.a - 1.0
            else:
                masses[succ] = bc.a
        if not masses:
            return {}, 0.0
        total = sum(masses.values()) + 1.0  # one unit of escape mass
        terms = {succ: math.log(a / total) for succ, a in masses.items()}
        return terms, math.log(1.0 / total)

    def _scene_terms(self, context, scene_values: dict[str, float],
                     scene_deltas: dict[str, float]) -> float:
        """PROTOTYPE (round 6, R6-C-3): scene edges are tex-absent
        structure; under --config as-written the learner never
        acquires or sculpts them and passes empty pooled readings, so
        this sum is exactly 0 for every candidate (no context carries
        a scene edge and no reading is offered). Active only under
        --config prototype. F1-A part A: scene value/delta terms with
        3.1 semantics --
        G_e(x) = log[w_e*(crit_e/q_sf)*(St_e(x)/P0_f(x)) + (1-w_e)] for a
        pooled-present type, O_e = log[1 - w_e*(crit_e - q_sf)/(1-q_sf)]
        for an expected-but-absent one; types with no edge are free (open
        world; the escape locus acquires them). Bounded below by
        log(1-w_e): part A alone can never close a large incumbent
        margin, by design (the detector does that)."""
        present_gain, absent_term = _edge_terms()
        bg = self.background
        total = 0.0
        for ftype, edge in context.scene_edges.items():
            if edge.w_e < 0.5:
                continue
            q = bg.q_sf(ftype)
            if ftype in scene_values:
                total += present_gain(edge, scene_values[ftype], q,
                                      bg.log_p0(ftype), bg.sigma_f(ftype))
            else:
                total += absent_term(edge, q)
        for ftype, edge in context.scene_delta_edges.items():
            if edge.w_e < 0.5:
                continue
            q = bg.q_sdf(ftype)
            if ftype in scene_deltas:
                total += present_gain(
                    edge, scene_deltas[ftype], q, bg.log_p0_delta(ftype),
                    math.sqrt(2.0) * bg.sigma_f(ftype))
            else:
                total += absent_term(edge, q)
        return total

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
        scene_values: Optional[dict[str, float]] = None,
        scene_deltas: Optional[dict[str, float]] = None,
    ) -> tuple[Optional[int], float, float, int,
               Optional[int], Optional[float], Optional[int],
               Optional[float], Optional[float], Optional[float]]:
        """Returns (winning context id or None if nu_K won, winning
        score, novelty score, n_candidates_scored, best_existing_id,
        best_existing_score, second_existing_id, second_existing_score,
        incumbent_score, incumbent_evidence)
        (spec 4.1; four of the trailing support the round-4 context-
        merge backstop -- best existing = the near-spawn merge partner
        when nu_K wins, spec 8.3's argmax runner-up one level up; top
        two both beating s_nu = a context-tier confusion event).

        incumbent_score / incumbent_evidence (TRK2, W2R-7 probe + the
        TRK2-FILL-1 floor): the PREVIOUS context's full score and its
        EVIDENCE-ONLY sum (member + relation + scene terms; prior and
        transition excluded -- the same-evidence comparison against
        FILL-24's flat reserved reference, whose expectation on those
        terms is the zero-delta reading). None when there is no
        previous context or it is not a scorable candidate.

        S(K) = prior + transition + sum w_mult (multiplicity only, R5-R1)
             + sum relationship LLRs (presence via aggregation Beta,
               value via RelationshipNode NG; missing participants
               priced by absence terms -- ruling #11 derived membership)
             + sum scene value/delta terms          (F1-A part A)
        S(nu_K) = log p_new|prev + log(1 + |v|/v0) + escape transition

        Reference full scan over all non-alias contexts (the IC-5
        semantics one level up). Ties break toward the previous context,
        then the smaller id (determinism); an existing context beats
        nu_K on an exact tie (the declared boldness convention)."""
        ledger = self.ontology.context_ledger
        p_new_global = ledger.p_new()
        if previous_context is not None:
            p_new_prev = ledger.p_new_in_context(
                self.ontology.resolve_context(previous_context))
        else:
            p_new_prev = p_new_global

        counts, tok2c = self._member_counts(verdicts)
        obs_rel = self._observed_relations(relations, tok2c)
        trans, escape = self._transition_terms(previous_context, previous_action)
        scene_values = scene_values or {}
        scene_deltas = scene_deltas or {}

        prev_resolved = (self.ontology.resolve_context(previous_context)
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
        second_id: Optional[int] = None
        second_score: Optional[float] = None
        inc_score: Optional[float] = None
        inc_evidence: Optional[float] = None
        n_scored = 0
        for kid in candidate_ids:
            node = self.ontology.contexts[kid]
            non_evidence = self._prior(kid, p_new_prev)
            non_evidence += trans.get(kid, escape)
            score = non_evidence
            for cid in node.member_ladders:
                score += self._w_count(node, cid, counts.get(cid, 0))
            score += self._relation_terms(node, obs_rel, counts)
            score += self._scene_terms(node, scene_values, scene_deltas)
            if kid == prev_resolved:
                inc_score = score
                inc_evidence = score - non_evidence
            n_scored += 1
            if score > best_score:
                second_id, second_score = best_id, (
                    best_score if best_id is not None else None)
                best_score = score
                best_id = kid
            elif second_score is None or score > second_score:
                second_id, second_score = kid, score

        s_nu = (math.log(p_new_prev)
                + math.log(1.0 + abs(valence) / self.v0)
                + escape)

        best_out = best_score if best_id is not None else None
        if best_id is not None and best_score >= s_nu:
            return (best_id, best_score, s_nu, n_scored,
                    best_id, best_out, second_id, second_score,
                    inc_score, inc_evidence)
        return (None, s_nu, s_nu, n_scored,
                best_id, best_out, second_id, second_score,
                inc_score, inc_evidence)


# =========================================================================
# F1-A round 3: the context-tier detector (spec 6.1 one level up).
# Event convention shared by the monitor, the shadow, and
# monitors.rearbitrate_context: an evidence event is a tuple
#     (kind, key, value)
#   kind "member_arr"  key = concept_id            value = None
#   kind "member_dep"  key = concept_id            value = None
#   kind "relation"    key = (ca, cb, rtype)       value = pooled reading
#   kind "scene"       key = ftype                 value = pooled reading
#   kind "scene_delta" key = ftype                 value = pooled delta
#   kind "transform"   key = (concept_id, chtype)  value = observed delta
# =========================================================================


def _clamp01(p: float) -> float:
    return min(max(p, 1e-12), 1.0 - 1e-12)


def _mix_gain(w_e: float, log_lhs: float) -> float:
    """log[exp(log_lhs) + (1 - w_e)] with log_lhs already including
    log(w_e); the stable two-term mixture of spec 3.1 (edges.present_gain
    form, restated here for frozen-copy scoring)."""
    if w_e >= 1.0:
        return log_lhs
    log_rhs = math.log(1.0 - w_e)
    hi, lo = max(log_lhs, log_rhs), min(log_lhs, log_rhs)
    return hi + math.log1p(math.exp(lo - hi))


def _g_term(w_e: float, crit: float, ng, x: float, q: float,
            log_p0: float, sigma: float) -> float:
    """G_e(x) of spec 3.1 from unpacked edge state (frozen or live)."""
    lvr = 0.0
    if ng is not None and ng.kappa > 0.0:
        lvr = ng.logpdf(x, sigma) - log_p0
    return _mix_gain(w_e, math.log(w_e) + math.log(_clamp01(crit) / q) + lvr)


def _w_rel_value(w_e: float, ng, x: float, log_p0: float,
                 sigma: float) -> float:
    """Value-only relation term, the R3-M2 [D] form of spec 4.1's
    substitution table ('Value terms -> relation ValueEdges ... scored by
    their Student-t predictives against relation-type base measures'):
    w_rel = log[w_e * St(x)/P0 + (1 - w_e)]. The detector deliberately
    does NOT use q_f(relation type) -- sculpt_token never counts relation
    names, so a crit/q_f factor there is the R3-M2 unit mismatch
    (IC-F1-7; the ARGMAX's _relation_terms is left as-is to avoid
    confounding the F1-A verdict, flagged for auditors)."""
    if ng is None or ng.kappa <= 0.0:
        return 0.0
    lvr = ng.logpdf(x, sigma) - log_p0
    return _mix_gain(w_e, math.log(w_e) + lvr)


def _t_ratio(crit: float, ng, delta: float, log_bg: float,
             sigma_d: float) -> float:
    """Smoothed transform predictive ratio of spec 6.1:
    log[(crit*St + (1-crit)*bg)/bg]."""
    if ng is None or ng.kappa <= 0.0:
        return 0.0
    crit = _clamp01(crit)
    log_st = ng.logpdf(delta, sigma_d)
    return (math.log(crit * math.exp(log_st)
                     + (1.0 - crit) * math.exp(log_bg)) - log_bg)


class FrozenContextView:
    """The NULL of the context detector: K_act's scoring state FROZEN at
    chain start -- relationship aggregation edges (ruling #11), scene
    value and scene delta edges, and the strongest (*, K_act)-keyed
    transform per (concept, channel) -- with all uncommitted journal
    overlays MASKED via committed_view pre-states (spec 6.1
    committed-state masking one level up; IC-F1-8 records the masking
    key conventions). Round 5 R1: member evidence is scored via
    DERIVED membership (member_crit, the noisy-OR over the frozen
    aggregation criterialities), so no ladder state is frozen --
    ladders are multiplicity bookkeeping and the detector's member
    events are arrival/departure, not multiplicity."""

    def __init__(self, ontology, context_id: int, journal) -> None:
        self.context_id = context_id
        node = ontology.contexts[context_id]
        masks = (journal.committed_view(context_id) or
                 {"created": False, "pre": {}})
        pre = masks["pre"]

        # Relation / scene / scene-delta edges: frozen (w_e, crit, NG
        # copy); edges created this episode (2-tuple key with pre None)
        # are dropped; sculpts are masked by pre-state override.
        self.relation_edges = self._freeze_edges(
            node.relation_edges, pre, "relation")
        self.scene_edges = self._freeze_edges(node.scene_edges, pre, "scene")
        self.scene_delta_edges = self._freeze_edges(
            node.scene_delta_edges, pre, "scene_delta")

        # (*, K_act) transforms: strongest per (concept, channel), masked
        # via the owning concept's committed_view (prediction.py keys
        # ("transform_presence"/"transform_ng", context_id, sem, ch)).
        self.transforms: dict[tuple[int, str], tuple[float, object]] = {}
        for concept in ontology.live_concepts():
            cpre = journal.committed_view(concept.concept_id)["pre"]
            for tkey, tr in concept.transforms.items():
                if tkey[0] != context_id:
                    continue
                if cpre.get(("transform",) + tuple(tkey), "absent") is None:
                    continue  # created this episode: not committed state
                a, b = tr.presence.a, tr.presence.b
                p_pre = cpre.get(("transform_presence", context_id,
                                  tr.transform_type,
                                  next(iter(tr.channels), "")))
                d_pre = cpre.get(("transform_debit", context_id,
                                  tr.transform_type))
                if isinstance(d_pre, tuple):
                    a, b = d_pre       # best effort: debit pre is earliest
                elif isinstance(p_pre, tuple):
                    a, b = p_pre
                crit = a / (a + b)
                for chtype, ng in tr.channels.items():
                    ng_pre = cpre.get(("transform_ng", context_id,
                                       tr.transform_type, chtype))
                    frozen_ng = _copy_ng(ng, ng_pre)
                    slot = (concept.concept_id, chtype)
                    prev = self.transforms.get(slot)
                    if prev is None or (a + b) > prev[2]:
                        self.transforms[slot] = (crit, frozen_ng, a + b)
        self.transforms = {k: (v[0], v[1])
                           for k, v in self.transforms.items()}

    @staticmethod
    def _freeze_edges(edges: dict, pre: dict, tag: str) -> dict:
        out = {}
        for key, edge in edges.items():
            if pre.get((tag, key), "absent") is None:
                continue  # edge created this episode
            state = pre.get((tag, key, "presence"))
            if isinstance(state, tuple):
                a, b = state
            else:
                a, b = edge.presence.a, edge.presence.b
            ng_pre = pre.get((tag, key, "ng"))
            out[key] = (edge.w_e, a / (a + b), _copy_ng(edge.ng, ng_pre))
        return out

    # -- view accessors (shared scoring surface) -------------------------

    def member_crit(self, cid: int) -> Optional[float]:
        """DERIVED membership criteriality (ruling #11, R5-R1): noisy-OR
        complement over the frozen active aggregations involving cid;
        None when the frozen null aggregates no relation involving it."""
        prod = 1.0
        got = False
        for (ca, cb, _rt), st in self.relation_edges.items():
            if st[0] < 0.5 or cid not in (ca, cb):
                continue
            got = True
            prod *= max(1.0 - st[1], 1e-12)
        if not got:
            return None
        return min(max(1.0 - prod, 1e-12), 1.0 - 1e-12)

    def rel_state(self, key):
        st = self.relation_edges.get(key)
        return None if st is None else (st[0], st[2])

    def scene_state(self, ftype: str):
        return self.scene_edges.get(ftype)

    def scene_delta_state(self, ftype: str):
        return self.scene_delta_edges.get(ftype)

    def transform_state(self, cid: int, chtype: str):
        return self.transforms.get((cid, chtype))


def _copy_ng(ng, pre_state):
    """Frozen NG copy, overridden to a journaled 4-tuple pre-state."""
    from .edges import NGSummary
    if isinstance(pre_state, tuple) and len(pre_state) == 4:
        return NGSummary(mu=pre_state[0], kappa=pre_state[1],
                         alpha=pre_state[2], beta=pre_state[3])
    if ng is None:
        return None
    return NGSummary(mu=ng.mu, kappa=ng.kappa, alpha=ng.alpha, beta=ng.beta)


class LiveContextView:
    """A rival context's live scoring state (successor challengers in the
    mixture; candidates at re-arbitration). Live-with-overlays (IC-F1-9:
    the concept tier scores rivals from live/committed-fallback state
    too; overlays on non-active contexts are rare mid-tenure)."""

    def __init__(self, node, ontology) -> None:
        self.node = node
        self.ontology = ontology
        self.context_id = node.context_id

    def member_crit(self, cid: int) -> Optional[float]:
        """DERIVED membership criteriality (ruling #11, R5-R1) from the
        live node's relationship aggregation."""
        return self.node.derived_member_crit(cid)

    def rel_state(self, key):
        edge = self.node.relation_edges.get(key)
        if edge is None:
            return None
        return (edge.w_e, edge.ng)

    def scene_state(self, ftype: str):
        edge = self.node.scene_edges.get(ftype)
        if edge is None:
            return None
        return (edge.w_e, edge.presence.crit(), edge.ng)

    def scene_delta_state(self, ftype: str):
        edge = self.node.scene_delta_edges.get(ftype)
        if edge is None:
            return None
        return (edge.w_e, edge.presence.crit(), edge.ng)

    def transform_state(self, cid: int, chtype: str):
        concept = self.ontology.concepts.get(self.ontology.resolve(cid))
        if concept is None:
            return None
        best = None
        best_mass = -1.0
        for tkey, tr in concept.transforms.items():
            if tkey[0] != self.context_id:
                continue
            ng = tr.channels.get(chtype)
            if ng is None:
                continue
            mass = tr.presence.a + tr.presence.b
            if mass > best_mass:
                best_mass = mass
                best = (tr.presence.crit(), ng)
        return best


def score_event(view, event: tuple, background) -> float:
    """r_X(o): the 3.1/4.1 log-ratio of hypothesis X (a context view)
    against the scene-level background, per event kind (module header
    convention). Types/keys unknown to X score 0 (cancel against
    background, spec 3.1 open-world semantics)."""
    kind, key, value = event
    if kind == "member_arr":
        # Round 5 R1: membership evidence is DERIVED from the view's
        # relationship aggregation (ruling #11), never from ladders.
        crit = view.member_crit(key)
        if crit is None:
            return 0.0
        return math.log(_clamp01(crit) / _clamp01(background.q_C(key)))
    if kind == "member_dep":
        crit = view.member_crit(key)
        if crit is None:
            return 0.0
        return math.log((1.0 - _clamp01(crit))
                        / (1.0 - _clamp01(background.q_C(key))))
    if kind == "relation":
        st = view.rel_state(key)
        if st is None:
            return 0.0
        rtype = key[2]
        return _w_rel_value(st[0], st[1], value,
                            background.log_p0(rtype),
                            background.sigma_f(rtype))
    if kind == "scene":
        st = view.scene_state(key)
        if st is None:
            return 0.0
        return _g_term(st[0], st[1], st[2], value, background.q_sf(key),
                       background.log_p0(key), background.sigma_f(key))
    if kind == "scene_delta":
        st = view.scene_delta_state(key)
        if st is None:
            return 0.0
        return _g_term(st[0], st[1], st[2], value, background.q_sdf(key),
                       background.log_p0_delta(key),
                       math.sqrt(2.0) * background.sigma_f(key))
    if kind == "transform":
        cid, chtype = key
        st = view.transform_state(cid, chtype)
        if st is None:
            return 0.0
        try:
            log_bg = background.log_p0_delta(chtype)
            sigma_d = math.sqrt(2.0) * background.sigma_f(chtype)
        except KeyError:
            return 0.0
        return _t_ratio(st[0], st[1], value, log_bg, sigma_d)
    return 0.0


class ShadowContext:
    """PROTOTYPE (round 6, R6-C-2: F1-A machinery; runs only under
    --config prototype -- the as-written spec 4.2 monitor carries no
    shadow challenger). The prequential shadow context (spec 6.1(ii)
    one level up): a virtual context seeded EMPTY at chain start and
    grown from the chain's own deduplicated record -- each event scored
    under its current state (background, r = 0, for first occurrences),
    then updated by ordinary sculpting. Virtual mass 1."""

    def __init__(self) -> None:
        from .edges import BetaCount  # lazy (IC-19f pattern)
        self._BetaCount = BetaCount
        self.ladders: dict[int, object] = {}          # cid -> BetaCount
        self.relation_edges: dict = {}                # key -> ValueEdge
        self.scene_edges: dict = {}
        self.scene_delta_edges: dict = {}
        self.transforms: dict = {}  # (cid, ch) -> [BetaCount, NGSummary]

    def _found_edge(self, x: float, sigma: float, w_e: float):
        from .edges import BetaCount, NGSummary, ValueEdge
        return ValueEdge(presence=BetaCount(2.0, 1.0),
                         ng=NGSummary.birth(x, sigma), w_e=w_e)

    def member_crit(self, cid: int) -> Optional[float]:
        """DERIVED membership criteriality (ruling #11, R5-R1) from the
        shadow's own prequentially grown relation edges."""
        prod = 1.0
        got = False
        for (ca, cb, _rt), edge in self.relation_edges.items():
            if edge.w_e < 0.5 or cid not in (ca, cb):
                continue
            got = True
            prod *= max(1.0 - edge.presence.crit(), 1e-12)
        if not got:
            return None
        return min(max(1.0 - prod, 1e-12), 1.0 - 1e-12)

    def score_and_update(self, event: tuple, background) -> float:
        """Score o under the current shadow state, THEN sculpt (the
        predictable betting rule of spec 6.1)."""
        from .edges import BetaCount, NGSummary
        kind, key, value = event
        if kind in ("member_arr", "member_dep"):
            # Round 5 R1: the shadow's member evidence derives from its
            # relations (ruling #11); the ladder BetaCount remains pure
            # multiplicity BOOKKEEPING carried into a materialized
            # bifurcation (rung 1 of the newborn's ladder), never a
            # scoring state.
            arrived = kind == "member_arr"
            crit = self.member_crit(key)
            if crit is None:
                r = 0.0
            else:
                q = _clamp01(background.q_C(key))
                r = (math.log(crit / q) if arrived
                     else math.log((1.0 - crit) / (1.0 - q)))
            counts = self.ladders.get(key)
            if counts is None:
                self.ladders[key] = (BetaCount(2.0, 1.0) if arrived
                                     else BetaCount(1.0, 2.0))
            else:
                counts.observe(arrived)
            return r
        if kind == "relation":
            rtype = key[2]
            sigma = background.sigma_f(rtype)
            edge = self.relation_edges.get(key)
            if edge is None:
                self.relation_edges[key] = self._found_edge(
                    value, sigma, background.pi_f(rtype))
                return 0.0
            r = _w_rel_value(edge.w_e, edge.ng, value,
                             background.log_p0(rtype), sigma)
            edge.presence.observe(True)
            edge.ng.update(value, sigma)
            return r
        if kind == "scene":
            sigma = background.sigma_f(key)
            edge = self.scene_edges.get(key)
            if edge is None:
                self.scene_edges[key] = self._found_edge(
                    value, sigma, background.pi_f(key))
                return 0.0
            r = _g_term(edge.w_e, edge.presence.crit(), edge.ng, value,
                        background.q_sf(key), background.log_p0(key), sigma)
            edge.presence.observe(True)
            edge.ng.update(value, sigma)
            return r
        if kind == "scene_delta":
            sigma = math.sqrt(2.0) * background.sigma_f(key)
            edge = self.scene_delta_edges.get(key)
            if edge is None:
                self.scene_delta_edges[key] = self._found_edge(
                    value, sigma, background.pi_f(key))
                return 0.0
            r = _g_term(edge.w_e, edge.presence.crit(), edge.ng, value,
                        background.q_sdf(key),
                        background.log_p0_delta(key), sigma)
            edge.presence.observe(True)
            edge.ng.update(value, sigma)
            return r
        if kind == "transform":
            cid, chtype = key
            try:
                log_bg = background.log_p0_delta(chtype)
                sigma_d = math.sqrt(2.0) * background.sigma_f(chtype)
            except KeyError:
                return 0.0
            state = self.transforms.get(key)
            if state is None:
                self.transforms[key] = [BetaCount(2.0, 1.0),
                                        NGSummary.birth(value, sigma_d)]
                return 0.0
            presence, ng = state
            r = _t_ratio(presence.crit(), ng, value, log_bg, sigma_d)
            presence.observe(True)
            ng.update(value, sigma_d)
            return r
        return 0.0

    @classmethod
    def replay_score(cls, record: list[tuple], background) -> float:
        """Fresh prequential replay over a record (spec 6.3: the shadow
        scored at re-arbitration is the replay from empty, mirroring
        monitors._score_shadow)."""
        shadow = cls()
        return sum(shadow.score_and_update(o, background) for o in record)


class ContextMonitor:
    """The context-tier monitor, in one of two configurations (R6-C-2):

    mode="as-written" (round 6 DEFAULT; spec 4.2 verbatim): the always-
    on context identity monitor -- null "still in K_act", the same 6.1
    e-process species, CHALLENGER MIXTURE = episodic successors at
    frozen tempered ledger masses (a~_j + 1) + nu_K (mass 1, scoring
    the background rate r = 0; ruling #12's reserved comparison), NO
    shadow. Z_mix = sum m_j + 1, frozen. Wealth per deduplicated event:

      W += log[(sum_j m_j e^{r_j(o)} + 1) / Z_mix] - r_null(o)

    Evidence = member arrivals/departures and relation resolutions at
    snapshot cadence (spec 4.2; the learner feeds nothing else in this
    mode); per-tenure dedup key = (event kind, type) exactly as
    originally implemented (IC-11: one increment per (member concept,
    arrival|departure) and per relation TYPE per tenure). No
    pre-commit spending (spending is shadow-serving machinery; covered
    events score from the chain-opening snapshot). Firing reopens the
    context decision -- under IC-3 the 4.1 argmax already re-runs at
    the next snapshot -- and never evicts by itself (R6-C-2 records
    the reading); the null-coverage discipline (uncovered keys score
    no wealth) is kept in both modes -- it is the Section-6 species'
    own rule (spec 6.1 committed-state masking; BUG-13 fix class).

    mode="prototype" (PROTOTYPE EVIDENCE, rounds 3-5; --config
    prototype only): the F1-A detector -- adds the prequential
    ShadowContext (virtual mass 1) + scene background (mass 1) to the
    mixture (Z_mix = sum m_j + 2), evidence extended to scene / scene-
    delta / transform events, dedup key = (kind, key, bucket) with
    bucket width max(Delta_f, sigma_f) (IC-F1-4), PRE-COMMIT SPENDING
    of the chain-opening snapshot into the shadow, and firing routed
    to monitors.rearbitrate_context (the detector BIRTH route).

    CHAIN = tenure intersect episode (ends at fire-resolution, tenure
    end, or episode commit; the learner then builds a fresh monitor) --
    the tenure and episode boundaries coincide except at the IC-1
    valve, so the as-written chain realizes spec 4.2's per-TENURE
    alpha spending up to that valve (R6-C-2).
    FIRE at W >= max(0, log(1/alpha_s0) - log(1 + |v|/v0)); at the
    clamped endpoint B = 0 the monitor fires on the first positive
    increment (MM-3 convention). alpha_s0 spent per chain (IC-F1-5)."""

    def __init__(self, context_id: int, chain_tag: int, alpha_s0: float,
                 ontology, journal, background,
                 mode: str = "prototype") -> None:
        self.context_id = context_id
        self.chain_tag = chain_tag
        self.alpha_s0 = alpha_s0
        self.mode = mode
        self.as_written = mode == "as-written"
        self.frozen = FrozenContextView(ontology, context_id, journal)
        # The prequential shadow challenger exists ONLY in the
        # prototype configuration (R6-C-2); as-written spec 4.2 names
        # successors + nu_K and nothing else.
        self.shadow = None if self.as_written else ShadowContext()
        # Successor challengers at frozen tempered ledger masses.
        node = ontology.contexts[context_id]
        ledger = ontology.context_ledger
        # BUG-11 fix (round 4): successor CONTEXT ids resolve through
        # the context alias table, never the concept table.
        succ_ids = sorted({
            ontology.resolve_context(succ)
            for (_act, succ) in node.successors
            if ontology.resolve_context(succ) != context_id
            and ontology.contexts.get(
                ontology.resolve_context(succ)) is not None})
        # m_j = (a~_j + 1), the tempered ledger mass, frozen now
        # (spec 6.1; ledger._a_eff is the decayed floored a~, IC-F1-10).
        self.rival_masses: dict[int, float] = {
            kid: ledger._a_eff(kid) + 1.0 for kid in succ_ids}
        # Mixture normalizer: as-written = successors + nu_K (mass 1);
        # prototype = successors + shadow (mass 1) + background (mass 1).
        self.z_mix = (sum(self.rival_masses.values())
                      + (1.0 if self.as_written else 2.0))
        self.W = 0.0
        self.n_events = 0
        self.n_spent = 0
        self.n_snapshots = 0
        self.record: list[tuple] = []
        self.family_wealth: dict[str, float] = {}
        self._scored: set = set()
        # Per-(kind, key) net shadow-vs-null sign over scored events
        # (spec 6.3 terminal-wealth gating at CHANNEL granularity).
        self.shadow_signs: dict[tuple, int] = {}

    # -- evidence --------------------------------------------------------

    def begin_snapshot(self) -> None:
        self.n_snapshots += 1

    def _dedup_key(self, event: tuple, background):
        kind, key, value = event
        if self.as_written:
            # IC-11, as originally implemented (spec 4.2 "per-tenure
            # deduplicated"): one increment per (member concept,
            # arrival|departure) pair and per relation TYPE per tenure.
            if kind == "relation":
                return (kind, key[2])
            return (kind, key)
        if value is None:
            return (kind, key, None)
        if kind == "relation":
            width = background.bucket_width(key[2])
        elif kind == "transform":
            width = background.bucket_width(key[1])
        else:
            width = background.bucket_width(key)
        return (kind, key, int(round(value / width)))

    def _null_covers(self, event: tuple) -> bool:
        """Does the FROZEN NULL carry structure for this event's key?
        Events on keys the null does not model are ACQUISITION evidence,
        not identity evidence (the concept tier's rule; f1-reference
        restricts (R)/(T) identically): they update the shadow and enter
        the record (they return at re-arbitration, where open-world
        zeros are honest) but are never scored as wealth -- scoring them
        would ratchet against a null that cannot lose less than 0 on
        them (IC-F1-14). Round 5 R1: member coverage is DERIVED --
        the null covers a member event iff it aggregates some relation
        involving the concept (ruling #11), mirroring relation
        coverage; the round-3 'always covered' line rode on ladders,
        which no longer carry membership."""
        kind, key, _v = event
        if kind in ("member_arr", "member_dep"):
            return self.frozen.member_crit(key) is not None
        if kind == "relation":
            return self.frozen.rel_state(key) is not None
        if kind == "scene":
            return self.frozen.scene_state(key) is not None
        if kind == "scene_delta":
            return self.frozen.scene_delta_state(key) is not None
        if kind == "transform":
            return self.frozen.transform_state(*key) is not None
        return False

    def observe(self, event: tuple, ontology, background,
                w_corr: float = 1.0) -> None:
        """One evidence event; deduplicated by (kind, key, bucket); the
        chain-opening snapshot's events are SPENT (shadow update only,
        pre-commit spending), as are events on keys the frozen null does
        not cover (IC-F1-14) -- both still enter the record and grow the
        shadow, so a bifurcated context inherits the FULL structure of
        the tenure (structural parity in the 4.1 argmax, ruling #10)."""
        dkey = self._dedup_key(event, background)
        if dkey in self._scored:
            return
        self._scored.add(dkey)
        self.record.append(event)
        if self.as_written:
            # spec 4.2 as-written (R6-C-2): no shadow, no pre-commit
            # spending; uncovered keys are acquisition evidence and
            # score no wealth (Section-6 species rule, kept).
            if not self._null_covers(event):
                self.n_spent += 1
                return
            r_null = score_event(self.frozen, event, background)
            num = 1.0  # nu_K at mass 1, r = 0 (background rate)
            for kid, mass in self.rival_masses.items():
                node = ontology.contexts.get(kid)
                if node is None or node.alias_of is not None:
                    continue
                r_j = score_event(LiveContextView(node, ontology), event,
                                  background)
                num += mass * math.exp(min(r_j, 500.0))
            inc = math.log(num / self.z_mix) - r_null
            self.W += inc
            self.n_events += 1
            kind = event[0]
            self.family_wealth[kind] = (
                self.family_wealth.get(kind, 0.0) + inc)
            return
        if self.n_snapshots <= 1 or not self._null_covers(event):
            self.shadow.score_and_update(event, background)
            self.n_spent += 1
            return
        r_null = score_event(self.frozen, event, background)
        r_sh = self.shadow.score_and_update(event, background)
        num = 1.0 + math.exp(min(r_sh, 500.0))
        for kid, mass in self.rival_masses.items():
            node = ontology.contexts.get(kid)
            if node is None or node.alias_of is not None:
                continue
            r_j = score_event(LiveContextView(node, ontology), event,
                              background)
            num += mass * math.exp(min(r_j, 500.0))
        inc = w_corr * (math.log(num / self.z_mix) - r_null)
        self.W += inc
        self.n_events += 1
        kind = event[0]
        self.family_wealth[kind] = self.family_wealth.get(kind, 0.0) + inc
        chan = (kind, event[1])
        if r_sh > r_null:
            self.shadow_signs[chan] = self.shadow_signs.get(chan, 0) + 1
        elif r_sh < r_null:
            self.shadow_signs[chan] = self.shadow_signs.get(chan, 0) - 1

    def shadow_won_value_keys(self) -> list[tuple]:
        """Journal descriptor keys of the VALUE sculpts on channels where
        the shadow out-predicted the frozen null (net sign > 0) -- the
        spec 6.3 terminal-wealth gating set: value sculpts on these
        channels commit instance-only; presence/absence counts commit
        normally ('visibility statistics must keep sculpting')."""
        keys = []
        for (kind, key), sign in sorted(self.shadow_signs.items(),
                                        key=lambda kv: str(kv[0])):
            if sign > 0 and kind in ("relation", "scene", "scene_delta"):
                keys.append((kind, key, "ng"))
        return keys

    # -- boundary --------------------------------------------------------

    def boundary(self, valence: float, v0: float) -> float:
        """B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)) (spec 6.2)."""
        return max(0.0, math.log(1.0 / self.alpha_s0)
                   - math.log(1.0 + abs(valence) / v0))

    def fired(self, valence: float, v0: float) -> bool:
        b = self.boundary(valence, v0)
        if b <= 0.0:
            return self.W > 0.0  # clamp endpoint (MM-3 convention)
        return self.W >= b

    def terminal_wealth(self) -> float:
        return self.W
