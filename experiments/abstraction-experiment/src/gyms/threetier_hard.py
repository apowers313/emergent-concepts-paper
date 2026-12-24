"""ThreeTier-HARD: the prediction-power variant (wave-1 REM-9 / D-8).

WHY THIS WORLD EXISTS (audits/wave1-evaluation.md D-8, REM-9): on base
threetier both the as-written learner and its B-FLAT twin sit at a
~98.6% prediction-confirm ceiling, so the paired prediction clauses
(K24(i), K25(i)) find 0-3 untied pairs in a whole run -- the
discriminative tests cannot bite where both arms saturate. Charter 1.4
prescribes the remedy: harder worlds / more cases, never relaxed
clauses. This variant supplies both, with GROUND TRUTH UNCHANGED IN
STRUCTURE: the same 12 individuals, the same 3 super-kinds x 2 kinds x
2 individuals, the same shared/divergent channel CLASSIFICATION at
every level, the same molt/rotation/breeze schedules and the same
regime visibility class. Only the within-law variation of the world
gets richer.

TWO LEVERS, both world physics (never learner knobs), every amplitude a
small documented multiple of an already-declared world constant:

1. NOISE FLOORS (appearance flicker): hue and size acquire i.i.d.
   per-tick generative jitter around their exact trait means
   (flicker = 2 x sigma_f = 0.04 on each), the GridCreatures
   trait-jitter pattern. The declared sensor sigma_f is unchanged, so
   real per-observation variation on these channels is
   sqrt(1 + 2^2) = 2.24 sigma_f: a predictor that has NOT converged to
   the generative mean (cold node, persistence-style carry of the last
   observation: error sd sqrt(2) x 2.24 = 3.16 sigma_f) now fails
   visibly where a mean-holding kind-level predictor does not.

2. RICHER PER-FAMILY DYNAMICS VARIATION: each dynamics family's motion
   law keeps its mean but gains i.i.d. per-tick variation -- orbiters a
   turn jitter (0.04 rad = 0.5 x sigma_f(curl)), walkers a stride
   jitter (0.002 = 1 x sigma_f(speed)); standers stay static.
   Amplitudes are FAMILY-shared, so no level template changes class.

Plus MORE CASES: molt_period 1500 -> 750, doubling the true-duplicate /
first-encounter transfer supply per run (supply arithmetic below).

EXPECTED EFFECT SIZES, all derived from the constants above (re-derived
in the __main__ self-test, never hard-coded):

  per-observation effective sd (units of the channel's sigma_f):
    hue 2.24, size 2.24, curl(orbiter) 1.12, curl(walker) 1.03,
    speed(walker) 1.41, speed(orbiter) 1.56, shape 1.00 (untouched:
    the super-kind anchor channel keeps its exact founding arithmetic).
  ceiling pull (illustrative 2-sigma confirm rule on a flickered
    channel): converged mean-holder |z|>2 with p = 0.371 vs 0.046 in
    base -- an ~8x rise in non-confirms; a persistence-style carry
    fails at p = 0.527. Expected untied fraction per paired
    case-channel ~ p1(1-p2) + p2(1-p1) ~ 0.50 (vs ~0 measured at the
    wave-1 ceiling).
  template separations (FILL-10 units, base -> hard; all divergent
    channels stay >= 1, every classification unchanged):
    size individual 6.0 -> 2.68; hue sibling kinds 10 -> 4.47
    (standers 5 -> 2.24); orbiter curl guard 3.5 -> 3.13; walker
    individual curl 7.5 -> 7.27; root shape 15 (unchanged); root
    speed min 4.18 -> ~3.2.
  guard pair (notes-math 4.4 at the effective curl scale 0.0894):
    E[d] = 2 mu^2 / s^2 = +4.90 nats/event, sd[d] = 3.13; drift
    remains ~2x the converged band 0.798 x sd = 2.50 -- the
    must-NOT-merge property (K15) is preserved, merely less lopsided.
  founding grain (abstraction draft 2.3 at the effective scales):
    kind-level foundings keep >= 4.1 net nats of shared-channel saving
    vs the illustrative 3-nat node price (same-kind hoists stay
    affordable -- the confirmation criterion); super-kind foundings
    tighten to ~3.0 (orbiter), ~3.1 (walker), ~3.4 (stander) --
    still >= the price, orbiter marginal by design.
  supply: molt_period 750 -> 2 molts per 2000 ticks, ~26 per 20k
    (vs 13); each individual still collects ~48 completed encounters
    per 9000-tick molt cycle vs the ~27-30-event certificate clocks.

K21 HONESTY: all added variation is i.i.d. per-tick around fixed
means -- the generative LAW is stationary within a regime phase, so
churn attribution is untouched. This is categorically different from
the rejected spring-meander design (persistent unlogged circulation
flips = law changes); a rare single-tick sign excursion of an orbiter's
dphi (a 3.5-sigma draw) is within-law noise, not an unlogged event.

Registered as its own gym name (REM-9): --gym threetier-hard.
Hierarchy truth: sidecars.py derives this variant's templates WITH the
jitter terms (FILL-10 separation form), via HARD_OVERRIDES below.

ASCII only. Python 3.10. numpy only.
"""

from __future__ import annotations

import math

from .threetier import ThreeTierGym, _CHANNELS, _DEFAULTS

# World-constant overrides ONLY (never learner knobs). Ownership: each
# amplitude is a small multiple of a declared world constant --
# flicker_* = 2 x sigma_f(channel); turn_jitter = 0.5 x sigma_f(curl);
# stride_jitter = 1 x sigma_f(speed); molt_period = base / 2.
HARD_OVERRIDES: dict = {
    "flicker_hue": 2.0 * _CHANNELS["hue"][2],     # 0.04
    "flicker_size": 2.0 * _CHANNELS["size"][2],   # 0.04
    "turn_jitter": 0.5 * _CHANNELS["curl"][2],    # 0.04 rad/tick
    "stride_jitter": 1.0 * _CHANNELS["speed"][2],  # 0.002
    "molt_period": _DEFAULTS["molt_period"] // 2,  # 750
}


def make_gym(total_ticks: int = 30000) -> ThreeTierGym:
    """IC-22 gym-discovery factory. No run-length dependent world
    parameter; total_ticks is accepted and ignored."""
    return ThreeTierGym(dict(HARD_OVERRIDES))


# -------------------------------------------------------------------------
# Self-test: the docstring's expected effect sizes re-derived from the
# world constants, plus measured-jitter and base-invariance checks.
#   cd experiments/abstraction-experiment && python3 -m src.gyms.threetier_hard
# -------------------------------------------------------------------------


def _phi_2sided(z: float) -> float:
    """P(|N(0,1)| > z)."""
    return math.erfc(z / math.sqrt(2.0))


if __name__ == "__main__":
    import numpy as np

    from .threetier import _KINDS, _SIZE_OFFSETS

    print("== ThreeTier-HARD self-test ==")
    cfg = dict(_DEFAULTS)
    cfg.update(HARD_OVERRIDES)

    sig_h = _CHANNELS["hue"][2]
    sig_z = _CHANNELS["size"][2]
    sig_c = _CHANNELS["curl"][2]
    sig_v = _CHANNELS["speed"][2]

    # 1. Effective per-observation sds (units of sigma_f).
    eff_hue = math.sqrt(sig_h ** 2 + cfg["flicker_hue"] ** 2) / sig_h
    eff_size = math.sqrt(sig_z ** 2 + cfg["flicker_size"] ** 2) / sig_z
    eff_curl_orb = math.sqrt(sig_c ** 2 + cfg["turn_jitter"] ** 2) / sig_c
    r_w, v_w = cfg["walker_radius"], cfg["walker_speed"]
    # d(dphi)/d(stride) for dphi = 2 asin(stride / 2r):
    dcurl_dstride = 1.0 / (r_w * math.sqrt(1.0 - (v_w / (2 * r_w)) ** 2))
    j_curl_w = cfg["stride_jitter"] * dcurl_dstride
    eff_curl_w = math.sqrt(sig_c ** 2 + j_curl_w ** 2) / sig_c
    eff_speed_w = math.sqrt(sig_v ** 2 + cfg["stride_jitter"] ** 2) / sig_v
    j_speed_orb = (cfg["orbit_radius"]
                   * math.cos(cfg["orbit_turn"] / 2.0)
                   * cfg["turn_jitter"])
    eff_speed_orb = math.sqrt(sig_v ** 2 + j_speed_orb ** 2) / sig_v
    print(f"effective sds (sigma_f units): hue {eff_hue:.2f} "
          f"size {eff_size:.2f} curl(orb) {eff_curl_orb:.2f} "
          f"curl(walker) {eff_curl_w:.2f} speed(walker) {eff_speed_w:.2f} "
          f"speed(orb) {eff_speed_orb:.2f} shape 1.00")
    assert abs(eff_hue - math.sqrt(5.0)) < 1e-9      # 2.236
    assert abs(eff_size - math.sqrt(5.0)) < 1e-9
    assert 1.10 < eff_curl_orb < 1.13
    assert 1.02 < eff_curl_w < 1.05
    assert abs(eff_speed_w - math.sqrt(2.0)) < 1e-9  # 1.414
    assert 1.5 < eff_speed_orb < 1.6

    # 2. Ceiling pull (illustrative 2-sigma confirm rule).
    p_mean = _phi_2sided(2.0 / eff_hue)         # converged mean-holder
    p_base = _phi_2sided(2.0)                   # base world
    p_pers = _phi_2sided(2.0 / (eff_hue * math.sqrt(2.0)))
    untied = p_mean * (1 - p_pers) + p_pers * (1 - p_mean)
    print(f"non-confirm p on flickered channel: mean-holder "
          f"{p_mean:.3f} (base {p_base:.3f}), persistence-carry "
          f"{p_pers:.3f}; expected untied fraction ~{untied:.2f}")
    assert p_mean > 5 * p_base, "flicker does not pull off the ceiling"
    assert untied > 0.3, "untied-pair supply still starved"

    # 3. Template separations (FILL-10 form) keep every classification.
    def sep(d: float, s: float, ja: float = 0.0, jb: float = 0.0) -> float:
        return d / math.sqrt(s ** 2 + ja ** 2 / 2.0 + jb ** 2 / 2.0)

    fl_h, fl_s = cfg["flicker_hue"], cfg["flicker_size"]
    s_size = sep(_SIZE_OFFSETS[1] - _SIZE_OFFSETS[0], sig_z, fl_s, fl_s)
    s_hue_stander = sep(abs(_KINDS["stump"][1] - _KINDS["dome"][1]),
                        sig_h, fl_h, fl_h)
    s_guard = sep(2 * cfg["orbit_turn"], sig_c,
                  cfg["turn_jitter"], cfg["turn_jitter"])
    print(f"separations: size individual {s_size:.2f} (base 6.0), "
          f"stander hue {s_hue_stander:.2f} (base 5.0), "
          f"orbiter curl guard {s_guard:.2f} (base 3.5)")
    assert s_size > 1.0 and s_hue_stander > 1.0, "template class flipped"
    assert 3.0 < s_guard < 3.5

    # 4. Guard pair stays must-not-merge at the effective curl scale.
    s_eff = math.sqrt(sig_c ** 2 + cfg["turn_jitter"] ** 2)
    mu = cfg["orbit_turn"]
    e_d = 2 * mu ** 2 / s_eff ** 2
    sd_d = 2 * mu / s_eff
    print(f"guard case (hard): E[d] = {e_d:+.2f} nats/event, "
          f"sd[d] = {sd_d:.2f}, band {0.798 * sd_d:.2f}")
    assert e_d > 0.798 * sd_d, "guard-case drift fell into the band"

    # 5. Founding grain (draft 2.3) at the effective scales.
    def save(sd_eff: float, lo: float, hi: float) -> float:
        return math.log((0.25 / sd_eff) / (1.0 / (hi - lo))) \
            - math.log(2.0)

    price = math.log(1.0 / 0.05)
    sig_p = _CHANNELS["shape"][2]               # shape: exact, no jitter
    kind_found = (save(eff_hue * sig_h, 0.0, 1.0)          # hue
                  + save(sig_p, 0.0, 1.0)                  # shape (exact)
                  + save(eff_speed_w * sig_v, 0.0, 0.08))  # speed
    sk_orb = save(sig_p, 0.0, 1.0) + save(eff_speed_orb * sig_v, 0.0, 0.08)
    sk_wlk = save(sig_p, 0.0, 1.0) + save(eff_speed_w * sig_v, 0.0, 0.08)
    sk_std = save(sig_p, 0.0, 1.0) + save(sig_v, 0.0, 0.08)
    print(f"founding savings vs node price {price:.2f}: kind-level "
          f"(walker, 3 shared ch) {kind_found:+.2f}; super-kind "
          f"orbiter {sk_orb:+.2f} walker {sk_wlk:+.2f} "
          f"stander {sk_std:+.2f}")
    assert kind_found > price + 1.0, "same-kind hoists not affordable"
    assert min(sk_orb, sk_wlk, sk_std) > price - 0.05, \
        "a super-kind founding fell decisively below the node price"

    # 6. Live world: measured jitter matches the constants; base world
    #    unchanged (no draws on the zero path).
    gym = make_gym()
    scene = gym.reset(7)
    hues: dict[str, list[float]] = {}
    curls: dict[str, list[float]] = {}
    speeds: dict[str, list[tuple[str, float]]] = {}
    molts = 0
    for t in range(1, 2001):
        scene = gym.step(None)
        molts += sum(1 for e in scene.events if e.name == "MOLT")
        for o in gym._objs.values():
            hues.setdefault(o.kind, []).append(o.hue_now - o.hue)
            if o.mover:
                curls.setdefault(o.super_kind, []).append(o.curl_true)
                speeds.setdefault(o.super_kind, []).append(
                    (gym.regime_class(t),
                     math.hypot(o.x - o.prev_x, o.y - o.prev_y)))
    flick_sd = float(np.std([v for vs in hues.values() for v in vs]))
    print(f"measured hue flicker sd {flick_sd:.4f} "
          f"(configured {cfg['flicker_hue']})")
    assert abs(flick_sd - cfg["flicker_hue"]) < 0.005
    curl_sd_orb = float(np.std(np.abs(np.array(curls["orbiter"]))))
    print(f"measured orbiter |curl| sd {curl_sd_orb:.4f} "
          f"(configured turn_jitter {cfg['turn_jitter']})")
    assert abs(curl_sd_orb - cfg["turn_jitter"]) < 0.01
    assert molts == 2000 // cfg["molt_period"], molts
    print(f"molts in 2000 ticks: {molts} (period {cfg['molt_period']})")

    # Regime wall still visible in EFFECTIVE units.
    calm = [v for r, v in speeds["walker"] if r == "calm"]
    brz = [v for r, v in speeds["walker"] if r == "breeze"]
    shift = ((float(np.mean(brz)) - float(np.mean(calm)))
             / (eff_speed_w * sig_v))
    print(f"walker breeze shift {shift:+.2f} effective noise units "
          f"(base wall 4 sigma_f -> {4.0 / eff_speed_w:.2f} eff units)")
    assert shift > 1.5, "regime signature drowned by stride jitter"

    # Base world untouched: zero-path draws none, trace identical to a
    # fresh ThreeTierGym at the same seed.
    base_a, base_b = ThreeTierGym(), ThreeTierGym()
    sa, sb = base_a.reset(3), base_b.reset(3)
    for _ in range(300):
        sa, sb = base_a.step(None), base_b.step(None)
        assert [round(v, 12) for st in sa.true_state.values()
                for v in st.values()] \
            == [round(v, 12) for st in sb.true_state.values()
                for v in st.values()]
    assert all(o.hue_now == o.hue and o.size_now == o.size
               for o in base_a._objs.values()), "base world flickered"
    print("base world zero-path: no flicker, deterministic")
    print("self-test OK")
