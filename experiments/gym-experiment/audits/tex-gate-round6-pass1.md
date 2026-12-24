# Adversarial Tex+Spec Consistency Gate -- Round 6, Pass 1

Date: 2026-08-02. Gate agent (author directive 2), first pass over the
round-6 build (the R6-C theory-as-written configuration switch + the
R6-T trace instrumentation). VERDICT AT THE TOP:

**PASS. Experiments may launch on this build (src/ at 2026-08-02
08:48-09:21 mtimes) in --config as-written, subject to the standing
waiver-candidate sheet (author-decision-sheet.md) going to the author.**

Zero blocking deviations. Zero unrecorded major deviations. Zero NEW
deviations found by this pass (nothing added to the waiver sheet). The
directive-5 invention-policing mandate is verified by code inspection
AND by events in the smoke runs, independently re-derived by this gate
(probe written and run by the gate, not the implementer's checker).

Sources: emergent-concepts.tex (read-only) as amended by
research/author-rulings.md #2-#13; tmp/matching-clean-room/
architecture-spec.md (spec 4.1/4.2 read verbatim for this pass); prior
state = audits/tex-gate-round5-pass2.md; implementation-choices.md
through R6-T-3; registry.md; mission-brief.md AUTHOR DIRECTIVES 1-6.

Gate probe: scratchpad r6_gate_probe.py (independent; TOTAL FAILURES 0
over runs r6-{gc,ow,mule,mi}-800-s1 + -det twins, r6-proto-gc-300-s1,
r6-trace-gc-300-s1 + -notrace twin). Additional independent evidence
derived by this gate is cited inline below.

--------------------------------------------------------------------------
## 1. Mandate 1 (FIDELITY): round-5 pass-2 state still holds
--------------------------------------------------------------------------

Files changed since the round-5 pass-2 gate (which cleared src/ at
2026-08-01 13:02-13:29): acquisition.py, analysis.py, contexts.py,
harness.py, interfaces.py, learner.py, merge.py, monitors.py,
gyms/mule.py, gyms/mule_insight.py (new), trace.py (new). Everything
else -- graph.py, edges.py, matching.py, prediction.py, background.py,
journal.py, scene.py, gym_api.py, gyms/gridcreatures.py,
gyms/objectworld.py -- is byte-untouched since that gate (mtimes at or
before 2026-08-01 13:02), so its pass-2 primitive-by-primitive
verification (Beta/NG math verbatim, ruling #11 relationship structure,
episodic timeline, ruling #12 argmax, ruling #13 monitors, ruling #10
re-match, ruling #9 priming, valence rulings #3/#6, no Dirichlet,
LC-4 ledger single-ownership) carries over.

THE DECISIVE FIDELITY TEST (derived by this gate, not taken from the
implementer): if the round-6 edits are pure configuration gating, then
--config prototype must reproduce the round-5 gate-verified build
EXACTLY. It does: r6-proto-gc-300-s1 (new build, prototype mode) vs
r5s-gc-1500-s1 (round-5 build, same gym_seed 1 / harness_seed 1) --
event streams for ticks 1..300 are IDENTICAL, all 5468 JSON lines
byte-equal. Every mechanism shared between the two modes (matching,
acquisition, prediction, concept-tier merge/monitors, ledger, timeline,
relationships) is therefore bit-preserved; the only behavior-bearing
new code is the as-written branches, each of which was read line by
line (section 2).

Harness/trace edits landed AFTER the smoke matrix ran (harness.py /
interfaces.py / analysis.py / trace.py mtimes 09:14-09:21 vs smoke runs
~08:52). Cross-check: r6-trace-gc-300-s1 (post-edit harness) vs
r6-gc-800-s1 (smoke-era harness), same seeds -- event streams for
ticks 1..300 IDENTICAL (5599 lines). The harness/trace changes alter
no learner behavior. Trace non-interference proper: traced vs untraced
twins sha256-identical on events.jsonl AND ontology.json (probe re-run
by this gate).

Gym-side: mule.py population refactor claims bit-identity at defaults
(6/3/3). Independently confirmed: truth.jsonl prefix (790 rows) of
r6-mule-800-s1 (new build) vs r5s-mule-1500-s1 (round-5 build, same
seeds) is byte-identical. mule_insight.py contains WORLD-CONSTANT
overrides only ({n_gliders: 6, n_pulsers: 1, n_drifters: 1}); no
mechanism, no learner knob. World as declared in the dump: 8 distinct
individuals (3 cw + 3 ccw gliders, 1 pulser, 1 drifter), all 8
attended on every one of 800 ticks (6400/6400 token-rows) -- rotation
is a no-op as designed (R6-C-6).

Analysis: the round-6 additions (_tag_phase_kind,
_prediction_phase_split, the two metrics keys, the report section) are
additive reporting rows per author directive 6 -- threshold-free, no
verdict clause reads them (grep-verified: no phase term reaches any
verdict function).

Waiver-list re-verification (pass-2 table, line by line): every entry
re-checked for presence and recorded status -- see section 4. Two
majors from the pass-2 table (scene-edge species; context-merge
backstop within the merge-machinery family) are now INACTIVE in the
headline as-written configuration (prototype-only), which narrows the
active deviation surface; no waiver was silently dropped from the
record.

--------------------------------------------------------------------------
## 2. Mandate 2 (INVENTION POLICING, directive 5): verified
--------------------------------------------------------------------------

The reclassified round-3-5 inventions (F1-A detector birth route +
prequential shadow, scene-level context edges, context-tier merge
backstop + SplitEvidenceRegistry support rules) are confirmed INACTIVE
in --config as-written, by code inspection AND by events.

(a) NO SCENE-EDGE TERMS IN CONTEXT SCORING. Code: learner.py:816-822
empties scene_values/scene_deltas at the top of _context_step in
as-written mode -- no scene-background sculpt (823-828 skipped), no
reading offered to the argmax, acquire_context receives {} (847-849),
_sculpt_scene gated (950-952), and the escape-locus payload's
scene_values/scene_deltas lists are built only in prototype mode, so
acquisition.acquire_scene_edge (marked PROTOTYPE, acquisition.py:201)
is unreachable. contexts._scene_terms (272) iterates candidate
scene_edges -- none can exist, so it contributes exactly 0. Events:
zero edge_acquired with edge_kind scene/scene_delta in all five
as-written runs (GC edge kinds: feature 14, rung 111, relation 885);
zero scene edges in any dumped context. Prototype control: the same
probe finds 20 scene-edge acquisitions in r6-proto-gc-300-s1 -- the
switch separates.

(b) NO DETECTOR-ROUTE CONTEXT BIRTHS. Code: learner.py:1269-1280 --
in as-written mode a context-monitor fire appends the
ContextMonitorFired event, restarts a fresh chain on the retained
tenure, and RETURNS before monitors.rearbitrate_context (itself marked
PROTOTYPE, monitors.py:798); the bifurcation birth block
(learner.py:1281+) is unreachable. Events: 31 context_monitor_fired in
r6-gc-800-s1 (3 in ow, 3 in mule) with ZERO context_rearbitration
events and ZERO context_acquired on any fire tick -- every one of the
19 GC context births is a nu_K argmax win (spec 4.1's one-shot route).
Prototype control: 7 context re-arbitrations in the proto run.

(c) NO CONTEXT MERGES. Code: near-spawn test gated
(learner.py:871-879), confusion pairs never recorded
(learner.py:838-844), episode-commit context merge loop runs over an
always-empty set (learner.py:1489-1510), SplitEvidenceRegistry never
registers (detector births do not exist); merge.context_merge_test and
SplitEvidenceRegistry marked PROTOTYPE (merge.py:930/1295). Events:
zero context_merge events and zero context aliases in all as-written
dumps (probe walks every dumped context; alias_of None everywhere).
Prototype control: 3 context merges in the proto run.

(d) THE CONTEXT TIER RUNS THE SPEC 4.2 MONITOR. contexts.py
ContextMonitor in mode="as-written" (learner passes it explicitly,
learner.py:975-978) implements 4.2's sentence-by-sentence content:
null = still-in-K_act (FrozenContextView committed-state masking --
the Section-6 species' own rule, BUG-13 fix class, correctly KEPT);
challenger mixture = episodic successors at frozen tempered ledger
masses (a~_j + 1) + nu_K at mass 1 (ruling #12's reserved comparison;
Z_mix = sum m_j + 1, contexts.py:903-906); NO shadow (887); evidence
= member arrivals/departures + relation resolutions ONLY
(learner.py:1019-1024 returns before scene/transform feeds -- spec
4.2's evidence list verbatim); per-tenure dedup key = (event kind,
type) (contexts.py:925-931, the original IC-11 key); no pre-commit
spending (981-1003); firing reopens the 4.1 argmax and never evicts
by itself (the next snapshot's full-slate argmax IS the reopened
decision under IC-3); processed FIRST in the same-tick discipline
(learner.py:394 before 395, spec 4.2/6.3). Boundary = alpha_s0 with
the ruling-#3/#6 valence shift, spent per chain, chain = tenure
intersect episode -- the per-TENURE spending of 4.2 up to the IC-1
valve and the fresh-chain-after-fire filling, recorded in R6-C-2 as
the smallest filling, not claimed as ruled.

(e) TRACE IS HARNESS-SIDE ONLY; LEARNER UNTOUCHED BY IT. Zero trace
references in learner.py, matching.py, contexts.py, monitors.py,
merge.py, acquisition.py, graph.py, edges.py, prediction.py,
background.py, journal.py (grep). trace.py reads plain data attributes
only (getattr / dict reads; p_new printed from the event stream, never
from a ledger method -- no lazy-decay mutation risk); the hook sits
after learner.tick() in _run_loop (harness.py:292-294) and passes
nothing back; TraceWriter uses no RNG and closes in the finally block.
Empirical proof: traced/untraced twins byte-identical (events +
ontology sha256).

(f) KEPT MACHINERY CONFIRMED LIVE in as-written (R6-C-5's list is
real, not vacuous): concept-tier merges (4 in gc, 1 each in
ow/mule/mi), identity monitor fires with structure-scoring
re-arbitration (ow: 2 fires -> 2 rearbitrations incl. 1 bifurcation;
mule: 1 fire -> 1 rearbitration + 1 bifurcation), episodic timeline
populated (gc 494 entries, ow 197), RelationshipNodes populated (gc
616, ow 1010), count-ladder rung acquisitions (gc 111), localization
sub-ledgers (unchanged shared code). Determinism: all four -det twins
byte-identical (events + ontology).

(g) CONFIG PROVENANCE: config_mode recorded top-level AND as
learner.mode in every config.json (all 11 r6 run dirs checked);
auditors never infer the configuration from behavior.

--------------------------------------------------------------------------
## 3. Honest as-written behavior, noted for the run phase (not gate items)
--------------------------------------------------------------------------

- GC context tier degrades exactly as the round-1/2 record predicts for
  the theory as written: 19 contexts at 800 ticks, birth windows
  [11,0,2,6] (not falling), day/night mixed censuses -- the A-2
  lock/blob face, now the deliberate headline baseline (spec 4.2's own
  open item: "contexts currently have no merge machinery ...
  rearrangement-heavy environments can spawn contexts indefinitely").
  This is a RESULT to be captured, not fixed by design (directive 5).
- The original mule gym still presents the R5-S-4 re-encounter regime
  (author decision D3 pending); mule-insight is the in-view instrument
  that never crosses it.

--------------------------------------------------------------------------
## 4. Active mechanism fillings in as-written config, with recorded waivers
--------------------------------------------------------------------------

Complete list of mechanisms active in the headline configuration that
fill deliberately-open or tex-absent ground, each with its recorded
waiver (all pre-existing; none new this pass):

| # | Active filling | Recorded waiver | Severity |
|---|---|---|---|
| 1 | Attendance ledger + decayed Good-Turing p_new = (N1~+1)/(n~+2), tempered floored incumbent priors (ruling #12's reserved-mass filling) | spec E4; pass-2 table; author-decision-sheet D4 | minor |
| 2 | Spec 8.2(i) per-context prior localization (BUG-6 form) + localization horizon + q_r clock family | registry r3; R5-R1-7; decisions D2/D3 | major |
| 3 | Concept-tier merge machinery (spec 8.3/E8: near-spawn, confusion, rollup/retrospective-split; per-pair Lambda + eta) -- tex has no merge | spec 1.2/E8; R5-A-5/10/13; decision D1 | major |
| 4 | e-process identity monitors, shadow concepts, rollup, alpha_s0, retain/reassign/bifurcate re-arbitration (ruling #13 fillings; concept tier only now) | IC-7; f1-evaluation asks; pass-2 table | minor |
| 5 | Spec 4.2 monitor fillings: nu_K at mass 1 scoring r = 0; alpha_s0 per chain (chain = tenure intersect episode; fresh chain after fire / IC-1 valve); IC-11 coarse dedup key; no pre-commit spending; null-coverage discipline kept | R6-C-2 | minor |
| 6 | Count ladders as multiplicity-only Beta hazard chains (spec 4.3 AUTHOR-RULING-REQUIRED) | R5-R1-3 | minor |
| 7 | Successor smoothing honest reading (episodic Beta aggregation, not a value law); action edges presence-only vs tex ~> | R5-G-3(c) | minor |
| 8 | Prediction fallback L5 WORLD_PRIOR / L6 persistence (tex-absent scaffolding) | R5-G-3(b) | minor |
| 9 | Per-instance FG edge collapse -> InstanceRecords (FIFO 64); timeline span aggregation; DUMP_TAIL | R5-G-3(d); R5-R2-4 | minor |
| 10 | Mereology absent from gyms; reification unexercised (ruling #2) | R5-G-3(a) | minor |
| 11 | R5-G2P-2 on_first_binding docstring wording (presentational) | R5-G2P-2 | minor |

Now INACTIVE in as-written (prototype-only; waivers retained for the
follow-up report, per directive 5's PROTOTYPE EVIDENCE
reclassification): scene/scene-delta edge species (IC-F1-2; was
major), F1-A detector birth route + shadow (registry F1-A), context
merge backstop + SplitEvidenceRegistry (IC-F1-20(v)), R5-G2P-1
(context near-spawn founding-attendance transfer -- the triggering
path cannot run in as-written).

Round-6 additions that are fillings of nothing (no theory content):
the mode switch itself (R6-C-1), the mule-insight world-constant
variant (R6-C-6, verified constants-only), the trace instrumentation
(R6-T-1, harness-side), the phase-conditioned analysis rows (R6-T-2,
reporting only, directive 6).

--------------------------------------------------------------------------
## 5. Deviation table (this pass)
--------------------------------------------------------------------------

| ID | Severity | Class | Status |
|---|---|---|---|
| (none new) | -- | -- | This pass found zero new deviations; the standing table is section 4 |

Zero blocking. Zero unrecorded major. Every active major is a recorded
author-facing waiver candidate already on the decision sheet.
GATE: **PASS**.

--------------------------------------------------------------------------
## 6. Launch conditions
--------------------------------------------------------------------------

1. Headline runs launch ONLY with --config as-written (the harness
   default); any run whose config.json lacks config_mode: "as-written"
   is not headline evidence.
2. This gate clears the build at src/ mtimes 2026-08-02 08:48-09:21.
   Any later change to src/ re-opens the gate.
3. Author directive 1 stands: the r6 smoke matrix (800 ticks x 4 gyms
   + twins) is clean on this build; large runs may proceed per the
   round-6 plan, subject to the registry's standing note that the
   author decisions D1-D4 remain pending (the as-written config is the
   theory-as-written baseline the directives ask for, so D1/D2-gated
   redesigns do NOT block as-written headline runs; they gate any
   return to the prototype mechanisms).
4. Trace runs are for designated small-to-mid runs (~5 KB/tick), not
   the full matrix (R6-T-3).
5. Analysis/audit discipline unchanged: pre-r5d p_new-derived numbers
   remain quarantined (R5-GR-5); as-written context-tier degradation
   (section 3) is a result to capture with evidence, never to patch by
   design (directive 5).
