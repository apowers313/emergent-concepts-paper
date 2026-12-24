"""BINDING CONTRACT for the abstraction + shadow-monitor experiment
(architecture.md Section 1).

Pure dataclasses and typed signatures ONLY -- no logic. Every module
under src/ must expose exactly the public classes and signatures declared
here (private helpers are free; changing a public signature requires
editing this file first). Docstrings cite the governing source:
  "spec"   = research/matching-clean-room/architecture-spec.md
  "arch"   = experiments/gym-experiment/architecture.md (carried)
  "IC-n"   = experiments/gym-experiment/implementation-choices.md entry n
  "I-n"    = gym-experiment proposals/critic-verdict.md interface change n
  "AMD"    = research/abstraction-mechanism-draft.md (section / DECISION n)
  "SMD"    = research/shadow-monitor-merging-draft.md (section / SM-n)
  "KPI"    = experiments/abstraction-experiment/kpi-charter.md
  "FILL-n" = experiments/abstraction-experiment/modification-ledger.md

Sections 1-17 are the carried gym-experiment contract (unchanged except
where a field addition is explicitly cited). Sections 18-24 are the
abstraction + shadow-monitor extension.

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

    regime_modulated (W3R-FILL-5, wave-3 cure round): the gym's DECLARED
    per-channel regime-modulation marker -- True exactly for the channels
    the gym's sidecar publishes in RegimeSidecarRecord
    .channel_modulation_sigma (a world-declared measurement
    characteristic, like sigma_f; NOT learned, NOT per-tick ground
    truth). Consumed only under learner route flag "e" (FILL-34 scope
    extension to marked feature channels); default False preserves every
    existing gym and run.
    """

    name: str
    lo: float
    hi: float
    sigma_f: float
    quantization_step: Optional[float] = None
    regime_modulated: bool = False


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
    # Hierarchy additions (KPI K6 level-correctness; additive):
    # committed_parent_id = the committed concept's parent at commit
    # time (None for roots); coactivation = winner and runner-up BOTH
    # beat the reserved novelty hypothesis (AMD 3 trigger; the
    # nomination condition of SMD 2.9, logged where it is computed).
    committed_parent_id: Optional[int] = None
    coactivation: bool = False
    # SCR-LOG-1 (pure logging, all cells): the CO-ACTIVATION SET SIZE
    # -- how many scored candidates outscored the reserved novelty
    # rung on this token (the author's N-ary note; 0/1 = no
    # co-activation, 2 = the top-two case SM-8 implements today).
    n_above_novelty: int = 0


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
    """arch 3.1 context_acquired; spec 4 one-shot context birth.

    TRK2-LOG-1 additions (additive, pure logging; defaults preserve old
    readers -- the W2R-7 incumbent probe surface): score_novelty = the
    s_nu that won the 4.1 argmax; incumbent_* = the PREVIOUS active
    context (the displaced incumbent) with its full argmax score and its
    EVIDENCE-ONLY terms (member + relation + scene terms, prior and
    transition excluded -- the FILL-24 flat-reference zero-delta
    reading); best_existing_* = the argmax runner-up (the NoveltyWon
    convention one tier up). None on the monitor-route birth and where
    no incumbent exists."""

    ev: ClassVar[str] = "context_acquired"
    context_id: int = 0
    n_members: int = 0
    score_novelty: Optional[float] = None
    incumbent_id: Optional[int] = None
    incumbent_score: Optional[float] = None
    incumbent_evidence: Optional[float] = None
    best_existing_id: Optional[int] = None
    best_existing_score: Optional[float] = None


@dataclass
class ContextBirthDeferred(EventRecord):
    """TRK2-FILL-1 (AUTHOR-FLAGGED): context-tier incumbent evidence
    floor at the acquisition boundary (final-report 3.2 / W2R-7; the
    INT-FILL-1 discipline -- defer, log, leave no state -- with
    FILL-24's flat reserved rung as the adequacy reference). Emitted
    when nu_K won the spec 4.1 argmax but the birth is DEFERRED because
    the incumbent's evidence-only terms cover the snapshot at least as
    well as the flat background hypothesis (>= 0 nats); the incumbent
    is re-elected for this snapshot and the comparison re-runs on the
    next one. --context-floor runs only; leaves no state."""

    ev: ClassVar[str] = "context_birth_deferred"
    incumbent_id: int = 0
    incumbent_score: float = 0.0
    incumbent_evidence: float = 0.0
    score_novelty: float = 0.0


@dataclass
class PredictedChannel:
    """One channel of an emitted prediction (arch 3.1).

    provenance/holder_id (KPI W10, K25(v) inherited-provenance
    counterfactual): which node's structure produced this channel --
    "own" (the committed node's own edge/transform), "inherited" (an
    ancestor's, holder_id = that ancestor), or "fallback" (rungs
    L5/L6). Additive; defaults preserve old readers."""

    type: str
    predicted_delta: float
    pred_scale: float
    provenance: str = "own"  # own | inherited | fallback
    holder_id: Optional[int] = None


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
    call sites; the context-tier record route, AMD 10.3 via INT-FILL-9,
    logs here too with tier="context" -- an additive default-valued
    field, so concept-only readers are unchanged). verdict: merged (a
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
    tier: str = "concept"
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
    # ---- hierarchy extension (AMD 2.4, 4.1; Section 18 below) ----
    # parent_link is None for roots. child_ids lists live children only.
    # A child's OWN feature_edges/transforms ARE its overrides; every
    # channel it does not hold reads through the nearest-ancestor walk
    # (hierarchy.effective_edge). kind_records is the parent's KIND-LEVEL
    # record store (AMD 2.4 / DECISION 21): observations committed AT
    # this node itself; parent-level record evidence is the lazy union
    # of the children's stores plus this one (nothing copied).
    parent_link: Optional["InheritanceLink"] = None
    child_ids: list[int] = field(default_factory=list)
    kind_records: list[InstanceRecord] = field(default_factory=list)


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
    # ---- hierarchy extension, one tier up (AMD 10.1-10.2; Section 18).
    # A SITUATION-KIND is any Context with children (ruling #5 one tier
    # up; no new node species). kind_tenures is the kind-level tenure
    # store (AMD 10.2). Channel roster per AMD DECISION 24; tenure
    # records at the R4-deduplicated grain (AMD DECISION 23, declared
    # default).
    parent_link: Optional["InheritanceLink"] = None
    child_ids: list[int] = field(default_factory=list)
    kind_tenures: list["TenureRecord"] = field(default_factory=list)
    tenure_records: list["TenureRecord"] = field(default_factory=list)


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
    "concept" (fresh instance), "track" (continuation), "novelty", or
    "fresh_child" (AMD 5.1: the reserved hypothesis's per-parent rung,
    w = log p_new_P + LLR(P; g) + log(1 + |v|/v0); parent_id names P).
    A fresh_child interpretation NEVER commits at token grain -- it is
    degenerate with matching P there (AMD 5.1) and is decided at
    encounter close by hierarchy.arbitrate_encounter (AMD 5.2)."""

    kind: str
    weight: float
    concept_id: Optional[int] = None
    track_id: Optional[int] = None
    via_fast_path: bool = False
    components: dict[str, float] = field(default_factory=dict)
    parent_id: Optional[int] = None  # fresh_child only (AMD 5.1)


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
        (nearest ancestor first, provenance-tagged; FILL-36 -- the
        wave-1 stub "empty until reification" was the D-2 defect), L5
        sculpted type-level world prior, L6 persistence (identity
        deltas) (spec 7.2). Totality is PER CHANNEL (FILL-37): emit()
        completes uncovered value-carrying channels from the rungs
        below the primary."""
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
    # Wave-3 cure round (wave-2 evaluation Section 5; registry Q-1
    # remaining routes): the five full-merge reachability routes, each
    # a single letter, each independently ablatable. Empty string
    # (default) = the wave-2 gated build, byte-identical behavior.
    #   "a" = W2R-1 SM-2 band seeding at pair-monitor nomination
    #         (amends INT-FILL-7; ledger W3R-FILL-1)
    #   "b" = W2R-3 FILL-14 cold-start length derived from alpha_e
    #         (amends FILL-14; ledger W3R-FILL-2)
    #   "c" = AMD 3.1 familiarity floor on certificate terminalization
    #         (W2R-2 reading 1, AUTHOR-FLAGGED; ledger W3R-FILL-3)
    #   "d" = FILL-1 dedup grain at the monitor: outcome-change re-arm
    #         (W2R-2 reading 4, AUTHOR-FLAGGED; ledger W3R-FILL-4)
    #   "e" = FILL-34 scope extension to declared regime-modulated
    #         FEATURE channels (W2R-2 reading 3, AUTHOR-FLAGGED;
    #         ledger W3R-FILL-5)
    routes: str = ""
    # Runner-up consolidation variant (author proposal, post-R9 TINY
    # round; ledger RU-VAR-1, AUTHOR-FLAGGED; readings RU-FILL-1).
    #   "pairwise" = the current build (DEFAULT; byte-identical
    #     behavior): peer consolidation via the SMD-2 pairwise
    #     equivalence monitors and the interval-null certificate path.
    #   "runnerup" = concept-tier peer consolidation via PARALLEL
    #     ruling-#13 identity monitors, one per serious runner-up of a
    #     match (co-activation-gated; null = "this runner-up is an
    #     adequate predictor of this committed stream"), with the
    #     verdict rendered by the EXISTING three-way comparison
    #     (sep/pool/part) over the monitors' accumulated prequential
    #     forward log-loss records at encounter closes -- no interval
    #     null, no anytime certificate (accepted trade-off); churn
    #     control = the comparison's own pricing + per-boundary
    #     hysteresis/dead zones. Dissolution monitors and the context
    #     tier keep the pairwise species (RU-FILL-1 scope).
    consolidation: str = "pairwise"
    # TRACK-2 closeout round (final-report 3.2 / wave-2 evaluation
    # W2R-7; ledger TRK2-FILL-1, AUTHOR-FLAGGED): context-tier
    # incumbent evidence floor at the acquisition boundary. False
    # (default) = the R8/R9 build, byte-identical behavior. True = when
    # nu_K wins the spec 4.1 context argmax while the ACTIVE context's
    # evidence-only terms (member + relation + scene; prior and
    # transition excluded) are >= 0 against FILL-24's flat reserved
    # reference, the one-shot birth is DEFERRED (INT-FILL-1 discipline:
    # logged, no state, re-tested next snapshot) and the incumbent is
    # re-elected. A fresh context can displace an adequately-predicting
    # incumbent only on real evidence (incumbent evidence < 0).
    context_floor: bool = False
    # SCREEN-1 attribution matrix (final-report 3.1 NEXT STEPS; ledger
    # SCR-FILL-1/2/3, all AUTHOR-FLAGGED). The ARM names what evidence
    # a pair monitor may consume (3.1 NEXT STEPS -- THEORY):
    #   "a" = pairwise-commit (DEFAULT; byte-identical current build):
    #         a pair monitor's stream x is fed ONLY by observations
    #         COMMITTED to member x by the tex sec:matching argmax.
    #   "b" = runner-up feed (3.1 NEXT STEPS -- ISSUE (b), candidate 1):
    #         the same evidence event ALSO feeds the other member's
    #         stream whenever that member was a CO-ACTIVATED runner-up
    #         on the committing token (both beat the reserved novelty
    #         rung). Per-event admissibility; the cross-score already
    #         exists (SM-6 read-only cross-scoring).
    #   "c" = PREP-2 REDEFINITION (ledger SCR2-FILL-1, AUTHOR-FLAGGED;
    #         supersedes the SCREEN-1 "c", preserved below as
    #         "cstate"): runner-up monitors as the SINGLE species on
    #         the concept peer tier (RU-VAR-1 scope: dissolution and
    #         the context tier keep the pairwise species), made
    #         PER-CHANNEL EXPRESSIVE -- a refutation (fired monitor)
    #         marks ONLY the channels responsible (the TRK3-FILL-1
    #         per-channel challenge-death grain, reused) instead of
    #         killing the pair; the verdict comes from the RU-FILL-2
    #         refit-pooled-predictive three-way comparison over the
    #         monitors' records. Carries the TRK3-FILL-1 caveat: the
    #         widened grain breached the K17(iii) distinctness budget
    #         (43 vs 11.93 on the R13 6k confirmation); the budget is
    #         reported in every run (ontology dump + K17 note).
    #   "cstate" = the SCREEN-1 "c" reading (sustained-co-activation
    #         sharing state), RENAMED and preserved verbatim so the
    #         completed screen1-tt-c-* cells stay reproducible: the
    #         mirrored feed is licensed only after the pair has been
    #         co-activated on >= cold_start_len(alpha_e) DISTINCT
    #         FILL-1 encounters, and then applies to every evidence
    #         event of either member for the monitor's life.
    arm: str = "a"
    # LEVERS, independently combinable ("", "basis", "suff",
    # "basis+suff"):
    #   "basis" = the co-activation event's PARTICIPANT basis read
    #     N-ARY (the author's N-ary note): the co-activation set is
    #     every candidate outscoring the reserved novelty rung, and
    #     SM-8 nominates every admissible pair within it, instead of
    #     the top-two pair only. Where an arm consumes co-activation,
    #     it consumes the same set.
    #   "suff" = the consolidation fire's SUFFICIENCY condition read at
    #     the SMD 2.8 per-channel LEDGER grain instead of the pooled
    #     SM-5 quorum: a non-starved monitor whose exercised ledger is
    #     FULLY certified fires (FILL-21-as-amended then decides the
    #     shape from that ledger exactly as today). One-sided (starved)
    #     fires still defer, and a certificate still requires BOTH
    #     streams, so no structure is bought from one-sided evidence.
    levers: str = ""
    # PREP-2 levers (separate flags; the SCREEN-1 `levers` string above
    # is preserved verbatim for reproducibility of the screen1-* cells).
    #   lever_basis (--lever-basis on; ledger SCR2-FILL-2,
    #     AUTHOR-FLAGGED): the CONCEPT-TIER comparison's evidence basis
    #     widened to relational participation ("r:<type>" presence +
    #     value chain) and context participation ("k:<ctx>" presence),
    #     bringing it to parity with the context tier (which already
    #     compares relation presences/values and count rungs) -- a
    #     fidelity repair toward the tex ("the concept instances ...
    #     also contribute their known relationships and previous
    #     behaviors"). Captured at commit onto the instance record;
    #     read by record_channels/ml_record_channel.
    lever_basis: bool = False
    #   lever_suff (--lever-suff on; ledger SCR2-FILL-3,
    #     AUTHOR-FLAGGED): the consolidation fire decides the shape on
    #     the CERTIFIED SUBSET when the certified-SHARED channels pay
    #     the node price (log(1/p_new) - log(1+|v|/v0), the tier
    #     ledger's own price) on their own; unsettled (OPEN) channels
    #     stay with the children (the same placement as divergent
    #     ones) and are moved up by the existing AMD 7.1 re-hoisting
    #     path if they later certify shared. Starved monitors still
    #     defer (REM-2 unchanged).
    lever_suff: bool = False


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


# =========================================================================
# 18. hierarchy.py -- parent/child structure, inheritance, overrides,
#     placement (AMD 2.4, 4, 5.3, 6, 7; owner: IMPL-1)
# =========================================================================


@dataclass
class InheritanceLink:
    """The inheritance edge P -> child (AMD 2.4): a PresenceEdge founded
    at (2,1) and EXEMPT from sculpting (the tex rules inheritance
    relationships are not sculpted). Created/destroyed ONLY by the
    journaled transactions of Section 19. provenance is the
    action-provenance tag the fresh-evidence rule reads (AMD 7.2):
    created_by in {hoist, adoption, fresh_child, bifurcation};
    counterpart = the pair/event id that created it."""

    parent_id: int
    presence: BetaCount = field(default_factory=BetaCount)  # frozen (2,1)
    created_tick: int = 0
    created_by: str = "hoist"
    counterpart: Optional[int] = None


@dataclass
class TenureRecord:
    """One retained context tenure (AMD 10.1 / DECISION 23, declared
    default): the R4-DEDUPLICATED channel observations of one committed
    context spell -- one observation per channel per tenure (first
    binding / first resolution) plus at most one further increment per
    type per NEW delta bucket. Never per-scene. channel keys use the
    Section 21 channel_key() convention."""

    start_tick: int
    end_tick: int
    context_id: int
    presences: dict[str, bool] = field(default_factory=dict)
    values: dict[str, list[float]] = field(default_factory=dict)
    transform_outcomes: dict[str, list[float]] = field(default_factory=dict)
    count_rungs: dict[str, int] = field(default_factory=dict)


@dataclass
class EtaAccumulator:
    """Self-measured hysteresis width (AMD 7.2; spec ledger convention):
    eta = running mean absolute per-encounter increment of the guarded
    statistic, kept PER GUARDED BOUNDARY, never shared. Multiplier 1x is
    the inherited declared convention."""

    mean_abs_increment: float = 0.0
    n: int = 0

    def eta(self) -> float: ...

    def observe(self, increment: float) -> None: ...


@dataclass
class OverrideAccumulator:
    """W_over(child, channel) (AMD 4.4): running prequential divergence
    of the child's own observations against the LEAVE-ONE-OUT inherited
    predictive (AMD DECISION 6 as drafted: ancestor posterior minus the
    tested child's own journaled contributions, decay events interleaved
    in journal order). OVERRIDE BORN iff W > +eta; RETIRES iff, after
    birth, W < -eta. No novelty price; dead zone only. Feeds M_i via
    NEGATED increments (AMD 4.4 (a)/(b): birth freezes the accrued
    deficit into M_i; recomputation over the current channel set is
    forbidden)."""

    child_id: int
    channel: str
    w_over: float = 0.0
    born: bool = False
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0


@dataclass
class MembershipAdvantage:
    """M_i (AMD 4.4 / 5.3): the NEGATION of the W_over stream summed
    over the child's inherited channels, override-birth deficits
    retained. EVICT to ROOT iff M_i < -eta_evict (its own self-measured
    band), event-driven (episode close that advanced M_i; override
    birth), fresh-evidence-ruled, taking PRECEDENCE over dissolution
    when both are licensed (AMD 5.3)."""

    child_id: int
    m: float = 0.0
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0


@dataclass
class PlacementStat:
    """P_c (AMD 7.1): per (parent, channel) running pooled-vs-per-child
    marginal difference over the FULL sibling set plus the parent's
    kind-level store. HOIST UP iff P_c > +eta_c; DEVOLVE iff
    P_c < -eta_c; else keep. Non-holders price absences through their
    own Beta chains (the hair configuration). Reversible edits: fire
    from this record statistic per FILL-2 (SM-1(b))."""

    parent_id: int
    channel: str
    p_c: float = 0.0
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)


class Hierarchy:
    """Effective-structure resolution and hierarchy state (AMD 4.1).

    RESOLUTION ORDER (binding, both tiers): a node's effective edge set
    for scoring/prediction is its OWN edges plus, for every channel it
    does not hold, the NEAREST ancestor's edge on that channel (walk
    parent_link upward; first holder wins; an override SHADOWS the
    parent edge, never adds to it). Transforms and successor edges walk
    (node, K) then (parent, K) ... before the generic fallback ladder
    (prediction rung L4 is this walk, no longer structurally empty).
    Match score factorizes LLR(child) = LLR(parent) + override terms
    (AMD 4.1); one parent evaluation is shared by all siblings, and the
    candidate scan uses the admissible bound-and-verify descent of
    AMD 9.1 item 5 (B_P cached per parent, recomputed only on override
    birth/retirement, q_f replaced by its retention-cap lower bound)."""

    def __init__(self, ontology: Ontology) -> None: ...

    def effective_edge(self, node_id: int, channel: str,
                       tier: str = "concept"
                       ) -> Optional[tuple[int, ValueEdge]]:
        """(holder_id, edge) for the most specific holder, else None."""
        ...

    def effective_transform(self, concept_id: int, context_id: int,
                            transform_type: str
                            ) -> Optional[tuple[int, Transform]]:
        """Walk (C,K), (parent(C),K), ... (AMD 4.1); None -> fallback."""
        ...

    def ancestors(self, node_id: int, tier: str = "concept") -> list[int]: ...

    def is_ancestor(self, a_id: int, b_id: int,
                    tier: str = "concept") -> bool:
        """Pair-admissibility input (AMD 3.1: ancestor pairs are
        EXCLUDED from the sameness test; they route to the dissolution
        monitor / placement machinery)."""
        ...

    def descent_bound(self, parent_id: int) -> float:
        """B_P: cached admissible max override gain over children
        (AMD 9.1 item 5)."""
        ...

    def sculpt_target(self, node_id: int, channel: str,
                      tier: str = "concept") -> int:
        """Where a committed observation lands (AMD 4.3): the most
        specific EXISTING edge holder for this channel -- own override
        else nearest ancestor holder else node_id itself (birth-table
        acquisition at the committed node). Exactly-once rule
        (AMD 8)."""
        ...


def arbitrate_encounter(track: Track, parent_id: int, shadow_llr: float,
                        ontology: Ontology, background: Background,
                        journal: Journal, tick: int) -> "EncounterVerdict":
    """AMD 5.2 encounter-close arbitration: compare (i) each existing
    child of P on override terms + track continuity, (ii) P itself,
    (iii) fresh child of P at log p_new_P + shadow(record) + valence.
    Scored on likelihood + override terms ONLY -- the draft's stated
    5.2 form; per FILL-7 (AMD DECISION 22) the TOKEN argmax keeps the
    tempered attendance prior as written, no apportionment, and the K6
    misroute detector monitors the resulting attendance-gap trap.
    TIES NEVER WRITE INTO A CHILD (AMD 5.2 rule 3): unseparated tokens
    commit at P. The journal commits under the winner; a fresh-child
    win folds the divergent record as the founding record with
    overrides founded by replay where the 4.4 band is already
    cleared."""
    ...


@dataclass
class EncounterVerdict:
    """Result of arbitrate_encounter (AMD 5.2)."""

    winner_kind: str  # child | parent | fresh_child
    winner_id: Optional[int] = None
    s_winner: float = 0.0
    s_parent: float = 0.0
    s_fresh_child: float = 0.0


# =========================================================================
# 19. merge.py / founding.py -- three-way sameness, four-way root-parent,
#     founding transactions (AMD 2, 5.3, 6; owner: IMPL-2). VERDICT
#     ROUTING per FILL-2 (SMD SM-1(b) reversibility asymmetry):
#       REVERSIBLE edits -- hoist, devolve, adoption, eviction, override
#         birth/retirement -- MAY fire from these record comparisons
#         (and from monitor certification).
#       DESTRUCTIVE edits -- merge (H_pool execution), dissolution --
#         fire ONLY on Section 21 monitor certification; the record
#         verdict for them is logged as pressure (ThreeWayResult with
#         executed=False), never executed directly.
# =========================================================================


@dataclass
class ChannelMarginal:
    """Per-channel conjugate marginals (AMD 2.2): ml_sep = two-chain,
    ml_pool = pooled, both replayed from the declared founding priors
    over the pair's retained records (R4 grain). placement reads the
    winning partition: SHARED iff ml_pool >= ml_sep (AMD 2.4)."""

    channel: str
    ml_sep: float = 0.0
    ml_pool: float = 0.0


@dataclass
class ThreeWayResult:
    """AMD 2.3 verdict record. S_sep = log ML_sep; S_pool = log ML_pool
    + price; S_part = log ML_part - price, with log ML_part the
    placement marginal sum_c [logsumexp(ml_pool(c), ml_sep(c)) - log 2]
    (FILL-6 / AMD DECISION 2: marginal, not per-channel argmax); price
    = log(1/p_new) - log(1 + |v|/v0). verdict in {sep, pool, part,
    adopt}; incumbent retained inside the per-boundary dead zones
    (three EtaAccumulators per pair); third-placed-incumbent near-ties
    resolve to the REVERSIBLE verdict (part over pool, AMD 2.3 /
    DECISION 11). executed=False when routing (FILL-2) withholds
    execution (destructive verdicts; cross-parented H_part pressure,
    AMD DECISION 18)."""

    a_id: int
    b_id: int
    tier: str = "concept"
    s_sep: float = 0.0
    s_pool: float = 0.0
    s_part: float = 0.0
    s_adopt: Optional[float] = None  # root-parent four-way (AMD 5.3)
    verdict: str = "sep"
    channels: list[ChannelMarginal] = field(default_factory=list)
    shared: list[str] = field(default_factory=list)
    override: list[str] = field(default_factory=list)
    price: float = 0.0
    executed: bool = False


@dataclass
class PairComparisonState:
    """Persistent per-pair incremental state (AMD 3): cached score
    decomposition, three per-boundary EtaAccumulators, fresh-evidence
    provenance (evidence accrued after the action a reversal would
    reverse). Keyed (tier, min_id, max_id); follows aliases (AMD 7.3
    item 8)."""

    a_id: int
    b_id: int
    tier: str = "concept"
    channels: dict[str, ChannelMarginal] = field(default_factory=dict)
    eta_sep_pool: EtaAccumulator = field(default_factory=EtaAccumulator)
    eta_sep_part: EtaAccumulator = field(default_factory=EtaAccumulator)
    eta_pool_part: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0


def three_way_comparison(a_id: int, b_id: int, ontology: Ontology,
                         background: Background,
                         state: PairComparisonState,
                         valence: float, v0: float,
                         tier: str = "concept") -> ThreeWayResult:
    """AMD 2 (concept tier) / AMD 10.2 (context tier), under the AMD 3.1
    admissibility rules: ancestor pairs REJECTED (route to dissolution
    monitor); sibling pairs restricted to the override-channel basis
    (an H_part win founds an INTERMEDIATE parent, AMD DECISION 17);
    cross-parented pairs sep/pool only with H_part pressure logged
    (DECISION 18); root-parent pairs get the four-way argmax with
    S_adopt = log ML_part (no price), which dominates H_part
    (AMD 5.3)."""
    ...


# ---- founding transactions (founding.py). Each is ATOMIC, JOURNALED
# with exact inverse, and performs the FULL re-accounting list of
# AMD 7.3 items 1-8 (+ 9-13 at the context tier, AMD 10.7) plus SMD
# SM-14 (monitor state follows aliases). Founding states are the pinned
# SEQUENTIAL FLOORED REPLAY (AMD 2.4 / DECISION 4): the verbatim tex
# update datum-by-datum in record order with the beta floor enforced at
# every step, from the declared founding priors.


def sequential_floored_replay(values: list[float], sigma_f: float
                              ) -> NGSummary:
    """The pinned founding replay (AMD 2.4). Closed form (xbar, n,
    1/2 + n/2, sigma_f^2 + S/2) only in the no-floor-contact case;
    where they disagree the sequential replay wins."""
    ...


def apply_hoist(result: ThreeWayResult, ontology: Ontology,
                background: Background, journal: Journal,
                tick: int) -> "HoistEvent":
    """Found parent P over (A, B) per AMD 2.4: SHARED channels replayed
    pooled onto P and REMOVED from children (journaled moves); OVERRIDE
    channels untouched, P silent; shared transforms re-keyed (P, K);
    inheritance links at (2,1) sculpting-exempt; P born with empty
    kind-level store; ledger +1 node from ONE call site; a hoist moves
    NO attendance (AMD 7.3 item 4, per FILL-7 the DECISION-22 gap is
    accepted and monitored). Context tier: relationship-node pooling
    with aliases per AMD 10.2. When fired by a monitor, the SM-23
    certificate pin binds the partition on certified support."""
    ...


def apply_adoption(root_id: int, parent_id: int, result: ThreeWayResult,
                   ontology: Ontology, journal: Journal,
                   tick: int) -> "AdoptionEvent":
    """AMD 5.3: root I becomes P's child; channels pooling with P's
    read through P (I's copies journal-moved), divergent channels stay
    as overrides. No node created or destroyed, no price; dead zone +
    fresh-evidence rule only."""
    ...


def apply_eviction(child_id: int, ontology: Ontology, journal: Journal,
                   tick: int) -> "EvictionEvent":
    """AMD 5.3 reversal by journal inversion: inheritance link removed;
    inherited channels refounded as own edges by sequential replay over
    the child's records where they carry mass; destination ROOT,
    always. Fired by MembershipAdvantage band crossing."""
    ...


def apply_dissolution(child_id: int, ontology: Ontology,
                      journal: Journal, tick: int) -> "DissolutionEvent":
    """AMD 6 execution, DESTRUCTIVE: fires ONLY on the child-vs-parent
    monitor's consolidation certificate (Section 21; FILL-2). Child's
    records fold into the parent's lazy union; overrides replay into
    parent channels where they carried mass; identity becomes an alias
    (episodic references survive); ledger -1 node. A parent left with
    fewer than two children devolves to the last child by journal
    inversion (AMD DECISION 10)."""
    ...


def apply_merge_certified(survivor_id: int, absorbed_id: int,
                          certificate: "ConsolidationCertificate",
                          ontology: Ontology, journal: Journal,
                          tick: int) -> MergeEvent:
    """Full merge, DESTRUCTIVE: only from an all-SHARED no-residue
    certificate (SMD 2.8 / SM-11 / SM-23). Carried spec-8.3
    re-accounting (alias, ledger N1~ restore) plus SM-14."""
    ...


def apply_devolve(parent_id: int, channel: str, ontology: Ontology,
                  journal: Journal, tick: int) -> "DevolveEvent":
    """AMD 7.1: parent's edge on c pushes down to the children that
    carry it; fired by PlacementStat band crossing (reversible)."""
    ...


# =========================================================================
# 20. Acquisition extension -- the reserved ladder with fresh-child rungs
#     (AMD 5.1, 10.5; owner: IMPL-4 in acquisition.py/matching.py)
# =========================================================================

# Smallest-structure-first escape ladder, extended (AMD DECISION 8/26):
#   edge < transform < fresh-child concept < concept
#        < fresh-child context < root context
ESCAPE_LADDER: tuple[str, ...] = (
    "edge", "transform", "fresh_child_concept", "concept",
    "fresh_child_context", "context",
)


class LocalizedNovelty:
    """Per-parent reserved novelty mass p_new_P (AMD 5.1 / DECISION 7):
    an attendance sub-ledger of the existing per-context localization
    species, falling back to the enclosing scope when young; folds into
    the enclosing scope on dissolution (AMD 7.3 item 4). Implemented on
    AttendanceLedger; declared here as contract."""

    def p_new_under(self, parent_id: int) -> float: ...

    def on_child_created(self, parent_id: int, child_id: int) -> None: ...

    def fold_into_parent_scope(self, parent_id: int) -> None: ...


# =========================================================================
# 21. pair_monitors.py -- the shadow-monitor family (SMD 2, 4, 5;
#     owner: IMPL-3). Conventions frozen by ledger: FILL-3 = SM-3
#     reading (i) model-scoped null (every quoted clock is a
#     reading-(i) clock); FILL-4 = SM-24(a) band-share; FILL-5 =
#     SM-26(a) certificate-gated re-nomination. alpha_e = 1e-3
#     (boundary 6.91 nats), reused lifetime false-split rate (SM-7).
#     Channel keys: "f:<type>" features, "r:<type>" relations,
#     "t:<ctx_id>:<type>" transforms under a context key (per-channel
#     ledgers are naturally per-(channel, context-key), SM-12);
#     context tier: "agg:<rel_key>", "rung:<concept>:<j>",
#     "succ:<action>:<dest>", "tx:<concept>:<type>".
# =========================================================================


@dataclass
class BandAccumulator:
    """SMD 2.3 / SM-2: previsible running mean of d (dbar) and running
    CENTERED mean absolute deviation |d_i - dbar_(i-1)|, both decaying
    on the edge-statistics effective-evidence schedule. Delta_t = 1.0 x
    centered MAD (declared unit). Seeded IN NATS at 0.798 x floor/scale
    (scale = the LARGER member predictive scale at nomination) until
    real events accrue; the seed decays out on the ordinary schedule."""

    dbar: float = 0.0
    centered_mad: float = 0.0
    n_eff: float = 0.0
    seed: float = 0.0

    def delta(self) -> float: ...

    def observe(self, d: float) -> None: ...


@dataclass
class BettingWealth:
    """One e-process wealth (SMD 2.5): betting supermartingale with
    Robbins normal-mixture over lambda; variance accumulator = running
    empirical variance of past payoffs, noise-floored. Valid under the
    FILL-3 model-scoped (sub-Gaussian at self-measured payoff scale)
    null. log_wealth crosses log(1/alpha_e) = 6.91 to certify."""

    log_wealth: float = 0.0
    payoff_var: float = 0.0
    n: int = 0

    def bet(self, payoff: float) -> None: ...

    def crossed(self, alpha_e: float) -> bool: ...


@dataclass
class StreamWealths:
    """The six wealths of ONE stream (SMD 2.4): consolidation quadruple
    W_plus (null E[d]>=+Delta), W_minus (null E[d]<=-Delta), guards
    W_0A (null E[m_A]<=0), W_0B (null E[m_B]<=0); distinctness pair
    D_plus (null E[d]<=+Delta), D_minus (null E[d]>=-Delta).
    Consolidation trigger = min of the quadruple over the boundary on
    BOTH streams (SM-5, mutual, no budget split)."""

    w_plus: BettingWealth = field(default_factory=BettingWealth)
    w_minus: BettingWealth = field(default_factory=BettingWealth)
    w_0a: BettingWealth = field(default_factory=BettingWealth)
    w_0b: BettingWealth = field(default_factory=BettingWealth)
    d_plus: BettingWealth = field(default_factory=BettingWealth)
    d_minus: BettingWealth = field(default_factory=BettingWealth)
    n_events: int = 0


@dataclass
class ChannelLedgerEntry:
    """Per exercised channel (SMD 2.8 / SM-10): its own six wealths per
    stream, its own two DEAD mirrors (against E[m_A]>=0 / E[m_B]>=0,
    pooled across streams, per channel ONLY), and its OWN band
    accumulators per stream (per-channel wealths bet against
    per-channel bands, never the pair aggregate). state: OPEN ->
    SHARED (own min-of-four crossed on BOTH streams) | DIVERGENT (a D
    wealth crossed) | DEAD (both mirrors crossed). OPEN/DEAD route to
    override at execution; DEAD excluded from the all-SHARED condition
    in both directions."""

    channel: str
    stream_a: StreamWealths = field(default_factory=StreamWealths)
    stream_b: StreamWealths = field(default_factory=StreamWealths)
    band_a: BandAccumulator = field(default_factory=BandAccumulator)
    band_b: BandAccumulator = field(default_factory=BandAccumulator)
    dead_mirror_a: BettingWealth = field(default_factory=BettingWealth)
    dead_mirror_b: BettingWealth = field(default_factory=BettingWealth)
    state: str = "OPEN"  # OPEN | SHARED | DIVERGENT | DEAD


# PairMonitor lifecycle states (SMD 2.9 / SM-13; no timeout exists):
PAIR_MONITOR_STATES: tuple[str, ...] = (
    "LIVE",            # accumulating
    "ARMED",           # pair-level trigger crossed, ledger not yet
                       # executable (all-OPEN deferral, SM-11)
    "CONSOLIDATED",    # consolidation executed (shape per ledger)
    "CHALLENGE_DEAD",  # mutual distinctness certified (D_plus on A's
                       # stream AND D_minus on B's)
    "CROSS_FIRED",     # foreign-direction D crossing -> handed to
                       # re-arbitration family
    "MEMBER_DEAD",     # a member merged/dissolved/evicted from under it
    "RETIRED",         # decay retirement (effective-evidence schedule)
)


@dataclass
class PairMonitor:
    """The equivalence monitor for one nominated pair (SMD 2).

    SHADOW FORM (SM-4): LIVE-COMMITTED CROSS-SCORING -- each side
    scores the other's deduplicated stream with its CURRENT committed
    state; READ-ONLY (SM-6): cross-scoring writes nothing. No
    monitor-private predictive state exists: only wealths, bands,
    dedup keys, provenance. stream_a = events of instances committed to
    a_id; stream_b likewise. DEDUP (SMD 2.7): the same R4 evidence-event
    rule as the identity monitors, re-armed per encounter (FILL-1
    boundary); dedup_seen holds (stream, channel, bucket) keys for the
    CURRENT encounter per stream. events_a/events_b count events since
    nomination (starved-stream detection: SM-22 -- one stream empty
    since nomination licenses AT MOST the reversible absorb/hoist from
    the live stream's four corners, never destructive merge).
    reopen_gate: FILL-5 / SM-26(a) -- after CHALLENGE_DEAD, re-nominate
    only when the certified-DIVERGENT channels' running drift is
    observed back inside the band (previsible screen); reopen_count is
    retained provenance. Ancestor pairs are NEVER PairMonitor members
    at peer grain -- the (child, parent-inherited) DISSOLUTION monitor
    (SMD 3.3) is a PairMonitor with b_is_inherited_view=True, whose
    consolidation verdict routes to apply_dissolution and whose
    directional drift the other way is override birth."""

    a_id: int
    b_id: int
    tier: str = "concept"  # concept | context
    b_is_inherited_view: bool = False  # dissolution monitor (SMD 3.3)
    state: str = "LIVE"
    stream_a: StreamWealths = field(default_factory=StreamWealths)
    stream_b: StreamWealths = field(default_factory=StreamWealths)
    band_a: BandAccumulator = field(default_factory=BandAccumulator)
    band_b: BandAccumulator = field(default_factory=BandAccumulator)
    channels: dict[str, ChannelLedgerEntry] = field(default_factory=dict)
    dedup_seen: set[tuple[str, str, str]] = field(default_factory=set)
    events_a: int = 0
    events_b: int = 0
    nominated_by: str = "coactivation"  # coactivation | near_spawn |
                                        # split_child | tenure_runner_up
    nomination_tick: int = 0
    provenance_tick: int = 0  # fresh-evidence floor for reversals
    reopen_count: int = 0
    n_eff: float = 0.0  # decay clock (retirement)


@dataclass
class ConsolidationCertificate:
    """Closure record of a consolidation verdict (SMD 2.3/2.8):
    terminal PER-CHANNEL bands (FROZEN constants -- the FILL-4 /
    SM-24(a) band-share quantity the split side inherits), exercised
    support, wealth values, executed shape. Consolidation-born
    structures carry this; identity-monitor challenges against them run
    the banded D_plus betting form IN PLACE OF the pure-LR challenger
    wealth (monitors.py contract)."""

    pair: tuple[int, int]
    tier: str = "concept"
    shape: str = "hoist"  # full_merge | hoist | parent_with_children
    terminal_channel_bands: dict[str, float] = field(default_factory=dict)
    exercised_support: list[str] = field(default_factory=list)
    shared: list[str] = field(default_factory=list)
    divergent: list[str] = field(default_factory=list)
    tick: int = 0


@dataclass
class DistinctnessCertificate:
    """Closure record of CHALLENGE_DEATH (SM-21): the certified
    DIVERGENT channels with terminal drift and band -- the FILL-5
    re-nomination screen reads these."""

    pair: tuple[int, int]
    tier: str = "concept"
    divergent_channels: dict[str, float] = field(default_factory=dict)
    terminal_bands: dict[str, float] = field(default_factory=dict)
    tick: int = 0


class PairMonitorPool:
    """Nomination, scoring, verdicts, execution routing (SMD 2.9, 6.1).

    NOMINATION (SM-8), never scanned: co-activation top-two only (<= 1
    pair per co-activation event -- KPI K19(i) spawn invariant),
    near-spawn, automatic split-child monitors, context tenure
    runner-ups. Ancestor pairs route to the dissolution monitor.
    ALPHA (SM-7): alpha_e per opened monitor per firing family, same-
    family accounting only. EXECUTION (SM-11/SM-23): pair-level
    crossing TRIGGERS only; full merge iff ALL exercised channels
    SHARED and nothing outside exercised support; SHARED nonempty ->
    hoist with DIVERGENT/OPEN/DEAD as overrides; all-OPEN fire arms
    and defers. Early-hoist is PENDING and NOT implemented (SM-11).
    SM-23 binds arbitration: keep-separate is not in the verdict set;
    SHARED must pool; DIVERGENT must remain overrides; record freedom
    covers OPEN/unexercised residue, DEAD routing, founding detail."""

    def __init__(self, ontology: Ontology, hierarchy: Hierarchy,
                 alpha_e: float = 1e-3) -> None: ...

    def nominate(self, a_id: int, b_id: int, route: str, tier: str,
                 tick: int) -> Optional[PairMonitor]: ...

    def score_event(self, committed_id: int, channel: str, bucket: str,
                    l_committed: float, l_counterpart_of: dict[int, float],
                    l_fallback: float, encounter_id: int,
                    tick: int) -> None:
        """Feed one deduplicated evidence event of a committed instance
        to every live monitor holding committed_id as a member.
        l_counterpart_of[x] = x's live-committed cross-score of this
        event (read-only). Differential increments are free on
        co-activation events (matching computed both scores)."""
        ...

    def verdicts(self, tick: int) -> list["EventRecord"]:
        """Collect crossings -> ConsolidationFired / ChallengeDied /
        CrossFired events; route executions per Section 19."""
        ...

    def on_structure_moved(self, tier: str, old_id: int,
                           new_id: Optional[int]) -> None:
        """SM-14: monitor state follows aliases atomically or retires
        (MEMBER_DEAD)."""
        ...


@dataclass
class VirtualShadowState:
    """The birth direction's virtual shadow (SMD 4.1): a structure
    seeded EMPTY at commit and grown prequentially from the incumbent's
    own deduplicated stream -- scratch state scoped to its monitor's
    lifecycle (SM-6; retired/restarted with it). First occurrences
    priced by the background law, then folded by ordinary sculpting."""

    presence: dict[str, BetaCount] = field(default_factory=dict)
    values: dict[str, NGSummary] = field(default_factory=dict)


class TenureBirthMonitor:
    """SM-15: the context-tier port of the identity monitor -- one per
    tenure, spawned at tenure commit; null = incumbent Context FROZEN
    at commit; challengers = rival contexts at ledger masses + the
    VirtualShadowState + background. Wealth is a PURE LIKELIHOOD RATIO
    (no betting form, no band; untouched by FILL-3). Firing routes to
    re-arbitration whose verdict set INCLUDES BIRTH (amending
    fire-only-reopens); the ContextRearbitration event carries the
    verdict. SM-17 rollup: at tenure end, terminal wealth folds into a
    per-context cross-tenure accumulator hedged by the reused novelty
    mass, so gentle regimes accumulate to birth across tenures."""

    def __init__(self, context_id: int, committed_view: Any,
                 ledger_masses: dict[int, float],
                 alpha_s0: float) -> None: ...

    def update(self, event_key: tuple[str, str], null_ll: float,
               alt_lls: dict[str, float]) -> None: ...

    def fired(self, valence: float, v0: float) -> bool: ...

    def terminal_wealth(self) -> float: ...


# =========================================================================
# 22. New event records (KPI W10; arch 3.1 extension). Structural
#     events carry tier ("concept" | "context") -- analysis keys alias
#     maps by (tier, id), never by bare id (the BUG-11 lesson).
#
#     W10 ACTION PROVENANCE (REM-6 / ledger REM6-FILL-2; charter C3(a)):
#     reversal-capable structural events additionally carry evidence_n
#     -- the guarded boundary's OWN deduplicated evidence count at
#     fire, the exact quantity the fresh-evidence rule consulted
#     (placement: the record basis, INT-FILL-2; overrides: the
#     accumulator's observed increments; membership: the child's
#     record basis; dissolution: the monitor's scored deduplicated
#     events on the child's stream (FILL-17 verdict basis), the
#     K16(iv) zero-evidence T1 probe). Pure logging: nothing reads it.
# =========================================================================


@dataclass
class HoistEvent(EventRecord):
    """AMD 2.4 founding transaction executed (H_part win or certified
    hoist). fired_by: record | monitor (FILL-2 routing evidence)."""

    ev: ClassVar[str] = "hoist"
    tier: str = "concept"
    parent_id: int = 0
    child_a: int = 0
    child_b: int = 0
    shared_channels: list[str] = field(default_factory=list)
    override_channels: list[str] = field(default_factory=list)
    s_sep: float = 0.0
    s_pool: float = 0.0
    s_part: float = 0.0
    price: float = 0.0
    fired_by: str = "record"


@dataclass
class DevolveEvent(EventRecord):
    """AMD 7.1 channel pushed down (P_c < -eta_c)."""

    ev: ClassVar[str] = "devolve"
    tier: str = "concept"
    parent_id: int = 0
    channel: str = ""
    receiving_children: list[int] = field(default_factory=list)
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)


@dataclass
class ChannelHoisted(EventRecord):
    """AMD 7.1 re-hoist of one channel (P_c > +eta_c), with override
    founding by replay for children clearing the 4.4 band (the hair
    example; KPI K13)."""

    ev: ClassVar[str] = "channel_hoisted"
    tier: str = "concept"
    parent_id: int = 0
    channel: str = ""
    p_c: float = 0.0
    eta_c: float = 0.0
    overrides_founded: list[int] = field(default_factory=list)
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)


@dataclass
class AdoptionEvent(EventRecord):
    """AMD 5.3 adoption (four-way argmax, S_adopt wins)."""

    ev: ClassVar[str] = "adoption"
    tier: str = "concept"
    parent_id: int = 0
    child_id: int = 0
    s_adopt: float = 0.0
    s_sep: float = 0.0
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)
    # SCR2-LOG-1 (pure logging, additive; author's instrumentation
    # note): the parent's live-child count AFTER this adoption, and
    # whether the adoption made it a >= 3-member parent. No decision
    # surface reads these.
    parent_children_after: Optional[int] = None
    gained_third_member: Optional[bool] = None


@dataclass
class EvictionEvent(EventRecord):
    """AMD 5.3 eviction to root (M_i < -eta_evict)."""

    ev: ClassVar[str] = "eviction"
    tier: str = "concept"
    parent_id: int = 0
    child_id: int = 0
    m_i: float = 0.0
    eta_evict: float = 0.0
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)


@dataclass
class DissolutionEvent(EventRecord):
    """AMD 6 dissolution, monitor-certified (FILL-2). alias child ->
    parent (KPI 2.4 alias discipline)."""

    ev: ClassVar[str] = "dissolution"
    tier: str = "concept"
    parent_id: int = 0
    child_id: int = 0
    certificate_pair: tuple[int, int] = (0, 0)
    evidence_n: Optional[int] = None   # W10: monitor events at fire (K16 iv)
    # REM8-FILL-1 emit-side closure (gate-r5 R-2): when this
    # dissolution left the parent with exactly one live child and the
    # AMD DECISION 10 devolve-to-last-child fired in the same
    # transaction, the fold is recorded here (additive, default-valued;
    # pre-existing artifacts and non-devolve dissolutions carry None).
    # devolved_channels uses the FILL-11 channel-key vocabulary
    # ("f:<type>" / "t:<type>"; context tier "agg:<ca>|<cb>|<rt>",
    # "succ:<action>:<dest>", "rung:<cid>:<j>" for j >= 2). The
    # analysis-side state-alias fallback (REM8-FILL-1) becomes a pure
    # cross-check once every devolve is event-carried.
    devolved_parent_id: Optional[int] = None
    devolved_into_id: Optional[int] = None
    devolved_channels: Optional[list[str]] = None


@dataclass
class OverrideBorn(EventRecord):
    """AMD 4.4 override birth (W_over > +eta_c); replay-founded."""

    ev: ClassVar[str] = "override_born"
    tier: str = "concept"
    child_id: int = 0
    channel: str = ""
    w_over: float = 0.0
    eta_c: float = 0.0
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)


@dataclass
class OverrideRetired(EventRecord):
    """AMD 4.4 override retirement (post-birth W_over < -eta_c);
    triggers a dissolution-monitor evaluation (AMD 6)."""

    ev: ClassVar[str] = "override_retired"
    tier: str = "concept"
    child_id: int = 0
    channel: str = ""
    w_over: float = 0.0
    evidence_n: Optional[int] = None   # W10 action provenance (REM6-FILL-2)


@dataclass
class FreshChildBorn(EventRecord):
    """AMD 5.2 encounter-close fresh-child birth (KPI K1, K6, K25)."""

    ev: ClassVar[str] = "fresh_child_born"
    tier: str = "concept"
    parent_id: int = 0
    child_id: int = 0
    chain_id: int = 0
    shadow_score: float = 0.0
    log_p_new_parent: float = 0.0
    overrides_at_birth: list[str] = field(default_factory=list)


@dataclass
class PairNominated(EventRecord):
    """SMD 2.9 nomination (KPI K19(i) spawn invariant audits this
    stream: <= 1 pair per co-activation event)."""

    ev: ClassVar[str] = "pair_nominated"
    tier: str = "concept"
    a_id: int = 0
    b_id: int = 0
    route: str = "coactivation"
    reopen_count: int = 0
    dissolution_monitor: bool = False


@dataclass
class PairChannelCertified(EventRecord):
    """SMD 2.8 per-channel certificate transition OPEN -> SHARED /
    DIVERGENT / DEAD (KPI K17 confusion matrix input)."""

    ev: ClassVar[str] = "pair_channel_certified"
    tier: str = "concept"
    a_id: int = 0
    b_id: int = 0
    channel: str = ""
    state: str = "SHARED"
    band: float = 0.0
    n_events_a: int = 0
    n_events_b: int = 0


@dataclass
class ConsolidationFired(EventRecord):
    """SMD 2.4 pair-level consolidation trigger crossing. executed
    shape may be deferred (SM-11 all-OPEN arm)."""

    ev: ClassVar[str] = "consolidation_fired"
    tier: str = "concept"
    a_id: int = 0
    b_id: int = 0
    shape: str = "deferred"  # full_merge | hoist | deferred
    min_wealth_a: float = 0.0
    min_wealth_b: float = 0.0
    starved: bool = False  # SM-22 reversible-only path


@dataclass
class ChallengeDied(EventRecord):
    """SMD 2.4 mutual distinctness certified; monitor closes."""

    ev: ClassVar[str] = "challenge_died"
    tier: str = "concept"
    a_id: int = 0
    b_id: int = 0
    d_plus_a: float = 0.0
    d_minus_b: float = 0.0
    divergent_channels: list[str] = field(default_factory=list)
    # SCR2-FILL-1 (arm "c", additive): True = a PER-CHANNEL refutation
    # mark from a fired runner-up monitor -- the pair is NOT closed;
    # only divergent_channels are settled DIVERGENT. None/absent = a
    # pair-closing challenge death (every pre-PREP-2 line).
    channel_mark: Optional[bool] = None


@dataclass
class PairMonitorClosed(EventRecord):
    """SM-13 lifecycle closure, every route (KPI K19 monitor-population
    accounting)."""

    ev: ClassVar[str] = "pair_monitor_closed"
    tier: str = "concept"
    a_id: int = 0
    b_id: int = 0
    reason: str = "consolidated"  # consolidated | challenge_dead |
                                  # cross_fired | member_dead | retired
    n_events_a: int = 0
    n_events_b: int = 0
    # TRK3-LOG-1 (additive, pure logging): last scored-evidence tick
    # and decayed effective evidence at closure -- the retirement
    # forensics surface (lapsed-traffic vs active-traffic decay) --
    # plus the closure-time channel-ledger state histogram (the
    # closed_ledgers content the artifacts previously discarded).
    last_event_tick: int = 0
    n_eff: float = 0.0
    n_open: int = 0
    n_shared: int = 0
    n_divergent: int = 0
    n_dead: int = 0


@dataclass
class ContextBirthByMonitor(EventRecord):
    """SM-15 birth branch of the tenure monitor's re-arbitration (KPI
    K26): the night-context route. Distinct from ContextAcquired
    (flat-argmax zero-overlap birth, retained per SMD 6.1 rule 3)."""

    ev: ClassVar[str] = "context_birth_by_monitor"
    context_id: int = 0
    incumbent_id: int = 0
    terminal_wealth: float = 0.0
    boundary: float = 0.0
    via_rollup: bool = False  # SM-17 cross-tenure accumulation


@dataclass
class CoactSetLogged(EventRecord):
    """SCR2-LOG-1 (pure logging, every cell; author's instrumentation
    note): a co-activation SET of size >= 3 -- three or more concepts
    contended on one token (every scored candidate outscoring the
    reserved novelty rung, the same set the SCREEN-1 "basis" lever
    consumes; the committed rung included). No decision surface reads
    this event."""

    ev: ClassVar[str] = "coact_set"
    token_idx: int = 0
    committed_id: int = 0
    member_ids: list[int] = field(default_factory=list)


ABSTRACTION_EVENT_TYPES: tuple[type, ...] = (
    HoistEvent, DevolveEvent, ChannelHoisted, AdoptionEvent,
    EvictionEvent, DissolutionEvent, OverrideBorn, OverrideRetired,
    FreshChildBorn, PairNominated, PairChannelCertified,
    ConsolidationFired, ChallengeDied, PairMonitorClosed,
    ContextBirthByMonitor, CoactSetLogged,
)

ALL_EVENT_TYPES = ALL_EVENT_TYPES + ABSTRACTION_EVENT_TYPES


# =========================================================================
# 23. Sidecar schemas (KPI Section 7; harness-side ONLY -- written by
#     harness.py/gyms from ground truth; the learner never sees them.
#     Owner: IMPL-5. Each serializes as one JSONL line per record.)
# =========================================================================


@dataclass
class NoveltyLogEntry:
    """KPI W1 world-novelty log. novelty_class per charter F-3:
    new-kind | new-individual-of-known-kind | duplicate-respawn."""

    tick: int
    object_id: str
    kind: str
    novelty_class: str
    replaced_id: Optional[str] = None


@dataclass
class TruthSidecarRecord:
    """KPI W1 per-tick truth sidecar (truth_sidecar.jsonl): situation
    type + INSTANCE id (W5), generative regime class, encounter/tenure
    boundary marks (G7 audits read these), novelty entries, per-token
    kind lineage chain (token object_id -> kind -> super-kind, aligned
    with truth.jsonl idx order)."""

    tick: int
    situation_type: str = ""
    situation_instance: str = ""
    regime_class: str = ""
    tenure_boundary: bool = False
    encounter_ends: list[str] = field(default_factory=list)  # object ids
    novelty: list[NoveltyLogEntry] = field(default_factory=list)
    token_kind_lineage: list[list[str]] = field(default_factory=list)


@dataclass
class HierarchyLevelTemplate:
    """KPI W2: one level of the generative hierarchy. Channels shared
    at this level vs divergent below it, with separations in noise
    units (sigma_f), derived from the generative trait specs."""

    level_name: str  # e.g. "kind", "super_kind"
    members: list[str] = field(default_factory=list)  # kind/sublabel ids
    shared_channels: dict[str, float] = field(default_factory=dict)
    divergent_channels: dict[str, float] = field(default_factory=dict)


@dataclass
class HierarchySidecar:
    """KPI W2 hierarchy sidecar (hierarchy_truth.json, once per run):
    the world's true level structure (individual -> kind -> super-kind
    where present) with per-level channel templates. Serves K7, K10
    depth, K12, K17, K20."""

    levels: list[HierarchyLevelTemplate] = field(default_factory=list)
    kind_of: dict[str, str] = field(default_factory=dict)  # child -> parent


@dataclass
class DuplicateEventRecord:
    """KPI W3 true-duplicate event sidecar (duplicates.jsonl): typed
    log of duplicate-creating events. kind_of_event: fuzzit-respawn |
    lineage-succession | scheduled-re-encounter | tier2-recurrence."""

    tick: int
    kind_of_event: str
    object_ids: list[str] = field(default_factory=list)
    prior_id: Optional[str] = None


@dataclass
class RegimeSidecarRecord:
    """KPI W4 regime sidecar (regime.jsonl, per tick): generative
    regime class, schedule parameters, per-channel modulation
    magnitudes in noise units, visibility_class (in-theory-visible =
    carried by relations/transforms; scene-only = invisible under
    FILL-9's theory-as-written channel roster -- K18(iii)/K26 judge
    in-theory-visible regimes only), phase-independent control kinds,
    wall-size variant id."""

    tick: int
    regime_class: str
    schedule_params: dict[str, float] = field(default_factory=dict)
    channel_modulation_sigma: dict[str, float] = field(default_factory=dict)
    visibility_class: str = "in-theory-visible"
    control_kinds: list[str] = field(default_factory=list)
    wall_variant: str = ""


@dataclass
class PairOracleRecord:
    """KPI W8 pair oracle (pair_oracle.json, per run): generative pair
    classification for K15/K16/K17. pair_class: SAME-OBJECT |
    SAME-KIND-DISTINCT-above-band | SAME-KIND-DISTINCT-sub-band |
    UNRELATED; divergent_channels flags per-object divergent-channel
    existence (vacuousness = empty)."""

    a_object: str
    b_object: str
    pair_class: str
    divergent_channels: list[str] = field(default_factory=list)


# =========================================================================
# 24. Encounter boundary (FILL-1) -- the binding prerequisite (SMD 2.7 /
#     SM-9: the consolidation guarantee is CONDITIONAL on encounters
#     ending; AMD 9.2 item 2 / DECISION 27).
# =========================================================================

# CONCEPT TIER: an encounter is the life of one track (chain). It ENDS
# when the track dies (unbound > G = 1 consecutive snapshots, IC-18) or
# at episode close (committed-context change, IC-1), whichever first.
# Every monitor dedup set (identity, pair, W_over) re-arms at that
# boundary; encounter-close machinery (AMD 5.2 arbitration, M_i
# evaluation, journal commit) runs there.
# CONTEXT TIER: a tenure ends exactly when the committed context
# changes (AMD 10.5). A context-monitor fire that re-elects the SAME
# incumbent does NOT close the tenure (the smaller reading of AMD
# DECISION 27; FILL-1 records both choices).
