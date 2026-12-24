# Fidelity Gate R5 -- Reopened Gate, Post-Remediation Build

2026-08-05. GATE-R5 AUDITOR, per mission-brief rule 4 and the wave-1
evaluation's retroactive reopening of V1 (audits/wave1-evaluation.md:
the r3 gate missed the prediction-L4 stub, D-2, and the K23(iv)
harness defect, CV-3). Audited build: src/ as left by the wave-1
remediation round (FILL-21 AMENDED, FILL-32..37, MOD-5, MOD-6,
REM8-FILL-1..3 + FILL-29 AMENDMENT, REM6-FILL-1..2). Sources:
research/abstraction-mechanism-draft.md (AMD),
research/shadow-monitor-merging-draft.md (SMD/SM-*),
research/matching-clean-room/architecture-spec.md, the tex as amended
by author rulings. Every verdict-carrying number below was re-derived
by this auditor from code and retained artifacts (own probe scripts in
the session scratchpad; fresh confirmation run
runs/gate-r5-confirm-gc-t1000-s1 made by this gate), never taken from
a fixer's summary. ASCII only.

--------------------------------------------------------------------------
## VERDICT: PASS -- wave 2 may register, subject to the three
## REMEDIATE items below (all minor-to-major process items, none a
## rule-4 fidelity violation).
--------------------------------------------------------------------------

Rule-4 basis:

- ALGORITHMS: the wave-1 unledgered omission (D-2, the L4 stub) is
  closed by an implemented, ledgered, self-tested, and run-confirmed
  FILL-36; a fresh stub hunt (Section 1.2) found NO other
  stubbed-but-documented path. Every algorithmic change of the
  remediation round is ledgered with the four-field format.
- MATH/STATISTICS: the descent bound's admissibility construction was
  read line-by-line and its decision-identity claim independently
  re-derived (Section 3); the amended consolidation selector, the
  starved-fire route, and the conditioned pair scoring match their
  ledger entries and the SMD text or are ledgered as readings with
  the alternative surfaced (Section 2).
- INSTRUMENTS: the KPI-harness honesty defects (CV-2, CV-3) are fixed
  as ledgered and verified in code (Section 4); kpi --self-test
  17/17; all module self-tests pass on this build (prediction,
  hierarchy, shadow_monitors 30/30, matching, merge, sidecars, edges
  29/29, acquisition, kpi; graph/journal/contexts/monitors exit 0).
- LEDGER: every REM-round code marker in src/ maps to a ledger entry;
  recorded deviations exist where fixers departed from the REM work
  orders (Section 5).

Gate confirmation run (this auditor's own, PYTHONHASHSEED=0,
gridcreatures as-written, 1000 ticks, seed 1,
runs/gate-r5-confirm-gc-t1000-s1): 12326 inherited-provenance channel
emissions, 1403 L4-primary predictions, 579/883 chains carry inherited
channels on their FIRST emission (REM-3 live); consolidation_fired
shapes 142 deferred / 83 dissolution / 1 hoist with ALL 82 starved
fires deferred -- zero starved or premature hoists (REM-1/2 live; the
wave-1 same-world baseline was ~360 starved hoists per 2000 ticks);
evidence_n stamped on 988/988 reversal-capable structural events
(REM-6 live); no truncation (274 concepts / 651 contexts at tick
1000).

--------------------------------------------------------------------------
## 1. REM-3 inheritance vs the abstraction document (focus 1)
--------------------------------------------------------------------------

1.1 VERIFIED CONFORMANT (code read + self-test + fresh run):

- LOOKUP ORDER (AMD 4.1 line 441 "prediction looks up (child,
  context), then (parent, context), and so on, before the generic
  fallback"): prediction._select_full runs L1 (exact (C, K)), L2
  (context-marginal argmax), L3 (concept-marginal pool) on the child;
  _inherited_winners walks the ALIAS-RESOLVED ancestor chain
  nearest-first (matching.ancestors_of), per ancestor consulting the
  exact (A, K) per-type winners first, then that ancestor's
  concept-marginal per-type pool; the NEAREST ancestor holding a
  semantic type wins (winners.setdefault). Child overrides win
  automatically because L1-L3 fire first (draft 4.1); flat concepts
  (no parent_link) return [] -- the B-FLAT guarantee. Transform
  "held" convention (no w_e analog) is ledgered in FILL-36.
- PROVENANCE (W10): stamped AT SELECTION TIME on every path (_tag on
  L1/L2/L3 "own", L4 "inherited"+holder_id, L5/L6 "fallback"), so a
  transform re-consulted through a different rung cannot carry a
  stale tag. The gate run shows zero provenance-missing channels.
  kpi.py retains a backward-compat default "own" for PRE-REM
  artifacts only (Section 5, note N-2).
- MONITOR ATTRIBUTION ROUTING (AMD 4.5 / draft lines 633-640,
  DECISION 14): learner.py step 5 routes every resolved outcome by
  the emission's provenance: inherited -> _dispatch_w_over_transform
  (W_over(child, "t:"+type) vs the leave-one-out inherited
  predictive, M_i via negated increments gated by acc.born exactly
  per AMD 4.4(a) -- accrual pauses while an override is born and
  resumes on retirement), NEVER the chain identity monitor and NEVER
  the escape locus (failed inherited channels `continue` past the
  un_deltas collection -- single-counting held); own/fallback ->
  identity monitor + escape locus as before. Holder-side sculpt:
  resolve() lands confirm/fail on the HOLDER's stored transform and
  journals under holder_id (verified in the self-test: parent
  presence a += 1; child stays transform-less).
- 4.4 BAND EXECUTION, transform tier: birth by pinned sequential
  floored replay over the child's recorded outcomes (delta prior via
  sigma_d), keyed at the committed context with the IG-4
  discriminator, conservative no-op without a committed context;
  retirement removes exactly the founded keys and nominates the
  (child, parent) pair for dissolution (AMD 6). Matches FILL-36(d).

1.2 STUB HUNT (the discipline that should have caught L4): grep over
src/*.py and src/gyms/*.py for stub/TODO/FIXME/placeholder/"empty
until"/"not implemented"/"no-op"/"pending"/"out of scope"/"inert".
Findings:

- NO undocumented stubbed-but-required path remains. The SM-11
  EARLY-HOIST path is absent BY THE SOURCE'S OWN REGISTER (SM-11:
  "PENDING, not adopted ... until then hoists fire only at the pair
  verdict") and the code says so at both sites (interfaces.py 1987,
  shadow_monitors.py 487) -- a lawful, documented omission, not a
  stub. Intention machinery is scoped out per IC-8 (carried).
  StubLearner is the harness's stage-0 smoke device behind --stub.
- FOUND, cosmetic: trace.py RUNG_LEGEND still labels L4 "parent
  inheritance (empty until reification)" -- a stale annotation
  emitted into every trace README. REMEDIATE R-3 below.
- FOUND, disclosed limitation: kpi.py K24 carries the note
  "pooled-transform counterfactual (C5(b)) pending dump-replay
  tooling; B-FLAT arm carries clause (i)" -- an honest, printed
  instrument note, verdict carried by the twin arm. Ledger note
  N-4 below (author/evaluator visibility).

--------------------------------------------------------------------------
## 2. REM-1 / REM-2 / REM-4 vs the shadow-monitor document (focus 2)
--------------------------------------------------------------------------

2.1 SHAPE-AT-FULL-CERTIFICATION IS LEDGERED AS A READING OF SM-11:
verified. FILL-21's heading retains the reading parenthetical
("SM-11's hoist clause read as the certified-mixed-signature
outcome") and the AMENDED block records: what was struck ("any
DIVERGENT -> hoist"), why (D-1 measured), the new selector (shape
decided ONLY at full certification; OPEN remainder ARMs and defers on
the unchanged frozen 27-event per-channel clock -- no clock
re-derivation, F-8 intact), and the FILL-20-consistent guard (a
fully-certified ledger with no SHARED channel defers to decay
retirement -- a case SM-11's clause list does not cover; hoist
requires SHARED nonempty, so the guard fills a genuine totality gap
and is recorded). The struck clause IS the literal SM-11 precedence,
so both readings are visible to the author in the one entry. The
implementation (PairMonitorPool._consolidation_fire) matches the
entry exactly: starved -> defer; any OPEN -> defer; no SHARED ->
defer; else full_merge iff no DIVERGENT and no residue, else hoist;
DEAD excluded from the all-SHARED condition (SM-10 both directions).

2.2 SM-22 (REM-2 / FILL-33): starved fires defer (ONE
ConsolidationFired shape="deferred" starved=True records the cap) or
retire via FILL-16 decay; no parent birth on one-sided evidence. BOTH
readings of SM-22 are surfaced in the ledger as an author item
(cap-permits vs shape-requires), exactly per the REM-2 work order.
Tier-symmetric (same pool path). Gate run: 82/82 starved fires
deferred.

2.3 CONDITIONING vs SM-16 (REM-4 / FILL-34): the implementation does
NOT reach for SM-16's scene-channel machinery (which FILL-9 records
as NOT ADMITTED in this build); it conditions the pair-monitor
TRANSFORM comparison on the committed context -- the theory's own
(context, transform_type) key (AMD "prediction looks up (child,
context)") -- with None-scoring members omitted from the feed
(learner._transform_ratio_in_ctx / _feed_pool_transform;
PairMonitorPool.score_event skips omitted counterparts). The two
scope limits are surfaced as AUTHOR-DECISION ITEMS in the ledger, not
silently chosen: (i) FEATURE channels unconditioned (GC f:light still
honestly DIVERGENT across phase-split streams -> such pairs resolve
by hoist, never full merge); (ii) the CONTEXT TIER unconditioned (no
conditioning tier exists above contexts). The REM-4 PROBE-FIRST step
was performed on wave-1 artifacts before implementation
(waves/rem124-consolidation-face/rem4_probe.py: f:light is the
largest SAME-OBJECT DIVERGENT channel on GC-s2, 1442/5741). The
locus deviation (learner feed, not shadow_monitors.py) is recorded in
FILL-34.

2.4 THE n_a=0 DIVERGENT CERTIFICATE (rem124 finding) IS
DOCUMENT-LAWFUL: this gate checked ChannelLedgerEntry.certify against
SMD -- per-channel DIVERGENT = "a distinctness wealth (D_plus or
D_minus, 2.4) cleared the boundary" (SMD line 665; SM-21 "per-channel
DIVERGENT certificates are D-wealth crossings" -- a SINGLE crossing,
unlike challenge death's mutual pair). So an early terminal DIVERGENT
earned mostly on one live stream is the document as written, and the
rem124 record correctly classifies the resulting 0-organic-full-merge
outcome as the isolated residual mechanism risk of wave-1 D-1, with
four untried in-rules routes surfaced (FILL-21 AMENDED status) rather
than silently patched. This is the correct escalation posture; the
full-merge species is proven reachable end-to-end in the
shadow_monitors self-test.

2.5 FILL-35 (residue vocabulary): _channels_outside now enumerates in
the FILL-11 feed vocabulary ("t:<type>", "agg:<ca>|<cb>|<rt>",
"succ:", "rung:<cid>:<j>" for j >= 2 only); the old names could never
match exercised support, making full merge unreachable BY
CONSTRUCTION -- correctly ledgered as an implementation-bug fix that
changes which pairs can full-merge. Self-tested both directions
(all-SHARED merges; uncompared transform type still blocks).

--------------------------------------------------------------------------
## 3. Descent-bound soundness (focus 3)
--------------------------------------------------------------------------

3.1 CONSTRUCTION READ (hierarchy.descent_bound / _subtree_bound;
matching.interpretations): the three wave-1 soundness gaps the ledger
lists are genuinely closed -- (i) SUBTREE recursion B_P = max_c
[gain_cap(P, c) + B_c] with cycle guard (on_path) and alias
resolution; (ii) BOTH faces per override channel: max(0, present_cap,
absent_cap) with present_cap = log(0.3989/sigma) - log P0 - log q_f
(Student-t peak under the beta floor; crit, w <= 1) and absent_cap =
-log(1 - q_f), plus the parent-holder displacement -log(1 - w_p) when
an effective holder exists above the child; (iii) the prune compares
p_llr(P) + B_P + HEADROOM against the RUNNING second-best, where
HEADROOM = max(prior_cap + count_ub + rel_ub, val_term) caps every
non-LLR component a descent candidate or a pruned parent's
fresh-child rung can carry (priming = 0 for non-fast-path candidates;
count_ub is the active context's exact per-scan ladder maximum;
rel_ub sums this token's anchored-relation caps; log p_new <= 0
covers the fresh-child rung under val_term). Pruning against the
RUNNING second-best is monotone-safe (it only tightens; a pruned
candidate sits below the final second-best a fortiori), and scored is
keyed by resolved id so the distinct-id runner-up every consumer
reads is preserved. Inactive (w_e < 1/2) override edges are excluded
from the gain cap symmetrically with FILL-22's scoring exclusion.
Cache-staleness scope verified in learner.py tick order:
reset_descent_cache at the top of the scan phase; background sculpts
run in step 1, edge/structure sculpts in steps 5+;
invalidate_descent_bound walks the ancestor chain on structural
edits.

3.2 DECISION IDENTITY INDEPENDENTLY RE-DERIVED (this gate's own
script, not the fixer's): runs/rem5-probe-gc800-s1-bounded vs
runs/rem5-probe-gc800-s1-refscan -- events.jsonl 25354 lines each,
3841 lines differ ONLY in the masked cost fields
(n_candidates_scored / total_candidates_scored -- the quantity the
prune reduces), ZERO lines differ in decision content; truth.jsonl,
ontology.json, truth_sidecar.jsonl, pair_oracle.json,
duplicates.jsonl, hierarchy_truth.json, regime.jsonl all
byte-identical; candidates scored 793983 vs 845675 (6.1% reduction,
matching the ledgered 6.1% on the ledger's field). The ledgered
FILL-23 AMENDED delta is confirmed. The hierarchy self-test's
admissibility anchors (bound dominates a child's actual LLR gain and
a grandchild's path gain) pass on this build.

3.3 The DEVIATION FROM AMD 9.1 item 5's constants (live q_f / w_p
reads instead of the retention-floor bound, because this build's
background is the undecayed E1(i) form) is recorded inside FILL-23
AMENDED with the staleness-exclusion argument. Correctly ledgered.

--------------------------------------------------------------------------
## 4. KPI-harness honesty (focus 4)
--------------------------------------------------------------------------

- CV-3 / REM8-FILL-2: RunBundle.span = min(configured, observed last
  tick) feeds quarters(), halves, count_by_quarter, K4(iii), K5(i),
  stationary_lo, K19(iii), K20(i) T/2, K23 coverage quarters, K28
  adequacy -- verified at each call site. K23(iv): PASS only on
  OBSERVED span >= 100k; configured >= 100k but truncated reports
  UNDERPOWERED with an "UNOBSERVED:" detail marker (the sixth-verdict
  question left to the author -- recorded deviation from the work
  order, lawful under charter 2.1). The wave-1 tt-s1 re-score is
  retained (runs/wave1-threetier-t100000-s1/kpi-report-rem8-fix.md).
- CV-2 / REM8-FILL-3: K14(i) now carries a WORLD-side G7 audit --
  supply = the shared object's ground-truth attended ticks after
  nomination, judged against the frozen 27-event per-channel clock;
  FAIL iff any incomplete pair is unexcused (supply >= clock),
  UNDERPOWERED only when every exception is audited-starved. A build
  that starves its own monitors cannot buy the excuse. Verified in
  code; kpi --self-test 17/17.
- Verdict-direction spot-check: K23(iii)'s below-persistence clauses
  invert sign_test correctly (this gate re-read the rem3 GC report's
  "+78/-190 p=1.0000 PASS" -- that is 78 persistence wins vs 190
  learner wins, i.e. the inherited tier BEATS persistence there; the
  clause and detail are honest).
- MOD-6 in-harness wall cap: --max-wall-seconds wired in the run
  loop, SIGTERM-clean dump + TRUNCATION-NOTE.md + exit 143;
  demonstrated on runs/rem5-wallcap-demo-gc-s3/-s4. The external
  poller is now optional belt (CV-4 closed).

--------------------------------------------------------------------------
## 5. Ledger completeness for the r5 changes (focus 5)
--------------------------------------------------------------------------

- Marker cross-check: every REM-round marker in src/ (REM-1..9,
  REM-5(a)/(b)/(c), FILL-32..37, REM8-FILL-1..3, REM6-FILL-1..2, and
  the MOD-5/MOD-6 substance cited as REM-5(b)/(c)) maps to a ledger
  entry in the four-field format with current STATUS; gym/sidecar
  changes cite FILL-32. No unmapped marker found. (experiments/ is
  untracked in git, so no diff baseline exists; the cross-check is
  citation-based plus the fixers' README records, all consistent.)
- Recorded deviations verified present: FILL-34 locus (learner feed
  vs shadow_monitors.py); FILL-36 and REM6-FILL-1 confirmation-world
  moves (threetier forms no hierarchy at small horizons under the
  amended selector -- 58/58 deferred at 8000 ticks -- so
  demonstrations moved to GC/mule, recorded in both entries);
  REM8-FILL-2's UNOBSERVED realization; FILL-33's dual SM-22
  readings; FILL-23's constants deviation; MOD-5's confounded-
  conservative comparison note.
- No tuned thresholds introduced: FILL-32's amplitudes are documented
  multiples of declared world constants; 0.3989 = 1/sqrt(2*pi) (math
  constant); 1e-9/1e-12 are numerical guards; the REM-1 selector and
  G7 audit reuse the frozen clock register (no re-derivation).
- Author items are queued where required: SM-22 reading (FILL-33),
  FILL-34 items (i)/(ii), REM8-FILL-1 alias-vocabulary charter
  touch + FILL-29 basis, UNOBSERVED verdict (REM8-FILL-2), plus the
  carried FILL-29/INT-MOD-3 adopt/reject (REM-8(e)).

--------------------------------------------------------------------------
## 6. Deviations found by this gate
--------------------------------------------------------------------------

REMEDIATE (before wave-2 registration):

R-1 [major] REM-7's specified ARTIFACT PROBE was not run and no
  reason is recorded. The REM-7 work order has two halves: (a) the
  tier-symmetric REM-1/2 application (DONE, ledgered in
  FILL-21/33/34) and (b) "artifact probe over context_acquired
  events against the W1 situation sidecar" to attribute the residual
  ~1100-1400 births/2k-ticks to trigger-filling vs world (wave-1
  D-3). No rem7 probe artifact exists anywhere in runs/, tmp/,
  waves/, or audits/. Without it, wave 2's context-tier attribution
  (K2(ii)/K27(ii)) starts blind on the acquisition face. Cheap
  (wave-1 artifacts only); run it and record the outcome before the
  wave-2 registration freezes.

R-2 [minor] The DECISION-10 devolve EMIT-SIDE GAP that REM8-FILL-1
  explicitly owes "to the re-gate build" is still open:
  merge.apply_dissolution / _devolve_parent_to_last_child emits no
  devolved_parent_id / devolved_into_id / devolved_channels record
  (grep: no such field exists in src/). The analysis-side state-alias
  fallback keeps K11 honest WITH disclosure meanwhile, so this is
  not verdict-blocking; but the owed additive logging (plus the
  byte-identity twin re-proof any instrument change requires) should
  land with the next instrument round, or the ledger entry's "owed"
  clause be amended with the deferral reason.

R-3 [minor] trace.py RUNG_LEGEND L4 label still reads "parent
  inheritance (empty until reification)" -- stale post-FILL-36 and
  actively misleading in every trace README this build writes.
  One-line fix; no decision surface (trace is pure logging).

LEDGER NOTES (author/evaluator visibility; no action forced):

N-1 [minor] FILL-37's per-channel ladder consults ONLY the primary
  own rung before falling to L4/L5/L6: a channel not covered at the
  primary rung skips the child's own L2/L3 consultation for that
  channel (e.g. a concept holding an other-context transform of a
  different type asserts that channel from an ancestor or fallback
  instead of its own other-context transform). The ledger documents
  the constructed assertion list but does not flag this as a chosen
  reading of spec 7.2's per-channel totality (L2's single-argmax form
  makes a per-channel L2 genuinely ambiguous, so a choice was
  unavoidable -- it should be visible as one). Suggested: one
  sentence in FILL-37.

N-2 [minor] FILL-36's inheritance order exhausts each ancestor
  (context-exact then marginal) before moving up, so a NEARER
  ancestor's marginal transform outranks a FARTHER ancestor's
  context-exact one. AMD 441's "(child, context), then (parent,
  context), and so on" does not order these two; the implemented
  reading (proximity over context-specificity) is stated in FILL-36
  ("the child's own L1->L3 order applied at the ancestor") -- this
  note only records that the alternative interleaving exists.
  Related: kpi.py's provenance default "own" now applies ONLY to
  pre-REM artifacts (the learner always writes the field).

N-3 [minor] registry.md -- the mission-brief's named wave-status
  tracking document -- does not exist in this campaign folder; status
  lives in audits/ + waves/. Create it at wave-2 registration to keep
  the roadmap auditable in the previous campaign's style.

N-4 [minor] K24 carries the printed instrument note
  "pooled-transform counterfactual (C5(b)) pending dump-replay
  tooling; B-FLAT arm carries clause (i)" -- a disclosed partial
  realization of C5(b); the wave-2 evaluator should treat the
  counterfactual arm as NOT-EXERCISED, not silently absent.

N-5 [status, no deviation] Organic certified full merges remain 0 in
  the rem124 confirmation runs (3 mule seeds, 2000 ticks); the
  driving quantity (early terminal DIVERGENT on newborn-veteran
  pairs, document-lawful per Section 2.4) and four untried in-rules
  routes are correctly recorded in FILL-21 AMENDED for the next
  evaluation round. This carries wave-1 D-1's residual mechanism
  risk forward honestly; it is NOT a gate item because the
  implementation is faithful to the SMD as written.

--------------------------------------------------------------------------
## 7. V1 status
--------------------------------------------------------------------------

The two reopening causes are closed: D-2 (L4 stub) is implemented and
ledgered (FILL-36), confirmed live on this gate's own run; CV-3
(K23(iv) configured-length scoring) is fixed and ledgered
(REM8-FILL-2) with the wave-1 re-score retained. No NEW unledgered
algorithm omission was found under the widened stub hunt. V1 is
CLOSED subject to R-1..R-3 above being dispositioned at wave-2
registration; none of them is a rule-4 fidelity violation, so this
gate does not block launch on them.

Evidence index: runs/gate-r5-confirm-gc-t1000-s1 (this gate's run);
runs/rem5-probe-gc800-s1-{bounded,refscan} (re-derived, Section 3.2);
module self-test transcript (this session); code citations inline
above; scratchpad probes gate_r5_decision_identity.py /
gate_r5_confirm_probe.py (session scratchpad, logic reproduced in the
sections above).
