# Round-9 Adversarial Audit -- T-7 Verdict + AN-2/AN-3 Instrument Check

2026-08-02. Auditor: adversarial, round 9. Scope: the three round-9
merge_test-instrumented runs (runs/r9-gc-20k-s1, GC seed 1;
runs/gridcreatures-s3-t20000-20260802-203632, GC seed 3;
runs/mule-s1-t20000-20260802-203657, mule seed 1; all 20k, as-written,
per-bucket) plus the round-8 dirs re-analyzed under the R9-AN2/AN3
clauses. Every number below was RE-DERIVED from run artifacts by this
audit's own probe (tmp_r9_audit_t7.py plus inline artifact reads;
PYTHONHASHSEED=0 exported in the parent env per BUG-16) -- the runners'
probes (tmp_r9_t7_probe*.py etc.) and their recorded findings
(R9-RUN-*) were NOT reused, only compared against afterward. Governing
rules: mission-brief AUTHOR DIRECTIVES 1-6 (directive 5 NO INVENTION),
fix-first rule, OD-1. ASCII only.

PROVENANCE / PURITY (verified here, not taken on record):
- All three runs completed 20000/20000, config_mode "as-written",
  dedup per-bucket.
- LOGGING PURITY: for each run, events.jsonl minus its merge_test
  lines (16,728 / 14,884 / 1,068) is BYTE-IDENTICAL (cmp) to the
  reference stream -- GC s1 vs runs/gridcreatures-s1-t20000-20260802-
  184242 (round-8 pb arm), GC s3 vs runs/gridcreatures-s3-t20000-
  20260802-184301 (round-8 pb arm), mule vs runs/r7-mule-20k-s1 (the
  per-bucket arm for mule) -- and truth.jsonl + ontology.json are
  byte-identical too. The T-7 instrument changed NO decision at 20k
  scale on any run. lam_families summed to lambda within 1e-6 on ALL
  32,656 non-deferred events (0 mismatches). The logged theta_m
  expression is the decision path's own (merge.py merge_verdict), read
  line-by-line at all three call sites; the private merge.py
  _retrospective_split and the context tier are uninstrumented and
  uncalled/out-of-scope respectively -- site coverage is complete for
  the concept tier.

VERDICT SUMMARY (mission items 1-3)
- Item 1 (T-7): PARTIAL. The SIGN half is PROVEN on GC (behavioral
  family anti-pooling in 96.5% / 96.7% of same-kind refused tests,
  s1/s3) and the s1 consolidation collapse traces CAUSALLY to one
  behavior-blocked merge (the t71 first-divergence exhibit, direct
  artifact proof). But the "YOUNG duplicates" scoping is WRONG at
  newborn ages (near-spawn and first refusals are feature-decided on
  every run), the s3 collapse does NOT run through a behavior-blocked
  merge at all (its first divergence from r6 is a MATCHING flip at
  t468), and behavioral evidence is the singly deciding refusal term
  in only 8.7-12.8% (GC) / 2.9% (mule) of same-kind refusals -- the
  bulk of the merge deficit stands on feature evidence alone.
- Item 2 (AN-2/AN-3): behave AS RECORDED on all five analyzed dirs;
  every claimed p-value and coverage vector reproduced exactly by
  independent recomputation. One NEW minor analysis defect found at
  the margin (AN-2b below) plus a semantics caveat and a re-analysis
  coverage gap.
- Item 3 (new bugs): NO learner-code bug. AN-2b (minor, analysis);
  one cosmetic correction to the round-8 audit's divergence sentence;
  one report-hygiene gap (four quoted dirs still carry old-clause
  reports).

----------------------------------------------------------------------
## 1. T-7 VERDICT: PARTIAL (mission item 1)
----------------------------------------------------------------------

Round-8 claim under test (registry / round8-audit sec 4): "behavioral
outcomes inside the 8.3 merge evidence space act ANTI-POOLING for
young same-kind duplicates ... collapsing the consolidation backstop
exactly where one-shot acquisition needs it" -- offered as the
mechanism of the reading-independent GC merge deficit (r6->r8 merges
35->22 s1, 43->16 s3 against near-flat novelty).

### 1a. Census (audit-re-derived; matches runner records)

| run | tests | near_spawn m/r/d | confusion m/r/d | refused | same-kind refused | cross | unk |
|---|---|---|---|---|---|---|---|
| GC s1 | 16,728 | 9/24/0 | 13/16,682/0 | 16,706 | 11,880 (71.1%) | 4,826 | 0 |
| GC s3 | 14,884 | 7/20/0 | 9/14,840/8 | 14,860 | 9,547 (64.2%) | 5,313 | 0 |
| mule | 1,068 | 1/2/0 | 9/1,040/16 | 1,042 | 823 (79.0%) | 211 | 8 |

(Kind mapping = whole-run majority vote of match_committed +
novelty_won joined to truth.jsonl. The runner's s1 record used an
at-test mapping -- 11,391 same-kind / 51 pairs vs my 11,880 / 43;
~7% of rows genuinely move between mappings on young drifting
concepts. All other headline numbers agree exactly with the runner's;
the discrepancy is mapping grain, not defect. Rollup route: zero
tests all runs. Merged tests: 22 (18 same-kind) / 16 (14) / 10 (9).)

### 1b. SIGN half of the claim: PROVEN on GC, NOT general

Among same-kind refused tests, the transform (behavioral) family is
positive (anti-pooling): GC s1 11,460/11,880 = 96.5%; GC s3
9,233/9,547 = 96.7%. On mule only 337/823 = 40.9% -- young
different-individual pairs there typically carry NEGATIVE
(pro-pooling) transform terms while appearance walls of +200..+430
nats do the separating. The sign claim holds on GC, not as a
gym-general law.

### 1c. DECISIVENESS for YOUNG duplicates: DISMISSED at newborn ages

"Deciding" = removing that family's Lambda contribution alone flips
merge_verdict to MERGE (lam < theta_m - eta). Same-kind refused:

| run | transform-only deciding | feature-only | both suffice independently |
|---|---|---|---|
| GC s1 | 1,517 (12.8%) (+1 both-needed) | 90 (0.8%) | 10,272 |
| GC s3 | 833 (8.7%) | 138 (1.4%) | 8,576 |
| mule | 24 (2.9%) | 39 (4.7%) | 760 |

Age-resolved (age = test tick - younger member's birth):
transform-only-deciding same-kind refusals are ABSENT below age 32 on
s1 (first bucket 32-63: 13), absent below age 1024 on s3 (0/989 tests
younger; first at ~1075), absent below age 512 on mule. At first
refusal per same-kind pair the deciding wall is feature or
both-suffice on 42-43/43 pairs (GC, both seeds) and 39/40 (mule);
all 20 s3 near-spawn (age-0) refusals are feature-decided. So at the
ages where one-shot acquisition needs the backstop most (newborn
duplicates), the refusing wall is FEATURE evidence -- behavioral
statistics at age 0 contribute only +0..+3.3 nats. T-7's "young"
must read "young-but-not-newborn" (approx age 30-70+ on s1, approx
1k+ on s3).

### 1d. Causal attribution of the GC consolidation collapse: SPLIT
###     verdict -- PROVEN on s1, DISMISSED as trigger on s3

Round-6 same-seed comparison (audit-re-derived from r6 artifacts):

- r6 s1 (runs/r6-gridcreatures-s1): 35 merges, 26 with logged
  lambda 0.0 (BUG-15-zeroed confusion/rollup routes), 27 same-kind.
  r9/r8 s1: 22 merges, zero 0.0-lambda.
- r6 s3 (runs/gridcreatures-s3-t20000-20260802-094502): 43 merges,
  35 zero-lambda, 34 same-kind. r9/r8 s3: 16 merges.

s1 -- PROVEN: the first r6-vs-compliant decision divergence is r6's
t71 merge of fuzzit pair (5,1), which the compliant build REFUSES at
t71-74 with the transform family as the SOLE deciding anti-pooling
term while feature is PRO-merge: t71 feature -7.99 / transform
+43.83, t72 -3.90/+43.83, t73 -2.83/+44.43, t74 -4.11/+44.43 nats
(thr -1.85..-2.09). The compliant stream is verified identical to r6
up to that point (the t2 near-spawn merges (6,5),(7,5) carry
identical lambdas; the t2 confusion merge (5,2) is committed by BOTH
builds -- r9 logs its true lambda -31.08 where r6 logged BUG-15's
0.0). Everything downstream of t71 diverges from this one
behavior-blocked merge. Note also that between t4 and t71 the SAME
pair's transform term moved from -11.5/-14.1 (pro-merge) to +43.8:
the behavioral wall was built by the first ~70 ticks of outcomes.

s3 -- DISMISSED as the divergence trigger: this audit stream-compared
all decision events (match/novelty/merge/bifurcation/fire/rearb/
context) between r6 s3 and the compliant s3 run: they are IDENTICAL
through decision-event 2,798 and first diverge at t468 on a MATCH
COMMITMENT (token 0 -> concept 4 vs r6's concept 1) -- a matching-
side flip (the licensed BUG-14 W_end/commit-gating channel), NOT a
merge refusal. The compliant build even commits r6's t795 confusion
merge (11,13) identically (lam -9.49; the t749-788 refusals of that
pair are feature-decided, transform 1.8-2.8 nats below threshold).
The s3 merge deficit vs r6 is real but is downstream of a matching
divergence, and its young-age refusals are feature-carried.

mule (context for T-6, not part of the GC claim): 95% of same-kind
refusals are different-individual pairs (correct separations); true
same-individual duplicates reduce to 2 pairs, and on the T-6
stranded-child pair (6,12) the feature family flips PRO-merge
(-70 nats) from t2000 while transform stands +160..+162 anti-pooling
-- the behavior wall permanently blocks reabsorption of a true
duplicate that appearance evidence would merge. That is the T-7
mechanism operating at ESTABLISHED age, on the wrong side of T-6.

### 1e. T-7 verdict line

PARTIAL. Confirmed: behavioral evidence in the 8.3 space is
near-universally anti-pooling in sign on GC; it singly caused the s1
divergence-initiating refused merge (t71) that r6 committed; at
established ages it hardens into a permanent anti-pooling wall (mule
(6,12): +160 nats vs feature -70). Refuted/re-scoped: it is NOT the
deciding wall for newborn/young duplicates (feature evidence is, on
every run); it did NOT trigger the s3 collapse (matching flip at
t468); and quantitatively it decides only 8.7-12.8% of GC same-kind
refusals -- the consolidation deficit is carried chiefly by
FEATURE-side refusal of young same-kind duplicates, with behavioral
evidence as (a) the pivotal early blocker on s1 and (b) the permanent
late blocker everywhere. The registry's T-7 entry should be reworded
accordingly; the round-8 audit's mechanism paragraph ("the merge
backstop weakens exactly when duplicates are young ... noisy young
(C,K) statistics testify different behavior") is wrong in its age
attribution -- young (C,K) statistics are too SMALL to decide
(+0..+3 nats at age 0); it is matured behavior statistics that
refuse. The theory-facing question for the author sharpens to: the
8.3 evidence space, post-BUG-14, contains a term that grows
monotonically anti-pooling with pair age on GC-like worlds, so
same-kind duplicates that survive their feature-similar infancy
un-merged become permanently unmergeable -- and separately, the
feature-side refusals of GENUINELY similar young duplicates (s3
near-spawn 20/20) are themselves the bulk of the deficit, which is a
matching/acquisition-side phenomenon, not a behavioral-evidence one.

----------------------------------------------------------------------
## 2. AN-2 / AN-3 VERIFICATION (mission item 2)
----------------------------------------------------------------------

Implementations read line-by-line (analysis.py _fire_rate_clause,
_binom_cdf, emission_coverage block, PREDICTION clause); both match
the recorded choices R9-AN2-1 / R9-AN3-1. Independent recomputation:

- Every quoted p-value reproduces EXACTLY: mule-strict detector
  19v21 -> 0.682; mule-pb detector 33v24 -> 0.145 (0.1446); GC s3
  monitor 7v20 -> 0.997, detector 343v440 -> 1.000; GC s1 monitor
  2v3 -> 0.813 (0.8125), detector 377v567 -> 1.000.
- Emission-coverage vectors reproduce exactly from prediction_emitted
  events: mule strict speed [3507,0,0,0], hx [11,0,0,0]; mule pb
  speed [7354,3375,3124,4893] (sums to the round-8 audit's 18,746),
  hx [12,0,0,0].
- Re-analysis flips (a)-(d) of R9-REAN-1 all verified in report.md vs
  report.pre-r9.md: MI-strict UNUSAB FAIL->OK (both clauses
  INSUFFICIENT DATA at 1 late fire); mule-strict PRED OK->FAIL with
  hx+speed named DIED; MI-strict hy [15,0,0,0] flagged, verdict still
  OK; mule-strict UNUSAB OK->FAIL on detector 19v21.
- r9 GC s1/s3 verdict lines reproduce the round-8 rows number-for-
  number; the ONLY deltas are the licensed clause forms. AN-2's
  target behavior (round-6 "0 fires = OK" preserved; no FAIL without
  statistical mass) confirmed on MI strict.

Findings:

AN-2b (NEW, minor analysis defect): the power guard is ineffective at
the margin. Guard: INSUFFICIENT DATA iff (1-p0)^n >= 0.05, i.e. the
most extreme outcome (n_l = 0) could not reach 0.05 -- but n_l = 0 is
already returned OK by clause (i) BEFORE the guard. For equal
exposures the guard therefore stops firing at n = 5 (0.5^5 = 0.031)
while the smallest testable outcome n_l = 1 has p = 0.1875 (n=5) /
0.109 (n=6): every reachable outcome FAILs. Net effect: the clause
deterministically FAILs on as few as 5 total fires with >= 1 late --
the AN-2 disease one notch above the 4-fire case it fixed. Concrete
instance: r9 GC s1's monitor sub-clause FAILs on 5 fires (2 early / 3
late, p 0.813). Currently harmless (s1's UNUSABILITY FAIL is
independently forced by the detector clause at n = 944), but it can
flip a verdict alone on a quiet run. Correct guard: no reachable
outcome OTHER than the auto-OK n_l = 0 can reach 0.05, i.e. require
P(X <= 1) < 0.05 (n >= 7 at equal exposures). Fix before final
verdict tables; do not quote any UNUSABILITY FAIL that rests on a
sub-7-fire monitor clause alone.

AN-2 SEMANTICS CAVEAT (recorded, not a defect): the clause changed
from "not falling" (point comparison) to "not DEMONSTRABLY falling"
(one-sided test). A genuine 27% decline (mule pb detector 33->24,
p 0.145) now FAILs. This is the recorded R9-AN2-1(iii) semantics and
it is what flipped mule-pb UNUSABILITY OK->FAIL on a byte-identical
decision stream. Consequence for the final report: UNUSABILITY rows
are NOT comparable across rounds unless old streams are re-analyzed
under the r9 clause; never mix old-clause and new-clause rows in one
table.

AN-3: correct as recorded. Additional observation: mule shape/size
channels also die after Q1 in BOTH arms ([~3520,0,0,0]) but are
non-moving, hence verdict-neutral by design -- worth one line in the
final report so the emission-death phenomenon is not understated as
strict-only or moving-only.

RE-ANALYSIS COVERAGE GAP (hygiene): only the two r8 strict dirs were
re-analyzed. Four dirs whose verdicts the registry/decision sheet
quote still carry OLD-clause reports: r8-gridcreatures-s2-per-bucket,
r8-strict-gc-20k-s1, r7-mi-20k-s1, r7-gc-50k-s4-solo. (The r8 GC
s1/s3 pb dirs are covered transitively by the byte-identical r9
runs.) Re-run offline analysis on those four before quoting any
UNUSABILITY/PREDICTION row in the final report.

----------------------------------------------------------------------
## 3. New defects (mission item 3)
----------------------------------------------------------------------

LEARNER-CODE BUGS: none. The instrument is proven pure at full 20k
scale on all three runs (byte-identity of residual stream, truth, and
ontology); family decomposition sums verified on all 32,656 events;
call-site coverage complete for the concept tier.

AN-2b: see Section 2 (minor, analysis.py; fix before final tables).

ROUND-8 AUDIT CORRECTION (cosmetic, for the record): round8-audit.md
Section 2c calls the s1 t71 first divergence "a near-spawn merge r6
commits at t71 that r8 refuses". It is a CONFUSION-route event on
both sides (r6's t71 merge (5,1) is one of the BUG-15 zero-lambda
confusion merges; the compliant refusal at t71 is confusion-route).
The substance of the round-8 sentence stands; the route label was
wrong.

BOOKKEEPING: registry.md still has no Round-9 section; add one
carrying: the T-7 PARTIAL verdict with the age-resolved scoping and
the s1-proven / s3-dismissed causal split, AN-2b, the semantics
caveat, and the re-analysis coverage gap.

----------------------------------------------------------------------
## 4. Required next steps
----------------------------------------------------------------------

1. Fix AN-2b (power guard: require P(X <= 1) < 0.05) and re-run
   offline analysis on the four old-clause dirs of Section 2 plus any
   dir quoted in the final report, so all verdict rows share one
   clause set.
2. Registry: add the Round-9 section (this audit, Section 3
   BOOKKEEPING) and REWORD the T-7 ledger entry: sign proven on GC,
   causal for the s1 divergence, NOT the newborn-age mechanism, NOT
   the s3 trigger, minority decider overall; the dominant deficit
   driver is feature-side refusal of young same-kind duplicates plus
   a matching-side divergence channel (s3, t468).
3. Author-facing report items sharpened by this round: (a) the
   post-BUG-14 8.3 evidence space makes surviving same-kind
   duplicates PERMANENTLY unmergeable once behavior statistics
   mature (s1 t71 pivot; mule (6,12) at +160 nats vs feature -70) --
   the age-monotone anti-pooling wall; (b) the feature-side young-
   duplicate refusals (s3 near-spawn 20/20 feature-decided) are the
   larger share of the deficit and belong to the matching/
   acquisition ledger, not to T-7.
4. If any strict-column claim is to be quoted at 50k, the strict GC
   50k run remains the one materially untested cell (unchanged from
   round 8).
