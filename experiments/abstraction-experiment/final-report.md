# Abstraction and Shadow-Monitor Campaign -- Final Report

2026-08-05. Written for the author. This document is self-contained:
every term is defined where it first appears, and no other document is
needed to understand or act on it. Everything asserted here traces to
the campaign's retained run artifacts and adversarial audits; numbers
are quoted only where they carry a decision.

The campaign's commission: implement the abstraction mechanism (parents
hoisted above similar concepts, children inheriting the parent's
features, transforms, and relationships and overriding where they
diverge) and the shadow-monitor mechanism (always-on paired sequential
tests that watch whether two structures predict interchangeably, and
certify merges, splits, and dissolutions) faithfully against the theory
as written, integrate them with the base matching/acquisition/prediction
theory, and prove or disprove them on long simulated-world runs --
with every deviation or gap-filling recorded in a ledger for the
author's adopt/reject decision. That ledger appears in full in
Section 4.

--------------------------------------------------------------------------
## 1. Executive summary
--------------------------------------------------------------------------

WHAT WAS TESTED. A complete implementation of the theory -- concepts,
contexts, probabilistic edges, matching, acquisition, sculpting (the
per-observation refinement of a concept's transforms as its
predictions confirm or fail), prediction, plus the new abstraction
tier (hoist / inherit / override /
devolve / adopt / evict) and the new shadow-monitor layer (pair
monitors accumulating per-channel betting evidence toward SHARED /
DIVERGENT certificates; consolidation shapes full-merge / hoist /
dissolve decided from certified ledgers) -- run in five simulated
worlds at horizons from 800 to roughly 95,000 ticks, judged by an
adversarially pre-registered success charter, over three experiment
waves with remediation rounds between them.

THE HEADLINE POSITIVE. The consolidation instrument works as designed.
When a world actually delivers the evidence the mechanism's own clock
demands -- enough deduplicated observations of each channel on each of
the two streams -- the machinery nominates the duplicate pair,
certifies channel by channel, and executes the certified full merge,
with the evidence cost landing almost exactly on the theory's predicted
~27-event clock, and with zero false merges. Crucially, the ORIGINAL
mechanism as written does this, without any of the campaign's candidate
fixes enabled. Two full waves of zero merges turned out to be caused by
(a) no world supplying enough duplicate evidence at the monitor's
deduplicated grain, and (b) one genuine implementation defect (events
from the context tier leaking into concept-tier monitors and silently
blocking them). The theory's sharpest falsification candidate --
"the certified full merge is unreachable on real evidence" -- is
closed in the theory's favor.

THE OTHER MEASURED WINS. The sub-kind merge guard never fired falsely:
across every run of every wave, zero genuinely-distinct pairs were
destructively merged. The exactly-once inheritance discipline (every
observation lives at exactly one node) holds perfectly at the longest
horizons run (~95,000 ticks); every earlier apparent violation was an
audit-side enumeration gap, not a mechanism violation. Inherited
transforms are real and predictive: on worlds where hierarchy exists,
a third to a half of all prediction emissions are inherited from
parents, and the inherited tier beats an appearance-clustering
baseline. First-encounter transfer -- a brand-new individual of a
familiar kind predicted well at first sight -- was measured directly.
The context tier's matching face works: contexts associate with the
true generative regimes and recover deposed predecessors. The cost
machinery (subtree descent bound, incremental journal, in-run wall
cap) moved throughput ~3-5x with provably identical decisions.

THE HEADLINE NEGATIVE. Honest hierarchy never forms. The world built
around a true three-level kind hierarchy produced ZERO parents in
~95,000 ticks -- not because certificates fail (after the cure round
they flow in volume), but because of COMMIT-ROUTING STARVATION:
matching always commits the token to the argmax winner, the runner-up
of a same-kind pair never receives committed observations, so one
monitor stream stays empty and the theory's cap on one-sided evidence
defers the consolidation forever. This is now the single gate between
"merges are reachable" and "hierarchy forms on rich worlds", and it
turns on one author reading (Section 3.1). Meanwhile the permissive
record-comparison route DOES form parents -- and they are wrong
(Section 3.5). Two further systemic issues are open: context
acquisition births ~12x faster than the world changes situations
(Section 3.2), and the verdict layer mostly closes by attrition rather
than by verdicts, with dissolution over-firing (Section 3.3).

WHAT ONLY THE AUTHOR CAN DECIDE. Ten decisions gate the next step;
each is argued in place and gathered in Section 4.9:
1. The starved-fire reading: does the one-sided-evidence cap PERMIT
   deferral (implemented) or REQUIRE a reversible hoist? And, deeper:
   should consolidation evidence be fed only by committed matches, when
   commit-routing structurally starves the runner-up? (Section 3.1)
2. A familiarity floor at certificate terminalization -- may a channel
   certify two structures distinct while one stream has fewer than two
   events? (outcome-critical; measured 2,690 one-sided distinctness
   certificates in one run, some with an empty stream)
3. The monitor's deduplication grain -- does a revisited outcome
   bucket count again after the outcome has changed?
4. Whether the sensory endowment may declare which feature channels are
   regime-modulated (enables like-for-like comparison of features
   across regime phases), plus the two declared conditioning gaps:
   feature channels and the context tier are compared unconditioned on
   regime, so phase-split duplicates there can only hoist, never fully
   merge.
5. Whether reversible-route parent CREATION should require the same
   certificates as destructive edits (the formation narrowing of
   Section 3.5).
6. Adopt/reject for the tracked modifications: attendance
   apportionment at hoist, the staged encounter-arbitration
   narrowings, the birth-fire arbitration shortcut, cost repairs, and
   the in-run wall cap.
7. The analysis-side lawful-state list for the exactly-once audit, and
   two alias-vocabulary additions it rests on.
8. Whether "UNOBSERVED" becomes a sixth verdict for truncated
   length-conditioned clauses.
9. Whether the acquisition trigger needs an incumbent-protection floor
   at the context tier (the flood of Section 3.2).
10. The tier filter that stops context-tier events leaking into
   concept-tier monitors -- a defect repair with no reading content;
   recommend adopt (Section 2.4).

BOTTOM LINE. The evidence-and-certificate layer is vindicated where it
was most at risk; the guard rails (no false merges, exactly-once) are
clean at scale; inheritance carries real predictive content. What
failed is not the instruments but the SUPPLY CHAINS INTO THEM: which
observations reach the monitors (commit routing), what triggers
acquisition (context flood), and how monitor lifecycles end (attrition
before verdict). Those three, plus the veteran-regime regression in
transfer, are the whole of the remaining work, and the first of them
is one author ruling away from testable.

CLOSEOUT UPDATE (2026-08-05, rounds R10-R14; details in Section 6 and
in the amended Sections 3.2-3.4). After this report was first written,
five author-capped closeout rounds ran. Their net effect on the
summary above: (a) the ATTRITION half of Section 3.3 is now fully
attributed (routing starvation + an uncrossable pooled quorum + decay
as designed + one fixed tick-stamp bug) and the dissolution-over-fire
half remains the open piece; (b) the transfer crossover of Section 3.4
is attributed to the inherited-to-own HANDOFF, a composition of three
individually-ruled behaviors -- a mechanism verdict with three pacing
questions for the theory text; (c) the context flood of Section 3.2 is
attributed to a cold-start displacement chain, and the in-theory
incumbent floor, built and measured, halves the flood but trips the
named over-suppression control -- so the trigger ruling is now the
only blocker; (d) the runner-up evidence species (the Section 3.1
candidate) gained a sound prequential verdict form (the refit passes
the merge-reliability bar the certificate path set) but LOST its
formation evidence: the celebrated threetier kind parent turns out to
sit over a same-object re-encounter pair the oracle says should
simply merge -- and the refit merges it. NO route, on any build, has
yet formed a genuine two-individual kind parent: Section 3.1's
commit-routing ruling owns hierarchy formation outright. Every
closeout change is flag-scoped or event-content-only; the default
build's decisions are untouched. The author-decision queue now holds
twelve items (registry.md); the three added by closeout are the
challenge-death quorum grain, the handoff pacing, and the context
incumbent floor.

--------------------------------------------------------------------------
## 2. What works, and why
--------------------------------------------------------------------------

### 2.1 First-encounter prediction transfer through inherited transforms

THE CLAIM TESTED: a first-encounter member of a familiar kind should
predict well immediately, because prediction looks up transforms at the
child, then the parent, and so on -- the core payoff of the vision
("a new dog becomes New Dog under Dogs, inheriting dog defaults").

WHAT WAS MEASURED. Once the prediction-side inheritance rung was
actually wired (it was missing in wave 1 -- see Section 4.6), inherited
predictions became real and abundant: on the rotation world (objects
cycling through attention, no regimes) 33.7 percent of all channel
emissions were inherited from ancestors, rising over the run; on the
resampling world (individuals constantly replaced by fresh ones of the
same kinds) 34.8 percent, reaching 59 percent late. And the inherited
tier carries genuine predictive content: scored head-to-head on
identical rows, inherited-tier predictions beat an online
appearance-clustering baseline on three worlds (on the rotation world
by +5,858 wins to -1,330 losses). The "decorative hierarchy" scenario
-- structure that exists but predicts nothing -- is refuted in those
runs.

NARRATIVE EXAMPLE. In the regime world (creatures under a day/night
light cycle), 349 of the 576 individuals that first appeared after tick
200 were respawned members of familiar kinds. Each of them emitted
inherited-provenance predictions ON ITS FIRST TICK, with the ancestor
holder identified -- the newborn literally borrowed its kind's
transforms before it had any evidence of its own. That is the vision's
sentence made measurable.

WHY IT WORKS: the inheritance walk (nearest ancestor holding the
transform type wins; child overrides fire first) is exactly the
consultation order the theory states, and once every emitted channel
carries a provenance tag, a counterfactual test (exclude inherited
rows and see whether the advantage survives) can separate genuine
inheritance from matching-side effects. Caveat: the transfer HEADLINE
-- a statistically clean n=1 advantage that persists -- is not yet won,
for reasons owned by other issues (the veteran-regime regression of
Section 3.4 and the wrong structure of Section 3.5).

### 2.2 The sub-kind merge guard: never one false merge

THE CLAIM TESTED: pairs that are genuinely distinct -- separated by
more than the predictive band (the self-measured fluctuation scale that
anchors "differences too small for the theory's own predictions to
distinguish") -- must never be destructively merged.

WHAT WAS MEASURED: across every scored run of every wave -- tens of
thousands of nominated pairs, every world, every seed, every horizon --
ZERO above-band destructive merges. (One instrumentation note: wave 1
ran before the ground-truth pair oracle existed, so its half of the
record is the stronger unclassified fact -- zero destructive merges of
ANY kind occurred; per-class above-band accounting exists from wave 2
on.) When the purpose-built
duplicate-supply world finally produced organic full merges
(Section 2.4), all six were within-kind duplicate pairs; pairs of
different kinds, whose channel means sit 20-30 noise units apart, never
merged.

NARRATIVE EXAMPLE. The three-level world contains a deliberately
dangerous pair: two sibling kinds under a true super-kind that look
similar on most channels and differ above-band on two. Across two
waves and every horizon, that guard pair was nominated, monitored, and
never merged -- the pair stayed apart, exactly the discrimination the
band construction promises. (The expected route -- its differing
channels certified DIVERGENT -- is consistent with the certificate
stream, but no audit isolated that pair's certificates; the directly
evidenced fact is that it never merged.)

WHY IT WORKS: distinctness is certified per channel by an accumulating
betting process whose boundary is a declared error rate, and the band
is anchored to the structures' own predictive spread -- so a real
above-band difference reliably accumulates wealth, while the merge
side additionally requires EVERY exercised channel certified SHARED.
The guard's strictness is also the cost paid in Section 3.1: the same
all-channels requirement that makes false merges vanishingly rare makes
merges starve when any channel's evidence stream dries up.

### 2.3 Exactly-once inheritance discipline at long horizons

THE CLAIM TESTED: hoisted structure lives exactly once -- a channel
hoisted to a parent is removed from the children; no observation is
counted at two nodes; every multi-holder configuration traces to a
sanctioned origin (override at birth, devolve to designated carriers,
and the like).

WHAT WAS MEASURED: at the campaign's longest horizons -- ~95,000 and
60,000 ticks on the three-level world, 16,000 on the regime world --
the audit found ZERO unlawful multi-holder states on all eight scored
runs of the final full wave. Wave 1 had shown apparent violations
GROWING with run length (9 in one run, 27 in another), which per-event
forensics traced entirely to two gaps in the AUDIT's enumeration of
lawful origins, not to the mechanism: (a) when a dissolution cascade
leaves a parent with one child, the parent devolves onto that child
and becomes an alias of it -- a lawful transfer that emitted no event,
so the audit saw an unexplained holder; (b) a re-hoist founding the
parent's own edge was journaled but not in the audit's sanctioned
list. With both origins enumerated (and the devolve now logged on the
dissolution event), every flagged state re-audits lawful, and the
discipline holds at scale.

NARRATIVE EXAMPLE. One run's worst offender was a parent born at tick
55,680 that appeared to hold seven channels with no origin. The event
stream showed each channel individually hoisted up to it over the next
700 ticks -- each hoist journaled, each child's copy removed. The
"violation" was the auditor not counting a lawful origin; the
mechanism had done exactly what the re-hoisting rule prescribes.

WHY IT WORKS: every structural edit runs through journaled
transactions with exact inverses, and the guard added during
integration (a channel held by a live child is neither re-sculpted at
the kind nor food for escape acquisition) closes the one
double-counting loop integration testing found.

### 2.4 Certified full-merge reachability -- and the supply insight

THE CLAIM TESTED: the certified all-SHARED full merge -- two concepts
whose every exercised channel is certified predictively interchangeable
collapse into one -- is reachable on finite true-duplicate evidence.
After two waves with zero organic full merges anywhere, this claim was
formally one round from being declared disproven as written.

WHAT WAS MEASURED. A small world was built whose supply is provable at
design time: six static objects of two kinds, attention rotating so
each object is re-encountered on a fixed 48-tick cycle, with per-channel
offsets deliberately inside the band (true duplicates) and kind
differences far outside it. On that world the mechanism merged 2 of 2
true-duplicate pairs on both seeds. The control coverage, stated
exactly: the control with the cure-round fixes DISABLED ran on seed 1
and merged 2 of 2; the previous wave's unfixed build merged 2 of 2 on
seed 1 and 1 of 2 on seed 2, the blocked pair being the tier-leak
defect described below, which merges immediately once the leak is
fixed. So the merges are the ORIGINAL mechanism's, not the fixes' --
with that one measured, explained exception. At each
fire, all three exercised channels were certified SHARED, the
per-stream event counts at certification (27-43) bracketed the
theory's predicted ~27-event clock, and no cross-kind pair merged.
The wealth boundary was earned, not shortcut.

THE SUPPLY INSIGHT -- why two waves measured zero. The monitor
deliberately deduplicates: within one encounter, an unchanged outcome
in the same bucket scores once, so agreement cannot ratchet by
sitting still. That honesty means the merge clock runs on
RE-ENCOUNTERS, not on ticks: a world must bring the same pair back
again and again, with both members committed, for ~27 distinct
observations per channel PER STREAM. No prior world provably did that
inside a feasible run -- rich worlds have long absences, phase-split
encounters, and (Section 3.1) argmax routing that starves one stream.
On top of that sat one true defect: concept and context node ids
collide numerically, and monitor scoring had no tier filter, so
context-tier events leaked into concept-tier pair monitors as
permanently-open foreign channels -- and an open channel silently
defers the merge forever. One blocked pair, fully SHARED on all real
channels by tick 37, sat deferred for 4,000 ticks because of four
leaked foreign channels; with the tier filter it merges at tick 37.

NARRATIVE EXAMPLE. Two look-alike statics of the same kind, offset
well inside the band. Attention returns to them every 48 ticks; both
get committed; their pair monitor accrues one deduplicated event per
channel per visit. At tick 69 (seed 1) the third and last channel's
SHARED certificate terminalizes -- 37 events on the leaner stream at
that fire, inside the 27-43 bracket around the derived ~27-event
clock -- the consolidation fires with shape full-merge, the smaller
ledger folds into the larger, and the retired node becomes an alias.
The theory's sentence "merge what your predictions cannot distinguish"
executed end to end on an organic, noisy stream.

WHAT THIS MEANS: the certificates, the band, the clock, and the
shape rule all behave as written ONCE FED. Zero-merge results on rich
worlds are statements about feeding (supply at the monitor's grain,
commit routing) -- which is where all remaining effort should go.

### 2.5 The context tier's matching face

THE CLAIM TESTED: contexts -- the situation-level tier -- should match
the true generative regime, hold their identity against monopoly by a
single context, and recover deposed predecessors after structural
change.

WHAT WAS MEASURED (on the regime world, both seeds): committed
contexts associate with the true day/night regime classes
significantly above a block-permutation null. This is a BASE-learner
strength, not a differential win: the flat twin (an otherwise
identical run with the abstraction and shadow-monitor tiers disabled,
the campaign's baseline learner) passes the same association clause,
and the abstraction build preserves it intact. Own-context recall
beats chance while the
monopoly guard holds (no single context swallowing the stream). After
context-level hoists, deposed predecessor contexts were re-elected 62
of 162 times -- structure revision did not orphan the old
interpretation. Context-conditioned prediction also produced its
first clean win: on the hardened three-level world, conditioning
prediction on the committed context beat the flat twin +843/-340.

WHY IT MATTERS: these positives come from the SAME runs whose
acquisition face floods (Section 3.2) -- which localizes the context
tier's problem precisely. Matching, association, and re-election work;
the birth trigger is what misbehaves.

### 2.6 Cost machinery

THE CLAIM TESTED (engineering, not theory -- the theory makes no
throughput promise): the cost-control constructions in the design are
implementable without changing decisions.

WHAT WAS MEASURED: (a) the bound-and-verify descent for matching (skip
a parent's subtree when an upper bound on any descendant's score cannot
beat the current second-best) was implemented with a proven-admissible
subtree recursion and verified DECISION-IDENTICAL against the full
scan -- same events, byte-identical ontology -- while reducing
candidates scored; (b) two pure lookup-structure repairs in the base
learner (an incremental journal index replacing a per-call linear scan
that had gone quadratic within episodes, and per-tick caching of
derived context membership) gave 5x throughput on the worst world with
bit-identical results; (c) an in-run wall cap ended the era of
externally-killed runs: every later truncation was self-executed with
clean, complete dumps. Net: the three-level world ran 3x faster at 3x
the span. Still open on the cost ledger: the open-monitor population
grows without converging on several worlds (retirement is not keeping
up -- same family as Section 3.3), and the longest registered horizon
was missed by 5.4 percent under the cap.

--------------------------------------------------------------------------
## 3. Issues, ranked by priority
--------------------------------------------------------------------------

### 3.1 PRIORITY 1 -- Hierarchy formation starves on commit routing

DESCRIPTION. With the honest consolidation selector (decide the shape
only when every exercised channel is certified; never build structure
from one-sided evidence), the world purpose-built around a true
three-level kind hierarchy formed ZERO parents in ~95,000 observed
ticks. Every single consolidation fire -- 58 of 58 at the 8,000-tick
re-check after the cure round -- was a STARVED deferral. This is no
longer a certificate problem: after the cure round the SHARED yield
is transformed -- 503 SHARED / 507 DIVERGENT in the 8,000-tick
re-check, against 62 SHARED / 613 DIVERGENT in the matched first
8,000 ticks of the pre-cure run, an ~8x rise in SHARED certificates
at the same horizon. (Correction surfaced during review: the
campaign's evidence base disagrees with itself on the "before"
number -- the decisive-merge audit stated the pre-cure runs produced
ZERO certificates, while the wave-2 evaluation and a direct recount
of the retained run events both show the full pre-cure runs carried
551-563 SHARED certificates over their whole spans. The recounted
numbers are the ones quoted here; the conclusion -- certificates now
flow with healthy SHARED yield and the blocker sits elsewhere -- is
unchanged.) The blocker is upstream:
matching commits each token to the
argmax winner. For a same-kind pair, one member consistently wins by a
small margin, so the loser NEVER receives committed observations; its
monitor stream stays empty; and the starved-fire rule -- one-sided
evidence buys no structure -- defers forever. The honest selector is
honest all the way to paralysis. Note the interlock: the world-side
audit proves supply is adequate (the objects are attended far beyond
the clock's needs on 143-152 pairs per run); the starvation is
INTERNAL, manufactured by routing, not by the world.

NARRATIVE EXAMPLE. Two waltzer-kind individuals rotate through
attention for ninety thousand ticks. Every time either appears, the
matcher scores both concepts; the slightly better-fitting one wins the
commit, every time. The pair monitor that should decide "are these one
kind?" needs both streams to fill; the runner-up's stream sits at
zero. The fire comes up, sees a silent stream, and -- correctly, under
the cap -- defers. Ninety thousand ticks of this leave the ontology
with zero parents; the cured build's 8,000-tick re-check shows the
same shape in miniature -- fifty flat concepts, 58 of 58 fires
deferred, not one parent formed.
The old permissive build would have built a parent here out of noise;
the honest build builds nothing at all. Both are wrong; the honest
build is wrong in the recoverable direction.

NEXT STEPS -- ISSUE: (a) the author reading queued as most urgent:
does the one-sided-evidence cap PERMIT deferral (as implemented) or
REQUIRE the reversible hoist shape on a starved fire? (b) whichever
way that goes, the deeper surface is COMMIT-ROUTING: candidate
mechanisms already inside the theory include feeding pair monitors
from runner-up scores (both scores are computed every tick -- the
cross-scoring feed exists; what is missing is a ruling that runner-up
observation is admissible monitor evidence), or letting sustained
co-activation license an evidence-sharing state. (c) rerun the
three-level world the moment a ruling lands; it is the decisive
instrument and now runs fast.

NEXT STEPS -- THEORY: the theory should state explicitly what
evidence a pair monitor may consume: committed-stream-only (current
reading) makes the consolidation guarantee conditional on routing
diversity that argmax matching does not provide; if the guarantee is
meant to hold on worlds like this one, the monitor's evidence basis
needs to be widened by ruling, not by implementation choice. This is
the single highest-leverage ruling in the campaign.

### 3.2 PRIORITY 2 -- The context acquisition flood

DESCRIPTION. On the regime world, context births run at roughly 12x
the world's actual situation rate and DO NOT DECAY: ~1,400-1,500
births per 2,000 ticks steady, 11,000-12,000 live contexts for a world
with four true situation labels. Attribution is measured, not guessed:
80-92 percent of births fire MID-SPELL -- while the generative
situation is unchanged -- with a median of 9 births inside a single
stationary spell. A real world-driven component rides on top (birth
adjacency to true situation changes beats chance on both measurements
of the probe: p < 0.0001 on the wave-1 run, p = 0.0018-0.0054 on the
wave-2 re-run), so
the trigger is not deaf, it is trigger-happy: a cold fresh context
outcompetes the incumbent at the reserved-novelty comparison over and
over within an unchanged situation. Consolidation and re-election are
live but three orders of magnitude too slow to matter (9
consolidations against 12,068 births in one run). The remediation
attempted (tier-symmetric consolidation pressure) reduced the standing
population ~13 percent and left the birth rate untouched. This is a
BASE-THEORY TRIGGER QUESTION: the acquisition comparison at the
context tier has no incumbent-protection floor, and the campaign's
one untried in-theory device is exactly that -- the evidence floor and
reserved-rung reference that already govern acquisition elsewhere are
not applied at the context-acquisition boundary.

NARRATIVE EXAMPLE. Night falls in the creature world and stays for
three hundred ticks. The learner, mid-spell, births context after
context -- nine of them, median, before dawn -- each a cold hypothesis
that briefly outscores a warm incumbent on a handful of snapshots,
each then lingering in the population. Nothing about the world
changed. Four thousand ticks later there are thousands of contexts
describing two regimes, and the true day/night association (which the
matching face DOES find, Section 2.5) is buried under the flood.

NEXT STEPS -- ISSUE: implement the incumbent floor at the
context-acquisition boundary (one afternoon's probe first: score the
incumbent at each birth tick to confirm the cold-start artifact); the
positive controls (regime association, own-context recall) must
survive as the over-suppression detector.

NEXT STEPS -- THEORY: the theory should say what protects an
incumbent context from cold challengers within an unchanged situation
-- an evidence floor before a fresh context may displace, a price on
context birth, or a statement that birth is cheap and consolidation
must be fast (in which case consolidation's 3-orders-of-magnitude lag
becomes the ruled defect instead). Either ruling is implementable; the
current text supports both readings and the flood lives in the gap.

CLOSEOUT (2026-08-05, R14 -- adversarially judged; artifacts:
runs/track2-*). The afternoon probe was run and CONVICTS the
cold-start artifact in its sharpest form: on the wave-2 runs, 83.8
and 86.3 percent of context births displace an incumbent that was
ITSELF born on the previous tick, and the median incumbent tenure at
a mid-spell birth is ONE TICK -- the flood is a self-sustaining chain
of cold hypotheses deposing each other, not many independent
challenges to a warm incumbent. The incumbent floor was then built
exactly as prescribed here, from the theory's own two devices (defer
displacement unless the incumbent's evidence-only terms fall below
the flat reserved-rung reference; no new constants), flag-scoped and
default-off (ledger TRK2-FILL-1, AUTHOR-FLAGGED; TRK2-LOG-1 adds the
incumbent's score to the birth event, twin-proven additive). On the
confirmation pair (truncated by the round's wall to ~1,800-2,000 of
6,000 ticks, clean dumps, judged at the common horizon): births fall
56 percent, every deferral fires at exactly the floor's stated
condition, the cold-displacement share falls from 43.9 percent of
births to zero, and the charter's birth-rate-falls clause flips from
FAIL to PASS -- but the OVER-SUPPRESSION DETECTOR THIS SECTION NAMED
ALSO FIRES: own-context recall drops from a passing 0.046 (above
chance, p=0.028) to a failing 0.016 (below chance; the between-arm
drop is significant at p~0.017). The floor as smallest-reading blocks
some births whose contexts the learner would later correctly recall.
The mid-spell SHARE is unchanged (~90 percent both arms): the floor
scales the flood without re-timing it. STATE: the ISSUE half of the
next steps is complete (attribution measured, device built and
measured); the floor stays gated; the THEORY ruling above is now the
only blocker, with measured stakes on both sides (author queue item
12). If adoption is ever considered, the one owed measurement is the
full-horizon re-run of the pair (regime association and recall are
underpowered at the truncated horizon).

### 3.3 PRIORITY 3 -- The verdict layer closes by attrition, and
### dissolution over-fires

DESCRIPTION. First exercised in the final wave (once ground-truth pair
classification existed), the monitor lifecycle audit exposed a cluster
nothing earlier could see: (a) for EVERY ground-truth pair class on
every world, the MODAL outcome of a pair monitor is not a verdict but
an attrition closure -- a member died or the monitor's decayed
evidence retired it before any certificate terminalized; (b) FALSE
DISSOLUTIONS exceed their declared error budgets by one to two orders
of magnitude (60 to 619 per run against budgets under 40); (c) a
handful of structural reversals fired with zero fresh evidence since
their counterpart action (21 in the worst run); (d) dissolution recall
also fails where genuinely vacuous children exist. Attribution is
genuinely OPEN -- the per-event forensics (each fire is journaled with
its evidence stamp, and every pair carries a ground-truth class) was
scheduled but not run before the campaign closed. The candidates:
the dissolution verdict basis (child's stream alone, by design, since
the parent's inherited view has no own stream), a bypass of budgets by
the reversible-edit route, an oracle vacuousness-flag mismatch, or
real mechanism behavior. Monitors outliving their members is also the
COST story of Section 2.6: the open-monitor population grows because
closures come from death, not decision.

NARRATIVE EXAMPLE. A pair monitor opens on a creature and its respawned
duplicate -- a true same-object pair that should end in consolidation.
Before its channels certify, the first creature is eaten. The monitor
closes "member dead": a question orphaned, not answered. Multiply by
thousands: in the regime world's census, dissolutions (1,400 per run)
and member-death closures dwarf every certified verdict, and the
dissolution budget -- the declared rate of wrongly dissolving a
non-vacuous child -- is exceeded 16-fold.

NEXT STEPS -- ISSUE: run the owed per-event forensics on the three
worst runs (the same journaled-evidence method that resolved the
exactly-once false alarms cleanly); disposition each false dissolution
into basis / bypass / oracle / mechanism before touching anything.

NEXT STEPS -- THEORY: two questions likely surface for ruling once
attribution lands: whether the dissolution verdict on the child's
stream alone needs a stronger floor (its budget arithmetic assumed a
two-stream construction), and whether monitor lifetimes should be
tied to member lifetimes (inherit the question to the successor on
respawn?) so that verdicts, not deaths, close questions in worlds with
mortality.

CLOSEOUT (2026-08-05, R13/R14 -- adversarially judged; full numbers:
track3-verdict-transfer-report.md). The owed per-event forensics ran
for the ATTRITION half, and the modal closure now decomposes cleanly
into three known causes plus one bug. (1) 54.8 percent of retirements
are ONE-SIDED -- one stream empty since nomination -- which is the
commit-routing starvation of Section 3.1 seen from the monitor side
(88-100 percent at the context tier, amplified by the 3.2 flood); no
new mechanism. (2) Of the two-sided remainder, 5,301 monitors in one
run retired holding ONLY certified-DIVERGENT channels against 46
challenge deaths: the pooled challenge-death quorum sums divergent-
channel payoffs against agreeing-channel payoffs, so it is
structurally uncrossable exactly where the world puts true
same-kind-distinct pairs, and the earned distinctness is discarded as
attrition. A per-channel quorum reading (ledger TRK3-FILL-1, route
"f", default-off) recovers +43 percent of verdicts with byte-equal
structure -- but breaches the false-verdict budget (43 same-object
distinctness closures vs 11.9), exposing that the certificate band
under-protects real within-law variation at the channel grain; the
route stays GATED and the grain question is author queue item 10.
(3) The rest is lapsed-traffic decay exactly as the theory schedules
it (now instrumented: median close-minus-last-event gap 191 ticks;
active-traffic retirements 0.1 percent). The BUG: 100 percent of
member-death closures were journaled at tick zero (fixed,
twin-proven, TRK3-FIX-1); and "lifecycle events not feeding the
pool" is exonerated on the forensics runs (with one wording
correction: the objectworld run does carry 16 base-route merges, none
of which left a dangling monitor). STILL OPEN in this section: the
DISSOLUTION-OVER-FIRE half -- the 106 false consolidation-shape
fires, all dissolution-shaped, reproduce unchanged on both closeout
arms; the single-stream verdict-basis question above remains the
suspect and remains an author surface.

### 3.4 PRIORITY 4 -- Transfer's late crossover: n=1 wins, veterans
### regress

DESCRIPTION. Where first-encounter transfer is measurable, the n=1
signature appears (Section 2.1) -- but on all four runs with flat
twins, the LATE clauses fail: past the first encounters, the
abstraction build's per-case success falls BELOW the flat twin's. The
one statistically clean n=1 win (resampling world, +52/-13) is refuted
as an inheritance result by its own counterfactual: excluding
inherited-provenance rows leaves the advantage intact (+49/-31), so it
is carried by matching-side landing on already-sculpted nodes, not by
inherited transforms. Named suspects, none yet forensicated: (i) the
inherited-to-own HANDOFF -- the override birth that converts an
inherited transform into the child's own once the child's outcomes
diverge -- may fire badly or too late, corrupting the veteran regime;
(ii) the WRONG PARENTS of Section 3.5 -- inheritance through
fabricated record-route structure poisons veterans even when n=1
borrowing helps newborns; (iii) on the resampling world specifically,
the inherited tier sits below simple persistence, suggesting
inheritance quality degrades when individuals are constantly replaced.

NARRATIVE EXAMPLE. A hatchling enters the resampling world. At first
sight it predicts better than the flat learner -- it lands on its
kind's node and borrows sculpted structure. Eighty encounters later
the same individual is predicted WORSE than the flat learner predicts
its counterpart: whatever it inherited was never cleanly handed off to
its own evidence, or the parent it inherits from was never a real
kind. The head start becomes a handicap.

NEXT STEPS -- ISSUE: forensicate the crossover on the twinned runs --
per-case success curves split by provenance and by parent correctness
(the ground-truth hierarchy exists to join against); the three
suspects predict different signatures (handoff: own-provenance rows
degrade after override births; wrong parents: degradation concentrated
under spurious parents; resampling: inherited tier bad from the
start).

NEXT STEPS -- THEORY: if the handoff is the driver, the override-birth
band (when a child's own outcomes earn an override) and the retirement
of inherited assertions may need explicit pacing in the text; if wrong
parents drive it, this issue collapses into 3.1/3.5 and needs no
separate ruling.

CLOSEOUT (2026-08-05, R13/R14 -- adversarially judged; full numbers:
track3-verdict-transfer-report.md Section 2). The forensics ran on
the twinned runs and the crossover does NOT collapse into 3.1/3.5:
suspects (ii) wrong parents and (iii) inherited-tier-bad are
EXONERATED (late inherited success is flat across pure vs impure
holders, 0.962 vs 0.958; the inherited tier beats the flat twin
late on the creature world, and the one-encounter inherited rows
stay above the twin at every phase on the object world). Suspect
(i), the HANDOFF, is CONVICTED in refined form: override births
convert inherited transforms into the child's own at a median of
eleven observations, and those own transforms then underperform BOTH
the inherited tier they displace and the flat twin on matched rows
-- on the object world with EQUAL error but ~26 percent tighter
emitted scales (a pure calibration loss), on the creature world with
2.1x the error on the regime-moving channels, exactly the channels
the transfer KPI scores. Every link in the chain is ruled text: the
one-observation auto-win asserts the young own transform
unconditionally, the consistent-observation update excludes exactly
the failures that would widen it back, and the same exclusion
shields it from retirement (which reaches only 1.5-6.6 percent of
these births). The COMPOSITION of three individually-ruled behaviors
is the defect, so this is a MECHANISM verdict -- documented, nothing
changed -- and the three pacing questions the theory text must
answer (must the own transform beat the inherited holder before
assertion; does override founding inherit the holder's predictive
width; do the asserting transform's own failures feed its update)
are author queue item 11.

### 3.5 PRIORITY 5 -- Record-route hierarchy theater

DESCRIPTION. The implementation deliberately runs two formation
routes, per the ruled reversibility asymmetry: destructive edits
(merge, dissolve) fire only on monitor certificates, while REVERSIBLE
edits (hoist, devolve, adopt, evict) may also fire from record
comparisons -- cheap, invertible, evidence-lighter. With the monitor
route starved (Section 3.1), the record route became the ONLY
formation engine -- and its structure is measurably wrong: cross-kind
spurious parents far over the declared error budget (99 against a
38.4 budget in one run; 31 against 3.1 in another), hierarchy depth
5-9 where the true depth is 2, and -- the sharpest signal -- kind
recovery through the built hierarchy is WORSE than ignoring the
hierarchy entirely. Projecting individuals to their hoisted ancestors
recovered true kinds at agreement 0.028 on the rotation world where
the same build's flat reading scores 0.159, and an appearance-only
clustering baseline scores higher still on every scored run of both
waves (14 of 14). The permissive route builds fast, wrong, and deep;
dissolution (Section 3.3) cannot clean it up as fast as it builds.

WHAT IT TEACHES. The asymmetry's premise -- "a wrong reversible edit
is cheaply invertible" -- is true per edit and false in aggregate:
reversible wrongness COMPOUNDS (parents beget records beget deeper
parents) faster than the correction machinery runs. Uncertified
formation pressure is not a cheap approximation of certified
formation; it is a different, worse regime. This strengthens, not
weakens, the case for fixing Section 3.1: the certified route is the
only route observed capable of being right, so it must be made able
to fire.

NARRATIVE EXAMPLE. In the regime world, a grass patch and a creature
-- different kinds, briefly similar records while the creature grazes
-- pass the record comparison; a parent is born over both. That
parent's pooled record now resembles other patches; two hoists later
there is a five-deep lineage over cross-kind members that no
generative fact supports. Asked "which individuals are one kind?",
reading the learner's own hierarchy gives an answer worse than
running k-means on raw appearances -- the structure subtracts
knowledge.

NEXT STEPS -- ISSUE: once the monitor route can fire (3.1), rerun
with the record route's formation disabled or floor-raised as an
ablation arm, and let the certified engine be the formation engine;
keep the record route for what it demonstrably does well (payload-
lifting hoists after certification, fast reversible adjustments).

NEXT STEPS -- THEORY: the reversibility-asymmetry ruling may deserve a
narrower statement: reversible-route FORMATION (parent creation)
could require the same certificates as destructive edits, with
reversibility reserved for placement adjustments under existing
certified parents. That is a one-sentence amendment with the whole
measured record behind it.

### 3.6 PRIORITY 6 -- Base-theory discoveries (outside the abstraction
### scope, surfaced by it)

DESCRIPTION. Two findings touch the base theory's text rather than
the new mechanisms.

(a) PREDICTION-LADDER TOTALITY IS PER CHANNEL. The fallback ladder
(own transforms, then inherited, then world prior, then persistence)
was implemented -- in the previous campaign too -- as one consultation
per PREDICTION: the first non-empty rung defined the entire asserted
channel set. Consequence, measured: any concept holding at least one
transform silently stopped asserting every channel its transforms did
not cover. Worse, an unasserted channel can never fail, so the
escape-acquisition trigger ("acquire a transform when none covered
the delta type") was unreachable for exactly the channels that needed
it. The repair -- assert every channel from the FIRST rung that
covers it, falling through per channel -- eliminated emission deaths
everywhere.

(b) EMISSION-DEATH AS A DETECTABLE CLASS. The above surfaced only
because a coverage-aware clause demanded every channel keep emitting;
the flat build failed it identically. Silent channel death is a
failure mode the base theory's prediction section never names.

NARRATIVE EXAMPLE. On the three-level world, the only concept holding
a rotation transform lost its member at tick 16,625; successors
landed on concepts holding only translation transforms, and from that
tick the rotational channel DIED -- no prediction asserted it again
(three more channels died the same way at tick 54,869). Because a
dead channel is never asserted, it never fails, so the trigger that
should have acquired a rotation transform never saw a miss: a concept
served visibly rotating members for ~90,000 ticks and never learned
rotation. The world kept exercising a channel the learner had
silently stopped speaking about, and nothing in the un-instrumented
build would ever have said so.

NEXT STEPS -- ISSUE: none open on the mechanism side -- the
per-channel repair is implemented and eliminated emission deaths on
both builds; the coverage-aware detector that exposed the class stays
in the harness as the regression guard.

NEXT STEPS -- THEORY: state per-channel totality explicitly in the
prediction text (the per-prediction reading is a natural mis-reading);
name silent channel death and its detector so the defect cannot be
quietly reintroduced; and rule the flagged sub-choice: below the
primary own rung, do uncovered channels consult the secondary own
rungs, or fall straight to inherited/prior/persistence (the
implemented reading, taken because per-channel consultation of the
secondary own rungs is ambiguous under the single-argmax form)?

### 3.7 PRIORITY 7 -- What was targeted but never exercised (stated
### honestly)

DESCRIPTION. These carry no verdict either way; they are debts, not
passes:

- RE-HOISTING RESPONSIVENESS (the "hair" example: a channel absent at
  founding but shared by later children should hoist late to the
  parent, the original child overriding). The probe world that plants
  a late-shared channel was never built -- two waves in a row. This is
  the vision's ongoing-re-hoisting clause, and it is completely
  untested.
- OCCLUSION LEVEL-CORRECTNESS (matching should land at the correct
  level when identity channels are stripped). The degraded-channel
  probe list was computed but the world variant never ran.
- REGIME-BIRTH LATENCY at its derived clock, and the wall-cancellation
  variants for regime births, never ran their dedicated variants.
- The 100,000-tick single-run row was missed by 5.4 percent (capped at
  94,641); four-seed rows and the resampling world's long horizon
  remain unfilled.
- Full-merge behavior is validated ONLY on the purpose-built
  supply-proven world; no naturally-rich world has yet produced one
  (the rotation worlds' same-kind pairs are honestly above-band or
  starved by routing -- so this is expected, not exculpatory, but it
  means the merge result has one world's worth of positive evidence).
- Scene-only regimes (regimes visible only through scene-level values,
  which the theory deliberately does not admit as context channels)
  are untestable by design and were declared so up front.

NARRATIVE EXAMPLE. The vision's re-hoisting sentence: a parent kind
founded before any child had hair should later hoist "hair" up to
itself once enough children share it, the original hairless child
overriding. After two full waves there exists no world in which a
late-shared channel was ever planted, so this clause has never once
been exercised -- not passed, not failed, never asked. A reader
scanning the results tables would see no failure anywhere; the honest
reading is that the question was never put.

NEXT STEPS -- ISSUE: build the re-hoisting probe world with
design-time supply arithmetic (the pattern that made Section 2.4
decisive); run the already-computed occlusion probe list; run the
regime-latency and wall-cancellation variants; fill the matrix debts
(the 100,000-tick row, more supply-proven seeds, the resampling long
horizon). Cost ordering against everything else is given in
Section 5.

NEXT STEPS -- THEORY: none until exercised -- these debts ask nothing
of the author; the one standing declaration (scene-only regimes
untestable by design) is already the author's own ruling.

--------------------------------------------------------------------------
## 4. The modification ledger, in full, translated
--------------------------------------------------------------------------

Ground rules the campaign ran under: no new mechanisms; where a source
document left a decision open, the smallest reasonable choice was made
and recorded as a FILLING; anything that changed a described algorithm
was recorded as a MODIFICATION; nothing was tuned -- every constant is
derived, reused, or a declared error rate. Every entry below is
implemented in the audited build and none was rejected during the
campaign; each is the author's to adopt into the theory, amend, or
reject. Entries marked [DECISION NEEDED] gate outcomes and are
gathered in Section 4.8. Entry IDs are the ledger's own, kept so
decisions can be recorded against them.

Vocabulary used throughout this section: "the draft" is the author's
abstraction-mechanism draft and "the notes" the author's
shadow-monitor merging notes -- the two theory texts the campaign
implemented; "carried" marks code or conventions carried over
unchanged from the previous campaign's base-learner implementation;
the "escape locus" is the base theory's holding area where observed
deltas covered by no transform accumulate until they license
acquiring a new transform.

### 4.1 Evidence boundaries and the monitor's evidence grain

FILL-1 -- What ends an encounter. The theory's consolidation guarantee
is conditional on encounters ending, but never says when one ends.
Chosen: at the concept tier an encounter is the life of one track
(ends at track death or episode close); at the context tier a tenure
ends exactly when the committed context changes, and a monitor fire
that re-elects the incumbent does NOT close the tenure. Reuses the two
boundaries the base theory already has; without some boundary,
consolidation is unreachable even for identical pairs. Consequence:
every dedup re-arm and encounter-close arbitration runs at this
boundary. Adopt unless a different boundary is intended.

W3R-FILL-4 -- Deduplication re-arms on outcome change [DECISION
NEEDED]. The monitor scores each (stream, channel, outcome-bucket)
once per encounter, so constant dwell cannot ratchet agreement. On
rotation worlds this collapsed provably-adequate world supply into
starvation (100 percent of fires starved while objects were attended
far beyond the clock). Chosen reading: a bucket revisited AFTER the
channel's outcome has CHANGED is a fresh distinguishable agreement and
re-arms; unchanged outcomes still deduplicate. Measured: nearly
doubles usable evidence (SHARED certificates 110 -> 191 on the
ablation instrument) and halves starved fires. The alternative --
keep the strict grain and declare rotation-world starvation lawful --
leaves duplicate consolidation unreachable on such worlds. The author
owns which reading the dwell-honesty sentence intends.

FILL-8 -- Context nomination cadence. The runner-up comparison that
nominates context pairs runs at every snapshot close (the richer
reading, already how the carried code worked), deduplicated per tenure
per pair. Adopt.

INT-FILL-8 -- Tenure records. What a context tenure retains for
record-level comparison: first observation per channel per tenure,
count rungs at maximum observed multiplicity, successor stamped at
close, capped FIFO retention at the carried cap. Adopt.

### 4.2 What licenses structural revision

FILL-2 -- Verdict routing = reversibility asymmetry. Destructive edits
(merge, dissolution) fire only on monitor certificates; reversible
edits (hoist, devolve, adopt, evict, override birth/retire) may also
fire from record comparisons. This is the draft's own named
conservative alternative (avoiding the unproven early-hoist path).
Measured consequence: Section 3.5 -- the permissive half of this
asymmetry is the fabrication engine. Recommend adopting the asymmetry
for destructive edits but see 3.5's proposed narrowing for formation.

FILL-21 (as amended) -- When the consolidation shape is decided. As
first implemented, "any DIVERGENT certificate -> hoist" turned the
first divergent certificate on a still-being-earned duplicate pair
into a structure-ADDING hoist; wave 1 measured this as the single
largest failure driver (zero full merges anywhere; thousands of
premature hoists). AMENDED: the shape is decided only at FULL
certification (every exercised channel SHARED / DIVERGENT / DEAD);
any OPEN remainder defers and keeps earning on the unchanged clock;
at full certification: full merge iff no DIVERGENT, at least one
SHARED, and no structure outside compared support; else hoist; a
fully-certified ledger with NO SHARED channel defers to decay
retirement (no payload to lift, no identity to merge). Measured:
premature hoists ~9,000/run -> at most 2; vacuous levels 22-164 ->
zero on six of eight runs. Adopt the amended selector; it is the
reading under which the full merge is reachable at all.

FILL-33 -- Starved fires defer or retire, never birth a parent
[DECISION NEEDED -- the Section 3.1 gate]. Under "starved -> hoist",
starved fires materialized parents with no lifted payload (pure debt,
measured in the dozens-to-hundreds per run). Chosen reading: the
one-sided-evidence cap PERMITS at most reversible structure, and an
empty-payload hoist falls below any floor -- defer (stay armed) or
retire by decay. The alternative reading -- the cap REQUIRES the
reversible hoist shape on a starved fire -- would make this entry a
modification to reject or adopt. The measurements argue for deferral
(vacuous parents were never consumed productively); but deferral plus
argmax commit-routing is what freezes formation (Section 3.1). This
is the campaign's most consequential open ruling.

FILL-35 -- Residue enumeration in the feed's vocabulary. "Nothing
outside exercised support" (the full-merge no-residue condition) was
comparing channel names in two different vocabularies, so EVERY
structure-holding pair carried phantom residue and full merge was
unreachable by construction -- a silent implementation defect fixed by
enumerating residue in the same channel-key vocabulary the evidence
feed uses. Genuinely uncompared structure still blocks. Adopt (defect
repair).

FILL-20 -- A distinctness closure requires at least one certified-
DIVERGENT channel. Prevents a vacuous distinctness certificate (pair-
level wealth crossed on a first extreme differential with an all-OPEN
per-channel ledger), which would jam reopening forever. Adopt.

FILL-17 -- Dissolution verdict on the child's stream alone. A parent's
inherited view has no own-population stream at the child's grain, so
the two-stream quantifier can never fire for (child, parent) pairs;
the draft's own dissolution statement ("predictively interchangeable
ON THE CHILD'S STREAM, and both beat fallback") is implemented as
written. Flagged in Section 3.3: if dissolution over-fire attributes
here, the budget arithmetic for one-stream verdicts needs a ruling.

FILL-16 -- Monitor retirement. A monitor whose decayed effective
evidence falls below ONE event (the attendance-floor unit) retires.
No new constant. Measured: not yet converging the open population
(Section 2.6) -- possibly because attrition, not verdicts, dominates
closures. Adopt provisionally.

FILL-5 / FILL-19 -- Reopening after a distinctness closure. Reopening
is certificate-gated: the pair is accepted again only when every
certified-DIVERGENT channel's running post-closure mean drifts back
inside its recorded terminal band (the accumulator fed free from
cross-scoring). Prevents linear growth of the lifetime false-merge
budget on permanent runner-up pairs. Eleven reopens measured at the
20,000-tick horizon -- alive, not yet consequential. Adopt.

FILL-4 / FILL-18 -- Anti-oscillation nulls. Challenges against
certificate-carrying structures use the banded betting form (never a
margin inside a pure likelihood ratio), which excludes the worked
stationary split/consolidate oscillator; the frozen per-channel band
is the LARGER of the two streams' terminal bands (conservative), zero
for channels outside certified support. Adopt.

INT-FILL-6 -- The certified full merge executes through the carried
merge transaction (survivor = larger ledger mass; retired node becomes
an alias; certificate retained). Adopt.

### 4.3 The betting layer and its clocks

FILL-3 -- Null scope = model-scoped (the draft's recommendation).
Keeps every quoted clock as written; the narrowing (rare-extreme
differentials outside the guarantee) is declared in every certificate.
Adopt.

MOD-3 -- One-sided betting mixture [tracked modification]. The notes'
closed form integrated a mean-zero prior over the bet parameter,
including negative components that are NOT valid under the one-sided
null (the two-sided form can exceed expectation 1). Corrected to the
half-normal (non-negative) mixture; clocks reproduced within 2
events. This is a mathematical correction to the notes, recommend
adopt into the notes' math.

FILL-14 (as re-derived by W3R-FILL-2) -- Betting cold start. The
variance-adaptive bet needs a variance estimate; betting is withheld
for the first five payoffs. Originally justified by a fixed
sub-1-percent tail; re-derived so both stages own their constants in
the declared error rate alone -- and the derivation lands on the SAME
value 5 at the campaign's error rate. Behavior-identical; the
justification is now derived, not chosen. Adopt the derived form.

FILL-15 -- Band-seed mixing. The seed enters as one pseudo-event
decaying on the ordinary schedule (band = seed with no events, band ->
measured spread as evidence accrues). Adopt.

INT-FILL-7 (as amended by W3R-FILL-1) -- Band seeds at nomination. The
original shortcut passed seed zero at nomination ("costs clock, not
validity") -- contradicted by measurement twice: with no seed, a
channel can certify DIVERGENT in 3-12 events on an immature pair.
AMENDED to the draft's own seed (0.798 x floor/scale, the Gaussian
MAD-to-sd ratio; scale = the larger member's committed predictive
scale, falling back to the young-pair floor regime). Makes 3-12-event
crossings impossible by construction; the seed decays out; clocks
unchanged. Measured effect on the ablation instrument was marginal
(the familiarity floor below carries the early-DIVERGENT cut), but
the seeded form is the theory-faithful one. Adopt.

W3R-FILL-3 -- Familiarity floor at certificate terminalization
[DECISION NEEDED; outcome-critical]. Measured driver: 2,690 one-sided
DIVERGENT certificates in one run -- a duplicate condemned as distinct
at stream counts 0-versus-7 at tick 16, terminal and merge-blocking.
Chosen reading: the theory's own familiarity unit (two) applied at the
certificate grain -- no per-channel certificate may terminalize while
either stream holds fewer than 2 events on that channel (dissolution
monitors exempt: their b-side is a view, not a second stream).
Measured: kills the one-sided class entirely (197 -> 0 on the
ablation instrument) and carries the early-DIVERGENT cut (181 -> 74);
costs a supply-adequate pair at most 2 events of clock. The
alternative placement (floor at NOMINATION) would starve the
near-spawn route wholesale. Strongly recommended; the author owns the
reading.

FILL-25 -- Exact crossing arithmetic for pre-registered clocks. The
draft quotes clocks approximately; the standard mixture-wealth
arithmetic ("smallest n with n x rate - 0.5 ln n >= boundary")
reproduces every quoted clock and is frozen before each wave so
latency verdicts are non-negotiable. Adopt (measurement-side).

### 4.4 Scoring and conditioning of monitor evidence

FILL-34 -- Regime conditioning of transform comparisons [two DECISION
NEEDED scope limits]. True duplicates whose two encounter streams
sample different regime phases genuinely differ on regime-modulated
channels when scored through context-marginal statistics -- the phase,
not the identity, was earning DIVERGENT (measured: the day/night-
modulated light channel was the single largest same-object DIVERGENT
channel). Since transforms are (context, type)-keyed in the theory,
the committed context is the theory-owned conditioning variable: both
members are scored through the transform they hold UNDER THE CURRENT
CONTEXT; a member with no transform of the type under the condition is
not scoreable for that event (comparison omitted, never manufactured
into DIVERGENT). Confirmed like-for-like: a same-object pair certifies
its transform channel SHARED while the unconditioned feature channel
still certifies DIVERGENT. Scope limits surfaced, not chosen: (i)
FEATURE channels are unconditioned (no feature edge is context-keyed
in the theory) -- so a regime-modulated feature still blocks every
such duplicate's full merge, resolving by hoist to parent-with-regime-
children instead; (ii) the CONTEXT TIER is unconditioned (no tier
exists above contexts). Both limit which duplicate species can reach
full merge. Adopt the conditioning; rule on the two scopes.

W3R-FILL-5 -- Declared regime-modulated feature channels [DECISION
NEEDED]. The follow-on to scope limit (i): the learner cannot know
which features are regime-modulated, but the sensory ENDOWMENT can
declare it (like noise scale -- a measurement characteristic, not
per-tick ground truth). For a declared channel, the comparison is
scoreable only between members holding membership evidence under the
current committed context; unscoreable counterparts are omitted.
Inert on worlds without declarations (verified). The author's surface
is whether the endowment may carry such declarations at all.

INT-FILL-5 -- Cross-scoring feed conventions. Per-event scores are
log-ratios versus background through effective (inheritance-resolved)
structure on both sides; dedup bucket width reuses the carried
bucketing unit; transform events score the same smoothed predictive
that re-arbitration uses (one-computation rule); context-tier events
map to their rung/aggregation channels. Adopt.

FILL-6 -- Three-way comparison scoring form = the placement marginal
(the draft's primary construction; the log-2 cost derives from the
uniform structural prior). Adopt.

FILL-11 -- Record-tier channel keys are context-free ("f:type",
"t:type"), because the carried record store keys transforms by bare
type; the context-keyed grain stays live in the monitor ledgers where
its data exists. Adopt.

FILL-13 -- Context-store grain in founding moves: a member's count
ladder moves whole (rungs are conditional on predecessors -- the
ladder is atomic); successor channels enter three-way comparison only
through live-store pooling at execution -- a declared narrowing.
Adopt.

W3R-FIX-1 -- Cross-tier monitor-feed contamination [defect; recommend
adopt]. Monitor scoring matched monitors by numeric member id with no
tier filter; concept and context ids collide numerically, so context
events fed concept monitors as permanently-open foreign channels --
silently deferring merges forever (a live contributor to two waves of
zero merges; verified directly on a blocked pair that merges
immediately post-fix). Repair: scoring is tier-filtered. A defect, not
a reading.

### 4.5 Hierarchy executors and accounting

FILL-7 -- Attendance priors in arbitration accepted as written. Where
the tempered attendance prior enters matching and the encounter-close
arbitration was left open; the zero-delta reading was taken (token
argmax keeps the spec verbatim; arbitration runs on likelihood plus
override terms only; a hoist moves no attendance). The known trap this
accepts -- bootstrap misrouting into mature children across the
attendance gap -- was deliberately left MEASURABLE via the misroute
detector, and MOD-1 below is the draft's own remedy for it, adopted as
an amendment to this entry's "a hoist moves no attendance" clause.
Adopt as amended by MOD-1 (or reject MOD-1 and revert to the pure
reading).

MOD-1 -- Attendance apportionment at hoist [tracked modification,
adopt/reject]. Without it, a newborn parent sits at attendance ~1
against mature children, and the tempered-prior gap routes unfamiliar
tokens INTO a mature child (the worked bootstrap trap). Implemented as
the draft's own pinned remedy sketch: a CONSERVED transfer -- each
child moves HALF its decayed attendance mass to the parent (the
half is the expectation under the uniform per-event placement prior,
not a tuned constant); totals exactly preserved. Adopt/reject is the
author's; the misroute detector stayed live either way.

INT-MOD-2 -- No first-sight-singleton hold for hoist-born parents
[tracked modification]. A hoist parent took a full first-sight
singleton ledger hold but no founding attendance, breaking the ledger
invariant (novelty mass exceeding attendance mass -- a deterministic
crash at tick 1251 on one world). A parent founded from two
established structures is definitionally not a first-sight singleton;
the hold is removed by the ledger's own exact inverse. Recommend
adopt.

MOD-2 -- Leave-one-out inherited null by sufficient-statistic
inversion [tracked modification]. The exact counterfactual requires
replaying decay events interleaved with the surviving updates; the
implementation inverts the child's contributions from the ancestor's
conjugate summary -- exact whenever no decay event interleaves (the
dominant young-hierarchy case). The self-contamination bias the rule
exists to remove is fully removed. Adopt or require the exact replay.

FILL-12 -- Hoist founding details: provenance weight = max over the
children's moved edges; pooled counters carry the members' latest
decay stamp; shared transforms re-key to the parent from live
summaries; override births found with the inherited holder's current
weight. All carried pooling conventions, no new rules. Adopt.

FILL-22 -- Inactive own edges are non-edges for the inheritance walk
(only weight >= 1/2 edges are holders at any level; an inactive
override reads through to the nearest active ancestor -- fails soft).
Adopt.

FILL-28 -- Relationship-node aliasing. When children's relationship
nodes pool into one, the retired nodes become ALIASES (the ontology's
existing alias idiom, third species), so retained references resolve
instead of dangling; journal inverse exact. Adopt.

INT-FILL-4 -- Adoption and eviction executors, both tiers, composed
entirely from the hoist/devolve conventions (adoption pools where the
parent holds and moves where it does not; eviction refounds inherited
channels from the child's own records). Adopt.

FILL-24 -- The co-activation trigger's novelty reference is the FLAT
reserved rung (the original reserved hypothesis, the same reference
the carried confusion machinery uses); ancestor pairs never enter the
confusion route (they are placement questions with overlapping
evidence). Adopt.

INT-MOD-1 -- Kind-side re-acquisition guard [tracked modification]. A
devolved channel held by a live child must not re-enter the kind's
escape locus (the observation already reaches the child through
record routing; a second home is what exactly-once forbids). Killed a
measured acquisition/devolve war (16 flips of one channel in 300
ticks). Recommend adopt; arguably just the exactly-once discipline
read downward.

INT-FILL-1 -- Record-route evidence floor: each member of a
record-compared pair must have a record basis spanning at least two
encounters (the theory's own familiarity floor read at the pair
grain); stopped hoists at tick 2 of a cold start. Adopt.

INT-FILL-2 -- Placement cadence at the encounter boundary; reversals
licensed only after two fresh records (the familiarity unit). The
per-tick reading made the self-measured placement increment
near-zero and oscillated (11-16 flips per channel in 300 ticks).
Adopt.

MOD-4 -- Staged encounter-close arbitration [tracked modification,
four declared narrowings]. The encounter-close comparison (retain at
kind / route to existing child / birth fresh child) is computed from
the encounter record with: (a) value channels only (presence terms
cancel between the hypotheses); (b) the inherited null frozen at the
committed pre-overlay state (a listed alternative; the live posterior
is self-contaminated against birth); (c) the track-continuity term
omitted (the track IS the encounter); (d) the birth-grain band =
the record's own mean absolute increment. On an existing-child win,
sculpt overlays are not re-keyed (conservative: they commit at the
kind). Adopt/reject each narrowing; all fail toward the conservative
outcome.

### 4.6 Prediction

FILL-36 -- Prediction-side inheritance realized (a gate miss made
good). Wave 1 ran with the inheritance rung of the prediction ladder
as an inherited stub from the previous campaign -- an UNLEDGERED
omission the fidelity gate failed to catch: no inherited emission
existed anywhere, making "inheriting from parents" untestable and
unwinnable. The realization: walk the alias-resolved ancestor chain
nearest-first, consult exact (ancestor, context) winners then the
ancestor's per-type pool; child overrides win automatically because
own rungs fire first; every emission carries provenance (own /
inherited / fallback) plus the holder id; an inherited channel's
confirm/fail sculpts the HOLDER's transform (shared with all
descendants) and feeds PLACEMENT evidence -- never the child's
identity monitor, never the escape locus (inherited surprise must not
masquerade as identity evidence); a child's own override is born by
the divergence band over its recorded outcomes, and its retirement
falls back to the holder and nominates the (child, parent) pair for
dissolution. Section 2.1's results are this entry live. Adopt; it is
the draft's own text made concrete, and the provenance tag is what
makes transfer honestly scorable.

FILL-37 -- Per-channel ladder totality [base-theory item; see
Section 3.6]. The repair of the emission-death defect: every
value-carrying channel is asserted by the FIRST rung that covers it;
failed fallback channels feed the escape locus (restoring the
uncovered-type acquisition trigger). One chosen reading flagged: below
the primary own rung, uncovered channels skip the secondary own rungs
and fall to inherited/prior/persistence. Adopt, and consider stating
per-channel totality in the theory text.

### 4.7 Cost and run infrastructure

FILL-23 (as amended) -- Real subtree descent bound. Initially staged
as "+infinity = never prune" (decision-identical trivially); the
staged bound was found never attached AND unsound had it activated
(it bounded only direct children, and only the present-term face).
The implemented bound is a subtree recursion with per-channel caps
proven admissible, pruning only when parent bound + headroom cannot
beat the running second-best (runner-up fidelity preserved -- the
co-activation trigger reads the runner-up). Verified
decision-identical against the reference scan. Adopt.

MOD-5 -- Base-learner cost repairs [tracked modification;
decision-identical]. The incremental journal index (replacing a
per-call linear scan, quadratic within episodes) and per-tick caching
of derived context membership (bit-identical products). 5x measured
on the worst world. Recommend adopt; no decision surface.

MOD-6 -- In-run wall cap [instrument only]. The run loop itself
enforces the wall cap and truncates through the clean-dump path;
external pollers are belt, never enforcement (wave 1's poller died
and three runs overran until killed by hand). Recommend adopt as
campaign infrastructure.

### 4.8 Measurement-side entries (instruments, oracles, audits)

These touch no learner behavior; they are listed because the mission
requires every non-rejected entry, and two carry author questions.

FILL-10 -- Ground-truth sidecar derivation rules (novelty classes,
situation instances, encounter-end proxies, template separations in
noise units, scheduled re-encounters, lineage successions) -- each a
pure function of generative state, replayable from the world alone.

FILL-26 -- Analysis-side conventions: ground-truth encounter
segmentation reuses the learner's own boundary rule; all statistical
draws seeded from the run seed plus the campaign date.

FILL-27 -- The appearance-baseline determinism (online k-means at the
true kind count, deterministic init, channel-matched confirm rule);
declared input narrowing: the baseline clusters on noiseless
generative values -- conservative AGAINST the learner in every
comparison.

FILL-29 (+ amendment) -- The exactly-once audit's lawful-state
enumeration [DECISION NEEDED]. The charter's original lawful list
("exactly one holder, or one holder plus descendant overrides") is
narrower than the theory it audits (devolve-to-carriers, override
founding at hoist, fresh-child overrides all lawfully produce
multi-holder states). Amended rule: a multi-top state is lawful iff
EVERY top's edge traces to a sanctioned JOURNALED origin; any
provenance-less top is a violation. The amendment (re-hoist parent
founding sanctioned) closed the last false-alarm class. The author
owns the amended list, since it amends the charter's audit basis.

FILL-30 / FILL-31 -- Two transfer/landing clause realizations made
charter-faithful (iterate every case depth instead of an unledgered
cap; population filters made explicit); analysis-side only.

FILL-32 -- The hardened three-level world variant: i.i.d. generative
flicker (documented multiples of declared world constants; ground
truth structurally unchanged) to pull both learner arms off the
prediction-confirm ceiling so discriminative clauses can bite.
Measured: untied comparison supply up ~50x; produced the first
conditioned-prediction win.

REM8-FILL-1 (+ amendment) -- The devolve-to-last-child fold is now
recorded on the dissolution event (additive fields), with the
state-alias fallback in analysis retained as a cross-check
[DECISION NEEDED: the alias vocabulary should gain the
parent-becomes-alias-of-last-child species].

REM8-FILL-2 -- All windowed statistics score the OBSERVED span, never
the configured length (a truncated run had scored an empty "final
quarter"); the one clause whose content IS the configured length
reports "UNOBSERVED" through the underpowered verdict [DECISION
NEEDED: admit UNOBSERVED as a sixth verdict, or keep the marker].

REM8-FILL-3 -- Starvation excuses on the consolidation-completion
clause are AUDITED against world-side supply (an upper bound computed
from ground-truth attendance vs the frozen clock); an asserted excuse
is void. This audit is what proved Section 3.1's starvation is
internal, not worldly.

REM6-FILL-1 -- The pair oracle: ground-truth pair classification
(same-object via lineage, same-kind above/below band, unrelated),
per-object divergent-channel sets with leave-one-out kind templates,
vacuousness flags; pure logging, byte-identity proven. The instrument
that made the merge-guard, dissolution, and verdict-matrix claims
scorable at all.

REM6-FILL-2 -- Evidence stamps on every reversal-capable structural
event (the count its licensing rule consulted), making
zero-fresh-evidence reversals an exact difference of logged integers.
Found one real implementation gap for the next round: the record-route
adoption path has no fresh-evidence guard against a prior eviction
(three same-basis evict->adopt reversals measured on one child).

W3R-GYM-1 -- The supply-proven world (Section 2.4's instrument):
design-time supply arithmetic guarantees every channel more evidence
than the clock demands, so a zero merge census there would have been a
mechanism result. It fired instead.

INT-FILL-9 -- Context-tier record route wired at the concept tier's
own cadence one tier up (co-activation at episode commit, near-spawn
nomination after acquisition, the evidence floor read as two closed
tenures). An unledgered omission found and repaired at the gate.
Adopt.

INT-MOD-3 -- Context-tier birth-fire arbitration shortcut [tracked
modification, adopt/reject]. When a context-tier shadow monitor
fires, the winner is selected by LARGEST ACCRUED COMPONENT WEALTH,
where the draft specifies a one-shot re-arbitration over the full
retained record (incumbent frozen, rivals at ledger masses, the
shadow). A genuine algorithmic substitution, flagged as such. (The
same ledger entry also records the non-flagged realization the
shortcut lives inside: the context tier's birth monitor is realized
on the carried prequential shadow machinery, because the generic
monitor's value-channel scorer cannot score the context event species
-- member arrivals, relation resolutions -- the tenure stream is made
of. Those realization details change no decision and are not repeated
here; the arbitration shortcut above is the entry's whole decision
surface.)

FILL-9 -- Scene-level channels NOT admitted as context channels (no
such edge species exists in the theory; admitting one is a text
amendment only the author can make). Scene-only regimes are declared
untestable-by-design rather than failed.

### 4.9 Summary of decisions requested (with stakes)

1. FILL-33 / the starved-fire cap reading, plus the commit-routing
   evidence-basis question it exposes -- gates ALL honest hierarchy
   formation (Section 3.1).
2. W3R-FILL-3 familiarity floor at certificate terminalization --
   removes the one-sided false-distinctness class (2,690 in one run).
3. W3R-FILL-4 dedup outcome-change re-arm -- reconciles world supply
   with monitor accrual on rotation worlds.
4. W3R-FILL-5 endowment-declared regime-modulated features, and
   FILL-34's two conditioning scopes -- decide which duplicate
   species may ever fully merge.
5. FILL-2's formation narrowing (Section 3.5) -- whether reversible-
   route parent CREATION should require certificates.
6. Tracked modifications MOD-1 through MOD-6, INT-MOD-1/2/3 --
   adopt/reject each (recommendations above).
7. FILL-29's amended lawful-state list + the alias-vocabulary
   additions (REM8-FILL-1).
8. UNOBSERVED as a sixth verdict vs the marker convention.
9. The context-tier incumbent floor (Section 3.2) -- currently
   unimplemented; a ruling would let the one untried in-theory fix
   proceed.
10. W3R-FIX-1 tier filter -- recommend adopt as a defect repair
    (no reading content).

--------------------------------------------------------------------------
## 5. What was deliberately not tested, and what a next campaign
## should target
--------------------------------------------------------------------------

DELIBERATELY NOT TESTED. The early-hoist path (structure from a
single sighting) is absent by the draft's own pending status -- lawful
omission. Scene-only regimes are untestable by declared design (the
theory admits no scene-value context channel). Sublinear matching
cost was explicitly out of scope (only decision-identity of the bound
was proven). The re-hoisting probe world (late-shared channel), the
occlusion variants, and the regime-latency variants were scheduled
but never built -- a resourcing failure, not a design choice, and the
re-hoisting clause of the vision is therefore entirely unexercised.

WHAT A NEXT CAMPAIGN SHOULD TARGET, in cost order:

1. THE COMMIT-ROUTING RULING FIRST (Section 3.1). Everything else
   about hierarchy is downstream. One ruling, one re-run of the
   three-level world (now fast), and the campaign's central negative
   either falls or becomes a clean mechanism verdict.
2. THE VERDICT-LAYER FORENSICS (Section 3.3). Artifact-only, cheap,
   and the method has a perfect track record (it resolved the
   exactly-once alarms into two audit gaps).
3. THE CONTEXT INCUMBENT FLOOR (Section 3.2). One probe plus one
   in-theory device; the positive controls are the guard against
   over-suppression.
4. THE RE-HOISTING WORLD. Small, purpose-built like the supply-proven
   world (that pattern -- prove the supply arithmetic at design time
   -- is the campaign's best methodological export), and it tests the
   last untested clause of the vision.
5. THE TRANSFER CROSSOVER FORENSICS (Section 3.4), best run after (1)
   so wrong-parent poisoning is separable from handoff pacing.
6. MATRIX DEBT: the 100,000-tick row (missed by 5.4 percent), more
   seeds on the supply-proven world (2,000 ticks suffice), and the
   resampling long horizon after the monitor-population growth is
   addressed.

The shape of the whole record, compressed: every instrument that was
actually fed behaved as the theory says -- the band, the clock, the
certificates, the merge, the guard, the exactly-once discipline, the
inheritance walk. Every failure is a starving or a flooding of those
instruments -- routing that never feeds the monitor, a trigger that
feeds acquisition too much, lifecycles that end before the instrument
speaks. The theory's core constructions survived their hardest test;
what needs the author now is not repair of the machinery but rulings
on its supply lines.

--------------------------------------------------------------------------
## 6. Closeout rounds (R10-R14): what was ordered, what was learned
--------------------------------------------------------------------------

After the report above was written, the author capped a short budget
of closeout rounds. Each ran under the campaign's standing discipline
(every change ledgered and flag-scoped or event-content-only; the
default build twin-proven untouched; every claim recomputed from
artifacts by an adversarial judge; deterministic hashing; small runs
of 2,000-8,000 ticks). The tex's authored Matching & Acquisition
section became authoritative during these rounds; every closeout
classification was checked against it, and ruled behaviors were
documented as mechanism findings rather than changed.

THE RUNNER-UP EXPERIMENT (R10-R12, amended R14; full record in
runnerup-monitor-report.md). The author ordered a variant answering
Section 3.1's starvation: instead of pairwise equivalence monitors
starving on the argmax loser's empty stream, directional monitors ask
"is the runner-up adequate on the winner's committed stream" -- no
second stream needed. The variant was built flag-scoped, judged, and
split cleanly in two. The EVIDENCE half works: evidence flows where
the pairwise design starved (zero starved fires against the
comparator's 58 of 58), and the destructive sub-kind guard held on
every run. The VERDICT half was unsound twice -- the prequential
"pool" hypothesis carried a structural self-fit bias no retention
schedule could close -- until the third corrective route (refit the
pooled AND separate hypotheses from recorded outcomes, the certified
path's own forms) passed the bar the judge had set: on the
supply-proven world the refit delivers the certificate path's exact
2-of-2 merge record, both seeds, directly and without detour. The
lasting surprise came from re-judging the variant's original triumph:
the "kind parent" it formed on the three-tier world sits over a pair
the ground-truth oracle marks as the SAME OBJECT re-encountered (a
scheduled lineage duplicate) -- structure the theory says should
simply merge, and which the repaired verdict does merge, directly.
With that evidence withdrawn, no route in the campaign has ever
formed a genuine two-individual kind parent: hierarchy formation is
wholly, and now provably, behind the Section 3.1 commit-routing
ruling.

TRACK 2 -- THE CONTEXT FLOOD (R14; Section 3.2 amended). The
prescribed probe convicted the flood as a cold-start chain: 84-86
percent of births depose an incumbent itself one tick old. The
in-theory floor (defer displacement while the incumbent's evidence
still covers the snapshot at least as well as the flat reference)
was built default-off and measured: births halve, the birth rate
finally FALLS, the floor provably binds at exactly its stated
condition -- and the over-suppression control this report named
fires (own-context recall drops below chance). The confirmation pair
was wall-truncated to ~2,000 ticks, so the two association controls
are underpowered; but the recall breach is significant between arms
and suffices to keep the floor gated. The trigger ruling (Section
3.2 NEXT STEPS -- THEORY) is now the only blocker, with measured
stakes on both sides.

TRACK 3 -- ATTRITION AND CROSSOVER (R13, verified R14; Sections 3.3
and 3.4 amended). The owed forensics ran. Attrition decomposed into
routing starvation (the 3.1 surface), an uncrossable pooled
challenge-death quorum (a per-channel reading recovers +43 percent
of verdicts but breaches the false-verdict budget -- gated, author
grain question), designed decay (now instrumented), and one fixed
bug (member-death closures journaled at tick zero). The crossover
decomposed into an exonerated pair of suspects and one convicted
chain: override births assert eleven-observation own transforms over
better inherited ones, the ruled update then starves their repair,
and retirement cannot reach them -- three ruled behaviors composing
a defect, queued as pacing questions for the theory text.

WHAT THE CLOSEOUT LEAVES. The mechanism specification is as complete
as implementation-side work can make it. Every open defect now
terminates at a named author surface: commit routing (1, 9 -- owns
hierarchy formation), the challenge-death quorum grain (10), the
handoff pacing (11), the context trigger (12), the dissolution
verdict basis (3.3's remaining half), and the standing adopt/reject
batch (Section 4.9). Nothing on this list is further measurable
without a ruling; everything on it has its stakes measured.
