# Equivalence Monitors -- System Integration and Failure Modes
# (Exploration C of the adversarial shadow-monitor design effort)

STATUS: DRAFT exploration notes for the author, 2026-08-04. Nothing here
is ruled. This document develops the author's commission -- "shadow
monitors for shadow concepts ... track multiple concepts' performance
over time and see if they equally predict the same concept ... used for
both concepts and contexts ... explore whether it solves the initial
day/night context formulation" -- from the SYSTEM INTEGRATION side: how
an equivalence monitor plugs into everything already designed, and where
it breaks. Companion explorations cover the core construction and the
mathematics; this document is deliberately self-contained (every
mechanism it uses is summarized inline) and collects every choice the
author must make in the decision register of Section 9 (items EC-1 to
EC-15). No tuned thresholds are introduced anywhere; every boundary is a
computed comparison, an inherited declared constant, or a self-measured
fluctuation scale. The existing abstraction/consolidation design draft
(research/abstraction-mechanism-draft.md) is NOT modified by this
document; where this proposal would supersede parts of it, that is
stated explicitly and left to the author.

--------------------------------------------------------------------------
## 1. The object, defined
--------------------------------------------------------------------------

### 1.1 What the theory already has (summarized, so this is self-contained)

An IDENTITY MONITOR (the matching architecture's instrument, embodying
the prediction-monitor ruling) attaches to a tracked instance committed
to concept C0. Its NULL is C0 FROZEN at commit time. Its CHALLENGER is a
predictable mixture of: (i) all rival concepts at their commit-time
ledger masses; (ii) a SHADOW -- a virtual concept seeded empty and grown
prequentially from the instance's own record (each event scored under
the shadow's current state, then the shadow updates by ordinary
sculpting); (iii) the background base measure. Each deduplicated
evidence event (first binding of each feature/relationship type per
encounter; first resolution of each transform type, plus at most one
further increment per newly distinguishable outcome bucket) moves a
wealth statistic W by the log-ratio of the challenger mixture against
the frozen null. W is an e-process: under the null it cannot drift up,
so crossing the boundary log(1/alpha), valence-lowered, certifies at
lifetime error rate alpha that SOMETHING out-predicts the committed
structure. Firing triggers a one-shot exact re-arbitration over the full
record: RETAIN, REASSIGN to a rival, or BIFURCATE (materialize the
shadow as a new concept). The design separates WHEN (the always-on
e-process) from WHAT (the flip-time re-arbitration).

The theory also already contains two further prequential accumulators of
the same species: the OVERRIDE DIVERGENCE accumulator (child's own
prequential predictive versus the inherited ancestor edge, on the
child's committed observations; drift up births an override, drift down
retires it) and the MEMBERSHIP ADVANTAGE (its negation aggregated over
inherited channels; falling below its band evicts a child from its
parent). Both compare two predictors on one shared stream and act on the
accumulated differential.

### 1.2 The equivalence monitor

For a NOMINATED PAIR of committed structures (A, B) -- two concepts or
two contexts -- let the non-committed one shadow-predict the same
observation stream the committed one is being scored on, and accumulate
the performance differential:

  G_AB += r_A(o) - r_B(o)

per deduplicated evidence event o, where r_X(o) is the same log-ratio
against background that matching and the identity monitors already
compute (features, relationships, transform outcomes; bounded below by
the occlusion floor, so no infinities). Alongside G_AB, two per-side
wealths accumulate against the background fallback: W_A (A's evidence of
beating background on this stream) and W_B (B's). Three long-run
outcomes:

  1. G_AB DRIFTS POSITIVE: the incumbent out-predicts the counterpart;
     the equivalence challenge dies. (The pair is genuinely two
     things, or at least B has no claim on this stream.)
  2. G_AB DRIFTS NEGATIVE: the counterpart out-predicts the committed
     structure -- exactly the existing identity monitor's territory,
     and in fact its mechanism: B is a component of the identity
     monitor's challenger mixture, and sustained negative drift is
     what makes that monitor fire and re-arbitrate to REASSIGN.
  3. G_AB HOVERS WITHIN ITS OWN FLUCTUATION BAND WHILE W_A AND W_B
     BOTH GROW: sustained predictive interchangeability -- the two
     structures predict the same observations equally well, and both
     predict them well. This is the theory's own definition of
     sameness ("predict the same as each other"), read prequentially.
     The CONSOLIDATION VERDICT fires (Section 2 gives the exact
     construction).

One observation before anything else: outcome 2 shows the equivalence
monitor is not a new species but the COMPLETION of a family. An identity
monitor is an equivalence monitor whose counterpart is the whole rival
mixture plus a virtual shadow; an override accumulator is an equivalence
monitor between a child's local chain and its inherited edge; the
membership advantage is its signed aggregate. What is genuinely new is
(a) the pair-focused differential ledger with its own verdict, and
(b) outcome 3 -- the zero region, which no existing monitor consumes.
Today, hovering evidence of interchangeability is discarded; this
proposal is the machinery that consumes it.

### 1.3 The grand symmetry, stated for the author

If ratified in full, every structural revision fires through one
prequential monitor family, and snapshot record comparisons never issue
a structural verdict alone:

  BIRTH    = the monitor's virtual counterpart (the shadow) resolving
             in the shadow's favor -- already the designed bifurcation
             route, and (Section 6.4) the empirically verified route
             for context birth against shared evidence.
  SPLIT    = identity monitor firing -> re-arbitration -> bifurcate.
             Already designed; unchanged.
  MERGE    = equivalence monitor outcome 3 (hover while both beat
             fallback) -> consolidation verdict.            (new)
  DISSOLVE = the child-vs-parent equivalence monitor reaching
             outcome 3 (the child's overrides earn nothing over the
             inherited structure on the child's own stream).  (new;
             re-homes the record-based dissolution statistic)
  REASSIGN / ADOPT-EVICT = outcomes 2 and the membership aggregate,
             already prequential.

The record machinery (retained instance observations, conjugate
marginal replays, journaled founding states) is NOT displaced: it keeps
the WHAT role everywhere -- what partition of channels, what founding
posteriors, what journal entries -- exactly as flip-time re-arbitration
keeps the WHAT role for splits. Section 4 argues this division of labor
in full.

--------------------------------------------------------------------------
## 2. The consolidation verdict, constructed without thresholds
--------------------------------------------------------------------------

Outcome 3 is an ACCEPTANCE, not a rejection: "the differential hovers at
zero" is the null of an equivalence test, and no e-process boundary
crossing certifies a null directly. Naively one would introduce an
equivalence margin ("differential stays within delta") -- a tuned
threshold, forbidden. The construction below avoids it using only
inherited quantities.

INGREDIENT 1 -- BOTH-BEAT-FALLBACK, certified. W_A and W_B are each
ordinary e-processes against the null "background explains this stream".
Require each to cross the standard boundary log(1/alpha) (the same
inherited error-rate constant every monitor uses, valence-shifted the
same way) before the consolidation verdict may even be evaluated. This
is the guard against the equally-bad trap (Section 7.4): two structures
that are interchangeable because NEITHER explains the stream never
consolidate -- the stream is simply not theirs.

INGREDIENT 2 -- THE PRICED ARGMAX ON PREQUENTIAL EVIDENCE. The existing
merge rule is: pool when the two-chain evidence advantage fails to fund
the second node's existence, priced at one novelty purchase
log(1/p_new), valence-shifted, with a self-measured hysteresis band eta.
Keep that rule EXACTLY, but change what the evidence is: instead of the
replayed marginals of the two stored record summaries, the evidence for
"two structures beat one" is the monitor's own accumulated differential
record -- how much realized predictive advantage maintaining the
distinction actually delivered on live data. Concretely, alongside G_AB
the monitor accumulates the ROUTING GAIN: per event, the log-ratio of
the better-scoring member against the pooled predictive (the virtual
merged structure grown prequentially from the pair's union stream --
one more shadow, of the species the monitors already grow). Two
structures whose distinction never pays leave the routing gain hovering
near zero while its Occam cost -- the (1/2) log n per redundant
estimation chain that maintaining two posteriors costs prequentially --
grows without bound; the priced argmax therefore flips to pool at a
FINITE, computable evidence count for any truly interchangeable pair
(the fixed price log(1/p_new) plus the accrued Occam gap eventually
exceeds any bounded routing gain). No waiting period is declared; the
wait is bounded by the price arithmetic itself (Section 7.5 works the
drift cases).

INGREDIENT 3 -- HYSTERESIS AND FRESH EVIDENCE, inherited verbatim. The
verdict boundary carries the standard self-measured dead zone (the
running mean absolute per-encounter increment of the statistic it
guards, kept per pair), and every consolidation is a reversal-pair
member: it may be decided only on evidence accrued after the birth or
split it reverses, and the re-split instrument (the merged node's
ordinary identity monitors) exists from the moment it fires.

Summary of the verdict: CONSOLIDATE (A, B) exactly when (i) W_A and W_B
have each crossed log(1/alpha) on the pair's shared stream, and (ii) the
priced argmax over the monitor's accumulated prequential record --
routing gain versus node price plus Occam accrual -- favors one
structure, clear of the pair's self-measured band, on post-nomination
evidence. Constants used: alpha (inherited), p_new (inherited, the
reserved-mass ruling), the one-fluctuation hysteresis multiplier
(inherited convention). Nothing new.

--------------------------------------------------------------------------
## 3. Pair nomination, cost, and monitor lifecycle
--------------------------------------------------------------------------

### 3.1 Nomination (which pairs get a monitor)

Nomination reuses the candidate generators the abstraction draft already
argues for, plus two automatic sources:

- CO-ACTIVATION: on any input where two structures both individually
  outscore the reserved novelty hypothesis, the (winner, runner-up)
  pair is nominated. One pair per event -- the argmax's own top two --
  never the full clique (this bounds the spawn rate; Section 7.3).
- NEAR-SPAWN: immediately after any acquisition, the newborn and the
  runner-up on its founding instance.
- SPLIT-CHILDREN, automatically: every bifurcation newborn receives an
  equivalence monitor against the structure it split from (and, where
  the split lands it as a sibling under a parent, against that
  parent). This is the dissolution instrument; Section 5.
- CONTEXT TENURE RUNNER-UPS: the context tier's analog (Section 6.1).

Admissibility follows the abstraction draft's rules (summarized:
ancestor pairs are placement questions, not sameness questions -- they
route to the child-vs-parent monitor of Section 5, never to a peer
equivalence monitor, because the ancestor's evidence contains the
descendant's; sibling pairs compare on override channels only;
cross-parented pairs raise the undesigned re-parenting question and run
the two-way form only).

### 3.2 What the shared stream is, and what scoring costs

A and B are usually distinct structures matched on distinct instances,
so "the same observation stream" needs definition. Two regimes:

- SAME-EVENT PAIRS: the nomination event itself and every subsequent
  event where the pair co-activates. Both scores already exist --
  matching computed them to decide the argmax -- so the differential
  increment is FREE on these events.
- CROSS-STREAM SCORING: while the monitor lives, every deduplicated
  evidence event on a stream committed to EITHER member is also scored
  by the other member (read-only; Section 7.2). This is the part that
  costs: one extra structure evaluation per event, bounded by the
  counterpart's effective edge count on the event's channel, with
  open-world semantics pricing the counterpart's silence through the
  ordinary absence terms. Cost is therefore proportional to the
  pair's actual traffic, not to ontology size. SYMMETRY MATTERS:
  scoring only A's stream certifies "B explains A's instances" --
  absorption-shaped, not equivalence. Both directions feed one
  differential ledger. [EC-3]

Evidence events are deduplicated by the same per-encounter rule the
identity monitors use (first binding per type per encounter, plus
new-outcome-bucket increments). This makes the monitor inherit the OPEN
encounter-boundary ruling: what closes an encounter governs the monitor
evidence supply, and the measured record shows the two grammatical
readings of the dedup rule differ by orders of magnitude in supply under
never-ending encounters. This proposal RAISES the stakes of that ruling
again and does not make it. [inherited dependency, flagged]

### 3.3 Lifecycle: spawn, persist, retire

- SPAWN: at nomination. Per-pair state = the differential ledger G_AB
  (kept per channel, Section 7.7), the two fallback wealths, the
  routing-gain accumulator and its pooled shadow, the self-measured
  band, and the fresh-evidence provenance tag. This is the same state
  species the abstraction draft already retains per co-activating
  pair; the monitor is that state made active rather than lazily
  recomputed.
- PERSIST: across encounters and (context tier) across tenures. The
  monitor updates incrementally on new events only.
- RETIRE: when co-activation lapses. No timer is declared: monitor
  state decays on the SAME effective-evidence schedule as edges (the
  forgetting section's kappa decay toward the plasticity floor,
  applied to the monitor's accumulators once per event-opportunity on
  its own clock). A pair whose traffic stops sees its accumulated
  statistics decay back toward founding grain; when both fallback
  wealths have decayed below certification the monitor is retired and
  its state discarded (re-nomination starts fresh; the pair's
  retained records still exist for the WHAT step). This bounds live
  monitors without a cap constant -- but it inherits the OPEN
  absence-clock ruling (what clock decays a structure that had no
  opportunity to be tested), and raises its stakes. [EC-6]
- BUDGET: the population of live monitors is bounded by (nomination
  rate) x (lifecycle length), both measured quantities. A flat
  population of k near-duplicates can still transiently hold O(k^2)
  monitors; Section 7.3 states this honestly and why it
  self-extinguishes.

### 3.4 Error accounting

The split direction (outcome 2) spends the identity error budget
exactly as today -- it IS the identity monitor path. The consolidation
direction spends alpha twice per verdict (once per fallback-wealth
certification); a false consolidation additionally has a live reversal
route (the merged node's identity monitors, which re-split at ordinary
prices). Whether the author wants one shared alpha ledger for both
directions or separate ledgers is [EC-7].

--------------------------------------------------------------------------
## 4. Division of labor with the record-based three-way comparison
--------------------------------------------------------------------------

### 4.1 The incumbent design, summarized

The existing abstraction draft's engine is a RECORD-BASED THREE-WAY
COMPARISON: on co-activation, score three hypotheses over the pair's
retained instance records -- fully separate, fully pooled, or partially
pooled (a parent holding the shared channels with the pair as
overriding children) -- by closed-form conjugate marginal replays,
priced by node count, with self-measured hysteresis. Partial pooling
winning IS abstraction: the parent hoists shared channels; children
keep overrides. A record-based dissolution statistic (the child's
divergence evidence against its siblings read through the parent)
completes true merge as hoist-then-dissolve. That design carries one
decision it explicitly requires and cannot make -- its behavioral-
evidence decision: the measured record shows transform statistics grow
monotonically anti-pooling with pair age, and in the flagship measured
case a TRUE duplicate pair carried a +160-nat behavioral anti-pooling
wall built by the learner's own churn-split transform statistics while
feature evidence voted 70 nats PRO-merge; under the three-way test the
artifact parks the pair permanently as a parent with two spurious
children, and blocks dissolution too. The draft asks: should matured
behavioral evidence be discounted, bounded, or admitted at face value?

### 4.2 Why the equivalence monitor dissolves that question

The wall exists because the record comparison scores STORED SUMMARIES,
whose provenance can be the learner's own history rather than the
world. The equivalence monitor scores REALIZED PREDICTION on live
observations, where artifact statistics cannot testify -- only their
predictive consequences can. For the measured wall pair, one of two
things happens on a live shared stream, and both cure it:

- If the two artifact-laden posteriors are EQUALLY wrong (both
  variance-inflated by the same churn history), their predictions are
  equally mediocre: the differential hovers, both still beat
  background on features and ordinary behavior, and outcome 3
  consolidates the pair. The +160-nat stored wall never enters the
  monitor at all -- there is no term in G_AB that reads stored
  summaries.
- If one posterior is closer to the entity's true behavior, the
  differential DRIFTS toward it: outcome 2, and the ordinary
  reassign path drains the worse duplicate, which then dissolves or
  retires at standard prices.

Either way the permanent refusal becomes a finite-evidence resolution.
The answer this gives to the behavioral-evidence decision is neither
"discount" nor "bound": ADMIT BEHAVIORAL EVIDENCE AT FACE VALUE, BUT AS
LIVE PREQUENTIAL PREDICTION, AND NEVER LET STORED BEHAVIORAL SUMMARIES
ALONE DECIDE A DESTRUCTIVE MERGE. [EC-10]

### 4.3 The architecture argued: monitor decides WHEN-destructive,
### records decide WHAT (and keep the reversible verdicts)

Three architectures were considered:

- BOTH VERDICTS LIVE INDEPENDENTLY (records keep issuing sep/pool/part
  verdicts; monitors also issue consolidation verdicts). REJECTED:
  the two can disagree on the same pair in the wall regime by
  construction (that is the point of the monitor), and two
  authorities issuing opposite structural verdicts on one pair is
  churn by design.
- RECORDS PRIMARY, MONITOR AS WALL-REGIME TIE-BREAKER. REJECTED:
  "wall regime" would need a detector -- a threshold -- and the
  measured failure would remain the default behavior.
- ADOPTED [EC-1]: THE REVERSIBILITY ASYMMETRY.
    - REVERSIBLE edits may fire on snapshot record comparisons:
      partial pooling (hoist -- invertible by journaled devolution),
      adoption (no node change), override birth/retirement. The
      existing draft's three-way comparison SURVIVES for exactly the
      sep-versus-part boundary: abstraction can still fire at first
      co-activation on record evidence, because a wrong hoist is
      cheaply reversible.
    - DESTRUCTIVE edits fire ONLY on monitor certification: full
      pooling (merge destroys a chain a later un-merge would need)
      and dissolution (destroys a node). The record-based pool
      verdict and the record-based dissolution statistic are
      RE-HOMED: their algebra is retained, but as the WHAT
      instrument, evaluated when the monitor's consolidation verdict
      fires -- computing the channel partition (shared versus
      override, now with the monitor's per-channel differential
      stream as an additional evidence family that outranks stored
      summaries where they conflict) and the founding states (the
      sequential floored replay conventions, unchanged).

  This mirrors the WHEN/WHAT separation the split side already has:
  e-process decides when, exact one-shot comparison decides what. It
  also composes rather than competes: record-part plus
  monitor-dissolve IS true merge, each step separately certified.
  Disagreement is structurally impossible because no boundary has two
  owners: sep/part belongs to records, pool/dissolve belongs to
  monitors, and the monitor's WHAT step reuses the record algebra.

Under this architecture the existing draft needs three amendments if
ratified (its pool verdict, its dissolution trigger, and its
behavioral-evidence decision), all listed in Section 8; everything else
in it -- founding states, inheritance, fresh-child acquisition,
adoption/eviction, re-hoisting, the re-accounting discipline -- stands
unchanged, and this document depends on it standing.

--------------------------------------------------------------------------
## 5. Splits: curing the reabsorption churn, not relocating it
--------------------------------------------------------------------------

The measured churn, summarized: the flip-time re-arbitration certifies
a split on record evidence; the periodic record-based merge test then
cannot see that evidence (a newborn holds zero folded records until its
chain ends, and the separate-versus-pooled comparison over an empty
record set cancels to exactly zero, below any positive price), so nine
of twelve monitor-certified newborns were absorbed back, most at the
next scheduled sweep, two at a comparison value of identically zero.
One mechanism certified what another immediately erased. (The existing
draft already pins one cure: fold the newborn's founding record at
birth. This section shows the monitor architecture closes the defect
class, with that pin retained.)

Under this proposal:

1. Newborns are simply NOT SUBJECT to any record-based pool verdict --
   destructive consolidation fires only through the newborn's own
   equivalence monitor (spawned automatically at birth against the
   split origin, Section 3.1), which starts under the fresh-evidence
   rule: only post-split observations count.
2. A TRUE sub-kind child diverges on its own stream exactly where the
   split said it would; its differential drifts positive (outcome 1);
   the challenge dies; the child survives. The measured worry -- that
   the absorbing mechanism was sub-kind-blind, so a genuine child
   might not fare better than the spurious ones -- is answered
   structurally: survival is decided by realized post-split
   prediction, the one quantity a genuine child has and a spurious
   one lacks.
3. A WRONGFUL split (the measured majority case: children same-kind
   as their origin) hovers; both beat fallback (they both genuinely
   predict the entity); consolidation fires and the child folds back
   -- the same corrective outcome as before, but now on certified
   post-split evidence rather than on the emptiness artifact.

RELOCATION CHECK, honestly. Two places the churn could hide:

- OSCILLATION (split -> consolidate -> re-split -> ...): each split
  requires log(1/alpha) of fresh divergence wealth; each consolidation
  requires fresh both-beat-fallback certification plus the priced
  argmax clearing its band; the fresh-evidence rule forbids either
  reversal from re-consuming the evidence that licensed its
  predecessor. A pair that genuinely alternates (equivalent in one
  regime, distinct in another) CAN cycle at the regime period -- that
  is the nonstationarity failure mode, treated in Section 7.1, with
  the context-conditional cure. For a stationary world, oscillation
  consumes new evidence with fixed expected sign and terminates.
- LATENCY: a wrongful split now persists until its monitor certifies
  reabsorption, instead of being erased at the next sweep. This is a
  real cost, stated plainly: churn has been traded for a bounded
  latency during which a spurious sibling exists and takes commits.
  The bound is the certification arithmetic (two alpha boundaries
  plus the priced argmax), not a timer. [EC-11 asks the author to
  confirm the trade.]

Also inherited and unblocked: the still-open certificate question --
whether a monitor-certified newborn's firing evidence should give it
EXPLICIT protection in later comparisons -- becomes much smaller under
this design, because the thing that erased newborns (a comparison the
certificate could not enter) no longer issues destructive verdicts. The
newborn's protection IS its monitor: the firing evidence lives on as
the initial conditions of the child's own streams.

--------------------------------------------------------------------------
## 6. The context tier
--------------------------------------------------------------------------

### 6.1 Nomination with one active context per scene

Exactly one context is committed per scene, so two contexts never
co-explain a committed scene the way two concepts co-explain a token.
But nomination never needed simultaneous commitment -- it needs both
members to SCORE on the same evidence, and the context argmax computes
runner-up scores whenever it runs (every scene under one spec reading;
at monitor-fire reopenings under the other -- the cadence ambiguity is
an inherited open binding, and either reading supplies events; the
measured fire counts alone were in the thousands per run). Nomination
roster one tier up:

- TENURE RUNNER-UPS: on any scene where the winner and runner-up
  contexts both outscore the reserved context-novelty hypothesis,
  nominate the pair. Per-pair state persists ACROSS tenures (the
  serial pattern where two contexts trade tenures matures one
  comparison instead of resetting each scene).
- NEAR-SPAWN: every context acquisition nominates (newborn, deposed
  incumbent) -- the pair the measured episode-cut worlds produce.
- SPLIT-CHILDREN: if context bifurcation is commissioned (6.4), its
  newborns get monitors against their origin automatically.

Cross-stream scoring at this tier is cheap in the one place it must
run: the counterpart context shadow-scores the committed tenure's
deduplicated scene events -- and the tenure monitor's challenger
mixture ALREADY contains rival contexts and already keeps per-component
wealths (currently retrieval hints only). Promoting those per-component
wealths to first-class equivalence evidence gives the context
equivalence monitor nearly for free. [EC-12]

EVIDENCE GRAIN: tenure records at the per-encounter-deduplicated grain
(one observation per channel per tenure, plus newly distinguishable
outcome buckets), inherited from the tier's declared record basis.
Consequence, stated honestly: context equivalence evidence accumulates
per TENURE, not per scene -- slow for rarely-visited pairs -- and the
dedup-grain and tenure-boundary rulings govern the supply.

### 6.2 The blob-accumulation face

Measured: in the returning-member world the tier accreted 33-44 blob
contexts for 4 true situation types (79 at long horizon), zero merges
ever, because no context-merge machinery exists and the record
comparison one tier up would face the same shared-signature wall.
Under this proposal the wall becomes the certificate: two blob contexts
share the +172..+280-nat relational signature, so each shadow-predicts
the other's tenures almost identically -- the differential hovers hard
at zero while both fallback wealths grow enormously (the shared
signature IS predictive success against background). Consolidation
fires on the pair with the most traffic first; each verdict removes a
node and re-routes its traffic, collapsing the blob population
pair-by-pair along the actual confusion structure. Where the pair is
NOT a true duplicate (say, two kitchens), the differential drifts on
the divergent geometry channels, the challenge dies, and the REVERSIBLE
record machinery (which still owns sep-versus-part) hoists the shared
signature into a situation-kind instead -- the two instruments
partition the blob population into "same context" and "siblings under
a kind" with no threshold anywhere.

### 6.3 The serial-monopoly face

Measured: in the episode-cut world each newborn context takes ALL
subsequent commits; the deposed predecessor never matches again (1-3
live contexts over 6 situation types, purity ~0.2 -- monopoly, not
explosion). The deposed predecessor still SCORES as runner-up on the
newborn's tenures (it holds the shared signature), so the near-spawn
and runner-up nominations fire, and the monitor accumulates across the
monopolist's tenures. True duplicate -> hover -> consolidate (the
abandoned predecessor folds in; its history stops being dead weight).
Regime-distinct -> drift on regime channels -> challenge dies, and the
record machinery's hoist then moves the shared signature to a kind, so
the predecessor competes on overrides only and can win again where its
specifics fit. The monopoly is broken in both branches; which branch is
taken is decided by evidence, not by us.

### 6.4 The day/night question: does this solve the original formulation?

The original measured failure: a second context could never be born
when situations share their spatial signature -- the incumbent's
per-scene score grows through shared relational evidence (+172..+280
nats measured) while context novelty stays a constant handful of nats;
the deficit was measured stable to 50k ticks, at a real prediction cost
(0.17-0.31 absolute success lost on regime-dependent motion).

The equivalence monitor between two EXISTING contexts does not touch
that failure -- it needs a pair, and the failure is that the second
member is never born. But the monitor FAMILY solves it, and this was
EMPIRICALLY VERIFIED during the measurement campaign and then set aside
as out-of-scope invention: port the identity-monitor construction to
the context tier -- null = the incumbent context frozen at tenure
commit; challenger mixture = rival contexts at ledger masses, plus a
PREQUENTIAL SHADOW CONTEXT seeded empty and grown from the tenure's own
deduplicated record, plus background. Because null and shadow predict
the same shared structure, the shared evidence CANCELS pointwise (the
wall never enters the wealth; it appeared only as a bounded per-event
mixture tax), while regime-discriminating events accumulate. In the
verified prototype the day/night context was born within ~300 ticks in
EVERY seed -- firing at wealth 8.6-10.2 against the 6.91 boundary --
in the same world where the flat comparison was measured to be off by
~180-290 nats per scene forever.

In this document's vocabulary that prototype IS an equivalence monitor
whose counterpart is VIRTUAL: outcome 1 (incumbent wins) = no new
context; outcome 2 (shadow wins) = BIRTH. The pair-of-committed-
structures monitor of this document is the same object with a real
counterpart, whose outcome 3 = merge. One construction, both
directions; the grand symmetry of 1.3 is what makes the answer to the
author's question YES -- with two honest caveats carried over from the
existing draft's analysis: (a) commissioning monitor-fire as a context
BIRTH route amends the current spec posture that a context-monitor
fire only reopens the assignment argmax (which re-elects the incumbent
against the wall); (b) the prototype's second ingredient, scene-level
value channels on contexts, is an invention with no edge species in
the tex, needed only for regimes invisible to relational and transform
channels (the measured regime signature was motion, which is visible).
Both remain author decisions, restated here as [EC-13] because this
proposal gives them a new, unified home.

--------------------------------------------------------------------------
## 7. Failure modes
--------------------------------------------------------------------------

### 7.1 Nonstationary pairs: context-conditional equivalence

Two structures equivalent in one regime and distinct in another. If
observation interleaves regimes, the drift epochs dominate (drift is
linear in divergent evidence; hover contributes nothing signed) and the
challenge correctly dies. The dangerous case is SLOW alternation: a
long equivalent epoch certifies consolidation; the distinct regime then
arrives; the merged node's identity monitors re-split -- a cycle at the
regime period. Two mitigations, one structural and one to rule on:

- STRUCTURAL: the theory's own answer to regime dependence is the
  context tier -- transform channels are context-keyed already. The
  monitor's per-channel ledger (7.7) is therefore naturally
  per-(channel, context-key), and the honest equivalence claim is
  CONTEXT-CONDITIONAL: the consolidation verdict should require the
  hover to hold on every context key carrying certified traffic, not
  merely in aggregate. A pair that hovers by day and drifts by night
  is one drifting key -- outcome 1, no consolidation, and the drift
  evidence is exactly what funds the pair's overrides under the
  record machinery's partial-pooling verdict instead. This makes
  "equivalent here, distinct there" a REPRESENTABLE verdict (siblings
  under a kind with context-keyed overrides), not an error mode.
  [EC-9]
- RESIDUAL: a regime the context tier cannot see (no context split
  exists yet, no channel carries it) defeats the conditional form
  too; the cycle then runs at the regime period, each turn paying
  full certification. Bounded churn, honestly declared -- and the
  cycle's own record (repeated split-consolidate provenance on one
  pair) is detectable and is itself pressure for a context split,
  which the author may want surfaced.

### 7.2 Shadow contamination

Two leaks to pin shut:

- COUNTERPART SCULPTING: if B's structure were UPDATED by the events
  it shadow-scores from A's stream, B would absorb A's data before
  any verdict -- biasing the differential toward zero and making
  equivalence self-fulfilling. PIN [EC-4]: a REAL counterpart is
  scored read-only, at its live committed state; its state advances
  only through its own committed streams. (Virtual counterparts --
  the birth-direction shadow -- grow prequentially by design; that
  asymmetry is what makes each direction's null honest.)
- COMMIT-ROUTING NOISE: while a near-tied pair is under test,
  matching keeps committing each token to whichever member wins that
  argmax, so both stores accumulate mixed evidence -- the measured
  duplicate pathology. Under this proposal the routing noise is not a
  contamination of the test; it is the SUBJECT of the test
  (interchangeability of routing is what the differential measures),
  and the consolidation verdict merges the stores, curing the
  contamination retroactively. What must be preserved is the
  encounter-journal discipline the acquisition arbitration already
  uses: nothing irrevocable mid-encounter, ties never write into a
  child's store.

### 7.3 Monitor storms

A flat population of k near-duplicates (the measured
individual-resampling world before hierarchy) can co-activate
pairwise: O(k^2) candidate pairs. Bounds, without a cap constant:
nomination is one pair per event (the argmax's top two), so monitor
spawn rate <= co-activation event rate regardless of k; retirement
(3.3) reclaims lapsed pairs on the decay clock; and every consolidation
verdict REMOVES a node, so the storm consumes its own fuel -- the
population of near-duplicates is exactly the population consolidation
exists to collapse. Transient cost is real and stated: between
nomination and resolution, live monitors track the actual confusion
traffic, which in a k-duplicate world is large because the confusion is
large. The alternative -- refusing to measure the confusion -- is the
measured status quo (unbounded duplicate growth).

### 7.4 The equally-bad trap

Two structures both mediocre on a stream hover at zero differential.
Guarded structurally by Ingredient 1 (Section 2): no consolidation
without BOTH fallback wealths certified at log(1/alpha). An equally-bad
pair never certifies; its streams instead feed the ordinary
identity/novelty machinery (whose shadow out-predicts both mediocre
structures and births what the stream actually is). Note the guard is a
computed boundary, not a threshold choice.

### 7.5 Slow drift and hover-forever: what bounds the wait

- TRUE ZERO DRIFT (genuine duplicates): the routing gain is bounded
  while the Occam cost of the second chain grows ~(1/2) log n and the
  node price is fixed; the priced argmax flips at finite n. The wait
  is bounded by arithmetic, not a timer.
- SMALL REAL DRIFT epsilon per event: the differential grows ~
  epsilon * n; resolution (either direction) arrives at n ~
  price/epsilon. Slower for smaller epsilon -- correctly so: a
  distinction that pays epsilon per observation deserves exactly that
  much patience. There is no "monitor never resolves" region for
  pairs with traffic; the unresolvable region is pairs WITHOUT
  traffic, which retirement (3.3) reclaims.
- The one genuinely unbounded wait: a pair whose traffic is so sparse
  that decay resets the monitor between events (accumulation slower
  than forgetting). That pair never consolidates -- the same
  retention bargain every slow-evidence structure in the theory
  already lives under, inherited, not new.

### 7.6 Interaction with forgetting and decay clocks

- A NEGLECTED member decays while under test (traffic all routes to
  its counterpart); its predictions honestly worsen; the differential
  drifts toward the live member and the pair resolves by absorption
  rather than symmetric merge. Benign -- the theory's forgetting
  doing its job -- but note the verdict is then evidence-plus-decay,
  not evidence alone, and the journal must record which.
- The monitor's own state decays (3.3): this is the retirement
  mechanism, and it means consolidation evidence must OUTRUN
  forgetting, exactly as retention already demands of every edge.
- The re-accounting discipline (the existing draft's normative list:
  index postings, transform keys, ledger increments, journal
  inverses, monitor nulls, decay clocks, hysteresis state) gains one
  member: EQUIVALENCE-MONITOR STATE FOLLOWS ALIASES. When a member of
  a live pair is itself merged, dissolved, or re-parented, the
  monitor's accumulators re-point or retire in the same atomic
  transaction -- the measured campaign's six bookkeeping defects all
  arose at exactly such structure-movement moments. [EC-14 includes
  this as normative.]

### 7.7 Aggregate-zero masking (compensating channels)

A scalar differential can hover at zero while A wins on channel 1 and B
wins on channel 2 in equal measure -- two genuinely distinct structures
masquerading as interchangeable. PIN: the differential ledger is kept
PER CHANNEL (the events are already channel-typed; this is bookkeeping,
not new measurement), the scalar hover only TRIGGERS adjudication, and
the WHAT step (the record machinery's channel partition, now including
the per-channel differential streams) decides pooled-versus-override
per channel. A compensating pair adjudicates to partial pooling or
separation, never to blind merge. [EC-8]

### 7.8 Inherited open rulings whose stakes this raises (none made here)

The encounter boundary / dedup reading (monitor evidence supply, ~30x
between readings); the absence clock (retirement and decay of monitor
state); the context argmax cadence (runner-up supply at the context
tier); the tenure boundary; the context record basis. Each is already
on the author's list; each now also governs this mechanism.

--------------------------------------------------------------------------
## 8. What ratification changes in the tex
--------------------------------------------------------------------------

Proposals only; the author applies all edits in Overleaf.

1. CONCEPT ABSTRACTION, HOISTING, INHERITANCE section: the sentence
   "Co-activation during matching leads to abstraction ..." stands --
   co-activation remains the nomination trigger, and the
   reification-separation sentence is untouched -- but the section
   gains the verdict split: co-activation NOMINATES a pair; reversible
   abstraction (hoisting) may fire on the record comparison;
   destructive consolidation (merge, child dissolution) fires only
   when the pair's equivalence monitor certifies sustained predictive
   interchangeability. One added sentence for the symmetry: "Just as
   accumulated disconfirming prediction puts an instance's identity in
   question, accumulated interchangeable prediction puts a pair's
   DISTINCTNESS in question; both verdicts are issued by the same
   monitor family, never by comparing stored summaries alone."
2. THE PREDICTION-MONITOR PRINCIPLE (the ruling recorded as
   instance-attached monitors that accumulate disconfirming evidence
   toward re-matching and bifurcation): generalizes to the monitor
   FAMILY -- identity monitors (one structure against its stream) and
   equivalence monitors (a nominated pair against their shared
   stream), with birth, split, merge, and dissolve enumerated as the
   family's four verdicts. This is an amendment the author should
   make knowingly, since the current wording is one-directional.
3. MERGE LANGUAGE wherever the paper or spec describes concept or
   context merging as an evidence-ratio comparison over stored
   records: re-home the destructive verdict to monitor certification;
   the record comparison is described as computing what the
   consolidated structure holds (partition and founding states).
4. THE BIFURCATION DEMONSTRATION (the cat-is-not-a-dog passage) gains
   its symmetric twin: a consolidation demonstration (two structures
   tracked to interchangeability folding into one), if the author
   wants the symmetry visible in the paper's narrative.
5. CONTEXT sections, IF the birth direction is also ratified (EC-13):
   the context monitor's fire outcome gains the bifurcation branch
   (currently reopening the assignment argmax only), and -- separate
   decision -- scene-level channels would need an edge species the
   tex does not currently have.
6. RETENTION/FORGETTING: no change required; optionally one sentence
   noting monitor state decays on the same clocks (it is what bounds
   the monitor population).

--------------------------------------------------------------------------
## 9. DECISION REGISTER (everything author-facing in this document)
--------------------------------------------------------------------------

EC-1.  ADOPT THE REVERSIBILITY ASYMMETRY (4.3): reversible edits
       (hoist, adopt, override birth/retirement) may fire on snapshot
       record comparisons; destructive edits (full merge, dissolution)
       fire only on equivalence-monitor certification, with the record
       machinery retained as the WHAT instrument (channel partition,
       founding states). This re-homes the existing draft's pool
       verdict and dissolution trigger and is the architecture this
       document argues for over both-run-independently and
       records-primary alternatives.
EC-2.  CONSOLIDATION VERDICT CONSTRUCTION (Section 2): both-beat-
       fallback wealths at the inherited alpha boundary, plus the
       inherited priced argmax evaluated on the monitor's prequential
       record (routing gain vs node price plus Occam accrual), with
       self-measured hysteresis and the fresh-evidence rule. Confirm
       the construction and its no-new-constants claim.
EC-3.  SYMMETRIC CROSS-STREAM SCORING (3.2): both members' streams
       feed one differential ledger (one-directional scoring certifies
       absorption, not equivalence). Confirm, including the cost.
EC-4.  READ-ONLY COUNTERPARTS (7.2): real counterparts are scored at
       their live committed state and never sculpted by shadow-scored
       events; only virtual (birth-direction) shadows grow
       prequentially. Confirm this contamination pin.
EC-5.  NOMINATION ROSTER (3.1): co-activation top-two only (one pair
       per event), near-spawn, automatic split-child monitors, context
       tenure runner-ups; admissibility rules inherited (ancestor
       pairs route to the child-vs-parent monitor, never peer
       equivalence).
EC-6.  LIFECYCLE AND RETIREMENT (3.3): monitor state decays on the
       inherited effective-evidence schedule; retirement when fallback
       certification decays away; no cap constant, no timer. Confirm
       -- and note it inherits the open absence-clock ruling.
EC-7.  ERROR ACCOUNTING (3.4): one shared alpha ledger for split and
       consolidation directions, or separate ledgers per direction.
EC-8.  PER-CHANNEL DIFFERENTIAL STATE with scalar-hover-triggers,
       per-channel-adjudicates (7.7) -- the aggregate-zero masking
       guard. Confirm as normative.
EC-9.  CONTEXT-CONDITIONAL EQUIVALENCE (7.1): the consolidation
       verdict requires the hover on every context key with certified
       traffic (making "same here, different there" adjudicate to
       siblings-with-overrides), or aggregate-only with the
       regime-cycle churn accepted and its detection surfaced.
EC-10. BEHAVIORAL-EVIDENCE RESOLUTION (4.2): admit behavioral evidence
       at face value AS LIVE PREQUENTIAL PREDICTION; stored behavioral
       summaries never solely decide destructive merges. If ratified,
       this RESOLVES the existing draft's open behavioral-evidence
       decision (its discount/bound/admit trilemma) by construction,
       and the measured true-duplicate wall resolves through either
       monitor outcome.
EC-11. NEWBORN DISCIPLINE (Section 5): split-children are exempt from
       record-based pool verdicts and carry automatic equivalence
       monitors under the fresh-evidence rule; confirm the trade of
       reabsorption churn for bounded certification latency.
EC-12. CONTEXT-TIER IMPLEMENTATION (6.1): promote the tenure monitor's
       per-component challenger wealths to first-class equivalence
       evidence; adopt tenure runner-up nomination under whichever
       argmax-cadence reading the author rules.
EC-13. THE BIRTH DIRECTION (6.4): ratify that the empirically verified
       shadow-context construction (frozen incumbent null, prequential
       shadow challenger, shared evidence cancelling pointwise; the
       day/night context born in ~300 ticks in every seed against a
       measured +172..+280-nat wall) is this same monitor family with
       a virtual counterpart, and commission monitor-fire as a context
       birth route -- noting it amends the current fire-only-reopens
       posture, and that scene-level channels remain a separate
       edge-species decision needed only for regimes invisible to
       relational and transform channels.
EC-14. RE-ACCOUNTING (7.6): equivalence-monitor state follows aliases
       and structure moves atomically -- added as a normative member
       of the existing re-accounting list.
EC-15. SCOPE OF THE GRAND SYMMETRY (1.3): ratify "all structural
       revisions fire through the prequential monitor family" as a
       stated principle of the theory (birth, split, merge, dissolve
       through monitors; adoption/eviction already prequential via the
       membership aggregate; snapshot record comparisons confined to
       reversible edits and WHAT-computation) -- or scope it to
       merge/dissolve only and leave the principle unstated.
