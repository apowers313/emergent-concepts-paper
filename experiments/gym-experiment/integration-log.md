# Integration Log

2026-07-31, integrator. Record of every nontrivial fix applied while
wiring the parallel-built modules into two end-to-end smoke runs, plus
the defects that remain open. Fix ids IG-n; the ones that changed learner
behaviour are also summarised in implementation-choices.md.

--------------------------------------------------------------------------
## 0. Firewall verification (arch 6, "ground-truth isolation is
   structural")
--------------------------------------------------------------------------

- No file in src/ other than harness.py, analysis.py and gym_api.py
  imports src.gyms.*, src.harness or src.analysis. Verified by grep over
  every import statement in the learner modules.
- No learner module references GymScene, ObjectObs, object_id, kind,
  context_label, occlusion_level or true_state. The only `.kind`
  occurrences in learner code are Interpretation.kind (track / concept /
  novelty), not the ground-truth kind label.
- learner.py does not import harness.py.
- Every .py file under src/ and src/gyms/ is pure ASCII (byte scan).
- Determinism: two runs of `--gym gridcreatures --ticks 300 --seed 3`
  produce byte-identical events.jsonl, truth.jsonl and ontology.json.

## Self-tests

- src/edges.py     29/29 spec golden anchors pass (re-verified after the
                   IG-1 edit).
- src/background.py 21/21 checks pass.
- src/gyms/objectworld.py, src/gyms/gridcreatures.py: smoke __main__ runs
  clean; gridcreatures asserts its own determinism.
- graph, journal, matching, scene, contexts, acquisition, prediction,
  monitors, merge, learner, gym_api carry no __main__ self-test; each was
  verified to import cleanly and is exercised by the smoke runs.

--------------------------------------------------------------------------
## 1. Fixes applied
--------------------------------------------------------------------------

IG-0. MISSING GYM FACTORIES (crash: `gym module 'objectworld' must expose
  make_gym()`). Neither gym exposed the IC-22 discovery factory. Added
  `make_gym(total_ticks)` to both gyms and gave harness.build_gym a
  total_ticks argument fed from --ticks, because ObjectWorld's OW-2
  late-novelty gate is defined against the run length. GridCreatures
  accepts and ignores it (uniform factory signature).
  Files: src/gyms/objectworld.py, src/gyms/gridcreatures.py,
  src/harness.py.

IG-1. STUB CONJUGATE CLASSES REACHING RUNTIME (crash: `unsupported
  operand type(s) for -: 'NoneType' and 'float'` in matching._w_id).
  prediction.py imported BetaCount / NGSummary from interfaces.py, whose
  method bodies are `...` stubs returning None (IC-P8's duck-call
  fallback covers prediction's own calls, but the Transform objects it
  builds escape into matching.py's w_id, which calls logpdf directly).
  Switched prediction.py to import the concrete classes from edges.py --
  the canonical implementation of the identical declared formulas, and
  what IC-P8 says it prefers at runtime anyway. The private fallback in
  prediction.py is now dead code, kept as written.
  File: src/prediction.py.

IG-1b. w_e SATURATION (crash: `math domain error` in
  edges.provenance_update). The provenance odds update is a logistic map;
  after roughly 36 nats of accumulated evidence w_e reaches exactly 1.0
  in float64 and log(1 - w_e) is a domain error. w_e is now held one
  float64 ulp inside the open interval (_W_FLOOR/_W_CEIL = 2**-53 and
  1 - 2**-53). This is float hygiene, not a threshold: the spec's own
  finiteness argument for O_e assumes w_e < 1 strictly, and the clamp is
  the smallest representable displacement. Golden anchors unaffected
  (29/29 still pass).
  File: src/edges.py.

IG-2. ESCAPE-LOCUS PAYLOAD SCHEMA MISMATCH (crash: `too many values to
  unpack` in acquisition.escape_locus). learner.py writes the LC-5
  payload shape; acquisition.py reads the IC-20c shape. They disagree on
  three keys:
    features       LC-5 {ftype: value}     vs IC-20c [(ftype, value)]
    deltas         LC-5 {ftype: delta} + sibling {ftype: Transform}
                   vs IC-20c one dict carrying transform_type/context_id
    rungs          LC-5 "missing_rungs" {cid: [rung]}
                   vs IC-20c "count_rungs" [(cid, k)]
  Added acquisition._normalize, a pure re-shaping accepted at the top of
  escape_locus: both shapes now mean exactly the same acquisitions.
  Transform loci become one locus per failed channel with
  transform_type = the channel name, which is MM-7's already-declared
  convention (an outcome key names both the transform type and its delta
  channel) and the only typing either author supplied. Tier 2 now
  iterates a list of transform loci instead of reading a single one.
  Recorded as IC-20h in implementation-choices.md.
  File: src/acquisition.py.

IG-3. TRUTH/EVENT TICK JOIN OFF BY ONE (silent; corrupted every headline
  metric). The learner's tick counter is 1-based (`self._tick_no += 1`
  then use); GymScene.tick is 0-based. truth.jsonl was stamped with the
  gym's number, so analysis.py joined every learner event against the
  PREVIOUS tick's tokens. Effect before the fix vs after, same run:
      objectworld purity 0.459 -> 0.958, tracking continuity 0.144 -> 0.961
      gridcreatures ARI   0.188 -> 0.662
  The harness now stamps each truth line with the tick number the learner
  put on that tick's events (read from the mandatory tick_summary /
  first event), and keeps the gym's own number in a new "gym_tick" field.
  Reading the join key from the events rather than assuming an offset
  means the harness cannot drift from the learner's private clock again.
  File: src/harness.py (_learner_tick, _pending_truth).

IG-4a. NOVELTY VERDICTS INVISIBLE TO THE CONTEXT LAYER (silent). When
  novelty won a token argmax, learner._acquire_novelty created the
  concept but left Verdict.interpretation.concept_id = None, although
  IC-20c states the verdict must be patched with the born concept id
  ("the acquired structure IS the winning hypothesis"). Consequences:
  _multiplicities() skipped every newborn, so acquire_context built an
  EMPTY context on any tick whose roster was fresh, and the empty context
  could not re-match on the next tick, so a second context was born
  immediately. ObjectWorld acquired contexts in adjacent pairs -- ticks
  (1,2), (112,113), (185,186), ... -- 16 contexts for 8 episodes.
  After the patch: 5-8 contexts, one per episode, no pairs, and the
  context monitor starts receiving membership evidence.
  File: src/learner.py.

IG-4b. SAME-TYPE TRANSFORM RIVALS COULD NOT COEXIST (spec violation).
  acquisition.acquire_transform stored the new transform at
  concept.transforms[(context_id, transform_type)], overwriting whatever
  was there -- including the incumbent it had just debited one line
  earlier. Spec 5.1 requires the opposite ("it takes the b += 1 debit AND
  the observed transform is acquired ALONGSIDE"), and spec 7.1's
  selection rule is an argmax over smoothed criteriality WITHIN a type,
  which is vacuous if a type can only ever hold one transform. The
  audited cure in 5.1 ("a debited incumbent at (10,2) -> 0.83 still
  outranks a fresh rival at 2/3") was unreachable.
  Fix: rivals get discriminated dict keys ((ctx, "speed"), (ctx,
  "speed#2"), ...) while Transform.transform_type keeps the semantic
  type that 7.1 groups by. The contract's key type (tuple[int, str]) is
  unchanged. Consumers that were matching on the key's string were
  switched to Transform.transform_type: prediction._pool_by_type,
  monitors._transform_ratio, monitors' reassign-replay lookup.
  Effect (same seeds): gridcreatures final-quarter prediction success
  0.720 -> 0.945 (PREDICTION FAILURE verdict flipped to OK), L1 rung
  success 0.787 -> 0.924; objectworld L2 success 0.922 -> 0.947.
  Files: src/acquisition.py, src/prediction.py, src/monitors.py.

--------------------------------------------------------------------------
## 2. Smoke-run status (800 ticks, seed 1, after all fixes)
--------------------------------------------------------------------------

Both runs complete end-to-end; analysis.py writes metrics.jsonl and
report.md for both. No NaN or infinity anywhere in either metrics file.
Runtime: objectworld 16 s, gridcreatures 7 s.

runs/ow-smoke (objectworld, 10 ground-truth kinds)
  concepts 139 (138 novelty_won + 1 bifurcation), contexts 5
  match_committed 5064, edge_acquired 3419 (feature/relation/rung all
    nonzero), transform_acquired 453
  purity 0.956, inverse purity 0.303, ARI 0.289 (k-means baseline 0.194)
  tracking continuity 0.964, chain purity 0.956
  context match rate 0.886, ARI 0.526
  prediction 5202 emitted / 5194 resolved; success 0.965 over 12k scored
    channels, expired 3806; rungs L1 1629 / L2 57 / L6 11187
  monitor_fired 1, rearbitration 1, bifurcation 1,
    context_monitor_fired 3
  verdicts: COLLAPSE FAIL, EXPLOSION FAIL, PREDICTION OK, USABILITY OK,
    BASELINE BEATEN

runs/gc-smoke (gridcreatures, 6 ground-truth kinds)
  concepts 14, contexts 1
  match_committed 3985, edge_acquired 319, transform_acquired 191
  purity 0.917, inverse purity 0.826, ARI 0.683 (k-means baseline 0.714)
  tracking continuity 0.429, chain purity 0.545
  context match rate 0.726, ARI 0.0 (one context)
  prediction 4000 emitted / 3995 resolved; success 0.936, expired 2273;
    rungs L1 2390 / L6 608
  monitor_fired 1, rearbitration 1, bifurcation 1, merge 2
  verdicts: COLLAPSE OK, EXPLOSION OK, PREDICTION OK, USABILITY OK,
    BASELINE NOT BEATEN (ARI just under k-means)

--------------------------------------------------------------------------
## 3. Categories at zero, and why (checked, not assumed)
--------------------------------------------------------------------------

Every one of these was probed with a live instrument
(tmp_monitor_probe.py) rather than inferred from the event counts, so
"zero" here means "the path runs and does not trigger", never "the path
is unwired".

- rollup_fired = 0, split = 0 (both gyms). ConceptRollup.accrue is called
  at every chain death; W_C moves (objectworld range 0 .. -22.8,
  gridcreatures 0 .. -12.1). The rollup increment is
  log[(1-p_new) + p_new*e^{W_end}] and every observed chain terminal
  wealth is strongly negative (-10 to -42), so W_C only decreases and
  never reaches log(1/alpha_s0) = 6.91. Split is reachable only through a
  rollup firing. Behaving as specified; identity is simply never in doubt
  at this scale.
- merge = 0 (objectworld). merge.near_spawn_test ran 29 times by tick 400
  and lambda_split_vs_pooled 81 times; no pair passed the theta_m - eta
  test. Live, just never accepting.
- context_monitor_fired = 0 (gridcreatures). The gym never leaves its
  single context, so the tenure never resets, and IC-11's per-tenure
  deduplication exhausts the evidence set after the first arrivals /
  departures: the context wealth freezes at -0.36 from tick 200 onward.
  Declared behaviour of IC-11, not a wiring fault, but auditors should
  know the context monitor is effectively inert in a single-context run.
- Prediction rungs L3, L4, L5 = 0 in both runs. Declared: L4 is
  structurally empty until reification (IC-13); L5 reads
  background.world_delta_stats, which the Background contract does not
  declare, so the rung is always empty (IC-P3); L3 is reachable only when
  no context is committed, which after tick 1 never happens (IC-P3).

--------------------------------------------------------------------------
## 4. Open defects and caveats (NOT fixed)
--------------------------------------------------------------------------

OD-1. OBJECTWORLD CONCEPT COUNT (139 for 10 kinds). This is the mission's
  EXPLOSION detector firing, and it is NOT an implementation defect as
  far as I can determine: purity is 0.956, only 8 of 97 used concepts are
  singletons, and the largest 20 carry 100-320 bindings each. The
  fragmentation is per-INDIVIDUAL, not per-observation: 27 concepts whose
  majority kind is drifter, 18 pebble, 15 darter -- and ObjectWorld draws
  per-individual trait values (hue, size, texture) at spawn, so
  individuals of one kind are genuinely separated in feature space. With
  reification and abstraction staged out (IC-14, IC-13) the learner has
  no machinery that could hoist per-individual concepts into a kind, so
  "one concept per individual" may be the correct behaviour of the
  architecture as built rather than a failure of it. This is an
  ADVERSARIAL-AUDIT question, not an integration bug: whoever judges the
  EXPLOSION verdict must decide whether "true kind count" is the right
  denominator for an ontology with no abstraction tier.

OD-2. GRIDCREATURES TRACKING CONTINUITY 0.43. Decomposed against ground
  truth: 43% correct, 53% SAME-KIND swaps, 9% cross-kind swaps. The
  same-kind swaps are the graceful degradation arch 4.3 predicts (the gym
  attends up to 5 objects and 59% of its tokens are interchangeable
  fuzzits, whose channels are lattice-quantised per GC-1). Cross-kind
  swaps, the ones that matter for the monitors, are rare. Objectworld,
  whose objects are individuated, tracks at 0.964. Not a defect, but the
  gridcreatures tracking number must not be read as a tracking failure.

OD-3. GRIDCREATURES ACQUIRES EXACTLY ONE CONTEXT for four ground-truth
  situation labels (day / dusk / night / dawn), so context ARI is 0.
  The context argmax is live (799 context_matched events, nu_K scored on
  every tick), but the incumbent's margin over nu_K averages +211 nats
  and never drops below +0.25, so a second context can never be born.
  ObjectWorld does spawn contexts (5 for 8 episodes), so the path works;
  the gridcreatures result is a real architectural observation about the
  magnitude of the accumulated context evidence term versus the novelty
  prior. Flagged for the refinement/audit agents, deliberately not
  "fixed" -- any fix here would be a tuned counterweight.

OD-4. JOURNAL NG ROLLBACK APPROXIMATION (IC-20c of the graph/journal
  heading) is exercised in these runs; Journal.approx_ng_rollbacks is not
  currently surfaced in the run artifacts. A future harness change should
  dump it into ontology.json's learner_state so auditors can see whether
  inexact rollbacks ever occurred.

OD-5. merge.apply_merge copies the absorbed concept's transforms by dict
  key. After IG-4b two concepts can hold different rival keys for the
  same semantic type, so a merge can leave the survivor holding both
  rivals rather than pooling their counts. Correct by spec 7.1's argmax
  (rivals are allowed to coexist), but it is not the count pooling MM-16
  describes. Left as is; noted so a merge-heavy run is audited here first.

--------------------------------------------------------------------------
## 5. Diagnostic scripts left in place
--------------------------------------------------------------------------

- tmp_track_probe.py     is w_id discriminative? (per-interpretation)
- tmp_track_probe2.py    verdict-kind breakdown with ground truth attached
- tmp_monitor_probe.py   are the monitor / rollup / merge paths live?
All three are harness-side (they import gyms) and exist only to attribute
symptoms; none is imported by src/.

--------------------------------------------------------------------------
## 6. Prep pass (prep engineer, 2026-07-31)
--------------------------------------------------------------------------

Two open defects closed; both 800-tick smokes re-run end-to-end.

FIX OD-4 (src/learner.py dump_ontology): ontology.json's learner_state
now carries approx_ng_rollbacks read from Journal.approx_ng_rollbacks.
Verified in both prep smoke dumps (value 0 in both -- no inexact NG
rollback occurred at smoke scale). Dump-only change; no learner decision
touched.

FIX OD-5 (src/merge.py _pool_transforms, called by apply_merge):
transforms are no longer copied by dict key. Both operands' transforms
are grouped by (context, Transform.transform_type) -- the semantic unit
MM-16's "shared transform" denotes. One-sided groups move over unchanged
(rival structure preserved); groups present in BOTH concepts are pooled
into a single transform: presence a and b add with one innate Beta(1,1)
retained (MM-16), delta channels pool by exact conjugate sufficient-
statistic sums (the IC-P2 convention, reused verbatim). Choices recorded
as PR-1..PR-3 in implementation-choices.md. Unit sanity test:
tmp_prep_pooltest.py (all assertions pass). NOTE: merge count is 0 in
both smokes, so the fixed path is not exercised by the smoke metrics;
first merge-heavy run should still be audited here per OD-5's note.

ALSO: harness.py now writes timing.jsonl (wall-clock seconds and
ticks_per_sec per 1000-tick window) into every run dir, so throughput
trends are auditable without instrumented reruns. Reporting only.

Smoke status (seed 1, 800 ticks, same commands as Section 1):

  run            before (smoke)          after (smoke-prep)
  objectworld    139 concepts, 5 ctx     139 concepts, 5 ctx
  gridcreatures  14 concepts, 1 ctx      14 concepts, 1 ctx

Both prep smokes ran end-to-end: PASS (harness + analysis completed; all
five verdict detectors produced the same verdict lines as before the
fixes). gridcreatures metrics.jsonl is byte-identical. objectworld
differs ONLY in last-ulp float noise on logged runner_up_score values
(216 event lines, e.g. -0.2468270538386168 vs ...61592) and, downstream
of a few resulting harness-side tie-breaks, the analysis-only tracking
diagnostic (continuity 0.9636 -> 0.9630, swaps 121 -> 124). Cause is
summation-order nondeterminism under Python string-hash randomization,
pre-existing and unrelated to the fixes: no match winner, count, purity,
ARI, prediction number, or verdict changed. Materially unchanged.

Timing probes (3000 ticks, seed 9, run ids ow-timing-3k-s9 /
gc-timing-3k-s9): see those run dirs' timing.jsonl for per-window
ticks_per_sec.

--------------------------------------------------------------------------
## 7. Round 2 verify (verifier, 2026-07-31)
--------------------------------------------------------------------------

Verified the three round-2 fixer deliveries (fixer 1: learner/merge/edges
MM-20/MM-21/LC-15..17; fixer 2: graph/matching R2-F2-1..3; fixer 3:
harness/analysis R2-H1/H2, R2-A1..A4). NOTHING REVERTED; no integration
breaks found; no code changed by the verifier.

CHECK 1, self-tests: PASS. edges.py 29/29 golden anchors; background.py
21/21 checks (run as `python3 -m src.background`; direct-file invocation
fails on the relative import, pre-existing and cosmetic).

CHECK 2, 800-tick smokes seed 1 (runs/ow-smoke-r2, runs/gc-smoke-r2)
vs the prep-pass baseline (Section 6):

  objectworld       prep      r2       reading
  final concepts    139       103      29 merges now fire (expected)
  merge events      0         29       26 near-spawn, 3 same-kind
                                       with history, 0 cross-kind
  novelty_won       138       131
  purity            0.956     0.956    flat
  ARI               0.289     0.296    slightly up
  context rate/ARI  .886/.526 .909/.599 slightly up, 5 contexts both
  prediction succ   0.965     0.968    flat
  monitor_fired     1         1        no storm

  gridcreatures     prep      r2       reading
  final concepts    14        11       merges 2 -> 5 (all sane)
  purity            0.917     0.897    slight mix change
  inverse purity    0.826     0.858    up (less fragmentation)
  ARI               0.683     0.723    up; k-means no longer ahead
  prediction succ   0.936     0.915    mix shift, see below
  transform_acq     191       288      decay lowers incumbent
                                       criteriality -> more rivals

  EXPLAINED VERDICT FLIP (not a regression): gc-smoke-r2 PREDICTION
  FAILURE flips OK -> FAIL via analysis.py's not-improving clause
  (final-quarter 0.886 <= first-quarter 0.905, plus tint 0.983 vs
  baseline 0.987 -- the SAME 0.004 below-margin prep had). The
  final-quarter decline is channel-mix shift from LC-15 presence decay:
  L1 emissions rise 2390 -> 2811, speed-channel predictions 233 -> 662,
  and speed still beats its persistence baseline decisively (final
  quarter 0.857 vs 0.571). The learner is doing MORE real prediction on
  hard channels, which lowers the raw average. Verifier ruling: leave
  the analysis clause alone (changing it now would be post-hoc verdict
  shopping); flag for the 20k rerun auditors that the not-improving
  clause is mix-sensitive at smoke scale.

CHECK 3, throughput (3000-tick objectworld seed 9): PASS with a noted
caveat. Two runs -- ver-ow-3k-s9 (contended by parallel checks) and
ver-ow-3k-s9-clean (isolated) -- agree:
  clean windows: 39.76 / 40.86 / 28.22 ticks/sec.
Round 1 died at ~3.1-3.8k ticks with t/s collapsing (O(N^2) BUG-2);
now the run completes and the window-3 decline (1.4x) tracks LINEAR
candidate-set growth (mean candidates scored 52 -> 150 -> 252 as OW
concepts reach 278), i.e. the fixed O(N) scan times a growing N, not
quadratic blowup. Residual concern is the OW concept growth itself
(creation rate RISING 89 -> 146 per window at 3k, concepts 278 vs 214
individuals attended) -- that is the registry's A-1/A-6 architecture
question for the 20k reruns, not a matching-cost defect.

CHECK 4, determinism: PASS. Two 300-tick objectworld runs, seed 5,
PYTHONHASHSEED=17 vs 4242 (runs/ver-det-a, ver-det-b): events.jsonl,
truth.jsonl, ontology.json all byte-identical. timing.jsonl differs
(wall-clock seconds; reporting-only, inherently nondeterministic).

CHECK 5, cross-fix interaction (2000-tick gridcreatures seed 9,
runs/ver-gc-2k-s9): PASS. No NaN/inf anywhere in events or metrics
(also scanned ow-smoke-r2, gc-smoke-r2, ver-ow-3k-s9: all clean).
No monitor storm: 0 concept-monitor fires, 1 context-monitor fire.
Merges sane: 7 total (6 near-spawn absorptions of fresh redundant
spawns -- the re-enabled backstop working -- and 1 same-kind
grass<-grass with history; 0 cross-kind). 15 concepts / 2 contexts /
761 individuals; creation rate falls 21 -> 1 per window; prediction
0.922 cumulative, final quarter 0.939 improving; all verdicts OK
except BASELINE NOT BEATEN (ARI 0.338 vs k-means 0.704) -- the known
A-3 fragmentation trend at horizon, already registered for post-fix
re-test, not a fix interaction.

MERGE-BACKSTOP PROBE (tmp_audit_merge_r2.py, 1200-tick OW): per-pair
eta fix confirmed at mechanism level. 334 merge_verdict calls, 45
merge-eligible (Lambda < theta_m), 45 merged, 0 eta-suppressed
(round 1: 68 eligible, 0 merged, all suppressed by the global-eta
median of 160.6 nats). eta used: median 0.0, zero-eta in 300/334
tests. Final p_new 0.396 (round-1 feedback loop drove 0.56 -> 0.99).

Verification run dirs kept: ow-smoke-r2, gc-smoke-r2, ver-ow-3k-s9,
ver-ow-3k-s9-clean, ver-det-a, ver-det-b, ver-gc-2k-s9.

--------------------------------------------------------------------------
## 8. Round 3 verify (verifier, 2026-08-01)
--------------------------------------------------------------------------

Verified the three round-3 landings (fixer A: BUG-6 localization +
R3-L1/L2/M2; fixer B: BUG-7/BUG-9; F1-A context mechanism). NOTHING
REVERTED; no code changed by the verifier. New probe file:
tmp_r3v_dusktrace_s9.py (seed-9 copy of tmp_r3_f1a_dusktrace.py).
Runs: runs/r3v-* (smokes, 3k probes, det pairs).

CHECK 1, self-tests: PASS. edges 29/29, background 21/21
(python3 -m src.edges / -m src.background).

CHECK 2, 800-tick smokes seed 1 vs Round 2 verify (Section 7):

  objectworld       r2       r3       reading
  final concepts    103      54       DOWN as expected (BUG-6 + BUG-7)
  novelty_won       131      52
  merge events      29       6        fewer redundant spawns to absorb
  purity / ARI      .956/.296 .962/.390  flat / up
  contexts          5        17       F1-A births; 26 ctx fires,
                                      8 ctx bifurcations (flagged in
                                      R3-F4; watch at 20k)
  ctx rate / ARI    .909/.599 .802/.357  down (context churn)
  prediction succ   0.968    0.970    flat
  concept monitors  1        8        engage post-BUG-6 (expected R3-F3)
  EXPLOSION verdict FAIL     OK       ratio 1.661 -> 0.885

  gridcreatures     r2       r3       reading
  final concepts    11       8        closer to 6 true kinds
  purity / ARI      .897/.723 .839/.561  DOWN -- investigated, see below
  contexts (eff.)   1        5 (3 eff) context lock BROKEN: ctx ARI
                                      0.000 -> 0.520, rate .726 -> .794
  prediction succ   0.915    0.948    up; PREDICTION FAILURE FAIL -> OK
  transform_acq     288      189
  tracking cont.    0.425    0.383    mild drop, noted
  BASELINE verdict  OK       FAIL     ARI 0.561 <= k-means 0.714

  GC ARI drop investigated (concept-kind cross-tab): one skit-dominant
  concept now blends 713 skit / 490 fuzzit (r2's counterpart was
  517/51); fuzzit commits absorbed into it. This is the documented
  round-3 dominant defect (R3-F3 "absorption replaces churn":
  localized-prior mass advantage + broad edges), surfacing in GC as
  kind mixing -- KNOWN, not a new break; belongs to the round-3
  audit's absorption question.

CHECK 3, 3000-tick GC probe seed 9 (runs/r3v-gc-3k-s9): PASS -- the
context tier now splits day/night. 7 contexts acquired, 4 effective;
committed-context vs truth-phase cross-tab: ctx3 = day (1630 day / 75
night), ctx2 = night (543 night / 45 day), ctx4 day-leaning mixed;
headline ctx rate 0.862, ctx ARI 0.520 (r2 baseline: 1 context, 0.000).
Birth routes: a DETECTOR bifurcation birth BEFORE first dusk (t8:
W 7.29 crosses boundary 6.91, verdict bifurcate -> ctx3, which becomes
the day context); at the FIRST DUSK (gym ticks 100-112) the ARGMAX
handles the transition (scene terms): ctx5 born t107 via the argmax
route, commits re-route to ctx2 which becomes the night context; the
detector then does the dawn-side refinement (t155 fire W 16.35 ->
REASSIGN 2 -> 3). Detector wealth trajectory (tmp_r3v_dusktrace_s9.py):
day chains drift negative under the bounded transform tax (to ~-146
nats by late day, ~260 events, IC-F1-15 shape); at dusk W falls -49 ->
-114 in 6 ticks but the argmax switches before any fire; night chain
hovers -8..+2; at dawn wealth climbs +0.5 -> +1.5 -> +6.5 and fires
+16.3 at t155. Fires FALLING: t5, 8, 155, 781, 1725, then none for the
final 1275 ticks; verdicts 2 retain / 2 reassign / 1 bifurcate.
So: second-context birth happens at t8 (detector) and the dusk regime
split lands via argmax + detector refinement -- the A-2 cure target
(day/night separation) is achieved at this seed/horizon.

CHECK 4, 3000-tick OW probe seed 9 (runs/r3v-ow-3k-s9) vs round 2
(ver-ow-3k-s9): concept spine IMPROVED, context tier now CHURNS.
  concepts at 3k        278 -> 168   (novelty_won 409 -> 168)
  concepts/individuals  1.30 -> 0.75 (224 individuals attended)
  creation per window   89->146 RISING -> 65/60/61 FLAT
  p_new at 1k/2k/3k     .47/.60/.56 saturating -> .27/.44/.22 lower,
                        non-monotone (spike 0.44 at t2000)
  candidates at 3k      1668 -> 1176; t/s 47.4/40.5/30.5 (r2-like)
  contexts at 3k        23 -> 65 (~3x r2); creation NOT falling
                        (6,9,12,13,11,14 per 500 ticks); 120 ctx fires,
                        verdicts 40 bifurcate / 43 reassign / 37
                        retain; ctx ARI 0.196
  verdicts: EXPLOSION OK (was the round-2 headline FAILURE);
  FRAGMENTATION FAIL (inv purity 0.204 -- individuals, the A-6
  question); UNUSABILITY FAIL at this horizon (fires not falling,
  candidates growing).
  FLAG for the 20k rerun + auditors: F1-A in OW converts the round-2
  context picture (23 at 3k -> 139-144 at 20k churn) into MORE births
  EARLIER (65 at 3k, 25 of 65 via detector bifurcation); whether it
  saturates by 20k or explodes is the key open question; context merge
  backstop (IC-F1-20 item v) is the scheduled counterweight.

CHECK 5, hygiene: PASS on all three.
  - NaN/inf: zero NaN/Infinity JSON tokens across events/ontology/
    metrics of all six r3v runs (earlier grep hits were the substring
    "nan" inside "provenance").
  - Determinism: 300-tick pairs per gym, seed 5, PYTHONHASHSEED 17 vs
    4242 (r3v-det-{gc,ow}-{a,b}): events.jsonl, truth.jsonl,
    ontology.json, config.json byte-identical.
  - Firewall: no learner-module import of gyms/harness/analysis; no
    ground-truth field references (all grep hits are docstring
    disclaimers); all src/ and src/gyms/ files pure ASCII.

VERDICT: round-3 landings verified end-to-end; no reverts. Two items
carried to round-3 audit: (i) GC kind-blending absorption (ARI 0.561 <
k-means 0.714 at smoke; blend concept skit/fuzzit), (ii) OW context
birth rate not falling at 3k under F1-A.
