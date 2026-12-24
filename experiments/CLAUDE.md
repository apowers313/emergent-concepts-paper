# experiments/

Empirical validation campaigns for the architecture described in
emergent-concepts.tex and research/matching-clean-room/architecture-spec.md.
Two campaigns live here, both CLOSED and both blocked on author decisions:

- **gym-experiment/** -- does the base matching/acquisition/prediction spine
  work at all, from an empty ontology? Ran 2026-07-31 to 08-02, 9 rounds,
  verdict MIXED. **Frozen evidence record: never modify it.**
- **abstraction-experiment/** -- does abstraction (hoist/inherit/override)
  plus shadow monitors work on top of that spine? Ran 2026-08-04 to 08-05,
  successor campaign, forked from gym's src/. Verdict split.

Each has its own CLAUDE.md with campaign specifics. Read that before
touching either.

## THIS CODE IS NOT PSEUDOCODE

The root CLAUDE.md says all code in this project is illustrative pseudocode
optimized for readability, with runnability explicitly not a goal. **That
rule does not apply under experiments/.** This is real, running,
numpy-only Python (~1.2 MB per campaign) whose entire purpose is to produce
empirical evidence. Runnability, determinism, and fidelity to the spec are
the point. Do not "simplify" it toward the pseudocode style, and do not
treat its behavior as illustrative -- measured behavior here is the
campaign's product.

The root rule still governs research/emergent architecture v9.py and the
.tex appendix. Those are unrelated to this tree.

## Source-of-truth position

Experiments are DOWNSTREAM artifacts. Under the root CLAUDE.md's hierarchy
they are supporting material: useful detail, never authority. An experiment
finding never overrides emergent-concepts.tex or research/author-rulings.md,
and a deviation an implementer chose does not amend the theory. What
experiments produce is *evidence the author rules on* -- which is why both
campaigns end in author-decision queues rather than in conclusions.

When a run contradicts the spec, the finding is "the spec's claim did not
reproduce," not "the spec is wrong." Surface it; do not resolve it.

## Shared conventions (both campaigns)

- **A run** = one gym at one seed, stepped N ticks. One gym step = one
  learner tick = one snapshot.
- **Run artifacts** live in `runs/<run-id>/`: `config.json`,
  `events.jsonl` (one line per learner event), `truth.jsonl` (harness-side
  ground truth, written with a one-tick lag so the gym cannot peek ahead),
  `ontology.json` (final dump), `metrics.jsonl` (written OFFLINE by
  `analysis.py`, per 1000-tick window plus a cumulative line), `timing.jsonl`,
  `report.md`.
- **Learner/gym isolation** is structural and enforced: `gym_api.strip_and_shuffle`
  is the only constructor of a `LearnerScene`; it removes object_id and kind
  and reshuffles token order every tick with its own RNG so position cannot
  leak identity. Learner modules import nothing from `gyms/` or `harness.py`
  -- there is a grep test for this in the smoke suite. Do not break it.
- **Determinism**: seeded runs, `PYTHONHASHSEED=0` for replay probes;
  instruments must be proven pure-logging by byte-identical twins before
  their output may inform a verdict.
- **No tuned thresholds.** The architecture's central claim is that it has
  none. Every constant must trace to a documented convention in the sources
  or to a ledger entry. This rule held across both campaigns and is reported
  as a result in its own right -- do not be the session that breaks it.
- ASCII only, numpy-only, ports 9000-9099 if a server is ever needed, and
  commit only as the root CLAUDE.md says (section "Committing").

## Reading results honestly

**Run-owner summaries are never evidence.** Both campaigns require results
to be re-derived from artifacts by an independent adversarial auditor;
those re-derivations live in `audits/`. If you are asked whether something
worked, read the audit or the artifacts, not the report prose.

Watch for these, both campaigns have them:
- Results quarantined by a later bug fix (numbers from before a fix are
  biased evidence, not weak evidence).
- Verdict clauses that changed between rounds -- rows are not comparable
  across clause versions.
- UNDERPOWERED / PRECONDITION-EMPTY / NOT-EXERCISED, which never convert
  to PASS.

## Deviation records -- read these before believing the code matches the spec

Neither campaign claims an unqualified match to the spec. Both keep an
explicit register:
- gym: `implementation-choices.md` (~6.5k lines, IC-n and R1-* .. R9-*
  entries) plus a waiver table in `audits/tex-gate-round6-pass1.md`.
- abstraction: `modification-ledger.md` (~2.6k lines), which distinguishes
  a FILLING (source left the decision open) from a MODIFICATION (a described
  algorithm was changed), sha256-frozen per wave.

## Cross-cutting gaps a future session will trip over

These are true of BOTH trees and are the highest-value things to know:

0. **Both trees implement a structure the theory now excludes.** The author
   ruled on 2026-08-07 that **Concepts must not have Feature edges** --
   features reach Concepts only through FeatureGroups (tex l.348-349). Both
   `src/graph.py` files give the Concept dataclass a
   `feature_edges: dict[str, ValueEdge]`, and the matcher reads
   `concept.feature_edges` directly; there is no FeatureGroup class in either
   tree. If a Concept has exactly one FeatureGroup the code is isomorphic to
   the theory and results stand as measured, but the multi-FeatureGroup
   capability (appearance modes -- a dog from the front and from behind as
   two FeatureGroups under one Concept) was never exercised. Treat any
   conclusion about occlusion robustness, appearance variation, or kind
   recovery accordingly. Analysis in tmp/concept-feature-edge-ruling.md.

1. **The encounter boundary is not implemented as specified.** The spec
   defines an attendance event as the first binding of a tracked instance to
   a structure within an encounter. In code, an attendance event is simply
   **the birth of a new track** (`learner.py`, `if new_track and interp.kind
   != "novelty"`). There is no per-encounter dedup at that site. An encounter
   is therefore whatever track death makes it: a track dies after 2
   consecutive unbound snapshots (`scene.py`, `_track_gap = 1`).
   abstraction/ later added a declared encounter rule (`scene.encounter_ends`,
   FILL-1) but **it has no callers** -- so a track spanning 40 episodes still
   contributes exactly one attendance event. The attendance rate consequently
   varies ~1000x between gyms.
2. **There is no retrieval index.** Matching is a full linear scan over all
   live concepts; sublinearity was declared not-under-test. The spec's
   inverted index, prepaid absence scalar B_C, and admissible bounds do not
   exist in either tree.
3. **The concept-tier identity monitor's challenger mixture is degenerate.**
   Every call site passes only `{"background": 0.0}`; rivals are never
   materialized and the shadow is never fed, so it silently doubles the
   background. It remains a valid (conservative) e-process but is only a
   "predicts worse than background" detector. The context tier does build the
   full mixture, and the shadow is real at re-arbitration time -- so the
   machinery exists and was simply not wired at that one tier.

Absences 2 and 3 are declared, not hidden; treat any monitor-derived
concept-tier result accordingly.

## Working here

- The two trees share most of `src/` by descent. Before assuming a fix
  applies to both, diff the file -- abstraction's `merge.py` is a superset
  of gym's, `edges.py` and the `llr()` core are byte-identical.
- Both campaigns end in author-decision queues (gym: D1-D5, F1-F14;
  abstraction: 12 items). Per both mission briefs, further large runs are
  pointless until those are ruled. Do not launch a campaign-scale run to
  answer a question that is actually waiting on a ruling.

## Claude Session History

- Past Claude Code sessions for this project (transcripts, subagent logs, workflows, memory) are archived in ./.claudehistory/. Look there for context from earlier work. Synced by ~/bin/claude-history-sync.sh.
