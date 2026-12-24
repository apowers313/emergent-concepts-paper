# Adversarial Tex-Consistency Gate -- Round 5, Pass 2

Date: 2026-08-01. Gate agent (author directive 2), second pass after the
R5-G-1/R5-G-2 remediation (R5-GR-1..6). VERDICT AT THE TOP:

**PASS. Experiments may launch on this build (src/ at 2026-08-01
13:02-13:29 mtimes), subject to the standing waiver-candidate sheet
going to the author.**

Zero blocking deviations. Zero unrecorded major deviations. Both pass-1
REMEDIATE items are verified fixed IN CODE and BY PROBE (not by the
implementer's word). Two new minor observations were found by this
pass's drift hunt; both are recorded below and in
implementation-choices.md (R5-G2P-1/2); neither blocks.

Sources: emergent-concepts.tex (read-only; l.186-378 knitting/matching/
acquisition, l.254-341 episodic timeline, l.343-369 probabilistic edges
incl. the exact Beta and Normal-Gamma update equations, l.590-633
prediction) as amended by research/author-rulings.md #2-#13; prior
state = audits/tex-fidelity-audit.md + audits/tex-gate-round5-pass1.md;
implementation-choices.md through R5-GR-6; registry.md. Probes RE-RUN
BY THIS GATE on the landed build: tmp_r5_gate_ledgerprobe.py,
src.edges selftest 29/29, tmp_r5_r1_selftest.py ALL PASS,
tmp_r5_fixer_a_selftest.py 0 failures, tmp_r4_fixer1_selftest.py 0
failures, tmp_r4_fixer2_probe.py 0 failures, tmp_r5_bug13_probe.py 0
failures, tmp_r5d_timeline_probe.py OVERALL PASS. Determinism spot
check: r5d-tl-{gc,ow}-1500-s1 vs -det ontology.json sha256 IDENTICAL
(b090306... / f82f5dd...).

--------------------------------------------------------------------------
## 1. Pass-1 FAIL item R5-G-1: VERIFIED FIXED
--------------------------------------------------------------------------

Claim under test: single AttendanceLedger call ownership (LC-4 as
written), one atomic on_created + founding on_first_binding pair per
birth, so the ruling-#12 reserved mass p_new = (N1~+1)/(n~+2) is no
longer inflated at births.

Code census (grep over all of src/ for on_created / on_first_binding /
merge_reaccount): every mutation call site now lives in learner.py and
nowhere else --

- learner.py:587-590  _acquire_novelty: atomic on_created +
  founding on_first_binding (active context id passed), applied BEFORE
  anything reads the ledger (the E4 "acquisition = N1~ increment AND
  first attendance" reading; prevents the p_new = 1.0 half-applied
  window).
- learner.py:284-289  generic first-binding-per-encounter block, with
  the `interp.kind != "novelty"` guard excluding births whose founding
  pair was already applied atomically.
- learner.py:837-841  _context_step context birth: atomic pair +
  born_this_snapshot flag; learner.py:900-904 tenure-switch attendance
  correctly SKIPPED on the birth snapshot (founding attendance IS the
  tenure start).
- learner.py:1254-1260  context re-arbitration (reassign
  on_first_binding; bifurcate on_created + on_first_binding) -- the
  sites that were previously single-called MONITOR-side moved
  learner-side, at the same point in the sequence (after verdict,
  before episode commit).
- learner.py:1379-1391  concept re-arbitration (bifurcate pair;
  reassign attendance).
- learner.py:1501  _retrospective_split trial: on_created ONLY
  (R5-GR-3's recorded semantics -- the trial binds no new instance at
  creation; absorption removes the N1~ unit via merge_reaccount).

acquisition.py, monitors.py, merge.py: ZERO ledger mutation calls
remain (comments only, each marking the LC-4 caller duty).
merge.py:401/1278 call merge_reaccount, which is the merge
re-accounting API, not birth accounting -- correct.

Probe evidence (tmp_r5_gate_ledgerprobe.py re-run by this gate, GC 300
ticks, seed 11): 0 of 10 acquired structures with on_created > 1 (pass
1: 10 of 10); 0 created structures missing a founding on_first_binding;
structural demo: acquire_concept alone touches NO ledger state; the
learner-side pair yields att=1, n1_held=True, N1~ = one decayed unit,
n~ = 1. R5-G-1 is CLOSED.

Condition-3 compliance: the small-run matrix was re-run on the fixed
build (r5d-gc-3k-s1/s2/s3, r5d-ow-3k-s9 + r5d-tl-* timeline runs, all
complete with reports; determinism duplicates byte-identical), and
R5-GR-5/6 correctly quarantine every pre-fix p_new-derived number as
biased evidence to be re-derived from r5d-or-later runs.

--------------------------------------------------------------------------
## 2. Pass-1 item R5-G-2: VERIFIED FIXED (by alignment)
--------------------------------------------------------------------------

acquisition.py escape_locus tier 4 (lines 594-608) now passes the
payload's pooled scene_values/scene_deltas into acquire_context (row-6
seeding identical to the live _context_step birth path) and carries no
ledger calls; tier 3 (lines 571-592) likewise stripped and commented.
Both rungs remain unexercised by the landed learner and are marked as
such with the LC-4 caller duty for any future caller. R5-G-2 CLOSED as
R5-GR-4 records.

--------------------------------------------------------------------------
## 3. Primitive-by-primitive re-verification (adversarial)
--------------------------------------------------------------------------

Every mandate item re-checked against the LANDED code (not pass-1
notes), because learner.py/acquisition.py/monitors.py/merge.py changed
after pass 1:

- CONCEPT / FEATUREGROUP=INSTANCE / FEATURE: unchanged (LearnerToken ->
  Track -> InstanceRecord FIFO 64; Concept dataclass with typed
  ValueEdges). Per-instance edge collapse remains the recorded waiver
  R5-G-3(d).
- RULING #11 (re-verified in the landed build, post-remediation):
  graph.py:125-159 RelationshipNode -- NG value law ON THE NODE,
  relation type, argument Concept references, merge-stable rel_id,
  q_r base counter in the exact q_C form (1+m)/(2+opp);
  graph.py:163-182 RelAggregation -- Beta presence/criteriality ON THE
  CONTEXT-TO-RELATIONSHIP AGGREGATION, w_e, ng property proxying the
  node. MEMBERSHIP DERIVED: derived_members()/derived_member_crit()
  (noisy-OR complement 1 - prod(1 - p_r), graph.py:229-259) feed the
  fast path, matching._priming (matching.py:248-262), and the
  detector views; no membership read of ladders remains (ladder terms
  in contexts._w_count / matching._w_count are rungs >= 2 multiplicity
  only, R5-R1-3). MISSING PARTICIPANTS priced through relations'
  bounded absence terms on every active unmeasured aggregation
  regardless of endpoint presence (contexts._relation_terms:215-229);
  measured relations score presence (log(crit/q_r)) AND Student-t
  value (ruling #11's "presence AND value"). Symmetric absence
  sculpting b' = b + 1 on unmeasured aggregations
  (learner._sculpt_relations:1106-1113) is the tex PresenceEdge
  absence update verbatim. INTACT; selftest ALL PASS.
- PRESENCEEDGE MATH: a' = a+1 / b' = b+1 verbatim (edges.BetaCount.
  observe); criteriality a/(a+b); expected-but-absent contributes the
  bounded 1 - a/(a+b) form, never a veto. VERIFIED.
- VALUEEDGE MATH: mu' = (kappa*mu+x)/(kappa+1), kappa' = kappa+1,
  alpha' = alpha+1/2, beta' = beta + (kappa/(kappa+1))(x-mu)^2/2
  verbatim in edges.NGSummary.update, plus the two recorded extensions
  (beta floor >= alpha'*sigma_f^2, spec 8.1; provenance w_e, E3).
  Student-t predictive df = 2*alpha, scale^2 = beta(kappa+1)/
  (alpha*kappa). 29/29 anchors re-run PASS.
- TRANSFORM (Concept,Context)-KEYED: concept.transforms[(context_id,
  ttype)] (acquisition.py:280-285); deltas as differences; rival "#n"
  discriminator recorded (IG-4). VERIFIED.
- EPISODIC TIMELINE (remediation R2, re-verified): Ontology.timeline =
  ORDERED EpisodicTimeline of TimelineEntry (graph.py:267-417);
  entries REFERENCE the (re)matched Context node id; before/after
  intrinsic to list order ("merely before/after", tex l.243); salience
  cadence = context transitions / re-arbitration transitions /
  relationship-set changes, no new thresholds (R5-R2-2); successors =
  materialized view with derived_successor_counts() exact
  (tmp_r5d_timeline_probe re-run PASS on the FIXED build:
  derived-adjacency == stored view, byte-identical determinism
  duplicates, and the lossy-reconstruction demonstration -- the
  reconstruction reads CURRENT sculpted state, 6/8 members never
  committed at T, scene light 0.64 vs observed 0.80 -- the tex l.205
  property). The re-arbitration timeline entry (learner.py:1323-1326)
  and step-6e entry (learner.py:882-885) both route successor writes
  through the timeline. INTACT.
- VALENCE (rulings #3/#6): appears ONLY as log(1+|v|/v0) shifts on the
  novelty/spawn weight (matching.py:239, contexts.py:394,
  acquisition._acquisition_cost), monitor firing boundaries
  (monitors.py:115-121, 918-921; contexts.py:978-984), merge
  boundaries (merge.merge_verdict), and the Context-only Significance
  ValueEdge (learner._sculpt_significance -> node.significance,
  contexts only). No recall amplification, no sculpt scaling.
  VERIFIED.
- NO CATEGORICAL/DIRICHLET VALUE LAW (rulings #4/#7): grep over src/
  finds no Dirichlet state anywhere; values NG-only; presence Beta
  everywhere. The two smell items keep their recorded honest readings:
  successor smoothing P_trans = a_(act,K)/(sum a + 1)
  (contexts._transition_terms, IC-19b) = aggregation of per-successor
  episodic Beta edges over rival STRUCTURES, not a value law
  (R5-G-3(c), incl. the l.355 presence-only action-edge flag); count
  ladders = multiplicity-only Beta hazard chains (R5-R1-3
  AUTHOR-FACING). No new categorical machinery introduced by R5-GR.
- BOTTOM-UP MATCHING, PRIMING NEVER VETOING (ruling #9): fast-path
  candidates "proposed, never filtering"; the reference full scan
  ALWAYS runs (matching.py:204-209); context contributes bounded
  additive terms (derived-crit priming with clamped finite logs,
  multiplicity delta, relation value terms); concepts with no context
  structure compete on features + prior. VERIFIED. Standing recorded
  caveat unchanged (BUG-6 localized priors / absorption complex,
  registry round 3 -- author-facing waiver).
- ACQUISITION BY RESERVED-MASS COMPARISON (ruling #12): novelty
  hypothesis in every argmax at both tiers, likelihood identically 0,
  birth = the winning hypothesis's posterior; smallest-structure-first
  escape-locus ladder. Threshold grep over the decision path: only
  w_e >= 1/2 (E3 posterior argmax, recorded), numeric-hygiene clamps
  (1e-12, exp domain -709), and pure argmax comparisons
  (learner.py:546/557, merge prior_weight tie-break). NO constant
  decides acquisition. AND the reserved mass itself is now honestly
  accounted (section 1). VERIFIED.
- MONITORS PER-INSTANCE (ruling #13): IdentityMonitor on the Track;
  accumulation to W >= B(v); firing -> retain/reassign/bifurcate.
  BUG-13 FrozenConceptView present at monitors.py:548 and
  learner.py:622; probe re-run 0 failures. VERIFIED.
- CONTEXTS RE-MATCH AS THEMSELVES (ruling #10): previous context
  scored FIRST as an ordinary candidate with deterministic tie
  preference (contexts.argmax_context); re-match sculpts the same
  node; timeline references re-matched contexts. VERIFIED.
- GYM SENSORY STORY: extractor channels with per-channel sigma_f noise
  floors, occlusion probabilities, calibrated ranges, quantization
  waivers machine-declared (gridcreatures.py:71-86, ExtractorSpec);
  strip_and_shuffle removes ALL ground truth (object_id, kind,
  occlusion_level, context_label, events, lineage, true_state) and
  shuffles token order + remaps relation indices (gym_api.py); scene
  values pooled from the learner's OWN tokens. No amodal labels reach
  the learner. VERIFIED.

--------------------------------------------------------------------------
## 4. New-drift hunt over the R5-GR remediation
--------------------------------------------------------------------------

The four files changed since pass 1 (acquisition.py, monitors.py,
merge.py, learner.py) were re-read at every ledger-adjacent site.
Checks and findings:

- Atomic birth pair ordering (R5-GR-2): verified at both birth sites;
  the pair applies before _new_track's monitor-mass reads and before
  the near-spawn merge tests, closing the p_new = 1.0 window. The
  founding binding for concept spawns now carries the active context
  id (feeds the BUG-6 per-context sub-ledger) -- recorded in R5-GR-2;
  behavior matches the pre-fix learner-side call.
- Tenure accounting: exactly one attendance per encounter start /
  tenure start including birth snapshots (guard + born_this_snapshot
  flag verified; re-arbitration tenure switch at learner.py:1327-1329
  applies no second attendance beyond the verdict's own).
- learner._att_clock (edge lazy-decay clock) vs the ledger's internal
  _AttendanceClock: on_first_binding advances the shared ledger clock
  internally (graph.py:685); learner-side _att_clock increments mirror
  the pre-fix binding sites. Re-arbitration sites never advanced
  _att_clock pre-fix (the calls lived in monitors.py) and still do
  not: parity preserved.
- merge._retrospective_split (module-level, currently uncalled):
  stripped + caller-duty comment; the live rollup route is
  learner._retrospective_split with on_created only (R5-GR-3 recorded,
  including why a founding binding would re-count).
- NEW minor observation 1 (R5-G2P-1, recorded): when the context
  near-spawn test absorbs a just-born context, merge_reaccount
  transfers its founding-attendance unit to the survivor. If the
  survivor IS the currently active context (no tenure switch), the
  active context carries one extra attendance unit with no tenure
  start. Same shape existed pre-fix (minus the doubling); E4-internal
  accounting nuance, bounded by near-spawn merge rarity; part of the
  already-author-facing E4 waiver family. Not remediated; recorded.
- NEW minor observation 2 (R5-G2P-2, recorded): graph.py
  on_first_binding's docstring describes an episode-commit deferral
  discipline ("callers journal ... and invoke this method at episode
  commit") while the learner applies the call immediately and journals
  record_ledger_event for provenance -- the applied-immediately
  reading is LC-4/LC-11's convention since round 1, so this is a
  DOCSTRING/spec-wording tension, purely presentational. Not a
  mechanism deviation.
- No other behavior-bearing change was found in the four touched files
  beyond what R5-GR-1..4 record.

--------------------------------------------------------------------------
## 5. Deviation table (full, post-remediation)
--------------------------------------------------------------------------

| ID | Severity | Class | Status |
|---|---|---|---|
| R5-G-1 ledger double accounting | -- | (was REMEDIATE) | FIXED, probe-verified (section 1) |
| R5-G-2 dead tier-4 birth path drift | -- | (was REMEDIATE) | FIXED by alignment (section 2) |
| R5-G2P-1 near-spawn absorption transfers founding attendance to an active-context survivor without a tenure start (E4-internal) | minor | WAIVER_CANDIDATE | NEW this pass; recorded (implementation-choices.md R5-G2P-1); E4 family |
| R5-G2P-2 on_first_binding docstring deferral wording vs LC-4 applied-immediately convention | minor | WAIVER_CANDIDATE | NEW this pass; recorded (R5-G2P-2); presentational |
| Scene value/delta edge species (Context ~> feature-type; tex inventory lacks it) | major | WAIVER_CANDIDATE | recorded (IC-F1-2; audit item 2; R5-G-3 sheet) |
| Localized assignment priors (BUG-6 form) + localization horizon + q_r clock family | major | WAIVER_CANDIDATE | recorded (registry r3; R5-R1-7) |
| Merge machinery (8.3/E8, context backstop, SplitEvidenceRegistry; tex has no merge) | major | WAIVER_CANDIDATE | recorded (spec 1.2/E8; IC-F1-20(v); R5-A-5/10/13) |
| Attendance ledger / Good-Turing p_new (ruling #12 filling) -- now honestly accounted | minor | WAIVER_CANDIDATE | recorded (spec E4; audit item 6) |
| e-process monitors, shadow, rollup, alpha_s0 (ruling #13 fillings); F1-A detector birth route | minor | WAIVER_CANDIDATE | recorded (registry F1-A; f1-evaluation asks; IC-7) |
| Count ladders as multiplicity (spec 4.3) | minor | WAIVER_CANDIDATE | recorded (R5-R1-3 AUTHOR-FACING) |
| Mereology absent from gyms; reification unimplemented (ruling #2 unexercised) | minor | WAIVER_CANDIDATE | recorded (R5-G-3(a)) |
| Prediction fallback L5 WORLD_PRIOR / L6 persistence (tex-absent scaffolding) | minor | WAIVER_CANDIDATE | recorded (R5-G-3(b)) |
| Successor smoothing honest reading; action edge presence-only vs tex ~> | minor | WAIVER_CANDIDATE | recorded (R5-G-3(c)) |
| Per-instance FG edge collapse -> InstanceRecords; timeline span aggregation; DUMP_TAIL | minor | WAIVER_CANDIDATE | recorded (R5-G-3(d); R5-R2-4) |

Zero blocking. Zero unrecorded major. Every major is a recorded
author-facing waiver candidate. GATE: **PASS**.

--------------------------------------------------------------------------
## 6. Launch conditions and notes for the run phase
--------------------------------------------------------------------------

1. Launch may proceed per author directive 1 (small runs are already
   clean on this exact build: r5d matrix + timeline runs, no crashes,
   byte-identical determinism duplicates).
2. Any change to src/ after this gate re-opens it (this pass verified
   mtimes 13:02-13:29, 2026-08-01).
3. Analysis/audit discipline: every p_new-derived number from pre-r5d
   runs is biased evidence (R5-GR-5); auditors must re-derive from
   r5d-or-later artifacts. The GC context re-lock family (R5-A-13) and
   OW FRAGMENTATION/UNUSABILITY remain open EMPIRICAL phenomena to be
   judged on the new runs -- they are results, not gate items.
4. The waiver-candidate table above is the consolidated ruling sheet
   for the author before the tex sections are written.
