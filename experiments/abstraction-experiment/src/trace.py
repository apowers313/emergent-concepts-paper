"""trace: harness-side human-readable run trace (--trace; round 6 R6-T).

Joins each tick's GymScene ground truth (hidden from the learner) with
the LearnerScene the learner actually saw and the events the learner
emitted, and writes ONE plain-text file runs/<run-id>/trace.txt for
independent author review, plus runs/<run-id>/TRACE-README.txt.

STRICTLY read-only with respect to the learner: this module reads event
records and (for the periodic ontology snapshot) plain data attributes
of the learner's structures (Beta counts a/b, NG means, monitor wealth).
It never calls any learner method with side effects, uses no RNG, and
writes nothing but the two trace files, so a traced run's events.jsonl
is byte-identical to an untraced run at the same seeds (validated,
R6-T-3). Learner modules never import this module.

ASCII only. Python 3.10.
"""

from __future__ import annotations

from typing import Any, Optional

SNAPSHOT_EVERY = 50  # ticks between ONTOLOGY SNAPSHOT blocks (R6-T-1)
RULE = "=" * 72
SUBRULE = "-" * 72

# Prediction fallback-ladder rung names (spec 7.2), for the README.
RUNG_LEGEND = {
    "L1": "exact (Concept, Context) transform",
    "L2": "context-marginal (transform pooled across contexts)",
    "L3": "concept-marginal pool",
    "L4": "parent inheritance (alias-resolved ancestor walk, FILL-36)",
    "L5": "sculpted type-level world prior",
    "L6": "persistence (predict no change)",
}


def _fmt(x: Any, nd: int = 3) -> str:
    """Compact numeric formatting; None -> '-'."""
    if x is None:
        return "-"
    if isinstance(x, float):
        return "{:+.{}f}".format(x, nd) if x < 0 else "{:.{}f}".format(x, nd)
    return str(x)


def _sd(x: Optional[float]) -> str:
    """Signed delta formatting."""
    return "-" if x is None else "{:+.3f}".format(x)


class TraceWriter:
    """Writes trace.txt for one run. Constructed by the harness when
    --trace is passed; record() is called once per tick AFTER
    learner.tick() and BEFORE gym.step() (so `scene` is the tick the
    learner just consumed)."""

    def __init__(self, run_dir: str, gym: Any, learner: Any,
                 config: Any) -> None:
        import os
        self._f = open(os.path.join(run_dir, "trace.txt"), "w")
        self._learner = learner
        self._feature_order = [s.name for s in gym.extractor_registry()]
        # Running prediction-resolution tallies (IC-18: expired excluded
        # from the success denominator).
        self._n_confirmed = 0
        self._n_failed = 0
        self._n_expired = 0
        # chain_id -> last prediction_emitted event (for pairing the next
        # tick's resolution with what was predicted).
        self._open_pred: dict[int, Any] = {}
        # chain_id -> "kind id" truth annotation (from the tick the chain
        # last bound); chain_id -> concept at that binding.
        self._chain_truth: dict[int, str] = {}
        self._chain_concept: dict[int, int] = {}
        self._known_chains: set[int] = set()
        # (tick, concept_id) commit tallies for the snapshot's
        # "top concepts by recent commits".
        self._recent_commits: list[tuple[int, int]] = []
        gym_name = getattr(config, "gym_name", "?")
        mode = getattr(getattr(config, "learner", None), "mode", "?")
        self._w(RULE)
        self._w("RUN TRACE  gym={}  config={}  ticks={}  gym_seed={}  "
                "harness_seed={}".format(
                    gym_name, mode, getattr(config, "ticks", "?"),
                    getattr(config, "gym_seed", "?"),
                    getattr(config, "harness_seed", "?")))
        self._w("See TRACE-README.txt in this directory for how to read "
                "this file.")
        self._w(RULE)
        write_readme(run_dir, gym_name)

    def _w(self, line: str = "") -> None:
        self._f.write(line + "\n")

    def close(self) -> None:
        self._w(RULE)
        self._w("END OF TRACE  final running prediction success: "
                + self._running_line())
        self._f.close()

    def _running_line(self) -> str:
        n = self._n_confirmed + self._n_failed
        rate = self._n_confirmed / n if n else None
        return ("{} = {} confirmed / {} scored channels "
                "({} failed; {} expired, excluded)".format(
                    _fmt(rate), self._n_confirmed, n,
                    self._n_failed, self._n_expired))

    # ------------------------------------------------------------------
    # per-tick block
    # ------------------------------------------------------------------

    def record(self, tick: int, scene: Any, lscene: Any,
               truth_toks: list, out: Any) -> None:
        """tick = the LEARNER's tick number (the events.jsonl join key);
        scene = GymScene (truth), lscene = LearnerScene (what the learner
        saw), truth_toks = per-shuffled-token truth, out = TickOutput."""
        by_ev: dict[str, list] = {}
        for ev in out.events:
            by_ev.setdefault(type(ev).ev, []).append(ev)
        tt_by_idx = {t.idx: t for t in truth_toks}

        self._w()
        self._w(RULE)
        self._w("TICK {}   [TRUTH -- hidden from learner] situation: {}"
                .format(tick, scene.context_label or "(none)"))
        if scene.events:
            self._w("  [TRUTH] world events: " + "; ".join(
                "{}({})".format(e.name, ",".join(e.object_ids))
                for e in scene.events))
        if scene.lineage:
            self._w("  [TRUTH] lineage: " + "; ".join(
                "{}->{}".format(a, b)
                for a, b in sorted(scene.lineage.items())))
        if lscene.valence != 0.0:
            self._w("  valence (learner-visible): "
                    + _sd(lscene.valence))
        self._w(SUBRULE)

        self._observations(lscene, tt_by_idx)
        self._matching(tick, by_ev, tt_by_idx)
        self._resolution(by_ev)
        self._context(by_ev)
        self._predictions(tick, by_ev)
        self._structural(by_ev)
        self._summary(by_ev)
        if tick % SNAPSHOT_EVERY == 0:
            self._snapshot(tick, by_ev)

    # -- observations ---------------------------------------------------

    def _observations(self, lscene: Any, tt_by_idx: dict) -> None:
        self._w("OBSERVATIONS (exactly what the learner sees; [TRUTH]"
                " annotations are hidden from it):")
        for idx, tok in enumerate(lscene.tokens):
            tt = tt_by_idx.get(idx)
            truth_note = ("[TRUTH: kind={} id={} occl={:.2f}]".format(
                tt.kind, tt.object_id, tt.occlusion_level)
                if tt is not None else "[TRUTH: ?]")
            self._w("  token {}  {}".format(idx, truth_note))
            parts = []
            absent = []
            names = list(self._feature_order)
            names += sorted(k for k in tok.features if k not in names)
            for name in names:
                pv = tok.features.get(name)
                if pv is None or not pv[0]:
                    absent.append(name)
                elif pv[1] is None:
                    parts.append(name + "=PRESENT")
                else:
                    parts.append("{}={:.3f}".format(name, pv[1]))
            self._w("      " + (" ".join(parts) if parts
                                else "(no features visible)"))
            self._w("      absent/not measured: "
                    + (", ".join(absent) if absent else "(none)"))
        if lscene.relations:
            self._w("  relations (learner-visible pair measurements; "
                    "i,j are token indices above):")
            line: list[str] = []
            for r in lscene.relations:
                line.append("{}({},{})={:.3f}".format(r.name, r.i, r.j,
                                                      r.value))
                if len(line) == 4:
                    self._w("      " + "  ".join(line))
                    line = []
            if line:
                self._w("      " + "  ".join(line))
        else:
            self._w("  relations: (none measured this tick)")

    # -- matching -------------------------------------------------------

    def _matching(self, tick: int, by_ev: dict, tt_by_idx: dict) -> None:
        rows: list[tuple[int, str]] = []
        for ev in by_ev.get("match_committed", []):
            tt = tt_by_idx.get(ev.token_idx)
            truth = ("[TRUTH: {} {}]".format(tt.kind, tt.object_id)
                     if tt else "[TRUTH: ?]")
            new = ev.chain_id not in self._known_chains
            self._known_chains.add(ev.chain_id)
            ru = ("runner-up concept {} @ {}".format(
                ev.runner_up_id, _fmt(ev.runner_up_score))
                if ev.runner_up_id is not None else "no runner-up")
            # The committed interpretation comes from the snapshot-wide
            # JOINT binding (spec 2 step 6a), not a solo per-token
            # argmax, so a runner-up may out-score the commitment when
            # another token claimed the higher-scoring candidate.
            if (ev.runner_up_score is not None
                    and ev.runner_up_score > ev.score):
                ru += " (higher: joint snapshot binding decided)"
            rows.append((ev.token_idx, (
                "token {} -> concept {} (chain {}, {}) score {} vs "
                "novelty {} | {} | {} candidates {}".format(
                    ev.token_idx, ev.concept_id, ev.chain_id,
                    "NEW instance" if new else "continuing instance",
                    _fmt(ev.score), _fmt(ev.score_novelty), ru,
                    ev.n_candidates_scored, truth))))
            if tt is not None:
                self._chain_truth[ev.chain_id] = "{} {}".format(
                    tt.kind, tt.object_id)
            self._chain_concept[ev.chain_id] = ev.concept_id
            self._recent_commits.append((tick, ev.concept_id))
        for ev in by_ev.get("novelty_won", []):
            tt = tt_by_idx.get(ev.token_idx)
            truth = ("[TRUTH: {} {}]".format(tt.kind, tt.object_id)
                     if tt else "[TRUTH: ?]")
            self._known_chains.add(ev.chain_id)
            best = ("best existing concept {} @ {}".format(
                ev.best_existing_id, _fmt(ev.best_existing_score))
                if ev.best_existing_id is not None
                else "no existing concept scored higher than floor")
            rows.append((ev.token_idx, (
                "token {} -> NOVELTY WON -> new concept {} (chain {}) "
                "novelty score {} beat {} {}".format(
                    ev.token_idx, ev.new_concept_id, ev.chain_id,
                    _fmt(ev.score_novelty), best, truth))))
            if tt is not None:
                self._chain_truth[ev.chain_id] = "{} {}".format(
                    tt.kind, tt.object_id)
            self._chain_concept[ev.chain_id] = ev.new_concept_id
            self._recent_commits.append((tick, ev.new_concept_id))
        self._w("MATCHING (per token: one argmax over existing concepts "
                "+ the reserved novelty hypothesis):")
        if rows:
            for _, line in sorted(rows):
                self._w("  " + line)
        else:
            self._w("  (no tokens bound this tick)")

    # -- resolution of LAST tick's predictions --------------------------

    def _resolution(self, by_ev: dict) -> None:
        resolved = by_ev.get("prediction_resolved", [])
        self._w("RESOLUTION of last tick's predictions:")
        if not resolved:
            self._w("  (none open)")
            self._w("  running prediction success: " + self._running_line())
            return
        for ev in resolved:
            em = self._open_pred.pop(ev.chain_id, None)
            pred_by_type = ({c.type: c for c in em.channels}
                            if em is not None else {})
            # Concept AT EMISSION TIME (the transform's owner), not the
            # chain's possibly-updated concept after this tick's match.
            cid = em.concept_id if em is not None else None
            truth = self._chain_truth.get(ev.chain_id, "?")
            rung = em.rung if em is not None else "?"
            self._w("  chain {} (concept {} at emission, rung {}) "
                    "[TRUTH last bound: {}]:".format(
                        ev.chain_id, cid if cid is not None else "?",
                        rung, truth))
            parts = []
            for ch in ev.channels:
                pc = pred_by_type.get(ch.type)
                pred = pc.predicted_delta if pc is not None else None
                if ch.status == "confirmed":
                    self._n_confirmed += 1
                    tag = "CONFIRMED"
                elif ch.status == "failed":
                    self._n_failed += 1
                    tag = "FAILED"
                else:
                    self._n_expired += 1
                    tag = "EXPIRED (delta unobservable; not scored)"
                parts.append("{}: pred {} obs {} -> {}".format(
                    ch.type, _sd(pred), _sd(ch.observed_delta), tag))
            for i in range(0, len(parts), 3):
                self._w("      " + " ; ".join(parts[i:i + 3]))
        self._w("  running prediction success: " + self._running_line())

    # -- context --------------------------------------------------------

    def _context(self, by_ev: dict) -> None:
        self._w("CONTEXT (scene-level argmax over known contexts + "
                "reserved context novelty):")
        matched = by_ev.get("context_matched", [])
        acquired = by_ev.get("context_acquired", [])
        summ = by_ev.get("tick_summary", [])
        p_new_ctx = summ[-1].p_new_ctx if summ else None
        for ev in matched:
            self._w("  matched context {}  score {} vs context-novelty "
                    "mass {}  ({} candidates scored)".format(
                        ev.context_id, _fmt(ev.score),
                        _fmt(ev.score_novelty), ev.n_candidates_scored))
        for ev in acquired:
            self._w("  CONTEXT NOVELTY WON -> acquired context {} "
                    "({} member concepts at birth; the birth event "
                    "carries no score fields -- novelty won the 4.1 "
                    "argmax this snapshot)".format(
                        ev.context_id, ev.n_members))
        if not matched and not acquired:
            self._w("  (no context event this tick)")
        self._w("  reserved context-novelty share p_new_ctx = "
                + _fmt(p_new_ctx))

    # -- predictions emitted --------------------------------------------

    def _predictions(self, tick: int, by_ev: dict) -> None:
        emitted = by_ev.get("prediction_emitted", [])
        self._w("PREDICTIONS EMITTED (next-step change per channel, "
                "pred +- scale):")
        if not emitted:
            self._w("  (none)")
        for ev in emitted:
            self._open_pred[ev.chain_id] = ev
            chans = ", ".join(
                "{} {}+-{:.3f}".format(c.type, _sd(c.predicted_delta),
                                       c.pred_scale)
                for c in ev.channels)
            self._w("  chain {} (concept {}, context {}, rung {}): {}"
                    .format(ev.chain_id, ev.concept_id, ev.context_id,
                            ev.rung, chans if chans else "(no channels)"))

    # -- structural events ----------------------------------------------

    def _structural(self, by_ev: dict) -> None:
        lines: list[str] = []
        # edge_acquired: for kind "feature" the id field is a CONCEPT;
        # for "relation"/"rung"/"scene"/"scene_delta" it is the CONTEXT
        # the edge was sculpted into (acquisition.py convention).
        # Aggregated by (kind, owner, type) -- one snapshot often
        # acquires the same relation type over several pairs.
        edge_tally: dict[tuple[str, int, str], int] = {}
        edge_order: list[tuple[str, int, str]] = []
        for ev in by_ev.get("edge_acquired", []):
            key = (ev.edge_kind, ev.concept_id, ev.type)
            if key not in edge_tally:
                edge_order.append(key)
            edge_tally[key] = edge_tally.get(key, 0) + 1
        for kind, owner, etype in edge_order:
            n = edge_tally[(kind, owner, etype)]
            mult = " x{}".format(n) if n > 1 else ""
            if kind == "feature":
                lines.append("edge acquired: concept {} feature edge "
                             "'{}'{}".format(owner, etype, mult))
            elif kind == "relation":
                lines.append("edge acquired: context {} relationship "
                             "aggregation, relation type '{}'{}"
                             .format(owner, etype, mult))
            elif kind == "rung":
                cid, _, j = etype.partition(":")
                lines.append("edge acquired: context {} multiplicity "
                             "rung {} for concept {}{}"
                             .format(owner, j, cid, mult))
            else:  # scene / scene_delta (prototype config only)
                lines.append("edge acquired: context {} {} edge '{}'{}"
                             .format(owner, kind, etype, mult))
        for ev in by_ev.get("transform_acquired", []):
            lines.append("transform acquired: ({}, context {}) type '{}'"
                         .format(ev.concept_id, ev.context_id,
                                 ev.transform_type))
        for ev in by_ev.get("monitor_fired", []):
            lines.append("IDENTITY MONITOR FIRED: chain {} concept {} "
                         "wealth W={} >= boundary {}".format(
                             ev.chain_id, ev.concept_id, _fmt(ev.W),
                             _fmt(ev.boundary)))
        for ev in by_ev.get("rearbitration", []):
            lines.append("re-arbitration: chain {} verdict {} "
                         "(from concept {} to {}; scores incumbent {} "
                         "winner {} shadow {})".format(
                             ev.chain_id, ev.verdict.upper(),
                             ev.from_concept, ev.to_concept,
                             _fmt(ev.s_incumbent), _fmt(ev.s_winner),
                             _fmt(ev.s_shadow)))
        for ev in by_ev.get("bifurcation", []):
            lines.append("BIFURCATION: chain {} split concept {} -> new "
                         "concept {} (certificate: {})".format(
                             ev.chain_id, ev.parent_concept,
                             ev.new_concept, ev.certificate or "-"))
        for ev in by_ev.get("merge", []):
            lines.append("CONCEPT MERGE: {} absorbed into {} "
                         "(Lambda {} vs theta_m {}, dead zone eta {})"
                         .format(ev.absorbed_id, ev.survivor_id,
                                 _fmt(ev.lam), _fmt(ev.theta_m),
                                 _fmt(ev.eta)))
        for ev in by_ev.get("rollup_fired", []):
            lines.append("concept rollup fired: concept {} W_C={}".format(
                ev.concept_id, _fmt(ev.W_C)))
        for ev in by_ev.get("split", []):
            lines.append("retrospective SPLIT: concept {} -> new concept "
                         "{} (Lambda {})".format(
                             ev.concept_id, ev.new_concept_id,
                             _fmt(ev.lam)))
        for ev in by_ev.get("context_monitor_fired", []):
            lines.append("CONTEXT MONITOR FIRED: context {} wealth W={} "
                         ">= boundary {} ({} events; reopens the "
                         "context argmax)".format(
                             ev.context_id, _fmt(ev.W), _fmt(ev.boundary),
                             ev.n_events))
        for ev in by_ev.get("context_rearbitration", []):
            lines.append("context re-arbitration: chain {} verdict {} "
                         "(from context {} to {})".format(
                             ev.chain_id, ev.verdict.upper(),
                             ev.from_context, ev.to_context))
        for ev in by_ev.get("context_merge", []):
            lines.append("CONTEXT MERGE ({}): {} absorbed into {} "
                         "(Lambda {})".format(ev.route, ev.absorbed_id,
                                              ev.survivor_id,
                                              _fmt(ev.lam)))
        if lines:
            self._w("STRUCTURAL EVENTS:")
            for line in lines:
                self._w("  " + line)

    # -- tick summary ---------------------------------------------------

    def _summary(self, by_ev: dict) -> None:
        summ = by_ev.get("tick_summary", [])
        if not summ:
            return
        s = summ[-1]
        self._w("TICK SUMMARY: {} live concepts, {} contexts, {} open "
                "instance tracks, p_new={}, p_new_ctx={}, {} candidates "
                "scored".format(s.n_concepts, s.n_contexts, s.n_tracks,
                                _fmt(s.p_new), _fmt(s.p_new_ctx),
                                s.total_candidates_scored))

    # ------------------------------------------------------------------
    # ontology snapshot (every SNAPSHOT_EVERY ticks; read-only)
    # ------------------------------------------------------------------

    def _snapshot(self, tick: int, by_ev: dict) -> None:
        onto = getattr(self._learner, "ontology", None)
        self._w(SUBRULE)
        self._w("ONTOLOGY SNAPSHOT @ tick {} (read-only view of the "
                "learner's structures)".format(tick))
        if onto is None:
            self._w("  (learner exposes no ontology -- stub run)")
            return
        live = [c for c in onto.concepts.values() if c.alias_of is None]
        live_ctx = [k for k in onto.contexts.values()
                    if k.alias_of is None]
        self._w("  live concepts: {}   live contexts: {}".format(
            len(live), len(live_ctx)))
        # Top concepts by commits in the last SNAPSHOT_EVERY ticks.
        cutoff = tick - SNAPSHOT_EVERY
        self._recent_commits = [(t, c) for (t, c) in self._recent_commits
                                if t > cutoff]
        tally: dict[int, int] = {}
        for _, cid in self._recent_commits:
            tally[cid] = tally.get(cid, 0) + 1
        top = sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        self._w("  top concepts by commits in the last {} ticks "
                "(criteriality = presence a/(a+b); mean = NG value "
                "location):".format(SNAPSHOT_EVERY))
        for cid, n in top:
            c = onto.concepts.get(cid)
            if c is None or c.alias_of is not None:
                self._w("    concept {}: {} commits (since merged away)"
                        .format(cid, n))
                continue
            feats = []
            for name in sorted(c.feature_edges,
                               key=lambda k: -self._crit(
                                   c.feature_edges[k])):
                e = c.feature_edges[name]
                if e.w_e < 0.5:
                    continue  # inactive edge (provenance weight < 1/2)
                desc = "{} crit={:.2f}".format(name, self._crit(e))
                if e.ng is not None:
                    desc += " mean={:.3f}".format(e.ng.mu)
                feats.append(desc)
                if len(feats) == 4:
                    break
            self._w("    concept {}: {} commits | top criterial "
                    "features: {}".format(
                        cid, n, "; ".join(feats) if feats else "(none)"))
        # Active per-instance identity monitors.
        tracks = getattr(self._learner, "tracks", [])
        mon = [(tr.chain_id, tr.concept_id, tr.monitor)
               for tr in tracks if getattr(tr, "monitor", None) is not None]
        if mon:
            self._w("  active identity monitors (chain: concept, "
                    "wealth W / events scored):")
            for chain_id, cid, m in sorted(mon):
                self._w("    chain {}: concept {}, W={} ({} events)"
                        .format(chain_id, cid, _fmt(m.W),
                                getattr(m, "n_events", "?")))
        else:
            self._w("  active identity monitors: (none)")
        cm = getattr(self._learner, "ctx_monitor", None)
        if cm is not None:
            self._w("  context monitor: context {} W={} ({} events this "
                    "tenure)".format(
                        getattr(cm, "context_id", "?"), _fmt(cm.W),
                        getattr(cm, "n_events", "?")))
        self._w(SUBRULE)

    @staticmethod
    def _crit(edge: Any) -> float:
        a, b = edge.presence.a, edge.presence.b
        return a / (a + b) if (a + b) > 0 else 0.0


# =========================================================================
# TRACE-README.txt
# =========================================================================


def write_readme(run_dir: str, gym_name: str) -> None:
    import os
    rungs = "\n".join("  {} = {}".format(k, v)
                      for k, v in RUNG_LEGEND.items())
    text = """HOW TO READ trace.txt (written for the author; round 6)

This trace lets you verify, tick by tick, that the learner is running
the theory: what it observed, which Concept each attended instance
matched (or whether the reserved novelty hypothesis won and a new
Concept was acquired), which Context the scene matched, what it
predicted, and how last tick's predictions resolved.

GROUND-TRUTH MARKING. Everything tagged [TRUTH ...] is the gym's hidden
ground truth (object identity, kind, situation label, world events,
occlusion). The learner NEVER sees any of it; it is printed only so you
can check the learner's behavior against reality. Everything else in a
block is exactly what the learner received or emitted.

ONE BLOCK PER TICK, sections in order:

TICK header -- the learner's tick number, the true situation label
  (e.g. day-meadow: light phase + dominant terrain), true world events
  (HATCH, CATCH, ...), and identity lineage (egg -> hatchling).

OBSERVATIONS -- the attended tokens exactly as the learner sees them:
  feature name = noisy value (features are the innate extractor
  endowment; PRESENT marks presence-only features). "absent/not
  measured" lists features the token did not show this tick -- the gym
  occludes features probabilistically, and absent features also carry
  evidence (the symmetric expected-but-absent term of the matching
  score). Relations are the learner-visible pairwise measurements
  (distance, heading, ...) between token indices.

MATCHING -- the per-token match (spec Section 3): every token is
  scored against each candidate Concept (a log-odds sum of criterial
  presence terms, Student-t value terms, and expected-but-absent
  terms) AND against the reserved generative novelty hypothesis (the
  structure one-shot acquisition would create, priced by the
  Good-Turing reserved mass p_new). "score vs novelty" shows that
  comparison; NOVELTY WON means acquisition happened and names the new
  Concept. "chain" is the learner's own instance track (its belief
  that this is the same individual across ticks); NEW vs continuing
  tells you whether the binding continued an existing track. The
  [TRUTH: kind id] tag lets you judge whether the match was right.
  NOTE: commitments come from the snapshot-wide JOINT binding of all
  tokens to tracks (each track can take at most one token), so a
  token's runner-up can out-score its commitment when another token
  claimed that candidate; such lines are marked "(higher: joint
  snapshot binding decided)".

RESOLUTION -- last tick's predictions checked against this tick's
  observations, per channel: predicted change vs observed change, and
  the verdict (CONFIRMED / FAILED under the single likelihood-ratio
  confirm rule -- the observed change is likelier under the predicted
  transform than under the background change law; no tuned tolerance).
  EXPIRED = the change could not be observed (the instance vanished,
  or the feature was occluded/valueless at either end); excluded from
  the running success rate. The running rate is cumulative over the
  whole run: confirmed / (confirmed + failed) channels. The concept
  shown is the one the prediction was emitted under; [TRUTH last
  bound: ...] names the true object most recently bound to the chain
  (at resolution for live tracks; the final binding for a track
  retiring with EXPIRED channels). A change against the emission
  tick's truth means the track drifted between objects.

CONTEXT -- the scene-level argmax (spec 4.1): which Context the
  snapshot matched, its score against the reserved context-novelty
  mass, or CONTEXT NOVELTY WON when a new Context was acquired.
  p_new_ctx is the context tier's reserved novelty share.

PREDICTIONS EMITTED -- one line per bound instance: the transform's
  predicted next-step CHANGE on each value channel, +- the predictive
  scale, and the fallback-ladder rung the transform came from:
{}

STRUCTURAL EVENTS -- acquisition of edges/transforms, identity-monitor
  fires (a chain's accumulated evidence wealth W crossed the boundary
  log(1/alpha), reopening the identity question), re-arbitration
  verdicts (retain / reassign / bifurcate), concept merges (Lambda vs
  theta_m with the self-measured dead zone eta), rollups, and splits.
  Feature edges live on Concepts; relationship aggregations and
  multiplicity rungs live on the committed Context. Repeated same-type
  acquisitions in one snapshot are aggregated ("x6").

SECTION ORDER IS THEMATIC, NOT CHRONOLOGICAL, within a tick: e.g. a
near-spawn merge (STRUCTURAL EVENTS) can absorb a just-acquired
Concept BEFORE predictions are emitted, so PREDICTIONS EMITTED may
already name the merge survivor rather than the id MATCHING printed.
The events.jsonl file preserves exact emission order.

TICK SUMMARY -- live Concept/Context counts, open tracks, the reserved
  novelty masses at both tiers, and matching cost (candidates scored).

ONTOLOGY SNAPSHOT (every {} ticks) -- live structure counts; the most
  frequently committed Concepts of the recent window with their top
  criterial FeatureGroups (criteriality = Beta presence a/(a+b), the
  probability the feature appears in an instance of the Concept; mean =
  the Normal-Gamma value location); wealth of the per-instance identity
  monitors and the context monitor.

WHAT TO LOOK FOR. (1) Do tokens of the same true kind keep committing
to the same Concept, and does novelty stop winning for familiar kinds?
(2) Does the Context tier separate true situations (e.g. day vs night)
or lock into one blob (the known as-written open item)? (3) Do
predictions ride informative transform rungs (L1/L2) rather than
falling to persistence (L6), and does the running success rate rise?
(4) Do monitors fire rarely and for cause (true identity surprises)?

This trace is written by the harness by joining gym ground truth with
the learner's emitted events; the learner is unchanged and never sees
any [TRUTH] content. Gym: {}.
""".format(rungs, SNAPSHOT_EVERY, gym_name)
    with open(os.path.join(run_dir, "TRACE-README.txt"), "w") as f:
        f.write(text)
