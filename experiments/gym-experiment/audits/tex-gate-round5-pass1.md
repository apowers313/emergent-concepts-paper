# Adversarial Tex-Consistency Gate -- Round 5, Pass 1

Date: 2026-08-01. Gate agent (author directive 2). VERDICT AT THE TOP:

**FAIL. Experiments may NOT launch on this build.**

One unrecorded MAJOR deviation was found and confirmed by live probe
(R5-G-1: attendance-ledger double accounting at every birth -- the
reserved-mass mechanism ruling #12 rests on runs at 2x on founding
events, at both tiers, since round 1). It is now recorded in
implementation-choices.md (R5-G-1) as REMEDIATE; the gate must be
re-run (pass 2) after the fix lands and the small-run matrix is
re-executed. Everything else checked is either verified faithful or a
RECORDED author-facing waiver candidate.

Sources: emergent-concepts.tex (read-only; l.186-378 knitting/matching/
acquisition, l.254-341 episodic timeline, l.343-369 probabilistic
edges, l.461-466 valence, l.590-633 prediction) as amended by
research/author-rulings.md (#2-#13); tmp/gym-experiment/src/* at
2026-08-01 11:18-13:02 mtimes (the round-5 landed build: R5-A fixer,
R5-R1, R5-R2 all present and mutually consistent); prior state =
audits/tex-fidelity-audit.md; implementation-choices.md Round 4/5
entries; registry.md. Probes run by this gate: src.edges selftest
29/29 PASS, tmp_r5_r1_selftest.py ALL PASS, tmp_r5_fixer_a_selftest.py
0 failures, tmp_r5_timeline_probe.py OVERALL PASS, and the NEW
tmp_r5_gate_ledgerprobe.py (instrumented 300-tick GC run).

--------------------------------------------------------------------------
## 1. New finding: R5-G-1 ledger double accounting (MAJOR, REMEDIATE)
--------------------------------------------------------------------------

LC-4 (implementation-choices.md, round 1) declares the single-count
convention: "learner.py owns ALL AttendanceLedger calls ...
acquisition.py and monitors.py must NOT call the ledger, or events
double-count." The build violates its own convention in BOTH
directions, and has since round 1:

- acquisition.acquire_concept calls on_created + on_first_binding
  (acquisition.py:323-325); learner._acquire_novelty then calls
  on_created AGAIN (learner.py:578) and the tick loop calls
  on_first_binding AGAIN for the founding binding (learner.py:281).
- acquisition.acquire_context: same pattern (acquisition.py:376-377 +
  learner.py:814 + learner.py:871 at the tenure switch).
- monitors.rearbitrate bifurcation: on_created at monitors.py:604 and
  again at learner.py:1329.
- learner._retrospective_split: acquire_concept's internal calls plus
  learner.py:1445.

Probe evidence (tmp_r5_gate_ledgerprobe.py, GridCreatures 300 ticks,
seed 11): 10 of 10 acquired structures received on_created exactly
twice; structures bound only at founding received on_first_binding
exactly twice (e.g. concept 3: created x2, bound x2 for ONE encounter;
context 1: created x2, bound x2).

Why this is MAJOR for tex consistency: the AttendanceLedger is the
build's filling of ruling #12's deliberately-open "how the reserved
mass is set" (spec E4 Good-Turing). The double calls make the ACTUAL
mechanism materially different from the declared one:

- N1~ += 2 per birth instead of +1; the first contribution's n1_held
  flag is destroyed when the second on_created re-registers the entry,
  so that unit can NEVER be removed by the second-attendance rule or by
  merge re-accounting -- it only decays away (rho_ret 0.99).
- att resets to 0 at the second registration, so the E4 "second
  attendance removes singleton mass" trigger fires one attendance late.
- The founding binding contributes TWO attendance events (n~ += 2, two
  shared-decay-clock advances, doubled per-context a~_{C,X} founding
  mass).

Net: p_new = (N1~+1)/(n~+2) and the tempered/localized priors -- the
exact quantities every argmax in the system prices -- are biased, at
both tiers, in proportion to birth rate. Every prior run's p_new
dynamics (the round-2 explosion feedback, the round-3 localization
numbers) carries this bias. Not a tuned threshold, not theory drift in
intent -- an accounting defect in the mechanism the theory's central
no-thresholds claim depends on. REMEDIATE before any run: make one
side own the calls per LC-4 (note monitors.rearbitrate_context's
ledger calls at monitors.py:851/865-866 are NOT duplicated by the
learner, so a naive strip-acquisition-side fix must move those
learner-side or leave them as the single owner for that path), then
re-run small runs and re-gate.

Also recorded: R5-G-2 (minor) -- escape_locus tier 4's context-birth
path is dead code in the landed build and has drifted (no scene
seeding, its own ledger calls); delete or align.

--------------------------------------------------------------------------
## 2. Prior fidelity-audit deviations: fixed or still present?
--------------------------------------------------------------------------

The tex-fidelity-audit.md "top deviations" list, re-verified item by
item against the landed code:

1. RULING #11 FLATTENING -- **FIXED (verified in code, not just
   claimed)**. graph.py now has first-class RelationshipNode (rel_id,
   relation_type, argument Concept references, and the Normal-Gamma
   VALUE law -- the ruling's placement verbatim) registered in
   Ontology.relationships, and RelAggregation (Context-to-Relationship
   edge) carrying the Beta presence/criteriality -- NG on the
   Relationship, Beta on the aggregation, exactly as the ruling places
   them. MEMBERSHIP IS DERIVED: no membership read of ladders remains
   anywhere -- ContextNode.derived_members()/derived_member_crit()
   (noisy-OR complement 1 - prod(1 - p_r) over active aggregations)
   feed the fast path (learner.py:433-460), the priming term
   (matching.py:248-262), the detector's member events and null
   coverage (contexts.py FrozenContextView.member_crit,
   LiveContextView, ShadowContext, _null_covers). MISSING PARTICIPANTS
   are priced through their relations' absence terms: contexts.py
   _relation_terms scores the bounded absent term on EVERY active
   unmeasured aggregation regardless of endpoint presence (the round
   1-4 skip-if-endpoint-missing inversion is gone), and the ladder
   rung-1/k=0 membership terms are REMOVED from the context argmax,
   the token count-delta, and the merge Lambda basis (rungs >= 2
   remain as spec-4.3 multiplicity only, retained as data). Context
   matching includes relationship presence AND value (present_gain
   with crit/q_r + Student-t; ruling #11's "MUST include ... presence
   AND value"). Selftest tmp_r5_r1_selftest.py ALL PASS (re-run by
   this gate). Two honest supporting mechanisms recorded R5-R1-4
   (symmetric absence sculpting b' = b + 1 -- the tex PresenceEdge
   absence update applied to aggregations; and the q_r base-rate
   counter on the node, the exact q_C form). NEW author-facing residue
   from the remediation, RECORDED: the q_r global-snapshot-clock
   coupling (R5-R1-7, rich-get-richer for majority-commit contexts,
   with the proof that the obvious cure reduces to rejected value-only
   scoring); the argmax/detector asymmetry (detector keeps value-only
   relation events to avoid confounding the F1-A verdict, R5-R1-4);
   the noisy-OR reading of "(1 - p_r)" for the derived criteriality
   (R5-R1-2). Negative-results ledger R5-R1-5 shows the chosen form
   was forced by runs, not tuned: three rival forms run and rejected
   with mechanisms identified.

2. SCENE EDGES (Context ~> scene-feature-type species the tex lacks)
   -- STILL PRESENT, RECORDED WAIVER CANDIDATE (IC-F1-2,
   f1-evaluation.md ask (i), fidelity-audit item 2). Keyed by TYPE,
   never by concept, so it does not reintroduce the membership edge
   ruling #11 removed. Empirically required (round 2-3: relation-only
   context scoring cannot separate day/night). Needs the author's tex
   decision; properly recorded; does not block.

3. EPISODIC TIMELINE -- **FIXED (verified)**. Ontology.timeline is an
   ORDERED EpisodicTimeline of TimelineEntry records; each entry
   REFERENCES the (re)matched Context node id (ruling #10: contexts
   re-match as themselves; shared sculpted structure), carries the
   tick span, the incoming before/after action edge, the salient-event
   reason, member arrivals/departures, and the span's observed
   transforms -- "that ordering plus the transforms" (ruling #10).
   Cadence = events the learner already detects (context transitions,
   re-arbitration transitions, relationship-set changes -- tex l.243's
   salience-dictated cadence read through existing events; R5-R2-2, no
   new thresholds). ContextNode.successors is now a MATERIALIZED VIEW
   maintained by the timeline (R5-R2-3); the gate re-ran
   tmp_r5_timeline_probe.py: stored-vs-derived successor counts exact,
   events.jsonl byte-identical to the pre-change build (the remediation
   changed provenance, not decisions), and the LOSSY-RECONSTRUCTION
   demonstration passes (reconstruction at T=100 reads the context's
   CURRENT sculpted state -- 6 of 8 derived members not committed at T,
   scene light 0.64 vs observed 0.80 -- the tex l.205 property).
   Honest residues, recorded: entry-span transform aggregation
   ((concept, channel) -> [n, sum_delta], not per-instance FG->T->FG
   edges -- now ALSO recorded as R5-G-3(d)); ontology.json serializes
   the last 2000 entries only (R5-R2-4, in-memory record complete,
   sanctioned by the remediation brief); the parked-successor-row
   quirk preserved for value parity (R5-R2-3, minor author-facing).

4. MEREOLOGY (ruling #2) / REIFICATION / IS-A (ruling #5) -- STILL
   ABSENT. Is-a: out of experiment scope by author ruling (registry
   F2 closure, directive 4) -- properly recorded. Mereology was
   recorded ONLY in the fidelity audit, not in implementation-
   choices.md/registry.md; the gate has now recorded it (R5-G-3(a)):
   no gym emits part-whole relation types and reification is
   unimplemented (IC-13 L4 empty, pair_wealth never accrued). The
   relation machinery is type-generic, so nothing MISREPRESENTS the
   tex; the experiment simply cannot exercise ruling #2. Classified
   minor/WAIVER_CANDIDATE under directive 4's scope; author to ratify.

5. CONTEXT SCORING MIS-SCOPE (situation TYPES are out-of-scope kinds
   under ruling #10 + F2) -- ADDRESSED: analysis.py now carries the
   in-scope context criterion (R5-A-8: alias-resolved purity, re-match
   consistency across label runs, bounded growth; ARI-vs-types demoted
   to DESCRIPTIVE). Matches the audit's prescribed criterion.

6. EXTENSION STACK (backgrounds q_f/q_sf/q_C/q_dup, pair counters,
   provenance w_e/pi_f, attendance ledger = the ruling-#12 filling,
   journal, e-process monitors + rollup = the ruling-#13 filling,
   merge machinery incl. the context backstop and round-5
   SplitEvidenceRegistry) -- still present, all RECORDED (spec 1.2
   AUTHOR-RULING-REQUIRED flags; IC module entries; registry
   author-facing items). WAIVER CANDIDATES, do not block.

--------------------------------------------------------------------------
## 3. Primitive-by-primitive verification (adversarial pass)
--------------------------------------------------------------------------

- Concept / FeatureGroup / Feature: unchanged from the audited mapping
  (LearnerToken -> Track -> InstanceRecord; Concept dataclass with
  typed ValueEdges). The per-instance edge collapse is now recorded
  author-facing (R5-G-3(d)). FIFO cap 64 = IC-7.
- PresenceEdge math: a' = a+1 / b' = b+1 verbatim (edges.BetaCount.
  observe); criteriality a/(a+b); expected-but-absent contributes a
  bounded term built on (1 - crit) -- the spec 3.1 identity form of
  the tex's 1 - a/(a+b), never a veto. VERIFIED + selftest anchors.
- ValueEdge math: the tex NG update mu' = (k*mu+x)/(k+1), k' = k+1,
  a' = a+1/2, b' = b + k/(k+1)*(x-mu)^2/2 VERBATIM in
  edges.NGSummary.update, plus the recorded beta floor (spec 8.1) and
  provenance weight w_e (E3) -- both recorded extensions. Student-t
  predictive per fig:edge-anatomy. Presence x value multiplied into
  one likelihood (present_gain). VERIFIED (29/29 anchors).
- Transform: (Concept, Context)-keyed via Concept.transforms[(ctx_id,
  type)] (tex l.350); deltas as differences (tex l.259); rival
  discriminator "#n" suffix preserves the semantic type (IG-4,
  recorded). VERIFIED.
- Valence (rulings #3/#6): enters ONLY (a) the novelty/spawn weight
  log(1+|v|/v0) at both tiers, (b) merge/monitor boundaries, (c)
  Context significance ValueEdges (contexts only). NO recall
  amplification, NO sculpt scaling anywhere (grep-verified across
  matching/contexts/monitors/merge/prediction). Consistent with
  "valence amplifies acquisition, not recall" and "contexts only".
- NO CATEGORICAL/DIRICHLET VALUE LAW (rulings #4/#7): no Dirichlet
  state anywhere; all values Normal-Gamma; presence Beta everywhere.
  Two things that SMELL categorical, honest readings recorded
  (R5-G-3(c) and R5-R1-3): (i) successor smoothing P_trans =
  a_(act,K)/(sum a + 1) is a Dirichlet-multinomial-LIKE predictive
  over successor IDENTITIES -- an aggregation over rival structures
  (like the ledger priors), not a value law on a feature; the tex
  itself draws per-successor episodic edges that any matcher must
  combine; also the l.355 action edge carries presence-only Beta
  though the tex draws ~> (ValueEdge) -- flagged. (ii) count ladders
  = Beta hazard chains over multiplicity, spec 4.3's own
  AUTHOR-RULING-REQUIRED flag, demoted to multiplicity-only in round
  5. Both are recorded waiver candidates, neither is a categorical
  value edge in ruling #7's sense.
- BOTTOM-UP MATCHING, PRIMING NEVER VETOING: fast-path candidates are
  "proposed, never filtering"; the reference full scan ALWAYS runs
  (matching.py:204-209); context contributes bounded additive terms
  (derived-crit priming, multiplicity delta, relation-value terms);
  a concept with no context structure competes on features + prior.
  VERIFIED. Standing caveat unchanged and RECORDED (registry round 3):
  the BUG-6 localized assignment prior is priming through the prior
  strong enough to matter in degraded-view conditions (absorption
  complex) -- author-facing, recorded, does not veto.
- ACQUISITION BY RESERVED-MASS COMPARISON (ruling #12): the novelty
  hypothesis is in every argmax at both tiers with likelihood
  identically 0 by the symmetric construction; birth = the winning
  hypothesis's posterior (birth table verified in acquisition.py);
  smallest-structure-first ladder realized by the spec's own
  conditions. Threshold grep: alpha_s0 = 1e-3 (fills ruling #13's
  deliberately-open boundary; recorded IC-7), rho_ret 0.99, v0 1.0,
  m_att 8, retained_cap 64, episode cap 500 (safety valve, logged),
  w_e >= 1/2 (posterior argmax between two hypotheses, E3), bucket
  width max(Delta_f, sigma_f) (IC-F1-4, recorded as unruled), exp()
  domain guards (-709, float hygiene, R5-A-11). NONE decides
  acquisition -- acquisition is decided only by argmax comparisons.
  VERIFIED, except that the comparison's reserved mass itself is
  distorted by R5-G-1 (the FAIL item).
- MONITORS PER-INSTANCE (ruling #13): IdentityMonitor attaches to the
  Track (the matched chain), accumulates across observations, fires at
  W >= B(v), firing -> re-arbitration (retain/reassign/bifurcate).
  BUG-13 verified ACTUALLY FIXED in code: monitors.rearbitrate wraps
  committed_view in FrozenConceptView (monitors.py:545) so the
  incumbent scores committed STRUCTURE; the same-defect site
  learner._monitor_feature_evidence:608 also fixed; selftest re-run
  PASS (structureless-dict demonstration + end-to-end retain).
  Concept-level rollup W_C = ruling #13's explicitly-open aggregate,
  recorded. VERIFIED.
- CONTEXTS RE-MATCH AS THEMSELVES (ruling #10): K_act scored as an
  ordinary candidate in the 4.1 argmax (tie preference toward the
  previous context, determinism only); re-match sculpts the SAME node;
  the timeline references re-matched contexts. VERIFIED.
- GYM SENSORY STORY: features from extractors with per-channel noise
  floors sigma_f, calibrated ranges, occlusion probabilities;
  quantization waivers machine-declared (G2/I5); strip_and_shuffle is
  the only LearnerScene constructor and removes ALL ground truth
  (object_id, kind, labels, events, lineage, true_state) and shuffles
  token order; scene_values/scene_deltas are POOLED FROM THE LEARNER'S
  OWN TOKENS (learner.py:184-196), not a gym side channel; gyms define
  no verification tolerances (IC-2 single confirm rule). No amodal
  labels reach the learner. VERIFIED (incl. mule.py).

--------------------------------------------------------------------------
## 4. New-drift hunt over the round-5 remediations
--------------------------------------------------------------------------

Checked specifically for drift INTRODUCED by R5-A / R5-R1 / R5-R2:

- R5-A fresh-evidence context Lambda + SplitEvidenceRegistry +
  dead-zone-existence rule + type-pooled transform Lambda: extensions
  of the (already tex-absent, recorded) merge machinery; negative
  result (conjugate no-op) and limits recorded (R5-A-4/6); reduction
  to the round-4 Lambda when no snapshot exists selftested to 1e-9.
  No unrecorded drift. The persisting GC re-lock in 2/3 seeds is
  recorded as A-2's successor with principled cure candidates needing
  author rulings (R5-A-13) -- an empirical result, not a gate item.
- R5-R1: the treadmill/collapse rejections (R5-R1-5) show the landed
  form was selected by mechanism, not tuned; the q_r clock coupling is
  recorded author-facing with its impossibility proof (R5-R1-7).
  Aggregation founding (2,1), w_e = pi_f, journal heads unchanged --
  all match existing conventions. No unrecorded drift.
- R5-R2: byte-identical events.jsonl proves the timeline changed
  provenance, not decisions; successor writes bit-identical. No drift.
- R5-A-10(a) created-by vs participated-in provenance conflation:
  recorded AUTHOR-FACING. No unrecorded drift.
- NEW findings by this gate: R5-G-1 (major -- pre-existing, not
  introduced by round 5, but unrecorded until now and material to the
  reserved-mass story) and R5-G-2 (minor, dead-path drift).

--------------------------------------------------------------------------
## 5. Deviation table
--------------------------------------------------------------------------

| ID | Severity | Class | Status |
|---|---|---|---|
| R5-G-1 ledger double accounting at births (N1~/att/n~ distorted 2x on founding events; violates LC-4 and spec E4) | major | REMEDIATE | NEW; recorded; blocks launch |
| R5-G-2 dead tier-4 context-birth path drifted (no scene seeding; own ledger calls) | minor | REMEDIATE | NEW; recorded |
| Scene value/delta edge species (Context ~> feature-type; tex inventory lacks it) | major | WAIVER_CANDIDATE | recorded (IC-F1-2, audit item 2) |
| Localized assignment priors (BUG-6 form) + localization horizon + q_r clock family | major | WAIVER_CANDIDATE | recorded (registry r3; R5-R1-7) |
| Merge machinery (8.3/E8, context backstop, SplitEvidenceRegistry; tex has no merge) | major | WAIVER_CANDIDATE | recorded (spec 1.2/E8; IC-F1-20(v); R5-A-5/10/13) |
| Attendance ledger / Good-Turing p_new (ruling #12 filling) | minor | WAIVER_CANDIDATE | recorded (spec E4; audit item 6) -- mechanism itself sanctioned-open; its ACCOUNTING bug is R5-G-1 |
| e-process monitors, shadow, rollup, alpha_s0 (ruling #13 fillings); F1-A detector birth route | minor | WAIVER_CANDIDATE | recorded (registry F1-A; f1-evaluation asks; IC-7) |
| Count ladders as multiplicity (spec 4.3) | minor | WAIVER_CANDIDATE | recorded (R5-R1-3 AUTHOR-FACING) |
| Mereology absent from gyms; reification unimplemented (ruling #2 unexercised) | minor | WAIVER_CANDIDATE | NEWLY recorded (R5-G-3(a)) |
| Prediction fallback L5 WORLD_PRIOR / L6 persistence (tex-absent scaffolding) | minor | WAIVER_CANDIDATE | NEWLY recorded (R5-G-3(b); spec 7.2 flags persistence) |
| Successor smoothing honest reading; action edge presence-only vs tex ~> | minor | WAIVER_CANDIDATE | NEWLY recorded (R5-G-3(c)) |
| Per-instance FG edge collapse -> InstanceRecords; timeline span aggregation; DUMP_TAIL | minor | WAIVER_CANDIDATE | NEWLY recorded (R5-G-3(d); R5-R2-4 sanctioned) |

--------------------------------------------------------------------------
## 6. Conditions for pass 2
--------------------------------------------------------------------------

1. R5-G-1 remediated: single ledger-call ownership per LC-4 across
   acquisition.py / monitors.py / merge.py / learner.py (watch the
   rearbitrate_context sites, which today are single-called ONLY
   monitor-side); a call-count probe like tmp_r5_gate_ledgerprobe.py
   showing on_created x1 and founding on_first_binding x1 per
   structure; selftests re-run.
2. R5-G-2 resolved (delete or align the dead path).
3. Small-run matrix (r5-scale, both gyms, multiple seeds) re-run on
   the fixed build -- p_new trajectories will shift and every derived
   number in R5-A-9/12 and R5-R1-7 must be re-derived before the
   author reads them as build evidence.
4. Re-gate. The waiver-candidate table above then goes to the author
   as the consolidated ruling sheet; none of those items blocks launch
   once R5-G-1/2 are closed.
