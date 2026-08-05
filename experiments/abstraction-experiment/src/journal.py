"""The per-episode journal (spec E7, 6.1, 8.1; arch journal.py; IC-1).

Dumb container + accessors, no decision logic. The design follows spec E7
as implemented in this experiment (arch journal.py):

  - Sculpts are applied LIVE by their owners (edges are updated in place;
    the update methods return the pre-update state, spec E7). The journal
    records each update's (pre, post) snapshots so that
      (a) prediction reads live structure WITH every overlay for free
          (spec E7 overlay visibility rule);
      (b) monitors mask ALL uncommitted overlays -- whoever created them
          (spec 6.1 committed-state masking) -- via committed_view, which
          returns each touched edge's EARLIEST journaled pre-state, i.e.
          its last committed state;
      (c) reassign/bifurcate roll back exactly (rollback_chain), and
          episode commit applies terminal-wealth gating (commit_episode).

  - COMMIT therefore means: forget the overlays (the live state becomes
    the committed state). ROLLBACK means: restore pre-states.

Edge-entry conventions (documented here because the binding signature
record_edge(chain_id, structure_id, edge_key, pre_state, observed) leaves
them open; see implementation-choices.md, journal.py entry):

  edge_key is either
    (a) the mutated state object itself (BetaCount, NGSummary, or a
        ValueEdge for provenance-weight updates), or
    (b) a tuple whose LAST element is that object and whose leading
        elements form a hashable descriptor (e.g. ("feature", "hue")).
  pre_state discriminates the update kind mechanically:
    2-tuple  -> Beta presence counts (a, b)
    4-tuple  -> NG summary (mu, kappa, alpha, beta)
    float    -> provenance weight w_e (odds update, spec 8.1)
  observed is the observed datum (value, presence bool, ...), retained
  for audit; restoration never needs it.

Restoration is exact when a rolled-back entry is the most recent update
on its edge (pre-state restore). When updates from different chains
interleave on ONE edge within one episode, Beta counts and w_e odds are
still inverted exactly (count deltas and odds factors commute); the NG
mu/beta components are inverted by delta subtraction, a first-order
approximation counted in self.approx_ng_rollbacks (see
implementation-choices.md).

ASCII only. Python 3.10. Imports nothing but the stdlib.
"""

from __future__ import annotations

from typing import Any, Optional


def _split_edge_key(edge_key: Any) -> tuple[Any, Any]:
    """Return (hashable descriptor key, target object) per the module
    convention above."""
    if isinstance(edge_key, tuple) and len(edge_key) >= 2 \
            and _is_state_object(edge_key[-1]):
        head = edge_key[:-1]
        key = head[0] if len(head) == 1 else head
        return key, edge_key[-1]
    if _is_state_object(edge_key):
        return ("obj", id(edge_key)), edge_key
    return edge_key, None


def _is_state_object(obj: Any) -> bool:
    return hasattr(obj, "rollback") or hasattr(obj, "w_e")


def _entry_kind(pre_state: Any) -> str:
    if isinstance(pre_state, tuple) and len(pre_state) == 2:
        return "beta"
    if isinstance(pre_state, tuple) and len(pre_state) == 4:
        return "ng"
    if isinstance(pre_state, float):
        return "w_e"
    return "raw"


def _snapshot(target: Any, kind: str) -> Any:
    if target is None:
        return None
    if kind == "beta":
        return (target.a, target.b)
    if kind == "ng":
        return (target.mu, target.kappa, target.alpha, target.beta)
    if kind == "w_e":
        return target.w_e
    return None


class Journal:
    """Per (chain, structure) overlays of all generality updates during
    an encounter (spec E7); committed at episode close (context switch,
    IC-1) under the final interpretation; exactly invertible for
    reassign/bifurcate. Overlay visibility (spec E7): prediction reads
    live structure WITH overlays; monitors read committed (pre-overlay)
    state via committed_view."""

    def __init__(self) -> None:
        # Chronological list of edge entries (dicts; see record_edge).
        self._entries: list[dict[str, Any]] = []
        # Journaled attendance-ledger events (spec E4): applied to the
        # ledger by the caller at episode commit via pending_ledger_events.
        self._ledger_events: list[tuple[int, int, Optional[int]]] = []
        # Created-structure tags (spec E7): (chain_id, structure_id).
        self._created: list[tuple[int, int]] = []
        # Per-chain shadow-vs-null signs (spec E7, 6.3 commit gating).
        self._shadow_signs: dict[int, list[int]] = {}
        # Diagnostics (see module docstring).
        self.approx_ng_rollbacks: int = 0
        # REM-5(b) committed-view index (wave-1 D-4 base-scan
        # regression): committed_view was a linear scan over ALL
        # journal entries per call, and it is called once per bound
        # token per tick (monitor feeds) and once per live concept at
        # every chain start (FrozenContextView) -- measured 56% of
        # wall time on the OW b-flat profile (runs/rem5-profile-ow-
        # bflat-t2000-s1). The index maintains exactly the quantities
        # committed_view derives -- earliest pre-state per (structure,
        # key) ("first pre wins", chronological) and the created-
        # structure set -- incrementally on record_edge/record_created
        # (setdefault = first wins). Entry REMOVAL (_drop_chain,
        # rollback_chain_keys) can promote a later entry to earliest,
        # so removals mark the index dirty and the next read rebuilds
        # it from _entries in chronological order: value-identical to
        # the scan by construction, pure performance.
        self._pre_index: dict[int, dict[Any, Any]] = {}
        self._created_set: set[int] = set()
        self._index_dirty: bool = False

    # -- recording (dumb appends) ----------------------------------------

    def record_edge(self, chain_id: int, structure_id: int, edge_key: Any,
                    pre_state: Any, observed: Any) -> None:
        key, target = _split_edge_key(edge_key)
        kind = _entry_kind(pre_state)
        self._entries.append({
            "chain": chain_id,
            "structure": structure_id,
            "key": key,
            "target": target,
            "kind": kind,
            "pre": pre_state,
            "post": _snapshot(target, kind),
            "observed": observed,
        })
        if not self._index_dirty:
            self._pre_index.setdefault(structure_id, {}).setdefault(
                key, pre_state)

    def record_ledger_event(self, chain_id: int, structure_id: int,
                            context_id: Optional[int]) -> None:
        self._ledger_events.append((chain_id, structure_id, context_id))

    def record_created(self, chain_id: int, structure_id: int) -> None:
        self._created.append((chain_id, structure_id))
        if not self._index_dirty:
            self._created_set.add(structure_id)

    def _rebuild_index(self) -> None:
        """Rebuild the committed-view index from _entries/_created in
        chronological order (first pre wins) after entry removal."""
        self._pre_index = {}
        for entry in self._entries:
            self._pre_index.setdefault(entry["structure"], {}).setdefault(
                entry["key"], entry["pre"])
        self._created_set = {sid for _, sid in self._created}
        self._index_dirty = False

    def record_shadow_sign(self, chain_id: int, sign: int) -> None:
        """Per-event shadow-vs-null sign, consumed by terminal-wealth
        commit gating (spec E7, 6.3)."""
        self._shadow_signs.setdefault(chain_id, []).append(sign)

    # -- accessors ---------------------------------------------------------

    def committed_view(self, structure_id: int) -> Any:
        """Accessor giving monitors the pre-overlay (committed) state
        (spec 6.1 masking: ALL uncommitted overlays are masked, whichever
        chain created them).

        Returns {"created": bool, "pre": {edge descriptor key -> earliest
        journaled pre-state}}. created=True means the structure was born
        this episode and has NO committed state at all. Keys absent from
        "pre" were untouched this episode: their live state IS committed.
        """
        if self._index_dirty:
            self._rebuild_index()
        # Copy: callers treat the mapping as their own snapshot; the
        # index itself keeps accumulating entries after this call.
        pre = dict(self._pre_index.get(structure_id, {}))
        return {"created": structure_id in self._created_set, "pre": pre}

    def pending_ledger_events(
            self, chain_id: Optional[int] = None
    ) -> list[tuple[int, int, Optional[int]]]:
        """Journaled attendance events awaiting episode commit (spec E4).
        The caller applies them to the AttendanceLedger at commit; this
        accessor is the hand-over channel (recorded implementation
        choice: the contract's commit_episode -> None leaves no return
        path, and the journal holds no ledger handle)."""
        if chain_id is None:
            return list(self._ledger_events)
        return [ev for ev in self._ledger_events if ev[0] == chain_id]

    def created_structures(self, chain_id: Optional[int] = None) -> list[int]:
        """Created-structure tags (spec E7); consulted by re-arbitration
        cleanup (the journal cannot delete ontology nodes itself)."""
        if chain_id is None:
            return [sid for _, sid in self._created]
        return [sid for cid, sid in self._created if cid == chain_id]

    def shadow_signs(self, chain_id: int) -> list[int]:
        return list(self._shadow_signs.get(chain_id, []))

    def created_edge_keys(self, chain_id: int, structure_id: int) -> list:
        """Descriptor keys of edge-level structures this chain FOUNDED on
        structure_id (creation entries carry pre_state None -- 'rollback =
        delete', acquisition.py convention). _restore_entry cannot delete
        dict entries (it holds no container handle) and rollback_chain
        drops the entries, so the re-arbitration caller captures these
        keys BEFORE rolling back and deletes the founded structures
        itself (BUG-10 completion, round 4; R4-F2 entries)."""
        return [e["key"] for e in self._entries
                if e["chain"] == chain_id
                and e["structure"] == structure_id
                and e["pre"] is None]

    # -- restoration (mechanical inversion, no decisions) ------------------

    def _restore_entry(self, entry: dict[str, Any]) -> None:
        target = entry["target"]
        if target is None:
            return
        kind = entry["kind"]
        pre = entry["pre"]
        post = entry["post"]
        current = _snapshot(target, kind)
        if current == post:
            # This entry is the most recent update on the edge: exact
            # pre-state restore.
            if kind == "beta":
                target.a, target.b = pre
            elif kind == "ng":
                target.mu, target.kappa, target.alpha, target.beta = pre
            elif kind == "w_e":
                target.w_e = pre
            return
        # Interleaved with a later surviving update on the same edge --
        # OR followed by unjournaled lazy decay (spec 8.2 decay-on-touch
        # is not a journaled sculpt), which also moves current off post.
        if kind == "beta":
            target.a -= post[0] - pre[0]  # count deltas commute: exact
            target.b -= post[1] - pre[1]
            # Innate floor (spec 1.1: counts include Beta(1,1), b >= 1
            # always): delta inversion after interleaved decay can
            # otherwise cross the floor (IC-F1-17, round 3).
            target.a = max(target.a, 1.0)
            target.b = max(target.b, 1.0)
        elif kind == "w_e":
            # Odds updates are multiplicative: divide out this entry's
            # factor (exact), guarding degenerate endpoints.
            if 0.0 < pre < 1.0 and 0.0 < post < 1.0 \
                    and 0.0 < target.w_e < 1.0:
                factor = (post / (1.0 - post)) / (pre / (1.0 - pre))
                odds = (target.w_e / (1.0 - target.w_e)) / factor
                target.w_e = odds / (1.0 + odds)
            else:
                target.w_e = pre
        elif kind == "ng":
            # kappa/alpha deltas commute (exact); mu/beta by delta
            # subtraction (first-order approximation; counted).
            target.mu -= post[0] - pre[0]
            target.kappa -= post[1] - pre[1]
            target.alpha -= post[2] - pre[2]
            target.beta -= post[3] - pre[3]
            # Manifold floors (spec 8.2/ledger: kappa, alpha never below
            # the one-datum posterior; beta strictly positive) guard the
            # same decay interaction as the beta branch (IC-F1-17).
            target.kappa = max(target.kappa, 1.0)
            target.alpha = max(target.alpha, 1.0)
            target.beta = max(target.beta, 1e-12)
            self.approx_ng_rollbacks += 1

    def _drop_chain(self, chain_id: int,
                    structure_id: Optional[int] = None) -> None:
        def keep_entry(e: dict[str, Any]) -> bool:
            if e["chain"] != chain_id:
                return True
            return structure_id is not None and e["structure"] != structure_id

        self._entries = [e for e in self._entries if keep_entry(e)]
        self._index_dirty = True  # removal can promote a later pre
        self._ledger_events = [
            ev for ev in self._ledger_events
            if ev[0] != chain_id
            or (structure_id is not None and ev[1] != structure_id)]
        self._created = [
            t for t in self._created
            if t[0] != chain_id
            or (structure_id is not None and t[1] != structure_id)]
        if structure_id is None:
            self._shadow_signs.pop(chain_id, None)

    # -- contract mutations ------------------------------------------------

    def rollback_chain(self, chain_id: int,
                       structure_id: Optional[int] = None) -> None:
        """Exact conjugate rollback for reassign/bifurcate (spec E7):
        restore this chain's journaled generality updates (optionally
        only those on structure_id) in reverse chronological order and
        drop its entries. Deleting structures the chain created is the
        caller's duty (see created_structures)."""
        selected = [
            e for e in self._entries
            if e["chain"] == chain_id
            and (structure_id is None or e["structure"] == structure_id)]
        for entry in reversed(selected):
            self._restore_entry(entry)
        self._drop_chain(chain_id, structure_id)

    def rollback_chain_keys(self, chain_id: int, structure_id: int,
                            keys: list) -> None:
        """Selective inversion (spec 6.3 terminal-wealth gating at
        CHANNEL granularity, round 3 F1-A): restore and drop this
        chain's entries on structure_id whose descriptor key is in
        keys, in reverse chronological order. Used to keep VALUE sculpts
        instance-only on exactly the channels where the shadow
        out-predicted the frozen null, while presence/absence counts
        commit normally."""
        keyset = set(keys)
        selected = [e for e in self._entries
                    if e["chain"] == chain_id
                    and e["structure"] == structure_id
                    and e["key"] in keyset]
        for entry in reversed(selected):
            self._restore_entry(entry)
        drop = set(map(id, selected))
        self._entries = [e for e in self._entries if id(e) not in drop]
        self._index_dirty = True  # removal can promote a later pre

    def commit_episode(self, gating: dict[int, bool]) -> None:
        """Commit all overlays under final interpretations (spec E7, 9).
        gating maps chain_id -> (W_end > 0): a gated chain's generality
        updates are rolled back (instance-only commit, spec 6.3); the
        contract's per-chain bool forces whole-chain granularity here --
        callers wanting the spec's shadow-favored-channel granularity
        roll back selectively via rollback_chain first (recorded
        implementation choice). Ungated overlays become committed state
        by forgetting their journal entries (updates are already live)."""
        for chain_id, gated in gating.items():
            if gated:
                selected = [e for e in self._entries
                            if e["chain"] == chain_id]
                for entry in reversed(selected):
                    self._restore_entry(entry)
        self._entries = []
        self._ledger_events = []
        self._created = []
        self._shadow_signs = {}
        self._pre_index = {}
        self._created_set = set()
        self._index_dirty = False
