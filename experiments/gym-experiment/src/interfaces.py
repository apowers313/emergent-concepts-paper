"""BINDING CONTRACT for the gym experiment (architecture.md Section 1).

Pure dataclasses and typed signatures ONLY -- no logic. Every module
under src/ must expose exactly the public classes and signatures declared
here (private helpers are free; changing a public signature requires
editing this file first). Docstrings cite the governing source:
  "spec"  = tmp/matching-clean-room/architecture-spec.md
  "arch"  = tmp/gym-experiment/architecture.md
  "IC-n"  = tmp/gym-experiment/implementation-choices.md entry n
  "I-n"   = proposals/critic-verdict.md Section 5 interface change n

Ground-truth isolation (arch Section 6): LearnerScene is the ONLY input
type the learner may consume, and gym_api.strip_and_shuffle is its ONLY
constructor. GymScene carries ground truth for the harness alone; learner
modules never import gym_api, gyms/, harness, or analysis.

ASCII only. Python 3.10. This file imports nothing but the stdlib.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Optional, Protocol

# =========================================================================
# 1. Registries (arch 2.1; spec E1 innate endowment; spec 11 ledger
#    "INNATE ENDOWMENT"; quantization_step per I5 / critic G2)
# =========================================================================


@dataclass
class ExtractorSpec:
    """One feature extractor's declared endowment (spec E1, ledger).

    R_f = hi - lo; sigma_f = calibrated noise floor. quantization_step is
    the machine-readable waiver of Delta_f <= sigma_f (I5): None means
    the channel is compliant; a float > sigma_f declares a deliberate
    violation (e.g. lattice-quantized displacement) that analysis.py must
    surface per channel.
    """

    name: str
    lo: float
    hi: float
    sigma_f: float
    quantization_step: Optional[float] = None


@dataclass
class RelationSpec:
    """Same fields for pairwise relation measurements (arch 2.1)."""

    name: str
    lo: float
    hi: float
    sigma_f: float
    quantization_step: Optional[float] = None


# =========================================================================
# 2. Scenes and ground truth (arch 2.3-2.4; I2 truth extensions)
# =========================================================================

# A feature observation is (present, value): present presence-only types
# may carry value None; value-carrying types carry a noisy float in
# [lo, hi]. Absent-from-dict and (False, None) are equivalent (arch 2.3).
FeatureMap = dict[str, tuple[bool, Optional[float]]]


@dataclass
class RelationObs:
    """One measured pairwise relation; i, j index into the containing
    scene's objects (GymScene) or shuffled tokens (LearnerScene)."""

    i: int
    j: int
    name: str
    value: float


@dataclass
class WorldEvent:
    """Per-tick ground-truth world event (I2): HATCH/CATCH/EAT/MELT/
    RESPAWN/... with the object ids involved. HARNESS ONLY."""

    name: str
    object_ids: list[str] = field(default_factory=list)


@dataclass
class ObjectObs:
    """One attended object as the gym emits it (arch 2.3).

    object_id, kind, occlusion_level are HARNESS ONLY and are removed by
    strip_and_shuffle.
    """

    object_id: str
    kind: str
    features: FeatureMap = field(default_factory=dict)
    occlusion_level: float = 0.0  # 0.0 fully visible .. 1.0 occluded (I2)


@dataclass
class GymScene:
    """Harness-visible scene WITH ground truth (arch 2.3, I2).

    true_state maps every LIVE object (attended or not) to its noiseless
    feature values; the harness lags one tick against it to write
    true_next into truth.jsonl. lineage maps replaced identities to their
    successors (egg -> hatchling) for this tick's events.
    """

    tick: int
    objects: list[ObjectObs] = field(default_factory=list)  # len <= m_att
    relations: list[RelationObs] = field(default_factory=list)
    context_label: str = ""
    valence: float = 0.0
    events: list[WorldEvent] = field(default_factory=list)
    lineage: dict[str, str] = field(default_factory=dict)
    true_state: dict[str, dict[str, float]] = field(default_factory=dict)


@dataclass
class LearnerToken:
    """One stripped token: features only. NO id, NO kind (arch 2.4)."""

    features: FeatureMap = field(default_factory=dict)


@dataclass
class LearnerScene:
    """What the learner consumes (arch 2.4). Constructed ONLY by
    gym_api.strip_and_shuffle; token order is shuffled per tick and
    relation indices are remapped to the shuffled order."""

    tokens: list[LearnerToken] = field(default_factory=list)
    relations: list[RelationObs] = field(default_factory=list)
    valence: float = 0.0


@dataclass
class TokenTruth:
    """Harness-side record of one shuffled token's ground truth, aligned
    with LearnerScene.tokens by idx; one truth.jsonl line carries the
    tick's list (arch 3.2, I2). true_next_features is filled by the
    harness one tick later (None while pending or when the object no
    longer exists at tick+1 -- see lineage and IC-18)."""

    idx: int
    object_id: str
    kind: str
    occlusion_level: float
    true_features: dict[str, float] = field(default_factory=dict)
    true_next_features: Optional[dict[str, float]] = None


def strip_and_shuffle(
    scene: GymScene, rng: Any
) -> tuple[LearnerScene, list[TokenTruth]]:
    """THE only LearnerScene constructor (arch 2.4, Section 6 guardrail).

    Removes ALL ground truth (object_id, kind, occlusion_level,
    context_label, events, lineage, true_state), shuffles token order
    with the harness run RNG (rng: numpy.random.Generator), remaps
    relation indices to the shuffled order, and returns the shuffled
    ground-truth records for truth.jsonl. Implemented in gym_api.py;
    declared here so the signature is contract."""
    ...


# =========================================================================
# 3. The Gym protocol (arch 2.2; duck-typed, no gymnasium; I1 binding:
#    one gym step = one learner tick = one snapshot, IC-3)
# =========================================================================


class Gym(Protocol):
    """Every gym in src/gyms/ implements exactly this (arch 2.2).

    Gyms define NO verification tolerances (I5; the single confirm rule
    is IC-2) and never expose ground truth outside GymScene's
    harness-only fields."""

    def extractor_registry(self) -> list[ExtractorSpec]: ...

    def relation_registry(self) -> list[RelationSpec]: ...

    def action_space(self) -> list[str]: ...  # may be []

    def reset(self, seed: int) -> GymScene: ...

    def step(self, action: Optional[str]) -> GymScene: ...


# =========================================================================
# 4. Event records -- all 16 event types of arch 3.1
#    (flat JSON-able; harness serializes dataclasses.asdict + the ev tag)
# =========================================================================


@dataclass
class EventRecord:
    """Base of all learner-emitted events (arch 3.1). Every event carries
    at least {ev, tick}; ev is the ClassVar tag."""

    ev: ClassVar[str] = ""
    tick: int = 0


@dataclass
class MatchCommitted(EventRecord):
    """arch 3.1 match_committed; spec 3.1 final verdict argmax."""

    ev: ClassVar[str] = "match_committed"
    token_idx: int = 0
    chain_id: int = 0
    concept_id: int = 0
    score: float = 0.0
    score_novelty: float = 0.0
    runner_up_id: Optional[int] = None
    runner_up_score: Optional[float] = None
    n_candidates_scored: int = 0
    via_fast_path: bool = False


@dataclass
class NoveltyWon(EventRecord):
    """arch 3.1 novelty_won; spec 5 acquisition = novelty wins argmax."""

    ev: ClassVar[str] = "novelty_won"
    token_idx: int = 0
    chain_id: int = 0
    new_concept_id: int = 0
    score_novelty: float = 0.0
    best_existing_id: Optional[int] = None
    best_existing_score: Optional[float] = None


@dataclass
class EdgeAcquired(EventRecord):
    """arch 3.1 edge_acquired; spec 5.1 escape-locus rows 1-2 and rungs."""

    ev: ClassVar[str] = "edge_acquired"
    concept_id: int = 0
    edge_kind: str = "feature"  # feature | relation | rung
    type: str = ""


@dataclass
class TransformAcquired(EventRecord):
    """arch 3.1 transform_acquired; spec 5.1 transform one-shot."""

    ev: ClassVar[str] = "transform_acquired"
    concept_id: int = 0
    context_id: int = 0
    transform_type: str = ""


@dataclass
class ContextMatched(EventRecord):
    """arch 3.1 context_matched; spec 4.1 context-level argmax."""

    ev: ClassVar[str] = "context_matched"
    context_id: int = 0
    score: float = 0.0
    score_novelty: float = 0.0
    n_candidates_scored: int = 0


@dataclass
class ContextAcquired(EventRecord):
    """arch 3.1 context_acquired; spec 4 one-shot context birth."""

    ev: ClassVar[str] = "context_acquired"
    context_id: int = 0
    n_members: int = 0


@dataclass
class PredictedChannel:
    """One channel of an emitted prediction (arch 3.1)."""

    type: str
    predicted_delta: float
    pred_scale: float


@dataclass
class PredictionEmitted(EventRecord):
    """arch 3.1 prediction_emitted; spec 7.1-7.2 (rung = L1..L6)."""

    ev: ClassVar[str] = "prediction_emitted"
    chain_id: int = 0
    concept_id: int = 0
    context_id: int = 0
    rung: str = "L6"
    channels: list[PredictedChannel] = field(default_factory=list)


@dataclass
class ResolvedChannel:
    """One channel of a resolved prediction (arch 3.1, IC-2, IC-18).

    status: confirmed | failed | expired. observed_delta and
    llr_vs_background are None iff status == expired."""

    type: str
    status: str
    observed_delta: Optional[float] = None
    llr_vs_background: Optional[float] = None


@dataclass
class PredictionResolved(EventRecord):
    """arch 3.1 prediction_resolved; spec 7.3 outcome resolution; expiry
    per IC-18."""

    ev: ClassVar[str] = "prediction_resolved"
    chain_id: int = 0
    channels: list[ResolvedChannel] = field(default_factory=list)


@dataclass
class MonitorFired(EventRecord):
    """arch 3.1 monitor_fired; spec 6.1 wealth crosses B(v)."""

    ev: ClassVar[str] = "monitor_fired"
    chain_id: int = 0
    concept_id: int = 0
    W: float = 0.0
    boundary: float = 0.0


@dataclass
class Rearbitration(EventRecord):
    """arch 3.1 rearbitration; spec 6.3 flip-time re-arbitration."""

    ev: ClassVar[str] = "rearbitration"
    chain_id: int = 0
    verdict: str = "retain"  # reassign | bifurcate | retain
    from_concept: int = 0
    to_concept: Optional[int] = None
    s_incumbent: float = 0.0
    s_winner: float = 0.0
    s_shadow: float = 0.0


@dataclass
class Bifurcation(EventRecord):
    """arch 3.1 bifurcation; spec 6.3 shadow wins -> new concept."""

    ev: ClassVar[str] = "bifurcation"
    chain_id: int = 0
    parent_concept: int = 0
    new_concept: int = 0
    certificate: str = ""


@dataclass
class MergeEvent(EventRecord):
    """arch 3.1 merge; spec 8.3 merge test outcome MERGE."""

    ev: ClassVar[str] = "merge"
    survivor_id: int = 0
    absorbed_id: int = 0
    lam: float = 0.0  # Lambda; serialized as "lambda"
    theta_m: float = 0.0
    eta: float = 0.0


@dataclass
class MergeTestEvent(EventRecord):
    """Round 9 (T-7 evidence logging; round-8 audit sec 4 required step
    3): one line per concept-tier spec 8.3 merge test EVALUATED, on
    every route, whatever the outcome -- merge REFUSALS were previously
    not evented, so the round-8 merge-deficit attribution (T-7) could
    not be proven from artifacts. LOGGING ONLY: emitting this event
    reads no RNG and mutates no learner state; events.jsonl minus
    merge_test lines and ontology.json are byte-identical to a build
    without it (r9 twin proof, implementation-choices.md Round 9).

    route: near_spawn | confusion | rollup (the three live concept-tier
    call sites; the context tier is untouched). verdict: merged (a
    MergeEvent follows) | refused (test ran, no merge; on the rollup
    route this is the SPLIT outcome) | deferred (test skipped before
    Lambda: fresh-evidence rule or a vanished/self pair; lam/theta_m/
    eta are None). raw_verdict: the literal merge_verdict() string
    (merge | keep | split; "" when deferred). lam_families: pure
    re-decomposition of Lambda by evidence family over the identical
    record basis -- feature (presence+value chains), transform
    (behavioral outcome presence+delta chains), relation (identically
    0.0: relations are absent from InstanceRecord, MM-13; printed so
    the absence is visible, not silent)."""

    ev: ClassVar[str] = "merge_test"
    route: str = "near_spawn"
    a_id: int = 0
    b_id: int = 0
    lam: Optional[float] = None
    theta_m: Optional[float] = None
    eta: Optional[float] = None
    verdict: str = "refused"  # merged | refused | deferred
    raw_verdict: str = ""
    reason: str = ""  # deferred only: split_pair_fresh_evidence | ...
    lam_families: dict[str, float] = field(default_factory=dict)


@dataclass
class RollupFired(EventRecord):
    """arch 3.1 rollup_fired; spec 6.5 concept rollup crosses boundary."""

    ev: ClassVar[str] = "rollup_fired"
    concept_id: int = 0
    W_C: float = 0.0


@dataclass
class SplitEvent(EventRecord):
    """arch 3.1 split; spec 6.5/8.3 retrospective split test outcome."""

    ev: ClassVar[str] = "split"
    concept_id: int = 0
    new_concept_id: int = 0
    lam: float = 0.0


@dataclass
class ContextMonitorFired(EventRecord):
    """arch 3.1 context_monitor_fired; spec 4.2 context monitor.

    Round-3 F1-A fields (additive; older readers ignore them): chain_id =
    the context-chain journal tag; boundary = B(v) at firing; n_events =
    deduplicated evidence events scored this chain; family_wealth = the
    per-event-family wealth decomposition (the f1-blind per-term probe
    adopted by the F1-A plan, f1-evaluation.md step 4)."""

    ev: ClassVar[str] = "context_monitor_fired"
    context_id: int = 0
    W: float = 0.0
    chain_id: int = 0
    boundary: float = 0.0
    n_events: int = 0
    family_wealth: dict[str, float] = field(default_factory=dict)


@dataclass
class ContextRearbitration(EventRecord):
    """F1-A (round 3): context-tier flip-time re-arbitration verdict
    (spec 6.3 ported one level up per proposals/f1-evaluation.md step 3).
    verdict: retain | reassign | bifurcate. chain_id is the context-chain
    journal tag. certificate is non-empty on bifurcate (spec 5.3)."""

    ev: ClassVar[str] = "context_rearbitration"
    chain_id: int = 0
    verdict: str = "retain"
    from_context: int = 0
    to_context: Optional[int] = None
    s_incumbent: float = 0.0
    s_winner: float = 0.0
    s_shadow: float = 0.0
    certificate: str = ""


@dataclass
class ContextMergeEvent(EventRecord):
    """Round 4: context-merge backstop outcome MERGE (spec 8.3 one
    level up, IC-F1-20(v) promoted to required by the round-3 audit).
    DELIBERATELY a distinct ev tag from the concept-tier "merge":
    analysis.py builds its concept alias map from "merge" events, and
    context ids collide numerically with concept ids (the BUG-11
    lesson applied to the event stream). route: near_spawn | confusion."""

    ev: ClassVar[str] = "context_merge"
    survivor_id: int = 0
    absorbed_id: int = 0
    lam: float = 0.0
    theta_m: float = 0.0
    eta: float = 0.0
    route: str = "near_spawn"


@dataclass
class TickSummary(EventRecord):
    """arch 3.1 tick_summary; emitted once per tick, always."""

    ev: ClassVar[str] = "tick_summary"
    n_concepts: int = 0
    n_contexts: int = 0
    n_tracks: int = 0
    p_new: float = 0.0
    p_new_ctx: float = 0.0
    total_candidates_scored: int = 0


ALL_EVENT_TYPES: tuple[type, ...] = (
    MatchCommitted, NoveltyWon, EdgeAcquired, TransformAcquired,
    ContextMatched, ContextAcquired, PredictionEmitted, PredictionResolved,
    MonitorFired, Rearbitration, Bifurcation, MergeEvent, RollupFired,
    SplitEvent, ContextMonitorFired, TickSummary,
    ContextRearbitration,  # round-3 F1-A addition (17th; IC-F1 series)
    ContextMergeEvent,  # round-4 context-merge backstop (18th)
)  # the 16 of arch 3.1 + F1-A context rearbitration + context merge


# =========================================================================
# 5. edges.py -- conjugate math (spec 1.1, 3.1, 8.1, 8.2; arch module 1)
# =========================================================================


@dataclass
class BetaCount:
    """PresenceEdge counts, INCLUDING the innate Beta(1,1) (spec 1.1):
    fresh-founded edge is (2, 1), crit = a/(a+b) = 2/3. b >= 1 always."""

    a: float = 1.0
    b: float = 1.0

    def crit(self) -> float:
        """a/(a+b) (spec 1.1)."""
        ...

    def observe(self, present: bool) -> tuple[float, float]:
        """a+=1 or b+=1 (tex update verbatim); returns the pre-update
        (a, b) tuple as the invertible journal record (spec E7)."""
        ...

    def rollback(self, pre: tuple[float, float]) -> None:
        """Restore a journaled pre-update state exactly (spec E7)."""
        ...


@dataclass
class NGSummary:
    """Normal-Gamma summary (mu, kappa, alpha, beta) with the verbatim
    tex update PLUS the beta floor beta >= alpha*sigma_f^2 (spec 8.1);
    posterior predictive Student-t with df = 2*alpha, location mu,
    scale^2 = beta*(kappa+1)/(alpha*kappa) (spec 1.1)."""

    mu: float = 0.0
    kappa: float = 0.0
    alpha: float = 0.5
    beta: float = 0.0

    @classmethod
    def novelty_prior(cls, sigma_f: float) -> "NGSummary":
        """The declared novelty value prior: mu0 uniform placeholder,
        kappa0 = 0, alpha0 = 1/2, beta0 = sigma_f^2 (spec ledger; deltas
        use 2*sigma_f^2)."""
        ...

    @classmethod
    def birth(cls, x: float, sigma_f: float) -> "NGSummary":
        """The birth row (x, 1, 1, sigma_f^2) = one verbatim tex update
        of the novelty prior on the founding datum (spec 5.2, ledger)."""
        ...

    def update(self, x: float, sigma_f: float) -> tuple[float, float, float, float]:
        """Verbatim tex update then beta floor; returns pre-update
        (mu, kappa, alpha, beta) as the invertible record (spec E7/8.1)."""
        ...

    def rollback(self, pre: tuple[float, float, float, float]) -> None:
        """Restore a journaled pre-update state exactly (spec E7)."""
        ...

    def predictive_scale2(self, sigma_f: float) -> float:
        """beta*(kappa+1)/(alpha*kappa); > sigma_f^2 by the floor
        (spec 3.1). For the kappa0 = 0 prior use the base measure."""
        ...

    def logpdf(self, x: float, sigma_f: float) -> float:
        """Student-t posterior predictive log-density at x (spec 3.1)."""
        ...

    def decay_toward_founding(self, sigma_f: float, steps: int) -> None:
        """Decay to the acquisition manifold (spec 8.2): kappa -> 1,
        alpha -> 1, beta -> alpha*sigma_f^2, mu unchanged. Applied lazily
        on touch (arch module edges.py)."""
        ...


@dataclass
class ValueEdge:
    """PresenceEdge + NG summary + provenance weight (spec 1.1, E3).
    ng is None for presence-only feature types. Active iff w_e >= 1/2."""

    presence: BetaCount = field(default_factory=BetaCount)
    ng: Optional[NGSummary] = None
    w_e: float = 0.5
    last_touch_event: int = 0


def present_gain(edge: ValueEdge, x: Optional[float], q_f: float,
                 log_p0: float, sigma_f: float) -> float:
    """G_e(x) = log[w_e*(crit/q_f)*(St(x)/P0(x)) + (1-w_e)] (spec 3.1).
    Value ratio term is 1 for presence-only types."""
    ...


def absent_term(edge: ValueEdge, q_f: float) -> float:
    """O_e = log[1 - w_e*(crit - q_f)/(1 - q_f)], the exact identity
    form (spec 3.1)."""
    ...


def provenance_update(edge: ValueEdge, log_ratio: float) -> float:
    """Bayes-update w_e from the match's computed odds ratio (spec E3,
    8.1); returns the pre-update w_e as the journal record."""
    ...


# =========================================================================
# 6. background.py -- innate endowment + global statistics
#    (spec E1, E2, 3.2, 4.1, 4.3; arch module 1)
# =========================================================================


class Background:
    """Backgrounds, pair counters, confirmation ledgers, duplication
    ladder, per-concept snapshot background. NEVER journaled (spec 2.1)."""

    def __init__(self, extractors: list[ExtractorSpec],
                 relations: list[RelationSpec]) -> None: ...

    def sculpt_token(self, present_types: list[str]) -> None:
        """Per bound token: a_f += 1 for present types, global counter
        T += 1 (lazy differencing b_f = T - a_f), pair counters B_fg for
        co-present pairs (spec E1(i), E2, 2.1)."""
        ...

    def q_f(self, ftype: str) -> float:
        """Background presence rate of feature/relation/delta type f."""
        ...

    def log_p0(self, ftype: str) -> float:
        """Value base measure log-density ~ -log(R_f); NEVER sculpted
        (spec E1(ii)). Deltas: Uniform over 2*R_f."""
        ...

    def log_p0_delta(self, ftype: str) -> float:
        """Delta base measure log-density ~ -log(2*R_f) (spec E1)."""
        ...

    def sigma_f(self, ftype: str) -> float: ...

    def rho0_plus(self, f: str, g: str) -> float:
        """Positive-part background correlation (spec 3.2)."""
        ...

    def token_weights(self, present_types: list[str]) -> dict[str, float]:
        """w_f(G) = 1/(1 + sum rho0+(f,g')) computed once per token
        (spec 2.2, 3.2)."""
        ...

    def co_absence_weight(self, f: str, co_absent: list[str]) -> float:
        """w_f^abs mirrored over the co-absent set (spec 3.2)."""
        ...

    def pi_f(self, ftype: str) -> float:
        """Sculpted one-shot-edge confirmation rate; birth value of w_e
        (spec E3)."""
        ...

    def confirm_edge_type(self, ftype: str, confirmed: bool) -> None:
        """Update the (c_f, d_f) confirmation ledger (spec E3)."""
        ...

    def q_dup(self, j: int) -> float:
        """Base duplication ladder rung j (spec 4.3, arch background)."""
        ...

    def q_C(self, concept_id: int) -> float:
        """Per-concept snapshot background against the global snapshot
        counter (spec 4.1, E1)."""
        ...

    def sculpt_snapshot(self, member_concept_ids: list[int]) -> None:
        """Advance the global snapshot counter and per-concept presence
        counts at snapshot close (spec 4.1)."""
        ...


# =========================================================================
# 7. graph.py -- node species and the ontology (spec 1, E4, E5; arch)
# =========================================================================


@dataclass
class InstanceRecord:
    """One retained instance: observed FeatureMap + tick + chain id.
    Capped FIFO at 64 per concept (IC-7); merge-test evidence and
    journal rollback scope (spec E7, 8.3)."""

    tick: int
    chain_id: int
    features: FeatureMap = field(default_factory=dict)
    transform_outcomes: dict[str, float] = field(default_factory=dict)


@dataclass
class Transform:
    """Recorded change keyed to (Concept, Context) (spec 1.1): presence
    Beta on the (C, K) edge, one NGSummary per delta channel."""

    transform_type: str
    presence: BetaCount = field(default_factory=BetaCount)
    channels: dict[str, NGSummary] = field(default_factory=dict)
    last_used_tick: int = 0


@dataclass
class Concept:
    """spec 1.1 Concept; arch graph.py. alias_of != None marks a merged
    (absorbed) node -- resolve before scoring (spec 8.3)."""

    concept_id: int
    feature_edges: dict[str, ValueEdge] = field(default_factory=dict)
    transforms: dict[tuple[int, str], Transform] = field(default_factory=dict)
    instances: list[InstanceRecord] = field(default_factory=list)
    provenance: str = "spawn"  # spawn | split | merge (spec E8 tag)
    provenance_counterpart: Optional[int] = None
    provenance_tick: int = 0
    W_C: float = 0.0  # rollup wealth (spec 6.5)
    pair_wealth: dict[tuple[str, str], float] = field(default_factory=dict)
    alias_of: Optional[int] = None


@dataclass
class ContextNode:
    """spec 1.1 Context + ruling #11 + E5; arch graph.py. Round 5 R1:
    the Context AGGREGATES first-class RelationshipNodes (graph.py) --
    relation_edges values are graph.RelAggregation edges (Beta presence
    on the aggregation, NG value law on the node) keyed by the
    canonical (min(ca, cb), max(ca, cb), relation_type) of the node's
    args; MEMBERSHIP IS DERIVED from those aggregations (never a
    direct Concept-Context edge); member_ladders are spec-4.3
    MULTIPLICITY evidence only (rung j = "a j-th instance given j-1";
    rung 1 never scored as membership); episodic successor edges keyed
    by (action_label, successor_context_id). The concrete
    RelationshipNode / RelAggregation containers live in graph.py (the
    node registry needs the Ontology; this stub keeps the field shape
    only)."""

    context_id: int
    member_ladders: dict[int, list[BetaCount]] = field(default_factory=dict)
    relation_edges: dict[tuple[int, int, str], Any] = field(default_factory=dict)
    successors: dict[tuple[Optional[str], int], BetaCount] = field(default_factory=dict)
    significance: Optional[ValueEdge] = None
    alias_of: Optional[int] = None


class AttendanceLedger:
    """spec E4: decayed, deduplicated Good-Turing masses; scoped per
    structure kind (concepts and contexts have separate ledgers).
    Decay is lazy exponent bookkeeping per IC-16."""

    def p_new(self) -> float:
        """(N1~ + 1)/(n~ + 2) (spec E4, ledger)."""
        ...

    def p_new_in_context(self, context_id: int) -> float:
        """Hierarchical smoothing (N1~_X + 2*p_new)/(n~_X + 2) (arch)."""
        ...

    def prior_weight(self, structure_id: int) -> float:
        """log[(1 - p_new)*(a~_C + 1)/Z], a~ floored at 1 (spec 3.1)."""
        ...

    def on_created(self, structure_id: int) -> None:
        """N1~ increment keyed to acquisition recency (spec E4)."""
        ...

    def on_first_binding(self, structure_id: int,
                         context_id: Optional[int]) -> None:
        """Attendance event: first binding per encounter; journaled,
        committed at episode close (spec E4). Second-ever attendance
        removes the structure's N1~ mass."""
        ...

    def merge_reaccount(self, survivor_id: int, absorbed_id: int) -> None:
        """Spawn reclassified non-novel; N1~ restored (spec 8.3)."""
        ...


class Ontology:
    """Container: concepts, contexts, ledgers, id allocation (arch)."""

    concepts: dict[int, Concept]
    contexts: dict[int, ContextNode]
    concept_ledger: AttendanceLedger
    context_ledger: AttendanceLedger

    def resolve(self, concept_id: int) -> int:
        """Follow alias pointers to the surviving node (spec 8.3)."""
        ...

    def live_concepts(self) -> list[Concept]:
        """All non-alias concepts (reference full-scan candidate set,
        IC-5)."""
        ...

    def new_concept_id(self) -> int: ...

    def new_context_id(self) -> int: ...

    def dump(self) -> dict:
        """Plain-dict JSON-able snapshot for ontology.json (arch 3.2)."""
        ...


# =========================================================================
# 8. journal.py -- deferred generality commit (spec E7, 6.1, 8.1; IC-1)
# =========================================================================


class Journal:
    """Per (chain, structure) overlays of all generality updates during
    an encounter; committed at episode close (context switch, IC-1) under
    the final interpretation; exactly invertible for reassign/bifurcate.
    Overlay visibility (spec E7): prediction reads WITH overlays; monitors
    read committed (pre-overlay) state."""

    def record_edge(self, chain_id: int, structure_id: int, edge_key: Any,
                    pre_state: Any, observed: Any) -> None: ...

    def record_ledger_event(self, chain_id: int, structure_id: int,
                            context_id: Optional[int]) -> None: ...

    def record_created(self, chain_id: int, structure_id: int) -> None: ...

    def record_shadow_sign(self, chain_id: int, sign: int) -> None:
        """Per-event shadow-vs-null sign, consumed by terminal-wealth
        commit gating (spec E7, 6.3)."""
        ...

    def committed_view(self, structure_id: int) -> Any:
        """Accessor giving monitors the pre-overlay (committed) state
        (spec 6.1 masking; arch journal.py)."""
        ...

    def commit_episode(self, gating: dict[int, bool]) -> None:
        """Commit all overlays under final interpretations; gating maps
        chain_id -> W_end > 0 (instance-only commit on shadow-favored
        channels, spec 6.3)."""
        ...

    def rollback_chain(self, chain_id: int,
                       structure_id: Optional[int] = None) -> None:
        """Exact conjugate rollback for reassign/bifurcate (spec E7)."""
        ...


# =========================================================================
# 9. matching.py -- token scoring and the argmax (spec 3; arch)
# =========================================================================


@dataclass
class Interpretation:
    """One entry of a token's interpretation set (spec 3.1): kind is
    "concept" (fresh instance), "track" (continuation), or "novelty"."""

    kind: str
    weight: float
    concept_id: Optional[int] = None
    track_id: Optional[int] = None
    via_fast_path: bool = False
    components: dict[str, float] = field(default_factory=dict)


class Matcher:
    """Reference FULL SCAN over live concepts, fast-path candidates
    scored first (IC-5); returns ranked interpretations and the
    candidates-scored count (matching-cost metric)."""

    def __init__(self, ontology: Ontology, background: Background) -> None: ...

    def llr(self, concept: Concept, features: FeatureMap,
            weights: dict[str, float]) -> float:
        """LLR(C; g): weighted present gains over active edges + weighted
        absent terms; unknown-to-both types cancel exactly (spec 3.1)."""
        ...

    def interpretations(
        self,
        token: LearnerToken,
        weights: dict[str, float],
        tracks: list["Track"],
        fast_path_concepts: list[int],
        anchored: list[tuple[int, "Interpretation"]],
        relations: list[RelationObs],
        valence: float,
    ) -> tuple[list[Interpretation], int]:
        """Full interpretation set for one token: tempered priors,
        priming, count-ladder deltas, relation terms vs anchors, w_id
        track terms (IC-6), and w(g, nu) = log p_new + log(1 + |v|/v0)
        (spec 3.1). Returns (ranked interpretations,
        n_candidates_scored)."""
        ...


# =========================================================================
# 10. scene.py -- scene assignment + learner-side tracking
#     (spec 2 steps 4/6, 3.1 track terms; arch Section 4; IC-12)
# =========================================================================


@dataclass
class Track:
    """A chain: the learner's own instance-tracking unit (arch 4.1).
    Monitors, journals, and open predictions attach here."""

    chain_id: int
    concept_id: int
    last_features: FeatureMap = field(default_factory=dict)
    last_tick_seen: int = 0
    asserted_transforms: dict[str, Transform] = field(default_factory=dict)
    open_prediction: Optional[PredictionEmitted] = None
    monitor: Optional["IdentityMonitor"] = None
    encounter_start_tick: int = 0
    unbound_snapshots: int = 0


@dataclass
class Verdict:
    """Final per-token verdict at snapshot close (spec 2 step 6d)."""

    token_idx: int
    interpretation: Interpretation
    chain_id: int


class SceneLayer:
    """Greedy insertion at dual prices with re-bid repair (spec 2 step
    4); snapshot close: exact assignment over tokens x (live tracks union
    new-track) by brute-force permutation at m_att <= 8 (IC-12), then ICM
    + 2-swap repair capped at m_att sweeps (spec 2 step 6a-b)."""

    def __init__(self, m_att: int) -> None: ...

    def insert(self, token_idx: int,
               interpretations: list[Interpretation]) -> Interpretation:
        """Provisional interpretation for within-snapshot priming and
        relation anchoring (spec 2 step 4, IC-10)."""
        ...

    def close_snapshot(self, tracks: list[Track]) -> list[Verdict]:
        """Exact binding + repair + final verdicts (spec 2 step 6)."""
        ...

    def dead_tracks(self, tracks: list[Track]) -> list[Track]:
        """Tracks unbound > G = 1 consecutive snapshots (arch 4.1);
        their instance-end handling is IC-18."""
        ...


# =========================================================================
# 11. contexts.py -- context argmax + context monitor (spec 4; arch)
# =========================================================================


class ContextMatcher:
    """Context-level argmax (spec 4.1): membership count-ladder terms,
    pooled relation LLRs, transition term from the previous context's
    smoothed successor distribution, per-context ledger priors, nu_K."""

    def __init__(self, ontology: Ontology, background: Background) -> None: ...

    def argmax_context(
        self,
        verdicts: list[Verdict],
        relations: list[RelationObs],
        previous_context: Optional[int],
        previous_action: Optional[str],
        valence: float,
    ) -> tuple[Optional[int], float, float, int]:
        """Returns (winning context id or None if nu_K won, score,
        novelty score, n_candidates_scored) (spec 4.1)."""
        ...


class ContextMonitor:
    """Per-tenure context identity monitor (spec 4.2; IC-11): same
    e-process species as IdentityMonitor; evidence = member arrivals/
    departures and relation resolutions, deduplicated per (event kind,
    type) per tenure; boundary alpha_s0 spent per tenure."""

    def __init__(self, context_id: int, alpha_s0: float) -> None: ...

    def update(self, event_kind: str, type_key: str, llr: float) -> None: ...

    def fired(self, valence: float, v0: float) -> bool: ...

    def reset_tenure(self, context_id: int) -> None: ...


# =========================================================================
# 12. acquisition.py -- birth table + escape-locus ladder (spec 5; arch)
# =========================================================================


def acquire_feature_edge(concept: Concept, ftype: str,
                         value: Optional[float], background: Background,
                         journal: Journal, chain_id: int, tick: int) -> None:
    """Birth-table row: fold-in (2,1) presence + NG birth row on a
    successful match's unexplained present feature (spec 5.1-5.2)."""
    ...


def acquire_relation_edge(context: ContextNode, key: tuple[int, int, str],
                          value: float, background: Background,
                          journal: Journal, chain_id: int, tick: int) -> None:
    """Birth-table row: relation ValueEdge into the committed context
    (spec 5.1-5.2; IC-10, IC-15)."""
    ...

def acquire_count_rung(context: ContextNode, concept_id: int, rung: int,
                       journal: Journal, chain_id: int, tick: int) -> None:
    """Birth-table row: missing ladder rung one-shot (spec 4.3, 5.1)."""
    ...


def acquire_transform(concept: Concept, context_id: int,
                      transform_type: str, deltas: dict[str, float],
                      background: Background, journal: Journal,
                      chain_id: int, tick: int,
                      mispredicting: Optional[Transform] = None) -> Transform:
    """Birth-table row: transform one-shot on unexplained delta, with
    b-debit of a mispredicting incumbent (spec 5.1-5.2)."""
    ...


def acquire_concept(token: LearnerToken, ontology: Ontology,
                    background: Background, journal: Journal,
                    chain_id: int, tick: int) -> Concept:
    """Birth-table row: the acquired structure IS the winning novelty
    hypothesis's posterior -- (2,1) presence edges, NG birth rows
    (spec 5.2). Context membership/relation edges follow the same
    snapshot's context verdict (IC-15)."""
    ...


def acquire_context(verdicts: list[Verdict], relations: list[RelationObs],
                    ontology: Ontology, background: Background,
                    journal: Journal, tick: int) -> ContextNode:
    """Birth-table row: one-shot context (spec 4, 5.2)."""
    ...


def escape_locus(verdicts: list[Verdict], unexplained: dict[int, Any],
                 ontology: Ontology, background: Background,
                 journal: Journal, tick: int) -> list[EventRecord]:
    """Smallest-structure-first dispatch called at snapshot close: edge <
    transform < concept < context (spec 5.1); emits acquisition events
    and the near-spawn merge-test trigger (spawn vs argmax runner-up,
    spec ledger) to merge.py."""
    ...


# =========================================================================
# 13. prediction.py -- selection, fallback ladder, resolution
#     (spec 7.1-7.3; arch; IC-2, IC-13, IC-18)
# =========================================================================


class Predictor:
    """Bold argmax transform selection per matched (C, K) instance and
    the six-rung fallback ladder; trigger = graph emptiness only."""

    def __init__(self, ontology: Ontology, background: Background) -> None: ...

    def select(self, concept: Concept, context_id: Optional[int]
               ) -> tuple[Optional[Transform], str]:
        """Argmax over smoothed criteriality within transform type, ties
        by larger a+b then recency (spec 7.1); returns (transform or
        None, rung in L1..L6): L1 exact (C,K) most-refined-first, L2
        context-marginal, L3 concept-marginal pool, L4 parent inheritance
        (structurally empty until reification, IC-13), L5 sculpted
        type-level world prior, L6 persistence (identity deltas)
        (spec 7.2)."""
        ...

    def emit(self, track: Track, context_id: Optional[int],
             tick: int) -> PredictionEmitted:
        """Point-delta prediction with pred_scale per channel; becomes
        the track's open prediction (spec 2 step 7, 7.1)."""
        ...

    def resolve(self, track: Track, observed: FeatureMap,
                tick: int) -> PredictionResolved:
        """ONE likelihood computation per channel feeding the sculpt
        journal (confirm a+=1 / fail b+=1) and monitor increments
        (spec 7.3); confirm rule = IC-2 (LLR vs delta background > 0)."""
        ...

    def expire(self, track: Track, tick: int) -> PredictionResolved:
        """Instance end with the prediction open: all channels status =
        expired, excluded from success/failure rates (IC-18)."""
        ...


# =========================================================================
# 14. monitors.py -- identity e-process, re-arbitration, rollup
#     (spec 6.1-6.5; arch)
# =========================================================================


class IdentityMonitor:
    """Per-chain e-process (spec 6.1): null = concept frozen at commit
    (committed state, ALL uncommitted overlays masked); challengers =
    commit-time population at ledger masses (lazily materialized,
    retroactively scored) + shadow (prequential virtual concept from the
    chain's own record) + background; Z_mix = full commit-time population
    mass. Per-encounter dedup rule R4: first binding per feature type,
    first outcome per transform type plus one more on outcome change."""

    def __init__(self, chain_id: int, concept_id: int, alpha_s0: float,
                 committed_view: Any, ledger_masses: dict[int, float]) -> None: ...

    def update(self, event_key: tuple[str, str], null_ll: float,
               alt_lls: dict[str, float]) -> None:
        """Wealth update per spec 6.1, deduplicated by event_key (R4)."""
        ...

    def boundary(self, valence: float, v0: float) -> float:
        """B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)) (spec 6.2)."""
        ...

    def fired(self, valence: float, v0: float) -> bool: ...

    def terminal_wealth(self) -> float:
        """W_end at chain end: wealth after the last resolved evidence
        event; no synthetic evidence for disappearance (IC-18)."""
        ...

    def shadow_favored_channels(self) -> list[str]:
        """Channels where the journaled shadow-vs-null signs favor the
        shadow, for terminal-wealth commit gating (spec 6.3)."""
        ...


def rearbitrate(track: Track, ontology: Ontology, background: Background,
                journal: Journal, tick: int) -> Rearbitration:
    """Flip-time one-shot exact rescore of the full chain record against
    incumbent-frozen, materialized rivals, fresh retrieval (full scan),
    and shadow; verdict REASSIGN / BIFURCATE / RETAIN with journal
    cleanup (spec 6.3). Same-tick serial discipline (context monitor
    first, then chains by decreasing wealth) is the caller's duty
    (spec 2 step 8)."""
    ...


class ConceptRollup:
    """Per-concept cross-encounter accumulator (spec 6.5): W_C +=
    log[(1 - p_new) + p_new*e^{W_end}] at chain end; firing (boundary
    alpha_s0 spent per firing) triggers the retrospective split test in
    merge.py."""

    def accrue(self, concept: Concept, w_end: float, p_new: float) -> None: ...

    def fired(self, concept: Concept, alpha_s0: float, valence: float,
              v0: float) -> bool: ...


# =========================================================================
# 15. merge.py -- merge/split arbitration (spec 8.3-8.4; arch)
# =========================================================================


def lambda_split_vs_pooled(a: Concept, b: Concept,
                           background: Background) -> float:
    """Lambda = log ML_split - log ML_pooled by closed-form conjugate
    marginals over pooled retained records, spanning features AND
    transform outcomes, using birth-table priors (spec 8.3)."""
    ...


class Hysteresis:
    """Self-measured eta = running mean |Lambda| increment (spec ledger)."""

    def eta(self) -> float: ...

    def observe(self, lam: float) -> None: ...


def merge_verdict(lam: float, p_new: float, valence: float, v0: float,
                  eta: float) -> str:
    """theta_m = log(1/p_new) - log(1 + |v|/v0); MERGE iff Lambda <
    theta_m - eta, SPLIT iff Lambda > theta_m + eta, else KEEP
    (spec 8.3, ledger). Fresh-evidence rule for reversals enforced by
    the caller via action-provenance tags."""
    ...


def apply_merge(ontology: Ontology, survivor_id: int, absorbed_id: int,
                journal: Journal, tick: int) -> MergeEvent:
    """Survivor = larger mass; alias the absorbed node; ledger
    re-accounting (spawn reclassified non-novel, N1~ restored)
    (spec 8.3)."""
    ...


def near_spawn_test(ontology: Ontology, new_concept_id: int,
                    runner_up_id: int, background: Background,
                    hysteresis: Hysteresis, valence: float, v0: float,
                    journal: Journal, tick: int) -> Optional[MergeEvent]:
    """Merge test of a fresh spawn against the argmax runner-up on the
    founding token (spec ledger 'near-spawn test partner')."""
    ...


# =========================================================================
# 16. learner.py -- the tick loop (spec 2 steps 1-9; arch; IC-1)
# =========================================================================


@dataclass
class LearnerConfig:
    """Free operating characteristics, values per IC-7 / IC-1 / arch."""

    alpha_s0: float = 1e-3
    rho_ret: float = 0.99
    v0: float = 1.0
    m_att: int = 8
    track_gap: int = 1            # G, IC-1
    episode_commit_cap: int = 500  # IC-1 safety valve, logged if hit
    retained_cap: int = 64         # IC-7 instance-retention horizon
    # Round 6 (author directive 5): configuration switch, R6-C-1.
    #   "as-written"  = the theory-as-written configuration (DEFAULT;
    #     headline runs). Context tier runs the spec 4.2 identity
    #     monitor (firing reopens the 4.1 argmax; no detector birth
    #     route, no prequential shadow challenger); contexts carry NO
    #     scene / scene-delta edges (they enter neither scoring nor
    #     acquisition); contexts NEVER merge (no near-spawn test, no
    #     confusion tests, no split-evidence registry) -- spec 4.2's
    #     own open item ("contexts currently have no merge machinery").
    #   "prototype"   = the rounds 3-5 mechanisms (F1-A detector birth
    #     route + shadow, scene edges, context-merge backstop), kept in
    #     tree as PROTOTYPE EVIDENCE for the follow-up report; audit
    #     probes only, never headline runs.
    mode: str = "as-written"
    # Round 8 (R8-C-1; decision D5 / waiver R7-G-1): WHICH grammatical
    # reading of spec 6.1 R4(b)'s behavioral dedup sentence governs the
    # identity-monitor behavior bookkeeping. BOTH are candidate
    # readings of the same spec sentence -- neither is an invention;
    # the author rules between them on round-8 data (D5).
    #   "per-bucket" = the round-7 R7-F-2 reading (DEFAULT; the round-7
    #     gate-cleared build): one further increment per outcome change
    #     to a delta bucket not already scored this encounter (bounded
    #     by #buckets).
    #   "strict"     = per transform type, at most ONE further
    #     increment per encounter beyond the first resolution (cap 2
    #     per type per encounter); the first outcome change to an
    #     unscored bucket spends it, everything after is dwell.
    # Affects ONLY the R4(b) behavior dedup bookkeeping in
    # learner._monitor_behavior_evidence; zero other behavior.
    dedup: str = "per-bucket"


@dataclass
class TickOutput:
    """arch module learner.py: the learner emits events; it never writes
    files. assignments = [(token_idx, chain_id, concept_id)]."""

    assignments: list[tuple[int, int, int]] = field(default_factory=list)
    context_id: Optional[int] = None
    predictions: list[PredictionEmitted] = field(default_factory=list)
    events: list[EventRecord] = field(default_factory=list)
    action: Optional[str] = None


class Learner:
    """Deterministic given its input stream (arch preamble): the only
    RNG in the system is the harness shuffle and the gym."""

    def __init__(self, extractor_registry: list[ExtractorSpec],
                 relation_registry: list[RelationSpec],
                 config: LearnerConfig) -> None: ...

    def tick(self, scene: LearnerScene) -> TickOutput:
        """spec Section 2 steps 1-9 in order (arch learner.py):
        background sculpt; weight pass; candidates; scene insertion;
        prediction resolution; snapshot close (binding, repair, counts,
        verdicts, context argmax, episodic edge); predict; monitor
        boundaries (serial discipline); episode commit at the boundary
        (IC-1)."""
        ...

    def dump_ontology(self) -> dict:
        """Plain-dict JSON-able snapshot for ontology.json (arch 3.2)."""
        ...


# =========================================================================
# 17. harness.py and analysis.py (arch Sections 1, 3; I4 baselines)
# =========================================================================


@dataclass
class RunConfig:
    """config.json contents (arch 3.2)."""

    gym_name: str
    gym_seed: int
    harness_seed: int
    ticks: int
    stage_tag: str = ""
    learner: LearnerConfig = field(default_factory=LearnerConfig)


def run_experiment(gym: Gym, config: RunConfig, run_dir: str,
                   trace: bool = False) -> None:
    """Build gym + learner, loop config.ticks, write events.jsonl and
    truth.jsonl (one-tick-lagged true_next per I2), dump ontology.json
    and config.json into run_dir (arch harness.py). trace (round 6,
    R6-T-1; default OFF): additionally write the human-readable
    trace.txt + TRACE-README.txt (harness-side join of gym truth with
    learner events; strictly read-only w.r.t. the learner)."""
    ...


def analyze_run(run_dir: str) -> dict:
    """Offline: join events with truth, compute windowed + cumulative
    metrics (arch 3.3-3.4) incl. purity/ARI, tracking metrics (arch
    4.3), BOTH I4 baselines, and print the failure-mode verdict lines
    (COLLAPSE / EXPLOSION / PREDICTION FAILURE / UNUSABILITY / BASELINE
    NOT BEATEN); write metrics.jsonl and a plain-text summary."""
    ...


def appearance_only_baseline(run_dir: str) -> dict:
    """I4(a): k-means (k = true kind count, seeded) and nearest-centroid
    clustering over noiseless static feature vectors from truth.jsonl;
    returns purity/ARI + between-kind channel separations in sigma_f
    units (arch 3.3)."""
    ...


def persistence_baseline(run_dir: str) -> dict:
    """I4(b): replay L6 (identity deltas) against truth true/true_next
    per channel under the IC-2 confirm rule; returns success rates PER
    CHANNEL and per kind class (arch 3.3)."""
    ...
