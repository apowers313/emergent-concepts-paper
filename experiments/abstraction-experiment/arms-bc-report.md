# Arms B/C Screening + Confirmation -- Adversarial Judgment (R15)

2026-08-07. Adversarial evaluation of the SCREEN-2 attribution matrix
(13 cells) and the confirmation set (14 cells) on the current PREP-2
build. Every headline below was RECOMPUTED FROM ARTIFACTS by the judge
with an independently written probe (no import of the implementer's
census scripts): parent membership, commit attribution, lineage-root
oracle checks, payload checks, the channel-matched prediction pairing,
merge attribution, depth, churn, and purity were all re-derived from
events.jsonl / truth.jsonl / ontology.json / pair_oracle.json /
hierarchy_truth.json directly. Self-tests were re-run by the judge on
the unchanged build: shadow_monitors 46/46, merge 0, hierarchy 0,
kpi 17/17, edges 29/29, background 21/21, matching / acquisition /
prediction PASS. All 27 cells reached their full horizons
(spot-verified by tick_summary count). This report is self-contained.

## 1. Executive summary

THE PRIMARY BAR DID NOT FALL -- but its formation half fell for the
first time in the campaign, and the oracle check that killed the R10
claim passes this time.

Six surviving parents across the three seed-1 cstate cells are GENUINE
KIND PARENTS in the full chartered sense, independently oracle-verified
by this judge: each sits over two DIFFERENT ground-truth individuals
(distinct lineage_root values -- NOT a molt / re-encounter pair, the
exact error of the R14 retraction) of ONE kind, with all four kind
constants (curl, hue, shape, speed) hoisted to the parent and the
individual size offset left as a child override. No build had ever
produced even one such parent. The arm that produced them is "cstate"
-- SCREEN-1's sustained-co-activation evidence-sharing state
(SCR-FILL-1 arm c, preserved under the cstate flag) -- NOT the two
arms this round was named for: arm b formed one payload-failing kind
parent in four cells, and arm c (the runner-up species) formed zero
payload-passing parents while fabricating the deepest wrong hierarchy
of the round.

Every cell that met the formation bar is nevertheless DISQUALIFIED
under the mandatory guards, on multiple independent trips:

1. PREDICTION: all three PBAR cells are decisively BELOW their flat
   B-FLAT twin on the channel-matched confirm outcome (twin better
   +2252/-259, +2326/-262, +2195/-296; p ~ 0 in each; ~383,000 paired
   keys). Only cstate/none partially offsets with a small llr win
   (+0.0036 nats/key, p = 4.6e-52); basis and suff lose both
   instruments. "At or above the flat twin" is not met anywhere.
2. FALSE MERGES: the cstate arm's certified full-merge path collapses
   dome and stump -- two different kinds -- in EVERY threetier cell on
   BOTH seeds (t63 on seed 1, t36 on seed 2, plus later ones; 2-5 per
   cell), and on seed 2 also collapses distinct individuals within a
   kind. These are the first false merges of the campaign outside a
   smoke run. The cw/ccw sub-kind guard (K15 grain) reads 0 only
   because dome/stump sit at the KIND grain, one level above the grain
   that guard watches.
3. FABRICATION (mule guard cell): cstate/none commits 4 cross-kind
   spurious hoist formations against a 0.280 budget (OVER), leaves 3
   standing cross-kind absorbers, and reaches depth 5 on a true
   depth-1 world -- the exact 3.5-class signature the bar names.
   basis and suff each leave 1 standing cross-kind absorber
   (a 21-29-member monster) against sub-1 budgets at depth 2.
4. PURITY: commit-weighted individual purity 0.905 / 0.813 / 0.767 on
   the three PBAR cells vs 0.9998 in the arm-a control -- and the
   impure leaves are precisely the false-merge survivors, so trips 2
   and 4 are one defect seen twice.
5. CHURN: rising, not falling, on all three seed-1 cells (last window
   > first; Theil-Sen slopes +0.17..+0.67).
6. SEED ROBUSTNESS: seed 2 formed ZERO genuine kind parents in all
   three lever settings. The formation result is currently a one-seed
   result.

THE SECONDARY BAR's shape was reached and payload-verified -- an
orbiter-family parent over waltzer and twirler with shape/size/speed
hoisted and curl/hue as overrides -- on BOTH seeds under cstate/suff
(two on each seed) and once under arm b/suff. Those cells trip the
same guards, so the secondary bar is also formally unmet, but the
superordinate shape on pure feature evidence is now demonstrated
repeatable.

NET: the round converts final-report 3.1 from "formation never
happens" to "formation happens when the runner-up's stream is fed, and
the same shared evidence poisons the full-merge corner." The blocker
has MOVED from starvation to contamination. That is progress with a
named, narrow defect -- not a bar cleared.

## 2. What worked, and why

### 2.1 The first oracle-valid kind parents (narrative)

In runs/scr2-tt-cstate-none-t8000-s1, waltzer#0 is displaced at t1501
by its scheduled successor waltzer#2 while waltzer#1 keeps appearing.
Concept 2 accumulates the waltzer#0-lineage commits (999 + 1125 --
one individual under the oracle's lineage_root), concept 17
accumulates waltzer#1's (999, purity 1.00). Under committed-stream-only
evidence this pair starves forever: the arm-a control run defers all
58 of its fires and ends with zero parents at 0.9998 purity -- a
perfect flat ontology and nothing above it. Under cstate, sustained
co-activation licenses both streams to fill, the monitor certifies
curl, hue, shape, and speed SHARED and size DIVERGENT, and at t1477
the consolidation fire builds parent c18: the four kind constants
hoisted, size (with position) left as child overrides. The parent
survives 6,523 further ticks to the end of run. That is, channel for
channel, the structure the theory promises -- and the judge confirmed
the two children resolve to different lineage_roots of one kind, the
check the campaign's R10 "waltzer parent" failed. Five more parents of
the same verified shape formed: twirler parents c53 and c63 in the
same cell, twirler c50 under basis, waltzer c35 and twirler c73 under
suff.

### 2.2 The superordinate shape on feature evidence alone

cstate/suff formed orbiter-family parents over (waltzer#1, twirler#1)
and, on seed 2, over (twirler#1, waltzer#1) and (waltzer#2, twirler#2)
-- each hoisting exactly the family constants (shape, size, speed)
and holding curl and hue as overrides, matching hierarchy_truth's
super-kind level. The suff lever (SCR-FILL-3: fire when the exercised
ledger is fully certified) is what reaches this: family pairs share
only 3 of 7 channels, so the pooled quorum never crosses, but a
totally-certified mixed ledger decides hoist correctly. Arm b/suff
found the same shape once (c60). The secondary bar is evidently
reachable on feature evidence -- it awaits a guard-clean cell.

### 2.3 What the levers did and did not do

Within cstate, formation counts by lever: none 3 payload-passing
parents, suff 2, basis 1, basis+suff 0. THE LEVERS ARE NOT
LOAD-BEARING FOR THE PRIMARY BAR; the arm is. basis (N-ary
nomination) bought +63 percent wall (442s vs 271s), the worst llr loss
of the seed-1 cells, and 1470 extra alpha-budget draws (n_nominated
905 vs 285) for a net formation LOSS. suff is load-bearing only for
the superordinate shape (2.2). The basis+suff composition killed
formation entirely (0 parents) -- the two levers interact
destructively through the widened, never-settling channel roster.

### 2.4 Arm c's one virtue

The runner-up-species arm is the only configuration whose MERGES are
almost all correct: 12-13 sanctioned same-lineage dedup merges per
cell (waltzer#0 <- its own re-encounter, etc.), reproducing R14's
refit result. Its failure is entirely on the parent side (Section 3.2).

## 3. Issues, ranked

### 3.1 PRIORITY 1 -- Shared evidence contaminates the full-merge corner

DESCRIPTION. The same evidence-sharing state that fills the starved
stream also makes the two streams of a pair near-photocopies of one
another, and the certified full-merge shape -- all exercised channels
SHARED, none DIVERGENT -- then fires on pairs that are not the same
object. On EVERY threetier cstate cell, both seeds, the very first
consolidation event (t63 / t36) is a certified full merge of a dome
concept and a stump concept: two different kinds that share the
stander-family constants (shape, size, speed near-identically) and
differ lawfully on hue. The discriminating channel does not rescue the
pair because it certifies DEAD (the absorber's smeared hue edge beats
fallback for neither member) and DEAD is excluded from the all-SHARED
condition in both directions -- the precise composition already
recorded once, as a watched one-off, in SCR-FILL-1's PREP-1
contamination note. It is not a one-off: 2-5 such merges per cell,
plus same-kind two-individual collapses on seed 2 (dome#0+dome#1,
stump#0+stump#1, stump#1+stump#2 under suff). Every downstream guard
trip follows from these mongrels: the impure leaves ARE the merge
survivors (c44 at 0.40, c29 at 0.31, c1 at 0.35); the mule absorbers
grow from the same dynamic; the prediction loss concentrates where
smeared survivors emit.

NARRATIVE EXAMPLE. Sixty-three ticks into the run, the learner has
seen dome#0 and stump#0 a few dozen times each. Both are standers:
same shape, same size band, same zero speed; they differ in hue by
five sigma. Under cstate their pair monitor's two streams fill in
lock-step -- every event of either feeds both -- so on shape, size,
and speed the streams agree perfectly and certify SHARED at the
monitor's first-bet clock. Hue, the one channel that knows they are
different kinds, certifies DEAD, and DEAD does not block the merge.
Two kinds become one concept at tick 63, before the world has shown
enough for anything to dissolve the error; 7,937 ticks later the
mongrel is still committing 40-percent-minority tokens and dragging
the cell's purity and prediction below its flat twin.

NEXT STEPS -- ISSUE: two single-condition probes on the existing
build, both on already-AUTHOR-FLAGGED surfaces: (a) exclude
DEAD-certificate channels from satisfying the all-SHARED full-merge
condition (treat DEAD as OPEN for the merge shape only -- hoist
remains available); (b) gate the full-merge shape (not the hoist) on
evidence independence -- e.g. a minimum fraction of non-mirror events
per stream, the nA == nB photocopy signature SCR-FILL-1 already
records. Re-run cstate/none threetier s1+s2 and supplyproven 2k; the
bar is: six PBAR parents preserved, zero cross-kind merges, sp 2/2
duplicates still merging.

NEXT STEPS -- THEORY: the theory must say whether counterfactually
shared observations are admissible for the DISTINCTNESS side of the
pair question or only for the SIMILARITY side. Certifying "these two
predict alike on shape" from photocopied streams is sound; certifying
"nothing distinguishes them" from streams that CANNOT disagree is
not. A one-line ruling -- the full-merge shape requires
independently-attributed evidence; hoist does not -- would keep
Section 2.1's formation and remove this class.

### 3.2 PRIORITY 2 -- Arm c fabricates structure (the ordered arm fails)

DESCRIPTION. The PREP-2 runner-up-species arm -- RU evidence species,
RU-FILL-2 refit verdicts, per-channel refutation -- produced, on the
formation world: 16-20 surviving parents where the true count is ~8,
3-10 of them cross-kind-spurious (pacer+twirler, dome+twirler+stump
chains), depth 4-7 against a true depth of 2, 20-21 parents formed
and lost per cell, churn rising to 32 events per window, and ZERO
payload-passing kind parents -- its two genuine-kind strider parents
hoist hx/hy (the random heading channels) while MISSING hue, shape,
and speed, i.e. even its correct pairings carry wrong payload. On the
mule guard world the same arm class (via cstate there) is what blows
the fabrication budget. The verdict path decides part/pool from refit
record comparisons without the certificate layer's per-channel
discipline, and the per-channel mark reading (no alpha-controlled
test behind it, as its own ledger entry warns) lets partially-refuted
pairs keep building.

NARRATIVE EXAMPLE. In scr2-tt-c-basis-t8000-s1 the final ontology
contains parent c99: a root over TWENTY-TWO leaf descendants spanning
dome, stump, twirler, waltzer, pacer, and strider -- every family in
the world under one node, assembled by chained record-route hoists
(t63-style early parents absorbing later ones), four levels deep. Its
prediction cell is the only lever pair whose events are byte-identical
under suff because the certificate surface the lever needs is
unreachable there.

NEXT STEPS -- ISSUE: no further arm-c cells; the arm answers the
round's architecture question (Section 5) in the negative by itself.
NEXT STEPS -- THEORY: none beyond what R11/R12 already queued -- this
round confirms their split verdict at 8k scale: evidence species
valid, certificate-free verdict path unsound.

### 3.3 PRIORITY 3 -- Formation does not replicate across seeds

DESCRIPTION. Seed 2 formed zero genuine kind parents under all three
lever settings (its survivors are record-route superordinates and, at
t7936/t7952, two late monitor superordinates). The waltzer/twirler
molt schedule differs; the windows in which both individuals of a kind
are co-attended enough to nominate, certify, and fire may simply not
align before 8000 ticks -- cstate/none s1's twirler parent c63 fired
at t7978, 22 ticks before the horizon, which suggests the clock is
tight, not that the mechanism is seed-lucky. UNRESOLVED: one seed of
formation is not a wave claim.

NEXT STEPS -- ISSUE: when a 3.1 cure lands, run the confirmation at
16k on 3-4 seeds; the marginal wall is ~10 min/cell. Watch whether
seed-2 kind pairs nominate at all (they do: 56-75 starved fires
remain on s2 cells -- the starvation is only PARTIALLY relieved by
cstate, another reason the arm is not yet the answer).

### 3.4 PRIORITY 4 -- The prediction deficit of structure

DESCRIPTION. Even where the hierarchy is CORRECT (six verified
parents, depth 1, no spurious survivors on threetier s1), the cells
lose the confirm-outcome pairing to their flat twins by ~0.5
percentage points (0.9886 vs 0.9938), driven by the false-merge
mongrels (3.1) and inheritance handoff costs (the known final-report
3.4 chain). cstate/none's llr win (+0.0036, p=4.6e-52) shows the
structure CAN pay in density terms while still losing the confirm
count; basis/suff lose both. Until a build wins BOTH instruments, the
architecture's paramount stability-and-prediction claim remains
unmet on this world.

NEXT STEPS -- ISSUE: rerun the twin pairing after the 3.1 cure; the
mongrel-attributable share of the deficit should vanish with the
false merges. What remains is the 3.4 handoff question (author queue
11), unchanged by this round.

### 3.5 NOTED -- Guard-grain gaps this round exposed

(a) The K15 sub-kind guard watches only the cw/ccw grain, so
kind-grain false merges scored zero on it; the mandatory-guard
vocabulary should name the kind grain explicitly. (b) The fabrication
budget is defined on FORMATIONS attributed at hoist time; a standing
cross-kind ABSORBER that grew by later merges (mule basis/suff, 1
each) passes the formation count while being exactly the fabrication
the guard means. Both are measurement-reading gaps, not mechanism
defects; both readings are flagged in CONF-CENSUS-1 / ARMSBC-JUDGE-1
for the author.

## 4. The author's N-ary note: co-activation set sizes

Recomputed from SCR-LOG-1's n_above_novelty on every commit
(threetier, 8000 ticks): sets of size >= 3 cover 71.4 percent of all
commits on the control (45,657 / 63,950), 52.7-61.9 percent on the
cstate cells, 58.5-74.8 percent on arms b/c; sizes reach 13-17.
Adoption events across ALL 13 screening cells: ZERO -- no parent ever
gained a third member. The concrete cost is visible in the round's
best cell: cstate/none built TWO disjoint twirler parents (c53 over
concepts 43+49, c63 over 56+61) whose leaves cover the same two
twirler individuals, because a pairwise-only vocabulary cannot extend
an existing parent when the third contender arrives. PAIRWISE-ONLY
COMPARISON IS A LIVE LIMITATION IN THESE WORLDS: the evidence
instrument sees 3+-way contention on a majority of commits and the
structural vocabulary can express none of it. The SCR-FILL-2 N-ary
NOMINATION lever is not the fix -- it decomposes the set into more
pairs and measurably hurts (Section 2.3). What is missing is an N-ary
or incremental-adoption CONSOLIDATION step; the adoption executor
exists and was never driven.

## 5. The architecture question

Do B and C both work? NO -- NEITHER ARM MET THE BAR, and they fail in
opposite directions:

- ARM B (pairwise certificate machinery + runner-up event feed) cures
  starvation completely (0 starved fires in all four cells vs 58/58)
  but converts almost none of it into structure: one payload-failing
  kind parent in four cells, plus the same t63 false merge. The
  certificates flow; the shapes mostly do not.
- ARM C (runner-up species replacing the certificate machinery) forms
  eagerly and wrongly: zero payload-passing parents, 3-10 cross-kind
  survivors, depth 4-7. Retiring the certificate machinery for
  parsimony is REFUTED by direct experiment: the pairwise
  certificate vocabulary is load-bearing -- every payload-correct
  parent in this round (all six PBAR, all five SBAR) was built by a
  certificate-ledger fire, none by the RU verdict path.

The configuration that actually forms true structure is the one the
naming collision smuggled in: CERTIFICATES AS THE VERDICT LAYER +
THE SHARING-STATE EVIDENCE BASIS (cstate). Its defect is localized
(the full-merge corner, 3.1), its fix is a one-condition gate on an
already-flagged surface, and its control (arm a) proves the whole
effect is the evidence ruling. RECOMMENDATION TO THE AUTHOR:
(i) keep the certificate machinery -- retire nothing; (ii) rule on
runner-up/shared observation admissibility (the SCR-FILL-1 surface)
with the 3.1 distinction: shared evidence admissible for SHARED
certification and hoist, inadmissible (or independence-gated) for the
full-merge distinctness claim; (iii) treat arm c's species as what
R11 already called it -- a validated evidence direction, not a
verdict system; (iv) the cheapest decisive probe is Section 3.1's
(a)+(b) pair on cstate/none, two cells, ~10 minutes of wall each.

## 6. Ledger entries for author adopt/reject (this round's surface)

- SCR-MOD-1 (priced placement prior): ADOPT-leaning -- the fabrication
  it targets did not recur on arms a/b/cstate threetier; still owes
  its live before/after on a record-comparison-active world.
- SCR-FILL-1 arm b (event-grain runner-up feed): REJECT AS SOLE
  MECHANISM (cures starvation, does not form); keep as evidence for
  the admissibility ruling.
- SCR-FILL-1 arm cstate (sharing state): THE ROUND'S FINDING -- adopt
  CONDITIONALLY, gated on the 3.1 merge-corner cure; without it the
  arm manufactures false merges on every cell.
- SCR-FILL-2 / SCREEN-1 basis lever (N-ary nomination): REJECT
  (formation loss, cost, purity loss; Section 2.3).
- SCR-FILL-3 / SCREEN-1 suff lever (ledger-grain fire): ADOPT-leaning
  FOR THE SUPERORDINATE SHAPE ONLY (sole repeatable SBAR route); its
  cells also carry the worst individual-collapse merges on seed 2 --
  the 3.1 cure must land first.
- SCR2-FILL-1 (arm c, RU single species): REJECT as built (Section
  3.2); the per-channel mark reading's missing alpha control is the
  named cause.
- SCR2-FILL-2/3 (PREP-2 levers): UNEXERCISED at their surfaces in the
  decisive cells (left OFF per the round order); no verdict.
- SCR2-LOG-1 / SCR-LOG-1 (instrumentation): ADOPT (twin-proven pure
  logging; the Section-4 evidence depends on them).
- SCR2-CENSUS-1 / CONF-CENSUS-1 (analysis readings): CONFIRMED by
  independent recomputation; the pre-merge attribution reading and
  both-instruments prediction reporting proved decision-relevant --
  adopt as the campaign's census convention.
- ARMSBC-JUDGE-1 (this round, analysis only): the judge's guard
  readings -- flagged in the ledger.

## 7. Verdict

Screening and confirmation rounds: FAIL against the primary bar
(formation met, guards not; one seed). Formation-existence: PROVEN
for the first time, oracle-checked, six parents, correct payload.
Secondary-bar shape: demonstrated on both seeds, guard-blocked.
Arms b and c as ordered: both rejected. The campaign's next move is
an author ruling plus a two-cell probe, not another matrix.
