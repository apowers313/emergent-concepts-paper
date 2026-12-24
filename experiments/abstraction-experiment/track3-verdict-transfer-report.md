# Track 3 closeout -- Verdict attrition + late crossover (LEAN round)

Forensics-first closeout of final-report Sections 3.3 (verdict layer
closes by attrition) and 3.4 (transfer's late crossover), per the
author-capped LEAN budget. All artifact analysis is read-only over the
wave-2 runs; every code change is ledgered (TRK3-FIX-1, TRK3-LOG-1,
TRK3-FILL-1) and twin-proven; small runs only (4k twin proof + two 6k
confirmation arms). Authority note: the tex sec:matching /
sec:abstraction and sec:sculpting were consulted before every
classification below; where the tex rules a behavior, it is classified
MECHANISM and documented, not changed.

Scripts: tmp/track3-attrition-forensics.py,
tmp/track3-crossover-forensics.py, tmp/track3-crossover-channel.py,
tmp/trk3-twin-compare.py, tmp/trk3-confirm-analysis.py.

--------------------------------------------------------------------------
## 1. Track 3(a): why the modal closure is attrition
--------------------------------------------------------------------------

Per-episode forensics (nomination -> certificates -> deferrals ->
closure) on wave-2 gc-s1 (16k), tt-s1 (94.6k observed), mule-s1 (20k),
and the current-build R8 comparator w3fix-gc-4k.

### 1.1 The decomposition (gc-s1 concept tier, 22,380 closures)

- retired 18,414 (82.3%), member_dead 2,387 (10.7%), consolidated
  1,415 (6.3%), cross_fired 118, challenge_dead 46.
- Of the retired: 54.8% ONE-SIDED (one stream zero events since
  nomination) -- the SM-22/commit-routing starvation shape (the argmax
  loser never commits). This is the KNOWN mechanism surface: registry
  Q-2, author queue items 1 and 9, and the R10-R12 runner-up evidence
  species is the pending candidate answer. Context tier: 100% of
  12,663 closures are attrition, 88.2% one-sided -- the same routing
  shape amplified by the Q-3 flood (tenure holds one active context;
  cold newborns absorb the commits).
- Of the two-sided remainder: 5,301 monitors retired holding ONLY
  certified-DIVERGENT channels (plus 153 mixed), against 46 challenge
  deaths in the entire run. 2,912 retired monitors were ARMED
  (boundary-crossed, deferred) at retirement.
- Median retired lifetime 278 ticks; median close-minus-last-
  certificate gap 295 ticks; median scored events at close 168.
- tt-s1 (few births, so the attendance clock barely advances):
  retirements happen at lifetime p50 84,375 ticks -- the retirement
  horizon is set by the world's attendance-event rate, exactly the
  SM-13/FILL-16 schedule as ledgered.

### 1.2 Classification (bug / filling / mechanism)

1. LIFECYCLE EVENTS NOT FEEDING THE POOL -- EXONERATED. Zero
   base-route "merge"/"context_merge" events exist on ANY wave-2 run;
   every id-killing structural edit went through the pool-notifying
   executor path (SM-14 alias moves live). The candidate is dead on
   the artifacts.
2. member_dead TICK STAMP -- BUG (convicted, fixed: TRK3-FIX-1).
   100% of member_dead closures on every scored wave-2 run carry the
   literal tick==0 (gc-s1 2,387/2,387; mule-s1 404/404): the SM-14
   path never received the boundary tick. Event-content-only fix;
   twin-proven (Section 3).
3. RETIREMENT OF ONE-SIDED / NO-CERTIFICATE PAIRS -- MECHANISM.
   The SMD's own lifecycle text rules it: "consolidation evidence
   must outrun forgetting" and closure-by-decay is the designed bound
   for lapsed traffic. The one-sided class belongs to commit routing
   (author queue 1/9); the no-certificate two-sided class (12,951 of
   the gc-s1 retired) has thin per-channel supply against the
   world's mortality and the certification clock -- the theory
   question already posed in final-report 3.3 (tie monitor lifetimes
   to member lifetimes / inherit the question to the successor)
   stands for the author; TRK3-LOG-1 now journals last_event_tick +
   n_eff on every closure so the lapsed-vs-active split is measurable
   on all future runs.
4. THE ALL-DIVERGENT RETIRED CLASS -- FILLING DEFECT (convicted,
   fixed flag-scoped: TRK3-FILL-1, AUTHOR-FLAGGED, --routes f).
   The pair-level challenge-death quorum pools heterogeneous channels
   (FILL-20's own motivation text concedes the pooling), so on a
   multi-channel pair divergent on SOME channels the pooled payoff is
   negative in expectation and the quorum is structurally
   uncrossable -- while SM-21 defines the distinctness instruments
   "per stream, and per channel (2.8)". FILL-21's guard sends the
   fully-certified no-SHARED ledger to "defer to decay retirement" on
   the assumption the challenge-death route may still cross; the
   pooling breaks that assumption, and the earned distinctness (5,301
   monitors on gc-s1) is discarded as attrition with no
   DistinctnessCertificate stored (so the FILL-5 reopen gate never
   engages either). Route f reads the quorum at the per-channel
   grain: no channel certified SHARED (a SHARED certificate marks
   genuine shared payload, so the consolidation shapes keep priority
   there) and BOTH home-direction crossings on one certified-
   DIVERGENT channel (the SMD both-crossings alpha bound verbatim,
   one grain down). Like the pooled quorum -- and unlike the FILL-21
   consolidation SHAPES -- the distinctness verdict does not wait for
   ledger totality: the first cut of route f DID require totality,
   and the 2k anatomy probe (TRK3-LOG-1 state histograms) measured
   that scope EMPTY -- 1,117 of 1,118 concept-tier retirements die
   with OPEN remainder, and the totality-scoped treated 6k arm is
   BYTE-IDENTICAL to its control (zero fires; run preserved as
   -ftight). The ledger entry carries the amendment.

### 1.3 Confirmation (6k GC, control routes abcde vs treated abcdef)
### -- SPLIT: ratio bar MET, false-verdict guard BREACHED, route
### stays GATED

runs/trk3-confirm-gc-t6000-s1-rabcde (control) vs -rabcdef (treated,
widened reading); -rabcdef-ftight preserved (totality-scoped variant,
BYTE-IDENTICAL to control over all 6k ticks = zero fires); analysis
tmp/trk3-confirm-analysis.py.

- Verdict-to-attrition ratio: 0.0663 -> 0.0948 (+43 percent).
  Challenge deaths 19 -> 297 (289 pairs; all 19 control pairs
  recur -- the 270 new pairs are route-f closures). By ground-truth
  class: UNRELATED 162, above-band 83 (both correct classes for the
  verdict), sub-band 9, SAME-OBJECT 43.
- No formation interference: structure censuses byte-equal between
  arms at every window (549 concepts / 3018 contexts / 1902
  transforms at 5k; consolidated 677 = the same dissolution fires);
  K18(i) false consolidations IDENTICAL (106 both arms -- the Q-4
  dissolution-over-fire half, untouched by this track); K18(iii)
  PASS both arms.
- GUARD BREACH: K17(iii) destructive off-diagonal 43 (SAME-OBJECT
  challenge deaths) vs budget 11.93, p=0.0000 (control: 9 vs 11.88,
  PASS). K18(iv) split/consolidate alternations 1 -> 16. The
  widened quorum's per-channel home crossings fire above alpha on
  true same-law pairs -- which indicts the SM-2 band / W3R-FILL-3
  floor protection at the channel grain rather than the grain
  reading itself, and is exactly the kind of leak the pooled quorum
  hides by rarely firing (its own 9 SAME-OBJECT deaths are the same
  disease inside budget).
- TRK3-LOG-1 retirement anatomy on the control arm: close-minus-
  last-event p50 = 191-192 ticks, active-traffic retirements 0.1
  percent -- retirement IS the designed lapsed-traffic bound
  (SM-13), closing the decay-pacing question as MECHANISM.
- DISPOSITION: route f remains default-off (--routes f). Both
  readings' evidence is on disk; the grain decision plus the
  crossing-leak finding go to the author (registry queue item 10).

--------------------------------------------------------------------------
## 2. Track 3(b): the late-crossover corruption chain
--------------------------------------------------------------------------

Per-case success curves on the two twinned wave-2 pairs (ow-10k,
gc-16k), split by emission provenance (fallback / inherited / own),
holder purity, and override-birth timing; channel-controlled
comparison on the exact matched (tick, object, channel) rows shared
with the flat twin.

### 2.1 The two named suspects that are EXONERATED

- WRONG PARENTS (suspect ii): inherited-provenance emissions under
  IMPURE holders (holder's inherited rows spanning multiple true
  kinds) succeed at the same rate as under pure holders -- gc: 0.958
  impure vs 0.962 pure (20,667 vs 38,432 late rows); ow: 0.982 vs
  0.975. Record-route wrong parents (Section 3.5) do NOT corrupt the
  veteran statistics through inheritance. No signature.
- INHERITED-TIER-BAD-FROM-THE-START on resampling (suspect iii):
  ow inherited emissions succeed at 0.989 at n=1 and 0.979-0.982
  late -- ABOVE the flat twin's all-rows rate at every phase.
  Inheritance itself is the healthiest tier on both worlds.

### 2.2 The convicted chain (suspect i, refined): the handoff births
### own transforms that are worse than what they replace, and the
### sculpting rule cannot repair them

Deficit decomposition on the matched rows of the late half:

- ow: total treated-vs-twin gap 339 rows; 69% carried by
  OWN-provenance rows (own 0.9528 vs twin 0.9556 on n=84,202
  matched; discordant sign test twin-better +1393 / treated-better
  -1159, p=0.0000), 34% inherited (+437/-323, p=0.0000, rate gap
  0.9861 vs 0.9883), fallback negative (treated ahead).
- gc: treated is AHEAD overall on matched rows late (-1,124 total;
  inherited BEATS the twin 0.980 vs 0.966 on 82k rows, sign test
  +911 twin / -2053 treated: treated significantly better) -- but
  the OWN-provenance rows lose (0.881 vs 0.914 on 12,279 rows;
  twin-better +892/-491, p=0.0000), and those rows concentrate
  exactly on the moving channels K25 scores (tint 0.953 vs 0.984,
  speed 0.778 vs 0.819, hue 0.869 vs 0.899), which is why the
  per-case veteran curves cross while the aggregate does not.

Channel-controlled driving quantities (same rows, same channels):

- ow colors/size/texture: treated-own mean |obs-pred| EQUALS the
  twin's (0.0228 vs 0.0229 on color_b) but the emitted predictive
  scale is ~26% TIGHTER (0.0291 vs 0.0394) -- identical knowledge,
  overconfident calibration, ~1% tail failures vs the twin's ~0.1%.
- gc tint: treated-own error is 2.1x the twin's (0.0517 vs 0.0242)
  at similar scale -- the own transform's MEAN is off and stays off.
- Override births: gc 6,649 / ow 688, founded at evidence_n p50 = 11
  (p10 = 2-3); retirement (the post-birth W_over < -eta clock)
  catches only 6.6% / 1.5% of them. Own-provenance success on
  override-born (concept, channel) pairs after the birth: ow 0.952
  (vs 0.972 before); the inherited rows it displaced ran 0.979-0.983.

MECHANISM ATTRIBUTION (tex-ruled, so documented, not changed):

1. AMD 4.1 makes the own override win emission automatically (L1
   before L4) from the moment it exists -- there is no quality
   comparison against the inherited holder at emission.
2. tex sec:sculpting rules the NG update on the "n-th CONSISTENT
   observation" -- confirmed outcomes update the value distribution;
   failures only debit presence. A transform founded over-tight (the
   override's floored sequential replay over the child's <= 64
   retained records, evidence_n p50 = 11) confirms only outcomes near
   its own prediction, and every outcome that would re-widen or
   re-center it is excluded from the update BY RULE. The flat twin's
   transforms, founded broad at first encounter, converge before this
   selection bites; the override-born transform starts mature-tight
   from a small biased sample and cannot escape.
3. The same loop shields it from retirement: at 0.86-0.95 confirm
   rates, W_over stays above -eta, so the 4.4 retirement clock fires
   on only 1.5-6.6% of births.

So the head start becomes a handicap through the HANDOFF: inherited
(good, calibrated) -> override birth at ~11 events -> own transform
asserted unconditionally -> confirmed-only sculpting freezes its
defects -> retirement never fires. Every link is ruled behavior (AMD
4.1, sec:sculpting, AMD 4.4); the composition is the defect.

### 2.3 Author surface (theory questions, with the numbers above)

1. Should the override-born own transform have to BEAT the inherited
   holder prequentially before L1 asserts it (an AMD 4.1/4.4
   reading), rather than winning by existence? The ow numbers say the
   displaced inherited tier was 2-3 points better for thousands of
   rows.
2. Should override founding inherit the holder's predictive WIDTH
   (calibration) while taking the child's mean -- the ow deficit is
   pure width; the replay's floored variance from <= 64 records is
   measurably over-tight (scale ratio 0.74 of twin's).
3. Is confirmed-only NG sculpting (sec:sculpting "consistent
   observation") intended to bind even the failure outcomes of the
   asserting transform itself? The confirmation-bias freeze follows
   directly; a failure-inclusive update (or a failure-driven width
   re-open) would let mis-founded overrides self-correct.
4. gc-specific: own-transform error 2x at similar scale suggests the
   record-store replay basis fragments across the acquisition churn
   (Q-3 family) -- resolvable only after the flood ruling.

Track 3(b) bar disposition: the mechanism branch is taken -- the
corruption chain is identified, quantified, and every link is ruled by
the tex or the frozen AMD readings, so no code change is lawful this
round. The n=1 win itself remains real and provenance-honest on ow
(inherited n=1 0.989); what inverts late is the handoff, not the
transfer.

--------------------------------------------------------------------------
## 3. Code changes and proofs (all ledgered)
--------------------------------------------------------------------------

- TRK3-FIX-1: member_dead closures now journal the real boundary tick
  (was literal 0 on 100% of the class). Event content only.
- TRK3-LOG-1: closure events carry last_event_tick + n_eff (decayed
  evidence at closure) plus the closure-time channel-state histogram
  (n_open/n_shared/n_divergent/n_dead) -- the lapsed-vs-active
  retirement split and the certification anatomy are now measurable
  on every future run.
- TRK3-FILL-1 (AUTHOR-FLAGGED, --routes f, default off, GATED after
  confirmation): challenge-death quorum at the SMD 2.8 per-channel
  grain (no-SHARED ledger, both home crossings on one certified
  channel; OPEN remainder permitted per the amendment).
- Twin proof: runs/trk3-twin-gc-t4000-s1-rabcde vs the R8 build's
  w3fix-gridcreatures-t4000-s1-rabcde -- 125,516 lines, PASS, zero
  unexplained diffs (6,950 closure lines additive-only, 764
  member_dead ticks repaired, 2,169 context lines carry the parallel
  track-2 TRK2-LOG-1 additive fields).
- Runs this round (all small, per the LEAN cap): trk3-twin-gc-4k,
  trk3-probe-gc-2k (anatomy), trk3-confirm-gc-6k x2 arms (+ the
  preserved -ftight 6k variant, byte-identical to control).
- Self-tests: shadow_monitors 36/36 (four new 5f checks), merge 0,
  kpi 17/17, hierarchy 0, edges 29/29, matching PASS, acquisition
  PASS, prediction PASS, background 21/21.
