"""ThreeTier: the true 3-level hierarchy gym (KPI charter W2(b), W4).

Implements the Gym protocol of src/interfaces.py per
proposals/gym-hierarchy.md Section 3 (the design record): TWELVE
immortal-identity individuals organized as a genuine 3-level generative
hierarchy -- individual < kind < super-kind -- with GENUINELY SHARED
structure at every level, expressed through shared DYNAMICS FAMILIES
and shared body-plan channels:

  super-kind ORBITER (shape 0.20, speed ~0.0084 = shared dynamics)
    kind waltzer (hue 0.10, curl +0.14)   individuals waltzer#0/#1
    kind twirler (hue 0.30, curl -0.14)   individuals twirler#0/#1
  super-kind WALKER  (shape 0.50, speed 0.030 = shared dynamics;
                      loop pacers, curl +-0.30 an INDIVIDUAL trait)
    kind strider (hue 0.50)               individuals strider#0/#1
    kind pacer   (hue 0.70)               individuals pacer#0/#1
  super-kind STANDER (shape 0.80, static = shared dynamics)
    kind stump   (hue 0.86)               individuals stump#0/#1
    kind dome    (hue 0.96)               individuals dome#0/#1

Level semantics (channel templates, derived in the hierarchy sidecar):
  - SUPER-KIND-SHARED: shape and speed are EXACT constants across all
    four individuals of a super-kind (two channels, so the abstraction
    draft's founding-grain arithmetic -- ~+1.8 net nats per shared
    close-valued channel -- clears an illustrative 3-nat node price:
    the super-kind hoist is affordable at founding grain).
  - KIND-SHARED, DIVERGENT BETWEEN SIBLING KINDS: hue is an exact
    per-kind constant (5-10 sigma_f between kinds); the two orbiter
    kinds additionally diverge on curl at EXACTLY the shadow-monitor
    flagship anti-case scale (notes-math 4.4): +0.14 vs -0.14 at
    predictive scale 0.08 = 3.5 sigma -- the must-NOT-merge guard pair,
    embedded at kind grain (KPI K15).
  - INDIVIDUAL-DIVERGENT: size = kind mean 0.50 +/- 0.06 (6 sigma_f),
    the mule lattice lesson (R4-MG-7) so kind-mates stay bindable
    without giving acquisition a per-individual split signal elsewhere;
    walker circulation sign (curl +-0.30, 7.5 sigma_f) is a second,
    behavioral individual trait on the walker family only.

All dynamics are DETERMINISTIC exact circles (no policy noise): the
generative truth is stationary within a regime phase, so every learner
revision is attributable to a logged world event or the breeze schedule
(KPI K21 world-attribution honesty). The only stochasticity after init
is sensor noise.

REGIME (W4): a periodic BREEZE modulates the WALKER family only --
during breeze spells every walker's stride lengthens by a common boost
(base magnitude 0.008 = 4 sigma_f on the speed channel, scaled by the
wall-size variant knob breeze_scale for K26(iii)). Orbiters and
standers are phase-independent CONTROL kinds. The regime is
in-theory-visible (FILL-9): it is carried entirely by object motion
channels (the speed channel and its per-tick deltas -> transforms) and
walker-vs-anything relations (ddist), never by a scene-level channel.

DUPLICATE PRESSURE (W3), both tiers: (a) MOLT -- every molt_period
ticks one individual (round-robin) is replaced by a NEW object id with
IDENTICAL traits and continuous state (lineage recorded; the organic
true-duplicate species, GC fuzzit-respawn pattern); (b) the mule-style
rotating attention window (8 of 12, one step per rotation_period)
closes encounters and supplies scheduled re-encounters after absence;
(c) breeze spells recur -- tier-2 duplicate pressure (recurring
situation instances of one type).

Ground truth (kind, super-kind via _SUPER_OF, true state, schedule)
lives ONLY in GymScene harness-only fields and this module's constants
(read harness-side by sidecars.py). This module never imports gym_api,
harness, analysis, or learner code. All constants are WORLD parameters
(carried convention: world physics, never learner knobs). Zero
quantization waivers.

Determinism: reset(seed) derives three named child generators (init,
policy, noise); identical seed => identical run (asserted in the
__main__ self-test, which also re-derives the document worked numbers).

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
    WorldEvent,
)

# -------------------------------------------------------------------------
# World constants (proposals/gym-hierarchy.md Section 3; world physics)
# -------------------------------------------------------------------------

_DEFAULTS: dict = {
    "m_att": 8,                 # attended window (spec m_att <= 8)
    "rotation_period": 125,     # mule-style window advance cadence
    "molt_period": 1500,        # one round-robin molt per period (W3)
    "calm_len": 300,            # breeze schedule: calm ticks per period
    "breeze_len": 100,          # breeze ticks per period (W4)
    "breeze_scale": 1.0,        # wall-size variant knob (K26(iii)):
                                # scales the shared regime signature
    "breeze_wind": 0.008,       # base stride boost = 4 sigma_f on speed
    "orbit_radius": 0.06,       # exact-circle orbiters (mule pattern)
    "orbit_turn": 0.14,         # |dphi|/tick; sign = kind (guard case)
    "walker_speed": 0.030,      # exact shared walker chord step length
    "walker_radius": 0.10,      # walker loop radius (excursion bound)
    # HARD-VARIANT knobs (threetier_hard.py; REM-9 / wave-1 D-8). All
    # 0.0 in the base world and the wall variants: on the zero path NO
    # policy-RNG draw is made, so base runs are byte-identical to the
    # pre-knob module. Amplitudes are i.i.d. per-tick GENERATIVE
    # variation (world physics beyond declared sensor noise, the GC
    # trait-jitter pattern) -- the generative LAW stays stationary, so
    # K21 churn attribution is unaffected (unlike the rejected
    # spring-meander design's persistent unlogged flips).
    "flicker_hue": 0.0,         # per-tick hue jitter sd around the kind mean
    "flicker_size": 0.0,        # per-tick size jitter sd around the indiv mean
    "turn_jitter": 0.0,         # per-tick orbiter dphi jitter sd (rad)
    "stride_jitter": 0.0,       # per-tick walker stride jitter sd
}

# Per-token channels: (lo, hi, sigma_f); quantization_step None for all
# (sensor noise == sigma_f exactly). curl's sigma_f = 0.08 IS the
# flagship-anti-case predictive scale (notes-math 4.4): orbiter curl
# truth is the exact per-kind constant +/-0.14, so observed curl is
# N(+/-0.14, 0.08) -- the worked 3.5-sigma guard pair verbatim.
_CHANNELS: dict[str, tuple[float, float, float]] = {
    "hue":   (0.0, 1.0, 0.02),
    "size":  (0.0, 1.0, 0.02),
    "shape": (0.0, 1.0, 0.02),
    "speed": (0.0, 0.08, 0.002),
    "hx":    (-1.0, 1.0, 0.02),
    "hy":    (-1.0, 1.0, 0.02),
    "curl":  (-0.6, 0.6, 0.08),
}
_CHANNEL_ORDER = ["hue", "size", "shape", "speed", "hx", "hy", "curl"]

_RELATIONS: dict[str, tuple[float, float, float]] = {
    "dist":  (0.0, 1.5, 0.01),
    "ddist": (-0.12, 0.12, 0.005),
}

# The generative hierarchy (harness-side ground truth; sidecars.py
# derives hierarchy_truth.json from these tables).
# kind -> (super_kind, hue, kind-level signed curl: +-0.14 for the
# orbiter kinds (the guard pair), 0.0 for walkers (circulation sign is
# an individual trait, kind curl population mean 0), None non-movers).
_KINDS: dict[str, tuple[str, float, Optional[float]]] = {
    "waltzer": ("orbiter", 0.10, +0.14),
    "twirler": ("orbiter", 0.30, -0.14),
    "strider": ("walker", 0.50, 0.0),
    "pacer":   ("walker", 0.70, 0.0),
    "stump":   ("stander", 0.86, None),
    "dome":    ("stander", 0.96, None),
}
_SUPER_OF = {k: v[0] for k, v in _KINDS.items()}
# super_kind -> (shape, mover)
_SUPERS: dict[str, tuple[float, bool]] = {
    "orbiter": (0.20, True),
    "walker":  (0.50, True),
    "stander": (0.80, False),
}
_SIZE_MEAN = 0.50
_SIZE_OFFSETS = (-0.06, +0.06)   # individual level: 6 sigma_f apart

# Anchor grid (mule pattern): 4 cols x 3 rows; interleaved kind order so
# every 8-window holds every super-kind.
_GRID_X = (0.125, 0.375, 0.625, 0.875)
_GRID_Y = (0.17, 0.50, 0.83)
_KIND_ORDER = ("waltzer", "strider", "stump", "twirler", "pacer", "dome")
_SLOTS = ((0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1),
          (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (3, 2))


def _wrap(a: float) -> float:
    """Wrap an angle to (-pi, pi]."""
    return math.atan2(math.sin(a), math.cos(a))


class _Obj:
    """One live individual (harness-internal; never leaves the gym)."""

    __slots__ = ("oid", "kind", "super_kind", "x", "y", "ax", "ay",
                 "hue", "size", "shape", "mover",
                 "phi", "turn", "speed",        # exact-circle movers
                 "prev_x", "prev_y", "h_now", "curl_true",
                 "hue_now", "size_now")         # flickered instantaneous

    def __init__(self, oid: str, kind: str,
                 anchor: tuple[float, float], size: float) -> None:
        self.oid = oid
        self.kind = kind
        self.super_kind = _SUPER_OF[kind]
        self.ax, self.ay = anchor
        self.x, self.y = anchor
        self.hue = _KINDS[kind][1]
        self.size = size
        self.shape = _SUPERS[self.super_kind][0]
        self.mover = _SUPERS[self.super_kind][1]
        self.phi = 0.0
        self.turn = 0.0
        self.speed = 0.0
        self.prev_x, self.prev_y = anchor
        self.h_now = 0.0
        self.curl_true = 0.0
        self.hue_now = self.hue        # == hue unless flicker_hue > 0
        self.size_now = self.size      # == size unless flicker_size > 0


class ThreeTierGym:
    """Implements the Gym protocol (interfaces.py Section 3)."""

    def __init__(self, config: Optional[dict] = None) -> None:
        self.cfg = dict(_DEFAULTS)
        if config:
            self.cfg.update(config)
        self._period = self.cfg["calm_len"] + self.cfg["breeze_len"]
        self._tick = -1

    # -- registries (spec E1; zero waivers) -------------------------------

    def extractor_registry(self) -> list[ExtractorSpec]:
        # regime_modulated (W3R-FILL-5): exactly the channel set this
        # gym's W4 sidecar publishes in channel_modulation_sigma --
        # speed and curl carry the breeze boost (sidecars._regime).
        return [ExtractorSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                              quantization_step=None,
                              regime_modulated=(n in ("speed", "curl")))
                for n, c in _CHANNELS.items()]

    def relation_registry(self) -> list[RelationSpec]:
        return [RelationSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                             quantization_step=None)
                for n, c in _RELATIONS.items()]

    def action_space(self) -> list[str]:
        return []               # passive observer

    # -- generative schedule truth (harness-side; sidecars.py reads) ------

    def regime_class(self, tick: int) -> str:
        """calm | breeze, from the deterministic schedule (W4)."""
        return ("breeze" if tick % self._period >= self.cfg["calm_len"]
                else "calm")

    def breeze_boost(self, tick: int) -> float:
        """The common walker stride boost this tick (0 in calm)."""
        if self.regime_class(tick) != "breeze":
            return 0.0
        return self.cfg["breeze_wind"] * self.cfg["breeze_scale"]

    # -- lifecycle --------------------------------------------------------

    def reset(self, seed: int) -> GymScene:
        self._rng_init = np.random.default_rng([seed, 0])   # phases
        self._rng_policy = np.random.default_rng([seed, 1])  # jitter
        self._rng_noise = np.random.default_rng([seed, 2])  # sensor noise

        self._tick = 0
        self._attended_prev: set[str] = set()
        self._id_counters: dict[str, int] = {}
        self._molt_cursor = 0                    # round-robin position

        # Interleaved order: kind round-robin, then second individuals.
        self._order: list[str] = []
        objs: list[_Obj] = []
        for i in range(2):
            for j, kind in enumerate(_KIND_ORDER):
                slot = _SLOTS[i * 6 + j]
                anchor = (_GRID_X[slot[0]], _GRID_Y[slot[1]])
                objs.append(self._spawn(kind, anchor, _SIZE_OFFSETS[i]))
        for o in objs:
            self._order.append(o.oid)
        self._objs = {o.oid: o for o in objs}
        return self._observe(events=[], lineage={})

    def _spawn(self, kind: str, anchor: tuple[float, float],
               size_offset: float) -> _Obj:
        n = self._id_counters.get(kind, 0)
        self._id_counters[kind] = n + 1
        o = _Obj(f"{kind}#{n}", kind, anchor, _SIZE_MEAN + size_offset)
        if o.super_kind == "orbiter":
            o.mover = True
            sign = 1.0 if _KINDS[kind][2] > 0 else -1.0
            o.turn = sign * self.cfg["orbit_turn"]
            o.phi = float(self._rng_init.uniform(0.0, 2.0 * math.pi))
            r = self.cfg["orbit_radius"]
            o.x = o.ax + r * math.cos(o.phi)
            o.y = o.ay + r * math.sin(o.phi)
            o.prev_x, o.prev_y = o.x, o.y
            o.h_now = _wrap(o.phi + sign * (math.pi / 2.0))
        elif o.super_kind == "walker":
            # Deterministic loop pacer: an exact circle of radius
            # walker_radius whose chord step is EXACTLY walker_speed.
            # Circulation sign is an INDIVIDUAL trait (alternating by
            # birth index; preserved across molts by state copy), so
            # walker curl is individual-identifying while walker speed
            # is the super-kind-shared dynamics value. Deterministic
            # dynamics keep the truth stationary (no unlogged
            # circulation flips to poison churn attribution, KPI K21).
            o.mover = True
            o.speed = self.cfg["walker_speed"]
            r = self.cfg["walker_radius"]
            sign = 1.0 if n % 2 == 0 else -1.0
            o.turn = sign * 2.0 * math.asin(o.speed / (2.0 * r))
            o.phi = float(self._rng_init.uniform(0.0, 2.0 * math.pi))
            o.x = o.ax + r * math.cos(o.phi)
            o.y = o.ay + r * math.sin(o.phi)
            o.prev_x, o.prev_y = o.x, o.y
            o.h_now = _wrap(o.phi + sign * (math.pi / 2.0))
        return o

    def _molt(self, events: list[WorldEvent],
              lineage: dict[str, str]) -> None:
        """Round-robin true-duplicate replacement (W3): NEW id, SAME
        traits (all traits are kind/individual constants), CONTINUOUS
        state. The successor takes the predecessor's order slot so the
        attention schedule is unchanged."""
        old_oid = self._order[self._molt_cursor % len(self._order)]
        self._molt_cursor += 1
        old = self._objs.pop(old_oid)
        kind = old.kind
        n = self._id_counters[kind]
        self._id_counters[kind] = n + 1
        new = _Obj(f"{kind}#{n}", kind, (old.ax, old.ay), old.size)
        # Continuous state: the world object persists; only its identity
        # label changes (same-traits new-id, the GC RESPAWN pattern).
        new.x, new.y = old.x, old.y
        new.prev_x, new.prev_y = old.prev_x, old.prev_y
        new.phi, new.turn, new.speed = old.phi, old.turn, old.speed
        new.h_now, new.curl_true = old.h_now, old.curl_true
        new.hue_now, new.size_now = old.hue_now, old.size_now
        self._objs[new.oid] = new
        idx = self._order.index(old_oid)
        self._order[idx] = new.oid
        if old_oid in self._attended_prev:
            # identity is gone: successor has no correspondence yet
            self._attended_prev.discard(old_oid)
        lineage[old_oid] = new.oid
        events.append(WorldEvent(name="MOLT",
                                 object_ids=[old_oid, new.oid]))

    def step(self, action: Optional[str]) -> GymScene:
        if self._tick < 0:
            raise RuntimeError("call reset(seed) before step()")
        del action              # passive observer
        self._tick += 1
        events: list[WorldEvent] = []
        lineage: dict[str, str] = {}

        if self._tick % self.cfg["molt_period"] == 0:
            self._molt(events, lineage)

        p = self._tick % self._period
        if p == self.cfg["calm_len"]:
            events.append(WorldEvent(name="BREEZE_START"))
        elif p == 0:
            events.append(WorldEvent(name="BREEZE_END"))

        boost = self.breeze_boost(self._tick)
        fl_h = self.cfg["flicker_hue"]
        fl_s = self.cfg["flicker_size"]
        t_j = self.cfg["turn_jitter"]
        s_j = self.cfg["stride_jitter"]
        for o in self._objs.values():
            o.prev_x, o.prev_y = o.x, o.y
            # HARD variant only (amplitudes 0.0 in base + wall
            # variants; no draw on the zero path): i.i.d. per-tick
            # generative flicker around the exact trait means. The
            # flickered value IS the tick's true value (true_state
            # reports it); observation adds sensor noise on top.
            if fl_h > 0.0:
                lo, hi, _ = _CHANNELS["hue"]
                o.hue_now = float(np.clip(
                    o.hue + self._rng_policy.normal(0.0, fl_h), lo, hi))
            if fl_s > 0.0:
                lo, hi, _ = _CHANNELS["size"]
                o.size_now = float(np.clip(
                    o.size + self._rng_policy.normal(0.0, fl_s), lo, hi))
            if not o.mover:
                continue
            # Exact circle: phase advances by the exact turn (base: no
            # policy jitter -- observed curl variability is the declared
            # sensor noise, the worked 3.5-sigma case; HARD adds i.i.d.
            # turn/stride jitter, stationary law). Walkers in breeze
            # advance by the boosted chord (stride 0.030 -> 0.030 +
            # boost, the shared regime signature, W4).
            if o.super_kind == "orbiter":
                r = self.cfg["orbit_radius"]
                dphi = o.turn
                if t_j > 0.0:
                    dphi += float(self._rng_policy.normal(0.0, t_j))
            else:
                r = self.cfg["walker_radius"]
                sign = 1.0 if o.turn > 0.0 else -1.0
                stride = o.speed + boost
                if s_j > 0.0:
                    stride = max(0.0, stride + float(
                        self._rng_policy.normal(0.0, s_j)))
                dphi = sign * 2.0 * math.asin(stride / (2.0 * r))
            o.phi = _wrap(o.phi + dphi)
            o.x = o.ax + r * math.cos(o.phi)
            o.y = o.ay + r * math.sin(o.phi)
            sign = 1.0 if o.turn > 0.0 else -1.0
            h_new = _wrap(o.phi + sign * (math.pi / 2.0))
            o.curl_true = _wrap(h_new - o.h_now)
            o.h_now = h_new
        return self._observe(events, lineage)

    # -- attention + extraction (mule pattern) ----------------------------

    def _attended_ids(self) -> list[str]:
        h = self.cfg["rotation_period"]
        m = self.cfg["m_att"]
        start = (self._tick // h) % len(self._order)
        return [self._order[(start + j) % len(self._order)]
                for j in range(m)]

    def _observe(self, events: list[WorldEvent],
                 lineage: dict[str, str]) -> GymScene:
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
                    true = o.hue_now
                elif ch == "size":
                    true = o.size_now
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
                else:                     # curl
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
            entry = {"hue": o.hue_now, "size": o.size_now,
                     "shape": o.shape,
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
            context_label=self.regime_class(self._tick),
            valence=0.0,
            events=events,
            lineage=lineage,
            true_state=true_state,
        )


def make_gym(total_ticks: int = 30000) -> ThreeTierGym:
    """IC-22 gym-discovery factory. No run-length dependent world
    parameter; total_ticks is accepted and ignored."""
    return ThreeTierGym()


# -------------------------------------------------------------------------
# Self-test: construction guarantees + the source documents' worked
# numbers re-derived FROM THE WORLD CONSTANTS (mission-brief self-test
# requirement):
#   - shadow-monitor draft 2.6 / notes-math 6: the ~30-event equivalence
#     clock t* ~ 27 from 0.318 t - 0.5 ln t = 6.91;
#   - notes-math 4.4: the clockwise/counterclockwise guard case at this
#     world's orbiter constants (E[d] ~ +6.1 nats/event, sd[d] = 3.5);
#   - abstraction draft 2.3: founding-grain shared-channel saving
#     (~+1.8 net nats/channel; the two super-kind-shared channels clear
#     an illustrative 3-nat node price).
#   cd experiments/abstraction-experiment && python3 -m src.gyms.threetier
# -------------------------------------------------------------------------


def _smoke(seed: int = 7, ticks: int = 2000):
    gym = ThreeTierGym()
    scene = gym.reset(seed)
    trace = []
    curls: dict[str, list[float]] = {}
    speeds: dict[str, list[tuple[str, float]]] = {}
    max_exc: dict[str, float] = {}
    molts = []
    for t in range(ticks + 1):
        assert len(scene.objects) == gym.cfg["m_att"]
        for o in gym._objs.values():
            exc = math.hypot(o.x - o.ax, o.y - o.ay)
            max_exc[o.oid] = max(max_exc.get(o.oid, 0.0), exc)
            if o.mover and t > 0:
                curls.setdefault(o.kind, []).append(o.curl_true)
                speeds.setdefault(o.super_kind, []).append(
                    (gym.regime_class(t),
                     math.hypot(o.x - o.prev_x, o.y - o.prev_y)))
        for e in scene.events:
            if e.name == "MOLT":
                molts.append((t, e.object_ids[0], e.object_ids[1]))
        if t <= 400:
            trace.append((scene.tick,
                          tuple(sorted(o.object_id for o in scene.objects)),
                          len(scene.relations),
                          round(sum(v for st in scene.true_state.values()
                                    for v in st.values()), 9)))
        if t < ticks:
            scene = gym.step(None)
    return gym, trace, curls, speeds, max_exc, molts


if __name__ == "__main__":
    gym, trace, curls, speeds, max_exc, molts = _smoke()
    print("== ThreeTier self-test: 2000 ticks, seed 7 ==")

    # Determinism.
    _, trace2, _, _, _, _ = _smoke(ticks=400)
    assert trace == trace2, "determinism check FAILED"
    print("determinism: identical seed => identical 400-tick trace")

    # Hierarchy population: 3 super-kinds x 2 kinds x 2 individuals.
    kinds = sorted({o.kind for o in gym._objs.values()})
    supers = sorted({o.super_kind for o in gym._objs.values()})
    assert len(kinds) == 6 and len(supers) == 3
    per_kind = {k: sum(1 for o in gym._objs.values() if o.kind == k)
                for k in kinds}
    assert all(n == 2 for n in per_kind.values()), per_kind
    print(f"population: {supers} x kinds {kinds} x 2 individuals")

    # Excursion bound (tracking guarantee).
    worst = max(max_exc.values())
    bound = gym.cfg["walker_radius"]
    assert worst < bound + 1e-9, f"excursion bound violated: {worst}"
    print(f"max anchor excursion {worst:.3f} (bound {bound})")
    # Anchor separation: adjacent slots are 0.25 (x) / 0.33 (y) apart,
    # so worst-case approach is 0.25 - 2 * fence = 0.05 > 0.
    assert 0.25 - 2 * bound > 0.0, "anchor slots can collide"

    # Molts: round-robin true duplicates with lineage.
    assert molts and molts[0][0] == gym.cfg["molt_period"]
    old, new = molts[0][1], molts[0][2]
    assert old.split("#")[0] == new.split("#")[0], "molt changed kind"
    print(f"molts observed: {len(molts)} (first {molts[0]})")

    # WORKED NUMBER 1 (shadow-monitor 2.6 / notes-math 6): the
    # equivalence clock. t* solves 0.318 t - 0.5 ln t = 6.91.
    g_rate = (0.798 ** 2) / 2.0
    t = 10.0
    for _ in range(200):
        t = (6.91 + 0.5 * math.log(t)) / g_rate
    print(f"equivalence clock t* = {t:.1f} events/stream "
          f"(document: ~27, 'roughly thirty')")
    assert 26.0 < t < 29.0, "equivalence clock arithmetic broken"
    # Supply check: a molt pair member is attended 8 of 12 rotation
    # slots -> >= 30 deduplicated events per stream is reachable well
    # inside a 20k run (encounters x >= 4 exercised channels).
    slots = len(gym._order)
    att_frac = gym.cfg["m_att"] / slots
    encounters_20k = 20000 / (slots * gym.cfg["rotation_period"]) \
        * gym.cfg["m_att"]
    print(f"attended fraction {att_frac:.2f}; "
          f"~{encounters_20k:.0f} encounters/individual per 20k ticks")
    assert encounters_20k * 4 >= 30, "duplicate evidence supply too thin"

    # WORKED NUMBER 2 (notes-math 4.4, the cw/ccw guard case) from THIS
    # WORLD'S constants: mu = orbit_turn, s = sigma_f(curl).
    mu = gym.cfg["orbit_turn"]
    s = _CHANNELS["curl"][2]
    e_d = (2 * mu / s ** 2) * mu          # +6.125 nats/event
    sd_d = 2 * mu / s                     # 3.5 nats
    print(f"guard case: E[d] = {e_d:+.3f} nats/event (document +6.1), "
          f"sd[d] = {sd_d:.2f} (document 3.5)")
    assert abs(e_d - 6.125) < 1e-9 and abs(sd_d - 3.5) < 1e-9
    # E[d] far above the converged band (0.798 * sd): W_plus's null is
    # true -> no consolidation fires on the orbiter kind pair.
    assert e_d > 0.798 * sd_d, "guard-case drift not above band"
    # B's margin on stream_A (l_B at z = 3.5 vs fallback 1/R_f):
    z = 2 * mu / s
    l_b = math.log(1.0 / (math.sqrt(2 * math.pi) * s)) - z ** 2 / 2.0
    m_b = l_b - math.log(1.0 / (_CHANNELS["curl"][1]
                                - _CHANNELS["curl"][0]))
    print(f"guard case: m_B = {m_b:+.2f} nats/event (document ~ -3.8)")
    assert -4.5 < m_b < -3.0, "wrong-direction margin off the document"

    # Measured curl by kind: orbiter kinds at +-0.14 exactly (truth);
    # walkers hover near 0 (shared at the walker level).
    for k in ("waltzer", "twirler"):
        m = float(np.mean(curls[k]))
        want = _KINDS[k][2]
        assert abs(m - want) < 1e-6, (k, m)
    for k in ("strider", "pacer"):
        m = float(np.mean(curls[k]))
        assert abs(m) < 0.05, (k, m)   # one cw + one ccw individual
    print("curl truth: waltzer +0.140, twirler -0.140, "
          "walker kinds balanced ~0 (individual signs +-0.30)")

    # WORKED NUMBER 3 (abstraction draft 2.3 founding grain): per
    # shared close-valued channel the H_part saving is
    # log[(0.25/sigma_f) / (1/R_f)] - log 2; the super-kind's two
    # shared channels must clear the illustrative 3-nat node price
    # (p_new = 0.05).
    total = 0.0
    for ch in ("shape", "speed"):
        lo, hi, sig = _CHANNELS[ch]
        save = math.log((0.25 / sig) / (1.0 / (hi - lo))) - math.log(2.0)
        total += save
        print(f"shared-channel saving {ch}: {save:+.2f} net nats "
              f"(document ~+1.8 at R_f/sigma_f = 50)")
        assert save > 0.0, "shared channel cannot pay the placement tax"
    price = math.log(1.0 / 0.05)
    print(f"two-channel saving {total:+.2f} vs node price {price:.2f}")
    assert total > price, "super-kind hoist unaffordable at founding grain"

    # Regime modulation (W4): walker speed distribution shifts by
    # ~4 sigma_f (base wall) during breeze; controls unmoved.
    calm = [v for r, v in speeds["walker"] if r == "calm"]
    brz = [v for r, v in speeds["walker"] if r == "breeze"]
    shift = (float(np.mean(brz)) - float(np.mean(calm))) \
        / _CHANNELS["speed"][2]
    print(f"walker speed shift in breeze: {shift:+.1f} sigma_f "
          f"(stride boost = 4 sigma_f before fence truncation)")
    assert shift > 2.0, "regime signature invisible on speed"
    for fam in ("orbiter",):
        c = [v for r, v in speeds[fam] if r == "calm"]
        b = [v for r, v in speeds[fam] if r == "breeze"]
        d = abs(float(np.mean(b)) - float(np.mean(c))) \
            / _CHANNELS["speed"][2]
        assert d < 0.5, f"control family {fam} moved {d:.2f} sigma"
    print("control families unmoved by the regime")
    print("self-test OK")
