# Implementation Walkthrough: One Storyline Through the Running System

2026-08-06. Written for the author.

WHAT THIS DOCUMENT IS. A step-by-step account of the implementation as
it runs RIGHT NOW. It follows the complete path of one scene: the
simulated world emits it, the harness strips it, and the learner takes
it in, matches it, acquires from it, sculpts on it, abstracts over it,
predicts from it, and monitors it.

WHAT IT FOLLOWS. One concrete storyline, chosen to illustrate the
campaign's central open problem. The three-level world contains a pair
of waltzers -- two individuals of one kind. The theory says they should
eventually stand under a shared kind parent. They never do.

WHAT YOU WILL LEARN. Turn by turn, in real numbers: how a concept is
founded; how an observation is routed to exactly one concept; how a
pair monitor accumulates evidence and certifies a channel; how a failed
prediction buys a change law. Then, from those same mechanisms running
correctly, why the kind parent never gets built. The closing section
collects the six findings the turns earn.

WHERE THE NUMBERS COME FROM. Every number in this document is real.

The tick-by-tick material comes from a 700-tick traced run regenerated
for this walkthrough. That run was verified DECISION-IDENTICAL, over
its whole span, to the retained 8,000-tick run whose aggregate record
("58 of 58 fires starved") the final report quotes: same seed, same
configuration, and all 5,620 matching, nomination and fire records
agree exactly. The two logs differ in exactly one place over those 700
ticks, and not in a decision -- the newer run's tick-1 context-birth
record carries five extra fields, all empty, which the implementation's
record format gained after the 8,000-tick run was archived. So the
walkthrough's turns ARE the opening turns of the archived evidence.

Long-horizon numbers -- commit tallies, certificate histories, monitor
end-states -- come from that 8,000-tick run and from an instrumented
replay of the same run verified against its event log. The runner-up
variant of Turn 10 comes from the retained 8,000-tick runner-up-variant
run. Exact artifact locations are listed at the end.

CONVENTIONS.

- A TICK is one step of the world and one full cycle of the learner.
  Ticks are numbered on the learner's clock (1-based).
- Scores and evidence are in NATS (natural-log units of odds).
- HIDDEN TRUTH marks facts the harness records for auditing and the
  learner never sees. Hidden-truth names are written waltzer#0,
  waltzer#1, and so on.
- Learner-side names -- Concept 2, chain 6, Context 1 -- are the
  learner's own identifiers.
- Each turn closes with a STATE line: where the learner stands when
  that turn ends.

--------------------------------------------------------------------------
## 1. The stage: the three-level world and the waltzer pair
--------------------------------------------------------------------------

The world contains twelve persistent individuals arranged in a true
three-level generative hierarchy: three SUPER-KINDS (orbiters, walkers,
standers), each with two KINDS, each kind with two INDIVIDUALS. Nothing
in this world ever dies. Individuals do MOLT into fresh identity labels
though, so twelve is the count at any instant while seventeen is the
lifetime count of identities -- the molting rule is below, and Section 9
tallies the seventeen. The storyline follows the two individuals of the
waltzer kind (an orbiter kind), called waltzer#0 and waltzer#1 in the
hidden truth.

What makes a waltzer a waltzer, in the generative truth:

- shape 0.20 exactly -- shared by all four orbiters (super-kind level);
- orbital speed ~0.0084 per tick -- shared by all orbiters;
- hue 0.10 exactly -- shared by both waltzers (kind level); the sibling
  kind (twirlers) sits at hue 0.30;
- curl (turn per tick) +0.14 exactly -- shared by both waltzers; the
  twirlers turn the OPPOSITE way at -0.14. With sensor noise 0.08 on
  curl this is the deliberately planted 3.5-sigma must-not-merge guard
  pair at kind grain;
- size 0.44 vs 0.56 -- the only TRAIT channel on which the two
  waltzers genuinely differ: each individual's size is a constant
  offset of +/-0.06 (six noise units of 0.02) around the kind mean
  0.50. (At any given instant their headings differ too, but only
  because the two sit at different points of the same orbit; that is
  a difference in phase, not in kind, and Turn 3 returns to it.)

So the correct final structure is: a waltzer kind node holding hue,
curl, shape, speed, with two thin children each overriding only size.
The world was built so that this is both learnable and affordable.

Three standing rules of the world matter to the storyline.

ATTENTION. The learner attends 8 of the 12 individuals at a time. The
attention window advances one position every 125 ticks. So every
individual is attended for a long stretch, then absent for hundreds of
ticks.

MOLTING. Every 1,500 ticks one individual, round-robin, MOLTS: it is
replaced by a new identity label carrying identical traits and
continuous state. This is the world's organic supply of true
duplicates. Waltzer#0's last tick under its own label is 1500; the
successor label waltzer#2 begins at tick 1501.

SENSING. Every observed value is the true value plus Gaussian sensor
noise (hue/size/shape 0.02, speed 0.002, curl 0.08). Channels that
require frame-to-frame correspondence -- speed, heading, curl -- are
simply not measurable on an individual's first attended tick.

The configuration run here is the theory as written, plus the five
cure-round repairs the final report describes: evidence seeding at
nomination, the derived betting cold start, the familiarity floor at
certification, deduplication re-arm on outcome change, and
regime-scoped comparison of the declared regime-modulated channels.
This is the build whose 8,000-tick record is 503 SHARED certificates,
507 DIVERGENT certificates, 58 consolidation fires, 58 starved
deferrals, zero parents.

--------------------------------------------------------------------------
## 2. The loop: what happens on every tick
--------------------------------------------------------------------------

1. The gym advances its physics one step and emits a scene: the 8
   attended individuals as OBSERVATION OBJECTS (channel name -> noisy
   value), plus pairwise relation measurements (distance, and change
   of distance where correspondence exists), plus hidden-truth
   annotations for the audit sidecars.
2. The harness STRIPS AND SHUFFLES: object identities, kind labels,
   the situation label, world events, and all true values are removed;
   token order is randomly permuted each tick by the harness's own
   seeded generator so position can never leak identity. What reaches
   the learner is exactly: anonymous tokens of (channel -> value),
   anonymous pair relations, and a scalar valence (always 0 here).
3. The learner runs one tick:
   a. it scores every token against every live concept and against the
      reserved NOVELTY hypothesis;
   b. it jointly binds tokens to its INSTANCE TRACKS -- its own belief
      that "this is the same individual as last tick" -- with each
      track taking at most one token (the learner names its tracks
      chain 1, chain 2, and so on; this document says TRACK for the
      thing and "chain N" for its name);
   c. it settles last tick's predictions;
   d. it SCULPTS the committed structure, folding each committed
      observation into the winning concept's counts and value
      summaries;
   e. it feeds the monitors;
   f. it runs the scene-level context match;
   g. it acquires whatever the ESCAPE LADDER licenses -- the
      smallest-structure-first rule that buys new structure when a
      prediction fails (Turn 6 works one case through);
   h. it emits this tick's predictions.
4. The harness writes the learner's events, the hidden truth, and the
   trace line; the gym steps again.

--------------------------------------------------------------------------
## 3. Turn 1 (tick 1): a scene is emitted, and nothing is known
--------------------------------------------------------------------------

The gym's first emission puts both waltzers in the attended window.
What the learner actually receives (its token numbering, after the
shuffle), with the hidden truth shown in brackets:

    token 1  [truth: waltzer#0]   hue=0.076  size=0.457  shape=0.213
    token 5  [truth: waltzer#1]   hue=0.115  size=0.566  shape=0.151
    (speed, heading, curl: not measurable -- no previous frame)
    ... six more tokens (the other attended individuals) ...
    28 pairwise distance measurements

The true hue of both waltzers is 0.100; the learner sees 0.076 and
0.115 -- one noise draw each. The true sizes are 0.440 and 0.560; it
sees 0.457 and 0.566.

MATCHING. Each token is scored against every live concept and against
the reserved NOVELTY hypothesis. Novelty stands for the structure that
one-shot acquisition would create, and it is priced by the Good-Turing
reserved share -- the probability mass held back for things not yet
seen. With nothing yet seen, that share is 1/2, so the novelty weight
is ln(1/2) = -0.693. There are no concepts, so novelty wins on every
token:

    token 1 -> NOVELTY WON -> new Concept 2 (chain 2)   score -0.693
    token 5 -> NOVELTY WON -> new Concept 6 (chain 6)   score -0.693

Eight concepts are founded, one per attended individual. This is the
whole acquisition mechanism: acquisition is the novelty hypothesis
winning the same argmax everything else competes in.

THE FOUNDING STATES WRITTEN. Founding a concept from a token writes
one FEATURE EDGE per present channel. Each edge holds two things.
First, presence counts: the innate 1-1 prior plus the founding
observation, so 2 present to 1 absent -- a CRITERIALITY (the edge's
present share) of 2/3. Second, a conjugate value summary founded on
the observed datum: location = the datum, strength 1
pseudo-observation, spread floored at the channel's declared noise.
Concept 2's hue edge is born at location 0.076; Concept 6's at 0.115.

Birth is not the end of the tick. It is worth saying so once here, so
that a later table does not look inconsistent with this one. The
founding observation is then also COMMITTED, like any other
observation, to the concept it has just founded. So by the time the
tick closes, the same edge reads 3 present to 1 absent -- a
criteriality of 3/4 -- at strength 2, with the location unmoved. The
location does not move because the datum being folded in IS the
location. Turn 4 prints a newborn concept in exactly that settled
end-of-tick state.

The scene as a whole then runs the same argmax at the situation tier.
No context exists, so context novelty wins, and Context 1 is founded
with all eight concepts as members.

Predictions are emitted for every bound track. No change law exists
yet, so all of them come from the bottom rung of the FALLBACK LADDER
-- the ordered list of sources a prediction may draw on, whose bottom
rung is PERSISTENCE, predict no change. (The fallback ladder governs
what a prediction asserts; the escape ladder of the previous section
governs what a failed prediction buys. Turn 6 uses both.) For chain 2
the emission reads "hue +0.000 +- 0.040, shape +0.000 +- 0.040, size
+0.000 +- 0.040". The width is persistence's own birth width: twice
the channel's declared sensor noise. Hue, shape and size all carry
noise 0.020, hence 0.040. Keep that number in view -- Turn 6 finds the
same 0.040 still being asserted six hundred ticks later, for a reason.

STATE AT THE CLOSE OF TICK 1: eight concepts, one for each attended
individual; one context, Context 1, holding all eight; no change laws;
every prediction persistence at twice sensor noise.

--------------------------------------------------------------------------
## 4. Turn 2 (tick 2): the first real argmax, and the first nomination
--------------------------------------------------------------------------

On tick 2 correspondence exists, so the waltzer tokens now carry seven
channels (hue, size, shape, speed, heading-x, heading-y, curl). The
matching lines, with real scores (nats):

    token 7 [truth: waltzer#0] -> Concept 2 (chain 2, continuing)
        score 21.614   vs novelty -0.118   runner-up Concept 6 @ 0.253
    token 1 [truth: waltzer#1] -> Concept 6 (chain 6, continuing)
        score  6.385   vs novelty -0.118   runner-up Concept 2 @ 5.096

Three things to see here.

First, INSTANCE BINDING. The commitments are track continuations. A
track interpretation's weight is the concept's weight plus a
CONTINUATION BONUS. The bonus is the log-odds that this token's
per-channel changes since the track's last observation look like the
track's asserted change law -- persistence, at this point -- rather
than like arbitrary change. That bonus is what keeps waltzer#0 on
chain 2 and waltzer#1 on chain 6, even though their kind-level
features are nearly identical.

Second, the RUNNER-UP MARGIN. On waltzer#1's token, its own concept
won by only 6.385 - 5.096 = 1.29 nats over the other waltzer's
concept. The two concepts are one observation old, and they differ
mainly through two noise draws of size. This closeness is exactly what
the abstraction tier is supposed to notice.

Third, it DOES notice. Winner and runner-up both individually
outscored the reserved novelty weight, which makes this commit a
CO-ACTIVATION event. So the pair (Concept 2, Concept 6) is NOMINATED
this very tick to the MONITOR POOL -- the set of shadow monitors the
learner keeps on candidate pairs. A PAIR MONITOR opens on the two
concepts.

Sculpting also begins. The newly measurable channels -- curl, speed,
heading-x, heading-y -- are folded into both waltzer concepts as fresh
edges. Each committed observation updates the winning concept's
presence counts and value summaries by the verbatim conjugate updates.

STATE AT THE CLOSE OF TICK 2: the two waltzer concepts now hold seven
channels each; one pair monitor is open, on (Concept 2, Concept 6).

--------------------------------------------------------------------------
## 5. Turn 3 (ticks 11-83): the pair monitor certifies, channel by channel
--------------------------------------------------------------------------

The pair monitor on (Concept 2, Concept 6) watches both concepts'
COMMITTED evidence. Four rules govern it.

HOW AN EVENT IS MADE. Every time a token commits to one member, the
same deduplicated observation is scored twice: once under the
committed concept's structure, once under the counterpart's. The
log-ratio of the two scores becomes one betting event on that member's
STREAM for that channel.

DEDUPLICATION. Within one encounter, an unchanged outcome in the same
value bucket scores only once. The monitor cannot ratchet up agreement
by watching a constant.

THE FAMILIARITY FLOOR. A channel certificate may not terminalize while
either stream holds fewer than two events on that channel.

THE BOUNDARY. Each channel's accumulated wealth is an anytime-valid
betting process. Crossing ln(1/0.001) = 6.908 in the agreeing
direction on both streams certifies the channel SHARED -- predictively
interchangeable. Crossing in the separating direction certifies it
DIVERGENT. Both are judged against a BAND: the pair's own
self-measured fluctuation scale, below which differences are declared
invisible to the pair's own predictions.

What the monitor on the waltzer pair actually certified (from the
8,000-tick run's event log; counts are deduplicated events on each
stream at the moment of certification):

    tick  channel                verdict     events (2 / 6)
    ----  ---------------------  ---------   --------------
      11  size      (feature)    DIVERGENT      7 /  7
      16  heading-y (feature)    DIVERGENT     15 / 14
      30  heading-y (change)     DIVERGENT      7 /  6
      56  curl      (feature)    SHARED        42 / 41
      61  hue       (feature)    SHARED        41 / 48
      63  speed     (feature)    SHARED        46 / 45
      63  heading-x (change)     DIVERGENT      7 /  7
      83  shape     (feature)    SHARED        64 / 57

Read against the generative truth, this is close to the right answer
at the individual grain.

Size is the one true individual-level trait, six noise units apart,
and it is condemned as DIVERGENT within eleven ticks, on seven events
per stream. Hue, curl, speed and shape are the kind- and
super-kind-level constants, and all four certify SHARED at 41-64
events per stream. That is 1.5 to 2.4 times the theory's ~27-event
per-stream equivalence clock; the deduplication grain stretches it.

The heading verdicts are honest but uncomfortable. At any instant the
two waltzers sit at different orbital phases, so their instantaneous
headings genuinely differ. The monitor compares streams, not laws, so
it certifies the phase difference as divergence.

The certified picture of the waltzer pair is therefore MIXED: some
channels SHARED, some DIVERGENT, some still OPEN. Under the amended
shape rule, a peer pair's consolidation shape is decided only at FULL
certification -- every exercised channel resolved. A peer monitor has
exactly two shapes it can execute, FULL MERGE and HOIST. (Dissolution
is a different monitor species altogether: it watches a child against
its own parent's view, and never runs on a peer pair.)

A mixed certified ledger shapes as a HOIST: found a parent over the
pair, lift the shared channels into it, leave the divergent ones as
child overrides. That is precisely the kind node the world was built
to elicit. The walkthrough's remaining turns show why the fire that
would execute it never comes.

STATE AT TICK 83: the (2, 6) monitor has certified four channels
SHARED and four DIVERGENT; the ledger is mixed, which shapes as a
hoist -- but only at full certification, which has not arrived.

--------------------------------------------------------------------------
## 6. Turn 4 (tick 626): a veteran returns, novelty outbids it by 0.43 nats
--------------------------------------------------------------------------

The attention window moved off waltzer#0 at tick 126. Chain 2, its
track, died after the absence grace, and Concept 2 then sat
uncommitted for five hundred ticks. Meanwhile waltzer#1 stayed
attended until tick 875, pushing Concept 6 to over six hundred
sculpted observations.

At tick 626 the window returns to waltzer#0. Its re-entry token shows
only hue=0.107, size=0.460, shape=0.200 -- a first attended tick, so
no correspondence, so no motion channels.

This is the turn to slow down on, because the entire hierarchy outcome
turns on this one argmax. Here is the full decomposition of the two
top interpretations, from the instrumented replay, which reproduces
the archived event's scores to the printed digit.

Reserved novelty hypothesis:  weight = -0.035
    = ln(reserved novelty share within Context 1) = ln(0.9652).
    The Good-Turing share is enormous because in this world the
    rotation keeps first attendances common: most concepts have been
    first-attended exactly once, so the reserve stays near 1.

Concept 2 (the five-hundred-tick-old veteran of this very
individual):  weight = -0.468, the sum of:

    prior      -6.931   tempered incumbent prior under Context 1
    priming    +1.557   fast-path priming from Context 1's relations
    relations  +3.745   this token's distances to already-bound tokens,
                        scored against Context 1's relation structure
    counts     +0.000   the context's member count-ladder term -- how
                        many instances of this concept the scene
                        expects; no multiplicity evidence bears here
    features   +1.161   the likelihood sum below
                        ------
                        -0.468 (the five terms are the whole score)

    channel  status   per-channel term          contribution
    -------  -------  ------------------------  ------------
    hue      present  matches location 0.098    +0.574
    shape    present  matches location 0.198    +0.589
    size     present  matches location 0.438    +0.483
    speed    absent   expected but absent       +1.965 (see below)
    curl     absent   expected but absent       -2.450

    (Concept 2's heading edges had already decayed to inactive --
    heading values wander the circle, so their provenance weight fell
    below the active threshold and they contribute nothing.)

Each present-channel term is the product of a correlation weight and a
gain of the form ln[criteriality/background-rate x value-fit]. Hue,
for instance, fits a veteran edge at location 0.098 with predictive
scale 0.020 and criteriality 0.992, against a background presence rate
near 1.

The absent-channel terms price the concept's expectation of a channel
the token does not show. They always price it AGAINST the background's
own expectation of that channel. The term is negative when the concept
expects the channel MORE often than the world at large does, and
positive when it expects it LESS often. Both cases occur here, and
both are worth the arithmetic once.

Speed is the positive case. Concept 2 shows speed on 0.97673 of its
instances; the world shows it on 0.99721 of all tokens. The concept
sits BELOW the background, so an absent speed is mild evidence FOR the
concept. The implementation prices this as log[1 - w_e x (crit -
q_f)/(1 - q_f)], where w_e is the edge's own provenance weight; w_e
stands at 1 on both of Concept 2's absent edges here, so what follows
is that form's w_e = 1 special case. Speed is worth log[1 - (0.97673 -
0.99721)/(1 - 0.99721)] = log 8.327 = +2.119 nats, damped by a
co-absence weight of 0.927 to the +1.965 printed above. The gloss to
resist is "its absence is about as surprising either way": that would
be a term near zero, and this term is nearly two nats.

Curl is the negative case, and much sharper. Curl is visible only on
attended movers with frame-to-frame correspondence, so its background
rate is only 0.673, against Concept 2's 0.97673. The veteran is
therefore charged -2.643 nats, damped by the same 0.927 to -2.450, for
expecting a channel this token cannot yet show.

So the veteran nets -0.468; novelty bids -0.035; NOVELTY WINS BY
0.432 NATS. A new concept -- Concept 13 -- is founded on waltzer#0's
re-entry glimpse:

    Concept 13 at the END of tick 626 (birth plus the founding
    commit, per Turn 1's note -- birth alone writes 2-1 at strength 1):
    hue    presence 3-1 (crit 0.75)  value loc 0.1073, strength 2
    shape  presence 3-1 (crit 0.75)  value loc 0.2000, strength 2
    size   presence 3-1 (crit 0.75)  value loc 0.4596, strength 2

The learner now holds TWO concepts for one individual. The machinery
knows it immediately. Concept 13 was born adjacent to a strong loser,
so the pair (Concept 2, Concept 13) is nominated to the monitor pool
that same tick, through the near-spawn route. The system's design
intends exactly this: acquire cheaply, let the monitors reconcile.

One more real number from this tick. The scene-level CONTEXT MONITOR
-- the identity monitor of the committed context, one per tenure --
had been accumulating surprise, and it fired at this tick's close, at
wealth 17.034 against the same 6.908 boundary. Firing reopened the
context argmax, and Context 1 was re-elected: score 56.5 against
context-novelty's -6.9. A monitor firing and the incumbent surviving
re-election is the system behaving as designed.

STATE AT THE CLOSE OF TICK 626: waltzer#0 now has two concepts --
Concept 2, uncommitted for five hundred ticks, and Concept 13, one
glimpse old. The pair (2, 13) is nominated. Context 1 has survived a
re-election.

--------------------------------------------------------------------------
## 7. Turn 5 (tick 627): the monopoly begins, and an edge is sculpted
--------------------------------------------------------------------------

Tick 627, waltzer#0's token (now with all seven channels):

    -> Concept 13 (chain 13, continuing)  score 11.169
       runner-up Concept 2 @ -3.367       novelty -0.030

Decomposed, Concept 13's win is prior -5.294 + features +0.809 +
priming +5.749 + relations +2.543 + continuation bonus +7.362. The
one-tick-old concept holds the track; the track holds the continuation
bonus and the fresh relation evidence. So the veteran, which just lost
by 0.43 nats, now loses by 14.5 nats -- and it will never receive a
committed observation again.

In the whole 8,000-tick run, Concept 2's lifetime tally stays frozen
at 125 bound observations: the founding plus 124 continuations, all
inside ticks 1-125. Concept 13 collects 875 from waltzer#0 and, after
the molt, 1,125 more from waltzer#2.

That is COMMIT ROUTING. The argmax is winner-take-all per token; the
winner compounds, since sculpting sharpens its edges and the track
renews its bonus; and the loser's evidence stream goes silent.

SCULPTING, concretely. The commit updates every present channel of
Concept 13. For the hue edge, with observed hue 0.147 (a high noise
draw around truth 0.100):

    Concept 13, hue edge         before (t626)   after (t627)
    ---------------------------  --------------  -------------
    presence (present-absent)    3 - 1           4 - 1
    criteriality                 0.750           0.800
    value location               0.1073          0.1207
    value strength (kappa)       2               3
    value spread (beta)          0.00060         0.00114
    provenance weight            0.9909          0.9971

The location moved to (2 x 0.10727 + 0.14744)/3 = 0.12066. That is the
verbatim conjugate update, computed on unrounded values; the table
above rounds to four places.

The spread grew because the datum sat 0.040 from the location, and
because the spread's FLOOR did not bind. That floor is worth stating
exactly, since it is easy to state wrongly. The spread may never fall
below the summary's SHAPE parameter times the channel's noise
variance. Shape counts half a pseudo-observation per update, so it
runs 1 at birth, 1.5 after the founding commit, and 2 after this one.
The floor here is therefore 2 x 0.020^2 = 0.00080, and the sculpted
0.00114 clears it. The floor exists so that a run of identical
readings can never drive a concept's predictive width below the
sensor's own noise: the concept may not claim to know a value more
precisely than the instrument can report it.

Four new edges -- curl, speed, heading-x, heading-y -- are
simultaneously founded on this tick's first correspondence values.

WHAT THE PAIR MONITOR IS FED, ON THIS SAME TOKEN. This tick is the
cleanest exhibit in the run of the rule the whole storyline turns on,
so it is worth following one token through the monitor feed.

The learner scored BOTH concepts on waltzer#0's token: Concept 13 at
11.169, Concept 2 at -3.367. Those two figures are WHOLE-TOKEN
interpretation weights, which is not the currency a monitor banks. What
a monitor banks is PER-CHANNEL likelihoods, one per channel the token
shows. Both quantities are real, computed, and sitting in memory. The
token then committed to Concept 13. At the tick's close, the pair
monitor that had opened on (Concept 2, Concept 13) the previous tick
took exactly SEVEN new evidence events -- one for each channel the
token showed (hue, size, shape, speed, heading-x, heading-y, curl).
All seven landed on CONCEPT 13's stream. The monitor's ledger went
from 3 events to 10 on the 13-side, and stayed at 0 on the 2-side.

Concept 2 was not idle in those seven events. Its per-channel
likelihoods on this very token -- not the -3.367 whole-token weight,
but the seven numbers standing behind it -- are the COUNTERPART half of
each of the seven log-ratios the monitor banked. The monitor's whole
question is "would the counterpart have predicted this as well?", and
Concept 2 answered it seven times. What those answers never do is open
an event on Concept 2's OWN stream -- because a stream is indexed by
which concept the token COMMITTED to, not by which concepts were
scored.

That is the whole content of "the monitor's evidence basis is
committed observations only", shown rather than asserted. The
arithmetic needed to credit both streams was performed on this tick,
and one stream was credited.

The tick's second co-activation matters most. Waltzer#1's token
commits to Concept 6 at 26.364, with runner-up chain 13's track at
5.468 -- both above novelty. So the pair (CONCEPT 6, CONCEPT 13) is
nominated. This is the true two-individual kind pair of the storyline:
waltzer#1's veteran against waltzer#0's current concept. Unlike
(2, 13), BOTH of its members are receiving commits.

STATE AT THE CLOSE OF TICK 627: Concept 13 holds waltzer#0's track and
all seven channels; Concept 2 has taken its last committed
observation; monitor (2, 13) stands at 10 events to 0; and the true
kind pair (6, 13) is nominated, with both streams live.

--------------------------------------------------------------------------
## 8. Turn 6 (ticks 628-634): a prediction fails, and buys a change law
--------------------------------------------------------------------------

Concept 13 is one tick old and holds no change law for anything. So
every channel of chain 13 asserts PERSISTENCE: predict no change, at
twice the channel's sensor noise.

The confirm rule has no tuned tolerance anywhere in it. The observed
change is scored twice -- once under the asserted change law, once
under the background's own law of how much things change in this world
-- and the assertion is CONFIRMED if and only if the ratio of the two
favors the assertion. That ratio is recorded for every resolved
channel, so the rule can simply be read off. Here it is on chain 13's
heading-x, tick by tick; the assertion in each row was emitted on the
previous tick.

    resolved  asserted            observed   ratio    verdict
    --------  ------------------  ---------  -------  ---------
      628     +0.000 +- 0.040      +0.098    +1.482   CONFIRMED
      629     +0.000 +- 0.040      +0.207    -0.434   FAILED
      630     +0.207 +- 0.040      +0.101    +1.300   CONFIRMED
      631     +0.154 +- 0.060      +0.114    +2.922   CONFIRMED
      632     +0.141 +- 0.053      +0.127    +3.308   CONFIRMED

Tick 628 is the rule doing its real work. A +0.098 change against a
"no change" assertion sits two and a half of the assertion's own
widths out, and it is CONFIRMED anyway -- because a change that size
is even less likely under the background law than under the
assertion. Nothing here is being compared to a tolerance; the
comparison IS the verdict.

Tick 629 is the single failure. It is the only one heading-x suffers
in this whole stretch, and one is all the escape ladder needs.

At the close of tick 629 the learner collects THAT TICK'S failed
channels -- only that tick's. There is no growing pile of unexplained
changes waiting to reach a threshold. It then asks for the smallest
structure that would have covered them. For a failed value change on a
channel with no change law, the smallest structure is a change law,
and one is acquired on the spot from the single observed delta: a
heading-x TRANSFORM for (Concept 13, Context 1), whose location IS the
+0.207 that just failed, at the one-datum birth width 0.040.

The very next assertion, emitted at the end of that same tick 629, is
that number. Sculpting then walks it in -- 0.207, 0.154, 0.141, 0.137,
0.145 -- toward the world's true per-tick rotation of the heading.

Tick 633's emission for chain 13 reads (one real prediction, exactly
as emitted):

    heading-x: predicted change +0.145 +- 0.044   (own transform)
    curl:      +0.000 +- 0.160                    (persistence)
    hue, heading-y, shape, size: +0.000 +- 0.040  (persistence)
    speed:     +0.000 +- 0.004                    (persistence)

Each channel asserts from the FIRST rung of the fallback ladder that
covers it. The six rungs, top to bottom: own exact transform, else
context-marginal pool, else concept-marginal pool, else PARENT
INHERITANCE, else the sculpted type-level world prior, else
PERSISTENCE.

Six of the seven channels here fall all the way to the bottom rung,
and their widths say so. The numbers 0.040, 0.160 and 0.004 are
exactly twice the declared sensor noise of hue/heading/shape/size, of
curl, and of speed. That is persistence's birth width -- the same
numbers Turn 1 printed on tick 1, with nothing known at all.

The emission resolves on the next tick: heading-x observed +0.069
against predicted +0.145 +- 0.044, ratio +2.135, CONFIRMED. Over the
700 traced ticks the running record is 33,186 confirmed of 33,531
scored channel-predictions (0.990), 345 failed, and 32 expired
(change unobservable, excluded).

TWO RUNGS THAT NEVER FIRE, FOR TWO DIFFERENT REASONS.

The fourth rung is the inheritance walk. Suppose a waltzer kind parent
existed, holding a curl transform -- the kind's +0.14-per-tick turn
law. Then chain 13's curl line, newly founded and transformless and
asserting persistence at width 0.160, would instead have asserted the
parent's sculpted law at first sight. That is the measured payoff on
worlds where hierarchy exists: a third to a half of emissions
inherited. Here the walk finds no ancestor, since the parent count is
zero at every recorded window, so this rung never fires in this world.
That is a fact about the world the learner was given.

The fifth rung never fires either, and this one is a fact about the
build. The fifth rung is the sculpted type-level world prior -- the
theory's "what changes look like around here in general". Before it
will construct that rung, the predictor asks the background component
for its accumulated change statistics. Nothing anywhere in the
implementation ever writes them: the only two places in the source
that mention those statistics are the two places that read them.

So the fifth rung is not merely unexercised by this world, as the
fourth is. It is unconstructed in this build, for every world. Every
predictive fallback printed anywhere in this walkthrough is
persistence, and the gap between parent inheritance and "predict no
change" is currently empty by construction. That is why a
six-hundred-tick-old system still asserts the same +-0.040 that Turn 1
asserted on its first tick: for an unlearned channel, there is nothing
between the two.

STATE AT TICK 634: chain 13 asserts its own heading-x transform,
+0.145 +- 0.044, and falls to persistence on every other channel;
rungs four and five of the fallback ladder have never fired.

--------------------------------------------------------------------------
## 9. Turn 7 (tick 633): the starved fire -- the central problem
--------------------------------------------------------------------------

While predictions rode, the pair monitor on (Concept 2, Concept 13)
was accumulating evidence -- on ONE side only. Here is its state at
the fire, from the instrumented replay.

    stream a (Concept 2):   0 deduplicated events since nomination
    stream b (Concept 13): 41 deduplicated events; per-channel counts
        hue 7, heading-x 7, heading-y 6, curl 5, size 5, shape 4,
        speed 4, heading-x-change 3 -- every channel OPEN
    stream b consolidation wealth (min of its four processes): 7.989

At tick 633 stream b's wealth crossed the 6.908 boundary, and the
consolidation trigger FIRED. On the live stream, everything agrees:
the two concepts ARE the same individual. The archived event, in full:

    tick 633  pair (2, 13)  shape = DEFERRED  starved = true
    min wealth: stream a 0.000, stream b 7.989

The starved-fire rule -- one-sided evidence buys no structure --
inspected the silent stream and deferred. The monitor is re-armed;
nothing is built; nothing is retired.

This same event repeats for this pair's successors, and for every
same-individual veteran/rebirth pair the rotation manufactures:
(Concept 6, 18), (13, 28), (2, 36), and so on throughout the
8,000-tick run. The tally is 58 CONSOLIDATION FIRES, 58 STARVED
DEFERRALS, ZERO SHAPES DECIDED.

By run end the monitor pool holds 194 open monitors of 197 ever
opened, and zero consolidation certificates. The ontology holds 50
flat concepts and zero parents, for the 17 object identities the world
ever exhibited -- the twelve it started with, plus five molt
successors (waltzer#2 at tick 1501, strider#2 at 3001, stump#2 at
4501, twirler#2 at 6001, pacer#2 at 7501). Three concepts per
identity, for a world of twelve things.

The deferral is not a certificate failure. The same build certified
503 SHARED and 507 DIVERGENT channels on pairs whose streams both
fill. It is a SUPPLY failure, manufactured upstream by commit routing:
the argmax gives the runner-up nothing, and the monitor's evidence
basis is committed observations only, so the question "are these two
one thing?" is asked forever and fed never.

By tick 2250 the starvation is numerically absurd, and worth printing
once. What follows is NOT two further fires. Exactly one fire event
exists for this pair in the whole run: the tick-633 one above. The
trigger is nevertheless re-evaluated on every subsequent tick, and
once a pair has been armed the repeat deferrals are silent. This is
the state it keeps re-evaluating. At tick 2250: stream a, 0 events,
sixteen hundred ticks after nomination; stream b, 8,066 events, with
accumulated agreement wealth 617.2. At tick 2876: 0 against 12,649,
wealth 829.9. The answer is the same every time, and it is the only
answer available.

STATE AFTER THE FIRE: nothing built, nothing retired, the monitor
re-armed. By run end: 58 fires, 58 starved deferrals, 50 flat
concepts, zero parents.

--------------------------------------------------------------------------
## 10. Turn 8 (ticks 650-700): the identity monitors, quietly healthy
--------------------------------------------------------------------------

Each live track carries an INSTANCE IDENTITY MONITOR: a per-instance
e-process testing the claim "the committed concept, frozen at commit
time, still explains this instance" against the frozen rival
population. (Turn 4's context monitor is its situation-tier
counterpart.) Real wealths from the trace's tick-650 snapshot:

    chain 6  (waltzer#1 on Concept 6):  W = -104.066  (55 events)
    chain 13 (waltzer#0 on Concept 13): W =   -6.274  ( 3 events)

Negative wealth is evidence FOR the commitment. Each deduplicated
event adds the log-ratio of the challenger mixture to the incumbent,
and the incumbent keeps winning. The reopening boundary is +6.908.

One concrete update. Between the tick-650 and tick-700 snapshots,
chain 6 scored exactly ONE further deduplicated event -- dwell
deduplication at work -- moving W = -104.066 (55 events) to -104.850
(56 events), an increment of -0.784.

No instance identity monitor fired in the 700 traced ticks, and in the
full 8,000-tick run the per-instance identity layer fired zero times.
The instance tier is not where this world's trouble lives.

STATE AT TICK 700: the two waltzer tracks sit far below the reopening
boundary, and no instance identity monitor has fired -- not in the
traced run, and not in the full 8,000-tick run.

--------------------------------------------------------------------------
## 11. Turn 9 (the long run): the monopoly at scale, the kind pair starves
--------------------------------------------------------------------------

Here is the full 8,000-tick commit ledger for the waltzer lineage --
hidden truth against the learner's concepts. Every number is a
lifetime count of bound observations, founding included.

    individual                    concepts and commits
    ----------------------------  ------------------------------------
    waltzer#0 (ticks 1-1500)      Concept 2: 125    Concept 13: 875
    waltzer#2 (molt successor)    Concept 13: 1125  Concept 28: 1000
                                  Concept 36: 2000
    waltzer#1                     Concept 6: 875    Concept 18: 1000
                                  Concept 24: 1000  Concept 33: 1000
                                  Concept 41: 1000  Concept 47: 625

The pattern is this. Every long absence ends in a re-entry argmax like
Turn 4's. Sometimes the veteran is re-elected: at tick 2126,
waltzer#2's re-entry token goes to Concept 13 at +2.682 against
novelty's -0.377, with the founding veteran Concept 2 back at -2.570.
More often, novelty narrowly wins and a fresh concept takes the
monopoly.

Below are ALL TEN of the waltzer lineage's re-entries in 8,000 ticks.
Each row is the FIRST tick of an attendance span -- the tick the
hidden truth records as a scheduled re-encounter. The columns are the
winner's score, the reserved novelty hypothesis's score, and the
best-scoring veteran concept. The novelty column is blank on the rows
novelty itself won, where it would repeat the winner's score.

    tick   individual  winner           score    novelty  best veteran
    -----  ----------  ---------------  -------  -------  --------------
     626   waltzer#0   novelty (-> 13)   -0.035    --      C 2    -0.468
    1376   waltzer#1   novelty (-> 18)   -0.127    --      C 6    -5.987
    2126   waltzer#2   Concept 13        +2.682   -0.377   C 2    -2.570
    2876   waltzer#1   novelty (-> 24)   -0.786    --      C13    -1.799
    3626   waltzer#2   novelty (-> 28)   -0.689    --      C13    -0.819
    4376   waltzer#1   novelty (-> 33)   -0.569    --      C24    -1.099
    5126   waltzer#2   novelty (-> 36)   -0.641    --      C 2    -3.715
    5876   waltzer#1   novelty (-> 41)   -0.600    --      C24    -3.110
    6626   waltzer#2   Concept 36        +3.757   -0.655   C28    -0.962
    7376   waltzer#1   novelty (-> 47)   -0.737    --      C41    -1.118

Eight of the ten go to novelty. The two survivals are won WITHOUT a
track. Both winners are bare concept interpretations, committing onto a
chain that opens on that very tick -- chain 25 at tick 2126, chain 61 at
6626. Concept 13's earlier chain ran to tick 1625 and then died during
the 500-tick absence, exactly as chain 2 died in Turn 4.

That makes the two survivals the stronger exhibit, not the weaker one.
On a first-glimpse re-entry token the veteran can only be re-elected on
RELATIONAL fit, and even a large relational term barely carries it. At
tick 2126 Concept 13 scores +2.682 = prior -3.997 + features -1.748 +
priming +0.754 + count 0.000 + relations +7.673. So +7.67 nats of
relational evidence buys a margin of only 3.06 nats over the novelty
hypothesis. Tick 6626 has the same shape -- Concept 36 at +3.757, with
relations +8.776 against a prior of -4.553 and features of -2.356 --
for 4.41 nats. The best-scoring TRACK interpretation at tick 2126 does
not belong to the winner at all. It belongs to Concept 18, riding the
OTHER waltzer's live chain, and it scores -4.126.

It matters that the table is read at these ticks and no others. A
hundred ticks into an attendance span, the same incumbent scores
twenty-odd nats. At tick 2249 -- 123 ticks into the span that opened
at 2126 -- Concept 13 scores 20.777. But by then it is defending a
track it never lost, which is a different and much easier question
than the one asked on the first tick back.

Tick 2876 deserves its full ranking, because it shows the monopoly
crossing individuals. Waltzer#1 returns from absence, and its
three-channel re-entry token ranks its interpretations like this:

    novelty                                       -0.786   <- wins
    Concept 13 via its live track (waltzer#2's
      veteran -- the OTHER individual's concept)  -1.799
    Concept 18 (waltzer#1's own newest veteran)   -3.512
    Concept 2  (waltzer#0's founding concept)     -4.067
    Concept 6  (waltzer#1's own founding concept) -5.688

The other individual's veteran outbids this individual's own concepts
by 1.7 nats, on this individual's own token. Concept 13's edges are
fresher-sculpted and it holds a live track. Concept 18, meanwhile,
pays the same penalties Concept 2 paid in Turn 4: its
expected-but-absent curl term alone is -4.5 nats on a first-glimpse
token that cannot yet show curl, against a decayed prior of -3.7.

Had the reserved novelty share been a whisker smaller, waltzer#1's
stream would have been committed INTO the other waltzer's concept.
Routing would then have crossed the one boundary the kind structure
needs kept clean. As it is, novelty wins, the flat population grows to
50, and every pair question is re-asked from scratch.

And the true kind pair? The monitor on (Concept 6, Concept 13) is the
one nominated at tick 627, with both streams filling. By tick 2250 it
had reached this certified ledger (replay, verified):

    channel                verdict     events (6 / 13)
    ---------------------  ---------   ---------------
    curl      (feature)    SHARED        184 /  818
    hue       (feature)    SHARED        178 /  821
    shape     (feature)    SHARED        180 /  837
    speed     (feature)    SHARED        184 /  807
    heading-x (change)     SHARED        203 /  921
    heading-y (change)     SHARED        197 /  914
    size      (feature)    DIVERGENT     191 /  846
    heading-x (feature)    DIVERGENT     227 / 1056
    heading-y (feature)    OPEN          237 / 1040
    curl      (change)     OPEN            0 /  668

Six SHARED channels: the kind's whole shared payload, certified. Size
DIVERGENT: the true individual boundary, certified. This is the hoist
signature, one step from the kind parent. But the shape rule fires
only at FULL certification, and two channels are OPEN -- one of them,
curl-as-change, with ZERO events on Concept 6's stream.

Concept 6's silence arrived in two steps five hundred ticks apart, and
they are the same two steps Turns 4 and 5 walked for Concept 2.

FIRST, at tick 876, the attention window simply moved off waltzer#1;
its attendance span was ticks 1-875. Concept 6 stopped being offered
tokens at all. Its last committed observation is tick 875's, and no
argmax was lost to make that happen.

SECOND, when waltzer#1 came back at tick 1376, the re-entry argmax
went to novelty by 5.86 nats and birthed Concept 18. That turned the
pause into a permanent silence, because the monopoly had moved to a
different concept.

Every monitor channel that came alive after tick 875 is therefore
starved on the 6-side, and the familiarity floor rightly refuses to
certify a channel one of whose streams has never reported. Stream a's
event total is frozen at 1,781 from tick 875 to the end of the run.
The kind pair is not refuted. It is one starved channel --
manufactured by the same commit routing -- away from the correct
answer, forever.

One honest wrinkle in that ledger, since Turn 3 printed the other half
of it. The two heading-CHANGE channels are certified DIVERGENT on the
founding pair (Concept 2, Concept 6), at ticks 30 and 63, on six and
seven events per stream. They are certified SHARED here, on (Concept
6, Concept 13), at roughly 200 events against 900.

SHARED is the truer answer. Both waltzers turn by the same +0.14 per
tick, so their heading CHANGES really are interchangeable, however far
apart their instantaneous headings are. The early verdicts were struck
on the six and seven events per stream just printed -- well clear of
the familiarity floor's two, but a handful against the hundreds the
later ledger carries -- and a certificate does not revisit: once a
channel terminalizes, it stays terminalized.

The instantaneous heading channels, by contrast, certify DIVERGENT in
both ledgers. That verdict is a true report of the two streams and a
false report of the kind -- the orbital-phase gap of Turn 3, seen
twice.

That is the whole headline negative, in one monitor. The certified
route knows the right shape and cannot reach the fire; and the 58 of
58 fires that DO trigger are on same-individual pairs whose other
stream is fully silent, so they defer.

STATE AT TICK 2250: the (6, 13) ledger stands at six SHARED, two
DIVERGENT and two OPEN, one of the open ones with zero events on the
6-side. Stream a is frozen at 1,781 events to the end of the run, so
full certification never arrives and the hoist never fires.

--------------------------------------------------------------------------
## 12. Turn 10 (the runner-up variant): evidence flows, the pair is refuted
--------------------------------------------------------------------------

The campaign's candidate cure feeds the monitors from RUNNER-UP
scores. Both concepts are scored on every token anyway. So a
directional adequacy monitor can ask "is the runner-up an adequate
stand-in for the winner on the winner's own committed stream?",
accumulating the same per-channel log-ratios prequentially, with no
dependence on the runner-up ever winning a commit. The retained
8,000-tick runner-up-variant run shows both what this fixes and what
it costs.

Here is one turn of it, on the true kind pair. The pair (Concept 6,
Concept 13) is nominated at tick 627, as before. The adequacy
monitor's wealth now grows every tick either member commits, so there
is no starvation. At tick 628 -- one tick later -- it crosses the
boundary at wealth 8.22 over 6.908, and the null "the counterpart
predicts this stream interchangeably" is REFUTED. The net per-channel
record names heading-y and SIZE as the separating channels.

Size is the true individual trait, so the refutation is CORRECT at the
individual grain: these are two individuals, not one. And it closes
the pair question as "distinct" without ever posing the kind question.
(The founding pair (2, 6) had already been refuted the same way at
tick 12, wealth 7.30.)

What this variant then builds, it builds elsewhere. At tick 1500 its
three-way comparison consolidates (Concept 2, Concept 13) -- the
SAME-INDIVIDUAL veteran/rebirth pair -- under a new parent, Concept
19. It hoists eight shared channels, including size, correctly
interchangeable HERE since both members are one individual, and leaves
one change-law override below.

Structure forms and evidence flows. But the celebrated parent sits
over a pair the oracle says should simply have MERGED -- one
individual, re-encountered -- not been abstracted over. The run then
walks its structure back piecewise: the variant's only other parent,
over the strider same-individual pair, is dissolved and devolved at
tick 2575, and a child eviction fires on this one at tick 4000. Across
the variant's whole run, no parent spans two true individuals of one
kind.

Both routes, then, fail the same final inch, from opposite sides. The
certificate route starves before the fire. The runner-up route reaches
verdicts on every pair, but renders them at the individual grain,
refuting the siblings on size before any mechanism asks what they
share.

STATE AT THE VARIANT'S RUN END: every pair reaches a verdict; two
parents have formed, both over same-individual pairs, and the run
walks that structure back piecewise; no parent spans two individuals
of one kind.

--------------------------------------------------------------------------
## 13. What this walkthrough showed
--------------------------------------------------------------------------

Everything below is a restatement of observed numbers, tied to the
decisions that are the author's to make.

1. THE INSTRUMENTS WORK. Matching separates twelve near-identical
   individuals essentially without error: 63,950 committed
   observations, with 10 strays across a true kind boundary in the
   whole run, all of them between the world's two static kinds, dome
   and stump. Sculpting converges each concept's edges onto the
   generative constants -- Concept 6's hue location reaches 0.100 at
   predictive scale 0.020, against truth 0.100. Prediction confirms
   at 0.99, and its escape ladder acquires real change laws, such as
   the +0.145 heading prediction. And the certificate layer, once
   fed, renders the right per-channel verdicts on every waltzer
   channel that carries a stable trait: size DIVERGENT in 7 events
   per stream, the four kind/super-kind constants SHARED at 41-64.

   The heading channels are the honest exception, and point 6 keeps
   them. Instantaneous heading certifies DIVERGENT from orbital phase
   alone, which the hierarchy truth does not count as a kind-grain
   difference; and the heading-change channels carry opposite
   verdicts on two different waltzer pairs (Turn 9). Nothing in this
   storyline failed for lack of a working instrument.

2. COMMIT ROUTING IS THE SINGLE GATE, AND IT SHOWED UP TWICE IN ONE
   STORYLINE.

   (a) Veteran/rebirth pairs. The argmax hands the token monopoly to
   whichever concept holds the live track, by margins of 10-30 nats,
   every tick, from the continuation bonus plus compound sculpting.
   So the other stream sits at literal zero -- 0 events against
   12,649, wealth 829.9, deferred -- and all 58 consolidation fires
   in 8,000 ticks are starved deferrals.

   (b) The true kind pair. Both streams fill for 875 ticks and
   certify the entire hoist signature: six SHARED, size DIVERGENT.
   Then the attention window moves off waltzer#1, and five hundred
   ticks later its re-entry argmax hands the monopoly to a fresh
   concept. The 6-side stream freezes for good at 1,781 events, and
   the one channel born after the freeze -- curl-as-change, 0 against
   668 -- holds the ledger OPEN forever.

   The deferral rule and the familiarity floor each behave exactly as
   ruled. Their composition with argmax routing is what starves the
   fire. This is the final report's Priority 1, here reduced to two
   named monitors, and it turns on the queued ruling: is
   committed-stream-only truly the intended evidence basis of a pair
   monitor, when both members' scores are computed on every token
   anyway?

   Turn 5 exhibits the exact tick that question is about. At tick 627
   the learner scored both concepts on one token -- whole-token weights
   of 11.169 for Concept 13 and -3.367 for Concept 2, and the
   per-channel likelihoods standing behind them. It credited seven
   evidence events to Concept 13's stream and none to Concept 2's. And
   it used Concept 2's per-channel likelihoods anyway, as the
   counterpart half of all seven log-ratios. The
   walkthrough's numbers say every other part of the consolidation
   pipeline is already standing by.

3. THE STARVED-FIRE READING HAS ITS MEASURED FACE. Suppose the
   one-sided cap had instead REQUIRED a reversible hoist on a starved
   fire. Then the 58 deferrals would have been 58 parents over
   veteran/rebirth pairs -- structure copied from silence. The
   deferral chosen reads as correct in this storyline. What it cannot
   do is substitute for fixing the supply.

4. ACQUISITION-VS-RE-ELECTION IS A KNIFE EDGE THE THEORY CURRENTLY
   LEAVES TO NOISE. The re-entry argmax was decided by 0.43 nats at
   tick 626 and 1.01 at 2876, with the reserved novelty share
   standing at 0.97 and 0.46 respectively. The share is held high
   early by the rotation's steady stream of first attendances, and
   the veterans pay decayed-prior and expected-but-absent penalties
   on a three-channel first glimpse.

   Sometimes the veteran survives, and just as narrowly: two of the
   lineage's ten re-entries went to the incumbent, at ticks 2126 and
   6626, by 3.1 and 4.4 nats. Each novelty win is individually
   reasonable, and monitor-repairable in principle. In practice each
   one re-routes a monopoly, kills a monitor stream, and re-asks
   every pair question. The concept-tier analogue of the context
   tier's incumbent question (final report 3.2) is visible here in
   single-nat margins.

5. THE GRAIN QUESTION IS REAL AND NOW HAS A CLEAN EXHIBIT. The
   runner-up route proves evidence CAN flow without commits. It then
   promptly closes the sibling pair as "distinct" on size -- wealth
   8.22, one tick after nomination -- which is true at the individual
   grain and silent at the kind grain. Meanwhile its formation engine
   builds its parent over a same-individual pair the oracle would
   merge.

   Distinctness-at-individual-grain and shared-payload-at-kind-grain
   are BOTH certified facts about the same pair in the pairwise
   build's ledger (Section 11's table). Today no rule consumes the
   pair of facts together. The kind parent's whole content is sitting
   in that table, waiting for the ruling that lets a mixed certified
   ledger -- or a starved-but-mixed one -- act at the grain it has
   already earned.

6. THREE SMALLER OBSERVED FACTS WORTH KEEPING.

   (a) The instantaneous heading channels certify DIVERGENT purely
   from orbital phase. The monitor compares streams, not laws -- a
   like-for-like conditioning gap of the same family as the ruled
   regime conditioning. The heading-change channels, meanwhile,
   certify DIVERGENT on one waltzer pair at six or seven events per
   stream and SHARED on another at two hundred against nine hundred,
   with no route back for the earlier verdict.

   (b) The per-channel fallback ladder plus escape acquisition worked
   exactly as repaired: no silent channel deaths in this run's 33,531
   scored channel-predictions.

   (c) This last is a build finding rather than a theory finding, but
   it should not be carried silently. The fallback ladder's FIFTH
   rung -- the sculpted type-level world prior -- is never
   constructed in this implementation, in any world, because the
   background statistics it is built from are read in two places and
   written in none. Every fallback assertion in this document is the
   sixth rung, persistence. It costs nothing in this run, since there
   is no fourth rung either, for want of parents. But any future
   measurement of "how often does prediction fall all the way to
   persistence?" is currently measuring a four-rung ladder.

Which closes the storyline the opening promised. The waltzer pair's
kind parent is not missing for want of a working mechanism: matching,
sculpting, prediction and certification each did their job, and the
parent's whole content sits certified in Turn 9's ledger. What is
missing is a supply of evidence for the stream the argmax silences,
and a rule that lets a mixed ledger act on what it has already
earned.

--------------------------------------------------------------------------
## Sources (for verification; not needed to read this document)
--------------------------------------------------------------------------

All under experiments/abstraction-experiment/runs/:

- walkthrough-threetier-t700-s1-rabcde -- the 700-tick traced run this
  walkthrough narrates (trace.txt; regenerable via the harness with
  gym threetier, seed 1, routes abcde, --trace, PYTHONHASHSEED=0).
  Verified decision-identical over its whole 700-tick span (all 5,620
  matching, nomination, and fire events) to the same ticks of the run
  below. The only textual difference between the two logs over those
  ticks is five empty fields the newer event schema adds to the tick-1
  context-birth record; no decision record differs.
- w3fix-threetier-t8000-s1-rabcde -- the retained 8,000-tick run: the
  58/58 starved-fire record, the certificate history, the commit
  ledger, the re-entry margins (events.jsonl, truth.jsonl).
- ruvar-threetier-t8000-s1 -- the retained runner-up-variant run
  (Turn 10: the tick-628 refutation, the tick-1500 parent).

Score decompositions, edge before/after states, and monitor internals
were captured by an in-process replay of the same seed/configuration
(scratchpad replay scripts), with every quoted total checked against
the corresponding archived event to the printed digit.
