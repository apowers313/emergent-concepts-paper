"""ObjectWorld: continuous 2D object world with 13 ground-truth kinds,
6 situation types, context-conditional dynamics, occlusion, and events.

Source: proposals/gym-objectworld.md as REVISED per the adversarial
critic's required modifications O1-O5 (proposals/critic-verdict.md 1.6):
  O1  one gym step = one snapshot; attended SET of up to m_att = 8
      objects per GymScene (no slots, no snapshot_end),
  O2  mimic kind (appearance-identical to grazer, behavior-distinct),
  O3  separability documented in the proposal; harness owes the
      appearance-only baseline,
  O4  spinner late-gated until 60% of total_ticks,
  O5  valence -1.0 on CATCH ticks (recorded in implementation-choices.md).

Implements interfaces.Gym EXACTLY. Ground truth (object_id, kind,
occlusion_level, context_label, events, lineage, true_state) lives only
in the GymScene fields that gym_api.strip_and_shuffle removes.

All constants here are WORLD parameters (physics of the toy universe),
never learner parameters (proposal Section 10). The learner receives
only the registries. ASCII only. Python 3.10, numpy only.
"""

from __future__ import annotations

import math
from typing import Optional

import numpy as np

from ..interfaces import (
    ExtractorSpec,
    FeatureMap,
    GymScene,
    ObjectObs,
    RelationObs,
    RelationSpec,
    WorldEvent,
)

# =========================================================================
# World constants (proposal Sections 1-6)
# =========================================================================

ROOM = 20.0
M_ATT = 8

# Extractor endowment (proposal Section 4): name, lo, hi, sigma_f.
# All channels are continuous with additive Gaussian noise, so every
# quantization_step is None (no Delta_f <= sigma_f waivers).
_EXTRACTORS = [
    ("pos_x", 0.0, 20.0, 0.05),
    ("pos_y", 0.0, 20.0, 0.05),
    ("size", 0.1, 5.0, 0.02),
    ("color_r", 0.0, 1.0, 0.02),
    ("color_g", 0.0, 1.0, 0.02),
    ("color_b", 0.0, 1.0, 0.02),
    ("texture", 0.0, 1.0, 0.03),
    ("lum", 0.0, 1.0, 0.02),
    ("warmth", 0.0, 1.0, 0.03),
    ("elong", 1.0, 4.0, 0.05),
    ("orient_cos", -1.0, 1.0, 0.03),
    ("orient_sin", -1.0, 1.0, 0.03),
    ("speed", 0.0, 3.0, 0.05),
    ("heading_cos", -1.0, 1.0, 0.04),
    ("heading_sin", -1.0, 1.0, 0.04),
    ("hardness", 0.0, 1.0, 0.04),
]

# Relation endowment (proposal Section 5.4).
_RELATIONS = [
    ("rel_dist", 0.0, 28.3, 0.07),
    ("rel_bearing_cos", -1.0, 1.0, 0.03),
    ("rel_bearing_sin", -1.0, 1.0, 0.03),
    ("rel_size_ratio", -3.5, 3.5, 0.05),
    ("rel_approach", -6.0, 6.0, 0.10),
]

_EXT = {name: (lo, hi, sig) for name, lo, hi, sig in _EXTRACTORS}
_REL = {name: (lo, hi, sig) for name, lo, hi, sig in _RELATIONS}

# Presence-rule thresholds (proposal Section 4).
_COLOR_VIS = 0.35
_TEXTURE_VIS = 0.5
_TEXTURE_MIN_SIZE = 0.3
_LUM_MIN = 0.15
_WARMTH_DEV = 0.2
_ELONG_MIN = 1.2
_SPEED_MIN = 3 * 0.05  # 3x pos noise floor

# Events that count as CONTACT for the hardness extractor.
_CONTACT_EVENTS = {"BOUNCE", "CATCH", "GRAZE", "CONTACT"}

# Static birth draws (proposal Section 2): kind -> (size, color(r,g,b),
# color sd, texture, elong or None (= 1.0), hardness). Mimic is
# byte-identical to grazer on every static channel (critic O2).
_GRAZER_STATIC = ((1.2, 0.15), (0.55, 0.38, 0.20), 0.04,
                  (0.45, 0.05), None, (0.40, 0.05))
_STATIC_BIRTH = {
    "boulder": ((3.2, 0.4), (0.45, 0.42, 0.40), 0.03,
                (0.75, 0.05), None, (0.95, 0.02)),
    "pebble": ((0.35, 0.08), (0.55, 0.52, 0.50), 0.04,
               (0.65, 0.06), None, (0.90, 0.03)),
    "bush": ((1.6, 0.3), (0.15, 0.65, 0.20), 0.05,
             (0.55, 0.07), None, (0.20, 0.05)),
    "grazer": _GRAZER_STATIC,
    "darter": ((0.45, 0.07), (0.25, 0.45, 0.75), 0.05,
               (0.25, 0.04), (2.2, 0.25), (0.30, 0.05)),
    "drifter": ((0.7, 0.1), (0.85, 0.80, 0.88), 0.04,
                (0.15, 0.04), None, (0.15, 0.04)),
    "chaser": ((0.9, 0.12), (0.75, 0.25, 0.20), 0.05,
               (0.35, 0.05), (1.6, 0.20), (0.45, 0.05)),
    "glower": ((0.5, 0.08), (0.90, 0.85, 0.40), 0.05,
               (0.30, 0.05), None, (0.35, 0.05)),
    "spinner": ((1.0, 0.12), (0.60, 0.60, 0.65), 0.03,
                (0.50, 0.04), (3.0, 0.30), (0.85, 0.03)),
    "egg": ((0.40, 0.05), (0.92, 0.90, 0.85), 0.02,
            (0.20, 0.03), None, (0.60, 0.05)),
    "hatchling": ((0.30, 0.04), (0.85, 0.75, 0.30), 0.05,
                  (0.40, 0.05), None, (0.30, 0.05)),
    "frostling": ((1.1, 0.2), (0.75, 0.85, 0.95), 0.03,
                  (0.10, 0.03), None, (0.55, 0.05)),
    "mimic": _GRAZER_STATIC,
}

# Situation types (proposal Section 6.1): name, light, ambient_temp,
# (wind_lo, wind_hi), base_occl, roster [(kind, min, max)].
_SITUATIONS = [
    ("rock-garden", 0.90, 0.50, (0.0, 0.0), 0.05,
     [("boulder", 2, 4), ("pebble", 3, 6), ("spinner", 0, 2)]),
    ("meadow", 0.90, 0.75, (0.0, 0.15), 0.05,
     [("bush", 2, 4), ("grazer", 2, 3), ("pebble", 0, 2),
      ("frostling", 0, 1), ("mimic", 0, 1)]),
    ("pond", 0.80, 0.50, (0.1, 0.3), 0.10,
     [("darter", 2, 4), ("drifter", 1, 3), ("chaser", 1, 2),
      ("boulder", 0, 1)]),
    ("hatchery", 0.50, 0.80, (0.0, 0.0), 0.15,
     [("egg", 2, 4), ("hatchling", 1, 3), ("glower", 1, 2),
      ("bush", 0, 1)]),
    ("storm-field", 0.60, 0.45, (0.8, 1.4), 0.20,
     [("pebble", 3, 6), ("drifter", 2, 4), ("boulder", 1, 2),
      ("grazer", 0, 1), ("mimic", 0, 1)]),
    ("night-glade", 0.15, 0.25, (0.0, 0.1), 0.25,
     [("glower", 2, 4), ("grazer", 1, 2), ("bush", 1, 3),
      ("frostling", 0, 1)]),
]

# Situation-type Markov chain (proposal Section 6.3), rows = from.
_TRANSITION = np.array([
    [0.10, 0.30, 0.20, 0.10, 0.15, 0.15],
    [0.20, 0.10, 0.25, 0.10, 0.20, 0.15],
    [0.15, 0.25, 0.10, 0.20, 0.15, 0.15],
    [0.10, 0.15, 0.25, 0.10, 0.10, 0.30],
    [0.25, 0.25, 0.15, 0.10, 0.05, 0.20],
    [0.15, 0.15, 0.10, 0.35, 0.15, 0.10],
])


def _unit(v: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    n = float(np.linalg.norm(v))
    if n < 1e-9:
        ang = rng.uniform(0.0, 2 * math.pi)
        return np.array([math.cos(ang), math.sin(ang)])
    return v / n


class _Obj:
    """One live world object. Every attribute is ground truth; the
    learner sees only what the extractors emit (proposal Section 1.1)."""

    def __init__(self) -> None:
        self.oid = ""
        self.kind = ""
        self.pos = np.zeros(2)
        self.prev_pos: Optional[np.ndarray] = None  # true pos last tick
        self.vel = np.zeros(2)
        self.size = 1.0
        self.birth_size = 1.0
        self.color = np.zeros(3)
        self.texture = 0.0
        self.hardness = 0.5
        self.elong = 1.0
        self.theta = 0.0
        self.omega = 0.0
        self.lum = 0.0
        self.temp = 0.0
        self.phase = 0.0
        self.age = 0
        self.mode = "IDLE"
        # kind extras (proposal Section 2 "other birth draws")
        self.speed_pref = 0.0
        self.sway_amp = 0.0
        self.sway_omega = 0.0
        self.accel = 0.0
        self.vmax = 0.0
        self.lum_omega = 0.0
        self.t_hatch = 0.0
        self.hatch_clock = 0
        self.melt_rate = 0.0


class ObjectWorldGym:
    """implements interfaces.Gym (arch 2.2; proposal Section 7).

    total_ticks feeds ONLY the O4 late-novelty gate: episodes starting
    at tick >= ceil(0.6 * total_ticks) may include spinners."""

    def __init__(self, total_ticks: int = 30000) -> None:
        self.total_ticks = total_ticks
        self.late_gate_tick = math.ceil(0.6 * total_ticks)
        self.rng: np.random.Generator = np.random.default_rng(0)
        self.t = 0
        self.next_id = 0
        self.objects: list[_Obj] = []
        self.situation = 0
        self.light = 1.0
        self.ambient_temp = 0.5
        self.wind_amp = 0.0
        self.wind_dir = 0.0
        self.base_occl = 0.0
        self.episode_len = 0
        self.ticks_in_episode = 0
        self.respawn_due: list[int] = []
        self.ior: dict[str, float] = {}
        self.prev_meas: dict[str, np.ndarray] = {}
        self.prev_meas_tick = -10

    # ------------------------------------------------------------ Gym API

    def extractor_registry(self) -> list[ExtractorSpec]:
        return [ExtractorSpec(name=n, lo=lo, hi=hi, sigma_f=s,
                              quantization_step=None)
                for n, lo, hi, s in _EXTRACTORS]

    def relation_registry(self) -> list[RelationSpec]:
        return [RelationSpec(name=n, lo=lo, hi=hi, sigma_f=s,
                             quantization_step=None)
                for n, lo, hi, s in _RELATIONS]

    def action_space(self) -> list[str]:
        return []  # prediction environment, no actions (IC-8)

    def reset(self, seed: int) -> GymScene:
        self.rng = np.random.default_rng(seed)
        self.t = 0
        self.next_id = 0
        self._new_episode(initial=True)
        events = [WorldEvent(name="SCENE_CUT")]
        return self._observe(events, {})

    def step(self, action: Optional[str]) -> GymScene:
        self.t += 1
        self.ticks_in_episode += 1
        if self.ticks_in_episode >= self.episode_len:
            self._new_episode(initial=False)
            events: list[WorldEvent] = [WorldEvent(name="SCENE_CUT")]
            lineage: dict[str, str] = {}
        else:
            events, lineage = self._advance()
        return self._observe(events, lineage)

    # ------------------------------------------------------ episode setup

    def _new_episode(self, initial: bool) -> None:
        rng = self.rng
        if initial:
            self.situation = int(rng.integers(6))
        else:
            self.situation = int(rng.choice(6, p=_TRANSITION[self.situation]))
        name, light, temp, wind, occl, roster = _SITUATIONS[self.situation]
        self.light = light
        self.ambient_temp = temp
        self.wind_amp = (0.0 if wind[1] <= 0.0
                         else float(rng.uniform(wind[0], wind[1])))
        self.wind_dir = float(rng.uniform(0.0, 2 * math.pi))
        self.base_occl = occl
        self.episode_len = int(rng.integers(60, 161))
        self.ticks_in_episode = 0
        self.respawn_due = []
        self.ior = {}
        self.prev_meas = {}
        self.prev_meas_tick = -10

        self.objects = []
        for kind, lo, hi in roster:
            if kind == "spinner" and self.t < self.late_gate_tick:
                continue  # O4 late-novelty gate
            for _ in range(int(rng.integers(lo, hi + 1))):
                self.objects.append(self._birth(kind, self._free_pos()))

    def _free_pos(self) -> np.ndarray:
        """Uniform position at min pairwise distance 1.0 (rejection)."""
        for _ in range(200):
            p = self.rng.uniform(0.5, ROOM - 0.5, 2)
            if all(np.linalg.norm(p - o.pos) >= 1.0 for o in self.objects):
                return p
        return self.rng.uniform(0.5, ROOM - 0.5, 2)  # crowded fallback

    def _birth(self, kind: str, pos: np.ndarray) -> _Obj:
        rng = self.rng
        size_d, color_mu, csd, tex_d, elong_d, hard_d = _STATIC_BIRTH[kind]

        def nc(mu: float, sd: float, lo: float, hi: float) -> float:
            return float(np.clip(rng.normal(mu, sd), lo, hi))

        o = _Obj()
        o.oid = "obj_%06d" % self.next_id
        self.next_id += 1
        o.kind = kind
        o.pos = np.array(pos, dtype=float)
        o.size = nc(size_d[0], size_d[1], 0.1, 5.0)
        o.birth_size = o.size
        o.color = np.array([nc(color_mu[k], csd, 0.0, 1.0) for k in range(3)])
        o.texture = nc(tex_d[0], tex_d[1], 0.0, 1.0)
        o.hardness = nc(hard_d[0], hard_d[1], 0.0, 1.0)
        o.elong = 1.0 if elong_d is None else nc(elong_d[0], elong_d[1],
                                                 1.0, 4.0)
        o.theta = float(rng.uniform(0.0, 2 * math.pi))
        o.temp = self.ambient_temp  # kinds 0-8 + mimic (warmth silent)

        if kind == "darter":
            o.speed_pref = max(0.3, float(rng.normal(1.6, 0.2)))
            heading = _unit(np.zeros(2), rng)  # random direction
            o.vel = o.speed_pref * heading
            o.theta = math.atan2(heading[1], heading[0])
        elif kind == "drifter":
            o.sway_amp = max(0.0, float(rng.normal(0.15, 0.03)))
            o.sway_omega = max(0.01, float(rng.normal(0.20, 0.03)))
            o.phase = float(rng.uniform(0.0, 2 * math.pi))
        elif kind == "chaser":
            o.accel = max(0.01, float(rng.normal(0.12, 0.02)))
            o.vmax = max(0.5, float(rng.normal(1.9, 0.15)))
        elif kind == "glower":
            o.lum_omega = max(0.05, float(rng.normal(0.35, 0.05)))
            o.phase = float(rng.uniform(0.0, 2 * math.pi))
            o.lum = 0.5 + 0.45 * math.sin(o.lum_omega * self.t + o.phase)
        elif kind == "spinner":
            mag = max(0.05, float(rng.normal(0.25, 0.04)))
            o.omega = mag if rng.uniform() < 0.5 else -mag
        elif kind == "egg":
            o.temp = 0.75
            o.t_hatch = max(30.0, float(rng.normal(90.0, 15.0)))
        elif kind == "hatchling":
            o.temp = 0.70
        elif kind == "frostling":
            o.temp = 0.05
            o.lum = 0.55
            o.melt_rate = max(1e-4, float(rng.normal(0.006, 0.001)))
        return o

    # ------------------------------------------------------ tick dynamics

    def _advance(self) -> tuple[list[WorldEvent], dict[str, str]]:
        """Proposal Section 3 order: wind, per-kind dynamics,
        interactions, births/deaths, wall clamp, age."""
        rng = self.rng
        events: list[WorldEvent] = []
        lineage: dict[str, str] = {}

        # Freeze start-of-tick positions: all cross-object queries use
        # prev_pos so update order cannot matter.
        for o in self.objects:
            o.prev_pos = o.pos.copy()

        # 1. wind
        self.wind_dir += float(rng.normal(0.0, 0.05))
        wind = self.wind_amp * np.array([math.cos(self.wind_dir),
                                         math.sin(self.wind_dir)])

        by_kind: dict[str, list[_Obj]] = {}
        for o in self.objects:
            by_kind.setdefault(o.kind, []).append(o)

        def nearest(o: _Obj, kind: str) -> tuple[Optional[_Obj], float]:
            best, best_d = None, float("inf")
            for other in by_kind.get(kind, []):
                if other is o:
                    continue
                d = float(np.linalg.norm(other.prev_pos - o.prev_pos))
                if d < best_d:
                    best, best_d = other, d
            return best, best_d

        # 2. per-object dynamics by kind
        for o in self.objects:
            k = o.kind
            if k == "boulder":
                pass  # nothing ever changes (persistence ground truth)
            elif k == "pebble":
                step = 0.6 * wind / max(o.size, 0.2)
                if float(np.linalg.norm(step)) > 1e-9:
                    new = o.pos + step
                    blocked = None
                    for b in by_kind.get("boulder", []):
                        if float(np.linalg.norm(new - b.prev_pos)) \
                                < b.size + 0.3:
                            blocked = b
                            break
                    if blocked is None:
                        o.pos = new
                    else:  # pebble stops at the boulder edge
                        events.append(WorldEvent(
                            name="CONTACT", object_ids=[o.oid, blocked.oid]))
            elif k == "bush":
                o.size += 0.010 * o.size * (1.0 - o.size / 2.6)
                for g in by_kind.get("grazer", []):
                    if float(np.linalg.norm(g.prev_pos - o.prev_pos)) <= 1.5:
                        o.size = max(0.4, o.size - 0.02)
                        g.size = min(g.birth_size + 0.15, g.size + 0.002)
                        events.append(WorldEvent(
                            name="GRAZE", object_ids=[g.oid, o.oid]))
            elif k == "grazer":
                chaser, cd = nearest(o, "chaser")
                bush, bd = nearest(o, "bush")
                if chaser is not None and cd < 3.0:
                    o.mode = "FLEE"
                    o.vel = 1.1 * _unit(o.prev_pos - chaser.prev_pos, rng)
                elif bush is not None and bd < 6.0:
                    o.mode = "SEEK"
                    o.vel = 0.45 * _unit(bush.prev_pos - o.prev_pos, rng)
                else:
                    o.mode = "WANDER"
                    o.vel = 0.85 * o.vel + rng.normal(0.0, 0.12, 2)
                    sp = float(np.linalg.norm(o.vel))
                    if sp > 0.5:
                        o.vel *= 0.5 / sp
                o.pos = o.pos + o.vel
            elif k == "mimic":  # the anti-grazer (critic O2)
                chaser, cd = nearest(o, "chaser")
                bush, bd = nearest(o, "bush")
                if chaser is not None and cd < 3.0:
                    o.mode = "FREEZE"
                    o.vel = np.zeros(2)
                elif bush is not None and bd < 6.0:
                    o.mode = "AVOID"
                    o.vel = 0.45 * _unit(o.prev_pos - bush.prev_pos, rng)
                else:
                    o.mode = "WANDER"  # grazer's exact OU parameters
                    o.vel = 0.85 * o.vel + rng.normal(0.0, 0.12, 2)
                    sp = float(np.linalg.norm(o.vel))
                    if sp > 0.5:
                        o.vel *= 0.5 / sp
                o.pos = o.pos + o.vel
            elif k == "darter":
                chaser, cd = nearest(o, "chaser")
                if chaser is not None and cd < 2.5:
                    o.mode = "FLEE"
                    heading = _unit(o.prev_pos - chaser.prev_pos, rng)
                    o.vel = 1.25 * o.speed_pref * heading
                else:
                    o.mode = "BALLISTIC"
                    if float(rng.uniform()) < 0.02:
                        events.append(WorldEvent(name="REDART",
                                                 object_ids=[o.oid]))
                        heading = _unit(np.zeros(2), rng)
                    else:
                        heading = _unit(o.vel, rng)
                    o.vel = o.speed_pref * heading
                new = o.pos + o.vel
                bounced = False
                for ax in range(2):
                    if new[ax] < 0.0:
                        new[ax] = -new[ax]
                        o.vel[ax] = -o.vel[ax]
                        bounced = True
                    elif new[ax] > ROOM:
                        new[ax] = 2 * ROOM - new[ax]
                        o.vel[ax] = -o.vel[ax]
                        bounced = True
                if bounced:
                    events.append(WorldEvent(name="BOUNCE",
                                             object_ids=[o.oid]))
                o.pos = new
                o.theta = math.atan2(o.vel[1], o.vel[0])
            elif k == "drifter":
                sway = o.sway_amp * np.array([
                    math.sin(o.sway_omega * self.t + o.phase),
                    math.cos(o.sway_omega * self.t + o.phase)])
                o.pos = o.pos + 0.5 * wind + sway
            elif k == "chaser":
                target, _ = nearest(o, "darter")
                if target is not None:
                    o.vel = o.vel + o.accel * _unit(
                        target.prev_pos - o.prev_pos, rng)
                sp = float(np.linalg.norm(o.vel))
                if sp > o.vmax:
                    o.vel *= o.vmax / sp
                o.pos = o.pos + o.vel
                if sp > 1e-9:
                    o.theta = math.atan2(o.vel[1], o.vel[0])
            elif k == "glower":
                o.pos = o.pos + rng.normal(0.0, 0.02, 2)
                o.lum = 0.5 + 0.45 * math.sin(
                    o.lum_omega * self.t + o.phase)
            elif k == "spinner":
                o.theta = (o.theta + o.omega) % (2 * math.pi)
            elif k == "egg":
                if self.ambient_temp >= 0.6:
                    o.temp = min(0.9, o.temp + 0.001)
                    o.hatch_clock += 1  # clock pauses in cold rooms
            elif k == "hatchling":
                o.vel = 0.6 * o.vel + rng.normal(0.0, 0.20, 2)
                sp = float(np.linalg.norm(o.vel))
                if sp > 0.35:
                    o.vel *= 0.35 / sp
                o.pos = o.pos + o.vel
                o.size = min(0.9, o.size + 0.004)
            elif k == "frostling":
                if self.ambient_temp >= 0.6:
                    o.size -= o.melt_rate  # death handled below

        # 3. interactions: CATCH (chaser-darter, post-move positions)
        for c in by_kind.get("chaser", []):
            best, best_d = None, float("inf")
            for d in by_kind.get("darter", []):
                if d not in self.objects:
                    continue  # already caught this tick
                dist = float(np.linalg.norm(c.pos - d.pos))
                if dist < best_d:
                    best, best_d = d, dist
            if best is not None and best_d < 0.5:
                events.append(WorldEvent(name="CATCH",
                                         object_ids=[c.oid, best.oid]))
                self.objects.remove(best)
                self.respawn_due.append(self.t + 5)
                c.vel = 0.2 * c.vel  # satiation pause

        # 4. births/deaths: hatch, melt-away, respawn
        for o in list(self.objects):
            if o.kind == "egg" and o.hatch_clock >= o.t_hatch:
                child = self._birth("hatchling", o.pos.copy())
                events.append(WorldEvent(name="HATCH",
                                         object_ids=[o.oid, child.oid]))
                lineage[o.oid] = child.oid
                self.objects.remove(o)
                self.objects.append(child)
            elif o.kind == "frostling" and o.size < 0.15:
                events.append(WorldEvent(name="MELT", object_ids=[o.oid]))
                self.objects.remove(o)
        for due in list(self.respawn_due):
            if self.t >= due:
                self.respawn_due.remove(due)
                spawn = self._birth("darter", self._wall_point())
                events.append(WorldEvent(name="SPAWN",
                                         object_ids=[spawn.oid]))
                self.objects.append(spawn)

        # 5. wall clamp
        for o in self.objects:
            o.pos = np.clip(o.pos, 0.0, ROOM)

        # 6. age
        for o in self.objects:
            o.age += 1

        return events, lineage

    def _wall_point(self) -> np.ndarray:
        """Uniform random point on the room boundary (darter respawn)."""
        side = int(self.rng.integers(4))
        u = float(self.rng.uniform(0.0, ROOM))
        return np.array([[u, 0.0], [u, ROOM], [0.0, u], [ROOM, u]][side])

    # ---------------------------------------------------- observation side

    def _occl(self, o: _Obj) -> float:
        crowd = sum(
            1 for j in self.objects
            if j is not o and j.size > o.size
            and float(np.linalg.norm(j.pos - o.pos)) < 2.0)
        return float(np.clip(self.base_occl + 0.15 * crowd, 0.0, 0.85))

    def _fully_occluded(self, o: _Obj) -> bool:
        for j in self.objects:
            if j is o or j.size < 1.5 * o.size:
                continue
            if float(np.linalg.norm(j.pos - o.pos)) < 0.8 * j.size:
                return True
        return False

    def _attend(self, event_oids: set[str]) -> list[_Obj]:
        """Top m_att objects by saliency (proposal 5.1); IOR rotates
        attention only when > 8 objects are visible."""
        rng = self.rng
        for k in list(self.ior):
            self.ior[k] *= 0.5
            if self.ior[k] < 1e-3:
                del self.ior[k]
        scored: list[tuple[float, int, _Obj]] = []
        for idx, o in enumerate(self.objects):
            if self._fully_occluded(o):
                continue
            sal = (0.6 * float(np.linalg.norm(o.vel))
                   + 1.2 * o.lum
                   + 0.25 * o.size / 3.0
                   + (2.0 if (o.age < 3 or self.ticks_in_episode < 3)
                      else 0.0)
                   + (1.5 if o.oid in event_oids else 0.0)
                   + 0.3 * float(rng.uniform())
                   - self.ior.get(o.oid, 0.0))
            scored.append((sal, idx, o))
        scored.sort(key=lambda s: (-s[0], s[1]))
        attended = [o for _, _, o in scored[:M_ATT]]
        for o in attended:
            self.ior[o.oid] = 2.0
        return attended

    def _noisy(self, name: str, true_val: float, rel: bool = False) -> float:
        lo, hi, sig = (_REL if rel else _EXT)[name]
        return float(np.clip(true_val + self.rng.normal(0.0, sig), lo, hi))

    def _emit_features(
        self, o: _Obj, occl: float, contact_oids: set[str]
    ) -> tuple[FeatureMap, bool]:
        """Presence rules + per-channel dropout (proposal Sections 4,
        5.3). Returns (features, pos_measured)."""
        rng = self.rng
        feats: FeatureMap = {}
        vis = self.light * (1.0 - occl)

        def dropped(p: float) -> bool:
            return float(rng.uniform()) < p

        # position pair: one joint dropout draw at prob 0.2 * occl
        pos_measured = not dropped(0.2 * occl)
        if pos_measured:
            feats["pos_x"] = (True, self._noisy("pos_x", float(o.pos[0])))
            feats["pos_y"] = (True, self._noisy("pos_y", float(o.pos[1])))

        if not dropped(occl):
            feats["size"] = (True, self._noisy("size", o.size))
        if vis >= _COLOR_VIS:
            for ch, name in enumerate(("color_r", "color_g", "color_b")):
                if not dropped(occl):
                    feats[name] = (True, self._noisy(name,
                                                     float(o.color[ch])))
        if vis >= _TEXTURE_VIS and o.size >= _TEXTURE_MIN_SIZE \
                and not dropped(occl):
            feats["texture"] = (True, self._noisy("texture", o.texture))
        if o.lum >= _LUM_MIN and not dropped(occl):
            feats["lum"] = (True, self._noisy("lum", o.lum))
        if abs(o.temp - self.ambient_temp) >= _WARMTH_DEV \
                and not dropped(occl):
            feats["warmth"] = (True, self._noisy("warmth", o.temp))
        if o.elong >= _ELONG_MIN and not dropped(occl):
            feats["elong"] = (True, self._noisy("elong", o.elong))
            # orientation present iff elong present (proposal Section 4)
            if not dropped(occl):
                feats["orient_cos"] = (True, self._noisy(
                    "orient_cos", math.cos(o.theta)))
            if not dropped(occl):
                feats["orient_sin"] = (True, self._noisy(
                    "orient_sin", math.sin(o.theta)))

        # speed/heading: 1-tick measured-position buffer (proposal 4)
        if pos_measured and self.prev_meas_tick == self.t - 1 \
                and o.oid in self.prev_meas:
            disp = o.pos - self.prev_meas[o.oid]
            speed = float(np.linalg.norm(disp))
            if speed >= _SPEED_MIN and not dropped(occl):
                feats["speed"] = (True, self._noisy("speed", speed))
                hdg = disp / speed
                if not dropped(occl):
                    feats["heading_cos"] = (True, self._noisy(
                        "heading_cos", float(hdg[0])))
                if not dropped(occl):
                    feats["heading_sin"] = (True, self._noisy(
                        "heading_sin", float(hdg[1])))

        if o.oid in contact_oids and not dropped(occl):
            feats["hardness"] = (True, self._noisy("hardness", o.hardness))

        return feats, pos_measured

    def _true_state(self) -> dict[str, dict[str, float]]:
        """Noiseless true values for ALL live objects (I2)."""
        out: dict[str, dict[str, float]] = {}
        for o in self.objects:
            d = {
                "pos_x": float(o.pos[0]),
                "pos_y": float(o.pos[1]),
                "size": o.size,
                "color_r": float(o.color[0]),
                "color_g": float(o.color[1]),
                "color_b": float(o.color[2]),
                "texture": o.texture,
                "lum": o.lum,
                "warmth": o.temp,
                "elong": o.elong,
                "orient_cos": math.cos(o.theta),
                "orient_sin": math.sin(o.theta),
                "hardness": o.hardness,
            }
            if o.prev_pos is not None:
                disp = o.pos - o.prev_pos
                speed = float(np.linalg.norm(disp))
                d["speed"] = speed
                if speed > 1e-9:
                    d["heading_cos"] = float(disp[0] / speed)
                    d["heading_sin"] = float(disp[1] / speed)
            out[o.oid] = d
        return out

    def _observe(self, events: list[WorldEvent],
                 lineage: dict[str, str]) -> GymScene:
        event_oids: set[str] = set()
        contact_oids: set[str] = set()
        catch = False
        for e in events:
            event_oids.update(e.object_ids)
            if e.name in _CONTACT_EVENTS:
                contact_oids.update(e.object_ids)
            if e.name == "CATCH":
                catch = True

        attended = self._attend(event_oids)

        # BUG-7 ruling (round 3, OW-11): attention does not attend
        # evidence-free stimuli. A selected object whose dropout draws
        # leave ZERO present features is filtered out of the emitted
        # attended set here, before GymScene emission. It stays in the
        # world and in true_state; its IOR charge stands (the saliency
        # selection and the m_att = 8 budget are unchanged), so the
        # emitted set may hold fewer than m_att tokens.
        obj_obs: list[ObjectObs] = []
        emitted: list[_Obj] = []
        measured: dict[str, np.ndarray] = {}
        for o in attended:
            occl = self._occl(o)
            feats, pos_measured = self._emit_features(o, occl, contact_oids)
            if not feats:
                continue  # evidence-free view: not attended (OW-11)
            if pos_measured:
                measured[o.oid] = o.pos.copy()
            obj_obs.append(ObjectObs(object_id=o.oid, kind=o.kind,
                                     features=feats, occlusion_level=occl))
            emitted.append(o)

        # relation measurements over attended pairs (proposal 5.4);
        # indices i/j refer to the emitted (post-OW-11) token list.
        relations: list[RelationObs] = []
        prev_ok = self.prev_meas_tick == self.t - 1
        for a in range(len(emitted)):
            for b in range(a + 1, len(emitted)):
                oa, ob = emitted[a], emitted[b]
                dvec = ob.pos - oa.pos
                dist = float(np.linalg.norm(dvec))
                relations.append(RelationObs(
                    i=a, j=b, name="rel_dist",
                    value=self._noisy("rel_dist", dist, rel=True)))
                if dist > 1e-9:
                    relations.append(RelationObs(
                        i=a, j=b, name="rel_bearing_cos",
                        value=self._noisy("rel_bearing_cos",
                                          float(dvec[0] / dist), rel=True)))
                    relations.append(RelationObs(
                        i=a, j=b, name="rel_bearing_sin",
                        value=self._noisy("rel_bearing_sin",
                                          float(dvec[1] / dist), rel=True)))
                fa = obj_obs[a].features
                fb = obj_obs[b].features
                if "size" in fa and "size" in fb:
                    relations.append(RelationObs(
                        i=a, j=b, name="rel_size_ratio",
                        value=self._noisy("rel_size_ratio",
                                          math.log(oa.size / ob.size),
                                          rel=True)))
                if prev_ok and oa.oid in self.prev_meas \
                        and ob.oid in self.prev_meas:
                    d_prev = float(np.linalg.norm(
                        self.prev_meas[ob.oid] - self.prev_meas[oa.oid]))
                    relations.append(RelationObs(
                        i=a, j=b, name="rel_approach",
                        value=self._noisy("rel_approach", dist - d_prev,
                                          rel=True)))

        self.prev_meas = measured
        self.prev_meas_tick = self.t

        return GymScene(
            tick=self.t,
            objects=obj_obs,
            relations=relations,
            context_label=_SITUATIONS[self.situation][0],
            valence=-1.0 if catch else 0.0,  # O5
            events=events,
            lineage=lineage,
            true_state=self._true_state(),
        )


def make_gym(total_ticks: int = 30000) -> ObjectWorldGym:
    """IC-22 gym-discovery factory. total_ticks drives ONLY the OW-2
    late-novelty gate (spinners appear in episodes starting at or after
    ceil(0.6 * total_ticks))."""
    return ObjectWorldGym(total_ticks=total_ticks)


if __name__ == "__main__":
    # Smoke test: 200 ticks; kind counts, context label distribution,
    # mean occlusion of attended objects, event tally.
    gym = ObjectWorldGym(total_ticks=200)
    scene = gym.reset(seed=7)
    kind_counts: dict[str, int] = {}
    ctx_counts: dict[str, int] = {}
    ev_counts: dict[str, int] = {}
    occl_sum, occl_n = 0.0, 0
    for tick in range(200):
        for ob in scene.objects:
            kind_counts[ob.kind] = kind_counts.get(ob.kind, 0) + 1
            occl_sum += ob.occlusion_level
            occl_n += 1
        ctx_counts[scene.context_label] = \
            ctx_counts.get(scene.context_label, 0) + 1
        for e in scene.events:
            ev_counts[e.name] = ev_counts.get(e.name, 0) + 1
        scene = gym.step(None)
    print("ticks: 200")
    print("attended-token kind counts:",
          dict(sorted(kind_counts.items(), key=lambda kv: -kv[1])))
    print("context label distribution:",
          dict(sorted(ctx_counts.items(), key=lambda kv: -kv[1])))
    print("mean occlusion of attended objects: %.4f"
          % (occl_sum / max(occl_n, 1)))
    print("world events:",
          dict(sorted(ev_counts.items(), key=lambda kv: -kv[1])))
