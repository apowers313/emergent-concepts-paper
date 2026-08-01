"""edges: the conjugate math and nothing else (arch module 1).

Implements spec 1.1 (PresenceEdge / ValueEdge primitives), 3.1 (per-edge
scoring terms G_e and O_e, exact forms), 8.1 (tex NG update + beta floor,
provenance odds update, invertible journal records), and 8.2 (forgetting:
decay contracts toward the acquisition manifold).

Conventions carried verbatim from the spec:
- Beta counts INCLUDE the innate Beta(1,1): a fresh fold-in edge is
  (a, b) = (2, 1), crit = 2/3, and b >= 1 always (spec 1.1).
- Novelty value prior (mu0 placeholder, kappa0 = 0, alpha0 = 1/2,
  beta0 = sigma_f^2); one verbatim tex update on the founding datum
  yields the birth row (x, 1, 1, sigma_f^2) exactly (spec ledger).
- BETA FLOOR beta >= alpha * sigma_f^2 after every update (spec 8.1);
  delta channels pass sigma = sqrt(2) * sigma_f so the floor reads
  alpha * 2 * sigma_f^2 as the ledger requires.
- Student-t posterior predictive: df = 2*alpha, location mu,
  scale^2 = beta*(kappa+1)/(alpha*kappa) (spec 1.1).

ASCII only. Python 3.10. stdlib + numpy only (numpy unused here; math
suffices for the scalar conjugate algebra).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

# Retention factor rho_ret (IC-7 [F] value 0.99). The binding decay
# signature (interfaces.py NGSummary.decay_toward_founding) carries no
# rho_ret parameter, so the module holds it as a constant -- see
# implementation-choices.md, edges.py heading.
RHO_RET = 0.99

# Founding presence counts of a fold-in edge: innate (1,1) + one
# observation = (2, 1) (spec 1.1, 5.2).
FOUNDING_A = 2.0
FOUNDING_B = 1.0

# Float64 hygiene for the provenance weight w_e, which the spec holds
# strictly inside (0, 1). The logistic map saturates to exactly 1.0 in
# float64, which would make log(1 - w_e) a domain error; w_e is held one
# ulp inside the open interval. Not a threshold -- the smallest
# representable displacement from the endpoints.
_W_CEIL = 1.0 - 2.0 ** -53
_W_FLOOR = 2.0 ** -53


@dataclass
class BetaCount:
    """PresenceEdge counts, INCLUDING the innate Beta(1,1) (spec 1.1):
    fresh-founded edge is (2, 1), crit = a/(a+b) = 2/3. b >= 1 always.

    last_touch_event: lazy-decay stamp for BARE counters (ladder rungs,
    transform presence) that live outside a ValueEdge and so lack the
    edge-level stamp; the spec 8.2 presence decay (round-2 BUG-3 fix)
    is applied on touch against this clock. ValueEdge-held counts keep
    using the edge's own last_touch_event; this field stays 0 there."""

    a: float = 1.0
    b: float = 1.0
    last_touch_event: int = 0

    def crit(self) -> float:
        """a/(a+b) (spec 1.1)."""
        return self.a / (self.a + self.b)

    def observe(self, present: bool) -> tuple[float, float]:
        """a+=1 or b+=1 (tex update verbatim); returns the pre-update
        (a, b) tuple as the invertible journal record (spec E7)."""
        pre = (self.a, self.b)
        if present:
            self.a += 1.0
        else:
            self.b += 1.0
        return pre

    def rollback(self, pre: tuple[float, float]) -> None:
        """Restore a journaled pre-update state exactly (spec E7)."""
        self.a, self.b = pre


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
        use 2*sigma_f^2 by passing sigma = sqrt(2)*sigma_f).

        kappa0 = 0 makes mu0 irrelevant to every update (the first
        update lands on the datum exactly); 0.0 is the placeholder."""
        return cls(mu=0.0, kappa=0.0, alpha=0.5, beta=sigma_f * sigma_f)

    @classmethod
    def birth(cls, x: float, sigma_f: float) -> "NGSummary":
        """The birth row (x, 1, 1, sigma_f^2) = one verbatim tex update
        of the novelty prior on the founding datum (spec 5.2, ledger)."""
        ng = cls.novelty_prior(sigma_f)
        ng.update(x, sigma_f)
        return ng

    def update(self, x: float, sigma_f: float) -> tuple[float, float, float, float]:
        """Verbatim tex update then beta floor; returns pre-update
        (mu, kappa, alpha, beta) as the invertible record (spec E7/8.1):
          mu'    = (kappa*mu + x)/(kappa+1)
          kappa' = kappa + 1
          alpha' = alpha + 1/2
          beta'  = max(beta + (kappa/(kappa+1))*(x - mu)^2 / 2,
                       alpha' * sigma_f^2)          <-- BETA FLOOR"""
        pre = (self.mu, self.kappa, self.alpha, self.beta)
        mu, kappa, alpha, beta = pre
        self.mu = (kappa * mu + x) / (kappa + 1.0)
        self.kappa = kappa + 1.0
        self.alpha = alpha + 0.5
        self.beta = max(
            beta + (kappa / (kappa + 1.0)) * (x - mu) * (x - mu) / 2.0,
            self.alpha * sigma_f * sigma_f,
        )
        return pre

    def rollback(self, pre: tuple[float, float, float, float]) -> None:
        """Restore a journaled pre-update state exactly (spec E7)."""
        self.mu, self.kappa, self.alpha, self.beta = pre

    def predictive_scale2(self, sigma_f: float) -> float:
        """beta*(kappa+1)/(alpha*kappa); > sigma_f^2 by the floor
        (spec 3.1). For the kappa0 = 0 prior use the base measure."""
        if self.kappa <= 0.0:
            raise ValueError(
                "predictive undefined at kappa = 0: the novelty value "
                "prior is priced by the base measure, not a Student-t "
                "(spec 3.1: the novelty likelihood is identically 0)"
            )
        return self.beta * (self.kappa + 1.0) / (self.alpha * self.kappa)

    def logpdf(self, x: float, sigma_f: float) -> float:
        """Student-t posterior predictive log-density at x (spec 3.1):
        df = 2*alpha, location mu, scale = sqrt(predictive_scale2)."""
        df = 2.0 * self.alpha
        scale = math.sqrt(self.predictive_scale2(sigma_f))
        t = (x - self.mu) / scale
        return (
            math.lgamma((df + 1.0) / 2.0)
            - math.lgamma(df / 2.0)
            - 0.5 * math.log(df * math.pi)
            - math.log(scale)
            - ((df + 1.0) / 2.0) * math.log(1.0 + t * t / df)
        )

    def decay_toward_founding(self, sigma_f: float, steps: int) -> None:
        """Decay to the acquisition manifold (spec 8.2): kappa -> 1,
        alpha -> 1, beta -> alpha*sigma_f^2, mu unchanged. Applied lazily
        on touch (arch module edges.py).

        Contraction form (recorded, implementation-choices.md): each
        hyperparameter's excess over its manifold value shrinks by
        rho_ret per elapsed event, r = RHO_RET**steps; targets are
        floors, never pulled up from below. Contracting alpha toward 1
        and beta toward sigma_f^2 with the same r preserves the beta
        floor exactly (beta at floor stays at floor), and the floor is
        re-enforced after the contraction regardless."""
        if steps <= 0:
            return
        r = RHO_RET ** steps
        s2 = sigma_f * sigma_f
        if self.kappa > 1.0:
            self.kappa = 1.0 + r * (self.kappa - 1.0)
        if self.alpha > 1.0:
            self.alpha = 1.0 + r * (self.alpha - 1.0)
        if self.beta > s2:
            self.beta = s2 + r * (self.beta - s2)
        self.beta = max(self.beta, self.alpha * s2)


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
    Value ratio term is 1 for presence-only types (or a present type
    carrying no value this tick). Bounded below by log(1 - w_e): a
    present feature with a badly wrong value is never a veto."""
    crit = edge.presence.crit()
    if edge.ng is None or x is None:
        log_value_ratio = 0.0
    else:
        log_value_ratio = edge.ng.logpdf(x, sigma_f) - log_p0
    # log[exp(log w_e + log(crit/q_f) + lvr) + (1 - w_e)], stable form.
    log_lhs = math.log(edge.w_e) + math.log(crit / q_f) + log_value_ratio
    if edge.w_e >= 1.0:
        return log_lhs
    log_rhs = math.log(1.0 - edge.w_e)
    hi, lo = max(log_lhs, log_rhs), min(log_lhs, log_rhs)
    return hi + math.log1p(math.exp(lo - hi))


def absent_term(edge: ValueEdge, q_f: float) -> float:
    """O_e = log[1 - w_e*(crit - q_f)/(1 - q_f)], the exact identity
    form (spec 3.1). Finite always: w_e < 1 strictly and crit < 1
    (innate b >= 1). Positive for edges born below the background rate."""
    crit = edge.presence.crit()
    return math.log(1.0 - edge.w_e * (crit - q_f) / (1.0 - q_f))


def provenance_update(edge: ValueEdge, log_ratio: float) -> float:
    """Bayes-update w_e from the match's computed odds ratio (spec E3,
    8.1): odds(w_e) *= exp(log_ratio), i.e. (crit/q_f)*(St(x)/P0(x)) on
    presence, (1-crit)/(1-q_f) on absence -- the caller supplies the log
    ratio it already computed. Returns the pre-update w_e as the journal
    record."""
    pre = edge.w_e
    # w_e lives strictly inside (0, 1) by the spec (absent_term's
    # finiteness argument); the sigmoid below saturates to exactly 1.0 in
    # float64 after ~36 nats of accumulated evidence, so the operand is
    # held one float64 ulp inside the open interval. Float hygiene, not a
    # threshold: the clamp is the smallest representable displacement.
    w = min(max(edge.w_e, _W_FLOOR), _W_CEIL)
    log_odds = math.log(w) - math.log(1.0 - w) + log_ratio
    # Round-5 float hygiene: math.exp(-log_odds) overflows float64 when
    # log_odds < ~-709 (an extreme negative value log-ratio -- observed
    # in run r5b-gc-3k-s2 at tick 961, OverflowError); the sigmoid is 0
    # to the last ulp there, so clamp to the floor directly. Not a
    # threshold: -709 is the float64 exp() domain edge.
    if log_odds <= -709.0:
        sig = 0.0
    else:
        sig = 1.0 / (1.0 + math.exp(-log_odds))
    edge.w_e = min(max(sig, _W_FLOOR), _W_CEIL)
    return pre


def decay_presence_toward_founding(counts: BetaCount, steps: int,
                                   founding_a: float = FOUNDING_A,
                                   founding_b: float = FOUNDING_B) -> None:
    """Presence-count half of spec 8.2's decay: counts contract toward
    the founding state (fold-in default (2,1); callers whose founding
    state is innate (1,1) + retained-instance tally pass it explicitly
    per the ledger). Same contraction form as the NG decay. Public
    helper beyond interfaces.py -- recorded in implementation-choices.md
    (the contract declares only the NG half of the decay)."""
    if steps <= 0:
        return
    r = RHO_RET ** steps
    if counts.a > founding_a:
        counts.a = founding_a + r * (counts.a - founding_a)
    if counts.b > founding_b:
        counts.b = founding_b + r * (counts.b - founding_b)


# =========================================================================
# Self-test: the spec's worked numeric anchors (spec 3.1, 4.3, 8.2, 10.3;
# arch Section 5 stage 1 golden anchors). Run: python3 -m src.edges
# =========================================================================


def _selftest() -> int:
    checks: list[tuple[str, float, float, float]] = []  # name, got, want, tol

    def check(name: str, got: float, want: float, tol: float) -> None:
        checks.append((name, got, want, tol))

    # --- (a) One-shot re-recognition (spec 3.1 anchor, D2 cure) -----------
    # R_f = 256, sigma_f = 2, q_f = 0.1, founding x = 5 -> birth NG
    # (5, 1, 1, 4); re-observation 5.3 at w_e = 1/2 -> +4.67 nats.
    sigma, r_range = 2.0, 256.0
    ng = NGSummary.birth(5.0, sigma)
    check("birth row mu", ng.mu, 5.0, 1e-12)
    check("birth row kappa", ng.kappa, 1.0, 1e-12)
    check("birth row alpha", ng.alpha, 1.0, 1e-12)
    check("birth row beta", ng.beta, 4.0, 1e-12)
    edge = ValueEdge(presence=BetaCount(a=2.0, b=1.0), ng=ng, w_e=0.5)
    log_p0 = -math.log(r_range)
    g = present_gain(edge, 5.3, 0.1, log_p0, sigma)
    check("(a) one-shot re-recognition +4.67", g, 4.67, 0.01)
    g_q5 = present_gain(edge, 5.3, 0.5, log_p0, sigma)
    check("(a) same at q_f = 0.5 -> +3.08", g_q5, 3.08, 0.01)

    # --- (b) First occlusion (spec 3.1 anchor, D3 cure) -------------------
    # Fresh (2,1) edge, q_f = 0.1, w_e = 1/2 -> O_e = -0.378 exactly;
    # 5-feature concept, 1 occluded, R_f/sigma_f ~= 19, re-observation at
    # founding values: four present terms +2.79 each, total +10.77.
    fresh = ValueEdge(presence=BetaCount(a=2.0, b=1.0), ng=None, w_e=0.5)
    o_e = absent_term(fresh, 0.1)
    check("(b) first-occlusion O_e = -0.378", o_e, -0.378, 0.001)
    sigma_b, range_b = 1.0, 19.0
    ng_b = NGSummary.birth(7.0, sigma_b)
    edge_b = ValueEdge(presence=BetaCount(a=2.0, b=1.0), ng=ng_b, w_e=0.5)
    g_b = present_gain(edge_b, 7.0, 0.1, -math.log(range_b), sigma_b)
    check("(b) present term at founding +2.79", g_b, 2.79, 0.01)
    total_b = 4.0 * g_b + o_e
    check("(b) 5-feature total +10.77", total_b, 10.77, 0.05)

    # --- (c) Symmetric absence (spec 3.1 anchor, D3 cure) -----------------
    # 12-edge fresh concept ((2,1), w_e = 1/2, R_f/sigma_f ~= 33),
    # 3 visible, q_f = 0.5: each absent term exactly -0.182; total +3.70.
    o_c = absent_term(fresh, 0.5)
    check("(c) absent term -0.182", o_c, -0.182, 0.001)
    sigma_c, range_c = 1.0, 33.0
    ng_c = NGSummary.birth(4.0, sigma_c)
    edge_c = ValueEdge(presence=BetaCount(a=2.0, b=1.0), ng=ng_c, w_e=0.5)
    g_c = present_gain(edge_c, 4.0, 0.5, -math.log(range_c), sigma_c)
    total_c = 3.0 * g_c + 9.0 * o_c
    check("(c) symmetric-absence total +3.70", total_c, 3.70, 0.05)

    # --- (d) Mature absence bound (spec 3.1, v2 maturity bound) -----------
    # a = 100 = n_max, w_e = 0.99, q_f = 0.2 -> O_e = -3.81.
    mature = ValueEdge(presence=BetaCount(a=100.0, b=1.0), ng=None, w_e=0.99)
    check("(d) mature O_e = -3.81", absent_term(mature, 0.2), -3.81, 0.01)

    # --- (e) Edge pollution (spec 3.1, D9 cure) ---------------------------
    # 30 fresh clutter edges at q_f = 0.5 cost 30 * (-0.182) = -5.5 nats.
    check("(e) 30-clutter-edge cost -5.5", 30.0 * o_c, -5.5, 0.05)

    # --- (f) Marbles count ladder (spec 4.3 anchor, 10.3) -----------------
    # Rung thetas (7/8, 7/8, 6/8) from counts [3,3,3,3,3,2] (innate (1,1)
    # included), base hazards (0.50, 0.27, 0.20):
    # LLR(3) = +3.06, LLR(2) = +0.57, LLR(1) = -1.20.
    # w_count is contexts.py machinery; the formula (spec 4.3) is checked
    # here directly against BetaCount hazards.
    rungs = [BetaCount(a=7.0, b=1.0), BetaCount(a=7.0, b=1.0),
             BetaCount(a=6.0, b=2.0)]
    q_j = [0.50, 0.27, 0.20]

    def w_count(k: int) -> float:
        s = sum(math.log(rungs[j].crit() / q_j[j]) for j in range(k))
        if k < len(rungs):  # rung k+1 exists
            s += math.log((1.0 - rungs[k].crit()) / (1.0 - q_j[k]))
        return s

    check("(f) marbles theta_1 = 7/8", rungs[0].crit(), 7.0 / 8.0, 1e-12)
    check("(f) marbles theta_3 = 6/8", rungs[2].crit(), 6.0 / 8.0, 1e-12)
    check("(f) marbles LLR(3) = +3.06", w_count(3), 3.06, 0.01)
    check("(f) marbles LLR(2) = +0.57", w_count(2), 0.57, 0.01)
    check("(f) marbles LLR(1) = -1.20", w_count(1), -1.20, 0.01)

    # --- (g) Beta floor under measurement saturation (spec 3.1/8.1) -------
    # 13+ identical quantized readings keep predictive scale^2 > sigma^2
    # (without the floor, scale^2 ~ 2*sigma^2/n falls below sigma^2).
    ng_g = NGSummary.birth(3.0, sigma)
    ok_floor = True
    for _ in range(20):
        ng_g.update(3.0, sigma)
        if ng_g.predictive_scale2(sigma) <= sigma * sigma:
            ok_floor = False
    check("(g) beta floor: scale^2 > sigma^2 after 21 identical reads",
          1.0 if ok_floor else 0.0, 1.0, 0.5)
    check("(g) beta at floor alpha*sigma^2", ng_g.beta,
          ng_g.alpha * sigma * sigma, 1e-9)

    # --- (h) Decay converges to the birth row, mu unchanged (spec 8.2) ----
    ng_h = NGSummary.birth(5.0, sigma)
    for xval in (5.3, 4.8, 5.1, 5.6, 4.9):
        ng_h.update(xval, sigma)
    mu_before = ng_h.mu
    pres_h = BetaCount(a=9.0, b=3.0)
    for _ in range(3000):
        ng_h.decay_toward_founding(sigma, 1)
        decay_presence_toward_founding(pres_h, 1)
    check("(h) decay: mu unchanged", ng_h.mu, mu_before, 1e-12)
    check("(h) decay: kappa -> 1", ng_h.kappa, 1.0, 1e-6)
    check("(h) decay: alpha -> 1", ng_h.alpha, 1.0, 1e-6)
    check("(h) decay: beta -> sigma^2", ng_h.beta, sigma * sigma, 1e-4)
    check("(h) decay: presence a -> founding 2", pres_h.a, 2.0, 1e-6)
    check("(h) decay: presence b -> founding 1", pres_h.b, 1.0, 1e-6)

    # --- (i) Sculpt-then-rollback restores state exactly (spec E7) --------
    ng_i = NGSummary.birth(5.0, sigma)
    snap = (ng_i.mu, ng_i.kappa, ng_i.alpha, ng_i.beta)
    pre_i = ng_i.update(6.2, sigma)
    ng_i.rollback(pre_i)
    ok_ng = (ng_i.mu, ng_i.kappa, ng_i.alpha, ng_i.beta) == snap
    pres_i = BetaCount(a=2.0, b=1.0)
    snap_p = (pres_i.a, pres_i.b)
    pres_i.rollback(pres_i.observe(True))
    ok_p = (pres_i.a, pres_i.b) == snap_p
    check("(i) NG rollback exact", 1.0 if ok_ng else 0.0, 1.0, 0.5)
    check("(i) presence rollback exact", 1.0 if ok_p else 0.0, 1.0, 0.5)

    # --- (j) Birth = one update of the novelty prior (spec ledger) --------
    ng_j = NGSummary.novelty_prior(sigma)
    ng_j.update(5.0, sigma)
    ng_ref = NGSummary.birth(5.0, sigma)
    ok_j = (ng_j.mu, ng_j.kappa, ng_j.alpha, ng_j.beta) == (
        ng_ref.mu, ng_ref.kappa, ng_ref.alpha, ng_ref.beta)
    check("(j) birth row = novelty prior + one tex update",
          1.0 if ok_j else 0.0, 1.0, 0.5)

    failures = 0
    for name, got, want, tol in checks:
        ok = abs(got - want) <= tol
        if not ok:
            failures += 1
        print("%s  %-55s got %+.4f  want %+.4f  (tol %g)"
              % ("PASS" if ok else "FAIL", name, got, want, tol))
    print("edges selftest: %d/%d anchors pass"
          % (len(checks) - failures, len(checks)))
    return failures


if __name__ == "__main__":
    raise SystemExit(_selftest())
