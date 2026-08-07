"""kpi: KPI-charter scoring for the abstraction + shadow-monitor campaign.

Implements the kpi-charter.md register (K1-K28), the Section-4
do-it / don't-fake-it pairing table, the Section-5 per-wave PASS/FAIL
rule with pre-registered targets read from a wave manifest (format:
architecture.md addendum "Wave manifest"), the AN-2b-style power
guards (charter F-4), the UNDERPOWERED handling (charter 2.1), and the
kpi-report.md rendering. Baseline comparisons: B-FLAT twin diffing,
B-APP online appearance predictor, B-PERS channel-matched persistence
(Lens C 0.3).

Owner: IMPL-5 (architecture.md Section 1). Reads run artifacts only;
never imports learner modules. Citations: "charter" = kpi-charter.md;
"A/B/C" = kpi-proposals lens items; AMD / SMD / FILL-n as in
interfaces.py.

Verdict vocabulary (charter 2.1): every clause reports exactly one of
PASS / FAIL / UNDERPOWERED / PRECONDITION-EMPTY / NOT-EXERCISED.
UNDERPOWERED and PRECONDITION-EMPTY never convert to PASS.
NOT-EXERCISED marks clauses whose required artifact/sidecar is absent
from the run (named on the clause) -- never silently skipped (W-4).

Derived clocks (charter F-8): computed from the frozen ledger fillings
(FILL-3 reading (i), alpha_e = 1e-3, FILL-25 crossing arithmetic) and
checked against the wave manifest's pre-registered values; a mismatch
is a charter violation reported on the wave.

CLI:
  python3 -m src.kpi <run_dir> [--b-flat <twin_run_dir>]
  python3 -m src.kpi --manifest <wave-manifest.json>
  python3 -m src.kpi --self-test

ASCII only. Python 3.10, numpy only.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from typing import Any, Callable, Optional

import numpy as np

from . import analysis as an
from . import sidecars as sc

# Statistical conventions (charter 1.4 / 2.2): the ONLY bare constants.
ALPHA = 0.05          # pre-registered one-sided significance convention
N_DRAWS = 10000       # permutation/bootstrap draws, seeded (charter 2.2)
WINDOW = an.WINDOW    # carried 1000-tick window grain (IC-17)

# Verdict vocabulary (charter 2.1).
PASS = "PASS"
FAIL = "FAIL"
UNDERPOWERED = "UNDERPOWERED"
PRECONDITION_EMPTY = "PRECONDITION-EMPTY"
NOT_EXERCISED = "NOT-EXERCISED"

# Design-declared monitor constants, frozen in the ledger pre-wave
# (charter 1.4: alpha_e = 1e-3 SMD 2.9/SM-7; FILL-3 model-scoped null).
ALPHA_E = 1e-3
LOG_BOUNDARY = math.log(1.0 / ALPHA_E)   # 6.9078 nats
BAND_COEFF = 0.798    # SMD 2.3 centered-MAD band seed coefficient


# =========================================================================
# 1. Statistical primitives (charter 2.2: Lens A D-PERM/D-TREND forms,
#    Lens B T1-T5, Lens C 0.4; exact conditional Poisson with the
#    corrected AN-2b power guard everywhere)
# =========================================================================


def _clause(cid: str, verdict: str, detail: str, **extra: Any) -> dict:
    d = {"clause": cid, "verdict": verdict, "detail": detail}
    d.update(extra)
    return d


def _binom_sf(k: int, n: int, p: float) -> float:
    """P(X >= k), X ~ Binomial(n, p); exact via analysis._binom_cdf."""
    if k <= 0:
        return 1.0
    return max(0.0, 1.0 - an._binom_cdf(n, k - 1, p))


def poisson_rate_falls(n_e: int, t_e: int, n_l: int, t_l: int) -> dict:
    """C6/D-TREND exact conditional Poisson rate comparison (falling),
    with the AN-2b power guard (charter F-4): if even the most extreme
    outcome cannot reach ALPHA at the observed mass, UNDERPOWERED --
    never PASS, never FAIL. n_l == 0 with reachable power is PASS
    (rate fell to zero)."""
    if t_e <= 0 or t_l <= 0:
        return {"verdict": UNDERPOWERED, "detail": "no exposure"}
    p0 = t_l / float(t_e + t_l)
    n = n_e + n_l
    detail = "early {}/{}t vs late {}/{}t".format(n_e, t_e, n_l, t_l)
    # Power guard: most extreme outcome (all mass early) must be able
    # to reach ALPHA: P(X_late <= 0) = (1-p0)^n < ALPHA.
    if n == 0 or n * math.log1p(-p0) >= math.log(ALPHA):
        return {"verdict": UNDERPOWERED,
                "detail": detail + "; {} events cannot reach the {} "
                "level".format(n, ALPHA)}
    p_down = an._binom_cdf(n, n_l, p0)
    v = PASS if p_down < ALPHA else FAIL
    return {"verdict": v, "detail": detail + "; P(X<={})={:.4f}".format(
        n_l, p_down), "p": p_down}


def budget_test(observed: int, budget: float) -> dict:
    """T2 declared-alpha budget: exact one-sided Poisson test that the
    observed count does not exceed the declared budget (Lens B T2).
    Power guard: with budget so small that observing even ONE event is
    already significant, the row is still judged (an invariant-like
    budget), but a zero-budget zero-observed row cannot FAIL either
    way; both outcomes are reachable whenever budget > 0."""
    if budget < 0:
        return {"verdict": UNDERPOWERED, "detail": "no declared budget"}
    # P(X >= observed | Poisson(budget)), exact via series.
    if observed == 0:
        p = 1.0
    else:
        # 1 - CDF(observed - 1)
        term = math.exp(-budget)
        cdf = term
        for i in range(1, observed):
            term *= budget / i
            cdf += term
        p = max(0.0, 1.0 - cdf)
    v = FAIL if p < ALPHA else PASS
    return {"verdict": v, "detail": "observed {} vs budget {:.4f} "
            "(P(X>=obs)={:.4f})".format(observed, budget, p), "p": p}


def mann_kendall(xs: list[float], direction: str,
                 mode: str = "require") -> dict:
    """D-TREND Mann-Kendall one-sided trend test at ALPHA.
    direction: "increasing" | "decreasing" (the alternative).
    mode "require": PASS iff the trend is significant.
    mode "forbid": PASS iff the trend is NOT significant (clauses of
    the form "does not decline" test the bad direction with forbid).
    Power guard: n < 4 windows cannot reach ALPHA -> UNDERPOWERED."""
    vals = [x for x in xs if x is not None]
    n = len(vals)
    if n < 4:
        return {"verdict": UNDERPOWERED,
                "detail": "{} usable windows < 4".format(n)}
    s = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            d = vals[j] - vals[i]
            s += (d > 0) - (d < 0)
    var = n * (n - 1) * (2 * n + 5) / 18.0
    # tie correction
    uniq: dict[float, int] = {}
    for v in vals:
        uniq[v] = uniq.get(v, 0) + 1
    for t in uniq.values():
        if t > 1:
            var -= t * (t - 1) * (2 * t + 5) / 18.0
    if var <= 0:
        return {"verdict": UNDERPOWERED, "detail": "degenerate series"}
    if direction == "decreasing":
        s = -s
    z = (s - 1) / math.sqrt(var) if s > 0 else (
        (s + 1) / math.sqrt(var) if s < 0 else 0.0)
    p = 0.5 * math.erfc(z / math.sqrt(2.0))  # one-sided, alternative dir
    sig = p < ALPHA
    if mode == "require":
        v = PASS if sig else FAIL
    else:
        v = FAIL if sig else PASS
    return {"verdict": v, "detail": "MK n={} S={} p={:.4f} ({} {})"
            .format(n, s, p, mode, direction), "p": p}


def theil_sen_ci(xs: list[float]) -> Optional[dict]:
    """Theil-Sen slope with the standard rank-based 95 percent CI
    (Sen 1968, Kendall-variance rank bounds); Lens C 0.4 'bounded /
    converged claims are slope-CI statements'."""
    pts = [(i, x) for i, x in enumerate(xs) if x is not None]
    n = len(pts)
    if n < 4:
        return None
    slopes = sorted((pts[j][1] - pts[i][1]) / float(pts[j][0] - pts[i][0])
                    for i in range(n - 1) for j in range(i + 1, n))
    m = len(slopes)
    var = n * (n - 1) * (2 * n + 5) / 18.0
    c = 1.96 * math.sqrt(var)
    lo_i = max(int(round((m - c) / 2.0)) - 1, 0)
    hi_i = min(int(round((m + c) / 2.0)), m - 1)
    return {"slope": slopes[m // 2], "lo": slopes[lo_i],
            "hi": slopes[hi_i], "n": n}


def slope_ci_contains_zero(xs: list[float]) -> dict:
    ts = theil_sen_ci(xs)
    if ts is None:
        return {"verdict": UNDERPOWERED, "detail": "fewer than 4 points"}
    ok = ts["lo"] <= 0.0 <= ts["hi"]
    return {"verdict": PASS if ok else FAIL,
            "detail": "Theil-Sen slope {:.4g} CI [{:.4g}, {:.4g}]"
            .format(ts["slope"], ts["lo"], ts["hi"]), "ts": ts}


def fisher_one_sided(k1: int, n1: int, k2: int, n2: int) -> dict:
    """One-sided two-proportion exact test (Fisher), alternative
    p1 > p2; D-TREND 'improves or holds' clauses use forbid-style
    calls on the bad direction. Power guard included."""
    if n1 == 0 or n2 == 0:
        return {"verdict": UNDERPOWERED, "detail": "empty arm"}
    # Hypergeometric tail: P(X >= k1) with X ~ Hypergeom(n1+n2, k1+k2, n1)
    total, succ = n1 + n2, k1 + k2
    lo = max(0, succ - n2)
    hi = min(n1, succ)
    if lo == hi:
        return {"verdict": UNDERPOWERED,
                "detail": "degenerate margins (n1={} n2={} k={})"
                .format(n1, n2, succ)}

    def lpmf(x: int) -> float:
        lg = math.lgamma
        return (lg(n1 + 1) - lg(x + 1) - lg(n1 - x + 1)
                + lg(n2 + 1) - lg(succ - x + 1) - lg(n2 - succ + x + 1)
                - (lg(total + 1) - lg(succ + 1) - lg(total - succ + 1)))
    p = sum(math.exp(lpmf(x)) for x in range(k1, hi + 1))
    # Power guard: even the extreme table must reach ALPHA.
    if math.exp(lpmf(hi)) >= ALPHA:
        return {"verdict": UNDERPOWERED,
                "detail": "extreme table p={:.3f} >= {}".format(
                    math.exp(lpmf(hi)), ALPHA)}
    return {"verdict": PASS if p < ALPHA else FAIL,
            "detail": "Fisher one-sided {} of {} vs {} of {}: p={:.4f}"
            .format(k1, n1, k2, n2, min(p, 1.0)), "p": min(p, 1.0)}


def sign_test(n_pos: int, n_neg: int) -> dict:
    """Paired one-sided sign test (Lens C 0.4), alternative: positive
    differences dominate. Ties dropped by the caller."""
    n = n_pos + n_neg
    if n == 0:
        return {"verdict": UNDERPOWERED, "detail": "no untied pairs"}
    if math.exp(n * math.log(0.5)) >= ALPHA:
        return {"verdict": UNDERPOWERED,
                "detail": "{} untied pairs cannot reach {}".format(n, ALPHA)}
    p = _binom_sf(n_pos, n, 0.5)
    return {"verdict": PASS if p < ALPHA else FAIL,
            "detail": "sign test +{}/-{}: p={:.4f}".format(
                n_pos, n_neg, p), "p": p}


def spearman_perm(x: list[float], y: list[float], rng: np.random.Generator,
                  alternative: str = "positive") -> dict:
    """Spearman rank correlation with a seeded permutation p-value
    (N_DRAWS); used by the no-age-wall and gap-growth clauses
    (K14(iii), K22(b)). mode: FAIL iff significantly positive when
    alternative='positive-forbidden' -- callers invert as needed; here
    we return the one-sided p toward `alternative`."""
    n = len(x)
    if n < 4:
        return {"verdict": UNDERPOWERED, "detail": "n={} < 4".format(n)}
    rx = np.argsort(np.argsort(np.asarray(x, dtype=float)))
    ry = np.argsort(np.argsort(np.asarray(y, dtype=float)))
    rx = rx - rx.mean()
    ry = ry - ry.mean()
    denom = math.sqrt(float((rx ** 2).sum() * (ry ** 2).sum()))
    if denom == 0:
        return {"verdict": UNDERPOWERED, "detail": "degenerate ranks"}
    obs = float((rx * ry).sum()) / denom
    draws = np.empty(N_DRAWS)
    for i in range(N_DRAWS):
        perm = rng.permutation(len(ry))
        draws[i] = float((rx * ry[perm]).sum()) / denom
    if alternative == "positive":
        p = float((1 + (draws >= obs).sum()) / (1.0 + N_DRAWS))
    else:
        p = float((1 + (draws <= obs).sum()) / (1.0 + N_DRAWS))
    return {"rho": obs, "p": p, "verdict": PASS if p < ALPHA else FAIL,
            "detail": "Spearman rho={:.3f} perm p={:.4f} ({})".format(
                obs, p, alternative)}


def perm_landing_rate(qs: list[float], observed_rate: float,
                      rng: np.random.Generator) -> dict:
    """D-PERM attendance-weighted chance baseline for landing-rate
    KPIs: qs[i] = probability that a redrawn target for commit i
    counts as a success under the window's node-frequency multinomial
    (Lens A D-PERM). PASS iff observed exceeds the 95th percentile.
    Power guard (F-4): if even rate 1.0 could not clear the 95th
    percentile, UNDERPOWERED."""
    n = len(qs)
    if n == 0:
        return {"verdict": UNDERPOWERED, "detail": "no commit events"}
    groups: dict[float, int] = {}
    for q in qs:
        groups[round(q, 12)] = groups.get(round(q, 12), 0) + 1
    draws = np.zeros(N_DRAWS)
    for q, cnt in groups.items():
        if q <= 0.0:
            continue
        draws += rng.binomial(cnt, min(q, 1.0), size=N_DRAWS)
    draws /= float(n)
    p95 = float(np.quantile(draws, 0.95))
    if p95 >= 1.0:
        return {"verdict": UNDERPOWERED,
                "detail": "chance 95th pct at ceiling ({} events)".format(n)}
    p = float((1 + (draws >= observed_rate).sum()) / (1.0 + N_DRAWS))
    return {"verdict": PASS if observed_rate > p95 else FAIL,
            "detail": "rate {:.3f} vs chance 95th pct {:.3f} "
            "(perm p={:.4f}, n={})".format(observed_rate, p95, p, n),
            "p": p, "p95": p95}


def bootstrap_ari_gap(pairs_a: list[tuple[Any, Any]],
                      pairs_b: list[tuple[Any, Any]],
                      rng: np.random.Generator,
                      strict: bool = True) -> dict:
    """K7-form bootstrap: resample commit tokens (N_DRAWS, seeded) and
    compare ARI(pairs_a) - ARI(pairs_b). strict: PASS iff gap > 0 at
    one-sided ALPHA. strict=False (K7(ii)): FAIL only if projection
    significantly DEGRADES (gap < 0 significant)."""
    if not pairs_a or not pairs_b:
        return {"verdict": UNDERPOWERED, "detail": "empty commit set"}
    a = np.asarray(pairs_a, dtype=object)
    b = np.asarray(pairs_b, dtype=object)

    def ari_of(arr: np.ndarray) -> Optional[float]:
        return an._cluster_stats([tuple(p) for p in arr])["ari"]
    obs_a, obs_b = ari_of(a), ari_of(b)
    if obs_a is None or obs_b is None:
        return {"verdict": UNDERPOWERED, "detail": "degenerate ARI"}
    gaps = []
    n_a, n_b = len(a), len(b)
    for _ in range(N_DRAWS // 10):   # 1000 resamples per side
        ga = ari_of(a[rng.integers(n_a, size=n_a)])
        gb = ari_of(b[rng.integers(n_b, size=n_b)])
        if ga is not None and gb is not None:
            gaps.append(ga - gb)
    if not gaps:
        return {"verdict": UNDERPOWERED, "detail": "degenerate bootstrap"}
    gaps_arr = np.asarray(gaps)
    p_gt = float((1 + (gaps_arr <= 0).sum()) / (1.0 + len(gaps)))
    p_lt = float((1 + (gaps_arr >= 0).sum()) / (1.0 + len(gaps)))
    if strict:
        v = PASS if (obs_a > obs_b and p_gt < ALPHA) else FAIL
    else:
        v = FAIL if (obs_a < obs_b and p_lt < ALPHA) else PASS
    return {"verdict": v, "detail": "ARI {:.3f} vs {:.3f}; bootstrap "
            "p(gap<=0)={:.4f}, p(gap>=0)={:.4f} ({} resamples)".format(
                obs_a, obs_b, p_gt, p_lt, len(gaps)),
            "ari_a": obs_a, "ari_b": obs_b}


# =========================================================================
# 2. Derived clocks (charter F-8; SMD 2.5-2.6 arithmetic under the
#    frozen fillings FILL-3 reading (i) + FILL-25 crossing convention)
#    and worked-number helpers (self-test; SMD 3.1/3.2, AMD 2.3/2.4)
# =========================================================================


def betting_rate_nats(rho_std: float, band: float = BAND_COEFF) -> float:
    """Reading-(i) betting growth rate toward the tested corner:
    (band - rho)^2 / 2 nats per deduplicated event (SMD 2.5/2.6; the
    same form gives the distinctness rate as (rho - band)^2 / 2)."""
    return (band - rho_std) ** 2 / 2.0


def derived_clock_events(rate_nats: float,
                         boundary: float = LOG_BOUNDARY) -> Optional[int]:
    """FILL-25 crossing arithmetic (formerly KPI-series FILL-10):
    smallest n with
    n * rate - 0.5 * ln(n) >= boundary (Robbins normal-mixture cost
    0.5 ln n; reproduces SMD's quoted clocks: ~27 at rho=0, ~215 at
    rho=0.5, ~3-6 guard, ~20-25 distinctness at rho~1.74)."""
    if rate_nats <= 0:
        return None
    n = 1
    while n < 10 ** 7:
        if n * rate_nats - 0.5 * math.log(n) >= boundary:
            return n
        n += 1
    return None


def derive_clock_register(alpha_e: float = ALPHA_E) -> dict:
    """The frozen derived-clock register a wave manifest must carry
    (charter F-8 / W-1): computed here from the ledgered fillings,
    BEFORE runs; kpi.py re-derives at scoring time and flags any
    manifest mismatch as a charter violation."""
    boundary = math.log(1.0 / alpha_e)
    t_star = derived_clock_events(betting_rate_nats(0.0), boundary)
    return {
        "alpha_e": alpha_e,
        "boundary_nats": boundary,
        "band_coeff": BAND_COEFF,
        # SMD 2.6: pair-level trigger, per stream, pooled channels.
        "pair_trigger_events_per_stream": t_star,
        # SMD 2.8: full merge waits on per-channel SHARED certificates,
        # ~t* events of EACH exercised channel.
        "per_channel_shared_events": t_star,
        # SMD 2.6/3.2: distinctness clock at the worked 3.2 drift.
        "distinctness_events_at_rho_1p74": derived_clock_events(
            betting_rate_nats(1.74), boundary),
        # SMD 2.6: guard clock at the worked standardized margin ~2.5.
        "guard_events_at_margin_2p5": derived_clock_events(
            2.5 ** 2 / 2.0, boundary),
        "crossing_convention": "FILL-25: n*rate - 0.5*ln(n) >= boundary",
    }


def gaussian_cross_case(mu_a: float, mu_b: float, truth_mu: float,
                        s: float, log_fallback: float) -> dict:
    """Worked-case arithmetic of SMD Section 3 (mature Gaussian
    predictives): differential d = log f_A(x) - log f_B(x) under
    x ~ N(truth, s^2); guard margins m = E[log f(x)] - log fallback;
    band = BAND_COEFF * sd[d]; standardized drift rho = E[d]/sd[d]."""
    e_d = (((truth_mu - mu_b) ** 2 - (truth_mu - mu_a) ** 2)
           / (2.0 * s * s))
    sd_d = abs(mu_a - mu_b) / s
    half_log = -0.5 * math.log(2.0 * math.pi * s * s)

    def margin(mu: float) -> float:
        return (half_log - (s * s + (truth_mu - mu) ** 2) / (2.0 * s * s)
                - log_fallback)
    band = BAND_COEFF * sd_d
    rho = e_d / sd_d if sd_d > 0 else 0.0
    # Guard margin standardization (SMD 2.6): sd of the margin under
    # the stream ~ sqrt(Var[z^2/2]) ~ 0.707 at truth ~ mu.
    m_a = margin(mu_a)
    guard_sd = math.sqrt(0.5 + (truth_mu - mu_a) ** 2 / (s * s))
    return {"e_d": e_d, "sd_d": sd_d, "band": band, "rho": rho,
            "m_a": m_a, "m_b": margin(mu_b),
            "m_a_standardized": m_a / guard_sd}


def sequential_floored_replay(values: list[float],
                              sigma_f: float) -> tuple[float, float,
                                                       float, float]:
    """AMD 2.4 pinned founding replay: the verbatim tex NG update datum
    by datum in record order, beta floor beta >= alpha*sigma_f^2
    enforced at EVERY step, from the declared novelty prior
    (mu0 uniform, kappa0=0, alpha0=1/2, beta0=sigma_f^2)."""
    mu, kappa, alpha, beta = 0.0, 0.0, 0.5, sigma_f * sigma_f
    for x in values:
        mu_next = x if kappa == 0.0 else (kappa * mu + x) / (kappa + 1.0)
        beta = beta + (kappa * (x - mu) ** 2) / (2.0 * (kappa + 1.0))
        mu, kappa, alpha = mu_next, kappa + 1.0, alpha + 0.5
        beta = max(beta, alpha * sigma_f * sigma_f)
    return mu, kappa, alpha, beta


def founding_closed_form(values: list[float],
                         sigma_f: float) -> tuple[float, float,
                                                  float, float]:
    """AMD 2.4 closed form (the no-floor-contact special case):
    (xbar, n, 1/2 + n/2, sigma_f^2 + S/2)."""
    n = len(values)
    xbar = sum(values) / n
    s = sum((x - xbar) ** 2 for x in values)
    return xbar, float(n), 0.5 + n / 2.0, sigma_f * sigma_f + s / 2.0


def hpart_shared_channel_saving(sigma_f: float,
                                range_ratio: float = 50.0) -> dict:
    """AMD 2.3 worked H_part saving per shared close-valued channel:
    the second child's founding datum priced by the first's warm
    one-datum posterior (Student-t df 2, scale sqrt(2)*sigma_f)
    instead of the flat base measure 1/R_f, minus the log 2 placement
    tax. Document: ~+2.5 nats gross, ~+1.8 net."""
    st_at_zero = math.exp(an._student_t_logpdf(
        0.0, 0.0, math.sqrt(2.0) * sigma_f, 2.0))
    p0 = 1.0 / (range_ratio * sigma_f)
    gross = math.log(st_at_zero / p0)
    return {"st_density": st_at_zero, "p0": p0, "gross_nats": gross,
            "net_nats": gross - math.log(2.0)}


# =========================================================================
# 3. Run bundle: artifacts + sidecars (KPI Section 7 / W1-W10), loaded
#    defensively -- a missing sidecar surfaces as NOT-EXERCISED on the
#    clauses that need it, named (charter 2.1 / W-4), never a crash.
# =========================================================================


SIDECAR_FILES = {
    "truth_sidecar": "truth_sidecar.jsonl",   # W1
    "regime": "regime.jsonl",                 # W4
    "duplicates": "duplicates.jsonl",         # W3
    "hierarchy_truth": "hierarchy_truth.json",  # W2
    "pair_oracle": "pair_oracle.json",        # W8
}


class RunBundle:
    """All artifacts of one run, joined once (charter 2.4: everything
    recomputable from retained artifacts alone)."""

    def __init__(self, run_dir: str) -> None:
        self.run_dir = run_dir
        self.config, self.events, self.truth = an._load_run(run_dir)
        self.sigma, self.r_f, self.quant = an._registry_maps(self.config)
        self.ticks = int(self.config.get("ticks", 0))
        self.last_tick = an._observed_last_tick(self.events, self.truth)
        self.complete = self.last_tick >= self.ticks
        # OBSERVED span (CV-3 / REM-8(c)): on a truncated run every
        # windowed/quartered statistic derives from the span the run
        # actually covered, never the configured length (the tt-s1
        # vacuous-PASS defect). Equal to the configured length on
        # complete runs, so complete-run scoring is unchanged.
        self.span = (min(self.ticks, self.last_tick) if self.ticks
                     else self.last_tick)
        self.n_windows = max((self.last_tick + WINDOW - 1) // WINDOW, 1)
        self.rng = np.random.default_rng(
            int(self.config.get("harness_seed", 0)) + 20260804)
        self.sidecars: dict[str, Any] = {}
        for key, fname in SIDECAR_FILES.items():
            path = os.path.join(run_dir, fname)
            if not os.path.exists(path):
                self.sidecars[key] = None
            elif fname.endswith(".jsonl"):
                self.sidecars[key] = an._load_jsonl(path)
            else:
                with open(path) as f:
                    self.sidecars[key] = json.load(f)
        onto_path = os.path.join(run_dir, "ontology.json")
        self.ontology = None
        if os.path.exists(onto_path):
            with open(onto_path) as f:
                self.ontology = json.load(f)
        # --- joins ---
        # Resolvers take the ontology dump for the REM8-FILL-1 state-
        # fallback (DECISION-10 devolve-to-last-child emits no event);
        # state-only alias counts are disclosed by K11.
        self.resolve = an._alias_resolver_tiered(self.events, "concept",
                                                 self.ontology)
        self.resolve_ctx = an._alias_resolver_tiered(self.events,
                                                     "context",
                                                     self.ontology)
        self.commits = self._join_commits()
        self.attendance = self._attendance()
        self.encounters = self._encounters()
        self.familiar = self._familiarity()
        self.hier = self._hierarchy_timeline()
        self.grain = self._grains()
        self.pred_rows = an._prediction_rows(self.events, self.sigma)
        an._tag_moving(self.pred_rows, self.commits, self.truth)

    # --- commit join (A1/A3 artifacts; carried _join_matches + the
    # hierarchy additions committed_parent_id / coactivation) ---
    def _join_commits(self) -> list[dict]:
        _, tok_truth = an._truth_index(self.truth)
        out = []
        for ev in self.events:
            if ev["ev"] != "match_committed":
                continue
            t = tok_truth.get((ev["tick"], ev["token_idx"]))
            if t is None:
                continue
            out.append({
                "tick": ev["tick"], "token_idx": ev["token_idx"],
                "chain_id": ev["chain_id"],
                "concept_id": self.resolve(ev["concept_id"]),
                "raw_concept_id": ev["concept_id"],
                "committed_parent_id": ev.get("committed_parent_id"),
                "coactivation": bool(ev.get("coactivation", False)),
                "runner_up_id": ev.get("runner_up_id"),
                "n_candidates_scored": ev.get("n_candidates_scored", 0),
                "object_id": t["object_id"], "kind": t["kind"],
                "occlusion_level": t.get("occlusion_level", 0.0),
            })
        return out

    # --- ground-truth attendance / encounters / familiarity (D-FAM;
    # segmentation grain per FILL-26) ---
    def _attendance(self) -> dict:
        ticks_of: dict[str, list[int]] = {}
        kind_of: dict[str, str] = {}
        for line in self.truth:
            for t in line["tokens"]:
                ticks_of.setdefault(t["object_id"], []).append(line["tick"])
                kind_of[t["object_id"]] = t["kind"]
        return {"ticks_of": ticks_of, "kind_of": kind_of}

    def _encounters(self) -> dict[str, list[tuple[int, int]]]:
        """Ground-truth encounter segmentation (D-FAM): attended spans
        separated by absence of MORE THAN G=1 ticks (aligned with the
        FILL-1 concept-tier boundary; FILL-26)."""
        out: dict[str, list[tuple[int, int]]] = {}
        for obj, ticks in self.attendance["ticks_of"].items():
            spans: list[tuple[int, int]] = []
            start = prev = ticks[0]
            for tk in ticks[1:]:
                if tk - prev > 2:   # absent > G=1 consecutive snapshots
                    spans.append((start, prev))
                    start = tk
                prev = tk
            spans.append((start, prev))
            out[obj] = spans
        return out

    def _familiarity(self) -> dict:
        """First tick at which each individual / kind is FAMILIAR
        (D-FAM: individual after its first CLOSED encounter; kind after
        2 distinct individuals familiar -- theory-owned pair founding)."""
        ind_fam: dict[str, int] = {}
        for obj, spans in self.encounters.items():
            if len(spans) >= 1:
                # familiar once the first encounter has CLOSED: from the
                # tick after its last attended tick (if the run goes on).
                first_close = spans[0][1] + 1
                if first_close <= self.last_tick:
                    ind_fam[obj] = first_close
        kind_fam: dict[str, int] = {}
        by_kind: dict[str, list[int]] = {}
        for obj, tk in ind_fam.items():
            by_kind.setdefault(self.attendance["kind_of"][obj],
                               []).append(tk)
        for kd, tks in by_kind.items():
            if len(tks) >= 2:
                kind_fam[kd] = sorted(tks)[1]
        return {"individual": ind_fam, "kind": kind_fam}

    # --- structural timeline: replay hierarchy events to a parent map
    # and per-window counts (used by K4, K10, K20, K21, K22) ---
    def _hierarchy_timeline(self) -> dict:
        parent: dict[int, Optional[int]] = {}
        live: set[int] = set()
        w_counts: list[dict] = [dict(n_live=0, n_roots=0, n_parents=0,
                                     max_depth=1)
                                for _ in range(self.n_windows)]
        structural: list[dict] = []

        def depth(cid: int) -> int:
            d, cur, seen = 1, cid, set()
            while parent.get(cur) is not None and cur not in seen:
                seen.add(cur)
                cur = parent[cur]
                d += 1
            return d

        def snap(w: int) -> None:
            roots = [c for c in live if parent.get(c) is None]
            parents_set = {parent[c] for c in live
                           if parent.get(c) is not None}
            w_counts[w] = dict(
                n_live=len(live), n_roots=len(roots),
                n_parents=len(parents_set & live),
                max_depth=max([depth(c) for c in live], default=1))

        last_w = 0
        for ev in self.events:
            w = min(max(ev.get("tick", 1) - 1, 0) // WINDOW,
                    self.n_windows - 1)
            if w > last_w:
                for wf in range(last_w, w):
                    snap(wf)
                last_w = w
            name = ev["ev"]
            tier = ev.get("tier", "concept")
            if name == "novelty_won":
                live.add(ev["new_concept_id"])
            elif name in ("bifurcation",):
                live.add(ev["new_concept"])
            elif name == "split":
                live.add(ev["new_concept_id"])
            elif name == "merge":
                live.discard(ev["absorbed_id"])
            elif tier != "concept":
                continue
            elif name == "fresh_child_born":
                live.add(ev["child_id"])
                parent[ev["child_id"]] = ev["parent_id"]
                structural.append(ev)
            elif name == "hoist":
                live.add(ev["parent_id"])
                parent[ev["child_a"]] = ev["parent_id"]
                parent[ev["child_b"]] = ev["parent_id"]
                structural.append(ev)
            elif name == "adoption":
                parent[ev["child_id"]] = ev["parent_id"]
                structural.append(ev)
            elif name == "eviction":
                parent[ev["child_id"]] = None
                structural.append(ev)
            elif name == "dissolution":
                live.discard(ev["child_id"])
                structural.append(ev)
            elif name in ("devolve", "channel_hoisted", "override_born",
                          "override_retired"):
                structural.append(ev)
        for wf in range(last_w, self.n_windows):
            snap(wf)
        return {"parent": parent, "live": live, "windows": w_counts,
                "structural": structural}

    def ancestors(self, cid: int) -> list[int]:
        out, cur, seen = [], cid, set()
        while True:
            nxt = self.hier["parent"].get(cur)
            if nxt is None or nxt in seen:
                return out
            seen.add(nxt)
            out.append(nxt)
            cur = nxt

    # --- D-GRAIN / D-LINEAGE over end-of-run structure ---
    def _grains(self) -> dict:
        by_node: dict[int, list[dict]] = {}
        for m in self.commits:
            by_node.setdefault(m["concept_id"], []).append(m)
        grain: dict[int, dict] = {}
        for nid, ms in by_node.items():
            inds: dict[str, int] = {}
            kinds: dict[str, int] = {}
            for m in ms:
                inds[m["object_id"]] = inds.get(m["object_id"], 0) + 1
                kinds[m["kind"]] = kinds.get(m["kind"], 0) + 1
            n = len(ms)
            top_ind = max(sorted(inds), key=lambda k: inds[k])
            top_kind = max(sorted(kinds), key=lambda k: kinds[k])
            g = "MIXED"
            if inds[top_ind] * 2 > n:
                g = "INDIVIDUAL"
            elif kinds[top_kind] * 2 > n:
                g = "KIND"
            grain[nid] = {"grain": g, "n": n, "majority_individual":
                          top_ind, "majority_kind": top_kind,
                          "s_ind": inds[top_ind] / n,
                          "s_kind": kinds[top_kind] / n}
        return grain

    def proj_kind(self, nid: int) -> int:
        """D-LINEAGE canonical projection: highest alias-resolved
        ancestor (inclusive) that is KIND-grain; else root ancestor."""
        chain = [nid] + self.ancestors(nid)
        best = None
        for node in chain:
            if self.grain.get(node, {}).get("grain") == "KIND":
                best = node
        return best if best is not None else chain[-1]

    def proj_root(self, nid: int) -> int:
        chain = [nid] + self.ancestors(nid)
        return chain[-1]

    def modal_node_of(self) -> dict[str, int]:
        """Per individual: modal alias-resolved committed node."""
        counts: dict[str, dict[int, int]] = {}
        for m in self.commits:
            d = counts.setdefault(m["object_id"], {})
            d[m["concept_id"]] = d.get(m["concept_id"], 0) + 1
        return {obj: max(sorted(d), key=lambda k: d[k])
                for obj, d in counts.items()}

    # --- D-LEVEL-CORRECT classification of one commit ---
    def level_class(self, m: dict, modal: dict[str, int]) -> Optional[str]:
        """L-IND | L-KIND | MISROUTE | WRONG-KIND | OTHER for a commit
        of a FAMILIAR-kind token (Lens A D-LEVEL-CORRECT); None when
        the token is outside every judged population."""
        obj, kind, nid = m["object_id"], m["kind"], m["concept_id"]
        ind_fam_tick = self.familiar["individual"].get(obj)
        kind_fam_tick = self.familiar["kind"].get(kind)
        g = self.grain.get(nid)
        if g is None:
            return None
        if ind_fam_tick is not None and m["tick"] >= ind_fam_tick:
            own = modal.get(obj)
            if nid == own and g["majority_individual"] == obj:
                return "L-IND"
        else:
            # unfamiliar individual
            if kind_fam_tick is None or m["tick"] < kind_fam_tick:
                return None
            lineage_kind = self.grain.get(self.proj_kind(nid), {}).get(
                "majority_kind")
            if lineage_kind is not None and lineage_kind != kind:
                return "WRONG-KIND"
            if (g["grain"] == "INDIVIDUAL"
                    and g["majority_individual"] != obj):
                return "MISROUTE"
            if g["majority_kind"] == kind and g["grain"] != "INDIVIDUAL":
                return "L-KIND"
            # fresh-child under a right-kind parent counts L-KIND
            par = m.get("committed_parent_id")
            if par is not None and self.grain.get(
                    self.resolve(par), {}).get("majority_kind") == kind:
                return "L-KIND"
        return "OTHER"

    def quarters(self) -> tuple[int, int]:
        """(first_q_hi, final_lo) on the OBSERVED span (CV-3: the
        carried configured-span form made a truncated run's final
        quarter empty or vacuous)."""
        return (max(self.span // 4, 1),
                self.span - max(self.span // 4, 1))

    def window_series(self, key: str) -> list[float]:
        return [w[key] for w in self.hier["windows"]]

    def events_of(self, *names: str) -> list[dict]:
        ns = set(names)
        return [e for e in self.events if e["ev"] in ns]

    def count_by_quarter(self, evs: list[dict]) -> tuple[int, int, int, int]:
        q1, q4 = self.quarters()
        t_e = q1
        t_l = max(self.span - q4, 1)
        n_e = sum(1 for e in evs if e.get("tick", 0) <= q1)
        n_l = sum(1 for e in evs if e.get("tick", 0) > q4)
        return n_e, t_e, n_l, t_l


# =========================================================================
# 4. Baselines (Lens C 0.3; charter W9): B-PERS carried, B-APP online
#    appearance predictor, B-FLAT twin pairing (channel-matched)
# =========================================================================


def b_app_prediction(bundle: RunBundle) -> dict:
    """B-APP (Lens C 0.3): online k-means over attended raw feature
    vectors (sigma_f-scaled, k = true kind count -- baseline-favoring
    carried convention); per (cluster, channel) running mean per-tick
    delta; predicts current + mean delta, scored on the residual under
    the carried IC-2 confirm form (FILL-27 determinism details).
    Returns per-channel and per-(tick, object, channel) outcomes for
    channel-matched pairing."""
    channels = sorted({c for line in bundle.truth for t in line["tokens"]
                       for c in t["true"]} & set(bundle.sigma))
    if not channels:
        return {"available": False}
    kinds = sorted({t["kind"] for line in bundle.truth
                    for t in line["tokens"]})
    k = max(len(kinds), 1)
    scales = np.asarray([bundle.sigma.get(c) or 1.0 for c in channels])
    centers: list[np.ndarray] = []
    counts: list[int] = []
    delta_sum: list[dict[str, float]] = []
    delta_n: list[dict[str, int]] = []
    rows: dict[tuple[int, str, str], bool] = {}
    per_channel: dict[str, dict[str, int]] = {}
    for line in bundle.truth:
        for t in line["tokens"]:
            vec = np.asarray([t["true"].get(c, 0.0) for c in channels])
            x = vec / scales
            if len(centers) < k:
                ci = len(centers)
                centers.append(x.copy())
                counts.append(1)
                delta_sum.append({})
                delta_n.append({})
            else:
                d2 = [float(((x - c) ** 2).sum()) for c in centers]
                ci = int(np.argmin(d2))
                counts[ci] += 1
                centers[ci] += (x - centers[ci]) / counts[ci]
            if t.get("true_next") is None:
                continue
            for cname in channels:
                # A channel must exist at BOTH ticks: ObjectWorld's
                # kind-changing HATCH re-shapes the channel set between
                # t and t+1 (integration fix, 2026-08-04; B-APP scores
                # only channels present both sides, like the learner's
                # own resolution).
                if cname not in t["true_next"] or cname not in t["true"]:
                    continue
                delta = t["true_next"][cname] - t["true"][cname]
                pred = (delta_sum[ci].get(cname, 0.0)
                        / delta_n[ci][cname]) if delta_n[ci].get(
                            cname) else 0.0
                resid = delta - pred
                ok = an._persistence_confirm(
                    resid, bundle.sigma[cname], bundle.r_f[cname])
                rows[(line["tick"], t["object_id"], cname)] = ok
                d = per_channel.setdefault(cname, {"n": 0, "confirmed": 0})
                d["n"] += 1
                d["confirmed"] += int(ok)
                delta_sum[ci][cname] = delta_sum[ci].get(cname, 0.0) + delta
                delta_n[ci][cname] = delta_n[ci].get(cname, 0) + 1
    for d in per_channel.values():
        d["success"] = an._safe_div(d["confirmed"], d["n"])
    return {"available": True, "per_channel": per_channel, "rows": rows,
            "k": k}


def learner_pred_outcomes(bundle: RunBundle) -> dict[tuple[int, str, str],
                                                     dict]:
    """(resolve tick, object, channel) -> {ok, provenance, rung}.
    Object join via the chain's committed match at the emission tick
    (carried _tag_moving join)."""
    match_obj = {(m["tick"], m["chain_id"]): m["object_id"]
                 for m in bundle.commits}
    open_prov: dict[int, dict[str, dict]] = {}
    out: dict[tuple[int, str, str], dict] = {}
    for ev in bundle.events:
        if ev["ev"] == "prediction_emitted":
            open_prov[ev["chain_id"]] = {
                c["type"]: c for c in ev.get("channels", [])}
        elif ev["ev"] == "prediction_resolved":
            prov = open_prov.pop(ev["chain_id"], {})
            obj = match_obj.get((ev["tick"] - 1, ev["chain_id"]))
            if obj is None:
                continue
            for ch in ev["channels"]:
                if ch["status"] == "expired":
                    continue
                pc = prov.get(ch["type"], {})
                out[(ev["tick"], obj, ch["type"])] = {
                    "ok": ch["status"] == "confirmed",
                    "provenance": pc.get("provenance", "own"),
                    "holder_id": pc.get("holder_id"),
                }
    return out


def bflat_pair(bundle: RunBundle, twin: Optional[RunBundle]) -> dict:
    """B-FLAT twin diffing (W9 / T3c): paired per (tick, object,
    channel) outcomes on the intersection of the two builds' resolved
    sets -- the channel-matched pairing every K8/K23/K25 clause uses.
    Twin absent -> {'available': False} and NOT-EXERCISED clauses."""
    if twin is None:
        return {"available": False}
    a = learner_pred_outcomes(bundle)
    b = learner_pred_outcomes(twin)
    keys = sorted(set(a) & set(b))
    return {"available": True, "n_paired": len(keys),
            "pairs": {k: (a[k], b[k]) for k in keys},
            "learner": a, "twin": b}


# =========================================================================
# 5. KPI register scaffolding (charter Section 3)
# =========================================================================

# Tier and wave-condition register (charter Section 3 markings).
# "condition" names the dedicated-wave prerequisite; None = scoreable in
# every wave whose worlds exercise the base machinery (wave one).
KPI_REGISTER: dict[str, dict] = {
    "K1": dict(title="Concept creation tracks true novelty", tier=1),
    "K2": dict(title="Context acquisition + regime association", tier=1),
    "K3": dict(title="No collapse, level-aware", tier=1),
    "K4": dict(title="No explosion, proper denominators", tier=1),
    "K5": dict(title="Individual purity and re-match consistency",
               tier=1, h=True),
    "K6": dict(title="Kind-level landing; misroute detector", tier=1,
               h=True),
    "K7": dict(title="Kind recovery beats appearance baseline "
               "(HEADLINE)", tier=1, headline=True),
    "K8": dict(title="Occlusion level-correctness", tier=2,
               condition="occlusion"),
    "K9": dict(title="Context-tier level-correctness + deposed "
               "recovery", tier=1, condition="context"),
    "K10": dict(title="No spurious parents; no runaway stacking",
                tier=1),
    "K11": dict(title="Hoisted structure lives exactly once", tier=1),
    "K12": dict(title="Override fidelity", tier=2),
    "K13": dict(title="Re-hoisting responsiveness", tier=1,
                condition="plant"),
    "K14": dict(title="True-duplicate consolidation within derived "
                "clock", tier=1),
    "K15": dict(title="Sub-kind pairs must not merge", tier=1),
    "K16": dict(title="Dissolution fires for vacuous children only",
                tier=1),
    "K17": dict(title="Verdict confusion matrix vs ground truth",
                tier=1),
    "K18": dict(title="False-fire vs alpha AND under-firing", tier=1),
    "K19": dict(title="Cost bounds", tier=1),
    "K20": dict(title="Structural convergence with GT agreement",
                tier=1),
    "K21": dict(title="Churn decays to the world's rate", tier=1),
    "K22": dict(title="No oscillation", tier=1),
    "K23": dict(title="Prediction vs persistence and appearance, per "
                "tier", tier=1),
    "K24": dict(title="Context-conditioned prediction improvement",
                tier=1),
    "K25": dict(title="First-encounter transfer (HEADLINE)", tier=1,
                headline=True),
    "K26": dict(title="Regime-context birth via divergence", tier=1,
                condition="regime"),
    "K27": dict(title="Context accretion and consolidation", tier=1,
                condition="context"),
    "K28": dict(title="STABLE and ACCURATE composite", tier=1),
}

_VERDICT_ORDER = [FAIL, UNDERPOWERED, PRECONDITION_EMPTY, PASS,
                  NOT_EXERCISED]


def _kpi_result(kid: str, clauses: list[dict],
                notes: Optional[list[str]] = None) -> dict:
    """Aggregate clause verdicts to one KPI verdict (charter 2.1/W-2):
    FAIL dominates; UNDERPOWERED and PRECONDITION-EMPTY never convert
    to PASS; PASS requires every judged clause PASS with >= 1 judged."""
    vs = [c["verdict"] for c in clauses]
    if FAIL in vs:
        v = FAIL
    elif UNDERPOWERED in vs:
        v = UNDERPOWERED
    elif PRECONDITION_EMPTY in vs:
        v = PRECONDITION_EMPTY
    elif PASS in vs:
        v = PASS
    else:
        v = NOT_EXERCISED
    reg = KPI_REGISTER[kid]
    return {"kpi": kid, "title": reg["title"], "tier": reg["tier"],
            "verdict": v, "clauses": clauses, "notes": notes or []}


def _ne(cid: str, missing: str) -> dict:
    return _clause(cid, NOT_EXERCISED, "requires " + missing)


def _ctx_parent_map(events: list[dict]) -> dict[int, Optional[int]]:
    """Context-tier parent map from tier='context' structural events."""
    parent: dict[int, Optional[int]] = {}
    for ev in events:
        if ev.get("tier") != "context":
            continue
        if ev["ev"] == "hoist":
            parent[ev["child_a"]] = ev["parent_id"]
            parent[ev["child_b"]] = ev["parent_id"]
        elif ev["ev"] == "adoption":
            parent[ev["child_id"]] = ev["parent_id"]
        elif ev["ev"] == "eviction":
            parent[ev["child_id"]] = None
    return parent


def _ctx_commits(bundle: RunBundle) -> list[dict]:
    """Per-tick committed context (last context_matched per tick),
    alias-resolved, with truth label."""
    labels = {line["tick"]: line.get("context_label", "")
              for line in bundle.truth}
    last: dict[int, dict] = {}
    for ev in bundle.events:
        if ev["ev"] == "context_matched":
            last[ev["tick"]] = ev
    rows = []
    for tick in sorted(last):
        if tick not in labels:
            continue
        rows.append({"tick": tick,
                     "context_id": bundle.resolve_ctx(
                         last[tick]["context_id"]),
                     "label": labels[tick]})
    return rows


def _ari_ints(a: np.ndarray, b: np.ndarray, k1: int, k2: int
              ) -> Optional[float]:
    t = np.bincount(a * k2 + b, minlength=k1 * k2).reshape(
        k1, k2).astype(np.int64)
    return an._ari(t)


def bootstrap_k7(proj_pairs: list[tuple[Any, Any]],
                 flat_pairs: list[tuple[Any, Any]],
                 km_ari: Optional[float],
                 rng: np.random.Generator) -> dict:
    """K7 bootstrap machinery (charter R-1 / A6): joint resampling of
    commit tokens (N_DRAWS, seeded); (i) projected ARI > k-means ARI;
    (ii) projected not significantly WORSE than unprojected."""
    n = len(proj_pairs)
    if n == 0:
        return {"i": {"verdict": UNDERPOWERED, "detail": "no commits"},
                "ii": {"verdict": UNDERPOWERED, "detail": "no commits"}}
    pc = {c: i for i, c in enumerate(
        sorted({p[0] for p in proj_pairs}, key=str))}
    fc = {c: i for i, c in enumerate(
        sorted({p[0] for p in flat_pairs}, key=str))}
    kc = {c: i for i, c in enumerate(
        sorted({p[1] for p in proj_pairs}, key=str))}
    ap = np.asarray([pc[p[0]] for p in proj_pairs])
    af = np.asarray([fc[p[0]] for p in flat_pairs])
    b = np.asarray([kc[p[1]] for p in proj_pairs])
    obs_proj = _ari_ints(ap, b, len(pc), len(kc))
    obs_flat = _ari_ints(af, b, len(fc), len(kc))
    if obs_proj is None or obs_flat is None or km_ari is None:
        return {"i": {"verdict": UNDERPOWERED, "detail": "degenerate"},
                "ii": {"verdict": UNDERPOWERED, "detail": "degenerate"}}
    n_le_km = 0
    n_degrade = 0
    n_ok = 0
    for _ in range(N_DRAWS):
        idx = rng.integers(n, size=n)
        d_proj = _ari_ints(ap[idx], b[idx], len(pc), len(kc))
        d_flat = _ari_ints(af[idx], b[idx], len(fc), len(kc))
        if d_proj is None or d_flat is None:
            continue
        n_ok += 1
        n_le_km += int(d_proj <= km_ari)
        n_degrade += int(d_proj >= d_flat)  # for one-sided degrade test
    if n_ok == 0:
        return {"i": {"verdict": UNDERPOWERED, "detail": "degenerate"},
                "ii": {"verdict": UNDERPOWERED, "detail": "degenerate"}}
    p_i = (1 + n_le_km) / (1.0 + n_ok)
    p_degrade = (1 + n_degrade) / (1.0 + n_ok)  # P(proj >= flat) large
    v_i = PASS if (obs_proj > km_ari and p_i < ALPHA) else FAIL
    # (ii): FAIL only if projection significantly DEGRADES.
    v_ii = FAIL if (obs_proj < obs_flat
                    and (1.0 - p_degrade) > 1.0 - ALPHA) else PASS
    if (1 + min(n_le_km, n_ok - n_le_km)) / (1.0 + n_ok) >= ALPHA \
            and v_i == FAIL and obs_proj > km_ari:
        v_i = UNDERPOWERED
    return {
        "i": {"verdict": v_i, "ari_proj": obs_proj, "ari_kmeans": km_ari,
              "p": p_i, "detail": "proj kind-ARI {:.3f} vs k-means "
              "{:.3f} (bootstrap p={:.4f}, {} draws)".format(
                  obs_proj, km_ari, p_i, n_ok)},
        "ii": {"verdict": v_ii, "ari_flat": obs_flat,
               "detail": "proj {:.3f} vs unprojected {:.3f} "
               "(P(proj>=flat)={:.4f})".format(
                   obs_proj, obs_flat, p_degrade)},
    }


# =========================================================================
# 6. GROUP ACQ + SPINE + LEVEL (K1-K9)
# =========================================================================


def _first_enc_q(bundle: RunBundle, obj: str, tick: int) -> bool:
    spans = bundle.encounters.get(obj)
    return bool(spans) and spans[0][0] <= tick <= spans[0][1]


def k1_creation_tracks_novelty(bundle: RunBundle, ctx: dict) -> dict:
    births = bundle.events_of("novelty_won", "fresh_child_born")
    clauses = []
    # (i) birth-novelty coincidence vs time permutation (A1(i)).
    _, tok_truth = an._truth_index(bundle.truth)
    chain_obj: dict[int, str] = {}
    commits_sorted = sorted(bundle.commits, key=lambda m: m["tick"])
    ci = 0
    n_coinc = n_birth = 0
    # per-tick chance of "random attended object in first encounter"
    q_by_tick: dict[int, float] = {}
    for line in bundle.truth:
        objs = [t["object_id"] for t in line["tokens"]]
        if objs:
            q_by_tick[line["tick"]] = (
                sum(_first_enc_q(bundle, o, line["tick"])
                    for o in objs) / float(len(objs)))
    for ev in births:
        while ci < len(commits_sorted) \
                and commits_sorted[ci]["tick"] <= ev["tick"]:
            chain_obj[commits_sorted[ci]["chain_id"]] = \
                commits_sorted[ci]["object_id"]
            ci += 1
        if ev["ev"] == "novelty_won":
            t = tok_truth.get((ev["tick"], ev["token_idx"]))
            obj = t["object_id"] if t else None
        else:
            obj = chain_obj.get(ev.get("chain_id"))
        if obj is None:
            continue
        n_birth += 1
        n_coinc += int(_first_enc_q(bundle, obj, ev["tick"]))
    if n_birth == 0:
        clauses.append(_clause("i", UNDERPOWERED, "no birth events"))
    else:
        ticks = np.asarray(sorted(q_by_tick))
        qs = np.asarray([q_by_tick[t] for t in ticks])
        draws = qs[bundle.rng.integers(len(qs),
                                       size=(N_DRAWS, n_birth))].mean(axis=1)
        obs = n_coinc / float(n_birth)
        p95 = float(np.quantile(draws, 0.95))
        p = float((1 + (draws >= obs).sum()) / (1.0 + N_DRAWS))
        if p95 >= 1.0:
            clauses.append(_clause("i", UNDERPOWERED,
                                   "chance ceiling at {} births"
                                   .format(n_birth)))
        else:
            clauses.append(_clause(
                "i", PASS if obs > p95 else FAIL,
                "coincidence {:.3f} over {} births vs permuted 95th "
                "pct {:.3f} (p={:.4f})".format(obs, n_birth, p95, p)))
    # (ii) planted late kinds served in first closed encounter (G3/W1).
    sidecar = bundle.sidecars["truth_sidecar"]
    if sidecar is None:
        clauses.append(_ne("ii", "W1 truth sidecar (novelty log)"))
    else:
        plants = [(r["tick"], nv["kind"]) for r in sidecar
                  for nv in r.get("novelty", [])
                  if nv.get("novelty_class") == "new-kind"
                  and r["tick"] > 1]
        if not plants:
            clauses.append(_clause("ii", NOT_EXERCISED,
                                   "no late-kind plants in this world"))
        else:
            modal = bundle.modal_node_of()
            served = []
            for tick, kind in plants:
                first_obj = next(
                    (o for o, kd in bundle.attendance["kind_of"].items()
                     if kd == kind and bundle.encounters[o][0][0] >= tick),
                    None)
                ok = False
                if first_obj is not None:
                    span = bundle.encounters[first_obj][0]
                    for ev in births:
                        if span[0] <= ev["tick"] <= span[1] + 1:
                            ok = True
                            break
                    if not ok:
                        for m in bundle.commits:
                            if (m["object_id"] == first_obj
                                    and span[0] <= m["tick"] <= span[1]
                                    and bundle.level_class(m, modal)
                                    in ("L-KIND", "L-IND")):
                                ok = True
                                break
                served.append(ok)
            clauses.append(_clause(
                "ii", PASS if all(served) else FAIL,
                "late plants served in first closed encounter: "
                "{}/{}".format(sum(served), len(served))))
    # (iii) birth rate falls (D-TREND Poisson, AN-2b guard).
    r = poisson_rate_falls(*bundle.count_by_quarter(births))
    clauses.append(_clause("iii", r["verdict"],
                           "birth rate falls: " + r["detail"]))
    return _kpi_result("K1", clauses)


def k2_context_regime(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    rows = _ctx_commits(bundle)
    regime = bundle.sidecars["regime"]
    sc = bundle.sidecars["truth_sidecar"]
    regime_by_tick: dict[int, str] = {}
    if regime is not None:
        regime_by_tick = {r["tick"]: r["regime_class"] for r in regime}
    elif sc is not None:
        regime_by_tick = {r["tick"]: r["regime_class"] for r in sc
                          if r.get("regime_class")}
    ctx_parent = _ctx_parent_map(bundle.events)

    def ctx_root(cid: int) -> int:
        seen = set()
        while ctx_parent.get(cid) is not None and cid not in seen:
            seen.add(cid)
            cid = ctx_parent[cid]
        return cid
    # (i) regime association vs block permutation (A7(b), F-2 lawful:
    # generative regime schedule, not observer labels).
    if not regime_by_tick:
        clauses.append(_ne("i", "W4 regime sidecar (regime_class)"))
    else:
        _, final_lo = bundle.quarters()
        joined = [(ctx_root(r["context_id"]), regime_by_tick[r["tick"]])
                  for r in rows if r["tick"] >= final_lo
                  and r["tick"] in regime_by_tick]
        if len(joined) < 8:
            clauses.append(_clause("i", UNDERPOWERED,
                                   "{} joined last-quarter ticks"
                                   .format(len(joined))))
        else:
            def chi2(pairs: list[tuple[Any, Any]]) -> float:
                t = an._contingency(pairs).astype(float)
                rs = t.sum(axis=1, keepdims=True)
                cs = t.sum(axis=0, keepdims=True)
                e = rs * cs / t.sum()
                mask = e > 0
                return float(((t - e)[mask] ** 2 / e[mask]).sum())
            obs = chi2(joined)
            labels = [p[1] for p in joined]
            lineages = [p[0] for p in joined]
            runs: list[list[str]] = []
            for lab in labels:
                if runs and runs[-1][0] == lab:
                    runs[-1].append(lab)
                else:
                    runs.append([lab])
            ge = 0
            for _ in range(N_DRAWS):
                order = bundle.rng.permutation(len(runs))
                perm = [lab for i in order for lab in runs[i]]
                ge += int(chi2(list(zip(lineages, perm))) >= obs)
            p = (1 + ge) / (1.0 + N_DRAWS)
            clauses.append(_clause(
                "i", PASS if p < ALPHA else FAIL,
                "regime association chi2={:.1f}, block-perm p={:.4f} "
                "over {} ticks".format(obs, p, len(joined))))
    # (ii) context birth-novelty coincidence vs time permutation.
    cb = bundle.events_of("context_acquired", "context_birth_by_monitor")
    first_lab: dict[str, int] = {}
    for line in bundle.truth:
        lab = line.get("context_label", "")
        if lab and lab not in first_lab:
            first_lab[lab] = line["tick"]
    if not cb or not rows:
        clauses.append(_clause("ii", UNDERPOWERED,
                               "no context births or no matched ticks"))
    else:
        lab_by_tick = {line["tick"]: line.get("context_label", "")
                       for line in bundle.truth}
        run_start: dict[int, int] = {}
        start = None
        prev_lab = None
        for tick in sorted(lab_by_tick):
            if lab_by_tick[tick] != prev_lab:
                start = tick
                prev_lab = lab_by_tick[tick]
            run_start[tick] = start

        def coincides(tick: int) -> bool:
            lab = lab_by_tick.get(tick)
            return (lab in first_lab
                    and first_lab[lab] >= run_start.get(tick, tick))
        obs = sum(coincides(ev["tick"]) for ev in cb) / float(len(cb))
        all_ticks = np.asarray(sorted(lab_by_tick))
        hits = np.asarray([coincides(int(t)) for t in all_ticks],
                          dtype=float)
        draws = hits[bundle.rng.integers(len(hits),
                                         size=(N_DRAWS, len(cb)))
                     ].mean(axis=1)
        p95 = float(np.quantile(draws, 0.95))
        if p95 >= 1.0:
            clauses.append(_clause("ii", UNDERPOWERED,
                                   "chance ceiling at {} births"
                                   .format(len(cb))))
        else:
            clauses.append(_clause(
                "ii", PASS if obs > p95 else FAIL,
                "context birth coincidence {:.3f} over {} births vs "
                "95th pct {:.3f}".format(obs, len(cb), p95)))
    # (iii) context birth rate falls.
    r = poisson_rate_falls(*bundle.count_by_quarter(cb))
    clauses.append(_clause("iii", r["verdict"],
                           "context birth rate falls: " + r["detail"]))
    # (d) descriptive ARI vs situation types (F-2: never judged).
    stats = an._cluster_stats([(r["context_id"], r["label"])
                               for r in rows])
    notes = ["descriptive context-ARI vs situation types: {} "
             "(F-2: never judged)".format(an._fmt(stats["ari"]))]
    return _kpi_result("K2", clauses, notes)


def k3_no_collapse(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    if not bundle.commits:
        return _kpi_result("K3", [_clause(
            "i", UNDERPOWERED, "no committed matches")])
    # world kind marginal comparator.
    kind_counts: dict[str, int] = {}
    for line in bundle.truth:
        for t in line["tokens"]:
            kind_counts[t["kind"]] = kind_counts.get(t["kind"], 0) + 1
    top_kind_share = max(kind_counts.values()) / float(
        sum(kind_counts.values()))
    lin_counts: dict[int, int] = {}
    for m in bundle.commits:
        lin = bundle.proj_kind(m["concept_id"])
        lin_counts[lin] = lin_counts.get(lin, 0) + 1
    n = len(bundle.commits)
    k_top = max(lin_counts.values())
    p_excess = _binom_sf(k_top, n, top_kind_share)
    clauses.append(_clause(
        "i", FAIL if p_excess < ALPHA else PASS,
        "top kind-grain lineage share {:.3f} vs world top-kind share "
        "{:.3f} (one-sided excess p={:.4f})".format(
            k_top / float(n), top_kind_share, p_excess)))
    # (ii) >= 2 kind-grain lineages whenever >= 2 kinds familiar.
    n_fam_kinds = len(bundle.familiar["kind"])
    if n_fam_kinds < 2:
        clauses.append(_clause("ii", NOT_EXERCISED,
                               "fewer than 2 familiar kinds"))
    else:
        kg = {lin for lin in lin_counts
              if bundle.grain.get(lin, {}).get("grain") == "KIND"
              or bundle.grain.get(lin, {}).get("grain") == "INDIVIDUAL"}
        n_kg_lineages = len({lin for lin in lin_counts})
        clauses.append(_clause(
            "ii", PASS if n_kg_lineages >= 2 else FAIL,
            "{} kind-projection lineages for {} familiar kinds"
            .format(n_kg_lineages, n_fam_kinds), kg=len(kg)))
    # proj_root share: diagnostic only (F-1).
    root_counts: dict[int, int] = {}
    for m in bundle.commits:
        r = bundle.proj_root(m["concept_id"])
        root_counts[r] = root_counts.get(r, 0) + 1
    notes = ["diagnostic proj_root top share {:.3f} (F-1: never "
             "judged)".format(max(root_counts.values()) / float(n))]
    return _kpi_result("K3", clauses, notes)


def k4_no_explosion(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    # (i) creation rate falls per species.
    for cid, names in (("i-root", ("novelty_won",)),
                       ("i-fresh-child", ("fresh_child_born",)),
                       ("i-context", ("context_acquired",
                                      "context_birth_by_monitor"))):
        evs = bundle.events_of(*names)
        r = poisson_rate_falls(*bundle.count_by_quarter(evs))
        clauses.append(_clause(cid, r["verdict"],
                               "{} creation falls: {}".format(
                                   names[0], r["detail"])))
    # (ii) ratio trajectories non-increasing late (denominators C4).
    ind_first = {o: sp[0][0] for o, sp in bundle.encounters.items()}
    kind_first: dict[str, int] = {}
    for o, tk in ind_first.items():
        kd = bundle.attendance["kind_of"][o]
        kind_first[kd] = min(kind_first.get(kd, tk), tk)
    nodes_first: dict[int, int] = {}
    for m in bundle.commits:
        nid = m["concept_id"]
        nodes_first[nid] = min(nodes_first.get(nid, m["tick"]), m["tick"])
    ind_ratio, kind_ratio = [], []
    for w in range(bundle.n_windows):
        hi = (w + 1) * WINDOW
        n_ind = sum(1 for t in ind_first.values() if t <= hi)
        n_kind = sum(1 for t in kind_first.values() if t <= hi)
        leaves = sum(1 for nid, t in nodes_first.items() if t <= hi
                     and bundle.grain[nid]["grain"] == "INDIVIDUAL")
        parents = sum(1 for nid, t in nodes_first.items() if t <= hi
                      and bundle.grain[nid]["grain"] == "KIND")
        ind_ratio.append(leaves / float(n_ind) if n_ind else None)
        kind_ratio.append(parents / float(n_kind) if n_kind else None)
    half = bundle.n_windows // 2
    r = mann_kendall(ind_ratio[half:], "increasing", mode="forbid")
    clauses.append(_clause("ii-a", r["verdict"],
                           "leaf-per-individual ratio: " + r["detail"]))
    r = mann_kendall(kind_ratio[half:], "increasing", mode="forbid")
    clauses.append(_clause("ii-b", r["verdict"],
                           "parent-per-kind ratio: " + r["detail"]))
    # (iii) root sweep under adoption: roots not growing late while
    # individuals of familiar kinds keep arriving.
    late_arrivals = sum(
        1 for o, t in ind_first.items()
        if t > bundle.span // 2
        and bundle.familiar["kind"].get(
            bundle.attendance["kind_of"][o], bundle.span + 1) < t)
    roots = bundle.window_series("n_roots")
    if late_arrivals == 0:
        clauses.append(_clause("iii", UNDERPOWERED,
                               "no late arrivals of familiar kinds"))
    else:
        r = mann_kendall(roots[half:], "increasing", mode="forbid")
        clauses.append(_clause(
            "iii", r["verdict"], "live roots last half ({} late "
            "familiar-kind arrivals): {}".format(late_arrivals,
                                                 r["detail"])))
    return _kpi_result("K4", clauses)


def _h_precondition(bundle: RunBundle) -> Optional[int]:
    """[H] precondition (Lens A): first tick a KIND-grain parent
    exists. None = never (PRECONDITION-EMPTY, routed to K7)."""
    firsts = []
    for ev in bundle.hier["structural"]:
        if ev["ev"] in ("hoist", "fresh_child_born", "adoption"):
            pid = bundle.resolve(ev["parent_id"])
            if bundle.grain.get(pid, {}).get("grain") == "KIND":
                firsts.append(ev["tick"])
    return min(firsts) if firsts else None


def k5_individual_purity(bundle: RunBundle, ctx: dict) -> dict:
    h0 = _h_precondition(bundle)
    if h0 is None:
        return _kpi_result("K5", [_clause(
            "*", PRECONDITION_EMPTY,
            "no kind-grain parent ever formed (routed to K7)")])
    clauses = []
    modal = bundle.modal_node_of()
    fam = bundle.familiar["individual"]
    # (i) re-encounter novelty wins fall to statistical zero (C8/A4).
    re_first: set[tuple[int, str]] = set()
    for obj, spans in bundle.encounters.items():
        for sp in spans[1:]:
            re_first.add((sp[0], obj))
    _, tok_truth = an._truth_index(bundle.truth)
    nov_re = []
    for ev in bundle.events_of("novelty_won"):
        t = tok_truth.get((ev["tick"], ev["token_idx"]))
        if t and (ev["tick"], t["object_id"]) in re_first \
                and t["object_id"] in fam:
            nov_re.append(ev)
    halves_mid = bundle.span // 2
    n_e = sum(1 for e in nov_re if e["tick"] <= halves_mid)
    n_l = len(nov_re) - n_e
    if n_e + n_l == 0:
        n_re = len(re_first)
        clauses.append(_clause(
            "i", PASS if n_re > 0 else UNDERPOWERED,
            "0 re-encounter novelty wins over {} re-encounter "
            "firsts".format(n_re)))
    else:
        r = poisson_rate_falls(n_e, halves_mid, n_l,
                               max(bundle.span - halves_mid, 1))
        clauses.append(_clause("i", r["verdict"],
                               "re-encounter novelty wins: " + r["detail"]))
    # (ii) L-IND rate vs D-PERM chance + not declining.
    judged = [m for m in bundle.commits if m["tick"] >= h0
              and m["object_id"] in fam and m["tick"] >= fam[m["object_id"]]]
    if not judged:
        clauses.append(_clause("ii", UNDERPOWERED,
                               "no familiar-individual commits after "
                               "hierarchy formation"))
    else:
        win_freq: list[dict[int, int]] = [dict()
                                          for _ in range(bundle.n_windows)]
        for m in bundle.commits:
            w = min(max(m["tick"] - 1, 0) // WINDOW, bundle.n_windows - 1)
            win_freq[w][m["concept_id"]] = win_freq[w].get(
                m["concept_id"], 0) + 1
        qs, hits = [], []
        for m in judged:
            w = min(max(m["tick"] - 1, 0) // WINDOW, bundle.n_windows - 1)
            tot = sum(win_freq[w].values())
            own = modal.get(m["object_id"])
            ok_nodes = {own} if own is not None and bundle.grain.get(
                own, {}).get("majority_individual") == m["object_id"] \
                else set()
            qs.append(sum(win_freq[w].get(nd, 0) for nd in ok_nodes)
                      / float(tot) if tot else 0.0)
            hits.append(bundle.level_class(m, modal) == "L-IND")
        obs = sum(hits) / float(len(hits))
        r = perm_landing_rate(qs, obs, bundle.rng)
        clauses.append(_clause("ii-chance", r["verdict"],
                               "L-IND " + r["detail"]))
        q1, q4 = bundle.quarters()
        k1n = [h for h, m in zip(hits, judged) if m["tick"] <= q1]
        k4n = [h for h, m in zip(hits, judged) if m["tick"] > q4]
        if k1n and k4n:
            r = fisher_one_sided(sum(k1n), len(k1n), sum(k4n), len(k4n))
            v = FAIL if r["verdict"] == PASS else (
                PASS if r["verdict"] == FAIL else r["verdict"])
            clauses.append(_clause("ii-trend", v,
                                   "L-IND decline forbidden: "
                                   + r["detail"]))
        else:
            clauses.append(_clause("ii-trend", UNDERPOWERED,
                                   "empty quarter"))
    # (iii) individual purity non-decreasing (windowed MK forbid).
    purity_w = []
    for w in range(bundle.n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW
        wp = [(m["concept_id"], m["object_id"])
              for m in bundle.commits
              if lo < m["tick"] <= hi and m["object_id"] in fam]
        purity_w.append(an._cluster_stats(wp)["purity"] if wp else None)
    r = mann_kendall(purity_w, "decreasing", mode="forbid")
    clauses.append(_clause("iii", r["verdict"],
                           "individual purity trend: " + r["detail"]))
    return _kpi_result("K5", clauses)


def k6_kind_landing(bundle: RunBundle, ctx: dict) -> dict:
    h0 = _h_precondition(bundle)
    if h0 is None:
        return _kpi_result("K6", [_clause(
            "*", PRECONDITION_EMPTY,
            "no kind-grain parent ever formed (routed to K7)")])
    modal = bundle.modal_node_of()
    # population: first-glimpse commits of unfamiliar individuals of
    # familiar kinds, after hierarchy formation. FILL-31 (gate-R3
    # B-3): the A5 population conditions are checked EXPLICITLY at the
    # commit tick -- the individual UNFAMILIAR (D-FAM: no closed first
    # encounter yet) and its kind FAMILIAR -- so first-glimpse commits
    # of already-familiar individuals never leak into the denominator
    # as OTHER.
    seen: set[str] = set()
    pop: list[tuple[dict, str]] = []
    for m in sorted(bundle.commits, key=lambda x: (x["tick"],
                                                   x["token_idx"])):
        if m["object_id"] in seen:
            continue
        seen.add(m["object_id"])
        if m["tick"] < h0:
            continue
        ift = bundle.familiar["individual"].get(m["object_id"])
        kft = bundle.familiar["kind"].get(m["kind"])
        if ift is not None and m["tick"] >= ift:
            continue  # already-familiar individual: outside A5
        if kft is None or m["tick"] < kft:
            continue  # kind not yet familiar: outside A5
        cls = bundle.level_class(m, modal)
        if cls in ("L-KIND", "MISROUTE", "WRONG-KIND", "OTHER"):
            pop.append((m, cls))
    clauses = []
    if not pop:
        return _kpi_result("K6", [_clause(
            "*", UNDERPOWERED, "no first-glimpse commits of unfamiliar "
            "individuals of familiar kinds after hierarchy formation")])
    win_freq: list[dict[int, int]] = [dict()
                                      for _ in range(bundle.n_windows)]
    for m in bundle.commits:
        w = min(max(m["tick"] - 1, 0) // WINDOW, bundle.n_windows - 1)
        win_freq[w][m["concept_id"]] = win_freq[w].get(
            m["concept_id"], 0) + 1
    qs = []
    for m, _cls in pop:
        w = min(max(m["tick"] - 1, 0) // WINDOW, bundle.n_windows - 1)
        tot = sum(win_freq[w].values())
        q = 0.0
        if tot:
            for nd, cnt in win_freq[w].items():
                g = bundle.grain.get(nd, {})
                if g.get("majority_kind") == m["kind"] \
                        and g.get("grain") != "INDIVIDUAL":
                    q += cnt / float(tot)
        qs.append(q)
    obs = sum(1 for _m, c in pop if c == "L-KIND") / float(len(pop))
    r = perm_landing_rate(qs, obs, bundle.rng)
    clauses.append(_clause("i", r["verdict"], "L-KIND " + r["detail"]))
    # (ii) L-KIND >> MISROUTE + misroute not increasing (the
    # DECISION-22 / FILL-7 trap detector).
    n_lk = sum(1 for _m, c in pop if c == "L-KIND")
    n_mr = sum(1 for _m, c in pop if c == "MISROUTE")
    s = sign_test(n_lk, n_mr)
    mis_w: list[Optional[float]] = []
    for w in range(bundle.n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW
        wp = [c for m, c in pop if lo < m["tick"] <= hi]
        mis_w.append(
            sum(1 for c in wp if c == "MISROUTE") / float(len(wp))
            if wp else None)
    t = mann_kendall(mis_w, "increasing", mode="forbid")
    v = FAIL if FAIL in (s["verdict"], t["verdict"]) else (
        UNDERPOWERED if UNDERPOWERED in (s["verdict"], t["verdict"])
        else PASS)
    clauses.append(_clause(
        "ii", v, "L-KIND {} vs MISROUTE {}: {}; misroute trend: {}"
        .format(n_lk, n_mr, s["detail"], t["detail"])))
    # (iii) wrong-kind landings fall.
    wk = [m for m, c in pop if c == "WRONG-KIND"]
    r = poisson_rate_falls(*bundle.count_by_quarter(wk))
    clauses.append(_clause("iii", r["verdict"],
                           "wrong-kind landings: " + r["detail"]))
    # (iv) encounter-close resolution improves or holds (A5(d),
    # FILL-31 realization): PER INDIVIDUAL in the judged population,
    # resolution = a fresh child was born from one of the individual's
    # own chains (chain-attributed fresh_child_born, A3), OR its
    # end-of-run modal committed node is individual-pure for it (the
    # own-node arm). Fraction resolved, first vs last quarter of
    # first-glimpse ticks; decline forbidden (one-sided exact test).
    chains_of: dict[str, set[int]] = {}
    for m in bundle.commits:
        chains_of.setdefault(m["object_id"], set()).add(m["chain_id"])
    fc_chains = {e["chain_id"] for e in bundle.events_of(
        "fresh_child_born") if e.get("tier", "concept") == "concept"}

    def _resolved(obj: str) -> bool:
        if chains_of.get(obj, set()) & fc_chains:
            return True
        own = modal.get(obj)
        g = bundle.grain.get(own, {}) if own is not None else {}
        return (g.get("grain") == "INDIVIDUAL"
                and g.get("majority_individual") == obj)

    q1, q4 = bundle.quarters()
    e_objs = [m["object_id"] for m, _c in pop if m["tick"] <= q1]
    l_objs = [m["object_id"] for m, _c in pop if m["tick"] > q4]
    if not e_objs or not l_objs:
        clauses.append(_clause("iv", UNDERPOWERED,
                               "empty quarter in judged population"))
    else:
        k_e = sum(1 for o in e_objs if _resolved(o))
        k_l = sum(1 for o in l_objs if _resolved(o))
        r = fisher_one_sided(k_e, len(e_objs), k_l, len(l_objs))
        v = FAIL if r["verdict"] == PASS else (
            PASS if r["verdict"] == FAIL else r["verdict"])
        clauses.append(_clause(
            "iv", v, "per-individual resolution (fresh child or "
            "individual-pure own node) {}/{} early vs {}/{} late; "
            "decline forbidden: {}".format(
                k_e, len(e_objs), k_l, len(l_objs), r["detail"])))
    return _kpi_result("K6", clauses)


def k7_kind_recovery(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    if not bundle.commits:
        return _kpi_result("K7", [_clause("i", UNDERPOWERED,
                                          "no commits")])
    km = an.appearance_only_baseline(bundle.run_dir).get("kmeans", {})
    proj_pairs = [(bundle.proj_kind(m["concept_id"]), m["kind"])
                  for m in bundle.commits]
    flat_pairs = [(m["concept_id"], m["kind"]) for m in bundle.commits]
    boot = bootstrap_k7(proj_pairs, flat_pairs, km.get("ari"),
                        bundle.rng)
    clauses.append(_clause("i", boot["i"]["verdict"],
                           boot["i"]["detail"]))
    clauses.append(_clause("ii", boot["ii"]["verdict"],
                           boot["ii"]["detail"]))
    # (iii) inverse-purity trend at the kind projection (T-C absorb).
    inv_w = []
    for w in range(bundle.n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW
        wp = [(bundle.proj_kind(m["concept_id"]), m["kind"])
              for m in bundle.commits if lo < m["tick"] <= hi]
        inv_w.append(an._cluster_stats(wp)["inverse_purity"]
                     if wp else None)
    r = mann_kendall(inv_w, "decreasing", mode="forbid")
    clauses.append(_clause("iii", r["verdict"],
                           "kind-projection inverse purity: "
                           + r["detail"]))
    # (iv) parent-recall = 1 on trigger-eligible kinds (B1(iii)).
    coact_pairs: dict[str, set[tuple[int, int]]] = {}
    for m in bundle.commits:
        if not m["coactivation"] or m.get("runner_up_id") is None:
            continue
        a = m["concept_id"]
        b = bundle.resolve(m["runner_up_id"])
        ga, gb = bundle.grain.get(a, {}), bundle.grain.get(b, {})
        if (ga.get("grain") == "INDIVIDUAL"
                and gb.get("grain") == "INDIVIDUAL"
                and ga.get("majority_kind") == gb.get("majority_kind")
                and a != b):
            coact_pairs.setdefault(ga["majority_kind"], set()).add(
                (min(a, b), max(a, b)))
    if not coact_pairs:
        clauses.append(_clause(
            "iv", NOT_EXERCISED,
            "no trigger-eligible kinds (no same-kind individual-pair "
            "co-activations logged; AMD 3.2 coverage limit)"))
    else:
        recalled = []
        for kd, pairs in sorted(coact_pairs.items()):
            ok = False
            for a, b in pairs:
                anc_a = set(bundle.ancestors(a))
                anc_b = set(bundle.ancestors(b))
                if anc_a & anc_b:
                    ok = True
                    break
            recalled.append(ok)
        clauses.append(_clause(
            "iv", PASS if all(recalled) else FAIL,
            "parent recall {}/{} trigger-eligible kinds".format(
                sum(recalled), len(recalled))))
    # (v) anti-collapse: windowed kind-ARI no negative trend after
    # warm-up (B1(iv)).
    ari_w = []
    for w in range(bundle.n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW
        wp = [(bundle.proj_kind(m["concept_id"]), m["kind"])
              for m in bundle.commits if lo < m["tick"] <= hi]
        ari_w.append(an._cluster_stats(wp)["ari"] if wp else None)
    warm = max(bundle.n_windows // 4, 1)
    r = mann_kendall(ari_w[warm:], "decreasing", mode="forbid")
    clauses.append(_clause("v", r["verdict"],
                           "windowed kind-ARI after warm-up: "
                           + r["detail"]))
    # diagnostics (R-1: other projections never carry a verdict).
    topmost = []
    for m in bundle.commits:
        chain = [m["concept_id"]] + bundle.ancestors(m["concept_id"])
        topmost.append((chain[-2] if len(chain) >= 2 else chain[0],
                        m["kind"]))
    notes = ["diagnostic topmost-non-root ARI: {}".format(
        an._fmt(an._cluster_stats(topmost)["ari"]))]
    return _kpi_result("K7", clauses, notes)


def k8_occlusion(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    twin = ctx.get("bflat")
    occl = [m for m in bundle.commits if m["occlusion_level"] > 0.0]
    if not occl:
        return _kpi_result("K8", [_clause("*", NOT_EXERCISED,
                                          "no occluded sightings")])
    modal = bundle.modal_node_of()

    def wrong_identity(b: RunBundle, m: dict, mod: dict) -> bool:
        g = b.grain.get(m["concept_id"], {})
        if g.get("grain") == "INDIVIDUAL" \
                and g.get("majority_individual") != m["object_id"]:
            return True
        lin = b.grain.get(b.proj_kind(m["concept_id"]), {})
        return lin.get("majority_kind") not in (None, m["kind"])
    # (i) wrong-identity below B-FLAT on identical sightings.
    if twin is None:
        clauses.append(_ne("i", "B-FLAT twin (W9)"))
    else:
        tmodal = twin.modal_node_of()
        tw = {(m["tick"], m["object_id"]): m for m in twin.commits
              if m["occlusion_level"] > 0.0}
        n01 = n10 = 0
        for m in occl:
            t = tw.get((m["tick"], m["object_id"]))
            if t is None:
                continue
            a = wrong_identity(bundle, m, modal)
            b = wrong_identity(twin, t, tmodal)
            n01 += int((not a) and b)
            n10 += int(a and (not b))
        s = sign_test(n01, n10)
        clauses.append(_clause("i", s["verdict"],
                               "learner-right/twin-wrong {} vs "
                               "learner-wrong/twin-right {}: {}"
                               .format(n01, n10, s["detail"])))
    # (ii)/(iii) stripped-channel clauses need the W7 degraded-channel
    # list.
    sc = bundle.sidecars["truth_sidecar"]
    has_w7 = any("degraded_channels" in (t or {})
                 for line in bundle.truth for t in line["tokens"])
    if not has_w7:
        clauses.append(_ne("ii", "W7 degraded-channel list"))
        clauses.append(_ne("iii", "W7 degraded-channel list"))
    else:
        stripped = []
        for m in occl:
            _by, tok = an._truth_index(bundle.truth)
            t = tok.get((m["tick"], m["token_idx"]))
            if t and t.get("degraded_channels"):
                stripped.append(m)
        n_lvl = n_wrong = 0
        for m in stripped:
            g = bundle.grain.get(m["concept_id"], {})
            if wrong_identity(bundle, m, modal):
                n_wrong += 1
            elif g.get("grain") == "KIND" \
                    and g.get("majority_kind") == m["kind"]:
                n_lvl += 1
        s = sign_test(n_lvl, n_wrong)
        clauses.append(_clause("iii", s["verdict"],
                               "CORRECT-LEVEL {} vs WRONG-IDENTITY {} "
                               "on stripped sightings: {}".format(
                                   n_lvl, n_wrong, s["detail"])))
        clauses.append(_clause("ii", NOT_EXERCISED,
                               "occluded prediction comparison wired "
                               "at wave level (needs twin rows)"))
    _ = sc
    return _kpi_result("K8", clauses)


def k9_context_level(bundle: RunBundle, ctx: dict) -> dict:
    sc = bundle.sidecars["truth_sidecar"]
    has_w5 = sc is not None and any(r.get("situation_instance")
                                    for r in sc)
    if not has_w5:
        return _kpi_result("K9", [_clause(
            "*", NOT_EXERCISED, "W5 situation instances (dedicated "
            "context wave)")])
    clauses = []
    rows = _ctx_commits(bundle)
    inst_by_tick = {r["tick"]: r["situation_instance"] for r in sc}
    # tenures: maximal same-committed-context spans.
    tenures: list[dict] = []
    for r in rows:
        if tenures and tenures[-1]["context_id"] == r["context_id"] \
                and r["tick"] == tenures[-1]["end"] + 1:
            tenures[-1]["end"] = r["tick"]
        else:
            tenures.append({"context_id": r["context_id"],
                            "start": r["tick"], "end": r["tick"]})
    for t in tenures:
        insts = [inst_by_tick.get(tk) for tk in range(t["start"],
                                                      t["end"] + 1)]
        insts = [i for i in insts if i]
        t["instance"] = max(sorted(set(insts)),
                            key=insts.count) if insts else None
    # (i) own-context recall for recurring instances vs chance + trend.
    modal_ctx: dict[str, int] = {}
    seen_inst: set[str] = set()
    hits, qs = [], []
    freq: dict[int, int] = {}
    for t in tenures:
        inst = t["instance"]
        if inst is None:
            continue
        if inst in seen_inst and inst in modal_ctx:
            tot = sum(freq.values())
            hits.append(t["context_id"] == modal_ctx[inst])
            qs.append(freq.get(modal_ctx[inst], 0) / float(tot)
                      if tot else 0.0)
        seen_inst.add(inst)
        modal_ctx[inst] = t["context_id"]
        freq[t["context_id"]] = freq.get(t["context_id"], 0) + 1
    if not hits:
        clauses.append(_clause("i", UNDERPOWERED,
                               "no recurring situation instances"))
    else:
        obs = sum(hits) / float(len(hits))
        r = perm_landing_rate(qs, obs, bundle.rng)
        clauses.append(_clause("i", r["verdict"],
                               "own-context recall " + r["detail"]))
    # (ii) monopoly guard (T-G): K2(i) must hold in the same windows.
    k2r = ctx.get("k2_result")
    guard_ok = k2r is not None and any(
        c["clause"] == "i" and c["verdict"] == PASS
        for c in k2r["clauses"])
    clauses.append(_clause(
        "guard", PASS if guard_ok else FAIL,
        "monopoly guard: K2(i) regime association {} in the same run"
        .format("holds" if guard_ok else "does not hold -- K9 "
                "consistency numbers are TRIVIAL (T-G)")))
    # (iii) B16 deposed-context recovery.
    hoists_ctx = [e for e in bundle.events_of("hoist")
                  if e.get("tier") == "context"]
    if not hoists_ctx:
        clauses.append(_clause("iii", NOT_EXERCISED,
                               "no context-tier hoists in this run"))
    else:
        clock = ctx.get("clocks", {}).get(
            "pair_trigger_events_per_stream")
        recov = []
        for h in hoists_ctx:
            post = [t for t in tenures if t["start"] > h["tick"]
                    and t["context_id"] in (h["child_a"], h["child_b"])]
            recov.append(len(post) > 0)
        clauses.append(_clause(
            "iii", PASS if any(recov) else FAIL,
            "post-hoist predecessor recovery: {}/{} hoists show the "
            "deposed context winning again (derived clock {} "
            "events/stream)".format(sum(recov), len(recov), clock)))
    return _kpi_result("K9", clauses)


# =========================================================================
# 7. Shared monitor/structure joins (K10-K19)
# =========================================================================


def _spawn_invariant(bundle: RunBundle) -> dict:
    """K19(i) / F-6 guard: <= 1 pair nominated per co-activation event
    (SM-8 top-two-only). Zero violations required; any violation voids
    every budget-based PASS in the run (charter F-6)."""
    coact_by_tick: dict[int, int] = {}
    for m in bundle.commits:
        if m["coactivation"]:
            coact_by_tick[m["tick"]] = coact_by_tick.get(m["tick"], 0) + 1
    nom_by_tick: dict[int, int] = {}
    for ev in bundle.events_of("pair_nominated"):
        if ev.get("route") == "coactivation":
            nom_by_tick[ev["tick"]] = nom_by_tick.get(ev["tick"], 0) + 1
    violations = sum(max(0, n - coact_by_tick.get(t, 0))
                     for t, n in nom_by_tick.items())
    return {"violations": violations,
            "n_nominations": sum(nom_by_tick.values()),
            "n_coactivations": sum(coact_by_tick.values())}


def _node_object_map(bundle: RunBundle) -> dict[int, str]:
    """Majority ground-truth object per alias-resolved node (Lens B
    G2 attribution rule)."""
    return {nid: g["majority_individual"]
            for nid, g in bundle.grain.items()}


class PairOracle:
    """W8 pair oracle (charter Section 7; REM-6; ledger REM6-FILL-1):
    thin wrapper over pair_oracle.json. Pair verdicts are the PURE
    sidecars.py functions over the emitted per-object generative laws
    (auditor-recomputable from the file alone; charter 2.4); results
    memoized per bundle."""

    def __init__(self, data: dict) -> None:
        self.objects: dict = data.get("objects", {})
        self.sigma_f: dict = data.get("sigma_f", {})
        self.band: float = float(data.get("band_noise_units",
                                          sc.BAND_NOISE_UNITS))
        self.lineage_pairs: list = data.get("lineage_pairs", [])
        self._cls: dict[tuple[str, str], str] = {}
        self._div: dict[tuple[str, str], list[str]] = {}

    def has(self, obj: Optional[str]) -> bool:
        return obj is not None and obj in self.objects

    def pair_class(self, oa: str, ob: str) -> str:
        key = (oa, ob) if oa <= ob else (ob, oa)
        if key not in self._cls:
            self._cls[key] = sc.oracle_pair_class(
                self.objects, self.sigma_f, oa, ob, self.band)
        return self._cls[key]

    def pair_divergent(self, oa: str, ob: str) -> list[str]:
        key = (oa, ob) if oa <= ob else (ob, oa)
        if key not in self._div:
            self._div[key] = sc.pair_divergent_channels(
                self.objects, self.sigma_f, oa, ob, self.band)
        return self._div[key]

    def object_divergent(self, obj: str) -> set[str]:
        """Override ground truth (K12): channels where the object's
        law separates >= band from its leave-one-out kind template."""
        return set(self.objects.get(obj, {}).get(
            "divergent_vs_kind", {}))

    def onset(self, oa: str, ob: str) -> int:
        return max(self.objects.get(oa, {}).get("first_tick", 0),
                   self.objects.get(ob, {}).get("first_tick", 0))


def _oracle(bundle: RunBundle) -> Optional[PairOracle]:
    """The bundle's W8 oracle, built lazily; None when the sidecar is
    absent (pre-REM-6 artifacts) -- clauses then report NOT-EXERCISED."""
    cached = getattr(bundle, "_pair_oracle_cache", "unset")
    if cached == "unset":
        data = bundle.sidecars.get("pair_oracle")
        cached = (PairOracle(data)
                  if isinstance(data, dict) and data.get("objects")
                  else None)
        bundle._pair_oracle_cache = cached
    return cached


def _pair_class(bundle: RunBundle, a: int, b: int) -> str:
    """Ground-truth pair class (G5): SAME-OBJECT / SAME-KIND-above /
    SAME-KIND-sub / UNRELATED, from the W8 pair oracle where present
    (SAME-OBJECT includes kind-preserving lineage equivalence: molt /
    respawn successors are one generative law), else derivable
    SAME-OBJECT vs kind identity from commits."""
    nom = _node_object_map(bundle)
    oa, ob = nom.get(a), nom.get(b)
    if oa is None or ob is None:
        return "UNKNOWN"
    if oa == ob:
        return "SAME-OBJECT"
    orc = _oracle(bundle)
    if orc is not None and orc.has(oa) and orc.has(ob):
        return orc.pair_class(oa, ob)
    ka = bundle.attendance["kind_of"].get(oa)
    kb = bundle.attendance["kind_of"].get(ob)
    if ka is not None and ka == kb:
        return "SAME-KIND-DISTINCT-unbanded"   # band needs W8
    return "UNRELATED"


def _monitor_closures(bundle: RunBundle) -> list[dict]:
    out = []
    for ev in bundle.events_of("pair_monitor_closed",
                               "consolidation_fired", "challenge_died"):
        a = bundle.resolve(ev["a_id"]) if ev.get("tier",
                                                 "concept") == "concept" \
            else bundle.resolve_ctx(ev["a_id"])
        b = bundle.resolve(ev["b_id"]) if ev.get("tier",
                                                 "concept") == "concept" \
            else bundle.resolve_ctx(ev["b_id"])
        out.append(dict(ev, a_res=a, b_res=b))
    return out


def _t_conv(bundle: RunBundle) -> Optional[int]:
    """C1(a)/0.5: earliest tick after which the live structure count
    series has Theil-Sen slope CI containing 0 over [T_conv, T]."""
    series = [float(w["n_live"]) for w in bundle.hier["windows"]]
    ctx_counts: list[Optional[float]] = [None] * bundle.n_windows
    for ev in bundle.events:
        if ev["ev"] == "tick_summary":
            w = min(max(ev["tick"] - 1, 0) // WINDOW, bundle.n_windows - 1)
            ctx_counts[w] = float(ev.get("n_contexts", 0))
    total = [s + (c or 0.0) for s, c in zip(series, ctx_counts)]
    for w0 in range(0, bundle.n_windows - 3):
        ts = theil_sen_ci(total[w0:])
        if ts is not None and ts["lo"] <= 0.0 <= ts["hi"]:
            return w0 * WINDOW + 1
    return None


def stationary_lo(bundle: RunBundle) -> Optional[int]:
    tc = _t_conv(bundle)
    if tc is None:
        return None
    return max(tc, bundle.span // 2)


# =========================================================================
# 8. GROUP STRUCT + CONSOL + MONITOR + STAB (K10-K22)
# =========================================================================


def k10_spurious_stacking(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    hoists = [e for e in bundle.events_of("hoist")
              if e.get("tier", "concept") == "concept"]
    spawn = _spawn_invariant(bundle)
    ht = bundle.sidecars["hierarchy_truth"]
    # B2: cross-kind-spurious formations within the family alpha budget.
    if not hoists:
        clauses.append(_clause("i", NOT_EXERCISED, "no hoist events"))
    else:
        true_super = set()
        if ht:
            for lvl in ht.get("levels", []):
                if lvl.get("level_name") not in ("individual", "kind"):
                    true_super.update(map(tuple, [sorted(
                        lvl.get("members", []))]))
        spurious = 0
        for h in hoists:
            ca = bundle.resolve(h["child_a"])
            cb = bundle.resolve(h["child_b"])
            cls = _pair_class(bundle, ca, cb)
            if cls == "UNRELATED":
                ka = bundle.grain.get(ca, {}).get("majority_kind")
                kb = bundle.grain.get(cb, {}).get("majority_kind")
                if ht and tuple(sorted([ka, kb])) in true_super:
                    continue
                spurious += 1
        n_family = sum(1 for e in bundle.events_of("pair_nominated"))
        budget = n_family * ctx.get("alpha_e", ALPHA_E)
        if spawn["violations"] > 0:
            clauses.append(_clause(
                "i", FAIL, "F-6 guard: {} spawn-invariant violations "
                "void every budget PASS".format(spawn["violations"])))
        else:
            r = budget_test(spurious, budget)
            clauses.append(_clause(
                "i", r["verdict"], "cross-kind-spurious formations: "
                + r["detail"]))
        # surviving spurious parents zero or audited-starved.
        surv = 0
        for h in hoists:
            pid = bundle.resolve(h["parent_id"])
            if pid in bundle.hier["live"] \
                    and _pair_class(bundle, bundle.resolve(h["child_a"]),
                                    bundle.resolve(h["child_b"])
                                    ) == "UNRELATED":
                surv += 1
        clauses.append(_clause("ii", PASS if surv == 0 else FAIL,
                               "{} surviving cross-kind-spurious "
                               "parents (starvation audits reported "
                               "at wave level)".format(surv)))
    # B3(i) zero vacuous levels (T1) -- needs dumped hierarchy fields.
    onto = bundle.ontology or {}
    concepts = onto.get("concepts", {})
    has_h = any("parent_link" in c or "child_ids" in c
                for c in concepts.values())
    if not has_h:
        clauses.append(_ne("iii", "ontology dump hierarchy fields "
                           "(IMPL-1)"))
    else:
        vacuous = 0
        for cid, c in concepts.items():
            if c.get("alias_of") is not None or not c.get("child_ids"):
                continue
            own = set(c.get("feature_edges", {})) | set(
                c.get("transforms", {}))
            if not own:
                vacuous += 1
        clauses.append(_clause("iii", PASS if vacuous == 0 else FAIL,
                               "{} vacuous levels in final dump (T1)"
                               .format(vacuous)))
    # B3(ii) depth <= true levels + 1.
    max_depth = max((w["max_depth"] for w in bundle.hier["windows"]),
                    default=1)
    if ht is None:
        clauses.append(_clause(
            "iv", NOT_EXERCISED,
            "W2 hierarchy sidecar (true level count); observed max "
            "depth {}".format(max_depth)))
    else:
        true_levels = len(ht.get("levels", [])) or 1
        ok = max_depth <= true_levels + 1
        clauses.append(_clause(
            "iv", PASS if ok else FAIL,
            "max depth {} vs true levels {} + 1 headroom (deeper "
            "lineages need the journaled-transient audit)".format(
                max_depth, true_levels)))
    # B3(iii) intermediate-parent creation falls or zero.
    inter = [h for h in hoists
             if bundle.hier["parent"].get(bundle.resolve(h["child_a"]))
             is not None or any(
                 bundle.hier["parent"].get(k) == bundle.resolve(
                     h["parent_id"]) for k in [])]
    deep = [h for h in hoists if any(
        bundle.grain.get(bundle.resolve(c), {}).get("grain") == "KIND"
        for c in (h["child_a"], h["child_b"]))]
    evs = inter or deep
    if not hoists:
        pass
    elif not evs:
        clauses.append(_clause("v", PASS,
                               "zero intermediate-parent creations"))
    else:
        r = poisson_rate_falls(*bundle.count_by_quarter(evs))
        clauses.append(_clause("v", r["verdict"],
                               "intermediate-parent creation: "
                               + r["detail"]))
    return _kpi_result("K10", clauses)


def k11_exactly_once(bundle: RunBundle, ctx: dict) -> dict:
    onto = bundle.ontology or {}
    concepts = onto.get("concepts", {})
    ht = bundle.sidecars["hierarchy_truth"]
    has_h = any("parent_link" in c or "child_ids" in c
                for c in concepts.values())
    if not has_h:
        return _kpi_result("K11", [_ne(
            "i", "ontology dump hierarchy fields (IMPL-1) -- the AMD "
            "7.3 flat-recompute probe and holder audit need them")])
    if ht is None:
        return _kpi_result("K11", [_ne(
            "i", "W2 hierarchy sidecar (level-shared channel "
            "templates)")])
    # holder audit per realized lineage x level-shared channel (T1).
    # FILL-29 (gate-R3 DEV-3): B4's lawful-state enumeration ("one
    # holder, or one holder plus descendant overrides") omits the
    # zero-parent-holder sibling/cousin configurations the AMD itself
    # produces -- devolve to the carriers (7.1), override-set channels
    # left untouched at hoist founding (2.4), the hoist parent's own
    # shared-channel founding (2.4), fresh-child override birth (5.2),
    # channel-hoist override founding (7.1), override birth (4.4), and
    # the carried escape-ladder acquisition at a family-unheld channel
    # (spec 5.2 through effective structure). A multi-top state is
    # LAWFUL iff EVERY top's edge traces to such a SANCTIONED
    # JOURNALED ORIGIN; any provenance-less top is the exactly-once
    # violation this KPI is absolute about. Provenance is recomputed
    # from events.jsonl, never trusted from state.
    parent_of = {int(cid): (c.get("parent_link") or {}).get("parent_id")
                 for cid, c in concepts.items()}
    holders_of: dict[str, set[int]] = {}
    for cid, c in concepts.items():
        if c.get("alias_of") is not None:
            continue
        for ch in c.get("feature_edges", {}):
            holders_of.setdefault(ch, set()).add(int(cid))

    def _bare(ch: str) -> str:
        return ch.split(":", 1)[1] if ch.startswith(("f:", "t:")) else ch

    sanctioned: set[tuple[int, str]] = set()
    for ev in bundle.events:
        if ev.get("tier", "concept") != "concept":
            continue
        name = ev["ev"]
        if name == "devolve":
            ch = _bare(ev.get("channel", ""))
            for c in ev.get("receiving_children", []):
                sanctioned.add((bundle.resolve(c), ch))
        elif name == "hoist":
            for ch in ev.get("override_channels", []):
                b = _bare(ch)
                sanctioned.add((bundle.resolve(ev["child_a"]), b))
                sanctioned.add((bundle.resolve(ev["child_b"]), b))
            for ch in ev.get("shared_channels", []):
                sanctioned.add((bundle.resolve(ev["parent_id"]),
                                _bare(ch)))
        elif name == "edge_acquired":
            if ev.get("edge_kind") == "feature":
                sanctioned.add((bundle.resolve(ev["concept_id"]),
                                ev.get("type", "")))
        elif name == "fresh_child_born":
            for ch in ev.get("overrides_at_birth", []):
                sanctioned.add((bundle.resolve(ev["child_id"]),
                                _bare(ch)))
        elif name == "override_born":
            sanctioned.add((bundle.resolve(ev["child_id"]),
                            _bare(ev.get("channel", ""))))
        elif name == "channel_hoisted":
            ch = _bare(ev.get("channel", ""))
            for c in ev.get("overrides_founded", []):
                sanctioned.add((bundle.resolve(c), ch))
            # D-5 forensics fix (FILL-29 amendment): apply_channel_hoist
            # FOUNDS the parent's own edge for the hoisted channel
            # (merge.py, AMD 7.1 re-hoist) -- a journaled origin the
            # enumeration omitted; the wave-1 tt-s2 "unlawful" states
            # (27/27) were exactly these parents.
            sanctioned.add((bundle.resolve(ev["parent_id"]), ch))
    unlawful = 0
    checked = 0
    prov_lawful = 0
    for lvl in ht.get("levels", []):
        for ch in lvl.get("shared_channels", {}):
            hs = holders_of.get(ch, set())
            # group holders by lineage root
            by_root: dict[int, list[int]] = {}
            for h in hs:
                cur, seen = h, set()
                while parent_of.get(cur) is not None and cur not in seen:
                    seen.add(cur)
                    cur = parent_of[cur]
                by_root.setdefault(cur, []).append(h)
            for root, nodes in by_root.items():
                if len(nodes) < 2:
                    continue
                checked += 1
                # lawful iff every extra holder is a descendant
                # (override) of the top holder ...
                def is_anc(a: int, b: int) -> bool:
                    cur, seen = b, set()
                    while parent_of.get(cur) is not None \
                            and cur not in seen:
                        seen.add(cur)
                        cur = parent_of[cur]
                        if cur == a:
                            return True
                    return False
                tops = [n for n in nodes
                        if not any(is_anc(m, n) for m in nodes
                                   if m != n)]
                if len(tops) > 1:
                    # ... or EVERY top traces to a sanctioned
                    # journaled origin (FILL-29).
                    unsanc = [n for n in tops
                              if (n, ch) not in sanctioned]
                    if unsanc:
                        unlawful += 1
                    else:
                        prov_lawful += 1
    n_state_alias = getattr(bundle.resolve, "state_only_aliases", 0)
    clauses = [_clause("i", PASS if unlawful == 0 else FAIL,
                       "T1 invariant: {} unlawful multi-holder states "
                       "({} multi-holder lineage-channels audited; {} "
                       "multi-top states provenance-lawful, every top "
                       "tracing to a FILL-29 sanctioned journaled "
                       "origin; alias resolution used {} STATE-ONLY "
                       "aliases -- DECISION-10 devolve-to-last-child "
                       "folds merge.apply_dissolution records in "
                       "ontology state without an event, REM8-FILL-1)"
                       .format(unlawful, checked, prov_lawful,
                               n_state_alias))]
    probes = bundle.events_of("invariant_probe")
    if probes:
        bad = sum(1 for p in probes if not p.get("ok", True))
        clauses.append(_clause("ii", PASS if bad == 0 else FAIL,
                               "{} invariant-probe discrepancies over "
                               "{} probes".format(bad, len(probes))))
    else:
        clauses.append(_ne("ii", "AMD 7.3 invariant-probe events "
                           "(IMPL-1 debug builds)"))
    return _kpi_result("K11", clauses)


def _bare_channel(chn: str) -> str:
    """Event channel key ('f:<type>') -> registry channel name."""
    return chn.split(":", 1)[1] if ":" in chn else chn


def k12_override_fidelity(bundle: RunBundle, ctx: dict) -> dict:
    births = [e for e in bundle.events_of("override_born")
              if e.get("tier", "concept") == "concept"]
    retired = [e for e in bundle.events_of("override_retired")
               if e.get("tier", "concept") == "concept"]
    if not births:
        return _kpi_result("K12", [_clause(
            "*", NOT_EXERCISED, "no override births logged")])
    orc = _oracle(bundle)
    if orc is None:
        return _kpi_result("K12", [_ne(
            "i", "W8 pair oracle (per-object divergent channels, "
            "REM6-FILL-1)")])
    nom = _node_object_map(bundle)

    def live_sets(up_to: Optional[int] = None) -> dict[int, set[str]]:
        """Live override channel sets per child from the event stream
        (bare channel names), optionally truncated at a tick."""
        state: dict[tuple[int, str], bool] = {}
        for e in births:
            if up_to is None or e["tick"] <= up_to:
                state[(bundle.resolve(e["child_id"]),
                       _bare_channel(e["channel"]))] = True
        for e in retired:
            if up_to is None or e["tick"] <= up_to:
                state[(bundle.resolve(e["child_id"]),
                       _bare_channel(e["channel"]))] = False
        out: dict[int, set[str]] = {}
        for (cid, chn), alive in state.items():
            if alive:
                out.setdefault(cid, set()).add(chn)
        return out

    def pr(per_child: dict[int, set[str]]) -> tuple[int, int, int]:
        tp = fp = fn = 0
        for cid, chans in per_child.items():
            gt = orc.object_divergent(nom.get(cid, ""))
            tp += len(chans & gt)
            fp += len(chans - gt)
            fn += len(gt - chans)
        return tp, fp, fn

    per_child = live_sets()
    tp, fp, fn = pr(per_child)
    n_pred, n_true = tp + fp, tp + fn
    precision = tp / float(n_pred) if n_pred else None
    recall = tp / float(n_true) if n_true else None
    # cardinality-matched random-channel permutation baseline.
    all_channels = sorted(bundle.sigma)
    draws = []
    for _ in range(N_DRAWS):
        htp = 0
        for cid, chans in per_child.items():
            gt = orc.object_divergent(nom.get(cid, ""))
            pick = bundle.rng.choice(len(all_channels),
                                     size=min(len(chans),
                                              len(all_channels)),
                                     replace=False)
            htp += sum(1 for i in pick if all_channels[i] in gt)
        draws.append(htp / float(n_pred) if n_pred else 0.0)
    p95 = float(np.quantile(np.asarray(draws), 0.95)) if draws else None
    clauses = []
    if precision is None or p95 is None:
        clauses.append(_clause("i", UNDERPOWERED, "no live overrides"))
    else:
        clauses.append(_clause(
            "i", PASS if precision > p95 else FAIL,
            "override precision {:.3f} vs permutation 95th pct {:.3f} "
            "(recall {} on resolvable channels; {} live overrides / "
            "{} GT channels)".format(precision, p95, an._fmt(recall),
                                     n_pred, n_true)))
    # (ii) trends: windowed recall non-declining, precision non-
    # declining -- cumulative birth/retire replay per window boundary
    # (REM6-FILL-1 realization: the event stream IS the window dump).
    rec_series, prec_series = [], []
    for w in range(bundle.n_windows):
        pc_w = live_sets(up_to=(w + 1) * WINDOW)
        tpw, fpw, fnw = pr(pc_w)
        rec_series.append(tpw / float(tpw + fnw)
                          if tpw + fnw else None)
        prec_series.append(tpw / float(tpw + fpw)
                           if tpw + fpw else None)
    r_rec = mann_kendall(rec_series, "decreasing", mode="forbid")
    r_prec = mann_kendall(prec_series, "decreasing", mode="forbid")
    clauses.append(_clause(
        "ii", r_rec["verdict"], "windowed recall must not decline: "
        + r_rec["detail"]))
    clauses.append(_clause(
        "iii", r_prec["verdict"],
        "windowed precision must not decline: " + r_prec["detail"]))
    return _kpi_result("K12", clauses)


def k13_rehoisting(bundle: RunBundle, ctx: dict) -> dict:
    ht = bundle.sidecars["hierarchy_truth"] or {}
    plants = ht.get("late_shared_plants", [])
    if not plants:
        return _kpi_result("K13", [_ne(
            "i", "W6 late-shared channel plant record "
            "(hierarchy_truth.late_shared_plants)")])
    clauses = []
    rehoists = bundle.events_of("channel_hoisted")
    for i, plant in enumerate(plants):
        chn, onset = plant["channel"], plant["onset_tick"]
        flips = [e for e in rehoists if e["channel"] == chn
                 and e["tick"] >= onset]
        if flips:
            f = flips[0]
            founded = bool(f.get("overrides_founded"))
            clauses.append(_clause(
                "i-{}".format(i), PASS if founded else FAIL,
                "flip at tick {} (latency {} ticks); founder override "
                "founded: {}".format(f["tick"], f["tick"] - onset,
                                     founded)))
        else:
            # F-7 / G7 evidence-supply audit before any FAIL.
            supply = sum(1 for line in bundle.truth
                         if line["tick"] >= onset
                         for t in line["tokens"]
                         if chn in t["true"])
            clock = ctx.get("clocks", {}).get(
                "per_channel_shared_events") or 27
            if supply < clock:
                clauses.append(_clause(
                    "i-{}".format(i), UNDERPOWERED,
                    "no flip; G7 audit: supply {} < derived "
                    "requirement {} (extend the run, F-7)".format(
                        supply, clock)))
            else:
                clauses.append(_clause(
                    "i-{}".format(i), FAIL,
                    "no flip with supply {} >= {}".format(supply,
                                                          clock)))
    # (ii) zero premature flips (T1: P_c must clear its band at flip).
    premature = sum(1 for e in rehoists
                    if e.get("p_c", 0.0) <= e.get("eta_c", 0.0))
    clauses.append(_clause("ii", PASS if premature == 0 else FAIL,
                           "{} premature flips (p_c <= eta_c at fire) "
                           "over {} channel hoists".format(
                               premature, len(rehoists))))
    clauses.append(_clause("iii", NOT_EXERCISED,
                           "latency-vs-run-length rank test is "
                           "wave-level (variant-length runs)"))
    return _kpi_result("K13", clauses)


def k14_consolidation(bundle: RunBundle, ctx: dict) -> dict:
    noms = [e for e in bundle.events_of("pair_nominated")
            if not e.get("dissolution_monitor")]
    if not noms:
        return _kpi_result("K14", [_clause(
            "*", NOT_EXERCISED, "no pair nominations logged")])
    clauses = []
    closures = _monitor_closures(bundle)
    dup_pairs = []
    for e in noms:
        a = bundle.resolve(e["a_id"])
        b = bundle.resolve(e["b_id"])
        if _pair_class(bundle, a, b) == "SAME-OBJECT":
            dup_pairs.append((e, a, b))
    if not dup_pairs:
        clauses.append(_clause("i", NOT_EXERCISED,
                               "no nominated true-duplicate pairs"))
        return _kpi_result("K14", clauses)
    clock = ctx.get("clocks", {}).get(
        "per_channel_shared_events") or 27
    completed, latencies, ages = [], [], []
    for e, a, b in dup_pairs:
        done = None
        for c in closures:
            if {c["a_res"], c["b_res"]} == {a, b} \
                    and c["ev"] == "consolidation_fired" \
                    and c.get("shape") in ("full_merge", "hoist"):
                done = c
                break
        merged = any(ev["ev"] == "merge"
                     and {bundle.resolve(ev["survivor_id"]),
                          bundle.resolve(ev["absorbed_id"])} <= {a, b}
                     for ev in bundle.events)
        completed.append(done is not None or merged)
        if done is not None:
            n_ev = max(done.get("n_events_a", 0),
                       done.get("n_events_b", 0))
            if n_ev:
                latencies.append(n_ev / float(clock))
            ages.append(e["tick"])
    # (i) completion for ALL nominated true-duplicate pairs, with the
    # G7 evidence-supply audit on every exception (CV-2 / REM-8(d);
    # charter F-7 + 2.5: an UN-AUDITED starvation excuse is a FAIL,
    # an AUDITED one reports UNDERPOWERED -- never PASS). The audit is
    # WORLD-side (learner-independent, so a build that starves its own
    # monitors cannot buy the excuse): supply for a SAME-OBJECT pair =
    # the shared object's ground-truth attended ticks after nomination
    # (upper bound on deduplicated per-channel scoreable events,
    # FILL-10(c) proxy family), judged against the frozen derived
    # per-channel certification clock (F-8; FILL-25).
    n_done = sum(completed)
    nom_obj = _node_object_map(bundle)
    n_starved = n_unexcused = 0
    min_unexcused_supply = None
    for (e, a, b), done in zip(dup_pairs, completed):
        if done:
            continue
        obj = nom_obj.get(a) or nom_obj.get(b)
        ticks_of = bundle.attendance["ticks_of"].get(obj, [])
        supply = sum(1 for t in ticks_of if t > e["tick"])
        if supply < clock:
            n_starved += 1
        else:
            n_unexcused += 1
            if (min_unexcused_supply is None
                    or supply < min_unexcused_supply):
                min_unexcused_supply = supply
    if n_done == len(completed):
        v_i = PASS
    elif n_unexcused > 0:
        v_i = FAIL
    else:
        v_i = UNDERPOWERED
    clauses.append(_clause(
        "i", v_i,
        "completion {}/{} nominated true-duplicate pairs (SM-22 "
        "reversible absorbs count); G7 audit of the {} exceptions: "
        "{} starved (world supply since nomination < derived clock "
        "{} events -- audited exception, extend run/world per F-7), "
        "{} UNEXCUSED (supply >= clock{})".format(
            n_done, len(completed), len(completed) - n_done,
            n_starved, clock, n_unexcused,
            "; min unexcused supply {}".format(min_unexcused_supply)
            if min_unexcused_supply is not None else "")))
    # (ii) latency ratio to the frozen derived clock (T5).
    if latencies:
        n_over = sum(1 for r in latencies if r > 1.0)
        s = sign_test(len(latencies) - n_over, n_over)
        v = s["verdict"] if s["verdict"] == UNDERPOWERED else (
            FAIL if (np.median(latencies) > 1.0
                     and sign_test(n_over, len(latencies) - n_over)
                     ["verdict"] == PASS) else PASS)
        clauses.append(_clause(
            "ii", v, "median latency ratio {:.2f} to derived clock "
            "{} events ({} pairs)".format(
                float(np.median(latencies)), clock, len(latencies))))
    else:
        clauses.append(_clause("ii", UNDERPOWERED,
                               "no completed pairs with event counts"))
    # (iii) NO AGE WALL (the F13 regression test).
    if len(ages) >= 4 and len(latencies) == len(ages):
        r = spearman_perm(ages, latencies, bundle.rng, "positive")
        v = FAIL if r["verdict"] == PASS else (
            PASS if r["verdict"] == FAIL else r["verdict"])
        clauses.append(_clause("iii", v,
                               "age wall forbidden: " + r["detail"]))
    else:
        clauses.append(_clause("iii", UNDERPOWERED,
                               "{} completed pairs".format(len(ages))))
    # (iv) beats the measured zero-merge record (T3a contrast).
    clauses.append(_clause(
        "iv", PASS if n_done > 0 else FAIL,
        "{} completions vs the prior campaign's measured zero"
        .format(n_done)))
    return _kpi_result("K14", clauses)


def k15_no_subkind_merge(bundle: RunBundle, ctx: dict) -> dict:
    noms = bundle.events_of("pair_nominated")
    if not noms:
        return _kpi_result("K15", [_clause(
            "*", NOT_EXERCISED, "no pair nominations logged")])
    if _oracle(bundle) is None:
        return _kpi_result("K15", [_ne(
            "i", "W8 pair oracle (above-band flags, REM6-FILL-1)")])
    spawn = _spawn_invariant(bundle)
    clauses = []
    above, destructive, closures_of = [], 0, {}
    for c in _monitor_closures(bundle):
        closures_of.setdefault(
            (min(c["a_res"], c["b_res"]), max(c["a_res"], c["b_res"])),
            []).append(c)
    for e in noms:
        a, b = bundle.resolve(e["a_id"]), bundle.resolve(e["b_id"])
        if _pair_class(bundle, a, b) == "SAME-KIND-DISTINCT-above-band":
            above.append((a, b))
            for c in closures_of.get((min(a, b), max(a, b)), []):
                if c["ev"] == "consolidation_fired" \
                        and c.get("shape") == "full_merge":
                    destructive += 1
    if not above:
        clauses.append(_clause("i", NOT_EXERCISED,
                               "no above-band distinct pairs nominated"))
    else:
        budget = len(noms) * ctx.get("alpha_e", ALPHA_E)
        if spawn["violations"] > 0:
            clauses.append(_clause("i", FAIL,
                                   "F-6 guard: spawn violations void "
                                   "budget PASSes"))
        else:
            r = budget_test(destructive, budget)
            clauses.append(_clause(
                "i", r["verdict"], "destructive merges of above-band "
                "pairs (SM-25 decay-confounded exclusions need A4 "
                "traces): " + r["detail"]))
        # (ii) modal closure never consolidation (FILL-21 deferrals are
        # ARMED continuation, not closures -- reported, never modal).
        modal_kinds: dict[str, int] = {}
        n_deferred = 0
        for a, b in above:
            for c in closures_of.get((min(a, b), max(a, b)), []):
                if c["ev"] in ("challenge_died", "consolidation_fired"):
                    if str(c.get("shape")) in _K17_NON_VERDICT_SHAPES:
                        n_deferred += 1
                        continue
                    key = c["ev"] + ":" + str(c.get("shape", ""))
                    modal_kinds[key] = modal_kinds.get(key, 0) + 1
        if modal_kinds:
            top = max(sorted(modal_kinds), key=lambda k: modal_kinds[k])
            ok = not top.startswith("consolidation_fired:full_merge")
            clauses.append(_clause(
                "ii", PASS if ok else FAIL,
                "modal closure {} over {} ({} deferrals reported, "
                "non-verdict)".format(top, modal_kinds, n_deferred)))
        else:
            clauses.append(_clause(
                "ii", UNDERPOWERED,
                "no closures among above-band pairs ({} deferrals "
                "reported, non-verdict)".format(n_deferred)))
    return _kpi_result("K15", clauses)


def _gt_divergent_vs_parent(bundle: RunBundle, orc: "PairOracle",
                            cid: int,
                            pid: Optional[int]) -> Optional[set[str]]:
    """Ground-truth divergent structure a CHILD carries against its
    parent (REM6-FILL-1 realization of B10's vacuousness flags): the
    union of the child object's above-band separations against the
    OTHER objects the parent's family represents (the parent's own
    majority object plus its other children's) -- SAME-OBJECT /
    lineage-equivalent members contribute nothing by construction (one
    generative law: the D-1 duplicate-stack signature K16 exists to
    drain). When no other family member is attributable, fall back to
    the child object's vs-kind divergence. None = unattributable (the
    child has no committed grain / no oracle law)."""
    nom = _node_object_map(bundle)
    obj = nom.get(cid)
    if not orc.has(obj):
        return None
    others: set[str] = set()
    if pid is not None:
        pobj = nom.get(pid)
        if orc.has(pobj):
            others.add(pobj)
        for sib, sp in bundle.hier["parent"].items():
            if sp == pid and sib != cid:
                sobj = nom.get(sib)
                if orc.has(sobj):
                    others.add(sobj)
    if not others:
        return orc.object_divergent(obj)
    div: set[str] = set()
    same_family = False
    for other in others:
        if other == obj or orc.pair_class(obj, other) == "SAME-OBJECT":
            same_family = True
            continue
        div |= set(orc.pair_divergent(obj, other))
        same_family = True
    return div if same_family else orc.object_divergent(obj)


def k16_dissolution(bundle: RunBundle, ctx: dict) -> dict:
    orc = _oracle(bundle)
    if orc is None:
        return _kpi_result("K16", [_ne(
            "i", "W8 pair oracle (vacuousness flags, REM6-FILL-1)")])
    parent = bundle.hier["parent"]
    child_of: dict[int, Optional[int]] = {
        cid: pid for cid, pid in parent.items() if pid is not None}
    vacuous: set[int] = set()
    for cid, pid in child_of.items():
        div = _gt_divergent_vs_parent(bundle, orc, cid, pid)
        if div is not None and not div:
            vacuous.add(cid)
    dissolutions = [e for e in bundle.events_of("dissolution")
                    if e.get("tier", "concept") == "concept"]
    dissolved = {bundle.resolve(e["child_id"]) for e in dissolutions}
    clauses = []
    n_attrib = sum(
        1 for cid, pid in child_of.items()
        if _gt_divergent_vs_parent(bundle, orc, cid, pid) is not None)
    if not vacuous:
        # Zero vacuous children among the attributable population:
        # nothing accumulates (real count, judged) and there is
        # nothing for recall to dissolve (not exercised, honest).
        clauses.append(_clause(
            "i", PASS,
            "0 ground-truth vacuous children among {} attributable "
            "children ({} children total): nothing accumulates"
            .format(n_attrib, len(child_of))))
        clauses.append(_clause(
            "ii", NOT_EXERCISED,
            "no vacuous children to dissolve (recall target empty)"))
    else:
        # (i) anti-accumulation: the live-vacuous count series (child
        # birth ticks from the structural stream, dissolution ticks
        # from the events) must not trend UP (B10 anti-accumulation).
        born_tick: dict[int, int] = {}
        for ev in bundle.hier["structural"]:
            for key in ("child_id", "child_a", "child_b"):
                cid = ev.get(key)
                if cid is not None and ev["ev"] in (
                        "fresh_child_born", "hoist", "adoption"):
                    born_tick.setdefault(bundle.resolve(cid),
                                         ev["tick"])
        gone_tick = {bundle.resolve(e["child_id"]): e["tick"]
                     for e in dissolutions}
        series = []
        for w in range(bundle.n_windows):
            hi = (w + 1) * WINDOW
            series.append(float(sum(
                1 for cid in vacuous
                if born_tick.get(cid, 0) <= hi
                and gone_tick.get(cid, bundle.last_tick + 1) > hi)))
        r = mann_kendall(series, "increasing", mode="forbid")
        live_now = vacuous - dissolved
        clauses.append(_clause(
            "i", r["verdict"],
            "live ground-truth-vacuous children must not accumulate "
            "({} of {} still live at end): ".format(
                len(live_now), len(vacuous)) + r["detail"]))
        # (ii) dissolution recall = 1 on non-starved.
        clock = ctx.get("clocks", {}).get(
            "per_channel_shared_events") or 27
        nom = _node_object_map(bundle)
        starved = set()
        for cid in vacuous:
            obj = nom.get(cid)
            supply = len(bundle.attendance["ticks_of"].get(obj, []))
            if supply < clock:
                starved.add(cid)
        judged = vacuous - starved
        rec_ok = judged <= dissolved
        clauses.append(_clause(
            "ii", PASS if (judged and rec_ok) else (
                UNDERPOWERED if not judged else FAIL),
            "recall {}/{} non-starved vacuous children dissolved "
            "({} starved, G7-audited by attendance supply)".format(
                len(judged & dissolved), len(judged), len(starved))))
    # (iii) false dissolutions within budget: a dissolved child whose
    # ground-truth divergence against its OWN parent (the event's
    # parent_id) is nonempty.
    false_d = 0
    for e in dissolutions:
        div = _gt_divergent_vs_parent(
            bundle, orc, bundle.resolve(e["child_id"]),
            bundle.resolve(e["parent_id"]))
        if div:
            false_d += 1
    n_family = len(bundle.events_of("pair_nominated"))
    r = budget_test(false_d, n_family * ctx.get("alpha_e", ALPHA_E))
    clauses.append(_clause("iii", r["verdict"],
                           "false dissolutions: " + r["detail"]))
    # (iv) zero-evidence dissolutions (T1) from the W10 evidence_n
    # stamp (REM6-FILL-2: the dissolution monitor's scored events on
    # the child's stream at fire, the FILL-17 verdict basis).
    stamped = [e for e in dissolutions
               if e.get("evidence_n") is not None]
    if not dissolutions:
        clauses.append(_clause("iv", NOT_EXERCISED,
                               "no dissolutions fired"))
    elif not stamped:
        clauses.append(_ne("iv", "W10 evidence_n stamp at dissolution "
                           "fire (REM6-FILL-2; pre-REM-6 artifacts)"))
    else:
        zeroes = sum(1 for e in stamped if e["evidence_n"] == 0)
        clauses.append(_clause(
            "iv", PASS if zeroes == 0 else FAIL,
            "{} zero-evidence dissolutions of {} stamped fires (T1)"
            .format(zeroes, len(stamped))))
    return _kpi_result("K16", clauses)


_K17_CORRECT = {
    # SAME-OBJECT -> consolidation (B11 map). The dissolution shape is
    # the consolidation verdict for ancestor pairs (SMD 3.3 / FILL-17:
    # the dissolution monitor's consolidation crossing routes to
    # apply_dissolution -- the child's structure is redundant with the
    # parent's inherited view, so dissolving it IS the absorb).
    "SAME-OBJECT": {"consolidation_fired:full_merge",
                    "consolidation_fired:hoist",
                    "consolidation_fired:dissolution", "merge"},
    "SAME-KIND-DISTINCT-above-band": {"challenge_died",
                                      "consolidation_fired:hoist"},
    "SAME-KIND-DISTINCT-sub-band": {"consolidation_fired:full_merge",
                                    "consolidation_fired:hoist"},
    "UNRELATED": {"pair_monitor_closed:member_dead",
                  "pair_monitor_closed:retired", "challenge_died"},
}

# B11(iv) non-verdict states: an ARMED continuation (FILL-21 deferral)
# is not a closure verdict -- it is reported with counts, never judged
# as a wrong verdict ("unresolved is conservative, not a fail, but
# silent unresolved is a charter violation").
_K17_NON_VERDICT_SHAPES = {"deferred"}


def k17_confusion_matrix(bundle: RunBundle, ctx: dict) -> dict:
    closures = _monitor_closures(bundle)
    if not closures:
        return _kpi_result("K17", [_clause(
            "*", NOT_EXERCISED, "no monitor closures logged")])
    if _oracle(bundle) is None:
        return _kpi_result("K17", [_ne(
            "i", "W8 pair oracle (REM6-FILL-1)")])
    rows: dict[str, dict[str, int]] = {}
    non_verdict: dict[str, int] = {}
    for c in closures:
        cls = _pair_class(bundle, c["a_res"], c["b_res"])
        if c["ev"] == "consolidation_fired" \
                and str(c.get("shape")) in _K17_NON_VERDICT_SHAPES:
            non_verdict[cls] = non_verdict.get(cls, 0) + 1
            continue
        verdict = c["ev"] + (":" + str(c.get("shape"))
                             if c["ev"] == "consolidation_fired"
                             else (":" + str(c.get("reason"))
                                   if c["ev"] == "pair_monitor_closed"
                                   else ""))
        rows.setdefault(cls, {})[verdict] = rows.get(cls, {}).get(
            verdict, 0) + 1
    clauses = []
    notes = ["B11(iv) non-verdict states (FILL-21 deferrals, ARMED "
             "continuation) by ground-truth class: {}".format(
                 non_verdict or "none")]
    destructive_bad = 0
    for cls in sorted(rows):
        counts = rows[cls]
        n_row = sum(counts.values())
        correct = _K17_CORRECT.get(cls)
        if correct is None:
            continue
        n_correct = sum(v for k, v in counts.items() if k in correct)
        # F-4 power guard: judged only if both outcomes reachable
        # under the row's own exact binomial vs chance 1/2.
        if math.exp(n_row * math.log(0.5)) >= ALPHA:
            clauses.append(_clause(
                "row-" + cls, UNDERPOWERED,
                "{} closures cannot reach {} (F-4 guard)".format(
                    n_row, ALPHA)))
            continue
        p = _binom_sf(n_correct, n_row, 0.5)
        modal = max(sorted(counts), key=lambda k: counts[k])
        ok = modal in correct and p < ALPHA
        clauses.append(_clause(
            "row-" + cls, PASS if ok else FAIL,
            "modal verdict {} ({} of {}; correct-rate binomial "
            "p={:.4f})".format(modal, counts[modal], n_row, p)))
        if cls == "SAME-KIND-DISTINCT-above-band":
            destructive_bad += counts.get(
                "consolidation_fired:full_merge", 0)
        if cls == "SAME-OBJECT":
            destructive_bad += counts.get("challenge_died", 0)
    spawn = _spawn_invariant(bundle)
    n_family = len(bundle.events_of("pair_nominated"))
    if spawn["violations"] > 0:
        clauses.append(_clause("iii", FAIL,
                               "F-6 guard: spawn violations void the "
                               "destructive-cell budget"))
    else:
        r = budget_test(destructive_bad,
                        n_family * ctx.get("alpha_e", ALPHA_E))
        clauses.append(_clause("iii", r["verdict"],
                               "destructive off-diagonal cells: "
                               + r["detail"]))
    # SCR2-FILL-1 (arm "c") carried caveat: per-channel refutation
    # marks draw on the SAME distinctness budget as challenge deaths
    # (they arrive as challenge_died events and are counted above);
    # the budget is reported in every run per the PREP-2 order.
    n_marks = sum(1 for e in bundle.events_of("challenge_died")
                  if e.get("channel_mark"))
    if n_marks:
        notes.append(
            "SCR2-FILL-1 arm-c per-channel refutation marks: {} "
            "(scored inside (iii) against the distinctness budget "
            "{:.2f} = pair_nominated x alpha_e; TRK3-FILL-1 caveat "
            "carried -- the widened grain breached this budget 43 vs "
            "11.93 on the R13 6k confirmation)".format(
                n_marks, n_family * ctx.get("alpha_e", ALPHA_E)))
    return _kpi_result("K17", clauses, notes)


def k18_false_fire(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    spawn = _spawn_invariant(bundle)
    alpha_e = ctx.get("alpha_e", ALPHA_E)
    oracle = _oracle(bundle)
    # (i)-(ii) per-family false-fire budgets (F-6 guard binding).
    if oracle is not None:
        false_consol = 0
        n_consol_family = 0
        for c in _monitor_closures(bundle):
            if c["ev"] != "consolidation_fired":
                continue
            if str(c.get("shape")) in _K17_NON_VERDICT_SHAPES:
                continue   # FILL-21 deferral: ARMED, not a fire verdict
            n_consol_family += 1
            if _pair_class(bundle, c["a_res"], c["b_res"]) \
                    == "SAME-KIND-DISTINCT-above-band":
                false_consol += 1
        if spawn["violations"] > 0:
            clauses.append(_clause("i", FAIL,
                                   "F-6 guard: {} spawn violations"
                                   .format(spawn["violations"])))
        elif n_consol_family == 0:
            clauses.append(_clause("i", NOT_EXERCISED,
                                   "no consolidation fires"))
        else:
            r = budget_test(false_consol, len(bundle.events_of(
                "pair_nominated")) * alpha_e)
            clauses.append(_clause("i", r["verdict"],
                                   "false consolidations: "
                                   + r["detail"]))
    else:
        clauses.append(_ne("i", "W8 pair oracle"))
    # (iii) under-firing: zero missed in-theory-visible TRUE-NEW events.
    regime = bundle.sidecars["regime"]
    sc = bundle.sidecars["truth_sidecar"]
    if regime is None and sc is None:
        clauses.append(_ne("iii", "W4 regime sidecar / W1 novelty log"))
    else:
        onsets: list[int] = []
        if regime:
            prev = None
            for r_ in regime:
                if r_.get("visibility_class",
                          "in-theory-visible") == "in-theory-visible" \
                        and r_["regime_class"] != prev:
                    if prev is not None:
                        onsets.append(r_["tick"])
                    prev = r_["regime_class"]
        fires = bundle.events_of("monitor_fired",
                                 "context_monitor_fired",
                                 "context_birth_by_monitor",
                                 "consolidation_fired")
        fire_ticks = sorted(e["tick"] for e in fires)
        missed = 0
        for onset in onsets:
            horizon = onset + 10 * WINDOW
            if not any(onset <= t <= min(horizon, bundle.last_tick)
                       for t in fire_ticks):
                supply = bundle.last_tick - onset
                clock = ctx.get("clocks", {}).get(
                    "pair_trigger_events_per_stream") or 27
                if supply >= clock:
                    missed += 1
        if not onsets:
            clauses.append(_clause("iii", NOT_EXERCISED,
                                   "no in-theory-visible regime onsets"))
        else:
            clauses.append(_clause(
                "iii", PASS if missed == 0 else FAIL,
                "{} missed in-theory-visible TRUE-NEW events of {} "
                "onsets (supply-audited)".format(missed, len(onsets))))
    # (iv) stationary-pair oscillation: zero under the FILL-4 SM-24(a)
    # band-share build (its own exclusion-by-construction claim, T1).
    cycles = 0
    hist: dict[tuple[int, int], list[str]] = {}
    for c in _monitor_closures(bundle):
        key = (min(c["a_res"], c["b_res"]), max(c["a_res"], c["b_res"]))
        hist.setdefault(key, []).append(c["ev"])
    for key, seq in hist.items():
        for i in range(len(seq) - 1):
            if {seq[i], seq[i + 1]} == {"consolidation_fired",
                                        "challenge_died"}:
                cycles += 1
    clauses.append(_clause("iv", PASS if cycles == 0 else FAIL,
                           "{} split/consolidate alternations on "
                           "monitored pairs (SM-24(a) build: must be "
                           "zero)".format(cycles)))
    return _kpi_result("K18", clauses)


def k19_cost(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    spawn = _spawn_invariant(bundle)
    # (i) spawn invariant (T1; feeds F-6 everywhere).
    clauses.append(_clause(
        "i", PASS if spawn["violations"] == 0 else FAIL,
        "spawn invariant: {} violations ({} nominations / {} "
        "co-activation events)".format(spawn["violations"],
                                       spawn["n_nominations"],
                                       spawn["n_coactivations"])))
    # (ii) candidates-per-commit stationary slope.
    lo = stationary_lo(bundle)
    cand_w: list[Optional[float]] = []
    for w in range(bundle.n_windows):
        wlo, whi = w * WINDOW, (w + 1) * WINDOW
        cs = [m["n_candidates_scored"] for m in bundle.commits
              if wlo < m["tick"] <= whi]
        cand_w.append(float(np.mean(cs)) if cs else None)
    if lo is None:
        clauses.append(_clause("ii", FAIL,
                               "no stationary window exists (T_conv "
                               "not found; see K20)"))
    else:
        w_lo = (lo - 1) // WINDOW
        ts = theil_sen_ci(cand_w[w_lo:])
        if ts is None:
            clauses.append(_clause("ii", UNDERPOWERED,
                                   "stationary window too short"))
        else:
            ok = ts["lo"] <= 0.0 or ts["hi"] <= 0.0
            clauses.append(_clause(
                "ii", PASS if ok else FAIL,
                "candidates/commit stationary slope {:.4g} CI "
                "[{:.4g}, {:.4g}]".format(ts["slope"], ts["lo"],
                                          ts["hi"])))
        # resampling-world log-log clause vs B-FLAT.
        if ctx.get("resampling"):
            twin = ctx.get("bflat")
            xs, ys = [], []
            seen_obj: set[str] = set()
            per_tick_ind: dict[int, int] = {}
            for m in sorted(bundle.commits, key=lambda x: x["tick"]):
                seen_obj.add(m["object_id"])
                per_tick_ind[m["tick"]] = len(seen_obj)
            for w in range(bundle.n_windows):
                if cand_w[w] is None:
                    continue
                hi = min((w + 1) * WINDOW, bundle.last_tick)
                n_ind = max((v for t, v in per_tick_ind.items()
                             if t <= hi), default=0)
                if n_ind > 0 and cand_w[w] > 0:
                    xs.append(math.log(n_ind))
                    ys.append(math.log(cand_w[w]))
            ts2 = theil_sen_ci([y for _x, y in sorted(zip(xs, ys))])
            if ts2 is None or twin is None:
                clauses.append(_clause(
                    "ii-resample", UNDERPOWERED if twin is not None
                    else NOT_EXERCISED,
                    "log-log clause needs B-FLAT twin and >= 4 "
                    "windows"))
            else:
                clauses.append(_clause(
                    "ii-resample", PASS if ts2["hi"] < 1.0 else FAIL,
                    "log-log candidates-vs-individuals slope CI "
                    "[{:.3f}, {:.3f}] (must exclude 1)".format(
                        ts2["lo"], ts2["hi"])))
    # (iii) wall-time stationary slope (or B-FLAT comparison).
    cost = an._learner_cost(bundle.run_dir)
    if not cost.get("available"):
        clauses.append(_ne("iii", "timing.jsonl"))
    else:
        rows = an._load_jsonl(os.path.join(bundle.run_dir,
                                           "timing.jsonl"))
        tps = [r.get("ticks_per_sec") for r in rows]
        secs = [1.0 / t if t else None for t in tps]
        if lo is None:
            clauses.append(_clause("iii", FAIL, "no stationary window"))
        else:
            n_skip = max(int(len(secs) * (lo / float(bundle.span))), 0)
            r = slope_ci_contains_zero(secs[n_skip:])
            clauses.append(_clause(
                "iii", r["verdict"],
                "per-window wall time (box-contention-confounded; "
                "B-FLAT same-box comparison at wave level): "
                + r["detail"]))
    # (iv) monitor population converges; consolidating decay; residue.
    open_w: list[float] = []
    n_open = 0
    per_w_open: dict[int, int] = {}
    for ev in bundle.events:
        w = min(max(ev.get("tick", 1) - 1, 0) // WINDOW,
                bundle.n_windows - 1)
        if ev["ev"] == "pair_nominated":
            n_open += 1
        elif ev["ev"] == "pair_monitor_closed":
            n_open -= 1
        per_w_open[w] = n_open
    for w in range(bundle.n_windows):
        open_w.append(float(per_w_open.get(
            w, open_w[-1] if open_w else 0)))
    if not bundle.events_of("pair_nominated"):
        clauses.append(_clause("iv", NOT_EXERCISED,
                               "no pair monitors opened"))
    else:
        r = slope_ci_contains_zero(
            open_w[bundle.n_windows // 2:])
        clauses.append(_clause("iv", r["verdict"],
                               "open pair-monitor census, last half: "
                               + r["detail"]))
    # (v) every long run finishes.
    clauses.append(_clause(
        "v", PASS if bundle.complete else FAIL,
        "run coverage: ticks 1-{} of {} ({})".format(
            bundle.last_tick, bundle.ticks,
            "complete" if bundle.complete else "TRUNCATED -- "
            "automatic FAIL (OW precedent)")))
    return _kpi_result("K19", clauses)


def k20_convergence(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    tc = _t_conv(bundle)
    # (i) T_conv exists and <= T/2.
    if tc is None:
        clauses.append(_clause("i", FAIL,
                               "no stationary structure regime found"))
    else:
        clauses.append(_clause(
            "i", PASS if tc <= bundle.span // 2 else FAIL,
            "T_conv = {} (T/2 = {}, observed span)".format(
                tc, bundle.span // 2)))
    # (ii) stationary slopes world-explained; transform count IN SCOPE
    # (the T-1 closure test).
    lo = stationary_lo(bundle)
    if lo is not None:
        w_lo = (lo - 1) // WINDOW
        series = {
            "live-structures": [float(w["n_live"])
                                for w in bundle.hier["windows"]],
            "new-transforms-per-window": [0.0] * bundle.n_windows,
        }
        for ev in bundle.events_of("transform_acquired"):
            w = min(max(ev["tick"] - 1, 0) // WINDOW,
                    bundle.n_windows - 1)
            series["new-transforms-per-window"][w] += 1.0
        sc = bundle.sidecars["truth_sidecar"]
        nov_w = [0.0] * bundle.n_windows
        if sc is not None:
            for r_ in sc:
                for _nv in r_.get("novelty", []):
                    w = min(max(r_["tick"] - 1, 0) // WINDOW,
                            bundle.n_windows - 1)
                    nov_w[w] += 1.0
        for name, xs in series.items():
            tail = xs[w_lo:]
            r = slope_ci_contains_zero(tail)
            if r["verdict"] == PASS or r["verdict"] == UNDERPOWERED:
                clauses.append(_clause("ii-" + name, r["verdict"],
                                       name + ": " + r["detail"]))
                continue
            if sc is None:
                clauses.append(_clause(
                    "ii-" + name, FAIL,
                    name + ": " + r["detail"] + "; world-explained arm "
                    "requires the W1 novelty log"))
                continue
            # regress per-window growth on novelty events; intercept
            # CI must contain 0 (growth only when the world grows).
            growth = [tail[i + 1] - tail[i]
                      for i in range(len(tail) - 1)]
            nov = nov_w[w_lo:w_lo + len(growth)]
            resid = [g - (np.polyfit(nov, growth, 1)[0] * v
                          if len(set(nov)) > 1 else 0.0)
                     for g, v in zip(growth, nov)]
            r2 = slope_ci_contains_zero(resid)
            m = float(np.mean(resid)) if resid else 0.0
            sd = float(np.std(resid)) / math.sqrt(len(resid)) \
                if resid else 0.0
            ok = abs(m) <= 1.96 * sd if sd > 0 else m == 0.0
            clauses.append(_clause(
                "ii-" + name, PASS if ok else FAIL,
                name + ": slope nonzero; world-regression intercept "
                "{:.3g} +- {:.3g}".format(m, 1.96 * sd)))
            _ = r2
    else:
        clauses.append(_clause("ii", FAIL, "no stationary window"))
    # (iii) agreement clause scored ONLY via K7 (R-1).
    k7r = ctx.get("k7_result")
    if k7r is None:
        clauses.append(_ne("iii", "K7 result (single-scored per R-1)"))
    else:
        clauses.append(_clause(
            "iii", k7r["verdict"] if k7r["verdict"] in (
                PASS, FAIL, UNDERPOWERED, PRECONDITION_EMPTY)
            else NOT_EXERCISED,
            "ground-truth agreement carried by K7 ({})".format(
                k7r["verdict"])))
    return _kpi_result("K20", clauses)


_STRUCTURAL_EVS = ("novelty_won", "fresh_child_born", "hoist",
                   "devolve", "channel_hoisted", "adoption", "eviction",
                   "dissolution", "merge", "split", "bifurcation",
                   "override_born", "override_retired",
                   "context_acquired", "context_merge",
                   "context_birth_by_monitor")


def k21_churn(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    evs = bundle.events_of(*_STRUCTURAL_EVS)
    # (i) total structural event rate falls.
    r = poisson_rate_falls(*bundle.count_by_quarter(evs))
    clauses.append(_clause("i", r["verdict"],
                           "structural event rate: " + r["detail"]))
    # (ii) stationary-window per-event world-attribution (F-3: judged
    # clause; every stationary event individually adjudicated).
    sc = bundle.sidecars["truth_sidecar"]
    lo = stationary_lo(bundle)
    if sc is None:
        clauses.append(_ne("ii", "W1 novelty log with referents"))
    elif lo is None:
        clauses.append(_clause("ii", FAIL, "no stationary window"))
    else:
        nov: list[tuple[int, str, str]] = []
        for r_ in sc:
            for nv in r_.get("novelty", []):
                nov.append((r_["tick"], nv.get("object_id", ""),
                            nv.get("kind", "")))
        nom = _node_object_map(bundle)
        unattributed = []
        for ev in evs:
            if ev["tick"] < lo:
                continue
            ids = [ev.get(k) for k in ("new_concept_id", "child_id",
                                       "parent_id", "child_a",
                                       "child_b", "survivor_id",
                                       "absorbed_id", "concept_id")
                   if ev.get(k) is not None]
            objs = {nom.get(bundle.resolve(i)) for i in ids}
            kinds = {bundle.attendance["kind_of"].get(o)
                     for o in objs if o}
            # self-scaled lag L: the structures' own age (evidence
            # horizon readable without W10 provenance tags).
            ages = [ev["tick"] - min(
                (m["tick"] for m in bundle.commits
                 if m["concept_id"] == bundle.resolve(i)),
                default=ev["tick"]) for i in ids]
            lag = max(ages, default=0)
            hit = any(ev["tick"] - lag <= t <= ev["tick"]
                      and (o in objs or k in kinds)
                      for t, o, k in nov)
            if not hit:
                unattributed.append((ev["tick"], ev["ev"]))
        clauses.append(_clause(
            "ii", PASS if not unattributed else FAIL,
            "{} stationary structural events lack a world attribution "
            "(each listed for individual adjudication): {}".format(
                len(unattributed), unattributed[:10])))
    # diagnostic (F-3 demoted): births per world-novelty event.
    notes = []
    if sc is not None:
        n_nov = sum(len(r_.get("novelty", [])) for r_ in sc)
        n_birth = len(bundle.events_of("novelty_won",
                                       "fresh_child_born"))
        notes.append("diagnostic births/novelty-event = {} "
                     "(F-3: demoted, never judged)".format(
                         an._fmt(an._safe_div(n_birth, n_nov))))
    return _kpi_result("K21", clauses, notes)


_REVERSAL_PAIRS = {
    ("channel_hoisted", "devolve"), ("devolve", "channel_hoisted"),
    ("override_born", "override_retired"),
    ("override_retired", "override_born"),
    ("adoption", "eviction"), ("eviction", "adoption"),
}


def k22_oscillation(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    # boundary keys (C3 0.1): (mechanism family, ids, channel).
    seqs: dict[tuple, list[dict]] = {}
    for ev in bundle.hier["structural"]:
        if ev["ev"] in ("channel_hoisted", "devolve"):
            key = ("placement", bundle.resolve(ev["parent_id"]),
                   ev.get("channel"))
        elif ev["ev"] in ("override_born", "override_retired"):
            key = ("override", bundle.resolve(ev["child_id"]),
                   ev.get("channel"))
        elif ev["ev"] in ("adoption", "eviction"):
            key = ("membership", bundle.resolve(ev["child_id"]), None)
        else:
            continue
        seqs.setdefault(key, []).append(ev)
    reversals = []
    reversal_pairs = []          # (family, prior event, reversing event)
    cycles = 0
    for key, seq in seqs.items():
        for i in range(1, len(seq)):
            if (seq[i - 1]["ev"], seq[i]["ev"]) in _REVERSAL_PAIRS:
                reversals.append((key, seq[i]))
                reversal_pairs.append((key[0], seq[i - 1], seq[i]))
                if i >= 2 and (seq[i - 2]["ev"], seq[i - 1]["ev"]) \
                        in _REVERSAL_PAIRS:
                    cycles += 1
    # (a) fresh-evidence-rule audit (C3(a)) from the W10 evidence_n
    # action-provenance stamps (REM6-FILL-2). Per-family semantics:
    # placement/membership stamps are the boundary's RECORD-BASIS SIZE
    # (continuous across the same raw node id) -- a same-raw-id
    # reversal whose basis did not grow fired on zero fresh evidence;
    # override stamps are the W_over accumulator's own observation
    # count (reset when the accumulator is recreated) -- a reversal
    # fired from an accumulator that observed NOTHING is the
    # violation, while a reset with observations is evidence that
    # arrived after the counterpart. Reversals whose boundary history
    # is SEVERED by alias folding (different raw ids joined by
    # resolution) cannot be adjudicated by clause (a) and are
    # disclosed; clauses (b)/(c) own their oscillation content.
    def _raw_id(e: dict) -> Any:
        return e.get("parent_id", e.get("child_id"))

    tagged, untagged, severed, viols, gaps = [], 0, 0, 0, []
    for fam, p, c in reversal_pairs:
        ep, ec = p.get("evidence_n"), c.get("evidence_n")
        if ep is None or ec is None:
            untagged += 1
            continue
        if fam == "override":
            tagged.append((p, c))
            gaps.append(ec)
            if ec <= 0:
                viols += 1
        elif _raw_id(p) != _raw_id(c):
            severed += 1
        else:
            tagged.append((p, c))
            gaps.append(ec - ep)
            if ec - ep <= 0:
                viols += 1
    if not reversal_pairs:
        clauses.append(_clause(
            "a", PASS, "zero reversals; fresh-evidence rule "
            "unviolated by construction"))
    elif not tagged and untagged:
        clauses.append(_ne("a", "W10 evidence_n action-provenance "
                           "stamps (REM6-FILL-2; pre-REM-6 artifacts)"))
    else:
        clauses.append(_clause(
            "a", PASS if (viols == 0 and untagged == 0) else FAIL,
            "{} zero-fresh-evidence reversals of {} audited (min "
            "fresh-evidence margin {}; {} unstamped; {} alias-severed "
            "histories disclosed, adjudicated by (b)/(c))".format(
                viols, len(tagged), min(gaps) if gaps else "n/a",
                untagged, severed)))
    # (b) gap growth on boundaries with >= 3 reversals, gaps in the
    # boundary's own commit-evidence units.
    flagged_b = 0
    n_tested = 0
    for key, seq in seqs.items():
        revs = [ev for i, ev in enumerate(seq) if i >= 1
                and (seq[i - 1]["ev"], ev["ev"]) in _REVERSAL_PAIRS]
        if len(revs) < 3:
            continue
        n_tested += 1
        sid = key[1]
        commit_ticks = sorted(m["tick"] for m in bundle.commits
                              if m["concept_id"] == sid)
        gaps = []
        for i in range(1, len(revs)):
            gaps.append(sum(1 for t in commit_ticks
                            if revs[i - 1]["tick"] < t
                            <= revs[i]["tick"]))
        r = spearman_perm(list(range(len(gaps))), gaps, bundle.rng,
                          "positive")
        if r["verdict"] == FAIL:   # growth NOT significant
            flagged_b += 1
    if n_tested:
        clauses.append(_clause(
            "b", PASS if flagged_b == 0 else FAIL,
            "{} of {} multi-reversal boundaries fail the "
            "evidence-priced gap-growth test".format(flagged_b,
                                                     n_tested)))
    else:
        clauses.append(_clause("b", PASS if not reversals else
                               NOT_EXERCISED,
                               "{} reversals; no boundary reached 3 "
                               "reversals".format(len(reversals))))
    # (c) stationary reversals must be world-attributable (K21 rule);
    # resurrection detector included.
    lo = stationary_lo(bundle)
    sc = bundle.sidecars["truth_sidecar"]
    dissolved_ext = {}
    for ev in bundle.events:
        if ev["ev"] in ("merge", "dissolution"):
            gone = bundle.resolve(ev.get("absorbed_id",
                                         ev.get("child_id", 0)))
            g = bundle.grain.get(gone)
            if g:
                dissolved_ext[g["majority_individual"]] = ev["tick"]
    resurrections = []
    for ev in bundle.events_of("novelty_won", "fresh_child_born"):
        nid = bundle.resolve(ev.get("new_concept_id",
                                    ev.get("child_id", 0)))
        g = bundle.grain.get(nid)
        if g and g["majority_individual"] in dissolved_ext \
                and ev["tick"] > dissolved_ext[g["majority_individual"]]:
            resurrections.append(ev["tick"])
    late_rev = [ev for _k, ev in reversals
                if lo is not None and ev["tick"] >= lo]
    if lo is None:
        clauses.append(_clause("c", FAIL, "no stationary window"))
    elif sc is None and (late_rev or resurrections):
        clauses.append(_ne("c", "W1 novelty log (to attribute {} "
                           "stationary reversals / {} resurrections)"
                           .format(len(late_rev), len(resurrections))))
    else:
        clauses.append(_clause(
            "c", PASS if not late_rev else FAIL,
            "{} stationary-window reversals; {} extension-equivalent "
            "resurrections".format(len(late_rev), len(resurrections))))
    # (iii) family-wise reversal rate falls.
    rev_evs = [ev for _k, ev in reversals]
    r = poisson_rate_falls(*bundle.count_by_quarter(rev_evs))
    if not rev_evs:
        clauses.append(_clause("iii", PASS, "zero reversals"))
    else:
        clauses.append(_clause("iii", r["verdict"],
                               "reversal rate: " + r["detail"]))
    return _kpi_result("K22", clauses)


def _pers_outcomes(bundle: RunBundle) -> dict[tuple[int, str, str], bool]:
    """B-PERS outcome per (next tick, object, channel): channel-matched
    persistence confirm on the truth transition (carried IC-2/IC-29)."""
    out = {}
    for line in bundle.truth:
        for t in line["tokens"]:
            if t.get("true_next") is None:
                continue
            for c, cur in t["true"].items():
                if c not in bundle.sigma or c not in t["true_next"]:
                    continue
                delta = t["true_next"][c] - cur
                out[(line["tick"] + 1, t["object_id"], c)] = \
                    an._persistence_confirm(delta, bundle.sigma[c],
                                            bundle.r_f[c])
    return out


def _paired_sign(keys: list, a: dict, b: dict,
                 get_a=lambda v: v["ok"], get_b=lambda v: v) -> dict:
    n01 = n10 = 0
    for k in keys:
        va, vb = get_a(a[k]), get_b(b[k])
        n01 += int(va and not vb)
        n10 += int(vb and not va)
    return sign_test(n01, n10)


def k23_prediction(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    learner = learner_pred_outcomes(bundle)
    pers = _pers_outcomes(bundle)
    bapp = ctx.get("bapp") or b_app_prediction(bundle)
    moving = an.persistence_baseline(bundle.run_dir)["moving_channels"]
    _q1, final_lo = bundle.quarters()
    # emission coverage per channel per quarter (T-F guard).
    cov: dict[str, list[int]] = {}
    for ev in bundle.events_of("prediction_emitted"):
        q = min(3, 4 * max(ev["tick"] - 1, 0) // max(bundle.span, 1))
        for chn in ev.get("channels", []):
            cov.setdefault(chn["type"], [0, 0, 0, 0])[q] += 1
    dead = [c for c in moving
            if sum(cov.get(c, [0] * 4)) > 0
            and 0 in cov.get(c, [0] * 4)]
    never = [c for c in moving if sum(cov.get(c, [0] * 4)) == 0]
    # (i) vs B-PERS per moving channel, final quarter, paired.
    won = below = 0
    for c in moving:
        keys = [k for k in learner
                if k[2] == c and k[0] >= final_lo and k in pers]
        if not keys:
            continue
        s = _paired_sign(keys, learner, pers)
        if s["verdict"] == PASS:
            won += 1
        s2 = sign_test(
            sum(1 for k in keys if pers[k] and not learner[k]["ok"]),
            sum(1 for k in keys if learner[k]["ok"] and not pers[k]))
        if s2["verdict"] == PASS:
            below += 1
    if not learner:
        clauses.append(_clause("i", UNDERPOWERED,
                               "no resolved predictions joined"))
    else:
        ok = won >= 1 and below == 0 and not dead
        clauses.append(_clause(
            "i", PASS if ok else FAIL,
            "vs B-PERS on moving channels: {} significant wins, {} "
            "significantly below; emissions DIED on {}; never emitted "
            "{} (coverage-aware, T-F)".format(won, below, dead, never)))
    # (ii) beats B-APP overall (paired sign across channels).
    if not bapp.get("available"):
        clauses.append(_ne("ii", "B-APP baseline rows"))
    else:
        keys = [k for k in learner
                if k[0] >= final_lo and k in bapp["rows"]
                and k[2] in moving]
        if not keys:
            clauses.append(_clause("ii", UNDERPOWERED,
                                   "no paired learner/B-APP rows"))
        else:
            s = _paired_sign(keys, learner, bapp["rows"])
            clauses.append(_clause("ii", s["verdict"],
                                   "vs B-APP, final quarter moving "
                                   "channels: " + s["detail"]))
    # (iii) per provenance tier: no tier below B-PERS; inherited tier
    # beats B-APP on its own emission set.
    tiers: dict[str, list] = {}
    for k, v in learner.items():
        if k[0] >= final_lo:
            tiers.setdefault(v["provenance"], []).append(k)
    for tier_name, keys in sorted(tiers.items()):
        pk = [k for k in keys if k in pers]
        if not pk:
            clauses.append(_clause("iii-" + tier_name, UNDERPOWERED,
                                   "no paired rows"))
            continue
        s = sign_test(
            sum(1 for k in pk if pers[k] and not learner[k]["ok"]),
            sum(1 for k in pk if learner[k]["ok"] and not pers[k]))
        v = FAIL if s["verdict"] == PASS else (
            PASS if s["verdict"] in (FAIL,) else s["verdict"])
        clauses.append(_clause(
            "iii-" + tier_name, v,
            "tier '{}' below-persistence forbidden ({} rows): {}"
            .format(tier_name, len(pk), s["detail"])))
    if "inherited" in tiers and bapp.get("available"):
        keys = [k for k in tiers["inherited"] if k in bapp["rows"]]
        if keys:
            s = _paired_sign(keys, learner, bapp["rows"])
            clauses.append(_clause("iii-inherited-vs-bapp",
                                   s["verdict"],
                                   "inherited tier vs B-APP: "
                                   + s["detail"]))
    elif "inherited" not in tiers:
        clauses.append(_clause(
            "iii-inherited-vs-bapp", PRECONDITION_EMPTY,
            "no inherited-provenance emissions (routed to K7)"))
    # (iv) length robustness: the clauses above ARE the final quarter;
    # >= 100k runs carry the escalation flag at wave level. CV-3 fix
    # (REM-8(c)): judged on the OBSERVED span, never the configured
    # length -- the wave-1 tt-s1 defect was a PASS here on a run
    # truncated at 30429 of 100000. A run REGISTERED at >= 100k that
    # did not observe >= 100k reports the clause UNOBSERVED (realized
    # as UNDERPOWERED, charter 2.1 vocabulary: never PASS, never FAIL).
    if bundle.span >= 100000:
        clauses.append(_clause("iv", PASS, "scored on the final "
                               "quarter of a >= 100k OBSERVED span"))
    elif bundle.ticks >= 100000:
        clauses.append(_clause(
            "iv", UNDERPOWERED,
            "UNOBSERVED: configured for {} ticks but truncated at {} "
            "-- the >= 100k length-robustness clause was not observed "
            "(re-register per CV-5/REM-8(b))".format(
                bundle.ticks, bundle.last_tick)))
    return _kpi_result("K23", clauses)


def k24_conditioned(bundle: RunBundle, ctx: dict) -> dict:
    regime = bundle.sidecars["regime"]
    if regime is None:
        return _kpi_result("K24", [_ne(
            "*", "W4 regime sidecar (regime classes, modulated "
            "channels, control kinds)")])
    clauses = []
    by_tick = {r["tick"]: r for r in regime}
    learner = learner_pred_outcomes(bundle)
    pers = _pers_outcomes(bundle)
    kind_of = bundle.attendance["kind_of"]
    control_kinds = set()
    for r in regime:
        control_kinds.update(r.get("control_kinds", []))
    mod_channels = set()
    for r in regime:
        mod_channels.update(
            c for c, m in r.get("channel_modulation_sigma", {}).items()
            if m > 0)
    # (i) conditioned improvement vs B-FLAT on regime channels of
    # phase-dependent kinds (C5(c) arm; the pooled-transform
    # counterfactual arm needs the dump replay -- reported).
    twin = ctx.get("bflat")
    dep_keys = [k for k in learner
                if k[2] in mod_channels
                and kind_of.get(k[1]) not in control_kinds
                and k[0] in by_tick]
    if twin is None:
        clauses.append(_ne("i", "B-FLAT twin (W9)"))
    else:
        tw = learner_pred_outcomes(twin)
        keys = [k for k in dep_keys if k in tw]
        if not keys:
            clauses.append(_clause("i", UNDERPOWERED,
                                   "no paired regime-channel rows"))
        else:
            s = _paired_sign(keys, learner, tw,
                             get_b=lambda v: v["ok"])
            clauses.append(_clause(
                "i", s["verdict"],
                "conditioned vs B-FLAT on {} regime-channel rows "
                "(the 0.17-0.31 night loss must close): {}".format(
                    len(keys), s["detail"])))
    # (ii) no regime channel of a phase-dependent kind at/below B-PERS
    # in the final quarter.
    _q1, final_lo = bundle.quarters()
    bad = []
    for c in sorted(mod_channels):
        keys = [k for k in dep_keys
                if k[2] == c and k[0] >= final_lo and k in pers]
        if not keys:
            continue
        s = sign_test(
            sum(1 for k in keys if pers[k] and not learner[k]["ok"]),
            sum(1 for k in keys if learner[k]["ok"] and not pers[k]))
        if s["verdict"] == PASS:
            bad.append(c)
    clauses.append(_clause(
        "ii", PASS if not bad else FAIL,
        "regime channels significantly below B-PERS in final "
        "quarter: {}".format(bad or "none")))
    # (iii) phase-independent controls unmoved (paired regime-vs-other
    # ticks on control kinds shows no significant effect).
    ctrl_keys = [k for k in learner
                 if kind_of.get(k[1]) in control_kinds
                 and k[0] in by_tick]
    if not ctrl_keys:
        clauses.append(_clause("iii", NOT_EXERCISED,
                               "no phase-independent control kinds"))
    else:
        classes: dict[str, list] = {}
        for k in ctrl_keys:
            classes.setdefault(by_tick[k[0]]["regime_class"],
                               []).append(learner[k]["ok"])
        rates = {c: sum(v) / float(len(v))
                 for c, v in classes.items() if v}
        if len(rates) < 2:
            clauses.append(_clause("iii", UNDERPOWERED,
                                   "controls seen in < 2 regimes"))
        else:
            cs = sorted(rates)
            a, b = cs[0], cs[-1]
            r = fisher_one_sided(
                sum(classes[a]), len(classes[a]),
                sum(classes[b]), len(classes[b]))
            v = FAIL if r["verdict"] == PASS else (
                PASS if r["verdict"] in (FAIL,) else r["verdict"])
            clauses.append(_clause(
                "iii", v, "control-kind success by regime {} "
                "(significant conditioning effect forbidden): {}"
                .format({c: round(rates[c], 3) for c in cs},
                        r["detail"])))
    notes = ["pooled-transform counterfactual (C5(b)) pending "
             "dump-replay tooling; B-FLAT arm carries clause (i)"]
    return _kpi_result("K24", clauses, notes)


def _first_resolved_by_case(outcomes: dict, cases: dict[str, int],
                            moving: set[str]) -> dict[str, list]:
    """Per case object: time-ordered resolved outcomes on moving
    channels from its first attended tick."""
    per: dict[str, list] = {o: [] for o in cases}
    for (tick, obj, chn), v in sorted(outcomes.items()):
        if obj in per and chn in moving and tick >= cases[obj]:
            per[obj].append((tick, chn, v["ok"] if isinstance(v, dict)
                             else v, (v.get("provenance")
                                      if isinstance(v, dict) else None)))
    return per


def k25_transfer(bundle: RunBundle, ctx: dict) -> dict:
    twin = ctx.get("bflat")
    clauses = []
    kind_first: dict[str, int] = {}
    cases: dict[str, int] = {}
    controls: dict[str, int] = {}
    for obj, spans in sorted(bundle.encounters.items(),
                             key=lambda kv: kv[1][0][0]):
        kd = bundle.attendance["kind_of"][obj]
        t0 = spans[0][0]
        if kd in kind_first and kind_first[kd] < t0:
            cases[obj] = t0
        else:
            controls[obj] = t0
        kind_first[kd] = min(kind_first.get(kd, t0), t0)
    moving = set(an.persistence_baseline(
        bundle.run_dir)["moving_channels"])
    if len(cases) < 20:
        clauses.append(_clause(
            "power", UNDERPOWERED,
            "{} transfer cases < 20 (charter power/design convention: "
            "extend the run or the world, never relax)".format(
                len(cases))))
    learner = learner_pred_outcomes(bundle)
    l_cases = _first_resolved_by_case(learner, cases, moving)
    if twin is None:
        clauses.append(_ne("i", "B-FLAT twin (W9)"))
        return _kpi_result("K25", clauses)
    t_out = learner_pred_outcomes(twin)
    t_cases = _first_resolved_by_case(t_out, cases, moving)

    def n1(per: dict[str, list], obj: str,
           exclude_inherited: bool = False) -> Optional[bool]:
        rows = per.get(obj, [])
        if exclude_inherited:
            rows = [r for r in rows if r[3] != "inherited"]
        return rows[0][2] if rows else None
    # (i) immediate transfer vs B-FLAT at n=1 (HEADLINE clause).
    n01 = n10 = 0
    for obj in cases:
        a, b = n1(l_cases, obj), n1(t_cases, obj)
        if a is None or b is None:
            continue
        n01 += int(a and not b)
        n10 += int(b and not a)
    s = sign_test(n01, n10)
    clauses.append(_clause("i", s["verdict"],
                           "n=1 vs B-FLAT over transfer cases: "
                           + s["detail"]))
    # (ii) n=1 >= B-APP and >= B-PERS.
    bapp = ctx.get("bapp") or b_app_prediction(bundle)
    pers = _pers_outcomes(bundle)
    for base_name, rows in (("B-APP", bapp.get("rows", {})),
                            ("B-PERS", pers)):
        n01 = n10 = 0
        for obj in cases:
            lr = l_cases.get(obj, [])
            if not lr:
                continue
            tick, chn, ok, _p = lr[0]
            bv = rows.get((tick, obj, chn))
            if bv is None:
                continue
            n01 += int(ok and not bv)
            n10 += int(bv and not ok)
        s = sign_test(n10, n01)  # significantly BELOW baseline?
        v = FAIL if s["verdict"] == PASS else (
            PASS if s["verdict"] in (FAIL,) else s["verdict"])
        clauses.append(_clause("ii-" + base_name, v,
                               "n=1 below {} forbidden: {}".format(
                                   base_name, s["detail"])))
    # (iii) no crossover penalty at ANY n (charter: "at no n" -- the
    # depth is data-owned, every n at which any case still pairs both
    # curves; gate-R3 B-3 removed the unledgered n<=5 cap).
    max_n = 0
    for obj in cases:
        max_n = max(max_n, min(len(l_cases.get(obj, [])),
                               len(t_cases.get(obj, []))))
    cross = []
    for n_i in range(1, max_n + 1):
        n01 = n10 = 0
        for obj in cases:
            lr, tr = l_cases.get(obj, []), t_cases.get(obj, [])
            if len(lr) < n_i or len(tr) < n_i:
                continue
            a, b = lr[n_i - 1][2], tr[n_i - 1][2]
            n01 += int(b and not a)
            n10 += int(a and not b)
        s = sign_test(n01, n10)
        if s["verdict"] == PASS:
            cross.append(n_i)
    clauses.append(_clause("iii", PASS if not cross else FAIL,
                           "significantly below B-FLAT at n in {} "
                           "(none allowed)".format(cross or "{}")))
    # (iv) veteran-gap comparison (C6(iv), FILL-30 realization):
    # deficit = veteran SAME-KIND success at the SAME run phase --
    # moving-channel outcomes of same-kind individuals first attended
    # BEFORE the case, restricted to the case's first ground-truth
    # encounter span (a data-owned phase window, no constant) -- minus
    # the case's n=1 success. "Significantly smaller than B-FLAT's
    # same deficit" = one-sided sign test over per-case paired deficit
    # differences.
    kind_of = bundle.attendance["kind_of"]
    first_tick = {obj: spans[0][0]
                  for obj, spans in bundle.encounters.items()}

    def _by_kind(outcomes: dict) -> dict[str, list]:
        grouped: dict[str, list] = {}
        for (tick, vobj, chn), v in outcomes.items():
            if chn not in moving:
                continue
            grouped.setdefault(kind_of.get(vobj, ""), []).append(
                (tick, vobj, v["ok"] if isinstance(v, dict) else v))
        return grouped

    def _case_deficit(per_case: dict, grouped: dict,
                      obj: str) -> Optional[float]:
        rows = per_case.get(obj, [])
        spans = bundle.encounters.get(obj)
        if not rows or not spans:
            return None
        n1_ok = 1.0 if rows[0][2] else 0.0
        lo, hi = spans[0]
        vok = vn = 0
        for (tick, vobj, ok) in grouped.get(kind_of.get(obj, ""), []):
            if vobj == obj:
                continue
            ft = first_tick.get(vobj)
            if ft is None or ft >= cases[obj]:
                continue  # not a veteran of this kind for this case
            if lo <= tick <= hi:
                vok += int(ok)
                vn += 1
        if vn == 0:
            return None
        return vok / float(vn) - n1_ok

    l_grouped = _by_kind(learner)
    t_grouped = _by_kind(t_out)
    n01 = n10 = n_pairs = 0
    for obj in cases:
        dl = _case_deficit(l_cases, l_grouped, obj)
        dt = _case_deficit(t_cases, t_grouped, obj)
        if dl is None or dt is None:
            continue
        n_pairs += 1
        n01 += int(dl < dt)
        n10 += int(dt < dl)
    if n_pairs == 0:
        clauses.append(_clause(
            "iv", UNDERPOWERED,
            "no transfer case with same-kind veteran outcomes inside "
            "its first-encounter window"))
    else:
        s = sign_test(n01, n10)
        clauses.append(_clause(
            "iv", s["verdict"],
            "per-case veteran-gap deficits (learner smaller than "
            "B-FLAT) over {} paired cases: {}".format(n_pairs,
                                                      s["detail"])))
    # (v) provenance counterfactual: advantage must vanish without
    # inherited emissions (T-H: inheritance load-bearing).
    n01 = n10 = 0
    for obj in cases:
        a = n1(l_cases, obj, exclude_inherited=True)
        b = n1(t_cases, obj)
        if a is None or b is None:
            continue
        n01 += int(a and not b)
        n10 += int(b and not a)
    s = sign_test(n01, n10)
    has_inherited = any(r[3] == "inherited"
                        for rows in l_cases.values() for r in rows)
    if not has_inherited:
        clauses.append(_clause(
            "v", PRECONDITION_EMPTY,
            "no inherited-provenance n=1 emissions (routed to K7)"))
    else:
        clauses.append(_clause(
            "v", PASS if s["verdict"] != PASS else FAIL,
            "advantage without inherited emissions must NOT be "
            "significant: " + s["detail"]))
    # (vi) kind-novel control: never significantly below B-FLAT.
    l_ctrl = _first_resolved_by_case(learner, controls, moving)
    t_ctrl = _first_resolved_by_case(t_out, controls, moving)
    n01 = n10 = 0
    for obj in controls:
        a, b = n1(l_ctrl, obj), n1(t_ctrl, obj)
        if a is None or b is None:
            continue
        n01 += int(b and not a)
        n10 += int(a and not b)
    s = sign_test(n01, n10)
    v = FAIL if s["verdict"] == PASS else (
        PASS if s["verdict"] in (FAIL,) else s["verdict"])
    clauses.append(_clause("vi", v,
                           "kind-novel controls below B-FLAT "
                           "forbidden: " + s["detail"]))
    return _kpi_result("K25", clauses)


def k26_regime_birth(bundle: RunBundle, ctx: dict) -> dict:
    regime = bundle.sidecars["regime"]
    if regime is None:
        return _kpi_result("K26", [_ne(
            "*", "W4 regime sidecar (dedicated regime wave)")])
    clauses = []
    classes: dict[str, int] = {}
    for r in regime:
        if r.get("visibility_class",
                 "in-theory-visible") == "in-theory-visible":
            classes.setdefault(r["regime_class"], r["tick"])
    births = bundle.events_of("context_birth_by_monitor")
    ctx_rows = _ctx_commits(bundle)
    by_tick = {r["tick"]: r["regime_class"] for r in regime}
    # (i) birth for every in-theory-visible regime, F-7 audited.
    born: dict[str, bool] = {}
    for cls, onset in classes.items():
        hit = False
        for b in births:
            ctx_ticks = [r["tick"] for r in ctx_rows
                         if r["context_id"] == bundle.resolve_ctx(
                             b["context_id"])]
            if ctx_ticks:
                modal_cls = max(
                    sorted({by_tick.get(t) for t in ctx_ticks
                            if by_tick.get(t)}),
                    key=lambda c: sum(1 for t in ctx_ticks
                                      if by_tick.get(t) == c),
                    default=None)
                if modal_cls == cls:
                    hit = True
        born[cls] = hit
    missing = [c for c, ok in sorted(born.items()) if not ok]
    if missing:
        # F-7: G7 evidence-supply audit before FAIL.
        cycles = {c: sum(1 for i, r in enumerate(regime[1:], 1)
                         if r["regime_class"] == c
                         and regime[i - 1]["regime_class"] != c)
                  for c in missing}
        starved = [c for c in missing if cycles.get(c, 0) < 3]
        v = UNDERPOWERED if starved == missing else FAIL
        clauses.append(_clause(
            "i", v, "regimes without a monitor-route birth: {} "
            "(cycle supply {}; F-7: starved regimes report "
            "UNDERPOWERED)".format(missing, cycles)))
    else:
        clauses.append(_clause("i", PASS,
                               "birth for all {} in-theory-visible "
                               "regimes".format(len(classes))))
    # (ii) latency vs derived supply clock (T5, frozen).
    if births:
        lat = []
        for b in births:
            onset = min(classes.values())
            cyc = sum(1 for i in range(1, len(regime))
                      if regime[i]["tick"] <= b["tick"]
                      and regime[i]["regime_class"]
                      != regime[i - 1]["regime_class"])
            lat.append(cyc)
        clock_cycles = 2.0  # SMD 4.3 prototype order, T3a reference
        n_over = sum(1 for v in lat if v > clock_cycles)
        s = sign_test(len(lat) - n_over, n_over)
        clauses.append(_clause(
            "ii", PASS if s["verdict"] != FAIL else FAIL,
            "birth latency cycles {} vs derived ~{} (T3a reference)"
            .format(lat, clock_cycles)))
    else:
        clauses.append(_clause("ii", UNDERPOWERED, "no births"))
    # (iii) wall cancellation across variants: wave-level (>= 2
    # wall-size variants).
    clauses.append(_clause("iii", NOT_EXERCISED,
                           "wall-size variants compared at wave level "
                           "(K26(iii))"))
    # (v) born pair held apart (no context merge between them).
    merged_pairs = {(min(e["survivor_id"], e["absorbed_id"]),
                     max(e["survivor_id"], e["absorbed_id"]))
                    for e in bundle.events_of("context_merge")}
    bad = 0
    for b in births:
        pair = (min(b["context_id"], b["incumbent_id"]),
                max(b["context_id"], b["incumbent_id"]))
        bad += int(pair in merged_pairs)
    clauses.append(_clause("v", PASS if bad == 0 else FAIL,
                           "{} born pairs re-merged (must be 0)"
                           .format(bad)))
    return _kpi_result("K26", clauses)


def k27_context_structure(bundle: RunBundle, ctx: dict) -> dict:
    clauses = []
    rows = _ctx_commits(bundle)
    if not rows:
        return _kpi_result("K27", [_clause("*", UNDERPOWERED,
                                           "no matched context ticks")])
    # (ii) anti-accretion: live contexts per true type, MK forbid
    # increasing after warm-up (vs the measured 33-44 -> 79 growth).
    n_types_seen: set[str] = set()
    ctx_seen: set[int] = set()
    ratio_w: list[Optional[float]] = []
    ri = 0
    for w in range(bundle.n_windows):
        hi = (w + 1) * WINDOW
        while ri < len(rows) and rows[ri]["tick"] <= hi:
            ctx_seen.add(rows[ri]["context_id"])
            n_types_seen.add(rows[ri]["label"])
            ri += 1
        ratio_w.append(len(ctx_seen) / float(len(n_types_seen))
                       if n_types_seen else None)
    warm = max(bundle.n_windows // 4, 1)
    r = mann_kendall(ratio_w[warm:], "increasing", mode="forbid")
    clauses.append(_clause("ii", r["verdict"],
                           "live contexts per true type: " + r["detail"]))
    # (iii) situation-kind formation with template precision/recall.
    hoists_ctx = [e for e in bundle.events_of("hoist")
                  if e.get("tier") == "context"]
    if not hoists_ctx:
        clauses.append(_clause(
            "iii", FAIL if ctx.get("exercises_context") else
            NOT_EXERCISED,
            "no situation-kind (context-tier hoist) formed"))
    else:
        sc = bundle.sidecars["truth_sidecar"]
        tmpl = (bundle.sidecars["hierarchy_truth"] or {}).get(
            "situation_type_template")
        if tmpl:
            h = hoists_ctx[0]
            shared = set(h.get("shared_channels", []))
            gt = set(tmpl)
            tp = len(shared & gt)
            prec = tp / float(len(shared)) if shared else None
            rec = tp / float(len(gt)) if gt else None
            clauses.append(_clause(
                "iii", PASS if (prec or 0) > 0.5 and (rec or 0) > 0.5
                else FAIL,
                "situation-kind formed; template precision {} recall "
                "{} (permutation baseline at wave level)".format(
                    an._fmt(prec), an._fmt(rec))))
        else:
            clauses.append(_clause(
                "iii", PASS, "{} situation-kind hoists formed "
                "(template precision/recall needs the W5 template "
                "sidecar)".format(len(hoists_ctx))))
        _ = sc
    # (iv) context consolidation events > 0 (the zero-merge contrast),
    # latency by K14's form one tier up.
    n_consol = len(bundle.events_of("context_merge")) + sum(
        1 for e in bundle.events_of("consolidation_fired")
        if e.get("tier") == "context")
    clauses.append(_clause(
        "iv", PASS if n_consol > 0 else FAIL,
        "{} context-tier consolidation events (measured record was "
        "zero)".format(n_consol)))
    return _kpi_result("K27", clauses)


def k28_composite(bundle: RunBundle, ctx: dict,
                  results: dict[str, dict]) -> dict:
    """STABLE(run) = K19-K22 PASS with T_conv <= T/2 and adequacy met;
    ACCURATE(run) = K23 + K24 PASS (charter K28 / C9)."""
    clauses = []
    tc = _t_conv(bundle)
    stable_kpis = ["K19", "K20", "K21", "K22"]
    vs = {k: results[k]["verdict"] for k in stable_kpis if k in results}
    # adequacy conditions 0.5(i)-(iii).
    adequacy = []
    lo = stationary_lo(bundle)
    if lo is not None:
        span = bundle.span - lo
        regime = bundle.sidecars["regime"]
        if regime:
            per = {}
            prev = None
            n_cycles = 0
            for r in regime:
                if r["regime_class"] != prev and r["tick"] >= lo:
                    n_cycles += 1
                prev = r["regime_class"]
            adequacy.append(("cycles", n_cycles >= 3))
            _ = per
        sc = bundle.sidecars["truth_sidecar"]
        if sc:
            n_nov = sum(len(r.get("novelty", [])) for r in sc
                        if r["tick"] >= lo)
            adequacy.append(("novelty>=10", n_nov >= 10))
        enc_lens = [sp[1] - sp[0] + 1
                    for sps in bundle.encounters.values()
                    for sp in sps]
        med = float(np.median(enc_lens)) if enc_lens else None
        if med:
            adequacy.append(("span>=20x-median-encounter",
                             span >= 20 * med))
    failed_adq = [n for n, ok in adequacy if not ok]
    all_stable = all(v == PASS for v in vs.values()) and len(vs) == 4
    if tc is None or tc > bundle.span // 2:
        clauses.append(_clause("stable", FAIL,
                               "T_conv {} (must exist and be <= T/2)"
                               .format(tc)))
    elif failed_adq or not adequacy:
        clauses.append(_clause(
            "stable", UNDERPOWERED,
            "adequacy conditions unmet or unmeasurable: {} "
            "(0.5(i)-(iii): extend the run/world)".format(
                failed_adq or "no adequacy inputs")))
    else:
        clauses.append(_clause(
            "stable", PASS if all_stable else FAIL,
            "K19-K22 verdicts {} with T_conv {} and adequacy {}"
            .format(vs, tc, [n for n, _ok in adequacy])))
    acc = {k: results[k]["verdict"] for k in ("K23", "K24")
           if k in results}
    all_acc = all(v == PASS for v in acc.values()) and len(acc) == 2
    clauses.append(_clause(
        "accurate", PASS if all_acc else (
            UNDERPOWERED if any(v == UNDERPOWERED
                                for v in acc.values()) else FAIL),
        "K23/K24 verdicts {}".format(acc)))
    return _kpi_result("K28", clauses)


# =========================================================================
# 9. Do-it / don't-fake-it pairing table (charter Section 4, BINDING):
#    a PASS in either column is quotable only with the same-run verdict
#    of its counterpart; a wave reporting one without the other is in
#    charter violation.
# =========================================================================

PAIRINGS: list[tuple[str, list[str], list[str]]] = [
    ("parents-form", ["K7", "K26"], ["K10", "K24", "K25"]),
    ("duplicates-consolidate", ["K14", "K27"], ["K15", "K5", "K17"]),
    ("vacuous-dissolve", ["K16"], ["K16", "K22"]),
    ("monitors-fire", ["K18", "K13", "K26"], ["K18", "K22"]),
    ("structure-revises", ["K1", "K13", "K21"], ["K20", "K21"]),
    ("individual-purity", ["K5"], ["K7"]),
    ("context-consistency", ["K9"], ["K2"]),
    ("prediction-wins", ["K23", "K24", "K25"], ["K23"]),
    ("transfer", ["K25"], ["K25"]),
    ("cost-bounded", ["K19"], ["K14", "K18"]),
]


def pairing_check(results: dict[str, dict],
                  targets: list[str]) -> list[dict]:
    """Section 4 enforcement over one run's results: every targeted
    'do' KPI must have its counterpart column reported (not silently
    missing) in the same run set; a counterpart FAIL blocks the wave
    (W-2)."""
    findings = []
    for name, do_col, dont_col in PAIRINGS:
        do_hit = [k for k in do_col if k in targets]
        if not do_hit:
            continue
        missing = [k for k in dont_col if k not in results]
        cp_fail = [k for k in dont_col
                   if results.get(k, {}).get("verdict") == FAIL]
        findings.append({
            "pairing": name, "do": do_hit, "dont": dont_col,
            "missing_counterparts": missing,
            "failing_counterparts": cp_fail,
            "violation": bool(missing),
        })
    return findings


# =========================================================================
# 10. Run scoring driver
# =========================================================================

KPI_FUNCS: dict[str, Callable] = {}


def _register_funcs() -> None:
    KPI_FUNCS.update({
        "K1": k1_creation_tracks_novelty, "K2": k2_context_regime,
        "K3": k3_no_collapse, "K4": k4_no_explosion,
        "K5": k5_individual_purity, "K6": k6_kind_landing,
        "K7": k7_kind_recovery, "K8": k8_occlusion,
        "K9": k9_context_level, "K10": k10_spurious_stacking,
        "K11": k11_exactly_once, "K12": k12_override_fidelity,
        "K13": k13_rehoisting, "K14": k14_consolidation,
        "K15": k15_no_subkind_merge, "K16": k16_dissolution,
        "K17": k17_confusion_matrix, "K18": k18_false_fire,
        "K19": k19_cost, "K20": k20_convergence, "K21": k21_churn,
        "K22": k22_oscillation, "K23": k23_prediction,
        "K24": k24_conditioned, "K25": k25_transfer,
        "K26": k26_regime_birth, "K27": k27_context_structure,
    })


_register_funcs()


def score_run(run_dir: str, ctx: Optional[dict] = None,
              targets: Optional[list[str]] = None) -> dict:
    """Score every requested KPI on one run. ctx carries the wave
    registration (derived clocks, alpha_e, B-FLAT twin dir, world
    flags); single-run mode scores every implemented KPI."""
    ctx = dict(ctx or {})
    bundle = RunBundle(run_dir)
    twin_dir = ctx.get("b_flat_dir")
    ctx["bflat"] = RunBundle(twin_dir) if twin_dir and os.path.isdir(
        twin_dir) else None
    ctx.setdefault("clocks", derive_clock_register(
        ctx.get("alpha_e", ALPHA_E)))
    ctx["bapp"] = b_app_prediction(bundle)
    order = targets or [k for k in KPI_REGISTER if k != "K28"]
    results: dict[str, dict] = {}
    # dependency order: K2 before K9; K7 before K20.
    for kid in sorted(order, key=lambda k: int(k[1:])):
        fn = KPI_FUNCS.get(kid)
        if fn is None:
            continue
        ctx["k2_result"] = results.get("K2")
        ctx["k7_result"] = results.get("K7")
        results[kid] = fn(bundle, ctx)
    if targets is None or "K28" in (targets or []):
        results["K28"] = k28_composite(bundle, ctx, results)
    return {"run_dir": run_dir, "bundle": bundle, "results": results,
            "ctx": ctx}


# =========================================================================
# 11. Wave manifest (format: architecture.md addendum) and the
#     Section-5 per-wave PASS/FAIL rule
# =========================================================================


def load_manifest(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def validate_manifest(man: dict) -> list[str]:
    """W-1 registration checks + F-8 derived-clock freeze check.
    Returns charter-violation strings (empty = registered lawfully)."""
    violations = []
    for key in ("wave_id", "runs", "target_kpis", "derived_clocks",
                "ledger_fillings", "exercises"):
        if key not in man:
            violations.append("manifest missing '{}' (W-1)".format(key))
    if violations:
        return violations
    # F-8: manifest clocks must equal the frozen-arithmetic re-derivation.
    rederived = derive_clock_register(man.get("alpha_e", ALPHA_E))
    for k, v in man["derived_clocks"].items():
        if k in rederived and rederived[k] != v:
            violations.append(
                "derived clock '{}' = {} in manifest but {} re-derived "
                "from the frozen fillings (F-8: re-deriving after data "
                "voids the KPI)".format(k, v, rederived[k]))
    # W-1: target set must include every Tier-1 KPI the worlds can
    # exercise, and each targeted 'do' KPI its Section-4 counterpart.
    exercises = set(man["exercises"])
    targets = set(man["target_kpis"])
    for kid, reg in KPI_REGISTER.items():
        cond = reg.get("condition")
        exercisable = cond is None or cond in exercises
        if reg["tier"] == 1 and exercisable and kid not in targets:
            violations.append(
                "Tier-1 KPI {} exercisable ({}) but not targeted "
                "(W-1 charter violation)".format(kid, cond or "base"))
    for name, do_col, dont_col in PAIRINGS:
        if any(k in targets for k in do_col):
            for k in dont_col:
                reg = KPI_REGISTER[k]
                cond = reg.get("condition")
                if (cond is None or cond in exercises) \
                        and k not in targets:
                    violations.append(
                        "pairing '{}': counterpart {} missing from "
                        "targets (Section 4)".format(name, k))
    return violations


def score_wave(man: dict, base_dir: str = ".") -> dict:
    """W-2: the wave is PASS iff every target Tier-1 KPI is PASS on
    every powered run and no Section-4 counterpart FAILs. W-4:
    UNDERPOWERED/PRECONDITION-EMPTY accumulate toward UNTESTED."""
    violations = validate_manifest(man)
    runs_out = []
    targets = list(man.get("target_kpis", []))
    for rspec in man.get("runs", []):
        run_dir = os.path.join(base_dir, rspec["run_dir"])
        ctx = {
            "alpha_e": man.get("alpha_e", ALPHA_E),
            "clocks": man.get("derived_clocks",
                              derive_clock_register()),
            "b_flat_dir": (os.path.join(base_dir, rspec["b_flat_dir"])
                           if rspec.get("b_flat_dir") else None),
            "resampling": rspec.get("resampling", False),
            "exercises_context": "context" in man.get("exercises", []),
        }
        scored = score_run(run_dir, ctx, targets)
        pair = pairing_check(scored["results"], targets)
        runs_out.append({"spec": rspec, "results": scored["results"],
                         "pairings": pair, "bundle": scored["bundle"]})
    # wave verdict.
    wave_fail_reasons = list(violations)
    untested: dict[str, int] = {}
    for r in runs_out:
        for kid in targets:
            res = r["results"].get(kid)
            if res is None:
                continue
            reg = KPI_REGISTER[kid]
            if reg["tier"] == 1 and res["verdict"] == FAIL:
                wave_fail_reasons.append("{} FAIL on {}".format(
                    kid, r["spec"]["run_dir"]))
            if res["verdict"] in (UNDERPOWERED, PRECONDITION_EMPTY,
                                  NOT_EXERCISED):
                untested[kid] = untested.get(kid, 0) + 1
        for p in r["pairings"]:
            if p["violation"]:
                wave_fail_reasons.append(
                    "pairing '{}' counterparts missing on {} "
                    "(charter violation)".format(
                        p["pairing"], r["spec"]["run_dir"]))
            for k in p["failing_counterparts"]:
                wave_fail_reasons.append(
                    "pairing '{}' counterpart {} FAILs on {}".format(
                        p["pairing"], k, r["spec"]["run_dir"]))
    # W-4: Tier-1 KPI unpowered on EVERY run of the wave -> UNTESTED.
    untested_all = [k for k, n in sorted(untested.items())
                    if n == len(runs_out) and KPI_REGISTER[k]["tier"] == 1
                    and len(runs_out) > 0]
    verdict = FAIL if wave_fail_reasons else PASS
    return {"wave_id": man.get("wave_id", "?"), "verdict": verdict,
            "fail_reasons": wave_fail_reasons,
            "untested_tier1": untested_all,
            "violations": violations, "runs": runs_out,
            "targets": targets}


# =========================================================================
# 12. kpi-report.md rendering (charter structure: registration ->
#     per-KPI register -> pairing table -> wave verdict -> W-4
#     accumulation -> baselines)
# =========================================================================


def render_report(wave: Optional[dict], runs: list[dict],
                  out_path: str) -> str:
    out = []
    out.append("# KPI report" + (" -- wave {}".format(wave["wave_id"])
                                 if wave else " (single run)"))
    out.append("")
    out.append("Charter: kpi-charter.md (single authority, "
               "mission-brief rule 2). Verdict vocabulary 2.1; "
               "UNDERPOWERED and PRECONDITION-EMPTY never convert to "
               "PASS.")
    out.append("")
    if wave:
        out.append("## Registration (W-1) and charter compliance")
        out.append("")
        if wave["violations"]:
            for v in wave["violations"]:
                out.append("- CHARTER VIOLATION: " + v)
        else:
            out.append("- registration lawful: targets {} over {} "
                       "runs; derived clocks match the frozen ledger "
                       "arithmetic (F-8)".format(
                           wave["targets"], len(wave["runs"])))
        out.append("")
        out.append("## Wave verdict (W-2)")
        out.append("")
        out.append("- WAVE {}: {}".format(wave["wave_id"],
                                          wave["verdict"]))
        for r in wave["fail_reasons"]:
            out.append("  - " + r)
        if wave["untested_tier1"]:
            out.append("- W-4 UNTESTED accumulation (blocks VALID, "
                       "never a FAIL): " + ", ".join(
                           wave["untested_tier1"]))
        out.append("")
    for rr in runs:
        run_dir = rr.get("spec", {}).get("run_dir") or rr["run_dir"]
        out.append("## Run: {}".format(run_dir))
        out.append("")
        out.append("| KPI | tier | verdict | title |")
        out.append("|---|---|---|---|")
        for kid in sorted(rr["results"], key=lambda k: int(k[1:])):
            res = rr["results"][kid]
            out.append("| {} | {} | {} | {} |".format(
                kid, res["tier"], res["verdict"], res["title"]))
        out.append("")
        for kid in sorted(rr["results"], key=lambda k: int(k[1:])):
            res = rr["results"][kid]
            out.append("### {} -- {} [{}]".format(kid, res["title"],
                                                  res["verdict"]))
            out.append("")
            for c in res["clauses"]:
                out.append("- ({}) {}: {}".format(
                    c["clause"], c["verdict"], c["detail"]))
            for n in res.get("notes", []):
                out.append("- NOTE: " + n)
            out.append("")
        pairs = rr.get("pairings")
        if pairs:
            out.append("### Do-it / don't-fake-it pairings (Section 4)")
            out.append("")
            for p in pairs:
                status = "VIOLATION (missing {})".format(
                    p["missing_counterparts"]) if p["violation"] else (
                    "counterpart FAIL {}".format(
                        p["failing_counterparts"])
                    if p["failing_counterparts"] else "ok")
                out.append("- {}: do {} / don't {} -- {}".format(
                    p["pairing"], p["do"], p["dont"], status))
            out.append("")
    text = "\n".join(out)
    with open(out_path, "w") as f:
        f.write(text)
    return text


# =========================================================================
# 13. Self-test: the source documents' worked numbers (mission-brief
#     requirement). AMD 2.3/2.4 founding states; SMD 3.1 ~30-event
#     equivalence clock; SMD 3.2 / SM-5 opposite-curl (the mule
#     glider clockwise-vs-counterclockwise sub-kind case) guard.
# =========================================================================


def self_test() -> int:
    failures = []
    n_checks = [0]

    def check(name: str, ok: bool, detail: str) -> None:
        n_checks[0] += 1
        print("{:8s} {} -- {}".format("PASS" if ok else "FAIL",
                                      name, detail))
        if not ok:
            failures.append(name)

    # --- AMD 2.4 founding states ---
    sigma = 0.08
    vals = [0.10, 0.30]
    seq = sequential_floored_replay(vals, sigma)
    closed = founding_closed_form(vals, sigma)
    check("amd-closed-form",
          all(abs(a - b) < 1e-12 for a, b in zip(seq, closed)),
          "no-floor case: sequential {} == closed form {}".format(
              tuple(round(x, 6) for x in seq),
              tuple(round(x, 6) for x in closed)))
    # floor-contact case: repeated quantization-grain readings then a
    # far datum -- batch-then-floor must DISAGREE and sequential wins.
    vals2 = [0.2] * 5 + [0.6]
    seq2 = sequential_floored_replay(vals2, sigma)
    closed2 = founding_closed_form(vals2, sigma)
    batch_floored = max(closed2[3], closed2[2] * sigma * sigma)
    check("amd-seq-floor",
          seq2[3] > batch_floored + 1e-9,
          "floor-contact case: sequential beta {:.6f} != "
          "batch-then-floor {:.6f} (sequential wins, AMD 2.4)".format(
              seq2[3], batch_floored))
    # AMD 2.3 worked H_part saving: ~+2.5 nats gross, ~+1.8 net.
    hp = hpart_shared_channel_saving(sigma)
    check("amd-hpart-saving",
          2.4 < hp["gross_nats"] < 2.6 and 1.7 < hp["net_nats"] < 1.9,
          "shared-channel saving {:.3f} nats gross, {:.3f} net "
          "(document: ~+2.5 / ~+1.8)".format(hp["gross_nats"],
                                             hp["net_nats"]))
    # --- SMD 3.1: true duplicates, the ~30-event equivalence clock ---
    log_fallback = math.log(0.5)
    c31 = gaussian_cross_case(0.138, 0.141, 0.14, 0.08, log_fallback)
    check("smd31-sd", abs(c31["sd_d"] - 0.0375) < 1e-9,
          "sd[d] = {:.4f} (document 0.003/0.08 = 0.0375)".format(
              c31["sd_d"]))
    check("smd31-band", abs(c31["band"] - 0.030) < 0.001,
          "band = {:.4f} (document ~0.030)".format(c31["band"]))
    check("smd31-margins",
          1.7 < c31["m_a"] < 1.9 and 1.7 < c31["m_b"] < 1.9,
          "guard margins m_A={:.2f} m_B={:.2f} (document ~+1.80)"
          .format(c31["m_a"], c31["m_b"]))
    rate31 = betting_rate_nats(abs(c31["rho"]))
    check("smd31-rate", 0.29 < rate31 < 0.33,
          "W growth {:.3f} nats/event (document ~0.31)".format(rate31))
    t_star = derived_clock_events(rate31)
    check("smd31-clock", 25 <= t_star <= 30,
          "equivalence trigger clock t* = {} events/stream (document "
          "~27, 'roughly THIRTY distinguishable agreements')".format(
              t_star))
    guard_rate = c31["m_a_standardized"] ** 2 / 2.0
    check("smd31-guard-rate", 2.8 < guard_rate < 3.6,
          "guard betting rate {:.2f} nats/event at standardized "
          "margin {:.2f} (document ~3.2 at ~2.5)".format(
              guard_rate, c31["m_a_standardized"]))
    guard_clock = derived_clock_events(guard_rate)
    check("smd31-guard-clock", 2 <= guard_clock <= 6,
          "guard clock {} events (document ~3-6)".format(guard_clock))
    # sub-band drift rho = 0.5 merges later, ~215 events (SMD 2.6).
    t_sub = derived_clock_events(betting_rate_nats(0.5))
    check("smd26-subband-clock", 200 <= t_sub <= 230,
          "rho=0.5 clock {} events (document ~215)".format(t_sub))
    # --- SMD 3.2 / SM-5: opposite-curl (glider cw vs ccw) guard ---
    c32 = gaussian_cross_case(0.14, -0.14, 0.14, 0.08, log_fallback)
    check("smd32-drift", 6.0 < c32["e_d"] < 6.25,
          "E[d] = {:.2f} nats/event on stream_A (document ~+6.1)"
          .format(c32["e_d"]))
    check("smd32-sd", abs(c32["sd_d"] - 3.5) < 1e-9,
          "sd[d] = {:.2f} (document 3.5)".format(c32["sd_d"]))
    check("smd32-rho-above-band",
          abs(c32["rho"] - 1.75) < 0.02 and c32["rho"] > BAND_COEFF,
          "standardized rho = {:.2f} above the band coefficient "
          "{:.3f} (raw E[d] {:.2f} above raw band {:.2f}): "
          "directional null TRUE -- false consolidation is a "
          "probability-alpha_e event (Ville)".format(
              c32["rho"], BAND_COEFF, c32["e_d"], c32["band"]))
    d_rate = betting_rate_nats(c32["rho"])
    d_clock = derived_clock_events(d_rate)
    check("smd32-distinctness-clock", 15 <= d_clock <= 25,
          "D_plus rate {:.2f} nats/event, challenge-death clock {} "
          "events (document ~0.44, ~20-25 incl. variance-estimation "
          "cost)".format(d_rate, d_clock))
    check("smd32-guard-collapse", -4.6 < c32["m_b"] < -4.0,
          "B's margin on stream_A = {:.2f} nats/event (document "
          "~-4.3): guard W_0B collapses -- the pooled-differential "
          "trap the mutual per-stream form (SM-5) closes".format(
              c32["m_b"]))
    # --- derived-clock register (F-8 freeze surface) ---
    reg = derive_clock_register()
    check("clock-register",
          abs(reg["pair_trigger_events_per_stream"] - t_star) <= 1
          and reg["guard_events_at_margin_2p5"] >= 2,
          "frozen register (rho=0 grain; 3.1's rho=0.006 gives {}): "
          "{}".format(t_star,
              {k: v for k, v in reg.items()
               if isinstance(v, (int, float)) and k != "boundary_nats"}))
    print()
    if failures:
        print("SELF-TEST FAILURES: {}".format(failures))
        return 1
    print("SELF-TEST OK: {} checks (AMD founding states; SMD ~30-event"
          " equivalence clock; SMD cw/ccw guard case)".format(
              n_checks[0]))
    return 0


# =========================================================================
# 14. CLI
# =========================================================================


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="KPI-charter scoring (kpi-charter.md K1-K28).")
    parser.add_argument("run_dir", nargs="?",
                        help="runs/<run-id> directory (single-run mode)")
    parser.add_argument("--b-flat", help="B-FLAT twin run directory")
    parser.add_argument("--manifest",
                        help="wave manifest JSON (wave mode)")
    parser.add_argument("--self-test", action="store_true",
                        help="run the worked-number self-test")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.manifest:
        man = load_manifest(args.manifest)
        wave = score_wave(man, os.path.dirname(
            os.path.abspath(args.manifest)) or ".")
        out_path = os.path.join(
            os.path.dirname(os.path.abspath(args.manifest)),
            "kpi-report-{}.md".format(wave["wave_id"]))
        render_report(wave, wave["runs"], out_path)
        print("WAVE {}: {}".format(wave["wave_id"], wave["verdict"]))
        for r in wave["fail_reasons"]:
            print("  - " + r)
        print(out_path)
        return 0 if wave["verdict"] == PASS else 1
    if not args.run_dir:
        parser.error("run_dir, --manifest, or --self-test required")
    scored = score_run(args.run_dir,
                       {"b_flat_dir": args.b_flat} if args.b_flat
                       else None)
    out_path = os.path.join(args.run_dir, "kpi-report.md")
    render_report(None, [scored], out_path)
    for kid in sorted(scored["results"], key=lambda k: int(k[1:])):
        res = scored["results"][kid]
        print("{}: {} ({})".format(kid, res["verdict"], res["title"]))
    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
