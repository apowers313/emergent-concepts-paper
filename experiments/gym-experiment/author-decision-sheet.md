# Author Decision Sheet -- Gym Experiment, after Round 5 (2026-08-01, v2)

Written in the theory's own vocabulary. Code names and agent shorthand appear
only as [refs] pointing at the evidence files. The terse v1 is preserved as
author-decision-sheet-v1-terse.md.

STATUS: the fidelity-remediated build (first-class Relationship nodes per
ruling #11; episodic timeline restored; all known implementation bugs fixed
and proven fixed) PASSED the adversarial tex-consistency gate and every
small-run implementation-health check. The small-run gate then blocked the
large experiment matrix on the three design questions below. None of them is
an implementation bug; every principled cure changes the theory's mechanism
fillings, so they need your ruling before further large runs.

--------------------------------------------------------------------------
## Refresher: the three mechanisms these problems live in

1. BIRTH BY COMPARISON (ruling #12). Every structure is born by winning a
   match competition that includes a reserved novelty hypothesis. Novelty's
   prior mass is a Good-Turing estimate of how often genuinely new things
   have been appearing; each incumbent's prior mass is its recent usage,
   decayed, with a floor meant to keep rarely-used structures recallable.
2. MERGE, THE BACKSTOP. One-shot eager acquisition sometimes builds two
   structures for one real thing. The merge test is a model comparison: does
   one pooled structure explain both bodies of evidence better than two
   separate ones? (a log evidence ratio, with a dead zone derived from the
   novelty prior to prevent flip-flopping -- no tuned threshold).
3. CONTEXT BIRTH BY PREDICTION MONITORING (ruling #13 one level up). A
   context that persistently mispredicts a channel accumulates that evidence
   in a monitor. The trick that makes day/night acquirable: SHARED EVIDENCE
   CANCELS -- the ~30 relation measurements both hypotheses explain equally
   contribute nothing, so the one discriminating channel (light) can reach
   the firing boundary despite the incumbent's enormous total score. Firing
   triggers re-arbitration; the new context is born by winning it.

--------------------------------------------------------------------------
## D1. When is it legitimate to MERGE two contexts?

WHAT HAPPENS: in GridCreatures the merge backstop sometimes merges the night
context back into day -- undoing the birth the monitor fought for. In 2 of 3
seeds the tier collapses back to one day+night blob.
[refs: implementation-choices.md R5-A-13; audits/tex-gate-round5-pass2.md]

WHY -- the same disease we already cured once, in a new organ. Day and night
agree on 10-24 channels (same creatures, same relations) and differ on one
(light). The merge test compares SCULPTED SUMMARIES (the contexts' Beta /
Normal-Gamma edge statistics) and sums over channels, so the mass of
agreement outvotes the single disagreement. That is exactly the incumbent's
wall-of-shared-evidence that originally made context BIRTH impossible. Birth
was cured by cancellation of shared evidence in the monitor; the merge test
has no cancellation, so the wall reappears inside merge. Aggravators:
(a) sculpted summaries cannot represent how much history stands behind them
(a young context that inherited its parent's structure looks statistically
like the parent); (b) the behavioral difference (different transforms fire in
day vs night) resists pooling but is bounded, while the agreement bonus grows
with every shared relation. "Require more evidence to merge" = a tuned
threshold = banned.

OPTIONS:
(i) Retained instances for contexts; merge on those. Concepts avoid this
    exact failure BECAUSE their merge test runs over retained FeatureGroups
    (raw instances), not summaries -- raw night instances all carry low
    light, so pooling visibly fails.
    Pros: working precedent inside this very system; same machinery one
    level up; bounded memory.
    Cons: the design deliberately denies contexts instance records -- the
    tex's lossy-reconstruction story (drapes) depends on contexts being
    shared sculpted structure with NO raw history. Adopting this weakens
    that asymmetry and adds a structure to the tex.
(ii) Decorrelate the merge evidence. The agreeing channels are massively
    redundant (they all say "same creatures at same distances"). Matching
    already has correlation-weighting ("correlated features share one
    vote"); applying it to the merge test collapses the agreement mass
    toward one effective vote, letting the single strong disagreement win.
    Pros: fixes the cause; no new structure; reuses the theory's own
    machinery.
    Cons: correlation estimates are data-hungry; current correction exact
    only in idealized cases; under-correction leaves day/night merging,
    over-correction stops legitimate merges (ObjectWorld's near-duplicate
    pile-up returns).
(iii) Honor the birth certificate. A monitor-born context exists because
    certified residual evidence reached the firing boundary; rule that a
    merge undoing such a birth must overcome that certificate (the
    accumulated monitor evidence counts against pooling).
    Pros: cheap, surgical, honors ruling #13's logic directly.
    Cons: protects only monitor-born pairs; treats one pair specially
    rather than fixing why agreement outvotes disagreement; reads as patch.

CLAUDE'S READ: (ii) is the principled cure, (iii) a cheap complement, (i)
the fallback with the strongest empirical precedent. They compose.

--------------------------------------------------------------------------
## D2. What CLOCK should absence be priced against?

WHAT HAPPENS: even without a merge, the night context STARVES: its relation
score fell +7 -> -22 nats over 800 ticks with nothing about the night
changing. It survives as a node but stops winning matches.
[refs: implementation-choices.md R5-R1-7 (probe decomposition)]

WHY: every expected-but-absent term and every base rate needs a denominator:
out of how many OPPORTUNITIES? The build uses one global clock -- every
experienced snapshot ticks every denominator. But a context's relations are
only MEASURED on snapshots that context wins. Lose a few matches and your
base rates sag (numerator frozen, denominator ticking), which inflates your
absence penalties, which loses you more matches. Competition outcomes
contaminate the statistics that drive the competition: rich-get-richer for
whoever holds the commits.

WHY THE OBVIOUS FIX IS PROVABLY WRONG: "tick a context's clocks only on
snapshots it was active" collapses the base rate into the criteriality
itself (numerator and denominator range over the same population, so the
ratio IS the edge's presence rate), making the discriminating term
log(criteriality/base-rate) identically zero -- the value-only scoring
family already rejected in the clean-room design.

THE REAL QUESTION: what counts as an opportunity-to-have-been-observed?
Note the tex already answers this at the NUMERATOR level: an occluded
feature is not scored as absent -- absence-of-observation is not
observation-of-absence. D2 is the same principle at the DENOMINATOR level.

OPTIONS:
(a) All experience (current). Pro: simple, globally informative.
    Con: the measured starvation loop.
(b) Attended opportunities: a structure's denominator ticks only when the
    structure was genuinely TESTABLE (a relation: both participants
    attended; a scene channel: every snapshot). "You had a chance to appear
    and didn't" vs "nobody was looking."
    Pros: breaks the win-contingency; stays distinct from criteriality
    (counts attended-but-uncommitted snapshots); is the denominator-side
    twin of the occlusion commitment the tex already makes -- the strongest
    theory-consistency argument on this sheet.
    Cons: needs a per-structure-type definition of "testable"; the tex has
    no explicit notion of opportunity yet.
(c) Within-tenure clocks ("in the kitchen, kitchen-things are expected").
    Pro: phenomenologically appealing. Con: degenerates toward the rejected
    value-only form; cross-situation statistics vanish.

CLAUDE'S READ: (b), framed in the tex as the occlusion commitment extended
to base rates.

--------------------------------------------------------------------------
## D3. What does a LONG ABSENCE do to recallability?

>>> REVISED BY ROUND-6 EVIDENCE (2026-08-02) -- read this block first. The
>>> instrumented replay of the mule absence run (decision-identical to the
>>> headline run) OVERTURNS the diagnosis below: incumbent priors were
>>> HEALTHY (-2.6..-4.0 nats) at the failed re-encounters -- prior
>>> starvation / localization horizon is NOT the driver. The real drivers,
>>> with measured magnitudes: (a) the spec 4.3 COUNT-LADDER charge -- a
>>> pooled concept whose expected co-instances are absent at sequential
>>> per-token anchoring pays -4.9..-6.3 nats, while well-ordered anchoring
>>> flips the same term to +1.8..+6.0 (a ~12-nat swing on a term already
>>> tagged AUTHOR-RULING-REQUIRED in the spec); (b) per-tick ambiguity
>>> between lookalikes (-1.4..-4.8); (c) joint-binding track loss; (d) a
>>> transient novelty ratchet (each birth briefly lowers the next win's
>>> bar until merge re-accounting catches up). 4 of 5 merged-back newborns
>>> were absorbed the SAME TICK they were born: assignment churn, not
>>> discovery. And at 20k ticks the catastrophic per-encounter churn does
>>> NOT reproduce -- re-encounter recall mostly works (only 4.5% of
>>> re-encounters win novelty); the stable residue is DUPLICATE CONCEPTS
>>> (3.08 live per individual) that nothing consolidates. So the decision
>>> is no longer "how should priors treat absence" but: (1) rule on the
>>> 4.3 count-ladder term (its swing dominates these failures), and
>>> (2) same-individual duplicate consolidation (a D1-family comparison
>>> question). Options (a)/(b)/(c) below are retained for the record but
>>> address a mechanism round 6 showed was not the binding one.


WHAT HAPPENS: in the mule gym (few individuals; attention rotation makes
each individual unseen for ~500-tick stretches), a returning, well-known
individual LOSES the match competition to the novelty hypothesis -- a fresh
concept is minted per re-encounter. Merge cannot fully clean it up, and the
ruling-#13 certification test (a stable pooled concept whose hidden
behavioral split the monitor must find) never gets its premise.
[refs: small-run gate report R5-S-4; proposals/gym-mule.md]

WHY: the incumbent prior is recency-decayed usage. The floor that was meant
to keep forgotten things recallable turns out -- under honest accounting
plus the per-context localization of priors (the round-3 cure for runaway
concept creation) -- to sit BELOW the novelty bid after ~100 attendance
events of absence. The individual's EVIDENCE is intact (edges, learned
distributions, raw counts); its PRIOR has starved. This collides with the
tex's forgetting commitment: decay reduces EFFECTIVE evidence toward a
plasticity floor, but raw counts and learned means never decay -- savings
on re-encounter is the point of that asymmetry. The current reserved-mass
construction under-delivers that promise.

OPTIONS:
(a) Accept recency priors. Pro: temporal locality is real; small effective
    candidate sets keep matching cheap. Con: measured to break re-encounter
    recall; contradicts the tex's own story.
(b) Floor the prior in undecayed evidence: prior may decay with disuse but
    never below a quantity anchored in total raw evidence mass (which the
    tex already says never decays).
    Pros: directly operationalizes savings-on-re-encounter from a quantity
    the theory already maintains ("how much the world has testified this
    exists, not how recently").
    Cons: heavily-seen old structures keep permanent prior mass -- larger
    effective scans; a well-worn concept could shadow a novel lookalike.
(c) Restore the bounded-prior-advantage invariant: the original design
    tempered priors so LIKELIHOOD DOMINATES PRIORS (no prior gap exceeds a
    bounded number of nats). Localization evidently deepened the gap beyond
    its designed bound. Rule that localization may redistribute prior mass
    but never violate the global bound; a returning individual's
    overwhelming likelihood then wins as it should.
    Pros: minimal; restores an invariant the vetted design already had.
    Cons: weakens localization's punch -- must re-verify the concept-churn
    treadmill stays dead.

CLAUDE'S READ: (b) and (c) are one idea at two altitudes and compose (the
bound of (c) anchored in the undecayed evidence of (b)). Recommend ruling
the PRINCIPLE -- a known thing re-encountered must be cheaper to recall than
to re-acquire, because raw evidence never decays -- and letting the
construction follow.

--------------------------------------------------------------------------
## D5. How much repeated evidence may one prediction-monitor accumulate?
##     (R7-G-1, added 2026-08-02 -- BLOCKING for everything monitor-related)

BACKGROUND YOU NEED: ruling #13 says monitors ACCUMULATE evidence across
observations. But raw accumulation would be dishonest: if a creature's curl
channel mispredicts the same way 500 ticks in a row, those are not 500
independent pieces of evidence -- they are one sustained discrepancy observed
500 times. The design therefore DEDUPLICATES: within one encounter, repeated
evidence of the same kind is only counted when it says something new. The
spec sentence defining "something new" turned out to have two grammatical
readings, and they differ by an order of magnitude in monitor supply:
- STRICT reading: per evidence type, at most ONE further increment per
  encounter beyond the first (cap ~2 per type). Consequence, measured: this
  is round-6 behavior -- every monitor freezes at 3-7 events regardless of
  chain length; no monitor ever fired in 40,000 ticks; ruling #13's
  accumulation promise has no realizable path.
- PER-BUCKET reading (implemented in round 7): a further increment each time
  the OUTCOME CHANGES to a not-yet-scored value bucket -- evidence recounts
  only when the discrepancy takes a genuinely new shape. Consequence,
  measured: supply grows with chain length (up to ~175 events on long
  chains; ~98% of all monitor evidence flows through this clause), monitors
  reach the boundary and fire, and the full fire -> re-arbitrate ->
  bifurcate -> merge chain runs end-to-end for the first time.
THE TRADE, measured in round 7: the per-bucket reading brings the monitors
to life -- and their activity DESTABILIZES the previously-stable concept
spine (the only formerly-clean GridCreatures seed now fails four verdicts;
monitor-driven churn splits transform statistics; fires exceed the nominal
alpha budget ~200x because they respond to model misfit, not just identity
error). The strict reading keeps the spine stable by keeping the monitors
effectively silent. Neither reading is obviously the theory's intent; the
sentence must be rewritten either way.
EVIDENCE IN FLIGHT: round 8 runs the seed matrices under BOTH readings so
this can be ruled with data rather than grammar.

--------------------------------------------------------------------------
## The pattern connecting D1-D3

- D1: shared-evidence cancellation reached BIRTH but not DEATH. The
  comparison that creates structure cancels what both hypotheses explain;
  the comparison that destroys structure still lets agreement outvote
  disagreement.
- D2 + D3 are one family: statistics priced against an all-experience clock
  punish structures for not being looked at. The tex already refuses to
  conflate absence-of-observation with observation-of-absence at the
  evidence level (occlusion); D2 extends that refusal to base-rate
  denominators, D3 to prior mass.

--------------------------------------------------------------------------
## D4. The gate's waiver sheet (ratify, keep experiment-only, or redirect)

Rulings #12/#13 deliberately left mechanisms open; the build had to fill
them to run. The gate lists every filling so the tex adopts each one
consciously. Full list: audits/tex-gate-round5-pass2.md. The three that
matter most:
- Scene-level channels on Contexts (a new edge species; empirically required
  for day/night contexts to be BORN at all -- without a scene-level channel
  the context comparison cannot see the discriminating evidence).
- The reserved-mass prior construction (Good-Turing novelty mass + tempered
  floored usage priors + per-context localization) -- D3 would amend it.
- The merge apparatus (evidence-ratio tests, per-pair hysteresis, near-spawn
  absorption, the context backstop) -- absent from the tex entirely; D1
  would shape it.
Minors: count ladders as multiplicity-only evidence; the monitor fillings
(accumulation form, boundary, challenger mixture); the honest reading of
successor-transition smoothing vs rulings #4/#7; prediction fallback rungs
(world-prior, persistence); the retained-instance representation; mereology
unexercised by any gym; two small attendance-accounting nuances.

--------------------------------------------------------------------------
## What is already proven on in-scope criteria (rounds 3-5)

- Concept spine at individual granularity, both gyms: creation tracks true
  novelty; late novelty acquired the tick it appears; no collapse; no
  explosion vs individuals seen; individuals correctly never merge.
- Prediction: beats channel-matched persistence in every measured run; bold
  (stored-transform) predictions carry 75-99% of channels at 0.96-0.98.
- Context birth mechanism (monitoring + shared-evidence cancellation):
  verified working exactly as designed; what remains open is D1/D2.
- Monitors engage at scale; ruling-#13 behavioral-split certification
  awaits D3.
