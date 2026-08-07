"""learner: the tick loop (spec Section 2 steps 1-9; arch module learner.py).

Wires every learner-side module together THROUGH the interfaces.py
signatures only. Order per tick (spec 2, compressed under IC-3 so one gym
step = one tick = one snapshot):

  1. background sculpt on token arrival        (spec 2.1)
  2. weight pass                               (spec 2.2)
  3. candidates: fast path + full scan         (spec 2.3, IC-5)
  4. scene insertion (provisional)             (spec 2.4)
  6a-b. snapshot close: exact binding + repair (spec 2.6a-b)
  5. prediction resolution against bindings    (spec 2.5; see LC-2)
  6c. count bookkeeping                        (spec 2.6c)
  6d. final verdicts -> match sculpts, novelty
      acquisition, monitors' feature evidence  (spec 2.6d, 5, 6.1)
  6e. context argmax + episodic edge           (spec 2.6e, 4.1)
      escape-locus acquisition ladder          (spec 5.1; IC-15, LC-3)
  7. predict + action (habit rule)             (spec 2.7, 7.1-7.2, IC-8)
  8. monitor boundaries, serial discipline     (spec 2.8, 6.3)
  9. episode commit at the boundary            (spec 2.9; IC-1)
     forgetting: decay lazily on touch         (spec 8.2; IC-16)

FIREWALL (arch Section 6): this module imports interfaces and the other
learner-side modules ONLY -- never gym_api, gyms/, harness, or analysis.
The learner is deterministic given its input stream: it holds no RNG.

The learner emits events through TickOutput.events; if the harness sets
the public attribute `on_event` (a callable), every event is also passed
to it as emitted (LC-13). The learner never writes files.

All contract-forced choices made here are recorded in
implementation-choices.md under "learner.py". ASCII only. Python 3.10.
"""

from __future__ import annotations

import math
from typing import Any, Callable, Optional

from .interfaces import (
    Bifurcation,
    CoactSetLogged,
    ConsolidationFired,
    ContextAcquired,
    ContextBirthByMonitor,
    ContextBirthDeferred,
    ContextMatched,
    ContextMonitorFired,
    EventRecord,
    ExtractorSpec,
    FeatureMap,
    FreshChildBorn,
    InstanceRecord,
    Interpretation,
    LearnerConfig,
    LearnerScene,
    LearnerToken,
    MatchCommitted,
    MergeTestEvent,
    MonitorFired,
    NoveltyWon,
    OverrideBorn,
    OverrideRetired,
    RelationObs,
    RelationSpec,
    RollupFired,
    SplitEvent,
    TickOutput,
    TickSummary,
    Track,
    Transform,
    Verdict,
)


def _present_types(features: FeatureMap) -> list[str]:
    """Types present in a feature map ((False, None) == absent, arch 2.3)."""
    return [f for f, (p, _v) in features.items() if p]


def _value(features: FeatureMap, ftype: str) -> Optional[float]:
    pv = features.get(ftype)
    return pv[1] if pv is not None and pv[0] else None


class _RuPairShim:
    """RU-VAR-1: the minimal pair surface the FILL-2 executor and the
    FILL-35 residue enumeration read (tier, a_id, b_id) when a
    prequential verdict -- not a PairMonitor -- carries the fire."""

    def __init__(self, tier: str, a_id: int, b_id: int) -> None:
        self.tier = tier
        self.a_id = a_id
        self.b_id = b_id


class Learner:
    """spec Section 2 tick loop; deterministic, no RNG (arch preamble)."""

    def __init__(self, extractor_registry: list[ExtractorSpec],
                 relation_registry: list[RelationSpec],
                 config: LearnerConfig) -> None:
        # Sibling modules are imported here, not at module top level, so
        # `import src.learner` stands alone while the modules are built in
        # parallel (LC-1). interfaces.py alone is imported at top level.
        from . import acquisition, edges, merge
        from .background import Background
        from .contexts import (ContextMatcher, ContextMonitor,
                               LiveContextView)
        from .contexts import score_event as ctx_score_event
        from .graph import Ontology
        from .journal import Journal
        from .matching import Matcher
        from .monitors import (ConceptRollup, FrozenConceptView,
                               IdentityMonitor,
                               _materialize_context_from_shadow,
                               _transform_ratio,
                               rearbitrate, rearbitrate_context)
        from .prediction import Predictor
        from .scene import SceneLayer

        from . import matching as matching_mod

        self._acq = acquisition
        self._edges = edges
        self._merge = merge
        self._matching = matching_mod
        self._IdentityMonitor = IdentityMonitor
        self._FrozenConceptView = FrozenConceptView
        # BUG-14 fix (round 7): the behavioral null scores with the SAME
        # smoothed transform predictive re-arbitration uses (spec 6.1
        # INCREMENTS / 7.3(b) one-computation rule).
        self._transform_ratio = _transform_ratio
        self._ContextMonitor = ContextMonitor
        self._LiveContextView = LiveContextView
        self._ctx_score_event = ctx_score_event
        self._materialize_ctx = _materialize_context_from_shadow
        self._rearbitrate = rearbitrate
        self._rearbitrate_context = rearbitrate_context

        self.config = config
        # Round 6 configuration switch (R6-C-1, author directive 5):
        # as-written = theory-as-written (DEFAULT; headline runs) --
        # spec 4.2 context identity monitor (no F1-A detector birth
        # route / shadow), no scene or scene-delta edges on contexts,
        # and NO context-tier merge machinery (spec 4.2's own open
        # item). prototype = the rounds 3-5 mechanisms, kept in tree
        # as PROTOTYPE EVIDENCE (audit probes only).
        self.as_written = config.mode != "prototype"
        # Round 8 switch (R8-C-1; decision D5 / waiver R7-G-1): which
        # grammatical reading of spec 6.1 R4(b) governs BEHAVIORAL
        # monitor dedup. True = "per-bucket" (round-7 R7-F-2 reading,
        # DEFAULT); False = "strict" (at most ONE further increment
        # per transform type per encounter beyond the first). Read
        # ONLY inside _monitor_behavior_evidence.
        self.dedup_per_bucket = config.dedup != "strict"
        # Wave-3 cure routes (LearnerConfig.routes; wave-2 evaluation
        # Section 5 / registry Q-1 remaining routes). Empty (default)
        # = the wave-2 gated build. Each letter is independently
        # ablatable; wiring happens after the pool is created below.
        self.routes: set[str] = set(config.routes or "")
        # RU-VAR-1 (AUTHOR-FLAGGED variant; --consolidation): "pairwise"
        # (default) = the current build; "runnerup" = concept-tier peer
        # consolidation via parallel ruling-#13 runner-up adequacy
        # monitors + the three-way comparison over prequential records
        # at encounter closes (readings in RU-FILL-1).
        self.consolidation: str = getattr(config, "consolidation",
                                          "pairwise")
        # TRK2-FILL-1 (AUTHOR-FLAGGED; --context-floor): context-tier
        # incumbent evidence floor at the acquisition boundary
        # (final-report 3.2 / W2R-7). False (default) = the R8/R9
        # build, byte-identical. Read ONLY in _context_step.
        self.context_floor: bool = bool(getattr(config, "context_floor",
                                                False))
        # SCREEN-1 attribution matrix (final-report 3.1 NEXT STEPS;
        # ledger SCR-FILL-1/2/3, AUTHOR-FLAGGED). arm = what evidence
        # a pair monitor may consume ("a" pairwise-commit = default,
        # byte-identical); levers = "basis" (N-ary co-activation
        # participant basis) and "suff" (per-channel ledger-grain fire
        # sufficiency), combinable.
        # PREP-2 (SCR2-FILL-1): arm "c" is REDEFINED -- runner-up
        # monitors as the single species, per-channel expressive
        # refutation, RU-FILL-2 refit verdict; the SCREEN-1 "c"
        # (sharing-state license) is preserved as "cstate" so the
        # completed screen1-tt-c-* cells stay reproducible.
        self.arm: str = getattr(config, "arm", "a") or "a"
        self.levers: set[str] = {s for s in
                                 (getattr(config, "levers", "") or ""
                                  ).split("+") if s}
        # PREP-2 levers (SCR2-FILL-2/3, AUTHOR-FLAGGED; separate flags,
        # both default off = byte-identical): lever_basis widens the
        # concept-tier record basis (relational + context
        # participation, captured at commit); lever_suff makes the
        # consolidation fire decide on the certified subset when the
        # certified-SHARED channels pay the node price.
        self.lever_basis: bool = bool(getattr(config, "lever_basis",
                                              False))
        self.lever_suff: bool = bool(getattr(config, "lever_suff",
                                             False))
        # Last step() valence (the node-price temper term for the
        # SCR2-FILL-3 ripeness route; read only under lever_suff).
        self._last_valence: float = 0.0
        # Per-chain admissible mirror set for arm "b" (the token's
        # co-activation set, refreshed at every commit).
        self._mirror_ids: dict[int, set[int]] = {}
        # Route "e" (W3R-FILL-5, AUTHOR-FLAGGED): the gym-DECLARED
        # regime-modulated feature channels (ExtractorSpec
        # .regime_modulated -- the same set the W4 sidecar publishes;
        # a declared measurement characteristic, not ground truth).
        self._regime_marked: set[str] = (
            {s.name for s in extractor_registry
             if getattr(s, "regime_modulated", False)}
            if "e" in self.routes else set())
        self.background = Background(extractor_registry, relation_registry)
        self.ontology = Ontology()
        self.journal = Journal()
        self.matcher = Matcher(self.ontology, self.background)
        self.matcher._set_v0(config.v0)  # M-1 plumbing (wired round 3)
        # Stage C (IMPL-4): hierarchy-aware matching/acquisition wiring.
        # hierarchy.py (IMPL-1) may not be landed yet; every path below
        # is guarded so an ontology with NO hierarchy structure behaves
        # exactly as the carried learner (Stage A twin discipline), and
        # mode "b-flat" (KPI W9 ablation twin) disables the machinery
        # entirely: no fresh-child rungs, no nomination, no
        # encounter-close arbitration -- the carried gym-experiment
        # learner.
        self.b_flat = config.mode == "b-flat"
        self.hierarchy = None
        self._arbitrate_encounter = None
        self._hier = None  # the hierarchy module (accumulator classes)
        if not self.b_flat:
            try:  # staged build (LC-1 discipline)
                from . import hierarchy as hier_mod
                from .hierarchy import Hierarchy, arbitrate_encounter
                self.hierarchy = Hierarchy(self.ontology)
                # REM-5(a): attach the Background so descent_bound
                # returns the real B_P (wave-1 ran the FILL-23 +inf
                # fallback for the whole campaign because this
                # attachment was never made -- the scan never pruned).
                self.hierarchy.background = self.background
                self._arbitrate_encounter = arbitrate_encounter
                self._hier = hier_mod
            except ImportError:
                pass
        self.matcher._set_hierarchy(self.hierarchy)
        self.matcher._set_hier_enabled(not self.b_flat)
        # PairMonitorPool (IMPL-3) and the W_over dispatch target
        # (IMPL-1; AMD 4.4/4.5 attribution split): wired here at
        # integration (2026-08-04). All of it gated off under b-flat
        # (the W9 ablation twin = the carried learner).
        self.pair_pool: Optional[Any] = None
        self.on_w_over: Optional[Callable[[int, str, float, int],
                                          None]] = None
        self._w_over: dict[tuple[int, str], Any] = {}
        self._m_adv: dict[int, Any] = {}
        self._placement: dict[tuple[int, str], Any] = {}
        self._placement_checked: set[tuple[int, str]] = set()
        # AMD 7.2/8.3 fresh-evidence licensing for placement reversals:
        # (parent, channel) -> (last executed direction, record count).
        self._placement_moves: dict[tuple[int, str],
                                    tuple[str, int]] = {}
        self.pair_states = merge.PairStateRegistry()
        # RU-VAR-1: a SEPARATE eta registry for the prequential verdict
        # path (its per-evaluation increments live on a different
        # scale than the record route's -- the BUG-1 lesson applied).
        self.ru_pair_states = merge.PairStateRegistry()
        self._ru_last_eval: dict[tuple[int, int], int] = {}
        self._deferred_events: list[EventRecord] = []
        self._pool_moves: list[tuple[str, int, Optional[int]]] = []
        self._pool_clock: int = 0
        self._tenure_nominated: set[tuple[int, int]] = set()
        self._tenure_acc: Optional[dict] = None
        self.tenure_birth: Optional[Any] = None
        self.tenure_rollup: Optional[Any] = None
        self._TenureBirthMonitor: Optional[Any] = None
        self._ShadowContext: Optional[Any] = None
        self._tb_shadow: Optional[Any] = None
        if not self.b_flat:
            try:  # staged build (LC-1 discipline)
                from .shadow_monitors import (PairMonitorPool,
                                              TenureBirthMonitor,
                                              TenureRollup)
                from .contexts import ShadowContext
                self.pair_pool = PairMonitorPool(self.ontology,
                                                 self.hierarchy)
                self.pair_pool.executor = self._pair_executor
                # Wave-3 cure routes b/c/d (pool-level switches).
                if "b" in self.routes:
                    from .shadow_monitors import ALPHA_E, cold_start_len
                    self.pair_pool.cold_start = cold_start_len(ALPHA_E)
                if "c" in self.routes:
                    # W3R-FILL-3: AMD 3.1 familiarity unit (>= 2, the
                    # INT-FILL-1/INT-FILL-2 constant-free floor).
                    self.pair_pool.familiarity_floor = 2
                if "d" in self.routes:
                    self.pair_pool.dedup_rearm = True
                if "f" in self.routes:
                    # TRK3-FILL-1 (AUTHOR-FLAGGED; track-3 closeout):
                    # SM-21 challenge-death quorum additionally read
                    # at the SMD 2.8 per-channel grain (one certified
                    # DIVERGENT channel with both home-direction
                    # crossings) -- the pooled pair-level D wealths
                    # sum heterogeneous channels and are structurally
                    # uncrossable on partially-divergent pairs.
                    self.pair_pool.channel_grain_challenge = True
                # RU-VAR-1: reroute concept-tier peer nominations to
                # directional runner-up monitors; masses = the same
                # frozen commit-time population the ruling-#13
                # monitors freeze (LC-8).
                if self.consolidation == "runnerup":
                    self.pair_pool.runnerup_mode = True
                    self.pair_pool.ru_masses_fn = self._ledger_masses
                # SCREEN-1 arms/levers (pool-level switches).
                if self.arm == "b":
                    self.pair_pool.mirror_mode = "event"
                elif self.arm == "cstate":
                    # The SCREEN-1 "c" reading, renamed (SCR2-FILL-1).
                    self.pair_pool.mirror_mode = "state"
                elif self.arm == "c":
                    # PREP-2 ARM C (SCR2-FILL-1, AUTHOR-FLAGGED):
                    # runner-up monitors as the SINGLE species on the
                    # concept peer tier (RU-VAR-1 plumbing reused; the
                    # RU-FILL-2 refit-pooled-predictive three-way is
                    # the verdict), made per-channel expressive: a
                    # refutation marks only the responsible channels
                    # (the TRK3-FILL-1 grain) instead of killing the
                    # pair. Carries the TRK3-FILL-1 distinctness-
                    # budget caveat; budget reported every run
                    # (dump_ontology + K17 note).
                    self.pair_pool.runnerup_mode = True
                    self.pair_pool.ru_masses_fn = self._ledger_masses
                    self.pair_pool.ru_channel_refutation = True
                if "suff" in self.levers:
                    self.pair_pool.ledger_grain_fire = True
                # PREP-2 levers (pool-level switches; SCR2-FILL-3).
                if self.lever_suff:
                    self.pair_pool.suff_fire = True
                    self.pair_pool.node_price_fn = self._node_price
                self._TenureBirthMonitor = TenureBirthMonitor
                self._ShadowContext = ShadowContext
                self.tenure_rollup = TenureRollup()
            except ImportError:
                pass
            self.on_w_over = self._dispatch_w_over
        self.scene_layer = SceneLayer(config.m_att)
        self.ctx_matcher = ContextMatcher(self.ontology, self.background)
        self.predictor = Predictor(self.ontology, self.background)
        self.rollup = ConceptRollup()
        # Per-PAIR Lambda cache + eta registry (spec 8.3; round-2 BUG-1
        # fix -- round 1 held one global merge.Hysteresis here, which
        # made eta measure cross-pair Lambda dispersion and suppressed
        # every merge).
        self.hysteresis = merge.PairHysteresis()
        # Context-tier pair registry (round 4, context-merge backstop,
        # IC-F1-20(v)): a SEPARATE PairHysteresis -- concept and context
        # ids collide numerically (the BUG-11 lesson), so the registries
        # never share keys.
        self.ctx_hysteresis = merge.PairHysteresis()
        # Round 5 (R4-V-4 cure): per detector-birth snapshots of every
        # live context's Lambda basis, so context-merge tests that would
        # reverse a split adjudicate on POST-SPLIT streams only (spec
        # 8.3 reversals-pay-with-fresh-evidence, made real).
        self.ctx_split_registry = merge.SplitEvidenceRegistry()

        # Tracking / context state (arch 4.1, IC-1).
        self.tracks: list[Track] = []
        self.active_context: Optional[int] = None
        self.ctx_monitor: Optional[Any] = None
        self.prev_action: Optional[str] = None
        self._prev_member_set: set[int] = set()  # within-tenure, IC-11
        # F1-A round 3: context-chain journal tags (negative ints below
        # the scene sentinel -1, one per chain, IC-F1-6) and the pooled
        # scene-reading state for scene value/delta evidence (part A).
        self._ctx_chain_next: int = -2
        self._prev_scene_values: dict[str, float] = {}
        self._have_prev_scene: bool = False
        self._tick_transform_outcomes: list[tuple[int, str, float]] = []

        # Episode state (IC-1): confusion pairs (spec 8.3), commit gating
        # (spec 6.3), start tick for the 500-tick safety valve.
        self._confusions: set[tuple[int, int]] = set()
        # Context-tier confusion pairs (round 4: two contexts both beat
        # nu_K on one snapshot; tested at episode commit, spec 8.3 one
        # level up).
        self._ctx_confusions: set[tuple[int, int]] = set()
        self._gating: dict[int, bool] = {}
        self._episode_start: int = 0
        self.episode_valve_hits: int = 0  # logged via dump_ontology (IC-1)

        self._tick_no: int = 0
        self._cur_chain: int = 0
        self._next_chain: int = 1
        self._att_clock: int = 0  # global attendance-event clock (E4, IC-16)
        self.on_event: Optional[Callable[[EventRecord], None]] = None

    # ------------------------------------------------------------------
    # the tick loop
    # ------------------------------------------------------------------

    def tick(self, scene: LearnerScene) -> TickOutput:
        self._tick_no += 1
        t = self._tick_no
        out = TickOutput()
        events: list[EventRecord] = out.events
        valence = scene.valence
        # SCR2-FILL-3: the node-price temper term for the suff-lever
        # ripeness route (read only by _node_price under lever_suff).
        self._last_valence = valence

        # -- step 1: background sculpt per bound token (spec 2.1; never
        # journaled -- global statistics, not generality sculpts).
        for tok in scene.tokens:
            self.background.sculpt_token(_present_types(tok.features))

        # F1-A part A (round 3): pooled scene readings -- x_f = mean over
        # attended tokens of channel f, ONE datum per (type, snapshot);
        # pooled delta d_f = x_f(t) - x_f(t-1) when both snapshots carry
        # the channel (deltas run across tenure boundaries: they are a
        # property of the world stream, IC-F1-3).
        scene_values: dict[str, float] = {}
        sums: dict[str, tuple[float, int]] = {}
        for tok in scene.tokens:
            for ftype, (present, val) in tok.features.items():
                if present and val is not None:
                    s, n = sums.get(ftype, (0.0, 0))
                    sums[ftype] = (s + val, n + 1)
        for ftype, (s, n) in sums.items():
            scene_values[ftype] = s / n
        scene_deltas: dict[str, float] = {
            f: x - self._prev_scene_values[f]
            for f, x in scene_values.items()
            if f in self._prev_scene_values}
        self._tick_transform_outcomes = []

        # -- step 2: weight pass, once per token (spec 2.2, 3.2).
        weights = [self.background.token_weights(_present_types(tok.features))
                   for tok in scene.tokens]

        # -- steps 3-4: candidates + scene insertion (spec 2.3-2.4).
        # M-1 plumbing, wired round 3 (R3-L1): rounds 1-2 never called
        # _set_active_context, so the scan's priming, count-ladder, and
        # relation terms were silently 0 and the BUG-6 localized prior
        # would have had no context to localize to. The active context
        # at scan time is the PREVIOUS tick's committed context (the
        # context argmax runs at step 6e), which is spec 2.3/3.1's
        # active context.
        self.matcher._set_active_context(self.active_context)
        # REM-5(a): descent bounds are recomputed lazily each tick from
        # live q_f / w_e state; that state is frozen for the scan phase
        # (background sculpts ran in step 1; edge/structure sculpts run
        # in steps 5+), so a per-tick cache is never stale.
        if self.hierarchy is not None:
            self.hierarchy.reset_descent_cache()
        fast_path = self._fast_path_concepts()
        live = list(self.tracks)
        anchored: list[tuple[int, Interpretation]] = []
        per_token_interps: list[list[Interpretation]] = []
        total_scored = 0
        for idx, tok in enumerate(scene.tokens):
            # M-2 contract (R3-L2): the caller passes the relations
            # involving the CURRENT token; the matcher scores those
            # whose other endpoint is already anchored (IC-10).
            tok_rels = [r for r in scene.relations
                        if r.i == idx or r.j == idx]
            interps, n_scored = self.matcher.interpretations(
                tok, weights[idx], live, fast_path, anchored,
                tok_rels, valence)
            total_scored += n_scored
            provisional = self.scene_layer.insert(idx, interps)
            anchored.append((idx, provisional))
            per_token_interps.append(interps)

        # -- steps 6a-b: snapshot close, exact binding + repair (spec 2.6).
        verdicts = self.scene_layer.close_snapshot(live)

        # -- steps 5 + 6d per bound token: resolution, sculpts, monitors,
        # novelty acquisition (LC-2: resolution needs the binding, so it
        # runs right after close under IC-3's compressed cadence).
        unexplained: dict[int, Any] = {}
        bound_chain_ids: set[int] = set()
        for v in verdicts:
            tok = scene.tokens[v.token_idx]
            interps = per_token_interps[v.token_idx]
            nov_w = self._novelty_weight(interps)
            interp = v.interpretation

            if interp.kind == "track":
                tr = self._track_by_id(
                    interp.track_id if interp.track_id is not None
                    else v.chain_id)
                if tr is None:
                    continue  # binding to a track that died this tick
                new_track = False
            elif interp.kind == "concept":
                cid0 = self.ontology.resolve(interp.concept_id)
                tr = self._new_track(cid0, tok, t)
                new_track = True
            elif interp.kind == "fresh_child":
                # AMD 5.1/5.2 rule 1 (DECISION 20): the fresh-child rung
                # is LIKELIHOOD-IDENTICAL to matching P at token grain,
                # so TOKEN GRAIN COMMITS TO THE KIND; the hypothesis is
                # decided at encounter close (arbitration). The track is
                # armed so _close_encounter runs the AMD 5.2 comparison.
                pid0 = self.ontology.resolve(interp.parent_id)
                tr = self._new_track(pid0, tok, t)
                tr.fresh_child_armed = True
                new_track = True
            else:  # "novelty" won the argmax -> one-shot concept (spec 5)
                tr = self._acquire_novelty(tok, v, interps, nov_w, valence,
                                           t, events)
                new_track = True

            cid = self.ontology.resolve(tr.concept_id)
            bound_chain_ids.add(tr.chain_id)

            if interp.kind != "novelty":
                ru_id, ru_score = self._runner_up(interps, interp)
                # CO-ACTIVATION (AMD 3 trigger; SMD 2.9 nomination
                # condition, logged where it is computed): winner and
                # runner-up BOTH individually outscore the reserved
                # novelty hypothesis (the flat reserved rung, FILL-24).
                coact = (ru_id is not None and ru_score is not None
                         and ru_id != cid
                         and interp.weight > nov_w and ru_score > nov_w)
                # SCR-LOG-1 (pure logging, every cell) + the "basis"
                # lever's participant set: EVERY scored candidate that
                # outscores the reserved novelty rung. The top-two
                # reading SM-8 implements today is the |set| == 2
                # special case of this set.
                coact_set = sorted(
                    {self.ontology.resolve(it.concept_id)
                     for it in interps
                     if it.kind != "novelty" and it.concept_id is not None
                     and it.weight > nov_w})
                if coact and interp.weight > nov_w and cid not in coact_set:
                    coact_set.append(cid)  # committed track rung
                # SCR2-LOG-1 (pure logging, every cell; author's
                # instrumentation note): co-activation SETS of size
                # >= 3 -- three or more concepts contending on one
                # token. No decision surface reads this event.
                if len(coact_set) >= 3:
                    events.append(CoactSetLogged(
                        tick=t, token_idx=v.token_idx,
                        committed_id=cid,
                        member_ids=sorted(coact_set)))
                events.append(MatchCommitted(
                    tick=t, token_idx=v.token_idx, chain_id=tr.chain_id,
                    concept_id=cid, score=interp.weight,
                    score_novelty=nov_w, runner_up_id=ru_id,
                    runner_up_score=ru_score,
                    n_candidates_scored=len(interps),
                    via_fast_path=interp.via_fast_path,
                    committed_parent_id=self._matching.parent_id_of(
                        self.ontology, cid),
                    coactivation=coact,
                    n_above_novelty=len(coact_set)))
                if coact:
                    # SM-8: at most ONE pair per co-activation event
                    # (top two only); an ancestor pair routes to the
                    # dissolution monitor at the pool (AMD 3.1).
                    # LEVER "basis" (SCR-FILL-2, AUTHOR-FLAGGED): the
                    # N-ary reading nominates every admissible pair
                    # inside the co-activation SET instead.
                    if "basis" in self.levers and len(coact_set) > 2:
                        for ii in range(len(coact_set)):
                            for jj in range(ii + 1, len(coact_set)):
                                self._nominate_pair(coact_set[ii],
                                                    coact_set[jj],
                                                    "coactivation", t)
                    else:
                        self._nominate_pair(cid, ru_id, "coactivation", t)
                    # ARM b: this token's co-activation set is the
                    # admissible mirror set for the evidence events
                    # this binding produces. ARM c: the same event
                    # advances the pair's sharing-state license.
                    if self.arm == "b":
                        self._mirror_ids[tr.chain_id] = {
                            x for x in coact_set if x != cid}
                    elif (self.arm == "cstate"
                          and self.pair_pool is not None):
                        # The SCREEN-1 "c" reading (SCR2-FILL-1
                        # rename): sharing-state license advance.
                        enc = self._enc_id(tr)
                        if "basis" in self.levers:
                            partners = [x for x in coact_set if x != cid]
                        else:
                            partners = [ru_id]
                        for pid in partners:
                            self.pair_pool.note_coactivation(
                                "concept", self.ontology.resolve(cid),
                                self.ontology.resolve(pid), enc)
                elif self.arm == "b":
                    self._mirror_ids.pop(tr.chain_id, None)

            self._record_confusion(interps, nov_w)

            # First binding per encounter = one attendance event (E4);
            # journaled, committed at episode close. Learner owns ALL
            # AttendanceLedger calls (LC-4). Novelty births are excluded
            # here: their founding on_created + on_first_binding pair is
            # applied ATOMICALLY inside _acquire_novelty (R5-G-1 fix --
            # E4 reads the acquisition as one event: the N1~ increment
            # AND the first attendance; splitting them leaves a window
            # where p_new reads exactly 1).
            if new_track and interp.kind != "novelty":
                self._att_clock += 1
                self.ontology.concept_ledger.on_first_binding(
                    cid, self.active_context)
                self.journal.record_ledger_event(tr.chain_id, cid,
                                                 self.active_context)

            # Monitor feature/absence evidence against the committed view
            # (spec 6.1; R4 dedup is the monitor's, keyed by event_key).
            # The frozen view is returned for reuse by the behavioral
            # feed below (BUG-14 fix, round 7): both evidence species
            # score the SAME committed null.
            frozen_view = self._monitor_feature_evidence(tr, cid, tok)
            # Pair monitors cross-score the SAME deduplicated evidence
            # read-only (SM-4/SM-6); dedup re-arms per FILL-1 encounter.
            self._feed_pool_features(tr, cid, tok)

            # -- step 5: settle the open prediction against this
            # observation (spec 2.5, 7.3); failed channels feed the
            # escape locus as unexplained deltas (spec 5.1).
            un_deltas: dict[str, float] = {}
            un_mispred: dict[str, Any] = {}
            tick_outcomes: dict[str, float] = {}
            if not new_track and tr.open_prediction is not None:
                # W10 provenance of the open prediction's channels
                # (FILL-36): the 4.5 attribution split below routes each
                # resolved outcome by the SOURCE of its assertion.
                prov_map = {c.type: (c.provenance, c.holder_id)
                            for c in tr.open_prediction.channels}
                pred_ctx = tr.open_prediction.context_id
                # Transform presence decay on touch (spec 8.2 R1;
                # round-2 BUG-3 fix): resolve() sculpts the asserted
                # stored transforms' presence counts, so they decay
                # here first, on the same lazy clock as every other
                # presence. Synthetic transforms (pooled rungs, the
                # persistence L6) are never sculpted and never decayed,
                # mirroring resolve()'s own sculpt guard. Inherited
                # non-synthetic transforms are the HOLDER's objects:
                # they decay here and are sculpted at the holder by
                # resolve() (AMD 4.3 sharing, FILL-36(c)).
                for ttype in sorted(tr.asserted_transforms):
                    tf = tr.asserted_transforms[ttype]
                    if not getattr(tf, "synthetic", False):
                        self._touch_count(tf.presence)
                res = self.predictor.resolve(tr, tok.features, t)
                events.append(res)
                tr.open_prediction = None
                for ch in res.channels:
                    prov, holder = prov_map.get(ch.type, ("own", None))
                    if ch.observed_delta is not None:
                        # F1-A round 3: transform-outcome triples pipe to
                        # the context detector (f1-reference graft; the
                        # 7.3 one-computation rule -- no new measurement).
                        self._tick_transform_outcomes.append(
                            (cid, ch.type, ch.observed_delta))
                        tick_outcomes[ch.type] = ch.observed_delta
                        if prov == "inherited" and holder is not None:
                            # AMD 4.5 attribution (FILL-36(c)): the
                            # outcome of an INHERITED assertion is
                            # PLACEMENT evidence -- it feeds
                            # W_over(child, "t:"+type), never the chain
                            # identity monitor (inherited-channel
                            # surprise must not masquerade as identity
                            # evidence).
                            self._dispatch_w_over_transform(
                                tr, cid, ch.type, ch.observed_delta,
                                holder, pred_ctx)
                        else:
                            # BUG-14 fix (round 7): spec 7.3(b) -- the
                            # SAME resolved outcome becomes the
                            # behavioral increment of the chain's
                            # identity monitor, R4(b)-deduplicated.
                            # Both configs: the theory as written
                            # (spec 6.1/6.3/6.4).
                            self._monitor_behavior_evidence(
                                tr, frozen_view, ch.type,
                                ch.observed_delta)
                        self._feed_pool_transform(tr, cid, ch.type,
                                                  ch.observed_delta)
                    if ch.status == "failed" and ch.observed_delta is not None:
                        if prov == "inherited":
                            # FILL-36(c) single-counting: an inherited
                            # failure is already W_over evidence; the
                            # child's own transform override is born by
                            # the 4.4 band crossing, never by one-shot
                            # escape acquisition.
                            continue
                        un_deltas[ch.type] = ch.observed_delta
                        un_mispred[ch.type] = tr.asserted_transforms.get(
                            ch.type)

            # Match-commit sculpting (spec 8.1; journaled overlays, E7)
            # and unexplained present features for the escape locus.
            # SCR2-FILL-2 (lever "basis"): the committed token's
            # relation observations, per type, ride to the instance
            # record (capture only; None off-lever).
            rel_vals = None
            if self.lever_basis:
                rel_vals = {}
                for r in scene.relations:
                    if r.i == v.token_idx or r.j == v.token_idx:
                        rel_vals.setdefault(r.name, []).append(r.value)
            un_feats = self._sculpt_match(tr, cid, tok, t, tick_outcomes,
                                          rel_values=rel_vals)

            unexplained[v.token_idx] = {
                "chain_id": tr.chain_id, "concept_id": cid,
                "features": un_feats, "deltas": un_deltas,
                "mispredicting": un_mispred,
            }

            tr.last_features = dict(tok.features)
            tr.last_tick_seen = t
            tr.unbound_snapshots = 0

        # Unbound-track bookkeeping and chain death (arch 4.1; G = 1).
        for tr in self.tracks:
            if tr.chain_id not in bound_chain_ids:
                tr.unbound_snapshots += 1
        self._retire_dead_tracks(t, valence, events)

        # -- step 6e: context-level argmax (spec 4.1) then 6c count
        # bookkeeping on the committed context (LC-3 ordering, IC-15).
        (ctx_id, missing_rungs, un_relations, un_scene,
         un_scene_d) = self._context_step(
            verdicts, scene.relations, valence, t, events,
            scene_values, scene_deltas)

        # -- escape-locus acquisition ladder at snapshot close (spec 5.1;
        # scene-level entry keyed -1 carries the committed context, LC-5).
        unexplained[-1] = {
            "context_id": ctx_id,
            "chain_id": (self.ctx_monitor.chain_tag
                         if self.ctx_monitor is not None else None),
            "missing_rungs": missing_rungs,
            "relations": un_relations,
            "scene_values": un_scene,
            "scene_deltas": un_scene_d,
        }
        acq_events = self._acq.escape_locus(
            verdicts, unexplained, self.ontology, self.background,
            self.journal, t)
        events.extend(acq_events)
        self._prev_scene_values = scene_values
        self._have_prev_scene = True

        # -- step 7: predict for every instance bound this tick
        # (spec 2.7, 7.1-7.2) and select the habit action (IC-8, LC-6).
        for tr in self.tracks:
            if tr.last_tick_seen == t:
                pred = self.predictor.emit(tr, ctx_id, t)
                tr.open_prediction = pred
                out.predictions.append(pred)
                events.append(pred)
        out.action = self._habit_action(ctx_id)
        self.prev_action = out.action

        # -- step 8: monitor boundaries, serial discipline: context
        # tenure monitor first (TenureBirthMonitor, SM-15), then the
        # context identity chain, then identity chains by decreasing
        # wealth (spec 2.8, 6.3), then PairMonitorPool verdicts with
        # FILL-2 execution routing (arch Section 2 step 8).
        self._context_monitor_boundary(valence, t, events)
        self._identity_monitor_boundaries(valence, t, events)
        self._pool_boundary(t, events)
        self._placement_checked.clear()

        # -- step 9: episode safety valve (IC-1; switch-triggered commits
        # happen inside _context_step). An episode commit ends the
        # context CHAIN (chain = tenure intersect episode, F1-A): a
        # fresh chain re-freezes the null at the just-committed state.
        if t - self._episode_start >= self.config.episode_commit_cap:
            self.episode_valve_hits += 1
            self._commit_episode(t, valence, events)
            self._start_context_chain(self.active_context)

        # -- always: tick summary (arch 3.1).
        out.assignments = [
            (v.token_idx, e["chain_id"], e["concept_id"])
            for v in verdicts
            if (e := unexplained.get(v.token_idx)) is not None
        ]
        out.context_id = ctx_id
        events.append(TickSummary(
            tick=t,
            n_concepts=len(self.ontology.live_concepts()),
            n_contexts=sum(1 for c in self.ontology.contexts.values()
                           if c.alias_of is None),
            n_tracks=len(self.tracks),
            p_new=self.ontology.concept_ledger.p_new(),
            p_new_ctx=self.ontology.context_ledger.p_new(),
            total_candidates_scored=total_scored))

        if self.on_event is not None:
            for ev in events:
                self.on_event(ev)
        return out

    def dump_ontology(self) -> dict:
        d = self.ontology.dump()
        d["learner_state"] = {
            "tick": self._tick_no,
            "n_tracks": len(self.tracks),
            "active_context": self.active_context,
            "attendance_clock": self._att_clock,
            "episode_valve_hits": self.episode_valve_hits,
            # OD-4: surface the journal's inexact-NG-rollback counter so
            # auditors can see whether approximate rollbacks occurred.
            "approx_ng_rollbacks": self.journal.approx_ng_rollbacks,
        }
        if self.pair_pool is not None:
            d["learner_state"]["pair_pool"] = {
                "monitors_open": len(self.pair_pool.monitors),
                "monitors_opened": self.pair_pool.monitors_opened,
                "alpha_budget": self.pair_pool.alpha_budget(),
                "consolidation_certificates":
                    len(self.pair_pool.consolidation_certificates),
                "distinctness_certificates":
                    len(self.pair_pool.distinctness_certificates),
                "pending_executions":
                    len(self.pair_pool.pending_executions),
            }
            if getattr(self.pair_pool, "runnerup_mode", False):
                # RU-VAR-1 observability (keys present only under the
                # variant so pairwise dumps stay byte-identical).
                d["learner_state"]["pair_pool"]["ru_monitors_open"] = (
                    len(self.pair_pool.ru_monitors))
                d["learner_state"]["pair_pool"]["ru_refuted_pairs"] = (
                    len(self.pair_pool.ru_refuted))
            if getattr(self.pair_pool, "ru_channel_refutation", False):
                # SCR2-FILL-1 (arm "c"): the carried TRK3-FILL-1
                # caveat -- the per-channel distinctness grain BREACHED
                # its K17(iii) budget on the R13 6k confirmation (43
                # SAME-OBJECT closures vs 11.93). The budget and its
                # consumption are REPORTED IN EVERY RUN (this block +
                # the K17 note); keys present only under arm c so
                # every other dump stays byte-identical.
                d["learner_state"]["pair_pool"]["ru_channel_refutation"] = {
                    "distinctness_budget":
                        self.pair_pool.distinctness_budget(),
                    "channel_marks": self.pair_pool.ru_channel_marks,
                    "pairs_marked": len(self.pair_pool.ru_divergent),
                    "caveat": ("TRK3-FILL-1 carried: the per-channel "
                               "grain breached the K17(iii) "
                               "distinctness budget (43 vs 11.93, R13 "
                               "6k confirmation); marks here draw on "
                               "the same budget"),
                }
        return d

    # ------------------------------------------------------------------
    # candidates and tracks
    # ------------------------------------------------------------------

    def _fast_path_concepts(self) -> list[int]:
        """Active context's expected members + episodic-successor
        contexts' expectations (spec 2.3); proposed, never filtering.
        Round 5 R1 (ruling #11): expected members are DERIVED from the
        contexts' aggregated relationships (derived_members), never
        read from ladders."""
        seen: set[int] = set()
        out: list[int] = []
        ctx_ids: list[int] = []
        if self.active_context is not None:
            ctx_ids.append(self.active_context)
            act = self.ontology.contexts.get(self.active_context)
            if act is not None:
                for (_action, succ) in act.successors:
                    ctx_ids.append(succ)
        for kx in ctx_ids:
            # Context alias chains follow the CONTEXT table (round 4;
            # replaces the single-step alias hop).
            node = self.ontology.contexts.get(
                self.ontology.resolve_context(kx))
            if node is None:
                continue
            for cid in node.derived_members():
                rid = self.ontology.resolve(cid)
                if rid not in seen:
                    seen.add(rid)
                    out.append(rid)
        return out

    def _track_by_id(self, chain_id: int) -> Optional[Track]:
        for tr in self.tracks:
            if tr.chain_id == chain_id:
                return tr
        return None

    def _new_track(self, concept_id: int, tok: LearnerToken,
                   t: int) -> Track:
        """Fresh chain: bold commitment starts an identity monitor
        (spec 6.1). Chain ids are learner-allocated (LC-7)."""
        chain = self._next_chain
        self._next_chain += 1
        tr = Track(chain_id=chain, concept_id=concept_id,
                   last_features=dict(tok.features), last_tick_seen=t,
                   encounter_start_tick=t)
        tr.monitor = self._IdentityMonitor(
            chain, concept_id, self.config.alpha_s0,
            self.journal.committed_view(concept_id),
            self._ledger_masses())
        self.tracks.append(tr)
        return tr

    def _ledger_masses(self) -> dict[int, float]:
        """Commit-time population masses for the challenger mixture
        (spec 6.1), derived from the ledger's tempered priors (LC-8)."""
        ledger = self.ontology.concept_ledger
        return {c.concept_id: math.exp(ledger.prior_weight(c.concept_id))
                for c in self.ontology.live_concepts()}

    def _node_price(self, tier: str) -> float:
        """SCR2-FILL-3 (lever "suff"): the tier ledger's own node
        price, log(1/p_new) - log(1 + |v|/v0) -- the EXACT price the
        three-way comparison charges for one node (AMD 2.3); no new
        constant. Wired to PairMonitorPool.node_price_fn only under
        the lever."""
        ledger = (self.ontology.concept_ledger if tier == "concept"
                  else self.ontology.context_ledger)
        p_new = ledger.p_new()
        return (math.log(1.0 / p_new)
                - math.log(1.0 + abs(self._last_valence)
                           / self.config.v0))

    def _retire_dead_tracks(self, t: int, valence: float,
                            events: list[EventRecord]) -> None:
        """Instance end per IC-18: predictions expire, W_end feeds the
        commit gating and the concept rollup (spec 6.5)."""
        dead = self.scene_layer.dead_tracks(self.tracks)
        for tr in dead:
            if tr.open_prediction is not None:
                events.append(self.predictor.expire(tr, t))
                tr.open_prediction = None
            w_end = (tr.monitor.terminal_wealth()
                     if tr.monitor is not None else 0.0)
            self._gating[tr.chain_id] = w_end > 0.0
            cid = self.ontology.resolve(tr.concept_id)
            concept = self.ontology.concepts.get(cid)
            if concept is not None:
                p_new = self.ontology.concept_ledger.p_new()
                self.rollup.accrue(concept, w_end, p_new)
                if self.rollup.fired(concept, self.config.alpha_s0,
                                     valence, self.config.v0):
                    events.append(RollupFired(tick=t, concept_id=cid,
                                              W_C=concept.W_C))
                    self._retrospective_split(concept, tr.chain_id, valence,
                                              t, events)
                    concept.W_C = 0.0  # boundary spent per firing (LC-9)
            # FILL-1: track death ends the encounter -- run the AMD 5.2
            # encounter-close arbitration (fresh-child birth / record
            # routing) after the carried instance-end accounting.
            self._close_encounter(tr, t, valence, events)
            # RU-VAR-1: the prequential consolidation verdicts run at
            # the same boundary (no-op under --consolidation pairwise).
            self._runnerup_close_verdicts(tr, t, valence, events)
            self.tracks.remove(tr)

    # ------------------------------------------------------------------
    # verdict-side helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _novelty_weight(interps: list[Interpretation]) -> float:
        for it in interps:
            if it.kind == "novelty":
                return it.weight
        return 0.0

    def _runner_up(self, interps: list[Interpretation],
                   chosen: Interpretation
                   ) -> tuple[Optional[int], Optional[float]]:
        best_id: Optional[int] = None
        best_w: Optional[float] = None
        chosen_cid = (self.ontology.resolve(chosen.concept_id)
                      if chosen.concept_id is not None else None)
        for it in interps:
            if it.kind == "novelty" or it.concept_id is None:
                continue
            rid = self.ontology.resolve(it.concept_id)
            if rid == chosen_cid:
                continue
            if best_w is None or it.weight > best_w:
                best_id, best_w = rid, it.weight
        return best_id, best_w

    def _record_confusion(self, interps: list[Interpretation],
                          nov_w: float) -> None:
        """Confusion event = two structures both beat novelty on one token
        (spec 8.3); merge tests run at episode commit."""
        winners = sorted(
            {self.ontology.resolve(it.concept_id): it.weight
             for it in interps
             if it.concept_id is not None and it.weight > nov_w}.items(),
            key=lambda kv: -kv[1])
        if len(winners) >= 2:
            a, b = winners[0][0], winners[1][0]
            # AMD 3.1 admissibility (Stage C): ancestor pairs are
            # PLACEMENT questions, never sameness questions -- they must
            # not feed the merge test (their evidence bases overlap:
            # the ancestor's lazy union contains the descendant's
            # records). They route to the dissolution monitor via the
            # nomination feed instead. Flat ontologies: always False,
            # carried behavior.
            if a != b and not self._matching.is_ancestor_pair(
                    self.ontology, a, b):
                self._confusions.add((min(a, b), max(a, b)))

    def _acquire_novelty(self, tok: LearnerToken, v: Verdict,
                         interps: list[Interpretation], nov_w: float,
                         valence: float, t: int,
                         events: list[EventRecord]) -> Track:
        """Novelty won the token argmax: the acquired structure IS the
        winning hypothesis's posterior (spec 5.2), then the near-spawn
        merge test against the argmax runner-up (spec ledger)."""
        chain = self._next_chain  # allocated by _new_track below
        concept = self._acq.acquire_concept(
            tok, self.ontology, self.background, self.journal, chain, t)
        cid = concept.concept_id
        # The acquired structure IS the winning hypothesis (spec 5.2), so
        # the verdict resolves to it: patched in place BEFORE the
        # same-snapshot context argmax and context birth run, which read
        # verdict concept ids for membership counts (IC-20c). Without
        # this the newborn concepts are invisible to the context layer
        # and every fresh roster births an empty context. IG-3.
        v.interpretation.concept_id = cid
        # LC-4 single owner (R5-G-1 fix): the acquisition event is ONE
        # ledger event pair per E4 -- the N1~ increment (on_created) and
        # the founding attendance (on_first_binding) -- applied
        # atomically BEFORE anything (e.g. _new_track's monitor masses)
        # reads the ledger, so p_new never reads a half-applied birth.
        self.ontology.concept_ledger.on_created(cid)
        self._att_clock += 1
        self.ontology.concept_ledger.on_first_binding(
            cid, self.active_context)
        self.journal.record_ledger_event(chain, cid, self.active_context)
        tr = self._new_track(cid, tok, t)
        best_id, best_w = self._runner_up(interps, v.interpretation)
        events.append(NoveltyWon(
            tick=t, token_idx=v.token_idx, chain_id=tr.chain_id,
            new_concept_id=cid, score_novelty=nov_w,
            best_existing_id=best_id, best_existing_score=best_w))
        if best_id is not None:
            if self.b_flat or self._hier is None:
                # Carried two-way near-spawn merge test (B-FLAT twin,
                # arch Section 1 IMPL-2 note). Round 9 (T-7):
                # test_log=events -- one merge_test event per test.
                mev = self._merge.near_spawn_test(
                    self.ontology, cid, best_id, self.background,
                    self.hysteresis, valence, self.config.v0,
                    self.journal, t, test_log=events)
                if mev is not None:
                    events.append(mev)
            else:
                # Stage B record route: three-way/four-way comparison
                # at the carried near-spawn call site (FILL-2), plus
                # the SM-8 near-spawn nomination.
                self._record_route(cid, best_id, valence, t, events,
                                   "near_spawn")
                self._nominate_pair(cid, best_id, "near_spawn", t)
        return tr

    def _monitor_feature_evidence(self, tr: Track, cid: int,
                                  tok: LearnerToken) -> Optional[Any]:
        """Per-binding evidence for the chain's identity monitor
        (spec 6.1): null = the committed concept's edge terms (spec 3.1
        forms via edges.py), alternative = the background, whose LLR is 0
        by construction (spec 0.1). Dedup (R4) is the monitor's.
        Returns the FrozenConceptView (committed null) for reuse by the
        behavioral feed this tick (BUG-14 fix, round 7), or None when
        no monitor/concept exists."""
        if tr.monitor is None:
            return None
        concept = self.ontology.concepts.get(cid)
        if concept is None:
            return None
        # BUG-13 fix (round 5, same defect class as monitors.rearbitrate):
        # committed_view returns a mask DICT, so the old
        # getattr(cview, "feature_edges") was ALWAYS None and the null
        # scored LIVE (unmasked) edges -- spec 6.1 requires the committed
        # state with all uncommitted overlays masked.
        frozen = self._FrozenConceptView(
            concept, self.journal.committed_view(cid))
        edge_map = frozen.feature_edges
        present = set(_present_types(tok.features))
        for ftype in present:
            edge = edge_map.get(ftype)
            if edge is None:
                continue  # acquisition evidence, not identity evidence
            null_ll = self._edges.present_gain(
                edge, _value(tok.features, ftype),
                self.background.q_f(ftype), self.background.log_p0(ftype),
                self.background.sigma_f(ftype))
            tr.monitor.update(("feature", ftype), null_ll,
                              {"background": 0.0})
        for ftype, edge in edge_map.items():
            if ftype in present or edge.w_e < 0.5:
                continue
            null_ll = self._edges.absent_term(edge,
                                              self.background.q_f(ftype))
            tr.monitor.update(("absence", ftype), null_ll,
                              {"background": 0.0})
        return frozen

    def _monitor_behavior_evidence(self, tr: Track, frozen_view: Any,
                                   ttype: str, delta: float) -> None:
        """BUG-14 fix (round 7): spec 7.3(b) -- the resolved outcome's
        likelihood becomes the behavioral increment of the chain's
        identity monitor, deduplicated per spec 6.1 R4(b): the first
        resolution of each transform type per encounter scores under
        key ("behavior", ttype); a later outcome scores again ONLY when
        it CHANGES to a delta bucket not already scored this encounter,
        under a key carrying the bucket (the monitor's documented
        contract: the caller encodes the change rule as a distinct
        key). Bucket width = max(Delta_f, sigma_f) on the delta channel
        (IC-F1-4, the recorded fill for spec 6.1's undefined bucket;
        R7-F-2 records reuse here). Null = the committed (frozen)
        view's smoothed transform predictive crit*St + (1-crit)*bg vs
        background (monitors._transform_ratio -- the same scoring
        re-arbitration uses, spec 6.3); alternatives = {"background":
        0.0}, the feature-evidence convention. A type with NO transform
        on the committed view is acquisition evidence, not identity
        evidence -- skipped, mirroring the missing-edge skip above
        (R7-F-3). Round 8 (R8-C-1, decision D5): config.dedup selects
        between the two grammatical readings of the R4(b) sentence --
        "per-bucket" (above; default) vs "strict" (at most one further
        increment per type per encounter beyond the first)."""
        mon = tr.monitor
        if mon is None or frozen_view is None:
            return
        has_type = any(tf.transform_type == ttype
                       for tf in frozen_view.transforms.values())
        if not has_type:
            return  # acquisition evidence, not identity evidence
        width = self.background.bucket_width(ttype)
        bucket = int(round(delta / width)) if width > 0.0 else 0
        scored = mon.behavior_buckets.get(ttype)
        if scored is None:
            key = ("behavior", ttype)  # R4(b) first resolution
        elif (bucket != mon.behavior_last.get(ttype)
                and bucket not in scored
                and (self.dedup_per_bucket or len(scored) < 2)):
            # R8-C-1 (decision D5): under the STRICT R4(b) reading a
            # type may spend at most ONE outcome-change increment per
            # encounter beyond the first resolution (len(scored)
            # counts increments spent: first resolution + each change
            # increment adds exactly one distinct bucket). Under the
            # per-bucket reading (default; round-7 R7-F-2) every
            # distinct unscored bucket may score once.
            key = ("behavior#%d" % bucket, ttype)  # outcome-change key
        else:
            mon.behavior_last[ttype] = bucket
            return  # dwell / strict-cap spent: no further increment
        null_ll = self._transform_ratio(frozen_view, ttype, delta,
                                        self.background)
        mon.update(key, null_ll, {"background": 0.0})
        mon.behavior_buckets.setdefault(ttype, set()).add(bucket)
        mon.behavior_last[ttype] = bucket

    def _sculpt_match(self, tr: Track, cid: int, tok: LearnerToken,
                      t: int, outcomes: Optional[dict[str, float]] = None,
                      rel_values: Optional[dict[str, list[float]]] = None
                      ) -> dict[str, Optional[float]]:
        """Sculpt on committed match (spec 8.1), all journaled (E7);
        instance record written immediately (instance-first, spec 0.5).
        Returns present types with no edge on C (escape-locus food).
        Decay is applied lazily on touch (spec 8.2, IC-16)."""
        concept = self.ontology.concepts.get(cid)
        if concept is None:
            return {}
        unexplained: dict[str, Optional[float]] = {}
        present = set(_present_types(tok.features))
        for ftype in present:
            edge = concept.feature_edges.get(ftype)
            x = _value(tok.features, ftype)
            if edge is None:
                # AMD 4.3 (Stage C): a channel the committed node reads
                # through an ancestor sculpts the NEAREST HOLDER's edge,
                # once (exactly-once, AMD 8); the override divergence
                # accumulator advances simultaneously (AMD 4.4, via the
                # 4.5 attribution dispatch). Flat ontologies have no
                # ancestors and take the carried path verbatim.
                holder = self._inherited_holder(concept, ftype)
                if holder is not None:
                    self._sculpt_inherited(tr, cid, holder[0], holder[1],
                                           ftype, x)
                    continue
                # AMD 8 exactly-once: a channel held by a live CHILD is
                # family-held -- the kind must not re-acquire it (the
                # devolve/re-acquire war measured in the integration
                # smoke); the observation reaches the child through
                # encounter-close record routing (AMD 5.2).
                if not self.b_flat and self._child_holds(cid, ftype):
                    continue
                unexplained[ftype] = x
                continue
            sigma = self.background.sigma_f(ftype)
            self._touch_edge(edge, sigma,
                             self._founding_presence(concept, ftype))
            # One-shot-edge confirmation ledger at the edge's first test
            # (E3, LC-10): the pre-update birth state is (2, 1).
            if (edge.presence.a, edge.presence.b) == (2.0, 1.0):
                self.background.confirm_edge_type(ftype, True)
            # Provenance update from the ratios matching computes (E3).
            q_f = self.background.q_f(ftype)
            log_ratio = math.log(max(edge.presence.crit(), 1e-300) / q_f)
            if x is not None and edge.ng is not None:
                log_ratio += (edge.ng.logpdf(x, sigma)
                              - self.background.log_p0(ftype))
            pre_w = self._edges.provenance_update(edge, log_ratio)
            # BUG-10 fix (round 4): the mutated state object rides as the
            # edge-key tail (journal.py convention) so rollback is REAL.
            # Rounds 1-3 passed bare descriptor tuples here; target was
            # None and every concept-tier restore silently no-opped
            # (IC-F1-11). Descriptor heads are unchanged, so
            # committed_view keys are identical.
            self.journal.record_edge(tr.chain_id, cid,
                                     ("feature", ftype, "w_e", edge),
                                     pre_w, None)
            pre = edge.presence.observe(True)
            self.journal.record_edge(tr.chain_id, cid,
                                     ("feature", ftype, "presence",
                                      edge.presence),
                                     pre, True)
            if x is not None and edge.ng is not None:
                pre_ng = edge.ng.update(x, sigma)
                self.journal.record_edge(tr.chain_id, cid,
                                         ("feature", ftype, "ng", edge.ng),
                                         pre_ng, x)
        for ftype, edge in concept.feature_edges.items():
            if ftype in present:
                continue
            # Absence observations are touches too (spec 8.2, R1); the
            # NG half is untouched here when ng is None (sigma unused).
            # Touch-then-birth-state-check order matches the present
            # loop above.
            self._touch_edge(
                edge,
                self.background.sigma_f(ftype) if edge.ng is not None
                else 0.0,
                self._founding_presence(concept, ftype))
            if (edge.presence.a, edge.presence.b) == (2.0, 1.0):
                self.background.confirm_edge_type(ftype, False)  # LC-10
            pre = edge.presence.observe(False)
            self.journal.record_edge(tr.chain_id, cid,
                                     ("feature", ftype, "presence",
                                      edge.presence),
                                     pre, False)
        # BUG-14 fix (round 7): the record carries this tick's resolved
        # transform outcomes (spec 6.3 record enumeration: "features
        # with values, relationships, transform outcomes"), so
        # re-arbitration shadows/rivals and record materialization
        # (monitors._record_events, _materialize_from_records,
        # _replay_into -- all already outcome-aware) see behavior.
        rec = InstanceRecord(
            tick=t, chain_id=tr.chain_id, features=dict(tok.features),
            transform_outcomes=dict(outcomes or {}))
        # SCR2-FILL-2 (lever "basis", AUTHOR-FLAGGED): capture the
        # instance's relational participation (this tick's relation
        # observations involving the committed token, per type) and
        # context participation (the resolved active context) onto the
        # record as capture-time ATTRIBUTES (not dataclass fields --
        # the ontology dump and every off-lever surface stay
        # byte-identical; readers use getattr). This is the fidelity
        # repair toward the tex: "the concept instances ... also
        # contribute their known relationships and previous
        # behaviors". Off-lever, nothing is captured.
        if self.lever_basis:
            if rel_values:
                rec._rel_values = {k: list(v)
                                   for k, v in rel_values.items() if v}
            if self.active_context is not None:
                rec._ctx_part = self.ontology.resolve_context(
                    self.active_context)
        concept.instances.append(rec)
        while len(concept.instances) > self.config.retained_cap:
            concept.instances.pop(0)  # FIFO cap, IC-7
        return unexplained

    # ------------------------------------------------------------------
    # hierarchy: inherited sculpts, encounter close, nomination
    # (Stage C, IMPL-4: AMD 4.3-4.5, 5.2; SM-8; FILL-1)
    # ------------------------------------------------------------------

    def _child_holds(self, cid: int, ftype: str) -> bool:
        """Does any live child of cid hold its own edge on ftype?"""
        for kid in self._matching.live_children_of(self.ontology, cid):
            child = self.ontology.concepts.get(kid)
            if child is not None and ftype in child.feature_edges:
                return True
        return False

    def _inherited_holder(self, concept: Any, ftype: str
                          ) -> Optional[tuple[int, Any]]:
        """Nearest ancestor actively holding ftype (AMD 4.1 resolution
        order), or None. Flat concepts (no parent_link) return None
        immediately -- the carried behavior."""
        if getattr(concept, "parent_link", None) is None:
            return None
        for aid in self._matching.ancestors_of(self.ontology,
                                               concept.concept_id):
            node = self.ontology.concepts.get(aid)
            if node is None:
                continue
            edge = node.feature_edges.get(ftype)
            if edge is not None and edge.w_e >= 0.5:
                return (aid, edge)
        return None

    def _sculpt_inherited(self, tr: Track, child_id: int, holder_id: int,
                          edge: Any, ftype: str,
                          x: Optional[float]) -> None:
        """Sculpt an INHERITED channel's edge at its holder (AMD 4.3:
        the update is thereby shared with every descendant), journaled
        under the holder; and dispatch the W_over increment (AMD 4.4)
        through the 4.5 attribution split -- inherited-channel evidence
        is PLACEMENT evidence (IMPL-1's accumulator), never identity
        evidence."""
        sigma = self.background.sigma_f(ftype)
        holder = self.ontology.concepts.get(holder_id)
        if holder is None:
            return
        self._cur_chain = tr.chain_id
        self._touch_edge(edge, sigma,
                         self._founding_presence(holder, ftype))
        q_f = self.background.q_f(ftype)
        log_ratio = math.log(max(edge.presence.crit(), 1e-300) / q_f)
        if x is not None and edge.ng is not None:
            log_ratio += (edge.ng.logpdf(x, sigma)
                          - self.background.log_p0(ftype))
        pre_w = self._edges.provenance_update(edge, log_ratio)
        self.journal.record_edge(tr.chain_id, holder_id,
                                 ("feature", ftype, "w_e", edge),
                                 pre_w, None)
        pre = edge.presence.observe(True)
        self.journal.record_edge(tr.chain_id, holder_id,
                                 ("feature", ftype, "presence",
                                  edge.presence),
                                 pre, True)
        if x is not None and edge.ng is not None:
            pre_ng = edge.ng.update(x, sigma)
            self.journal.record_edge(tr.chain_id, holder_id,
                                     ("feature", ftype, "ng", edge.ng),
                                     pre_ng, x)
        if self.on_w_over is not None and x is not None:
            self.on_w_over(child_id, ftype, x, holder_id)

    def _route_a_seed(self) -> float:
        """W3R-FILL-1 (route "a", amends INT-FILL-7): the SM-2
        founding-noise pair seed for channels whose committed
        predictive scale is unknown at nomination -- band_seed(floor,
        floor) = 0.798 x floor/scale with scale = floor (the exact
        young-pair regime SM-2's seed exists for; no new constant).
        0.0 when the route is off (the INT-FILL-7 seed-0 shortcut)."""
        if "a" not in self.routes:
            return 0.0
        from .shadow_monitors import MAD_RATIO
        return MAD_RATIO

    def _route_a_channel_seeds(self, a: int, b: int
                               ) -> Optional[dict[str, float]]:
        """W3R-FILL-1 (route "a"): per-channel SM-2 seeds at concept-
        tier nomination, derived exactly as SM-2 states -- 0.798 x
        floor/scale nats with floor = the channel's declared sigma_f
        and scale = the LARGER of the two members' committed predictive
        scales at nomination (the conservative, smaller seed band).
        Channels with no committed scale on either member fall back to
        the founding-noise pair seed (_route_a_seed)."""
        if "a" not in self.routes:
            return None
        from .shadow_monitors import band_seed
        seeds: dict[str, float] = {}
        nodes = [self.ontology.concepts.get(a),
                 self.ontology.concepts.get(b)]
        ftypes: set[str] = set()
        for node in nodes:
            if node is not None:
                ftypes |= set(node.feature_edges or {})
        for ftype in sorted(ftypes):
            try:
                sigma = self.background.sigma_f(ftype)
            except KeyError:
                continue
            scales = []
            for node in nodes:
                if node is None:
                    continue
                got = (node.feature_edges or {}).get(ftype)
                edge = got[1] if isinstance(got, tuple) else got
                ng = getattr(edge, "ng", None)
                if ng is None:
                    continue
                try:
                    scales.append(
                        math.sqrt(ng.predictive_scale2(sigma)))
                except (ValueError, ZeroDivisionError):
                    continue
            if scales:
                seeds["f:" + ftype] = band_seed(sigma, max(scales))
        return seeds or None

    def _nominate_pair(self, a_id: int, b_id: int, route: str,
                       t: int) -> None:
        """SM-8 nomination feed: hand ONE pair to the PairMonitorPool
        (IMPL-3). The pool owns admissibility routing (ancestor pairs
        become dissolution monitors, AMD 3.1 / SMD 3.3); no-op until it
        is wired, and always under the b-flat ablation."""
        if self.pair_pool is None or self.b_flat:
            return
        a = self.ontology.resolve(a_id)
        b = self.ontology.resolve(b_id)
        if a == b:
            return
        self.pair_pool.nominate(a, b, route=route, tier="concept",
                                tick=t,
                                pair_seed=self._route_a_seed(),
                                channel_seeds=self._route_a_channel_seeds(
                                    a, b))

    def _close_encounter(self, tr: Track, t: int, valence: float,
                         events: list[EventRecord]) -> None:
        """FILL-1 encounter close, matching/acquisition share: the
        AMD 5.2 arbitration for tracks committed at a parent (or armed
        with the fresh-child hypothesis). Uses IMPL-1's
        hierarchy.arbitrate_encounter when landed; the staged fallback
        is acquisition.arbitrate_encounter_records (MOD-4). A
        fresh-child win births the child from the encounter record
        (never sculpting P's shared edges -- the record moves); an
        existing-child win routes the record to that child. No-op for
        flat commits (no children, not armed): the carried behavior."""
        if self.b_flat:
            return
        cid = self.ontology.resolve(tr.concept_id)
        concept = self.ontology.concepts.get(cid)
        if concept is None:
            return
        # AMD 5.3: M_i eviction (precedence over dissolution) is
        # evaluated at the encounter boundary.
        self._maybe_evict(cid, t)
        # AMD 7.1 P_c checks at the encounter boundary -- the channel
        # evidence events this encounter produced, evaluated ONCE at
        # the AMD 7.2 per-encounter eta grain (the per-tick cadence
        # measured as a devolve/re-hoist oscillator in the first
        # integration smoke; integration-log 2026-08-04).
        self._placement_sweep(cid, t)
        has_children = bool(self._matching.live_children_of(
            self.ontology, cid))
        if not has_children and not getattr(tr, "fresh_child_armed",
                                            False):
            return
        tr.fresh_child_armed = False
        records = self._acq.encounter_records(concept, tr)
        if not records:
            return
        # The prequential shadow over the encounter record (AMD 4.4
        # construction; acquisition.prequential_shadow) -- the fresh-
        # child hypothesis's REAL likelihood, and the source of the
        # birth-grain 4.4 band read (which channels found overrides).
        # The inherited predictive is the COMMITTED (pre-overlay) state
        # of P and its ancestors -- AMD 4.4's freeze-at-test-start null
        # convention (a listed DECISION 6 alternative; MOD-4): scoring
        # the record against P's LIVE posterior would test the data
        # against a null that already absorbed it (this encounter's
        # sculpts and escape-locus edges are overlays/creations the
        # committed view masks).
        parent_eff: dict[str, tuple[int, Any]] = {}
        for nid in [cid] + self._matching.ancestors_of(self.ontology,
                                                       cid):
            node = self.ontology.concepts.get(nid)
            if node is None:
                continue
            frozen = self._FrozenConceptView(
                node, self.journal.committed_view(nid))
            for ftype, edge in frozen.feature_edges.items():
                if ftype not in parent_eff and edge.w_e >= 0.5:
                    parent_eff[ftype] = (nid, edge)
        l_parent, l_shadow, w_over, eta = self._acq.prequential_shadow(
            records, parent_eff, self.background)
        val_term = math.log(1.0 + abs(valence) / self.config.v0)
        if self._arbitrate_encounter is not None:
            # IMPL-1's verdict-only arbitration: shadow_llr is the
            # caller-computed shadow gain over the record (relative to
            # LLR(P), which cancels from every candidate there),
            # valence term included by the caller.
            verdict = self._arbitrate_encounter(
                tr, cid, l_shadow - l_parent + val_term,
                self.ontology, self.background, self.journal, t)
        else:  # staged fallback (MOD-4)
            verdict = self._acq.arbitrate_encounter_records(
                tr, cid, self.ontology, self.background, valence,
                self.config.v0)
        if verdict is None:
            return
        if verdict.winner_kind == "fresh_child" and records:
            override_channels = getattr(verdict, "override_channels",
                                        None)
            if override_channels is None:
                override_channels = sorted(
                    f for f, w in w_over.items()
                    if w > eta.get(f, 0.0))
            child = self._acq.acquire_fresh_child(
                concept, self.ontology, self.background, self.journal,
                tr.chain_id, t, records, tuple(override_channels))
            # The founding record lives ONCE, at the child (AMD 5.2:
            # divergent observations never sculpt P's shared edges).
            self._acq.route_records_to_child(concept, child, records,
                                             self.config.retained_cap)
            # Ledger accounting (LC-4, atomic pair; R5-G-1): N1~
            # increment + founding attendance, plus the localized
            # novelty sub-ledger where IMPL-1 has landed it.
            ledger = self.ontology.concept_ledger
            ledger.on_created(child.concept_id)
            self._att_clock += 1
            ledger.on_first_binding(child.concept_id, self.active_context)
            self.journal.record_ledger_event(tr.chain_id,
                                             child.concept_id,
                                             self.active_context)
            on_child = getattr(ledger, "on_child_created", None)
            if callable(on_child):
                on_child(cid, child.concept_id)
            tr.concept_id = child.concept_id
            p_new_under = getattr(ledger, "p_new_under", None)
            p_new_p = (p_new_under(cid) if callable(p_new_under)
                       else ledger.p_new())
            events.append(FreshChildBorn(
                tick=t, tier="concept", parent_id=cid,
                child_id=child.concept_id, chain_id=tr.chain_id,
                shadow_score=verdict.s_fresh_child,
                log_p_new_parent=math.log(p_new_p),
                overrides_at_birth=sorted(child.feature_edges)))
            # SM-8 near-spawn: every acquisition nominates (newborn,
            # runner-up); an ancestor partner (P itself) becomes the
            # child's dissolution monitor at the pool.
            partner = getattr(verdict, "nominate_partner", cid)
            self._nominate_pair(child.concept_id, partner, "near_spawn",
                                t)
        elif (verdict.winner_kind == "child"
                and verdict.winner_id is not None and records):
            child = self.ontology.concepts.get(
                self.ontology.resolve(verdict.winner_id))
            if child is not None:
                self._acq.route_records_to_child(
                    concept, child, records, self.config.retained_cap)
                tr.concept_id = child.concept_id
        # winner "parent": the record stays at the kind (rule 3: ties
        # never write into a child).

    # ------------------------------------------------------------------
    # INTEGRATION (2026-08-04): W_over / M_i / P_c dispatch, pair-pool
    # feeds + executor (FILL-2 routing), the record-route three-way
    # comparison, and the tenure-birth machinery. Inert under b-flat.
    # ------------------------------------------------------------------

    def _dispatch_w_over(self, child_id: int, ftype: str, x: float,
                         holder_id: int) -> None:
        """AMD 4.4/4.5 attribution split, placement half: one inherited-
        channel observation's W_over increment against the leave-one-out
        inherited predictive (DECISION 6 via MOD-2 inversion), the M_i
        feed (negated increments while inherited), and band-crossing
        execution (override birth by the pinned replay; retirement +
        dissolution-monitor nomination, AMD 6)."""
        if self._hier is None:
            return
        cid = self.ontology.resolve(child_id)
        hid = self.ontology.resolve(holder_id)
        key = (cid, ftype)
        st = self._w_over.get(key)
        if st is None:
            st = {"acc": self._hier.OverrideAccumulator(
                      child_id=cid, channel="f:" + ftype),
                  "ng": None, "n": 0.0, "mean": 0.0, "m2": 0.0}
            self._w_over[key] = st
        sigma = self.background.sigma_f(ftype)
        log_p0 = self.background.log_p0(ftype)
        ng_loc = st["ng"]
        lpl = log_p0 if ng_loc is None else ng_loc.logpdf(x, sigma)
        holder = self.ontology.concepts.get(hid)
        edge = (holder.feature_edges.get(ftype)
                if holder is not None else None)
        loo = None
        if edge is not None and edge.ng is not None and st["n"] > 0.0:
            loo = self._hier.leave_one_out_ng(
                edge.ng, st["n"], st["n"] * st["mean"], st["m2"], sigma)
        elif edge is not None and edge.ng is not None:
            loo = edge.ng
        lpi = log_p0 if loo is None else loo.logpdf(x, sigma)
        acc = st["acc"]
        born_before = acc.born
        crossing = acc.observe(lpl, lpi)
        if not born_before:
            m = self._m_adv.get(cid)
            if m is None:
                m = self._hier.MembershipAdvantage(child_id=cid)
                self._m_adv[cid] = m
            m.observe(lpi - lpl)
        # Grow the local prequential stream AFTER scoring (previsible).
        if ng_loc is None:
            st["ng"] = self._edges.NGSummary.birth(x, sigma)
        else:
            ng_loc.update(x, sigma)
        n1 = st["n"] + 1.0
        delta = x - st["mean"]
        st["mean"] += delta / n1
        st["m2"] += delta * (x - st["mean"])
        st["n"] = n1
        if crossing == "born":
            self._found_override(cid, ftype, hid, acc)
        elif crossing == "retired":
            self._retire_override(cid, ftype, acc)

    def _dispatch_w_over_transform(self, tr: Track, child_id: int,
                                   ftype: str, x: float, holder_id: int,
                                   pred_ctx: int) -> None:
        """AMD 4.4/4.5 attribution split, transform tier (FILL-36(c),
        REM-3): one resolved outcome of an INHERITED transform
        assertion advances W_over(child, "t:"+ftype) against the
        leave-one-out inherited predictive, feeds M_i via negated
        increments while inherited, and executes the 4.4 band
        crossings (override transform birth by the pinned floored
        replay; retirement + dissolution-monitor nomination). Deltas
        price with sigma_d = sqrt(2)*sigma_f and the delta background
        (spec 1.1/7.3). Mirror of _dispatch_w_over, which owns the
        feature tier."""
        if self._hier is None or self.b_flat:
            return
        cid = self.ontology.resolve(child_id)
        key = (cid, "t:" + ftype)
        st = self._w_over.get(key)
        if st is None:
            st = {"acc": self._hier.OverrideAccumulator(
                      child_id=cid, channel="t:" + ftype),
                  "ng": None, "n": 0.0, "mean": 0.0, "m2": 0.0,
                  "keys": []}
            self._w_over[key] = st
        sigma_d = math.sqrt(2.0) * self.background.sigma_f(ftype)
        log_p0 = self.background.log_p0_delta(ftype)
        ng_loc = st["ng"]
        lpl = log_p0 if ng_loc is None else ng_loc.logpdf(x, sigma_d)
        # The inherited predictive IS the asserted holder transform's
        # channel NG (the very structure that scored the child).
        inh = tr.asserted_transforms.get(ftype)
        ng_i = inh.channels.get(ftype) if inh is not None else None
        loo = None
        if ng_i is not None and ng_i.kappa and ng_i.kappa > 0:
            if st["n"] > 0.0:
                loo = self._hier.leave_one_out_ng(
                    ng_i, st["n"], st["n"] * st["mean"], st["m2"],
                    sigma_d)
            else:
                loo = ng_i
        lpi = log_p0 if loo is None else loo.logpdf(x, sigma_d)
        acc = st["acc"]
        born_before = acc.born
        crossing = acc.observe(lpl, lpi)
        if not born_before:
            m = self._m_adv.get(cid)
            if m is None:
                m = self._hier.MembershipAdvantage(child_id=cid)
                self._m_adv[cid] = m
            m.observe(lpi - lpl)
        # Grow the local prequential stream AFTER scoring (previsible).
        if ng_loc is None:
            st["ng"] = self._edges.NGSummary.birth(x, sigma_d)
        else:
            ng_loc.update(x, sigma_d)
        n1 = st["n"] + 1.0
        delta = x - st["mean"]
        st["mean"] += delta / n1
        st["m2"] += delta * (x - st["mean"])
        st["n"] = n1
        if crossing == "born":
            self._found_transform_override(tr.chain_id, cid, ftype,
                                           pred_ctx, st, acc)
        elif crossing == "retired":
            self._retire_transform_override(cid, ftype, st, acc)

    def _found_transform_override(self, chain_id: int, cid: int,
                                  ftype: str, pred_ctx: int, st: dict,
                                  acc: Any) -> None:
        """AMD 4.4 override birth, transform tier (FILL-36(d)): the
        child's own transform, founded by the pinned sequential
        floored replay over the child's recorded outcomes on the
        channel (delta prior row 4 via sigma_d), presence from the
        record tally; keyed at the emission's committed context with
        the IG-4 rival discriminator. Being (child, K) structure, L1
        wins it automatically from the next emission (AMD 4.1)."""
        child = self.ontology.concepts.get(cid)
        if child is None or pred_ctx is None or pred_ctx < 0:
            return  # no committed context to key the override under
        values = [r.transform_outcomes[ftype] for r in child.instances
                  if ftype in r.transform_outcomes]
        if not values:
            return  # record store holds no outcomes (FIFO-capped away)
        sigma_d = math.sqrt(2.0) * self.background.sigma_f(ftype)
        ng = self._acq.sequential_floored_value_replay(values, sigma_d)
        t = Transform(transform_type=ftype,
                      presence=self._edges.BetaCount(
                          a=1.0 + len(values), b=1.0),
                      channels={ftype: ng},
                      last_used_tick=self._tick_no)
        key = (pred_ctx, ftype)
        n = 1
        while key in child.transforms:
            n += 1
            key = (pred_ctx, "%s#%d" % (ftype, n))
        child.transforms[key] = t
        st["keys"].append(key)
        self.journal.record_edge(chain_id, cid,
                                 ("transform", key[0], key[1]),
                                 None, {ftype: float(ng.mu)})
        self._deferred_events.append(OverrideBorn(
            tick=self._tick_no, child_id=cid, channel="t:" + ftype,
            w_over=acc.w_over, eta_c=acc.eta_acc.eta(),
            evidence_n=acc.eta_acc.n))   # W10 provenance (REM6-FILL-2)

    def _retire_transform_override(self, cid: int, ftype: str,
                                   st: dict, acc: Any) -> None:
        """AMD 4.4 retirement, transform tier (post-birth W_over <
        -eta): exactly the keys the band founded are removed (the
        child falls back to the inherited holder) and the child's
        dissolution monitor is nominated (AMD 6), mirroring
        _retire_override."""
        child = self.ontology.concepts.get(cid)
        if child is not None:
            for key in st.get("keys", []):
                child.transforms.pop(key, None)
        st["keys"] = []
        self._deferred_events.append(OverrideRetired(
            tick=self._tick_no, child_id=cid, channel="t:" + ftype,
            w_over=acc.w_over,
            evidence_n=acc.eta_acc.n))   # W10 provenance (REM6-FILL-2)
        if (child is not None and child.parent_link is not None
                and self.pair_pool is not None):
            pid = self.ontology.resolve(child.parent_link.parent_id)
            self.pair_pool.nominate(
                cid, pid, route="dissolution", tier="concept",
                tick=self._tick_no, pair_seed=self._route_a_seed())

    def _found_override(self, cid: int, ftype: str, hid: int,
                        acc: Any) -> None:
        """AMD 4.4 override birth: founded by the pinned sequential
        floored replay over the child's own records (values), presence
        from the record tally (the acquisition row-2 shape)."""
        child = self.ontology.concepts.get(cid)
        if child is None or ftype in child.feature_edges:
            return
        k = 0
        values: list[float] = []
        n = len(child.instances)
        for rec in child.instances:
            present, val = rec.features.get(ftype, (False, None))
            if present:
                k += 1
                if val is not None:
                    values.append(val)
        sigma = self.background.sigma_f(ftype)
        ng = (self._acq.sequential_floored_value_replay(values, sigma)
              if values else None)
        holder = self.ontology.concepts.get(hid)
        w_e = 0.5
        if holder is not None and ftype in holder.feature_edges:
            w_e = holder.feature_edges[ftype].w_e
        edge = self._edges.ValueEdge(
            presence=self._edges.BetaCount(a=1.0 + k,
                                           b=1.0 + max(0, n - k)),
            ng=ng, w_e=w_e)
        edge.last_touch_event = self._att_clock
        child.feature_edges[ftype] = edge
        self.journal.record_edge(self._cur_chain, cid,
                                 ("feature", ftype), None, None)
        self._deferred_events.append(OverrideBorn(
            tick=self._tick_no, child_id=cid, channel="f:" + ftype,
            w_over=acc.w_over, eta_c=acc.eta_acc.eta(),
            evidence_n=acc.eta_acc.n))   # W10 provenance (REM6-FILL-2)

    def _retire_override(self, cid: int, ftype: str, acc: Any) -> None:
        """AMD 4.4 retirement (post-birth W_over < -eta): the child's
        own edge is removed (falls back to the inherited holder,
        FILL-22 soft failure) and the child's dissolution monitor is
        nominated (AMD 6 event-driven evaluation)."""
        child = self.ontology.concepts.get(cid)
        if child is not None:
            child.feature_edges.pop(ftype, None)
        self._deferred_events.append(OverrideRetired(
            tick=self._tick_no, child_id=cid, channel="f:" + ftype,
            w_over=acc.w_over,
            evidence_n=acc.eta_acc.n))   # W10 provenance (REM6-FILL-2)
        if (child is not None and child.parent_link is not None
                and self.pair_pool is not None):
            pid = self.ontology.resolve(child.parent_link.parent_id)
            self.pair_pool.nominate(
                cid, pid, route="dissolution", tier="concept",
                tick=self._tick_no, pair_seed=self._route_a_seed())

    def _placement_check(self, parent_id: int, ftype: str,
                         t: int) -> None:
        """AMD 7.1 event-driven P_c evaluation on a channel evidence
        event (at most once per (parent, channel) per tick): HOIST UP
        iff P_c > +eta_c (children hold copies), DEVOLVE iff
        P_c < -eta_c (parent holds), else keep. Reversible per FILL-2."""
        if self._hier is None or self.b_flat:
            return
        pid = self.ontology.resolve(parent_id)
        channel = "f:" + ftype
        key = (pid, channel)
        if key in self._placement_checked:
            return
        self._placement_checked.add(key)
        parent = self.ontology.concepts.get(pid)
        if parent is None or not parent.child_ids:
            return
        ps = self._placement.get(key)
        if ps is None:
            ps = self._hier.PlacementStat(parent_id=pid, channel=channel)
            self._placement[key] = ps
        p_c = self._hier.placement_statistic(
            pid, channel, self.ontology, self.background)
        action = ps.observe(p_c)
        if action not in ("hoist", "devolve"):
            return
        # Reversals pay with fresh evidence (AMD 7.2 provenance / the
        # spec 8.3 rule): a move opposite to the last executed one for
        # this (parent, channel) is licensed only after at least two
        # fresh records entered the basis (the familiarity unit).
        n_now = len(self._hier.subtree_records(self.ontology, pid,
                                               "concept"))
        last = self._placement_moves.get(key)
        if (last is not None and last[0] != action
                and n_now < last[1] + 2):
            return
        if action == "devolve" and ftype in parent.feature_edges:
            ev = self._merge.apply_devolve(
                pid, channel, self.ontology, self.journal, t,
                self.background)
            ev.evidence_n = n_now       # W10 action provenance (REM6-FILL-2)
            self._deferred_events.append(ev)
            self._hier_invalidate(pid)
            self._placement_moves[key] = (action, n_now)
        elif action == "hoist" and ftype not in parent.feature_edges:
            holders = any(
                ftype in c.feature_edges
                for c in (self.ontology.concepts.get(
                    self.ontology.resolve(cc))
                    for cc in parent.child_ids)
                if c is not None)
            if holders:
                ev = self._merge.apply_channel_hoist(
                    pid, channel, self.ontology, self.background,
                    self.journal, t, p_c=ps.p_c,
                    eta_c=ps.eta_acc.eta())
                ev.evidence_n = n_now   # W10 action provenance (REM6-FILL-2)
                self._deferred_events.append(ev)
                self._hier_invalidate(pid)
                self._placement_moves[key] = (action, n_now)

    def _placement_sweep(self, cid: int, t: int) -> None:
        """Encounter-boundary P_c evaluation for the committed node's
        family: the parent's held channels (devolve direction) and the
        sibling-held channels (re-hoist direction)."""
        if self._hier is None or self.b_flat:
            return
        node = self.ontology.concepts.get(cid)
        if node is None:
            return
        parents: list[int] = []
        if node.parent_link is not None:
            parents.append(self.ontology.resolve(
                node.parent_link.parent_id))
        if node.child_ids:
            parents.append(cid)
        for pid in parents:
            parent = self.ontology.concepts.get(pid)
            if parent is None:
                continue
            channels = set(parent.feature_edges)
            for cc in parent.child_ids:
                child = self.ontology.concepts.get(
                    self.ontology.resolve(cc))
                if child is not None:
                    channels.update(child.feature_edges)
            for ftype in sorted(channels):
                self._placement_check(pid, ftype, t)

    def _pair_evidence_floor(self, ra: int, rb: int,
                             tier: str = "concept") -> bool:
        """AMD 3.1 familiarity floor at the pair grain (integration
        filling): a sameness comparison adjudicates only FAMILIAR
        structures -- each member's record basis must span at least
        two encounters (>= 2 distinct chains; context tier: >= 2
        distinct closed tenures, the FILL-1 encounter analog,
        INT-FILL-9). Singleton evidence has no adjudicable partition
        (the MM-12 convention)."""
        if self._hier is None:
            return False
        for nid in (ra, rb):
            recs = self._hier.subtree_records(self.ontology, nid, tier)
            if tier == "concept":
                units = {r.chain_id for r in recs}
            else:
                units = {(r.start_tick, r.context_id) for r in recs}
            if len(units) < 2:
                return False
        return True

    def _hier_invalidate(self, *ids: int) -> None:
        if self.hierarchy is None:
            return
        for nid in ids:
            try:
                self.hierarchy.invalidate_descent_bound(nid)
            except (AttributeError, KeyError):
                pass

    # -- pair-pool feeds (SM-4/SM-6 read-only cross-scoring) -----------

    def _enc_id(self, tr: Track) -> int:
        """FILL-1 encounter identity for dedup re-arm: the encounter is
        (chain, encounter_start_tick) -- track death or episode close
        starts a new one."""
        return tr.chain_id * 1000003 + tr.encounter_start_tick

    def _counterpart_feature_score(self, oid: int, ftype: str,
                                   present: bool,
                                   x: Optional[float]) -> float:
        """The counterpart structure's log-ratio on the SAME feature
        observation, through its EFFECTIVE structure (AMD 4.1 /
        FILL-22); no effective edge = the background rate (0)."""
        eff = self._matching.effective_active_edges(self.ontology, oid)
        got = eff.get(ftype)
        if got is None:
            return 0.0
        edge = got[1] if isinstance(got, tuple) else got
        q_f = self.background.q_f(ftype)
        if present:
            return self._edges.present_gain(
                edge, x, q_f, self.background.log_p0(ftype),
                self.background.sigma_f(ftype))
        return self._edges.absent_term(edge, q_f)

    def _feed_pool_concept(self, tr: Track, cid: int, channel: str,
                           bucket: str, l_committed: float,
                           scorer: Callable[[int], Optional[float]]
                           ) -> None:
        """One deduplicated evidence event of a committed instance,
        cross-scored to every live monitor holding cid (SM-6) and to
        the FILL-5/FILL-19 post-closure drift screens. A scorer may
        return None (REM-4 / FILL-34: no structure under the current
        condition); that counterpart is omitted from the feed."""
        pool = self.pair_pool
        if pool is None:
            return
        others: set[int] = set()
        for mon in pool.monitors.values():
            if (mon.tier == "concept" and mon.state in ("LIVE", "ARMED")
                    and cid in (mon.a_id, mon.b_id)):
                others.add(mon.b_id if cid == mon.a_id else mon.a_id)
        # RU-VAR-1: the rivals of live runner-up monitors whose stream
        # owner is this committed concept also need counterpart scores.
        for ru in pool.ru_monitors.values():
            if (ru.tier == "concept" and ru.state == "LIVE"
                    and ru.stream_id == cid):
                others.add(ru.rival_id)
        cert_partners: set[int] = set()
        for (tier, a, b) in pool.distinctness_certificates:
            if tier == "concept" and cid in (a, b):
                cert_partners.add(b if a == cid else a)
        if not others and not cert_partners:
            return
        l_of: dict[int, float] = {}
        for oid in sorted(others | cert_partners):
            s = scorer(oid)
            if s is None:
                # REM-4 / FILL-34: the counterpart holds no structure
                # under the current condition -- the comparison is not
                # scoreable; the channel's certificate defers to the
                # regime-conditioned stream (omitted counterparts are
                # skipped by PairMonitorPool.score_event).
                continue
            l_of[oid] = s
        if others:
            pool.score_event(cid, channel, bucket, l_committed, l_of,
                             0.0, self._enc_id(tr), self._tick_no,
                             tier="concept",  # W3R-FIX-1 tier filter
                             mirror_ids=self._mirror_ids.get(
                                 tr.chain_id))
        for oid in sorted(cert_partners):
            if oid not in l_of:
                continue
            a = min(cid, oid)
            d = (l_committed - l_of[oid] if cid == a
                 else l_of[oid] - l_committed)
            pool.note_pair_drift("concept", cid, oid, channel, d)

    def _holds_under_condition(self, cid: int, kid: int) -> bool:
        """W3R-FILL-5 (route "e"): does concept cid carry membership
        evidence under (resolved) context kid -- a member ladder or a
        relation aggregation naming it? The theory-owned per-condition
        presence bookkeeping (ruling #11 derived membership); no new
        statistics."""
        node = self.ontology.contexts.get(kid)
        if node is None:
            return False
        for mid in (node.member_ladders or {}):
            if self.ontology.resolve(mid) == cid:
                return True
        for rkey in (node.relation_edges or {}):
            if isinstance(rkey, tuple) and len(rkey) == 3:
                if (self.ontology.resolve(rkey[0]) == cid
                        or self.ontology.resolve(rkey[1]) == cid):
                    return True
        return False

    def _feed_pool_features(self, tr: Track, cid: int,
                            tok: LearnerToken) -> None:
        if self.pair_pool is None or (
                not self.pair_pool.monitors
                and not self.pair_pool.distinctness_certificates
                and not self.pair_pool.ru_monitors):  # RU-VAR-1
            return
        # W3R-FILL-5 (route "e", AUTHOR-FLAGGED): FILL-34's regime-
        # visibility conditioning EXTENDED to the gym-declared
        # regime-modulated FEATURE channels (FILL-34's queued scope
        # limit (i), the GC f:light blocker). For a marked channel the
        # comparison is scoreable only between members holding
        # membership evidence under the CURRENT committed context --
        # the same like-for-like deferral _feed_pool_transform applies:
        # an unscoreable counterpart is omitted (certificate defers to
        # the regime-conditioned stream) rather than earning DIVERGENT
        # out of a phase split. No committed context (-1) = the
        # unconditioned slot, scored as before.
        kid = -1
        if self._regime_marked and self.active_context is not None:
            kid = self.ontology.resolve_context(self.active_context)

        def _marked_blocked(ftype: str) -> bool:
            return (ftype in self._regime_marked and kid >= 0
                    and not self._holds_under_condition(cid, kid))

        def _scorer(ftype: str, present: bool, x: Optional[float]):
            def score(oid: int, f=ftype, p=present, xx=x):
                if (f in self._regime_marked and kid >= 0
                        and not self._holds_under_condition(
                            self.ontology.resolve(oid), kid)):
                    return None
                return self._counterpart_feature_score(oid, f, p, xx)
            return score

        present = set(_present_types(tok.features))
        for ftype in sorted(present):
            if _marked_blocked(ftype):
                continue  # committed member unscoreable under condition
            x = _value(tok.features, ftype)
            width = self.background.bucket_width(ftype)  # IC-F1-4
            bucket = ("p" if x is None or width <= 0.0
                      else str(int(round(x / width))))
            l_c = self._counterpart_feature_score(cid, ftype, True, x)
            self._feed_pool_concept(
                tr, cid, "f:" + ftype, bucket, l_c,
                _scorer(ftype, True, x))
        eff = self._matching.effective_active_edges(self.ontology, cid)
        for ftype in sorted(eff):
            if ftype in present:
                continue
            if _marked_blocked(ftype):
                continue
            l_c = self._counterpart_feature_score(cid, ftype, False,
                                                  None)
            self._feed_pool_concept(
                tr, cid, "f:" + ftype, "absent", l_c,
                _scorer(ftype, False, None))

    def _transform_ratio_in_ctx(self, concept: Any, kid: int,
                                ttype: str, delta: float
                                ) -> Optional[float]:
        """REM-4 / FILL-34 regime-visibility conditioning: the pair
        comparison scores a member's transform of `ttype` held under
        the CURRENT committed context (or the context-free -1 slot) --
        transforms are (context, transform_type)-keyed in the theory
        (AMD 'prediction looks up (child, context)'), so the condition
        is machinery the theory already owns, not a new mechanism.
        Returns None when the member holds NO transform of the type
        under the condition: the observation cannot be compared
        like-for-like, and the channel's certificate defers to the
        regime-conditioned stream -- a true duplicate whose two
        streams sample different regime phases can no longer earn
        DIVERGENT out of the phase difference (wave-1 D-1b). Same
        smoothed-predictive scoring form as monitors._transform_ratio
        (spec 6.1), with the MM-6 strongest-transform marginal taken
        WITHIN the condition instead of across contexts."""
        onto = self.ontology
        best = None
        for key, tr_ in (getattr(concept, "transforms", {})
                         or {}).items():
            if tr_.transform_type != ttype:
                continue
            ck = key[0] if isinstance(key, tuple) and len(key) == 2 \
                else -1
            if isinstance(ck, int) and ck >= 0:
                try:
                    ck = onto.resolve_context(ck)
                except (AttributeError, KeyError):
                    pass
            if ck != kid and ck != -1:
                continue
            if best is None or (tr_.presence.a + tr_.presence.b) > (
                    best.presence.a + best.presence.b):
                best = tr_
        if best is None:
            return None
        ng = best.channels.get(ttype)
        if ng is None and len(best.channels) == 1:
            ng = next(iter(best.channels.values()))
        if ng is None:
            return None
        try:
            log_bg = self.background.log_p0_delta(ttype)
            sigma_d = math.sqrt(2.0) * self.background.sigma_f(ttype)
        except KeyError:
            return None
        crit = best.presence.crit()
        log_st = ng.logpdf(delta, sigma_d)
        return (math.log(crit * math.exp(log_st)
                         + (1.0 - crit) * math.exp(log_bg)) - log_bg)

    def _feed_pool_transform(self, tr: Track, cid: int, ttype: str,
                             delta: float) -> None:
        pool = self.pair_pool
        if pool is None:
            return
        concept = self.ontology.concepts.get(cid)
        if concept is None:
            return
        width = self.background.bucket_width(ttype)
        bucket = str(int(round(delta / width))) if width > 0.0 else "0"
        # REM-4 / FILL-34: condition = the committed context (resolved);
        # -1 = no committed context (the context-free transform slot).
        kid = -1
        if self.active_context is not None:
            kid = self.ontology.resolve_context(self.active_context)
        l_c = self._transform_ratio_in_ctx(concept, kid, ttype, delta)
        if l_c is None:
            # The committed member itself holds no transform of this
            # type under the condition: nothing to compare yet.
            return

        def scorer(oid: int) -> Optional[float]:
            node = self.ontology.concepts.get(oid)
            if node is None:
                return None
            return self._transform_ratio_in_ctx(node, kid, ttype,
                                                delta)

        self._feed_pool_concept(tr, cid, "t:" + ttype, bucket, l_c,
                                scorer)

    def _feed_pool_context(self, event: tuple) -> None:
        """Context-tier cross-scoring: the committed tenure's evidence
        event scored under every monitored counterpart context's live
        view (FILL-11 channel keys; tenure = the FILL-1 encounter)."""
        pool = self.pair_pool
        if pool is None or self.active_context is None:
            return
        kid = self.ontology.resolve_context(self.active_context)
        others: set[int] = set()
        for mon in pool.monitors.values():
            if (mon.tier == "context" and mon.state in ("LIVE", "ARMED")
                    and kid in (mon.a_id, mon.b_id)):
                others.add(mon.b_id if kid == mon.a_id else mon.a_id)
        if not others:
            return
        kind, ekey, value = event
        if kind in ("member_arr", "member_dep"):
            channel = "rung:%d:1" % ekey
            bucket = kind
        elif kind == "relation":
            channel = "agg:%d|%d|%s" % ekey
            width = self.background.bucket_width(ekey[2])
            bucket = (str(int(round(value / width)))
                      if value is not None and width > 0.0 else "p")
        else:
            return

        def score_for(xid: int) -> float:
            node = self.ontology.contexts.get(
                self.ontology.resolve_context(xid))
            if node is None or node.alias_of is not None:
                return 0.0
            return self._ctx_score_event(
                self._LiveContextView(node, self.ontology), event,
                self.background)

        l_c = score_for(kid)
        l_of = {oid: score_for(oid) for oid in sorted(others)}
        enc = (self.ctx_monitor.chain_tag
               if self.ctx_monitor is not None else -1)
        pool.score_event(kid, channel, bucket, l_c, l_of, 0.0, enc,
                         self._tick_no,
                         tier="context")  # W3R-FIX-1 tier filter

    # -- RU-VAR-1 prequential verdict path (--consolidation runnerup) --

    def _runnerup_close_verdicts(self, tr: Track, t: int,
                                 valence: float,
                                 events: list[EventRecord]) -> None:
        """RU-VAR-1 verdict cadence: at each FILL-1 encounter close
        (track death, episode close -- the same boundaries
        _close_encounter runs at), every co-activated pair involving
        the closing track's concept whose runner-up monitors survive
        (not refuted) is put to the EXISTING three-way comparison; its
        channel marginals are refit conjugate marginals over both
        streams' recorded outcomes (RU-FILL-2, route (ii)) while the
        monitors' prequential records gate ripeness. The verdict's
        own pricing and the per-boundary hysteresis decide
        separate/pool/hoist; executions route through the SAME
        executor as the certified path (destructive edits only from
        here under the flag)."""
        pool = self.pair_pool
        if (pool is None or self.b_flat
                or not getattr(pool, "runnerup_mode", False)):
            return
        cid = self.ontology.resolve(tr.concept_id)
        pairs: dict[tuple[int, int], list] = {}
        for ru in pool.ru_monitors.values():
            if ru.tier != "concept" or ru.state != "LIVE":
                continue
            if cid not in (ru.stream_id, ru.rival_id):
                continue
            key = (min(ru.stream_id, ru.rival_id),
                   max(ru.stream_id, ru.rival_id))
            pairs.setdefault(key, []).append(ru)
        for key in sorted(pairs):
            # At most one evaluation per pair per tick (episode close
            # closes every track; double-observing eta would halve it).
            if self._ru_last_eval.get(key) == t:
                continue
            self._ru_last_eval[key] = t
            self._ru_pair_verdict(key, pairs[key], t, valence, events)

    def _ru_pair_verdict(self, key: tuple[int, int], rus: list,
                         t: int, valence: float,
                         events: list[EventRecord]) -> None:
        pool = self.pair_pool
        onto = self.ontology
        contributing = [ru for ru in rus if ru.events > 0]
        if not contributing:
            return
        # INT-FILL-1's evidence floor read at this path's grain
        # (RU-FILL-1): every CONTRIBUTING direction must span >= 2
        # FILL-1 encounters (the AMD 3.1 familiarity unit; no new
        # constant). Directions with no events are not directions.
        if any(len(ru.encounters) < 2 for ru in contributing):
            return
        ra = onto.resolve(key[0])
        rb = onto.resolve(key[1])
        if ra == rb:
            return
        klass = self._merge.pair_admissibility(onto, ra, rb, "concept")
        if klass == "ancestor":
            return
        # RU-FILL-2 (route (ii), AUTHOR-FLAGGED): the pooled
        # hypothesis is a REFIT pooled predictive -- the exact
        # conjugate marginal (equivalently, by the chain rule, the
        # prequential forward score of the conjugate model) over BOTH
        # streams' recorded outcomes, ml_record_channel over the union
        # record set: the certified path's pooled hypothesis exactly
        # (AMD 2.2/2.3 forms; no new statistics). Separate is refit on
        # the SAME recorded outcomes (ml_a + ml_b) so the three
        # hypotheses are commensurable -- the R11/R12-measured
        # per-event self-fit asymmetry of the forward-ll sums (own
        # predictive conditions on own past, cross does not) cannot
        # arise when every leg conditions on its own hypothesis' past.
        # The monitors' prequential records remain the ripeness gate
        # (contributing directions, >= 2 encounters) and the
        # refutation basis (prequential logging kept).
        wa = wb = 0.0
        for ru in contributing:
            if onto.resolve(ru.stream_id) == ra:
                wa = ru.im.W
            else:
                wb = ru.im.W
        recs_a = self._merge.subtree_records(onto, ra, "concept")
        recs_b = self._merge.subtree_records(onto, rb, "concept")
        if not recs_a or not recs_b:
            return
        recs_ab = list(recs_a) + list(recs_b)
        chans = self._merge.record_channels(recs_a, recs_b, "concept")
        # SCR2-FILL-1 (arm "c"): refutation-marked channels are settled
        # DIVERGENT for the pair -- they are priced out of the pooled
        # hypothesis (they stay with the children, the certified-
        # DIVERGENT placement) and forbid the destructive full-merge
        # shape below, exactly as a certified-DIVERGENT ledger channel
        # does under FILL-21.
        marked: set = set()
        if getattr(pool, "ru_channel_refutation", False):
            marked = set(pool.ru_divergent.get(
                ("concept", min(ra, rb), max(ra, rb)), set()))
            if marked:
                chans = [c for c in chans if c not in marked]
                if not chans:
                    return
        if klass == "sibling":
            # DECISION 17 override-channel basis, exactly as
            # three_way_comparison restricts it: channels a sibling
            # holds itself, or that no common ancestor holds (shared
            # channels live once at P and cancel) -- also what stops a
            # hoisted pair from re-hoisting on its lifted payload.
            ga = self._merge._hier_node(onto, ra, "concept")
            gb = self._merge._hier_node(onto, rb, "concept")
            pid = self._merge._ancestor_ids(onto, ra, "concept")[0]
            chans = [c for c in chans
                     if self._merge.holds_own(ga, c, "concept")
                     or self._merge.holds_own(gb, c, "concept")
                     or not self._merge._common_ancestor_holds(
                         onto, pid, c, "concept")]
            if not chans:
                return
        marginals = [self._merge.ChannelMarginal(
            channel=ch,
            ml_sep=(self._merge.ml_record_channel(
                        recs_a, ch, self.background, "concept")
                    + self._merge.ml_record_channel(
                        recs_b, ch, self.background, "concept")),
            ml_pool=self._merge.ml_record_channel(
                recs_ab, ch, self.background, "concept"))
            for ch in chans]
        state = self.ru_pair_states.pair("concept", ra, rb)
        res = self._merge.three_way_prequential(
            ra, rb, "concept", klass, marginals,
            onto.concept_ledger, state, valence, self.config.v0)
        if res.verdict not in ("pool", "part"):
            return
        exercised = list(chans)
        shape = "hoist"
        if res.verdict == "pool":
            shim = _RuPairShim(tier="concept", a_id=ra, b_id=rb)
            # SM-11's no-residue condition mirrored (FILL-35
            # enumeration): a pool verdict with committed structure
            # outside the exercised support executes the hoist shape.
            # SCR2-FILL-1 (arm "c"): refutation-marked channels are
            # settled DIVERGENT -- a marked pair can never full-merge
            # (the FILL-21 mixed-ledger rule).
            residue = pool._channels_outside(shim, exercised)
            shape = ("full_merge" if not residue and not marked
                     else "hoist")
        if shape == "hoist" and not res.shared:
            # FILL-21's guard mirrored: no shared payload to lift.
            return
        from .shadow_monitors import ConsolidationCertificate
        cert = ConsolidationCertificate(
            pair=(ra, rb), tier="concept", shape=shape,
            terminal_channel_bands={c: 0.0 for c in exercised},
            exercised_support=exercised, shared=list(res.shared),
            divergent=sorted(set(res.override) | marked), tick=t)
        shim = _RuPairShim(tier="concept", a_id=ra, b_id=rb)
        executed = self._pair_executor(shim, cert, shape, t)
        if not executed:
            return
        events.append(ConsolidationFired(
            tick=t, tier="concept", a_id=ra, b_id=rb, shape=shape,
            min_wealth_a=wa, min_wealth_b=wb, starved=False))
        # FILL-4 band-share registry, as the certified path does (the
        # prequential path froze no bands: band 0 = the betting form
        # with no margin, the FILL-18 unexercised convention).
        for nid in (ra, rb):
            pool.consolidation_certificates[("concept", nid)] = cert
        pool._close_runnerup_pair("concept", ra, rb, "consolidated", t)

    # -- FILL-2 execution routing --------------------------------------

    def _pair_executor(self, mon: Any, cert: Any, shape: str,
                       tick: int) -> bool:
        """PairMonitorPool execution hook (SM-11/SM-23): certified
        shapes execute through the Section-19 founding transactions.
        Returns False (defer) when the structure no longer admits the
        shape; SM-14 moves are queued and applied after verdicts()
        returns (the pool is mid-iteration here)."""
        onto = self.ontology
        tier = mon.tier
        if shape == "dissolution":
            cid = (onto.resolve(mon.a_id) if tier == "concept"
                   else onto.resolve_context(mon.a_id))
            node = (onto.concepts.get(cid) if tier == "concept"
                    else onto.contexts.get(cid))
            if node is None or node.parent_link is None:
                return False
            if tier == "concept" and self._hier is not None \
                    and self._hier.dissolution_blocked(
                        self._m_adv.get(cid)):
                return False  # AMD 5.3 eviction precedence
            ev = self._merge.apply_dissolution(
                cid, onto, self.journal, tick,
                certificate_pair=cert.pair, tier=tier)
            # W10 (REM6-FILL-2): the evidence the verdict consumed --
            # the dissolution monitor's scored deduplicated events on
            # the child's stream (FILL-17 verdict basis) -- K16(iv)
            # zero-evidence T1 probe.
            ev.evidence_n = int(mon.events_a)
            self._deferred_events.append(ev)
            self._pool_moves.append((tier, cid, ev.parent_id))
            self._m_adv.pop(cid, None)
            for k in [k for k in self._w_over if k[0] == cid]:
                del self._w_over[k]
            self._hier_invalidate(ev.parent_id)
            return True
        ra = (onto.resolve(mon.a_id) if tier == "concept"
              else onto.resolve_context(mon.a_id))
        rb = (onto.resolve(mon.b_id) if tier == "concept"
              else onto.resolve_context(mon.b_id))
        if ra == rb:
            return False
        if shape == "hoist":
            klass = self._merge.pair_admissibility(onto, ra, rb, tier)
            if klass not in ("sibling", "root_root", "root_parent"):
                return False
            overrides = sorted(set(cert.exercised_support)
                               - set(cert.shared))
            res = self._merge.ThreeWayResult(
                a_id=ra, b_id=rb, tier=tier,
                shared=list(cert.shared), override=overrides,
                verdict="part", executed=True)
            ev = self._merge.apply_hoist(res, onto, self.background,
                                         self.journal, tick,
                                         fired_by="monitor")
            self._deferred_events.append(ev)
            self._hier_invalidate(ev.parent_id, ra, rb)
            return True
        if shape == "full_merge":
            if tier == "concept":
                ledger = onto.concept_ledger
                if ledger.prior_weight(ra) >= ledger.prior_weight(rb):
                    surv, absd = ra, rb
                else:
                    surv, absd = rb, ra
                ev = self._merge.apply_merge(onto, surv, absd,
                                             self.journal, tick)
            else:
                ledger = onto.context_ledger
                if ledger.prior_weight(ra) >= ledger.prior_weight(rb):
                    surv, absd = ra, rb
                else:
                    surv, absd = rb, ra
                ev = self._merge.apply_context_merge(
                    onto, surv, absd, self.journal, tick)
            self._deferred_events.append(ev)
            self._pool_moves.append((tier, absd, surv))
            self._hier_invalidate(surv)
            return True
        return False

    def _pool_boundary(self, t: int, events: list[EventRecord]) -> None:
        """Step-8 pool discipline: SM-13 lazy decay on the attendance
        clock, verdict collection (executions run inside via the
        executor), queued SM-14 moves, deferred-event flush."""
        pool = self.pair_pool
        if pool is not None:
            steps = self._att_clock - self._pool_clock
            if steps > 0:
                pool.decay_all(steps, t)
                self._pool_clock = self._att_clock
            events.extend(pool.verdicts(t))
            for (tier, old, new) in self._pool_moves:
                pool.on_structure_moved(tier, old, new, tick=t)
            self._pool_moves.clear()
            # A context-tier full merge can absorb the active tenure.
            if self.active_context is not None:
                r = self.ontology.resolve_context(self.active_context)
                if r != self.active_context:
                    self.active_context = r
                    self._prev_member_set = set()
                    self._start_context_chain(r)
        if self._deferred_events:
            events.extend(self._deferred_events)
            self._deferred_events = []

    # -- the record route (AMD 2/5.3 via FILL-2) -----------------------

    def _record_route(self, a_id: int, b_id: int, valence: float,
                      t: int, events: list[EventRecord],
                      route: str, tier: str = "concept") -> None:
        """Three-way/four-way record comparison at the carried call
        sites (near-spawn, confusion; Stage B), BOTH TIERS (AMD 10
        binds Sections 2-8 verbatim one tier up; the context tier's
        call sites are the AMD 10.3 co-activation/near-spawn stream,
        INT-FILL-9): reversible verdicts execute (part -> hoist,
        adopt -> adoption); the destructive pool verdict is logged as
        pressure, executed=False (FILL-2)."""
        onto = self.ontology
        res_fn = (onto.resolve if tier == "concept"
                  else onto.resolve_context)
        ra, rb = res_fn(a_id), res_fn(b_id)
        if ra == rb or self._hier is None:
            return
        klass = self._merge.pair_admissibility(onto, ra, rb, tier)
        if klass == "ancestor":
            # Placement question: route to the dissolution monitor
            # (AMD 3.1); child = the descendant.
            child, anc = (ra, rb) if self.hierarchy.is_ancestor(
                rb, ra, tier) else (rb, ra)
            if self.pair_pool is not None:
                self.pair_pool.nominate(
                    child, anc, route="dissolution", tier=tier,
                    tick=t, pair_seed=self._route_a_seed())
            return
        if not self._pair_evidence_floor(ra, rb, tier):
            events.append(MergeTestEvent(
                tick=t, route=route, tier=tier, a_id=ra, b_id=rb,
                verdict="deferred", reason="pair_evidence_floor"))
            return
        state = self.pair_states.pair(tier, ra, rb)
        res = self._merge.three_way_comparison(
            ra, rb, onto, self.background, state, valence,
            self.config.v0, tier=tier)
        executed = False
        if res.verdict == "part":
            ev = self._merge.apply_hoist(res, onto, self.background,
                                         self.journal, t,
                                         fired_by="record")
            events.append(ev)
            if tier == "concept":
                self._hier_invalidate(ev.parent_id, ra, rb)
            state.provenance_tick = t
            res.executed = True
            executed = True
        elif res.verdict == "adopt":
            # Root-parent four-way (AMD 5.3): the parent is the member
            # with children.
            nodes = onto.concepts if tier == "concept" else onto.contexts
            ga = nodes.get(ra)
            gb = nodes.get(rb)
            if ga is not None and gb is not None:
                if ga.child_ids and not gb.child_ids:
                    pid, rid = ra, rb
                elif gb.child_ids and not ga.child_ids:
                    pid, rid = rb, ra
                else:
                    pid = rid = None
                if pid is not None:
                    ev = self._merge.apply_adoption(
                        rid, pid, res, onto, self.journal, t)
                    # W10 (REM6-FILL-2): the adopted child's record basis.
                    ev.evidence_n = len(self._hier.subtree_records(
                        onto, rid, tier))
                    # SCR2-LOG-1 (pure logging; author's
                    # instrumentation note): does this adoption give
                    # the parent a THIRD member? child_ids lists live
                    # children only (graph.py contract).
                    pnode = (onto.concepts.get(pid)
                             if tier == "concept"
                             else onto.contexts.get(pid))
                    n_kids = len(getattr(pnode, "child_ids", []) or [])
                    ev.parent_children_after = n_kids
                    ev.gained_third_member = n_kids == 3
                    events.append(ev)
                    if tier == "concept":
                        self._hier_invalidate(pid)
                    state.provenance_tick = t
                    res.executed = True
                    executed = True
        verdict_label = ("merged" if executed
                         else ("deferred" if res.verdict == "pool"
                               else "refused"))
        events.append(MergeTestEvent(
            tick=t, route=route, tier=tier, a_id=ra, b_id=rb,
            lam=(res.s_pool - res.price) - res.s_sep,
            theta_m=res.price, eta=state.eta_sep_pool.eta(),
            verdict=verdict_label,
            raw_verdict="3way_" + res.verdict,
            reason=("destructive_pressure_fill2"
                    if res.verdict == "pool" else "")))

    # -- eviction at encounter close (AMD 5.3 precedence) --------------

    def _maybe_evict(self, cid: int, t: int) -> None:
        if self._hier is None or self.b_flat:
            return
        m = self._m_adv.get(cid)
        node = self.ontology.concepts.get(cid)
        if (m is None or node is None or node.parent_link is None
                or not m.evict_licensed()):
            return
        pid = self.ontology.resolve(node.parent_link.parent_id)
        ev = self._merge.apply_eviction(
            cid, self.ontology, self.journal, t, self.background,
            m_i=m.m, eta_evict=m.eta_acc.eta())
        # W10 (REM6-FILL-2): the evicted child's record basis.
        ev.evidence_n = len(self._hier.subtree_records(
            self.ontology, cid, "concept"))
        self._deferred_events.append(ev)
        self._hier_invalidate(pid)
        # Fresh-evidence rule: the accumulators that licensed the move
        # are spent with it.
        self._m_adv.pop(cid, None)
        for k in [k for k in self._w_over if k[0] == cid]:
            del self._w_over[k]

    # -- tenure machinery (SM-15/SM-17; AMD 10.5; DECISION 23) ---------

    def _feed_tenure_birth(self, event: tuple) -> None:
        """SM-15 evidence: the same deduplicated tenure events, scored
        against the frozen incumbent null with the virtual shadow +
        rivals + background mixture (SMD 4.1). Uncovered keys grow the
        shadow and score no wealth (the 6.1 species rule)."""
        tb = self.tenure_birth
        mon = self.ctx_monitor
        if tb is None or mon is None:
            return
        r_sh = 0.0
        if self._tb_shadow is not None:
            r_sh = self._tb_shadow.score_and_update(event,
                                                    self.background)
        if not mon._null_covers(event):
            return
        r_null = self._ctx_score_event(mon.frozen, event,
                                       self.background)
        alt: dict[str, float] = {"background": 0.0, "shadow": r_sh}
        for kid in sorted(tb.ledger_masses):
            node = self.ontology.contexts.get(
                self.ontology.resolve_context(kid))
            if node is None or node.alias_of is not None:
                continue
            alt[str(kid)] = self._ctx_score_event(
                self._LiveContextView(node, self.ontology), event,
                self.background)
        tb.update((event[0], str(event[1])), r_null, alt)

    def _tenure_birth_fire(self, valence: float, t: int,
                           events: list[EventRecord]) -> None:
        """SM-15 fire -> re-arbitration whose verdict set INCLUDES
        BIRTH: the winning direction is the component with the largest
        accrued wealth (shadow -> birth; rival -> reassign; background
        -> retain-with-fresh-chain, the as-written reopen)."""
        tb = self.tenure_birth
        old_ctx = self.active_context
        if tb is None or old_ctx is None:
            return
        comp = tb.component_wealth
        shadow_w = comp.get("shadow", 0.0)
        best_rival: Optional[int] = None
        best_rw = 0.0
        for key, w in sorted(comp.items()):
            if key in ("shadow", "background"):
                continue
            if w > best_rw:
                best_rw = w
                best_rival = int(key)
        if (shadow_w > 0.0 and shadow_w >= best_rw
                and self._tb_shadow is not None
                and (self._tb_shadow.ladders
                     or self._tb_shadow.relation_edges)):
            # BIRTH (SMD 4.2): materialize the virtual shadow.
            node = self._materialize_ctx(self._tb_shadow,
                                         self.ontology, t, old_ctx,
                                         self.background)
            kid = node.context_id
            self.ontology.context_ledger.on_created(kid)
            self._att_clock += 1
            self.ontology.context_ledger.on_first_binding(kid, None)
            self.journal.record_ledger_event(-1, kid, None)
            self._stamp_touch_clock(node)
            events.append(ContextBirthByMonitor(
                tick=t, context_id=kid, incumbent_id=old_ctx,
                terminal_wealth=tb.W,
                boundary=tb.boundary(valence, self.config.v0)))
            self._close_tenure(old_ctx, t, valence, events, kid)
            self._commit_episode(t, valence, events)
            self.active_context = kid
            self._prev_member_set = set()
            self._start_context_chain(kid)
            if self.pair_pool is not None:
                self.pair_pool.nominate(kid, old_ctx,
                                        route="near_spawn",
                                        tier="context", tick=t,
                                        pair_seed=self._route_a_seed())
        elif best_rival is not None and best_rw > 0.0:
            # Reassign: the rival explains the tenure better.
            self._close_tenure(old_ctx, t, valence, events, best_rival)
            self._commit_episode(t, valence, events)
            self.active_context = best_rival
            self._prev_member_set = set()
            self._att_clock += 1
            self.ontology.context_ledger.on_first_binding(best_rival,
                                                          None)
            self.journal.record_ledger_event(-1, best_rival, None)
            self._start_context_chain(best_rival)
        else:
            # Background direction: the as-written reopen -- boundary
            # spent, fresh chain guards the retained tenure.
            self._start_context_chain(old_ctx)

    def _tenure_accumulate(self, ctx_id: Optional[int],
                           counts: dict[int, int],
                           verdicts: list[Verdict],
                           relations: list[RelationObs],
                           t: int) -> None:
        """DECISION 23 / R4-grain tenure record accumulation: first
        observation per channel per tenure; count rungs at the maximum
        observed multiplicity."""
        if self.b_flat or ctx_id is None:
            return
        acc = self._tenure_acc
        if acc is None or acc.get("ctx") != ctx_id:
            acc = {"ctx": ctx_id, "start": t, "presences": {},
                   "values": {}, "transforms": {}, "rungs": {}}
            self._tenure_acc = acc
        for cid, k in counts.items():
            base = "rung:%d" % cid
            acc["rungs"][base] = max(acc["rungs"].get(base, 0), k)
        by_token = {v.token_idx: v.interpretation.concept_id
                    for v in verdicts}
        for r in relations:
            ca = by_token.get(r.i)
            cb = by_token.get(r.j)
            if ca is None or cb is None:
                continue
            ca = self.ontology.resolve(ca)
            cb = self.ontology.resolve(cb)
            ch = "agg:%d|%d|%s" % (min(ca, cb), max(ca, cb), r.name)
            if ch not in acc["presences"]:
                acc["presences"][ch] = True
                acc["values"][ch] = [r.value]
        for cid, chtype, delta in self._tick_transform_outcomes:
            ch = "tx:%d:%s" % (self.ontology.resolve(cid), chtype)
            if ch not in acc["transforms"]:
                acc["transforms"][ch] = [delta]

    def _close_tenure(self, old_ctx: int, t: int, valence: float,
                      events: list[EventRecord],
                      new_ctx: Optional[int]) -> None:
        """Per closing tenure (arch step 9): tenure-record retention
        (R4 grain), SM-17 rollup fold (birth across tenures), pair-
        nomination dedup re-arm."""
        if self.b_flat:
            return
        rid = self.ontology.resolve_context(old_ctx)
        node = self.ontology.contexts.get(rid)
        acc = self._tenure_acc
        if (node is not None and acc is not None
                and acc.get("ctx") is not None
                and self._hier is not None
                and self.ontology.resolve_context(acc["ctx"]) == rid):
            presences = dict(acc["presences"])
            if self.prev_action is not None and new_ctx is not None:
                presences["succ:%s:%s" % (self.prev_action,
                                          new_ctx)] = True
            node.tenure_records.append(self._hier.TenureRecord(
                start_tick=acc["start"], end_tick=t, context_id=rid,
                presences=presences, values=dict(acc["values"]),
                transform_outcomes=dict(acc["transforms"]),
                count_rungs=dict(acc["rungs"])))
            while len(node.tenure_records) > self.config.retained_cap:
                node.tenure_records.pop(0)
        self._tenure_acc = None
        self._tenure_nominated.clear()
        tb = self.tenure_birth
        if tb is not None and self.tenure_rollup is not None:
            p_new = self.ontology.context_ledger.p_new()
            self.tenure_rollup.accrue(rid, tb.terminal_wealth(), p_new)
            if (self.tenure_rollup.fired(rid, self.config.alpha_s0,
                                         valence, self.config.v0)
                    and self._tb_shadow is not None
                    and (self._tb_shadow.ladders
                         or self._tb_shadow.relation_edges)):
                born = self._materialize_ctx(self._tb_shadow,
                                             self.ontology, t, rid,
                                             self.background)
                kid = born.context_id
                self.ontology.context_ledger.on_created(kid)
                self._att_clock += 1
                self.ontology.context_ledger.on_first_binding(kid, None)
                self.journal.record_ledger_event(-1, kid, None)
                self._stamp_touch_clock(born)
                events.append(ContextBirthByMonitor(
                    tick=t, context_id=kid, incumbent_id=rid,
                    terminal_wealth=self.tenure_rollup.wealth.get(
                        rid, 0.0),
                    boundary=0.0))
                if self.pair_pool is not None:
                    self.pair_pool.nominate(
                        kid, rid, route="near_spawn", tier="context",
                        tick=t, pair_seed=self._route_a_seed())
                self.tenure_rollup.reset(rid)  # spent per firing
        self.tenure_birth = None
        self._tb_shadow = None

    def _touch_edge(self, edge: Any, sigma: float,
                    founding: Optional[tuple[float, float]] = None) -> None:
        """Lazy decay-to-the-acquisition-manifold on touch (spec 8.2
        rule R1); the decay clock is the global attendance clock (E4,
        IC-16). Round-2 BUG-3 fix: round 1 decayed only the NG half;
        presence counts now contract toward the founding state too --
        `founding` is the manifold target (feature edges pass the
        retained-instance tally via _founding_presence; relation edges
        use the default (2, 1) birth row, since contexts retain no
        instance records to re-found from)."""
        steps = self._att_clock - edge.last_touch_event
        if steps > 0:
            if edge.ng is not None:
                edge.ng.decay_toward_founding(sigma, steps)
            fa, fb = founding if founding is not None else (
                self._edges.FOUNDING_A, self._edges.FOUNDING_B)
            self._edges.decay_presence_toward_founding(
                edge.presence, steps, fa, fb)
        edge.last_touch_event = self._att_clock

    def _touch_count(self, counts: Any) -> None:
        """Presence-count half of the spec 8.2 lazy decay for BARE
        BetaCounts (ladder rungs, transform presence), which live
        outside a ValueEdge and carry their own last_touch_event stamp
        (round-2 BUG-3 fix). Founding target = the (2, 1) birth row of
        acquisition rows 3 and 6. Same attendance clock as _touch_edge."""
        steps = self._att_clock - counts.last_touch_event
        if steps > 0:
            self._edges.decay_presence_toward_founding(counts, steps)
        counts.last_touch_event = self._att_clock

    def _stamp_touch_clock(self, node: Any) -> None:
        """Enter a just-materialized structure into the lazy-decay clock
        at the CURRENT attendance event (round-2 BUG-3 companion fix).
        Bifurcation/split materialization (monitors.py) builds counts
        from records with last_touch_event = 0; without restamping, the
        first touch would charge every attendance event since t = 0 as
        phantom decay steps against counts that are NOT all on the (2,1)
        manifold (materialized transform presence is (1+n, 1)). Exact
        because no decay is actually owed at creation time."""
        for edge in getattr(node, "feature_edges", {}).values():
            edge.last_touch_event = self._att_clock
        for tf in getattr(node, "transforms", {}).values():
            tf.presence.last_touch_event = self._att_clock
        for edge in getattr(node, "relation_edges", {}).values():
            edge.last_touch_event = self._att_clock
        # Context-node extras (F1-A round 3): scene edges and ladder
        # rungs of a materialized (bifurcated) context.
        for edge in getattr(node, "scene_edges", {}).values():
            edge.last_touch_event = self._att_clock
        for edge in getattr(node, "scene_delta_edges", {}).values():
            edge.last_touch_event = self._att_clock
        for ladder in getattr(node, "member_ladders", {}).values():
            for rung in ladder:
                rung.last_touch_event = self._att_clock

    def _founding_presence(self, concept: Any,
                           ftype: str) -> tuple[float, float]:
        """spec 8.2 manifold for a feature edge's presence counts: the
        state row 2 would found one-shot from C's CURRENT retained
        instances -- innate (1, 1) + the presence/absence tally of
        ftype over concept.instances (edges.py's
        decay_presence_toward_founding docstring, birth-table row 2)."""
        n_present = 0
        for rec in concept.instances:
            if rec.features.get(ftype, (False, None))[0]:
                n_present += 1
        return (1.0 + n_present,
                1.0 + (len(concept.instances) - n_present))

    # ------------------------------------------------------------------
    # context step (spec 4; IC-1, IC-11, IC-15)
    # ------------------------------------------------------------------

    def _context_step(self, verdicts: list[Verdict],
                      relations: list[RelationObs], valence: float, t: int,
                      events: list[EventRecord],
                      scene_values: dict[str, float],
                      scene_deltas: dict[str, float]
                      ) -> tuple[Optional[int], dict[int, list[int]],
                                 list[tuple[tuple[int, int, str], float]],
                                 list[tuple[str, float]],
                                 list[tuple[str, float]]]:
        """Context argmax (with F1-A scene terms under --config
        prototype only), acquisition, episodic edge, monitor evidence,
        count-ladder / pooled-relation sculpts (spec 2.6c/e, 4.1-4.3).
        R6-C-3/4 (as-written config): scene readings never reach
        scoring, acquisition, or sculpting, and NO context-tier merge
        machinery runs (no confusion pairs, no near-spawn test) --
        spec 4.2: "contexts currently have no merge machinery"."""
        if self.as_written:
            # R6-C-3: scene channels are tex-absent structure; the
            # as-written context tier never sees pooled scene readings
            # (no background sculpt, no argmax terms, no birth seeding,
            # no edge sculpts, no escape-locus rung).
            scene_values = {}
            scene_deltas = {}
        else:
            # Scene-level backgrounds sculpt BEFORE scoring (row-1
            # semantics, mirroring sculpt_token's order; IC-F1-2).
            self.background.sculpt_scene(sorted(scene_values))
            if self._have_prev_scene:
                self.background.sculpt_scene_delta(sorted(scene_deltas))

        (ctx_id, score, nov, n_scored, best_kid, best_kscore,
         second_kid, second_kscore, inc_score,
         inc_evidence) = self.ctx_matcher.argmax_context(
            verdicts, relations, self.active_context, self.prev_action,
            valence, scene_values, scene_deltas)
        # FILL-8 (AMD DECISION 25, spec 4.1 reading): tenure runner-up
        # nomination -- winner and runner-up of the snapshot argmax
        # both beat nu_K; at most one pair, deduplicated per tenure.
        if (not self.b_flat and self.pair_pool is not None
                and best_kid is not None and second_kid is not None
                and best_kscore is not None and second_kscore is not None
                and best_kscore > nov and second_kscore > nov
                and best_kid != second_kid):
            pa = self.ontology.resolve_context(best_kid)
            pb = self.ontology.resolve_context(second_kid)
            pkey = (min(pa, pb), max(pa, pb))
            if pa != pb and pkey not in self._tenure_nominated:
                self._tenure_nominated.add(pkey)
                self.pair_pool.nominate(
                    pa, pb, route="tenure_runner_up", tier="context",
                    tick=t, pair_seed=self._route_a_seed())
        # Context-tier CO-ACTIVATION event (AMD 10.3: winner and
        # runner-up both individually outscore the reserved context-
        # novelty hypothesis; spec 8.3 one level up): recorded per
        # snapshot, deduplicated per episode; the RECORD ROUTE runs at
        # episode commit (INT-FILL-9 -- the concept tier's confusion
        # cadence, one tier up). Under --config prototype the carried
        # two-way context merge test consumes the same set (R6-C-4);
        # under b-flat nothing is recorded (contexts never merge,
        # spec 4.2).
        if ((not self.as_written
                or (self._hier is not None and not self.b_flat))
                and best_kid is not None and second_kid is not None
                and best_kscore is not None and second_kscore is not None
                and best_kscore > nov and second_kscore > nov):
            a, b = best_kid, second_kid
            if a != b:
                self._ctx_confusions.add((min(a, b), max(a, b)))
        # TRK2-FILL-1 (AUTHOR-FLAGGED; --context-floor; final-report
        # 3.2 / W2R-7): incumbent evidence floor at the context-
        # acquisition boundary -- the INT-FILL-1 discipline (defer,
        # log, leave no state; the comparison re-runs on the next
        # snapshot) with FILL-24's flat reserved rung as the adequacy
        # reference. nu_K's win is displacement-adjudicable only on
        # real evidence AGAINST the incumbent: if the active context's
        # evidence-only terms (member + relation + scene; prior and
        # transition excluded) cover this snapshot at least as well as
        # the flat background hypothesis (>= 0 nats, the zero-delta
        # reading), a cold fresh hypothesis may not displace it -- the
        # incumbent is re-elected and the one-shot birth defers.
        # Genuine situation changes charge the incumbent negative
        # evidence (absence terms / unexpected members), so the floor
        # opens exactly there; K2(i)/K9 are the over-suppression
        # detectors.
        if (ctx_id is None and self.context_floor
                and self.active_context is not None
                and inc_evidence is not None
                and inc_evidence >= 0.0):
            inc = self.ontology.resolve_context(self.active_context)
            events.append(ContextBirthDeferred(
                tick=t, incumbent_id=inc,
                incumbent_score=(inc_score if inc_score is not None
                                 else nov),
                incumbent_evidence=inc_evidence, score_novelty=nov))
            ctx_id = inc
            score = inc_score if inc_score is not None else score
        born_this_snapshot = False
        if ctx_id is None:  # nu_K won -> one-shot context (spec 4, 5.2)
            node = self._acq.acquire_context(
                verdicts, relations, self.ontology, self.background,
                self.journal, t, scene_values, scene_deltas)
            ctx_id = node.context_id
            # LC-4 single owner (R5-G-1 fix): the birth is ONE ledger
            # event pair per E4 -- N1~ increment + founding attendance,
            # applied atomically before any read (the near-spawn merge
            # test below reads p_new; a half-applied birth reads 1).
            # The tenure-switch attendance below is SKIPPED for this
            # snapshot: the founding attendance IS the tenure start (and
            # if the near-spawn test absorbs the newborn, that unit
            # transfers to the survivor via merge_reaccount).
            self.ontology.context_ledger.on_created(ctx_id)
            self._att_clock += 1
            self.ontology.context_ledger.on_first_binding(ctx_id, None)
            self.journal.record_ledger_event(-1, ctx_id, None)  # LC-11
            born_this_snapshot = True
            # TRK2-LOG-1 (additive, pure logging): the W2R-7 incumbent
            # probe surface -- who the displaced incumbent was and how
            # it scored on the birth snapshot.
            events.append(ContextAcquired(
                tick=t, context_id=ctx_id,
                n_members=len(self._multiplicities(verdicts)),
                score_novelty=nov,
                incumbent_id=(self.ontology.resolve_context(
                    self.active_context)
                    if self.active_context is not None else None),
                incumbent_score=inc_score,
                incumbent_evidence=inc_evidence,
                best_existing_id=best_kid,
                best_existing_score=best_kscore))
            # PROTOTYPE (R6-C-4): near-spawn context merge test against
            # the argmax runner-up (round 4 backstop; spec 8.3's
            # near-spawn confusion one level up). Never runs in
            # as-written config: contexts never merge (spec 4.2).
            if not self.as_written and best_kid is not None:
                mev = self._merge.context_merge_test(
                    self.ontology, ctx_id, best_kid, self.background,
                    self.ctx_hysteresis, valence, self.config.v0,
                    self.journal, t, "near_spawn",
                    self.ctx_split_registry)
                if mev is not None:
                    events.append(mev)
                    ctx_id = self.ontology.resolve_context(ctx_id)
            elif (self._hier is not None and not self.b_flat
                    and best_kid is not None):
                # AMD 10.3 near-spawn, as-written hierarchy build
                # (INT-FILL-9): "immediately after any context
                # acquisition, the newborn and the argmax runner-up on
                # its founding scene are tested once" -- the context-
                # tier record route (reversible verdicts only, FILL-2;
                # the INT-FILL-1 evidence floor defers recordless
                # newborns), plus the SM-8 near-spawn nomination.
                self._record_route(ctx_id, best_kid, valence, t,
                                   events, "near_spawn",
                                   tier="context")
                rk = self.ontology.resolve_context(best_kid)
                if (self.pair_pool is not None
                        and rk != self.ontology.resolve_context(ctx_id)):
                    self.pair_pool.nominate(
                        self.ontology.resolve_context(ctx_id), rk,
                        route="near_spawn", tier="context", tick=t,
                        pair_seed=self._route_a_seed())
        else:
            # BUG-11 fix (round 4): context ids resolve through the
            # CONTEXT alias table only (the round-3 guard applied the
            # CONCEPT table exactly when the winner was a real context).
            ctx_id = self.ontology.resolve_context(ctx_id)
            events.append(ContextMatched(
                tick=t, context_id=ctx_id, score=score, score_novelty=nov,
                n_candidates_scored=n_scored))

        # Episodic timeline record (round 5 remediation R2; tex l.243,
        # ruling #10): the ordered timeline is the episodic record, and
        # the successor edge from the previous context is written BY it
        # as a derived adjacency view -- same key, same observe, same
        # call-site order as rounds 1-4 (instance-first, spec 0.5;
        # IC-3 cadence), new provenance (R5-R2-3). Salience cadence =
        # events the learner already detects: context transitions and
        # member-set changes (the identical diff _feed_context_monitor
        # receives; computed here against the PRE-update
        # _prev_member_set, and against pre-commit concept resolution --
        # R5-R2-2). Transform outcomes observed this tick (prediction
        # resolutions, step 5) attach to the entry covering the tick.
        tl_members = set(self._multiplicities(verdicts))
        tl_arr = sorted(tl_members - self._prev_member_set)
        tl_dep = sorted(self._prev_member_set - tl_members)
        self.ontology.timeline.record_step(
            self.ontology, self.active_context, self.prev_action,
            ctx_id, t, bool(tl_arr or tl_dep), tl_arr, tl_dep,
            self._tick_transform_outcomes)

        switched = ctx_id != self.active_context
        if switched and self.active_context is not None:
            # Per closing tenure (arch step 9, FILL-1 context tier):
            # tenure-record retention, SM-17 rollup fold, nomination
            # re-arm -- BEFORE the episode commit so the record covers
            # the whole tenure.
            self._close_tenure(self.active_context, t, valence, events,
                               ctx_id)
            # IC-1: episode = tenure of the committed context; the journal
            # commits on the committed context switch. The commit ends
            # the context CHAIN too (chain = tenure intersect episode);
            # _commit_episode gates the ending chain by terminal wealth.
            self._commit_episode(t, valence, events)
        if switched:
            self.active_context = ctx_id
            self._prev_member_set = set()
            # Tenure-start attendance (E4), unless this tenure's ledger
            # pair was already applied atomically at birth above
            # (R5-G-1 fix: exactly one attendance per tenure start).
            if not born_this_snapshot:
                self._att_clock += 1
                self.ontology.context_ledger.on_first_binding(
                    ctx_id, None)
                self.journal.record_ledger_event(-1, ctx_id, None)  # LC-11
            # New tenure -> new chain: null frozen at the committed
            # state, shadow reseeded, W = 0 (F1-A).
            self._start_context_chain(ctx_id)

        node = self.ontology.contexts.get(ctx_id)
        counts = self._multiplicities(verdicts)
        # DECISION 23: tenure-record accumulation at R4 grain.
        self._tenure_accumulate(ctx_id, counts, verdicts, relations, t)

        # Detector evidence (F1-A: the 6.1 species; contexts.py event
        # convention). Fed BEFORE this snapshot's sculpts so every
        # hypothesis scores previsible state.
        if self.ctx_monitor is not None and node is not None:
            self._feed_context_monitor(counts, verdicts, relations,
                                       scene_values, scene_deltas)
        self._prev_member_set = set(counts)

        missing_rungs: dict[int, list[int]] = {}
        un_relations: list[tuple[tuple[int, int, str], float]] = []
        un_scene: list[tuple[str, float]] = []
        un_scene_d: list[tuple[str, float]] = []
        if node is not None:
            missing_rungs = self._sculpt_ladders(node, counts, t)
            un_relations = self._sculpt_relations(node, verdicts, relations,
                                                  t)
            if not self.as_written:  # PROTOTYPE scene edges (R6-C-3)
                un_scene, un_scene_d = self._sculpt_scene(
                    node, scene_values, scene_deltas, t)
            self._sculpt_significance(node, valence, t)

        # Per-concept snapshot background (spec 4.1, E1).
        self.background.sculpt_snapshot(sorted(counts))
        return ctx_id, missing_rungs, un_relations, un_scene, un_scene_d

    def _ctx_chain_tag_now(self) -> int:
        return (self.ctx_monitor.chain_tag
                if self.ctx_monitor is not None else -1)

    def _start_context_chain(self, ctx_id: Optional[int],
                             tag: Optional[int] = None) -> None:
        """Begin a fresh context chain on ctx_id (F1-A): allocate the
        journal chain tag (IC-F1-6), freeze the null from committed
        state (journal overlays masked), reseed the shadow, W = 0,
        alpha_s0 spent per chain (IC-F1-5)."""
        if ctx_id is None or ctx_id not in self.ontology.contexts:
            self.ctx_monitor = None
            self.tenure_birth = None
            self._tb_shadow = None
            return
        if tag is None:
            tag = self._ctx_chain_next
            self._ctx_chain_next -= 1
        self.ctx_monitor = self._ContextMonitor(
            ctx_id, tag, self.config.alpha_s0, self.ontology,
            self.journal, self.background,
            mode=("as-written" if self.as_written else "prototype"))
        # SM-15: one tenure-birth monitor per chain, alongside the
        # identity chain -- frozen incumbent null, rival contexts at
        # the frozen tempered masses, the virtual shadow realized by
        # the carried prequential ShadowContext (integration filling;
        # see integration-log 2026-08-04).
        if not self.b_flat and self._TenureBirthMonitor is not None:
            self.tenure_birth = self._TenureBirthMonitor(
                ctx_id, self.ctx_monitor.frozen,
                dict(self.ctx_monitor.rival_masses),
                self.config.alpha_s0)
            self._tb_shadow = (self._ShadowContext()
                               if self._ShadowContext is not None
                               else None)
        # Re-arm membership arrivals for the chain-opening snapshot so
        # the reseeded shadow founds member structure (its spent events;
        # without this a mid-tenure chain's shadow -- and any context it
        # bifurcates -- carries no ladders; observed in the 300-tick
        # probe as a 0-member birth).
        self._prev_member_set = set()

    def _feed_context_monitor(self, counts: dict[int, int],
                              verdicts: list[Verdict],
                              relations: list[RelationObs],
                              scene_values: dict[str, float],
                              scene_deltas: dict[str, float]) -> None:
        """One snapshot of detector evidence (F1-A / f1-evaluation.md
        step 2): (a) member arrivals/departures; (b) pooled relation
        value resolutions; (c) scene value/delta resolutions; (d)
        transform outcomes for (C, K_act) keys (piped from prediction
        resolve). Null-coverage discipline lives INSIDE observe()
        (IC-F1-14): uncovered keys update the shadow and the record but
        score no wealth. Correlation weights w_corr: the 3.2
        pair-counter weights over the pooled-present scene types for
        scene events; 1.0 elsewhere (IC-F1-15)."""
        mon = self.ctx_monitor
        onto = self.ontology
        bg = self.background
        mon.begin_snapshot()

        def emit(ev: tuple, w: float = 1.0) -> None:
            # One evidence event, fed to the identity chain, the
            # SM-15 tenure-birth monitor, and the pair pool's context-
            # tier cross-scoring (integration 2026-08-04; all no-ops
            # under b-flat).
            mon.observe(ev, onto, bg, w_corr=w)
            self._feed_tenure_birth(ev)
            self._feed_pool_context(ev)

        member_set = set(counts)
        for c in sorted(member_set - self._prev_member_set):
            emit(("member_arr", c, None))
        for c in sorted(self._prev_member_set - member_set):
            emit(("member_dep", c, None))
        by_token = {v.token_idx: v.interpretation.concept_id
                    for v in verdicts}
        for r in relations:
            ca = by_token.get(r.i)
            cb = by_token.get(r.j)
            if ca is None or cb is None:
                continue
            ca, cb = onto.resolve(ca), onto.resolve(cb)
            key = (min(ca, cb), max(ca, cb), r.name)
            emit(("relation", key, r.value))
        if self.as_written:
            # spec 4.2 as-written (R6-C-2): evidence events are member
            # arrivals/departures and relation resolutions ONLY -- no
            # scene, scene-delta, or transform-outcome events (the
            # F1-A extensions are prototype machinery).
            return
        w_scene = bg.token_weights(sorted(scene_values))
        for ftype in sorted(scene_values):
            mon.observe(("scene", ftype, scene_values[ftype]), onto, bg,
                        w_corr=w_scene.get(ftype, 1.0))
        for ftype in sorted(scene_deltas):
            mon.observe(("scene_delta", ftype, scene_deltas[ftype]), onto,
                        bg, w_corr=w_scene.get(ftype, 1.0))
        for cid, chtype, delta in self._tick_transform_outcomes:
            rid = onto.resolve(cid)
            mon.observe(("transform", (rid, chtype), delta), onto, bg)

    def _multiplicities(self, verdicts: list[Verdict]) -> dict[int, int]:
        """Concept multiplicities keyed by RESOLVED concept id (round 4,
        BUG-12 companion: ladder sculpts and monitor member events must
        key survivor ids, matching ContextMatcher._member_counts --
        otherwise a same-tick near-spawn merge leaves this snapshot's
        ladder writes keyed to a just-absorbed alias)."""
        counts: dict[int, int] = {}
        for v in verdicts:
            cid = v.interpretation.concept_id
            if cid is None:
                continue
            cid = self.ontology.resolve(cid)
            counts[cid] = counts.get(cid, 0) + 1
        return counts

    def _sculpt_ladders(self, node: Any, counts: dict[int, int],
                        t: int) -> dict[int, list[int]]:
        """Count bookkeeping (spec 2.6c, 4.3): sculpt existing rungs at
        observed multiplicities; report missing rungs for one-shot
        acquisition by the escape locus. Journaled under the context
        CHAIN tag with the rung object as the edge-key tail (round 3,
        IC-F1-6/IC-F1-11: real rollback + committed-view masking)."""
        tag = self._ctx_chain_tag_now()
        missing: dict[int, list[int]] = {}
        for cid, k in sorted(counts.items()):
            ladder = node.member_ladders.get(cid, [])
            for j in range(1, k + 1):
                if j <= len(ladder):
                    self._touch_count(ladder[j - 1])  # spec 8.2, BUG-3
                    pre = ladder[j - 1].observe(True)
                    self.journal.record_edge(
                        tag, node.context_id,
                        ("ladder", cid, j, ladder[j - 1]), pre, True)
                else:
                    missing.setdefault(cid, []).append(j)
            if k < len(ladder):  # rung k+1 saw "no (k+1)-th instance"
                self._touch_count(ladder[k])
                pre = ladder[k].observe(False)
                self.journal.record_edge(
                    tag, node.context_id,
                    ("ladder", cid, k + 1, ladder[k]), pre, False)
        for cid, ladder in node.member_ladders.items():
            if cid not in counts and ladder:
                self._touch_count(ladder[0])
                pre = ladder[0].observe(False)
                self.journal.record_edge(
                    tag, node.context_id,
                    ("ladder", cid, 1, ladder[0]), pre, False)
        return missing

    def _sculpt_relations(self, node: Any, verdicts: list[Verdict],
                          relations: list[RelationObs], t: int
                          ) -> list[tuple[tuple[int, int, str], float]]:
        """Pooled relation ValueEdges on the committed context (spec 4.3,
        E6, IC-10): sculpt existing edges (journaled under the context
        chain tag with real rollback targets, IC-F1-6/11); unexplained
        observations go to the escape locus. Key = sorted concept pair
        (LC-12). Detector evidence is fed separately by
        _feed_context_monitor (round 3)."""
        tag = self._ctx_chain_tag_now()
        by_token = {v.token_idx: v.interpretation.concept_id
                    for v in verdicts}
        unexplained: list[tuple[tuple[int, int, str], float]] = []
        measured_keys: set[tuple[int, int, str]] = set()
        for r in relations:
            ca = by_token.get(r.i)
            cb = by_token.get(r.j)
            if ca is None or cb is None:
                continue
            ca, cb = self.ontology.resolve(ca), self.ontology.resolve(cb)
            key = (min(ca, cb), max(ca, cb), r.name)
            edge = node.relation_edges.get(key)
            sigma = self.background.sigma_f(r.name)
            if edge is None:
                unexplained.append((key, r.value))
                continue
            measured_keys.add(key)
            self._touch_edge(edge, sigma)
            pre = edge.presence.observe(True)
            self.journal.record_edge(tag, node.context_id,
                                     ("relation", key, "presence",
                                      edge.presence), pre, True)
            if edge.ng is not None:
                pre_ng = edge.ng.update(r.value, sigma)
                self.journal.record_edge(tag, node.context_id,
                                         ("relation", key, "ng", edge.ng),
                                         pre_ng, r.value)
        # R5-R1b: (i) the RelationshipNode's base-rate counter m_meas
        # counts MEASURED SNAPSHOTS, once per key (the q_C-form
        # numerator; global statistic, not a generality sculpt -- never
        # journaled, like sculpt_token). (ii) Aggregations NOT measured
        # this snapshot take the tex PresenceEdge absence update
        # b' = b + 1 (the exact rule feature edges already follow in
        # _sculpt_match), so the aggregation criteriality estimates the
        # true measurement rate instead of ratcheting toward 1 -- the
        # calibration that makes ruling #11's (1 - p_r) missing-
        # participant pricing bounded and honest. Journaled under the
        # context chain tag like every other relation sculpt.
        for key in sorted(measured_keys):
            node.relation_edges[key].rel.m_meas += 1.0
        for key, edge in node.relation_edges.items():
            if key in measured_keys:
                continue
            self._touch_edge(edge, self.background.sigma_f(key[2]))
            pre = edge.presence.observe(False)
            self.journal.record_edge(tag, node.context_id,
                                     ("relation", key, "presence",
                                      edge.presence), pre, False)
        return unexplained

    def _sculpt_scene(self, node: Any, scene_values: dict[str, float],
                      scene_deltas: dict[str, float], t: int
                      ) -> tuple[list[tuple[str, float]],
                                 list[tuple[str, float]]]:
        """F1-A part A: sculpt the committed context's scene value/delta
        edges on the snapshot's pooled readings (one datum per (type,
        snapshot)); absent expected channels take the absence update;
        types with no edge are returned for the escape-locus EDGE rung.
        Journaled under the context chain tag (IC-F1-6/11)."""
        tag = self._ctx_chain_tag_now()
        un_scene: list[tuple[str, float]] = []
        un_scene_d: list[tuple[str, float]] = []
        for kind, readings, edges, un in (
                ("scene", scene_values, node.scene_edges, un_scene),
                ("scene_delta", scene_deltas, node.scene_delta_edges,
                 un_scene_d)):
            is_delta = kind == "scene_delta"
            for ftype in sorted(readings):
                x = readings[ftype]
                edge = edges.get(ftype)
                sigma = self.background.sigma_f(ftype)
                if is_delta:
                    sigma = math.sqrt(2.0) * sigma
                if edge is None:
                    un.append((ftype, x))
                    continue
                self._touch_edge(edge, sigma)
                pre = edge.presence.observe(True)
                self.journal.record_edge(
                    tag, node.context_id,
                    (kind, ftype, "presence", edge.presence), pre, True)
                if edge.ng is not None:
                    pre_ng = edge.ng.update(x, sigma)
                    self.journal.record_edge(
                        tag, node.context_id,
                        (kind, ftype, "ng", edge.ng), pre_ng, x)
            for ftype, edge in edges.items():
                if ftype in readings:
                    continue
                self._touch_edge(
                    edge,
                    (math.sqrt(2.0) if is_delta else 1.0)
                    * self.background.sigma_f(ftype))
                pre = edge.presence.observe(False)
                self.journal.record_edge(
                    tag, node.context_id,
                    (kind, ftype, "presence", edge.presence), pre, False)
        return un_scene, un_scene_d

    def _sculpt_significance(self, node: Any, valence: float,
                             t: int) -> None:
        """Valence tags attach as sculpted Significance ValueEdges
        (spec 4.1); noise floor = v0, the declared valence unit (LC-12).
        Zero valence in a stakes-free gym sculpts nothing (IC-7)."""
        if valence == 0.0:
            return
        v0 = self.config.v0
        if node.significance is None:
            node.significance = self._edges.ValueEdge(
                ng=self._edges.NGSummary.birth(valence, v0))
            return
        edge = node.significance
        tag = self._ctx_chain_tag_now()
        pre = edge.presence.observe(True)
        self.journal.record_edge(tag, node.context_id,
                                 ("significance", "presence",
                                  edge.presence), pre, True)
        if edge.ng is not None:
            pre_ng = edge.ng.update(valence, v0)
            self.journal.record_edge(tag, node.context_id,
                                     ("significance", "ng", edge.ng),
                                     pre_ng, valence)

    # ------------------------------------------------------------------
    # action selection (IC-8 habit rule)
    # ------------------------------------------------------------------

    def _habit_action(self, ctx_id: Optional[int]) -> Optional[str]:
        """Habit = strongest sculpted transition out of the committed
        context (spec 2.7, IC-8). With no transition structure the
        learner returns None -- the harness's zero-knowledge uniform
        choice lives harness-side because the learner holds no RNG
        (LC-6)."""
        if ctx_id is None:
            return None
        node = self.ontology.contexts.get(ctx_id)
        if node is None:
            return None
        best_a = 0.0
        best_action: Optional[str] = None
        for (action, _succ), counts in sorted(
                node.successors.items(),
                key=lambda kv: (str(kv[0][0]), kv[0][1])):
            if action is not None and counts.a > best_a:
                best_a = counts.a
                best_action = action
        return best_action

    # ------------------------------------------------------------------
    # monitor boundaries (spec 2.8, 6.3) and episode commit (spec 2.9)
    # ------------------------------------------------------------------

    def _context_monitor_boundary(self, valence: float, t: int,
                                  events: list[EventRecord]) -> None:
        """Context detector first (spec 6.3 same-tick discipline).
        F1-A round 3: firing runs the 6.3 flip-time re-arbitration one
        level up (monitors.rearbitrate_context) instead of merely
        re-running the argmax -- RETAIN restarts the chain against the
        committed null; REASSIGN switches the tenure to the winning
        rival; BIFURCATE births the materialized shadow context (birth =
        the shadow winning THAT argmax; ruling #12 comparison preserved,
        f1-evaluation.md step 3)."""
        if self.ctx_monitor is None or self.active_context is None:
            return
        # SM-15: the tenure-birth monitor evaluates FIRST (arch step 8);
        # its fire runs the re-arbitration whose verdict set includes
        # BIRTH and spends this tick's context boundary.
        if (not self.b_flat and self.tenure_birth is not None
                and self.tenure_birth.fired(valence, self.config.v0)):
            self._tenure_birth_fire(valence, t, events)
            return
        mon = self.ctx_monitor
        if not mon.fired(valence, self.config.v0):
            return
        events.append(ContextMonitorFired(
            tick=t, context_id=self.active_context,
            W=float(mon.W), chain_id=mon.chain_tag,
            boundary=mon.boundary(valence, self.config.v0),
            n_events=mon.n_events,
            family_wealth=dict(mon.family_wealth)))
        if self.as_written:
            # spec 4.2 as-written (R6-C-2): "Firing reopens the context
            # decision (re-run the argmax of 4.1); it never evicts by
            # itself." Under IC-3 the 4.1 argmax already re-runs at the
            # next snapshot with the full candidate slate, so the
            # reopened decision IS the next snapshot's argmax; the
            # boundary is spent -- a fresh monitor (fresh chain) guards
            # the retained tenure. No detector birth route, no
            # re-arbitration, no shadow (F1-A machinery is prototype
            # config only).
            self._start_context_chain(self.active_context)
            return
        old_ctx = self.active_context
        # Pre-allocate the successor chain's tag: REASSIGN replays the
        # record under it so the replay overlays belong to the new chain.
        next_tag = self._ctx_chain_next
        self._ctx_chain_next -= 1
        r = self._rearbitrate_context(mon, self.ontology, self.background,
                                      self.journal, t, next_tag)
        events.append(r)

        # LC-4 single owner (R5-G-1 fix): the per-verdict context-ledger
        # accounting that used to live inside rearbitrate_context, at
        # the same point in the sequence (before episode commit).
        # REASSIGN: one attendance event for the winning rival.
        # BIFURCATE: birth N1~ + founding attendance for the new node
        # (context argument None, as on every context-tier tenure call).
        if r.verdict == "reassign":
            self.ontology.context_ledger.on_first_binding(
                r.to_context, None)
        elif r.verdict == "bifurcate":
            self.ontology.context_ledger.on_created(r.to_context)
            self.ontology.context_ledger.on_first_binding(
                r.to_context, None)

        if r.verdict == "retain":
            # RETAIN restarts the chain against the committed null. The
            # spec 6.3 anti-absorption backstop (shadow-won events
            # instance-only) is NOT enacted at whole-chain granularity:
            # a 300-tick probe showed whole-chain gating rolls back
            # every fired chain's sculpts, so the incumbent's edges
            # never mature and the misspecified null refires forever
            # (IC-F1-16 records the deviation; channel-scoped gating
            # needs journal granularity the contract lacks).
            self._start_context_chain(old_ctx, next_tag)
            return

        new_ctx = r.to_context
        # Tenure ends: the fired chain's overlays were rolled back by
        # rearbitrate_context; commit the episode (remaining chains gate
        # normally), then switch the tenure.
        self._commit_episode(t, valence, events)
        if r.verdict == "bifurcate":
            events.append(ContextAcquired(
                tick=t, context_id=new_ctx,
                n_members=len(self.ontology.contexts[new_ctx]
                              .member_ladders)))
            node = self.ontology.contexts.get(new_ctx)
            if node is not None:
                self._stamp_touch_clock(node)  # BUG-3 companion
            for concept in self.ontology.live_concepts():
                for tkey, tf in concept.transforms.items():
                    if tkey[0] == new_ctx:
                        tf.presence.last_touch_event = self._att_clock
            # Round 5 (R4-V-4 cure): snapshot every live context's
            # Lambda basis at the birth tick, so merge tests that would
            # reverse THIS split price fresh (post-split) streams only.
            # Taken after _commit_episode above: the partners' stores
            # are committed state at this instant.
            self.ctx_split_registry.register(self.ontology, new_ctx, t)
            # DEFERRED near-spawn absorption for the DETECTOR birth
            # route (round 4 backstop; amended after the first GC probe,
            # R4-F1-10): the birth-time strongest rival (most confusable
            # by construction) is REGISTERED as a confusion pair and
            # tested at the next episode commit, not same-tick. A
            # bifurcation is a SPLIT with a same-tick 5.3 certificate --
            # the concept tier never near-spawn tests bifurcations
            # either (only spawns), and 8.3's fresh-evidence clause
            # forbids reversing a split on zero post-split evidence; an
            # immediate store-Lambda against a one-snapshot shadow store
            # is merge-biased and re-locked GC day/night in the probe.
            # A genuinely redundant birth still gets absorbed at its
            # first commit (and keeps re-entering via natural confusion
            # events); a genuine one diverges its store during tenure.
            rival_kid = getattr(r, "_best_rival_id", None)
            if rival_kid is not None:
                a, b = new_ctx, rival_kid
                if a != b:
                    self._ctx_confusions.add((min(a, b), max(a, b)))
        # Episodic + action edge from the old context (spec 6.3 / F1-A),
        # recorded through the timeline (round 5 remediation R2): a
        # monitor re-arbitration transition is a salient event by
        # definition, so it always opens a new entry (same tick as the
        # step-6e entry; overlapping spans are the honest record of a
        # mid-tick tenure flip). Successor observe identical to
        # rounds 1-4. This tick's transforms already attached at 6e.
        if new_ctx is not None:
            self.ontology.timeline.record_step(
                self.ontology, old_ctx, self.prev_action, new_ctx, t,
                False, [], [], [], reason="rearbitration")
        self.active_context = new_ctx
        self._prev_member_set = set()
        self._start_context_chain(new_ctx, next_tag)

    def _identity_monitor_boundaries(self, valence: float, t: int,
                                     events: list[EventRecord]) -> None:
        """Identity chains in decreasing wealth, each re-arbitration
        seeing the structural outcome of the previous one (spec 6.3)."""
        fired = [tr for tr in self.tracks
                 if tr.monitor is not None
                 and tr.monitor.fired(valence, self.config.v0)]
        fired.sort(key=lambda tr: -tr.monitor.terminal_wealth())
        for tr in fired:
            cid = self.ontology.resolve(tr.concept_id)
            events.append(MonitorFired(
                tick=t, chain_id=tr.chain_id, concept_id=cid,
                W=tr.monitor.terminal_wealth(),
                boundary=tr.monitor.boundary(valence, self.config.v0)))
            # BUG-10 completion (round 4, fixer 2): edge-level structures
            # this chain FOUNDED on the incumbent (escape-locus feature
            # edges, transforms; creation entries carry pre_state None)
            # must be DELETED when the chain's evidence leaves via
            # reassign/bifurcate -- rollback restores posteriors but
            # cannot delete dict entries, and rounds 1-3 left the founded
            # edge behind as a data-less husk. Keys are captured before
            # _rearbitrate because rollback_chain drops the entries.
            created_keys = self.journal.created_edge_keys(tr.chain_id, cid)
            r = self._rearbitrate(tr, self.ontology, self.background,
                                  self.journal, t)
            events.append(r)
            if r.verdict in ("reassign", "bifurcate") and created_keys:
                old = self.ontology.concepts.get(
                    self.ontology.resolve(r.from_concept))
                if old is not None:
                    for key in created_keys:
                        if not isinstance(key, tuple):
                            continue
                        if key[0] == "feature" and len(key) == 2:
                            old.feature_edges.pop(key[1], None)
                        elif key[0] == "transform" and len(key) == 3:
                            old.transforms.pop((key[1], key[2]), None)
            if r.verdict == "bifurcate" and r.to_concept is not None:
                events.append(Bifurcation(
                    tick=t, chain_id=tr.chain_id, parent_concept=cid,
                    new_concept=r.to_concept,
                    certificate="s_shadow=%.4f s_incumbent=%.4f"
                                % (r.s_shadow, r.s_incumbent)))
                tr.concept_id = r.to_concept
                # LC-4 single owner (R5-G-1 fix): birth N1~ + the
                # chain's re-binding attendance for the bifurcation
                # winner (context None: re-arbitration is not a scene
                # binding, matching the pre-fix monitors-side calls).
                self.ontology.concept_ledger.on_created(r.to_concept)
                self.ontology.concept_ledger.on_first_binding(
                    r.to_concept, None)
                newc = self.ontology.concepts.get(
                    self.ontology.resolve(r.to_concept))
                if newc is not None:
                    self._stamp_touch_clock(newc)  # BUG-3 companion
                    # AMD DECISION 12: a bifurcation newborn is born a
                    # SIBLING of its origin (same parent, link tagged
                    # bifurcation); no-op for root origins.
                    if not self.b_flat:
                        origin = self.ontology.concepts.get(
                            self.ontology.resolve(r.from_concept))
                        if origin is not None:
                            self._acq.attach_bifurcation_sibling(
                                self.ontology, newc, origin, t)
                        if self.pair_pool is not None:
                            self._nominate_pair(
                                newc.concept_id,
                                self.ontology.resolve(r.from_concept),
                                "split_children", t)
            elif r.verdict == "reassign" and r.to_concept is not None:
                tr.concept_id = r.to_concept
                # LC-4 single owner (R5-G-1 fix): the chain re-binds to
                # the winning rival -- one attendance event.
                self.ontology.concept_ledger.on_first_binding(
                    r.to_concept, None)
            # Firing spends the boundary: a fresh monitor guards the
            # (possibly new) commitment (spec 6.1/6.3).
            new_cid = self.ontology.resolve(tr.concept_id)
            tr.monitor = self._IdentityMonitor(
                tr.chain_id, new_cid, self.config.alpha_s0,
                self.journal.committed_view(new_cid),
                self._ledger_masses())

    def _commit_episode(self, t: int, valence: float,
                        events: list[EventRecord]) -> None:
        """spec 2.9: journal commits under the final interpretation with
        terminal-wealth gating (6.3); merge tests at recorded confusion
        events (8.3) with the fresh-evidence rule via provenance tags.
        F1-A round 3 (IC-F1-16): the episode commit also ends the
        context CHAIN (the caller starts a fresh one). The ending
        chain's terminal-wealth gating is CHANNEL-scoped, the spec 6.3
        semantics exactly: if W_end > 0, VALUE sculpts on the channels
        where the shadow out-predicted the frozen null stay
        instance-only (selective rollback); presence/absence counts
        commit normally. (Whole-chain gating was tried and starves the
        null; no gating at all lets mixed tenures blob the incumbent --
        both observed in 300/800-tick probes and recorded.)"""
        # FILL-1 (Stage C): an episode close ends EVERY live track's
        # encounter; the AMD 5.2 arbitration runs BEFORE the journal
        # commits so the journal commits under the winner. Surviving
        # tracks begin a fresh encounter. Flat commits no-op inside.
        for tr in list(self.tracks):
            self._close_encounter(tr, t, valence, events)
            # RU-VAR-1: prequential verdicts at the episode-close
            # boundary too (no-op under --consolidation pairwise).
            self._runnerup_close_verdicts(tr, t, valence, events)
            tr.encounter_start_tick = t
        mon = self.ctx_monitor
        if mon is not None and mon.terminal_wealth() > 0.0:
            won = mon.shadow_won_value_keys()
            if won:
                # BUG-11 fix (round 4): context id through the context
                # alias table.
                self.journal.rollback_chain_keys(
                    mon.chain_tag,
                    self.ontology.resolve_context(mon.context_id),
                    won)
        self.journal.commit_episode(dict(self._gating))
        p_new = self.ontology.concept_ledger.p_new()
        for (a_id, b_id) in sorted(self._confusions):
            a = self.ontology.concepts.get(self.ontology.resolve(a_id))
            b = self.ontology.concepts.get(self.ontology.resolve(b_id))
            if (a is None or b is None
                    or a.concept_id == b.concept_id
                    or not self._fresh_evidence(a, b)):
                # Round 9 (T-7): log the deferral. Logging only.
                if not (a is None or b is None
                        or a.concept_id == b.concept_id):
                    reason = "split_pair_fresh_evidence"
                else:
                    reason = "pair_gone_or_identical"
                events.append(MergeTestEvent(
                    tick=t, route="confusion",
                    a_id=(a.concept_id if a is not None else a_id),
                    b_id=(b.concept_id if b is not None else b_id),
                    verdict="deferred", reason=reason))
                continue
            if not self.b_flat and self._hier is not None:
                # Stage B record route at the carried confusion call
                # site (FILL-2 routing; destructive verdicts are logged
                # pressure).
                self._record_route(a.concept_id, b.concept_id, valence,
                                   t, events, "confusion")
                continue
            lam = self._merge.lambda_split_vs_pooled(a, b, self.background)
            pair = self.hysteresis.pair(a.concept_id, b.concept_id)
            pair.observe(lam)
            eta = pair.eta()
            verdict = self._merge.merge_verdict(
                lam, p_new, valence, self.config.v0, eta).upper()
            # Round 9 (T-7): one merge_test event per evaluated
            # confusion-route test, whatever the verdict. Logging only
            # (pure math; appended before any MergeEvent).
            events.append(MergeTestEvent(
                tick=t, route="confusion",
                a_id=a.concept_id, b_id=b.concept_id, lam=lam,
                theta_m=(math.log(1.0 / p_new)
                         - math.log(1.0 + abs(valence) / self.config.v0)),
                eta=eta,
                verdict="merged" if verdict == "MERGE" else "refused",
                raw_verdict=verdict.lower(),
                lam_families=self._merge.lambda_families(
                    list(a.instances), list(b.instances),
                    self.background)))
            if verdict == "MERGE":
                surv, absorbed = self._by_mass(a.concept_id, b.concept_id)
                mev = self._merge.apply_merge(
                    self.ontology, surv, absorbed, self.journal, t)
                # BUG-15 fix (round 7): apply_merge's contract says the
                # CALLER fills lam/theta_m/eta; the confusion route
                # shipped 0.0 defaults (round-6 mechanism audit item 6).
                # These are the values the decision above actually used.
                mev.lam = lam
                mev.theta_m = (math.log(1.0 / p_new)
                               - math.log(1.0 + abs(valence)
                                          / self.config.v0))
                mev.eta = eta
                events.append(mev)
        # Context-tier co-activation pairs recorded this episode (AMD
        # 10.3; spec 8.3 one level up). AS-WRITTEN hierarchy build
        # (INT-FILL-9): the context-tier RECORD ROUTE -- the same
        # three-way/four-way comparison and FILL-2 reversible
        # execution the concept-tier confusion site runs, one tier up
        # (per-pair persistent state via PairStateRegistry, so
        # repeating pairs pay the increment). PROTOTYPE (R6-C-4): the
        # carried two-way context merge test. B-FLAT: the set is never
        # populated (contexts never merge, spec 4.2).
        for (ka_id, kb_id) in sorted(self._ctx_confusions):
            if self.as_written and self._hier is not None \
                    and not self.b_flat:
                self._record_route(ka_id, kb_id, valence, t, events,
                                   "confusion", tier="context")
                continue
            mev = self._merge.context_merge_test(
                self.ontology, ka_id, kb_id, self.background,
                self.ctx_hysteresis, valence, self.config.v0,
                self.journal, t, "confusion",
                self.ctx_split_registry)
            if mev is not None:
                events.append(mev)
        # A confusion merge can absorb the ACTIVE context: repoint the
        # tenure to the survivor and re-arm the chain against its
        # committed state (identity everywhere else).
        if self.active_context is not None:
            resolved_act = self.ontology.resolve_context(
                self.active_context)
            if resolved_act != self.active_context:
                self.active_context = resolved_act
                self._prev_member_set = set()
                self._start_context_chain(resolved_act)
        self._ctx_confusions.clear()
        self._confusions.clear()
        self._gating.clear()
        self._episode_start = t

    def _fresh_evidence(self, a: Any, b: Any) -> bool:
        """Fresh-evidence rule for reversals (spec 8.3): split
        counterparts re-merge only on instances newer than the split."""
        for x, y in ((a, b), (b, a)):
            if (x.provenance == "split"
                    and x.provenance_counterpart == y.concept_id):
                newest = max((r.tick for r in x.instances), default=0)
                if newest <= x.provenance_tick:
                    return False
        return True

    def _by_mass(self, a_id: int, b_id: int) -> tuple[int, int]:
        """Survivor = larger ledger mass (spec 8.3, via prior_weight)."""
        ledger = self.ontology.concept_ledger
        if ledger.prior_weight(a_id) >= ledger.prior_weight(b_id):
            return a_id, b_id
        return b_id, a_id

    def _retrospective_split(self, concept: Any, chain_id: int,
                             valence: float, t: int,
                             events: list[EventRecord]) -> None:
        """Rollup firing reopens the concept (spec 6.5): trial concept
        seeded from the most recent retained record (instance-record
        seeding, spec 1.3), judged by the merge test; a losing trial is
        absorbed back with full ledger re-accounting (LC-9)."""
        if not concept.instances:
            return
        rec = concept.instances[-1]
        trial = self._acq.acquire_concept(
            LearnerToken(features=dict(rec.features)), self.ontology,
            self.background, self.journal, chain_id, t)
        self.ontology.concept_ledger.on_created(trial.concept_id)  # LC-4
        lam = self._merge.lambda_split_vs_pooled(concept, trial,
                                                 self.background)
        # Self-pair key (C, C): the recurring entity under repeated
        # rollup reopenings is the concept; the trial is materialized
        # fresh each firing (MM-20, round-2 BUG-1 fix).
        pair = self.hysteresis.pair(concept.concept_id, concept.concept_id)
        pair.observe(lam)
        p_new = self.ontology.concept_ledger.p_new()
        eta = pair.eta()
        verdict = self._merge.merge_verdict(
            lam, p_new, valence, self.config.v0, eta).upper()
        # Round 9 (T-7): one merge_test event per rollup-route test.
        # verdict "merged" = trial absorbed back (raw merge OR keep);
        # "refused" = the SPLIT outcome stands. Logging only; families
        # computed BEFORE apply_merge pools the record stores.
        events.append(MergeTestEvent(
            tick=t, route="rollup",
            a_id=concept.concept_id, b_id=trial.concept_id, lam=lam,
            theta_m=(math.log(1.0 / p_new)
                     - math.log(1.0 + abs(valence) / self.config.v0)),
            eta=eta,
            verdict="refused" if verdict == "SPLIT" else "merged",
            raw_verdict=verdict.lower(),
            lam_families=self._merge.lambda_families(
                list(concept.instances), list(trial.instances),
                self.background)))
        if verdict == "SPLIT":
            trial.provenance = "split"
            trial.provenance_counterpart = concept.concept_id
            trial.provenance_tick = t
            events.append(SplitEvent(tick=t, concept_id=concept.concept_id,
                                     new_concept_id=trial.concept_id,
                                     lam=lam))
        else:
            mev = self._merge.apply_merge(
                self.ontology, concept.concept_id, trial.concept_id,
                self.journal, t)
            # BUG-15 fix (round 7): fill lam/theta_m/eta with the values
            # the verdict above actually used (apply_merge contract:
            # caller fills; the rollup route shipped 0.0 defaults).
            mev.lam = lam
            mev.theta_m = (math.log(1.0 / p_new)
                           - math.log(1.0 + abs(valence) / self.config.v0))
            mev.eta = eta
            events.append(mev)
