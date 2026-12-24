# Shadow Monitors for Merging -- Design Draft

STATUS: design draft for the author, 2026-08-04, produced by an
adversarial writing process (three independent explorations -- the
mathematics of firing on sameness, the birth direction, and system
integration -- argued against each other; this document is the
synthesis). Nothing here is ruled until the author says so. Every
author-facing choice is a numbered entry in the DECISION REGISTER
(Section 9, prefixed SM-). No tuned thresholds appear anywhere: every
boundary in this document is a declared error rate, a computed evidence
comparison, a reused constant from the existing constants ledger, or a
self-measured fluctuation scale.

RELATIONSHIP TO THE EXISTING ABSTRACTION DESIGN: this document is a
COMPANION to the existing abstraction/consolidation design draft
(research/abstraction-mechanism-draft.md), which remains authoritative
for the hierarchy machinery -- inheritance and recognition under
inheritance, founding states, the fresh-child acquisition ladder,
adoption/eviction, re-hoisting, and the re-accounting discipline. What
this document proposes is the EVIDENCE-AND-TRIGGER layer: what evidence
licenses a structural revision (birth, split, merge, dissolve) and when
it fires. Where the two documents overlap -- the merge trigger and the
dissolution trigger -- this document proposes to supersede that one,
and says exactly where (Section 8). Everything it proposes EXECUTES
through that document's machinery.

All measured figures quoted below come from the empirical validation
campaign's audited record and are summarized inline; nothing requires
opening another document.

--------------------------------------------------------------------------
## 1. The commission, and the idea in one page
--------------------------------------------------------------------------

### 1.1 The author's commission (2026-08-04, verbatim)

"have we considered adding shadow monitors for shadow concepts? we
would track multiple concepts performance over time and see if they
equally predict the same concept?"

"keep our existing abstraction mechanism doc and use an adversarial
writing process to create a new one that proposes shadow monitors for
merging. the shadow monitors should be used for both concepts and
contexts, and you should explore whether it solves the initial day /
night context formulation as well (monitor could detect the new context
where base comparison couldn't). take as many rounds as you need to
fully explore the direction and the issues."

### 1.2 The idea in one page

The theory already owns half of this instrument. Ruling #13 (prediction
monitors: every matched instance carries an accumulating record of how
well its observed behavior conforms to its matched Concept's
predictions; sufficient disconfirming evidence puts identity back in
question) is realized in the matching architecture as an IDENTITY
MONITOR: an always-on sequential test that accumulates prequential
evidence -- each observation scored by the state held BEFORE seeing it
-- that something else out-predicts the committed structure. When its
wealth crosses a boundary set by a declared error rate, identity
reopens: re-arbitration, then reassign or split. That machinery fires
only on DIFFERENCE.

The proposal is its symmetric completion. For a NOMINATED PAIR of
structures -- two Concepts, two Contexts, or a child against its
parent's inherited structure -- let each one SHADOW-PREDICT the other's
observation stream: score every deduplicated evidence event under both
structures' predictives, and accumulate the per-event log-loss
differential over time. Three long-run outcomes:

1. The differential drifts materially, each side better on its own
   population: the challenge DIES, with a distinctness certificate
   ("these are materially different structures", the constructed
   verdict of 2.4), instead of lingering or needing a timeout.
2. The differential drifts in favor of the shadow: the existing
   monitors' territory -- reassign/split pressure, handled by the
   machinery the theory already has.
3. The differential HOVERS AT ZERO WHILE BOTH SIDES BEAT THE FALLBACK
   predictor: sustained predictive interchangeability -- the theory's
   own definition of sameness ("predict the same as each other"), read
   prequentially. This is the new verdict: CONSOLIDATION fires --
   full merge, or hoist-with-overrides, selected by which channels
   certified interchangeable (Section 2.8).

(A fourth long-run STATE reaches no verdict at all: ASYMMETRIC
DIVERGENCE -- one side materially better at home while the other is
only sub-band better at its own home. It closes by decay retirement
alone; Section 7.2 names it.)

And the same instrument, run with a VIRTUAL shadow -- a hypothesis
seeded empty and grown prequentially from the incumbent's own stream --
is the BIRTH direction: sustained evidence that a structure the
ontology does not yet contain out-predicts the incumbent. That
direction was empirically validated in prototype form at the context
tier and solves the day/night formation problem the flat comparison
provably cannot (Section 4).

The grand symmetry, which this document asks the author to ratify or
scope: the existing rule "splits fire only through monitors"
generalizes to ALL structural revisions. Birth, split, merge, dissolve,
and challenge-death become five verdicts of ONE prequential monitor
family -- all anytime-valid, all threshold-free, all spending the same
declared error rates -- and NO structural revision ever fires from a
snapshot comparison of stored records. Record machinery keeps two
subordinate roles it is good at: the one-shot arbitration of WHAT
happens when a monitor fires, and the founding states of new structure
(the existing design's sequential floored replay, unchanged). The
measured record supplies the justification: every defect found in the
snapshot-comparison route -- the record wall that permanently blocks
true-duplicate merges, the split-then-reabsorb churn, the wall that
blocks context birth -- is a case of stored summaries testifying about
history instead of predictions testifying about the world, and each one
is closed by construction, not by patch, when the trigger moves to
forward prediction (Sections 3.4, 4, 6). (Scope note: that churn
closure is complete for the measured artifact class -- emptiness and
wall artifacts; a stationary REAL difference below the pair's own
band sits where the split and merge nulls overlap, and closing THAT
residue needs the coherence ruling SM-24 -- whose one closure that
survived review, band-share, re-prices part of the split side;
worked in 2.9.)

--------------------------------------------------------------------------
## 2. The equivalence monitor, exact
--------------------------------------------------------------------------

### 2.1 Setting and notation

A nominated pair (A, B): two structures of the same tier, each with
committed edge state (Beta presence counts; Normal-Gamma value laws
with posterior-predictive Student-t densities; transform outcome
statistics keyed by context). Observations arrive on two ATTRIBUTED
streams:

  stream_A = the deduplicated evidence events of instances committed
             to A;
  stream_B = same, for B.

"Deduplicated" is the theory's existing evidence-event rule, applied
unchanged: per encounter, the first binding of each feature or
relationship type counts once; for behavior, the first resolution of
each transform type counts once, plus at most one further increment per
type when the outcome changes to a value bucket (a bin of
distinguishably-different outcomes, width = the coarser of the
channel's quantization step and its noise floor) not already scored
this encounter. Dwell on a constant behavior contributes exactly ONE
event regardless of duration. Section 2.7 treats what this rule means
in the equivalence direction, including its one hard dependency.

For an event o on either stream, three log predictive scores:

  l_A(o) = log predictive density/mass assigned to o by A's structure
  l_B(o) = same, by B's structure (shadow-predicting when o is on
           stream_A, and vice versa)
  l_0(o) = same, by the fallback -- the background/base-measure
           predictor matching already prices novelty against (innate
           base rates for presence; base measure 1/R_f for values)

and three derived per-event quantities:

  d(o)   = l_A(o) - l_B(o)     the DIFFERENTIAL
  m_A(o) = l_A(o) - l_0(o)     A's MARGIN over fallback
  m_B(o) = l_B(o) - l_0(o)     B's MARGIN over fallback

All are bounded: every per-event log-ratio in the theory is floored
below by log(1 - crit) (occlusion never disqualifies; no infinities)
and capped above by the log of the base-measure ratio at sensor
resolution. Write c for the COMPUTED per-event range bound (~5 nats
in the worked regimes, the criteriality-ceiling scale); whether c
enters only a validity correction or sets the firing clock itself is
exactly the null-scope choice of 2.5 [SM-3].

SHADOW FORM [SM-4]. When B scores stream_A, which state does it use?
Recommended: LIVE-COMMITTED CROSS-SCORING -- B scores each stream_A
event with its CURRENT committed state, the state B's own committed
stream maintains under ordinary sculpting and forgetting. No
monitor-private predictive state exists; the monitor holds only its
wealths, its band, and provenance. Validity is untouched: B's
committed state is determined by strictly past events, so the bet is
previsible. The equivalence claim becomes "B, as it actually is and
actually continues to learn from its own experience, predicts A's
population as well as A does" -- interchangeability of the committed
structures themselves.

Two rejected poles, each killed by a worked anti-case:

- FROZEN AT NOMINATION (the identity monitors' null convention):
  valid, but it walls off YOUNG true duplicates. Two newborns founded
  one datum apart hold one-datum predictives whose founding-noise
  separation a frozen shadow preserves for the monitor's whole life;
  the measured record shows young same-kind duplicates refusing to
  pool on exactly such founding-grain artifacts (~+10 nats
  anti-pooling at age zero, against only +0..+3 nats of newborn
  behavioral signal). Under live-committed scoring the same
  separation washes out at the sculpting rate as each side's own
  stream accrues, and the hover verdict becomes reachable on
  ordinary evidence.
- PREQUENTIAL OVERLAY (a scratch copy of B, seeded from B's committed
  state at nomination, that learns from stream_A as it scores):
  rejected because it tests the wrong thing. An overlay converges to
  WHATEVER population it scores within a few tens of events,
  regardless of what B is -- so a genuinely divergent YOUNG pair (the
  measured appearance-identical mimic kind) would clear all four
  corners of 2.4 in ~40 events and falsely consolidate. The overlay
  measures whether the stream is learnable, not whether the
  structures are the same; the only thing that would protect a
  mature pair from it is sculpting inertia -- an undeclared quantity
  doing tuned work -- and an overlay that keeps accumulating as its
  monitor lives is itself a relocation of the ripeness disease into
  monitor state.

Live-committed scoring dissolves both anti-cases with one rule: each
structure converges to ITS OWN population's truth, so true duplicates
converge together (hover) and divergent pairs converge apart (drift),
young or old. The price, stated: young pairs certify more slowly than
an overlay would allow, because founding noise decays at the
sculpting rate instead of being paid off in one cold start. The real
committed B is NEVER sculpted by shadow-scored events -- cross-scoring
is read-only [SM-6]; the only prequentially grown state in the family
is the birth direction's virtual shadow (Section 4), which is scratch
under its monitor's lifecycle. Contamination pin in Section 7.

### 2.2 Why sameness must be an interval null

An e-process -- a nonnegative wealth process whose expectation cannot
grow under its null hypothesis, so that by Ville's inequality the
probability it EVER crosses log(1/alpha) under the null is at most
alpha -- can only certify REJECTION of its null. A test that fires on
sameness must therefore put DIFFERENCE in the null: firing means
"non-equivalence is rejected". But the point null "drift of d is
exactly zero" has an empty complement-interior -- no finite evidence
distinguishes drift 0 from drift epsilon for all epsilon -- so the
firing null must be an INTERVAL:

  H_neq : |E[d | past]| >= Delta     (a material difference exists).

The time quantifier is part of the certificate and must be stated:
each directional null asserts its drift bound AT ALL TIMES (the
wealth is a supermartingale only under laws whose conditional drift
stays outside the band at every event), so firing rejects "materially
different, time-uniformly", and the certificate reads: no
TIME-UNIFORM material difference between A and B as large as Delta.
That is strictly weaker than "any persistent difference is smaller
than Delta" -- a difference material in some epochs and absent in
others is outside the null and is not excluded by the crossing (the
nonstationary case of 7.1). This is also the honest semantics of the
verdict: the theory's sameness is not "identical parameters"; it is "no
difference the predictions can resolve". The interval null is that
definition formalized, and the entire no-tuning question concentrates
in one place: where Delta comes from.

### 2.3 The band Delta: anchored to predictive spread, not tuned

Adopted construction [SM-2]: Delta_t is the SELF-MEASURED fluctuation
scale of the differential AROUND ITS OWN RUNNING MEAN -- the running
CENTERED mean absolute deviation of d: with dbar_(i-1) the running
mean of the differentials seen before event i, accumulate
|d_i - dbar_(i-1)| and take its running average over strictly past
events. Both accumulators are previsible (computable before the
current event), and both decay on the SAME effective-evidence
schedule as edge statistics -- the estimator has the theory's
ordinary clock, so a young transient inflates the band only until
forgetting washes it out, never permanently. This is the same
self-measured-scale idiom the theory already uses for its hysteresis
dead zones. No new constant enters.

Two conventions belong to this anchor and are owned in the register
rather than left implicit [SM-2]. UNIT: Delta_t is 1.0 times the
centered MAD. The multiplier is a unit CHOICE, not a measurement,
and it does real work -- it fixes the Ville-protected zone at
standardized drift >= 0.798 and sets the ~27-event clock of 2.6
(both under the model-scoped null reading of 2.5);
declaring it is what makes the no-tuning claim exact (no free
constant, one declared convention). INITIALIZATION: both accumulators
are undefined before past events exist; until they carry real
evidence they are seeded, IN NATS, at the differential fluctuation a
noise-floor-sized separation would produce: by this section's
identity below, a separation of one noise floor at predictive scale
s gives sd[d] = floor/s, so the seed is 0.798 x floor/s nats, with
s the LARGER of the two members' committed predictive scales when
they differ at nomination (exactly the young-pair founding-noise
regime the seed exists for; the larger scale gives the smaller,
conservative seed band) -- the
accumulators live in nats, and this is the stated translation from
channel units, the same floor discipline every edge's variance obeys
-- so the band on
a young pair is floored, never zero or undefined, and the seed
decays out on the ordinary schedule as measured fluctuation accrues.

Centering is load-bearing, not cosmetic. The band's job is to measure
FLUCTUATION so that the null "drift at least one band" retains its
meaning; an uncentered mean of |d| absorbs the drift itself, so under
a persistently one-sided differential the band rises to meet the very
difference under test and the directional nulls of 2.4 hollow out to
near-emptiness (only pointwise one-signed laws would still satisfy
them). Worked consequence of the uncentered variant, recorded as its
rejection: a pair with standardized drift exactly AT the band would
fire the equivalence wealth in ~240 events, and the opposite-behavior
anti-case of 3.2 (standardized drift 1.74) in ~13,000 -- the
instrument would eventually merge exactly what it exists to keep
apart, and the Ville protection claimed in 2.6 and 3.2 would attach
only through the fallback guards. All arithmetic in this document
uses the centered band.

Why this anchor is right and not merely convenient: for two Gaussian
predictives with means mu_A, mu_B and common scale s scoring data
x ~ N(mu*, s),

  E[d]  = (mu_A - mu_B)(mu* - (mu_A + mu_B)/2) / s^2
  sd[d] = |mu_A - mu_B| / s

-- drift and fluctuation carry the SAME separation factor. Anchoring
Delta to the fluctuation makes the equivalence question SCALE-FREE
("is the standardized drift small relative to 1"), which is what makes
the firing time dimension-free in 2.6. Further rejected alternatives,
recorded: the uncentered mean of |d| (above);
a posterior-standard-error anchor (shrinks to zero as evidence
accumulates, so equivalence becomes unreachable for any microscopic
difference while the differential's noise does NOT shrink -- power
collapses); a fixed fraction of predictive scale (a tuned constant by
another name); the range bound c (a worst-case cap orders of magnitude
above typical fluctuation -- would merge nearly everything).

Honest caveat, stated once: Delta_t is data-dependent, so the
certificate is band-relative -- "no persistent difference larger than
the pair's own measured resolution", not larger than a pre-registered
epsilon. The verdict certificate records the terminal band value
alongside the wealths, and sub-band persistent differences ARE
consolidated (priced, slowly, reversibly -- worked in 3.3;
"reversibly" at ordinary evidence prices under SM-24(c) only --
under the recommended SM-24(a) band-share, reversing a sub-band
consolidation requires above-terminal-band evidence). The author
should own that semantics: the theory merges what its predictions
cannot distinguish.

### 2.4 The six-wealth construction, per stream

Split H_neq into two one-sided nulls and run one e-process against
each, plus two GUARD wealths:

  W_plus  : against "E[d | past] >= +Delta_t"  (A materially better)
  W_minus : against "E[d | past] <= -Delta_t"  (B materially better)
  W_0A    : against "E[m_A | past] <= 0"       (A no better than
                                                fallback)
  W_0B    : against "E[m_B | past] <= 0"       (B no better than
                                                fallback)

The guards need no band: "better than the fallback at all" is the
correct null, because the fallback is the theory's own zero point for
structure. THE CONSOLIDATION VERDICT fires when

  min( W_plus, W_minus, W_0A, W_0B ) >= log(1/alpha_e)

ON BOTH STREAMS. The min of e-processes against a union null is itself
valid at level alpha with NO internal budget split (any law in the
union makes at least one component a supermartingale, and the min is
below it pointwise -- Ville applies). Firing rejects the four-way
union "A materially better, or B materially better, or A useless, or B
useless", whose complement is exactly "interchangeable, and both carry
real predictive content".

Two clauses are load-bearing and were each forced by a worked
anti-case:

- BOTH-BEAT-FALLBACK. Two junk structures that both predict badly have
  d hovering at zero for free. Worked: both predict a channel at 0.5
  with scale 0.08 while the truth sits at 0.9; margins run about -10
  nats/event; the guard wealths collapse toward zero and the verdict
  is unreachable. Equally wrong is not equivalent; the guard is two
  more corners of the same union null, not a patch.
- MUTUAL, PER-STREAM [SM-5]. A pooled differential over both streams
  is structurally wrong: for a pair predicting opposite values of one
  channel (curl +0.14 vs -0.14 at noise 0.08 -- a 3.5-sigma
  separation that must NOT merge), d runs +6.1 nats/event on stream_A
  and -6.1 on stream_B; balanced streams pool to ZERO drift and a
  pooled test would hover. Therefore the quadruple runs separately on
  each stream, and the verdict requires both minima over the
  boundary: B must predict A's population as well as A does, AND
  vice versa. This is the mathematical form of the commission's
  "equally predict the same concept".

THE DISTINCTNESS SIDE [SM-21]. The four wealths above can only
certify one verdict: they reject "materially different, or useless".
They CANNOT certify the opposite. On a truly interchangeable pair
BOTH W_plus and W_minus grow (both material-difference nulls are
false there), so a directional wealth crossing says nothing about who
wins, and reading a W_minus crossing as "challenge dead" would need a
tie-break rule -- a threshold. Guard collapse is not a stopping
verdict either (a wealth near zero is a state, not a certificate).
Two further e-processes therefore complete the verdict set -- same
betting form (2.5), same band:

  D_plus  : against "E[d | past] <= +Delta_t"   (payoff d - Delta_t;
            grows iff A out-predicts B by MORE than the band)
  D_minus : against "E[d | past] >= -Delta_t"   (payoff -Delta_t - d;
            grows iff B out-predicts A by more than the band)

per stream, and per channel (2.8). These are the DISTINCTNESS
instruments: D_plus crossing on stream_A certifies "A materially
out-predicts B on A's own population"; D_minus on stream_B certifies
the mirror. The full pair-level verdict set:

  CONSOLIDATION:   min(W_plus, W_minus, W_0A, W_0B) over the boundary
                   on BOTH streams (as above).
  CHALLENGE DEATH: each side certified materially better AT HOME --
                   D_plus crosses on stream_A AND D_minus crosses on
                   stream_B. The pair is certified materially
                   different; the monitor closes with that
                   certificate. (A false distinctness requires BOTH
                   crossings, and P(both) <= P(either) <= alpha, so
                   it is bounded by the same alpha with no budget
                   split; the two crossings are dependent, and no
                   independence is needed or claimed.)
  CROSS-FIRE:      a D wealth crosses in the FOREIGN direction (B
                   materially better on A's own stream, or vice
                   versa) -- the existing identity-monitor territory;
                   handed to the re-arbitration family
                   (reassign/split), as always.

Every closure route in 2.9 is one of these three, a member's
structural death, or decay retirement -- no monitor is ever left in
an undefined state, and nothing "leaks" toward consolidation by
default, because consolidation is only ever the two-stream
four-corner crossing.

### 2.5 Betting form, validity, and the null-scope choice it forces

Each wealth is a betting supermartingale: per event, a factor
exp(lambda X - phi(lambda)) with X the bet payoff (e.g.
Delta_t - d(o) for W_plus, d(o) - Delta_t for D_plus), lambda mixed
over by Robbins's normal
mixture so that NO learning rate or bet size exists. The variance
accumulator is the running empirical variance of past payoffs, floored
by the same noise-floor discipline every edge obeys. Everything is
measured or derived; nothing is tuned. The mixture's price is a
(1/2) log t term -- a few nats at firing scale, included in the
worked numbers.

THE VALIDITY GAP, found in adversarial review and owned rather than
papered over [SM-3]. The form above is a supermartingale under a
null whose conditional laws are LIGHT-TAILED (sub-Gaussian) at the
self-measured payoff scale. It is NOT a supermartingale under the
bare nonparametric interval null of 2.2. Counterexample, worked: a
null member satisfies E[d | past] = +Delta by mixing a drift-zero
body (probability ~1 - Delta/c) with mass ~Delta/c at the extreme
differential +c. The variance accumulator, fed by the quiet body,
calibrates the bet to the small measured scale, and against that bet
the contaminated law's one-event factor has expectation ~1.75 > 1 in
the worked corner -- the wealth GROWS in expectation under its own
null, and the claimed Ville bound fails. Nor is this fixable by a
cleverer bet: against the full nonparametric null the achievable
growth under any alternative is capped by the smallest divergence
from any null member, and the contaminated members drive that
infimum down to ~Delta/c nats per event. Any construction valid
against 2.2's null verbatim therefore fires in on the order of the
boundary times c/Delta events -- the per-event range sets the CLOCK,
not just a correction term.

The register choice this forces [SM-3] -- three readings of the null:

(i) MODEL-SCOPED NULL (recommended as the operational trigger):
    declare the directional nulls of 2.4 over conditional laws
    sub-Gaussian at the self-measured payoff scale -- the same model
    scope the theory's own predictives live in. The
    variance-adaptive form is then valid as stated and the ~27-event
    clock of 2.6 stands. The narrowing is real and the certificate
    must declare it: a rare-extreme differential -- quiet almost
    always, catastrophic on a ~Delta/c sliver of events -- is a
    material difference this reading's certificate does NOT exclude.
(ii) NONPARAMETRIC NULL, RANGE-ADAPTIVE BETS: keep 2.2's null
    verbatim and bet against a previsible PAIR-SPECIFIC range bound
    (the running maximum of past |payoff|, floored). Valid against
    everything the null contains, at the capped clock: t* ~ 100-110
    events per stream at the measured pair-specific ranges of the
    worked regimes, ~1100 events at the global range floor (c ~ 5
    nats). The clock then carries the pair's range-to-noise ratio,
    and the scale-free headline of 2.6 fails.
(iii) BOTH, LABELED: the model-scoped wealth as trigger, the
    nonparametric wealth as the unconditional certificate -- a
    natural pairing with this document's reversibility discipline
    (reversible edits on (i)-crossings; destructive merges wait for
    (ii)-crossings), at the price of two clocks to govern.

CONVENTION, stated once and used everywhere: every clock quoted in
this document is a reading-(i) clock. Under reading (ii), multiply
by the pair's range-to-noise factor (roughly 4x in the worked
regimes, ~40x at the global range floor) -- and every clock RACE
must be RE-DERIVED, not merely rescaled, because races compare this
family's clocks against external clocks that do not move with it:
the split/consolidate oscillator periods of 2.9/SM-24, the decay
race of 7.5/SM-25, the tenure cadences of Sections 4-5, and the
encounter-boundary supply arithmetic of 2.7 can all change their
verdict of which side wins if the equivalence clock slows fourfold
or more. The BIRTH direction is untouched by all of this: its wealth
is a pure likelihood ratio (challenger mixture over frozen
incumbent), an e-process under its null by construction, with no
betting form, no band, and no range dependence -- the verified
figures of Section 4 stand as measured. One conditional import runs
the OTHER way: if SM-24's band-share closure is adopted (2.9),
split-side challenges against consolidation-born structures acquire
this same betting form and inherit this null-scope choice, and the
split side's pure-LR status is scoped to structures carrying no
consolidation certificate.

A guard correction from the same review, itself corrected once: a
betting wealth cannot collect the raw margin (~1.8 nats/event,
which earlier drafts divided into the boundary); it collects the
standardized-squared betting rate, and the standardization must be
exhibited, not assumed. At the worked margins -- E[m] ~ 1.80 with
Var[m] = Var[z^2/2] = 0.5 for a Gaussian predictive against the
uniform fallback -- the standardized margin is ~2.5 and the
reading-(i) rate is ~2.5^2 / 2 ~ 3.2 nats/event, so the guards
clear in ~3-6 events. (An intermediate draft quoted ~0.33
nats/event and ~21 events; that is the reading-(ii) range-capped
rate, mislabeled under this document's every-clock-is-reading-(i)
convention.) Under either reading the guards are never the binding
clock for a genuinely useful pair. The distinctness clocks inflate
mildly over their raw rate (mixture and variance-estimation costs
on top of the (rho - 0.798)^2 / 2 rate): ~20-25 events at the 3.2
anti-case drift.

Variance adaptivity remains mandatory under reading (i), not a
refinement: for the true-duplicate case below, betting against the
measured fluctuation yields ~0.31 nats/event and a ~27-event
crossing; betting against the worst-case global range yields ~3e-5
nats/event and a ~200,000-event crossing. What reading (ii) buys
with its slower clock is validity against the contaminated laws, at
pair-specific rather than worst-case cost [SM-3].

Validity is anytime: under the DECLARED null scope each wealth is a
nonnegative supermartingale, so monitoring may pause, resume, or be
consulted at arbitrary data-dependent times (Ville covers every
stopping rule). Nomination at a stopping time restarts wealth at 1
and is valid conditionally on the nomination event; what nomination
inflates is the COUNT of monitors ever opened -- the alpha budget of
2.9. The guarantee is model-scoped exactly as the identity monitors'
is -- doubly so under reading (i), and the certificate says so: the
null concerns the ATTENDED, deduplicated stream, under the declared
tail scope; attention policies correlated with the differential can
bias realized error rates -- the same declared gap, now symmetric.

### 2.6 The firing time -- scale-free under the model-scoped null

Shape note, owned once for the whole document: 0.798 is the
MAD-to-sd ratio of a GAUSSIAN, and every 0.798-bearing constant
quoted anywhere in this document is a Gaussian-differential figure.
The band itself is self-measured, so no VALIDITY claim depends on
the shape assumption; the quoted constants do, and non-Gaussian
channels move them -- a differential linear in z^2 (the
decay-widening case of 7.5) has MAD/sd = 0.684, and a presence
channel's two-point differential has its own ratio. Worked numbers
below are Gaussian-case figures.

For a truly interchangeable pair, the self-measured band converges to
the mean absolute deviation of the centered differential, ~0.798 of
its standard deviation, and the equivalence bet's expected log-growth
per event is

  g = (0.798)^2 / 2 ~ 0.318 nats/event -- INDEPENDENT of the
      channel's scale (the fluctuation cancels against the band).

With boundary log(1/alpha_e) = 6.91 nats (alpha_e = 1e-3, the
declared-rate convention used throughout the measured record) and the
mixture cost:

  t* ~ 27 deduplicated events per stream -- a reading-(i) clock
      (2.5). Under the nonparametric reading (ii) the same crossing
      costs ~100-110 events per stream at measured pair ranges
      (~1100 at the global range floor), and the scale-independence
      is lost: the clock carries the pair's range-to-noise ratio.

HEADLINE, scoped to what it clocks AND to its null reading: under
the model-scoped null of 2.5, a truly interchangeable pair's
pair-level TRIGGER arms after roughly THIRTY distinguishable
agreement events per direction, POOLED across channels -- at any
channel scale, for any pair, with no constant anywhere in the
mechanism. Both scoped properties (the clock and its
scale-freeness) are properties of reading (i); reading (ii) trades
them for unconditional validity. Full merge runs on the per-channel
clock of 2.8 (~27
events of EACH exercised channel, roughly one multiple of t* per
channel); the two clocks are kept distinct throughout this
document. (The guard wealths grow at the standardized-squared
betting rate on the margin -- ~3.2 nats/event at the worked
standardized margin of ~2.5 (2.5), NOT at the raw 1-2 nats/event
margin itself -- and clear in ~3-6 events: well ahead of the
equivalence clock and never the binding clock for a genuinely
useful pair. Under reading (ii) the rate is range-capped to ~0.33
nats/event, ~21 events -- still never binding.) A pair with true
standardized drift rho below the band still merges, later -- growth
(0.798 - rho)^2 / 2, e.g. ~215 events at rho = 0.5 under the same
mixture-cost convention as the t* ~ 27 headline -- so
sub-resolution differences are priced with TIME instead of a cutoff.
A pair with drift AT or ABOVE the band sits inside a directional
null, so a false consolidation there is a probability-alpha_e event
by Ville under the declared null scope -- bounded, not merely slow;
this is exactly the property
the centered band was pinned for (2.3), carrying the tail-scope
caveat of 2.5 under reading (i). The distinctness side has its
own clock: at the 3.2 anti-case's drift (rho ~ 1.74) the D wealths
grow at ~(rho - 0.798)^2 / 2 ~ 0.44 nats/event and cross in ~20-25
events per stream (mixture and variance-estimation costs included),
so challenge death arrives on the same timescale
as consolidation, not slower.

### 2.7 Deduplication, dwell, and the encounter-boundary dependency

The pair monitor consumes the SAME deduplicated event stream the
identity monitors score -- no second extraction. The dwell honesty the
split side enforces is now symmetric: being equally right about a
constant behavior for 500 ticks is ONE equivalence increment, so
agreement cannot ratchet a merge any more than a sustained single miss
can ratchet a split. A new encounter re-arms every key, honestly:
separate encounters are separate draws from the population the
structures claim to predict. In world terms, t* ~ 30 events means
about thirty DISTINGUISHABLE agreements per direction -- distinct
bindings, distinct outcome buckets, or repeated buckets across
distinct encounters (the trigger clock; full merge is governed by the
per-channel clock of 2.8). The monitor is persistent (attached to
the pair, not to a chain), so accumulation across encounters needs
no rollup: the same four wealths simply continue.

THE DEPENDENCY, stated honestly [SM-9]. The evidence rule presumes an
encounter BOUNDARY, and the theory has not yet ruled what ends an
encounter. The measured record shows the two grammatical readings of
the dedup clause ("at most one further increment per type") diverge
~30x in monitor evidence supply when encounters never end: the strict
reading caps a monitor's lifetime evidence at about a dozen events
under a single immortal encounter -- BELOW even the reading-(i) ~27,
and further below the nonparametric clock of 2.5 -- so under
that regime the consolidation verdict can never fire even on an
identical pair. Under bounded encounters the readings barely differ
and re-arms supply events freely. The equivalence monitor therefore
does not merely prefer a ruled encounter boundary; its firing
guarantee is CONDITIONAL on encounters ending. This direction adds
independent weight to ruling the encounter boundary (already the open
item that most governs the split side), and one ruling discharges both
directions at once.

Dedup also bounds the CLAIM: a pair that agreed on the five buckets
ever visited is certified interchangeable ON THE VISITED SUPPORT.
Channels carrying committed structure that never produced a monitored
event contribute no wealth either way; the execution rule treats them
conservatively (2.8), and the certificate records the exercised
support alongside the wealths and the band.

### 2.8 Firing: per-channel certificates, and merge vs hoist

Every wealth is a sum of per-event increments, and every event belongs
to one CHANNEL (a feature type, a relationship type, or a transform
type under a context key). Keep the six wealths PER CHANNEL as well
as in aggregate [SM-10]. Each exercised channel likewise carries its
OWN band accumulators -- the centered-MAD pair of 2.3, self-measured
on that channel's own events, same construction, same seed rule -- so
per-channel wealths bet against per-channel bands, never against the
pair-level aggregate (the 4.4 Phase 2 arithmetic presumes exactly
this). Each exercised channel is then in exactly one
certified state:

  SHARED    -- its own min-of-four cleared the boundary ON BOTH
               STREAMS (interchangeable and useful on this channel;
               the same mutual quantifier as the pair-level verdict.
               A starved pair -- one stream empty since nomination,
               SM-22 -- therefore can never compose an all-SHARED
               ledger, so SM-23's full-merge precedence cannot be
               read into collision with SM-22's reversibility cap);
  DIVERGENT -- a distinctness wealth (D_plus or D_minus, 2.4) cleared
               the boundary (one side materially better here);
  DEAD      -- both sides certified materially WORSE than fallback
               here: the guards' mirror e-processes -- against
               "E[m_A | past] >= 0" and "E[m_B | past] >= 0", the
               same betting form -- both cleared the boundary. The
               mirrors run PER CHANNEL ONLY (no pair-level mirrors
               exist), pooled across both streams: each margin is a
               one-place fact about one structure, so no stream
               quantifier is needed.
               (Rejecting "E[m] >= 0" certifies a negative margin,
               not merely "no better"; a channel sitting exactly at
               fallback rejects neither mirror and rides OPEN
               indefinitely -- harmless, since OPEN and DEAD route
               identically at execution.)
  OPEN      -- no certificate yet.

Per-channel resolution is what turns the monitor from a merge test
into an ABSTRACTION test, and it closes three traps at once: (i) one
genuinely divergent channel (flee vs approach) that DOMINATES the
aggregate would hold the pair-level differential off zero and discard
the appearance channels' certified interchangeability; (ii) the same
channel SWAMPED by many agreeing channels would be diluted out of the
aggregate entirely, and a pair-level-only verdict would blind-merge
over it; (iii) a scalar differential can hover at zero while A wins
channel 1 and B wins channel 2 in equal measure -- compensating
channels masquerading as interchangeable. With per-channel
certificates, case (i) hoists, case (ii) hoists too (the DIVERGENT
certificate survives dilution because it is accumulated on its own
channel), and case (iii) adjudicates to separation or partial
pooling, never to blind merge.

THE EXECUTION RULE [SM-11]. First, an authority clarification that
issue 4.4 makes load-bearing: the pair-level crossing is a TRIGGER
only -- it opens adjudication, and execution reads the per-channel
ledger. And the ledger BINDS the arbitration of 6.1 on certified
support: a channel certified SHARED must pool, a channel certified
DIVERGENT must remain a child or override, and the record's shape
freedom covers only the OPEN and unexercised residue, DEAD routing,
and founding detail [SM-23]. In particular, AGGREGATE DILUTION -- many SHARED channels
swamping a few divergent ones in the pair-level differential -- can
only hasten adjudication, never produce a full merge, because full
merge requires the all-SHARED per-channel condition below.

TWO CLOCKS, kept distinct. The pair-level wealths pool increments
across all channels, so the t* ~ 27 of 2.6 counts POOLED events; a
per-channel wealth accrues only on its own channel's events, so a
channel certificate needs ~27 events OF THAT CHANNEL. A pair
exercising several channels therefore triggers well before any
channel certifies: the typical FIRST fire reads an all-OPEN ledger.
Full merge costs ~27 events per exercised channel -- roughly t*
times the channel count in pooled events, i.e. ~15-30 encounters for
a several-channel pair, not a handful. Every "handful" headline in
this document clocks the trigger; every full merge clocks
per-channel.

TOTALITY at an all-OPEN fire. The rule must say what a fire with an
empty certified-SHARED set executes, and the answer is: nothing
structural YET. Such a fire ARMS adjudication and holds the verdict
open; the monitor continues, and execution evaluates as per-channel
certificates arrive [SM-11]. This deferral is not the keep-separate
verdict SM-23 excludes: SM-23 bars the stored RECORD from vetoing a
certified consolidation, and at an all-OPEN fire nothing is yet
certified per channel -- there is no consolidation to veto, only one
still being earned. (A hoist founded on an empty SHARED set would
create a parent holding nothing -- a vacuous edit with no
per-channel basis; deferral is the only total completion of the
rule.)

Execution, evaluated at the pair-level fire and re-evaluated as
certificates arrive -- or, if the PENDING early-hoist path of SM-11
is ever adopted, when the certified-SHARED set grows past the
structural price (below):

- ALL exercised channels SHARED and no committed structure outside the
  exercised support -> FULL MERGE: one structure absorbs the other,
  journaled and invertible, with the existing merge re-accounting
  discipline (ledger masses summed; instance records and episodic
  references re-linked; every move an exact-inverse journal entry).
- SHARED nonempty, DIVERGENT or OPEN nonempty -> HOIST WITH
  OVERRIDES: found a parent holding the certified-SHARED channels'
  pooled state; A and B become children keeping DIVERGENT and OPEN
  channels as overrides. Founding states are the existing design's
  sequential floored replay of the pooled observations under the
  declared priors -- verbatim, unchanged. OPEN defaults to override:
  the reversible placement (a hoist can be completed into a merge
  later by dissolution at ordinary evidence prices; a merge destroys
  the two chains an un-merge would need). DEAD channels route like
  OPEN -- override, the reversible placement -- but are excluded from
  the all-SHARED condition in both directions (a channel certified
  useless on both sides testifies to nothing and must neither block
  nor enable a merge); ordinary forgetting retires their state.
- STRUCTURAL PRICE: a hoist creates one node; a merge destroys one.
  The node price is the same structural currency everything else
  pays -- log(1/p_new), valence-shifted exactly as the novelty
  boundary is. A hoist MAY fire AHEAD of the full pair verdict when
  the certified-SHARED channels' excess wealth (wealth above each
  channel's boundary -- realized, certified predictive saving)
  exceeds the node price. No new constant: evidence-vs-price in the
  ledger's own units. STATUS: this early path is PENDING [SM-11] --
  it spends post-selection e-process wealth as structural currency,
  a bridge flagged for adversarial review in 7.7 -- and until
  adopted, hoists fire only at the pair-level verdict.

The commissioned selector, worked: a pair equal on appearance,
divergent on one behavior channel -- hue and size certify SHARED after
~30 events each (2.6 arithmetic); the flee-vs-approach transform
channel shows drift far above band on both streams and certifies
DIVERGENT in ~20-25 events (the distinctness arithmetic of 2.4/2.6
at the 3.5-sigma separation).
Execution: hoist -- parent holds hue and size; children keep their
behavior overrides. The author's abstraction vision, selected BY the
differential structure, with no partition search: the partition is
read off which per-channel certificates fired.

### 2.9 Alpha budgeting, hysteresis, lifecycle, cost

ALPHA ACROSS PAIRS [SM-7]. Per-monitor validity is 2.5; the
family-wise question is how many pair monitors are ever opened.
Recommended: spend alpha_e per opened monitor, with alpha_e = the
ledger's existing lifetime false-split rate REUSED -- the symmetric
completion spends the same constant on false merges that the split
side spends on false splits; no new ledger entry. Family-wise
accounting is linear and declared, counted per FIRING FAMILY, not per
monitor: each opened monitor carries up to three wealth families that
can move structure -- the consolidation quadruple, the distinctness
pair, and (if adopted) the early-hoist test of 2.8 -- so the declared
bound is expected false structural verdicts <= monitors opened x 3 x
alpha, exactly as the split side declares its k-restarts <= k x
alpha. Per-channel certificates spend nothing extra when they serve
only as arbitration inputs: the WHAT of a firing is a one-shot exact
comparison, not a test. The one place a per-channel wealth fires
structure directly is the early-hoist path, which is why it is
counted as its own family above and stays PENDING under SM-11. The
bound's SCOPE is declared with it: it bounds false structural
VERDICTS, not false certificates. A per-channel certificate that is
individually false (a spurious SHARED on one channel) fires nothing
by itself, but it changes the executed SHAPE -- admitting that
channel into the pooled parent -- and such shape errors lie outside
the family-wise bound and scale with the number of exercised
channels; they are revisable afterward at ordinary prices (override
birth, child dissolution) but are not alpha-controlled, and SM-7
says so. The principled endpoint if pair count ever
dominates the error budget: one global consolidation e-process, an
average of e^(min-wealth) over all open pairs -- one alpha total, at
the price of a ~log(#pairs) boundary tax (~+4.6 nats at 100 pairs,
moving t* from ~27 to ~42 events). Flagged before it can be adopted:
a FIXED-weight average of e-values is an e-value, but the natural
ledger-mass weights move over time, and a time-varying weighting is
not automatically anytime-valid -- the construction (e.g. weights
frozen at each pair's nomination) must be exhibited first.

HYSTERESIS, and its honest limit. No separate dead-zone constant
exists in this family: the boundary crossing plus the re-earn time
IS the hysteresis for pairs the two null families classify the SAME
way. A wrongly-split true duplicate is honestly reversed ONCE -- the
TRIGGER re-arming over ~t* fresh deduplicated events under the
fresh-evidence rule (a consolidation verdict may be decided only on
evidence accrued AFTER the birth or split it would reverse), the
destructive reversal itself waiting on the per-channel clock of
2.8/SM-11 -- each reversal spending alpha;
a split whose difference is real and ABOVE the band accrues
distinctness wealth and dies as a challenge. Oscillation with period
below t* is impossible by construction. But the two null families
OVERLAP, and the overlap is an oscillator a STATIONARY world can
drive: the split side's identity monitors fire on ANY sustained
out-prediction (their null is band-free), while consolidation's null
begins at the band -- so a stationary real difference with
standardized drift in the open interval 0 < rho < 0.798 satisfies
both instruments in alternation. Worked at rho = 0.5: consolidation
certifies in ~215 pooled events (2.6; a reading-(i) clock -- the
cycle exists under either null reading of 2.5, its period
re-deriving under SM-3); the merged structure then
mispredicts each sub-population by KL ~ 0.11 nats/event, which an
instance-monitor shadow accumulates to a re-split in ~80-100 pure
events; the re-split pair hovers sub-band and re-merges -- every
verdict in the cycle true under its own null, the world never
reversing. For sub-band real structure the old churn is therefore
RELOCATED, not cured, unless the two nulls are made coherent, and
the coherence rule is an author decision [SM-24]. The option set
was corrected on review: an earlier draft offered two closures and
claimed both excluded the oscillator by construction; only one
survived.

(a) BAND-SHARE, the surviving closure: a structure born of a
consolidation passes the challenged channel's OWN terminal band
Delta (the per-channel band of 2.8 -- for a multi-channel
structure the pair-level aggregate is not the inherited quantity;
the oscillator arithmetic that justifies band-share is
per-channel) to the split side as the challenger's required
margin, so sub-band structure stays merged and is priced exactly
as 2.3 declares. The
CONSTRUCTION must be stated, because the naive form is invalid:
subtracting the margin inside the split side's pure likelihood
ratio -- wealth exp(sum(d_i - Delta)) -- is NOT a supermartingale
under the banded null E[d | past] <= Delta (Jensen: the
exponential of a conditionally-nonpositive-drift sum still grows
in expectation), so band-share cannot be bolted onto the split
side's existing pure-LR wealth. The sound form is this family's
own banded betting e-process -- the D_plus construction of 2.4
with the inherited terminal band as its band -- run IN PLACE OF
the pure-LR challenger wealth on consolidation-born structures.
Arithmetic at the worked rho = 0.5: the re-split drift is ~0.11
nats/event against a terminal band of ~0.8 nats, deep inside the
banded null, so the re-split leg of the cycle becomes a
probability-alpha event rather than a certainty -- the oscillator
is excluded by construction, within the declared null scope. The
PRICE, declared: on consolidation-born structures the split side
acquires a betting form and with it SM-3's null-scope choice and
clocks; the split side's pure-LR status and verified clocks are
thereby SCOPED to structures carrying no consolidation
certificate (2.5, SM-3). One more owned statement: the inherited
terminal band is a FROZEN certificate constant -- the one
non-decaying scalar in a family where every other statistic decays
or is a declared constant. Freezing is tolerable by a mean-gap
coherence check: for mean-gap differentials drift (k^2/2) and
fluctuation (k) move together, so drift-below-the-frozen-band
approximately coincides with current-sub-band unless the
differential's fluctuation scale drifts materially post-merge --
and sharpening predictives raise drift faster than fluctuation,
so a real difference escapes the frozen band as evidence accrues.

(b) HOIST-FLOOR -- "a consolidation whose evidence is sub-band
everywhere executes as hoist only, never destructive merge" -- is
REJECTED, on three review findings. First, its predicate is not
certifiable: "sub-band everywhere" asks the instrument to
distinguish drift 0 from drift epsilon, the exact impossibility
that forced the interval null of 2.2 -- read literally the clause
covers EVERY consolidation and denies full merge to true
duplicates, contradicting 3.1 and 4.4. Second, it contradicts
SM-23's precedence clause head-on: a sub-band pair consolidates
precisely by certifying SHARED channel by channel, and SM-23
orders that an all-SHARED no-residue ledger admits full merge
ONLY, while this option orders hoist-only on the same
configuration. Third, even granted, it does not exclude the
oscillator: the SHARED channels must pool under SM-23, so the
floor leaves two VACUOUS children -- no override carries the
sub-band difference -- and the child-vs-parent dissolution monitor
sees standardized drift rho' ~ 0.25, hovers at
~(0.798 - 0.25)^2 / 2 ~ 0.15 nats/event, and completes the
destructive merge through the sanctioned dissolution path (3.3,
SM-11) in ~60 events (mixture cost included, per the 2.5
convention), restarting the cycle; flooring dissolution
as well would park permanent vacuous children -- the DECISION-16
configuration this document elsewhere treats as the disease.

(c) Accept the cycle, journaled, as the declared price of
band-relative semantics -- well-defined, conservative, and the
standing behavior if (a) is not adopted.

Under (a) stationary-world oscillation is excluded by construction
at the stated scoping price; under (c) it is priced but real; no
third closure survived review.

NOMINATION [SM-8]. Pairs are nominated, never scanned:
- CO-ACTIVATION: on any input where winner and runner-up both beat
  the reserved novelty hypothesis, nominate that one pair (top two
  only -- bounds the spawn rate by the co-activation event rate,
  regardless of population size).
- NEAR-SPAWN: every acquisition nominates (newborn, runner-up on the
  founding instance).
- SPLIT-CHILDREN, automatically: every bifurcation newborn receives
  an equivalence monitor against its split origin (the dissolution /
  churn instrument, Sections 3.4 and 6).
- CONTEXT TENURE RUNNER-UPS: the tier port, Section 5.
Ancestor pairs are placement questions, not sameness questions: they
route to the child-vs-parent monitor (3.3), never to a peer monitor,
because the ancestor's evidence contains the descendant's. The honest
coverage limit is inherited from the existing design's trigger: true
duplicates that never co-activate are never nominated.

RE-NOMINATION DAMPING [SM-26]. Challenge death closes a monitor; it
does not stop the world. A correctly-distinct pair that remains each
other's permanent runner-up (day and night after Phase 2 of 4.4 are
the canonical case) re-satisfies the co-activation condition at
every closure and would be re-nominated FOREVER. Two consequences
must be owned. Cost: such a pair funds a perpetual monitor, so "the
storm consumes its own fuel" (COST below, 7.3) holds only for pairs
that actually consolidate -- correctly-distinct high-traffic pairs
are permanent fuel. Error, the sharper one: alpha is spent per
OPENED monitor, so serial re-nomination accumulates the
false-consolidation budget linearly over the agent's life. For
siblings distinct on a single channel (dusk vs dawn, k = 1), each
reopening carries ~alpha_e probability of a false all-SHARED
certification and destructive merge; over ~1000 reopenings the
expected count of false destructive merges reaches order one. The
per-monitor Ville bound is intact; a LIFETIME no-false-merge
guarantee does not survive unbounded re-nomination, and earlier
drafts of this document had no damping mechanism at all. Registered
choices [SM-26]: (a) CERTIFICATE-GATED RE-NOMINATION -- a pair
closed by challenge death is re-nominated only when post-closure
evidence contradicts its distinctness certificate (the
certified-DIVERGENT channels' running drift observed back inside the
band -- a previsible screen, not a test), making reopenings
world-driven and finite in a stationary world; (b) GEOMETRIC ALPHA
-- the i-th reopening of the same pair spends alpha_e * 2^-i,
bounding the pair's lifetime false-merge budget by 2 alpha_e at the
price of ever-slower reconsideration of a genuinely changed world;
(c) both. Without one, the linear accumulation stands and must be
declared as the family's lifetime semantics.

LIFECYCLE [SM-13]. Spawn at nomination; persist across encounters and
tenures, updating incrementally on new events only; close on exactly
one of the 2.4 verdicts -- consolidation fire (executed), challenge
death (the distinctness verdict: pair certified materially different;
re-nomination later must spend fresh alpha on evidence accrued after
the closure), cross-fire (handed to the existing re-arbitration
family) -- or on structural death of a member. No timeout
exists and none is needed: challenge death is itself a constructed
verdict (the mutual distinctness crossing of 2.4, with its own
~20-25-event clock at anti-case drift), and a pair
whose traffic lapses has its monitor state decay on the SAME
effective-evidence schedule as edges (the forgetting section's decay
toward the plasticity floor) until retirement -- bounding live
monitors without a cap constant, at the price of inheriting the open
absence-clock ruling. When a member of a live pair is itself merged,
dissolved, or re-parented, the monitor's accumulators re-point or
retire in the same atomic transaction -- monitor state FOLLOWS
ALIASES, added as a normative member of the existing re-accounting
list [SM-14]; the measured campaign's bookkeeping defects all arose at
exactly such structure-movement moments.

COST. Per pair: NO monitor-private predictive state (live-committed
cross-scoring reads the counterparts' own structures), O(1) update
per scored event, twelve wealth scalars (six per stream; the
DEAD-certification mirror e-processes of 2.8 run per channel only,
never at pair level, so the pair-level count stays twelve) plus
per-channel wealths on exercised channels (the six of 2.8 plus the
two DEAD mirrors, and each channel's own band accumulators), the
pair-level band accumulators, and the provenance tag. Differential increments are FREE on
co-activation events (matching already computed both scores); the
added cost is cross-stream scoring while the monitor lives -- one
extra structure evaluation per event, proportional to the pair's
actual traffic, never to ontology size. Consolidation verdicts REMOVE
nodes, so a storm of near-duplicate monitors consumes its own fuel
(Section 7) -- for the consolidating population; the
permanent-runner-up residue is SM-26's subject.

--------------------------------------------------------------------------
## 3. Worked concept-tier cases
--------------------------------------------------------------------------

Throughout: alpha_e = 1e-3 (boundary 6.91 nats); a unit-range
continuous behavior channel with noise scale s = 0.08; fallback
density 0.5 on the signed range; mature Gaussian predictives
(Student-t corrections second-order at these magnitudes).

### 3.1 True duplicates MUST merge -- and the record wall is immune

The measured flagship: a pair of concepts for ONE true individual,
split by the learner's own earlier churn. The snapshot record
comparison shows a +160-nat BEHAVIORAL anti-pooling wall on this pair
while feature evidence votes -70 nats PRO-merge -- the wall is an
artifact of transform statistics accumulated under the learner's own
splits, reassignments, and asymmetric commit histories, and it was
measured to GROW with pair age. Meanwhile the pair's CURRENT
predictives are nearly identical -- an ILLUSTRATIVE assumption,
labeled as such: the campaign recorded the wall, not posterior
snapshots, and near-identity of the live predictives is inferred from
both structures tracking one individual's readings, not measured. Say
mu_A = +0.138, mu_B = +0.141. The wall-immunity conclusion below
inherits this assumption; where churn instead left genuinely
different posteriors, the override path at the end of this section is
the operative route.

Per stream event (truth ~0.14):

  E[d] ~ +0.0002 nats (negligible)     sd[d] = 0.003/0.08 = 0.0375
  band -> 0.798 x 0.0375 ~ 0.030       margins m_A ~ m_B ~ +1.80

W_plus and W_minus each grow ~0.31 nats/event, crossing at ~27
POOLED events per stream (reading-(i) clocks throughout this
section, per the 2.5 convention); the guards cross in ~3-6 events
at the reading-(i) betting rate of 2.5 (~21 under the range-capped
reading (ii)). That
crossing is the TRIGGER (2.8). The full merge waits on per-channel
SHARED certificates -- ~27 events of each exercised channel -- so
for this pair's several channels the merge completes after roughly
27 x (channel count) pooled events per stream: ~15-30 encounters.
VERDICT: trigger armed within the first handful of encounters; full
consolidation on the order of fifteen to thirty. The +160-nat wall
never enters: the monitor scores forward
predictions only, and history reaches it only through the current
committed posteriors -- which the churn left nearly identical -- and
through forward events. The immunity has a second dependency, made
explicit by review: the arbitration a fire opens re-scores the
RETAINED RECORDS, where the wall still lives, so the wall stays out
only because the certificate pin of 6.1/SM-23 BINDS that
arbitration on certified support. Without the pin it could lawfully
answer parent-with-children at every fire and re-park the wall as a
permanent shape veto -- a parent over two vacuous children whose
dissolution fire consults the same record again. Where churn HAS left genuinely different
posteriors on some channel, that channel shows real forward
directional drift, lands in the override set at a hoist instead of
blocking the whole merge, and decays toward the shared truth under
ordinary sculpting until the child-dissolution monitor (3.3) completes
the merge. The wall degrades from "permanent block" to "an override
channel with a decay path".

### 3.2 Behavioral sub-kinds MUST NOT merge (stay apart / hoist)

Opposite-behavior pair: mu_A = +0.14, mu_B = -0.14, s = 0.08; the
pair is mature, so live-committed cross-scoring uses predictives at
those means. Per stream_A event: E[d] = +6.1 nats/event, sd[d] = 3.5,
centered band -> 0.798 x 3.5 ~ 2.8; standardized drift
rho = 6.1 / 3.5 ~ 1.74, well ABOVE the band. So the directional null
"E[d | past] >= +Delta_t" is TRUE: W_plus is a genuine
supermartingale on this pair, and the probability of a false
consolidation EVER firing is <= 1e-3 by Ville under the declared
null scope of 2.5, directly through the
directional corner -- the property the centered band was pinned for
(2.3; under the rejected uncentered band this pair would have merged
in ~13,000 events). Meanwhile the distinctness wealth D_plus grows on
stream_A at ~(1.74 - 0.798)^2 / 2 ~ 0.44 nats/event and crosses in
~20-25 events; its mirror D_minus crosses on stream_B; CHALLENGE
DEATH is certified and the monitor closes with a distinctness
certificate. Independently, B's margin on stream_A is ~-4.3
nats/event, so the guard W_0B collapses toward zero. Three
independent mechanisms hold the pair apart -- a true directional null
(Ville), a constructed distinctness verdict with its own clock, and a
guard collapse -- and none of them is a threshold.

If the same pair is instead equal on its appearance channels, those
channels certify SHARED at the 3.1 rate while the behavior channel
certifies DIVERGENT in ~20-25 events, and the execution rule hoists
(2.8): the sub-kind structure is EXTRACTED, not suppressed.

The honest boundary case: a persistent difference at HALF the pair's
resolution (rho = 0.5) merges after ~215 events (the 2.6 convention,
mixture cost included), at a per-observation predictive cost of
~rho^2/2 in squared standardized units -- below what the pair's own
predictions can resolve -- and the hoist path keeps the edit
reversible (at ordinary prices under SM-24(c); under SM-24(a),
reversal requires divergence above the inherited terminal band).
This is the priced, declared behavior of an interval
null (2.3), with one caveat now living in 2.9: unless the split
side's null is made coherent with the band (SM-24's band-share
closure, at its stated split-side validity price), this sub-band
merged pair is re-splittable by the band-free identity monitors and
the pair can oscillate.

### 3.3 Dissolution: the parent shadows the child

The existing design already accumulates a one-sided prequential
differential for overrides: child's local predictive vs the inherited
ancestor edge, per committed observation. Completing it with the band,
the reverse side, and the fallback guard makes CHILD DISSOLUTION an
equivalence verdict: "the child's own structure and the parent's
inherited structure are predictively interchangeable on the child's
stream, and both beat fallback" -> the child folds into the parent.
No separate mechanism, no record-based dissolution statistic doing the
firing: the (child, parent-inherited) pair is one more nominated pair,
with the parent's inherited structure scored live as the shadow
(live-committed cross-scoring, 2.1). Directional drift the
other way is exactly override birth -- already the theory's mechanism.
Dissolution is also what completes a hoist into a true merge: after a
3.1-style hoist, each child's overrides face the parent's pooled
structure, hover as churn washes out, and dissolve at ordinary
evidence prices.

### 3.4 The DECISION 16 resolution candidate

The existing abstraction design carries, as its own DECISION 16, a
question it requires an answer to and cannot make -- the
BEHAVIORAL-EVIDENCE RIPENESS problem. Summarized inline: in its
record-based three-way sameness comparison (separate / pooled /
parent-with-children over the pair's retained records), transform
statistics grow monotonically ANTI-pooling with pair age, because
retained behavioral records accumulate every artifact of the
learner's own churn at full weight forever. On the measured
true-duplicate pair this produced the +160-nat wall of 3.1 against
-70 nats of pro-merge feature evidence; newborn behavior contributes
only +0..+3 nats, so the wall is AGE, not truth -- behavioral evidence
testifies against pooling exactly in proportion to how long the pair
has existed, and surviving infancy un-merged means permanent
un-mergeability (its three-way verdict parks the pair as a parent with
two spurious children, and the same wall then blocks dissolution
too). Its question: should matured behavioral evidence be discounted,
bounded, or admitted at face value in sameness and dissolution
comparisons?

The equivalence monitor is a RESOLUTION CANDIDATE that dissolves the
trilemma rather than picking a horn [SM-18]: admit behavioral evidence
at face value -- but as LIVE PREQUENTIAL PREDICTION, never as stored
summaries. Stored behavioral summaries stop being sameness evidence at
all; the only way past behavior influences a consolidation verdict is
through what the structures still PREDICT differently, which is the
only sense in which past behavior is still true. Maturity then needs
no discount (an old structure's fossil divergences either show up as
forward drift on some channel -- handled as override-then-dissolve --
or they do not show up at all), and the ripeness question ("when is
behavioral evidence ripe enough to trust?") becomes the monitor's
ordinary firing time. The resolution is contingent on BOTH Section 6
pins: the trigger replacement AND the certificate-precedence clause
of SM-23 -- without the latter, the wall re-enters as a
parent-with-children shape veto at arbitration and the trilemma
survives one level down (3.1). If the author ratifies the trigger
replacement
(Section 6), DECISION 16 in the existing design should be marked
resolved-by-supersession; under the conservative alternative it
remains open and still requires its own ruling.

--------------------------------------------------------------------------
## 4. The birth direction: the shadow-hypothesis monitor
--------------------------------------------------------------------------

### 4.1 One instrument, both directions

The equivalence monitor of Section 2 runs against a shadow that
ALREADY EXISTS. Run the same instrument against a shadow that DOES NOT
EXIST YET -- a virtual structure seeded EMPTY at commit and grown
prequentially from the incumbent's own stream (each event scored under
the shadow's current state, first occurrences priced by the background
law, then folded in by ordinary sculpting) -- and the directional exit
becomes BIRTH: sustained evidence that a structure the ontology does
not yet contain out-predicts the committed incumbent. This is not new
machinery: it is exactly the SHADOW component the theory's identity
monitors already carry in their challenger mixture, with the verdict
set completed. One validity note travels ahead of the arithmetic:
this direction's wealth is a pure LIKELIHOOD RATIO -- the challenger
mixture's predictive over the frozen incumbent's -- an e-process
under its null by construction, with no betting form, no band, and
no range bound; the null-scope choice review forced on the
equivalence side (2.5, SM-3) does not touch this section, and the
verified clocks of 4.3-4.4 stand as measured. Seeding from emptiness is simultaneously the validity
condition (the shadow is a previsible betting strategy, so the wealth
is a valid e-process) and the fairness condition (the shadow EARNS the
shared structure by predicting it -- which is why shared evidence
cancels instead of counting for either side).

Firing is not birth: it triggers the one-shot re-arbitration over the
full retained record (incumbent frozen at commit, all retrievable
rivals at ledger masses, the shadow), and birth happens exactly when
the shadow wins -- which is ruling #12's reserved-mass comparison, with
the reserved hypothesis given its full generative due and the
comparison run at the granularity where sequential evidence can
accumulate. Both degrees of freedom are ones ruling #12 explicitly
left open; the construction lives entirely inside that ruling, not
against it.

### 4.2 Shared-evidence cancellation: why the wall never enters

The measured problem this solves: at the context tier, a second
situation-kind sharing its spatial signature with the incumbent could
NEVER be born under the flat per-scene comparison. The incumbent's
match score grows through the pairwise relation-value sum -- measured
+172..+280 nats per scene, stable to long horizons -- while the
reserved context-novelty hypothesis scores a constant -5..-9 nats, and
the comparison is re-run per scene, so the wall is re-earned every
single scene. This is not mispricing: each per-scene verdict is
correct Bayes on the evidence it sees. The defect is GRANULARITY --
the evidence for a new situation type is a persistent pattern of
residual misprediction, and the flat comparison has no accumulator.
The measured cost, on the author's own prediction criterion: 0.17-0.31
absolute prediction success lost on regime-dependent motion, with
82-87 percent of the failures clustered near the true alternative mode
-- a coherent, learnable regime with no node to hang on.

In the monitor, the wealth increment is the log-ratio of the
challenger mixture against the frozen incumbent. On SHARED evidence --
the channels both regimes exhibit identically -- the empty-seeded
shadow converges to the incumbent's own posterior within an event or
two of first seeing each channel (it is grown from the same stream),
so both sides assign the same score and the increment collapses to a
BOUNDED mixture tax, regardless of how large the shared advantage is:
a +250-nat wall enters the birth decision as a fraction of a nat of
drift per event. On DIVERGENT evidence -- channels where the frozen
incumbent is wrong about the current regime -- the incumbent pays the
bounded present-but-wrong-value penalty (log(1 - crit): about -1.1
nats young, approaching -4.6 at the criteriality ceiling) while the
shadow tracks within an event or two, and the increment is POSITIVE by
several nats per deduplicated event. Shared evidence CANCELS
POINTWISE; divergence ACCUMULATES LINEARLY. In the flat comparison,
shared evidence VOTES at full weight on the incumbent's side; that
single difference is the entire solution to the wall.

### 4.3 Empirical status, in one paragraph

This direction is not speculative. During the validation campaign the
construction of 4.1-4.2 was built in prototype form at the context
tier -- the incumbent Context frozen at tenure commit as the null; a
challenger mixture of rival Contexts at ledger masses, an empty-seeded
prequential shadow context grown from the tenure's own deduplicated
record, and the background; the declared 1e-3 boundary (6.91 nats) --
and verified: the night context was born by monitor firing within
about 300 ticks (roughly two day/night cycles) in EVERY seed tried,
in the same world where the flat comparison had birthed it in NO seed
at any length; firing occurred at accumulated wealth 8.6-10.2 -- a
clean crossing, not a grazing one; and the shared-evidence
cancellation was confirmed as the operative mechanism, not assumed
(the incumbent's shared advantage, tens of nats at tenure scale, was
measurably ABSENT from the monitor's accumulation). The prototype was
then set aside as out-of-scope invention pending the author's ruling;
this document is that ruling's design basis [SM-15].

### 4.4 The full day/night lifecycle, worked

The world, for concreteness: ambient light 0.80 for 100 ticks (day), a
12-tick linear ramp to 0.20 (dusk), 0.20 for 36 ticks (night), a ramp
back (dawn); sensor noise 0.02, so day and night sit 30 noise units
apart and each dusk tick moves ~2.3 noise units; some kinds move by
night and sleep by day; day and night share the same members at the
same distances (the shared relational signature).

PHASE 1 -- BIRTH AT DUSK (divergence direction). Through the day every
channel is shared-or-stationary; increments sit at the bounded mixture
tax; wealth accumulates a measured pre-dusk deficit of roughly
-3..-6 nats over the day -- the healthy quiet day, the Ville
guarantee in action, and a real debt the dusk signal must repay
first. At dusk each newly-bucketed reading is a dedup re-arm: the
frozen day incumbent pays -1.1..-4.6 per bucket while the shadow,
having absorbed the tenure's earlier readings, tracks the ramp;
increments run +2.0..+5.5 per bucket, the quiet-day deficit is
repaid in 1-2 buckets, and the 6.91 boundary is crossed in 3-7 dusk
buckets total (the worst corner -- 2.0 nats/bucket against a -6-nat
pre-dusk deficit -- needs ~7; typical corners 3-5) -- still during
the FIRST dusk.
Re-arbitration: shared relational evidence cancels to about a nat per
channel on both sides; the incumbent keeps its attendance-mass prior
(bounded ~4.6 nats at the declared retention constants); the residual
regime channels give the shadow +3..+7 each; the shadow wins by
+12..+20 -> the night context is born as the materialized shadow,
carrying the certificate that it out-predicted the frozen incumbent by
at least the boundary's worth of nats on real experience before it
existed. The eternal tenure ends -- which alone restores real
encounter boundaries to the tier.

PHASE 2 -- HELD APART BY THE SAME INSTRUMENT (equivalence direction).
Immediately after birth, day and night are each other's permanent
runner-up -- precisely the nomination condition of 2.9 -- so the
family's own consolidation instrument now watches the pair. (And
re-nominates it at every closure, forever: this pair is the
canonical customer of the re-nomination damping of SM-26. The Ville
protections below are per-opened-monitor; only SM-26 extends them
to a lifetime guarantee.) What
holds them apart must be stated exactly, because it is NOT an
aggregate hover that never fires: the shared relational channels
dominate the pair-level differential, diluting the regime channels'
drift, so the pair-level trigger may well fire within tens of cycles
at the magnitudes below. The protection is PER-CHANNEL, in the
execution rule (2.8). Decompose the ledger:

- SHARED RELATIONAL CHANNELS: both contexts hold statistically
  identical aggregations; drift ~0; they certify SHARED (correct --
  on shared structure they ARE interchangeable).
- NEAR-DETERMINISTIC REGIME CHANNELS -- motion-presence and
  outcome-bucket flips that recur EVERY tenure (members move by
  night, sleep by day). The day context is wrong about these on every
  night tenure, paying the bounded present-but-wrong penalties, so
  the per-channel differential runs ~+2..+4.6 nats per deduplicated
  event with LOW fluctuation across events -- standardized drift far
  above the 0.798 band. On these channels the directional null is
  TRUE (a false SHARED certificate is a probability-alpha_e event by
  Ville, under the declared null scope of 2.5) and the distinctness
  wealths certify DIVERGENT within a few
  tenures.
- GRADED REGIME CHANNELS -- value statistics differing by the
  measured ~0.5-1 nat per deduplicated observation. Stated honestly:
  by the Gaussian identity of 2.3 that is standardized drift
  ~0.5-0.7, BELOW the band. These channels sit on the declared
  sub-band path -- no distinctness certificate; SHARED certification
  only after hundreds of events at growth (0.798 - rho)^2 / 2, which
  at tenure cadence means they stay OPEN a long time and, if nothing
  else resolves first, eventually certify SHARED.

Execution therefore reads a mixed ledger -- SHARED relational
channels, DIVERGENT near-deterministic regime channels, OPEN graded
ones -- and the 2.8 rule routes it to HOIST WITH OVERRIDES: exactly
the situation-kind of Phase 4, arriving through the consolidation
instrument itself. FULL MERGE is excluded as long as any regime
channel certifies DIVERGENT, and on the near-deterministic channels
that exclusion is Ville-protected, not asymptotic. The limiting case
is owned rather than denied: in a world where NO channel's regime
difference exceeds the pair's own predictive resolution -- every
regime channel graded and sub-band, none bimodal -- day and night
would eventually consolidate, and that is the band-relative semantics
of 2.3 doing exactly what it declares (the theory merges what its
predictions cannot distinguish). The measured world is not that
world: its regime signature is phase-dependent motion, a
presence-flip family. By contrast, two DUPLICATE night contexts born
on successive cycles (scene posteriors 0.20 vs 0.21 at predictive
scale 0.03: standardized drift rho ~ 0.17 on every channel, deep
sub-band) certify SHARED channel by channel at growth
(0.798 - rho)^2 / 2 ~ 0.20 nats/event -- ~44-45 events per channel
with the mixture cost, and the pooled trigger solves to the same
~44-45 events (every channel of this pair sits at rho ~ 0.17, so
the pooled differential does too; the ~27 figure is the rho = 0
headline, which this pair is not at) -- and complete the merge over
tens of cycles: the per-channel clock of 2.8, not the trigger's. The same instrument,
fed the same way, separates the two cases by the per-channel
structure of forward evidence alone. And the fresh-evidence rule adds
a structural guarantee: the birth certificate's evidence cannot be
re-litigated by the instrument that granted it.

PHASE 3 -- DAWN IS A REASSIGNMENT, NOT A BIRTH. At dawn the night
context's monitor fires on the rising ramp; re-arbitration finds the
DAY context -- an existing rival with attendance mass -- and the
record scores it above the shadow: REASSIGN (tenure switch). Once the
cycle's contexts exist, firings resolve to reassignment and the birth
rate falls to zero -- the theory's second-cat pattern one tier up,
observed in the verified runs.

PHASE 4 -- THE SITUATION-KIND ABOVE THEM. Day and night now stand as
siblings sharing the huge relational signature and diverging on regime
channels -- exactly the partial-pooling configuration. The existing
abstraction machinery hoists the shared channels into a situation-kind
(each shared channel funds the parent at ~+1.8 nats at founding grain
against a node price of ~5-9 nats at the measured reserved masses, and
the scene supplies dozens of channels), with day and night as children
holding motion overrides. The monitor family strengthens this step's
INPUT: the per-channel certificate ledger (which channels hover, which
sustain signed drift) IS the shared/override partition, read on
forward evidence, handed to the hoist as its partition seed. And the
pair the original formulation could not even represent -- dusk vs dawn,
identical light LEVELS (SHARED) but opposite DELTAS (DIVERGENT at ~3.3
sigma) -- executes as a hoist: a "twilight" kind holding the level
structure, dusk and dawn as children overriding on the delta channel.
The mechanism does not just survive the day/night world; it generates
its situation-kind hierarchy by the same arithmetic as the concept
tier, with zero context-specific machinery.

### 4.5 Evidence-stream dependencies and shadow bootstrap, explicit

WHAT THE SHADOW EATS. As the theory stands, the context tier's
observable stream contains: relationship values (distance, change in
distance, orientation, the mereotopological relations -- presence on
the Context-to-Relationship aggregation, Normal-Gamma values on the
Relationship, per ruling #11), context-keyed transform outcomes, and
membership-derived arrivals/departures (through relations; no
membership edge exists, per ruling #11). NOT in the stream:
SCENE-LEVEL channels -- properties of the scene itself rather than of
any participant, ambient light being the canonical case. The verified
prototype USED such channels (as ordinary value edges on the Context,
generalizing the one scene-scoped value edge the theory already
carries), and they carried much of its dusk signal. Stated exactly,
with its evidentiary status labeled: the claim that the birth route
survives WITHOUT scene-level channels is DERIVED arithmetic, not a
verified result -- the verified prototype ran with them. The
derivation: where regimes touch relations or transforms (the measured
regime signature was phase-dependent motion, which is
relational/transform evidence) the same cancellation-and-divergence
structure applies; supply is thinner, so firing lands within the
first night tenure or two instead of within the first dusk, and
dusk-vs-dawn discrimination weakens. A world
whose regimes differ ONLY in scene-level channels is invisible without
the extension. Admitting scene-level channels is [SM-16] -- the same
substance as the existing design's scene-channel decision; one ruling
settles both documents.

BOOTSTRAP. Nothing seeds the shadow; that is the design (4.1). And
nothing lets it grow old: the virtual shadow is scratch state scoped
to its identity monitor's existing lifecycle -- spawned with the
monitor (at tenure commit here; under the split side's per-encounter
conventions at the concept tier), retired or restarted with it -- so
no immortal overlay accumulates stale structure that could later
manufacture divergence on its own after a world shift. The
divergence-direction shadow already exists wherever identity monitors
run -- this document adds no spawn decision at the concept tier, and
at the context tier adds only the tier port: one monitor per tenure,
spawned at tenure commit, with firing routed to re-arbitration whose
verdict set includes birth [SM-15]. That port AMENDS the current
posture in which a context-monitor fire only reopens the per-scene
assignment argmax -- which re-elects the incumbent against the wall
(measured: wealth frozen near zero in an endless tenure, no birth
ever). For GENTLE regimes whose per-tenure divergence sits below the
boundary, the concept tier's designed cross-encounter path ports up:
each ending tenure's terminal wealth rolls into a structure-level
accumulator hedged by the reused novelty mass (a valid e-process over
tenures; no new constant), so persistent sub-boundary divergence still
crosses in finitely many tenures [SM-17]. Without the rollup the birth
route covers sharp regimes only.

--------------------------------------------------------------------------
## 5. The context tier throughout
--------------------------------------------------------------------------

The context tier is not an afterthought of this design; it is where
the measured failures are worst and where every piece above applies
with only tier substitutions (a Context is a re-matchable node exactly
like a Concept, per ruling #10; a TENURE -- the stretch during which
one Context stays committed -- is the tier's encounter).

NOMINATION AT TENURE GRAIN. Exactly one context is committed per
scene, so two contexts never co-explain a committed scene the way two
concepts co-explain a token -- but nomination never needed simultaneous
commitment, only both members SCORING on the same evidence, and the
context argmax computes runner-up scores whenever it runs. Roster:
tenure runner-ups (winner and runner-up both beating the reserved
context-novelty hypothesis; per-pair state persists ACROSS tenures, so
serial rivals mature one comparison instead of resetting each scene);
near-spawn (every context acquisition nominates newborn and deposed
incumbent); split-children automatically. The tenure monitor's
challenger mixture already contains rival contexts and already keeps
per-component wealths as retrieval hints; promoting those to
first-class equivalence evidence gives the context equivalence monitor
nearly for free. Evidence accumulates at tenure grain -- honest
consequence: slow for rarely-visited pairs, and governed by the
tenure-boundary and dedup rulings.

THE ACCRETION FACE (measured). In a world of recurring member
configurations the tier accreted 33-44 near-duplicate blob contexts
for 4 true situation types (79 at long horizon) with ZERO merges ever
-- no context-merge machinery exists, and a record comparison would
face the shared-signature wall. Under this design the wall becomes the
certificate: two blob contexts share the +172..+280-nat relational
signature, so each shadow-predicts the other's tenures almost
identically -- the differential hovers hard at zero while both guard
wealths grow enormously (the shared signature IS predictive success
against background). Consolidation fires pair-by-pair along the actual
confusion structure, highest-traffic first, each verdict removing a
node. Where a pair is NOT a true duplicate (two different kitchens),
the differential drifts on the divergent geometry channels, the
challenge dies, and the hoist path moves the shared signature into a
situation-kind instead: the two instruments partition the blob
population into "same context" and "siblings under a kind" with no
threshold anywhere.

THE MONOPOLY FACE (measured). In a world with scene cuts, each newborn
context took ALL subsequent commits; the deposed predecessor never
matched again (1-3 live contexts over 6 situation types, purity ~0.2).
The deposed predecessor still SCORES as runner-up on the monopolist's
tenures (it holds the shared signature), so nomination fires and the
monitor accumulates across the monopolist's tenures. But the honest
obstacle must be faced before the cure is claimed: under monopoly the
predecessor's OWN stream is EMPTY, so the mutual per-stream verdict
of 2.4 -- the quadruple on BOTH streams -- can never fire, and under
SM-5 alone the advertised consolidation would be unreachable (this is
the starvation case of 7.2, and this document's earlier drafts
advertised a cure their own rule forbade). The cure is therefore a
REGISTERED RELAXATION with a reversibility cap [SM-22]: when one
member's stream has been empty SINCE NOMINATION (the asymmetry is the
world's routing, not the test's choice), the four corners on the live
stream alone -- the starved member shadow-predicting the monopolist's
population as well as the monopolist does, both beating fallback --
license AT MOST the reversible edit: the predecessor is absorbed as a
child, or the shared signature hoists into a parent; never a
destructive merge. One-sided evidence buys only invertible structure.
The 2.4 anti-case survives intact: an opposite-predicting starved
member drifts directionally on the live stream and licenses nothing.
Completion to a true merge then runs through the child-dissolution
monitor (3.3) if commits ever route to the absorbed child again, or
through ordinary decay if they never do -- either way the
predecessor's history stops being dead weight. Regime-distinct
predecessor -> distinctness certificates on the regime channels ->
challenge dies, and the hoist moves the shared signature up so the
predecessor competes on overrides only and can win again where its
specifics fit. The monopoly breaks in both branches; which branch is
taken is decided by evidence.

And the birth direction (Section 4) is the third face: the context
that could never be born at all. Together the three faces cover the
tier's measured pathology space -- too few contexts (monopoly, and the
unborn night), too many (accretion), and the right ones held apart
(day/night) -- with one instrument.

--------------------------------------------------------------------------
## 6. Architecture ruling: monitors trigger, records found
--------------------------------------------------------------------------

### 6.1 The proposed ruling

SHADOW MONITORS ARE THE TRIGGER FOR ALL STRUCTURAL REVISION; RECORD
MACHINERY IS RETAINED FOR ARBITRATION AND FOUNDING STATES. Exactly:

1. Monitors decide WHEN, in every direction: divergence monitors fire
   births and splits; equivalence monitors fire consolidations (merge,
   dissolution) and challenge-deaths; nomination by co-activation;
   boundaries by declared error rates; bands self-measured. No
   snapshot record comparison ever fires a structural revision.
2. Record algebra decides WHAT, inside a firing: the one-shot exact
   re-arbitration over the retained record (unchanged in FORM;
   bounded in AUTHORITY by the certificate pin below); the channel
   partition at a hoist, seeded by the monitor's per-channel
   certificates; and founding states by the existing design's
   sequential floored replay (verbatim). The existing three-way
   record comparison survives as this arbitration -- its
   parent-with-children hypothesis becomes the middle verdict
   evaluated when an equivalence monitor fires on a pair whose
   per-channel ledger shows the mixed signature. One boundary of
   authority is load-bearing enough to be its own rule [SM-23]: at an
   equivalence fire, the arbitration selects the consolidation SHAPE
   -- full merge, hoist-with-overrides, or parent-with-children --
   and KEEP-SEPARATE IS NOT IN ITS VERDICT SET. If it were, the
   stored-record anti-pooling wall (the +160-nat testimony this
   trigger replacement exists to demote) would re-enter at every fire
   and veto the monitor, rebirthing the churn of 6.2 and hollowing
   the wall-immunity of 3.1 and the DECISION-16 resolution of 3.4.
   The shape set's floor is the most reversible edit -- hoist with
   everything-not-SHARED as overrides -- so the record's LEGITIMATE
   testimony (committed structure outside the exercised support,
   mixed channel signatures) is absorbed by the shape degrees of
   freedom, never by a veto. And the veto exclusion alone is NOT
   enough -- review showed the two deciders still disagree by
   construction without a PRECEDENCE rule. On the flagship
   true-duplicate pair (3.1) the anti-pooling wall lives in the very
   records the arbitration re-scores, so a shape-free arbitration
   could lawfully answer parent-with-children at EVERY fire: a
   parent over two vacuous children, the wall re-parked as a
   permanent shape veto one level down (the DECISION-16
   configuration reproduced), the children's dissolution fire
   consulting the same record again. The precedence rule is
   therefore part of SM-23: CERTIFICATES BIND ON CERTIFIED SUPPORT.
   A channel certified SHARED must pool into the consolidated
   structure; a channel certified DIVERGENT must remain a child or
   override; the record's shape freedom extends ONLY to the OPEN
   and unexercised residue, to DEAD routing, and to founding detail
   (what the pooled state contains -- the floored replay). An
   all-SHARED ledger with no residue admits exactly one shape --
   full merge -- and the arbitration cannot answer
   parent-with-children there. The same pin governs dissolution
   fires (3.3): the child-vs-parent certificates bind, and the
   retained record cannot veto or reshape a certified dissolution.
   The asymmetry with the split side, where
   re-arbitration MAY retain the incumbent, is real and justified: a
   divergence fire certifies only that SOMETHING out-predicts the
   committed assignment, and identifying WHICH -- possibly nothing
   retrievable, hence retention -- is exactly the record's question;
   an equivalence fire certifies a two-place fact about the nominated
   pair itself, leaving the record no "which" to answer, only "in
   what shape".
3. The flat argmax keeps zero-overlap birth (structures sharing
   nothing with any incumbent) and assignment. Unchanged.

This mirrors, at every tier, the WHEN/WHAT separation the split side
already has: e-process decides when; exact one-shot comparison decides
what; neither trusts the other's rankings.

### 6.2 The disagreement/churn analysis that justifies it

Three architectures were weighed:

- BOTH AUTHORITIES LIVE (record comparisons keep firing merges;
  monitors also fire consolidations). REJECTED on the measured
  record: the two DISAGREE on the same pair by construction in the
  wall regime -- that disagreement is the point of the monitor -- and
  two authorities issuing opposite structural verdicts on one pair is
  churn by design. The measured instance is decisive: of twelve
  monitor-certified bifurcation newborns, NINE were re-absorbed by the
  snapshot merge test, most at their first scheduled evaluation, two
  at a comparison value of identically ZERO -- a mid-chain newborn
  holds no folded records, and the separate-vs-pooled comparison over
  an empty record store cancels exactly, below any positive price.
  One mechanism certified what another immediately erased, and the
  erasing mechanism was structurally incapable of seeing the
  certifying mechanism's evidence.
- RECORDS PRIMARY, MONITOR AS WALL-REGIME TIE-BREAKER. REJECTED:
  "wall regime" would need a detector -- a threshold -- and the
  measured failure would remain the default behavior.
- ADOPTED: the ruling of 6.1. Under it the churn loop is closed
  structurally, not patched: there is no snapshot sweep to erase a
  newborn; dismantling a monitor-born structure is ALSO a monitor
  verdict, on forward evidence, under the fresh-evidence rule
  [SM-19]. A true sub-kind child diverges on its own stream exactly
  where the split said it would -- the distinctness wealths cross,
  the challenge dies, the child survives; a churn artifact hovers,
  both beat fallback,
  and it folds back on certified post-split evidence rather than on
  an emptiness artifact. Births and merges become verdicts of one
  instrument that cannot disagree with itself about the same
  evidence, because it is the same accumulator read at both ends.
  Scope of the closure, stated: this closes the MEASURED churn class
  -- emptiness artifacts and wall testimony. A stationary REAL
  difference below the pair's band sits in the overlap of the split
  and merge nulls and can still cycle (the oscillator of 2.9); that
  residue is dischargeable only by SM-24's band-share closure, at
  its stated split-side validity price -- under SM-24(c) it remains
  journaled, priced but real -- not by this ruling.
  The newborn-certificate question (should a birth certificate
  protect a newborn in later comparisons?) stops being a
  special-case patch: the newborn's protection IS its monitor.

The honest trade, stated: a wrongful split now persists until its
monitor certifies reabsorption (~t* fresh events) instead of being
erased at the next sweep -- churn traded for a bounded certification
latency during which a spurious sibling exists and takes commits. The
bound is the certification arithmetic, not a timer.

A conservative alternative exists for the register: the REVERSIBILITY
ASYMMETRY -- reversible edits (hoist, adoption, override
birth/retirement) may additionally fire on record comparisons, since
a wrong hoist is cheaply invertible, while destructive edits (merge,
dissolution) fire only on monitor certification. It keeps first-sight
abstraction on record evidence at the price of two evidence bases
living side by side. The full-monitor form of 6.1 subsumes most of its
benefit -- fully, only if the PENDING early-hoist path of SM-11 is
eventually adopted (it would let certified-SHARED channels hoist
ahead of the pair verdict); until then first-sight abstraction under
6.1 waits for the pair-level trigger, a real latency cost that the
conservative alternative avoids -- and keeps one evidence discipline;
the choice is [SM-1].

--------------------------------------------------------------------------
## 7. Failure modes and open problems, honestly
--------------------------------------------------------------------------

1. NONSTATIONARY / CONTEXT-CONDITIONAL EQUIVALENCE. A pair equivalent
   in one regime and distinct in another: interleaved regimes are
   safe (drift epochs dominate; the challenge correctly dies), but
   SLOW alternation can certify consolidation in a long equivalent
   epoch and re-split when the distinct regime returns -- a cycle at
   the regime period, each turn paying full certification. The
   structural mitigation: transform channels are context-keyed
   already, so the per-channel ledger is naturally per-(channel,
   context-key), and the consolidation verdict should require the
   hover on EVERY context key carrying certified traffic [SM-12] --
   making "equivalent here, distinct there" a representable verdict
   (siblings under a kind with context-keyed overrides), not an error
   mode. Scoping caveat, stated: at the CONTEXT tier this quantifier
   is circular -- the channels of a context pair are keyed by the very
   contexts under adjudication -- so SM-12's every-key requirement
   applies at the concept tier only; at the context tier the
   corresponding protection is the per-channel certificate structure
   itself (4.4 Phase 2). Residual: a regime the context tier cannot see defeats the
   conditional form too; the repeated split-consolidate provenance on
   one pair is detectable and is itself pressure for a context split.
2. HOVER-FOREVER PAIRS. Stream imbalance: mutual per-stream testing
   needs events on BOTH streams; a rare structure's stream starves
   its quadruple and the min never fires. Conservative (no false
   merge). The registered relief is the starved-stream verdict
   [SM-22]: a stream empty SINCE NOMINATION licenses at most the
   reversible absorb/hoist on the live stream's four corners --
   destructive merge always requires both streams -- which is what
   makes the Section 5 monopoly cure reachable at all. A pair with
   sparse-but-nonzero traffic falls between the two regimes and stays
   unmerged indefinitely: still conservative, still open. Similarly, a pair whose traffic is so
   sparse that decay outruns accumulation never resolves -- the same
   retention bargain every slow-evidence structure already lives
   under. And nomination coverage: true duplicates that never
   co-activate are never nominated (inherited limit, neither widened
   nor closed). One long-run state deserves its own name: ASYMMETRIC
   DIVERGENCE -- A above-band better at home while B is only
   sub-band better at its own home. Consolidation is blocked (a
   directional null is true on stream_A), challenge death cannot
   complete (D_minus never crosses on stream_B), no cross-fire
   occurs; the monitor reaches NO verdict and closes only by decay
   retirement. Conservative, but it belongs beside 1.2's three
   verdicts as the named non-verdict.
3. MONITOR STORMS. A flat population of k near-duplicates could
   nominate O(k^2) pairs. Bounds without a cap constant: one pair per
   co-activation event (top two only), so spawn rate <= event rate
   regardless of k; retirement reclaims lapsed pairs on the decay
   clock; and every consolidation removes a node -- the storm
   consumes its own fuel, because the population of near-duplicates
   is exactly what consolidation exists to collapse. True of the
   consolidating population only: a correctly-distinct pair that
   keeps co-activating is permanent fuel, re-nominated at every
   closure -- the cost-and-alpha residue registered as SM-26. The
   transient
   cost is real and proportional to the actual confusion traffic; the
   alternative -- not measuring the confusion -- is the measured
   status quo (unbounded duplicate growth).
4. CONTAMINATION. Two pins. (i) Real counterparts are scored
   READ-ONLY: B's committed state advances only through B's own
   committed stream; live-committed cross-scoring writes nothing, and
   the only prequentially grown state in the family is the birth
   direction's virtual shadow, scratch under its monitor's lifecycle
   [SM-6]. Otherwise B absorbs A's data before any verdict and
   equivalence becomes self-fulfilling. (ii) Commit-routing noise -- matching
   keeps splitting a near-tied pair's tokens between the two stores
   -- is not a contamination of the test but its SUBJECT
   (interchangeability of routing is what the differential measures),
   and consolidation cures the mixed stores retroactively. Preserved
   discipline: nothing irrevocable mid-encounter; ties never write
   into a child's store.
5. DECAY INTERACTION -- and a manufactured-certificate hazard. The
   benign half: a neglected member decays while under test (traffic
   all routes to its counterpart), its predictions honestly worsen,
   and the pair resolves by absorption toward the live member -- the
   theory's forgetting doing its job, with the verdict journaled as
   evidence-plus-decay. But "resolves by absorption" is NOT the only
   exit, and earlier drafts of this section claimed it was. Decay
   widens a predictive at FIXED mean (ruling #6), and widening moves
   the differential: on the live stream the starved member's
   log-loss grows with its width, so the standardized drift RISES
   with age under neglect. Worked: beyond ~2.1-2.2x widening the
   drift crosses the band (rho running ~0.84-1.04 in the worked
   regime; the widening differential is linear in z^2 -- a
   chi-square shape with MAD/sd = 0.684, not the Gaussian 0.798 --
   which is what puts the flip point below the Gaussian-figure
   ~2.4 an earlier draft quoted),
   and the pair flips from the slow-absorption path into the
   DISTINCTNESS path -- challenge death, a certificate of material
   difference earned against nothing but the counterpart's decay
   clock. The verdict then depends on age-under-neglect, not on the
   world: a bounded residue of exactly the ripeness disease this
   design exists to remove, and it gates the Section 5 monopoly cure
   too (the starved-stream absorb of SM-22 must fire before the
   widening crosses the band; which happens first is set by the
   unruled absence/decay clock, not by this design, and shifts
   further under SM-3's null-scope choice -- a fourfold-slower
   equivalence clock loses more of these races). Registered
   [SM-25]: candidate discharges are (a) freeze the starved member's
   predictive WIDTH, for cross-scoring purposes only, at its
   nomination value (previsible, so validity holds; the mean needs
   no freeze -- ruling #6 already fixes learned means under decay,
   decay widening at fixed mean), or (b) bar distinctness certification on
   channels whose predictive has materially widened under decay
   since nomination -- absorption and retirement remain available --
   with the decay-confounded provenance journaled either way. The
   monitor's own state decays on the same schedule (that is the
   retirement mechanism), so consolidation evidence must outrun
   forgetting, exactly as retention already demands of every edge.
   Both clock questions (absence denominators, decay of untested
   structure) are open rulings whose stakes this design raises and
   does not make.
6. ENCOUNTER-BOUNDARY DEPENDENCE (the binding one). Stated in 2.7:
   under immortal encounters with strict deduplication the
   consolidation verdict is unreachable even for identical pairs.
   Shared open item with the split side; this direction makes it
   binding, and votes for ruling the boundary (at the context tier,
   tenure end is the natural unit -- and the birth route itself
   restores tenure ends).
7. SMALLER DECLARED GAPS. Heavy-tailed young predictives push the
   empirical variance up and slow firing (never invalidating it).
   Correlated channels can double-certify one underlying agreement;
   the split side's correlation-weight move ports here with the same
   validity caveat. The early-hoist condition (certified excess
   wealth vs node price) mixes post-selection monitor wealth with
   structural currency -- both are nats, but the bridge is unproven;
   it is therefore registered as PENDING, not adopted [SM-11], and
   must survive adversarial review before it may fire. Context-tier latency in
   slow worlds (t* events at tenure cadence) is unmeasured. Continuous
   drift (seasons, not days) can chain-split along the drift axis;
   the equivalence monitor is the designed backstop (adjacent
   drift-siblings hover once the drift passes and consolidate), but
   band-then-merge churn under drift is undemonstrated. Selection
   effects (committed streams are selected by matching) are declared,
   like the saliency caveat, and not yet bounded.

--------------------------------------------------------------------------
## 8. If ratified: the tex, and the existing abstraction document
--------------------------------------------------------------------------

Tex changes (proposals only; the author applies all edits in
Overleaf):

1. THE PREDICTION-MONITOR PRINCIPLE (ruling #13's section):
   generalizes from one direction to the FAMILY -- identity monitors
   (one structure against its stream) and equivalence monitors (a
   nominated pair against their mutual streams), with birth, split,
   merge, and dissolve enumerated as the family's verdicts. The
   current wording is one-directional; this is an amendment to make
   knowingly. Candidate sentence: "Just as accumulated disconfirming
   prediction puts an instance's identity in question, accumulated
   interchangeable prediction puts a pair's distinctness in question;
   both verdicts issue from the same monitor family, never from
   comparing stored summaries alone."
2. CONCEPT ABSTRACTION section: co-activation remains the nomination
   trigger (the existing sentence stands); the section gains the
   trigger/founding split of 6.1 -- consolidation fires on monitor
   certification; the record comparison computes what the
   consolidated structure holds.
3. MERGE LANGUAGE anywhere concept or context merging is described as
   an evidence comparison over stored records: re-homed per 6.1.
4. CONTEXT sections, if [SM-15] is ratified: the context monitor's
   fire outcome gains the birth branch (currently fire-only-reopens);
   if [SM-16] is ratified, scene-level value edges need an edge
   species the tex does not currently have; [SM-17] adds the tenure
   rollup.
5. Optionally, the bifurcation narrative ("a cat is not a dog") gains
   its symmetric twin: two structures tracked to interchangeability
   folding into one.

Relationship to the existing abstraction design, exactly:

- SUPERSEDED (proposed): its merge TRIGGER (the pooled verdict of the
  three-way record comparison as a firing criterion), its dissolution
  TRIGGER (the record-based dissolution statistic), its HOIST TRIGGER
  (the record comparison's parent-with-children verdict as a firing
  criterion -- under SM-1(a) hoists too fire only through monitors,
  the record verdict surviving as firing-time arbitration), and its
  DECISION 16 (resolved by supersession per 3.4). Under the
  conservative [SM-1](b) alternative, only the destructive triggers
  move and its reversible-hoist trigger stands.
- DEPENDED ON, unchanged: inheritance and recognition under
  inheritance; founding states (sequential floored replay); the
  fresh-child acquisition ladder and reserved-mass splitting;
  adoption/eviction; re-hoisting; kind-level record stores; the
  re-accounting discipline (which gains one member, [SM-14]); and its
  context-tier channel roster. Its three-way comparison algebra
  survives as the firing-time arbitration, with the monitor's
  per-channel certificates as the partition seed.
- Its candidate-generation triggers (co-activation, near-spawn) are
  REUSED verbatim as this document's nomination.

--------------------------------------------------------------------------
## 9. AUTHOR DECISIONS (SM register)
--------------------------------------------------------------------------

SM-1. SCOPE OF THE FAMILY (Section 6). (a) Monitors trigger ALL
      structural revision; record machinery retained for arbitration
      and founding only (recommended). (b) Reversibility asymmetry:
      destructive edits (merge, dissolution) monitor-only; reversible
      edits (hoist, adoption, overrides) may also fire on record
      comparisons. (c) Coexistence with records demoted to nomination
      heuristics. Ratifying (a) or (b) adopts "no snapshot comparison
      ever fires a destructive revision" as a stated principle.
SM-2. BAND ANCHOR (2.3): self-measured running CENTERED mean
      absolute deviation of the differential (deviation around its
      own running mean; both accumulators previsible and decaying on
      the edge-statistics effective-evidence schedule, so the
      estimator has a declared clock); terminal value recorded in the
      certificate. The UNCENTERED mean of |d| is REJECTED with
      argument (it absorbs the drift under test and hollows the
      directional nulls -- worked in 2.3), as is the
      posterior-standard-error anchor. Two owned conventions travel
      with the anchor: the band multiplier is 1.0 x centered MAD --
      a declared UNIT choice doing real work (it fixes the Ville
      zone at rho >= 0.798 and, under SM-3's model-scoped reading,
      the ~27-event trigger clock) -- and
      the accumulators are seeded IN NATS at the fluctuation a
      noise-floor-sized separation implies (0.798 x floor/scale per
      the 2.3 identity -- the stated channel-units-to-nats
      translation, with scale = the LARGER of the two members'
      committed predictive scales when they differ at nomination,
      the conservative choice giving the smaller seed band) until
      real past events exist, the seed decaying
      out on the ordinary schedule. Confirm all of it, and own the
      band-relative semantics (sub-resolution differences
      consolidate, priced by time).
SM-3. BETTING FORM AND NULL SCOPE (2.5): the variance-adaptive
      normal-mixture wealth is a supermartingale only when the
      null's conditional laws are light-tailed (sub-Gaussian) at the
      self-measured payoff scale; under the bare nonparametric
      interval null of 2.2 it is NOT (contaminated null member:
      drift-zero body plus ~Delta/c mass at the range extreme; the
      oracle bet's one-event factor has expectation ~1.75 and the
      Ville bound fails), and any valid nonparametric construction
      is information-theoretically capped near Delta/c nats/event --
      the range sets the CLOCK, not just a correction. Choose:
      (i) MODEL-SCOPED NULL (recommended as the trigger): declare
      the sub-Gaussian scope in the certificate; keeps the
      variance-adaptive form and every reading-(i) clock in this
      document (~27-event trigger); rare-extreme differentials sit
      outside the guarantee. (ii) NONPARAMETRIC NULL with previsible
      pair-specific range and range-adaptive bets: unconditional
      validity; t* ~ 100-110 events per stream at measured pair
      ranges, ~1100 at the global range floor (c ~ 5 nats); the
      scale-free headline fails and the clock carries the pair's
      range-to-noise ratio. (iii) BOTH, labeled: (i) as trigger,
      (ii) as unconditional certificate (candidate pairing:
      reversible edits on (i)-crossings, destructive merges on
      (ii)-crossings). Every clock in this document is quoted under
      (i); choosing (ii) or (iii) requires RE-DERIVING every clock
      race -- the SM-24 oscillator periods, the SM-25 decay race,
      the Section 4-5 tenure cadences, and the 2.7
      encounter-boundary supply arithmetic -- against external
      clocks that do not rescale with the family. The birth
      direction (Section 4) is unaffected: a pure likelihood ratio,
      no betting form. Conditional import the other way: adopting
      SM-24's band-share extends this betting form -- and this
      choice -- to split-side challenges against consolidation-born
      structures, scoping the split side's pure-LR status to
      structures without a consolidation certificate.
SM-4. SHADOW FORM (2.1): LIVE-COMMITTED CROSS-SCORING -- each side
      scores the other's stream with its current committed state,
      which only its own stream updates (recommended: true duplicates
      converge together, divergent pairs converge apart, at any age;
      no monitor-private predictive state exists to age or
      contaminate). Both poles REJECTED with worked anti-cases:
      frozen-at-nomination walls young true duplicates on founding
      noise; a prequential overlay tracks any learnable stream and
      would consolidate the young divergent mimic pair in ~40 events,
      leaving protection to undeclared sculpting inertia. Price
      owned: young pairs certify at the sculpting rate.
SM-5. MUTUAL PER-STREAM TESTING (2.4): the consolidation quadruple
      on each stream, both minima required; the pooled-stream
      differential is recorded as rejected (the opposite-behavior
      anti-case). Destructive consolidation ALWAYS requires both
      streams; the empty-stream starvation case routes through SM-22
      (reversible edits only).
SM-6. READ-ONLY COUNTERPARTS (7.4): real committed structures are
      never sculpted by shadow-scored events; live-committed
      cross-scoring writes nothing, and only the birth direction's
      virtual shadow grows prequentially, as scratch state under its
      monitor's lifecycle. Confirm the pin.
SM-7. ALPHA ACCOUNTING (2.9): reuse the lifetime false-split rate,
      accounted linearly per FIRING FAMILY -- consolidation,
      distinctness, and (if adopted) early-hoist -- so expected false
      structural verdicts <= monitors opened x 3 x alpha (recommended
      -- mirrors the split side; no new ledger entry). Per-channel
      certificates spend nothing when they serve only as arbitration
      inputs; the early-hoist path is the one direct per-channel
      firing route and is PENDING under SM-11. Scope declared: the
      bound covers false structural VERDICTS only; individually
      false per-channel certificates change executed SHAPE without
      firing, lie outside the bound, and scale with channel count
      (revisable at ordinary prices, not alpha-controlled).
      Global-mixture single-alpha and per-structure budgets recorded
      as alternatives; the global mixture may not be adopted until
      an anytime-valid construction for its weights is exhibited
      (time-varying ledger-mass weights are not automatically valid;
      weights frozen at nomination are a candidate).
SM-8. NOMINATION ROSTER (2.9): co-activation top-two only,
      near-spawn, automatic split-child monitors, context tenure
      runner-ups; ancestor pairs route to the child-vs-parent
      monitor; coverage limit (never-co-activating duplicates)
      accepted as inherited.
SM-9. ENCOUNTER BOUNDARY (2.7): the pair monitor uses the existing
      per-encounter deduplication unchanged; its firing guarantee is
      CONDITIONAL on encounters ending. This direction votes for
      ruling the boundary (tenure end as the context-tier unit) and
      inherits whatever the author rules.
SM-10. PER-CHANNEL CERTIFICATES (2.8) as normative load-bearing
      state: SHARED (min-of-four crossed) / DIVERGENT (a distinctness
      wealth crossed, SM-21) / DEAD (both useless-side mirrors
      crossed) / OPEN, per exercised channel; the scalar pair-level
      crossing only TRIGGERS adjudication (aggregate dilution can
      hasten adjudication, never a merge); unexercised, OPEN, and
      DEAD channels default to override (the reversible placement) at
      execution, with DEAD channels excluded from the all-SHARED
      condition and left to ordinary forgetting.
SM-11. EXECUTION SELECTOR (2.8): full merge iff all exercised
      channels SHARED and nothing outside exercised support; hoist
      when SHARED is nonempty with DIVERGENT or OPEN remainder; a
      fire with an EMPTY certified-SHARED set (the typical FIRST
      fire -- the pooled trigger clock runs ~channel-count times
      faster than the per-channel certificate clock) executes
      nothing structural: it arms adjudication and defers, with
      execution re-evaluated as certificates arrive. Deferral is not
      SM-23's excluded keep-separate (nothing is yet certified to
      veto). Full merge is clocked per-channel (~27 events of each
      exercised channel, ~15-30 encounters for a several-channel
      pair), never by the pooled trigger. The EARLY-HOIST condition
      (certified-SHARED excess wealth exceeding the node price
      log(1/p_new), valence-shifted) is PENDING, not adopted: it
      spends post-selection e-process wealth as structural currency
      and must survive the adversarial review flagged in 7.7 before
      it may fire; until then hoists fire only at the pair verdict.
      Dissolution (the child-vs-parent monitor, 3.3) is the
      sanctioned path completing hoist into merge.
SM-12. CONTEXT-CONDITIONAL EQUIVALENCE (7.1): at the CONCEPT tier,
      consolidation requires the hover on every context key with
      certified traffic (recommended; makes "same here, different
      there" adjudicate to siblings-with-overrides) vs aggregate-only
      with regime-cycle churn accepted and surfaced. At the CONTEXT
      tier the every-key quantifier is circular (the pair members ARE
      the keys); the corresponding protection there is the
      per-channel certificate structure itself (4.4 Phase 2).
SM-13. LIFECYCLE (2.9): no timeout; every closure route is a
      constructed verdict -- consolidation fire, challenge death (the
      mutual distinctness crossing of 2.4/SM-21), cross-fire to
      re-arbitration, member death, or decay retirement by the
      inherited effective-evidence schedule -- inheriting the open
      absence-clock ruling.
SM-14. MONITOR STATE FOLLOWS ALIASES (2.9): added as a normative
      member of the existing re-accounting list; accumulators
      re-point or retire atomically with structure moves.
SM-15. THE BIRTH DIRECTION (Section 4): ratify the context-tier port
      of the identity monitor with firing routed to re-arbitration
      whose verdict set includes BIRTH -- amending the current
      fire-only-reopens posture -- as the same family with a virtual
      counterpart. (Recommended; empirically verified sufficient for
      the day/night world in every seed.)
SM-16. SCENE-LEVEL CHANNELS on contexts (4.5): admit context-scoped
      scene-value (and delta) edges as an edge species, or accept
      blindness to regimes invisible to relations and transforms.
      Same substance as the existing design's scene-channel decision;
      one ruling settles both documents.
SM-17. THE TENURE ROLLUP (4.5): port the cross-encounter rollup to
      the context tier (terminal tenure wealth folded under the
      reused novelty-mass hedge) so gentle regimes can accumulate to
      birth across tenures.
SM-18. DECISION 16 RESOLUTION (3.4): behavioral evidence admitted at
      face value AS LIVE PREQUENTIAL PREDICTION; stored behavioral
      summaries never decide destructive verdicts. Ratifying SM-1(a)
      or (b) resolves the existing design's DECISION 16 by
      supersession; otherwise it remains open there.
SM-19. MONITOR-GATED DISMANTLING (6.2): a monitor-born structure may
      be consolidated away only by an equivalence-monitor verdict
      under the fresh-evidence rule. Confirm the declared trade:
      reabsorption churn exchanged for bounded certification latency
      during which a spurious sibling exists.
SM-20. THE GRAND SYMMETRY IN THE TEX (Section 8): state "every
      structural revision fires through the prequential monitor
      family" as a principle of the theory, or scope the principle to
      merge/dissolve and leave the generalization unstated.
SM-21. THE DISTINCTNESS INSTRUMENT (2.4): the divergence-side pair
      D_plus / D_minus against the sub-band nulls, per stream and per
      channel, same betting form and band. Challenge death = each
      side certified materially better AT HOME (both crossings
      required; a false distinctness needs both, and
      P(both) <= P(either) <= alpha -- the crossings are dependent,
      no independence claimed); cross-fire routes to the existing re-arbitration
      family; per-channel DIVERGENT certificates are D-wealth
      crossings. Without this instrument the promised challenge-death
      and DIVERGENT verdicts exist only as assertions and monitor
      closure is undefined. Confirm.
SM-22. STARVED-STREAM VERDICT (Section 5, 7.2): when one member's
      stream has been empty since nomination, the live stream's four
      corners license AT MOST the reversible edit (absorb-as-child /
      hoist), never destructive merge; completion via the
      child-dissolution monitor or ordinary decay. This relaxation of
      SM-5 is what makes the context-monopoly cure reachable; without
      it that cure is forbidden by the document's own mutual-stream
      rule. Confirm the reversibility cap.
SM-23. ARBITRATION IS SHAPE-ONLY AND CERTIFICATE-BOUND AT
      EQUIVALENCE FIRES (6.1): two clauses. VETO EXCLUSION: the
      one-shot record arbitration selects the consolidation shape
      (full merge / hoist-with-overrides / parent-with-children),
      floored at the most reversible edit; KEEP-SEPARATE is not in
      its verdict set, else the stored-record wall re-enters as a
      veto and defeats the monitor. PRECEDENCE (added on review;
      without it the two deciders disagree by construction):
      certificates BIND the arbitration on certified support --
      SHARED channels must pool, DIVERGENT channels must remain
      children/overrides; the record's shape freedom covers only
      the OPEN/unexercised residue, DEAD routing, and founding
      detail; an all-SHARED no-residue ledger admits full merge
      only. Otherwise the arbitration, re-scoring the very records
      that hold the wall, can lawfully answer parent-with-children
      at every fire and re-park the wall as a permanent shape veto
      (two vacuous children -- the DECISION-16 configuration one
      level down); the wall-immunity of 3.1, the resolution of 3.4,
      and the churn closure of 6.2 hold only with this clause. The
      same pin governs dissolution fires (3.3). The asymmetry with
      the split side (where re-arbitration may retain the
      incumbent) is stated and justified in 6.1. Clarified against
      SM-11: the all-OPEN deferral is not a keep-separate verdict
      -- this rule bars the record from vetoing or reshaping
      CERTIFIED consolidations; it does not force execution before
      any per-channel certificate exists. Confirm both clauses.
SM-24. SPLIT/MERGE NULL COHERENCE (2.9): the split side's band-free
      null and the merge side's banded null OVERLAP on
      0 < rho < 0.798, where a stationary sub-band real difference
      drives a perpetual split/consolidate cycle (worked at
      rho = 0.5: consolidate in ~215 pooled events, re-split via an
      instance-monitor shadow at KL ~ 0.11 nats/event in ~80-100
      pure events, repeat; reading-(i) clocks, the period
      re-deriving under SM-3), every verdict true under its own null
      and the world never reversing. Choose: (a) BAND-SHARE
      (recommended; the only closure that survived review) --
      consolidation-born structures pass the challenged channel's
      own terminal band (per-channel, 2.8; a frozen certificate
      constant, not a decaying statistic) to
      the split side as the challenger's required margin, realized
      as the banded betting e-process of 2.4 (the D_plus form) run
      in place of the pure-LR challenger wealth on such structures,
      NOT as a margin subtracted inside the pure likelihood ratio
      (exp(sum(d_i - Delta)) is no supermartingale under
      E[d | past] <= Delta -- Jensen); excludes the stationary
      oscillator by construction (re-split drift ~0.11 nats/event
      vs terminal band ~0.8 nats) at a declared price: split-side
      challenges against consolidation-born structures acquire the
      betting form and inherit SM-3's null-scope choice, scoping
      the split side's pure-LR status and verified clocks to
      structures without a consolidation certificate; or (c) accept
      and journal the cycle. A HOIST-FLOOR option (b) from an
      earlier draft is REJECTED with argument (2.9): its sub-band
      predicate is uncertifiable (the 2.2 impossibility -- read
      literally it denies full merge to true duplicates,
      contradicting 3.1 and 4.4), it contradicts SM-23's
      all-SHARED-admits-full-merge-only precedence clause, and it
      fails to exclude the oscillator anyway (SHARED channels pool,
      the vacuous children dissolve through the sanctioned 3.3
      path in ~60 events at rho' ~ 0.25 (mixture cost included),
      restarting the cycle;
      flooring dissolution too parks permanent vacuous children --
      the DECISION-16 configuration). Without a choice the old
      churn is RELOCATED to this regime, not cured, and the
      hysteresis claims of 2.9 hold only outside the overlap.
SM-25. DECAY-CONFOUNDED DISTINCTNESS (7.5): decay widens a starved
      member's predictive at fixed mean (ruling #6), and beyond
      ~2.1-2.2x widening the cross-scoring drift crosses the band
      (rho ~0.84-1.04 worked; the widening differential is
      chi-square-shaped, MAD/sd = 0.684, which sets the flip point
      below the Gaussian 0.798 figure), converting slow absorption
      into a spurious challenge death whose certificate reflects
      age-under-neglect, not the world -- a bounded residue of the
      ripeness disease, gated on the unruled absence/decay clock
      and shifted further by SM-3's null-scope choice.
      Choose: (a) freeze the starved member's predictive width at
      its nomination value for cross-scoring only (previsible, so
      validity holds; the mean needs no freeze -- ruling #6 already
      fixes learned means under decay), or (b) bar
      distinctness certification on decay-widened channels, leaving
      absorption and retirement; journal decay-confounded provenance
      either way. Also gates the Section 5 monopoly cure (SM-22 must
      fire before the widening crosses the band).
SM-26. RE-NOMINATION DAMPING (2.9): permanent runner-up pairs
      re-satisfy nomination at every closure forever, so per-monitor
      alpha accumulates LINEARLY over the agent's life -- for
      single-divergent-channel siblings (dusk vs dawn, k = 1) the
      expected count of false destructive merges reaches order one
      over ~1000 reopenings -- and correctly-distinct pairs are
      permanent monitor cost (the storm-consumes-its-own-fuel
      argument covers consolidating pairs only). Choose:
      (a) certificate-gated re-nomination (reopen only when
      post-closure evidence contradicts the distinctness
      certificate; a previsible screen, not a test),
      (b) geometric alpha (alpha_e * 2^-i on the i-th reopening;
      lifetime pair budget <= 2 alpha_e; the halving ratio is a
      declared convention, not a fitted quantity -- any fixed ratio
      r < 1 bounds the lifetime budget at alpha_e/(1-r) -- owned
      exactly as SM-2 owns the band multiplier), or (c) both. Without one,
      the linear accumulation stands and must be declared as the
      family's lifetime semantics.
