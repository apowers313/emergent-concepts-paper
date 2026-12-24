"""GridCreatures: a discrete-grid creature ecology gym (arch 2.2-2.3).

Implements the Gym protocol of src/interfaces.py per the REVISED proposal
proposals/gym-gridcreatures.md (critic modifications G1-G7 applied):
  G1  no track ids to the learner, ever: object ids live only on the
      harness-only GymScene fields; strip_and_shuffle removes them.
  G2  lattice-quantized channels declare quantization_step waivers.
  G3  the gym defines NO verification tolerance (IC-2 is the only rule).
  G4  PHASE_TRANSITION / MIXED_ZONE marker events for context-scoring
      exclusion (harness-only, in GymScene.events).
  G5  morph-split outcome is a reported phenomenon (analysis-side; the
      gym only supplies sublabels via the object_id prefix).
  G6  rare late-arriving kind K7 Burrower, gated to 60% of target_ticks.
  G7  catch ticks carry valence = -1.0; all other ticks 0.0.

Ground truth (kind, sublabel-in-id, positions, situation label, events,
lineage, true_state) appears ONLY in GymScene's harness-only fields.
This module never imports gym_api, harness, analysis, or learner code.

Determinism: reset(seed) derives five named child generators (init,
policy, occlusion, sensor noise, saliency) so ablations perturb one
stream only. Identical seed => identical run.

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
# World constants (proposal Sections 1-3; defaults define the canonical
# benchmark, overridable via the config dict -- ablations reported as such)
# -------------------------------------------------------------------------

_DEFAULTS: dict = {
    "grid_size": 24,
    "day_len": 100,           # DAY ticks per period, L = 0.80
    "dusk_len": 12,           # linear ramp 0.80 -> 0.20
    "night_len": 36,          # L = 0.20
    "dawn_len": 12,           # linear ramp 0.20 -> 0.80
    "n_fuzzit_light": 3,
    "n_fuzzit_dark": 3,
    "n_skit": 3,
    "n_snapper": 2,
    "n_grass": 10,
    "n_rock_rockfield": 6,
    "n_rock_meadow": 2,
    "rock_min_sep": 3,        # min pairwise Chebyshev distance at init
    "grass_respawn_delay": 20,
    "m_att": 5,               # within the spec m_att <= 8 bound
    "night_hue_p_occ": 0.50,  # proposal 3.1 note (*)
    "night_hue_noise": 0.04,
    "target_ticks": 30000,    # sets the K7 arrival gate (G6)
    "burrower_arrival_frac": 0.6,
    "catch_valence": -1.0,    # G7: modest observer stakes on predation
}

# Per-token channels: (lo, hi, sensor noise sd, p_occ, quantization_step)
# quantization_step per G2/I5: None = compliant with Delta_f <= sigma_f.
_CHANNELS: dict[str, tuple[float, float, float, float, Optional[float]]] = {
    "hue":     (0.0, 1.0, 0.02, 0.10, None),
    "size":    (0.0, 1.0, 0.02, 0.10, None),
    "elong":   (0.0, 1.0, 0.03, 0.10, None),
    "texture": (0.0, 1.0, 0.03, 0.10, None),
    "limbs":   (0.0, 8.0, 0.15, 0.10, 2.0),
    "light":   (0.0, 1.0, 0.02, 0.00, None),
    "tint":    (0.0, 1.0, 0.02, 0.05, 0.5),
    "speed":   (0.0, 1.5, 0.05, 0.00, 1.0),
}
_CHANNEL_ORDER = ["hue", "size", "elong", "texture", "limbs", "light",
                  "tint", "speed"]

# Relation channels: (lo, hi, noise sd, p_occ, quantization_step).
# ddist's presence is conditional (both attended last tick), no occlusion.
_RELATIONS: dict[str, tuple[float, float, float, float, Optional[float]]] = {
    "dist":   (0.0, 33.0, 0.30, 0.05, 1.0),
    "head_x": (-1.0, 1.0, 0.05, 0.05, 0.71),
    "head_y": (-1.0, 1.0, 0.05, 0.05, 0.71),
    "ddist":  (-3.0, 3.0, 0.20, 0.00, 1.0),
}

# Kind trait distributions (proposal 3.2): {channel: (mean, sd)}, limbs
# is a kind constant. Sublabels are keys; kind labels collapse the morphs.
_TRAITS: dict[str, dict] = {
    "fuzzit-light": {"hue": (0.42, 0.015), "size": (0.35, 0.020),
                     "elong": (0.20, 0.020), "texture": (0.15, 0.020),
                     "limbs": 4.0},
    "fuzzit-dark":  {"hue": (0.58, 0.015), "size": (0.35, 0.020),
                     "elong": (0.20, 0.020), "texture": (0.15, 0.020),
                     "limbs": 4.0},
    "skit":         {"hue": (0.43, 0.020), "size": (0.34, 0.020),
                     "elong": (0.21, 0.020), "texture": (0.16, 0.020),
                     "limbs": 4.0},
    "snapper":      {"hue": (0.05, 0.015), "size": (0.48, 0.020),
                     "elong": (0.30, 0.020), "texture": (0.20, 0.020),
                     "limbs": 4.0},
    "warden":       {"hue": (0.72, 0.010), "size": (0.60, 0.015),
                     "elong": (0.80, 0.020), "texture": (0.10, 0.015),
                     "limbs": 2.0},
    "grass":        {"hue": (0.30, 0.020), "size": (0.10, 0.015),
                     "elong": (0.35, 0.030), "texture": (0.50, 0.030),
                     "limbs": 0.0},
    "rock":         {"hue": (0.85, 0.020), "size": (0.50, 0.080),
                     "elong": (0.30, 0.050), "texture": (0.70, 0.060),
                     "limbs": 0.0},
    "burrower":     {"hue": (0.95, 0.015), "size": (0.25, 0.020),
                     "elong": (0.50, 0.020), "texture": (0.85, 0.030),
                     "limbs": 6.0},
}

_KIND_OF = {s: ("fuzzit" if s.startswith("fuzzit") else s)
            for s in _TRAITS}
_CREATURE_KINDS = ("fuzzit", "skit", "snapper", "warden", "burrower")

_DIRS8 = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
          (0, 1), (1, -1), (1, 0), (1, 1)]


class _Obj:
    """One live world object (harness-internal; never leaves the gym)."""

    __slots__ = ("oid", "kind", "sublabel", "x", "y", "traits",
                 "prev_x", "prev_y", "spawn_tick")

    def __init__(self, oid: str, sublabel: str, x: int, y: int,
                 traits: dict, spawn_tick: int) -> None:
        self.oid = oid
        self.kind = _KIND_OF[sublabel]
        self.sublabel = sublabel
        self.x = x
        self.y = y
        self.traits = traits           # hue/size/elong/texture/limbs
        self.prev_x: Optional[int] = None   # position at previous tick
        self.prev_y: Optional[int] = None
        self.spawn_tick = spawn_tick


class GridCreaturesGym:
    """Implements the Gym protocol (interfaces.py Section 3)."""

    def __init__(self, config: Optional[dict] = None) -> None:
        self.cfg = dict(_DEFAULTS)
        if config:
            self.cfg.update(config)
        g = self.cfg["grid_size"]
        self._grid = g
        self._meadow_max_x = g // 2 - 1            # x <= 11 is MEADOW
        self._period = (self.cfg["day_len"] + self.cfg["dusk_len"]
                        + self.cfg["night_len"] + self.cfg["dawn_len"])
        lo, hi = 2, g - 3                          # warden ring bounds
        ring: list[tuple[int, int]] = []
        ring += [(x, lo) for x in range(lo, hi + 1)]        # along y=2, +x
        ring += [(hi, y) for y in range(lo + 1, hi + 1)]    # along x=21, +y
        ring += [(x, hi) for x in range(hi - 1, lo - 1, -1)]  # y=21, -x
        ring += [(lo, y) for y in range(hi - 1, lo, -1)]    # x=2, -y
        self._ring = ring
        self._ring_set = set(ring)
        self._tick = -1                            # reset() sets 0

    # -- registries (spec E1 innate endowment; G2 waivers) ---------------

    def extractor_registry(self) -> list[ExtractorSpec]:
        # regime_modulated (W3R-FILL-5): exactly the channel set this
        # gym's W4 sidecar publishes in channel_modulation_sigma --
        # light is the day/night-modulated channel (sidecars._regime).
        return [ExtractorSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                              quantization_step=c[4],
                              regime_modulated=(n == "light"))
                for n, c in _CHANNELS.items()]

    def relation_registry(self) -> list[RelationSpec]:
        return [RelationSpec(name=n, lo=c[0], hi=c[1], sigma_f=c[2],
                             quantization_step=c[4])
                for n, c in _RELATIONS.items()]

    def action_space(self) -> list[str]:
        return []                                  # passive observer

    # -- lifecycle -------------------------------------------------------

    def reset(self, seed: int) -> GymScene:
        # Named child streams: one seed, five independent generators.
        self._rng_init = np.random.default_rng([seed, 0])   # world + traits
        self._rng_policy = np.random.default_rng([seed, 1])  # movement
        self._rng_occ = np.random.default_rng([seed, 2])    # occlusion
        self._rng_noise = np.random.default_rng([seed, 3])  # sensor noise
        self._rng_sal = np.random.default_rng([seed, 4])    # saliency

        self._tick = 0
        self._objs: dict[str, _Obj] = {}
        self._occ: dict[tuple[int, int], str] = {}
        self._id_counters: dict[str, int] = {}
        self._grass_due: list[int] = []
        self._warden_idx = 0
        g = self._grid
        self._centroid = ((g - 1) / 2.0, (g - 1) / 2.0)
        self._att_history: list[set] = []          # last 3 attended sets
        self._attended_prev: dict[str, tuple[int, int]] = {}
        self._burrower_spawned = False
        self._burrower_arrival_tick = int(
            self.cfg["burrower_arrival_frac"] * self.cfg["target_ticks"])

        # World init: warden first (ring start), then static objects off
        # the patrol ring (so the determinism-ceiling purpose survives),
        # then creatures.
        self._place(self._spawn("warden"), self._ring[0])
        self._init_rocks()
        for _ in range(self.cfg["n_grass"]):
            o = self._spawn("grass")
            self._place(o, self._rand_empty(self._rng_init, zone="meadow",
                                            avoid_ring=True))
        for sub, n in (("fuzzit-light", self.cfg["n_fuzzit_light"]),
                       ("fuzzit-dark", self.cfg["n_fuzzit_dark"])):
            for _ in range(n):
                o = self._spawn(sub)
                self._place(o, self._rand_empty(self._rng_init,
                                                zone="meadow"))
        for sub, n in (("skit", self.cfg["n_skit"]),
                       ("snapper", self.cfg["n_snapper"])):
            for _ in range(n):
                o = self._spawn(sub)
                self._place(o, self._rand_empty(self._rng_init))

        return self._observe(events=[], lineage={}, caught=False)

    def step(self, action: Optional[str]) -> GymScene:
        if self._tick < 0:
            raise RuntimeError("call reset(seed) before step()")
        del action                                 # passive observer
        self._tick += 1
        events: list[WorldEvent] = []
        lineage: dict[str, str] = {}
        self._event_oids: set[str] = set()

        # Record previous-tick positions for all objects that existed.
        for o in self._objs.values():
            o.prev_x, o.prev_y = o.x, o.y

        self._process_spawns(events)
        caught = self._move_creatures(events, lineage)
        return self._observe(events, lineage, caught)

    # -- spawning --------------------------------------------------------

    def _spawn(self, sublabel: str, traits: Optional[dict] = None) -> _Obj:
        n = self._id_counters.get(sublabel, 0)
        self._id_counters[sublabel] = n + 1
        if traits is None:
            traits = self._sample_traits(sublabel)
        return _Obj(f"{sublabel}#{n}", sublabel, 0, 0, traits, self._tick)

    def _sample_traits(self, sublabel: str) -> dict:
        spec = _TRAITS[sublabel]
        traits = {}
        for ch in ("hue", "size", "elong", "texture"):
            mean, sd = spec[ch]
            lo, hi = _CHANNELS[ch][0], _CHANNELS[ch][1]
            traits[ch] = float(np.clip(self._rng_init.normal(mean, sd),
                                       lo, hi))
        traits["limbs"] = spec["limbs"]
        return traits

    def _place(self, obj: _Obj, cell: tuple[int, int]) -> None:
        obj.x, obj.y = cell
        self._objs[obj.oid] = obj
        self._occ[cell] = obj.oid

    def _init_rocks(self) -> None:
        placed: list[tuple[int, int]] = []
        sep = self.cfg["rock_min_sep"]
        for zone, n in (("rockfield", self.cfg["n_rock_rockfield"]),
                        ("meadow", self.cfg["n_rock_meadow"])):
            for _ in range(n):
                for _try in range(10000):
                    cell = self._rand_empty(self._rng_init, zone=zone,
                                            avoid_ring=True)
                    if all(max(abs(cell[0] - c[0]), abs(cell[1] - c[1]))
                           >= sep for c in placed):
                        break
                else:
                    raise RuntimeError("rock placement failed")
                placed.append(cell)
                self._place(self._spawn("rock"), cell)

    def _rand_empty(self, rng: np.random.Generator,
                    zone: Optional[str] = None,
                    avoid_ring: bool = False) -> tuple[int, int]:
        for _ in range(10000):
            x = int(rng.integers(0, self._grid))
            y = int(rng.integers(0, self._grid))
            if zone == "meadow" and x > self._meadow_max_x:
                continue
            if zone == "rockfield" and x <= self._meadow_max_x:
                continue
            if avoid_ring and (x, y) in self._ring_set:
                continue
            if (x, y) in self._occ:
                continue
            return (x, y)
        raise RuntimeError("no empty cell found")

    def _process_spawns(self, events: list[WorldEvent]) -> None:
        # Grass respawns due this tick (eaten tufts are NEW individuals:
        # fresh id, resampled traits).
        due = [t for t in self._grass_due if t <= self._tick]
        self._grass_due = [t for t in self._grass_due if t > self._tick]
        for _ in due:
            o = self._spawn("grass")
            self._place(o, self._rand_empty(self._rng_policy,
                                            zone="meadow", avoid_ring=True))
            events.append(WorldEvent(name="GRASS_SPAWN",
                                     object_ids=[o.oid]))
            self._event_oids.add(o.oid)
        # K7 Burrower arrival gate (G6).
        if (not self._burrower_spawned
                and self._tick >= self._burrower_arrival_tick):
            o = self._spawn("burrower")
            self._place(o, self._rand_empty(self._rng_policy))
            self._burrower_spawned = True
            events.append(WorldEvent(name="BURROWER_ARRIVAL",
                                     object_ids=[o.oid]))
            self._event_oids.add(o.oid)

    # -- movement (proposal Section 2; fixed kind order) ------------------

    def _light(self, tick: int) -> float:
        p = tick % self._period
        d, du = self.cfg["day_len"], self.cfg["dusk_len"]
        n, da = self.cfg["night_len"], self.cfg["dawn_len"]
        if p < d:
            return 0.80
        if p < d + du:
            return 0.80 - 0.60 * (p - d + 1) / (du + 1)
        if p < d + du + n:
            return 0.20
        return 0.20 + 0.60 * (p - (d + du + n) + 1) / (da + 1)

    def _is_transition(self, tick: int) -> bool:
        p = tick % self._period
        d, du, n = (self.cfg["day_len"], self.cfg["dusk_len"],
                    self.cfg["night_len"])
        return (d <= p < d + du) or (p >= d + du + n)

    def _clip_move(self, x: int, y: int, dx: int, dy: int
                   ) -> tuple[int, int]:
        """Off-grid moves drop the blocked axis component."""
        nx, ny = x + dx, y + dy
        if not 0 <= nx < self._grid:
            nx = x
        if not 0 <= ny < self._grid:
            ny = y
        return nx, ny

    def _try_move(self, obj: _Obj, cell: tuple[int, int]) -> None:
        """Move if the target cell is free; a blocked creature stays."""
        if cell == (obj.x, obj.y) or cell in self._occ:
            return
        del self._occ[(obj.x, obj.y)]
        self._occ[cell] = obj.oid
        obj.x, obj.y = cell

    def _greedy_step(self, obj: _Obj, tx: float, ty: float,
                     metric: str, maximize: bool = False
                     ) -> tuple[int, int]:
        """Best of the 8 clipped steps by metric distance to (tx, ty);
        ties uniform among tied steps (policy stream)."""
        best_key = None
        best: list[tuple[int, int]] = []
        for dx, dy in _DIRS8:
            nx, ny = self._clip_move(obj.x, obj.y, dx, dy)
            if metric == "cheb":
                dist = max(abs(nx - tx), abs(ny - ty))
            else:
                dist = math.hypot(nx - tx, ny - ty)
            key = -dist if maximize else dist
            if best_key is None or key < best_key - 1e-9:
                best_key, best = key, [(nx, ny)]
            elif key <= best_key + 1e-9:
                best.append((nx, ny))
        return best[int(self._rng_policy.integers(len(best)))]

    def _nearest(self, obj: _Obj, others: list[_Obj], metric: str
                 ) -> Optional[_Obj]:
        """Nearest of others; ties broken by list order (index)."""
        best, best_d = None, None
        for o in others:
            if metric == "cheb":
                d = max(abs(o.x - obj.x), abs(o.y - obj.y))
            else:
                d = math.hypot(o.x - obj.x, o.y - obj.y)
            if best_d is None or d < best_d - 1e-9:
                best, best_d = o, d
        return best

    def _kind_list(self, kind: str) -> list[_Obj]:
        return [o for o in self._objs.values() if o.kind == kind]

    def _move_creatures(self, events: list[WorldEvent],
                        lineage: dict[str, str]) -> bool:
        """Fixed kind order: Warden, Snapper, Skit, Fuzzit, Burrower.
        Returns whether any CATCH happened this tick (G7 valence)."""
        night = self._light(self._tick) < 0.5
        caught = False
        killed: set[str] = set()
        spawned_now: set[str] = set()

        # Warden: deterministic clockwise patrol, 4-neighborhood.
        for w in self._kind_list("warden"):
            nxt = self._ring[(self._warden_idx + 1) % len(self._ring)]
            if nxt not in self._occ:
                self._try_move(w, nxt)
                self._warden_idx = (self._warden_idx + 1) % len(self._ring)

        # Snapper: day dormant by rocks; night chases nearest prey.
        for s in self._kind_list("snapper"):
            rocks = self._kind_list("rock")
            if not night:
                if any(abs(r.x - s.x) + abs(r.y - s.y) == 1 for r in rocks):
                    continue                        # dormant by a rock
                tgt = self._nearest(s, rocks, "cheb")
                if tgt is not None:
                    self._try_move(s, self._greedy_step(s, tgt.x, tgt.y,
                                                        "cheb"))
                continue
            prey = [o for o in self._objs.values()
                    if o.kind in ("fuzzit", "skit") and o.oid not in killed]
            tgt = self._nearest(s, prey, "euclid")
            if tgt is None:
                continue
            cell = self._greedy_step(s, tgt.x, tgt.y, "euclid")
            victim_oid = self._occ.get(cell)
            victim = self._objs.get(victim_oid) if victim_oid else None
            if victim is not None and victim.kind == "fuzzit":
                # CATCH: prey removed, snapper takes the cell, prey
                # respawns immediately as a NEW object id with the SAME
                # individual traits (lineage recorded, harness-only).
                del self._objs[victim.oid]
                del self._occ[cell]
                killed.add(victim.oid)
                self._try_move(s, cell)
                repl = self._spawn(victim.sublabel, traits=victim.traits)
                self._place(repl, self._rand_empty(self._rng_policy,
                                                   zone="meadow"))
                spawned_now.add(repl.oid)
                lineage[victim.oid] = repl.oid
                events.append(WorldEvent(name="CATCH",
                                         object_ids=[s.oid, victim.oid]))
                events.append(WorldEvent(name="RESPAWN",
                                         object_ids=[repl.oid]))
                self._event_oids.update((s.oid, repl.oid))
                caught = True
            else:
                self._try_move(s, cell)             # blocked-by-skit stays

        # Skit: flee any creature within Chebyshev 4, else random walk.
        for k in list(self._kind_list("skit")):
            threats = [o for o in self._objs.values()
                       if o.kind in _CREATURE_KINDS and o.oid != k.oid
                       and max(abs(o.x - k.x), abs(o.y - k.y)) <= 4]
            if threats:
                tgt = self._nearest(k, threats, "euclid")
                cell = self._greedy_step(k, tgt.x, tgt.y, "euclid",
                                         maximize=True)
                self._try_move(k, cell)
            else:
                i = int(self._rng_policy.integers(9))   # {stay} + 8
                if i < 8:
                    dx, dy = _DIRS8[i]
                    self._try_move(k, self._clip_move(k.x, k.y, dx, dy))

        # Fuzzit: day graze / seek grass; night sleep. Oblivious to
        # snappers. Freshly respawned fuzzits do not act this tick.
        for f in list(self._kind_list("fuzzit")):
            if f.oid in spawned_now or f.oid in killed:
                continue
            if not night:
                grass = [o for o in self._kind_list("grass")
                         if max(abs(o.x - f.x), abs(o.y - f.y)) == 1]
                if grass:
                    tuft = self._nearest(f, grass, "cheb")
                    del self._objs[tuft.oid]
                    del self._occ[(tuft.x, tuft.y)]
                    self._grass_due.append(
                        self._tick + self.cfg["grass_respawn_delay"])
                    events.append(WorldEvent(name="EAT",
                                             object_ids=[f.oid, tuft.oid]))
                    self._event_oids.add(f.oid)
                    continue                        # eats, stays put
                if self._rng_policy.random() < 0.9:
                    all_grass = self._kind_list("grass")
                    tgt = self._nearest(f, all_grass, "cheb")
                    if tgt is not None:
                        self._try_move(f, self._greedy_step(
                            f, tgt.x, tgt.y, "cheb"))
                        continue
                dx, dy = _DIRS8[int(self._rng_policy.integers(8))]
                self._try_move(f, self._clip_move(f.x, f.y, dx, dy))
            else:
                if self._rng_policy.random() < 0.1:
                    dx, dy = _DIRS8[int(self._rng_policy.integers(8))]
                    self._try_move(f, self._clip_move(f.x, f.y, dx, dy))

        # Burrower (K7): static by day, random walk by night.
        for b in self._kind_list("burrower"):
            if b.oid in spawned_now:
                continue
            if night:
                i = int(self._rng_policy.integers(9))
                if i < 8:
                    dx, dy = _DIRS8[i]
                    self._try_move(b, self._clip_move(b.x, b.y, dx, dy))

        return caught

    # -- attention + extraction (proposal 3.1, 3.3, 3.4) ------------------

    def _observe(self, events: list[WorldEvent], lineage: dict[str, str],
                 caught: bool) -> GymScene:
        light = self._light(self._tick)
        night = light < 0.5
        event_oids = getattr(self, "_event_oids", set())

        # Saliency scores (proposal 3.4).
        scored: list[tuple[float, _Obj, float]] = []
        cx, cy = self._centroid
        for o in self._objs.values():
            if o.prev_x is None:
                v = 0.0
            else:
                v = math.hypot(o.x - o.prev_x, o.y - o.prev_y)
            ev = 1.0 if o.oid in event_oids else 0.0
            d = math.hypot(o.x - cx, o.y - cy)
            u = float(self._rng_sal.random())
            ior = 1.0 if (len(self._att_history) >= 3
                          and all(o.oid in s for s in self._att_history[-3:])
                          and v == 0.0) else 0.0
            s = 1.0 * v + 2.0 * ev + 0.8 * math.exp(-d / 6.0) + 0.3 * u \
                - 1.5 * ior
            scored.append((s, o, v))
        scored.sort(key=lambda t: -t[0])
        attended = scored[: self.cfg["m_att"]]

        self._centroid = (
            sum(o.x for _, o, _ in attended) / len(attended),
            sum(o.y for _, o, _ in attended) / len(attended),
        )
        att_set = {o.oid for _, o, _ in attended}
        self._att_history.append(att_set)
        self._att_history = self._att_history[-3:]

        # Per-token feature extraction (proposal 3.1).
        objects: list[ObjectObs] = []
        for _, o, v in attended:
            feats: dict[str, tuple[bool, Optional[float]]] = {}
            n_eligible = 0
            n_dropped = 0
            for ch in _CHANNEL_ORDER:
                lo, hi, noise, p_occ, _q = _CHANNELS[ch]
                if ch == "hue" and night:
                    p_occ = self.cfg["night_hue_p_occ"]
                    noise = self.cfg["night_hue_noise"]
                if ch == "speed":
                    if o.oid not in self._attended_prev:
                        continue                    # no correspondence
                    true = v
                elif ch == "light":
                    true = light
                elif ch == "tint":
                    true = 0.25 if o.x <= self._meadow_max_x else 0.75
                else:
                    true = o.traits[ch]
                n_eligible += 1
                if p_occ > 0.0 and self._rng_occ.random() < p_occ:
                    n_dropped += 1
                    continue
                val = float(np.clip(true + self._rng_noise.normal(0.0, noise),
                                    lo, hi))
                feats[ch] = (True, val)
            objects.append(ObjectObs(
                object_id=o.oid, kind=o.kind, features=feats,
                occlusion_level=(n_dropped / n_eligible if n_eligible
                                 else 0.0)))

        # Pairwise relations (proposal 3.3).
        relations: list[RelationObs] = []
        att_objs = [o for _, o, _ in attended]
        for i in range(len(att_objs)):
            for j in range(i + 1, len(att_objs)):
                a, b = att_objs[i], att_objs[j]
                d_now = math.hypot(b.x - a.x, b.y - a.y)
                for name in ("dist", "head_x", "head_y", "ddist"):
                    lo, hi, noise, p_occ, _q = _RELATIONS[name]
                    if name == "dist":
                        true = d_now
                    elif name in ("head_x", "head_y"):
                        if d_now <= 0.0:
                            continue               # same cell: no bearing
                        true = ((b.x - a.x) if name == "head_x"
                                else (b.y - a.y)) / d_now
                    else:                          # ddist
                        pa = self._attended_prev.get(a.oid)
                        pb = self._attended_prev.get(b.oid)
                        if pa is None or pb is None:
                            continue               # needs correspondence
                        true = d_now - math.hypot(pb[0] - pa[0],
                                                  pb[1] - pa[1])
                    if p_occ > 0.0 and self._rng_occ.random() < p_occ:
                        continue
                    val = float(np.clip(
                        true + self._rng_noise.normal(0.0, noise), lo, hi))
                    relations.append(RelationObs(i=i, j=j, name=name,
                                                 value=val))

        self._attended_prev = {o.oid: (o.x, o.y) for o in att_objs}

        # Situation label (proposal 1.3): phase x majority zone of the
        # attended set, ties by attention-centroid x.
        n_meadow = sum(1 for o in att_objs if o.x <= self._meadow_max_x)
        n_rock = len(att_objs) - n_meadow
        if n_meadow > n_rock:
            zone = "meadow"
        elif n_rock > n_meadow:
            zone = "rockfield"
        else:
            zone = ("meadow" if self._centroid[0] <= (self._grid - 1) / 2.0
                    else "rockfield")
        phase = "day" if light >= 0.5 else "night"
        context_label = f"{phase}-{zone}"

        # G4 marker events (harness-only scoring exclusions).
        if self._is_transition(self._tick):
            events = events + [WorldEvent(name="PHASE_TRANSITION")]
        if n_meadow > 0 and n_rock > 0:
            events = events + [WorldEvent(name="MIXED_ZONE")]

        # Noiseless truth for ALL live objects (I2 prediction audit).
        true_state: dict[str, dict[str, float]] = {}
        for o in self._objs.values():
            if o.prev_x is None:
                disp = 0.0
            else:
                disp = math.hypot(o.x - o.prev_x, o.y - o.prev_y)
            true_state[o.oid] = {
                "hue": o.traits["hue"], "size": o.traits["size"],
                "elong": o.traits["elong"], "texture": o.traits["texture"],
                "limbs": o.traits["limbs"], "light": light,
                "tint": 0.25 if o.x <= self._meadow_max_x else 0.75,
                "speed": disp,
            }

        return GymScene(
            tick=self._tick,
            objects=objects,
            relations=relations,
            context_label=context_label,
            valence=self.cfg["catch_valence"] if caught else 0.0,
            events=events,
            lineage=lineage,
            true_state=true_state,
        )


# -------------------------------------------------------------------------
# Smoke test: 200 ticks, species counts, situation labels, sample
# relations, event tallies, determinism check.
#   cd tmp/gym-experiment && python3 -m src.gyms.gridcreatures
# -------------------------------------------------------------------------

def make_gym(total_ticks: int = 30000) -> GridCreaturesGym:
    """IC-22 gym-discovery factory. GridCreatures has no run-length
    dependent world parameter, so total_ticks is accepted (uniform
    factory signature) and ignored."""
    return GridCreaturesGym()


def _smoke(seed: int = 7, ticks: int = 200):
    from collections import Counter
    gym = GridCreaturesGym()
    scene = gym.reset(seed)
    labels = Counter([scene.context_label])
    events = Counter()
    trace = [(scene.tick, scene.context_label, len(scene.relations))]
    for _ in range(ticks):
        scene = gym.step(None)
        assert len(scene.objects) <= gym.cfg["m_att"]
        labels[scene.context_label] += 1
        for e in scene.events:
            events[e.name] += 1
        trace.append((scene.tick, scene.context_label,
                      len(scene.relations)))
    species = Counter(o.kind for o in gym._objs.values())
    return gym, scene, labels, events, species, trace


if __name__ == "__main__":
    gym, scene, labels, events, species, trace = _smoke()

    print("== GridCreatures smoke: 200 ticks, seed 7 ==")
    print("species counts (live objects at tick 200):")
    for k in sorted(species):
        print(f"  {k:10s} {species[k]}")
    print("situation labels over 201 ticks:")
    for k in sorted(labels):
        print(f"  {k:16s} {labels[k]}")
    print("world + marker events:")
    for k in sorted(events):
        print(f"  {k:16s} {events[k]}")
    print("final scene attended kinds:",
          [o.kind for o in scene.objects])
    print("final scene sample relations (first 8 of "
          f"{len(scene.relations)}):")
    for r in scene.relations[:8]:
        print(f"  ({r.i},{r.j}) {r.name:7s} {r.value:+.3f}")
    tok = scene.objects[0]
    print("sample token features (%s, occl %.2f):"
          % (tok.kind, tok.occlusion_level))
    for name, (present, val) in tok.features.items():
        print(f"  {name:8s} present={present} value={val:.3f}")

    _, _, _, _, _, trace2 = _smoke()
    assert trace == trace2, "determinism check FAILED"
    print("determinism check: identical seed => identical 200-tick trace")
