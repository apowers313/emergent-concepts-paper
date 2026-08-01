"""background: the innate endowment and global statistics (arch module 1).

Implements spec E1 (background nodes B_f: presence background + value
base measure), E2 (background pair counters B_fg), E3's confirmation
ledgers (c_f, d_f) -> pi_f, 3.2 (correlation weights w_f(G), w_f^abs),
4.1 (per-concept snapshot background q_C), and 4.3's global base
duplication ladder q_j.

Two roles of a background node, deliberately split (spec E1):
(i)  Presence background: Beta born at the innate Beta(1,1), sculpted on
     EVERY extraction event. Only present counts are stored; the absent
     side is derived by lazy differencing from the global bound-token
     counter T (b_f = T - a_f). q_f = (1 + n_f)/(2 + T).
(ii) Value base measure G0_f = Uniform over the calibrated range R_f,
     log-density ~ -log(R_f), NEVER sculpted (sculpting it would encode
     the existing ontology into the novelty hypothesis). Deltas:
     Uniform over 2*R_f, noise floor 2*sigma_f^2.

NEVER journaled (spec 2.1): background sculpts commit immediately.

ASCII only. Python 3.10. stdlib + numpy only (math suffices).
"""

from __future__ import annotations

import math

from .edges import BetaCount
from .interfaces import ExtractorSpec, RelationSpec


class Background:
    """Backgrounds, pair counters, confirmation ledgers, duplication
    ladder, per-concept snapshot background. NEVER journaled (spec 2.1)."""

    def __init__(self, extractors: list[ExtractorSpec],
                 relations: list[RelationSpec]) -> None:
        self._specs: dict[str, ExtractorSpec | RelationSpec] = {}
        for s in list(extractors) + list(relations):
            if s.name in self._specs:
                raise ValueError("duplicate registry name: " + s.name)
            self._specs[s.name] = s
        # E1(i): present counts only; b_f = T - n_f by lazy differencing.
        self._T = 0                       # global bound-token counter
        self._n_present: dict[str, int] = {}
        # E2: sparse co-presence pair counters over unordered type pairs.
        self._n_pair: dict[tuple[str, str], int] = {}
        # E3: confirmation ledgers (c_f, d_f) per feature type.
        self._confirm: dict[str, tuple[int, int]] = {}
        # 4.3: global base duplication ladder, rungs created lazily at
        # the innate Beta(1,1); rung 1's absent side is lazily differenced
        # against the concept-snapshot opportunity counter (see q_dup).
        self._dup_rungs: list[BetaCount] = []
        self._dup_presence_events = 0     # rung-1 present count
        self._dup_opportunities = 0       # known-concept x snapshot count
        # 4.1 / E1: per-concept snapshot presence against a global
        # snapshot counter (lazy differencing again).
        self._S = 0                       # global snapshot counter
        self._s_concept: dict[int, int] = {}
        # F1-A part A (round 3): scene-level presence backgrounds, the
        # exact analog of q_C at the pooled-channel grain (row-1
        # semantics: innate Beta(1,1), sculpted once per snapshot).
        # q_sf = (1 + n_sf)/(2 + S_scene); pooled deltas keep separate
        # counters because a delta is only defined from the second
        # snapshot that carries the channel (IC-F1-2).
        self._S_scene = 0
        self._s_scene: dict[str, int] = {}
        self._S_scene_d = 0
        self._s_scene_d: dict[str, int] = {}

    # -- E1(i): presence background --------------------------------------

    def sculpt_token(self, present_types: list[str]) -> None:
        """Per bound token: a_f += 1 for present types, global counter
        T += 1 (lazy differencing b_f = T - a_f), pair counters B_fg for
        co-present pairs (spec E1(i), E2, 2.1)."""
        self._T += 1
        types = sorted(set(present_types))
        for f in types:
            self._n_present[f] = self._n_present.get(f, 0) + 1
        for i, f in enumerate(types):
            for g in types[i + 1:]:
                self._n_pair[(f, g)] = self._n_pair.get((f, g), 0) + 1

    def q_f(self, ftype: str) -> float:
        """Background presence rate of feature/relation/delta type f:
        (1 + n_f)/(2 + T), counts including the innate Beta(1,1)."""
        return (1.0 + self._n_present.get(ftype, 0)) / (2.0 + self._T)

    # -- E1(ii): value base measures (NEVER sculpted) --------------------

    def log_p0(self, ftype: str) -> float:
        """Value base measure log-density ~ -log(R_f); NEVER sculpted
        (spec E1(ii))."""
        spec = self._specs[ftype]
        return -math.log(spec.hi - spec.lo)

    def log_p0_delta(self, ftype: str) -> float:
        """Delta base measure log-density ~ -log(2*R_f) (spec E1)."""
        spec = self._specs[ftype]
        return -math.log(2.0 * (spec.hi - spec.lo))

    def sigma_f(self, ftype: str) -> float:
        """Calibrated noise floor of type f (spec E1; delta channels use
        sqrt(2)*sigma_f, computed by the caller per spec 8.1)."""
        return self._specs[ftype].sigma_f

    # -- E2 / 3.2: correlation weights -----------------------------------

    def rho0_plus(self, f: str, g: str) -> float:
        """Positive-part background correlation (spec 3.2):
        p_fg = (n_fg + q_f*q_g)/(N + 1) with one virtual observation at
        independence; rho0+ = max(0, rho0)."""
        qf, qg = self.q_f(f), self.q_f(g)
        key = (f, g) if f <= g else (g, f)
        n_fg = self._n_pair.get(key, 0)
        p_fg = (n_fg + qf * qg) / (self._T + 1.0)
        denom = math.sqrt(qf * (1.0 - qf) * qg * (1.0 - qg))
        if denom <= 0.0:
            return 0.0
        return max(0.0, (p_fg - qf * qg) / denom)

    def token_weights(self, present_types: list[str]) -> dict[str, float]:
        """w_f(G) = 1/(1 + sum rho0+(f,g')) computed once per token
        (spec 2.2, 3.2)."""
        types = sorted(set(present_types))
        out: dict[str, float] = {}
        for f in types:
            s = sum(self.rho0_plus(f, g) for g in types if g != f)
            out[f] = 1.0 / (1.0 + s)
        return out

    def co_absence_weight(self, f: str, co_absent: list[str]) -> float:
        """w_f^abs mirrored over the co-absent set (spec 3.2): a
        co-occluded bundle pays roughly one member's penalty."""
        s = sum(self.rho0_plus(f, g) for g in set(co_absent) if g != f)
        return 1.0 / (1.0 + s)

    # -- E3: confirmation ledgers ----------------------------------------

    def pi_f(self, ftype: str) -> float:
        """Sculpted one-shot-edge confirmation rate; birth value of w_e
        (spec E3). Innate Beta(1,1): pi_f = (1 + c_f)/(2 + c_f + d_f),
        init 1/2."""
        c, d = self._confirm.get(ftype, (0, 0))
        return (1.0 + c) / (2.0 + c + d)

    def confirm_edge_type(self, ftype: str, confirmed: bool) -> None:
        """Update the (c_f, d_f) confirmation ledger (spec E3)."""
        c, d = self._confirm.get(ftype, (0, 0))
        self._confirm[ftype] = (c + 1, d) if confirmed else (c, d + 1)

    # -- 4.3: global base duplication ladder -----------------------------

    def q_dup(self, j: int) -> float:
        """Base duplication ladder rung j (spec 4.3, arch background):
        the background hazard of a j-th instance of a concept given j-1
        present, sculpted on every snapshot. Rung 1's absent side is
        lazily differenced against the known-concept snapshot
        opportunity count (implementation-choices.md, background.py
        heading); unsculpted rungs sit at the innate Beta(1,1) = 1/2."""
        if j < 1:
            raise ValueError("ladder rungs are 1-indexed")
        if j == 1:
            absent = self._dup_opportunities - self._dup_presence_events
            return (1.0 + self._dup_presence_events) / (
                2.0 + self._dup_presence_events + absent)
        if j > len(self._dup_rungs):
            return 0.5
        return self._dup_rungs[j - 1].crit()

    # -- F1-A part A: scene-level presence backgrounds (round 3) ---------

    def sculpt_scene(self, value_types: list[str]) -> None:
        """Advance the scene-snapshot counter and per-type pooled-
        presence counts (row-1 semantics at the scene grain; sculpted
        BEFORE the context argmax, mirroring sculpt_token's sculpt-then-
        score order; IC-F1-2)."""
        self._S_scene += 1
        for f in sorted(set(value_types)):
            self._s_scene[f] = self._s_scene.get(f, 0) + 1

    def sculpt_scene_delta(self, delta_types: list[str]) -> None:
        """Same for pooled tick-to-tick deltas; the caller invokes this
        only from the second snapshot on (a delta needs two readings),
        so the denominator counts delta-scorable snapshots (IC-F1-2)."""
        self._S_scene_d += 1
        for f in sorted(set(delta_types)):
            self._s_scene_d[f] = self._s_scene_d.get(f, 0) + 1

    def q_sf(self, ftype: str) -> float:
        """Scene-level pooled-presence background rate of type f:
        (1 + n_sf)/(2 + S_scene) (F1-A part A; row-1 semantics)."""
        return (1.0 + self._s_scene.get(ftype, 0)) / (2.0 + self._S_scene)

    def q_sdf(self, ftype: str) -> float:
        """Scene-level pooled-DELTA presence background rate."""
        return (1.0 + self._s_scene_d.get(ftype, 0)) / (
            2.0 + self._S_scene_d)

    def bucket_width(self, ftype: str) -> float:
        """Evidence re-arm bucket width for the context-tier detector:
        max(Delta_f, sigma_f) (IC-F1-4: fills spec 6.1's UNDEFINED
        'delta bucket' width; recorded as an implementation choice, NOT
        claimed as [D] -- f1-evaluation.md). Delta_f is the extractor's
        declared quantization step; None means no waiver (Delta_f <=
        sigma_f), where sigma_f governs."""
        spec = self._specs[ftype]
        step = spec.quantization_step or 0.0
        return max(step, spec.sigma_f)

    # -- 4.1: per-concept snapshot background ----------------------------

    def q_C(self, concept_id: int) -> float:
        """Per-concept snapshot background against the global snapshot
        counter (spec 4.1, E1): (1 + s_C)/(2 + S)."""
        return (1.0 + self._s_concept.get(concept_id, 0)) / (2.0 + self._S)

    def n_snapshots(self) -> int:
        """The global snapshot counter S (round 5 R1b: the denominator
        clock for RelationshipNode.q_r, mirroring q_C's form)."""
        return self._S

    def sculpt_snapshot(self, member_concept_ids: list[int]) -> None:
        """Advance the global snapshot counter and per-concept presence
        counts at snapshot close (spec 4.1); sculpt the base duplication
        ladder from observed multiplicities (spec 4.3: rungs 1..k credit,
        rung k+1 -- if it exists -- debits)."""
        self._S += 1
        counts: dict[int, int] = {}
        for cid in member_concept_ids:
            counts[cid] = counts.get(cid, 0) + 1
        for cid, k in counts.items():
            self._s_concept[cid] = self._s_concept.get(cid, 0) + 1
            while len(self._dup_rungs) < k:
                self._dup_rungs.append(BetaCount())  # innate (1,1)
            for j in range(1, k + 1):
                self._dup_rungs[j - 1].observe(True)
            if k + 1 <= len(self._dup_rungs):
                self._dup_rungs[k].observe(False)
            self._dup_presence_events += 1
        # Rung-1 lazy differencing: every known concept had one presence
        # opportunity this snapshot (absent concepts never touched, O(1)
        # amortized via the counters).
        self._dup_opportunities += len(self._s_concept)


# =========================================================================
# Self-test: sanity checks of the sculpted statistics (the spec's worked
# numeric anchors live in edges.py, whose terms consume these outputs).
# Run: python3 -m src.background
# =========================================================================


def _selftest() -> int:
    checks: list[tuple[str, float, float, float]] = []

    def check(name: str, got: float, want: float, tol: float) -> None:
        checks.append((name, got, want, tol))

    ext = [ExtractorSpec(name="hue", lo=0.0, hi=256.0, sigma_f=2.0),
           ExtractorSpec(name="size", lo=0.0, hi=19.0, sigma_f=1.0)]
    rel = [RelationSpec(name="dist", lo=0.0, hi=100.0, sigma_f=1.0)]
    bg = Background(ext, rel)

    # Innate state: q_f = 1/2 everywhere, pi_f = 1/2, base measures.
    check("innate q_f = 1/2", bg.q_f("hue"), 0.5, 1e-12)
    check("innate pi_f = 1/2", bg.pi_f("hue"), 0.5, 1e-12)
    check("log P0(hue) = -log 256", bg.log_p0("hue"), -math.log(256.0), 1e-12)
    check("log P0_delta(hue) = -log 512", bg.log_p0_delta("hue"),
          -math.log(512.0), 1e-12)
    check("sigma_f(size) = 1", bg.sigma_f("size"), 1.0, 1e-12)

    # Presence background: q_f = (1 + n_f)/(2 + T) via lazy differencing.
    for _ in range(8):
        bg.sculpt_token(["hue", "size"])
    for _ in range(2):
        bg.sculpt_token(["hue"])
    check("q_f(hue) = 11/12 after 10/10", bg.q_f("hue"), 11.0 / 12.0, 1e-12)
    check("q_f(size) = 9/12 after 8/10", bg.q_f("size"), 9.0 / 12.0, 1e-12)
    check("q_f(dist) = 1/12 never seen", bg.q_f("dist"), 1.0 / 12.0, 1e-12)

    # Correlation: hue and size co-present 8 of 10 -> rho0+ > 0, weights
    # split the shared evidence; a never-paired type keeps weight 1.
    rho = bg.rho0_plus("hue", "size")
    check("rho0+(hue,size) > 0", 1.0 if rho > 0.0 else 0.0, 1.0, 0.5)
    w = bg.token_weights(["hue", "size"])
    check("w_hue = 1/(1+rho)", w["hue"], 1.0 / (1.0 + rho), 1e-12)
    check("w_abs mirrors", bg.co_absence_weight("hue", ["size"]),
          1.0 / (1.0 + rho), 1e-12)
    check("uncorrelated weight 1", bg.token_weights(["dist"])["dist"],
          1.0, 1e-12)

    # Base measure never sculpted (spec E1(ii)).
    check("P0 unsculpted after tokens", bg.log_p0("hue"),
          -math.log(256.0), 1e-12)

    # Confirmation ledger.
    bg.confirm_edge_type("hue", True)
    bg.confirm_edge_type("hue", True)
    bg.confirm_edge_type("hue", False)
    check("pi_f = 3/5 after (2,1)", bg.pi_f("hue"), 3.0 / 5.0, 1e-12)

    # Snapshot background + duplication ladder: concept 7 appears in
    # 5 of 6 snapshots with counts [3,3,3,3,2]; concept 8 in 1 of 6.
    for k in (3, 3, 3, 3, 2):
        bg.sculpt_snapshot([7] * k)
    bg.sculpt_snapshot([8])
    check("q_C(7) = 6/8", bg.q_C(7), 6.0 / 8.0, 1e-12)
    check("q_C(8) = 2/8", bg.q_C(8), 2.0 / 8.0, 1e-12)
    check("q_C unseen = 1/8", bg.q_C(99), 1.0 / 8.0, 1e-12)
    # Rung 2: credited on the five count>=2 snapshots, debited once by
    # the count-1 snapshot -> (1+5)/(2+5+1) = 6/8.
    check("q_dup(2) = 6/8", bg.q_dup(2), 6.0 / 8.0, 1e-12)
    # Rung 3: credited 4, debited by the count-2 snapshot -> 5/7.
    check("q_dup(3) = 5/7", bg.q_dup(3), 5.0 / 7.0, 1e-12)
    check("q_dup(4) innate 1/2 (never created)", bg.q_dup(4), 0.5, 1e-12)
    # Rung 1: 6 presence events over 7 known-concept opportunities
    # (concept 8 exists only from snapshot 6): (1+6)/(2+7).
    check("q_dup(1) = 7/9", bg.q_dup(1), 7.0 / 9.0, 1e-12)

    failures = 0
    for name, got, want, tol in checks:
        ok = abs(got - want) <= tol
        if not ok:
            failures += 1
        print("%s  %-45s got %+.6f  want %+.6f"
              % ("PASS" if ok else "FAIL", name, got, want))
    print("background selftest: %d/%d checks pass"
          % (len(checks) - failures, len(checks)))
    return failures


if __name__ == "__main__":
    raise SystemExit(_selftest())
