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
    ContextAcquired,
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
    RelationObs,
    RelationSpec,
    RollupFired,
    SplitEvent,
    TickOutput,
    TickSummary,
    Track,
    Verdict,
)


def _present_types(features: FeatureMap) -> list[str]:
    """Types present in a feature map ((False, None) == absent, arch 2.3)."""
    return [f for f, (p, _v) in features.items() if p]


def _value(features: FeatureMap, ftype: str) -> Optional[float]:
    pv = features.get(ftype)
    return pv[1] if pv is not None and pv[0] else None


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
        from .contexts import ContextMatcher, ContextMonitor
        from .graph import Ontology
        from .journal import Journal
        from .matching import Matcher
        from .monitors import (ConceptRollup, FrozenConceptView,
                               IdentityMonitor, _transform_ratio,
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
        if not self.b_flat:
            try:  # staged build (LC-1 discipline)
                from .hierarchy import Hierarchy, arbitrate_encounter
                self.hierarchy = Hierarchy(self.ontology)
                self._arbitrate_encounter = arbitrate_encounter
            except ImportError:
                pass
        self.matcher._set_hierarchy(self.hierarchy)
        self.matcher._set_hier_enabled(not self.b_flat)
        # PairMonitorPool (IMPL-3) and the W_over dispatch target
        # (IMPL-1; AMD 4.4/4.5 attribution split): wired by the
        # integrator when those modules land; None = pure no-op.
        self.pair_pool: Optional[Any] = None
        self.on_w_over: Optional[Callable[[int, str, float, int],
                                          None]] = None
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
                # novelty hypothesis (the flat reserved rung, FILL-13).
                coact = (ru_id is not None and ru_score is not None
                         and ru_id != cid
                         and interp.weight > nov_w and ru_score > nov_w)
                events.append(MatchCommitted(
                    tick=t, token_idx=v.token_idx, chain_id=tr.chain_id,
                    concept_id=cid, score=interp.weight,
                    score_novelty=nov_w, runner_up_id=ru_id,
                    runner_up_score=ru_score,
                    n_candidates_scored=len(interps),
                    via_fast_path=interp.via_fast_path,
                    committed_parent_id=self._matching.parent_id_of(
                        self.ontology, cid),
                    coactivation=coact))
                if coact:
                    # SM-8: at most ONE pair per co-activation event
                    # (top two only); an ancestor pair routes to the
                    # dissolution monitor at the pool (AMD 3.1).
                    self._nominate_pair(cid, ru_id, "coactivation", t)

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

            # -- step 5: settle the open prediction against this
            # observation (spec 2.5, 7.3); failed channels feed the
            # escape locus as unexplained deltas (spec 5.1).
            un_deltas: dict[str, float] = {}
            un_mispred: dict[str, Any] = {}
            tick_outcomes: dict[str, float] = {}
            if not new_track and tr.open_prediction is not None:
                # Transform presence decay on touch (spec 8.2 R1;
                # round-2 BUG-3 fix): resolve() sculpts the asserted
                # stored transforms' presence counts, so they decay
                # here first, on the same lazy clock as every other
                # presence. Synthetic transforms (pooled rungs, the
                # persistence L6) are never sculpted and never decayed,
                # mirroring resolve()'s own sculpt guard.
                for ttype in sorted(tr.asserted_transforms):
                    tf = tr.asserted_transforms[ttype]
                    if not getattr(tf, "synthetic", False):
                        self._touch_count(tf.presence)
                res = self.predictor.resolve(tr, tok.features, t)
                events.append(res)
                tr.open_prediction = None
                for ch in res.channels:
                    if ch.observed_delta is not None:
                        # F1-A round 3: transform-outcome triples pipe to
                        # the context detector (f1-reference graft; the
                        # 7.3 one-computation rule -- no new measurement).
                        self._tick_transform_outcomes.append(
                            (cid, ch.type, ch.observed_delta))
                        tick_outcomes[ch.type] = ch.observed_delta
                        # BUG-14 fix (round 7): spec 7.3(b) -- the SAME
                        # resolved outcome becomes the behavioral
                        # increment of the chain's identity monitor,
                        # R4(b)-deduplicated. Both configs: this is the
                        # theory as written (spec 6.1/6.3/6.4).
                        self._monitor_behavior_evidence(
                            tr, frozen_view, ch.type, ch.observed_delta)
                    if ch.status == "failed" and ch.observed_delta is not None:
                        un_deltas[ch.type] = ch.observed_delta
                        un_mispred[ch.type] = tr.asserted_transforms.get(
                            ch.type)

            # Match-commit sculpting (spec 8.1; journaled overlays, E7)
            # and unexplained present features for the escape locus.
            un_feats = self._sculpt_match(tr, cid, tok, t, tick_outcomes)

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
        # monitor first, then identity chains by decreasing wealth
        # (spec 2.8, 6.3).
        self._context_monitor_boundary(valence, t, events)
        self._identity_monitor_boundaries(valence, t, events)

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
            if a != b:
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
            # Round 9 (T-7): test_log=events -- one merge_test event per
            # evaluated/deferred near-spawn test. Logging only.
            mev = self._merge.near_spawn_test(
                self.ontology, cid, best_id, self.background,
                self.hysteresis, valence, self.config.v0, self.journal, t,
                test_log=events)
            if mev is not None:
                events.append(mev)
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
                      t: int, outcomes: Optional[dict[str, float]] = None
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
        concept.instances.append(InstanceRecord(
            tick=t, chain_id=tr.chain_id, features=dict(tok.features),
            transform_outcomes=dict(outcomes or {})))
        while len(concept.instances) > self.config.retained_cap:
            concept.instances.pop(0)  # FIFO cap, IC-7
        return unexplained

    # ------------------------------------------------------------------
    # hierarchy: inherited sculpts, encounter close, nomination
    # (Stage C, IMPL-4: AMD 4.3-4.5, 5.2; SM-8; FILL-1)
    # ------------------------------------------------------------------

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
                                tick=t)

    def _close_encounter(self, tr: Track, t: int, valence: float,
                         events: list[EventRecord]) -> None:
        """FILL-1 encounter close, matching/acquisition share: the
        AMD 5.2 arbitration for tracks committed at a parent (or armed
        with the fresh-child hypothesis). Uses IMPL-1's
        hierarchy.arbitrate_encounter when landed; the staged fallback
        is acquisition.arbitrate_encounter_records (MOD-1). A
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
        has_children = bool(self._matching.live_children_of(
            self.ontology, cid))
        if not has_children and not getattr(tr, "fresh_child_armed",
                                            False):
            return
        if self._arbitrate_encounter is not None:
            verdict = self._arbitrate_encounter(
                tr, cid, 0.0, self.ontology, self.background,
                self.journal, t)
        else:
            verdict = self._acq.arbitrate_encounter_records(
                tr, cid, self.ontology, self.background, valence,
                self.config.v0)
        tr.fresh_child_armed = False
        if verdict is None:
            return
        records = self._acq.encounter_records(concept, tr)
        if verdict.winner_kind == "fresh_child" and records:
            child = self._acq.acquire_fresh_child(
                concept, self.ontology, self.background, self.journal,
                tr.chain_id, t, records,
                tuple(getattr(verdict, "override_channels", ())))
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
         second_kid, second_kscore) = self.ctx_matcher.argmax_context(
            verdicts, relations, self.active_context, self.prev_action,
            valence, scene_values, scene_deltas)
        # PROTOTYPE (R6-C-4): context-tier confusion event (round 4,
        # spec 8.3 one level up): two contexts both individually beat
        # nu_K on this snapshot; the merge test runs at episode commit.
        # Never recorded in as-written config: contexts never merge.
        if (not self.as_written
                and best_kid is not None and second_kid is not None
                and best_kscore is not None and second_kscore is not None
                and best_kscore > nov and second_kscore > nov):
            a, b = best_kid, second_kid
            if a != b:
                self._ctx_confusions.add((min(a, b), max(a, b)))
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
            events.append(ContextAcquired(
                tick=t, context_id=ctx_id,
                n_members=len(self._multiplicities(verdicts))))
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
            return
        if tag is None:
            tag = self._ctx_chain_next
            self._ctx_chain_next -= 1
        self.ctx_monitor = self._ContextMonitor(
            ctx_id, tag, self.config.alpha_s0, self.ontology,
            self.journal, self.background,
            mode=("as-written" if self.as_written else "prototype"))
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
        member_set = set(counts)
        for c in sorted(member_set - self._prev_member_set):
            mon.observe(("member_arr", c, None), onto, bg)
        for c in sorted(self._prev_member_set - member_set):
            mon.observe(("member_dep", c, None), onto, bg)
        by_token = {v.token_idx: v.interpretation.concept_id
                    for v in verdicts}
        for r in relations:
            ca = by_token.get(r.i)
            cb = by_token.get(r.j)
            if ca is None or cb is None:
                continue
            ca, cb = onto.resolve(ca), onto.resolve(cb)
            key = (min(ca, cb), max(ca, cb), r.name)
            mon.observe(("relation", key, r.value), onto, bg)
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
        # PROTOTYPE (R6-C-4): context-tier confusion merge tests (round
        # 4 backstop, spec 8.3 one level up): recorded pairs where two
        # contexts both beat nu_K on one snapshot; per-pair Lambda
        # cache + eta hysteresis live in ctx_hysteresis; fresh-evidence
        # rule inside the test. In as-written config _ctx_confusions is
        # never populated and this loop never runs (contexts never
        # merge, spec 4.2).
        for (ka_id, kb_id) in sorted(self._ctx_confusions):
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
