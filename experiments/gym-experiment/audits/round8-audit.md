# Round-8 Adversarial Audit -- The D5 Comparison + Headline-Claim Status

2026-08-02. Auditor: adversarial, round 8. Scope: the round-8 dedup-arm
matrix (GC seeds 1-3 per-bucket; GC s1 strict; MI s1 strict; mule s1
strict) plus the round-7 per-bucket mule/MI runs as the per-bucket arm
for those gyms and r7-gc-50k-s4-solo as the 50k per-bucket row; round-6
same-seed rows as the pre-compliance reference. Every number below was
re-derived from run artifacts (events.jsonl / report.md / ontology.json
/ probe twins) by this audit's probes -- tmp_r8_audit_verify.py and
tmp_r8_audit_diffdecisions.py, artifact reads only, PYTHONHASHSEED=0
exported in the parent env per BUG-16 discipline -- not taken from the
runners' records. Governing rules: mission-brief AUTHOR DIRECTIVES 1-6
(directive 5 NO INVENTION), fix-first rule, F2 closure, OD-1
denominator. ASCII only.

Run provenance verified: all six round-8 arm runs carry config_mode
"as-written" and the correct dedup_mode at both config.json levels;
all completed their full tick budget; the round-8 gate
(audits/tex-gate-round8.md) PASSED both arms as faithful readings of
spec 6.1 R4(b) on the build at src mtimes 18:29:11-18:29:52. The mule
strict 20k run (r8-mule-20k-s1-strict) completed during this audit; its
offline analysis was run by this auditor (recorded in
implementation-choices.md R8-AUD-1); its probe twin is certified
pure-logging (sha256 of events/ontology/truth all byte-identical to the
headline run, verified here).

VERDICT SUMMARY (mission items 1-4)
- Item 1 (D5 table): delivered below. HEADLINE AUDIT FINDING: on GC
  seed 1 the two readings are DECISION-IDENTICAL -- all 16,105
  structural decision events AND all 119,918 match/context commitments
  are identical between the strict and per-bucket runs (re-derived
  here, not taken from any runner). The D5 choice is empirically inert
  in the short-encounter regime and bites only where encounters are
  long-lived (MI: 4 vs 56 fires; mule: 13 vs 36 fires, 4 vs 12
  bifurcations). The decision-sheet's encounter-boundary analysis
  (D5, "the hidden confound") is CONFIRMED by data.
- Item 2 (R7-A-1): NOT an s4 outlier -- the structural face (kind-ARI
  / inverse-purity collapse) reproduces on EVERY compliant GC seed;
  the prediction face is s4/50k-specific with attenuated speed damage
  on s1 and s3. AND the destabilization is READING-INDEPENDENT (the
  s1 strict arm fails identically), so it is a property of the
  BUG-14-fixed build, not of the per-bucket reading. Mechanism: the
  verified common driver is a MERGE DEFICIT (same-kind duplicate
  consolidation collapsing), not monitor-fire churn; fires do not
  lead the metric declines on any 20k seed.
- Item 3 (headline-claim table): delivered in Section 3. Bottom line
  for the author: D5 selects ONLY the monitor tier's character in
  long-encounter regimes. Matching, acquisition, prediction-at-20k,
  and the context tier are measurably reading-independent; the D5
  ruling cannot rescue the GC kind-recovery failure and does not
  choose between context-tier outcomes.
- Item 4 (new defects): no new learner-code bug. Two new ANALYSIS
  defects (AN-2 minimum-mass-blind UNUSABILITY clause; AN-3
  emission-coverage-blind PREDICTION verdict -- the mule strict
  "PREDICTION OK" conceals a dead speed channel). One theory followup
  booked (T-7 candidate: compliant behavioral evidence weakens the
  8.3 same-kind consolidation backstop). One bookkeeping defect (the
  mule strict run was recorded nowhere until this audit).

----------------------------------------------------------------------
## 1. THE D5 TABLE (mission item 1)
----------------------------------------------------------------------

All numbers artifact-verified. "n/r" = arm not run. Round-7 runs are
the per-bucket arm for mule/MI (the round-7 build IS the per-bucket
reading; the round-8 switch's per-bucket smokes were byte-identical to
round-7 builds, gate-verified).

### GridCreatures seed 1, 20k (BOTH ARMS RUN -- the controlled pair)

| quantity | per-bucket | strict |
|---|---|---|
| monitor supply (behavior events; probe) | (twin not run; decisions identical) | 11,342, max n_events 19, capped |
| monitor fires (by quarter) | 11 [2,1,5,3] | 11 [2,1,5,3] IDENTICAL |
| re-arbitration verdicts | 9 reassign / 1 retain / 1 bifurcate | IDENTICAL |
| bifurcations / merges / novelty | 1 / 22 / 38 | IDENTICAL |
| concept spine | 17 concepts / 7 kinds; purity 0.861; inv purity 0.408; ARI 0.190 (k-means 0.592) | IDENTICAL |
| contexts | 43 eff / 4 labels; detector fires 1782 not falling; 0 ctx merges | IDENTICAL |
| prediction | final-q 0.942; won 2 / lost 0 / tied 1; speed 0.579 vs 0.573 (floor); night speed 0.454 vs day 0.795 | IDENTICAL |
| verdicts | COLLAPSE OK, FRAG FAIL, EXPL OK, PRED OK, UNUSAB FAIL, CTX OK, BASELINE FAIL | IDENTICAL |

DECISION-IDENTITY, proven at event grain by this audit: every
structural decision event (novelty/merge/bifurcation/split/monitor/
rearbitration/rollup/context, 16,105 events) and every commitment
(119,918 match_committed + context_matched) is identical between the
two runs. The event files are NOT byte-identical: match scores drift
by ~5e-3 nats from tick 6949 on. Path traced in code: the dedup
reading changes monitor terminal wealth W_end, which feeds the
LICENSED spec 6.3/6.5 channels (chain commit gating, rollup accrual)
that perturb folded structure and hence later scores -- but on this
seed no argmax ever flipped. The R8-C-1 scope claim ("affects ONLY
R4(b) dedup bookkeeping") is code-true but state-loose: the reading
CAN propagate into structure through W_end; it just happens not to
change any decision here.

What each reading buys/costs on GC: NOTHING either way. GC encounters
are short (chain median 2 commits, p90 17), so the strict cap (2/type/
encounter) almost never binds differently from per-bucket -- exactly
the D5(c) prediction for bounded encounters.

### GridCreatures seeds 2-4, per-bucket only (strict n/r)

| quantity | s2 pb (20k) | s3 pb (20k) | s4 pb (50k, r7 solo) |
|---|---|---|---|
| fires (by quarter) | 23 [6,0,11,6] | 31 [7,1,3,20] | 42 [16,10,11,5] |
| rearb (rea/bif/ret) | 15/5/3 | 26/4/1 | 28/8/6 |
| bifurcations / merges / novelty | 5 / 33 / 40 | 4 / 16 / 32 | 8 / 28 / 36 |
| concepts / purity / inv purity | 12; 0.847; 0.609 | 20; 0.810; 0.486 | 16; 0.867; 0.406 |
| ARI vs k-means | 0.363 vs 0.558 | 0.258 vs 0.588 | 0.226 vs 0.581 |
| prediction final-q; W/L/T | 0.934; 2/0/1 (speed 0.864) | 0.956; 2/0/1 (speed 0.754; moving 0.398, r6 0.704) | 0.907; 1/2/0 (speed 0.545 vs 0.565) |
| contexts (eff/labels) | 55/4 | 63/4 | 79/4 |
| verdict FAILs | UNUSAB(ctx), BASELINE | UNUSAB, CTX, BASELINE | FRAG, PRED, UNUSAB, BASELINE |

### Mule-insight seed 1, 20k (strict r8 vs per-bucket r7)

| quantity | per-bucket (r7-mi-20k-s1) | strict (r8-strict-mi-20k-s1) |
|---|---|---|
| behavior evidence events | 22,802; max n_events 974; grows with chain length (corr 0.709) | 711; HARD CAP 13; FLAT vs length (means 8.7-10.0 every bucket) |
| fires (by quarter) | 56 [40,3,7,6] | 4 [0,2,1,1] |
| rearb / bifurcations / merges | 17 ret, 27 rea, 12 bif / 12 / 11 | 1 ret, 2 rea, 1 bif / 1 / 4 |
| concept spine | 9 eff concepts; purity 1.000; inv 0.390; ARI 0.179 | 8 eff; purity 1.000; inv 0.375; ARI 0.178 -- EXACTLY the round-6 row (novelty ticks [1 x8, 17] exact; per-concept commit multiset equal; transient fires self-revert by dump) |
| prediction final-q; W/L/T | 0.902; 3/0/0 | 0.896; 3/0/0 (curl 0.795, hx 0.969, speed 0.936) |
| verdicts | UNUSAB OK; FRAG+BASELINE FAIL (F2-closure out-of-scope) | UNUSAB FAIL (AN-2 clause artifact: 4 total fires, 1 in last window vs 0.000 first-q mean; r6 PASSED with 0 fires); FRAG+BASELINE FAIL (same out-of-scope) |

Buys/costs on MI: per-bucket buys the ONLY live end-to-end run of the
ruling-#13 machinery (accumulation -> fire -> re-arbitrate ->
bifurcate -> merge) at the cost of 56 misfit-alarm fires (~200x alpha
budget on correctly-bound chains) and 12 bifurcations of which 9
reabsorb (T-6). Strict buys back the round-6 spine EXACTLY at the
cost of monitor inertness: supply hard-capped at 13, no realizable
accumulation path, the ruling-#13 instrument dead.

### Mule seed 1, 20k (strict r8 vs per-bucket r7)

| quantity | per-bucket (r7-mule-20k-s1) | strict (r8-mule-20k-s1-strict) |
|---|---|---|
| behavior evidence events | 44,640; grows with length (bucket means 6.8 -> 38.6 at 800t; to 175 at 20k) | 1,648; HARD CAP 13; FLAT (8.87/9.74/9.54/9.34) |
| fires (by quarter) | 36 [27,6,1,2] | 13 [9,1,1,2] (falling) |
| rearb / bifurcations / merges | 7 ret, 17 rea, 12 bif / 12 / 10 | 0 ret, 9 rea, 4 bif / 4 / 6 |
| re-encounter novelty | ticks [1 x8, 20, 126, 501]; 0 wins after t1000 | IDENTICAL tick list -- re-encounter recall is reading-independent |
| concept spine | 12 eff / 12 individuals; inv 0.399; ARI 0.333 | 10 eff / 12; inv 0.481; ARI 0.426 (fewer duplicates) |
| prediction | final-q 0.792; PRED FAIL: speed 0.916 vs persistence 0.943 (only losing channel); curl 0.660 vs 0.353 | final-q 0.765; PRED "OK" -- BUT see AN-3: speed EMISSION DIES after Q1 (3,507 emissions in ticks 1-5000, ZERO in 5001-20000; pb emitted 18,746 across all quarters). The verdict clause cannot see non-emission; the speed problem is not cured, it is silenced. hy volume also halves (3,367 vs 7,642). curl 0.672 vs 0.353 holds. |
| verdicts | PRED FAIL, UNUSAB OK; FRAG+BASELINE FAIL (out-of-scope) | PRED OK (artifact), UNUSAB OK; FRAG+BASELINE FAIL (out-of-scope) |

Buys/costs on mule: per-bucket keeps the speed channel alive but below
persistence (0.916 vs 0.943); strict quiets the monitors AND kills
speed emission entirely after Q1 -- an aggregate coverage loss
(scored channels 183,260 vs 211,603; final-q success 0.765 vs 0.792).
NEITHER reading gives mule a healthy speed channel. The two arms fail
differently: pb = emitted-but-losing, strict = not-emitted-at-all.

----------------------------------------------------------------------
## 2. R7-A-1 STATUS: reproduces, structurally, on every seed --
##    and it is READING-INDEPENDENT (mission item 2)
----------------------------------------------------------------------

### 2a. The seed matrix (r6 same-seed -> r8 compliant, per-bucket)

| seed | ARI (r6 -> r8) | inv purity (r6 -> r8) | concepts | BASELINE | FRAGMENTATION | prediction face |
|---|---|---|---|---|---|---|
| s1 | 0.680 -> 0.190 | 0.859 -> 0.408 | 12 -> 17 | OK -> FAIL | OK -> FAIL | verdict OK; speed 0.824 -> 0.579 (persistence floor 0.573; moving 0.354) |
| s2 | 0.582 -> 0.363 | 0.876 -> 0.609 | 11 -> 12 | OK -> FAIL | OK (eroded) | verdict FAIL -> OK; speed 0.810 -> 0.864 (no damage; best GC pred this seed has had) |
| s3 | 0.511 -> 0.258 | 0.853 -> 0.486 | 13 -> 20 | FAIL (deepens) | OK (eroded) | verdict OK; speed above persistence but moving-tick success HALVED 0.704 -> 0.398 |
| s4 (50k) | 0.684 -> 0.226 | (r6 ~0.86) -> 0.406 | -> 16 | -> FAIL | -> FAIL | verdict FAIL: below persistence on light AND speed (0.545 vs 0.565) |

The structural face -- kind-ARI collapse against a flat k-means
baseline (0.558-0.592 both rounds) plus inverse-purity erosion (same-
kind duplicate accumulation) -- reproduces 4/4. s4 is NOT an outlier.
The prediction face formally fails only on s4 (50k; damage emerged
late), with attenuated speed damage on s1 (floor) and s3 (moving-tick
halved) and none on s2: seed- and length-dependent, consistent with
churn-split (C,K) transform statistics needing time/volume to bite
(s1 speed scored population shrank ~5x vs r6).

### 2b. Reading-independence (the round-8 controlled pair)

The s1 strict arm fails FRAGMENTATION and BASELINE with EXACTLY the
same numbers -- because it is decision-identical to the per-bucket
arm (Section 1). Therefore R7-A-1 is a property of the BUG-14-FIXED
BUILD acting through channels present under BOTH readings (behavioral
evidence in the merge event space, terminal-wealth gating, capped
behavior monitor feed), NOT of the per-bucket dedup reading. The D5
ruling cannot cure it. Caveat: strict was run on s1 only; the
inference to s2/s3/s4 rests on s1's decision-identity plus the
short-encounter regime argument (GC chains: median 2 commits), not on
direct runs.

### 2c. Mechanism: merge deficit, not monitor churn

Fire-timing evidence (probe-verified): fires do NOT lead the metric
declines on any 20k seed.
- s1: FEWER fires than r6 (11 vs 14), 1 bifurcation vs 7; windowed
  purity RISES 0.743 -> 0.958; no windowed decline exists for fires
  to precede. The failure is cumulative same-kind duplication from
  window 0 (fuzzit spread over 9 concepts).
- s2: window-grain lead correlation corr(fires+bifs, next-window ARI
  delta) = -0.047; the first degrading event in the drop window is a
  NOVELTY WIN 209 ticks before the first fire; the zero-fire stretch
  w4-w9 holds the run's BEST state (churn is concurrent/sustaining,
  not leading).
- s3: fires back-loaded [7,1,3,20]; the w16 burst (10 fires draining
  mis-attractor c25 chain-by-chain, spec-6 machinery working as
  written) precedes only the TERMINAL purity sag; window-grain
  lead/lag corr ~0; cumulative ARI 0.258 falls while windowed purity
  stays 0.85-0.90 -- chain-scatter damage, not prediction decline
  (pred flat 0.947-0.992).

The verified COMMON driver is consolidation: merges collapse on every
seed against near-flat novelty supply --
  s1: 35 -> 22 merges (novelty 40 -> 38)
  s2: 40 -> 33 (43 -> 40)
  s3: 43 -> 16 (45 -> 32)
In r6 the cleanup was dominated by confusion/rollup-route merges
(BUG-15 logged them with lambda 0.0: 26/35, 34/40, 35/43 on s1/s2/s3
-- re-derived here); the compliant build largely refuses them (r8:
ZERO 0.0-lambda merges; first r6-vs-r8 stream divergence on s1 is a
near-spawn merge r6 commits at t71 that r8 refuses, long before any
fire). Consistent with the licensed BUG-14 delta: behavioral outcomes
now inside the 8.3 Lambda evidence space penalize pooling of young
same-kind duplicates whose (C,K) transform statistics are noisy --
the merge backstop weakens exactly when duplicates are young. Booked
as theory-followup candidate T-7 (Section 4); finer attribution needs
a replay decomposition of refused merge tests, which no current
artifact logs (merge REFUSALS are not events).

Monitor/reassign churn is a real seed-dependent AGGRAVATOR (s3's
serial-fire drain; s2's churn band sustaining depressed ARI; mule's
speed-transform splitting) but the round-7 framing "spec-6 machinery
destabilizes the spine" should be sharpened for the report: the
compliant build destabilizes GC kind recovery chiefly by REFUSING
consolidation, with monitor churn secondary at 20k.

----------------------------------------------------------------------
## 3. FINAL HEADLINE-CLAIM TABLE (mission item 3)
----------------------------------------------------------------------

Status per mechanism under EACH D5 reading, on compliant-build
evidence only (round-6 GC/OW rows superseded per R7-A-1). "Same"
means measured reading-independent (GC decision-identity; identical
context streams; identical novelty tick lists).

| mechanism / claim | PER-BUCKET column | STRICT column | does D5 select? |
|---|---|---|---|
| MATCHING: no collapse / no explosion (individual-level spine) | PROVEN: COLLAPSE OK + EXPLOSION OK in all 6 compliant runs (GC s1-s4, mule, MI); creation falls every run | same (GC s1 identical; MI r6-exact spine; mule 10 eff / 12 individuals) | no |
| MATCHING: kind-level recovery (beats appearance k-means; stable inverse purity) | FAILED 4/4 GC seeds (ARI 0.190-0.363 vs 0.558-0.592; inv purity 0.406-0.609); round-6 "proven" superseded | FAILED identically on s1 (decision-identical); s2-s4 untested but regime argument + s1 identity | NO -- the R7-A-1 failure is reading-independent; a D5 ruling cannot rescue it |
| MATCHING: resampling-world cost (OW, linear scan) | FAILED as written (round-6 TF-3/A-6; OW not re-run since) | untested | no (cost structure untouched by dedup) |
| ACQUISITION: reserved-mass comparison works (creation falls; no explosion; late novelty acquired) | PROVEN (all runs; mule re-encounter novelty 0 after t1000) | same (mule/MI novelty tick lists identical) | no |
| ACQUISITION: context tier | DISPROVEN as written: GC blob accumulation 43-79 eff contexts / 4 labels, detector fires not falling (drives UNUSAB FAIL every GC run), zero context merges; night-cost stands (s1 night speed 0.454 vs day 0.795) | same -- context streams identical (switch does not touch the tier) | no |
| PREDICTION: beats channel-matched persistence (20k) | PROVEN GC s1-s3 (won 2/0/1 each) + MI (3/0/0); mule FAIL (speed 0.916 vs 0.943) | same GC s1; MI 3/0/0; mule "OK" is AN-3 artifact -- speed emission dead after Q1; not a cure | weakly -- strict trades mule's losing channel for a dead channel; neither column is clean on mule speed |
| PREDICTION: long-horizon (50k) | FAILED on s4 (below persistence on light+speed; late-emerging) | UNTESTED -- the biggest evidence gap in the strict column | unknown until a strict 50k run |
| MONITORS: supply reaches the boundary; ruling-#13 machinery runs | PROVEN LIVE: supply grows with chain length (corr 0.709, max 974); full fire->rearb->bifurcate->merge chain ran (MI 56 fires, 12 bifs). COSTS: fires ~200x alpha on correct chains (misfit alarms); T-6 reabsorb churn 9/12; mule early reshaping | INERT: supply hard-capped 13-19, flat vs length; MI 4 transient fires self-revert to the r6-exact spine; no realizable accumulation path (rollup cannot rescue immortal chains) | YES -- this is the one row D5 genuinely selects, and only in long-encounter regimes |
| MONITORS: ruling #13 certification | NOT CERTIFIED, NOT REFUTED (premise/signal disjunction: mule pools without a separable signal, MI has the signal but individuates at tick 1) | same disjunction; additionally no accumulation path | no -- the blocker is premise/signal co-occurrence, reading-independent |
| MONITORS: fires-as-identity-alarms honesty | fires measure model misfit, not identity error; retain/reassign verdicts do the disposal | few fires; MI UNUSAB FAIL is an AN-2 clause artifact | -- |

READING FOR THE AUTHOR: the D5 ruling selects the monitor tier's
character (live-but-churning vs quiet-but-inert) in long-encounter
regimes, and NOTHING else on current evidence. Both columns carry the
same GC kind-recovery failure, the same context-tier failure, the
same OW cost failure, and the same ruling-#13 blockers. The round-8
data also empirically confirms D5's own encounter-boundary analysis:
where encounters are short (GC) the readings are literally
decision-identical; where encounters are immortal (mule/MI) they
diverge by an order of magnitude in supply -- which is evidence that
the real open item is the ENCOUNTER BOUNDARY (option (c)), not the
grammatical choice between (a) and (b).

----------------------------------------------------------------------
## 4. New defects and followups (mission item 4; fix-first rule)
----------------------------------------------------------------------

LEARNER-CODE BUGS: none found. The dedup switch is implemented as
recorded (one condition in _monitor_behavior_evidence, read line by
line); both arms gate-passed; per-bucket arm proven inert vs the
round-7 build; strict arm deterministic. The cross-arm match-score
jitter (5e-3 nats, GC s1) flows through LICENSED spec 6.3/6.5
channels (W_end commit gating, rollup accrual) and flipped no
decision; recorded as a precision note on R8-C-1's scope sentence,
not a bug.

AN-2 (NEW, analysis defect): the UNUSABILITY "monitor fire rate not
falling" clause has no minimum-mass guard. r8-strict-mi-20k-s1 FAILS
UNUSABILITY on 4 total fires because 1 landed in the last window
against a 0.000 first-quarter mean, while round-6 PASSED the same
spine with 0 fires. A single late fire flips the verdict. Fix the
clause (mass floor or rate test) before the final report's verdict
tables; do not quote the MI-strict UNUSABILITY FAIL as a mechanism
finding.

AN-3 (NEW, analysis defect, substantive for D5): the PREDICTION
FAILURE verdict and the per-channel table are blind to EMISSION
COVERAGE. r8-mule-20k-s1-strict scores "PREDICTION OK" while the
learner emitted ZERO speed-channel predictions after tick 5000
(3,507 emissions in Q1, then none; per-bucket emitted 18,746 across
all quarters) -- the channel shows "n/a" and cannot lose. A channel
the learner stops predicting entirely is a worse outcome than one it
predicts below persistence, and the verdict ranks it better. BUG-9
family. Fix (report emitted-coverage per channel alongside success)
before any cross-arm prediction claim is quoted.

T-7 (THEORY FOLLOWUP CANDIDATE, for the author-facing report; no
design work per directive 5): behavioral outcomes inside the 8.3
merge evidence space appear to act ANTI-POOLING for young same-kind
duplicates (noisy young (C,K) transform statistics testify "different
behavior"), collapsing the consolidation backstop exactly where
one-shot acquisition needs it -- the verified merge deficit of
Section 2c and the reading-independent core of R7-A-1. Sibling of
T-6 (there: newborn children have no records to defend a split; here:
young duplicates' behavior evidence blocks a pool). Status:
mechanism-consistent attribution; direct proof needs logging of
REFUSED merge tests (currently not evented) -- a logging (not
mechanism) addition for round 9.

BOOKKEEPING: (a) r8-mule-20k-s1-strict and its probe twin were
recorded NOWHERE in implementation-choices.md until this audit
(same defect class as round-7's unrecorded MI run); this auditor ran
its offline analysis and recorded both (R8-AUD-1/2). (b) registry.md
needs a Round-8 section: the D5 decision-identity result, the R7-A-1
seed-matrix closure (structural face 4/4, reading-independent), T-7,
AN-2/AN-3, and the supersession of round-6 GC rows confirmed.

----------------------------------------------------------------------
## 5. Required next steps
----------------------------------------------------------------------

1. AUTHOR: rule D5 with Section 3's table. Note explicitly: the
   ruling selects only the monitor tier's character in long-encounter
   regimes; it does not affect the GC kind-recovery failure, the
   context tier, or OW cost. The round-8 data favors treating the
   ENCOUNTER BOUNDARY (option (c)) as the real open item.
2. Before the final report quotes any strict-column prediction or
   50k claim: fix AN-2/AN-3 clauses, and (if the strict column is
   ruled) run a strict GC 50k (the s4 prediction-collapse test) --
   the one materially untested cell.
3. Round 9 logging (not mechanism): event refused merge tests
   (pair, lambda, theta_m, eta) so T-7 can be proven or dismissed
   from artifacts.
4. Registry: add the Round-8 section per Section 4(b).
5. The final report's GC narrative must attribute R7-A-1 primarily
   to the consolidation deficit (merge refusal) with monitor churn
   as a seed-dependent aggravator, and must not attribute it to the
   per-bucket reading (disproven by decision-identity).
