"""MuleYard: the behavior-only bifurcation stress gym (round 4).

Implements the Gym protocol of src/interfaces.py per
proposals/gym-mule.md (registry A-4; spec 6.5 target regime): twelve
immortal individuals, three base kinds, and ONE hidden 50/50 behavioral
split -- six "glider" individuals whose appearance channels are drawn
from a single shared distribution but whose dynamics split into
clockwise vs counter-clockwise orbiting (the mule among horses:
identical look, mirrored dynamics). Appearance cannot separate the
halves; no marginal delta distribution separates them; only
per-instance accumulation over long chains can.

THE CALIBRATED MULE REGIME (r4-mule-smoke1k-s1 lesson, R4-MG-5): a
first build gave individuals 5-sigma-unique hue/size and razor-sharp
curl modes (jitter 0.05); the learner then separated the halves at
ACQUISITION (16 novelty wins, every concept sub-kind pure at birth) --
the route the mission requires the gym to exclude. The mule premise
needs BOTH: (a) kind-tight appearance (all six gliders drawn from one
tight population, so the kind pools into one concept and re-encounters
re-match it) and (b) per-tick AMBIGUOUS behavior: curl jitter sd 0.25
vs turn modes +-[0.40, 0.50], so a single tick is ~1.8 sigma
suggestive, never decisive -- matching cannot split the halves (the
wrong-half curl penalty ~ -1.3..-4.6 nats is dwarfed by the ~ +7 nats
of shared appearance evidence), while a chain of hundreds of commits
carries an overwhelming cumulative signal that ONLY per-instance
accumulation can spend.

Constructed guarantees (proposal Sections 1.2-1.3):
  - tracking: slow bounded motion (gliders move on EXACT circles about
    their anchors -- excursion == radius by construction; drifters are
    spring-steered slow meanderers inside a hard fence), glider anchors
    on checkerboard-even grid slots (min glider-glider anchor distance
    0.41 vs radius <= 0.08). Within-kind individuals are appearance-
    identical BY DESIGN, so within-kind swaps are possible; they are
    harmless at the sub-kind level for same-half pairs, and cross-half
    swaps are resisted by the curl/speed/heading state. Chain purity is
    MEASURED at the sub-kind level (tmp_r4_mule_probe.py), not assumed;
  - long chains AND completed encounters: deterministic attention
    window of 8/12 rotating one individual every ROTATION_PERIOD ticks
    -> each individual is attended 1000 consecutive ticks (chains of
    ~1000 commits), then unattended 500 (encounter completes, W_end
    reaches the spec 6.5 rollup);
  - context tier quiet: one situation type, no events, no occlusion,
    valence 0, empty action space.

Ground truth (kind, sub-kind via the object_id prefix glider-cw#/
glider-ccw#, true state) lives ONLY in GymScene harness-only fields
(GridCreatures G5 sublabel pattern). This module never imports gym_api,
harness, analysis, or learner code. Zero quantization waivers: every
channel's sensor noise equals its declared sigma_f.

Determinism: reset(seed) derives three named child generators (init,
policy jitter, sensor noise); the policy is otherwise closed-form.
Identical seed => identical run (asserted in the smoke below).

ASCII only. Python 3.10. numpy only.
"""

from __future__ import annotations

import math
from typing import Optional

import numpy as np

from ..interfaces import (
    ExtractorSpec,
    GymScene,
    ObjectObs,
    RelationObs,
    RelationSpec,
)

# -------------------------------------------------------------------------
# World constants (proposal Section 1; world parameters, not learner knobs)
# -------------------------------------------------------------------------

_DEFAULTS: dict = {
    "m_att": 8,                 # attended window size (spec m_att <= 8)
    "rotation_period": 125,     # ticks between one-step window advances
    # Population sizes (round 6, R6-C-6: world constants so the
    # mule-insight IN-VIEW variant can set population == attended
    # capacity; defaults reproduce the original 12-individual yard
    # bit-identically -- RNG draw order is unchanged when the defaults
    # are in force). n_gliders must be even (cw/ccw halves) and <= 6;
    # n_pulsers, n_drifters <= 3 (anchor slots).
    "n_gliders": 6,
    "n_pulsers": 3,
    "n_drifters": 3,
    "glider_radius": (0.05, 0.08),    # orbit radius U-range
    "glider_turn": (0.12, 0.16),      # |w_i| U-range, rad/tick
    "glider_jitter": 0.08,      # phase jitter sd (rad): the AMBIGUITY
                                # calibration (R4-MG-5) -- single-tick
                                # curl is ~1.8 sigma suggestive only.
                                # The mode/jitter RATIO fixes the
                                # per-sighting evidence (scale-free);
                                # the absolute scale is set slow so
                                # per-tick hx/hy drift (~0.15 rad) keeps
                                # identical-appearance tracks bindable
                                # (R4-MG-6: at w ~ 0.45 the harness
                                # smoke showed glider chains breaking to
                                # median-2 commits)
    "drifter_speed": (0.008, 0.014),
    "drifter_jitter": 0.15,     # heading jitter sd, drifters
    "spring_gain": 1.5,         # rad per unit distance (drifters)
    "drifter_fence": 0.12,      # hard world fence about the anchor
}

# Per-token channels: (lo, hi, sigma_f). quantization_step is None for
# every channel (no waivers; sensor noise == sigma_f exactly).
_CHANNELS: dict[str, tuple[float, float, float]] = {
    "hue":   (0.0, 1.0, 0.02),
    "size":  (0.0, 1.0, 0.02),
    "shape": (0.0, 1.0, 0.02),
    "speed": (0.0, 0.06, 0.002),
    "hx":    (-1.0, 1.0, 0.02),
    "hy":    (-1.0, 1.0, 0.02),
    "curl":  (-0.6, 0.6, 0.005),
}
_CHANNEL_ORDER = ["hue", "size", "shape", "speed", "hx", "hy", "curl"]

_RELATIONS: dict[str, tuple[float, float, float]] = {
    "dist":  (0.0, 1.5, 0.01),
    "ddist": (-0.12, 0.12, 0.005),
}

# Kind-level appearance populations. shape is TIGHT (sd == sigma_f =
# 0.02) and identical within a kind. hue/size carry SMALL per-individual
# offsets from a fixed lattice (below): enough for track continuation to
# break ties between simultaneously-attended kind-mates (R4-MG-7: with
# fully identical appearance, cross-half track swaps at heading
# crossings contaminated 15/17 glider chains; with loosely-sampled
# 2.5-sigma offsets, single-channel flips still swapped even static
# pulsers), but far too weak for acquisition to split on (all offsets
# within ~0.13 of the kind mean), and ASSIGNED IN RNG-PERMUTED ORDER so
# they carry zero sub-kind information.
_TRAIT_MEANS: dict[str, tuple[float, float, float]] = {
    "glider": (0.45, 0.55, 0.20),      # hue, size, shape
    "pulser": (0.70, 0.30, 0.50),
    "drifter": (0.25, 0.75, 0.80),
}
# Offset lattice (hue, size): every pair differs by >= 0.05 (2.5
# sigma_f) in hue, and hue-adjacent pairs differ by >= 0.10 (5 sigma_f)
# in size -- so no pair is close on BOTH channels (the single-channel
# flip failure of R4-MG-7).
_OFFSETS6 = ((-0.125, -0.025), (-0.075, 0.075), (-0.025, -0.125),
             (0.025, 0.125), (0.075, -0.075), (0.125, 0.025))
_OFFSETS3 = (_OFFSETS6[0], _OFFSETS6[2], _OFFSETS6[4])

# Anchor grid (proposal 1.2): 4 columns x 3 rows.
_GRID_X = (0.125, 0.375, 0.625, 0.875)
_GRID_Y = (0.17, 0.50, 0.83)
# Checkerboard-even slots (col + row even) for the six gliders: no two
# gliders grid-adjacent (min anchor distance 0.41).
_GLIDER_SLOTS = ((0, 0), (1, 1), (2, 0), (0, 2), (2, 2), (3, 1))
_OTHER_SLOTS = ((0, 1), (1, 0), (1, 2), (2, 1), (3, 0), (3, 2))


def _wrap(a: float) -> float:
    """Wrap an angle to (-pi, pi]."""
    return math.atan2(math.sin(a), math.cos(a))


class _Obj:
    """One live world individual (harness-internal; never leaves the
    gym). sublabel is the sub-kind label carried ONLY by the object id
    prefix; kind is the base kind the learner is scored against."""

    __slots__ = ("oid", "kind", "sublabel", "x", "y", "ax", "ay",
                 "hue", "size", "shape", "mover",
                 "phi", "radius", "turn",          # gliders (exact circle)
                 "speed", "heading", "jitter",     # drifters (steering)
                 "prev_x", "prev_y", "h_now", "curl_true")

    def __init__(self, oid: str, kind: str, sublabel: str,
                 anchor: tuple[float, float]) -> None:
        self.oid = oid
        self.kind = kind
        self.sublabel = sublabel
        self.ax, self.ay = anchor
        self.x, self.y = anchor
        self.hue = 0.0
        self.size = 0.0
        self.shape = 0.0
        self.mover = False
        self.phi = 0.0         # orbital phase (gliders)
        self.radius = 0.0      # orbit radius (gliders)
        self.turn = 0.0        # signed phase rate (gliders), rad/tick
        self.speed = 0.0       # step length (drifters)
        self.heading = 0.0     # steering state (drifters)
        self.jitter = 0.0
        self.prev_x, self.prev_y = anchor
        self.h_now = 0.0       # direction of last displacement
        self.curl_true = 0.0   # last per-tick turn of that direction


class MuleYardGym:
    """Implements the Gym protocol (interfaces.py Section 3)."""

    def __init__(self, config: Optional[dict] = None) -> None:
        self.cfg = dict(_DEFAULTS)
        if config:
            self.cfg.update(config)
        self._tick = -1

    # -- registries (spec E1 innate endowment; zero waivers) -------------

    def extractor_registry(self) -> list[ExtractorSpec]:
        return [ExtractorSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                              quantization_step=None)
                for n, c in _CHANNELS.items()]

    def relation_registry(self) -> list[RelationSpec]:
        return [RelationSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                             quantization_step=None)
                for n, c in _RELATIONS.items()]

    def action_space(self) -> list[str]:
        return []               # passive observer

    # -- lifecycle -------------------------------------------------------

    def reset(self, seed: int) -> GymScene:
        self._rng_init = np.random.default_rng([seed, 0])   # traits, phases
        self._rng_policy = np.random.default_rng([seed, 1])  # jitter
        self._rng_noise = np.random.default_rng([seed, 2])  # sensor noise

        self._tick = 0
        self._attended_prev: set[str] = set()

        # Attention order (proposal 1.3): interleaved so every window of
        # 8 holds 2-3 of each glider half.
        self._order: list[str] = []

        gl_anchors = [(_GRID_X[c], _GRID_Y[r]) for c, r in _GLIDER_SLOTS]
        ot_anchors = [(_GRID_X[c], _GRID_Y[r]) for c, r in _OTHER_SLOTS]

        n_gl = int(self.cfg["n_gliders"])
        n_pu = int(self.cfg["n_pulsers"])
        n_dr = int(self.cfg["n_drifters"])
        assert n_gl % 2 == 0 and 2 <= n_gl <= 6, "n_gliders even, 2..6"
        assert 0 <= n_pu <= 3 and 0 <= n_dr <= 3, "n_pulsers/n_drifters 0..3"

        gliders: list[_Obj] = []
        for i in range(n_gl):
            sub = "glider-cw" if i % 2 == 0 else "glider-ccw"
            o = _Obj(f"{sub}#{i // 2}", "glider", sub, gl_anchors[i])
            o.mover = True
            lo, hi = self.cfg["glider_radius"]
            o.radius = float(self._rng_init.uniform(lo, hi))
            lo, hi = self.cfg["glider_turn"]
            sign = -1.0 if sub == "glider-cw" else 1.0
            o.turn = sign * float(self._rng_init.uniform(lo, hi))
            o.jitter = self.cfg["glider_jitter"]
            o.phi = float(self._rng_init.uniform(0.0, 2.0 * math.pi))
            o.x = o.ax + o.radius * math.cos(o.phi)
            o.y = o.ay + o.radius * math.sin(o.phi)
            o.prev_x, o.prev_y = o.x, o.y
            o.h_now = _wrap(o.phi + sign * (math.pi / 2.0))  # tangent
            gliders.append(o)

        pulsers: list[_Obj] = []
        for j in range(n_pu):
            o = _Obj(f"pulser#{j}", "pulser", "pulser", ot_anchors[j])
            pulsers.append(o)

        drifters: list[_Obj] = []
        for j in range(n_dr):
            o = _Obj(f"drifter#{j}", "drifter", "drifter",
                     ot_anchors[3 + j])
            o.mover = True
            lo, hi = self.cfg["drifter_speed"]
            o.speed = float(self._rng_init.uniform(lo, hi))
            o.jitter = self.cfg["drifter_jitter"]
            o.heading = float(self._rng_init.uniform(-math.pi, math.pi))
            o.h_now = o.heading
            drifters.append(o)

        # Appearance: kind-level populations (R4-MG-5/7) -- every
        # individual of a kind, including both glider halves, gets the
        # kind mean plus a lattice offset (permuted by the init RNG, so
        # offsets carry no sub-kind information) on hue/size, and a
        # tight shape draw.
        # Interleaved attention order; index guards generalize the
        # original 12-individual interleave (R6-C-6) and reproduce it
        # exactly at the defaults (6, 3, 3).
        allobjs = []
        for k in range(3):
            if 2 * k < n_gl:
                allobjs.append(gliders[2 * k])
            if k < n_pu:
                allobjs.append(pulsers[k])
            if 2 * k + 1 < n_gl:
                allobjs.append(gliders[2 * k + 1])
            if k < n_dr:
                allobjs.append(drifters[k])
        by_kind: dict[str, list[_Obj]] = {}
        for o in allobjs:
            by_kind.setdefault(o.kind, []).append(o)
        for kind, members in by_kind.items():
            hue_m, size_m, shape_m = _TRAIT_MEANS[kind]
            lattice = _OFFSETS6 if len(members) == 6 else _OFFSETS3
            perm = self._rng_init.permutation(len(members))
            for i, o in enumerate(members):
                dh, ds = lattice[int(perm[i])]
                o.hue = float(np.clip(hue_m + dh, 0.0, 1.0))
                o.size = float(np.clip(size_m + ds, 0.0, 1.0))
                o.shape = float(np.clip(
                    self._rng_init.normal(shape_m, 0.02), 0.0, 1.0))
        for o in allobjs:
            self._order.append(o.oid)
        self._objs = {o.oid: o for o in allobjs}

        return self._observe()

    def step(self, action: Optional[str]) -> GymScene:
        if self._tick < 0:
            raise RuntimeError("call reset(seed) before step()")
        del action              # passive observer
        self._tick += 1
        g = self.cfg["spring_gain"]
        for o in self._objs.values():
            o.prev_x, o.prev_y = o.x, o.y
            if not o.mover:
                continue
            if o.kind == "glider":
                # Exact circle about the anchor: phase advances by the
                # signed turn rate + phase jitter. Bounded by
                # construction (excursion == radius, always). Heading is
                # the BODY FACING (tangent in the individual's orbit
                # sign): the creature faces its orbit direction even on
                # a jitter-reversed step, so curl = the applied phase
                # step exactly, ~ N(sign*w_i, jitter) with no chord-flip
                # artifacts.
                dphi = o.turn + o.jitter * float(self._rng_policy.normal())
                o.phi = _wrap(o.phi + dphi)
                o.x = o.ax + o.radius * math.cos(o.phi)
                o.y = o.ay + o.radius * math.sin(o.phi)
                sign = 1.0 if o.turn > 0.0 else -1.0
                h_new = _wrap(o.phi + sign * (math.pi / 2.0))
                o.curl_true = _wrap(h_new - o.h_now)
                o.h_now = h_new
                continue
            else:
                # Drifter: slow spring-steered meander (turn bias 0).
                d = math.hypot(o.ax - o.x, o.ay - o.y)
                bearing = math.atan2(o.ay - o.y, o.ax - o.x)
                err = _wrap(bearing - o.heading)
                turn = (g * d * math.sin(err)
                        + o.jitter * float(self._rng_policy.normal()))
                o.heading = _wrap(o.heading + turn)
                o.x += o.speed * math.cos(o.heading)
                o.y += o.speed * math.sin(o.heading)
                # Circular fence about the anchor (world geometry, like
                # GridCreatures' grid walls): project back onto the
                # fence when the meander crosses it.
                fence = self.cfg["drifter_fence"]
                d2 = math.hypot(o.x - o.ax, o.y - o.ay)
                if d2 > fence:
                    o.x = o.ax + (o.x - o.ax) * fence / d2
                    o.y = o.ay + (o.y - o.ay) * fence / d2
            # Drifter facing = its steering heading state; curl = its
            # per-tick turn.
            o.curl_true = _wrap(o.heading - o.h_now)
            o.h_now = o.heading
        return self._observe()

    # -- attention + extraction (proposal 1.3-1.4) ------------------------

    def _attended_ids(self) -> list[str]:
        h = self.cfg["rotation_period"]
        m = self.cfg["m_att"]
        start = (self._tick // h) % len(self._order)
        return [self._order[(start + j) % len(self._order)]
                for j in range(m)]

    def _observe(self) -> GymScene:
        att_ids = self._attended_ids()
        att = [self._objs[i] for i in att_ids]

        objects: list[ObjectObs] = []
        for o in att:
            feats: dict[str, tuple[bool, Optional[float]]] = {}
            seen_prev = o.oid in self._attended_prev
            disp = math.hypot(o.x - o.prev_x, o.y - o.prev_y)
            for ch in _CHANNEL_ORDER:
                lo, hi, noise = _CHANNELS[ch]
                if ch == "hue":
                    true = o.hue
                elif ch == "size":
                    true = o.size
                elif ch == "shape":
                    true = o.shape
                elif ch == "speed":
                    if not seen_prev:
                        continue          # needs correspondence
                    true = disp
                elif ch == "hx":
                    if not (o.mover and seen_prev):
                        continue          # motion property of movers
                    true = math.cos(o.h_now)
                elif ch == "hy":
                    if not (o.mover and seen_prev):
                        continue
                    true = math.sin(o.h_now)
                else:                     # curl = per-tick turn, wrapped
                    if not (o.mover and seen_prev):
                        continue
                    true = o.curl_true
                val = float(np.clip(
                    true + self._rng_noise.normal(0.0, noise), lo, hi))
                feats[ch] = (True, val)
            objects.append(ObjectObs(
                object_id=o.oid, kind=o.kind, features=feats,
                occlusion_level=0.0))

        relations: list[RelationObs] = []
        for i in range(len(att)):
            for j in range(i + 1, len(att)):
                a, b = att[i], att[j]
                d_now = math.hypot(b.x - a.x, b.y - a.y)
                for name in ("dist", "ddist"):
                    lo, hi, noise = _RELATIONS[name]
                    if name == "dist":
                        true = d_now
                    else:
                        if (a.oid not in self._attended_prev
                                or b.oid not in self._attended_prev):
                            continue      # needs correspondence
                        d_prev = math.hypot(b.prev_x - a.prev_x,
                                            b.prev_y - a.prev_y)
                        true = d_now - d_prev
                    val = float(np.clip(
                        true + self._rng_noise.normal(0.0, noise), lo, hi))
                    relations.append(RelationObs(i=i, j=j, name=name,
                                                 value=val))

        self._attended_prev = set(att_ids)

        # Noiseless truth for ALL live individuals (I2 audit).
        true_state: dict[str, dict[str, float]] = {}
        for o in self._objs.values():
            entry = {"hue": o.hue, "size": o.size, "shape": o.shape,
                     "speed": math.hypot(o.x - o.prev_x, o.y - o.prev_y)}
            if o.mover:
                entry["hx"] = math.cos(o.h_now)
                entry["hy"] = math.sin(o.h_now)
                entry["curl"] = o.curl_true
            true_state[o.oid] = entry

        return GymScene(
            tick=self._tick,
            objects=objects,
            relations=relations,
            context_label="yard",         # one situation type (1.5)
            valence=0.0,
            events=[],
            lineage={},
            true_state=true_state,
        )


def make_gym(total_ticks: int = 30000) -> MuleYardGym:
    """IC-22 gym-discovery factory. MuleYard has no run-length dependent
    world parameter; total_ticks is accepted and ignored."""
    return MuleYardGym()


# -------------------------------------------------------------------------
# Smoke test: 2000 ticks, construction guarantees asserted.
#   cd tmp/gym-experiment && python3 -m src.gyms.mule
# -------------------------------------------------------------------------


def _smoke(seed: int = 7, ticks: int = 2000):
    gym = MuleYardGym()
    scene = gym.reset(seed)
    trace = []
    curls: dict[str, list[float]] = {}
    speeds: dict[str, list[float]] = {}
    max_exc: dict[str, float] = {}
    min_pair = 1e9
    min_glider_pair = 1e9
    att_sets = []
    for t in range(ticks + 1):
        assert len(scene.objects) == gym.cfg["m_att"]
        objs = list(gym._objs.values())
        for i in range(len(objs)):
            for j in range(i + 1, len(objs)):
                a, b = objs[i], objs[j]
                d = math.hypot(a.x - b.x, a.y - b.y)
                min_pair = min(min_pair, d)
                if a.kind == b.kind == "glider":
                    min_glider_pair = min(min_glider_pair, d)
        for o in objs:
            exc = math.hypot(o.x - o.ax, o.y - o.ay)
            max_exc[o.oid] = max(max_exc.get(o.oid, 0.0), exc)
        for oid, st in gym._objs.items():
            if st.mover and t > 0:
                curls.setdefault(oid, []).append(st.curl_true)
                speeds.setdefault(oid, []).append(
                    math.hypot(st.x - st.prev_x, st.y - st.prev_y))
        att_sets.append(tuple(o.object_id for o in scene.objects))
        if t <= 400:
            trace.append((scene.tick,
                          tuple(sorted(o.object_id for o in scene.objects)),
                          len(scene.relations),
                          round(sum(v for st in scene.true_state.values()
                                    for v in st.values()), 9)))
        if t < ticks:
            scene = gym.step(None)
    return (gym, trace, curls, speeds, max_exc, min_pair,
            min_glider_pair, att_sets)


if __name__ == "__main__":
    (gym, trace, curls, speeds, max_exc, min_pair, min_gpair,
     att_sets) = _smoke()
    print("== MuleYard smoke: 2000 ticks, seed 7 ==")

    # Determinism (first 400 ticks trace compared).
    _, trace2, _, _, _, _, _, _ = _smoke(ticks=400)
    assert trace == trace2, "determinism check FAILED"
    print("determinism: identical seed => identical trace")

    # Separation guarantees (proposal 1.2).
    print(f"min pairwise distance (all): {min_pair:.3f}")
    print(f"min pairwise distance (glider-glider): {min_gpair:.3f}")
    assert min_gpair > 0.10, "glider-glider separation violated"
    worst = max(max_exc.values())
    print("max anchor excursion: %.3f (worst individual)" % worst)
    assert worst < 0.25, "excursion bound violated"

    # Behavior split (proposal 1.1): curl means by sub-kind, and the
    # AMBIGUITY calibration (R4-MG-5): per-tick curl must overlap
    # between the halves (mode/sd ~ 1.8 sigma), while the chain mean
    # separates decisively.
    print("curl / speed by individual over 2000 ticks:")
    for oid in sorted(curls):
        m = float(np.mean(curls[oid]))
        s = float(np.std(curls[oid]))
        sp = float(np.mean(speeds[oid]))
        print(f"  {oid:14s} curl mean {m:+.3f} sd {s:.3f} "
              f"speed mean {sp:.4f}")
        if oid.startswith("glider-cw"):
            assert m < -0.09, "cw glider curl mean not negative"
            assert 0.05 < s < 0.15, "curl ambiguity calibration broken"
        if oid.startswith("glider-ccw"):
            assert m > 0.09, "ccw glider curl mean not positive"
            assert 0.05 < s < 0.15, "curl ambiguity calibration broken"
    # Single-tick overlap: a nontrivial fraction of each half's curl
    # samples lands on the wrong side of zero.
    for pref, sign in (("glider-cw", 1.0), ("glider-ccw", -1.0)):
        vals = np.concatenate([np.asarray(curls[o]) for o in curls
                               if o.startswith(pref)])
        frac_wrong = float((np.sign(vals) == sign).mean())
        print(f"  {pref}: fraction of ticks on the wrong side of 0: "
              f"{frac_wrong:.3f}")
        assert frac_wrong > 0.015, "per-tick curl not ambiguous"

    # Appearance identity across the halves (one distribution).
    cw = [(o.hue, o.size, o.shape) for o in gym._objs.values()
          if o.sublabel == "glider-cw"]
    ccw = [(o.hue, o.size, o.shape) for o in gym._objs.values()
           if o.sublabel == "glider-ccw"]
    print("appearance means cw  :",
          [round(float(np.mean([c[k] for c in cw])), 3) for k in range(3)])
    print("appearance means ccw :",
          [round(float(np.mean([c[k] for c in ccw])), 3) for k in range(3)])

    # Attention rotation (proposal 1.3): changes only at 125-tick marks.
    changes = [t for t in range(1, len(att_sets))
               if set(att_sets[t]) != set(att_sets[t - 1])]
    bad = [t for t in changes if t % gym.cfg["rotation_period"] != 0]
    n_expected = 2000 // gym.cfg["rotation_period"]
    print(f"attention set changes: {len(changes)} "
          f"(expected {n_expected}), off-boundary: {len(bad)}")
    assert not bad, "attention changed off the rotation boundary"
    print("smoke OK")
