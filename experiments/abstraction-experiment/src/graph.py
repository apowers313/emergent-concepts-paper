"""Node species and the ontology container (spec 1, E4, E5; arch graph.py).

Dumb containers + accessors only; no decision logic. Matching, acquisition,
monitors etc. operate ON these structures from their own modules.

Node-species mapping onto spec 1.1 (so every tex primitive is accounted
for):
  - Feature: an entry of a FeatureMap (type -> (present, value)); features
    are observations, not stored graph nodes.
  - FeatureGroup (= ConceptInstance, "token"): LearnerToken on arrival;
    InstanceRecord when retained on a Concept.
  - Concept: the Concept dataclass below.
  - Context: the ContextNode dataclass below (Relationship aggregation
    edges per ruling #11, multiplicity count ladders per E5/4.3,
    episodic successor edges, Significance ValueEdge per spec 4.1).
  - ContextRelationship: the FIRST-CLASS RelationshipNode below (round 5
    remediation R1, ruling #11): id, relation type, argument Concept
    references, and the Normal-Gamma VALUE law. The Context AGGREGATES
    RelationshipNodes through RelAggregation edges, whose Beta presence
    is the ruling's criteriality-on-the-aggregation. MEMBERSHIP IS
    DERIVED: a Concept participates in a Context iff the Context
    aggregates a relation involving it (ContextNode.derived_members /
    derived_member_crit); a missing participant is priced through its
    relations' absence terms (1 - p_r), never through a membership
    edge or ladder. Count ladders remain as spec-4.3 MULTIPLICITY
    evidence only (they no longer carry membership semantics).
  - Transform: the Transform dataclass below, keyed to (Concept, Context)
    by living in Concept.transforms[(context_id, transform_type)].
  - Episodic Timeline: Ontology.timeline, an ORDERED EpisodicTimeline of
    TimelineEntry records referencing the (re)matched Context node ids
    with tick spans and observed transforms (tex l.254-341, ruling #10;
    round 5 remediation R2). ContextNode.successors, keyed by
    (action_label, successor_context_id) with Beta counts, is the
    MATERIALIZED VIEW the timeline maintains over its own adjacency --
    same numbers as rounds 1-4, timeline provenance (R5-R2-3).
  - Valence: ContextNode.significance, an ordinary sculpted ValueEdge
    (spec 4.1 "significance is sculpted, not flagged").
  - PresenceEdge / ValueEdge: BetaCount / NGSummary / ValueEdge from
    edges.py (spec 1.1); this module only stores them.

The AttendanceLedger implements spec E4 exactly: decayed, deduplicated
Good-Turing masses, p_new = (N1~+1)/(n~+2), tempered assignment priors,
per-context sub-ledgers with hierarchical smoothing, lazy decay per
attendance event on the shared global attendance clock (IC-16), N1~ keyed
to acquisition recency (spec 8.2 sign fix), merge re-accounting (spec 8.3).

ASCII only. Python 3.10. numpy not required here (math suffices).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, fields as dc_fields, is_dataclass
from typing import Any, Optional

from .interfaces import FeatureMap

try:
    # The functional conjugate classes (edges.py implements the interfaces
    # section 5 signatures with real math).
    from .edges import BetaCount, NGSummary, ValueEdge
except ImportError:  # edges.py not built yet; fall back to the contract
    from .interfaces import BetaCount, NGSummary, ValueEdge

# Hierarchy containers (interfaces Section 18; AMD 2.4 / 10.1).
# hierarchy.py imports siblings lazily only, so this import is acyclic.
from .hierarchy import InheritanceLink, TenureRecord


# =========================================================================
# Node species (interfaces section 7; spec 1.1)
# =========================================================================


@dataclass
class InstanceRecord:
    """One retained instance: observed FeatureMap + tick + chain id.
    Capped FIFO at 64 per concept (IC-7; enforced by the writer, not
    here); merge-test evidence and journal rollback scope (spec E7,
    8.3). transform_outcomes: per transform type, the last resolved
    delta for this instance (merge test evidence basis spans behavior,
    spec 8.3)."""

    tick: int
    chain_id: int
    features: FeatureMap = field(default_factory=dict)
    transform_outcomes: dict[str, float] = field(default_factory=dict)


@dataclass
class Transform:
    """Recorded change keyed to (Concept, Context) (spec 1.1): presence
    Beta on the (C, K) edge, one NGSummary per delta channel.
    last_used_tick supports the spec 7.1 tie-break (larger a+b, then
    recency)."""

    transform_type: str
    presence: BetaCount = field(default_factory=BetaCount)
    channels: dict[str, NGSummary] = field(default_factory=dict)
    last_used_tick: int = 0


@dataclass
class Concept:
    """spec 1.1 Concept; arch graph.py. alias_of != None marks a merged
    (absorbed) node -- resolve before scoring (spec 8.3).

    feature_edges: ValueEdges keyed by feature type.
    transforms: keyed by (context_id, transform_type) (spec 1.1 keying).
    instances: retained instance records (FIFO cap IC-7).
    provenance / provenance_counterpart / provenance_tick: the
      action-provenance tag (spec E8) supporting the fresh-evidence rule.
    W_C: rollup wealth (spec 6.5). pair_wealth: W_fg accumulators for
      reification (spec 8.1, 8.4)."""

    concept_id: int
    feature_edges: dict[str, ValueEdge] = field(default_factory=dict)
    transforms: dict[tuple[int, str], Transform] = field(default_factory=dict)
    instances: list[InstanceRecord] = field(default_factory=list)
    provenance: str = "spawn"  # spawn | split | merge | hoist (E8 + AMD 2.4)
    provenance_counterpart: Optional[int] = None
    provenance_tick: int = 0
    W_C: float = 0.0  # rollup wealth (spec 6.5)
    pair_wealth: dict[tuple[str, str], float] = field(default_factory=dict)
    alias_of: Optional[int] = None
    # ---- hierarchy extension (interfaces Section 18; AMD 2.4, 4.1) ----
    # parent_link is None for roots; child_ids lists live children only.
    # A child's OWN feature_edges/transforms ARE its overrides; channels
    # it does not hold read through the nearest-ancestor walk
    # (hierarchy.Hierarchy.effective_edge). kind_records is the KIND-
    # LEVEL record store (AMD 2.4 / DECISION 21): observations committed
    # AT this node itself; parent-level record evidence is the lazy
    # union of the children's stores plus this one (nothing copied).
    parent_link: Optional[InheritanceLink] = None
    child_ids: list[int] = field(default_factory=list)
    kind_records: list[InstanceRecord] = field(default_factory=list)


@dataclass
class RelationshipNode:
    """First-class Relationship node (ruling #11; round 5 remediation
    R1). Carries exactly what the ruling places on the Relationship:
    the relation type, the argument Concept references, and the
    Normal-Gamma VALUE law. The Beta presence/criteriality lives on the
    Context-to-Relationship AGGREGATION edge (RelAggregation), per the
    ruling's placement note. Registered in Ontology.relationships;
    concept merges re-reference `args` in place (rel_id is
    merge-stable, the BUG-12 lesson built in). Same-concept instance
    pairs pool into one node (spec E6/4.3 pooling; args canonical
    (min, max)).

    m_meas / birth_S: the relationship's own snapshot base-rate counter
    (R5-R1b) -- the exact analog of the spec's "base rates q_f live as
    counters on Feature nodes" and of Background.q_C's (1+s_C)/(2+S)
    form: m_meas counts snapshots on which this relationship was
    measured, birth_S stamps the global snapshot clock at founding, and
    q_r(S) = (1 + m_meas)/(2 + (S - birth_S)) is the base measurement
    rate the aggregation criteriality is scored against (no tuned
    constant; mirrors q_C exactly)."""

    rel_id: int
    relation_type: str
    args: tuple[int, int] = (0, 0)
    ng: Optional[NGSummary] = None
    m_meas: float = 1.0
    birth_S: int = 0
    # AMD 10.2 species pin (FILL-28): a Relationship node pooled away
    # by an abstraction founding move becomes an ALIAS of the pool
    # survivor -- concept-side rel_id references follow the alias
    # (7.3 item 3 at the correct tier) instead of dangling.
    alias_of: Optional[int] = None

    def q_r(self, snapshots_now: int) -> float:
        """Base measurement rate (1 + m)/(2 + opportunities); the
        founding snapshot is one opportunity (floor 1), so the birth
        read is (1+1)/(2+1) = 2/3 = the founding criteriality."""
        opp = max(1, snapshots_now - self.birth_S)
        m = min(self.m_meas, float(opp))
        return (1.0 + m) / (2.0 + opp)


@dataclass
class RelAggregation:
    """Context-to-Relationship aggregation edge (ruling #11): the Beta
    presence here IS the relation's criteriality in this Context; w_e
    is the E3 provenance weight; last_touch_event the lazy-decay stamp.
    Quacks like a ValueEdge (presence / ng / w_e / last_touch_event)
    via the ng property proxying the RelationshipNode's value law, so
    the spec 3.1 scoring forms and 8.3 pooling apply unchanged."""

    rel: RelationshipNode
    presence: BetaCount = field(default_factory=lambda: BetaCount(2.0, 1.0))
    w_e: float = 0.5
    last_touch_event: int = 0

    @property
    def ng(self) -> Optional[NGSummary]:
        return self.rel.ng

    @ng.setter
    def ng(self, value: Optional[NGSummary]) -> None:
        self.rel.ng = value


@dataclass
class ContextNode:
    """spec 1.1 Context + ruling #11 + E5; arch graph.py.

    member_ladders: count ladders of BetaCounts per concept id; rung j
      (list index j-1) = Beta over "a j-th instance of C present given
      j-1 are" (spec 4.3). ROUND 5 (remediation R1): ladders are
      MULTIPLICITY evidence ONLY -- rung 1 is retained as the ladder's
      conditional base and for bookkeeping but is never scored as
      membership; membership is DERIVED from the relationship
      aggregation (ruling #11).
    relation_edges: RelAggregation edges keyed by the canonical
      (min(ca, cb), max(ca, cb), relation_type) of the aggregated
      RelationshipNode's args -- the Beta on the key's aggregation, the
      NG on the node (ruling #11), same-concept pairs pooled (E6/4.3).
    successors: episodic before/after edges keyed by (action_label or
      None, successor_context_id) with Beta counts (spec 1.1 timeline).
    significance: sculpted valence ValueEdge (spec 4.1).
    scene_edges / scene_delta_edges (round 3, F1-A part A): per-feature-
      TYPE ValueEdges over the snapshot's POOLED reading of the channel
      (mean over attended tokens; one datum per (type, snapshot)) and its
      tick-to-tick delta. Keyed by feature type, NEVER by concept, so no
      Concept-Context membership edge exists (ruling #11 untouched); the
      species generalizes the Context ~> Significance ValueEdge of spec
      4.1 (author-ruling ask (i), f1-evaluation.md).
    provenance / provenance_counterpart / provenance_tick (round 4,
      R4-F1): the action-provenance tag (spec E8) one level up,
      supporting the fresh-evidence rule for the context-merge backstop
      (IC-F1-20(v)); detector bifurcation stamps "split"."""

    context_id: int
    member_ladders: dict[int, list[BetaCount]] = field(default_factory=dict)
    relation_edges: dict[tuple[int, int, str], RelAggregation] = field(default_factory=dict)
    successors: dict[tuple[Optional[str], int], BetaCount] = field(default_factory=dict)
    significance: Optional[ValueEdge] = None
    scene_edges: dict[str, ValueEdge] = field(default_factory=dict)
    scene_delta_edges: dict[str, ValueEdge] = field(default_factory=dict)
    provenance: str = "spawn"  # spawn | split | merge (spec E8 tag)
    provenance_counterpart: Optional[int] = None
    provenance_tick: int = 0
    alias_of: Optional[int] = None
    # ---- hierarchy extension, one tier up (interfaces Section 18;
    # AMD 10.1-10.2). A SITUATION-KIND is any Context with children
    # (ruling #5 one tier up; no new node species). tenure_records is
    # the retained tenure store at the R4-deduplicated grain (AMD
    # DECISION 23 declared default); kind_tenures is the kind-level
    # tenure store (tenures committed AT this node itself, AMD 2.4 one
    # tier up). Channel roster per FILL-9 (no scene-value channels).
    parent_link: Optional[InheritanceLink] = None
    child_ids: list[int] = field(default_factory=list)
    kind_tenures: list[TenureRecord] = field(default_factory=list)
    tenure_records: list[TenureRecord] = field(default_factory=list)

    # -- derived membership (ruling #11; round 5 remediation R1) ---------

    def derived_members(self) -> list[int]:
        """Concept ids participating in this Context: the union of
        argument references over ACTIVE (w_e >= 1/2) aggregated
        Relationships. Sorted for determinism. This replaces every
        membership read of member_ladders (ruling #11: membership is
        derived, never a direct Concept-Context edge)."""
        seen: set[int] = set()
        for (ca, cb, _rt), agg in self.relation_edges.items():
            if agg.w_e < 0.5:
                continue
            seen.add(ca)
            seen.add(cb)
        return sorted(seen)

    def derived_member_crit(self, concept_id: int) -> Optional[float]:
        """Derived membership criteriality of a Concept: the noisy-OR
        complement 1 - prod(1 - p_r) over the active aggregated
        relations involving it -- exactly the ruling's 'a missing
        participant is priced through its relations' absence terms
        (1 - p_r)' read as a probability. None when no active
        aggregated relation involves the concept (open world)."""
        prod = 1.0
        got = False
        for (ca, cb, _rt), agg in self.relation_edges.items():
            if agg.w_e < 0.5 or concept_id not in (ca, cb):
                continue
            got = True
            prod *= max(1.0 - agg.presence.crit(), 1e-12)
        if not got:
            return None
        return min(max(1.0 - prod, 1e-12), 1.0 - 1e-12)


# =========================================================================
# The episodic timeline (tex l.254-341, ruling #10; round 5 remediation R2)
# =========================================================================


@dataclass
class TimelineEntry:
    """One episodic-timeline entry (tex Episodic Timeline; ruling #10):
    a reference to the (re)matched Context NODE (context_id -- shared,
    sculpted structure, which is WHY reconstruction is lossy, tex
    l.205), the tick span the tenure-of-record covers, and the
    transforms / salient events observed in that span. Before/after
    ordering is intrinsic to the EpisodicTimeline.entries list; no
    timestamps beyond the span are recorded (tex l.243: "merely
    before / after, not a specific amount of time").

    in_action / has_in_edge: the action label on the incoming
      before/after edge from the previous entry (has_in_edge False only
      when there was no predecessor context, e.g. the run-opening
      entry), so successor statistics are derivable from adjacency.
    reason: which already-detected salient event opened the entry --
      "start" | "context_transition" | "relationship_change" |
      "rearbitration" (R5-R2-2; no new thresholds).
    dwell: per-action count of within-span steps (self-loop
      observations) -- the compact remainder of the IC-3 one-step-per-
      tick recording, so derived successor counts equal the stored
      view exactly.
    arrivals / departures: member-set changes (resolved concept ids)
      observed at the entry-opening snapshot -- the "relationships
      change" salient events themselves.
    transforms: (concept_id, channel) -> [n, sum_delta] over the
      prediction-resolution transform outcomes observed in the span
      (the tex's "ordering plus the transforms")."""

    entry_index: int
    context_id: int
    tick_start: int
    tick_end: int
    in_action: Optional[str] = None
    has_in_edge: bool = False
    reason: str = "start"
    dwell: dict[Optional[str], int] = field(default_factory=dict)
    arrivals: list[int] = field(default_factory=list)
    departures: list[int] = field(default_factory=list)
    transforms: dict[tuple[int, str], list[float]] = field(default_factory=dict)


class EpisodicTimeline:
    """The ordered episodic record (tex Episodic Timeline; ruling #10;
    round 5 remediation R2). Entries are appended at the salience-
    dictated cadence -- when the committed context transitions
    (including monitor re-arbitration transitions) or the relationship
    set changes (member arrivals/departures, the same diffs the context
    monitor already receives) -- and otherwise the open entry's span
    extends (R5-R2-2). The record is instance-first and never rolled
    back, exactly like the successor edges it now sources (spec 0.5).

    SUCCESSOR PROVENANCE (R5-R2-3): ContextNode.successors is a
    MATERIALIZED VIEW over this timeline's adjacency. Every recorded
    step performs the identical BetaCount observe (same key, same call
    site order) rounds 1-4 performed directly, so transition-prior
    values are bit-identical; derived_successor_counts() recomputes the
    same numbers from entries alone (exact up to context-merge pooling,
    which redirects the stored view's keys at merge time)."""

    def __init__(self) -> None:
        self.entries: list[TimelineEntry] = []

    def record_step(self, ontology: "Ontology",
                    prev_context: Optional[int], action: Optional[str],
                    context_id: int, tick: int,
                    relationships_changed: bool,
                    arrivals: list[int], departures: list[int],
                    transform_outcomes: list[tuple[int, str, float]],
                    reason: Optional[str] = None) -> None:
        """Record one committed step (learner step 6e, or a monitor
        re-arbitration transition with reason="rearbitration"). Updates
        the successor view on the previous context's node (identical to
        the rounds-1-4 direct write), then appends or extends the
        timeline entry covering this tick."""
        # -- successor view (derived from this append; R5-R2-3) --------
        has_in_edge = False
        if prev_context is not None:
            prev = ontology.contexts.get(prev_context)
            if prev is not None:
                key = (action, context_id)
                if key not in prev.successors:
                    prev.successors[key] = BetaCount()
                prev.successors[key].observe(True)
                has_in_edge = True

        # -- entry append / extend (salience cadence, R5-R2-2) ---------
        cur = self.entries[-1] if self.entries else None
        if cur is None:
            entry_reason = "start"
        elif reason is not None:
            entry_reason = reason
        elif context_id != cur.context_id:
            entry_reason = "context_transition"
        elif relationships_changed:
            entry_reason = "relationship_change"
        else:
            entry_reason = None
        if entry_reason is None:
            cur.tick_end = tick
            cur.dwell[action] = cur.dwell.get(action, 0) + 1
            target = cur
        else:
            target = TimelineEntry(
                entry_index=len(self.entries), context_id=context_id,
                tick_start=tick, tick_end=tick, in_action=action,
                has_in_edge=has_in_edge, reason=entry_reason,
                arrivals=list(arrivals), departures=list(departures))
            self.entries.append(target)
        for cid, chtype, delta in transform_outcomes:
            acc = target.transforms.get((cid, chtype))
            if acc is None:
                target.transforms[(cid, chtype)] = [1.0, delta]
            else:
                acc[0] += 1.0
                acc[1] += delta

    def derived_successor_counts(self) -> dict[tuple[int, Optional[str], int], int]:
        """Successor observation counts recomputed from timeline
        adjacency alone: one observation per entry-opening in-edge
        (previous entry's context -> this entry's context under
        in_action) plus the dwell self-loops. Equals the stored view's
        raw observation tallies (a - innate 1 per key) exactly, as
        recorded ids -- context merges pool the stored view's keys onto
        survivors, so post-merge comparison resolves ids through the
        alias table (R5-R2-3)."""
        counts: dict[tuple[int, Optional[str], int], int] = {}
        prev_entry: Optional[TimelineEntry] = None
        for e in self.entries:
            if prev_entry is not None and e.has_in_edge:
                key = (prev_entry.context_id, e.in_action, e.context_id)
                counts[key] = counts.get(key, 0) + 1
            for act, k in e.dwell.items():
                key = (e.context_id, act, e.context_id)
                counts[key] = counts.get(key, 0) + k
            prev_entry = e
        return counts

    # Bounded serialization (R5-R2-4): the in-memory record is complete;
    # ontology.json carries at most the last DUMP_TAIL entries (plus the
    # total count) so 20k-50k-tick dumps stay sane.
    DUMP_TAIL = 2000

    def dump(self) -> dict:
        tail = self.entries[-self.DUMP_TAIL:]
        return {
            "n_entries": len(self.entries),
            "n_serialized": len(tail),
            "first_serialized_index": (tail[0].entry_index if tail else 0),
            "entries": [_to_jsonable(e) for e in tail],
        }


# =========================================================================
# The attendance ledger (spec E4, 8.2, 8.3; IC-16)
# =========================================================================


class _AttendanceClock:
    """The global attendance-event clock (spec E4 decay clock). One
    instance is shared by the concept and context ledgers of an Ontology
    so all masses decay on the same clock."""

    def __init__(self) -> None:
        self.events: int = 0


class AttendanceLedger:
    """spec E4: decayed, deduplicated Good-Turing masses; scoped per
    structure kind (concepts and contexts have separate ledgers).
    Decay is lazy exponent bookkeeping per IC-16: every stored mass
    carries the clock stamp of its last write and is read as
    raw * rho_ret^(events - stamp). Exact, O(1) per read, no drift.

    Per-structure entry fields (private dicts):
      a_raw/a_stamp  decayed attendance a~_C (floored at 1 on read);
      att            undecayed attendance count (bookkeeping att_C, E4);
      created_stamp  clock time of acquisition (N1~ recency keying, 8.2);
      n1_held        whether this structure's singleton mass is still in
                     N1~ (removed on second attendance or merge);
      n1_ctx         context holding its per-context singleton mass.
    """

    def __init__(self, rho_ret: float = 0.99,
                 clock: Optional[_AttendanceClock] = None) -> None:
        self.rho_ret = rho_ret
        self.clock = clock if clock is not None else _AttendanceClock()
        self._n_raw = 0.0
        self._n_stamp = 0
        self._n1_raw = 0.0
        self._n1_stamp = 0
        # structure_id -> entry dict (see class docstring)
        self._structures: dict[int, dict[str, Any]] = {}
        # context_id -> {"n_raw", "n_stamp", "n1_raw", "n1_stamp",
        #                "a": {structure_id: [a_raw, a_stamp]}}
        # The "a" sub-dict is the per-context per-structure attendance
        # mass a~_{C,X} (spec E4 per-context ledgers / 8.2 mechanism (i);
        # round-3 BUG-6 fix). Invariant: sum over structures of the
        # decayed a~_{C,X} equals the context's decayed n~_X exactly
        # (each attendance event in X adds 1 to both; both decay on the
        # shared clock; merge transfers preserve the sum), so the local
        # normalizer is n~_X + 2 and needs no separate maintenance.
        self._contexts: dict[int, dict[str, Any]] = {}
        # parent_id -> {"n_raw", "n_stamp", "n1_raw", "n1_stamp"}: the
        # per-parent LOCALIZED NOVELTY sub-ledgers (interfaces Section
        # 20; AMD 5.1 / DECISION 7) -- the same species as the
        # per-context localization above, falling back to the enclosing
        # scope when young; folded on dissolution (AMD 7.3 item 4).
        self._parents: dict[int, dict[str, Any]] = {}
        # Incrementally maintained normalizer Z (spec E4/6.1; BUG-2 fix,
        # round 2): epoch cache. _z_dirty is set by every ledger mutation
        # that touches Z's terms (register, attendance boost, merge
        # membership/mass changes); _z_stamp detects lazy-decay clock
        # advances (the shared clock moves when EITHER ledger takes an
        # attendance event, IC-16, decaying this ledger's masses without
        # any of its own methods running). See _Z().
        self._z_cache = 0.0
        self._z_stamp = -1
        self._z_dirty = True

    # -- lazy-decay helpers (IC-16) --------------------------------------

    def _decayed(self, raw: float, stamp: int) -> float:
        return raw * self.rho_ret ** (self.clock.events - stamp)

    def _n_now(self) -> float:
        return self._decayed(self._n_raw, self._n_stamp)

    def _n1_now(self) -> float:
        return max(0.0, self._decayed(self._n1_raw, self._n1_stamp))

    def _a_eff(self, structure_id: int) -> float:
        """a~_C floored at 1 (spec E4/ledger: the plasticity floor equals
        the freshly-acquired state). Unknown structures read the floor."""
        s = self._structures.get(structure_id)
        if s is None:
            return 1.0
        return max(1.0, self._decayed(s["a_raw"], s["a_stamp"]))

    def _Z(self) -> float:
        """Z = sum over live structures of (a~_C + 1) (spec E4),
        "incrementally maintained" (spec E4/6.1) as an epoch cache
        (BUG-2 fix, round 2; R2-F2-1 in implementation-choices.md):
        every ledger mutation marks Z dirty and every lazy-decay clock
        advance invalidates via the stamp check, so the summation runs
        at most once per ledger epoch (mutation or decay step) instead
        of once per candidate read. Within an epoch reads are O(1).

        The recomputation is the byte-identical round-1 expression over
        the same dict iteration order, so every read returns the exact
        bits summation-on-read would return (a true O(1)-delta add/
        subtract scheme is decision-equivalent but not bit-identical:
        float rounding reorders, and Z's ulps reach logged scores via
        prior_weight; see R2-F2-1)."""
        if self._z_dirty or self._z_stamp != self.clock.events:
            self._z_cache = sum(self._a_eff(sid) for sid in self._structures) \
                + float(len(self._structures))
            self._z_stamp = self.clock.events
            self._z_dirty = False
        return self._z_cache

    def _remove_n1_contribution(self, entry: dict[str, Any]) -> None:
        """Remove this structure's decayed singleton contribution from
        N1~ (and its per-context sub-ledger mass, if attributed)."""
        if not entry["n1_held"]:
            return
        contrib = self.rho_ret ** (self.clock.events - entry["created_stamp"])
        self._n1_raw = max(0.0, self._n1_now() - contrib)
        self._n1_stamp = self.clock.events
        ctx_id = entry["n1_ctx"]
        if ctx_id is not None and ctx_id in self._contexts:
            ctx = self._contexts[ctx_id]
            ctx["n1_raw"] = max(
                0.0, self._decayed(ctx["n1_raw"], ctx["n1_stamp"]) - contrib)
            ctx["n1_stamp"] = self.clock.events
        entry["n1_held"] = False
        entry["n1_ctx"] = None

    def _register(self, structure_id: int, n1_held: bool) -> dict[str, Any]:
        entry = {
            "a_raw": 0.0,
            "a_stamp": self.clock.events,
            "att": 0,
            "created_stamp": self.clock.events,
            "n1_held": n1_held,
            "n1_ctx": None,
        }
        self._structures[structure_id] = entry
        self._z_dirty = True  # membership changed (BUG-2 epoch cache)
        return entry

    def _context_entry(self, context_id: int) -> dict[str, Any]:
        ctx = self._contexts.get(context_id)
        if ctx is None:
            ctx = {"n_raw": 0.0, "n_stamp": self.clock.events,
                   "n1_raw": 0.0, "n1_stamp": self.clock.events,
                   "a": {}}
            self._contexts[context_id] = ctx
        return ctx

    def _a_local(self, structure_id: int, context_id: int) -> float:
        """Decayed per-context attendance mass a~_{C,X} (spec E4/8.2(i);
        BUG-6). NOT floored: the E4 floor a~_C >= 1 is the GLOBAL
        plasticity floor tied to the acquisition event; local mass
        decays to 0, at which point the localized prior falls back
        smoothly to the hierarchically smoothed global share (R3-F1).
        Flooring locally would make the local normalizer grow with
        every structure ever attended in X, defeating 8.2(i)'s
        "log Z_X stays small"."""
        ctx = self._contexts.get(context_id)
        if ctx is None:
            return 0.0
        ent = ctx["a"].get(structure_id)
        if ent is None:
            return 0.0
        return self._decayed(ent[0], ent[1])

    # -- contract methods (interfaces section 7) -------------------------

    def p_new(self) -> float:
        """(N1~ + 1)/(n~ + 2) (spec E4, ledger)."""
        return (self._n1_now() + 1.0) / (self._n_now() + 2.0)

    def p_new_in_context(self, context_id: int) -> float:
        """Hierarchical smoothing (N1~_X + 2*p_new)/(n~_X + 2)
        (spec 4.1, arch)."""
        p_global = self.p_new()
        ctx = self._contexts.get(context_id)
        if ctx is None:
            return p_global  # (0 + 2*p_new)/(0 + 2)
        n_x = self._decayed(ctx["n_raw"], ctx["n_stamp"])
        n1_x = max(0.0, self._decayed(ctx["n1_raw"], ctx["n1_stamp"]))
        return (n1_x + 2.0 * p_global) / (n_x + 2.0)

    def scan_state(self) -> tuple[float, float]:
        """(p_new, Z) frozen once for a candidate scan (BUG-2 hoist,
        round 2). Both are per-scan constants: the ledger is never
        mutated inside one matching scan (attendance events are
        journaled during the encounter and applied at commit; the only
        mid-tick mutations -- acquisition minting, monitors -- happen
        BETWEEN scans, and the epoch cache invalidates then), so
        hoisting is value-identical to reading them per candidate."""
        return self.p_new(), self._Z()

    def local_scan_state(self, context_id: int
                         ) -> tuple[float, float, float, float]:
        """(p_new|X, n~_X, p_new, Z) frozen once for a candidate scan in
        active context X (BUG-6, round 3; spec 8.2 mechanism (i) / E4
        per-context ledgers). p_new|X is the hierarchically smoothed
        per-context novelty rate (N1~_X + 2*p_new)/(n~_X + 2) (spec 4.1
        smoothing form, applied at the concept tier per 8.2(i)/E4).
        A context with no ledger mass returns (p_new, 0.0, p_new, Z):
        the localized expressions then reduce EXACTLY to the global
        ledger (the spec's fallback, R3-F1)."""
        p_global, z = self.p_new(), self._Z()
        ctx = self._contexts.get(context_id)
        if ctx is None:
            return p_global, 0.0, p_global, z
        n_x = self._decayed(ctx["n_raw"], ctx["n_stamp"])
        n1_x = max(0.0, self._decayed(ctx["n1_raw"], ctx["n1_stamp"]))
        return ((n1_x + 2.0 * p_global) / (n_x + 2.0), n_x, p_global, z)

    def local_prior_weight_at(self, structure_id: int, context_id: int,
                              p_new_x: float, n_x: float,
                              p_new: float, z: float) -> float:
        """Context-localized tempered assignment prior (BUG-6, round 3):

          log[(1 - p_new|X) * (a~_{C,X} + 2 * pi(C)) / (n~_X + 2)]

        where pi(C) = (a~_C + 1)/Z is the concept's GLOBAL tempered
        share -- the hierarchical smoothing base measure, with the same
        pseudo-count 2 as spec 4.1's p_new|X smoothing (no new
        constants). Normalized: sum_C a~_{C,X} = n~_X (class invariant)
        and sum_C pi(C) = 1, so the shares sum to 1 and the full
        interpretation prior p_new|X + (1 - p_new|X)*1 is a
        distribution. IN-CONTEXT recall pays the local normalizer
        log(n~_X + 2) ~ episode-roster scale (spec 8.2(i) "the local
        log Z_X, which stays small"); a structure with no mass in X
        pays the smoothed global share (the declared out-of-context
        churn-floor regime, spec 8.2 gap 16). At n~_X = 0 this is
        EXACTLY the global prior_weight_at (R3-F1)."""
        a_eff = self._a_eff(structure_id)
        z_g = max(z, a_eff + 1.0)  # guard: unregistered structure
        pi_glob = (a_eff + 1.0) / z_g
        a_loc = self._a_local(structure_id, context_id)
        return math.log(
            (1.0 - p_new_x) * (a_loc + 2.0 * pi_glob) / (n_x + 2.0))

    def prior_weight_at(self, structure_id: int, p_new: float,
                        z: float) -> float:
        """prior_weight against scan-hoisted (p_new, Z) from
        scan_state(); the unregistered-structure guard stays
        per-candidate. Same expression as round 1, bit-identical."""
        a_eff = self._a_eff(structure_id)
        z_g = max(z, a_eff + 1.0)  # guard: unregistered structure
        return math.log((1.0 - p_new) * (a_eff + 1.0) / z_g)

    def prior_weight(self, structure_id: int) -> float:
        """log[(1 - p_new)*(a~_C + 1)/Z], a~ floored at 1 (spec 3.1)."""
        p_new, z = self.scan_state()
        return self.prior_weight_at(structure_id, p_new, z)

    def on_created(self, structure_id: int) -> None:
        """N1~ increment keyed to acquisition recency (spec E4/8.2). Not
        an attendance event: the clock does not advance; the founding
        binding arrives separately via on_first_binding."""
        self._register(structure_id, n1_held=True)
        self._n1_raw = self._n1_now() + 1.0
        self._n1_stamp = self.clock.events

    def on_first_binding(self, structure_id: int,
                         context_id: Optional[int]) -> None:
        """Attendance event: first binding of a tracked instance to this
        structure within an encounter (spec E4). Advances the shared
        global clock (all masses decay one step, IC-16), then increments
        n~, a~_C, att, and the per-context sub-ledger. Second-ever
        attendance removes the structure's N1~ mass (spec E4/8.2:
        recognizing a known kind is evidence AGAINST missing mass).

        Deferral discipline: callers journal these events during the
        encounter (Journal.record_ledger_event) and invoke this method at
        episode commit (spec E4); the ledger itself applies immediately.
        """
        self.clock.events += 1
        entry = self._structures.get(structure_id)
        if entry is None:
            # Defensive registration (no N1~ mass: it was not minted by
            # an acquisition this ledger saw).
            entry = self._register(structure_id, n1_held=False)
        self._n_raw = self._n_now() + 1.0
        self._n_stamp = self.clock.events
        entry["a_raw"] = self._decayed(entry["a_raw"], entry["a_stamp"]) + 1.0
        entry["a_stamp"] = self.clock.events
        entry["att"] += 1
        self._z_dirty = True  # a~_C boosted (BUG-2 epoch cache)
        if context_id is not None:
            ctx = self._context_entry(context_id)
            ctx["n_raw"] = self._decayed(ctx["n_raw"], ctx["n_stamp"]) + 1.0
            ctx["n_stamp"] = self.clock.events
            # Per-context per-structure mass a~_{C,X} (BUG-6, round 3):
            # the same attendance event feeds n~_X and a~_{C,X}, on the
            # same clock, preserving sum_C a~_{C,X} = n~_X.
            ent = ctx["a"].get(structure_id)
            if ent is None:
                ctx["a"][structure_id] = [1.0, self.clock.events]
            else:
                ent[0] = self._decayed(ent[0], ent[1]) + 1.0
                ent[1] = self.clock.events
        if entry["att"] == 1 and entry["n1_held"] and context_id is not None:
            # Attribute the singleton mass to the context of first sight.
            contrib = self.rho_ret ** (
                self.clock.events - entry["created_stamp"])
            ctx = self._context_entry(context_id)
            ctx["n1_raw"] = max(
                0.0, self._decayed(ctx["n1_raw"], ctx["n1_stamp"])) + contrib
            ctx["n1_stamp"] = self.clock.events
            entry["n1_ctx"] = context_id
        if entry["att"] >= 2:
            self._remove_n1_contribution(entry)

    def merge_reaccount(self, survivor_id: int, absorbed_id: int) -> None:
        """Merge re-accounting (spec 8.3, E4): the spawn is reclassified
        non-novel -- the absorbed structure's singleton mass leaves N1~
        (restoring N1~ to its pre-spawn value), its attendance mass
        transfers to the survivor, and it leaves Z (the effective
        structure count falls). If the transfer gives the survivor a
        second attendance, the survivor's own N1~ mass is removed too
        (the spawn's founding binding was really a re-attendance)."""
        absorbed = self._structures.pop(absorbed_id, None)
        if absorbed is None:
            return
        self._z_dirty = True  # membership + mass transfer (BUG-2 cache)
        self._remove_n1_contribution(absorbed)
        survivor = self._structures.get(survivor_id)
        if survivor is None:
            survivor = self._register(survivor_id, n1_held=False)
        survivor["a_raw"] = (
            self._decayed(survivor["a_raw"], survivor["a_stamp"])
            + self._decayed(absorbed["a_raw"], absorbed["a_stamp"]))
        survivor["a_stamp"] = self.clock.events
        survivor["att"] += absorbed["att"]
        if survivor["att"] >= 2:
            self._remove_n1_contribution(survivor)
        # Per-context mass transfer (BUG-6, round 3): the absorbed
        # structure's a~_{C,X} masses move to the survivor in every
        # context, preserving sum_C a~_{C,X} = n~_X per context.
        for ctx in self._contexts.values():
            ent = ctx["a"].pop(absorbed_id, None)
            if ent is None:
                continue
            surv_ent = ctx["a"].get(survivor_id)
            if surv_ent is None:
                ctx["a"][survivor_id] = ent
            else:
                surv_ent[0] = (self._decayed(surv_ent[0], surv_ent[1])
                               + self._decayed(ent[0], ent[1]))
                surv_ent[1] = self.clock.events

    def merge_context_bucket(self, survivor_ctx: int,
                             absorbed_ctx: int) -> None:
        """Context-MERGE re-accounting for the per-context sub-ledgers
        (round 4, context-merge backstop): the absorbed CONTEXT's
        localization bucket (n~_X, N1~_X, and every per-structure
        a~_{C,X}) pools into the survivor context's bucket, preserving
        the invariant sum_C a~_{C,X} = n~_X per context; n1_ctx
        attributions repoint. Called on the ledger whose _contexts dict
        is keyed by the merged context ids (the CONCEPT ledger; the
        context ledger's own structure-count re-accounting is the
        ordinary merge_reaccount)."""
        absorbed = self._contexts.pop(absorbed_ctx, None)
        if absorbed is None:
            return
        surv = self._context_entry(survivor_ctx)
        surv["n_raw"] = (self._decayed(surv["n_raw"], surv["n_stamp"])
                         + self._decayed(absorbed["n_raw"],
                                         absorbed["n_stamp"]))
        surv["n_stamp"] = self.clock.events
        surv["n1_raw"] = (
            max(0.0, self._decayed(surv["n1_raw"], surv["n1_stamp"]))
            + max(0.0, self._decayed(absorbed["n1_raw"],
                                     absorbed["n1_stamp"])))
        surv["n1_stamp"] = self.clock.events
        for sid, ent in absorbed["a"].items():
            surv_ent = surv["a"].get(sid)
            if surv_ent is None:
                surv["a"][sid] = ent
            else:
                surv_ent[0] = (self._decayed(surv_ent[0], surv_ent[1])
                               + self._decayed(ent[0], ent[1]))
                surv_ent[1] = self.clock.events
        for entry in self._structures.values():
            if entry.get("n1_ctx") == absorbed_ctx:
                entry["n1_ctx"] = survivor_ctx

    # -- localized novelty under a parent (interfaces Section 20;
    #    AMD 5.1 / DECISION 7; fold rule AMD 7.3 item 4) ----------------

    def _parent_entry(self, parent_id: int) -> dict[str, Any]:
        ent = self._parents.get(parent_id)
        if ent is None:
            ent = {"n_raw": 0.0, "n_stamp": self.clock.events,
                   "n1_raw": 0.0, "n1_stamp": self.clock.events}
            self._parents[parent_id] = ent
        return ent

    def p_new_under(self, parent_id: int) -> float:
        """The reserved novelty mass LOCALIZED under parent P (AMD 5.1):
        hierarchically smoothed (N1~_P + 2*p_new)/(n~_P + 2), the same
        form as p_new_in_context -- an empty/young sub-ledger falls
        back smoothly to the enclosing (global) scope."""
        p_global = self.p_new()
        ent = self._parents.get(parent_id)
        if ent is None:
            return p_global
        n_p = self._decayed(ent["n_raw"], ent["n_stamp"])
        n1_p = max(0.0, self._decayed(ent["n1_raw"], ent["n1_stamp"]))
        return (n1_p + 2.0 * p_global) / (n_p + 2.0)

    def on_child_created(self, parent_id: int, child_id: int) -> None:
        """A fresh child born under P: singleton mass into P's
        sub-ledger, keyed to recency (the on_created discipline scoped
        to the parent). The child's GLOBAL registration stays the
        ordinary on_created call -- one increment per node creation,
        exactly once (AMD 7.3 item 4)."""
        ent = self._parent_entry(parent_id)
        ent["n1_raw"] = max(0.0, self._decayed(ent["n1_raw"],
                                               ent["n1_stamp"])) + 1.0
        ent["n1_stamp"] = self.clock.events

    def on_child_attendance(self, parent_id: int,
                            repeat: bool = False) -> None:
        """One attendance event of a child under P (called by the tick
        loop alongside on_first_binding; does NOT advance the shared
        clock -- the global call did). repeat=True (second-ever
        attendance of that child) removes singleton mass, mirroring
        the global N1~ rule."""
        ent = self._parent_entry(parent_id)
        ent["n_raw"] = self._decayed(ent["n_raw"], ent["n_stamp"]) + 1.0
        ent["n_stamp"] = self.clock.events
        if repeat:
            ent["n1_raw"] = max(
                0.0, self._decayed(ent["n1_raw"], ent["n1_stamp"]) - 1.0)
            ent["n1_stamp"] = self.clock.events

    def fold_into_parent_scope(self, parent_id: int,
                               enclosing_id: Optional[int] = None) -> None:
        """Dissolution of parent P: its localized sub-ledger folds into
        the ENCLOSING scope (AMD 7.3 item 4 / 10.7 item 13) -- the
        grandparent's sub-ledger when one exists, else the global
        ledger (whose masses already contain these events; the bucket
        is localization only, so folding to global = dropping it)."""
        ent = self._parents.pop(parent_id, None)
        if ent is None or enclosing_id is None:
            return
        enc = self._parent_entry(enclosing_id)
        enc["n_raw"] = (self._decayed(enc["n_raw"], enc["n_stamp"])
                        + self._decayed(ent["n_raw"], ent["n_stamp"]))
        enc["n_stamp"] = self.clock.events
        enc["n1_raw"] = (
            max(0.0, self._decayed(enc["n1_raw"], enc["n1_stamp"]))
            + max(0.0, self._decayed(ent["n1_raw"], ent["n1_stamp"])))
        enc["n1_stamp"] = self.clock.events

    # -- attendance apportionment at hoist (MOD-1: AMD DECISION 22
    #    remedy (ii), amending 7.3 item 4's "a hoist moves no
    #    attendance") -------------------------------------------------

    def apportion_to_parent(self, parent_id: int,
                            child_ids: list[int]) -> None:
        """CONSERVED attendance transfer at hoist (MOD-1). Each child
        transfers HALF of its decayed attendance mass (global and
        per-context) to the newborn parent: under the DECISION-2
        uniform structural placement prior (1/2, 1/2), each historical
        attendance event is equally attributable to the kind and to
        the child, and mass-splitting counts each event once, on one
        node, in expectation -- no new constant. Totals are exactly
        preserved (n~, per-context n~_X, and every sum of a~ masses);
        the parent's own att bookkeeping receives the children's
        halves so its N1~ status follows the ordinary >= 2 rule."""
        parent = self._structures.get(parent_id)
        if parent is None:
            parent = self._register(parent_id, n1_held=False)
        moved_att = 0
        for cid in child_ids:
            ent = self._structures.get(cid)
            if ent is None:
                continue
            a_now = self._decayed(ent["a_raw"], ent["a_stamp"])
            half = a_now / 2.0
            ent["a_raw"] = a_now - half
            ent["a_stamp"] = self.clock.events
            parent["a_raw"] = self._decayed(
                parent["a_raw"], parent["a_stamp"]) + half
            parent["a_stamp"] = self.clock.events
            t = ent["att"] // 2
            ent["att"] -= t
            moved_att += t
            for ctx in self._contexts.values():
                loc = ctx["a"].get(cid)
                if loc is None:
                    continue
                l_now = self._decayed(loc[0], loc[1])
                l_half = l_now / 2.0
                loc[0] = l_now - l_half
                loc[1] = self.clock.events
                ploc = ctx["a"].get(parent_id)
                if ploc is None:
                    ctx["a"][parent_id] = [l_half, self.clock.events]
                else:
                    ploc[0] = self._decayed(ploc[0], ploc[1]) + l_half
                    ploc[1] = self.clock.events
        parent["att"] += moved_att
        if parent["att"] >= 2:
            self._remove_n1_contribution(parent)
        self._z_dirty = True  # membership + mass transfer (BUG-2 cache)

    # -- dump (for Ontology.dump) ----------------------------------------

    def _dump(self) -> dict:
        return {
            "rho_ret": self.rho_ret,
            "clock_events": self.clock.events,
            "n_tilde": self._n_now(),
            "n1_tilde": self._n1_now(),
            "p_new": self.p_new(),
            "Z": self._Z(),
            "structures": {
                str(sid): {
                    "a_eff": self._a_eff(sid),
                    "att": e["att"],
                    "created_stamp": e["created_stamp"],
                    "n1_held": e["n1_held"],
                }
                for sid, e in self._structures.items()
            },
            "contexts": {
                str(cid): {
                    "n_x": self._decayed(c["n_raw"], c["n_stamp"]),
                    "n1_x": max(0.0, self._decayed(c["n1_raw"],
                                                   c["n1_stamp"])),
                    # Per-structure local masses (BUG-6); entries whose
                    # decayed mass is below 1e-9 are omitted from the
                    # DUMP ONLY (JSON size; never a decision input).
                    "a_local": {
                        str(sid): m
                        for sid, ent in c["a"].items()
                        if (m := self._decayed(ent[0], ent[1])) >= 1e-9
                    },
                }
                for cid, c in self._contexts.items()
            },
            # Localized novelty sub-ledgers (interfaces Section 20).
            "parents": {
                str(pid): {
                    "n_p": self._decayed(e["n_raw"], e["n_stamp"]),
                    "n1_p": max(0.0, self._decayed(e["n1_raw"],
                                                   e["n1_stamp"])),
                    "p_new_under": self.p_new_under(pid),
                }
                for pid, e in self._parents.items()
            },
        }


# =========================================================================
# The ontology container (interfaces section 7; arch graph.py)
# =========================================================================


def _key_str(key: Any) -> str:
    """JSON-able dict key: tuples become 'a|b|c'."""
    if isinstance(key, tuple):
        return "|".join(str(part) for part in key)
    return str(key)


def _to_jsonable(obj: Any) -> Any:
    """Plain-dict conversion for ontology.json (arch 3.2)."""
    if isinstance(obj, RelAggregation):
        # Aggregation edges serialize a rel_id REFERENCE; the node
        # itself is serialized once in the top-level relationships
        # registry (round 5 R1).
        return {"rel_id": obj.rel.rel_id,
                "presence": _to_jsonable(obj.presence),
                "w_e": obj.w_e,
                "last_touch_event": obj.last_touch_event}
    if is_dataclass(obj) and not isinstance(obj, type):
        return {f.name: _to_jsonable(getattr(obj, f.name))
                for f in dc_fields(obj)}
    if isinstance(obj, dict):
        return {_key_str(k): _to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_jsonable(v) for v in obj]
    if isinstance(obj, (str, int, float, bool)) or obj is None:
        return obj
    return repr(obj)


class Ontology:
    """Container: concepts, contexts, ledgers, id allocation (arch).
    The two ledgers share one global attendance clock (spec E4)."""

    def __init__(self, rho_ret: float = 0.99) -> None:
        self._clock = _AttendanceClock()
        self.concepts: dict[int, Concept] = {}
        self.contexts: dict[int, ContextNode] = {}
        # First-class RelationshipNodes (ruling #11, round 5 R1):
        # addressable graph nodes referenced by contexts' aggregation
        # edges; removed only when a merge pools two nodes into one.
        self.relationships: dict[int, RelationshipNode] = {}
        # The ordered episodic record (round 5 remediation R2, ruling
        # #10); ContextNode.successors is its materialized view.
        self.timeline = EpisodicTimeline()
        self.concept_ledger = AttendanceLedger(rho_ret, self._clock)
        self.context_ledger = AttendanceLedger(rho_ret, self._clock)
        self._next_concept_id = 1
        self._next_context_id = 1
        self._next_rel_id = 1

    def resolve(self, concept_id: int) -> int:
        """Follow CONCEPT alias pointers to the surviving node (spec
        8.3). CONCEPT ids only: concept and context ids are allocated by
        separate counters and collide numerically, so passing a context
        id here silently rewrites it to an unrelated concept's survivor
        (round-3 BUG-11, 11.4% phantom context commits on GC s1) --
        context ids go through resolve_context()."""
        seen: set[int] = set()
        while True:
            node = self.concepts.get(concept_id)
            if node is None or node.alias_of is None:
                return concept_id
            if concept_id in seen:  # defensive: aliasing never cycles
                return concept_id
            seen.add(concept_id)
            concept_id = node.alias_of

    def resolve_context(self, context_id: int) -> int:
        """Follow CONTEXT alias pointers to the surviving context node
        (BUG-11 fix, round 4). Contexts alias only through the
        context-merge backstop (spec 8.3 one level up, IC-F1-20(v));
        before any context has merged this is the identity, which is
        exactly the correct resolution the round-3 audit prescribed."""
        seen: set[int] = set()
        while True:
            node = self.contexts.get(context_id)
            if node is None or node.alias_of is None:
                return context_id
            if context_id in seen:  # defensive: aliasing never cycles
                return context_id
            seen.add(context_id)
            context_id = node.alias_of

    def live_concepts(self) -> list[Concept]:
        """All non-alias concepts (reference full-scan candidate set,
        IC-5)."""
        return [c for c in self.concepts.values() if c.alias_of is None]

    def new_concept_id(self) -> int:
        cid = self._next_concept_id
        self._next_concept_id += 1
        return cid

    def new_context_id(self) -> int:
        kid = self._next_context_id
        self._next_context_id += 1
        return kid

    def new_relationship(self, relation_type: str, args: tuple[int, int],
                         ng: Optional[NGSummary]) -> RelationshipNode:
        """Mint and register a RelationshipNode (ruling #11). args are
        stored canonically (min, max) -- the E6/4.3 unordered pooling
        convention."""
        rid = self._next_rel_id
        self._next_rel_id += 1
        node = RelationshipNode(
            rel_id=rid, relation_type=relation_type,
            args=(min(args), max(args)), ng=ng)
        self.relationships[rid] = node
        return node

    def drop_relationship(self, rel_id: int) -> None:
        """Remove a RelationshipNode pooled away by a merge (its
        surviving pool partner keeps the pooled value law). Carried
        context-merge convention; abstraction founding moves use
        alias_relationship instead (AMD 10.2 pin, FILL-28)."""
        self.relationships.pop(rel_id, None)

    def alias_relationship(self, rel_id: int, survivor_id: int) -> None:
        """AMD 10.2 species pin (FILL-28): mark a Relationship node
        pooled away by an abstraction founding move as an alias of the
        pool survivor; the node stays registered so retained rel_id
        references resolve instead of dangling."""
        node = self.relationships.get(rel_id)
        if node is not None and rel_id != survivor_id:
            node.alias_of = survivor_id

    def resolve_relationship(self, rel_id: int) -> int:
        """Follow RELATIONSHIP alias pointers to the surviving pooled
        node (AMD 10.2: concept-side references follow the alias)."""
        seen: set[int] = set()
        while True:
            node = self.relationships.get(rel_id)
            if node is None or node.alias_of is None:
                return rel_id
            if rel_id in seen:  # defensive: aliasing never cycles
                return rel_id
            seen.add(rel_id)
            rel_id = node.alias_of

    def dump(self) -> dict:
        """Plain-dict JSON-able snapshot for ontology.json (arch 3.2)."""
        return {
            "clock_events": self._clock.events,
            "next_concept_id": self._next_concept_id,
            "next_context_id": self._next_context_id,
            "next_rel_id": self._next_rel_id,
            "concepts": {str(cid): _to_jsonable(c)
                         for cid, c in self.concepts.items()},
            "contexts": {str(kid): _to_jsonable(k)
                         for kid, k in self.contexts.items()},
            "relationships": {str(rid): _to_jsonable(r)
                              for rid, r in self.relationships.items()},
            "timeline": self.timeline.dump(),
            "concept_ledger": self.concept_ledger._dump(),
            "context_ledger": self.context_ledger._dump(),
        }
