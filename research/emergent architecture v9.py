"""Emergent Ontologies — executable pseudocode, v9 (consolidated ROC merge).

FOUR node types, as in the paper: Feature, Concept, Context (synonym in the .tex:
Relationship Group — and per the .tex diagrams a Context includes the RELATIONS
between its members, not only their co-occurrence), Transform. ONE link type: Edge.
A FeatureGroup is a Concept Instance (synonyms): one situated observation — its
feature bindings plus WHERE it was and its place in the order of experience.

Principles (each is the paper's, in plain words):

  IDENTITY IS PREDICTION   A concept is recognized by everything it predicts:
                           features (looks), transforms (does), contexts (occurs in).
  EVERY CONCEPT IS BORN AN INDIVIDUAL
                           Perception never meets "dog"; it meets THIS dog. Leaves
                           of the graph are individuals; kinds exist only as
                           abstractions minted ABOVE co-activating individuals.
                           Individuation is not a special event: it is MATCH's
                           novelty branch at the leaf level, gated by attention.
  SPATIOTEMPORAL PRIOR     Resolving WHICH individual is Bayesian correspondence:
                           prior from each individual's predicted position,
                           likelihood from features. Continuity can override
                           features (the tunnel effect); discontinuity can override
                           a perfect feature match (a new individual). Position
                           prediction is the first transform every individual learns.
  AMBIGUITY GUARD          Novelty must beat the TOTAL mass of known individuals,
                           not the best one — "definitely one of mine, unsure
                           which" holds identity unresolved and attributes NO
                           transform, rather than inventing a phantom. (Tracking
                           can succeed while identification fails, as in humans.)
  SALIENCE = PREDICTION ERROR
                           Attention goes where the best available forecast fails:
                           committed predictions where they exist, persistence
                           ("things stay as they are") where they don't. On the
                           first cycle of a life nothing is predicted, so salience
                           degenerates to feature density — a stated convention,
                           not a derivation. Held predictions are confirmed cheaply
                           DURING the salience pass, so well-predicted things are
                           not re-attended: the paper's fast top-down tracking mode
                           and change blindness both fall out here, with no mode
                           flag.
  BOLD BUT DEFEASIBLE      One observation makes usable structure, held vaguely.
                           Established structure resists; violations create local
                           exceptions or bifurcate the concept.
  NO HAND-SET THRESHOLDS   Every birth is the same Bayesian comparison: does honest
                           ignorance explain this better than my structure, past
                           prior odds n/theta?
  RETENTION, NOT ERASURE   Retention weights (a, b, kappa, recall) decay lazily;
                           the permanent record (n, mu) never does. Significance
                           does NOT touch retention: it is (i) an index recorded on
                           instances and contexts — "what mattered" is a query —
                           and (ii) a multiplier on prior openness at the spawn
                           boundary (danger deserves a category on one glimpse).
  ORDERED, NOT TIMESTAMPED Experience is ordered (before/after): instances append
                           to the timeline in order, and Contexts learn succession
                           edges ("kitchen is usually followed by hallway"). The
                           ordinal cycle counter used for lazy decay is machinery,
                           not knowledge — nothing in the graph stores clock time.
  BOUNDED WORK             Index-limited operations, no sweeps, no offline phase:
                           consolidation happens online at reactivation.

Values are CONTINUOUS only (one probability law, Normal-Gamma); categorical
attributes are encoded as continuous ids or as presence-only Features. Perception-
adjacent helpers (extractors, valence, self-motion) are stubs marked EXTERNAL.
Open flag: positions here are agent-relative; the agent's own movement shifts all
of them at once, so a full treatment must subtract self-motion from the
spatiotemporal prior (EXTERNAL, flagged where it bites).

Libraries: numpy; scipy.stats for the Student-t predictive.
"""

from __future__ import annotations

import math
import uuid
from dataclasses import dataclass, field
from typing import Any, Iterable, Optional, Union

import numpy as np
from scipy import stats

EPS = 1e-12
Pos = tuple[int, int]


@dataclass
class Params:
    """Ten parameters: claims about the world, capacities, guard rails,
    quantizations. Never fudge factors."""
    # Claims about the world:
    theta: float = 2.0            # prior openness to new structure; novelty's share
                                  #   decays as theta/N over a lifetime
    kappa0: float = 0.5           # weight of one observation at birth
    alpha0: float = 1.0           # birth shape of honest ignorance
    beta0: float = 5.0            # birth width: usable but generous
    retention_decay: float = 0.999  # how fast unused recall fades per cycle
    stakes_slope: float = 3.0     # danger multiplies openness to new structure —
                                  #   significance's ONE entry into the core loop
    # Capacities of the machine:
    foreground: int = 8           # attention visits at most this many peaks per cycle
    rarest: int = 3               # most-discriminative features used for retrieval
    # Guard rails:
    floor: float = 0.1            # retention floor: everything stays relearnable
    # Quantizations (discrete action from continuous belief):
    solid: float = 0.8
    low: float = 0.4


# ======================================================================================
# EDGE — the one probabilistic link
# ======================================================================================

@dataclass(eq=False)
class Feature:
    """An extractor output: a shared address with an inverted index (who links
    here). Carries no statistics of its own — typicality lives on edges."""
    name: str = ""
    id: str = field(default_factory=lambda: uuid.uuid4().hex)
    posting_list: set["Concept"] = field(default_factory=set)

    @property
    def discriminativeness(self) -> float:
        """Rarer features retrieve fewer, better candidates. Position features are
        on every concept, so rarest-first retrieval ignores them automatically —
        no special-casing needed."""
        return 1.0 / max(1, len(self.posting_list))


# Position as ordinary features: the spatiotemporal machinery is then just edges
# and transforms over these, with no privileged data type. EXTERNAL/open flag:
# these are agent-relative coordinates; self-motion must be subtracted upstream.
POSITION_X = Feature(name="position_x")
POSITION_Y = Feature(name="position_y")
DISTANCE = Feature(name="distance")     # the exemplar RELATIONAL feature between
                                        # context members; relative direction etc.
                                        # follow the same pattern

Node = Union[Feature, "Concept", "Context", "Transform"]


@dataclass
class Edge:
    """One link from an owner to a shared node: how criterial (presence) and what
    value when present (Normal-Gamma).

    RETENTION: a, b, kappa decay lazily on access and drive current behavior;
    n and mu are the permanent record. Forgetting is weakened recall; relearning
    is fast because mu survives under faded kappa."""
    target: Node
    a: float = 0.0
    b: float = 0.0
    n: int = 0
    mu: float = 0.0
    kappa: float = 0.0
    alpha: float = 1.0
    beta: float = 1.0
    last_update: float = 0.0      # in CYCLES (ordinal machinery, not knowledge)

    def _decay(self, now: float, p: Params) -> float:
        return p.retention_decay ** max(0.0, now - self.last_update)

    def p_present(self, now: float, p: Params) -> float:
        d = self._decay(now, p)
        return (d * self.a + 0.5) / (d * (self.a + self.b) + 1.0)   # Jeffreys-smoothed

    def kappa_eff(self, now: float, p: Params) -> float:
        return max(p.floor, self._decay(now, p) * self.kappa)

    def predictive(self, x: float, now: float, p: Params) -> float:
        """Student-t posterior predictive: surprising is unlikely, never impossible."""
        k = self.kappa_eff(now, p)
        scale = math.sqrt(max(EPS, self.beta * (k + 1.0) / (self.alpha * max(k, EPS))))
        return float(stats.t.pdf(x, df=2.0 * self.alpha, loc=self.mu, scale=scale))


def touch(e: Edge, now: float, p: Params) -> None:
    """Commit accrued retention decay; write paths only (MATCH stays read-only)."""
    d = e._decay(now, p)
    e.a, e.b = d * e.a, d * e.b
    e.kappa = max(p.floor, d * e.kappa)
    e.last_update = now


def sculpt_edge(e: Edge, present: bool, x: Optional[float], now: float,
                p: Params) -> None:
    """SCULPT one edge: presence tick, then the conjugate Normal-Gamma update.
    Step size self-scales with kappa: once-seen yields, established resists."""
    touch(e, now, p)
    if present:
        e.a += 1.0
    else:
        e.b += 1.0
        return
    if x is None:
        return
    e.n += 1
    k, mu_old = e.kappa, e.mu             # snapshot mu BEFORE overwriting
    e.mu = (k * mu_old + x) / (k + 1.0)
    e.beta += (k / (k + 1.0)) * (x - mu_old) ** 2 / 2.0
    e.kappa = k + 1.0
    e.alpha += 0.5


def acquire_edge(target: Node, x: Optional[float], now: float, p: Params) -> Edge:
    """ACQUIRE an edge: born from one observation, usable, honestly vague."""
    e = Edge(target=target, a=1.0, b=0.0, kappa=p.kappa0, alpha=p.alpha0,
             beta=p.beta0, last_update=now)
    if x is not None:
        e.mu, e.n = x, 1
    return e


def vague_density(x: Optional[float], p: Params) -> float:
    """Honest ignorance: a value-agnostic plateau (the born-wide density's mode
    height) — ignorance has no favorite value. The SAME convention is the novelty
    baseline, the unseen-feature reserve, and the rival hypothesis in every spawn
    decision."""
    if x is None:
        return 0.5
    scale = math.sqrt(p.beta0 * (p.kappa0 + 1.0) / (p.alpha0 * max(p.kappa0, EPS)))
    return float(stats.t.pdf(0.0, df=2.0 * p.alpha0, scale=scale))


def persistence_density(d: float, p: Params) -> float:
    """The persistence forecast: things stay where they are, to within about one
    cell — the SAME default forecast the salience map screens against; one
    convention, stated once. (The one-cell scale is a unit convention of the
    position features, not a tuned constant.)"""
    return float(stats.t.pdf(d, df=2.0 * p.alpha0, loc=0.0, scale=1.0))


# ======================================================================================
# THE FOUR NODES + the Concept Instance
# ======================================================================================

@dataclass(eq=False)
class FeatureGroup:
    """A CONCEPT INSTANCE (synonyms): one situated observation. Its edge bundle,
    plus WHERE (position features are also in bindings), plus its place in the
    ordered timeline, plus the significance of its moment (the retrieval index:
    'what mattered' is a query over these). `observed_as` links the instance to
    the individual it resolved to — None while identity is held unresolved."""
    bindings: dict[Node, Edge] = field(default_factory=dict)
    pos: Optional[Pos] = None
    cycle: float = 0.0                    # ordinal only: before/after, not clock time
    observed_as: Optional["Concept"] = None
    significance: float = 0.0


@dataclass(eq=False)
class Concept:
    """A thing. LEAVES ARE INDIVIDUALS: every concept is born as a particular
    (this marble, this orc); kinds ('orc') exist only where abstraction minted a
    parent above co-activating individuals. `latest` is the token state — the most
    recent instance observed-as this concept; kinds minted by abstraction have
    latest=None and never win token resolution directly.
    Parent edges have TWO writers: abstraction (minting a kind above children) and
    individuation-under-a-kind (a new individual born as a child of the kind its
    features matched — the fourth-orc case)."""
    feature_group: FeatureGroup = field(default_factory=FeatureGroup)
    n_k: int = 0
    latest: Optional[FeatureGroup] = None
    parents: dict["Concept", Edge] = field(default_factory=dict)
    id: str = field(default_factory=lambda: uuid.uuid4().hex)


@dataclass(eq=False)
class Context:
    """A recurring situation (synonym: Relationship Group): which concepts
    co-occur AND the relations among them — per the .tex, a Context includes the
    relational features between its member instances (distance, relative motion),
    so 'bear near me' and 'bear far away' are different recognizable situations.
    Contexts also learn SUCCESSION: `after` edges to the contexts that tend to
    follow ('kitchen is usually followed by hallway') — this is what remains of a
    frame-based timeline once frames are dissolved. `significance` is the running
    retrieval index of how much this situation has mattered."""
    n_ctx: int = 0
    members: dict[Concept, Edge] = field(default_factory=dict)
    relations: dict[tuple[Concept, Concept], dict[Feature, Edge]] = field(
        default_factory=dict)
    transforms: dict[Concept, list["Transform"]] = field(default_factory=dict)
    after: dict["Context", Edge] = field(default_factory=dict)
    differentiator: Optional[str] = None
    significance: float = 0.0
    posting_list: set[Concept] = field(default_factory=set)
    id: str = field(default_factory=lambda: uuid.uuid4().hex)


@dataclass(eq=False)
class Transform:
    """What happens next: per-feature deltas under (concept, context). n is the
    permanent record; `recall` is the strength-of-recall that makes a habit.
    A reified transform is this same class become a shared node."""
    delta: dict[Feature, Edge] = field(default_factory=dict)
    n: int = 0
    recall: float = 1.0
    kind: Optional["Transform"] = None
    sequence: list["Transform"] = field(default_factory=list)
    horizon: int = 1
    posting_list: set[Concept] = field(default_factory=set)
    id: str = field(default_factory=lambda: uuid.uuid4().hex)


@dataclass
class TriggerLedger:
    """Per-(concept, context) accumulator behind every spawn decision. Log-odds
    run a change detector; deviation stats double as the fill ledger and the
    anomaly profile that routes bifurcation vs exception."""
    llr: float = 0.0
    instances: int = 0
    deltas: dict[Feature, list[float]] = field(default_factory=dict)

    def absorb(self, deviations: dict[Feature, float]) -> None:
        for f, d in deviations.items():
            self.deltas.setdefault(f, []).append(d)

    def discharge(self) -> None:
        self.llr, self.instances, self.deltas = 0.0, 0, {}


@dataclass
class Prediction:
    """A committed, hedged forecast about ONE individual. `expected` includes the
    predicted position (position features are ordinary features), which is what
    next cycle's salience screens against. `reserved` is the held-back novelty
    mass, already consumed into conf."""
    expected: dict[Feature, float]
    conf: float
    transform: Optional[Transform]
    concept: Concept
    context: Optional[Context]
    reserved: float
    origin: FeatureGroup                  # the instance this prediction departed from
    cursor: int = 0


@dataclass
class Outcome:
    violated: bool
    prediction: Prediction
    per_feature: dict[Feature, float] = field(default_factory=dict)
    ledger: Optional[TriggerLedger] = None


@dataclass
class Resolution:
    """Leaf-MATCH's verdict for one attended instance: which individual (or a new
    one, or held unresolved under the ambiguity guard)."""
    individual: Optional[Concept]
    confidence: float
    is_new: bool


NOVELTY = object()


@dataclass
class Observation:
    """One perceptual frame: located feature bundles per cell. EXTERNAL producers
    (the extractor roster: single/unlike-neighbors, flood/region, line, shape,
    color, delta, motion — each emitting located features, then settling)."""
    cells: dict[Pos, dict[Feature, float]]


@dataclass
class Graph:
    """The world model: concepts (mostly individuals; kinds where abstraction
    minted them), contexts, shared transforms, the ordered timeline of instances,
    lifetime counts, the ordinal cycle counter (decay machinery), and ledgers."""
    p: Params = field(default_factory=Params)
    concepts: list[Concept] = field(default_factory=list)
    contexts: list[Context] = field(default_factory=list)
    shared_transforms: list[Transform] = field(default_factory=list)
    timeline: list[FeatureGroup] = field(default_factory=list)   # ordered: before/after
    n_concept: int = 0
    n_ctx: int = 0
    n_transform: int = 0
    cycle: float = 0.0
    ledgers: dict[tuple[str, str], TriggerLedger] = field(default_factory=dict)

    def ledger(self, c: Concept, ctx: Optional[Context]) -> TriggerLedger:
        return self.ledgers.setdefault((c.id, ctx.id if ctx else "-"), TriggerLedger())


@dataclass
class State:
    """State threaded across cycles."""
    prev: Optional[Observation] = None
    pending: list[Prediction] = field(default_factory=list)
    context: Optional[Context] = None
    ctx_conf: float = 0.0


# ======================================================================================
# SALIENCE and ATTENTION — prediction error decides where to look
# ======================================================================================

def predicted_pos(q: Prediction) -> Optional[Pos]:
    if POSITION_X in q.expected and POSITION_Y in q.expected:
        return (int(round(q.expected[POSITION_X])), int(round(q.expected[POSITION_Y])))
    return None


def mismatch(q: Prediction, feats: dict[Feature, float], p: Params) -> float:
    """Surprise of the observed bundle under one committed prediction, weighted by
    its hedged confidence (a barely-believed forecast can barely be surprised)."""
    m = 0.0
    for f, exp in q.expected.items():
        if f in feats:
            m += abs(feats[f] - exp)
    return q.conf * m


def salience_and_screen(graph: Graph, obs: Observation, prev: Optional[Observation],
                        pending: list[Prediction]
                        ) -> tuple[dict[Pos, float], list[Prediction], list[Prediction]]:
    """Build the salience map AND screen predictions in the same pass.

    Each cell is scored against the best available forecast:
      * covered by a committed prediction -> surprise = mismatch against it.
        Low mismatch CONFIRMS the prediction cheaply, without attention — this is
        the fast top-down tracking path, and it is why well-predicted things stop
        being looked at (change blindness as a consequence, not a flag).
      * uncovered, with a previous frame -> persistence: change is surprise,
        stillness is explained.
      * first cycle of a life -> nothing is predicted, so surprise degenerates to
        feature DENSITY (stated convention): attention goes to structure.
    Returns (salience map, predictions held cheaply, predictions needing full
    verification because their location surprised)."""
    covered: dict[Pos, list[Prediction]] = {}
    for q in pending:
        pp = predicted_pos(q)
        if pp is not None:
            covered.setdefault(pp, []).append(q)

    s: dict[Pos, float] = {}
    held: list[Prediction] = []
    suspect: list[Prediction] = []
    for pos, feats in obs.cells.items():
        if pos in covered:
            worst = 0.0
            for q in covered[pos]:
                m = mismatch(q, feats, graph.p)
                (held if m < 0.5 else suspect).append(q)
                worst = max(worst, m)
            s[pos] = worst
        elif prev is None:
            s[pos] = float(len(feats))                     # cycle-1 convention
        else:
            pf = prev.cells.get(pos, {})
            s[pos] = sum(abs(v - pf.get(f, 0.0)) for f, v in feats.items()
                         if pf.get(f) != v)
    if prev is not None:                                    # vacated cells surprise too
        for pos in prev.cells:
            if pos not in obs.cells and pos not in covered:
                s[pos] = s.get(pos, 0.0) + 1.0
    for pos, qs in covered.items():                         # predicted-but-vanished
        if pos not in obs.cells:
            suspect.extend(q for q in qs if q not in suspect)
            s[pos] = s.get(pos, 0.0) + sum(q.conf for q in qs)
    return s, held, suspect


def attend(graph: Graph, obs: Observation, s: dict[Pos, float]
           ) -> list[FeatureGroup]:
    """Serial attention: visit salience peaks with inhibition of return until the
    foreground is filled or nothing surprising remains. Each visit binds one
    situated instance. Attention is the ONLY individuation gate."""
    instances: list[FeatureGroup] = []
    s = dict(s)
    for _ in range(graph.p.foreground):
        if not s:
            break
        pos = max(s, key=s.get)
        if s[pos] <= EPS:
            break
        s[pos] = 0.0                                        # inhibition of return
        if pos not in obs.cells:
            continue          # a vacancy is evidence about the mover, not a thing
        feats = dict(obs.cells.get(pos, {}))
        feats[POSITION_X], feats[POSITION_Y] = float(pos[0]), float(pos[1])
        inst = FeatureGroup(pos=pos, cycle=graph.cycle)
        inst.bindings = {f: acquire_edge(f, v, graph.cycle, graph.p)
                         for f, v in feats.items()}
        instances.append(inst)
    return instances


# ======================================================================================
# MATCH — recognition; at the leaf level, MATCH IS individuation and tracking
# ======================================================================================

def instance_values(inst: FeatureGroup) -> dict[Feature, float]:
    return {n: e.mu for n, e in inst.bindings.items() if isinstance(n, Feature)}


def identity_values(inst: FeatureGroup) -> dict[Feature, float]:
    """Instance values minus position: WHERE a thing is is token state (it moves),
    never part of what the thing IS. Position lives in `latest` and in transforms."""
    return {f: v for f, v in instance_values(inst).items()
            if f not in (POSITION_X, POSITION_Y)}


def spatiotemporal_prior(c: Concept, inst: FeatureGroup, active_context,
                         now: float, p: Params) -> float:
    """P(this instance is that individual | positions), as a likelihood RATIO
    against position-tells-us-nothing (the flat plateau) — so it multiplies
    cleanly into the posterior alongside the CRP prior and the feature fit, and
    NOVELTY implicitly carries ratio 1 (a new thing may appear anywhere).

    With a learned position transform: density of the observed displacement under
    it — sharp continuity DOMINATES a feature mismatch (the tunnel effect), and a
    teleport collapses the ratio despite perfect features. Before any transform
    exists: the persistence forecast (stay put, to within about a cell) — the
    sticky pointer that lets a second sighting re-identify a once-seen thing.
    Kinds (latest=None) return 0: they never win token resolution.
    EXTERNAL flag: agent-relative coordinates — self-motion must be subtracted."""
    if c.latest is None or c.latest.pos is None or inst.pos is None:
        return 0.0
    t = _position_transform(c, active_context)
    dx = float(inst.pos[0] - c.latest.pos[0])
    dy = float(inst.pos[1] - c.latest.pos[1])
    plateau = vague_density(0.0, p)
    if t is not None:
        px = t.delta[POSITION_X].predictive(dx, now, p) if POSITION_X in t.delta \
            else persistence_density(dx, p)
        py = t.delta[POSITION_Y].predictive(dy, now, p) if POSITION_Y in t.delta \
            else persistence_density(dy, p)
    else:
        px, py = persistence_density(dx, p), persistence_density(dy, p)
    return (px * py) / (plateau * plateau)


def _position_transform(c: Concept, active_context) -> Optional[Transform]:
    ts = list(active_context.transforms.get(c, [])) if active_context else []
    ts += [n for n in c.feature_group.bindings if isinstance(n, Transform)]
    ts = [t for t in ts if POSITION_X in t.delta or POSITION_Y in t.delta]
    return max(ts, key=lambda t: t.recall) if ts else None


def feature_fit(c: Concept, inst: FeatureGroup, now: float, p: Params) -> float:
    """Geometric mean of the concept's edge likelihoods against the instance, with
    the unseen-feature reserve (theta/(n_k+theta) times honest ignorance) for
    active features the concept has never shown."""
    vals = identity_values(inst)
    logs: list[float] = []
    for node, e in c.feature_group.bindings.items():
        if not isinstance(node, Feature) or node in (POSITION_X, POSITION_Y):
            continue
        if node in vals:
            logs.append(math.log(max(e.p_present(now, p)
                                     * e.predictive(vals[node], now, p), EPS)))
        else:
            logs.append(math.log(max(1.0 - e.p_present(now, p), EPS)))
    reserve = p.theta / (c.n_k + p.theta)
    for f, v in vals.items():
        if f not in c.feature_group.bindings:
            logs.append(math.log(max(reserve * vague_density(v, p), EPS)))
    return math.exp(float(np.mean(logs))) if logs else EPS


def match_individual(graph: Graph, inst: FeatureGroup, active_context,
                     significance: float, novelty_floor: float = 0.0) -> Resolution:
    """Leaf MATCH = tracking + recognition + individuation in one posterior:
        P(individual | instance) ∝ CRP prior × spatiotemporal prior × feature fit
        P(new individual)        ∝ (theta × stakes) / (N+theta) × honest ignorance
    Danger multiplies the novelty prior (the bear gets its category on a glimpse).

    THE AMBIGUITY GUARD: a new individual is born only when novelty beats the
    TOTAL mass of known individuals. Otherwise, if no single individual is clearly
    best, identity is held UNRESOLVED — there is definitely a thing there
    (tracking succeeds) but not knowably WHICH (identification fails), and no
    transform will be attributed to a guess."""
    p = graph.p
    vals = identity_values(inst)
    rare = sorted(vals, key=lambda f: -f.discriminativeness)[: p.rarest]
    sets = [f.posting_list for f in rare if f.posting_list]
    pool = (set.intersection(*sets) or set.union(*sets)) if sets else set()
    cands = [c for c in pool if c.latest is not None]        # kinds never win tokens

    denom = graph.n_concept + p.theta
    scores: dict[Any, float] = {}
    for c in cands:
        scores[c] = (c.n_k / denom) \
            * spatiotemporal_prior(c, inst, active_context, graph.cycle, p) \
            * feature_fit(c, inst, graph.cycle, p)
    nov_prior = min(1.0, (p.theta * stakes(significance, p)) / denom + novelty_floor)
    birth_p = 1.5 / 2.0                                      # Jeffreys presence of a
    base = [math.log(max(birth_p * vague_density(v, p), EPS))  # fresh acquire: the
            for v in vals.values()]                          # novelty hypothesis is
    scores[NOVELTY] = nov_prior * (math.exp(float(np.mean(base)))  # scored exactly as
                                   if base else EPS)         # a newborn would be
    total = sum(scores.values()) or EPS
    post = {k: v / total for k, v in scores.items()}
    existing_mass = 1.0 - post[NOVELTY]

    if post[NOVELTY] > existing_mass:                        # beat ALL of them
        c = acquire_individual(graph, inst, seed_from=_best_feature_kin(
            cands, inst, graph.cycle, p))
        return Resolution(c, post[NOVELTY], is_new=True)
    best = max((c for c in cands), key=lambda c: post[c], default=None)
    if best is not None and post[best] >= p.low:
        return Resolution(best, post[best], is_new=False)
    return Resolution(None, existing_mass, is_new=False)     # tracked, unidentified


def _best_feature_kin(cands: list[Concept], inst: FeatureGroup, now: float,
                      p: Params) -> Optional[Concept]:
    """For seeding a newborn: the known concept whose FEATURES fit best even
    though its token prior failed — the fourth orc looks like an orc."""
    best, best_l = None, vague_density(0.0, p)
    for c in cands:
        l = feature_fit(c, inst, now, p)
        if l > best_l:
            best, best_l = c, l
    return best


def acquire_individual(graph: Graph, inst: FeatureGroup,
                       seed_from: Optional[Concept]) -> Concept:
    """A new individual is born. If its features matched a known concept whose
    token prior failed (new instance of a known kind), it is seeded from that
    kin's edges — copied at full strength, vague only on position/history — and,
    when the kin has a parent kind, born as a CHILD of that kind (individuation
    is the second writer of parent edges). With no kin, it is born wide from the
    instance alone; a kind may later be minted above it by abstraction."""
    p, now = graph.p, graph.cycle
    c = Concept(n_k=1)
    graph.n_concept += 1
    if seed_from is not None:
        for node, e in seed_from.feature_group.bindings.items():
            if not isinstance(node, Feature) or node in (POSITION_X, POSITION_Y):
                continue
            c.feature_group.bindings[node] = Edge(
                target=node, a=e.a, b=e.b, n=e.n, mu=e.mu, kappa=e.kappa,
                alpha=e.alpha, beta=e.beta, last_update=now)
            node.posting_list.add(c)
        for kind in seed_from.parents:
            c.parents[kind] = acquire_edge(kind, None, now, p)
    for f, v in identity_values(inst).items():
        if f not in c.feature_group.bindings:
            c.feature_group.bindings[f] = acquire_edge(f, v, now, p)
            f.posting_list.add(c)
    graph.concepts.append(c)
    return c


def match_context(graph: Graph, resolved: list[Concept], instances_by: dict,
                  now: float) -> tuple[Optional[Context], float]:
    """MATCH at the context level: candidates gathered from the resolved
    individuals' membership edges; each scored by member expectations AND by its
    RELATIONS — the learned pairwise features (distance) against the observed
    instance geometry. 'Bear near me' and 'bear far away' diverge here."""
    p = graph.p
    cands = {node for c in resolved for node in c.feature_group.bindings
             if isinstance(node, Context)}
    rec = set(resolved)
    best, best_score, best_conf = None, 0.0, 0.0
    total = 0.0
    for ctx in cands:
        logs = []
        for m, e in ctx.members.items():
            q = e.p_present(now, p)
            logs.append(math.log(max(q if m in rec else 1.0 - q, EPS)))
        for (m1, m2), rels in ctx.relations.items():
            if m1 in rec and m2 in rec and DISTANCE in rels:
                d = _distance(instances_by[m1], instances_by[m2])
                if d is not None:
                    logs.append(math.log(max(rels[DISTANCE].predictive(d, now, p), EPS)))
        sc = (ctx.n_ctx / (graph.n_ctx + p.theta)) \
            * math.exp(float(np.mean(logs)) if logs else 0.0)
        total += sc
        if sc > best_score:
            best, best_score = ctx, sc
    nov = (p.theta / (graph.n_ctx + p.theta)) * 0.5
    total += nov
    if best is None or nov / total > best_score / total:
        return None, nov / total                            # novelty: acquire upstream
    return best, best_score / total


def _distance(a: FeatureGroup, b: FeatureGroup) -> Optional[float]:
    if a.pos is None or b.pos is None:
        return None
    return float(abs(a.pos[0] - b.pos[0]) + abs(a.pos[1] - b.pos[1]))


# ======================================================================================
# ACQUIRE — contexts, transforms, exceptions, bifurcation
# ======================================================================================

def acquire_context(graph: Graph, resolved: list[Concept], instances_by: dict,
                    now: float) -> Optional[Context]:
    """A relationship needs at least TWO co-present things. The newborn context
    records membership AND the observed relations between its members."""
    if len(resolved) < 2:
        return None
    ctx = Context(n_ctx=1)
    graph.n_ctx += 1
    for c in resolved:
        ctx.members[c] = acquire_edge(c, None, now, graph.p)
        c.feature_group.bindings[ctx] = acquire_edge(ctx, None, now, graph.p)
        ctx.posting_list.add(c)
    for i, m1 in enumerate(resolved):
        for m2 in resolved[i + 1:]:
            d = _distance(instances_by[m1], instances_by[m2])
            if d is not None:
                ctx.relations[(m1, m2)] = {
                    DISTANCE: acquire_edge(DISTANCE, d, now, graph.p)}
    graph.contexts.append(ctx)
    return ctx


def acquire_transform(graph: Graph, concept: Concept, context: Optional[Context],
                      transition: dict[Feature, float], now: float,
                      fill: Optional[TriggerLedger] = None) -> Transform:
    """Born from one transition — or born SHARP from a fill ledger: evidence
    equals the REAL deviating instances that demanded it."""
    p = graph.p
    t = Transform()
    graph.n_transform += 1
    if fill is not None and fill.instances > 0:
        t.n = t.recall = fill.instances
        for f, samples in fill.deltas.items():
            e = acquire_edge(f, float(np.mean(samples)), now, p)
            e.kappa, e.n = float(fill.instances), fill.instances
            t.delta[f] = e
    else:
        t.n = 1
        for f, d in transition.items():
            t.delta[f] = acquire_edge(f, d, now, p)
    if context is not None:
        context.transforms.setdefault(concept, []).append(t)
    else:
        concept.feature_group.bindings[t] = acquire_edge(t, None, now, p)
        t.posting_list.add(concept)          # baseline behavior: what this thing
    return t                                 # does "in general" (no known context)


def acquire_exception_context(graph: Graph, concept: Concept,
                              source: Optional[Context], resolved: list[Concept],
                              instances_by: dict, outcome: Outcome,
                              now: float) -> Optional[Context]:
    """Behavioral exception: same concept, a NEW situation where it behaves
    differently — global rule preserved, differentiator unknown at birth,
    inherited experts except on the violated dimensions, corrected behavior born
    from the actual deviating instances."""
    ctx = acquire_context(graph, list(dict.fromkeys(resolved + [concept])),
                          instances_by, now)
    if ctx is None:
        return None
    violated = set(outcome.ledger.deltas) if outcome.ledger else set()
    if source is not None:
        for k, ts in source.transforms.items():
            kept = [t for t in ts if not (set(t.delta) & violated)]
            if kept:
                ctx.transforms[k] = list(kept)
    acquire_transform(graph, concept, ctx,
                      {f: float(np.mean(v)) for f, v in
                       (outcome.ledger.deltas if outcome.ledger else {}).items()},
                      now, fill=outcome.ledger)
    return ctx


def bifurcate_concept(graph: Graph, source: Concept, anomaly: set[Feature],
                      inst: FeatureGroup, now: float) -> Concept:
    """Bifurcation (the .tex's term; black swan / cat-is-not-a-dog): a NEW concept
    born knowing everything the rule knew, vague only on the anomalous features.
    NO link back to the source: shared structure makes them co-activate, and
    abstraction then mints the family."""
    v = Concept(n_k=1)
    graph.n_concept += 1
    vals = instance_values(inst)
    for node, e in source.feature_group.bindings.items():
        if isinstance(node, Context):
            continue
        if node in anomaly:
            v.feature_group.bindings[node] = acquire_edge(node, vals.get(node),
                                                          now, graph.p)
        else:
            v.feature_group.bindings[node] = Edge(
                target=node, a=e.a, b=e.b, n=e.n, mu=e.mu, kappa=e.kappa,
                alpha=e.alpha, beta=e.beta, last_update=now)
        if isinstance(node, (Feature, Transform)):
            node.posting_list.add(v)
    graph.concepts.append(v)
    return v


# ======================================================================================
# PREDICT and VERIFY — the one spawn rule
# ======================================================================================

def stakes(significance: float, p: Params) -> float:
    """Danger multiplies openness to new structure — significance's one core-loop
    entry (its other role, the retrieval index, lives on instances and contexts)."""
    return 1.0 + p.stakes_slope * max(0.0, significance)


def predict(graph: Graph, concept: Concept, context: Optional[Context],
            ctx_conf: float, inst: FeatureGroup) -> Optional[Prediction]:
    """Forecast for one individual: strongest-recall transform under the context
    (falling back to the concept's shared behavior when no context is known).
    Held-back mass compounds two doubts — misread situation, and a known
    situation's own openness theta/(n_ctx+theta) — so a young situation keeps
    every forecast humble no matter how familiar the individual."""
    p, now = graph.p, graph.cycle
    ts = context.transforms.get(concept, []) if context else \
        [n for n in concept.feature_group.bindings if isinstance(n, Transform)]
    if not ts:
        return None
    chosen = max(ts, key=lambda t: t.recall)
    src = chosen.sequence[0].delta if chosen.sequence else chosen.delta
    vals = instance_values(inst)
    expected = {f: vals.get(f, 0.0) + e.mu for f, e in src.items()}
    for f, v in vals.items():
        expected.setdefault(f, v)                            # persistence elsewhere
    ks = [e.kappa_eff(now, p) for e in src.values()]
    conf_raw = float(np.mean([k / (k + 1.0) for k in ks])) if ks else 0.0
    if context is not None:
        reserved = (1.0 - ctx_conf) + ctx_conf * p.theta / (context.n_ctx + p.theta)
    else:
        reserved = p.theta / (sum(ks) + p.theta)
    return Prediction(expected, conf_raw * (1.0 - reserved), chosen, concept,
                      context, reserved, origin=inst)


def verify(graph: Graph, q: Prediction, observed: dict[Feature, float],
           significance: float) -> Outcome:
    """Judge a prediction with NO hand-set threshold: log-odds of 'my transform
    produced this' vs 'honest ignorance produced this', weighted by hedged
    confidence, accumulate in the trigger ledger against log(n/(theta*stakes)).
    Clean violations cross in one step; stakes lower the bar in prior units;
    quiet recurring deviation accumulates and births sharp; noise drains."""
    p, now = graph.p, graph.cycle
    src = q.transform.delta if q.transform else {}
    origin_vals = instance_values(q.origin)
    deltas = {f: observed[f] - origin_vals.get(f, 0.0)
              for f in set(observed) | set(src) if f in observed}
    per: dict[Feature, float] = {}
    log_exist = log_new = 0.0
    reserve = p.theta / (p.theta + q.concept.n_k)
    for f in set(src) | set(deltas):
        x = deltas.get(f, 0.0)
        like = src[f].predictive(x, now, p) if f in src \
            else reserve * vague_density(x, p)
        per[f] = like
        log_exist += math.log(max(like, EPS))
        log_new += math.log(max(vague_density(x, p), EPS))
    inc = q.conf * (log_new - log_exist)
    n = q.transform.n if q.transform else 1
    boundary = math.log(max(1, n) / (p.theta * stakes(significance, p)))
    led = graph.ledger(q.concept, q.context)
    led.llr = max(0.0, led.llr + inc)
    if inc > 0:
        led.instances += 1
        led.absorb(deltas)
    if led.llr > max(0.0, boundary):        # ignorance must WIN, and clear the
        snap = TriggerLedger(led.llr, led.instances, dict(led.deltas))  # prior odds:
        led.discharge()                          # young structure is cheap to
        return Outcome(True, q, per, snap)       # overthrow, never free
    return Outcome(False, q, per)


def route_violation(graph: Graph, outcome: Outcome, resolved: list[Concept],
                    instances_by: dict, inst: FeatureGroup, now: float) -> None:
    """A confident forecast broke: WHERE the anomaly lived decides the response.
    Anomalies on the individual's own identity features -> bifurcate; locked to
    the situation with identity pristine -> exception context. (Witnessed change
    on a continuously-tracked token routes to plain learning upstream, via the
    spatiotemporal posterior having already said 'same thing, changed'.)"""
    q = outcome.prediction
    idc = {f for f in (outcome.ledger.deltas if outcome.ledger else {})
           if f in q.concept.feature_group.bindings
           and f not in (POSITION_X, POSITION_Y)}
    if outcome.ledger and len(idc) >= max(1, len(outcome.ledger.deltas) // 2):
        bifurcate_concept(graph, q.concept, set(outcome.ledger.deltas), inst, now)
    else:
        acquire_exception_context(graph, q.concept, q.context, resolved,
                                  instances_by, outcome, now)


# ======================================================================================
# SCULPT — parametric refinement
# ======================================================================================

def sculpt_individual(graph: Graph, c: Concept, inst: FeatureGroup,
                      active_context, significance: float) -> Concept:
    """Refine a resolved individual against its new instance. Each identity edge
    first faces the same Bayesian comparison as every other birth decision: below
    the bar the anomaly is absorbed; past it, the concept bifurcates rather than
    letting a well-established rule be eroded in place. Position edges are exempt
    (individuals are EXPECTED to move; position lives in transforms)."""
    p, now = graph.p, graph.cycle
    vals = instance_values(inst)
    for node, e in list(c.feature_group.bindings.items()):
        if not isinstance(node, Feature) or node not in vals \
                or node in (POSITION_X, POSITION_Y):
            continue
        if e.n <= p.theta:
            continue    # once-seen yields by ABSORBING (that is what sculpting is
                        # for); bifurcation exists to protect rules established
                        # enough that absorption would corrupt them
        x = vals[node]
        birth_p = 1.5 / 2.0
        llr = (math.log(max(birth_p * vague_density(x, p), EPS))
               - math.log(max(e.predictive(x, now, p) * e.p_present(now, p), EPS)))
        bound = math.log(max(1, c.n_k) / (p.theta * stakes(significance, p)))
        if llr > max(0.0, bound):
            return bifurcate_concept(graph, c, {node}, inst, now)
    c.n_k += 1
    graph.n_concept += 1
    for node, e in c.feature_group.bindings.items():
        if isinstance(node, Feature):
            sculpt_edge(e, node in vals, vals.get(node), now, p)
        elif isinstance(node, Context) and active_context is not None:
            sculpt_edge(e, node is active_context, None, now, p)
    for f, v in vals.items():
        if f not in c.feature_group.bindings:
            c.feature_group.bindings[f] = acquire_edge(f, v, now, p)
            f.posting_list.add(c)
    return c


def sculpt_context(graph: Graph, ctx: Context, resolved: list[Concept],
                   instances_by: dict, previous: Optional[Context],
                   significance: float) -> None:
    """Membership contracts toward the minimal sufficient trigger (absent expected
    members lose expectation); relations are sculpted from the observed geometry;
    SUCCESSION is learned (previous context's `after` edge to this one); and the
    moment's significance updates the retrieval index."""
    p, now = graph.p, graph.cycle
    ctx.n_ctx += 1
    graph.n_ctx += 1
    rec = set(resolved)
    for m, e in ctx.members.items():
        sculpt_edge(e, m in rec, None, now, p)
    for c in resolved:
        if c not in ctx.members:
            ctx.members[c] = acquire_edge(c, None, now, p)
            c.feature_group.bindings[ctx] = acquire_edge(ctx, None, now, p)
            ctx.posting_list.add(c)
    for i, m1 in enumerate(resolved):
        for m2 in resolved[i + 1:]:
            d = _distance(instances_by[m1], instances_by[m2])
            if d is None:
                continue
            key = (m1, m2) if (m1, m2) in ctx.relations else (m2, m1)
            rels = ctx.relations.setdefault(key, {})
            if DISTANCE in rels:
                sculpt_edge(rels[DISTANCE], True, d, now, p)
            else:
                rels[DISTANCE] = acquire_edge(DISTANCE, d, now, p)
    if previous is not None and previous is not ctx:
        if ctx in previous.after:
            sculpt_edge(previous.after[ctx], True, None, now, p)
        else:
            previous.after[ctx] = acquire_edge(ctx, None, now, p)
    ctx.significance += (significance - ctx.significance) / ctx.n_ctx   # running index


def sculpt_transform(graph: Graph, t: Transform, transition: dict[Feature, float]
                     ) -> None:
    """Refine a transform that fit: record up, recall up, deltas updated; a linked
    reified transform's pooled deltas accumulate too."""
    p, now = graph.p, graph.cycle
    t.n += 1
    graph.n_transform += 1
    t.recall += 1.0
    for f, e in t.delta.items():
        sculpt_edge(e, f in transition, transition.get(f), now, p)
    if t.kind is None:
        t.kind = next((s for s in graph.shared_transforms
                       if set(s.delta) == set(t.delta)), None)
    if t.kind is not None:
        t.kind.n += 1
        for f, e in t.kind.delta.items():
            sculpt_edge(e, f in transition, transition.get(f), now, p)


def weaken_transform(t: Transform, p: Params) -> None:
    """Mis-selection: recall down, record untouched."""
    t.recall = max(p.floor, 0.5 * t.recall)


def fitting_transform(graph: Graph, concept: Concept, ctx: Optional[Context],
                      transition: dict[Feature, float],
                      exclude: Optional[Transform] = None) -> Optional[Transform]:
    """Does a stored transform already explain the observed transition better than
    ignorance? Then it is a selection matter, not a knowledge gap."""
    if ctx is None:
        return None
    p, now = graph.p, graph.cycle
    best, best_l = None, 0.0
    for t in ctx.transforms.get(concept, []):
        if t is exclude or not (set(t.delta) & set(transition)):
            continue
        logs = [math.log(max(e.predictive(transition.get(f, 0.0), now, p), EPS))
                for f, e in t.delta.items()]
        like = math.exp(float(np.mean(logs)))
        if like > best_l and like > vague_density(0.0, p):
            best, best_l = t, like
    return best


# ======================================================================================
# REIFICATION and ABSTRACTION — online consolidation; kinds are minted HERE
# ======================================================================================

def maybe_reify_transform(graph: Graph, recent: list[Transform]) -> Optional[Transform]:
    """Recurring similar transform-steps become ONE shared transform (same class,
    now a shared node). The verb is reified before behavior-based kinds can group
    through it."""
    now = graph.cycle
    clusters: list[list[Transform]] = []
    for t in (t for t in recent if t.kind is None):
        for cl in clusters:
            if set(cl[0].delta) == set(t.delta):
                cl.append(t)
                break
        else:
            clusters.append([t])
    for cl in sorted(clusters, key=len, reverse=True):
        if len(cl) < 2:
            continue
        shared = Transform(n=len(cl), recall=float(len(cl)))
        for f in set().union(*(set(t.delta) for t in cl)):
            samples = [t.delta[f].mu for t in cl if f in t.delta]
            e = acquire_edge(f, float(np.mean(samples)), now, graph.p)
            e.kappa = float(len(samples))
            shared.delta[f] = e
        graph.shared_transforms.append(shared)
        for t in cl:
            t.kind = shared
        return shared
    return None


def _values_agree(edges: list[Edge], now: float, p: Params) -> bool:
    """Sharing a feature NODE is not sharing an identity: the members' values must
    sit inside each other's predictive support (a marble and a wall both have a
    glyph; their glyphs disagree)."""
    mus = [e.mu for e in edges]
    spread = max(mus) - min(mus)
    scale = float(np.mean([math.sqrt(max(EPS, e.beta * (e.kappa_eff(now, p) + 1.0)
                                         / (e.alpha * max(e.kappa_eff(now, p), EPS))))
                           for e in edges]))
    return spread <= 2.0 * scale


def maybe_acquire_abstraction(graph: Graph, coactivating: list[Concept]
                              ) -> Optional[Concept]:
    """WHERE KINDS COME FROM: when individuals co-activate — competing for one
    instance, or reactivated through shared reified transforms or contexts — a
    parent is minted iff they share criterial edges (the stored strengths ARE the
    recurrence evidence), the co-active set is tight and gapped, and one parent
    compresses better than the redundancy (comparison, not threshold; stubs).
    Orc-1..3 co-activating over shared features is how 'orc' is born; abstraction
    is the FIRST writer of parent edges (individuation-under-a-kind the second).
    Kinds have latest=None: they are never tokens."""
    p, now = graph.p, graph.cycle
    group = list(dict.fromkeys(coactivating))
    if len(group) < 2:
        return None
    if set.intersection(*(set(c.parents) for c in group)):
        return None                       # family already discovered
    shared = set.intersection(*(set(c.feature_group.bindings) for c in group))
    shared = {n for n in shared if isinstance(n, Feature)
              and n not in (POSITION_X, POSITION_Y)
              and all(c.feature_group.bindings[n].p_present(now, p) > 0.6
                      for c in group)
              and _values_agree([c.feature_group.bindings[n] for c in group], now, p)}
    if len(shared) < 2:
        return None
    parent = Concept(n_k=1)                                  # latest stays None
    graph.n_concept += 1
    for node in shared:
        pooled = [c.feature_group.bindings[node] for c in group]
        e = acquire_edge(node, float(np.mean([q.mu for q in pooled])), now, p)
        e.kappa = float(np.mean([q.kappa for q in pooled]))
        parent.feature_group.bindings[node] = e
        node.posting_list.add(parent)
    for c in group:
        c.parents[parent] = acquire_edge(parent, None, now, p)
    graph.concepts.append(parent)
    return parent


# ======================================================================================
# THE LOOP
# ======================================================================================

def process_observation(graph: Graph, obs: Observation, S: State) -> State:
    """One perception -> prediction -> learning cycle."""
    p = graph.p
    graph.cycle += 1
    now = graph.cycle
    significance = read_valence()                                    # EXTERNAL
    active_context = S.context if S.ctx_conf >= p.solid else None

    # (1) SALIENCE + CHEAP SCREENING in one pass: held predictions are confirmed
    #     without attention (fast top-down tracking; change blindness for free);
    #     surprising ones mark their locations salient and await full verification.
    s_map, held, suspect = salience_and_screen(graph, obs, S.prev, S.pending)
    for q in held:
        pp = predicted_pos(q)
        observed = dict(obs.cells.get(pp, {})) if pp else {}
        if pp:
            observed[POSITION_X], observed[POSITION_Y] = float(pp[0]), float(pp[1])
        o = verify(graph, q, observed, significance)
        if not o.violated and q.transform is not None:
            sculpt_transform(graph, q.transform, {
                f: observed.get(f, 0.0) - instance_values(q.origin).get(f, 0.0)
                for f in q.transform.delta if f in observed})
            confirmed = FeatureGroup(pos=pp, cycle=now)
            confirmed.bindings = {f: acquire_edge(f, v, now, p)
                                  for f, v in observed.items()}
            q.concept.latest = confirmed             # token state rolls forward
            nxt = predict(graph, q.concept, q.context, S.ctx_conf, confirmed)
            if nxt is not None:
                S.pending.append(nxt)                # the coast continues

    # (2) ATTEND the salience peaks (inhibition of return; foreground-bounded) and
    #     RESOLVE each instance: leaf MATCH = tracking + recognition + (when
    #     novelty beats the total known mass) individuation. Attention is the only
    #     individuation gate — a wall is attended once, individuated once, then
    #     predicted forever and never looked at again.
    instances = attend(graph, obs, s_map)
    resolutions: list[tuple[FeatureGroup, Resolution]] = []
    for inst in instances:
        r = match_individual(graph, inst, active_context, significance)
        inst.observed_as = r.individual
        inst.significance = significance
        graph.timeline.append(inst)                       # ordered; no timestamps
        resolutions.append((inst, r))
    resolved = [r.individual for _, r in resolutions if r.individual is not None]
    instances_by = {r.individual: inst for inst, r in resolutions
                    if r.individual is not None}

    # (3) VERIFY the suspicious predictions against their individuals' new
    #     instances; confident violations first ask whether a stored sibling
    #     transform already fits (selection error -> strengthen it, weaken the
    #     chosen one, create nothing), else route by anomaly profile. Predictions
    #     whose individual was not re-observed stay pending.
    remaining: list[Prediction] = []
    for q in suspect + [q for q in S.pending if q not in held and q not in suspect]:
        inst = instances_by.get(q.concept)
        if inst is None:
            remaining.append(q)
            continue
        o = verify(graph, q, instance_values(inst), significance)
        transition = _transition(q.origin, inst)
        if not o.violated:
            if q.transform is not None and transition:
                sculpt_transform(graph, q.transform, transition)
            continue
        alt = fitting_transform(graph, q.concept, q.context, transition,
                                exclude=q.transform)
        if alt is not None:
            sculpt_transform(graph, alt, transition)
            if q.transform is not None:
                weaken_transform(q.transform, p)
        else:
            route_violation(graph, o, resolved, instances_by, inst, now)
    S.pending = remaining

    # (4) RECORD TRANSITIONS UNCONDITIONALLY for every RESOLVED individual with a
    #     prior sighting — watching teaches, predicted or not. The ambiguity guard
    #     bites here: an UNRESOLVED instance attributes nothing (there is a thing,
    #     but not knowably WHICH thing moved).
    covered = {q.concept for q in held if q.transform} \
        | {q.concept for q in suspect}
    for inst, r in resolutions:
        c = r.individual
        if c is None or r.is_new or c in covered or c.latest is None:
            continue
        transition = _transition(c.latest, inst)
        if not transition:
            continue
        known = fitting_transform(graph, c, active_context, transition)
        if known is not None:
            sculpt_transform(graph, known, transition)
        else:
            acquire_transform(graph, c, active_context, transition, now)
            # position deltas ride along: position prediction is the FIRST
            # transform every individual learns, which is what arms the
            # spatiotemporal prior from the second sighting on

    # (5) SCULPT resolved individuals (bifurcation may fire inside); update token
    #     state (latest instance) for everything resolved, including newborns.
    for inst, r in resolutions:
        if r.individual is None:
            continue
        if not r.is_new:
            sculpt_individual(graph, r.individual, inst, active_context, significance)
        r.individual.latest = inst

    # (6) CONTEXT: recognize the situation over the resolved set (membership +
    #     relations), acquire on novelty (arity-guarded), sculpt membership,
    #     relations, SUCCESSION from the previous situation, and the significance
    #     index of the moment.
    ctx, ctx_conf = match_context(graph, resolved, instances_by, now)
    if ctx is None and len(resolved) >= 2:
        ctx = acquire_context(graph, resolved, instances_by, now)
        ctx_conf = 1.0 if ctx else 0.0
        if ctx:
            ctx.significance = significance
    elif ctx is not None:
        sculpt_context(graph, ctx, resolved, instances_by, S.context, significance)

    # (7) ONLINE CONSOLIDATION: reify the verb, then mint kinds above
    #     co-activating individuals.
    private = [t for c in resolved
               for t in ((ctx.transforms.get(c, []) if ctx else []))]
    maybe_reify_transform(graph, private)
    maybe_acquire_abstraction(graph, resolved)

    # (8) PREDICT for each resolved individual; expected positions feed the next
    #     cycle's salience, closing the loop between prediction and attention.
    effective_ctx = ctx if ctx is not None else active_context
    effective_conf = ctx_conf if ctx is not None else S.ctx_conf
    for inst, r in resolutions:
        if r.individual is None:
            continue
        q = predict(graph, r.individual, effective_ctx, effective_conf, inst)
        if q is not None:
            S.pending.append(q)

    # (9) No forgetting sweep exists: retention decay is lazy, applied on access.
    S.prev, S.context, S.ctx_conf = obs, ctx if ctx else S.context, ctx_conf
    return S


def _transition(before: FeatureGroup, after: FeatureGroup) -> dict[Feature, float]:
    """Per-feature change between two instances of the SAME individual — including
    position deltas, since positions are ordinary features."""
    b, a = instance_values(before), instance_values(after)
    return {f: a[f] - b[f] for f in a if f in b and abs(a[f] - b[f]) > 1e-9}


# ======================================================================================
# Retrieval index + EXTERNAL stubs
# ======================================================================================

def recall_significant(graph: Graph, k: int = 5) -> list[FeatureGroup]:
    """Significance as an INDEX into the graph: 'what mattered' is a query over
    the ordered timeline, not a retention modifier."""
    return sorted(graph.timeline, key=lambda i: -i.significance)[:k]


def read_valence() -> float:
    """EXTERNAL: the continuous significance signal."""
    return 0.0


# ======================================================================================
# Smoke sketch: a marble rolling left across a small world with a wall
# ======================================================================================

if __name__ == "__main__":
    GLYPH = Feature(name="glyph")
    graph, S = Graph(), State()
    for t in range(6):
        cells: dict[Pos, dict[Feature, float]] = {(9, 3): {GLYPH: 35.0}}  # a wall tile
        cells[(5 - t, 3)] = {GLYPH: 7.0}                                  # the marble
        S = process_observation(graph, Observation(cells), S)
    individuals = [c for c in graph.concepts if c.latest is not None]
    kinds = [c for c in graph.concepts if c.latest is None]
    print(f"individuals={len(individuals)} kinds={len(kinds)} "
          f"contexts={len(graph.contexts)} transforms={graph.n_transform} "
          f"pending={len(S.pending)} timeline={len(graph.timeline)}")
    # Expected shape: TWO individuals for six cycles (the marble tracked as ONE
    # thing through motion via the spatiotemporal prior — v8 spawned one concept
    # per position — plus the wall, attended early, then predicted-by-persistence
    # and never re-attended); rolling recorded as position transforms; a context
    # over {marble, wall} once both are resolved; salience of the marble's
    # predicted motion fading once its forecast starts holding.
