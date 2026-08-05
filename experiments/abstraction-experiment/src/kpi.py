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
(FILL-3 reading (i), alpha_e = 1e-3, FILL-10 crossing arithmetic) and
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
#    frozen fillings FILL-3 reading (i) + FILL-10 crossing convention)
#    and worked-number helpers (self-test; SMD 3.1/3.2, AMD 2.3/2.4)
# =========================================================================


def betting_rate_nats(rho_std: float, band: float = BAND_COEFF) -> float:
    """Reading-(i) betting growth rate toward the tested corner:
    (band - rho)^2 / 2 nats per deduplicated event (SMD 2.5/2.6; the
    same form gives the distinctness rate as (rho - band)^2 / 2)."""
    return (band - rho_std) ** 2 / 2.0


def derived_clock_events(rate_nats: float,
                         boundary: float = LOG_BOUNDARY) -> Optional[int]:
    """FILL-10 crossing arithmetic: smallest n with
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
        "crossing_convention": "FILL-10: n*rate - 0.5*ln(n) >= boundary",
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
        self.resolve = an._alias_resolver_tiered(self.events, "concept")
        self.resolve_ctx = an._alias_resolver_tiered(self.events, "context")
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
    # segmentation grain per FILL-11) ---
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
        FILL-1 concept-tier boundary; FILL-11)."""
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
        """(first_q_hi, final_lo) on the CONFIGURED span (carried)."""
        return (max(self.ticks // 4, 1),
                self.ticks - max(self.ticks // 4, 1))

    def window_series(self, key: str) -> list[float]:
        return [w[key] for w in self.hier["windows"]]

    def events_of(self, *names: str) -> list[dict]:
        ns = set(names)
        return [e for e in self.events if e["ev"] in ns]

    def count_by_quarter(self, evs: list[dict]) -> tuple[int, int, int, int]:
        q1, q4 = self.quarters()
        t_e = q1
        t_l = max(self.ticks - q4, 1)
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
    the carried IC-2 confirm form (FILL-12 determinism details).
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
                if cname not in t["true_next"]:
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
        if t > bundle.ticks // 2
        and bundle.familiar["kind"].get(
            bundle.attendance["kind_of"][o], bundle.ticks + 1) < t)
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
    halves_mid = bundle.ticks // 2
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
                               bundle.ticks - halves_mid)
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
    # familiar kinds, after hierarchy formation.
    seen: set[str] = set()
    pop: list[tuple[dict, str]] = []
    for m in sorted(bundle.commits, key=lambda x: (x["tick"],
                                                   x["token_idx"])):
        if m["object_id"] in seen:
            continue
        seen.add(m["object_id"])
        if m["tick"] < h0:
            continue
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
    # (iv) encounter-close resolution improves or holds (A5(d)).
    fc = bundle.events_of("fresh_child_born")
    q1, q4 = bundle.quarters()
    n_e = sum(1 for e in fc if e["tick"] <= q1)
    n_l = sum(1 for e in fc if e["tick"] > q4)
    pop_e = sum(1 for m, _c in pop if m["tick"] <= q1)
    pop_l = sum(1 for m, _c in pop if m["tick"] > q4)
    if pop_e == 0 or pop_l == 0:
        clauses.append(_clause("iv", UNDERPOWERED,
                               "empty quarter in judged population"))
    else:
        r = fisher_one_sided(min(n_e, pop_e), pop_e, min(n_l, pop_l),
                             pop_l)
        v = FAIL if r["verdict"] == PASS else (
            PASS if r["verdict"] == FAIL else r["verdict"])
        clauses.append(_clause(
            "iv", v, "fresh-child resolution decline forbidden: "
            + r["detail"]))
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
