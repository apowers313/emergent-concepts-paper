"""hierarchy.py -- parent/child hierarchy state, effective-structure
resolution, overrides, placement, encounter arbitration, and the atomic
re-accounting helper (interfaces.py Section 18; AMD 2.4, 4, 5.2-5.3, 6,
7, 8; the context tier binds one tier up per AMD 10 under the FILL-9
channel roster).

Owner: ABSTRACTION CORE (hierarchy.py, graph.py, merge.py). merge.py
holds the three-way comparison and the founding executors (apply_hoist,
apply_dissolution, apply_devolve, apply_channel_hoist); this module
holds the containers (InheritanceLink, TenureRecord), the inheritance
walk (Hierarchy), the divergence/placement accumulators (W_over, M_i,
P_c with self-measured etas per AMD 7.2), the AMD 5.2 encounter
arbitration, and the StructureTransaction re-accounting helper the
executors run through (AMD 7.3 items 1-8 + 10.7 items 9-13, DECISION
13: the checklist is part of the mechanism, and rollback is exercised,
not assumed).

CHANNEL-KEY CONVENTION at the record tier (FILL-11): "f:<type>"
feature channels and "t:<type>" transform-outcome channels --
InstanceRecord carries no context key, so the record-tier comparison
cannot key transforms per context; Section 21's "t:<ctx>:<type>"
convention applies to the live pair-monitor ledgers only. Context
tier: TenureRecord keys are used verbatim ("agg:<ca>|<cb>|<rt>",
"tx:<cid>:<type>", "rung:<cid>" bases with derived "rung:<cid>:<j>"
channels, "succ:<action>:<dest>").

ASCII only. Python 3.10. Stdlib only at module top; sibling learner
modules are imported lazily (the merge.py MM-1 discipline), so
graph.py may import this module without a cycle.
"""

from __future__ import annotations

import copy
import math
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from .interfaces import EncounterVerdict


def _edges():
    """Lazy sibling import (MM-1)."""
    from . import edges
    return edges


def _merge():
    """Lazy sibling import (MM-1): channel-marginal machinery."""
    from . import merge
    return merge


# =========================================================================
# Containers (interfaces Section 18)
# =========================================================================


@dataclass
class InheritanceLink:
    """The inheritance edge P -> child (AMD 2.4): a PresenceEdge founded
    at (2,1) and EXEMPT from sculpting (the tex rules inheritance
    relationships are not sculpted -- no sculpt call site touches this
    counter; it is structural). Created/destroyed ONLY by the journaled
    transactions of merge.py Section 19. provenance is the
    action-provenance tag the fresh-evidence rule reads (AMD 7.2)."""

    parent_id: int
    presence: Any = field(default_factory=lambda: _edges().BetaCount(2.0, 1.0))
    created_tick: int = 0
    created_by: str = "hoist"  # hoist | adoption | fresh_child | bifurcation
    counterpart: Optional[int] = None


@dataclass
class TenureRecord:
    """One retained context tenure (AMD 10.1 / DECISION 23 declared
    default): the R4-DEDUPLICATED channel observations of one committed
    context spell -- one observation per channel per tenure (first
    binding / first resolution) plus at most one further increment per
    type per NEW delta bucket. Never per-scene. Keys use the module
    channel-key convention above; count_rungs maps a "rung:<cid>" base
    to the tenure's maximum observed multiplicity."""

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
    statistic, kept PER GUARDED BOUNDARY, never shared. Multiplier 1x
    is the inherited declared convention. eta() is 0.0 until an
    increment has been observed (the carried Hysteresis convention)."""

    mean_abs_increment: float = 0.0
    n: int = 0

    def eta(self) -> float:
        return self.mean_abs_increment if self.n > 0 else 0.0

    def observe(self, increment: float) -> None:
        self.mean_abs_increment = (
            (self.mean_abs_increment * self.n + abs(increment))
            / (self.n + 1))
        self.n += 1


@dataclass
class OverrideAccumulator:
    """W_over(child, channel) (AMD 4.4): running prequential divergence
    of the child's own observations against the LEAVE-ONE-OUT inherited
    predictive (AMD DECISION 6). OVERRIDE BORN iff W > +eta; RETIRES
    iff, after birth, W < -eta. No novelty price; dead zone only.
    Feeds M_i via NEGATED increments (the caller wires observe() ->
    MembershipAdvantage.observe(-increment) while the channel is
    inherited; after birth the channel stops accruing to M_i but the
    accrued deficit STAYS there -- rule (a))."""

    child_id: int
    channel: str
    w_over: float = 0.0
    born: bool = False
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0

    def observe(self, log_pred_local: float,
                log_pred_inherited: float) -> Optional[str]:
        """One committed observation's increment (AMD 4.4). Returns
        "born" / "retired" on a band crossing, else None. The caller
        executes the corresponding founding replay / retirement."""
        inc = log_pred_local - log_pred_inherited
        self.w_over += inc
        self.eta_acc.observe(inc)
        eta = self.eta_acc.eta()
        if not self.born and self.w_over > eta:
            self.born = True
            return "born"
        if self.born and self.w_over < -eta:
            self.born = False
            return "retired"
        return None


@dataclass
class MembershipAdvantage:
    """M_i (AMD 4.4 / 5.3): the NEGATION of the W_over stream summed
    over the child's inherited channels, override-birth deficits
    retained (running accumulator over the journaled stream -- NEVER a
    recomputation over the current channel set, rule (b)). EVICT to
    ROOT iff M_i < -eta_evict (its own self-measured band); eviction
    takes PRECEDENCE over dissolution while licensed (AMD 5.3)."""

    child_id: int
    m: float = 0.0
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)
    provenance_tick: int = 0

    def observe(self, increment: float) -> None:
        """increment = log pred_inherited - log pred_local (the
        negation of the W_over increment, AMD 4.4)."""
        self.m += increment
        self.eta_acc.observe(increment)

    def evict_licensed(self) -> bool:
        return self.m < -self.eta_acc.eta()


def dissolution_blocked(m_adv: Optional[MembershipAdvantage]) -> bool:
    """AMD 5.3 precedence rule: the dissolution comparison is NOT
    consulted while M_i sits below its band (a child leaving because
    inheritance predicts it badly must not be foldable into that
    structure in the same breath)."""
    return m_adv is not None and m_adv.evict_licensed()


@dataclass
class PlacementStat:
    """P_c (AMD 7.1): per (parent, channel) running pooled-vs-per-child
    marginal difference over the FULL sibling set plus the parent's
    kind-level store. HOIST UP iff P_c > +eta_c; DEVOLVE iff
    P_c < -eta_c; else keep. Reversible edits fire from this record
    statistic per FILL-2 (SM-1(b)); execution via
    merge.apply_channel_hoist / merge.apply_devolve."""

    parent_id: int
    channel: str
    p_c: float = 0.0
    eta_acc: EtaAccumulator = field(default_factory=EtaAccumulator)

    def observe(self, p_c_new: float) -> str:
        """Feed a re-evaluated P_c (event-driven, on channel evidence
        events); returns "hoist" | "devolve" | "keep"."""
        self.eta_acc.observe(p_c_new - self.p_c)
        self.p_c = p_c_new
        eta = self.eta_acc.eta()
        if self.p_c > eta:
            return "hoist"
        if self.p_c < -eta:
            return "devolve"
        return "keep"


# =========================================================================
# Record-basis helpers (AMD 2.4 lazy union / DECISION 21)
# =========================================================================


def _node(ontology: Any, node_id: int, tier: str) -> Any:
    if tier == "concept":
        return ontology.concepts.get(ontology.resolve(node_id))
    return ontology.contexts.get(ontology.resolve_context(node_id))


def _resolve(ontology: Any, node_id: int, tier: str) -> int:
    if tier == "concept":
        return ontology.resolve(node_id)
    return ontology.resolve_context(node_id)


def subtree_ids(ontology: Any, node_id: int, tier: str = "concept"
                ) -> list[int]:
    """node_id plus all live descendants (depth-first, sorted children)."""
    out: list[int] = []
    stack = [_resolve(ontology, node_id, tier)]
    seen: set[int] = set()
    while stack:
        nid = stack.pop()
        if nid in seen:
            continue
        seen.add(nid)
        node = _node(ontology, nid, tier)
        if node is None:
            continue
        out.append(nid)
        for cid in sorted(node.child_ids, reverse=True):
            stack.append(_resolve(ontology, cid, tier))
    return out


def subtree_records(ontology: Any, node_id: int, tier: str = "concept"
                    ) -> list[Any]:
    """The LAZY UNION record basis of a node (AMD 2.4 / DECISION 21):
    its own instance records plus its kind-level store plus every live
    descendant's, read at comparison time -- nothing copied. Concept
    tier returns InstanceRecords sorted (tick, chain_id); context tier
    returns TenureRecords sorted (start_tick, context_id)."""
    recs: list[Any] = []
    for nid in subtree_ids(ontology, node_id, tier):
        node = _node(ontology, nid, tier)
        if node is None:
            continue
        if tier == "concept":
            recs.extend(node.instances)
            recs.extend(node.kind_records)
        else:
            recs.extend(node.tenure_records)
            recs.extend(node.kind_tenures)
    if tier == "concept":
        recs.sort(key=lambda r: (r.tick, r.chain_id))
    else:
        recs.sort(key=lambda r: (r.start_tick, r.context_id))
    return recs


def holds_own(node: Any, channel: str, tier: str = "concept") -> bool:
    """Does this node itself hold live structure on the channel
    (an override or root edge -- NOT inherited)?"""
    if tier == "concept":
        if channel.startswith("f:"):
            return channel[2:] in node.feature_edges
        if channel.startswith("t:"):
            ttype = channel[2:]
            return any(tr.transform_type == ttype
                       for tr in node.transforms.values())
        return False
    if channel.startswith("agg:"):
        return _agg_key(channel) in node.relation_edges
    if channel.startswith("tx:"):
        return False  # transform keys live on concepts; walked there
    if channel.startswith("succ:"):
        return _succ_key(channel) in node.successors
    if channel.startswith("rung:"):
        base = channel.rsplit(":", 1)[0]
        try:
            cid = int(base.split(":", 1)[1])
        except ValueError:
            return False
        j = int(channel.rsplit(":", 1)[1])
        ladder = node.member_ladders.get(cid, [])
        return len(ladder) >= j
    return False


def _agg_key(channel: str) -> tuple:
    """"agg:<ca>|<cb>|<rt>" -> the relation_edges key tuple."""
    ca, cb, rt = channel[4:].split("|", 2)
    return (int(ca), int(cb), rt)


def _succ_key(channel: str) -> tuple:
    """"succ:<action>:<dest>" -> the successors key tuple ("None" ->
    None action)."""
    _tag, act, dest = channel.split(":", 2)
    return (None if act == "None" else act, int(dest))


# =========================================================================
# The Hierarchy: effective-structure resolution (AMD 4.1)
# =========================================================================


class Hierarchy:
    """Effective-structure resolution and hierarchy state (AMD 4.1).

    RESOLUTION ORDER (binding, both tiers): a node's effective edge set
    for scoring/prediction is its OWN edges plus, for every channel it
    does not hold, the NEAREST ancestor's edge on that channel (walk
    parent_link upward; first holder wins; an override SHADOWS the
    parent edge, never adds to it). Transforms walk (C, K) then
    (parent(C), K) ... before the generic fallback ladder (prediction
    rung L4 is this walk). descent_bound caches B_P per AMD 9.1 item 5;
    matching attaches a Background via the public `background`
    attribute -- until one is attached the bound is +inf (descend
    always: trivially admissible, never wrong, only slow)."""

    def __init__(self, ontology: Any) -> None:
        self.ontology = ontology
        self.background: Any = None  # attached by matching (IMPL-4)
        self._bound_cache: dict[int, float] = {}

    # -- ancestry --------------------------------------------------------

    def ancestors(self, node_id: int, tier: str = "concept") -> list[int]:
        """Ancestor chain, nearest first (alias-resolved; cycle-safe)."""
        out: list[int] = []
        seen: set[int] = set()
        node = _node(self.ontology, node_id, tier)
        while node is not None and node.parent_link is not None:
            pid = _resolve(self.ontology, node.parent_link.parent_id, tier)
            if pid in seen:
                break  # defensive: inheritance never cycles
            seen.add(pid)
            out.append(pid)
            node = _node(self.ontology, pid, tier)
        return out

    def is_ancestor(self, a_id: int, b_id: int,
                    tier: str = "concept") -> bool:
        """True iff a is an ancestor of b OR b of a (AMD 3.1: ancestor
        pairs are EXCLUDED from the sameness test; they route to the
        dissolution monitor / placement machinery)."""
        ra = _resolve(self.ontology, a_id, tier)
        rb = _resolve(self.ontology, b_id, tier)
        return ra in self.ancestors(rb, tier) or rb in self.ancestors(ra, tier)

    # -- effective structure ---------------------------------------------

    def effective_edge(self, node_id: int, channel: str,
                       tier: str = "concept"
                       ) -> Optional[tuple[int, Any]]:
        """(holder_id, edge) for the most specific holder, else None.
        channel may be a bare feature type or a "f:"/"agg:" channel
        key."""
        if tier == "concept" and not channel.startswith("f:"):
            channel = "f:" + channel
        nid = _resolve(self.ontology, node_id, tier)
        for hid in [nid] + self.ancestors(nid, tier):
            node = _node(self.ontology, hid, tier)
            if node is None:
                continue
            if tier == "concept":
                edge = node.feature_edges.get(channel[2:])
            else:
                edge = node.relation_edges.get(_agg_key(channel))
            if edge is not None:
                return (hid, edge)
        return None

    def effective_transform(self, concept_id: int, context_id: int,
                            transform_type: str
                            ) -> Optional[tuple[int, Any]]:
        """Walk (C, K), (parent(C), K), ... (AMD 4.1); None -> fallback
        ladder. Within a holder, the strongest rival of the semantic
        type wins (spec 7.1 tie-break: larger a+b, then recency -- the
        merge.py _strongest_transform convention)."""
        from .merge import _strongest_transform
        cid = self.ontology.resolve(concept_id)
        for hid in [cid] + self.ancestors(cid, "concept"):
            node = self.ontology.concepts.get(hid)
            if node is None:
                continue
            best = _strongest_transform(node, context_id, transform_type)
            if best is not None:
                return (hid, best)
        return None

    # -- bound-and-verify descent (AMD 9.1 item 5) -----------------------

    def descent_bound(self, parent_id: int) -> float:
        """B_P: cached admissible bound on the LLR gain of ANY
        descendant over P (AMD 9.1 item 5: "Parent score + B_P >= every
        descendant's score on ANY input"). REM-5(a) rewrite -- two
        wave-1 gaps closed:

        (1) SUBTREE, not direct children: LLR(descendant) - LLR(P)
            telescopes over the path's per-level override deltas (AMD
            4.1 factorization), so B_P = max over children c of
            [gain_cap(P, c) + B_c], recursively; the wave-1 version
            bounded only direct children, which is unsound for the
            prune (skipping P's children skips ALL descendants).
        (2) Both faces per override channel: the present-face cap
            log[(crit/q_f)(St_peak/P0)] with crit <= 1, w_f(G) <= 1,
            St peak <= 0.3989/sigma (beta floor), AND the absent-face
            cap -log(1 - q_f) (O_e = log[1 - w_e(crit - q_f)/(1 -
            q_f)] <= -log(1 - q_f) at crit = 0, w_e = 1); the wave-1
            version ignored the absent face. q_f is read LIVE (this
            build's background is the undecayed lazy-differencing
            E1(i) form, so the AMD retention-floor constant 1/(1 +
            n_max) does not bound it; ledgered under FILL-23's
            amendment), as is the parent-holder displacement term
            -log(1 - w_p). Live reads are sound because the cache is
            valid only within one tick's scan phase: the learner calls
            reset_descent_cache() at the top of every tick, and all
            background sculpts / edge provenance updates happen in the
            tick phases AFTER the scans (tick steps 1 and 5+ vs steps
            3-4). invalidate_descent_bound stays as a belt for
            structural edits.

        With no Background attached returns +inf (always descend:
        trivially admissible, never wrong, only slow)."""
        return self._subtree_bound(self.ontology.resolve(parent_id),
                                   set())

    def _subtree_bound(self, pid: int, on_path: set) -> float:
        if pid in self._bound_cache:
            return self._bound_cache[pid]
        if self.background is None:
            return float("inf")
        parent = self.ontology.concepts.get(pid)
        if parent is None or not parent.child_ids or pid in on_path:
            self._bound_cache[pid] = 0.0
            return 0.0
        on_path = on_path | {pid}
        best = 0.0
        for cid in parent.child_ids:
            rid = self.ontology.resolve(cid)
            child = self.ontology.concepts.get(rid)
            if child is None or rid == pid:
                continue
            gain = 0.0
            # Override channels = the child's own ACTIVE edges (the AMD
            # 4.1 delta spans exactly these; w_e >= 1/2 per FILL-22 --
            # an edge crossing the boundary mid-tick cannot stale the
            # cache: provenance updates run after the scan phase).
            for ftype, edge in child.feature_edges.items():
                if edge.w_e < 0.5:
                    continue
                try:
                    sigma = self.background.sigma_f(ftype)
                    log_p0 = self.background.log_p0(ftype)
                except KeyError:
                    continue  # unregistered type: never scored either
                q_f = self.background.q_f(ftype)
                present_cap = (math.log(0.3989 / sigma) - log_p0
                               - math.log(q_f))
                absent_cap = -math.log(max(1.0 - q_f, 1e-12))
                cap = max(0.0, present_cap, absent_cap)
                # Parent-held channel: the child's override additionally
                # displaces the holder's term, which is bounded below by
                # log(1 - w_p) on both faces (present_gain >= log(1 -
                # w_e); O_e >= log(1 - w_e) at crit = 1).
                peff = self.effective_edge(pid, ftype)
                if peff is not None and peff[0] != child.concept_id:
                    w_p = min(getattr(peff[1], "w_e", 0.5), 1.0 - 1e-9)
                    cap += -math.log(1.0 - w_p)
                gain += cap
            best = max(best, gain + self._subtree_bound(rid, on_path))
        self._bound_cache[pid] = best
        return best

    def reset_descent_cache(self) -> None:
        """Called by the learner at the top of every tick (before the
        scan phase): bounds are recomputed lazily from live q_f / w_e
        state, which is frozen for the duration of the scan phase (all
        sculpts run in later tick phases)."""
        self._bound_cache.clear()

    def invalidate_descent_bound(self, parent_id: int) -> None:
        """Call on override birth/retirement under this parent. The
        subtree bound folds children's bounds into every ancestor, so
        the ancestor chain is invalidated too."""
        pid = self.ontology.resolve(parent_id)
        self._bound_cache.pop(pid, None)
        for aid in self.ancestors(pid):
            self._bound_cache.pop(aid, None)

    # -- sculpt routing (AMD 4.3 / 8, exactly-once) ----------------------

    def sculpt_target(self, node_id: int, channel: str,
                      tier: str = "concept") -> int:
        """Where a committed observation lands (AMD 4.3): the most
        specific EXISTING edge holder for this channel -- own override,
        else nearest ancestor holder, else node_id itself (birth-table
        acquisition at the committed node). Exactly-once (AMD 8)."""
        eff = self.effective_edge(node_id, channel, tier)
        if eff is not None:
            return eff[0]
        return _resolve(self.ontology, node_id, tier)


# =========================================================================
# Placement statistic P_c (AMD 7.1)
# =========================================================================


def placement_statistic(parent_id: int, channel: str, ontology: Any,
                        background: Any, tier: str = "concept") -> float:
    """P_c = ml_pool(c over all children's records + P's kind store)
    - ml_sep(c child-by-child; P's kind records their own chain).
    Non-holders price absences through their own Beta chains (the hair
    configuration, AMD 7.1): a child's records without the channel are
    absence observations on its own chain, near-free; under pooling the
    same absences score against the pooled presence posterior."""
    mg = _merge()
    parent = _node(ontology, parent_id, tier)
    if parent is None or not parent.child_ids:
        return 0.0
    sides: list[list[Any]] = []
    for cid in sorted(parent.child_ids):
        sides.append(subtree_records(ontology, cid, tier))
    kind = list(parent.kind_records if tier == "concept"
                else parent.kind_tenures)
    pooled: list[Any] = []
    for side in sides:
        pooled.extend(side)
    pooled.extend(kind)
    ml_pool = mg.ml_record_channel(pooled, channel, background, tier)
    ml_sep = sum(mg.ml_record_channel(side, channel, background, tier)
                 for side in sides)
    ml_sep += mg.ml_record_channel(kind, channel, background, tier)
    return ml_pool - ml_sep


# =========================================================================
# Leave-one-out inherited predictive (AMD 4.4 / DECISION 6)
# =========================================================================


def leave_one_out_ng(ancestor_ng: Any, child_n: float, child_sum: float,
                     child_ss: float, sigma_f: float) -> Any:
    """The ancestor edge's NG posterior with the tested child's own
    contributions removed, by sufficient-statistic inversion (the
    merge.py _fresh_ng inversion run in reverse). EXACT when no decay
    event interleaves the subtraction; with interleaved decay this is
    an approximation of DECISION 6's journal-order replay -- recorded
    as MOD-2 in the modification ledger."""
    ed = _edges()
    if ancestor_ng is None or child_n <= 0.0:
        return ancestor_ng
    n_rest = ancestor_ng.kappa - child_n
    if n_rest <= 0.0:
        return None  # the child IS the whole chain: no null remains
    sum_rest = ancestor_ng.kappa * ancestor_ng.mu - child_sum
    mu_rest = sum_rest / n_rest
    xbar_child = child_sum / child_n
    corr = n_rest * child_n / (n_rest + child_n) * (xbar_child - mu_rest) ** 2
    beta0 = sigma_f * sigma_f
    ss_rest = max(0.0, 2.0 * (ancestor_ng.beta - beta0) - child_ss - corr)
    alpha = 0.5 + 0.5 * n_rest
    return ed.NGSummary(mu=mu_rest, kappa=n_rest, alpha=alpha,
                        beta=max(beta0 + 0.5 * ss_rest, alpha * beta0))


# =========================================================================
# The atomic re-accounting transaction (AMD 7.3 / 10.7; DECISION 13)
# =========================================================================

# The normative checklist. Executors mark each item they cover (or
# mark_na with a reason); the invariant probe and the self-test read
# the marks. Items 1-8 are AMD 7.3; 9-13 are AMD 10.7 (context tier).
REACCOUNT_ITEMS: tuple[str, ...] = (
    "1:retrieval_index", "2:transform_keys", "3:context_references",
    "4:attendance_ledger", "5:journal_inverse", "6:monitor_nulls",
    "7:decay_clocks", "8:hysteresis_provenance",
    "9:timeline_aliases", "10:successor_rekey", "11:context_slot_keys",
    "12:index_postings", "13:localized_masses_valence",
)


class StructureTransaction:
    """ONE atomic structural edit (hoist, devolve, adoption, eviction,
    dissolution, override birth/retirement) with its exact inverse and
    the AMD 7.3 checklist marks. Every mutation the executor performs
    registers an undo closure; rollback() runs them in reverse order
    and MUST restore the pre-transaction state exactly (item 5:
    rollback is provably live -- the merge.py self-test exercises it
    against a full ontology dump).

    Item 6 (monitor nulls) and SM-14 (monitor state follows aliases)
    are completed by the CALLER invoking PairMonitorPool.
    on_structure_moved after the executor returns (monitors live in
    IMPL-3's modules; the executor cannot reach them) -- executors mark
    the item "deferred-to-caller" via mark_na."""

    def __init__(self, kind: str, tick: int) -> None:
        self.kind = kind
        self.tick = tick
        self.checklist: dict[str, str] = {}
        self._undo: list[Callable[[], None]] = []
        self.rolled_back = False

    def add_undo(self, fn: Callable[[], None]) -> None:
        self._undo.append(fn)

    def mark(self, item: str, note: str = "done") -> None:
        self.checklist[item] = note

    def mark_na(self, item: str, reason: str) -> None:
        self.checklist[item] = "n/a: " + reason

    def missing(self) -> list[str]:
        return [it for it in REACCOUNT_ITEMS if it not in self.checklist]

    def snapshot_ledger(self, ledger: Any) -> None:
        """Item 4 support: exact ledger inverse by state snapshot (an
        exact inverse; the forward edit stays the executor's)."""
        state = _ledger_state(ledger)

        def restore() -> None:
            _ledger_restore(ledger, state)

        self.add_undo(restore)

    def rollback(self) -> None:
        for fn in reversed(self._undo):
            fn()
        self._undo.clear()
        self.rolled_back = True


def _ledger_state(ledger: Any) -> tuple:
    return (copy.deepcopy(ledger._structures),
            copy.deepcopy(ledger._contexts),
            copy.deepcopy(getattr(ledger, "_parents", {})),
            ledger._n_raw, ledger._n_stamp,
            ledger._n1_raw, ledger._n1_stamp,
            ledger.clock.events)


def _ledger_restore(ledger: Any, state: tuple) -> None:
    (ledger._structures, ledger._contexts, parents,
     ledger._n_raw, ledger._n_stamp,
     ledger._n1_raw, ledger._n1_stamp, events) = state
    if hasattr(ledger, "_parents"):
        ledger._parents = parents
    ledger.clock.events = events
    ledger._z_dirty = True


def flat_recompute_probe(ontology: Any, background: Any,
                         pairs: list[tuple[int, int]],
                         states: dict, valence: float, v0: float,
                         tier: str = "concept") -> list[str]:
    """The AMD DECISION 13 invariant probe (KPI K11): recompute each
    pair's three-way scores FLAT from the record stores and compare
    against the incrementally cached ChannelMarginals. Returns
    human-readable mismatch lines (empty = clean). Debug builds only;
    never on a decision path."""
    mg = _merge()
    out: list[str] = []
    for (a_id, b_id) in pairs:
        key = (tier, min(a_id, b_id), max(a_id, b_id))
        st = states.get(key)
        if st is None:
            continue
        fresh = mg.PairComparisonState(a_id=min(a_id, b_id),
                                       b_id=max(a_id, b_id), tier=tier)
        res = mg.three_way_comparison(a_id, b_id, ontology, background,
                                      fresh, valence, v0, tier)
        for cm in res.channels:
            cached = st.channels.get(cm.channel)
            if cached is None:
                out.append("missing cached channel %s for pair %s"
                           % (cm.channel, key))
                continue
            if (abs(cached.ml_sep - cm.ml_sep) > 1e-9
                    or abs(cached.ml_pool - cm.ml_pool) > 1e-9):
                out.append("drift on %s %s: cached (%.9f, %.9f) flat "
                           "(%.9f, %.9f)"
                           % (key, cm.channel, cached.ml_sep,
                              cached.ml_pool, cm.ml_sep, cm.ml_pool))
    return out


# =========================================================================
# Encounter-close arbitration (AMD 5.2; FILL-1 boundary; FILL-7 scoping)
# =========================================================================


def _record_of_track(ontology: Any, track: Any, parent_id: int
                     ) -> list[Any]:
    """The encounter's record: retained instances of this chain in the
    parent's subtree union, else the track's last observation."""
    recs = [r for r in subtree_records(ontology, parent_id, "concept")
            if r.chain_id == track.chain_id]
    if recs:
        return recs
    from .graph import InstanceRecord
    return [InstanceRecord(tick=track.last_tick_seen,
                           chain_id=track.chain_id,
                           features=dict(track.last_features))]


def _override_margin(ontology: Any, hierarchy: Hierarchy, child: Any,
                     parent_id: int, recs: list[Any],
                     background: Any) -> float:
    """sum over the child's override channels of [term_child -
    term_parent] over the record (AMD 4.1 factorization restricted to
    the child's own channels; term_parent = 0 when no ancestor holds
    the channel)."""
    ed = _edges()
    margin = 0.0
    for rec in recs:
        for ftype, edge in child.feature_edges.items():
            present, val = rec.features.get(ftype, (False, None))
            try:
                q_f = background.q_f(ftype)
                log_p0 = background.log_p0(ftype)
                sigma = background.sigma_f(ftype)
            except KeyError:
                continue
            if present:
                t_child = ed.present_gain(edge, val, q_f, log_p0, sigma)
            else:
                t_child = ed.absent_term(edge, q_f)
            eff = hierarchy.effective_edge(parent_id, ftype)
            if eff is None:
                t_parent = 0.0
            elif present:
                t_parent = ed.present_gain(eff[1], val, q_f, log_p0, sigma)
            else:
                t_parent = ed.absent_term(eff[1], q_f)
            margin += t_child - t_parent
    return margin


def arbitrate_encounter(track: Any, parent_id: int, shadow_llr: float,
                        ontology: Any, background: Any,
                        journal: Any, tick: int) -> EncounterVerdict:
    """AMD 5.2 encounter-close arbitration: compare (i) each existing
    child of P on override terms + track continuity, (ii) P itself,
    (iii) fresh child of P at log p_new_P + shadow(record). Scored on
    likelihood + override terms ONLY (FILL-7: no attendance priors
    inside the family; the K6 misroute detector watches the accepted
    trap). shadow_llr is the caller-computed prequential shadow gain
    over the record, valence term included by the caller where wanted.
    TIES NEVER WRITE INTO A CHILD (rule 3): a non-positive best child
    margin commits at P. VERDICT ONLY: journal commit under the winner
    and fresh-child founding are executed by the tick loop (IMPL-4)
    through acquisition/founding, so this function mutates nothing."""
    hierarchy = Hierarchy(ontology)
    pid = ontology.resolve(parent_id)
    parent = ontology.concepts[pid]
    recs = _record_of_track(ontology, track, pid)

    s_parent = 0.0  # baseline: LLR(P) cancels from every candidate
    best_child: Optional[int] = None
    best_margin = 0.0
    for cid in sorted(parent.child_ids):
        child = ontology.concepts.get(ontology.resolve(cid))
        if child is None:
            continue
        margin = _override_margin(ontology, hierarchy, child, pid, recs,
                                  background)
        if ontology.resolve(track.concept_id) == ontology.resolve(cid):
            pass  # track continuity breaks ties only (below)
        if margin > best_margin or (
                margin == best_margin and best_child is not None
                and ontology.resolve(track.concept_id)
                == ontology.resolve(cid)):
            best_margin = margin
            best_child = ontology.resolve(cid)
    p_new_p = ontology.concept_ledger.p_new_under(pid)
    s_fresh = math.log(p_new_p) + shadow_llr

    if best_child is not None and best_margin > 0.0 \
            and best_margin >= s_fresh:
        return EncounterVerdict(winner_kind="child", winner_id=best_child,
                                s_winner=best_margin, s_parent=s_parent,
                                s_fresh_child=s_fresh)
    if s_fresh > max(s_parent, best_margin):
        return EncounterVerdict(winner_kind="fresh_child", winner_id=None,
                                s_winner=s_fresh, s_parent=s_parent,
                                s_fresh_child=s_fresh)
    return EncounterVerdict(winner_kind="parent", winner_id=pid,
                            s_winner=s_parent, s_parent=s_parent,
                            s_fresh_child=s_fresh)


# =========================================================================
# Self-test (small; the worked-numbers battery is merge.py __main__)
# =========================================================================


def _selftest() -> int:
    from . import edges as ed
    from .graph import Concept, InstanceRecord, Ontology

    failures = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal failures
        tag = "ok" if cond else "FAIL"
        if not cond:
            failures += 1
        print("  [%s] %s%s" % (tag, name,
                               (" -- " + detail) if detail else ""))

    print("hierarchy.py self-test")

    # EtaAccumulator: eta = running mean |increment|; 0 before evidence.
    eta = EtaAccumulator()
    check("eta empty = 0", eta.eta() == 0.0)
    eta.observe(2.0)
    eta.observe(-1.0)
    check("eta mean-abs", abs(eta.eta() - 1.5) < 1e-12,
          "eta=%.3f" % eta.eta())

    # OverrideAccumulator band crossings (AMD 4.4).
    ov = OverrideAccumulator(child_id=1, channel="f:hue")
    ev1 = ov.observe(1.0, 0.0)   # first inc 1.0; eta=1.0; w=1.0 not > eta
    ev2 = ov.observe(1.5, 0.0)   # w=2.5 > eta=1.25 -> born
    check("override born on band crossing", ev1 is None and ev2 == "born",
          "w=%.2f eta=%.2f" % (ov.w_over, ov.eta_acc.eta()))

    # MembershipAdvantage precedence (AMD 5.3).
    mi = MembershipAdvantage(child_id=1)
    mi.observe(-1.0)
    mi.observe(-2.0)
    check("misfit evict licensed", mi.evict_licensed(),
          "M=%.2f eta=%.2f" % (mi.m, mi.eta_acc.eta()))
    check("dissolution blocked while licensed", dissolution_blocked(mi))

    # Effective structure walk (AMD 4.1).
    ont = Ontology()
    p = Concept(concept_id=ont.new_concept_id())
    a = Concept(concept_id=ont.new_concept_id())
    b = Concept(concept_id=ont.new_concept_id())
    ont.concepts = {p.concept_id: p, a.concept_id: a, b.concept_id: b}
    p.child_ids = [a.concept_id, b.concept_id]
    a.parent_link = InheritanceLink(parent_id=p.concept_id)
    b.parent_link = InheritanceLink(parent_id=p.concept_id)
    p.feature_edges["hue"] = ed.ValueEdge(
        presence=ed.BetaCount(5.0, 1.0),
        ng=ed.NGSummary.birth(0.5, 0.1), w_e=0.8)
    a.feature_edges["hue"] = ed.ValueEdge(
        presence=ed.BetaCount(3.0, 1.0),
        ng=ed.NGSummary.birth(0.9, 0.1), w_e=0.8)
    hy = Hierarchy(ont)
    check("inheritance link founded (2,1)",
          a.parent_link.presence.a == 2.0
          and a.parent_link.presence.b == 1.0)
    check("override shadows parent",
          hy.effective_edge(a.concept_id, "hue")[0] == a.concept_id)
    check("non-holder inherits nearest ancestor",
          hy.effective_edge(b.concept_id, "hue")[0] == p.concept_id)
    check("unknown channel resolves None",
          hy.effective_edge(b.concept_id, "size") is None)
    check("ancestors walk", hy.ancestors(a.concept_id) == [p.concept_id])
    check("ancestor pair detected",
          hy.is_ancestor(a.concept_id, p.concept_id))
    check("sculpt target: override at child",
          hy.sculpt_target(a.concept_id, "hue") == a.concept_id)
    check("sculpt target: inherited at parent",
          hy.sculpt_target(b.concept_id, "hue") == p.concept_id)
    check("sculpt target: unheld births at committed node",
          hy.sculpt_target(b.concept_id, "size") == b.concept_id)
    check("descent bound is +inf without background",
          hy.descent_bound(p.concept_id) == float("inf"))

    # REM-5(a): with a Background attached the bound is finite and
    # ADMISSIBLE -- it dominates the child's actual LLR gain over the
    # parent on a probe token (the AMD 9.1 item 5 soundness claim),
    # and the subtree form dominates a grandchild's total path gain.
    from .background import Background
    from .interfaces import ExtractorSpec
    bgx = Background([ExtractorSpec("hue", 0.0, 1.0, 0.1),
                      ExtractorSpec("tex", 0.0, 1.0, 0.1)], [])
    for _ in range(10):
        bgx.sculpt_token(["hue", "tex"])
    hy.reset_descent_cache()
    hy.background = bgx
    b_p = hy.descent_bound(p.concept_id)
    check("descent bound finite with background", b_p < float("inf"))
    feats = {"hue": (True, 0.9), "tex": (False, None)}
    w1 = {"hue": 1.0, "tex": 1.0}
    from .matching import Matcher
    mx = Matcher(ont, bgx)
    gain = (mx.effective_llr(a.concept_id, feats, w1)
            - mx.effective_llr(p.concept_id, feats, w1))
    check("descent bound dominates actual child gain",
          b_p >= gain, "B_P=%.3f gain=%.3f" % (b_p, gain))
    g = Concept(concept_id=ont.new_concept_id())
    ont.concepts[g.concept_id] = g
    a.child_ids = [g.concept_id]
    g.parent_link = InheritanceLink(parent_id=a.concept_id)
    g.feature_edges["tex"] = ed.ValueEdge(
        presence=ed.BetaCount(6.0, 1.0),
        ng=ed.NGSummary.birth(0.2, 0.1), w_e=0.9)
    hy.reset_descent_cache()
    b_p2 = hy.descent_bound(p.concept_id)
    gain_g = (mx.effective_llr(g.concept_id, feats, w1)
              - mx.effective_llr(p.concept_id, feats, w1))
    check("subtree bound dominates grandchild path gain",
          b_p2 >= gain_g and b_p2 >= b_p,
          "B_P=%.3f grandchild gain=%.3f" % (b_p2, gain_g))

    # Transaction rollback liveness (AMD 7.3 item 5).
    txn = StructureTransaction("test", 0)
    box = {"x": 1}
    txn.add_undo(lambda: box.__setitem__("x", 1))
    box["x"] = 2
    txn.rollback()
    check("rollback exercised", box["x"] == 1 and txn.rolled_back)
    check("checklist reports missing items",
          len(txn.missing()) == len(REACCOUNT_ITEMS))

    # Leave-one-out inversion (MOD-2): removing the only chain -> None;
    # removing half the data recovers the other half's posterior.
    sigma = 0.5
    nga = ed.NGSummary.birth(1.0, sigma)
    nga.update(2.0, sigma)
    loo = leave_one_out_ng(nga, 2.0, 3.0, 0.0, sigma)
    check("leave-one-out of the whole chain is None", loo is None)
    ngb = ed.NGSummary.birth(1.0, sigma)
    ngb.update(2.0, sigma)
    ngb.update(4.0, sigma)
    ngb.update(6.0, sigma)
    loo2 = leave_one_out_ng(ngb, 2.0, 10.0, 2.0, sigma)  # remove {4, 6}
    check("leave-one-out recovers remaining mean",
          loo2 is not None and abs(loo2.mu - 1.5) < 1e-9
          and abs(loo2.kappa - 2.0) < 1e-9,
          "mu=%.3f kappa=%.1f" % (loo2.mu, loo2.kappa))

    print("hierarchy.py self-test: %d failure(s)" % failures)
    return failures


if __name__ == "__main__":
    import sys
    sys.exit(1 if _selftest() else 0)
