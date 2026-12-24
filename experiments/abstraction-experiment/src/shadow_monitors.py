"""shadow_monitors.py -- the shadow-monitor family (SMD Sections 2, 4,
5; interfaces.py Section 21; owner IMPL-3).

Public surface (binding contract, interfaces.py Section 21):
BandAccumulator, BettingWealth, StreamWealths, ChannelLedgerEntry,
PairMonitor, PairMonitorPool, ConsolidationCertificate,
DistinctnessCertificate, VirtualShadowState, TenureBirthMonitor.
TenureRollup (SM-17) is the context-tier port of monitors.ConceptRollup.

Frozen conventions carried from the ledger: FILL-1 (encounter boundary
re-arms dedup), FILL-2 (reversibility asymmetry: destructive edits fire
ONLY on monitor certification), FILL-3 (SM-3 reading (i) model-scoped
null: variance-adaptive betting wealth, sub-Gaussian scope declared in
the certificate), FILL-4 (SM-24(a) band-share: certificates freeze
terminal per-channel bands for the split side), FILL-5 (SM-26(a)
certificate-gated re-nomination). alpha_e = 1e-3 (boundary 6.91 nats,
the reused lifetime false-split rate, SM-7).

New ledger entries owned by this module: MOD-3 (one-sided half-normal
Robbins mixture), FILL-14 (betting cold start), FILL-15 (band-seed
pseudo-event weight), FILL-16 (retirement grain), FILL-17 (dissolution
monitor verdict basis), FILL-18 (certificate band freeze = larger
stream band; band 0 on uncertified channels), FILL-19 (reopen-screen
accumulator), FILL-20 (challenge death requires a nonempty certified-
DIVERGENT set), FILL-21 AS AMENDED BY THE WAVE-1 REMEDIATION (REM-1:
the consolidation shape is decided only at FULL certification -- every
exercised channel SHARED/DIVERGENT/DEAD -- full merge iff no DIVERGENT,
some SHARED, and no residue, else hoist; ANY open remainder ARMs and
defers), FILL-33 (REM-2: SM-22 starved fires defer or retire via the
FILL-16 decay clock -- they never birth a parent), FILL-35 (no-residue
enumeration on the FILL-11 channel-key conventions).

Sibling learner modules (edges.py, founding.py) are imported LAZILY so
`import src.shadow_monitors` succeeds during the parallel staged build
(the monitors.py MM-1 pattern).
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Optional

from .interfaces import (
    ChallengeDied,
    ConsolidationFired,
    EventRecord,
    PairChannelCertified,
    PairMonitorClosed,
    PairNominated,
)

# Reused declared error rate (SMD 2.9 / SM-7): the lifetime false-split
# rate alpha_e = 1e-3; boundary log(1/alpha_e) = 6.91 nats.
ALPHA_E = 1e-3

# Retention factor rho_ret (IC-7 [F] value 0.99), the edge-statistics
# effective-evidence schedule (SM-2, SM-13): band accumulators and the
# monitor decay clock contract on this factor, exactly as edges do.
RHO_RET = 0.99

# Gaussian MAD-to-sd ratio sqrt(2/pi) (SMD 2.6 shape note): a DERIVED
# constant, not a tuned one; every 0.798-bearing figure is Gaussian.
MAD_RATIO = math.sqrt(2.0 / math.pi)

# Float64 hygiene for the variance accumulator (the edges.py _W_CEIL
# discipline): not a threshold -- the smallest reasonable guard against
# a degenerate zero variance in the closed-form mixture.
_VAR_FLOOR = 2.0 ** -52


def _edges():
    """Lazy sibling import (MM-1 pattern): conjugate math in edges.py."""
    from . import edges
    return edges


def band_seed(noise_floor: float, scale: float) -> float:
    """SM-2 seed rule: the differential fluctuation a noise-floor-sized
    separation would produce at predictive scale `scale` -- 0.798 x
    floor/scale nats, scale = the LARGER member predictive scale at
    nomination (>= floor; the larger scale gives the smaller,
    conservative seed band)."""
    return MAD_RATIO * noise_floor / max(scale, noise_floor)


# -------------------------------------------------------------------------
# W3R-FILL-2 (route "b", amends FILL-14): cold-start length DERIVED from
# alpha_e -- no fixed 5, no tuned threshold. Two chained derivations,
# both from alpha_e and the wealth's own closed form:
#   1. c_star = the smallest variance-underestimate factor that lets ONE
#      typical-scale payoff fake a boundary crossing on the first bet
#      (V = varhat, v0 = varhat, S = sd_true = sqrt(c * varhat)):
#        log W(c) = c/4 - 0.5 log 2 + log(2 Phi(sqrt(c/2))) >= log(1/a)
#      solved by bisection (log W is increasing in c).
#   2. n_star = the smallest count of variance-estimator samples for
#      which drawing an underestimate that severe is itself an
#      alpha_e-consistent event: P(chi2_n / n <= 1/c_star) <= alpha_e,
#      via the regularized lower incomplete gamma.
# FILL-14's own chi-square arithmetic, generalized: at alpha_e = 1e-3
# this yields c_star ~ 26 and n_star = 6 (FILL-14's fixed 5 targeted a
# 1-percent tail; the boundary's own rate is the consistent one).
# -------------------------------------------------------------------------


def _gammainc_lower_reg(a: float, x: float) -> float:
    """Regularized lower incomplete gamma P(a, x) by power series
    (adequate here: x < a in every cold-start query)."""
    if x <= 0.0:
        return 0.0
    term = 1.0 / a
    total = term
    k = 1
    while k < 10000:
        term *= x / (a + k)
        total += term
        if term < total * 1e-15:
            break
        k += 1
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * total


def _chi2_cdf(x: float, n: int) -> float:
    return _gammainc_lower_reg(n / 2.0, x / 2.0)


def _first_bet_log_wealth(c: float) -> float:
    z = math.sqrt(c / 2.0)
    tail = math.log(2.0) + math.log(
        0.5 * (1.0 + math.erf(z / math.sqrt(2.0))))
    return c / 4.0 - 0.5 * math.log(2.0) + tail


_COLD_START_CACHE: dict[float, int] = {}


def cold_start_len(alpha_e: float) -> int:
    """The derived cold-start length n_star (W3R-FILL-2). Cached; both
    stages are parameter-free given alpha_e."""
    got = _COLD_START_CACHE.get(alpha_e)
    if got is not None:
        return got
    boundary = math.log(1.0 / alpha_e)
    lo, hi = 1e-6, 4.0 * boundary + 16.0
    while _first_bet_log_wealth(hi) < boundary:
        hi *= 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if _first_bet_log_wealth(mid) >= boundary:
            hi = mid
        else:
            lo = mid
    c_star = hi
    n_star = 1
    while n_star < 512:
        if _chi2_cdf(n_star / c_star, n_star) <= alpha_e:
            break
        n_star += 1
    _COLD_START_CACHE[alpha_e] = n_star
    return n_star


# =========================================================================
# BandAccumulator -- the self-measured band Delta_t (SMD 2.3 / SM-2)
# =========================================================================


@dataclass
class BandAccumulator:
    """Previsible running mean of d (dbar) and running CENTERED mean
    absolute deviation |d_i - dbar_(i-1)| (SMD 2.3), both decaying on
    the edge-statistics effective-evidence schedule (RHO_RET). Delta_t
    = 1.0 x centered MAD (the declared unit choice, SM-2). Seeded IN
    NATS (the band_seed() translation) until real events accrue; the
    seed enters as ONE pseudo-event whose weight decays on the ordinary
    schedule (FILL-15), so it washes out as measured fluctuation
    accrues."""

    dbar: float = 0.0
    centered_mad: float = 0.0
    n_eff: float = 0.0
    seed: float = 0.0
    seed_w: float = 1.0  # pseudo-event weight of the seed (FILL-15)

    def delta(self) -> float:
        """The previsible band Delta_t: seed-blended centered MAD."""
        w = self.seed_w + self.n_eff
        if w <= 0.0:
            return self.seed
        return (self.seed * self.seed_w
                + self.centered_mad * self.n_eff) / w

    def observe(self, d: float) -> None:
        """Feed one differential. Previsible: the deviation is taken
        against the PRE-update running mean dbar_(i-1) (SMD 2.3 --
        centering is load-bearing; the uncentered variant is rejected
        with the ~13,000-event anti-case)."""
        dev = abs(d - self.dbar) if self.n_eff > 0.0 else abs(d)
        self.centered_mad = ((self.centered_mad * self.n_eff + dev)
                             / (self.n_eff + 1.0))
        self.dbar = (self.dbar * self.n_eff + d) / (self.n_eff + 1.0)
        self.n_eff += 1.0

    def decay(self, steps: int) -> None:
        """Effective-evidence decay (SM-2): the estimator has the
        theory's ordinary clock; a young transient inflates the band
        only until forgetting washes it out."""
        if steps <= 0:
            return
        r = RHO_RET ** steps
        self.n_eff *= r
        self.seed_w *= r


# =========================================================================
# BettingWealth -- one e-process (SMD 2.5, notes-math 5.1; FILL-3)
# =========================================================================


@dataclass
class BettingWealth:
    """One e-process wealth: betting supermartingale, Robbins normal
    mixture over lambda, variance accumulator = running empirical
    variance of past payoffs (previsible), noise-floored. Valid under
    the FILL-3 model-scoped null (conditional laws sub-Gaussian at the
    self-measured payoff scale); the certificate declares that scope.

    MOD-3: the mixture is HALF-normal (lambda >= 0 only). The notes'
    mean-zero closed form integrates negative lambda, and a negative-
    lambda factor exp(lambda X - lambda^2 v/2) is NOT a supermartingale
    under the one-sided null E[X|past] <= 0 -- the one-sided mixture is
    forced by the validity requirement itself. Closed form:

      log W = S^2/(2(V+v0)) - 0.5 log(1 + V/v0)
              + log(2 Phi(S / sqrt(V+v0)))

    with S = sum of bet payoffs, V = sum of previsible variance
    estimates, v0 = the first variance estimate, Phi the standard
    normal CDF. For large positive S the tail term tends to +log 2;
    for negative S the wealth stays below 1 (one-sidedness).

    FILL-14 cold start: no bet is placed until a STABLE variance
    estimate exists -- the first FIVE payoffs only feed the estimator
    (bets of size zero are trivially valid). Five is the smallest
    count for which a within-scope scale underestimate large enough
    to fake a boundary crossing on one typical payoff (a ~14x
    underestimate) is a sub-1% event (chi-square(4) tail); at two
    samples it is a ~20% event and equivalent channels certify
    DIVERGENT spuriously (measured in the self-test). v0 = the first
    estimate, floored by _VAR_FLOOR (float64 hygiene, not a
    threshold)."""

    log_wealth: float = 0.0
    payoff_var: float = 0.0
    n: int = 0
    # -- internal accumulators (additive beyond the contract fields) --
    payoff_sum: float = 0.0     # S over bet payoffs
    var_cum: float = 0.0        # V: cumulative previsible variance
    v0: float = 0.0             # first variance estimate (0 = unset)
    est_n: int = 0              # Welford estimator over past payoffs
    est_mean: float = 0.0
    est_m2: float = 0.0
    # W3R-FILL-2 (route "b"): the cold-start length. Default 5 = the
    # frozen FILL-14 value (byte-identical off-route behavior); route
    # "b" sets cold_start_len(alpha_e) at monitor creation.
    cold_start: int = 5

    def bet(self, payoff: float) -> None:
        if self.est_n >= self.cold_start:
            varhat = max(self.est_m2 / self.est_n, _VAR_FLOOR)
            if self.v0 <= 0.0:
                self.v0 = varhat
            self.var_cum += varhat
            self.payoff_sum += payoff
            self.payoff_var = varhat
            tot = self.var_cum + self.v0
            z = self.payoff_sum / math.sqrt(tot)
            # log(2 Phi(z)), stable for z << 0 via the Mills-ratio form.
            if z > -8.0:
                tail = math.log(2.0) + math.log(
                    0.5 * (1.0 + math.erf(z / math.sqrt(2.0))))
            else:
                tail = (math.log(2.0) - 0.5 * z * z
                        - math.log(-z * math.sqrt(2.0 * math.pi)))
            self.log_wealth = (self.payoff_sum ** 2 / (2.0 * tot)
                               - 0.5 * math.log(1.0 + self.var_cum / self.v0)
                               + tail)
        # Estimator update AFTER the bet (previsibility).
        self.est_n += 1
        delta = payoff - self.est_mean
        self.est_mean += delta / self.est_n
        self.est_m2 += delta * (payoff - self.est_mean)
        self.n += 1

    def crossed(self, alpha_e: float) -> bool:
        return self.log_wealth >= math.log(1.0 / alpha_e)


# =========================================================================
# StreamWealths / ChannelLedgerEntry (SMD 2.4, 2.8; SM-5, SM-10, SM-21)
# =========================================================================


@dataclass
class StreamWealths:
    """The six wealths of ONE stream (SMD 2.4): consolidation quadruple
    W_plus (null E[d]>=+Delta; payoff Delta-d), W_minus (null
    E[d]<=-Delta; payoff d+Delta), guards W_0A (null E[m_A]<=0; payoff
    m_A), W_0B (payoff m_B); distinctness pair D_plus (null
    E[d]<=+Delta; payoff d-Delta), D_minus (null E[d]>=-Delta; payoff
    -Delta-d). The guards need no band (SMD 2.4)."""

    w_plus: BettingWealth = field(default_factory=BettingWealth)
    w_minus: BettingWealth = field(default_factory=BettingWealth)
    w_0a: BettingWealth = field(default_factory=BettingWealth)
    w_0b: BettingWealth = field(default_factory=BettingWealth)
    d_plus: BettingWealth = field(default_factory=BettingWealth)
    d_minus: BettingWealth = field(default_factory=BettingWealth)
    n_events: int = 0

    def observe(self, d: float, m_a: float, m_b: float,
                band: float) -> None:
        self.w_plus.bet(band - d)
        self.w_minus.bet(d + band)
        self.w_0a.bet(m_a)
        self.w_0b.bet(m_b)
        self.d_plus.bet(d - band)
        self.d_minus.bet(-band - d)
        self.n_events += 1

    def min_of_four(self) -> float:
        """The consolidation min (SMD 2.4): min over the quadruple; the
        min of e-processes against a union null is valid at level alpha
        with NO internal budget split."""
        return min(self.w_plus.log_wealth, self.w_minus.log_wealth,
                   self.w_0a.log_wealth, self.w_0b.log_wealth)

    def set_cold_start(self, n: int) -> None:
        """W3R-FILL-2 plumbing: apply the derived cold-start length to
        all six wealths (creation-time only; never after betting)."""
        for w in (self.w_plus, self.w_minus, self.w_0a, self.w_0b,
                  self.d_plus, self.d_minus):
            w.cold_start = n


@dataclass
class ChannelLedgerEntry:
    """Per exercised channel (SMD 2.8 / SM-10): its own six wealths per
    stream, its own two DEAD mirrors (against E[m_A]>=0 / E[m_B]>=0,
    pooled across streams, per channel ONLY), and its OWN band
    accumulators per stream. state: OPEN -> SHARED | DIVERGENT | DEAD
    (certificates are terminal). OPEN/DEAD route to override at
    execution; DEAD is excluded from the all-SHARED condition in both
    directions."""

    channel: str
    stream_a: StreamWealths = field(default_factory=StreamWealths)
    stream_b: StreamWealths = field(default_factory=StreamWealths)
    band_a: BandAccumulator = field(default_factory=BandAccumulator)
    band_b: BandAccumulator = field(default_factory=BandAccumulator)
    dead_mirror_a: BettingWealth = field(default_factory=BettingWealth)
    dead_mirror_b: BettingWealth = field(default_factory=BettingWealth)
    state: str = "OPEN"  # OPEN | SHARED | DIVERGENT | DEAD

    def observe(self, stream: str, d: float, m_a: float,
                m_b: float) -> None:
        band_acc = self.band_a if stream == "a" else self.band_b
        band = band_acc.delta()  # previsible: read BEFORE observing
        (self.stream_a if stream == "a" else self.stream_b).observe(
            d, m_a, m_b, band)
        # DEAD mirrors: one-place facts, pooled across streams (2.8).
        self.dead_mirror_a.bet(-m_a)
        self.dead_mirror_b.bet(-m_b)
        band_acc.observe(d)

    def certify(self, alpha_e: float, floor: int = 0) -> Optional[str]:
        """Evaluate the OPEN -> certificate transition (SMD 2.8).
        DIVERGENT takes precedence (conservative: blocks merges).

        floor (W3R-FILL-3, route "c", AUTHOR-FLAGGED reading): the
        AMD 3.1 familiarity floor read at certificate terminalization
        -- no certificate may terminalize while EITHER stream's event
        count on this channel is below the floor (2 = the theory's own
        familiarity unit, INT-FILL-1/INT-FILL-2; no new constant).
        Kills the one-sided certificate class (the wave-2 tick-16
        n_a=0/n_b=7 mule exhibit): a stream that has never or barely
        been drawn cannot testify to distinctness OR sameness. floor=0
        (default) = the wave-2 behavior."""
        if self.state != "OPEN":
            return None
        if floor > 0 and (self.stream_a.n_events < floor
                          or self.stream_b.n_events < floor):
            return None
        for w in (self.stream_a.d_plus, self.stream_a.d_minus,
                  self.stream_b.d_plus, self.stream_b.d_minus):
            if w.crossed(alpha_e):
                self.state = "DIVERGENT"
                return self.state
        boundary = math.log(1.0 / alpha_e)
        if (self.stream_a.min_of_four() >= boundary
                and self.stream_b.min_of_four() >= boundary):
            self.state = "SHARED"
            return self.state
        if (self.dead_mirror_a.crossed(alpha_e)
                and self.dead_mirror_b.crossed(alpha_e)):
            self.state = "DEAD"
            return self.state
        return None

    def terminal_band(self) -> float:
        """FILL-18: the certificate freezes the LARGER of the two
        per-stream terminal bands (the conservative anti-oscillation
        choice, mirroring SM-2's larger-scale tie-break idiom)."""
        return max(self.band_a.delta(), self.band_b.delta())


# =========================================================================
# Certificates (SMD 2.8, SM-21, SM-24(a)/FILL-4)
# =========================================================================


@dataclass
class ConsolidationCertificate:
    """Closure record of a consolidation verdict: terminal PER-CHANNEL
    bands (FROZEN constants -- the FILL-4 band-share quantity the split
    side inherits), exercised support, executed shape. The certificate
    declares the FILL-3 sub-Gaussian null scope."""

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
    """Closure record of CHALLENGE_DEATH (SM-21): certified DIVERGENT
    channels with terminal drift and band -- the FILL-5 re-nomination
    screen reads these."""

    pair: tuple[int, int]
    tier: str = "concept"
    divergent_channels: dict[str, float] = field(default_factory=dict)
    terminal_bands: dict[str, float] = field(default_factory=dict)
    tick: int = 0


# =========================================================================
# PairMonitor (SMD 2; SM-4, SM-6, SM-13, SM-22; SMD 3.3 dissolution)
# =========================================================================

PAIR_MONITOR_STATES: tuple[str, ...] = (
    "LIVE", "ARMED", "CONSOLIDATED", "CHALLENGE_DEAD", "CROSS_FIRED",
    "MEMBER_DEAD", "RETIRED",
)


@dataclass
class PairMonitor:
    """The equivalence monitor for one nominated pair (SMD 2). Shadow
    form SM-4: LIVE-COMMITTED CROSS-SCORING, READ-ONLY (SM-6) -- no
    monitor-private predictive state; only wealths, bands, dedup keys,
    provenance. d is ALWAYS l_A - l_B regardless of which stream the
    event is on. Dedup (SMD 2.7): (stream, channel, bucket) keys,
    re-armed per FILL-1 encounter per stream. The dissolution monitor
    (SMD 3.3) is a PairMonitor with b_is_inherited_view=True: a = the
    child, b = the parent's inherited view; its verdict basis is the
    child's stream alone (FILL-17), its consolidation routes to
    apply_dissolution, and child-better-at-home drift is override-birth
    pressure, not a peer challenge death."""

    a_id: int
    b_id: int
    tier: str = "concept"
    b_is_inherited_view: bool = False
    state: str = "LIVE"
    stream_a: StreamWealths = field(default_factory=StreamWealths)
    stream_b: StreamWealths = field(default_factory=StreamWealths)
    band_a: BandAccumulator = field(default_factory=BandAccumulator)
    band_b: BandAccumulator = field(default_factory=BandAccumulator)
    channels: dict[str, ChannelLedgerEntry] = field(default_factory=dict)
    dedup_seen: set[tuple[str, str, str]] = field(default_factory=set)
    events_a: int = 0
    events_b: int = 0
    nominated_by: str = "coactivation"
    nomination_tick: int = 0
    provenance_tick: int = 0
    reopen_count: int = 0
    n_eff: float = 0.0
    # TRK3-LOG-1 (pure logging): tick of the last scored evidence
    # event, stamped by the pool's score_event; journaled on closure
    # so retirement forensics can separate lapsed-traffic decay (the
    # SM-13 designed bound) from active-traffic decay. No decision
    # surface reads it.
    last_event_tick: int = 0
    # -- private (additive): per-stream encounter re-arm bookkeeping --
    enc_a: Optional[int] = None
    enc_b: Optional[int] = None
    channel_seeds: dict[str, float] = field(default_factory=dict)
    pair_seed: float = 0.0
    # W3R-FILL-2 (route "b"): cold-start length applied to every wealth
    # this monitor creates (5 = the frozen FILL-14 default).
    cold_start: int = 5
    # W3R-FILL-4 (route "d", AUTHOR-FLAGGED reading): outcome-change
    # dedup re-arm -- SMD 2.7's dwell honesty says a CONSTANT behavior
    # is one increment; a bucket REVISITED after the channel's outcome
    # changed is a fresh distinguishable agreement, not dwell. Under
    # this reading an outcome change re-arms the (stream, channel)
    # scored-bucket set; unchanged outcomes still dedup. False
    # (default) = the wave-2 once-per-bucket-per-encounter grain.
    dedup_rearm: bool = False
    last_bucket: dict[tuple[str, str], str] = field(default_factory=dict)

    def observe(self, stream: str, channel: str, bucket: str, d: float,
                m_a: float, m_b: float, encounter_id: int) -> bool:
        """Feed one attributed evidence event; returns False when the
        dedup rule swallows it (dwell honesty, SMD 2.7)."""
        if stream == "a":
            if self.enc_a != encounter_id:  # FILL-1 re-arm
                self.enc_a = encounter_id
                self.dedup_seen = {k for k in self.dedup_seen
                                   if k[0] != "a"}
        else:
            if self.enc_b != encounter_id:
                self.enc_b = encounter_id
                self.dedup_seen = {k for k in self.dedup_seen
                                   if k[0] != "b"}
        if self.dedup_rearm:
            # W3R-FILL-4: an outcome CHANGE on (stream, channel)
            # re-arms that channel's scored buckets for the stream.
            lb = self.last_bucket.get((stream, channel))
            if lb is not None and lb != bucket:
                self.dedup_seen = {
                    k for k in self.dedup_seen
                    if not (k[0] == stream and k[1] == channel)}
            self.last_bucket[(stream, channel)] = bucket
        key = (stream, channel, bucket)
        if key in self.dedup_seen:
            return False
        self.dedup_seen.add(key)
        band_acc = self.band_a if stream == "a" else self.band_b
        band = band_acc.delta()
        (self.stream_a if stream == "a" else self.stream_b).observe(
            d, m_a, m_b, band)
        band_acc.observe(d)
        entry = self.channels.get(channel)
        if entry is None:
            entry = ChannelLedgerEntry(channel=channel)
            seed = self.channel_seeds.get(channel, self.pair_seed)
            entry.band_a.seed = seed
            entry.band_b.seed = seed
            if self.cold_start != 5:
                entry.stream_a.set_cold_start(self.cold_start)
                entry.stream_b.set_cold_start(self.cold_start)
                entry.dead_mirror_a.cold_start = self.cold_start
                entry.dead_mirror_b.cold_start = self.cold_start
            self.channels[channel] = entry
        entry.observe(stream, d, m_a, m_b)
        if stream == "a":
            self.events_a += 1
        else:
            self.events_b += 1
        self.n_eff += 1.0
        return True

    def starved(self) -> Optional[str]:
        """SM-22: the stream empty SINCE NOMINATION, or None. The
        asymmetry is the world's routing, not the test's choice."""
        if self.events_a > 0 and self.events_b == 0:
            return "b"
        if self.events_b > 0 and self.events_a == 0:
            return "a"
        return None

    def ledger_states(self) -> dict[str, list[str]]:
        out: dict[str, list[str]] = {
            "SHARED": [], "DIVERGENT": [], "OPEN": [], "DEAD": []}
        for ch in sorted(self.channels):
            out[self.channels[ch].state].append(ch)
        return out

    def decay(self, steps: int) -> None:
        """SM-13 decay retirement clock + SM-2 band decay."""
        if steps <= 0:
            return
        self.n_eff *= RHO_RET ** steps
        self.band_a.decay(steps)
        self.band_b.decay(steps)
        for entry in self.channels.values():
            entry.band_a.decay(steps)
            entry.band_b.decay(steps)


# =========================================================================
# RunnerUpMonitor (RU-VAR-1, AUTHOR-FLAGGED; --consolidation runnerup)
# =========================================================================


@dataclass
class RunnerUpMonitor:
    """RU-VAR-1: a DIRECTIONAL runner-up adequacy monitor -- the
    EXISTING ruling-#13 identity-monitor species (monitors.
    IdentityMonitor) instantiated per serious runner-up of a match
    (co-activation-gated, SM-8 nomination), with null = "this runner-up
    (rival_id) is an adequate predictor of this committed stream
    (stream_id)" and challengers = the frozen commit-time population
    at ledger masses (the winner is the only rival whose score the
    cross-scoring feed computes; absent rivals contribute 0 -- the
    species' own conservative rule (i)). The wealth is the standard
    species wealth, refuted at the pool's own alpha discipline
    (boundary log(1/alpha_e), valence-flat). ADDITIONALLY accrues the
    prequential performance record: per-channel forward log-loss sums
    + counts of the SAME two lls each scored wealth update consumed
    (perf[ch] = [n, sum rival ll, sum stream-owner ll]) -- no new
    statistics, only logging of what the monitor already computes;
    the record DECAYS on the ordinary effective-evidence schedule
    (RHO_RET, the same clock/factor as n_eff -- RU-FILL-1(e) as
    amended by the R11 ruling; decay is applied in decay_all).
    Dedup = the species' own R4 rule at the FILL-1 encounter grain
    (event_key carries the encounter id and bucket). Lifecycle =
    the pair pool's plumbing: FILL-16 decay retirement, SM-14 alias
    moves, alpha accounting via monitors_opened."""

    stream_id: int
    rival_id: int
    tier: str = "concept"
    state: str = "LIVE"
    im: Any = None
    perf: dict[str, list] = field(default_factory=dict)
    encounters: set = field(default_factory=set)
    events: int = 0
    n_eff: float = 0.0
    nominated_by: str = "coactivation"
    nomination_tick: int = 0


# =========================================================================
# PairMonitorPool (SMD 2.9, 6.1; SM-7, SM-8, SM-11, SM-14, SM-23)
# =========================================================================


class PairMonitorPool:
    """Nomination, scoring, verdicts, execution routing.

    NOMINATION (SM-8), never scanned: co-activation top-two only (the
    call site passes at most ONE pair per co-activation event -- KPI
    K19(i)), near-spawn, split-children, context tenure runner-ups.
    Ancestor pairs route to the dissolution monitor (AMD 3.1 / SMD
    3.3). ALPHA (SM-7): alpha_e per opened monitor per firing family
    (consolidation, distinctness), linear declared accounting --
    alpha_budget() reports the bound. EXECUTION (SM-11/SM-23 under the
    REM-1/REM-2 amendments): pair-level crossing TRIGGERS only; the
    shape is decided only at FULL certification -- full merge iff ALL
    exercised channels SHARED (DEAD excluded both directions) and
    nothing outside exercised support; a fully-certified mixed ledger
    -> hoist with DIVERGENT/DEAD as overrides; ANY open remainder (and
    every starved fire, REM-2) arms and defers. Early-hoist is
    PENDING and NOT implemented (SM-11). Destructive executions go
    through founding.py (FILL-2) via the pluggable `executor`
    (learner-wired; the pool holds no Journal), certificate-bound
    (SM-23)."""

    def __init__(self, ontology: Any, hierarchy: Any,
                 alpha_e: float = ALPHA_E) -> None:
        self.ontology = ontology
        self.hierarchy = hierarchy
        self.alpha_e = alpha_e
        self.boundary = math.log(1.0 / alpha_e)
        self.monitors: dict[tuple[str, int, int], PairMonitor] = {}
        self.monitors_opened = 0
        # FILL-4 registry: consolidation-born structures' certificates,
        # keyed (tier, node_id) -- monitors.py band-share lookup.
        self.consolidation_certificates: dict[
            tuple[str, int], ConsolidationCertificate] = {}
        # FILL-5 gate: distinctness certificates + post-closure drift
        # screens, keyed (tier, a, b).
        self.distinctness_certificates: dict[
            tuple[str, int, int], DistinctnessCertificate] = {}
        self._reopen_drift: dict[tuple[str, int, int],
                                 dict[str, tuple[float, int]]] = {}
        self._reopen_counts: dict[tuple[str, int, int], int] = {}
        # Terminal ledger snapshots of closed monitors (hoist partition
        # seed for the arbitration, SM-23; analysis surface).
        self.closed_ledgers: dict[tuple[str, int, int],
                                  dict[str, str]] = {}
        self._events: list[EventRecord] = []
        # Learner-wired execution hook: executor(monitor, certificate,
        # shape, tick) -> bool (True = executed). None defers.
        self.executor: Optional[Any] = None
        # Wave-3 cure-route attributes (post-init, learner-wired; the
        # defaults reproduce the wave-2 gated build exactly).
        self.cold_start: int = 5          # route "b" (W3R-FILL-2)
        self.familiarity_floor: int = 0   # route "c" (W3R-FILL-3)
        self.dedup_rearm: bool = False    # route "d" (W3R-FILL-4)
        # Route "f" (TRK3-FILL-1, AUTHOR-FLAGGED; track-3 closeout):
        # completes FILL-21's no-SHARED guard -- on a FULLY-certified
        # ledger with NO SHARED channel (no hoist/merge payload, so
        # nothing is preempted), challenge death also fires at the
        # grain SM-21's instruments are defined on ("per stream, and
        # per channel (2.8)"): one certified-DIVERGENT channel whose
        # OWN stream-a D_plus AND stream-b D_minus both crossed. The
        # pooled pair-level quorum is structurally uncrossable there
        # (divergent payoffs summed against agreeing/dead payoffs),
        # so the guard's "challenge-death route not yet crossed"
        # assumption fails and earned distinctness closes as decay
        # retirement (wave-2 K17 forensics: gc-s1 5301 all-DIVERGENT
        # retirements vs 46 challenge deaths). False (default) =
        # pooled-only, the wave-2 gated build.
        self.channel_grain_challenge: bool = False
        self.pending_executions: list[tuple[tuple[str, int, int], str]] = []
        # RU-VAR-1 (--consolidation runnerup; False = the pairwise
        # build, byte-identical): concept-tier peer nominations open
        # DIRECTIONAL RunnerUpMonitors instead of PairMonitors; the
        # dissolution route and the context tier are unchanged
        # (RU-FILL-1 scope). ru_monitors keyed (tier, stream, rival);
        # ru_refuted = pairs marked divergent by a fired monitor
        # (blocked from re-nomination for the run -- the prequential
        # path carries no band basis for the FILL-5 drift screen).
        self.runnerup_mode: bool = False
        self.ru_monitors: dict[tuple[str, int, int],
                               RunnerUpMonitor] = {}
        self.ru_refuted: dict[tuple[str, int, int], list[str]] = {}
        self.ru_masses_fn: Optional[Any] = None
        # SCREEN-1 attribution matrix (final-report 3.1; SCR-FILL-1/3,
        # AUTHOR-FLAGGED). Defaults = the pairwise-commit control,
        # byte-identical to the R14 build.
        #   mirror_mode: "none" = committed-stream-only evidence
        #     (control); "event" = arm b (mirror on a co-activated
        #     runner-up, per event); "state" = arm c (mirror once the
        #     pair holds a licensed sharing state).
        self.mirror_mode: str = "none"
        # Arm c licensing bookkeeping: per pair key, (distinct
        # co-activation encounters seen, last encounter id). A pair is
        # licensed once the count reaches the SAME cold-start length
        # the monitor's own first bet uses (no new constant).
        self.coact_license_n: int = cold_start_len(ALPHA_E)
        self._coact_enc: dict[tuple[str, int, int],
                              tuple[int, int]] = {}
        self.licensed_pairs: set[tuple[str, int, int]] = set()
        # Lever "suff" (SCR-FILL-3): consolidation fire sufficiency at
        # the per-channel ledger grain. False (default) = pooled SM-5
        # quorum only.
        self.ledger_grain_fire: bool = False
        self.ledger_grain_fires: int = 0
        # ---- PREP-2 (SCR2-FILL-1/3, AUTHOR-FLAGGED; defaults = the
        # SCREEN-1 build, byte-identical). ----
        # ARM "c" as redefined by PREP-2: runner-up monitors as the
        # single species made PER-CHANNEL EXPRESSIVE -- a fired monitor
        # marks ONLY the channels responsible (the TRK3-FILL-1
        # per-channel challenge-death grain, reused: a per-channel
        # distinctness verdict with the pair left open) instead of
        # killing the pair; the verdict half stays the RU-FILL-2
        # refit-pooled-predictive three-way at encounter closes.
        # Carried caveat (TRK3-FILL-1): the widened grain BREACHED the
        # K17(iii) distinctness budget on the R13 6k confirmation (43
        # SAME-OBJECT closures vs 11.93) -- distinctness_budget() is
        # reported in every run (learner dump + K17 note).
        self.ru_channel_refutation: bool = False
        # Pair-grain settled-DIVERGENT channel marks, keyed
        # self._key(tier, a, b); score_event skips marked channels and
        # the RU-FILL-2 verdict prices around them (they stay with the
        # children, exactly as certified-DIVERGENT channels do).
        self.ru_divergent: dict[tuple[str, int, int], set[str]] = {}
        self.ru_channel_marks: int = 0
        # LEVER "suff" as redefined by PREP-2 (SCR2-FILL-3): the fire
        # is ripe when the certified-SHARED channels pay the node
        # price on their own (sum over SHARED channels of the
        # conservative min-stream consolidation wealth >= the tier
        # ledger's log(1/p_new) - log(1+|v|/v0), via node_price_fn);
        # unsettled (OPEN) channels no longer block the verdict -- the
        # shape is decided on the certified subset and OPEN channels
        # stay with the children (the divergent placement), moved up
        # later by the existing AMD 7.1 re-hoisting path.
        self.suff_fire: bool = False
        self.suff_fires: int = 0
        self.node_price_fn: Optional[Any] = None

    # ------------------------------------------------------------------
    def _key(self, tier: str, a_id: int, b_id: int
             ) -> tuple[str, int, int]:
        return (tier, min(a_id, b_id), max(a_id, b_id))

    def alpha_budget(self) -> float:
        """SM-7 declared bound: expected false structural verdicts <=
        monitors opened x families x alpha_e (families = 2 while the
        early-hoist family stays PENDING)."""
        return self.monitors_opened * 2 * self.alpha_e

    def distinctness_budget(self) -> float:
        """SCR2-FILL-1 carried caveat surface: the distinctness
        family's own SM-7 linear bound (monitors opened x alpha_e).
        Under arm "c" every per-channel refutation mark draws on this
        budget; the TRK3-FILL-1 record shows the per-channel grain
        BREACHING its K17(iii) budget (43 vs 11.93), so the budget and
        the mark count are reported in every run."""
        return self.monitors_opened * self.alpha_e

    def nominate(self, a_id: int, b_id: int, route: str, tier: str,
                 tick: int, pair_seed: float = 0.0,
                 channel_seeds: Optional[dict[str, float]] = None
                 ) -> Optional[PairMonitor]:
        if a_id == b_id:
            return None
        dissolution = False
        h = self.hierarchy
        if h is not None and not route == "dissolution":
            try:
                if h.is_ancestor(b_id, a_id, tier):
                    dissolution = True  # a = child, b = ancestor view
                elif h.is_ancestor(a_id, b_id, tier):
                    a_id, b_id = b_id, a_id
                    dissolution = True
            except (AttributeError, NotImplementedError):
                pass
        if route == "dissolution":
            dissolution = True  # caller-declared (child, parent) order
        if (self.runnerup_mode and tier == "concept"
                and not dissolution):
            # RU-VAR-1: peer pairs open BOTH directional runner-up
            # monitors; each direction accrues only when its stream
            # owner wins commits, so the missing evidence direction
            # fills from bid-defined placement (or honestly stays
            # empty and is simply not a contributing direction).
            return self._nominate_runnerup(a_id, b_id, route, tier,
                                           tick)
        key = ((tier, a_id, b_id) if dissolution
               else self._key(tier, a_id, b_id))
        if key in self.monitors:
            return None
        reopen = 0
        cert = self.distinctness_certificates.get(
            self._key(tier, a_id, b_id))
        if cert is not None:
            if not self._reopen_screen_open(tier, a_id, b_id, cert):
                return None  # FILL-5: certificate-gated re-nomination
            reopen = self._reopen_counts.get(
                self._key(tier, a_id, b_id), 0) + 1
            self._reopen_counts[self._key(tier, a_id, b_id)] = reopen
            del self.distinctness_certificates[
                self._key(tier, a_id, b_id)]
            self._reopen_drift.pop(self._key(tier, a_id, b_id), None)
        if dissolution:
            mon = PairMonitor(a_id=a_id, b_id=b_id, tier=tier,
                              b_is_inherited_view=True)
        else:
            lo, hi = min(a_id, b_id), max(a_id, b_id)
            mon = PairMonitor(a_id=lo, b_id=hi, tier=tier)
        mon.nominated_by = route
        mon.nomination_tick = tick
        mon.provenance_tick = tick  # fresh-evidence floor (SMD 2.9)
        mon.reopen_count = reopen
        mon.pair_seed = pair_seed
        mon.band_a.seed = pair_seed
        mon.band_b.seed = pair_seed
        if channel_seeds:
            mon.channel_seeds = dict(channel_seeds)
        # Wave-3 cure routes (pool-level, set once at creation).
        mon.dedup_rearm = self.dedup_rearm
        if self.cold_start != 5:
            mon.cold_start = self.cold_start
            mon.stream_a.set_cold_start(self.cold_start)
            mon.stream_b.set_cold_start(self.cold_start)
        self.monitors[key] = mon
        self.monitors_opened += 1
        self._events.append(PairNominated(
            tick=tick, tier=tier, a_id=mon.a_id, b_id=mon.b_id,
            route=route, reopen_count=reopen,
            dissolution_monitor=dissolution))
        return mon

    # ------------------------------------------------------------------
    # RU-VAR-1 runner-up monitor plumbing (--consolidation runnerup)
    # ------------------------------------------------------------------

    def _nominate_runnerup(self, a_id: int, b_id: int, route: str,
                           tier: str, tick: int
                           ) -> Optional[RunnerUpMonitor]:
        """Open the pair's directional runner-up monitors (RU-VAR-1):
        the ruling-#13 species with null = the rival adequate on the
        stream, at the pool's alpha (alpha_e) and the frozen
        commit-time population masses. A pair a fired monitor marked
        divergent is not reopened this run."""
        pkey = self._key(tier, a_id, b_id)
        if pkey in self.ru_refuted:
            return None
        from .monitors import IdentityMonitor  # lazy sibling (MM-1)
        opened: Optional[RunnerUpMonitor] = None
        for s, r in ((a_id, b_id), (b_id, a_id)):
            k = (tier, s, r)
            if k in self.ru_monitors:
                continue
            masses = (self.ru_masses_fn()
                      if self.ru_masses_fn is not None else {})
            im = IdentityMonitor(-1, r, self.alpha_e, None, masses)
            ru = RunnerUpMonitor(stream_id=s, rival_id=r, tier=tier,
                                 im=im, nominated_by=route,
                                 nomination_tick=tick)
            self.ru_monitors[k] = ru
            self.monitors_opened += 1  # SM-7 linear alpha accounting
            self._events.append(PairNominated(
                tick=tick, tier=tier, a_id=s, b_id=r, route=route,
                reopen_count=0, dissolution_monitor=False))
            opened = ru
        return opened

    def _refute_runnerup(self, key: tuple[str, int, int],
                         ru: RunnerUpMonitor, tick: int) -> None:
        """A fired runner-up monitor refutes the null "rival adequate
        on this stream": the pair is marked DIVERGENT for the channels
        whose net prequential record favors the stream owner
        (RU-VAR-1: fired -> challenge dead)."""
        pkey = self._key(ru.tier, ru.stream_id, ru.rival_id)
        div = sorted(c for c, p in ru.perf.items() if p[2] > p[1])
        self.ru_refuted[pkey] = div
        self._events.append(ChallengeDied(
            tick=tick, tier=ru.tier, a_id=pkey[1], b_id=pkey[2],
            d_plus_a=ru.im.W, d_minus_b=0.0, divergent_channels=div))
        self._close_runnerup_pair(ru.tier, pkey[1], pkey[2],
                                  "challenge_dead", tick)

    def _mark_runnerup_channels(self, key: tuple[str, int, int],
                                ru: RunnerUpMonitor, tick: int) -> None:
        """ARM "c" (SCR2-FILL-1, AUTHOR-FLAGGED): the per-channel
        expressive refutation. A fired runner-up monitor marks ONLY
        the channels responsible -- those whose net prequential record
        favors the stream owner over the rival (the SAME attribution
        _refute_runnerup already computes; the TRK3-FILL-1 discipline
        applied: a distinctness verdict lands at the channel grain,
        the pair stays OPEN) -- instead of killing the pair.

        Settlement: the marked channels are dropped from BOTH
        directions' prequential records and score_event stops feeding
        them (they are settled DIVERGENT for the pair; the RU-FILL-2
        verdict prices around them and they stay with the children).
        The FIRED monitor's wealth is spent on that statement: it is
        replaced by a fresh ruling-#13 e-process (same alpha, fresh
        frozen masses), and monitors_opened increments -- the SM-7
        linear alpha accounting stays honest, one budget draw per
        opened bet. The un-fired direction keeps its wealth (a valid
        e-process; its future feeds simply skip the marked channels).
        An unattributable fire (no channel with owner-favoring net
        record) marks nothing and only resets the spent monitor --
        instrumented via the empty-channel mark event."""
        pkey = self._key(ru.tier, ru.stream_id, ru.rival_id)
        div = sorted(c for c, p in ru.perf.items() if p[2] > p[1])
        marked = self.ru_divergent.setdefault(pkey, set())
        new_marks = [c for c in div if c not in marked]
        marked.update(new_marks)
        self.ru_channel_marks += len(new_marks)
        self._events.append(ChallengeDied(
            tick=tick, tier=ru.tier, a_id=pkey[1], b_id=pkey[2],
            d_plus_a=ru.im.W, d_minus_b=0.0,
            divergent_channels=new_marks, channel_mark=True))
        # Drop settled channels from BOTH directions' records.
        members = {ru.stream_id, ru.rival_id}
        for other in self.ru_monitors.values():
            if (other.tier == ru.tier
                    and {other.stream_id, other.rival_id} == members):
                for c in div:
                    other.perf.pop(c, None)
        # Fresh e-process for the fired direction only.
        from .monitors import IdentityMonitor  # lazy sibling (MM-1)
        masses = (self.ru_masses_fn()
                  if self.ru_masses_fn is not None else {})
        ru.im = IdentityMonitor(-1, ru.rival_id, self.alpha_e, None,
                                masses)
        self.monitors_opened += 1  # SM-7 linear alpha accounting

    def _close_runnerup_pair(self, tier: str, a_id: int, b_id: int,
                             reason: str, tick: int) -> None:
        """Close every directional monitor of the pair (both
        directions share one fate: consolidated, challenge_dead)."""
        members = {a_id, b_id}
        for k in list(self.ru_monitors):
            ru = self.ru_monitors[k]
            if ru.tier != tier:
                continue
            if {ru.stream_id, ru.rival_id} != members:
                continue
            ru.state = reason.upper()
            self._events.append(PairMonitorClosed(
                tick=tick, tier=tier, a_id=ru.stream_id,
                b_id=ru.rival_id, reason=reason,
                n_events_a=ru.events, n_events_b=0))
            del self.ru_monitors[k]

    # ------------------------------------------------------------------
    def _reopen_screen_open(self, tier: str, a_id: int, b_id: int,
                            cert: DistinctnessCertificate) -> bool:
        """FILL-5 / SM-26(a) previsible screen (FILL-19 accumulator):
        every certified-DIVERGENT channel must show post-closure running
        drift back INSIDE its recorded band, each with at least one
        observation. World-driven, finite in a stationary world."""
        drift = self._reopen_drift.get(self._key(tier, a_id, b_id), {})
        for ch in cert.divergent_channels:
            got = drift.get(ch)
            if got is None or got[1] < 1:
                return False
            mean, _n = got
            if abs(mean) > cert.terminal_bands.get(ch, 0.0):
                return False
        return True

    def note_pair_drift(self, tier: str, a_id: int, b_id: int,
                        channel: str, d: float) -> None:
        """Post-closure evidence feed for the FILL-5 screen: the
        co-activation cross-score differential (free -- matching
        computed both scores) on a challenge-dead pair's channels."""
        key = self._key(tier, a_id, b_id)
        if key not in self.distinctness_certificates:
            return
        per = self._reopen_drift.setdefault(key, {})
        mean, n = per.get(channel, (0.0, 0))
        per[channel] = ((mean * n + d) / (n + 1), n + 1)

    # ------------------------------------------------------------------
    def note_coactivation(self, tier: str, a_id: int, b_id: int,
                          encounter_id: int) -> None:
        """ARM c (SCR-FILL-1 reading "state"): count the DISTINCT
        FILL-1 encounters on which this pair co-activated. At
        cold_start_len(alpha_e) distinct encounters -- the same clock
        the monitor's own first bet uses, no new constant -- the pair
        holds the evidence-sharing state and every later evidence
        event of either member feeds both streams."""
        if self.mirror_mode != "state":
            return
        key = self._key(tier, a_id, b_id)
        if key in self.licensed_pairs:
            return
        n, last = self._coact_enc.get(key, (0, -1))
        if encounter_id == last:
            return
        n += 1
        self._coact_enc[key] = (n, encounter_id)
        if n >= self.coact_license_n:
            self.licensed_pairs.add(key)

    def score_event(self, committed_id: int, channel: str, bucket: str,
                    l_committed: float,
                    l_counterpart_of: dict[int, float],
                    l_fallback: float, encounter_id: int,
                    tick: int, tier: str = "concept",
                    mirror_ids: Optional[set[int]] = None) -> None:
        """Feed one deduplicated evidence event of a committed instance
        to every live monitor OF THE EVENT'S TIER holding committed_id
        as a member (READ-ONLY cross-scoring, SM-6).

        W3R-FIX-1 (wave-3 cure round, defect found by replay probe):
        the feed previously matched monitors by NUMERIC id alone, and
        concept and context ids collide numerically (the BUG-11
        lesson). A context-tier evidence event whose committed context
        id equals a concept-monitor member id fed that CONCEPT monitor
        context-tier channels (rung:/agg:), leaving permanently-OPEN
        foreign channels in its ledger -- an unreachable-by-
        construction FILL-21 defer that silently blocked the SM-11
        full merge for every id-colliding pair (measured: supplyproven
        s2 pair (2,3) fully SHARED on all real channels by tick 55,
        blocked at 4000 by OPEN rung:* channels). Monitors now consume
        only their own tier's stream (SMD tier symmetry)."""
        for mon in self.monitors.values():
            if mon.state not in ("LIVE", "ARMED"):
                continue
            if mon.tier != tier:
                continue
            if committed_id == mon.a_id:
                stream, other = "a", mon.b_id
            elif committed_id == mon.b_id:
                stream, other = "b", mon.a_id
            else:
                continue
            l_other = l_counterpart_of.get(other)
            if l_other is None:
                continue
            if stream == "a":
                d = l_committed - l_other
                m_a, m_b = (l_committed - l_fallback,
                            l_other - l_fallback)
            else:
                d = l_other - l_committed
                m_a, m_b = (l_other - l_fallback,
                            l_committed - l_fallback)
            if mon.observe(stream, channel, bucket, d, m_a, m_b,
                           encounter_id):
                mon.last_event_tick = tick  # TRK3-LOG-1
            # SCREEN-1 arms b/c (SCR-FILL-1, AUTHOR-FLAGGED): the SAME
            # evidence event also feeds the OTHER member's stream when
            # that member is an admissible non-committed observer.
            # (d, m_a, m_b) are canonical a-relative quantities -- only
            # the stream attribution changes, so the mirrored feed adds
            # no arithmetic and no new statistic; it rules that the
            # runner-up's cross-score IS observation of the runner-up.
            if self.mirror_mode != "none":
                if self.mirror_mode == "event":
                    ok = (mirror_ids is not None and other in mirror_ids)
                else:
                    ok = (self._key(mon.tier, mon.a_id, mon.b_id)
                          in self.licensed_pairs)
                if ok and mon.observe("b" if stream == "a" else "a",
                                      channel, bucket, d, m_a, m_b,
                                      encounter_id):
                    mon.last_event_tick = tick
        if self.runnerup_mode:
            # RU-VAR-1: the SAME deduplicated evidence event feeds
            # every live runner-up monitor whose STREAM owner is the
            # committed instance's concept. null_ll = the rival's
            # (runner-up's) score on the event; the winner is the only
            # supplied challenger (its frozen ledger mass is in the
            # monitor's mixture). The prequential record logs exactly
            # the two lls the wealth update consumed.
            ekey = "%d:%s" % (encounter_id, bucket)
            for ru in self.ru_monitors.values():
                if (ru.tier != tier or ru.state != "LIVE"
                        or ru.stream_id != committed_id):
                    continue
                l_r = l_counterpart_of.get(ru.rival_id)
                if l_r is None:
                    continue
                # ARM "c" (SCR2-FILL-1): a refutation-marked channel is
                # settled DIVERGENT for the pair -- no further feeds.
                if (self.ru_channel_refutation
                        and channel in self.ru_divergent.get(
                            self._key(tier, ru.stream_id,
                                      ru.rival_id), ())):
                    continue
                before = ru.im.n_events
                ru.im.update((ekey, channel), l_r,
                             {str(committed_id): l_committed})
                if ru.im.n_events == before:
                    continue  # R4 dedup swallowed it
                p = ru.perf.setdefault(channel, [0, 0.0, 0.0])
                p[0] += 1
                p[1] += l_r
                p[2] += l_committed
                ru.events += 1
                ru.n_eff += 1.0
                ru.encounters.add(encounter_id)

    # ------------------------------------------------------------------
    def verdicts(self, tick: int) -> list[EventRecord]:
        """Collect crossings -> events; route executions (Section 19
        via the wired executor; FILL-2: destructive edits ONLY on
        certification)."""
        for key in list(self.monitors):
            mon = self.monitors[key]
            if mon.state not in ("LIVE", "ARMED"):
                continue
            # 1. per-channel certificate transitions (SM-10).
            # W3R-FILL-3 (route "c"): the familiarity floor applies to
            # peer monitors only -- the dissolution monitor's b-side is
            # a VIEW of the same population (FILL-17), not a second
            # evidence stream, so the floor's both-streams reading
            # would bar dissolution by construction there.
            floor = (0 if mon.b_is_inherited_view
                     else self.familiarity_floor)
            for ch in sorted(mon.channels):
                entry = mon.channels[ch]
                new = entry.certify(self.alpha_e, floor=floor)
                if new is not None:
                    self._events.append(PairChannelCertified(
                        tick=tick, tier=mon.tier, a_id=mon.a_id,
                        b_id=mon.b_id, channel=ch, state=new,
                        band=entry.terminal_band(),
                        n_events_a=entry.stream_a.n_events,
                        n_events_b=entry.stream_b.n_events))
            if mon.b_is_inherited_view:
                self._dissolution_verdict(key, mon, tick)
                continue
            # 2. challenge death (SM-21): both home crossings, AND a
            # nonempty certified-DIVERGENT set (FILL-20: the closure
            # certificate's content IS the divergent channels; without
            # one channel certified, a pooled cold-start spike -- the
            # SM-3 contamination shape -- could close a mixed pair
            # before its ledger holds the partition seed).
            pooled_cd = (mon.stream_a.d_plus.crossed(self.alpha_e)
                         and mon.stream_b.d_minus.crossed(self.alpha_e)
                         and any(e.state == "DIVERGENT"
                                 for e in mon.channels.values()))
            # TRK3-FILL-1 (route "f", AUTHOR-FLAGGED): the pooled
            # pair-level D wealths sum divergent-channel payoffs
            # against agreeing/dead-channel payoffs, so on the modal
            # multi-channel partially-divergent pair the pooled
            # quorum is structurally uncrossable and the earned
            # distinctness closes as attrition (wave-2 K17 forensics:
            # gc-s1 5301 DIVERGENT-certified retirements vs 46
            # challenge deaths; the 2k anatomy probe shows the class
            # retires with OPEN remainder, waiting on certification
            # totality that decay never allows). This route reads the
            # SM-21 quorum at the grain its instruments are defined
            # on ("per stream, and per channel (2.8)"): challenge
            # death also fires when NO channel is certified SHARED
            # (a SHARED certificate = genuine shared payload; the
            # consolidation shapes keep priority there) and SOME
            # certified-DIVERGENT channel crossed BOTH home
            # directions (its stream-a D_plus AND its stream-b
            # D_minus, each its own alpha_e e-process; the SMD
            # both-crossings bound argument unchanged, applied per
            # channel). Like the pooled quorum -- and unlike the
            # FILL-21 consolidation SHAPES -- the distinctness
            # verdict does not wait for ledger totality; an OPEN
            # remainder is permitted (FILL-20's certificate content
            # is what SM-21 requires, and it is present).
            # Certificates are floor-respecting (W3R-FILL-3), so
            # this route is gated exactly as every certificate is.
            channel_cd = False
            if self.channel_grain_challenge and not pooled_cd:
                states = mon.ledger_states()
                channel_cd = (not states["SHARED"]
                              and any(
                                  e.state == "DIVERGENT"
                                  and e.stream_a.d_plus.crossed(
                                      self.alpha_e)
                                  and e.stream_b.d_minus.crossed(
                                      self.alpha_e)
                                  for e in mon.channels.values()))
            if pooled_cd or channel_cd:
                self._close_challenge_dead(key, mon, tick)
                continue
            # 3. cross-fire: foreign-direction D crossing.
            if (mon.stream_a.d_minus.crossed(self.alpha_e)
                    or mon.stream_b.d_plus.crossed(self.alpha_e)):
                mon.state = "CROSS_FIRED"
                self._close(key, mon, "cross_fired", tick)
                continue
            # 4. consolidation trigger (SM-5 mutual; SM-22 starved).
            starved = mon.starved()
            if starved is None:
                fired = (mon.stream_a.min_of_four() >= self.boundary
                         and mon.stream_b.min_of_four() >= self.boundary)
            else:
                live = (mon.stream_a if starved == "b"
                        else mon.stream_b)
                fired = live.min_of_four() >= self.boundary
            # LEVER "suff" (SCR-FILL-3, AUTHOR-FLAGGED): the fire's
            # sufficiency condition read at the grain SMD 2.8 defines
            # the ledger on. The POOLED SM-5 quorum sums heterogeneous
            # channels, so a PARTIALLY divergent pair -- exactly the
            # hoist's own signature, and exactly a kind over two
            # individuals -- can never cross it: the divergent
            # channel's payoffs cancel the agreeing channels'. Under
            # this reading a non-starved monitor whose exercised
            # ledger is FULLY certified is ripe, and FILL-21 (as
            # amended) decides the shape from that ledger exactly as
            # it does today. Certification still requires BOTH
            # streams, and starved pairs still defer, so no structure
            # is bought from one-sided evidence.
            if (self.ledger_grain_fire and not fired and starved is None
                    and mon.channels
                    and not mon.ledger_states()["OPEN"]):
                fired = True
                self.ledger_grain_fires += 1
            # LEVER "suff" as redefined by PREP-2 (SCR2-FILL-3,
            # AUTHOR-FLAGGED): the fire is ripe when the certified-
            # SHARED channels PAY THE NODE PRICE on their own -- the
            # sum over SHARED-certified channels of the conservative
            # min-stream consolidation wealth (each >= log(1/alpha_e)
            # at certification; the same min-of-four instrument the
            # pooled quorum reads) against the tier ledger's own node
            # price log(1/p_new) - log(1+|v|/v0) (node_price_fn,
            # learner-wired). Unsettled channels no longer gate
            # ripeness; starved monitors still defer (REM-2), and
            # certification still requires both streams, so no
            # structure is bought from one-sided evidence.
            if (self.suff_fire and not fired and starved is None
                    and self.node_price_fn is not None):
                shared_e = [e for e in mon.channels.values()
                            if e.state == "SHARED"]
                if shared_e:
                    paid = sum(min(e.stream_a.min_of_four(),
                                   e.stream_b.min_of_four())
                               for e in shared_e)
                    if paid >= self.node_price_fn(mon.tier):
                        fired = True
                        self.suff_fires += 1
            if fired:
                self._consolidation_fire(key, mon, tick,
                                         starved is not None)
        if self.runnerup_mode:
            # RU-VAR-1 refutation sweep: the species boundary at the
            # pool's own alpha discipline (valence-flat, alpha_s0 =
            # alpha_e was set at construction, so boundary =
            # log(1/alpha_e)).
            for k in list(self.ru_monitors):
                ru = self.ru_monitors.get(k)
                if ru is None or ru.state != "LIVE":
                    continue
                if ru.im.fired(0.0, 1.0):
                    if self.ru_channel_refutation:
                        # ARM "c" (SCR2-FILL-1): mark the responsible
                        # channels only; the pair stays open.
                        self._mark_runnerup_channels(k, ru, tick)
                    else:
                        self._refute_runnerup(k, ru, tick)
        out = self._events
        self._events = []
        return out

    # ------------------------------------------------------------------
    def _arm_deferred(self, mon: PairMonitor, tick: int,
                      starved: bool) -> None:
        """ARM the pair and record ONE deferred fire (the FILL-21
        deferral device; for starved fires this event IS the recorded
        SM-22 cap, REM-2)."""
        if mon.state != "ARMED":
            mon.state = "ARMED"
            self._events.append(ConsolidationFired(
                tick=tick, tier=mon.tier, a_id=mon.a_id,
                b_id=mon.b_id, shape="deferred",
                min_wealth_a=mon.stream_a.min_of_four(),
                min_wealth_b=mon.stream_b.min_of_four(),
                starved=starved))

    def _consolidation_fire(self, key: tuple[str, int, int],
                            mon: PairMonitor, tick: int,
                            starved: bool) -> None:
        """FILL-21 AS AMENDED BY REM-1/REM-2 (wave-1 evaluation):
        the executed shape is decided ONLY at FULL certification --
        every exercised channel SHARED/DIVERGENT/DEAD -- and a starved
        fire never decides a shape at all.

        REM-2 (SM-22 amended route): a starved pair defers (ARMED,
        the cap recorded on the deferred event) or is retired by the
        FILL-16 decay clock; it NEVER births a parent -- one-sided
        evidence cannot supply the hoist's lifted payload, and the
        wave-1 measured 22-164 vacuous levels per run were exactly
        these empty parents.

        REM-1 (FILL-21 amended): an incompletely-certified ledger
        (any OPEN channel) ARMs and defers, whatever mixture of
        SHARED/DIVERGENT it already holds -- the first DIVERGENT
        certificate no longer converts a still-being-earned duplicate
        pair into a structure-adding hoist. At full certification:
        full merge iff no DIVERGENT, at least one SHARED, and nothing
        outside exercised support (SM-11's no-residue condition);
        else hoist (the certified mixed signature). A fully-certified
        ledger with NO SHARED channel (all DEAD, or DIVERGENT+DEAD
        with the challenge-death route not yet crossed) defers: there
        is no shared payload to lift and no certified identity to
        merge (the FILL-20-consistent guard, ledgered)."""
        states = mon.ledger_states()
        shared, divergent = states["SHARED"], states["DIVERGENT"]
        dead = states["DEAD"]
        exercised = sorted(mon.channels)
        if starved:
            self._arm_deferred(mon, tick, starved=True)
            return
        # SCR2-FILL-3 (lever "suff", AUTHOR-FLAGGED): unsettled (OPEN)
        # channels no longer block the verdict WHEN shared payload is
        # certified -- the shape is decided on the certified subset;
        # OPEN channels remain exercised support, land in the
        # override set (exercised - shared, exactly the divergent
        # placement: they stay with the children), and the existing
        # AMD 7.1 re-hoisting path moves them up if they later
        # certify shared. Default (suff off) = REM-1 verbatim: any
        # OPEN remainder ARMs and defers.
        if states["OPEN"] and not (self.suff_fire and shared):
            self._arm_deferred(mon, tick, starved=False)
            return
        if not exercised:
            self._arm_deferred(mon, tick, starved=False)
            return
        if not shared:
            self._arm_deferred(mon, tick, starved=False)
            return
        no_residue = not self._channels_outside(mon, exercised)
        shape = ("full_merge" if not divergent and not states["OPEN"]
                 and no_residue else "hoist")
        cert = ConsolidationCertificate(
            pair=(mon.a_id, mon.b_id), tier=mon.tier, shape=shape,
            terminal_channel_bands={
                c: mon.channels[c].terminal_band() for c in exercised},
            exercised_support=exercised, shared=list(shared),
            divergent=list(divergent), tick=tick)
        self._events.append(ConsolidationFired(
            tick=tick, tier=mon.tier, a_id=mon.a_id, b_id=mon.b_id,
            shape=shape, min_wealth_a=mon.stream_a.min_of_four(),
            min_wealth_b=mon.stream_b.min_of_four(), starved=starved))
        # FILL-4 band-share registry: both members (and any structure
        # the executor founds) carry the certificate.
        for nid in (mon.a_id, mon.b_id):
            self.consolidation_certificates[(mon.tier, nid)] = cert
        executed = False
        if self.executor is not None:
            executed = bool(self.executor(mon, cert, shape, tick))
        if not executed:
            self.pending_executions.append((key, shape))
        _ = dead  # DEAD routes as override at the executor (SM-10)
        mon.state = "CONSOLIDATED"
        self._close(key, mon, "consolidated", tick)

    def _dissolution_verdict(self, key: tuple[str, int, int],
                             mon: PairMonitor, tick: int) -> None:
        """FILL-17: the (child, parent-inherited) monitor's verdicts on
        the CHILD's stream alone (SMD 3.3 -- 'interchangeable on the
        child's stream, and both beat fallback' -> dissolve; drift the
        other way is override-birth pressure, closed as challenge death
        with the certificate)."""
        if mon.stream_a.min_of_four() >= self.boundary:
            states = mon.ledger_states()
            cert = ConsolidationCertificate(
                pair=(mon.a_id, mon.b_id), tier=mon.tier,
                shape="dissolution",
                terminal_channel_bands={
                    c: mon.channels[c].terminal_band()
                    for c in sorted(mon.channels)},
                exercised_support=sorted(mon.channels),
                shared=states["SHARED"], divergent=states["DIVERGENT"],
                tick=tick)
            self._events.append(ConsolidationFired(
                tick=tick, tier=mon.tier, a_id=mon.a_id, b_id=mon.b_id,
                shape="dissolution",
                min_wealth_a=mon.stream_a.min_of_four(),
                min_wealth_b=mon.stream_b.min_of_four(), starved=False))
            executed = False
            if self.executor is not None:
                executed = bool(self.executor(mon, cert, "dissolution",
                                              tick))
            if not executed:
                self.pending_executions.append((key, "dissolution"))
            mon.state = "CONSOLIDATED"
            self._close(key, mon, "consolidated", tick)
        elif (mon.stream_a.d_plus.crossed(self.alpha_e)
              and any(e.state == "DIVERGENT"
                      for e in mon.channels.values())):
            # Child materially better at home (FILL-20 certificate
            # requirement as above): override-birth pressure (the
            # theory's existing mechanism); monitor closes with a
            # distinctness certificate.
            self._close_challenge_dead(key, mon, tick)

    def _close_challenge_dead(self, key: tuple[str, int, int],
                              mon: PairMonitor, tick: int) -> None:
        states = mon.ledger_states()
        div = {c: mon.channels[c].band_a.dbar
               for c in states["DIVERGENT"]}
        cert = DistinctnessCertificate(
            pair=(mon.a_id, mon.b_id), tier=mon.tier,
            divergent_channels=div,
            terminal_bands={c: mon.channels[c].terminal_band()
                            for c in states["DIVERGENT"]},
            tick=tick)
        self.distinctness_certificates[
            self._key(mon.tier, mon.a_id, mon.b_id)] = cert
        self._events.append(ChallengeDied(
            tick=tick, tier=mon.tier, a_id=mon.a_id, b_id=mon.b_id,
            d_plus_a=mon.stream_a.d_plus.log_wealth,
            d_minus_b=mon.stream_b.d_minus.log_wealth,
            divergent_channels=states["DIVERGENT"]))
        mon.state = "CHALLENGE_DEAD"
        self._close(key, mon, "challenge_dead", tick)

    def _close(self, key: tuple[str, int, int], mon: PairMonitor,
               reason: str, tick: int) -> None:
        self.closed_ledgers[key] = {
            c: e.state for c, e in mon.channels.items()}
        st = Counter(e.state for e in mon.channels.values())
        self._events.append(PairMonitorClosed(
            tick=tick, tier=mon.tier, a_id=mon.a_id, b_id=mon.b_id,
            reason=reason, n_events_a=mon.events_a,
            n_events_b=mon.events_b,
            last_event_tick=mon.last_event_tick,  # TRK3-LOG-1
            n_eff=mon.n_eff,
            n_open=st.get("OPEN", 0), n_shared=st.get("SHARED", 0),
            n_divergent=st.get("DIVERGENT", 0),
            n_dead=st.get("DEAD", 0)))
        del self.monitors[key]

    def _channels_outside(self, mon: PairMonitor,
                          exercised: list[str]) -> list[str]:
        """Committed structure outside the exercised support (SM-11's
        no-residue condition), read from the ontology.

        FILL-35 (REM-1 completion): the enumeration uses the FILL-11
        channel-key conventions the cross-scoring feed itself uses --
        concept transforms as "t:<type>" (InstanceRecord carries no
        context key; the context key is a CONDITION, not a channel),
        context relation aggregations as "agg:<ca>|<cb>|<rt>". The
        prior enumeration emitted "t:<ctx>:<type>" / "agg:<tuple
        repr>", which could NEVER match an exercised channel, so any
        structure-holding pair carried phantom residue and the SM-11
        full merge was unreachable by construction (a wave-1 D-1
        contributor). Context member ladders: rung 1 is multiplicity
        BOOKKEEPING, never scored as membership (ruling #11 / round-5
        R1 -- membership is derived from the relation aggregation the
        agg channels already cover); rungs >= 2 are genuine
        multiplicity structure and count as residue."""
        outside: set[str] = set()
        ont = self.ontology
        if ont is None:
            return []
        for nid in (mon.a_id, mon.b_id):
            node = None
            if mon.tier == "concept":
                node = getattr(ont, "concepts", {}).get(nid)
            else:
                node = getattr(ont, "contexts", {}).get(nid)
            if node is None:
                continue
            for ftype in getattr(node, "feature_edges", {}) or {}:
                outside.add("f:" + ftype)
            for tkey, tval in (getattr(node, "transforms", {})
                               or {}).items():
                # semantic type, not the (possibly IG-4-discriminated)
                # dict key -- the feed exercises the semantic type
                ttype = getattr(tval, "transform_type", None)
                if ttype is None:
                    ttype = (tkey[1] if isinstance(tkey, tuple)
                             and len(tkey) == 2 else tkey)
                outside.add("t:%s" % (ttype,))
            for rkey in getattr(node, "relation_edges", {}) or {}:
                if isinstance(rkey, tuple) and len(rkey) == 3:
                    outside.add("agg:%s|%s|%s" % rkey)
                else:
                    outside.add("agg:%s" % (rkey,))
            for skey in getattr(node, "successors", {}) or {}:
                outside.add("succ:%s:%s" % (skey[0], skey[1]))
            for mid, ladder in (getattr(node, "member_ladders", {})
                                or {}).items():
                for j in range(2, len(ladder) + 1):
                    outside.add("rung:%s:%d" % (mid, j))
        return sorted(outside - set(exercised))

    # ------------------------------------------------------------------
    def decay_all(self, steps: int, tick: int = 0) -> None:
        """SM-13 lazy decay + retirement (FILL-16: a monitor that has
        scored evidence retires when its decayed effective evidence
        falls below ONE event -- the attendance-floor unit; no cap
        constant)."""
        for key in list(self.monitors):
            mon = self.monitors[key]
            mon.decay(steps)
            if (mon.events_a + mon.events_b) > 0 and mon.n_eff < 1.0:
                mon.state = "RETIRED"
                self._close(key, mon, "retired", tick)
        # RU-VAR-1: the identical FILL-16 rule per directional monitor.
        for key in list(self.ru_monitors):
            ru = self.ru_monitors[key]
            if steps > 0:
                r = RHO_RET ** steps
                ru.n_eff *= r
                # RU-FILL-1(e) AS AMENDED (R11 ruling): the
                # prequential performance record decays on the SAME
                # effective-evidence schedule (RHO_RET on the
                # attendance clock) as every other accumulator in the
                # build -- counts and both log-loss sums together, so
                # per-channel MEANS are preserved while the runner-up's
                # cold-start transient washes out instead of being
                # carried forever (the R11-measured sep-bias). No new
                # constant; the factor and clock are the ones this loop
                # already applies to ru.n_eff.
                for p in ru.perf.values():
                    p[0] *= r
                    p[1] *= r
                    p[2] *= r
            if ru.events > 0 and ru.n_eff < 1.0:
                ru.state = "RETIRED"
                self._events.append(PairMonitorClosed(
                    tick=tick, tier=ru.tier, a_id=ru.stream_id,
                    b_id=ru.rival_id, reason="retired",
                    n_events_a=ru.events, n_events_b=0))
                del self.ru_monitors[key]

    def on_structure_moved(self, tier: str, old_id: int,
                           new_id: Optional[int],
                           tick: int = 0) -> None:
        """SM-14: monitor state follows aliases atomically or retires
        (MEMBER_DEAD). A move that collapses a pair onto itself (its
        members merged) is a member death, not a self-pair.

        TRK3-FIX-1 (track-3 closeout defect fix): every member_dead
        closure was journaled with the literal tick 0 (the caller
        never passed the boundary tick), destroying the K17/W2R-6
        attrition timeline -- 100 percent of member_dead closures on
        every scored wave-2 run carry tick==0. The boundary tick now
        threads through; pure event-content fix, no decision surface.
        """
        for key in list(self.monitors):
            mon = self.monitors[key]
            if mon.tier != tier or old_id not in (mon.a_id, mon.b_id):
                continue
            if new_id is None or new_id in (mon.a_id, mon.b_id):
                mon.state = "MEMBER_DEAD"
                self._close(key, mon, "member_dead", tick)
                continue
            if mon.a_id == old_id:
                mon.a_id = new_id
            else:
                mon.b_id = new_id
            del self.monitors[key]
            nkey = ((mon.tier, mon.a_id, mon.b_id)
                    if mon.b_is_inherited_view
                    else self._key(mon.tier, mon.a_id, mon.b_id))
            if nkey in self.monitors:
                mon.state = "MEMBER_DEAD"
                self.closed_ledgers[key] = {
                    c: e.state for c, e in mon.channels.items()}
                stc = Counter(e.state for e in mon.channels.values())
                self._events.append(PairMonitorClosed(
                    tick=tick, tier=mon.tier, a_id=mon.a_id,
                    b_id=mon.b_id, reason="member_dead",
                    n_events_a=mon.events_a, n_events_b=mon.events_b,
                    last_event_tick=mon.last_event_tick,
                    n_eff=mon.n_eff,
                    n_open=stc.get("OPEN", 0),
                    n_shared=stc.get("SHARED", 0),
                    n_divergent=stc.get("DIVERGENT", 0),
                    n_dead=stc.get("DEAD", 0)))
            else:
                self.monitors[nkey] = mon
        # RU-VAR-1: directional monitors follow aliases or die with a
        # member, the SM-14 discipline above applied per direction.
        for key in list(self.ru_monitors):
            ru = self.ru_monitors.get(key)
            if (ru is None or ru.tier != tier
                    or old_id not in (ru.stream_id, ru.rival_id)):
                continue
            if new_id is None or new_id in (ru.stream_id, ru.rival_id):
                ru.state = "MEMBER_DEAD"
                self._events.append(PairMonitorClosed(
                    tick=tick, tier=tier, a_id=ru.stream_id,
                    b_id=ru.rival_id, reason="member_dead",
                    n_events_a=ru.events, n_events_b=0))
                del self.ru_monitors[key]
                continue
            if ru.stream_id == old_id:
                ru.stream_id = new_id
            else:
                ru.rival_id = new_id
            del self.ru_monitors[key]
            nkey = (tier, ru.stream_id, ru.rival_id)
            if nkey in self.ru_monitors:
                ru.state = "MEMBER_DEAD"
                self._events.append(PairMonitorClosed(
                    tick=tick, tier=tier, a_id=ru.stream_id,
                    b_id=ru.rival_id, reason="member_dead",
                    n_events_a=ru.events, n_events_b=0))
            else:
                self.ru_monitors[nkey] = ru
        # SCR2-FILL-1: the pair-grain channel-mark ledger follows
        # aliases (SM-14 discipline; sets union on collision). A move
        # that collapses the pair onto itself drops the entry with the
        # dead pair.
        if self.ru_channel_refutation:
            for dkey in list(self.ru_divergent):
                if dkey[0] != tier or old_id not in (dkey[1], dkey[2]):
                    continue
                marks = self.ru_divergent.pop(dkey)
                if new_id is None or new_id in (dkey[1], dkey[2]):
                    continue  # pair collapsed: entry dies with it
                other = dkey[2] if dkey[1] == old_id else dkey[1]
                nkey2 = self._key(tier, other, new_id)
                self.ru_divergent.setdefault(nkey2, set()).update(marks)
        for ckey in list(self.consolidation_certificates):
            if ckey == (tier, old_id) and new_id is not None:
                self.consolidation_certificates[(tier, new_id)] = (
                    self.consolidation_certificates.pop(ckey))

    def certificate_for(self, tier: str, node_id: int
                        ) -> Optional[ConsolidationCertificate]:
        """FILL-4 lookup: the consolidation certificate a structure
        carries (None for structures with no certificate -- the split
        side's pure-LR status is scoped to those)."""
        return self.consolidation_certificates.get((tier, node_id))


# =========================================================================
# The birth direction (SMD 4; SM-15, SM-17) -- both tiers
# =========================================================================


@dataclass
class VirtualShadowState:
    """The birth direction's virtual shadow (SMD 4.1): seeded EMPTY at
    commit, grown prequentially from the incumbent's own deduplicated
    stream -- scratch state scoped to its monitor's lifecycle (SM-6).
    First occurrences priced by the background law (r = 0), then folded
    by ordinary sculpting. Scores are log-ratios vs background (the
    monitors.py alt_lls convention)."""

    presence: dict[str, Any] = field(default_factory=dict)
    values: dict[str, Any] = field(default_factory=dict)

    def score_and_grow(self, ftype: str, value: Optional[float],
                       background: Any, delta: bool = False) -> float:
        ed = _edges()
        sigma = background.sigma_f(ftype)
        if delta:
            sigma = math.sqrt(2.0) * sigma
            log_bg = background.log_p0_delta(ftype)
        else:
            log_bg = background.log_p0(ftype)
        counts = self.presence.get(ftype)
        if counts is None:
            self.presence[ftype] = ed.BetaCount(2.0, 1.0)
            if value is not None:
                self.values[ftype] = ed.NGSummary.birth(value, sigma)
            return 0.0  # first occurrence: background price
        crit = counts.crit()
        ng = self.values.get(ftype)
        if ng is not None and value is not None:
            log_st = ng.logpdf(value, sigma)
            r = (math.log(crit * math.exp(log_st)
                          + (1.0 - crit) * math.exp(log_bg)) - log_bg)
        else:
            q = background.q_f(ftype)
            r = math.log(max(crit, 1e-12) / max(q, 1e-12))
        counts.observe(True)
        if ng is not None and value is not None:
            ng.update(value, sigma)
        return r


class TenureBirthMonitor:
    """SM-15: the context-tier port of the identity monitor -- one per
    tenure, spawned at tenure commit. Null = the incumbent Context
    FROZEN at commit; challengers = rival contexts at frozen ledger
    masses + the VirtualShadowState (virtual mass 1) + background
    (virtual mass 1); Z_mix = rival mass + 2 (the monitors.py 6.1
    accounting verbatim, one tier up). Wealth is a PURE LIKELIHOOD
    RATIO -- no betting form, no band; untouched by FILL-3 (SMD 4.1).
    Firing routes to re-arbitration whose verdict set INCLUDES BIRTH
    (amending fire-only-reopens); shared evidence cancels pointwise
    (the shadow converges to the incumbent's posterior on shared
    channels within an event or two), divergence accumulates linearly
    -- the entire wall solution (SMD 4.2)."""

    def __init__(self, context_id: int, committed_view: Any,
                 ledger_masses: dict[int, float],
                 alpha_s0: float) -> None:
        self.context_id = context_id
        self.committed_view = committed_view
        self.alpha_s0 = alpha_s0
        self.ledger_masses: dict[int, float] = {
            int(k): float(v) for k, v in ledger_masses.items()
            if int(k) != context_id}
        self.z_mix = sum(self.ledger_masses.values()) + 2.0
        self.W = 0.0
        self.n_events = 0
        self.component_wealth: dict[str, float] = {}
        self.shadow = VirtualShadowState()
        self._scored: set[tuple[str, str]] = set()  # R4 dedup

    def update(self, event_key: tuple[str, str], null_ll: float,
               alt_lls: dict[str, float]) -> None:
        """The IdentityMonitor 6.1 update verbatim: alt_lls carries
        "shadow" (this monitor's VirtualShadowState score, computed by
        the caller via shadow.score_and_grow -- prequential, previsible)
        and str(context_id) rival log-ratios at frozen masses."""
        if event_key in self._scored:
            return
        self._scored.add(event_key)
        num = math.exp(alt_lls.get("background", 0.0))
        num += math.exp(alt_lls.get("shadow", 0.0))
        for key, r in alt_lls.items():
            if key in ("shadow", "background"):
                continue
            num += self.ledger_masses.get(int(key), 0.0) * math.exp(r)
        self.W += math.log(num) - math.log(self.z_mix) - null_ll
        self.n_events += 1
        for key, r in alt_lls.items():
            self.component_wealth[key] = (
                self.component_wealth.get(key, 0.0) + (r - null_ll))

    def rearm(self, event_key_prefix: Optional[str] = None) -> None:
        """Dedup re-arm at an encounter/bucket boundary (FILL-1; the
        dusk re-arm of SMD 4.4 Phase 1 -- each newly-bucketed reading
        is a fresh key, so callers normally need no explicit re-arm)."""
        if event_key_prefix is None:
            self._scored.clear()
        else:
            self._scored = {k for k in self._scored
                            if not k[0].startswith(event_key_prefix)}

    def boundary(self, valence: float, v0: float) -> float:
        return max(0.0, math.log(1.0 / self.alpha_s0)
                   - math.log(1.0 + abs(valence) / v0))

    def fired(self, valence: float, v0: float) -> bool:
        b = self.boundary(valence, v0)
        if b <= 0.0:
            return self.W > 0.0  # clamp endpoint (MM-3)
        return self.W >= b

    def terminal_wealth(self) -> float:
        return self.W


class TenureRollup:
    """SM-17: the cross-tenure rollup, the context-tier port of
    monitors.ConceptRollup (spec 6.5 one tier up): at each tenure end,
    W_X += log[(1 - p_new) + p_new * e^{W_end}], hedge weight = the
    REUSED novelty mass (no new constant); a valid e-process over
    tenures, so gentle regimes accumulate to birth across tenures."""

    def __init__(self) -> None:
        self.wealth: dict[int, float] = {}

    def accrue(self, context_id: int, w_end: float,
               p_new: float) -> None:
        self.wealth[context_id] = (
            self.wealth.get(context_id, 0.0)
            + math.log((1.0 - p_new) + p_new * math.exp(w_end)))

    def fired(self, context_id: int, alpha_s0: float, valence: float,
              v0: float) -> bool:
        w = self.wealth.get(context_id, 0.0)
        b = max(0.0, math.log(1.0 / alpha_s0)
                - math.log(1.0 + abs(valence) / v0))
        if b <= 0.0:
            return w > 0.0
        return w >= b

    def reset(self, context_id: int) -> None:
        """Consumed on firing (alpha spent per firing, spec 6.5)."""
        self.wealth.pop(context_id, None)


# =========================================================================
# Self-test: the SMD worked numeric anchors (SMD 2.6, 3.1, 3.2, 4.4).
# Run: python3 -m src.shadow_monitors
# =========================================================================


def _selftest() -> int:  # noqa: C901
    import numpy as np

    rng = np.random.default_rng(7)  # deterministic seeded run
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    def gauss_ll(x: float, mu: float, s: float) -> float:
        return (-0.5 * math.log(2.0 * math.pi) - math.log(s)
                - 0.5 * ((x - mu) / s) ** 2)

    log_fb = math.log(0.5)  # fallback density 0.5 on the signed range

    def pool(seed_val: float = 0.0) -> PairMonitorPool:
        p = PairMonitorPool(ontology=None, hierarchy=None)
        return p

    def feed(mon: PairMonitor, channel: str, mu_a: float, mu_b: float,
             s: float, n: int, start: int = 0,
             streams: tuple[str, ...] = ("a", "b")) -> None:
        """n deduplicated events per stream: stream a draws from A's
        population, stream b from B's; d = l_A - l_B always."""
        for i in range(start, start + n):
            if "a" in streams:
                x = float(rng.normal(mu_a, s))
                la, lb = gauss_ll(x, mu_a, s), gauss_ll(x, mu_b, s)
                mon.observe("a", channel, "b%d" % i, la - lb,
                            la - log_fb, lb - log_fb, encounter_id=i)
            if "b" in streams:
                x = float(rng.normal(mu_b, s))
                la, lb = gauss_ll(x, mu_a, s), gauss_ll(x, mu_b, s)
                mon.observe("b", channel, "b%d" % i, la - lb,
                            la - log_fb, lb - log_fb, encounter_id=i)

    # --- (1) SMD 3.1: true duplicates -- the ~30-event trigger clock.
    # The ~27 of SMD 2.6 is the EXPECTED-growth crossing of one wealth;
    # the realized trigger is the min over eight dependent walkers plus
    # the FILL-14 cold start and the mixture tax, so per-seed crossings
    # disperse around it. Median over 7 seeds is the honest clock.
    def run_flagship(seed: int):
        r = np.random.default_rng(seed)
        pp = pool()
        mm = pp.nominate(1, 2, "coactivation", "concept", 0)
        tc, gc = None, None
        for t in range(1, 300):
            for stream, mu_data in (("a", 0.138), ("b", 0.141)):
                x = float(r.normal(mu_data, 0.08))
                la = gauss_ll(x, 0.138, 0.08)
                lb = gauss_ll(x, 0.141, 0.08)
                mm.observe(stream, "t:0:vx", "b%d" % t, la - lb,
                           la - log_fb, lb - log_fb, encounter_id=t)
            if gc is None and (mm.stream_a.w_0a.crossed(ALPHA_E)
                               and mm.stream_a.w_0b.crossed(ALPHA_E)):
                gc = t
            if (mm.stream_a.min_of_four() >= pp.boundary
                    and mm.stream_b.min_of_four() >= pp.boundary):
                tc = t
                break
        return pp, tc, gc

    crossings, guards_at = [], []
    p1 = None
    for seed in range(1, 8):
        pp, tc, gc = run_flagship(seed)
        crossings.append(tc)
        guards_at.append(gc)
        p1 = pp  # keep the last completed run for the shape checks
    med = sorted(x if x is not None else 999 for x in crossings)[3]
    check("3.1 trigger clock ~27-30 events (median %s over 7 seeds; "
          "all %s)" % (med, crossings),
          all(c is not None for c in crossings) and 15 <= med <= 75,
          "SMD 2.6: t* ~ 27 expected-growth reading-(i) clock")
    gmed = sorted(g if g is not None else 999 for g in guards_at)[3]
    check("3.1 guards clear in ~3-6 events (median %s)" % gmed,
          gmed <= 12, "SMD 2.5: guard rate ~3.2 nats/event")
    evs = p1.verdicts(0)
    shapes = [e for e in evs if isinstance(e, ConsolidationFired)]
    check("3.1 single-channel fire executes full_merge",
          len(shapes) == 1 and shapes[0].shape == "full_merge",
          "all exercised channels SHARED, no residue (SM-11)")
    cert1 = p1.certificate_for("concept", 1)
    check("3.1 certificate carries frozen terminal band",
          cert1 is not None
          and 0.005 <= cert1.terminal_channel_bands["t:0:vx"] <= 0.12,
          "converged band ~0.030 nats (SMD 3.1)")

    # --- (2) SMD 3.2: clockwise vs counterclockwise (curl +/-0.14) ---
    p2 = pool()
    m2 = p2.nominate(3, 4, "coactivation", "concept", 0)
    d_cross = None
    for t in range(1, 500):
        feed(m2, "t:0:curl", 0.14, -0.14, 0.08, 1, start=t)
        cons = (m2.stream_a.min_of_four() >= p2.boundary
                and m2.stream_b.min_of_four() >= p2.boundary)
        check_once = cons
        if check_once:
            check("3.2 consolidation fired on opposite pair", False,
                  "MUST NOT: directional null true, Ville-protected")
            break
        if (m2.stream_a.d_plus.crossed(ALPHA_E)
                and m2.stream_b.d_minus.crossed(ALPHA_E)):
            d_cross = t
            break
    check("3.2 no consolidation on the opposite-behavior pair",
          d_cross is not None, "W_plus is a true supermartingale here")
    check("3.2 challenge death in ~20-25 events (measured %s)" % d_cross,
          d_cross is not None and 8 <= d_cross <= 60,
          "D growth ~0.44 nats/event at rho ~ 1.74")
    check("3.2 guard W_0B collapses on stream_A",
          m2.stream_a.w_0b.log_wealth < 0.0,
          "B's margin ~ -4.3 nats/event at A's home")
    evs2 = p2.verdicts(d_cross or 0)
    died = [e for e in evs2 if isinstance(e, ChallengeDied)]
    check("3.2 monitor closes with distinctness certificate",
          len(died) == 1
          and ("concept", 3, 4) in p2.distinctness_certificates
          and "t:0:curl" in died[0].divergent_channels, "")
    # FILL-5 gate: immediate re-nomination refused; drift-inside-band
    # evidence reopens.
    check("FILL-5 re-nomination blocked by certificate",
          p2.nominate(3, 4, "coactivation", "concept", 600) is None, "")
    p2.note_pair_drift("concept", 3, 4, "t:0:curl", 0.01)
    m2b = p2.nominate(3, 4, "coactivation", "concept", 601)
    check("FILL-5 reopens on drift back inside the band",
          m2b is not None and m2b.reopen_count == 1, "")

    # --- (2b) SMD 2.4 both-beat-fallback: junk pair never consolidates
    p2c = pool()
    m2c = p2c.nominate(5, 6, "coactivation", "concept", 0)
    for t in range(1, 300):
        x = float(rng.normal(0.9, 0.08))  # truth 0.9; both predict 0.5
        la = gauss_ll(x, 0.5, 0.08)
        lb = gauss_ll(x, 0.5, 0.08)
        m2c.observe("a", "f:hue", "b%d" % t, la - lb, la - log_fb,
                    lb - log_fb, encounter_id=t)
        m2c.observe("b", "f:hue", "b%d" % t, la - lb, la - log_fb,
                    lb - log_fb, encounter_id=t)
    check("2.4 junk pair: guards hold the verdict unreachable",
          m2c.stream_a.min_of_four() < p2c.boundary
          and m2c.stream_a.w_0a.log_wealth < 1.0,
          "equally wrong is not equivalent")

    # --- (3) SMD 2.8 / 4.4 Phase 2: mixed pair (shared appearance
    # dominating, one divergent behavior channel). Aggregate dilution
    # must never produce a full merge (case (ii)); the documented
    # closures are consolidation-HOIST with the DIVERGENT override
    # (Phase 2) or challenge death (the kitchens case) -- in either,
    # the divergent channel's certificate survives dilution.
    p3 = pool()
    m3 = p3.nominate(7, 8, "coactivation", "concept", 0)
    shared_chs = ["f:c%d" % k for k in range(6)]
    full_merges = 0
    closure = None
    close_t = None
    fired_shape = None
    for t in range(1, 800):
        for ch in shared_chs:
            feed(m3, ch, 0.30, 0.301, 0.08, 1, start=t)
        feed(m3, "t:0:flee", 0.14, -0.14, 0.08, 1, start=t)
        for e in p3.verdicts(t):
            if isinstance(e, ConsolidationFired):
                if e.shape == "full_merge":
                    full_merges += 1
                elif e.shape != "deferred":
                    fired_shape = e.shape
            if isinstance(e, PairMonitorClosed):
                closure, close_t = e.reason, t
        if closure is not None:
            break
    led3 = p3.closed_ledgers.get(("concept", 7, 8), {})
    check("2.8 mixed pair closes (%s, shape=%s, t=%s), never full "
          "merge" % (closure, fired_shape, close_t),
          closure in ("consolidated", "challenge_dead")
          and full_merges == 0
          and (closure != "consolidated" or fired_shape == "hoist"),
          "dilution can hasten adjudication, never a merge (SM-23)")
    check("2.8 divergent channel certified DIVERGENT (survives "
          "dilution; the partition seed)",
          led3.get("t:0:flee") == "DIVERGENT",
          "the DIVERGENT certificate accumulates on its own channel")
    check("2.8 shared channels never certify DIVERGENT",
          all(led3.get(c) in ("OPEN", "SHARED") for c in shared_chs),
          "")

    # --- (4) SM-11 two clocks: multi-channel all-OPEN fire defers ---
    p4 = pool()
    m4 = p4.nominate(9, 10, "coactivation", "concept", 0)
    armed_at = None
    merged_at = None
    for t in range(1, 600):
        for ch in ("f:a", "f:b", "f:c"):
            feed(m4, ch, 0.30, 0.302, 0.08, 1, start=t)
        evs4 = p4.verdicts(t)
        for e in evs4:
            if isinstance(e, ConsolidationFired):
                if e.shape == "deferred" and armed_at is None:
                    armed_at = t
                elif e.shape == "full_merge":
                    merged_at = t
        if merged_at:
            break
    check("SM-11 pooled trigger arms before any channel certifies "
          "(armed t=%s < merged t=%s)" % (armed_at, merged_at),
          armed_at is not None and merged_at is not None
          and armed_at < merged_at,
          "trigger clocks pooled events; merge clocks per-channel")

    # --- (5) SM-22 starved stream (REM-2): defer, never a parent ---
    p5 = pool()
    m5 = p5.nominate(11, 12, "coactivation", "concept", 0)
    starved_shape = None
    for t in range(1, 200):
        feed(m5, "f:sig", 0.30, 0.301, 0.08, 1, start=t,
             streams=("a",))
        evs5 = p5.verdicts(t)
        for e in evs5:
            if isinstance(e, ConsolidationFired):
                starved_shape = (e.shape, e.starved)
        if starved_shape:
            break
    check("SM-22/REM-2 starved fire defers with the cap recorded",
          starved_shape == ("deferred", True),
          "a starved pair never births a parent (FILL-33)")
    check("REM-2 starved pair stays ARMED (no execution, no close)",
          ("concept", 11, 12) in p5.monitors
          and p5.monitors[("concept", 11, 12)].state == "ARMED"
          and not p5.pending_executions
          and p5.certificate_for("concept", 11) is None, "")
    p5.decay_all(steps=2000, tick=500)
    evs5b = p5.verdicts(500)
    check("REM-2 starved pair retires on the FILL-16 decay clock",
          ("concept", 11, 12) not in p5.monitors
          and any(isinstance(e, PairMonitorClosed)
                  and e.reason == "retired" for e in evs5b), "")

    # --- (5c) RU-FILL-1(e) as amended (R11): the runner-up perf
    # record decays on the SAME schedule as n_eff -- sums and count
    # contract by RHO_RET**steps together (means preserved), so the
    # cold-start transient is not a lifetime carry.
    p5c = pool()
    ru5 = RunnerUpMonitor(stream_id=21, rival_id=22, tier="concept")
    ru5.perf["f:sig"] = [10, 50.0, 30.0]
    ru5.events = 10
    ru5.n_eff = 10.0
    p5c.ru_monitors[("concept", 21, 22)] = ru5
    p5c.decay_all(steps=10, tick=0)
    r5 = RHO_RET ** 10
    pch = ru5.perf["f:sig"]
    check("RU perf record decays on the effective-evidence schedule "
          "(RHO_RET on the attendance clock, same as n_eff)",
          abs(pch[0] - 10 * r5) < 1e-12
          and abs(pch[1] - 50.0 * r5) < 1e-12
          and abs(pch[2] - 30.0 * r5) < 1e-12
          and abs(ru5.n_eff - 10.0 * r5) < 1e-12,
          "RU-FILL-1(e) amended: no undecayed lifetime sums")
    check("RU perf decay preserves per-channel means",
          abs(pch[1] / pch[0] - 5.0) < 1e-12
          and abs(pch[2] / pch[0] - 3.0) < 1e-12, "")

    # --- (5b) REM-1: no shape decision before FULL certification, and
    # FILL-35 residue coherence -- exercised support enumerated on the
    # FILL-11 channel keys, so an all-SHARED pair whose members hold
    # ONLY the compared structure can actually full-merge, while a
    # member holding an uncompared transform type is residue -> hoist.
    class _Tr:
        def __init__(self, ttype: str) -> None:
            self.transform_type = ttype

    class _Node:
        def __init__(self, ftypes, ttypes) -> None:
            self.feature_edges = {f: object() for f in ftypes}
            self.transforms = {(0, tt): _Tr(tt) for tt in ttypes}

    class _Ont:
        def __init__(self) -> None:
            self.concepts = {}
            self.contexts = {}

    ont5 = _Ont()
    ont5.concepts[13] = _Node(["hue"], ["vx"])
    ont5.concepts[14] = _Node(["hue"], ["vx"])
    p5b = PairMonitorPool(ontology=ont5, hierarchy=None)
    m5b = p5b.nominate(13, 14, "coactivation", "concept", 0)
    fired5b = []
    for t in range(1, 400):
        feed(m5b, "f:hue", 0.30, 0.301, 0.08, 1, start=t)
        feed(m5b, "t:vx", 0.30, 0.301, 0.08, 1, start=t)
        for e in p5b.verdicts(t):
            if isinstance(e, ConsolidationFired):
                fired5b.append(e.shape)
        if fired5b and fired5b[-1] != "deferred":
            break
    check("REM-1/FILL-35 all-SHARED pair with matching structure "
          "full-merges (fired %s)" % fired5b,
          bool(fired5b) and fired5b[-1] == "full_merge"
          and all(s == "deferred" for s in fired5b[:-1]),
          "transform residue keys now match exercised channels")
    ont5.concepts[15] = _Node(["hue"], ["vx"])
    ont5.concepts[16] = _Node(["hue"], ["vx", "vy"])  # vy uncompared
    m5c = p5b.nominate(15, 16, "coactivation", "concept", 0)
    fired5c = []
    for t in range(1, 400):
        feed(m5c, "f:hue", 0.30, 0.301, 0.08, 1, start=t)
        feed(m5c, "t:vx", 0.30, 0.301, 0.08, 1, start=t)
        for e in p5b.verdicts(t):
            if isinstance(e, ConsolidationFired):
                fired5c.append(e.shape)
        if fired5c and fired5c[-1] != "deferred":
            break
    check("REM-1 uncompared member structure is residue -> hoist "
          "(fired %s)" % fired5c,
          bool(fired5c) and fired5c[-1] == "hoist",
          "SM-11 no-residue condition still binds")

    # --- (5f) TRK3-FILL-1 route "f": channel-grain challenge death.
    # Dead-end shape: one strongly-divergent channel + one DEAD
    # (both-useless) channel -- the pooled D wealths dilute (band
    # inflated by the heterogeneous mix, DEAD events pay ~ -band) and
    # never cross, so the pooled build leaves the no-SHARED ledger to
    # decay retirement; route f closes it as challenge death (OPEN
    # remainder permitted -- the distinctness verdict, like the
    # pooled quorum, does not wait for ledger totality).
    def run_deadend(grain: bool, seed: int = 77, starve_b: bool = False,
                    open_ch: bool = False):
        r = np.random.default_rng(seed)
        pp = pool()
        pp.channel_grain_challenge = grain
        mm = pp.nominate(31, 32, "coactivation", "concept", 0)
        died_t = None
        for t in range(1, 500):
            # divergent channel: A ~ 0.14 at home, B ~ -0.14 at home.
            x = float(r.normal(0.14, 0.08))
            la, lb = gauss_ll(x, 0.14, 0.08), gauss_ll(x, -0.14, 0.08)
            mm.observe("a", "t:0:curl", "b%d" % t, la - lb,
                       la - log_fb, lb - log_fb, encounter_id=t)
            if not starve_b:
                x = float(r.normal(-0.14, 0.08))
                la, lb = (gauss_ll(x, 0.14, 0.08),
                          gauss_ll(x, -0.14, 0.08))
                mm.observe("b", "t:0:curl", "b%d" % t, la - lb,
                           la - log_fb, lb - log_fb, encounter_id=t)
            # junk channel: truth 0.9, both predict 0.5 -> DEAD.
            for stream in ("a",) if starve_b else ("a", "b"):
                x = float(r.normal(0.9, 0.08))
                la, lb = (gauss_ll(x, 0.5, 0.08),
                          gauss_ll(x, 0.5, 0.08))
                mm.observe(stream, "f:hue", "b%d" % t, la - lb,
                           la - log_fb, lb - log_fb, encounter_id=t)
            if open_ch and t % 40 == 0:
                # rarely-exercised channel: stays OPEN forever.
                x = float(r.normal(0.3, 0.08))
                la, lb = (gauss_ll(x, 0.3, 0.08),
                          gauss_ll(x, 0.3, 0.08))
                mm.observe("a", "f:tex", "b%d" % t, la - lb,
                           la - log_fb, lb - log_fb, encounter_id=t)
            for e in pp.verdicts(t):
                if isinstance(e, ChallengeDied):
                    died_t = t
            if died_t is not None:
                break
        return pp, mm, died_t

    p5f_off, m5f_off, off_died = run_deadend(False)
    check("5f pooled build leaves the no-SHARED dead-end unclosed "
          "(died=%s)" % off_died,
          off_died is None and m5f_off.state in ("LIVE", "ARMED"),
          "pooled D diluted below crossing; FILL-21 guard defers")
    p5f_on, m5f_on, on_died = run_deadend(True)
    led5f = p5f_on.closed_ledgers.get(("concept", 31, 32), {})
    check("5f route f closes it as challenge death (t=%s) with the "
          "divergent channel certified" % on_died,
          on_died is not None
          and led5f.get("t:0:curl") == "DIVERGENT"
          and led5f.get("f:hue") == "DEAD"
          and ("concept", 31, 32) in p5f_on.distinctness_certificates,
          "SM-21 read at the 2.8 per-channel grain")
    _, m5f_g, g_died = run_deadend(True, starve_b=True)
    check("5f starved b-stream never challenge-dies under route f "
          "(died=%s)" % g_died,
          g_died is None,
          "both home directions still required, per channel")
    p5f_o, m5f_o, o_died = run_deadend(True, open_ch=True)
    led5fo = p5f_o.closed_ledgers.get(("concept", 31, 32), {})
    check("5f OPEN remainder does not block the distinctness verdict "
          "(died=%s, f:tex=%s)" % (o_died, led5fo.get("f:tex")),
          o_died is not None and led5fo.get("f:tex") == "OPEN",
          "the verdict needs FILL-20 content, not ledger totality")

    # --- (6) SMD 4.4 Phase 1: birth at dusk (TenureBirthMonitor) ---
    class _Bg:
        def sigma_f(self, ftype: str) -> float:
            return 0.02

        def log_p0(self, ftype: str) -> float:
            return 0.0  # uniform base measure on the unit range

        def log_p0_delta(self, ftype: str) -> float:
            return -math.log(2.0)

        def q_f(self, ftype: str) -> float:
            return 0.1

    bg = _Bg()
    tbm = TenureBirthMonitor(context_id=1, committed_view=None,
                             ledger_masses={}, alpha_s0=1e-3)
    inc_crit = 0.95  # matured incumbent presence
    inc_ng = _edges().NGSummary.birth(0.80, 0.02)
    for _ in range(30):
        inc_ng.update(float(rng.normal(0.80, 0.02)), 0.02)

    def incumbent_r(x: float) -> float:
        log_st = inc_ng.logpdf(x, 0.02)
        return math.log(inc_crit * math.exp(log_st)
                        + (1.0 - inc_crit) * math.exp(0.0)) - 0.0

    # Quiet day: 8 deduplicated dwell events around 0.80.
    for i in range(8):
        x = float(rng.normal(0.80, 0.02))
        sh = tbm.shadow.score_and_grow("light", x, bg)
        tbm.update(("light", "day%d" % i), incumbent_r(x),
                   {"shadow": sh, "background": 0.0})
    deficit = tbm.W
    # The document's -3..-6 counts the recurring mixture tax; the first
    # dwell event additionally pays the incumbent's full one-time
    # advantage (the shadow has not yet seen the channel), so the
    # measured pre-dusk deficit sits near -8 at this dedup grain.
    check("4.4 quiet-day deficit bounded (-10..-1, measured %.2f)"
          % deficit, -10.0 <= deficit <= -1.0,
          "the healthy quiet day: bounded mixture tax")
    # Dusk ramp: each new bucket is a dedup re-arm.
    dusk_bucket = None
    for j, x in enumerate([0.70, 0.62, 0.54, 0.46, 0.38, 0.30, 0.22]):
        sh = tbm.shadow.score_and_grow("light", x, bg)
        tbm.update(("light", "dusk%d" % j), incumbent_r(x),
                   {"shadow": sh, "background": 0.0})
        if tbm.fired(valence=0.0, v0=1.0):
            dusk_bucket = j + 1
            break
    check("4.4 birth fires within 3-7 dusk buckets (measured %s)"
          % dusk_bucket, dusk_bucket is not None and dusk_bucket <= 7,
          "verified prototype: crossing during the FIRST dusk")

    # --- (7) SM-17 rollup: gentle regimes accumulate across tenures ---
    roll = TenureRollup()
    n_ten = 0
    for n_ten in range(1, 60):
        roll.accrue(1, w_end=2.0, p_new=0.1)
        if roll.fired(1, 1e-3, valence=0.0, v0=1.0):
            break
    check("SM-17 sub-boundary tenures accumulate to birth "
          "(%d tenures)" % n_ten, 5 <= n_ten <= 40,
          "log(0.9 + 0.1 e^2) ~ 0.49/tenure vs 6.91")

    # --- (8) SM-14 alias following ---
    p8 = pool()
    p8.nominate(20, 21, "coactivation", "concept", 0)
    p8.on_structure_moved("concept", 21, 22)
    check("SM-14 monitor follows the alias",
          ("concept", 20, 22) in p8.monitors, "")
    p8.on_structure_moved("concept", 22, 20)
    check("SM-14 member merge retires the monitor (MEMBER_DEAD)",
          not p8.monitors, "")

    # --- (9) dedup dwell: constant behavior = ONE increment ---
    p9 = pool()
    m9 = p9.nominate(30, 31, "coactivation", "concept", 0)
    for _ in range(10):
        m9.observe("a", "t:0:vx", "b0", 0.0, 1.8, 1.8, encounter_id=1)
    check("2.7 dwell dedup: 500-tick constancy is one event",
          m9.events_a == 1, "")
    m9.observe("a", "t:0:vx", "b0", 0.0, 1.8, 1.8, encounter_id=2)
    check("2.7 new encounter re-arms every key (FILL-1)",
          m9.events_a == 2, "")

    # --- (10) FILL-4 band-share (monitors.py extension) ---
    from .monitors import IdentityMonitor
    im = IdentityMonitor(chain_id=1, concept_id=1, alpha_s0=1e-3,
                         committed_view=None, ledger_masses={},
                         terminal_bands={"t:0:vx": 0.8})
    # Sub-band re-split drift ~0.11 nats/event (the SM-24 oscillator
    # leg): the banded challenger wealth must NOT accumulate.
    for i in range(200):
        d_i = 0.11 + float(rng.normal(0.0, 0.05))
        r = math.log(max(2.0 * math.exp(d_i) - 1.0, 1e-9))
        im.update(("s%d" % i, "t:0:vx"), 0.0, {"shadow": r})
    check("FILL-4 sub-band challenge held by the inherited band "
          "(banded W=%.2f, pure-LR W=%.1f)"
          % (im.banded_wealth.log_wealth, im.W),
          im.banded_wealth.log_wealth < 6.91 and im.W > 6.91,
          "oscillator excluded by construction (SM-24(a))")
    im2 = IdentityMonitor(chain_id=1, concept_id=1, alpha_s0=1e-3,
                          committed_view=None, ledger_masses={},
                          terminal_bands={"t:0:vx": 0.8})
    for i in range(60):
        d_i = 2.0 + float(rng.normal(0.0, 0.5))
        r = math.log(max(2.0 * math.exp(d_i) - 1.0, 1e-9))
        im2.update(("s%d" % i, "t:0:vx"), 0.0, {"shadow": r})
    check("FILL-4 above-band challenge still certifies",
          im2.banded_wealth.log_wealth >= 6.91,
          "a real difference escapes the frozen band")
    im3 = IdentityMonitor(chain_id=1, concept_id=1, alpha_s0=1e-3,
                          committed_view=None, ledger_masses={})
    check("identity monitor default path unchanged (no certificate)",
          im3.banded_wealth is None, "twin-proof safety")

    # --- (11) SCR2-FILL-1 arm "c": per-channel expressive refutation.
    # A fired runner-up monitor marks ONLY the responsible channels
    # (owner-favoring net prequential record) and the pair stays open;
    # the fired direction's e-process is respent (monitors_opened
    # accounting); the marked channel stops feeding.
    p11 = pool()
    p11.runnerup_mode = True
    p11.ru_channel_refutation = True
    p11.nominate(41, 42, "coactivation", "concept", 0)
    opened_before = p11.monitors_opened
    ru11 = p11.ru_monitors[("concept", 41, 42)]
    ru11b = p11.ru_monitors[("concept", 42, 41)]
    ru11.perf["f:bad"] = [5.0, -10.0, 5.0]   # owner beats rival
    ru11.perf["f:ok"] = [5.0, 3.0, 1.0]      # rival adequate
    ru11b.perf["f:bad"] = [4.0, -8.0, 4.0]
    ru11.im.W = 10.0                          # above the 6.91 boundary
    evs11 = p11.verdicts(5)
    marks11 = [e for e in evs11 if isinstance(e, ChallengeDied)]
    check("SCR2 arm c: fired monitor marks only the responsible "
          "channel (marks=%s)" % (sorted(
              p11.ru_divergent.get(("concept", 41, 42), set()))),
          p11.ru_divergent.get(("concept", 41, 42)) == {"f:bad"}
          and len(marks11) == 1
          and marks11[0].channel_mark is True
          and marks11[0].divergent_channels == ["f:bad"], "")
    check("SCR2 arm c: the pair is NOT killed (both directions live, "
          "no closure, no ru_refuted entry)",
          ("concept", 41, 42) in p11.ru_monitors
          and ("concept", 42, 41) in p11.ru_monitors
          and ru11.state == "LIVE" and ru11b.state == "LIVE"
          and not any(isinstance(e, PairMonitorClosed) for e in evs11)
          and ("concept", 41, 42) not in p11.ru_refuted, "")
    check("SCR2 arm c: settlement -- marked perf dropped BOTH "
          "directions, unmarked kept; fired e-process respent "
          "(opened %d -> %d, W reset)"
          % (opened_before, p11.monitors_opened),
          "f:bad" not in ru11.perf and "f:bad" not in ru11b.perf
          and "f:ok" in ru11.perf
          and p11.monitors_opened == opened_before + 1
          and ru11.im.W == 0.0, "")
    ev_before = ru11.events
    p11.score_event(41, "f:bad", "b0", -0.1, {42: -0.2}, log_fb,
                    encounter_id=9, tick=6, tier="concept")
    p11.score_event(41, "f:ok", "b0", -0.1, {42: -0.2}, log_fb,
                    encounter_id=9, tick=6, tier="concept")
    check("SCR2 arm c: marked channel no longer feeds; unmarked does",
          "f:bad" not in ru11.perf and ru11.events == ev_before + 1
          and ru11.perf.get("f:ok", [0])[0] >= 5.0, "")
    check("SCR2 arm c: distinctness budget reported (marks=%d, "
          "budget=%.4f)" % (p11.ru_channel_marks,
                            p11.distinctness_budget()),
          p11.ru_channel_marks == 1
          and abs(p11.distinctness_budget()
                  - p11.monitors_opened * ALPHA_E) < 1e-15, "")

    # --- (12) SCR2-FILL-3 lever "suff": certified subset + node price.
    def suff_pool(on: bool, price: float):
        p = pool()
        p.suff_fire = on
        p.node_price_fn = (lambda tier: price) if on else None
        m = p.nominate(51, 52, "coactivation", "concept", 0)
        m.events_a = m.events_b = 5  # two-sided (not starved)
        e_sh = ChannelLedgerEntry(channel="f:sh")
        e_sh.state = "SHARED"
        for sw in (e_sh.stream_a, e_sh.stream_b):
            for w in (sw.w_plus, sw.w_minus, sw.w_0a, sw.w_0b):
                w.log_wealth = 8.0
        m.channels["f:sh"] = e_sh
        m.channels["f:open"] = ChannelLedgerEntry(channel="f:open")
        return p, m

    p12off, m12off = suff_pool(False, 0.0)
    evs12off = p12off.verdicts(7)
    check("SCR2 suff OFF: certified-SHARED + OPEN remainder, pooled "
          "quorum uncrossed -> no fire (REM-1 verbatim)",
          not any(isinstance(e, ConsolidationFired) for e in evs12off)
          and m12off.state == "LIVE", "")
    p12, m12 = suff_pool(True, 0.5)
    evs12 = p12.verdicts(8)
    fired12 = [e for e in evs12 if isinstance(e, ConsolidationFired)]
    cert12 = p12.consolidation_certificates.get(("concept", 51))
    check("SCR2 suff ON: shared pays the price -> fires and decides "
          "on the certified subset (shape=%s)"
          % (fired12[0].shape if fired12 else None),
          len(fired12) == 1 and fired12[0].shape == "hoist"
          and p12.pending_executions
          and p12.pending_executions[-1][1] == "hoist"
          and cert12 is not None and cert12.shared == ["f:sh"]
          and "f:open" in cert12.exercised_support
          and "f:open" not in cert12.shared, "")
    check("SCR2 suff ON: unsettled channel takes the divergent "
          "placement (override = exercised - shared keeps f:open "
          "with the children)",
          cert12 is not None
          and sorted(set(cert12.exercised_support)
                     - set(cert12.shared)) == ["f:open"], "")
    p12hi, m12hi = suff_pool(True, 1.0e9)
    evs12hi = p12hi.verdicts(9)
    check("SCR2 suff ON: shared that cannot pay the node price "
          "defers (no fire at price 1e9)",
          not any(isinstance(e, ConsolidationFired) for e in evs12hi)
          and m12hi.state == "LIVE", "")
    p12st, m12st = suff_pool(True, 0.5)
    m12st.events_b = 0  # one-sided since nomination
    evs12st = p12st.verdicts(10)
    f12st = [e for e in evs12st if isinstance(e, ConsolidationFired)]
    check("SCR2 suff ON: starved monitor still defers (REM-2 "
          "unchanged; shape=%s)"
          % (f12st[0].shape if f12st else None),
          (not f12st or (f12st[0].shape == "deferred"
                         and f12st[0].starved)), "")

    # ---- report ----
    n_bad = 0
    for name, ok, detail in checks:
        tag = "PASS" if ok else "FAIL"
        if not ok:
            n_bad += 1
        line = "  [%s] %s" % (tag, name)
        if detail and not ok:
            line += " -- " + detail
        print(line)
    print("shadow_monitors selftest: %d checks, %d failed"
          % (len(checks), n_bad))
    return n_bad


if __name__ == "__main__":
    raise SystemExit(_selftest())
