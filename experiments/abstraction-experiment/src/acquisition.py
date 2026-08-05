"""acquisition: the birth table and the escape-locus ladder
(spec Section 5; arch module acquisition.py; interfaces Section 12).

THE LADDER (spec 5.1, smallest-structure-first): EDGE (feature edge,
relation ValueEdge, count rung) < TRANSFORM < CONCEPT < CONTEXT.
escape_locus() is the single dispatch point called at snapshot close:
acquire the unique SMALLEST structure whose acquisition turns the
failing term positive; a larger structure only when every smaller locus
is already explained. Operationally the spec's own conditions realize
the ordering: edges fire only on SUCCESSFUL matches (novelty winning
means no successful match, so no edge locus); transforms only when
concept and context are fine; a concept only when no interpretation
beats novelty; a context only when the concepts are fine and nu_K wins.

THE BIRTH TABLE (spec 5.2, exact founding states; all presence counts
include the innate Beta(1,1)):
  row 2  feature ValueEdge: presence (1,1) + retained-instance tally
         INCLUDING the current datum (founding (2,1); on-match with
         m_inst prior instances lacking f: (2, 1+m_inst)); w_e = pi_f;
         NG = novelty-prior posterior under the founding datum =
         (x, 1, 1, sigma_f^2).
  row 3  pure PresenceEdge ((C,K)->transform, instance edge): (2,1).
  row 4  transform delta edge: NG = (d, 1, 1, 2*sigma_f^2) (a delta is
         a difference of two readings); delta base measure Uniform(2R).
  row 5  concept: node + row-2 edges for every present feature +
         instance record; ledger first attendance + N1~ increment;
         context membership/relation writes follow the same snapshot's
         context verdict (IC-15).
  row 6  context: member count-ladder rungs at (2,1) (innate (1,1) +
         founding snapshot tally; MULTIPLICITY evidence only, R5-R1);
         RelationshipNodes (ruling #11) datum-seeded per row 2
         (relation extractor sigma) with (2,1) aggregation presence
         Betas; episodic/action edge from
         the predecessor and the Significance seed are the CALLER's
         writes (IC-20e -- this function's contract signature carries
         neither predecessor nor valence).

COST ACCOUNTING (spec 5.3): the acquired structure IS the winning
hypothesis's posterior, so the model cost of acquisition is exactly the
novelty prior it overcame: log(1/p_new) - log(1+|v|/v0) (helper
_acquisition_cost below); it is the negation of the novelty weight
already logged on NoveltyWon.score_novelty. Tier-1 structures (edges,
rungs, transforms) carry no certificate and need none: their influence
is bounded by provenance weights and smoothed criteriality.

Implementation choices recorded as IC-20 in implementation-choices.md.

HIERARCHY EXTENSION (Stage C, IMPL-4; AMD 5, 6 pin, DECISION 8/12/22/26):
the reserved side of the ladder SPLITS (interfaces.ESCAPE_LADDER):

  edge < transform < fresh-child concept < concept
       < fresh-child context < root context

The fresh-child rungs are NOT escape-locus dispatch rows: a fresh-child
interpretation is degenerate with matching P at token grain (AMD 5.1),
so token grain commits TO THE KIND (learner.py) and the child is born at
ENCOUNTER CLOSE from record evidence via the AMD 5.2 arbitration --
arbitrate_encounter_records below is the staged realization used when
IMPL-1's hierarchy.arbitrate_encounter is absent (MOD-2); the shadow
computation (prequential_shadow) feeds BOTH. acquire_fresh_child is the
birth row: inheritance link at (2,1) sculpting-exempt, founding record
folded in, overrides founded by the pinned sequential floored replay
where the record already clears the 4.4 band. Bifurcation newborns are
born AS SIBLINGS with record fold-in at birth
(attach_bifurcation_sibling; AMD DECISION 12 / 9.1 item 2).
apportion_attendance_at_hoist is the DECISION 22 remedy (ii) call site
for hoist executors: a CONSERVED transfer of part of the children's
attendance mass to a newborn hoist parent (MOD-1, superseding FILL-7);
it delegates to IMPL-1's AttendanceLedger.apportion_to_parent (the
operative half-mass realization) and carries a staged max-mass
fallback.

ASCII only. Python 3.10. Learner-side: never imports gym_api, gyms/,
harness, or analysis.
"""

from __future__ import annotations

import math
from typing import Any, Optional

from .interfaces import (
    ContextAcquired,
    EdgeAcquired,
    EncounterVerdict,
    ESCAPE_LADDER,
    EventRecord,
    InheritanceLink,
    LearnerToken,
    NoveltyWon,
    RelationObs,
    TransformAcquired,
    Verdict,
)

# Sibling-module classes with a staged-build fallback (IC-20f): the
# concrete classes live in edges.py / graph.py per the contract; until
# those land, the contract dataclasses in interfaces.py carry the same
# fields, and every founding state below is written by explicit field
# values (the spec 5.2 rows verbatim), never through class methods.
try:
    from .edges import BetaCount, NGSummary, ValueEdge
except ImportError:  # staged build: edges.py not yet present
    from .interfaces import BetaCount, NGSummary, ValueEdge
try:
    from .graph import (Concept, ContextNode, InstanceRecord,
                        RelAggregation, Transform)
except ImportError:  # staged build: graph.py not yet present
    from .interfaces import Concept, ContextNode, InstanceRecord, Transform
    RelAggregation = None  # type: ignore[assignment]

# Scene-level acquisitions (relation edges, count rungs, contexts) have
# no owning chain; journal records use this sentinel (IC-20d).
SCENE_CHAIN_ID = -1


def _acquisition_cost(p_new: float, valence: float, v0: float) -> float:
    """spec 5.3: model cost = the novelty prior overcome =
    log(1/p_new) - log(1+|v|/v0) (the valence shift lowers the cost)."""
    return math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)


def _canonical_rel_key(key: tuple[int, int, str]) -> tuple[int, int, str]:
    """Pooled relation key: unordered concept pair, canonical order
    (min, max); same-concept pairs pool automatically (spec 4.3)."""
    ca, cb, rtype = key
    return (min(ca, cb), max(ca, cb), rtype)


# =========================================================================
# The birth table (spec 5.2) as constructor functions
# =========================================================================


def acquire_feature_edge(concept: Concept, ftype: str,
                         value: Optional[float], background,
                         journal, chain_id: int, tick: int) -> None:
    """Birth-table row 2 on a successful match's unexplained present
    feature (spec 5.1 first rung; no test -- liberal acquisition is safe
    because influence is bounded by w_e).

    Presence = innate (1,1) + presence/absence tally of ftype over C's
    retained instances INCLUDING the current one. CONVENTION: the caller
    invokes this BEFORE appending the current instance record, so the
    current datum is counted present here exactly once (IC-20a):
    founding (2,1); on-match with m_inst prior instances lacking f gives
    (2, 1+m_inst), automatically skeptical in proportion to history."""
    n_present = 0
    n_absent = 0
    for rec in concept.instances:
        present, _ = rec.features.get(ftype, (False, None))
        if present:
            n_present += 1
        else:
            n_absent += 1
    presence = BetaCount(a=1.0 + n_present + 1.0, b=1.0 + n_absent)
    ng = None
    if value is not None:
        sigma = background.sigma_f(ftype)
        # NG = novelty-prior posterior under the founding datum (row 2)
        ng = NGSummary(mu=value, kappa=1.0, alpha=1.0, beta=sigma * sigma)
    edge = ValueEdge(presence=presence, ng=ng,
                     w_e=background.pi_f(ftype), last_touch_event=tick)
    concept.feature_edges[ftype] = edge
    # pre_state None marks a created structure (rollback = delete)
    journal.record_edge(chain_id, concept.concept_id,
                        ("feature", ftype), None, value)


def acquire_relation_edge(context: ContextNode, key: tuple[int, int, str],
                          value: float, background,
                          journal, chain_id: int, tick: int,
                          ontology=None) -> None:
    """Birth-table row 2 with the relation extractor's sigma: a
    first-class RelationshipNode (ruling #11; round 5 R1) -- relation
    type + argument Concept references + the NG value law -- registered
    in the ontology, plus the Context-to-Relationship AGGREGATION edge
    carrying the Beta presence/criteriality and w_e (spec 5.1 EDGE rung
    "including new relation ValueEdges within an EXISTING context";
    IC-10, IC-15).

    Keys are canonicalized for pooling. If the aggregation already
    exists (a second same-key measurement in one snapshot among pooled
    same-concept pairs), the datum FOLDS: one verbatim NG update and one
    presence confirmation, journaled with pre-states (IC-20b).
    `ontology` mints/registers the RelationshipNode; None (staged-build
    caller) falls back to an unregistered node (R5-R1)."""
    key = _canonical_rel_key(key)
    rtype = key[2]
    sigma = background.sigma_f(rtype)
    existing = context.relation_edges.get(key)
    if existing is not None:
        # Fold: journaled per component WITH the mutated state object as
        # the edge-key tail so rollback is real (round 3, IC-F1-11: the
        # round-1 composite (pre_presence, pre_ng) record had no target
        # object and restored nothing).
        if existing.ng is not None:
            pre_ng = existing.ng.update(value, sigma)
            journal.record_edge(chain_id, context.context_id,
                                ("relation", key, "ng", existing.ng),
                                pre_ng, value)
        pre_presence = existing.presence.observe(True)
        journal.record_edge(chain_id, context.context_id,
                            ("relation", key, "presence", existing.presence),
                            pre_presence, True)
        return
    ng = NGSummary(mu=value, kappa=1.0, alpha=1.0, beta=sigma * sigma)
    if ontology is not None:
        rel = ontology.new_relationship(rtype, (key[0], key[1]), ng)
    else:  # staged-build fallback: node unregistered
        from .graph import RelationshipNode
        rel = RelationshipNode(rel_id=0, relation_type=rtype,
                               args=(key[0], key[1]), ng=ng)
    # R5-R1b: base-rate counter founded at this snapshot (m_meas = 1 at
    # birth_S = the current global snapshot clock; q_C-form analog).
    rel.m_meas = 1.0
    rel.birth_S = background.n_snapshots()
    edge = RelAggregation(
        rel=rel,
        presence=BetaCount(a=2.0, b=1.0),
        w_e=background.pi_f(rtype),
        last_touch_event=tick,
    )
    context.relation_edges[key] = edge
    journal.record_edge(chain_id, context.context_id,
                        ("relation", key), None, value)


def acquire_scene_edge(context: ContextNode, ftype: str, value: float,
                       is_delta: bool, background,
                       journal, chain_id: int, tick: int) -> None:
    """PROTOTYPE (round 6, R6-C-3): scene edges are tex-absent
    structure; under --config as-written the learner's escape-locus
    payload never names a scene channel and this is never called.
    F1-A part A (round 3): scene value/delta ValueEdge on a matched
    context -- the spec 5.1 EDGE rung extended to scene channels ('match
    succeeded, but the snapshot contains pooled measurements with no
    edge on K'; no test: influence bounded by w_e). Birth-table row 2
    for values (x, 1, 1, sigma_f^2); row 4 for deltas
    (d, 1, 1, 2*sigma_f^2). One datum per (type, snapshot); a second
    same-snapshot call cannot occur (the pooled reading is unique)."""
    edges = context.scene_delta_edges if is_delta else context.scene_edges
    if ftype in edges:
        return  # already acquired (the escape locus only names missing)
    sigma = background.sigma_f(ftype)
    if is_delta:
        ng = NGSummary(mu=value, kappa=1.0, alpha=1.0,
                       beta=2.0 * sigma * sigma)
    else:
        ng = NGSummary(mu=value, kappa=1.0, alpha=1.0, beta=sigma * sigma)
    edges[ftype] = ValueEdge(presence=BetaCount(a=2.0, b=1.0), ng=ng,
                             w_e=background.pi_f(ftype),
                             last_touch_event=tick)
    journal.record_edge(chain_id, context.context_id,
                        ("scene_delta" if is_delta else "scene", ftype),
                        None, value)


def acquire_count_rung(context: ContextNode, concept_id: int, rung: int,
                       journal, chain_id: int, tick: int) -> None:
    """Birth-table row 6 rung state: missing ladder rung(s) one-shot
    (spec 4.3: "first sight of count k creates rungs 1..k one-shot; a
    later k+1-th instance acquires rung k+1"). Each new rung is (2,1) =
    innate (1,1) + the founding snapshot tally. The cheapest rung of the
    acquisition ladder: an edge."""
    ladder = context.member_ladders.setdefault(concept_id, [])
    while len(ladder) < rung:
        ladder.append(BetaCount(a=2.0, b=1.0))
        journal.record_edge(chain_id, context.context_id,
                            ("rung", concept_id, len(ladder)), None, None)


def acquire_transform(concept: Concept, context_id: int,
                      transform_type: str, deltas: dict[str, float],
                      background, journal,
                      chain_id: int, tick: int,
                      mispredicting: Optional[Transform] = None) -> Transform:
    """Birth-table rows 3+4: transform one-shot on an unexplained delta
    (spec 5.1). Presence on the (C,K) edge = (2,1) -- predictive 2/3, so
    a fresh transform fires on the very next encounter via argmax (no
    dead zone). Each delta channel: NG = (d, 1, 1, 2*sigma_f^2). If an
    existing transform mispredicted, it takes the b += 1 debit AND the
    observed transform is acquired alongside; the smoothed birth state
    2/3 keeps a debited incumbent (e.g. (10,2) -> 0.83) above a fresh
    rival, curing the one-noisy-frame flip."""
    if mispredicting is not None:
        pre = (mispredicting.presence.a, mispredicting.presence.b)
        mispredicting.presence.b += 1.0  # the debit (spec 5.1)
        # BUG-10 fix (round 4): state object appended so rollback is
        # real (IC-F1-11 defect; descriptor head unchanged).
        journal.record_edge(
            chain_id, concept.concept_id,
            ("transform_debit", context_id, mispredicting.transform_type,
             mispredicting.presence),
            pre, None)
    channels = {}
    for ftype, d in deltas.items():
        sigma = background.sigma_f(ftype)
        channels[ftype] = NGSummary(mu=d, kappa=1.0, alpha=1.0,
                                    beta=2.0 * sigma * sigma)
    t = Transform(transform_type=transform_type,
                  presence=BetaCount(a=2.0, b=1.0),
                  channels=channels, last_used_tick=tick)
    # RIVALS OF ONE TYPE COEXIST (spec 5.1: "the observed transform is
    # acquired ALONGSIDE" the debited incumbent, and spec 7.1 selects by
    # argmax over smoothed criteriality WITHIN a type -- both are empty
    # if a fresh transform overwrites its own type's incumbent). The
    # contract keys Concept.transforms by tuple[int, str], so the second
    # element carries a rival discriminator while Transform.transform_type
    # stays the semantic type that 7.1 groups by. Integration fix IG-4.
    key = (context_id, transform_type)
    n = 1
    while key in concept.transforms:
        n += 1
        key = (context_id, "%s#%d" % (transform_type, n))
    concept.transforms[key] = t
    journal.record_edge(chain_id, concept.concept_id,
                        ("transform", key[0], key[1]),
                        None, dict(deltas))
    return t


def acquire_concept(token: LearnerToken, ontology,
                    background, journal,
                    chain_id: int, tick: int) -> Concept:
    """Birth-table row 5: the acquired structure IS the winning novelty
    hypothesis's posterior (spec 5.2). Row-2 edges for every present
    feature (founding (2,1), w_e = pi_f, NG = the one-datum novelty
    posterior (x, 1, 1, sigma_f^2)); the founding instance record (the
    instance edge, row 3 semantics); absent types remain implicit in the
    background, which the same event sculpts (learner step 1).
    AttendanceLedger accounting (on_created N1~ increment + founding
    on_first_binding, E4) is the CALLER's -- learner.py owns ALL ledger
    calls (LC-4; R5-G-1 fix: the calls that lived here double-counted
    every birth). Membership and relation edges into the committed
    context follow the same snapshot's context verdict (IC-15), via the
    scene-level escape_locus call."""
    cid = ontology.new_concept_id()
    concept = Concept(concept_id=cid)
    concept.provenance = "spawn"
    concept.provenance_tick = tick
    for ftype, (present, value) in token.features.items():
        if not present:
            continue
        ng = None
        if value is not None:
            sigma = background.sigma_f(ftype)
            ng = NGSummary(mu=value, kappa=1.0, alpha=1.0,
                           beta=sigma * sigma)
        concept.feature_edges[ftype] = ValueEdge(
            presence=BetaCount(a=2.0, b=1.0), ng=ng,
            w_e=background.pi_f(ftype), last_touch_event=tick)
    concept.instances.append(InstanceRecord(
        tick=tick, chain_id=chain_id, features=dict(token.features)))
    ontology.concepts[cid] = concept
    # Ledger accounting (on_created + founding on_first_binding) and the
    # paired journal.record_ledger_event are the learner's (LC-4).
    journal.record_created(chain_id, cid)
    return concept


def acquire_context(verdicts: list[Verdict], relations: list[RelationObs],
                    ontology, background,
                    journal, tick: int,
                    scene_values: Optional[dict[str, float]] = None,
                    scene_deltas: Optional[dict[str, float]] = None
                    ) -> ContextNode:
    """Birth-table row 6: one-shot context when nu_K wins the 4.1 argmax
    (spec 5.1 last rung). Member count-ladder rungs 1..k_C at (2,1) for
    the observed multiplicities; relation ValueEdges datum-seeded per
    row 2 (pooled canonical keys; extra same-key measurements fold);
    scene value/delta edges datum-seeded from the founding snapshot's
    pooled readings (F1-A round 3, rows 2/4 -- the row-6 seeding of
    f1-evaluation.md step 1). The episodic + action edge from the
    predecessor and the Significance ValueEdge (if a valence signal is
    present) are written by the CALLER at snapshot-close step e (IC-20e):
    this signature carries neither the predecessor nor the valence."""
    kid = ontology.new_context_id()
    context = ContextNode(context_id=kid)
    tok2c: dict[int, int] = {}
    counts: dict[int, int] = {}
    for v in verdicts:
        cid = v.interpretation.concept_id
        if cid is None:
            continue
        cid = ontology.resolve(cid)
        tok2c[v.token_idx] = cid
        counts[cid] = counts.get(cid, 0) + 1
    for cid, k in counts.items():
        context.member_ladders[cid] = [
            BetaCount(a=2.0, b=1.0) for _ in range(k)]
    for r in relations:
        ca = tok2c.get(r.i)
        cb = tok2c.get(r.j)
        if ca is None or cb is None:
            continue
        acquire_relation_edge(context, (ca, cb, r.name), r.value,
                              background, journal, SCENE_CHAIN_ID, tick,
                              ontology=ontology)
    for ftype, x in sorted((scene_values or {}).items()):
        acquire_scene_edge(context, ftype, x, False, background, journal,
                           SCENE_CHAIN_ID, tick)
    for ftype, d in sorted((scene_deltas or {}).items()):
        acquire_scene_edge(context, ftype, d, True, background, journal,
                           SCENE_CHAIN_ID, tick)
    ontology.contexts[kid] = context
    # Ledger accounting (on_created + tenure-start on_first_binding) and
    # the paired journal.record_ledger_event are the learner's (LC-4).
    journal.record_created(SCENE_CHAIN_ID, kid)
    return context


# =========================================================================
# The escape-locus ladder (spec 5.1) -- the single dispatch point
# =========================================================================


def _normalize(unexplained: dict[int, Any]) -> dict[int, Any]:
    """Accept learner.py's LC-5 payload shape as well as this module's
    IC-20c shape (integration, IC-20h). Pure re-shaping: every locus is
    preserved, none is invented.

      features      {ftype: value}          -> [(ftype, value), ...]
      deltas        {ftype: delta}          -> one transform locus per
                                              channel, transform_type =
                                              the channel name (MM-7's
                                              convention: an outcome key
                                              is both transform type and
                                              delta channel), mispredicting
                                              taken from the sibling dict
      missing_rungs {cid: [rung, ...]}      -> count_rungs [(cid, max)]"""
    out: dict[int, Any] = {}
    scene = dict(unexplained.get(-1, {}) or {})
    ctx_id = scene.get("context_id")
    if "missing_rungs" in scene and "count_rungs" not in scene:
        scene["count_rungs"] = [
            (cid, max(rungs)) for cid, rungs
            in sorted((scene.get("missing_rungs") or {}).items())
            if rungs]
    if -1 in unexplained:
        out[-1] = scene
    for idx, loc in unexplained.items():
        if idx < 0:
            continue
        loc = dict(loc or {})
        feats = loc.get("features")
        if isinstance(feats, dict):
            loc["features"] = sorted(feats.items())
        d = loc.get("deltas")
        if isinstance(d, dict) and "transform_type" not in d:
            mis = loc.get("mispredicting") or {}
            loc["transforms"] = [
                {"transform_type": ftype,
                 "deltas": {ftype: delta},
                 "context_id": ctx_id,
                 "mispredicting": mis.get(ftype)}
                for ftype, delta in sorted(d.items())]
        elif isinstance(d, dict):
            loc["transforms"] = [d]
        out[idx] = loc
    return out


def escape_locus(verdicts: list[Verdict], unexplained: dict[int, Any],
                 ontology, background,
                 journal, tick: int) -> list[EventRecord]:
    """Smallest-structure-first dispatch at snapshot close: edge <
    transform < concept < context (spec 5.1). Processes whatever loci
    the learner localized, strictly in ladder order within one call; the
    learner may call it more than once per snapshot close as loci become
    known (step 6c count rungs, step 6d token verdicts, step 6e context
    verdict per IC-15) -- the payload keys make each call explicit
    (IC-20c).

    unexplained payload (keys are token_idx >= 0, or -1 = scene level):

      token entry (verdict-aligned by token_idx):
        "chain_id":  int
        "concept_id": int  -- the matched concept (edge/transform loci)
        "features":  [(ftype, value_or_None), ...]      EDGE tier
        "deltas":    {"transform_type": str,            TRANSFORM tier
                      "deltas": {ftype: float},
                      "context_id": int,
                      "mispredicting": Transform | None}
        "novel":     {"token": LearnerToken,            CONCEPT tier
                      "score_novelty": float,
                      "best_existing_id": int | None,
                      "best_existing_score": float | None}

      scene entry (key -1):
        "context_id":  int | None -- committed context for edge writes
        "chain_id":    int | None -- context-chain journal tag for
                       scene-level writes (F1-A round 3; default -1)
        "relations":   [((ca, cb, rtype), value), ...]  EDGE tier
        "count_rungs": [(concept_id, k), ...]           EDGE tier
        "scene_values": [(ftype, x), ...]               EDGE tier (F1-A)
        "scene_deltas": [(ftype, d), ...]               EDGE tier (F1-A)
        "nu_context":  {"score_novelty": float}         CONTEXT tier
        "scene_relations": [RelationObs, ...] -- for context birth
      ("relations"/"count_rungs" target the committed incumbent and are
      mutually exclusive with "nu_context", whose birth writes its own.)

    Emitted NoveltyWon events carry best_existing_id/score: they ARE the
    near-spawn merge-test trigger (spec ledger: test partner = the
    argmax runner-up on the founding token); the learner feeds them to
    merge.near_spawn_test (IC-20c). Verdict interpretations of novelty
    tokens are patched in place with the born concept id -- the acquired
    structure is the winning hypothesis, so the verdict resolves to it.

    INTEGRATION (IC-20h): learner.py writes the LC-5 shape of the same
    payload -- "features" as {ftype: value}, "deltas" as {ftype: delta}
    with a sibling "mispredicting" {ftype: Transform}, and the scene's
    rungs as "missing_rungs" {concept_id: [rung, ...]}. _normalize maps
    that shape onto the schema above before any tier runs; both shapes
    mean exactly the same acquisitions."""
    unexplained = _normalize(unexplained)
    events: list[EventRecord] = []
    by_token = {v.token_idx: v for v in verdicts}
    scene = unexplained.get(-1, {})
    token_items = sorted(
        (idx, loc) for idx, loc in unexplained.items() if idx >= 0)

    ctx = None
    ctx_id = scene.get("context_id")
    if ctx_id is not None:
        # BUG-11 family (round 4): a CONTEXT id resolves through the
        # context alias table, never the concept table.
        ctx_id = ontology.resolve_context(ctx_id)
        ctx = ontology.contexts.get(ctx_id)

    def _concept_of(loc: dict) -> Optional[Concept]:
        cid = loc.get("concept_id")
        if cid is None:
            return None
        return ontology.concepts.get(ontology.resolve(cid))

    # -- TIER 1: EDGES (feature edges, relation edges, count rungs) ------
    for idx, loc in token_items:
        features = loc.get("features")
        if not features:
            continue
        concept = _concept_of(loc)
        if concept is None:
            continue
        chain = loc.get("chain_id", SCENE_CHAIN_ID)
        for ftype, value in features:
            acquire_feature_edge(concept, ftype, value, background,
                                 journal, chain, tick)
            events.append(EdgeAcquired(
                tick=tick, concept_id=concept.concept_id,
                edge_kind="feature", type=ftype))
    scene_chain = scene.get("chain_id")
    if scene_chain is None:
        scene_chain = SCENE_CHAIN_ID
    if ctx is not None:
        for key, value in scene.get("relations", []):
            acquire_relation_edge(ctx, key, value, background,
                                  journal, scene_chain, tick,
                                  ontology=ontology)
            events.append(EdgeAcquired(
                tick=tick, concept_id=ctx.context_id,
                edge_kind="relation", type=key[2]))
        for cid, k in scene.get("count_rungs", []):
            cid = ontology.resolve(cid)
            had = len(ctx.member_ladders.get(cid, []))
            acquire_count_rung(ctx, cid, k, journal, scene_chain, tick)
            for j in range(had + 1, k + 1):
                events.append(EdgeAcquired(
                    tick=tick, concept_id=ctx.context_id,
                    edge_kind="rung", type="%d:%d" % (cid, j)))
        for ftype, x in scene.get("scene_values", []):
            acquire_scene_edge(ctx, ftype, x, False, background, journal,
                               scene_chain, tick)
            events.append(EdgeAcquired(
                tick=tick, concept_id=ctx.context_id,
                edge_kind="scene", type=ftype))
        for ftype, d in scene.get("scene_deltas", []):
            acquire_scene_edge(ctx, ftype, d, True, background, journal,
                               scene_chain, tick)
            events.append(EdgeAcquired(
                tick=tick, concept_id=ctx.context_id,
                edge_kind="scene_delta", type=ftype))

    # -- TIER 2: TRANSFORMS ----------------------------------------------
    for idx, loc in token_items:
        for d in loc.get("transforms") or ():
            concept = _concept_of(loc)
            if concept is None:
                continue
            ctx_for_t = d.get("context_id")
            if ctx_for_t is None:
                ctx_for_t = -1  # context-unknown marginal (MM-7)
            acquire_transform(concept, ctx_for_t, d["transform_type"],
                              d["deltas"], background, journal,
                              loc.get("chain_id", SCENE_CHAIN_ID), tick,
                              mispredicting=d.get("mispredicting"))
            events.append(TransformAcquired(
                tick=tick, concept_id=concept.concept_id,
                context_id=ctx_for_t,
                transform_type=d["transform_type"]))

    # -- TIER 3: CONCEPTS (novelty won the token argmax) -----------------
    # NOTE (R5-G-1): like tier 4, this rung is unexercised by the landed
    # learner (novelty births happen at verdict time via
    # _acquire_novelty). AttendanceLedger accounting for any birth here
    # is the learner's duty (LC-4): acquisition.py never touches the
    # ledger.
    for idx, loc in token_items:
        nv = loc.get("novel")
        if not nv:
            continue
        chain = loc.get("chain_id", SCENE_CHAIN_ID)
        concept = acquire_concept(nv["token"], ontology, background,
                                  journal, chain, tick)
        verdict = by_token.get(idx)
        if verdict is not None:
            verdict.interpretation.concept_id = concept.concept_id
        events.append(NoveltyWon(
            tick=tick, token_idx=idx, chain_id=chain,
            new_concept_id=concept.concept_id,
            score_novelty=nv.get("score_novelty", 0.0),
            best_existing_id=nv.get("best_existing_id"),
            best_existing_score=nv.get("best_existing_score")))

    # -- TIER 4: CONTEXT (nu_K won the context argmax) -------------------
    # NOTE (R5-G-2): the landed learner births contexts directly in
    # _context_step and never passes "nu_context", so this rung is
    # currently unexercised. It is kept ALIGNED with the live birth
    # path (row-6 scene value/delta seeding from the payload's pooled
    # readings); AttendanceLedger accounting for the newborn context is
    # the caller's duty (LC-4), exactly as on the live path.
    if scene.get("nu_context"):
        context = acquire_context(verdicts, scene.get("scene_relations", []),
                                  ontology, background, journal, tick,
                                  dict(scene.get("scene_values", [])),
                                  dict(scene.get("scene_deltas", [])))
        events.append(ContextAcquired(
            tick=tick, context_id=context.context_id,
            n_members=len(context.member_ladders)))

    return events


# =========================================================================
# Hierarchy extension (Stage C, IMPL-4): acquisition-as-new-child,
# encounter arbitration (staged), attendance apportionment, bifurcation
# sibling attachment (AMD 2.4, 4.4, 5.1-5.3, 6 pin; DECISION 8/12/22/26)
# =========================================================================


def sequential_floored_value_replay(values: list[float],
                                    sigma_f: float) -> NGSummary:
    """The PINNED founding replay (AMD 2.4 / DECISION 4): the verbatim
    tex update applied datum by datum in record order from the declared
    novelty value prior, with the beta floor enforced at every step
    (NGSummary.update does exactly that). The closed form
    (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) is the no-floor-contact
    special case; where they disagree, this sequential replay wins."""
    ng = NGSummary.novelty_prior(sigma_f)
    for x in values:
        ng.update(x, sigma_f)
    return ng


def encounter_records(concept: Concept, track) -> list[InstanceRecord]:
    """The track's records committed at `concept` during the current
    encounter (FILL-1 boundary): matched by chain id from the encounter
    start tick onward. Under AMD 5.2 rule 1 these live in the KIND's
    store until the arbitration routes them."""
    return [r for r in concept.instances
            if r.chain_id == track.chain_id
            and r.tick >= track.encounter_start_tick]


def prequential_shadow(records: list[InstanceRecord],
                       parent_eff: dict[str, tuple[int, Any]],
                       background
                       ) -> tuple[float, float, dict[str, float],
                                  dict[str, float]]:
    """AMD 4.4/5.2: the prequential shadow of the encounter record --
    a virtual fresh child grown datum by datum, each datum scored by
    the posterior over the data before it; ties with LLR(P; .) at
    datum 1 and gains exactly where the record diverges from the kind.

    VALUE channels only (MOD-2): a newborn's presence structure IS the
    parent's (it holds nothing but the inheritance link), so presence
    terms cancel between the fresh-child and match-P hypotheses;
    divergence lives in the value laws. Returns (l_parent, l_shadow,
    W_over per channel, eta per channel) over the record, where W_over
    is the AMD 4.4 stream summed at record grain and eta its
    self-measured running mean absolute increment (the birth-time band
    proxy of MOD-2)."""
    l_parent = 0.0
    l_shadow = 0.0
    w_over: dict[str, float] = {}
    inc_sum: dict[str, float] = {}
    inc_n: dict[str, int] = {}
    virtual: dict[str, NGSummary] = {}
    for rec in records:
        for ftype, (present, x) in rec.features.items():
            if not present or x is None:
                continue
            sigma = background.sigma_f(ftype)
            holder = parent_eff.get(ftype)
            if holder is not None and holder[1].ng is not None:
                lp = (holder[1].ng.logpdf(x, sigma)
                      - background.log_p0(ftype))
            else:
                lp = 0.0  # channel cancels against the base measure
            virt = virtual.get(ftype)
            if virt is None:
                ls = lp  # datum 1 ties with LLR(P; .) (AMD 5.2)
                virtual[ftype] = NGSummary.birth(x, sigma)
            else:
                ls = virt.logpdf(x, sigma) - background.log_p0(ftype)
                virt.update(x, sigma)
            l_parent += lp
            l_shadow += ls
            d = ls - lp
            w_over[ftype] = w_over.get(ftype, 0.0) + d
            inc_sum[ftype] = inc_sum.get(ftype, 0.0) + abs(d)
            inc_n[ftype] = inc_n.get(ftype, 0) + 1
    eta = {f: (inc_sum[f] / inc_n[f] if inc_n[f] else 0.0)
           for f in w_over}
    return l_parent, l_shadow, w_over, eta


def arbitrate_encounter_records(track, parent_id: int, ontology,
                                background, valence: float, v0: float
                                ) -> Optional[EncounterVerdict]:
    """STAGED realization of the AMD 5.2 encounter-close arbitration
    (MOD-2), used when IMPL-1's hierarchy.arbitrate_encounter is
    absent.
    Compares, over the encounter record: (i) each existing child of P
    on override terms (track-continuity term omitted -- MOD-2 records
    the deviation), (ii) P itself, (iii) fresh child of P at
    log p_new_P + shadow(record) + log(1 + |v|/v0). Likelihood +
    override terms ONLY (the draft's stated 5.2 form; under MOD-1 =
    DECISION 22(ii) the prior fix lives in the attendance masses, not
    here). TIES NEVER WRITE INTO A CHILD (rule 3): a child or the
    fresh child must STRICTLY beat P. Returns None with no record.
    The verdict carries two staged extras as attributes:
    override_channels (record channels already clearing the 4.4 band,
    for birth-time replay founding) and nominate_partner (the SM-8
    near-spawn partner: the arbitration runner-up)."""
    from . import matching  # deferred: no cycle at import time
    rid = ontology.resolve(parent_id)
    parent = ontology.concepts.get(rid)
    if parent is None:
        return None
    records = encounter_records(parent, track)
    if not records:
        return None
    parent_eff = matching.effective_active_edges(ontology, rid)
    l_parent, l_shadow, w_over, eta = prequential_shadow(
        records, parent_eff, background)

    # (i) existing children, on override terms over the same record.
    best_child_id: Optional[int] = None
    best_child_s = float("-inf")
    for kid in matching.live_children_of(ontology, rid):
        child = ontology.concepts.get(kid)
        if child is None:
            continue
        delta = 0.0
        for rec in records:
            for ftype, (present, x) in rec.features.items():
                if not present or x is None:
                    continue
                edge = child.feature_edges.get(ftype)
                if edge is None or edge.w_e < 0.5 or edge.ng is None:
                    continue
                sigma = background.sigma_f(ftype)
                t_child = (edge.ng.logpdf(x, sigma)
                           - background.log_p0(ftype))
                holder = parent_eff.get(ftype)
                if holder is not None and holder[1].ng is not None:
                    t_parent = (holder[1].ng.logpdf(x, sigma)
                                - background.log_p0(ftype))
                else:
                    t_parent = 0.0
                delta += t_child - t_parent
        s = l_parent + delta
        if s > best_child_s:
            best_child_id, best_child_s = kid, s

    # (iii) the fresh child (AMD 5.2 item iii).
    ledger = ontology.concept_ledger
    p_new_under = getattr(ledger, "p_new_under", None)
    p_new_p = (p_new_under(rid) if callable(p_new_under)
               else ledger.p_new())
    s_fresh = (math.log(p_new_p) + l_shadow
               + math.log(1.0 + abs(valence) / v0))

    s_parent = l_parent
    winner_kind, winner_id, s_winner = "parent", rid, s_parent
    if best_child_id is not None and best_child_s > s_winner:
        winner_kind, winner_id, s_winner = ("child", best_child_id,
                                            best_child_s)
    if s_fresh > s_winner:  # strict: ties never write into a child
        winner_kind, winner_id, s_winner = "fresh_child", None, s_fresh

    verdict = EncounterVerdict(winner_kind=winner_kind,
                               winner_id=winner_id, s_winner=s_winner,
                               s_parent=s_parent, s_fresh_child=s_fresh)
    # Staged extras (MOD-2): band-cleared channels for birth founding
    # (AMD 5.2: "overrides founded immediately by replay wherever the
    # record already clears the 4.4 band"), and the SM-8 near-spawn
    # partner (the arbitration runner-up; an ancestor partner routes to
    # the dissolution monitor at the pool).
    verdict.override_channels = sorted(
        f for f, w in w_over.items() if w > eta.get(f, 0.0))
    verdict.nominate_partner = (best_child_id if best_child_id is not None
                                else rid)
    return verdict


def acquire_fresh_child(parent: Concept, ontology, background, journal,
                        chain_id: int, tick: int,
                        records: list[InstanceRecord],
                        override_channels: tuple = ()) -> Concept:
    """Birth row for the fresh-child rung (AMD 5.2 win of hypothesis
    (iii); ESCAPE_LADDER rung 'fresh_child_concept', DECISION 8): a new
    Concept holding nothing but its inheritance link -- strictly
    smaller structure than a full founding edge set -- whose divergent
    record becomes its founding record (it NEVER sculpts P's shared
    edges), with overrides founded immediately by the pinned sequential
    floored replay on the channels the record already clears the 4.4
    band for. The inheritance link is (2,1) and EXEMPT from sculpting
    (AMD 2.4). AttendanceLedger accounting (on_created +
    on_first_binding, and LocalizedNovelty.on_child_created where
    landed) is the CALLER's (LC-4)."""
    cid = ontology.new_concept_id()
    child = Concept(concept_id=cid)
    child.provenance = "spawn"
    child.provenance_counterpart = parent.concept_id
    child.provenance_tick = tick
    child.parent_link = InheritanceLink(
        parent_id=parent.concept_id, presence=BetaCount(a=2.0, b=1.0),
        created_tick=tick, created_by="fresh_child", counterpart=chain_id)
    if getattr(parent, "child_ids", None) is None:
        parent.child_ids = []
    parent.child_ids.append(cid)
    for rec in records:
        child.instances.append(rec)
    for ftype in override_channels:
        values = [rec.features[ftype][1] for rec in records
                  if rec.features.get(ftype, (False, None))[0]
                  and rec.features[ftype][1] is not None]
        if not values:
            continue
        sigma = background.sigma_f(ftype)
        n_present = sum(
            1 for rec in records
            if rec.features.get(ftype, (False, None))[0])
        child.feature_edges[ftype] = ValueEdge(
            presence=BetaCount(a=1.0 + n_present,
                               b=1.0 + (len(records) - n_present)),
            ng=sequential_floored_value_replay(values, sigma),
            w_e=background.pi_f(ftype), last_touch_event=tick)
    ontology.concepts[cid] = child
    journal.record_created(chain_id, cid)
    return child


def route_records_to_child(parent: Concept, child: Concept,
                           records: list[InstanceRecord],
                           retained_cap: int = 64) -> int:
    """AMD 5.2: the journal commits under the winner -- an existing
    child winning the arbitration claims the encounter's records from
    the kind's store (records are single-storage data; the sculpt-
    overlay re-keying is IMPL-1's journaled-move machinery and is NOT
    replayed here -- MOD-2 records the staged gap). Returns the number
    of records moved."""
    moved = 0
    for rec in records:
        try:
            parent.instances.remove(rec)
        except ValueError:
            continue
        child.instances.append(rec)
        moved += 1
    while len(child.instances) > retained_cap:
        child.instances.pop(0)  # FIFO cap, IC-7
    return moved


def apportion_attendance_at_hoist(ledger, parent_id: int,
                                  child_ids: list[int]) -> float:
    """DECISION 22 remedy (ii), MOD-1 (supersedes FILL-7): found a
    hoist parent's attendance by a CONSERVED transfer of part of its
    children's decayed masses -- each historical attendance event
    counted exactly once, on exactly one node -- closing the AMD 4.2
    bootstrap trap (mature children at Delta_max ~ 3.9 nats over an
    a~ ~ 1 parent, with misroutes feeding the gap forever). Amends
    AMD 7.3 item 4 ("a hoist moves NO attendance") exactly as
    DECISION 22(ii) prescribes; the hoist transaction (IMPL-2
    founding.py) and any staged hoist executor call THIS entry point.

    OPERATIVE realization: IMPL-1's AttendanceLedger.apportion_to_parent
    (graph.py; each child transfers HALF its mass under the DECISION-2
    uniform structural placement prior -- global and per-context masses,
    exactly conserved). STAGED fallback (ledger without the method):
    the parent receives T = max over children of a~_c (a lower bound on
    the kind's distinct attendance episodes -- never a double count),
    funded proportionally from the children, global masses only.
    Returns the parent's received mass."""
    delegate = getattr(ledger, "apportion_to_parent", None)
    if callable(delegate):
        before = {cid: 0.0 for cid in child_ids}
        for cid in child_ids:
            s = ledger._structures.get(cid)
            if s is not None:
                before[cid] = max(0.0, ledger._decayed(s["a_raw"],
                                                       s["a_stamp"]))
        delegate(parent_id, child_ids)
        return sum(before.values()) / 2.0
    entries = {}
    masses = {}
    for cid in child_ids:
        s = ledger._structures.get(cid)
        if s is None:
            continue
        entries[cid] = s
        masses[cid] = max(0.0, ledger._decayed(s["a_raw"], s["a_stamp"]))
    total = sum(masses.values())
    if total <= 0.0:
        return 0.0
    t_transfer = max(masses.values())
    now = ledger.clock.events
    for cid, s in entries.items():
        keep = masses[cid] * (1.0 - t_transfer / total)
        s["a_raw"] = keep
        s["a_stamp"] = now
    p = ledger._structures.get(parent_id)
    if p is None:
        p = ledger._register(parent_id, n1_held=False)
    p["a_raw"] = (max(0.0, ledger._decayed(p["a_raw"], p["a_stamp"]))
                  + t_transfer)
    p["a_stamp"] = now
    ledger._z_dirty = True
    return t_transfer


def attach_bifurcation_sibling(ontology, newborn: Concept,
                               origin: Concept, tick: int) -> bool:
    """AMD DECISION 12 / 9.1 item 2: a bifurcation newborn is born AS A
    SIBLING of its split origin -- same parent, inheritance link tagged
    bifurcation -- and NON-EMPTY (the caller folds the shadow's record
    into the newborn's store in the same birth transaction, so D_i
    never evaluates over an empty store). When the origin is a ROOT the
    certified common structure has no home yet; the sibling attachment
    is then the certified-hoist executor's duty (IMPL-2 founding.py,
    SM-23) and this helper returns False."""
    link = getattr(origin, "parent_link", None)
    if link is None:
        return False
    pid = ontology.resolve(link.parent_id)
    parent = ontology.concepts.get(pid)
    if parent is None:
        return False
    newborn.parent_link = InheritanceLink(
        parent_id=pid, presence=BetaCount(a=2.0, b=1.0),
        created_tick=tick, created_by="bifurcation",
        counterpart=origin.concept_id)
    if getattr(parent, "child_ids", None) is None:
        parent.child_ids = []
    parent.child_ids.append(newborn.concept_id)
    return True


# =========================================================================
# Self-test (Stage C, IMPL-4): the abstraction document's founding
# states (AMD 2.4 pinned replay), fresh-child birth, the DECISION 22
# apportionment closure, and the AMD 5.2 arbitration on a worked record.
# =========================================================================

if __name__ == "__main__":
    import sys

    from .graph import Ontology
    from .background import Background
    from .interfaces import ExtractorSpec, Track

    def check(name, cond):
        status = "ok" if cond else "FAIL"
        print("  [%s] %s" % (status, name))
        return cond

    ok = True
    print("acquisition.py self-test")

    # 1. AMD 2.4 founding states: sequential floored replay equals the
    # closed form (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) in the
    # no-floor-contact case ...
    sigma = 0.08
    values = [0.10, 0.30, 0.62]
    xbar = sum(values) / 3.0
    s_dev = sum((x - xbar) ** 2 for x in values)
    ng = sequential_floored_value_replay(values, sigma)
    closed = (xbar, 3.0, 0.5 + 1.5, sigma * sigma + s_dev / 2.0)
    got = (ng.mu, ng.kappa, ng.alpha, ng.beta)
    ok &= check("pinned replay = closed form (no floor contact): "
                "(%.4f, %.1f, %.1f, %.6f)" % got,
                all(abs(a - b) < 1e-12 for a, b in zip(got, closed)))
    # ... and the beta floor engages on quantization-grain repeats
    # (batch-then-floor is NOT the same operation; sequential wins).
    ng_rep = sequential_floored_value_replay([0.10] * 6, sigma)
    ok &= check("beta floor enforced at every step on repeated readings "
                "(beta %.6f >= alpha*sigma^2 %.6f)"
                % (ng_rep.beta, ng_rep.alpha * sigma * sigma),
                ng_rep.beta >= ng_rep.alpha * sigma * sigma - 1e-15)

    # 2. Fresh-child birth (AMD 5.2 / 2.4).
    exts = [ExtractorSpec("f_shared", 0.0, 1.0, sigma),
            ExtractorSpec("f_div", 0.0, 1.0, sigma)]
    bg = Background(exts, [])
    for _ in range(10):
        bg.sculpt_token(["f_shared", "f_div"])
    onto = Ontology()

    class _J:  # minimal journal stand-in for the birth row
        def record_created(self, chain_id, sid):
            pass

    p_id = onto.new_concept_id()
    P = Concept(concept_id=p_id)
    P.feature_edges["f_shared"] = ValueEdge(
        presence=BetaCount(a=10.0, b=2.0),
        ng=NGSummary(mu=0.5, kappa=8.0, alpha=4.0,
                     beta=4.0 * sigma * sigma * 2.0),
        w_e=0.9)
    onto.concepts[p_id] = P
    onto.concept_ledger.on_created(p_id)
    div_values = [0.80, 0.82, 0.81, 0.79, 0.815, 0.805]
    shared_values = [0.50, 0.62, 0.38, 0.55, 0.44, 0.51]  # kind spread
    recs = [InstanceRecord(tick=i, chain_id=7,
                           features={"f_shared": (True, shared_values[i]),
                                     "f_div": (True, v)})
            for i, v in enumerate(div_values)]
    child = acquire_fresh_child(P, onto, bg, _J(), 7, 3, recs,
                                override_channels=("f_div",))
    link = child.parent_link
    ok &= check("inheritance link founded at (2,1), sculpting-exempt, "
                "created_by=fresh_child",
                link is not None and (link.presence.a, link.presence.b)
                == (2.0, 1.0) and link.created_by == "fresh_child")
    ok &= check("parent registers the child; record folded into the "
                "child's store at birth",
                child.concept_id in P.child_ids
                and len(child.instances) == len(recs))
    want = sequential_floored_value_replay(div_values, sigma)
    got_ng = child.feature_edges["f_div"].ng
    ok &= check("override founded by the pinned replay over the record",
                got_ng is not None and abs(got_ng.mu - want.mu) < 1e-12
                and abs(got_ng.beta - want.beta) < 1e-12)
    ok &= check("no override on the convergent shared channel",
                "f_shared" not in child.feature_edges)

    # 3. DECISION 22(ii) conserved apportionment (FILL-10) closes the
    # AMD 4.2 worked counterexample: Fido and Rex at a~ = 100 each,
    # newborn Dogs at a~ ~ 1 -> prior gap log(101/2) ~ 3.92 nats.
    led = Ontology().concept_ledger
    for cid in (11, 12):
        led.on_created(cid)
        for _ in range(200):
            led.on_first_binding(cid, None)
    a_big = max(led._a_eff(11), led._a_eff(12))
    gap_before = math.log((a_big + 1.0) / (1.0 + 1.0))
    before_total = sum(
        max(0.0, led._decayed(s["a_raw"], s["a_stamp"]))
        for s in led._structures.values())
    t_moved = apportion_attendance_at_hoist(led, 99, [11, 12])
    after_total = sum(
        max(0.0, led._decayed(s["a_raw"], s["a_stamp"]))
        for s in led._structures.values())
    gap_after = max(
        math.log((led._a_eff(11) + 1.0) / (led._a_eff(99) + 1.0)),
        math.log((led._a_eff(12) + 1.0) / (led._a_eff(99) + 1.0)))
    ok &= check("worked gap before near Delta_max (%.2f nats; AMD 4.2 "
                "figure 3.92 at undecayed a~=100)" % gap_before,
                gap_before > 3.0)
    ok &= check("transfer is CONSERVED (mass before %.2f == after %.2f)"
                % (before_total, after_total),
                abs(before_total - after_total) < 1e-6)
    ok &= check("parent founded from the children's mass (MOD-1 "
                "half-mass delegate; received %.1f > 0)" % t_moved,
                t_moved > 0.0
                and abs(t_moved - before_total / 2.0) < 1e-6)
    ok &= check("bootstrap trap closed: prior gap child-over-parent "
                "now %.2f <= 0" % gap_after, gap_after <= 1e-9)

    # 4. AMD 5.2 arbitration on the worked record: divergent record ->
    # fresh child wins with the divergent channel band-cleared;
    # kind-consistent record -> P retains (kinds win glimpses). Fresh
    # childless parent + matured ledger (p_new must price the rung).
    onto2 = Ontology()
    p2_id = onto2.new_concept_id()
    P2 = Concept(concept_id=p2_id)
    P2.feature_edges["f_shared"] = ValueEdge(
        presence=BetaCount(a=10.0, b=2.0),
        ng=NGSummary(mu=0.5, kappa=8.0, alpha=4.0,
                     beta=4.0 * sigma * sigma * 2.0),
        w_e=0.9)
    P2.child_ids = []
    onto2.concepts[p2_id] = P2
    onto2.concept_ledger.on_created(p2_id)
    for _ in range(50):
        onto2.concept_ledger.on_first_binding(p2_id, None)
    tr = Track(chain_id=7, concept_id=p2_id, encounter_start_tick=0)
    P2.instances.extend(recs)
    v = arbitrate_encounter_records(tr, p2_id, onto2, bg, 0.0, 1.0)
    ok &= check("divergent encounter record -> fresh_child wins "
                "(s_fresh %.2f > s_parent %.2f)"
                % (v.s_fresh_child, v.s_parent),
                v is not None and v.winner_kind == "fresh_child")
    ok &= check("divergent channel clears the 4.4 band at birth grain",
                v is not None and v.override_channels == ["f_div"])
    ok &= check("near-spawn partner = arbitration runner-up (P; an "
                "ancestor pair routes to the dissolution monitor)",
                v is not None and v.nominate_partner == p2_id)
    tr2 = Track(chain_id=8, concept_id=p2_id, encounter_start_tick=0)
    recs2 = [InstanceRecord(tick=i, chain_id=8,
                            features={"f_shared": (True, 0.5 + d)})
             for i, d in enumerate([0.0, 0.01, -0.01])]
    P2.instances.extend(recs2)
    v2 = arbitrate_encounter_records(tr2, p2_id, onto2, bg, 0.0, 1.0)
    ok &= check("kind-consistent record -> P retains (ties never write "
                "into a child; s_fresh %.2f <= s_parent %.2f)"
                % (v2.s_fresh_child, v2.s_parent),
                v2 is not None and v2.winner_kind == "parent")

    # 5. Ladder placement (DECISION 8/26) is the contract constant.
    ok &= check("ESCAPE_LADDER = edge < transform < fresh-child concept "
                "< concept < fresh-child context < context",
                ESCAPE_LADDER == ("edge", "transform",
                                  "fresh_child_concept", "concept",
                                  "fresh_child_context", "context"))

    print("acquisition.py self-test: %s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
