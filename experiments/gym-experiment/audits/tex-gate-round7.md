# Adversarial Tex+Spec Consistency Gate -- Round 7 (focused re-gate)

Date: 2026-08-02. Gate agent (author directive 2). Scope: focused re-gate
of the round-7 BUG-14 / BUG-15 / AN-1 changes only (round-6 mechanism
audit required next steps 1-2). VERDICT AT THE TOP:

**PASS. The BUG-14/15/AN-1 build may run (--config as-written for
headline evidence), subject to the waiver-candidate additions below
going onto the standing sheet. Zero blocking deviations. Zero
unrecorded major deviations. One RECORDED major waiver candidate
(R7-G-1, the R4(b) dedup reading, recorded in R7-F-2 before this
gate).**

This gate clears the build at src/ mtimes: monitors.py 2026-08-02
15:48, analysis.py 15:50, learner.py 15:52; every other src/ file is
byte-untouched since the round-6 pass-1 clearance (mtimes at or before
09:21, verified by stat), so the round-6 gate's verification of all
other files carries over. Any later src/ change re-opens the gate.

Sources: architecture-spec.md 6.1 (R4, increments, Z_mix), 6.3, 6.4,
6.5, 7.3, 8.3 read verbatim this pass; research/author-rulings.md #13
(and #10-#12 context); implementation-choices.md R7-F-1..6 and the
prior records LC-12, MM-2/5/6/7, IC-F1-4/13/15, R4-MG-4;
audits/tex-gate-round6-pass1.md (prior state + waiver table);
audits/round6-audit-{mechanism,metrics}.md; mission-brief AUTHOR
DIRECTIVES 1-6.

Gate probes (written and run by this gate, independent of the fixer's
checker): tmp_r7_gate_probe.py + tmp_r7_gate_probe2.py (TOTAL FAILURES
0 over the six r7 smoke runs), plus an analysis.py regression re-run on
copied round-6 artifacts (scratchpad an1check). The fixer's own probe
logs (runs/r7-{mi,mule}-800-s1-probe.probe.log) were read but every
load-bearing claim below was re-derived.

--------------------------------------------------------------------------
## 1. Mandate item 1: the behavioral evidence wiring vs spec text
--------------------------------------------------------------------------

Verified against the spec sentences themselves, line by line in
learner.py / monitors.py:

(a) SPEC 7.3(b) "the same likelihood becomes the behavioral increment
of the chain's identity monitor". At step-5 resolution
(learner.py:328-345), every resolved channel with an observed delta
feeds Learner._monitor_behavior_evidence (learner.py:672-714) exactly
once, in the same tick, from the same PredictionResolved channels that
feed sculpting (7.3(a)) and the context monitor. The increment's
likelihood is the spec 6.1 behavioral form verbatim -- smoothed
transform predictive crit*St + (1-crit)*bg over bg -- via
monitors._transform_ratio (monitors.py:187-218), the SAME function
spec-6.3 re-arbitration scores behavior with (consistency the spec's
"one computation, two ledgers" phrase is after). Where 7.3's
"same likelihood" and 6.1's frozen-null masking pull apart (sculpting
scores the LIVE used transform, the monitor must score the COMMITTED
state), the implementation follows 6.1: null = FrozenConceptView over
journal.committed_view (the round-5 BUG-13 masking class), constructed
ONCE per binding in _monitor_feature_evidence (learner.py:308,649-650)
and reused by the behavioral feed -- both evidence species score the
same committed null; snapshot precedes this tick's resolve() sculpts.
Correct resolution of the tension: 6.1 is the monitor's own
construction; the feature feed has used the identical convention since
round 5.

(b) SPEC 6.1 R4(b) dedup. First resolution of a transform type per
encounter scores under ("behavior", ttype); a later outcome scores
ONLY if its bucket differs from the previous outcome's bucket (the
outcome "CHANGES") AND is not already scored this encounter, under
("behavior#<bucket>", ttype); dwell on a constant outcome contributes
exactly ONE increment (the spec's rolling-dog anchor -- traced through
the code: same-bucket repeats hit the else branch and return,
learner.py:707-709). Bucket width = background.bucket_width =
max(Delta_f, sigma_f), the IC-F1-4 recorded fill for spec 6.1's
undefined "delta bucket" (reuse, no new constant). Bookkeeping
(behavior_buckets / behavior_last) lives ON IdentityMonitor
(monitors.py:81-89) so it resets at every re-arm together with the R4
_scored set -- both _new_track (learner.py:506) and the post-fire
re-arm (learner.py:1510) construct a fresh monitor. Distinct behavior
keys cannot collide with feature/absence keys; the shadow-sign channel
(event_key[1] = ttype) matches the gating convention. E-process
validity unchanged: with alternatives = {"background": 0.0} each
behavior event contributes log(2/Z_mix) - null_ll, and
E_null[e^inc] = 2/Z_mix <= 1 -- conservative, same as features.

READING FLAGGED (R7-G-1 below): the spec sentence "plus at most one
further increment per type when the outcome CHANGES to a delta bucket
not already scored this encounter" also admits a STRICT reading -- a
hard cap of ONE further increment per type per encounter (max 2/type).
The implementation scores each distinct bucket at most once (bounded
by #buckets, unbounded relative to the strict cap). See section 5.

(c) SPEC 6.3 record enumeration ("features with values, relationships,
transform outcomes"). InstanceRecord.transform_outcomes is now
populated with the tick's resolved deltas (learner.py:315,338,353,
792-794); the consumers -- monitors._record_events (behavior events
per record), _score_concept, _score_shadow (prequential transform
state), _materialize_from_records (bifurcation seeds behavioral
transforms under the context-unknown key), _replay_into (reassign
folds outcomes) -- were already outcome-aware (present in the round-6
build per the round-6 audit's own reading) and are now live. The 6.4
second-cat arithmetic path (behavioral increments driving W, shadow
winning on behavior at re-arbitration) is therefore mechanically
reachable for the first time.

(d) RULING #13's evidence definition ("how well the instance's
observed BEHAVIOR conforms to the PREDICTIONS its matched Concept
dictates ... monitors ACCUMULATE across observations"). Verified in
artifacts, not just code: the gate re-read the fixer's instrumented
probes and INDEPENDENTLY confirmed accumulation via the event streams
-- round-6 monitors carried all events on their birth tick ({feature}
only); round-7 probe census is {"behavior": 850, "feature": 137} (mi)
/ {"behavior": 785, "feature": 205, "absence": 3} (mule), with 11/25
(mi) and 16/43 (mule) monitors accruing events on >1 tick and
n_events growing with chain length (round 6: frozen at 3-7 regardless
of length). First DECISION divergence r6 vs r7 in the mi/mule smokes
is a monitor_fired at tick 625 / 729 (W 7.37 / 7.90 vs boundary 6.91)
-- precisely the channel BUG-14 starved, with every earlier stream
line identical except the BUG-15 field fill (probe 2).

(e) SKIP RULE (R7-F-3): a resolved type with no transform of that
semantic type on the COMMITTED view is treated as acquisition
evidence, not identity evidence -- skipped without spending a dedup
key (learner.py:695-698), mirroring the recorded feature missing-edge
skip (LC-12). Consequence verified in code: fallback-rung assertions
(persistence L6, pooled rungs) feed the monitor whenever a committed
transform of the type exists, matching R4(b)'s "first RESOLUTION of
each transform type" (resolution, not stored-transform-use).
Spec-silent corner, recorded; waiver candidate R7-G-2.

(f) DOWNSTREAM DECISION CHANGES ARE LICENSED, NOT INVENTED. The GC
smoke's first decision divergence (tick 71: an r6 confusion-route
merge that r7 does not take) traces to merge._log_ml, whose event
space has ALWAYS included transform outcomes per spec 8.3/6.5 ("the
same closed-form conjugate marginals over the SAME event space
(features, relations, transform outcomes)", merge.py:76-113, MM-13)
-- dormant until records carried outcomes. Likewise terminal-wealth
commit gating (W_end > 0, spec 6.3) and the 6.5 rollup now see
behavior in W_end. The GC event-census deltas (contexts 19->14,
transforms 263->133, novelty 12->11) are downstream of these licensed
channels; no new mechanism, formula, or constant is involved.

--------------------------------------------------------------------------
## 2. Mandate item 2: no invention slipped in
--------------------------------------------------------------------------

- FILE SCOPE: only monitors.py / analysis.py / learner.py changed
  since the round-6 clearance (stat over all of src/ including gyms/;
  everything else at or before 09:21). merge.py untouched (its routes
  already filled BUG-15 fields; verified at merge.py:541,1379).
- NO NEW MECHANISMS OR CONSTANTS: every round-7 code site enumerated
  by marker grep and read line by line. The only quantities introduced
  are reuses: bucket_width (IC-F1-4), _transform_ratio (MM-6/7),
  {"background": 0.0} (LC-12), theta_m formula (identical to
  merge_verdict's internal line 204). No thresholds anywhere.
- BUG-15 IS LOGGING-ONLY, PROVEN: the fills are assignments to the
  already-emitted event object AFTER the verdict call, from the same
  lam/eta/p_new the verdict consumed (learner.py:1548-1567,
  1630-1659). Empirical: the ONLY r6-vs-r7 stream differences before
  each run's first monitor-driven decision divergence are merge-event
  field fills at identical (tick, survivor, absorbed) -- 1 such line
  per gym pair (probe 2). All six r7 merge events carry real Lambda
  (e.g. gc t=2 lambda -9.17/-12.87/-31.08; eta 0.0 is legitimate
  first-observation hysteresis state).
- AN-1 IS ADDITIVE, PROVEN BY REGRESSION: new analysis.py re-run on a
  copy of round-6 headline artifacts (r6-gridcreatures-s1);
  report.md byte-diff = exactly the two "UNUSABILITY-INFO (AN-1,
  reporting only)" lines; metrics.jsonl diff = exactly the two added
  cumulative keys (structure_mass, learner_cost). No verdict function
  reads them (grep: only _structure_mass/_learner_cost definitions,
  the cumulative-store site, and the two print sites). Never OK/FAIL;
  "unavailable" degradation present; box-contention caveat inline.
  The rows do surface what AN-1 demanded (gc-s1: 8,642 live
  transforms, 161.99 -> 3.66 t/s).
- BUG-16 DISCIPLINE (R7-F-6): tmp_r7_monitor_probe.py hard-refuses to
  run unless PYTHONHASHSEED=0 is exported in the parent environment
  (read directly); tmp_r7_smoke_launch.sh exports it on the launch
  line. This gate's own replay-free probes do not need it.

--------------------------------------------------------------------------
## 3. Mandate item 3: as-written config still clean (events + code)
--------------------------------------------------------------------------

Gate probe over ALL SIX r7 smoke runs (gc/mi/mule x plain/det):
config_mode == "as-written" at both config.json levels; ZERO
context_merge / context_rearbitration events; ZERO scene or
scene_delta edge acquisitions; zero context aliases and zero scene
edges in every ontology dump. TOTAL FAILURES: 0. Determinism twins
byte-identical (sha256 over events.jsonl AND ontology.json, all three
gyms). The behavioral feed itself is deliberately mode-independent
(unconditional call, learner.py:344) -- CORRECT under directive 5:
spec 6.1/6.3/7.3(b) is the theory as written, not a prototype
mechanism, so it must run in the headline config. The prototype
gating sites in learner.py/contexts.py/merge.py are untouched this
round (file-scope proof above), and the kept-machinery list (concept
merges, fires, re-arbitrations, bifurcations) is live in the smokes.

--------------------------------------------------------------------------
## 4. Mandate item 4: round-6 waiver sheet accuracy
--------------------------------------------------------------------------

The round-6 pass-1 section-4 table was re-read entry by entry against
this build: every row's status (active/inactive, severity, record
citation) still holds; nothing prototype-only was reactivated; no
waiver was dropped. Three accuracy notes:

(i) Row 4 ("monitor fillings", minor) must now be read as INCLUDING
the round-7 behavioral-feed fillings R7-F-1..3; the R4(b) reading
(R7-G-1) is a NEW waiver candidate in that family and should be added
to the author-decision-sheet D4 list ("the monitor fillings
(accumulation form, ...)") when it next goes to the author -- the
accumulation form is exactly what R7-G-1 conditions.

(ii) LC-12's round-1 sentence "Transform-outcome evidence is fed by
prediction.resolve, not here (no double count)" described the DESIGN,
not the rounds-1-6 build (BUG-14: the feed did not exist); on this
build the sentence is true for the first time. No record edit needed;
noted so future audits do not read LC-12 as evidence the feed ever
existed pre-round-7.

(iii) R4-MG-4's "audit material only" record of the omission is now
discharged by the fix; its starvation-prediction arithmetic (W_end ~
-6, no fires) is superseded by the round-7 evidence regime and must
not be quoted against the fixed build.

--------------------------------------------------------------------------
## 5. Deviation table (this pass)
--------------------------------------------------------------------------

| ID | Severity | Class | Status |
|---|---|---|---|
| R7-G-1 | major | WAIVER CANDIDATE (recorded, R7-F-2) | The R4(b) reading: spec "at most one further increment per type when the outcome CHANGES to a delta bucket not already scored this encounter" is implemented as one increment per distinct unscored bucket (bounded by #buckets), not the strict cap of one further increment per type (max 2/type/encounter). Both readings are grammatically live; the codebase precedent (IC-F1-13/IC-F1-15 context-tier per-bucket convention, gate-passed rounds 5-6) and the round-6 audit's fix instruction support the implemented one; monitors.py's own update() docstring ("the one-extra-increment-on-outcome-change rule") reads closer to the strict one. MATERIAL: probe monitors accumulate up to 144 events (mule/mi smokes) vs ~2/type under the strict cap -- roughly an order of magnitude of monitor supply -- and the smoke fires/bifurcations (mi 3 fires in 800 ticks vs 0 in 20k round-6) sit on this reading. Every A-4-retest and ruling-#13 conclusion drawn from the reruns is conditional on it. Author should ratify or narrow. NOT blocking: recorded before launch per directive 2, and the mission text itself ordered "dedup keys incl. the outcome-change bucket key". |
| R7-G-2 | minor | WAIVER CANDIDATE (recorded, R7-F-3) | Behavior skip rule: no committed transform of the semantic type = acquisition evidence, dedup key not spent; fallback-rung assertions feed the monitor once a committed transform of the type exists. Spec-silent corner, mirrors the recorded feature missing-edge skip. |
| R7-G-3 | minor | RESTATED (pre-existing LC-12 / IC-F1-15 / MM-6) | Live-monitor challenger reduced to background (shadow r = 0, rivals unmaterialized) and unweighted increments (no co-change counters) now extend to behavior events; concept-marginal strongest-transform null (MM-6). All previously recorded conventions, unchanged in form; restated so the sheet covers the new evidence species. |
| R7-G-4 | minor | OBSERVATION (reporting only) | Identity monitors still receive no R4(a) RELATIONSHIP-type bindings (relationship resolutions feed the spec-4.2 context monitor only; records omit relations per MM-13). Pre-existing in all rounds and defensible under ruling #11 (relationships live on the context tier), but 6.1 R4(a) names them for the chain monitor; recorded here so it is a known reading, not an oversight. Not part of BUG-14's definition; no action this round. |

Zero blocking. Zero unrecorded major. The single major is recorded
(R7-F-2) and hereby placed on the waiver sheet.

--------------------------------------------------------------------------
## 6. Launch conditions
--------------------------------------------------------------------------

1. Gate clears src/ at: monitors.py 15:48, analysis.py 15:50,
   learner.py 15:52 (2026-08-02), all other files at round-6-cleared
   mtimes. Any later src/ change re-opens the gate.
2. Headline evidence remains --config as-written only (round-6
   condition 1 stands); the behavioral feed runs in both configs by
   design.
3. Per round-6 required next step 1: mule + mule-insight reruns may
   proceed on this build; any MI certification seed needs the
   appearance-lattice check first (round-6 mechanism audit item 2(e)).
   Directive 1 stands satisfied for this delta by the six clean 800-
   tick smokes + probes; the reruns are re-tests of an already-gated
   matrix.
4. All monitor-supply-dependent conclusions from the reruns (A-4
   retest, ruling-#13 reachability) must cite R7-G-1's conditionality
   until the author rules on the R4(b) reading.
5. Round-6 quarantines unchanged: pre-r5d p_new numbers, prototype
   evidence classification, D1-D4 pending.
