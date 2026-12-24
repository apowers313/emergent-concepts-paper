"""harness: the run driver (arch Section 1 harness.py; arch 3.2 layout).

Builds gym + learner, loops config.ticks at the IC-3 cadence (one gym
step = one learner tick = one snapshot), writes events.jsonl (arch 3.1
events serialized as dataclasses.asdict plus the ev tag) and truth.jsonl
(I2 schema, one-tick-lagged true_next), then dumps ontology.json and
config.json into runs/<run-id>/.

Ground-truth isolation (arch Section 6, 4.2): the LearnerScene is
constructed ONLY by gym_api.strip_and_shuffle, the shuffle RNG is the
harness's own seeded generator, and the harness never corrects tracks or
aligns chains for the learner.

CLI:  python3 -m src.harness --gym objectworld --ticks 1000 --seed 1

ASCII only. Python 3.10, numpy only.
"""

from __future__ import annotations

import argparse
import dataclasses
import importlib
import json
import os
import signal
import sys
import time
from typing import Any, Optional

import numpy as np

from .gym_api import strip_and_shuffle
from .sidecars import SidecarWriter
from .interfaces import (
    EventRecord,
    Gym,
    GymScene,
    LearnerConfig,
    LearnerScene,
    MatchCommitted,
    RunConfig,
    TickOutput,
    TickSummary,
    TokenTruth,
)

# Default runs directory: tmp/gym-experiment/runs/ (arch 3.2).
RUNS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "runs"
)

# BUG-5 determinism: pinned hash seed for the re-exec below (IC-H1).
PINNED_HASH_SEED = "0"


def _pin_hash_seed(argv: list[str]) -> None:
    """BUG-5 fix (determinism). Learner scoring loops iterate
    string-keyed dicts, so an unpinned interpreter hash seed varies
    float summation order and produces last-ulp score differences (and,
    over long runs, tie-break flips). The harness may not edit learner
    modules, so the CLI entry re-execs the interpreter with
    PYTHONHASHSEED pinned to a fixed value; runs are then byte-identical
    regardless of the caller's environment (IC-H1). No-op once pinned
    (the env var is inherited by the exec'd process)."""
    if os.environ.get("PYTHONHASHSEED") == PINNED_HASH_SEED:
        return
    os.environ["PYTHONHASHSEED"] = PINNED_HASH_SEED
    os.execv(sys.executable,
             [sys.executable, "-m", "src.harness"] + list(argv))


def _structure_counts(learner: Any) -> dict:
    """TF-7 / AN-1 instrumentation (round 7, reporting only): per-window
    structure-mass counts read off the live learner at each timing
    window boundary, so wall-cost trends can be attributed against
    cumulative structure without a replay. Pure logging: reads state,
    never mutates it; degrades to {} for learners without an ontology
    (StubLearner)."""
    ont = getattr(learner, "ontology", None)
    if ont is None:
        return {}
    live_tf = total_tf = live_c = 0
    for c in ont.concepts.values():
        n = len(c.transforms)
        total_tf += n
        if c.alias_of is None:
            live_tf += n
            live_c += 1
    live_k = sum(1 for k in ont.contexts.values() if k.alias_of is None)
    # KPI W10 hierarchy telemetry (additive; getattr-guarded so the
    # carried pre-hierarchy graph and the StubLearner still count 0).
    parents_c = sum(1 for c in ont.concepts.values()
                    if c.alias_of is None and getattr(c, "child_ids", None))
    parents_k = sum(1 for k in ont.contexts.values()
                    if k.alias_of is None and getattr(k, "child_ids", None))
    return {
        "live_concepts": live_c,
        "live_contexts": live_k,
        "live_transforms": live_tf,
        "total_transforms": total_tf,
        "relationship_nodes": len(ont.relationships),
        "timeline_entries": len(ont.timeline.entries),
        "concept_parents": parents_c,
        "context_parents": parents_k,
    }


class _Terminated(Exception):
    """Raised by the SIGTERM/SIGINT handler so a truncated run still
    reaches the ontology dump (BUG-5: round-1 killed ObjectWorld runs
    left no ontology.json)."""

    def __init__(self, signum: int) -> None:
        super().__init__(signum)
        self.signum = signum


class _WallCapReached(Exception):
    """REM-8(a)/REM-5(c) wave-1 CV-4 fix: the wave-1 external pace-cap
    poller died and three runs overran their 3 h cap by 2 h 16 m. The
    harness now enforces its OWN wall cap (--max-wall-seconds): the run
    loop checks elapsed wall time once per tick and truncates through
    the same clean-dump path as a SIGTERM (ontology.json, sidecars,
    trace, timing all flushed), so self-truncation cannot outlive the
    run process. Overrun is bounded by one tick's duration. Exit code
    143 (= 128 + SIGTERM) is kept so existing truncation tooling
    recognizes the run as truncated; TRUNCATION-NOTE.md and the
    ontology's harness_wall_cap_seconds field distinguish self-cap
    from an external kill."""

    def __init__(self, elapsed: float) -> None:
        super().__init__(elapsed)
        self.elapsed = elapsed


# =========================================================================
# Serialization (arch 3.1: dataclasses.asdict + the ev tag; the
# MergeEvent field lam is serialized as "lambda" per interfaces Section 4)
# =========================================================================


def event_to_dict(ev: EventRecord) -> dict:
    """One events.jsonl line: {"ev": tag, ...asdict fields...}."""
    d = dataclasses.asdict(ev)
    if "lam" in d:
        d["lambda"] = d.pop("lam")
    return {"ev": type(ev).ev, **d}


def _learner_tick(out: TickOutput, fallback: int) -> int:
    """The tick number the LEARNER stamped on this tick's events -- the
    join key analysis.py uses against truth.jsonl. Read from the
    mandatory tick_summary event (arch 3.1) rather than assumed equal to
    GymScene.tick: the learner's counter is its own private clock (it is
    1-based, the gym's is 0-based), and truth lines joined on the gym's
    number would be off by one against every event. Integration fix
    IG-2; see integration-log.md."""
    for ev in out.events:
        tick = getattr(ev, "tick", None)
        if tick is not None:
            return int(tick)
    return fallback


def _pending_truth(scene: GymScene, truth: list[TokenTruth],
                   tick: int) -> dict:
    """One truth.jsonl line for this tick, true_next still unfilled
    (arch 3.2 I2 schema; filled one tick later, see _fill_true_next).
    tick is the LEARNER's tick number (the join key, IG-2)."""
    return {
        "tick": tick,
        "gym_tick": scene.tick,
        "tokens": [
            {
                "idx": t.idx,
                "object_id": t.object_id,
                "kind": t.kind,
                "occlusion_level": t.occlusion_level,
                "true": dict(t.true_features),
                "true_next": None,
            }
            for t in truth
        ],
        "context_label": scene.context_label,
        "events": [
            {"name": e.name, "object_ids": list(e.object_ids)}
            for e in scene.events
        ],
        "lineage": dict(scene.lineage),
    }


def _fill_true_next(pending: dict, next_true_state: dict) -> dict:
    """Fill true_next from the FOLLOWING tick's GymScene.true_state (I2:
    one-tick lag, so the gym never peeks ahead). true_next stays None
    when the object no longer exists at tick+1 (lineage / IC-18)."""
    for tok in pending["tokens"]:
        nxt = next_true_state.get(tok["object_id"])
        tok["true_next"] = dict(nxt) if nxt is not None else None
    return pending


# =========================================================================
# Gym discovery (IC-22: each src/gyms/<name>.py exposes make_gym())
# =========================================================================


def build_gym(name: str, total_ticks: int = 30000) -> Gym:
    """Import src/gyms/<name>.py and call its make_gym(total_ticks)
    factory (IC-22). total_ticks is the run's tick target; gyms with no
    run-length dependent world parameter ignore it. Dashes in the CLI
    name map to underscores in the module name (R6-C-6: --gym
    mule-insight -> src/gyms/mule_insight.py)."""
    module = importlib.import_module(
        ".gyms." + name.replace("-", "_"), package=__package__)
    if not hasattr(module, "make_gym"):
        raise AttributeError(
            "gym module '" + name + "' must expose make_gym() (IC-22)"
        )
    return module.make_gym(total_ticks)


# =========================================================================
# Stage-0 test double (arch Section 5 STAGE 0; IC-26). NOT the
# architecture under test: selected only via --stub, for smoke-testing
# the harness/analysis plumbing before src/learner.py exists.
# =========================================================================


class StubLearner:
    """Matches every token to concept 1 on chain_id = token_idx and emits
    well-formed match_committed + tick_summary events."""

    def __init__(self, extractor_registry: list, relation_registry: list,
                 config: LearnerConfig) -> None:
        self._tick = 0

    def tick(self, scene: LearnerScene) -> TickOutput:
        t = self._tick
        events: list[EventRecord] = []
        assignments: list[tuple[int, int, int]] = []
        for idx in range(len(scene.tokens)):
            events.append(MatchCommitted(
                tick=t, token_idx=idx, chain_id=idx, concept_id=1,
                score=0.0, score_novelty=0.0, n_candidates_scored=1))
            assignments.append((idx, idx, 1))
        events.append(TickSummary(
            tick=t, n_concepts=1, n_contexts=0,
            n_tracks=len(scene.tokens), p_new=0.5, p_new_ctx=0.5,
            total_candidates_scored=len(scene.tokens)))
        self._tick += 1
        return TickOutput(assignments=assignments, context_id=None,
                          predictions=[], events=events, action=None)

    def dump_ontology(self) -> dict:
        return {"stub": True, "concepts": {"1": {}}, "contexts": {}}


# =========================================================================
# The run loop (interfaces Section 17 run_experiment)
# =========================================================================


def run_experiment(gym: Gym, config: RunConfig, run_dir: str,
                   trace: bool = False,
                   max_wall_seconds: Optional[float] = None) -> None:
    """Build the real learner and run (interfaces run_experiment).
    src.learner is imported lazily so the harness module itself imports
    before the learner module exists (staged build, arch Section 5)."""
    from .learner import Learner  # learner-module owner's contract class

    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      config.learner)
    _run_loop(gym, learner, config, run_dir, trace=trace,
              max_wall_seconds=max_wall_seconds)


def _run_loop(gym: Gym, learner: Any, config: RunConfig,
              run_dir: str, trace: bool = False,
              max_wall_seconds: Optional[float] = None) -> None:
    """The shared loop: any object with the Learner surface (tick,
    dump_ontology) can drive it (StubLearner for stage 0)."""
    os.makedirs(run_dir, exist_ok=True)

    cfg = dataclasses.asdict(config)
    # R6-C-1: surface WHICH configuration ran at the top level of the
    # dump (also present as learner.mode) so auditors never have to
    # infer it from behavior.
    cfg["config_mode"] = config.learner.mode
    # R8-C-1: surface the spec 6.1 R4(b) dedup reading (decision D5)
    # at the top level too (also present as learner.dedup).
    cfg["dedup_mode"] = config.learner.dedup
    # Wave-3 cure routes surfaced top-level (also learner.routes) so
    # auditors and the ablation census never infer them from behavior.
    cfg["routes"] = config.learner.routes
    # RU-VAR-1: surface the consolidation variant top-level too.
    cfg["consolidation"] = config.learner.consolidation
    # IC-25: registries and action space recorded so analysis.py has
    # sigma_f / R_f / quantization waivers per channel without the gym.
    cfg["extractors"] = [dataclasses.asdict(s)
                         for s in gym.extractor_registry()]
    cfg["relations"] = [dataclasses.asdict(s)
                        for s in gym.relation_registry()]
    cfg["action_space"] = list(gym.action_space())
    with open(os.path.join(run_dir, "config.json"), "w") as f:
        json.dump(cfg, f, indent=2)

    # R6-T-1: optional human-readable trace for author review. The
    # TraceWriter is strictly read-only w.r.t. the learner (joins truth
    # with learner events; a traced run's events.jsonl is byte-identical
    # to an untraced run at the same seeds).
    tracer = None
    if trace:
        from .trace import TraceWriter
        tracer = TraceWriter(run_dir, gym, learner, config)

    # KPI W1/W2/W3/W4 ground-truth sidecars (sidecars.py): pure logging
    # from GymScene truth -- consumes no RNG, mutates nothing; events/
    # truth/ontology stay byte-identical (W10 discipline, twin-proven).
    sidecars = SidecarWriter(run_dir, config.gym_name, gym)

    rng = np.random.default_rng(config.harness_seed)
    scene = gym.reset(config.gym_seed)
    pending: Optional[dict] = None

    events_path = os.path.join(run_dir, "events.jsonl")
    truth_path = os.path.join(run_dir, "truth.jsonl")
    # Prep pass: wall-clock per 1000-tick window -> timing.jsonl, so
    # auditors can see throughput trends without instrumenting reruns.
    timing_path = os.path.join(run_dir, "timing.jsonl")
    window = 1000
    win_start = time.time()
    done = 0

    # BUG-5: SIGTERM/SIGINT abort the loop via an exception so the
    # ontology dump below still runs; the open files close (and flush)
    # on the way out of the with-block.
    def _on_signal(signum: int, frame: Any) -> None:
        raise _Terminated(signum)

    prev_handlers = {}
    for sig in (signal.SIGTERM, signal.SIGINT):
        try:
            prev_handlers[sig] = signal.signal(sig, _on_signal)
        except ValueError:
            pass  # not the main thread; keep default delivery

    truncated_signum: Optional[int] = None
    wall_cap_elapsed: Optional[float] = None
    loop_start = time.time()
    try:
        with open(events_path, "w") as ef, open(truth_path, "w") as tf, \
                open(timing_path, "w") as gf:
            for _ in range(config.ticks):
                # In-harness pace enforcement (CV-4 / REM-5(c)): the
                # check runs BEFORE the tick, so the cap can overrun by
                # at most one tick's wall time; the dump path below is
                # the SIGTERM-clean one.
                if max_wall_seconds is not None:
                    elapsed = time.time() - loop_start
                    if elapsed >= max_wall_seconds:
                        raise _WallCapReached(elapsed)
                learner_scene, truth_toks = strip_and_shuffle(scene, rng)
                out = learner.tick(learner_scene)
                for ev in out.events:
                    ef.write(json.dumps(event_to_dict(ev)) + "\n")
                if pending is not None:
                    # pending is tick t-1; this scene is tick t (lag).
                    tf.write(json.dumps(
                        _fill_true_next(pending, scene.true_state)) + "\n")
                learner_tick = _learner_tick(out, scene.tick)
                sidecars.on_tick(scene, truth_toks, learner_tick)
                if tracer is not None:
                    tracer.record(learner_tick, scene, learner_scene,
                                  truth_toks, out)
                pending = _pending_truth(scene, truth_toks, learner_tick)
                # IC-3: one gym step per learner tick; the learner's
                # action (habit rule, IC-8; None for action-free gyms)
                # drives it.
                scene = gym.step(out.action)
                done += 1
                if done % window == 0 or done == config.ticks:
                    now = time.time()
                    n = window if done % window == 0 else done % window
                    row = {
                        "window_end_tick": done,
                        "window_ticks": n,
                        "seconds": round(now - win_start, 3),
                        "ticks_per_sec": round(
                            n / max(now - win_start, 1e-9), 2),
                    }
                    # TF-7/AN-1 (round 7): structure-mass counts at the
                    # window boundary (reporting only). win_start is
                    # re-stamped AFTER the count + write so their cost
                    # (O(#concepts + #contexts), microseconds) never
                    # pollutes the next window's ticks_per_sec.
                    row.update(_structure_counts(learner))
                    gf.write(json.dumps(row) + "\n")
                    gf.flush()
                    win_start = time.time()
            if pending is not None:
                # IC-23: the loop's final gym.step exists solely to
                # supply the last tick's true_next; the learner never
                # ticks on it.
                tf.write(json.dumps(
                    _fill_true_next(pending, scene.true_state)) + "\n")
    except _Terminated as term:
        truncated_signum = term.signum
    except _WallCapReached as cap:
        truncated_signum = signal.SIGTERM  # SIGTERM-clean dump path
        wall_cap_elapsed = cap.elapsed
    finally:
        for sig, handler in prev_handlers.items():
            signal.signal(sig, handler)
        if tracer is not None:
            tracer.close()  # flushed even on truncation (R6-T-1)
        sidecars.close()    # sidecars flushed even on truncation

    # BUG-5: the ontology is dumped even on SIGTERM/SIGINT truncation.
    ontology = learner.dump_ontology()
    if truncated_signum is not None:
        ontology["harness_truncated_at_tick"] = done
    if wall_cap_elapsed is not None:
        ontology["harness_wall_cap_seconds"] = max_wall_seconds
        ontology["harness_wall_elapsed_seconds"] = round(
            wall_cap_elapsed, 3)
    with open(os.path.join(run_dir, "ontology.json"), "w") as f:
        json.dump(ontology, f, indent=2)
    if wall_cap_elapsed is not None:
        note = ("TRUNCATION-NOTE: run self-truncated at its wall cap "
                "(REM-5(c)/CV-4 in-harness pace enforcement).\n"
                "cap_seconds: {}\nelapsed_seconds: {}\n"
                "truncated_at_tick: {}\nconfigured_ticks: {}\n"
                "ontology.json, sidecars, timing.jsonl flushed "
                "(SIGTERM-clean dump path).\n".format(
                    max_wall_seconds, round(wall_cap_elapsed, 3), done,
                    config.ticks))
        with open(os.path.join(run_dir, "TRUNCATION-NOTE.md"), "w") as f:
            f.write(note)
        print("run reached wall cap {} s at tick {}; ontology.json "
              "dumped to {}".format(max_wall_seconds, done, run_dir))
        raise SystemExit(128 + signal.SIGTERM)
    if truncated_signum is not None:
        print("run interrupted by signal {} at tick {}; ontology.json "
              "dumped to {}".format(truncated_signum, done, run_dir))
        raise SystemExit(128 + truncated_signum)


# =========================================================================
# CLI
# =========================================================================


def main(argv: Optional[list[str]] = None) -> str:
    args_list = list(sys.argv[1:] if argv is None else argv)
    _pin_hash_seed(args_list)  # BUG-5: never returns unless pinned
    parser = argparse.ArgumentParser(
        description="Gym experiment run driver (arch harness.py).")
    parser.add_argument("--gym", required=True,
                        help="gym name under src/gyms/ (IC-22)")
    parser.add_argument("--ticks", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=1,
                        help="base seed: sets gym and harness seeds "
                             "unless overridden (IC-24)")
    parser.add_argument("--gym-seed", type=int, default=None)
    parser.add_argument("--harness-seed", type=int, default=None)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--runs-dir", default=RUNS_DIR)
    parser.add_argument("--stage-tag", default="")
    parser.add_argument("--stub", action="store_true",
                        help="use the stage-0 StubLearner (IC-26)")
    parser.add_argument("--trace", action="store_true",
                        help="write a human-readable per-tick trace "
                             "(runs/<run-id>/trace.txt + "
                             "TRACE-README.txt) joining gym ground "
                             "truth with learner events; off by "
                             "default (R6-T-1). Read-only w.r.t. the "
                             "learner; events.jsonl is byte-identical "
                             "with or without it.")
    parser.add_argument("--config", default="as-written",
                        choices=["as-written", "prototype", "b-flat"],
                        help="learner configuration (R6-C-1; KPI W9): "
                             "'as-written' = theory-as-written (default; "
                             "headline runs); 'prototype' = the rounds "
                             "3-5 prototype mechanisms (audit probes "
                             "only); 'b-flat' = the W9 ablation twin -- "
                             "abstraction, pair monitors and the birth "
                             "branch disabled (the carried gym-"
                             "experiment learner; the K19/K23-K25 "
                             "baseline)")
    parser.add_argument("--routes", default="",
                        help="wave-3 cure routes (wave-2 evaluation "
                             "Section 5; registry Q-1), a string of "
                             "letters from 'abcde', each independently "
                             "ablatable: a = SM-2 band seeding at "
                             "nomination (W3R-FILL-1), b = FILL-14 "
                             "cold start derived from alpha_e "
                             "(W3R-FILL-2), c = AMD 3.1 familiarity "
                             "floor on certificate terminalization "
                             "(W3R-FILL-3), d = monitor dedup "
                             "outcome-change re-arm (W3R-FILL-4), "
                             "e = FILL-34 scope to declared regime-"
                             "modulated feature channels (W3R-FILL-5), "
                             "f = SM-21 challenge-death quorum also "
                             "read at the SMD 2.8 per-channel grain "
                             "(TRK3-FILL-1, AUTHOR-FLAGGED; track-3 "
                             "closeout). "
                             "Default '' = the wave-2 gated build.")
    parser.add_argument("--consolidation", default="pairwise",
                        choices=["pairwise", "runnerup"],
                        help="peer-consolidation variant (RU-VAR-1, "
                             "AUTHOR-FLAGGED): 'pairwise' = the SMD-2 "
                             "pair-monitor certificate path (default; "
                             "byte-identical current build); "
                             "'runnerup' = parallel ruling-#13 "
                             "runner-up adequacy monitors + the "
                             "three-way comparison over prequential "
                             "records at encounter closes (concept "
                             "tier; dissolution and the context tier "
                             "keep the pairwise species).")
    parser.add_argument("--context-floor", action="store_true",
                        help="TRACK-2 closeout (final-report 3.2 / "
                             "W2R-7; ledger TRK2-FILL-1, AUTHOR-"
                             "FLAGGED): context-tier incumbent "
                             "evidence floor at the acquisition "
                             "boundary -- a nu_K argmax win defers "
                             "(INT-FILL-1 discipline: logged, no "
                             "state) while the active context's "
                             "evidence-only terms are >= 0 against "
                             "FILL-24's flat reserved reference. "
                             "Default off = the R8/R9 build, "
                             "byte-identical.")
    parser.add_argument("--arm", default="a",
                        choices=["a", "b", "c", "cstate"],
                        help="attribution matrix arm (SCREEN-1 ledger "
                             "SCR-FILL-1; PREP-2 ledger SCR2-FILL-1, "
                             "AUTHOR-FLAGGED): what evidence a pair "
                             "monitor may consume. 'a' = pairwise-"
                             "commit (default; byte-identical current "
                             "build) -- stream x fed only by "
                             "observations COMMITTED to member x; "
                             "'b' = runner-up feed (the same evidence "
                             "event also feeds the other member's "
                             "stream when that member was a "
                             "co-activated runner-up on the committing "
                             "token); 'c' = PREP-2 REDEFINITION "
                             "(SCR2-FILL-1): runner-up monitors as the "
                             "single species on the concept peer tier, "
                             "made per-channel expressive -- a "
                             "refutation marks ONLY the responsible "
                             "channels (the TRK3-FILL-1 grain, reused) "
                             "instead of killing the pair, and the "
                             "verdict is the RU-FILL-2 refit-pooled-"
                             "predictive three-way over the monitors' "
                             "records; carries the TRK3-FILL-1 "
                             "distinctness-budget caveat, reported in "
                             "every run; 'cstate' = the SCREEN-1 'c' "
                             "reading preserved verbatim (sustained-"
                             "co-activation sharing state licensed "
                             "after cold_start_len(alpha_e) distinct "
                             "encounters) so the completed "
                             "screen1-tt-c-* cells stay reproducible.")
    parser.add_argument("--levers", default="",
                        choices=["", "basis", "suff", "basis+suff"],
                        help="SCREEN-1 levers (ledger SCR-FILL-2/3, "
                             "AUTHOR-FLAGGED). 'basis' = the "
                             "co-activation event's participant basis "
                             "read N-ARY (nominate every admissible "
                             "pair in the co-activation set, not the "
                             "top-two pair only). 'suff' = the "
                             "consolidation fire's sufficiency "
                             "condition read at the SMD 2.8 "
                             "per-channel ledger grain (a non-starved "
                             "monitor with a FULLY certified ledger "
                             "is ripe) instead of the pooled SM-5 "
                             "quorum. Default '' = neither.")
    parser.add_argument("--lever-basis", default="off",
                        choices=["on", "off"],
                        help="PREP-2 lever (ledger SCR2-FILL-2, "
                             "AUTHOR-FLAGGED): widen the CONCEPT-TIER "
                             "comparison's evidence basis to "
                             "relational participation (r:<type> "
                             "presence + value chain) and context "
                             "participation (k:<ctx> presence), "
                             "parity with the context tier -- the "
                             "fidelity repair toward the tex ('the "
                             "concept instances ... also contribute "
                             "their known relationships and previous "
                             "behaviors'). Captured at commit; read "
                             "by the record comparisons (three-way "
                             "and the RU-FILL-2 refit verdict). "
                             "Default off = byte-identical.")
    parser.add_argument("--lever-suff", default="off",
                        choices=["on", "off"],
                        help="PREP-2 lever (ledger SCR2-FILL-3, "
                             "AUTHOR-FLAGGED): decide the "
                             "consolidation shape on the CERTIFIED "
                             "SUBSET when the certified-SHARED "
                             "channels pay the node price "
                             "(log(1/p_new) - log(1+|v|/v0)) on "
                             "their own; unsettled channels stay "
                             "with the children (the divergent "
                             "placement) and re-hoist later via the "
                             "existing AMD 7.1 path; starved "
                             "monitors still defer (REM-2). Default "
                             "off = byte-identical.")
    parser.add_argument("--max-wall-seconds", type=float, default=None,
                        help="in-harness wall-clock cap (REM-5(c), "
                             "wave-1 CV-4): the run loop checks elapsed "
                             "time each tick and self-truncates through "
                             "the SIGTERM-clean dump path (ontology/"
                             "sidecars/timing flushed, TRUNCATION-"
                             "NOTE.md written, exit 143). Replaces the "
                             "external pace-cap poller as the "
                             "enforcement mechanism; default: no cap.")
    parser.add_argument("--dedup", default="per-bucket",
                        choices=["per-bucket", "strict"],
                        help="spec 6.1 R4(b) behavioral-dedup reading "
                             "(R8-C-1; author decision D5 / waiver "
                             "R7-G-1): 'per-bucket' = round-7 R7-F-2 "
                             "reading (default; one increment per "
                             "outcome change to an unscored delta "
                             "bucket); 'strict' = at most one further "
                             "increment per transform type per "
                             "encounter beyond the first. Affects ONLY "
                             "identity-monitor behavior bookkeeping.")
    args = parser.parse_args(args_list)

    gym_seed = args.gym_seed if args.gym_seed is not None else args.seed
    harness_seed = (args.harness_seed if args.harness_seed is not None
                    else args.seed)
    run_id = args.run_id or "{}-s{}-t{}-{}".format(
        args.gym, args.seed, args.ticks, time.strftime("%Y%m%d-%H%M%S"))
    run_dir = os.path.join(args.runs_dir, run_id)

    config = RunConfig(gym_name=args.gym, gym_seed=gym_seed,
                       harness_seed=harness_seed, ticks=args.ticks,
                       stage_tag=args.stage_tag,
                       learner=LearnerConfig(
                           mode=args.config, dedup=args.dedup,
                           routes=args.routes,
                           consolidation=args.consolidation,
                           context_floor=args.context_floor,
                           arm=args.arm, levers=args.levers,
                           lever_basis=(args.lever_basis == "on"),
                           lever_suff=(args.lever_suff == "on")))
    gym = build_gym(args.gym, args.ticks)
    if args.stub:
        learner = StubLearner(gym.extractor_registry(),
                              gym.relation_registry(), config.learner)
        _run_loop(gym, learner, config, run_dir, trace=args.trace,
                  max_wall_seconds=args.max_wall_seconds)
    else:
        run_experiment(gym, config, run_dir, trace=args.trace,
                       max_wall_seconds=args.max_wall_seconds)
    print(run_dir)
    return run_dir


if __name__ == "__main__":
    main()
