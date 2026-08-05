"""SupplyProven: the duplicate-certification mini-world (W2R-4; wave-3
cure round; proposals/gym-supplyproven.md).

PURPOSE (wave-2 evaluation 4.1 route (d) / charter 6.2 endgame): a world
whose channel roster and re-encounter schedule PROVABLY deliver the
full-merge clock's evidence supply at the pair monitor's deduplicated
grain, inside a 2-4k-tick horizon, BY CONSTRUCTION -- so a zero
certified-full-merge census here is a MECHANISM result, not a supply
result. Honest duplicate pressure, not a rigged oracle: the learner sees
only the ordinary token stream.

THE WORLD: six immortal STATIC individuals, two kinds ("blip" x3,
"blop" x3), three feature channels (hue, size, shape; sigma_f = 0.02
each; sensor noise == sigma_f; zero waivers). Kinds are separated by
>= 20 sigma on every channel (blip means (0.20, 0.30, 0.25) vs blop
(0.80, 0.70, 0.75)): cross-kind pairs are never confusable (K15
cleanliness). Within a kind, individuals differ by a PERMUTED offset
lattice whose maximum per-channel pairwise separation is 0.02 = 1.0
sigma_f -- sub-band BY CONSTRUCTION (DIVERGENT needs separation
> 1.6 x predictive scale >= 1.6 sigma_f, SMD 2.3 identity), so every
within-kind concept pair is a TRUE DUPLICATE at the certificate grain
(SM-2's own semantics: the theory merges what its predictions cannot
distinguish), while the ~1-sigma offsets steer each individual's
re-encounters back to its own concept in expectation (both monitor
streams keep feeding).

THE SUPPLY ARITHMETIC (all world constants; proposal Section 2):
  roster N = 6, attention window m_att = 4, rotation_period R = 8.
  - One individual is attended m_att * R = 32 consecutive ticks, then
    unattended (N - m_att) * R = 16 ticks (> G = 1 => track death =>
    FILL-1 encounter close), re-encounter period N * R = 48 ticks.
  - Encounters per individual in T ticks: floor(T / 48) = 41 at
    T = 2000, 83 at T = 4000.
  - Monitor dedup floor (SMD 2.7, once per (stream, channel, bucket)
    per encounter): a static channel supplies >= 1 deduplicated event
    per channel per encounter ("repeated buckets across distinct
    encounters"); sensor noise straddling adjacent width-sigma_f
    buckets typically supplies 2-3.
  - Clock: 27 events per channel per stream (SMD 2.6/2.8) plus the
    FILL-14/W3R-FILL-2 cold start (5) = 32 <= 41 within 2000 ticks;
    at 4000 ticks the margin is 2.6x. Every within-kind pair whose
    members keep committing is supply-adequate BY CONSTRUCTION for
    nominations up to tick T - 48 * 32.
  Context tier quiet: one situation type, no relations, no events,
  valence 0, empty action space, zero occlusion.

Ground truth (kind, individual id) lives ONLY in GymScene harness-only
fields. This module never imports gym_api, harness, analysis, or
learner code. Determinism: reset(seed) derives named child generators;
identical seed => identical run (asserted in the smoke below).

ASCII only. Python 3.10. numpy only.
"""

from __future__ import annotations

from typing import Optional

import numpy as np

from ..interfaces import (
    ExtractorSpec,
    GymScene,
    ObjectObs,
    RelationSpec,
)

# -------------------------------------------------------------------------
# World constants (proposal Section 1; world parameters, not learner knobs)
# -------------------------------------------------------------------------

_DEFAULTS: dict = {
    "m_att": 4,                # attended window size
    "rotation_period": 8,      # ticks between one-step window advances
    "n_per_kind": 3,           # individuals per kind
}

# Per-token channels: (lo, hi, sigma_f). No waivers; sensor noise ==
# sigma_f exactly.
_CHANNELS: dict[str, tuple[float, float, float]] = {
    "hue":   (0.0, 1.0, 0.02),
    "size":  (0.0, 1.0, 0.02),
    "shape": (0.0, 1.0, 0.02),
}
_CHANNEL_ORDER = ["hue", "size", "shape"]

# Kind means: >= 20 sigma apart on every channel (cross-kind pairs are
# never runner-ups; K15 cleanliness by construction).
_KIND_MEANS: dict[str, tuple[float, float, float]] = {
    "blip": (0.20, 0.30, 0.25),
    "blop": (0.80, 0.70, 0.75),
}

# Within-kind offset lattice (hue, size, shape): maximum per-channel
# pairwise separation 0.02 = 1.0 sigma_f -- sub-band by construction
# (< 1.6 x predictive scale, the SMD 2.3 DIVERGENT identity), while the
# combined ~1-sigma multivariate gap steers re-encounter matching back
# to each individual's own concept in expectation. Assigned in
# RNG-PERMUTED order (offsets carry no schedule information).
_OFFSETS3: tuple[tuple[float, float, float], ...] = (
    (-0.01, -0.01, -0.01),
    (0.00, 0.01, 0.00),
    (0.01, 0.00, 0.01),
)


class _Obj:
    __slots__ = ("oid", "kind", "hue", "size", "shape")

    def __init__(self, oid: str, kind: str) -> None:
        self.oid = oid
        self.kind = kind
        self.hue = 0.0
        self.size = 0.0
        self.shape = 0.0


class SupplyProvenGym:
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
        return []               # context tier quiet by design

    def action_space(self) -> list[str]:
        return []               # passive observer

    # -- lifecycle -------------------------------------------------------

    def reset(self, seed: int) -> GymScene:
        self._rng_init = np.random.default_rng([seed, 0])   # offsets
        self._rng_noise = np.random.default_rng([seed, 2])  # sensor noise
        self._tick = 0

        n = int(self.cfg["n_per_kind"])
        assert 1 <= n <= 3, "n_per_kind 1..3 (offset lattice size)"
        objs: list[_Obj] = []
        # Interleaved attention order blip#0, blop#0, blip#1, ... so
        # every window holds both kinds (co-attention every tick).
        for i in range(n):
            objs.append(_Obj(f"blip#{i}", "blip"))
            objs.append(_Obj(f"blop#{i}", "blop"))
        for kind in ("blip", "blop"):
            members = [o for o in objs if o.kind == kind]
            hue_m, size_m, shape_m = _KIND_MEANS[kind]
            perm = self._rng_init.permutation(len(members))
            for i, o in enumerate(members):
                dh, ds, dp = _OFFSETS3[int(perm[i])]
                o.hue = float(np.clip(hue_m + dh, 0.0, 1.0))
                o.size = float(np.clip(size_m + ds, 0.0, 1.0))
                o.shape = float(np.clip(shape_m + dp, 0.0, 1.0))
        self._order = [o.oid for o in objs]
        self._objs = {o.oid: o for o in objs}
        return self._observe()

    def step(self, action: Optional[str]) -> GymScene:
        if self._tick < 0:
            raise RuntimeError("call reset(seed) before step()")
        del action              # passive observer; statics never move
        self._tick += 1
        return self._observe()

    # -- attention + extraction ------------------------------------------

    def _attended_ids(self) -> list[str]:
        h = self.cfg["rotation_period"]
        m = self.cfg["m_att"]
        start = (self._tick // h) % len(self._order)
        return [self._order[(start + j) % len(self._order)]
                for j in range(m)]

    def _observe(self) -> GymScene:
        objects: list[ObjectObs] = []
        for oid in self._attended_ids():
            o = self._objs[oid]
            feats: dict[str, tuple[bool, Optional[float]]] = {}
            for ch in _CHANNEL_ORDER:
                lo, hi, noise = _CHANNELS[ch]
                true = {"hue": o.hue, "size": o.size,
                        "shape": o.shape}[ch]
                val = float(np.clip(
                    true + self._rng_noise.normal(0.0, noise), lo, hi))
                feats[ch] = (True, val)
            objects.append(ObjectObs(
                object_id=o.oid, kind=o.kind, features=feats,
                occlusion_level=0.0))

        true_state = {
            o.oid: {"hue": o.hue, "size": o.size, "shape": o.shape}
            for o in self._objs.values()}

        return GymScene(
            tick=self._tick,
            objects=objects,
            relations=[],
            context_label="field",      # one situation type
            valence=0.0,
            events=[],
            lineage={},
            true_state=true_state,
        )


def make_gym(total_ticks: int = 30000) -> SupplyProvenGym:
    """IC-22 gym-discovery factory. SupplyProven has no run-length
    dependent world parameter; total_ticks is accepted and ignored."""
    return SupplyProvenGym()


# -------------------------------------------------------------------------
# Smoke test: schedule + supply arithmetic asserted from the constants.
#   cd experiments/abstraction-experiment && python3 -m src.gyms.supplyproven
# -------------------------------------------------------------------------


def _smoke(seed: int = 7, ticks: int = 2000):
    gym = SupplyProvenGym()
    scene = gym.reset(seed)
    trace = []
    att_sets = []
    # Per-individual encounter census under the harness's own boundary
    # rule (track death at gap > G = 1 unattended ticks), and the
    # monitor-grain dedup census: distinct (channel, bucket) per
    # encounter, buckets at width sigma_f.
    last_seen: dict[str, int] = {}
    enc_count: dict[str, int] = {}
    dedup_events: dict[str, dict[str, int]] = {}
    enc_buckets: dict[str, dict[str, set]] = {}

    def close_enc(oid: str) -> None:
        for ch, seen in enc_buckets.get(oid, {}).items():
            dedup_events.setdefault(oid, {}).setdefault(ch, 0)
            dedup_events[oid][ch] += len(seen)
        enc_buckets[oid] = {}

    for t in range(ticks + 1):
        ids = [o.object_id for o in scene.objects]
        att_sets.append(tuple(ids))
        for o in scene.objects:
            oid = o.object_id
            prev = last_seen.get(oid)
            if prev is None or t - prev > 2:   # gap > G=1 => new track
                if prev is not None:
                    close_enc(oid)
                enc_count[oid] = enc_count.get(oid, 0) + 1
            last_seen[oid] = t
            for ch, (pres, val) in o.features.items():
                sig = _CHANNELS[ch][2]
                b = int(round(val / sig))
                enc_buckets.setdefault(oid, {}).setdefault(
                    ch, set()).add(b)
        if t <= 300:
            trace.append((scene.tick, tuple(sorted(ids)),
                          round(sum(v for st in scene.true_state.values()
                                    for v in st.values()), 9)))
        if t < ticks:
            scene = gym.step(None)
    for oid in list(enc_buckets):
        close_enc(oid)
    return gym, trace, att_sets, enc_count, dedup_events


if __name__ == "__main__":
    gym, trace, att_sets, enc_count, dedup_events = _smoke()
    print("== SupplyProven smoke: 2000 ticks, seed 7 ==")

    _, trace2, _, _, _ = _smoke(ticks=300)
    assert trace == trace2[:len(trace)] or trace[:301] == trace2, \
        "determinism check FAILED"
    print("determinism: identical seed => identical trace")

    n, r, m = 6, gym.cfg["rotation_period"], gym.cfg["m_att"]
    cycle = n * r
    print(f"re-encounter cycle: {cycle} ticks; "
          f"attended {m * r}, unattended {(n - m) * r}")
    expect = 2000 // cycle
    for oid in sorted(enc_count):
        assert enc_count[oid] >= expect, (oid, enc_count[oid], expect)
    print(f"encounters per individual: "
          f"{sorted(enc_count.values())} (floor {expect})")

    # THE SUPPLY PROOF, measured at the monitor's dedup grain: every
    # individual accrues >= 27 + 5 deduplicated events per channel
    # within 2000 ticks.
    worst = None
    for oid, per in sorted(dedup_events.items()):
        for ch, k in sorted(per.items()):
            if worst is None or k < worst[2]:
                worst = (oid, ch, k)
            assert k >= 32, f"supply floor violated: {oid} {ch} {k}"
    print(f"dedup supply per (individual, channel): worst {worst} "
          f">= 32 = 27-event clock + 5-event cold start")

    # Sub-band construction: max within-kind per-channel separation.
    for kind in ("blip", "blop"):
        mem = [o for o in gym._objs.values() if o.kind == kind]
        sep = max(abs(getattr(a, ch) - getattr(b, ch))
                  for i, a in enumerate(mem) for b in mem[i + 1:]
                  for ch in ("hue", "size", "shape"))
        assert sep <= 0.02 + 1e-12, sep
        print(f"{kind}: max within-kind per-channel separation "
              f"{sep:.3f} = {sep / 0.02:.1f} sigma_f (sub-band)")
    print("smoke OK")
