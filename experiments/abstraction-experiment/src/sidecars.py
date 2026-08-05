"""sidecars: harness-side ground-truth sidecar writers (KPI charter
Section 7 items W1, W2(a/b), W3, W4, W8; interfaces.py Section 23; arch
Section 1 IMPL-5; REM-6 instrument fix, audits/wave1-evaluation.md).

PURE LOGGING, by construction: this module reads GymScene ground truth,
the shuffled TokenTruth records, and the gyms' generative constant
tables; it consumes NO RNG, calls no gym method with side effects, and
never touches the learner. A run with sidecars enabled is byte-identical
on events.jsonl / truth.jsonl / ontology.json to one without (the W10
pure-logging discipline; twin proof recorded in the integration log).

Files written into the run dir (arch Section 1 layout):
  hierarchy_truth.json   -- W2: the world's true level structure with
                            per-level channel templates, derived from
                            the generative trait specs (once per run).
  truth_sidecar.jsonl    -- W1: per-tick situation type + instance,
                            regime class, tenure/encounter boundary
                            marks, world-novelty log with NOVELTY CLASS
                            (charter F-3), per-token kind lineage.
  regime.jsonl           -- W4: per-tick regime class, schedule params,
                            per-channel modulation magnitudes in noise
                            units, visibility class (FILL-9 scoping),
                            control kinds, wall variant.
  duplicates.jsonl       -- W3: typed log of duplicate-creating events.
  pair_oracle.json       -- W8 (REM-6; ledger REM6-FILL-1): per-object
                            generative channel laws, group chains,
                            lineage roots, divergent-vs-kind sets and
                            vacuousness flags; pair verdicts are the
                            pure functions in this module over the
                            file (K12/K15/K16/K17 ground truth).

DERIVATION CONVENTIONS (modification-ledger FILL-10; all derived from
generative state, no tuned constants):
  - NOVELTY CLASS of a newly live object id: "duplicate-respawn" if it
    arrives through a kind-preserving lineage entry (GC catch-respawn,
    ThreeTier molt: same traits, new id); else "new-kind" if its KIND
    has never been live before this run; else
    "new-individual-of-known-kind" (GC grass respawns: fresh traits).
  - SITUATION INSTANCE id = "<type>#<spell>": spell = how many
    completed spells of that situation TYPE preceded this one (the
    generative schedule's own recurrence structure; a new spell starts
    exactly when the per-tick situation type changes).
  - TENURE BOUNDARY = the tick the generative situation type changes;
    ENCOUNTER ENDS = ids that stopped being attended this tick or
    ceased to exist (the world-side supply proxies the G7
    evidence-supply audit reads; the learner-side FILL-1 boundary is
    the theory's own).
  - SEPARATIONS IN NOISE UNITS (W2 templates): |mean_a - mean_b| /
    sqrt(sigma_f^2 + jitter_a^2/2 + jitter_b^2/2) -- the per-
    observation discriminability of the two members' generative laws
    under the declared sensor noise; jitter is each member's generative
    per-tick sd on that channel (0 for exact constants).
  - SCHEDULED RE-ENCOUNTER records (W3) are emitted for the rotation-
    scheduled worlds (mule*, threetier*): an id re-enters the attended
    set after an absence of >= 2 ticks (rotation absences span hundreds
    of ticks; the guard only skips same-tick artifacts).

ASCII only. Python 3.10. numpy-free (pure bookkeeping).
"""

from __future__ import annotations

import dataclasses
import json
import math
import os
from typing import Any, Optional

from .interfaces import (
    GymScene,
    HierarchyLevelTemplate,
    HierarchySidecar,
    NoveltyLogEntry,
    TokenTruth,
)

# =========================================================================
# Per-gym generative tables (imported from the gym modules -- the specs
# ARE the ground truth; nothing is re-declared here)
# =========================================================================


def _base_gym(gym_name: str) -> str:
    """Collapse variant modules onto their base world adapter."""
    name = gym_name.replace("-", "_")
    for base in ("mule", "threetier", "gridcreatures", "objectworld"):
        if name == base or name.startswith(base + "_"):
            return base
    return name


def _sep(mean_a: float, mean_b: float, sigma_f: float,
         jitter_a: float = 0.0, jitter_b: float = 0.0) -> float:
    """Separation in noise units (FILL-10 convention)."""
    sd = math.sqrt(sigma_f ** 2 + jitter_a ** 2 / 2.0
                   + jitter_b ** 2 / 2.0)
    return abs(mean_a - mean_b) / sd


# -- W2(a): GridCreatures (2-level: fuzzit morphs under fuzzit) -----------


def _hierarchy_gridcreatures() -> HierarchySidecar:
    from .gyms.gridcreatures import _CHANNELS, _KIND_OF, _TRAITS

    def sig(ch: str) -> float:
        return _CHANNELS[ch][2]

    la, lb = _TRAITS["fuzzit-light"], _TRAITS["fuzzit-dark"]
    shared: dict[str, float] = {}
    divergent: dict[str, float] = {}
    for ch in ("hue", "size", "elong", "texture"):
        s = _sep(la[ch][0], lb[ch][0], sig(ch), la[ch][1], lb[ch][1])
        (divergent if s >= 1.0 else shared)[ch] = round(s, 3)
    shared["limbs"] = 0.0                     # kind constant, identical
    level = HierarchyLevelTemplate(
        level_name="kind:fuzzit",
        members=["fuzzit-light", "fuzzit-dark"],
        shared_channels=shared, divergent_channels=divergent)
    kind_of = {s: k for s, k in _KIND_OF.items() if s != k}
    return HierarchySidecar(levels=[level], kind_of=kind_of)


# -- W2(a): MuleYard (2-level: glider-cw/ccw under glider) ----------------


def _hierarchy_mule() -> HierarchySidecar:
    from .gyms.mule import _CHANNELS, _DEFAULTS

    turn_lo, turn_hi = _DEFAULTS["glider_turn"]
    turn_mean = (turn_lo + turn_hi) / 2.0
    jitter = _DEFAULTS["glider_jitter"]
    curl_sep = _sep(+turn_mean, -turn_mean, _CHANNELS["curl"][2],
                    jitter, jitter)
    level = HierarchyLevelTemplate(
        level_name="kind:glider",
        members=["glider-cw", "glider-ccw"],
        # One appearance population across the halves (offset lattice is
        # RNG-permuted, zero sub-kind information): shared at sep 0.
        shared_channels={"hue": 0.0, "size": 0.0, "shape": 0.0,
                         "speed": 0.0, "hx": 0.0, "hy": 0.0},
        divergent_channels={"curl": round(curl_sep, 3)})
    return HierarchySidecar(
        levels=[level],
        kind_of={"glider-cw": "glider", "glider-ccw": "glider"})


# -- W2(b): ThreeTier (true 3-level; templates derived from the tables) ---


def _hierarchy_threetier(
        overrides: Optional[dict] = None) -> HierarchySidecar:
    """Base threetier and its variants. `overrides` = the variant's
    world-constant overrides (threetier-hard); the FILL-10 separation
    form charges each member's generative per-tick jitter, which is 0
    everywhere in the base world and nonzero only under the hard
    variant's flicker/turn/stride amplitudes."""
    from .gyms.threetier import (
        _CHANNELS, _DEFAULTS, _KINDS, _SIZE_OFFSETS, _SUPERS,
    )

    cfg = dict(_DEFAULTS)
    if overrides:
        cfg.update(overrides)

    def sig(ch: str) -> float:
        return _CHANNELS[ch][2]

    r_w = cfg["walker_radius"]
    v_w = cfg["walker_speed"]
    walker_curl = 2.0 * math.asin(v_w / (2.0 * r_w))
    orbit_speed = 2.0 * cfg["orbit_radius"] \
        * math.sin(cfg["orbit_turn"] / 2.0)
    speed_of = {"orbiter": orbit_speed, "walker": v_w, "stander": 0.0}
    # Per-channel generative jitters (0 in base; hard variant only).
    j_hue = cfg["flicker_hue"]
    j_size = cfg["flicker_size"]
    j_curl_orb = cfg["turn_jitter"]           # dphi jitter -> curl
    j_curl_wlk = cfg["stride_jitter"] \
        / (r_w * math.sqrt(1.0 - (v_w / (2.0 * r_w)) ** 2))
    j_speed = {"orbiter": (cfg["orbit_radius"]
                           * math.cos(cfg["orbit_turn"] / 2.0)
                           * cfg["turn_jitter"]),
               "walker": cfg["stride_jitter"],
               "stander": 0.0}
    size_sep = _sep(_SIZE_OFFSETS[0], _SIZE_OFFSETS[1], sig("size"),
                    j_size, j_size)

    levels: list[HierarchyLevelTemplate] = []
    kind_of: dict[str, str] = {}

    # Individual level: the two individuals of each kind.
    for kind, (sk, _hue, curl) in _KINDS.items():
        kind_of[kind] = sk
        shared = {"hue": 0.0, "shape": 0.0}
        divergent = {"size": round(size_sep, 3)}
        if _SUPERS[sk][1]:
            shared["speed"] = 0.0
        if sk == "orbiter":
            shared["curl"] = 0.0              # exact kind constant
        elif sk == "walker":
            # Circulation sign is the individual trait (+-walker_curl).
            divergent["curl"] = round(
                _sep(+walker_curl, -walker_curl, sig("curl"),
                     j_curl_wlk, j_curl_wlk), 3)
        levels.append(HierarchyLevelTemplate(
            level_name=f"kind:{kind}",
            members=[f"{kind}#0", f"{kind}#1"],
            shared_channels=shared, divergent_channels=divergent))

    # Kind level: the two kinds of each super-kind.
    for sk in _SUPERS:
        members = [k for k, v in _KINDS.items() if v[0] == sk]
        a, b = members
        shared = {"shape": 0.0, "size": 0.0}
        if _SUPERS[sk][1]:
            shared["speed"] = 0.0
        divergent = {"hue": round(
            _sep(_KINDS[a][1], _KINDS[b][1], sig("hue"),
                 j_hue, j_hue), 3)}
        if sk == "orbiter":
            # The flagship guard pair: +-orbit_turn at sigma_f(curl).
            divergent["curl"] = round(
                _sep(_KINDS[a][2], _KINDS[b][2], sig("curl"),
                     j_curl_orb, j_curl_orb), 3)
        elif sk == "walker":
            shared["curl"] = 0.0              # same +-sign population
        levels.append(HierarchyLevelTemplate(
            level_name=f"super_kind:{sk}", members=members,
            shared_channels=shared, divergent_channels=divergent))

    # Root level: the three super-kinds (dynamics families).
    supers = list(_SUPERS)
    hue_min = min(
        _sep(_KINDS[a][1], _KINDS[b][1], sig("hue"), j_hue, j_hue)
        for a in _KINDS for b in _KINDS
        if _KINDS[a][0] != _KINDS[b][0])
    speed_min = min(
        _sep(speed_of[x], speed_of[y], sig("speed"),
             j_speed[x], j_speed[y])
        for i, x in enumerate(supers) for y in supers[i + 1:])
    shape_min = min(
        _sep(_SUPERS[x][0], _SUPERS[y][0], sig("shape"))
        for i, x in enumerate(supers) for y in supers[i + 1:])
    levels.append(HierarchyLevelTemplate(
        level_name="root", members=supers,
        shared_channels={},
        divergent_channels={"shape": round(shape_min, 3),
                            "speed": round(speed_min, 3),
                            "hue": round(hue_min, 3)}))
    return HierarchySidecar(levels=levels, kind_of=kind_of)


# -- ObjectWorld: flat (13 kinds, no true intermediate level) -------------


def _hierarchy_objectworld() -> HierarchySidecar:
    # The charter's verified inventory (Section 7): ObjectWorld's
    # generative structure is flat -- kinds under root, no sublabels.
    # An EMPTY levels list is the honest sidecar: level-correctness
    # KPIs read PRECONDITION facts from here, never invented structure.
    return HierarchySidecar(levels=[], kind_of={})


def _hierarchy_threetier_hard() -> HierarchySidecar:
    from .gyms.threetier_hard import HARD_OVERRIDES
    return _hierarchy_threetier(HARD_OVERRIDES)


_HIERARCHY_BUILDERS = {
    "gridcreatures": _hierarchy_gridcreatures,
    "mule": _hierarchy_mule,
    "threetier": _hierarchy_threetier,
    "objectworld": _hierarchy_objectworld,
}

# Variants whose world-constant overrides CHANGE the template numbers
# (checked before the base collapse; wall variants only scale the
# breeze, which no template reads, so they stay on the base builder).
_HIERARCHY_BUILDERS_FULL = {
    "threetier_hard": _hierarchy_threetier_hard,
}


def hierarchy_truth(gym_name: str) -> HierarchySidecar:
    """The W2 hierarchy sidecar for a gym (variants share their base
    world's generative hierarchy; variants with template-changing
    overrides get their own builder)."""
    full = _HIERARCHY_BUILDERS_FULL.get(gym_name.replace("-", "_"))
    if full is not None:
        return full()
    base = _base_gym(gym_name)
    builder = _HIERARCHY_BUILDERS.get(base)
    return builder() if builder else HierarchySidecar()


# =========================================================================
# Per-token kind lineage (W1): object id -> ... -> topmost kind label
# =========================================================================


def _lineage_chain(base: str, oid: str, kind: str) -> list[str]:
    """[object_id, (sublabel,) kind, (super_kind)] for one token."""
    prefix = oid.split("#")[0]
    if base == "gridcreatures":
        if prefix != kind:                    # fuzzit morphs
            return [oid, prefix, kind]
        return [oid, kind]
    if base == "mule":
        if prefix != kind:                    # glider-cw / glider-ccw
            return [oid, prefix, kind]
        return [oid, kind]
    if base == "threetier":
        from .gyms.threetier import _SUPER_OF
        return [oid, kind, _SUPER_OF[kind]]
    return [oid, kind]


def _kind_of_oid(base: str, oid: str) -> str:
    """KIND label (truth.jsonl grain) of any live object id, from the
    generative id scheme (every gym ids objects '<sublabel>#<n>')."""
    prefix = oid.split("#")[0]
    if base == "gridcreatures":
        from .gyms.gridcreatures import _KIND_OF
        return _KIND_OF.get(prefix, prefix)
    if base == "mule":
        return "glider" if prefix.startswith("glider") else prefix
    return prefix


# =========================================================================
# W8 PAIR ORACLE (charter Section 7 item W8; REM-6; ledger REM6-FILL-1).
#
# Ground truth for K12 / K15 / K16 / K17: per-object generative channel
# LAWS (mean, per-tick jitter, n -- accumulated from the noiseless
# true_state stream, so the derivation is uniform across all four
# worlds and any variant), SAME-OBJECT lineage equivalence (union of
# kind-preserving lineage successions -- the same rule the W1 novelty
# log uses for duplicate-respawn), the true group chain (sublabel /
# kind / super-kind from the generative id scheme and tables), and
# per-object divergent-channel sets vs the object's kind template
# (override ground truth + vacuousness flags).
#
# BAND CONVENTION (REM6-FILL-1): a channel separates a pair ABOVE BAND iff
# its FILL-10(d) separation |mean_a - mean_b| /
# sqrt(sigma_f^2 + jitter_a^2/2 + jitter_b^2/2) is >= 1.0 -- one
# per-observation noise unit, the unit itself, not a tuned value; the
# same shared/divergent split the W2 hierarchy templates already use.
#
# The classification is a PURE function of the emitted per-object laws
# (kpi.py imports these functions), so every pair verdict is
# recomputable by an independent auditor from pair_oracle.json alone
# and no combinatorial pair enumeration is ever written.
# =========================================================================


BAND_NOISE_UNITS = 1.0     # REM6-FILL-1: the per-observation noise unit

_ORACLE_CONVENTION = (
    "REM6-FILL-1 (REM-6/W8): per-object laws from the noiseless true_state "
    "stream (mean, per-tick jitter sd, n per registry channel); "
    "SAME-OBJECT = same id or same kind-preserving lineage root; "
    "same-group pairs (shared sublabel/kind/super-kind in group_chain) "
    "are SAME-KIND-DISTINCT-above-band iff any common channel's "
    "FILL-10(d) separation >= band_noise_units, else sub-band; "
    "disjoint groups are UNRELATED. divergent_vs_kind = channels where "
    "the object separates >= band from its leave-one-out kind template "
    "(template mean = mean of the other members' means, template "
    "jitter^2 = mean of their jitter^2 + variance of their means; "
    "lineage-equivalent members excluded from 'others'); "
    "vacuous_vs_kind = empty divergent_vs_kind. Pair onset tick = "
    "max(first_tick); lineage_pairs carry succession onset ticks.")


def law_separation(law_a: dict, law_b: dict, sigma_f: float) -> float:
    """FILL-10(d) separation in noise units between two channel laws
    {'mean': m, 'jitter': j}."""
    return _sep(law_a["mean"], law_b["mean"], sigma_f,
                law_a.get("jitter", 0.0), law_b.get("jitter", 0.0))


def pair_separations(objects: dict, sigma_f: dict,
                     oa: str, ob: str) -> dict[str, float]:
    """Per-channel separations between two objects' laws (channels
    both exercise and the registry prices)."""
    ca = objects[oa].get("channels", {})
    cb = objects[ob].get("channels", {})
    out: dict[str, float] = {}
    for ch in sorted(set(ca) & set(cb)):
        sf = sigma_f.get(ch)
        if sf is None or sf <= 0.0:
            continue
        out[ch] = law_separation(ca[ch], cb[ch], sf)
    return out


def _lineage_root_of(objects: dict, oid: str) -> str:
    return objects.get(oid, {}).get("lineage_root", oid)


def oracle_pair_class(objects: dict, sigma_f: dict, oa: str, ob: str,
                      band: float = BAND_NOISE_UNITS) -> str:
    """W8 pair classification: SAME-OBJECT /
    SAME-KIND-DISTINCT-above-band / SAME-KIND-DISTINCT-sub-band /
    UNRELATED (charter Section 7 W8 vocabulary)."""
    if oa == ob or _lineage_root_of(objects, oa) \
            == _lineage_root_of(objects, ob):
        return "SAME-OBJECT"
    ga = set(objects.get(oa, {}).get("group_chain", []))
    gb = set(objects.get(ob, {}).get("group_chain", []))
    if ga & gb:
        seps = pair_separations(objects, sigma_f, oa, ob)
        if any(s >= band for s in seps.values()):
            return "SAME-KIND-DISTINCT-above-band"
        return "SAME-KIND-DISTINCT-sub-band"
    return "UNRELATED"


def pair_divergent_channels(objects: dict, sigma_f: dict,
                            oa: str, ob: str,
                            band: float = BAND_NOISE_UNITS) -> list[str]:
    """Channels separating the pair above band ([] for SAME-OBJECT
    equivalents: one generative law)."""
    if oa == ob or _lineage_root_of(objects, oa) \
            == _lineage_root_of(objects, ob):
        return []
    seps = pair_separations(objects, sigma_f, oa, ob)
    return sorted(ch for ch, s in seps.items() if s >= band)


def kind_divergence(objects: dict, sigma_f: dict,
                    band: float = BAND_NOISE_UNITS) -> None:
    """Fill divergent_vs_kind + vacuous_vs_kind on every object record
    (override ground truth for K12; vacuousness flags for K16): the
    object's law vs the leave-one-out template of its kind's OTHER
    members (lineage-equivalents excluded -- they share the object's
    own law and would dilute the template toward it). Objects whose
    kind has no other member carry an empty set (no individual-vs-kind
    distinction exists to diverge from) and vacuous True."""
    by_kind: dict[str, list[str]] = {}
    for oid, rec in objects.items():
        if rec.get("kind"):
            by_kind.setdefault(rec["kind"], []).append(oid)
    for oid, rec in objects.items():
        div: dict[str, float] = {}
        others = [o for o in by_kind.get(rec.get("kind") or "", [])
                  if _lineage_root_of(objects, o)
                  != _lineage_root_of(objects, oid)]
        own = rec.get("channels", {})
        for ch, law in sorted(own.items()):
            sf = sigma_f.get(ch)
            if sf is None or sf <= 0.0:
                continue
            means, jit2 = [], []
            for o in others:
                ol = objects[o].get("channels", {}).get(ch)
                if ol is not None:
                    means.append(ol["mean"])
                    jit2.append(ol.get("jitter", 0.0) ** 2)
            if not means:
                continue
            m_tpl = sum(means) / len(means)
            var_tpl = (sum((m - m_tpl) ** 2 for m in means)
                       / len(means))
            tpl = {"mean": m_tpl,
                   "jitter": math.sqrt(sum(jit2) / len(jit2) + var_tpl)}
            s = law_separation(law, tpl, sf)
            if s >= band:
                div[ch] = round(s, 3)
        rec["divergent_vs_kind"] = div
        rec["vacuous_vs_kind"] = not div


# =========================================================================
# The per-run writer
# =========================================================================


class SidecarWriter:
    """Streams the W1/W3/W4 sidecars for one run and writes the W2
    hierarchy sidecar at open. Harness-side only; pure logging."""

    def __init__(self, run_dir: str, gym_name: str, gym: Any) -> None:
        self._base = _base_gym(gym_name)
        self._gym = gym
        self._run_dir = run_dir
        with open(os.path.join(run_dir, "hierarchy_truth.json"),
                  "w") as f:
            json.dump(dataclasses.asdict(hierarchy_truth(gym_name)),
                      f, indent=2)
        self._truth_f = open(
            os.path.join(run_dir, "truth_sidecar.jsonl"), "w")
        self._regime_f = open(os.path.join(run_dir, "regime.jsonl"), "w")
        self._dup_f = open(os.path.join(run_dir, "duplicates.jsonl"), "w")
        # Novelty / instance / encounter bookkeeping (FILL-10 rules).
        self._seen_kinds: set[str] = set()
        self._live_prev: set[str] = set()
        self._attended_prev: set[str] = set()
        self._last_attended_tick: dict[str, int] = {}
        self._situation_prev: Optional[str] = None
        self._spell_counts: dict[str, int] = {}
        self._instance: str = ""
        # W8 pair-oracle accumulation (REM6-FILL-1): per-object channel
        # laws from the noiseless true_state stream; the registry
        # prices the channels (pure constant tables, no RNG).
        self._sigma_f: dict[str, float] = {
            s.name: s.sigma_f for s in gym.extractor_registry()}
        self._law: dict[str, dict[str, list]] = {}   # oid -> ch -> [n, mean, M2]
        self._first_tick: dict[str, int] = {}
        self._oid_kind: dict[str, Optional[str]] = {}
        self._lineage_root: dict[str, str] = {}
        self._lineage_pairs: list[dict] = []

    # -- W8 oracle helpers -------------------------------------------------

    def _true_kind(self, oid: str) -> Optional[str]:
        """Ground-truth kind of a live object id (read-only). Prefix
        worlds carry the kind in the id scheme; ObjectWorld ids are
        opaque, so the kind is read from the gym's live object list
        (harness-side ground truth, the same authority truth.jsonl
        quotes)."""
        if self._base != "objectworld":
            return _kind_of_oid(self._base, oid)
        for o in getattr(self._gym, "objects", []):
            if o.oid == oid:
                return o.kind
        return None

    # -- per-gym situation / regime derivations ---------------------------

    def _situation_type(self, scene: GymScene) -> str:
        return scene.context_label or "steady"

    def _regime(self, scene: GymScene) -> dict:
        """One regime.jsonl row (RegimeSidecarRecord fields)."""
        base = self._base
        cls = self._situation_type(scene)
        params: dict[str, float] = {}
        mod: dict[str, float] = {}
        controls: list[str] = []
        wall = ""
        if base == "gridcreatures":
            cfg = self._gym.cfg
            phase = cls.split("-")[0]         # day | night
            if any(e.name == "PHASE_TRANSITION" for e in scene.events):
                phase = "transition"
            cls = phase
            params = {k: float(cfg[k]) for k in
                      ("day_len", "dusk_len", "night_len", "dawn_len",
                       "night_hue_p_occ", "night_hue_noise")}
            from .gyms.gridcreatures import _CHANNELS as _GC_CH
            light_sep = 0.60 / _GC_CH["light"][2]   # 0.80 day vs 0.20
            if phase == "night":
                mod = {"light": round(light_sep, 3)}
            elif phase == "transition":
                mod = {"light": round(light_sep / 2.0, 3)}
            controls = ["warden", "rock"]     # phase-independent kinds
        elif base == "mule":
            cls = "steady"
            controls = ["glider", "pulser", "drifter"]
        elif base == "threetier":
            from .gyms.threetier import _CHANNELS as _TT_CH
            cfg = self._gym.cfg
            cls = self._gym.regime_class(scene.tick)
            params = {k: float(cfg[k]) for k in
                      ("calm_len", "breeze_len", "breeze_wind",
                       "breeze_scale")}
            wall = "wall-%gx" % cfg["breeze_scale"]
            controls = ["waltzer", "twirler", "stump", "dome"]
            boost = self._gym.breeze_boost(scene.tick)
            if boost > 0.0:
                r = cfg["walker_radius"]
                v = cfg["walker_speed"]
                dcurl = 2.0 * (math.asin((v + boost) / (2.0 * r))
                               - math.asin(v / (2.0 * r)))
                mod = {"speed": round(boost / _TT_CH["speed"][2], 3),
                       "curl": round(dcurl / _TT_CH["curl"][2], 3)}
        # objectworld: cls = the situation name; the generative regime
        # IS the situation schedule (charter W4 targets the regime
        # worlds; ObjectWorld regime waves are out of W4 scope).
        return {
            "tick": 0,                        # stamped by caller
            "regime_class": cls,
            "schedule_params": params,
            "channel_modulation_sigma": mod,
            "visibility_class": "in-theory-visible",
            "control_kinds": controls,
            "wall_variant": wall,
        }

    # -- the per-tick record ----------------------------------------------

    def on_tick(self, scene: GymScene, truth: list[TokenTruth],
                learner_tick: int) -> None:
        base = self._base
        live_now = set(scene.true_state.keys())
        attended_now = {o.object_id for o in scene.objects}

        # Situation type / instance (FILL-10 spell rule).
        stype = self._situation_type(scene)
        tenure_boundary = (self._situation_prev is not None
                           and stype != self._situation_prev)
        if stype != self._situation_prev:
            n = self._spell_counts.get(stype, 0)
            self._spell_counts[stype] = n + 1
            self._instance = f"{stype}#{n}"
            # Tier-2 duplicate pressure (W3): a RECURRING situation
            # instance of a known type.
            if n > 0:
                self._dup_f.write(json.dumps({
                    "tick": learner_tick,
                    "kind_of_event": "tier2-recurrence",
                    "object_ids": [stype],
                    "prior_id": f"{stype}#{n - 1}",
                }) + "\n")
        self._situation_prev = stype

        # World-novelty log (FILL-10 novelty classing; charter F-3).
        novelty: list[NoveltyLogEntry] = []
        respawn_targets = {new: old for old, new in scene.lineage.items()}
        for oid in sorted(live_now - self._live_prev):
            kind = _kind_of_oid(base, oid)
            prior = respawn_targets.get(oid)
            if prior is not None and _kind_of_oid(base, prior) == kind:
                cls = "duplicate-respawn"
            elif kind in self._seen_kinds:
                cls = "new-individual-of-known-kind"
            else:
                cls = "new-kind"
            self._seen_kinds.add(kind)
            novelty.append(NoveltyLogEntry(
                tick=learner_tick, object_id=oid, kind=kind,
                novelty_class=cls, replaced_id=prior))

        # W8 oracle: kind capture at first sight + lineage-root union
        # (SAME-OBJECT equivalence, the duplicate-respawn rule) + law
        # accumulation (Welford over the noiseless true values).
        for oid in sorted(live_now - set(self._first_tick)):
            self._first_tick[oid] = learner_tick
            self._oid_kind[oid] = self._true_kind(oid)
        for old, new in scene.lineage.items():
            if _kind_of_oid(base, old) == _kind_of_oid(base, new):
                root = self._lineage_root.get(old, old)
                self._lineage_root[new] = root
                self._lineage_pairs.append({
                    "a": old, "b": new, "onset_tick": learner_tick,
                    "lineage_root": root, "pair_class": "SAME-OBJECT"})
        for oid, st in scene.true_state.items():
            laws = self._law.setdefault(oid, {})
            for ch, val in st.items():
                if ch not in self._sigma_f:
                    continue
                acc = laws.get(ch)
                if acc is None:
                    laws[ch] = [1, float(val), 0.0]
                    continue
                acc[0] += 1
                delta = float(val) - acc[1]
                acc[1] += delta / acc[0]
                acc[2] += delta * (float(val) - acc[1])

        # W3 duplicate events from lineage (kind-preserving = true
        # duplicate: GC catch-respawn; ThreeTier molt).
        for old, new in scene.lineage.items():
            same_kind = _kind_of_oid(base, old) == _kind_of_oid(base, new)
            self._dup_f.write(json.dumps({
                "tick": learner_tick,
                "kind_of_event": ("fuzzit-respawn"
                                  if base == "gridcreatures" and same_kind
                                  else "lineage-succession"),
                "object_ids": [old, new],
                "prior_id": old,
            }) + "\n")

        # W3 scheduled re-encounters (rotation worlds only, FILL-10).
        if base in ("mule", "threetier"):
            for oid in sorted(attended_now - self._attended_prev):
                last = self._last_attended_tick.get(oid)
                if last is not None and learner_tick - last >= 2:
                    self._dup_f.write(json.dumps({
                        "tick": learner_tick,
                        "kind_of_event": "scheduled-re-encounter",
                        "object_ids": [oid],
                        "prior_id": oid,
                    }) + "\n")
        for oid in attended_now:
            self._last_attended_tick[oid] = learner_tick

        # Encounter-end proxies (FILL-10): attendance exits + deaths.
        ended = sorted((self._attended_prev - attended_now)
                       | (self._live_prev - live_now))

        # W4 regime line (derived first: the W1 line quotes its class).
        row = self._regime(scene)
        row["tick"] = learner_tick
        self._regime_f.write(json.dumps(row) + "\n")

        # W1 truth sidecar line (TruthSidecarRecord fields).
        self._truth_f.write(json.dumps({
            "tick": learner_tick,
            "situation_type": stype,
            "situation_instance": self._instance,
            "regime_class": row["regime_class"],
            "tenure_boundary": tenure_boundary,
            "encounter_ends": ended,
            "novelty": [dataclasses.asdict(n) for n in novelty],
            "token_kind_lineage": [
                _lineage_chain(base, t.object_id, t.kind) for t in truth],
        }) + "\n")

        self._live_prev = live_now
        self._attended_prev = attended_now

    def close(self) -> None:
        self._write_pair_oracle()
        for f in (self._truth_f, self._regime_f, self._dup_f):
            f.flush()
            f.close()

    def _write_pair_oracle(self) -> None:
        """W8: pair_oracle.json (REM6-FILL-1). Written at close (SIGTERM-
        clean dump path included): per-object laws + group chains +
        lineage roots + divergent-vs-kind sets and vacuousness flags;
        pair verdicts are the pure functions above over this file."""
        objects: dict[str, dict] = {}
        for oid, laws in self._law.items():
            kind = self._oid_kind.get(oid)
            chain = (_lineage_chain(self._base, oid, kind)[1:]
                     if kind else [])
            objects[oid] = {
                "kind": kind,
                "group_chain": chain,
                "lineage_root": self._lineage_root.get(oid, oid),
                "first_tick": self._first_tick.get(oid, 0),
                "channels": {
                    ch: {"mean": round(acc[1], 9),
                         "jitter": round(
                             math.sqrt(acc[2] / acc[0]), 9),
                         "n": acc[0]}
                    for ch, acc in sorted(laws.items())},
            }
        kind_divergence(objects, self._sigma_f)
        with open(os.path.join(self._run_dir, "pair_oracle.json"),
                  "w") as f:
            json.dump({
                "convention": _ORACLE_CONVENTION,
                "band_noise_units": BAND_NOISE_UNITS,
                "sigma_f": self._sigma_f,
                "objects": objects,
                "lineage_pairs": self._lineage_pairs,
            }, f, indent=1)


# -------------------------------------------------------------------------
# Self-test: derive the sidecars for every world and check them against
# the source documents' worked numbers (mission-brief requirement):
#   - the mule kind template IS the shadow-monitor flagship guard pair
#     (notes-math 4.4): curl separation ~3.5 noise units, cw vs ccw;
#   - the threetier orbiter kind pair reproduces it exactly (3.5), and
#     its 3 levels are complete with genuinely shared channels at each;
#   - a 900-tick threetier streaming pass produces consistent W1/W3/W4
#     lines (molts as duplicate-respawn, breeze spells as recurring
#     instances, rotation re-encounters present).
#   cd experiments/abstraction-experiment && python3 -m src.sidecars
# -------------------------------------------------------------------------

if __name__ == "__main__":
    import tempfile

    print("== sidecar self-test ==")
    hs = hierarchy_truth("mule")
    tpl = hs.levels[0]
    print(f"mule kind:glider divergent {tpl.divergent_channels} "
          f"shared {sorted(tpl.shared_channels)}")
    # The guard pair at the mule's generative constants: modes +-0.14,
    # jitter 0.08, sigma_f 0.005 -> ~3.5 noise units (notes-math 4.4).
    assert 3.3 < tpl.divergent_channels["curl"] < 3.7
    assert tpl.shared_channels["hue"] == 0.0

    hg = hierarchy_truth("gridcreatures")
    tpl = hg.levels[0]
    print(f"gridcreatures kind:fuzzit divergent {tpl.divergent_channels}")
    assert "hue" in tpl.divergent_channels
    assert tpl.divergent_channels["hue"] > 4.0
    assert "size" in tpl.shared_channels

    ht = hierarchy_truth("threetier")
    names = [tl.level_name for tl in ht.levels]
    print(f"threetier levels: {names}")
    assert len([n for n in names if n.startswith("kind:")]) == 6
    assert len([n for n in names if n.startswith("super_kind:")]) == 3
    assert names[-1] == "root"
    by_name = {tl.level_name: tl for tl in ht.levels}
    orb = by_name["super_kind:orbiter"]
    assert orb.divergent_channels["curl"] == 3.5     # the worked case
    assert orb.shared_channels["speed"] == 0.0
    assert by_name["root"].divergent_channels["shape"] >= 10.0
    assert ht.kind_of["waltzer"] == "orbiter"
    print("threetier orbiter kind divergence: curl 3.5 noise units "
          "(the notes-math 4.4 guard pair), shared speed/shape/size")
    # Every level carries genuinely shared structure except root
    # (super-kinds share only the innate endowment).
    for tl in ht.levels:
        if tl.level_name != "root":
            assert tl.shared_channels, tl.level_name

    # Streaming pass: 900 ticks of threetier through the writer.
    from .gyms.threetier import ThreeTierGym
    gym = ThreeTierGym({"molt_period": 300})
    with tempfile.TemporaryDirectory() as td:
        w = SidecarWriter(td, "threetier", gym)
        scene = gym.reset(1)
        for t in range(900):
            w.on_tick(scene, [
                TokenTruth(idx=i, object_id=o.object_id, kind=o.kind,
                           occlusion_level=0.0)
                for i, o in enumerate(scene.objects)], t + 1)
            scene = gym.step(None)
        w.close()
        with open(os.path.join(td, "truth_sidecar.jsonl")) as f:
            tlines = [json.loads(x) for x in f]
        with open(os.path.join(td, "duplicates.jsonl")) as f:
            dlines = [json.loads(x) for x in f]
        with open(os.path.join(td, "regime.jsonl")) as f:
            rlines = [json.loads(x) for x in f]
        with open(os.path.join(td, "pair_oracle.json")) as f:
            oracle = json.load(f)
    assert len(tlines) == 900 and len(rlines) == 900
    novs = [n for ln in tlines for n in ln["novelty"]]
    classes = {n["novelty_class"] for n in novs}
    print(f"novelty entries {len(novs)} classes {sorted(classes)}")
    assert classes == {"new-kind", "new-individual-of-known-kind",
                       "duplicate-respawn"}
    # 12 founders (6 new-kind + 6 known-kind) + 2 molts at 300/600.
    assert sum(1 for n in novs
               if n["novelty_class"] == "duplicate-respawn") == 2
    kinds_of = {d["kind_of_event"] for d in dlines}
    print(f"duplicate events {len(dlines)} kinds {sorted(kinds_of)}")
    assert {"lineage-succession", "scheduled-re-encounter",
            "tier2-recurrence"} <= kinds_of
    mods = [r for r in rlines if r["regime_class"] == "breeze"]
    assert mods and mods[0]["channel_modulation_sigma"]["speed"] == 4.0
    calms = [r for r in rlines if r["regime_class"] == "calm"]
    assert calms and not calms[0]["channel_modulation_sigma"]
    # Instance ids recur: breeze#0, breeze#1 across spells (2 full
    # periods in 900 ticks).
    insts = {ln["situation_instance"] for ln in tlines
             if ln["situation_type"] == "breeze"}
    print(f"breeze instances {sorted(insts)}")
    assert {"breeze#0", "breeze#1"} <= insts
    # Lineage chains are 3 deep everywhere in threetier.
    assert all(len(c) == 3 for ln in tlines
               for c in ln["token_kind_lineage"])

    # W8 pair oracle (REM6-FILL-1) on the threetier stream: classes,
    # lineage SAME-OBJECT, divergent-vs-kind, vacuousness flags.
    objs = oracle["objects"]
    sig = oracle["sigma_f"]
    assert len(objs) == 12 + 2       # 12 founders + 2 molts (300/600)
    # Molt successor: SAME-OBJECT by lineage root, onset recorded.
    lp = oracle["lineage_pairs"]
    assert len(lp) == 2 and lp[0]["onset_tick"] == 301
    # (learner_tick leads the gym step by one in this harness-shaped
    # loop; the same offset every W1/W3 line carries.)
    a0, b0 = lp[0]["a"], lp[0]["b"]
    assert oracle_pair_class(objs, sig, a0, b0) == "SAME-OBJECT"
    assert pair_divergent_channels(objs, sig, a0, b0) == []
    # Kind mates diverge above band on size (6 sigma_f by design).
    pc = oracle_pair_class(objs, sig, "waltzer#0", "waltzer#1")
    assert pc == "SAME-KIND-DISTINCT-above-band", pc
    seps = pair_separations(objs, sig, "waltzer#0", "waltzer#1")
    assert seps["size"] > 4.0, seps
    # Sibling kinds under the orbiter super-kind: the flagship
    # must-not-merge guard pair (curl ~3.5, hue >= 5) -- distinct,
    # above band, never UNRELATED (they share the true super-kind).
    pc = oracle_pair_class(objs, sig, "waltzer#0", "twirler#0")
    assert pc == "SAME-KIND-DISTINCT-above-band", pc
    div = pair_divergent_channels(objs, sig, "waltzer#0", "twirler#0")
    assert "hue" in div and "curl" in div, div
    # Cross-super pairs are UNRELATED.
    assert oracle_pair_class(objs, sig, "waltzer#0", "stump#0") \
        == "UNRELATED"
    # Override ground truth (K12): size is individual-divergent for
    # every threetier individual; walkers add the curl sign.
    assert "size" in objs["waltzer#0"]["divergent_vs_kind"]
    assert "curl" in objs["strider#0"]["divergent_vs_kind"]
    assert "curl" not in objs["waltzer#0"]["divergent_vs_kind"]
    assert not objs["waltzer#0"]["vacuous_vs_kind"]
    print("pair oracle (threetier): {} objects, guard pair "
          "above-band on {}, molt pair SAME-OBJECT".format(
              len(objs), div))

    # W8 oracle on a short mule stream (the confirmation world).
    from .gyms.mule import MuleYardGym
    mgym = MuleYardGym()
    with tempfile.TemporaryDirectory() as td:
        w = SidecarWriter(td, "mule", mgym)
        scene = mgym.reset(3)
        for t in range(400):
            w.on_tick(scene, [
                TokenTruth(idx=i, object_id=o.object_id, kind=o.kind,
                           occlusion_level=0.0)
                for i, o in enumerate(scene.objects)], t + 1)
            scene = mgym.step(None)
        w.close()
        with open(os.path.join(td, "pair_oracle.json")) as f:
            moracle = json.load(f)
    mo, ms = moracle["objects"], moracle["sigma_f"]
    assert len(mo) == 12
    # Cross-half gliders: same kind, above band (lattice hue/size
    # offsets >= 2.5 sigma; chain curl means +-~0.14 at jitter 0.08).
    pc = oracle_pair_class(mo, ms, "glider-cw#0", "glider-ccw#0")
    assert pc == "SAME-KIND-DISTINCT-above-band", pc
    assert oracle_pair_class(mo, ms, "glider-cw#0", "pulser#0") \
        == "UNRELATED"
    curl_sep = pair_separations(mo, ms, "glider-cw#0",
                                "glider-ccw#0").get("curl", 0.0)
    assert 2.0 < curl_sep < 5.0, curl_sep   # ~3.5 (notes-math 4.4)
    print("pair oracle (mule): cross-half curl separation "
          "{:.2f} noise units (guard ~3.5)".format(curl_sep))

    # ObjectWorld: honestly flat.
    assert hierarchy_truth("objectworld").levels == []
    # Variants share the base hierarchy.
    assert hierarchy_truth("threetier-wallhalf").levels[-1].level_name \
        == "root"

    # threetier-hard (REM-9): same structure, jitter-charged
    # separations (FILL-10: generative per-tick jitter enters the sd).
    hh = hierarchy_truth("threetier-hard")
    assert [tl.level_name for tl in hh.levels] == names
    hb = {tl.level_name: tl for tl in hh.levels}
    for ln in names:
        assert sorted(hb[ln].shared_channels) \
            == sorted(by_name[ln].shared_channels), ln
        assert sorted(hb[ln].divergent_channels) \
            == sorted(by_name[ln].divergent_channels), ln
    g_hard = hb["super_kind:orbiter"].divergent_channels["curl"]
    assert 3.0 < g_hard < 3.5, g_hard          # guard 3.5 -> 3.13
    sz_hard = hb["kind:waltzer"].divergent_channels["size"]
    assert 2.5 < sz_hard < 3.0, sz_hard        # size 6.0 -> 2.68
    # Every divergent channel keeps its class (>= 1 noise unit).
    assert all(v >= 1.0 for tl in hh.levels
               for v in tl.divergent_channels.values())
    print(f"threetier-hard templates: structure identical, guard "
          f"{g_hard}, size {sz_hard}, all divergent >= 1 unit")
    print("self-test OK")
