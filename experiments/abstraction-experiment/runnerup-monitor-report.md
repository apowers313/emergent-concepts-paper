# Runner-Up Consolidation Variant -- Adversarial Judge Report (R10)

Scope: ONE question only -- does replacing the pairwise equivalence
monitor with parallel runner-up monitors of the existing ruling-#13
species, verdicts rendered by the existing three-way comparison over
their accumulated forward log-loss records, cure the commit-routing
deadlock of final-report Section 3.1 without giving anything decisive
up? Judged from artifacts: censuses recomputed independently
(tmp/judge-ru-census.py, PYTHONHASHSEED=0), driving-quantity probe
re-run (tmp/ru_probe_verdicts.py), diff-level code review of the new
paths, self-tests re-run (all pass: shadow_monitors 30/30, merge 0,
kpi 17/17, hierarchy 0, edges 29/29, matching PASS, acquisition PASS).
Default-build byte-identity re-verified (events.jsonl and truth.jsonl
byte-identical, ontology.json equal, runs/rucheck-pairwise-twin-sp2000-s1
vs runs/w3fix-supplyproven-t2000-s1-roff).

VERDICT: FAILS as the ordered replacement -- but it fails in one
identified half, and the other half is the single biggest positive
result on the Section-3.1 problem so far. The evidence half (runner-up
monitors fed by the winner's committed stream) demonstrably cures the
routing starvation: the three-level world that formed zero parents in
94,641 ticks forms a correct kind parent at tick 1,500 that survives to
8,000, and the cw/ccw destructive guard holds. The verdict half (the
three-way comparison over undecayed prequential records) is measurably
unsound: its "pool" hypothesis is structurally biased toward
"separate," so the true-duplicate world that the certificate path
merges 2/2 on both seeds regresses to 1/2 and 0/2. The bias is a
derivable property of the score, reproduced by probe, not a sampling
accident. Three in-rules corrective routes exist and are recorded; none
was tested in this round.

--------------------------------------------------------------------------
## 1. Executive summary

The proposal has two separable moves, and they earned opposite
verdicts.

MOVE 1 -- WHERE THE EVIDENCE COMES FROM (works). The old pairwise
monitor needed both concepts of a candidate pair to receive committed
observations. Matching commits every token to the single best-scoring
concept, so for a same-kind pair one member wins every commit by a
small margin and the other's evidence stream stays empty forever; the
honest starved-fire rule then defers forever (final-report 3.1: zero
parents in ~95k ticks, 58/58 fires starved at the 8k re-check). The
runner-up monitor inverts the question: instead of "are these two
equivalent?", each serious runner-up gets a monitor asking "is this
runner-up an adequate predictor of the WINNER's committed stream?" --
and the winner's stream is precisely the stream commit-routing fills.
The missing evidence direction fills automatically. Verified from
artifacts: on threetier 8k the deadlock breaks (two kind parents at
t1500, one surviving waltzer parent at 8000, seven clean duplicate
merges) while the pairwise comparator run forms nothing at all.

MOVE 2 -- HOW THE VERDICT IS RENDERED (fails). The consolidation
decision is now the existing three-way separate/pooled/parent
comparison, evaluated over the monitors' accumulated forward
log-losses: "separate" is scored by each concept's own performance on
its own stream, "pooled" by the counterpart's performance on that same
stream. Those two numbers are not symmetric competitors. A concept's
own predictive conditions on its own past (it has seen every event of
its own stream), while the counterpart's predictive conditions only on
the counterpart's stream -- so even for two concepts tracking
IDENTICAL objects, "own" beats "cross" by a permanent cold-start
transient (the counterpart starts ignorant) plus a steady self-fit
drift. Measured by probe: the gap on a true-duplicate pair grows from
~1.5 nats at the third tick to ~27 nats by tick 35 and keeps growing,
against a merge price of ~0.2 nats. Pooling can essentially never win
from a standing start. Consequence, verified by census: supplyproven,
the purpose-built duplicate world the certified path merges 2/2 on
both seeds, drops to 1/2 (seed 1; the blip pair NEVER pools) and 0/2
(seed 2; an early hoist at t3 whose children are both later evicted,
ending with no structure at all).

NET: adopt the evidence species; do not adopt the undecayed
prequential verdict as the merge decider without one of the recorded
corrections. The parsimony gain (one monitor species, one comparison
principle, no separate certificate machinery) is real but is currently
paid for with the only proven full-merge reliability the campaign has.

--------------------------------------------------------------------------
## 2. What works, with the narrative example

THE DEADLOCK BREAKS. Recomputed independently from
runs/ruvar-threetier-t8000-s1 vs runs/w3fix-threetier-t8000-s1-rabcde
(same build, pairwise default, routes abcde):

- Variant: HOIST t1500 parent 19 <- concepts 2 + 13, both truly
  waltzer-kind, different individuals -- a genuine kind-level parent.
  It survives to 8000 (child 13 evicted at t4000 after its individual
  left the world's rotation; the parent stands). A second kind parent
  (strider, t1500) forms and is correctly dissolved at t2575 when its
  evidence turns -- the reversible shape doing its job.
- Seven full merges at t2000-2500, every one same-individual
  duplicates (dome#0+dome#0, waltzer#1+waltzer#1, ...): K15-clean at
  the strictest grain I can compute (majority ground-truth object per
  concept via the commit-truth join).
- 51 pair refutations (my labeling: 33 cross-kind, 18 same-kind
  cross-individual) -- the refutation side is doing real sorting work.
- Final census: 1 parent, 0 parents joining different kinds.
- Comparator: 0 parents ever, 0 merges, 58/58 consolidation fires
  starved deferrals. Exactly the Section-3.1 exhibit.

NARRATIVE. Two waltzers rotate through attention. Under the pairwise
design, the slightly better-fitting concept wins every commit; the
other's monitor stream sits at zero; every fire defers; ninety
thousand ticks build nothing. Under the runner-up design, every time
the winner takes the commit, the loser's adequacy on that very stream
is scored -- the deadlock's own mechanism (one concept always wins)
becomes the evidence supply. Fifteen hundred ticks later the system
concludes the runner-up predicts this stream about as well as the
owner does, and builds the parent the world actually contains.

THE DESTRUCTIVE GUARD HOLDS. On the mule world (gliders split into
clockwise and counter-clockwise sub-kinds that must NOT be merged):
zero cw/ccw full merges on both seeds (recomputed; the only merges are
same-individual or same-lineage duplicates -- 2 per seed, comparator
0). The one thing the campaign must never do wrong stayed clean, on
the world built to tempt it.

SPECIES AND VERDICT REUSE ARE GENUINE (diff-level review). The
runner-up monitor is a thin wrapper holding an unmodified
monitors.IdentityMonitor -- the existing ruling-#13 species -- with
null = the rival's log-loss and the winner as the sole supplied
challenger at frozen ledger masses; alpha_s0 is the pool's own
alpha_e; refutation fires at the species' own valence-flat boundary;
each directional monitor increments the SM-7 alpha ledger; dedup is
the species' own R4 rule keyed at the encounter/bucket grain. The
performance record stores exactly the two log-losses each wealth
update already consumed -- logging, not new statistics. The verdict
function (merge.three_way_prequential) mirrors three_way_comparison
line-for-line: identical price formula, identical placement marginal,
identical self-measured dead-zones and reversible tie-break; the only
difference is the source of the per-channel numbers. Executions route
through the same executor as the certified path, with the same
residue-to-hoist and no-shared-payload guards, and a separate
hysteresis registry. I found no smuggled thresholds or tuned
constants; the one new floor (each contributing direction must span
>= 2 encounters) reuses the existing familiarity unit. The default
build is byte-identical to the R8/R9 build.

--------------------------------------------------------------------------
## 3. Issues, ranked

### 3.1 PRIORITY 1 -- The prequential "pool" hypothesis cannot win

DESCRIPTION. The three-way comparison is only as sound as its inputs.
In the certified path, "pooled" is scored by refitting one model over
the UNION of both concepts' records -- a real pooled hypothesis. In
the prequential path, "pooled" is proxied by the counterpart's forward
log-loss on the stream. That proxy is structurally handicapped: the
stream owner's score is self-fit (it conditioned on every past event
of this stream), the counterpart's is not, and the records never
decay, so the counterpart's early ignorance (~10-15 nats accrued in
the first few encounters) is carried forever and grows by a steady
~0.016-0.03 nats per event per channel. The merge price is ~0.2-0.7
nats. The comparison is therefore rigged for "separate" regardless of
the truth.

NARRATIVE EXAMPLE (probe, re-run by me). On supplyproven -- two
concepts tracking blips that are duplicates BY CONSTRUCTION -- the
blip pair's separate-minus-pool gap is 1.5 nats on the first
evaluation and 27 nats by tick 35, still growing, price 0.2. Seed 1:
the blip pair never pools in 2,000 ticks. The certificate path merged
it at tick 69. The one merge that does happen (blop, t122) sneaks
through indirectly: an early "part" verdict hoists, placement lifts
the payload, and the pair re-enters as siblings where the
override-channel basis shrinks the biased sums enough to pool. Seed 2
is worse than "no merge": the t3 hoist's children are BOTH later
evicted (t79, t110), ending with zero merges and zero standing
structure -- churn that built nothing.

NEXT STEPS. Three in-rules corrections are recorded in RU-VAR-1, none
tested: (i) decay the performance sums on the existing
effective-evidence schedule -- kills the permanent transient, bounds
the drift, and every other accumulator in the build already decays
(smallest change, most consistent with the rest of the theory);
(ii) score "pooled" as a refit pooled predictive while keeping the
prequential logging (recovers the certified path's pooled hypothesis
exactly, at some cost in "one principle" purity); (iii) reprice at
the record-route grain. Cheapest decisive probe: re-run supplyproven
2k x 2 seeds with (i); the pass condition is already defined (2/2
both seeds, blip pair pooling directly, not via the hoist detour).

### 3.2 PRIORITY 2 -- Churn without the certificate

DESCRIPTION. The accepted trade-off (no anytime equivalence
certificate; churn controlled only by hysteresis) shows up in the
artifacts as real structural churn on the noisy world. Mule seed 1:
239 dissolution-shaped fires, 24 executed dissolutions, and a
standing 29-child parent assembled by absorption that spans glider
and pulser kinds; one verdict-path cross-kind hoist (t1015,
glider+drifter) -- correctly dissolved 10 ticks later, which is the
reversible design working, but the certified path would never have
built it. Final cross-kind standing parents: 2 (s1) / 1-3 (s2,
depending on grain) vs comparator 0 / 2.

ATTRIBUTION REFINEMENT (correction to the implementer's summary, not
to the count): on seed 2 the two standing cw/ccw-joining parents
(56, 73) were built by the RECORD route, which fires in the pairwise
comparator too (the comparator's own 2 cross-kind standing parents on
s2 are record-route megaparents) -- they are not costs of the
runner-up verdict path itself. The verdict path's own cross-kind cost
on mule is one quickly-reversed hoist and one standing mixed-origin
absorber (parent 54, s1). The variant's real churn signature is
volume: 16 hoists / 24 dissolutions on s1 vs the comparator's 10 / 13,
all reversible shapes.

NEXT STEPS. Re-measure churn after the 3.1 fix (a sound pool score
should reduce wrong "part" verdicts too, since part shares the same
biased marginals); if churn persists, the dead-zone (eta) state at
encounter grain is the next suspect -- it self-measures from
evaluation-to-evaluation increments, which at this cadence are large
and noisy.

### 3.3 PRIORITY 3 -- Small bookkeeping frictions (no verdict weight)

- The threetier run logs 12 dissolution-shaped fires for the pair
  (20,14) over ticks 2306-2484 before the dissolution executes at
  t2575 -- repeated fire/defer cycles from the (unchanged, pairwise)
  dissolution monitor while the eviction-precedence guard blocks
  execution. Cosmetic at this grain; worth an event-side dedup if it
  scales.
- My refutation labeling disagrees with the implementer's by one
  (33 vs 32 cross-kind of 51) -- majority-label tie-breaking on churned
  concepts; not evidence-bearing.

--------------------------------------------------------------------------
## 4. Ledger entries for author adopt/reject

Both entries are at the end of modification-ledger.md; both were
verified against the code in this review.

- RU-VAR-1 (AUTHOR-FLAGGED): the variant itself -- flag, species
  wiring, verdict path, executor routing, plus the honestly-surfaced
  measured caveat (the sep-bias of 3.1 above) and the three untried
  corrective routes. ADOPT/REJECT DECISION SHAPE: the entry as written
  bundles both halves. My recommendation is a split decision: adopt
  the runner-up evidence species (nomination, both-direction
  monitors, refutation sweep) as the answer to the Section-3.1
  ruling request ("is runner-up observation admissible monitor
  evidence?" -- this experiment says it should be), and gate adoption
  of the prequential verdict on a corrective route from 3.1 passing
  the supplyproven bar.
- RU-FILL-1: seven smallest-reasonable readings (concept-tier scope,
  both directions, dedup grain, refutation basis, undecayed
  retention, execution guards, observability). All verified as
  implemented. Reading (e) -- UNDECAYED retention -- is the load-
  bearing one: it is the direct cause of the permanent cold-start
  transient in 3.1, and its alternative (decay on the existing
  schedule) is the cheapest fix. The other six are unobjectionable
  reuse.

No code was changed in this judging round; no new ledger entries were
required.

--------------------------------------------------------------------------
## 5. Honest comparison vs the pairwise-certificate design

MECHANISM COUNT. The claim "fewer mechanisms" is genuine at the
species level: one monitor species (ruling-#13 identity monitors,
already required for concept identity) instead of two (identity +
pairwise equivalence), and one comparison principle (the three-way,
already required for the record route) instead of two (three-way +
interval-null certificates). The pairwise species is NOT eliminated
from the build -- the dissolution route and the context tier still
use it (declared scope, RU-FILL-1a) -- so the parsimony today is "one
fewer species on the concept-tier peer path," full parsimony only if
those remaining uses are later converted.

GUARANTEES TRADED AWAY. The certificate path carries an anytime-valid
per-channel error bound: when it says SHARED on every channel, the
false-merge probability is budgeted by alpha, and the R9 audit proved
the resulting merges correct 6/6 with zero one-sided evidence. The
prequential path has the species' alpha discipline on REFUTATION only;
the merge decision itself is an argmax over score sums with
hysteresis -- no error budget, and (currently) a known bias. The trade
was accepted by the author for this test; the measurement says the
bias, not the missing certificate per se, is what bites.

MEASURED OUTCOMES, side by side (all recomputed):

  threetier 8k   pairwise: 0 parents, 0 merges, 58/58 fires starved
                 runnerup: 1 surviving kind parent (correct), 7 clean
                           duplicate merges, 0 cross-kind parents
  mule 4k x2     pairwise: 0 cw/ccw merges; 0/2 cross-kind standing
                           parents (record-route)
                 runnerup: 0 cw/ccw merges (guard holds); more churn;
                           2/1-3 cross-kind standing parents
  supplyproven   pairwise: 2/2 certified merges, both seeds (t37-119)
                 runnerup: 1/2 and 0/2; blocked by a structural
                           score bias, quantified and reproduced

WHAT THIS VALIDATES. Bid-defined placement DOES fill the missing
evidence direction -- the central mechanism claim of the proposal is
confirmed on the world built to starve it. What it does not yet
validate is the verdict layer: the existing three-way principle is
sound, but it must be fed a fair pooled hypothesis, and undecayed
one-directional forward log-losses are not one.

--------------------------------------------------------------------------
## 6. FINAL VERDICT (R12 micro-round, 2026-08-05): SPLIT STANDS
## [SUPERSEDED IN PART by Section 7: route (ii) was subsequently run
## and PASSES the supplyproven bar; the threetier formation evidence
## is withdrawn as oracle-invalid]

This section closes the experiment. It judges the one thing R11 left
open: the judge's named cheapest decisive probe -- re-run the variant
with corrective route (i), the DECAY READING, and see whether the
supplyproven bar (2/2 full merges on both seeds, blip pair pooling
directly, not via the hoist detour) is met. It was run; it was not
met; the R11 split decision is confirmed as the final ruling.

WHAT THE DECAY READING IS. RU-FILL-1(e) AS AMENDED (modification-
ledger.md): the runner-up monitors' prequential performance records
-- per-channel [count, sum rival log-loss, sum owner log-loss] -- no
longer accumulate forever. They contract by the existing RHO_RET
factor on the existing attendance-clock steps, in the same decay_all
loop that already contracts the monitor's own n_eff
(shadow_monitors.py, RU loop; no new constant, no new clock). Counts
and both sums contract together, so per-channel prequential MEANS
are preserved. Verified in code this round; self-tests re-run and
all pass, including the two new (5c) checks (decay factor identical
to n_eff's; means preserved): shadow_monitors 32/32, merge 0,
kpi 17/17, hierarchy 0, edges 29/29, matching PASS, acquisition
PASS. The change lives inside the ru_monitors loop, which is empty
under the default --consolidation pairwise, so the default build is
untouched.

WHY IT WAS NEEDED. This is the THIRD appearance of the same disease
-- an evidence accumulator that never decays, in a build whose
theory decays every other accumulator on the effective-evidence
schedule. First: the prior campaign's R4-F1-5 finding (counts must
be read as decayed effective evidence -- cited in MOD-2). Second:
the undecayed lazy-differencing E1(i) background form, which forced
the FILL-23 descent-bound deviation from AMD 9.1's constants
(gate-r5 finding 3.3). Third: RU-FILL-1(e)'s original literal
"sums + counts" retention, whose permanent ~10-15 nat cold-start
carry was measured in Section 3.1 above as the direct cause of the
supplyproven 2/2 -> 1/2, 0/2 regression.

RUN DISPOSITION, HONESTLY. The monitor's probe report ("census all
four run dirs when threetier completes") describes a state that
never arrived: only THREE rudecay run dirs exist. supplyproven s1/s2
completed at 2000 ticks; the mule run was interrupted by signal 15
at tick 3871 of 4000 with a clean ontology dump (usable for the
guard census); the queued threetier 8k run was NEVER LAUNCHED. The
ledger amendment's threetier confirmation bar is therefore UNRUN,
not passed. No process was still running at judging time.

CENSUSES, RECOMPUTED FROM ARTIFACTS (tmp/judge-ru-census.py,
PYTHONHASHSEED=0; not the implementer's script):

  supplyproven s1 (rudecay-supplyproven-t2000-s1): 1/2. The blop
    pair still merges only via the SAME hoist detour (hoist t9,
    merge t121, dissolution t142 -- vs t9/t122/t162 undecayed); the
    blip pair (concepts 1,3) gets ZERO consolidation fires in 2000
    ticks; its record-route merge_test defers every tick on
    pair_evidence_floor. Final standing parents 0.
  supplyproven s2 (rudecay-supplyproven-t2000-s2): 0/2. Fire-for-
    fire identical to the undecayed run: one hoist at t3, both
    children evicted (t79, t110), zero merges, zero structure.
  mule s1 (rudecay-mule-t4000-s1, censused at the t3871 dump):
    GUARD HOLDS -- zero glider merges of any kind, hence zero
    cw/ccw sub-kind merges; the only 2 merges are pulser duplicates
    (K15-clean). 10 standing parents, 3 with cross-kind children
    (megaparent 23 spans glider+pulser) -- the same record-route-
    dominated churn class as R11 Section 3.2, not a regression
    attributable to the decay change.

Against the ledger amendment's own three confirmation bars: mule
guard PASSED; supplyproven 2/2 FAILED (1/2 and 0/2, unchanged);
threetier UNRUN. The named probe's pass condition is decisively
missed.

WHY DECAY WAS NOT ENOUGH (mechanism, re-measured this round,
tmp/ru_gap_trend.py on the decayed build). The decay DOES what it
claims: the blip pair's separate-minus-pool gap no longer grows
without bound (undecayed: 27+ nats by tick 35, still growing;
decayed: bounded, oscillating ~8-34 nats over 1500 ticks, sometimes
falling to ~8). The cold-start carry is cured. But the sep-bias had
TWO layers, and decay cures only the retention layer. The steady-
state layer remains: within any retention window, the stream
owner's predictive conditions on its own past while the
counterpart's does not, so the windowed sums still favor "separate"
by ~8-34 nats against a ~0.7 nat merge price -- one to two orders
of magnitude. No retention schedule can close a PER-EVENT
asymmetry; that requires a fair pooled hypothesis. Corrective route
(i) is therefore now MEASURED INSUFFICIENT; routes (ii) (score
"pooled" as a refit pooled predictive over both streams) and (iii)
(reprice at the record-route grain) are the remaining candidates,
with (ii) the cheapest decisive next probe on the same
supplyproven 2k x 2 bar.

RULING ON THE COMPLETE EXPERIMENT: SPLIT STANDS.
- WORKS is rejected: the decay reading fails the named bar, so the
  verdict half is still not a sound merge decider.
- FAILS is rejected: nothing in this round touches the evidence
  half. Its validation (threetier deadlock broken, waltzer kind
  parent surviving to 8k, comparator 0 parents / 58/58 starved)
  rests on the R10/R11 artifacts, and the decay change reaches only
  the verdict layer's records; the destructive cw/ccw guard was
  re-verified holding on the decayed mule run.

ADOPT / REJECT ASKS FOR THE AUTHOR (final):
1. ADOPT the runner-up evidence species (RU-VAR-1, evidence half:
   nomination, both-direction ruling-#13 monitors on the winner's
   committed stream, refutation sweep). It is the answer to the
   Section-3.1 routing-starvation ruling request.
2. ADOPT the decay reading RU-FILL-1(e) AS AMENDED -- as hygiene,
   not as an unlock. It fixes a real defect (the third undecayed-
   evidence appearance), preserves means, is self-tested, and
   cannot reach the default build; but its ledgered confirmation
   bars must be read as 1 passed / 1 failed / 1 unrun.
3. KEEP the certificate path as the merge decider (its supplyproven
   2/2 reliability is intact and was never matched). The
   prequential three-way verdict stays GATED behind a corrective
   route passing the supplyproven bar; route (i) is eliminated by
   measurement, route (ii) is the recommended next probe.

--------------------------------------------------------------------------
Evidence index: runs/ruvar-* (variant), runs/w3fix-*-rabcde and
runs/w3fix-supplyproven-t2000-s1-roff (comparators),
runs/rucheck-pairwise-twin-sp2000-s1 (byte-identity twin),
runs/rudecay-supplyproven-t2000-s{1,2} and runs/rudecay-mule-t4000-s1
(R12 decay-reading probe runs; mule dumped clean at t3871, threetier
never launched), tmp/judge-ru-census.py (this report's independent
census, re-run on the rudecay dirs), tmp/ru_probe_verdicts.py
(driving-quantity probe), tmp/ru_gap_trend.py (decayed-gap trend,
re-run for Section 6), tmp/ruvar-census.py and tmp/ru_decay_probe.py
(implementer's scripts, not relied on), modification-ledger.md
RU-VAR-1 / RU-FILL-1 (e AMENDED), registry.md R10/R11/R12.

--------------------------------------------------------------------------
## 7. R14 CLOSEOUT (2026-08-05): route (ii) run -- FINAL VERDICT
## AMENDED
--------------------------------------------------------------------------

Section 6's named next probe was run: RU-FILL-2 (ledger,
AUTHOR-FLAGGED) implements corrective route (ii) -- the pooled AND
separate hypotheses of the prequential three-way are both REFIT from
the pair's recorded outcomes via ml_record_channel (the certified
path's own conjugate forms), so every leg conditions on its own past
and the R11/R12 self-fit asymmetry cannot arise by construction. The
monitors' decayed prequential records remain the ripeness gate and
refutation basis. Flag-scoped; the default pairwise build is
unreachable. Self-tests all pass; all numbers below recomputed by the
judge from artifacts (tmp/judge-ru-census.py plus pre-merge commit
splits; PYTHONHASHSEED=0).

THE NAMED BAR IS PASSED. runs/rurefit-supplyproven-t2000-s{1,2}: 2/2
certified-equivalent full merges on BOTH seeds, at t3, by DIRECT pool
verdict -- no hoist detour, zero starved fires, zero challenge
deaths, and the SAME concept pairs (1,3)/(2,4) the certificate
comparator merges at t69-98. This is the first time any prequential-
verdict build has matched the certificate path's supplyproven record,
and it is the exact gate condition Sections 3.1 and 6 set for
un-gating the verdict half. Route (ii) is MEASURED SUFFICIENT where
route (i) decay was measured insufficient.

THE THREETIER VALIDATION IS WITHDRAWN (judge's finding against his
own R11 confirmation). runs/rurefit-threetier-t8000-s1 forms NO
parent at 8,000 ticks (two same-individual transient hoists dissolve
by t3263) -- the R10/R12 "waltzer parent still forms" bar is missed
as written. But the bar itself does not survive the oracle: the
R10/R11 "waltzer kind parent" (concepts 2+13) sits over the pair
(waltzer#0, waltzer#2), and pair_oracle.json marks waltzer#2 as the
SAME OBJECT -- the t1501 scheduled re-encounter with lineage_root
waltzer#0 (the same duplicates.jsonl supply the certificate path
merges on other worlds). R10-R12 read that pair at the kind grain
and celebrated a parent over it; the refit instead FULL-MERGES it
directly at t1500, which is the oracle-correct resolution. The
refit's threetier record is 8/8 sanctioned merges, 0 false, 0
starved (comparator: 0 merges, 58/58 starved), 0 spurious parents.
The genuine kind pairs (e.g. waltzer#0 vs waltzer#1, divergent
above band on size) correctly refuse to merge -- and form nothing,
on this route as on every other. The species' "formation deadlock
breaks" claim is therefore WITHDRAWN: what broke was duplicate-
supply consumption misread as kind abstraction.

MULE GUARD, RE-HELD WITH COSTS. runs/rurefit-mule-t4000-s1
(interrupted by signal 15 at t3669, clean dump): zero cw/ccw
sub-kind merges (3 merges, all same-individual, K15-clean). Costs on
the covered span: 110 challenge deaths (comparator 3; undecayed
variant 176) and ONE standing cross-kind absorber parent (38
children spanning three kinds) -- the record-route present-class of
Section 3.2, consolidated here into a single larger absorber
(dissolution churn fell 239 -> 29).

FINAL VERDICT, AMENDED. The R12 split inverts its halves:
- The VERDICT half is now SOUND ON ITS NAMED BAR: the refit form is
  the correct prequential merge decider if this species is ever
  adopted. Route (i) decay stays adopted as hygiene beneath it.
- The EVIDENCE half's adoption case NARROWS: it rests on routing-
  starvation relief (evidence flows; 0 starved vs 58/58) and the
  held destructive guard -- NOT on hierarchy formation. No build,
  on any route, has formed a genuine two-individual kind parent;
  formation is wholly owned by the commit-routing ruling (registry
  author queue 1/9).

ARCHITECTURE RECOMMENDATION (unchanged in its default, re-based in
its reasons): KEEP the certificate path as the default merge decider
-- not because the prequential verdict is unsound (it no longer is,
on the measured bar), but because the runner-up package still buys
no formation, costs measurable cross-kind absorber structure on
mule, and remains a flag-scoped author surface (RU-VAR-1). IF the
author adopts the runner-up species to answer Section 3.1, adopt it
WITH RU-FILL-2; the pre-refit prequential verdict should never be
enabled. The threetier and mule bars should be re-run to completion
under any adoption decision (mule was interrupted at t3669; the
threetier verdict here is one seed).

Bars, honestly: supplyproven PASSED 2/2 both seeds; mule guard
PASSED on the covered span (interrupted t3669/4000); threetier
MISSED-AS-WRITTEN and the bar itself ruled ORACLE-INVALID (the
corrected reading -- direct merge of the same-object pair --
PASSED). Evidence index additions: runs/rurefit-*, ledger RU-FILL-2
(AMENDED R14), registry.md R14.
