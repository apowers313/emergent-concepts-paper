"""scene.py -- scene assignment + learner-side instance tracking
(spec Section 2 steps 4 and 6; arch Section 4; IC-1, IC-6, IC-12).

Implements interfaces.py Section 10 exactly. The learner tracks
instances purely by its own matching-based tracking (arch Section 4:
this is part of the architecture under test, never a harness
convenience); a Track is the chain that monitors, journals, and open
predictions attach to. The continuation weight w_id itself is computed
by matching.py (IC-6); this layer enforces track capacity 1 and finds
the assignment.

WITHIN-SNAPSHOT INSERTION (spec 2 step 4): greedy insertion in arrival
(saliency) order at current dual prices with re-bid repair -- the
displaced token re-enters bidding with its next-best alternative. Per
the decision packet this greedy-binding-plus-repair realization of the
successive-shortest-augmenting-path step is acceptable; provisional
interpretations drive within-snapshot priming and relation anchoring
only, and the snapshot-close assignment below is exact regardless
(recorded as S1 in implementation-choices.md).

SNAPSHOT CLOSE (spec 2 step 6a-b): exact assignment of tokens x (live
tracks union new-track) by dynamic programming over used-track subsets
-- decision-identical to IC-12's brute-force permutation search and
exact for the same reason (track terms are linear, spec 2.6a) -- then
ICM + 2-swap repair sweeps under the true quadratic objective, capped
at m_att sweeps (the attention bound reused as the anytime safeguard).
Quadratic rescoring is supplied by the learner via a private hook (S2);
absent the hook the weights are linear and the DP optimum is already
exact, so repair is a verified no-op.

ASCII only. Python 3.10. Learner side: imports nothing from gyms/,
gym_api, harness, or analysis.
"""

from __future__ import annotations

from typing import Callable, Optional

from .interfaces import Interpretation, Track, Verdict


class SceneLayer:
    """Scene assignment (interfaces Section 10; spec 2 steps 4/6)."""

    def __init__(self, m_att: int) -> None:
        self.m_att = m_att
        self._track_gap = 1  # G = 1, IC-1 (settable via _set_track_gap)
        self._next_chain_id = 1
        self._rescore: Optional[
            Callable[[int, Interpretation, dict[int, Interpretation]], float]
        ] = None
        # Per-snapshot state, cleared at close.
        self._interps: dict[int, list[Interpretation]] = {}
        self._provisional: dict[int, Interpretation] = {}
        self._track_holder: dict[int, int] = {}  # chain_id -> token_idx

    # -- private plumbing (S2/S3) --------------------------------------

    def _set_rescorer(self, fn: Optional[Callable]) -> None:
        """Learner-supplied quadratic rescoring hook for repair sweeps:
        fn(token_idx, interpretation, full_assignment) -> weight under
        the TRUE quadratic objective (relation terms at final anchors,
        spec 2.6b / IC-10). Without it repair uses the linear weights."""
        self._rescore = fn

    def _set_track_gap(self, gap: int) -> None:
        """G from LearnerConfig.track_gap (IC-1; default 1)."""
        self._track_gap = gap

    # -- spec 2 step 4: greedy insertion with re-bid -------------------

    def insert(self, token_idx: int,
               interpretations: list[Interpretation]) -> Interpretation:
        """Provisional interpretation for within-snapshot priming and
        relation anchoring (spec 2 step 4, IC-10). Tracks have capacity
        1; concept-fresh and novelty interpretations are unlimited
        (price 0, spec ledger), so only track claims can conflict."""
        self._interps[token_idx] = sorted(interpretations,
                                          key=lambda i: i.weight,
                                          reverse=True)
        self._rebid([token_idx])
        return self._provisional[token_idx]

    def _rebid(self, queue: list[int]) -> None:
        """Greedy claim with re-bidding: on a track conflict the token
        with the larger margin over its next-best alternative keeps the
        track; the loser re-enters the queue (S1). Guard-capped as an
        anytime safeguard; provisional only -- close_snapshot is exact."""
        guard = 0
        cap = (len(self._interps) + 1) * (len(self._interps)
                                          + len(self._track_holder) + 2)
        while queue and guard <= cap:
            guard += 1
            ti = queue.pop()
            self._release_holdings(ti)
            placed = False
            for interp in self._interps[ti]:
                if interp.kind != "track":
                    self._provisional[ti] = interp
                    placed = True
                    break
                holder = self._track_holder.get(interp.track_id)
                if holder is None:
                    self._track_holder[interp.track_id] = ti
                    self._provisional[ti] = interp
                    placed = True
                    break
                # Re-bid contest at current dual prices: margin = track
                # weight minus best alternative avoiding this track.
                m_new = interp.weight - self._best_alt(ti, interp.track_id)
                held = self._provisional[holder]
                m_old = held.weight - self._best_alt(holder, interp.track_id)
                if m_new > m_old:
                    self._track_holder[interp.track_id] = ti
                    self._provisional[ti] = interp
                    queue.append(holder)  # displaced; re-bids next
                    placed = True
                    break
            if not placed and self._interps[ti]:
                # Every option contested and lost: take the best
                # non-track interpretation (novelty always exists).
                for interp in self._interps[ti]:
                    if interp.kind != "track":
                        self._provisional[ti] = interp
                        break

    def _release_holdings(self, token_idx: int) -> None:
        for chain_id, holder in list(self._track_holder.items()):
            if holder == token_idx:
                del self._track_holder[chain_id]

    def _best_alt(self, token_idx: int, excluded_track: int) -> float:
        """Best available alternative weight for token_idx that does not
        use excluded_track: non-track interpretations or free tracks."""
        best = float("-inf")
        for interp in self._interps[token_idx]:
            if interp.kind == "track":
                if interp.track_id == excluded_track:
                    continue
                holder = self._track_holder.get(interp.track_id)
                if holder is not None and holder != token_idx:
                    continue
            if interp.weight > best:
                best = interp.weight
        return best

    # -- spec 2 step 6a-b: exact binding + repair ----------------------

    def close_snapshot(self, tracks: list[Track]) -> list[Verdict]:
        """Exact track binding over tokens x (tracks union new-track),
        ICM + 2-swap repair capped at m_att sweeps, final per-token
        verdicts (spec 2 step 6a-b, 6d hand-off). Also maintains each
        track's unbound_snapshots counter (S3): 0 when bound this
        snapshot, +1 otherwise; dead_tracks() reads it."""
        token_ids = sorted(self._interps.keys())
        chain_ids = [t.chain_id for t in tracks]
        # Fresh chain ids must never collide with live chains, whoever
        # allocated them.
        if chain_ids:
            self._next_chain_id = max(self._next_chain_id,
                                      max(chain_ids) + 1)
        choice = self._exact_assignment(token_ids, chain_ids)
        choice = self._repair(token_ids, choice)

        verdicts: list[Verdict] = []
        bound: set[int] = set()
        for ti in token_ids:
            interp = choice[ti]
            if interp.kind == "track":
                chain_id = interp.track_id
                bound.add(chain_id)
            else:
                chain_id = self._next_chain_id  # new chain (arch 4.1)
                self._next_chain_id += 1
            verdicts.append(Verdict(token_idx=ti, interpretation=interp,
                                    chain_id=chain_id))
        for track in tracks:
            if track.chain_id in bound:
                track.unbound_snapshots = 0
            else:
                track.unbound_snapshots += 1

        self._interps.clear()
        self._provisional.clear()
        self._track_holder.clear()
        return verdicts

    def _exact_assignment(self, token_ids: list[int],
                          chain_ids: list[int]) -> dict[int, Interpretation]:
        """Exact max-weight assignment, tokens in order, DP over the
        subset of claimed tracks. Exact because track terms are linear
        (spec 2.6a); decision-identical to brute-force permutation
        search (IC-12), and cheap at m_att <= 8."""
        track_pos = {cid: k for k, cid in enumerate(chain_ids)}
        # dp: used-track bitmask -> (total weight, {token: interp})
        dp: dict[int, tuple[float, dict[int, Interpretation]]] = {0: (0.0, {})}
        for ti in token_ids:
            options: list[Interpretation] = []
            best_free = None
            for interp in self._interps[ti]:
                if interp.kind == "track" and interp.track_id in track_pos:
                    options.append(interp)
                elif best_free is None or interp.weight > best_free.weight:
                    best_free = interp  # unlimited-capacity options
            if best_free is not None:
                options.append(best_free)
            nxt: dict[int, tuple[float, dict[int, Interpretation]]] = {}
            for mask, (score, assign) in dp.items():
                for interp in options:
                    if interp.kind == "track" and interp.track_id in track_pos:
                        bit = 1 << track_pos[interp.track_id]
                        if mask & bit:
                            continue
                        nmask = mask | bit
                    else:
                        nmask = mask
                    cand = score + interp.weight
                    if nmask not in nxt or cand > nxt[nmask][0]:
                        upd = dict(assign)
                        upd[ti] = interp
                        nxt[nmask] = (cand, upd)
            if nxt:
                dp = nxt
        best_mask = max(dp, key=lambda m: dp[m][0])
        return dp[best_mask][1]

    def _repair(self, token_ids: list[int],
                choice: dict[int, Interpretation]
                ) -> dict[int, Interpretation]:
        """ICM (each token to its conditional argmax) + 2-swaps
        (exchange two tokens' claims) until fixpoint under the true
        objective, capped at m_att sweeps (spec 2 step 6b). Uses the
        quadratic rescorer when supplied (S2), else linear weights."""
        for _ in range(self.m_att):
            changed = False
            # ICM pass.
            for ti in token_ids:
                used = {c.track_id for tj, c in choice.items()
                        if tj != ti and c.kind == "track"}
                current = choice[ti]
                best, best_w = current, self._score(ti, current, choice)
                for interp in self._interps[ti]:
                    if interp.kind == "track" and interp.track_id in used:
                        continue
                    w = self._score(ti, interp, choice)
                    if w > best_w:
                        best, best_w = interp, w
                if best is not current:
                    choice[ti] = best
                    changed = True
            # 2-swap pass: exchange the two tokens' current claims.
            for ai in range(len(token_ids)):
                for bi in range(ai + 1, len(token_ids)):
                    ta, tb = token_ids[ai], token_ids[bi]
                    ca, cb = choice[ta], choice[tb]
                    swap_a = self._find_same_resource(ta, cb)
                    swap_b = self._find_same_resource(tb, ca)
                    if swap_a is None or swap_b is None:
                        continue
                    old = (self._score(ta, ca, choice)
                           + self._score(tb, cb, choice))
                    trial = dict(choice)
                    trial[ta], trial[tb] = swap_a, swap_b
                    new = (self._score(ta, swap_a, trial)
                           + self._score(tb, swap_b, trial))
                    if new > old:
                        choice = trial
                        changed = True
            if not changed:
                break
        return choice

    def _find_same_resource(self, token_idx: int,
                            other: Interpretation
                            ) -> Optional[Interpretation]:
        """token_idx's interpretation using the same resource as other:
        the same track for track claims, else its best non-track
        interpretation (unlimited resources are interchangeable)."""
        if other.kind == "track":
            for interp in self._interps[token_idx]:
                if interp.kind == "track" and interp.track_id == other.track_id:
                    return interp
            return None
        best = None
        for interp in self._interps[token_idx]:
            if interp.kind != "track":
                if best is None or interp.weight > best.weight:
                    best = interp
        return best

    def _score(self, token_idx: int, interp: Interpretation,
               assignment: dict[int, Interpretation]) -> float:
        if self._rescore is not None:
            return self._rescore(token_idx, interp, assignment)
        return interp.weight

    # -- arch 4.1: track death -----------------------------------------

    def dead_tracks(self, tracks: list[Track]) -> list[Track]:
        """Tracks unbound > G = 1 consecutive snapshots (arch 4.1,
        IC-1); their instance-end handling (prediction expiry, terminal
        wealth, journal) is the learner's duty per IC-18."""
        return [t for t in tracks if t.unbound_snapshots > self._track_gap]

    # -- FILL-1: the concept-tier encounter boundary -------------------

    def encounter_ends(self, tracks: list[Track],
                       episode_closed: bool) -> list[Track]:
        """FILL-1 (interfaces Section 24): an encounter is the life of
        one track; it ENDS at track death (unbound > G) or at episode
        close (committed-context change / IC-1 valve), whichever first.
        Returns the tracks whose encounters end NOW so the tick loop
        can run encounter-close machinery (AMD 5.2 arbitration, dedup
        re-arm, M_i / W_over evaluation) exactly once per boundary. On
        an episode close EVERY live track's encounter closes (surviving
        tracks then begin a fresh encounter)."""
        if episode_closed:
            return list(tracks)
        return self.dead_tracks(tracks)
