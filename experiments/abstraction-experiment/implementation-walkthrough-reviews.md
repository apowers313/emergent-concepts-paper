# Reviews of implementation-walkthrough.md

--------------------------------------------------------------------------
## Review 1 -- 2026-08-06, adversarial (accuracy + illustrative power)
--------------------------------------------------------------------------

VERDICT: NOT APPROVED (revise). The document's factual spine is far
stronger than a reviewer has any right to expect -- I re-derived more
than sixty printed quantities from the archived runs and from three
fresh in-process replays, and essentially all of the hard ones
reproduce to the printed digit. The defects are (a) one printed number
that is simply wrong, (b) one table row that is real data attached to
the wrong event and thereby distorts the argument it is in the table to
make, (c) four places where the prose misdescribes what the code does,
and (d) one missing turn that the document's own thesis requires.

--------------------------------------------------------------------------
### A. What I verified, and how
--------------------------------------------------------------------------

Artifacts read: runs/walkthrough-threetier-t700-s1-rabcde (trace.txt,
events.jsonl), runs/w3fix-threetier-t8000-s1-rabcde (events.jsonl,
truth.jsonl, duplicates.jsonl, timing.jsonl, ontology.json),
runs/ruvar-threetier-t8000-s1 (events.jsonl, truth.jsonl), and
src/{matching,edges,acquisition,prediction,shadow_monitors,learner,
harness,gyms/threetier}.py.

Fresh replays (current src/, PYTHONHASHSEED=0, gym threetier, seed 1,
routes abcde, as-written, pairwise) instrumented at
Matcher.interpretations, Matcher.llr, the concept edge tables, and the
PairMonitorPool internals; run to ticks 640, 2876 and 2880. Every
replayed total matched the corresponding archived event exactly, so the
replay is a faithful instrument.

REPRODUCED EXACTLY (selection; ~60 quantities in total):

- Turn 1: both waltzer tokens' hue/size/shape (0.076/0.457/0.213 and
  0.115/0.566/0.151); novelty -0.693; 28 distance measurements;
  Concept 2 / chain 2 and Concept 6 / chain 6.
- Turn 2: 21.614, 0.253, 6.385, 5.096, novelty -0.118; the tick-2
  coactivation flag and the (2,6) nomination.
- Turn 3: all eight rows of the certificate table -- tick, channel,
  verdict AND both deduplicated event counts (11 size 7/7; 16 f:hy
  15/14; 30 t:hy 7/6; 56 curl 42/41; 61 hue 41/48; 63 speed 46/45;
  63 t:hx 7/7; 83 shape 64/57).
- Turn 4: novelty -0.035453 = ln(0.965168) -- and the localized
  p_new|X really is 0.9652 while the global p_new is 0.921, so the
  "within Context 1" qualifier is earned. Concept 2 at -0.467540, and
  its full decomposition prior -6.931 / priming +1.557 / relations
  +3.745 / features +1.161. The per-channel table +0.574 / +0.589 /
  +0.483 / +1.965 / -2.450 reproduces term for term, and the heading
  edges are indeed inactive (w_e = 1.8e-13, 3.4e-12). The hue edge's
  location 0.09799, predictive scale 0.02021, criteriality 0.99219 and
  background rate 0.99980 all check.
- Turn 4: context monitor W = 17.034 vs 6.908; Context 1 re-elected
  56.465 vs -6.858.
- Turn 5: 11.169 with decomposition -5.294 / +0.809 / +5.749 / +2.543 /
  +7.362; runner-up -3.367; observed hue 0.147; Concept 6 at 26.364
  with chain 13's track at 5.468; the (6,13) nomination at tick 627.
  The six-row sculpt table (3-1 -> 4-1, 0.750 -> 0.800, 0.1073 ->
  0.1207, kappa 2 -> 3, beta 0.00060 -> 0.00114, w_e 0.9909 ->
  0.9971) reproduces to every printed digit.
- Turn 6: transform acquired for (Concept 13, Context 1) on hx at tick
  629; the tick-633 emission line verbatim (hx +0.14546 +- 0.04436,
  curl +-0.160, four channels at +-0.040, speed +-0.004); tick-634
  hx observed +0.069 CONFIRMED; 33,186 / 33,531 / 0.990 / 345 / 32.
- Turn 7: the fire event (deferred, starved, 0.000 / 7.989) and -- from
  replay -- the monitor's interior at that tick: stream a 0 events,
  stream b 41, per channel hue 7, hx 7, hy 6, curl 5, size 5, shape 4,
  speed 4, t:hx 3, every channel OPEN.
- Turn 7/9: tick 2250, 0 vs 8,066 events, wealth 617.165; tick 2876,
  0 vs 12,649, wealth 829.941.
- Turn 8: chain 6 W = -104.066 (55 events) -> -104.850 (56), increment
  -0.784; chain 13 W = -6.274 (3 events).
- Turn 9: 58 fires, all deferred, all starved, all with min_wealth_a
  exactly 0.0; and -- a check the document does not claim but which
  supports its claim -- all 58 pairs are same-lineage pairs.
- Turn 9: 197 monitors ever opened, 3 closed, 194 open; 503 SHARED /
  507 DIVERGENT; zero consolidation certificates; 50 concepts;
  concept_parents = 0 at all eight timing windows.
- Turn 9 commit ledger: every one of the eleven counts (Concept 2: 125,
  13: 875 + 1125, 28: 1000, 36: 2000, 6: 875, 18/24/33/41: 1000 each,
  47: 625) reproduces from a truth-joined attribution, and Concept 2's
  commits really do all fall inside ticks 1-125.
- Turn 9 re-entry table: rows 626, 1376, 2876, 3626, 5126, 5876, 7376
  all reproduce, winner and loser, to three decimals. (Row 2249 is the
  exception -- see A-2 below.)
- Turn 9 tick-2876 ranking: -0.786 / -1.799 / -3.512 / -4.067 / -5.688
  exact; Concept 18's absent-curl term -4.4835 and decayed prior
  -3.7198 exact.
- Turn 9 (6,13) ledger at tick 2250: all ten rows -- verdict and BOTH
  event counts -- reproduce exactly, and stream a's total really is
  frozen at 1,781 (identical at 2250 and 2876). The a-side per-channel
  counts also sum to 1,781, which is a nice internal check the author
  can quote.
- Turn 10: the tick-628 refutation (wealth 8.2185, divergent channels
  exactly {f:hy, f:size}); the tick-12 (2,6) refutation at 7.3001; the
  tick-1500 hoist under parent 19 over (2,13) with eight shared
  channels and the single change-law override t:hy; the tick-2575
  dissolution of parent 20 devolving into Concept 3; the tick-4000
  eviction. Truth-joined attribution confirms both of the variant's
  parents sit over same-individual pairs, so "no parent spans two true
  individuals of one kind" holds.
- Section 13: 63,950 committed observations exactly; 10 kind strays,
  all between stump and dome; Concept 6's final hue location 0.10035 at
  predictive scale 0.02024.
- Sources: the 700-tick run and the first 700 ticks of the 8,000-tick
  run agree on all 5,620 matching / nomination / fire events, with zero
  differences.

--------------------------------------------------------------------------
### B. MAJOR
--------------------------------------------------------------------------

**B-1. "13 lifetime individuals" is wrong; the number is 17.**
Section 9: "the ontology holds 50 flat concepts for 13 lifetime
individuals". truth.jsonl for the 8,000-tick run carries seventeen
distinct object identities: the twelve founding individuals plus five
molts (waltzer#2 at 1501, strider#2 at 3001, stump#2 at 4501,
twirler#2 at 6001, pacer#2 at 7501). This is the only printed number in
the document that does not reproduce, and it is load-bearing -- the
50-concepts-for-N-individuals ratio is the one-line summary of the
population blow-up. Fix to 17 (or say "twelve concurrent, seventeen
lifetime").

**B-2. The tick-2249 row of the re-entry table is not a re-entry, and
the substitution flatters the wrong side of the argument.**
Section 9 prints "2249 waltzer#2 Concept 13 20.777 (re-election
succeeds)" inside a table titled "The measured re-entry margins on this
run", and Section 13 point 4 repeats it as "Sometimes the veteran
survives (tick 2249)". Every other row in that table is the FIRST tick
of an attendance span and is marked in duplicates.jsonl as a
scheduled-re-encounter. waltzer#2's re-encounter is tick 2126
(duplicates.jsonl line 23); its span runs 2126-3125, and Concept 13
committed on every tick of it. Tick 2249 is an arbitrary mid-span tick
where the continuation bonus is fully loaded.

The real re-entry argmax at 2126 is: Concept 13 wins at 2.682, novelty
-0.377, best veteran Concept 2 at -2.570. So the true re-election
margin over novelty is about 3.06 nats, not the ~21.9 nats the printed
row implies. This matters because the row is the sole counterexample in
a table whose entire point (and Section 13 point 4's entire point) is
that the acquisition-vs-re-election decision is a knife edge measured
in single nats. Quoting a 21.9-nat margin makes re-election look
robust; the true datum (3.06 nats, still small, still noise-sized) is
both correct and better for the argument. Replace the row.

**B-3. Section 8 mislabels five channel assertions as the world-prior
rung; the L5 rung is unreachable in this build.**
Turn 6 prints "curl: +0.000 +- 0.160 (world-prior rung)" and "hue,
heading-y, shape, size: +0.000 +- 0.040 (world-prior rung)" and
"speed: +0.000 +- 0.004 (world-prior rung)". Those channels are L6
persistence. prediction.py builds the L5 transform only from
`getattr(self.background, "world_delta_stats", None)`, and
`world_delta_stats` is defined nowhere in src/ (grep over all modules
returns only the two read sites in prediction.py and the type
constant; no setattr writes it). The getattr therefore always returns
None and `_world_prior_transform` is never constructed. The printed
scales confirm it independently: 0.040 / 0.160 / 0.004 are exactly
2*sigma_f per channel, which is `_persistence_transform`'s documented
birth row (0, 1, 1, 2*sigma_f^2), and the predicted deltas are exactly
0.0. The event's own per-channel provenance tag is "fallback", which
does not distinguish L5 from L6, so the label cannot have come from the
artifact.

Two consequences. First, Section 3 labels the identical +-0.040
assertions "PERSISTENCE ... the scale being the world-prior width for a
first assertion", so the document contradicts itself on the same
numbers. Second, Section 8's rhetorical move -- "the fourth rung ... is
dead code for this world" -- understates the finding: the FIFTH rung is
dead code for every world in this build. That is a genuinely
interesting implementation fact for the author and should be stated
rather than papered over.

**B-4. Turn 6's escape-locus story misdescribes the mechanism and the
data.** Section 8: "Chain 13's persistence predictions on heading-x
kept failing in a correlated way ..., and the failed deltas accumulated
in the ESCAPE LOCUS ... until, at tick 629, they licensed acquiring a
heading-x TRANSFORM ...: a change law founded on the collected deltas."

Chain 13's hx resolutions in the traced run are: tick 627 no hx channel
open, 628 CONFIRMED (llr_vs_background +1.482), 629 FAILED (-0.434),
630 CONFIRMED, 631 CONFIRMED, 632 CONFIRMED. There was exactly ONE
failure, on the acquiring tick. And the escape locus does not
accumulate: learner.py step 5 collects only the CURRENT tick's failed
channels into `un_deltas`, hands them to `acquisition.escape_locus` at
snapshot close, and tier 2 there calls `acquire_transform` immediately
-- the code comment for the inheritance case says so explicitly ("the
child's own transform override is born by the 4.4 band crossing, never
by one-shot escape acquisition"). So the correct sentence is: one
persistence prediction failed on heading-x at tick 629, and the escape
ladder acquired the transform one-shot from that single unexplained
delta (+0.207), after which resolution sculpting pulled the law toward
the true +0.145.

This is not a nitpick: Turn 6 is the document's only worked prediction
turn, and its causal mechanism is currently wrong in both directions
(number of events, and whether accumulation happens at all).

**B-5. The beta-floor formula in Turn 5 is wrong, and self-refuting as
printed.** Section 7: "the floor (spread >= strength x noise^2) did not
bind", immediately after defining "value strength (kappa)". edges.py
floors beta at alpha*sigma_f^2, not kappa*sigma_f^2 (module docstring
"tex NG update + beta floor"; the self-test checks "beta at floor
alpha*sigma^2"). At tick 627 the edge has alpha = 2.0, so the floor is
0.0008 and the printed beta 0.00114 clears it. Under the document's own
stated rule the floor would be kappa*sigma^2 = 3 x 0.0004 = 0.0012,
which EXCEEDS the printed 0.00114 -- so a reader who checks the claim
concludes the printed table is impossible. Replace "strength" with the
value-evidence shape parameter (alpha, which the table does not
currently print; consider adding it as a seventh row, 1.5 -> 2.0).

**B-6. The speed absent-channel gloss is backwards.** Section 6: "speed's
term is POSITIVE (nearly every token in this world shows speed, so its
absence is almost as surprising under the background as under the
concept)". If absence were equally surprising under both, the term
would be near zero, not +1.965. The actual arithmetic: absent_term =
log[1 - w_e*(crit - q_f)/(1 - q_f)] with Concept 2's speed criteriality
0.97673 BELOW the background presence rate 0.99721, giving
(0.97673-0.99721)/(1-0.99721) = -7.328 and log(8.328) = +2.1195, times
the co-absence weight 0.92702 = +1.9648. The correct gloss: the
background expects speed MORE often than this concept does, so a token
without speed is mild evidence FOR the concept. The curl gloss in the
same paragraph is correct and can stand.

**B-7. The Section 9 causal claim about Concept 6's freeze is wrong.**
"Concept 6 stopped receiving commits at tick 875 when waltzer#1's
re-entry birthed Concept 18." Concept 18 was born at tick 1376, not
875. Concept 6's last commit is at tick 875 because the attention
window moved off waltzer#1 there (attendance span 1-875); the 1376
novelty win is what prevented the stream from ever RESUMING. Two facts,
500 ticks apart, currently fused into one false one. The corrected
version is actually a better exhibit -- absence freezes the stream, and
the re-entry argmax makes the freeze permanent -- because it is the
same two-step the document already tells for Concept 2 in Turns 4-5.

**B-8 (illustrative). The document never works the monitor FEED, which
is the one thing the queued ruling turns on.** Section 9 asserts "the
monitor's evidence basis is committed observations only", and Section
13 point 2 poses the ruling as "is committed-stream-only truly the
intended evidence basis of a pair monitor, when both members' scores
are computed on every token anyway?" Nowhere does a turn EXHIBIT that
asymmetry at one tick. The material is sitting in Turn 5 already: at
tick 627 the learner computed Concept 13 at 11.169 and Concept 2 at
-3.367 on the very same token, and `PairMonitorPool.score_event` then
fed the (2,13) monitor exactly one event -- on stream b, keyed to the
committed id -- while stream a took nothing, even though the number
that would have gone on stream a had just been computed and thrown
away. Four lines added to Turn 5 (the two scores, the one event, the
0/1 split) would convert the document's central claim from asserted to
shown. As it stands, the reader must take "the argmax gives the
runner-up nothing" on faith through Turns 5-9 and only meets the
consequence (0 vs 41) as a fait accompli.

**B-9 (illustrative). Prediction is the weakest of the four required
turns, and unnecessarily so.** Turn 6 shows one emitted line and one
resolution, and states that the verdict follows from "the single
likelihood-ratio rule (the observed change is likelier under the
asserted transform than under the background change law; no tuned
tolerance)" -- without printing the ratio. The number is in the
artifact: prediction_resolved carries llr_vs_background per channel
(+1.482 at 628, -0.434 at the 629 failure, +1.300 / +2.922 / +3.308 at
630-632). Printing the failing tick beside a confirming tick, with both
log-ratios, would make the rule visible instead of asserted, and would
simultaneously fix B-4 by showing the reader that a single negative
ratio is what licensed the acquisition. Compare Turn 4, which does
exactly this for matching and is the strongest step in the document.

--------------------------------------------------------------------------
### C. MINOR
--------------------------------------------------------------------------

1. Section 6 prints "NOVELTY WINS BY 0.433 NATS"; the difference is
   -0.035452623 - (-0.467539672) = 0.432087. Print 0.432.
2. Section 7 prints novelty at tick 627 as -0.031; the event value is
   -0.030498, i.e. -0.030. (The trace prints -0.030.)
3. Section 1: "Waltzer#0 molts into waltzer#2 at tick 1500."
   duplicates.jsonl records the lineage-succession at tick 1501. The
   Section 9 table's "waltzer#0 (ticks 1-1500)" is right; make the two
   agree.
4. Section 3 says founding writes "2 present to 1 absent -- a
   criteriality of 2/3 ... strength 1 pseudo-observation", and Section 6
   prints Concept 13's "founding rows" as 3-1, crit 0.75, strength 2.
   Both are correct -- acquisition.py writes BetaCount(2,1) and
   NG(x,1,1,sigma^2), and the founding token is then also COMMITTED on
   the same tick, which sculpts to 3-1 / kappa 2 without moving the
   location (I confirmed 2-1/kappa-1 at birth by replay). But the
   document never says so, and a careful reader hits a flat
   contradiction. One clause in Section 6 fixes it.
5. Section 5: the SHARED channels certify at 41-64 events per stream,
   "bracketing the theory's ~27-per-stream equivalence clock". 41-64
   does not bracket 27; it exceeds it throughout. Say "running 1.5-2.4x
   the ~27-event clock" (the "dedup grain stretches it" clause already
   supplies the explanation).
6. Section 13 point 1: "the certificate layer, once fed, renders
   exactly the right per-channel verdicts on the waltzer pair". Section
   5 has already disclosed that the same ledger certifies f:hy, t:hy
   and t:hx DIVERGENT purely from orbital phase, which the hierarchy
   truth does not list as kind-grain divergence. "Exactly the right"
   contradicts the document's own body; "the right verdicts on every
   channel the truth file names, plus three honest phase artifacts"
   would be accurate and costs nothing.
7. Section 5 lists the consolidation shapes as "full merge / hoist /
   dissolve". In `_consolidation_fire` the peer shapes are exactly
   full_merge and hoist; dissolution is a different monitor species
   (b_is_inherited_view, routed through `_dissolution_verdict`). Drop
   "dissolve" or flag it as the other species.
8. Section 1: "verified event-for-event identical, over its whole
   span". One record of 18,840 differs: the tick-1 context_acquired
   event carries five extra null fields in the newer run, because src/
   changed after the 8,000-tick run was archived (learner/harness
   mtimes post-date it). All 5,620 decision events are identical, which
   is the guarantee that matters and is exactly what the Sources
   section says. Use "decision-identical" in both places, and add one
   clause noting the schema drift so the claim survives an auditor
   diffing the files.
9. Section 1 calls size "the ONLY channel on which the two waltzers
   genuinely differ"; Section 5 then explains at length that their
   instantaneous headings genuinely differ by orbital phase. Both true
   (the hierarchy truth file lists only size as kind-level divergent,
   because heading is not a trait), but Section 1 should say "the only
   TRAIT channel", or the reader arrives at Turn 3 believing the
   heading verdicts must be errors.
10. Section 7 "The one-day-old concept" and Section 13 "one day after
    nomination" use "day" for one TICK, in a document whose Conventions
    paragraph defines TICK as the unit. Use "one-tick-old" / "one tick
    after nomination".
11. Section 9: "By tick 2250 ... -- deferred. By tick 2876: ... --
    deferred." Only one consolidation_fired event exists for pair
    (2,13), at tick 633. The claim is nonetheless defensible -- the
    trigger re-evaluates every tick and `_arm_deferred` suppresses the
    event once the monitor is ARMED -- but as written it reads like two
    further fires. One clause ("the trigger re-fires every tick and is
    silently re-deferred; only the first arming is journaled") makes it
    airtight and adds a real fact about the instrument.
12. Turn 4's decomposition lists four components summing to -0.468. The
    scorer computes five: prior, priming, llr, COUNT (the 4.3 count
    ladder), relations. Count is 0.000 here. Saying "count ladder 0.000
    (no multiplicity evidence)" closes the sum against the code.
13. Section 5's (2,6) ledger certifies t:hx DIVERGENT (tick 63) while
    Section 9's (6,13) ledger certifies t:hx AND t:hy SHARED. Same
    channels, opposite verdicts, unremarked. Since Section 5 attributes
    the heading verdicts to phase, and phase is just as different for
    (6,13), the flip deserves a sentence -- it is either a genuine
    consequence of the two monitors' different dedup histories or a
    lead worth pulling.

--------------------------------------------------------------------------
### D. Assessment of illustrative power
--------------------------------------------------------------------------

The four required mechanisms:

- ACQUISITION -- excellent. Turn 4 is the model the rest of the
  document should follow: a full weight decomposition, a per-channel
  likelihood table, the reserved share named and derived, the two
  interpretations that actually competed, and the 0.43-nat margin. All
  of it reproduces. Turn 1 supplies the trivial base case.
- SCULPTING -- excellent. Turn 5's six-row before/after table is
  concrete, verified digit for digit, and correctly identifies the
  conjugate update. Only the floor clause (B-5) is wrong.
- PREDICTION -- weak (B-3, B-4, B-9). One emitted line, one resolution,
  a wrong rung label, a wrong acquisition story, and the confirm rule
  asserted rather than computed.
- MONITORS -- excellent, and shown four ways: certification (Turn 3),
  the starved fire with the monitor's interior exposed (Turn 7), the
  per-instance layer as a healthy null (Turn 8), and the kind pair's
  near-miss ledger (Turn 9). Turn 9's ten-row table is the single best
  exhibit in the document; the fact that its a-side counts sum exactly
  to the 1,781 freeze is a check worth printing.

Is the commit-routing problem made INEVITABLE rather than asserted?
Nearly. The chain 0.43 nats decides the argmax (Turn 4) -> 14.5 nats
one tick later (Turn 5) -> stream a at literal zero when the fire comes
(Turn 7) -> the same shape eight times over the run (Turn 9 table) ->
the true kind pair one starved channel from the answer (Turn 9 ledger)
-> the alternative route reaches a verdict but at the wrong grain (Turn
10) is a genuinely good argument, and it is carried by real numbers at
every link. The one missing link is B-8: the document asserts the
monitor eats only committed observations and never shows a tick where
the runner-up's score exists and is discarded. Since that is precisely
the ruling the document exists to inform, its absence is the most
consequential illustrative gap, and it is cheap to close.

Two smaller structural observations. (i) Turn 9's re-entry table is the
document's generalization step, and its one counterexample row is the
one wrong row (B-2) -- fix that and the table carries the knife-edge
claim on its own. (ii) The document establishes in Section 1 that the
correct answer is "a kind node holding hue, curl, shape, speed, with
two thin children overriding only size", and Turn 9's ledger certifies
exactly that payload -- six SHARED plus size DIVERGENT. That
convergence between the world's design and the learner's ledger is the
strongest single fact in the campaign and is currently one sentence.
Consider setting the Section 1 target and the Turn 9 ledger side by
side.

--------------------------------------------------------------------------
### E. Reproduction notes for the author
--------------------------------------------------------------------------

The replay path works and is cheap (~40-100 ticks/sec): build the gym
via src.harness.build_gym, drive it with strip_and_shuffle + Learner
under PYTHONHASHSEED=0, and hook Matcher.interpretations (which returns
Interpretation objects carrying a `components` dict of prior / llr /
priming / count / relations, plus w_id on track interpretations),
Matcher.llr (per-edge present_gain / absent_term from src.edges), and
learner.pair_pool.monitors (PairMonitor.events_a/b, .channels[ch].state
and .stream_a/b.n_events, .stream_b.min_of_four()). Every archived
score I re-derived this way matched to full float precision, so the
"instrumented replay verified against the event log" claim in Sources
is sound and can be repeated by anyone.

--------------------------------------------------------------------------
## Review 2 -- 2026-08-06, re-check of Review 1's majors (numbers re-derived)
--------------------------------------------------------------------------

VERDICT: NOT APPROVED, but only just -- ONE sentence stands between this
document and approval. All nine of Review 1's majors (B-1 .. B-9) are
fixed, and every number the fixes introduced re-derives exactly from the
artifacts or from fresh instrumented replays. The revision also closed
all thirteen minors. What blocks approval is a NEW causal claim,
introduced by the B-2 repair, that the artifacts refute: the two
re-election survivals are attributed to a live instance track, and
neither of them has one.

--------------------------------------------------------------------------
### A. Majors: disposition, with the numbers re-derived
--------------------------------------------------------------------------

B-1 (13 vs 17 lifetime individuals) -- FIXED, VERIFIED.
truth.jsonl for the 8,000-tick run carries exactly 17 distinct object
identities. The five molt successors and their first ticks are exactly
as now printed: waltzer#2 1501, strider#2 3001, stump#2 4501, twirler#2
6001, pacer#2 7501 (duplicates.jsonl lineage-succession records agree
tick for tick). 50 concepts / 17 identities = 2.94, so "three concepts
per identity" holds.

B-2 (the tick-2249 non-re-entry row) -- FIXED, VERIFIED, and the table
is now stronger than Review 1 asked for. The document replaced the one
bad row with ALL TEN re-entries, and all ten reproduce to the printed
digit from events.jsonl joined to truth.jsonl (winner, novelty, best
veteran):

    626  nov -0.0355 / C2  -0.4675      1376 nov -0.1270 / C6  -5.9872
    2126 C13 +2.6818, nov -0.3774, C2 -2.5700
    2876 nov -0.7855 / C13 -1.7993      3626 nov -0.6889 / C13 -0.8185
    4376 nov -0.5687 / C24 -1.0992      5126 nov -0.6413 / C2  -3.7152
    5876 nov -0.5995 / C24 -3.1096      6626 C36 +3.7572, nov -0.6546,
                                             C28 -0.9615
    7376 nov -0.7372 / C41 -1.1181

The row-selection rule now stated in the document ("the FIRST tick of an
attendance span, the tick the hidden truth records as a scheduled
re-encounter") is the right rule and is applied correctly: the waltzer
lineage's attendance spans are waltzer#0 (1-125, 626-1500), waltzer#1
(1-875, 1376-2375, 2876-3875, 4376-5375, 5876-6875, 7376-8000),
waltzer#2 (1501-1625, 2126-3125, 3626-4625, 5126-6125, 6626-7625). Tick
1501 is correctly EXCLUDED -- it is the molt handover, not a
re-encounter, and waltzer#2 is attended continuously across it.
Derived quantities all check: 3.06 and 4.41 nats for the two survivals;
5.86 nats at 1376; 1.01 at 2876; reserved shares 0.9652 and 0.4559
(printed 0.97 and 0.46). Tick 2249's 20.777 is real (Concept 13,
chain 25) and 2249 - 2126 = 123 ticks into the span, as printed.

B-3 (L5 world-prior rung mislabelled) -- FIXED, VERIFIED.
`grep -rn world_delta_stats src/` returns exactly two hits, both READS
in prediction.py (lines 206 and 396); nothing writes it. The document's
"read in two places and written in none" is literally correct. The
tick-633 emission now labels the six fallback channels "(persistence)",
and the artifact agrees: the emitted record's rung field is L1 (the hx
transform) with every other channel carrying provenance "fallback" at
2*sigma_f, and tick 1's chain-2 record is rung L6 at 0.040 -- so
Section 3 and Section 8 now describe the same rung with the same words.
Section 13 point 6(c) states the build finding plainly, which is the
right call.

B-4 (escape-locus story) -- FIXED, VERIFIED, and the new table is the
document's best repair. Every cell reproduces from the traced run's
prediction_emitted / prediction_resolved records (assertion emitted on
the previous tick, as the document says):

    628  0.000 +- 0.04000 -> obs +0.09816  llr +1.4819  confirmed
    629  0.000 +- 0.04000 -> obs +0.20698  llr -0.4341  FAILED
    630  +0.20698 +- 0.04000 -> obs +0.10075  llr +1.3005  confirmed
    631  +0.15387 +- 0.06018 -> obs +0.11394  llr +2.9221  confirmed
    632  +0.14056 +- 0.05262 -> obs +0.12681  llr +3.3079  confirmed

629 is the only heading-x failure anywhere in 628-639. The acquired
transform's location is bit-identical to the delta that failed
(0.2069821100050916 in both the resolution and the next emission), so
"one-shot from that single unexplained delta" is exactly right, and the
sculpt walk 0.207 / 0.154 / 0.141 / 0.137 / 0.145 is the emitted series.
transform_acquired for (13, context 1, hx) is stamped at tick 629.
Tick 633's emission and tick 634's resolution (+0.069 vs +0.145 +-
0.044, llr +2.1355) are verbatim. The 700-tick totals are exact:
33,186 confirmed, 345 failed, 32 expired, 33,531 scored, 0.9897 ->
0.990.

B-5 (beta floor) -- FIXED, VERIFIED, and the new statement is exactly
the code. edges.py floors beta at alpha*sigma_f^2 with alpha += 0.5 per
update from alpha0 = 0.5, so the document's "shape counts half a
pseudo-observation per update, so it runs 1 at birth, 1.5 after the
founding commit, and 2 after this one" is right, and the whole sculpt
row re-derives by hand: beta 0.0004 (birth) -> max(0.0004, 1.5*0.0004)
= 0.00060 (founding commit) -> 0.0006 + (2/3)(0.04017)^2/2 = 0.001138
-> 0.00114, against a floor of 2*0.0004 = 0.00080 that does not bind.
Location (2*0.10727 + 0.14744)/3 = 0.12066, kappa 2 -> 3, presence 3-1
-> 4-1, criteriality 0.75 -> 0.80. Every printed cell is right, and the
founding token really is 0.10727 / 0.45956 / 0.19996, which is where
Turn 4's Concept 13 birth row (0.1073 / 0.4596 / 0.2000) comes from.

B-6 (speed absent-channel gloss backwards) -- FIXED, VERIFIED. The
replay at the moment of scoring gives, for Concept 2 on the tick-626
token:

    PRESENT hue   mu 0.09799 scale 0.02021 crit 0.99219 q_f 0.99980
                  gain 2.867063 x w 0.20002 = +0.573458
    PRESENT size  mu 0.43817                          = +0.482845
    PRESENT shape mu 0.19749                          = +0.589374
    ABSENT  curl  crit 0.976732 q_f 0.673054 w_e 1.0
                  O_e -2.642713 x w_abs 0.927018      = -2.449844
    ABSENT  speed crit 0.976732 q_f 0.997206 w_e 1.0
                  O_e +2.119461 x w_abs 0.927018      = +1.964779
    llr total 1.160613

so the per-channel table (+0.574 / +0.589 / +0.483 / +1.965 / -2.450)
and features +1.161 are all right, the heading edges really are inactive
(w_e 1.78e-13 and 3.41e-12), and the corrected direction ("the concept
sits BELOW the background, so an absent speed is mild evidence FOR the
concept") is the arithmetic. Two last-digit nits remain -- see C-1.

B-7 (Concept 6's freeze) -- FIXED, VERIFIED. Concept 6's commit ledger
is 875 commits, first tick 1, LAST TICK 875; waltzer#1's first
attendance span is 1-875; Concept 18 is born at tick 1376, not 875. The
two-step story the document now tells (window moves off at 876; the
1376 re-entry argmax makes the pause permanent) is what the artifacts
say, and the commit ledger for the whole lineage reproduces exactly:
waltzer#0 {C2: 125, C13: 875}, waltzer#2 {C13: 1125, C28: 1000,
C36: 2000}, waltzer#1 {C6: 875, C18: 1000, C24: 1000, C33: 1000,
C41: 1000, C47: 625}. Concept 2's 125 commits all fall in ticks 1-125.

B-8 (the monitor FEED never exhibited) -- FIXED, VERIFIED, and this is
the most valuable addition in the revision. An instrumented replay of
the (Concept 2, Concept 13) monitor gives:

    end of tick 626: events_a 0, events_b 3
                     (f:hue 1, f:shape 1, f:size 1)
    end of tick 627: events_a 0, events_b 10
                     (f:hue 2, f:shape 2, f:size 2, f:curl 1,
                      f:hx 1, f:hy 1, f:speed 1)

i.e. exactly SEVEN new events, one per channel the token showed, all on
stream b, "3 events to 10 on the 13-side and 0 on the 2-side" verbatim.
The code backs the prose: `PairMonitorPool.score_event` selects the
stream by `committed_id` alone and consumes the counterpart's
per-channel likelihood from `l_counterpart_of`, so the counterpart half
of every one of the seven ratios really is computed and really does open
no event of its own. Turn 5 now SHOWS the claim the queued ruling turns
on, and Section 13 point 2 points back at the right tick.

B-9 (prediction turn weakest) -- FIXED. The five-row ratio table with
the failing tick beside four confirming ticks, plus the tick-628
"confirmed at 2.5 assertion-widths out because the background likes it
even less" reading, converts the confirm rule from asserted to shown.
Prediction is now the equal of the matching turn.

--------------------------------------------------------------------------
### B. NEW MAJOR (the only blocker)
--------------------------------------------------------------------------

**N-1. Section 11: the two re-election survivals are attributed to a
live instance track, and neither has one.** The sentence reads: "The two
survivals are won by the concept that already holds the individual's
live track, and won NARROWLY: 3.06 nats over novelty at tick 2126, 4.41
at 6626." The margins are right; the mechanism is not.

Both survivals are commits onto BRAND-NEW chains. Chain 25 (tick 2126)
and chain 61 (tick 6626) have no prior commit on any tick -- Concept
13's earlier chain (chain 13) ran 626-1625 and died in the 500-tick
absence, exactly as Turn 4 says chain 2 did. The replayed interpretation
set at tick 2126 settles it: the winner is a bare CONCEPT
interpretation, carrying no continuation bonus at all --

    Concept 13  (concept)  +2.6818 = prior -3.9966 + features -1.7480
                                   + priming +0.7537 + count 0.000
                                   + relations +7.6727
    novelty                -0.3774
    Concept 2   (concept)  -2.5700
    Concept 18  (track)    -4.1256   (w_id +6.0036 -- a live track, but
                                      on the OTHER individual's chain)

-- against, for comparison, tick 2876's Concept 13 entry, which IS a
track interpretation and carries w_id +5.2264. So at 2126 the veteran
won on RELATION evidence (+7.67 nats of scene-relational fit), not on a
track it did not have.

Three reasons this matters more than its one-sentence footprint. (i) It
contradicts the document's own next sentence, which says that a hundred
ticks into a span the incumbent "is defending a track it never lost,
which is a different and much easier question than the one asked on the
first tick back" -- the whole point of the re-entry rows is that NO
track exists on them. (ii) It contradicts Turn 4, which establishes that
the absence grace kills the track. (iii) The true datum is a better
exhibit than the false one: on a first-glimpse re-entry token the
veteran can only be re-elected by relational fit, and even a +7.67-nat
relational term buys only a 3.06-nat margin over novelty -- which is the
knife-edge claim, sharpened.

Suggested replacement: "The two survivals are won WITHOUT a track --
both are bare concept interpretations on a chain that starts that very
tick -- and won narrowly: 3.06 nats over novelty at 2126, 4.41 at 6626.
At 2126 Concept 13's whole margin is relational (+7.67 nats of fit to
the scene's distances, against a decayed prior of -4.00 and a features
term of -1.75)."

--------------------------------------------------------------------------
### C. MINOR
--------------------------------------------------------------------------

1. Turn 4's speed arithmetic has two last-digit slips in the
   INTERMEDIATES (the final +1.965 is right). With the printed inputs
   the bracket is 1 + 7.32787 = 8.32787, i.e. 8.328, not the printed
   8.327; and its log is 2.11946, i.e. +2.119, not the printed +2.120.
   Print "log 8.328 = +2.119 nats, damped by 0.927 to +1.965".
2. The same sentence prints the absent-channel form without the edge's
   provenance weight: the implementation computes
   log[1 - w_e*(crit - q_f)/(1 - q_f)]. Here w_e is exactly 1.0 on both
   Concept 2's speed and curl edges, so nothing numeric changes, but the
   printed formula is the w_e = 1 special case of a rule the document
   elsewhere (Turn 5's sculpt table, Turn 4's inactive-heading aside)
   makes a point of tracking. One clause -- "with this edge's
   provenance weight at 1, the form reduces to ..." -- keeps it honest.
3. Turn 5 and Section 13 point 2 both put two DIFFERENT quantities side
   by side without saying they are different: the matcher's whole-token
   interpretation weights (11.169 and -3.367) and the monitor's
   per-channel likelihoods, which are what actually get banked. The
   argument survives either way -- the counterpart's per-channel numbers
   are computed on the same token and are the counterpart half of all
   seven ratios -- but as written a reader can come away thinking
   -3.367 is the number that would have gone on stream a. One clause:
   "not that whole-token number itself, but the per-channel
   likelihoods behind it".
4. Section 11: "The early verdicts were struck on the thinnest evidence
   the familiarity floor admits". The floor is two events per stream;
   these verdicts were struck at 7/6 and 7/7, which the same paragraph
   has just printed. Say "on a few events per stream against the
   hundreds the later ledger carries".
5. Section 13 point 1: "all between the two visually closest static
   kinds". There are exactly two static kinds in this world (dome and
   stump -- the only tokens emitting no heading or curl), so "closest"
   implies a choice that does not exist. Say "both static kinds" or name
   them.
6. Section 1 keeps "twelve immortal individuals" while Section 9 now
   (correctly) counts 17 lifetime identities. Both are true under the
   document's own definitions, but a reader meeting "immortal" on page 1
   and "the 17 object identities the world ever exhibited" on page 9
   has to reconstruct the reconciliation. "Twelve persistent
   individuals (which molt into new identity labels; see Section 9)"
   costs one clause.

--------------------------------------------------------------------------
### D. Also re-verified this pass (unchanged material, spot-checked)
--------------------------------------------------------------------------

- Turn 2's four scores and the tick-2 (2,6) coactivation nomination:
  21.61377 / 6.38541 / 5.09634 / 0.25329, novelty -0.11830, both
  match_committed records carrying coactivation true.
- Turn 3's eight-row certificate table: every tick, channel, verdict
  and BOTH deduplicated counts reproduce from pair_channel_certified
  (11 f:size 7/7; 16 f:hy 15/14; 30 t:hy 7/6; 56 f:curl 42/41;
  61 f:hue 41/48; 63 f:speed 46/45; 63 t:hx 7/7; 83 f:shape 64/57).
- Turn 7's fire: tick 633, pair (2,13), shape deferred, starved true,
  min_wealth_a 0.0, min_wealth_b 7.988946. It is the ONLY
  consolidation_fired record for that pair, which is what the
  document's re-fire clause now says.
- Turn 7's monitor interior at the fire (replay): stream a 0, stream b
  41, per channel f:hue 7, f:hx 7, f:hy 6, f:curl 5, f:size 5,
  f:shape 4, f:speed 4, t:hx 3, every channel OPEN.
- Run aggregates: 58 fires / 58 deferred / 58 starved / 58 with
  min_wealth_a exactly 0.0; 197 nominations; 194 open of 197 opened;
  0 consolidation certificates; 50 concepts; 503 SHARED / 507
  DIVERGENT; 63,950 committed observations.
- Turn 9's (6,13) ledger at tick 2250 (replay): all ten rows exact,
  including t:curl 0/668 OPEN, and the a-side counts sum to exactly
  1,781 -- still frozen at 1,781 at tick 2876, with the monitor never
  closed (the three pair_monitor_closed records are (1,9) at 2098,
  (18,24) at 2877, (5,12) at 4060), so "frozen from 875 to the end of
  the run" is sound.
- The (2,13) starvation snapshots: tick 2250, 0 vs 8,066, wealth
  617.165; tick 2876, 0 vs 12,649, wealth 829.941.
- Tick 2876's full ranking: novelty -0.7855, Concept 13 via its live
  track -1.7993 (w_id +5.2264 -- here the "live track" wording IS
  correct, waltzer#2 being attended), Concept 18 -3.5116 (decayed
  prior -3.7198), Concept 2 -4.0665, Concept 6 -5.6883.
- Section 13 point 4's derived shares: exp(-0.0355) = 0.9652 and
  exp(-0.7855) = 0.4559.
- Sensor noise doubling: config.json gives sigma_f 0.02 for hue / size
  / shape / hx / hy, 0.002 for speed, 0.08 for curl, so the 0.040 /
  0.004 / 0.160 persistence widths printed in Turns 1 and 6 are exact.
- Tick 1's chain-2 emission is rung L6 with all three channels at
  pred_scale 0.04, provenance fallback -- the Section 3 line verbatim.

--------------------------------------------------------------------------
### E. Bottom line
--------------------------------------------------------------------------

Nine of nine majors fixed, thirteen of thirteen minors fixed, and the
two repairs that required new measurement (the ten-row re-entry table
and the seven-event monitor feed) are exact. The document is now
carrying its central argument on verified numbers at every link,
including the link Review 1 called the most consequential gap. Fix N-1
-- one sentence, and the replacement fact is already in this review --
and it is approved. The six minors are polish and do not gate.

Replay recipe used (unchanged from Review 1, and cheap: ~110 ticks/sec):
build_gym('threetier', N) + strip_and_shuffle + Learner under
PYTHONHASHSEED=0, mode as-written, dedup per-bucket, routes abcde,
consolidation pairwise, gym_seed 1, harness_seed 1; hook
Matcher.interpretations (Interpretation.kind distinguishes 'track' /
'concept' / 'novelty', and .components carries prior / llr / priming /
count / relations plus w_id on tracks), Matcher.llr (per-edge
present_gain / absent_term / co_absence_weight from src.background),
and learner.pair_pool.monitors (PairMonitor.events_a/b,
.channels[ch].stream_a/b.n_events and .state, .stream_b.min_of_four()).
626 ticks replay in ~6 seconds; 2,876 ticks in ~43.

--------------------------------------------------------------------------
## Pass 3 -- 2026-08-06, clarity polish (no numbers or claims changed)
--------------------------------------------------------------------------

Readability-only pass over implementation-walkthrough.md, applied in
place. Every figure, verdict, tick, score and source citation is
untouched; the changes are structural and sentence-level.

WHAT CHANGED

1. Opening. Replaced the single long framing sentence with four
   labelled paragraphs: WHAT THIS DOCUMENT IS / WHAT IT FOLLOWS / WHAT
   YOU WILL LEARN / WHERE THE NUMBERS COME FROM. The third names what
   the reader will be able to do by the end and points at the six
   findings in Section 13. Conventions became a bulleted list and now
   also declares the STATE-line convention.

2. State lines. Every one of the ten turns now closes with a STATE
   line summarizing where the learner stands. All ten are restatements
   of facts already in that turn (or, where a turn's fact is asserted
   in the next turn, in that one). Two were deliberately weakened from
   my first draft to avoid asserting anything unmeasured: Turn 8's
   line says the two waltzer tracks sit below the reopening boundary
   rather than generalizing over all monitors, and Turn 9's is dated
   AT TICK 2250 (the ledger's measurement point) rather than at run
   end, with the frozen 1,781 carrying it forward.

3. Headers. Every section header is now a single line; the six
   two-line "## ... \n## ..." headers (which rendered as two headers)
   were shortened to fit. Turn 4's header keeps its 0.43 nats.

4. Terminology, one name per thing, defined once.
   - FALLBACK LADDER is now the only name for the six-rung prediction
     ladder (was also "prediction ladder"). It is defined at first use
     in Turn 1, with an explicit contrast against the ESCAPE LADDER
     (defined in Section 2, step 3g) so the two ladders cannot blur.
   - MONITOR POOL replaces "shadow monitor pool"; the word "shadow"
     survives inside the definition.
   - TRACK is the thing, "chain N" its name; stated once in Section 2.
   - INSTANCE IDENTITY MONITOR (Turn 8) is now distinguished by name
     from the CONTEXT MONITOR (Turn 4), which had also been called an
     identity monitor.
   - CRITERIALITY gets a three-word gloss at first use.

5. Long sentences broken throughout. The worst offenders repaired:
   the provenance paragraph; the world's attention/molt/sensing rules
   (now three labelled paragraphs); the four-rule pair-monitor
   preamble in Turn 3 (now HOW AN EVENT IS MADE / DEDUPLICATION / THE
   FAMILIARITY FLOOR / THE BOUNDARY); the tick-loop's step 3 (now
   sub-steps a-h in the same order the original comma list gave);
   Turn 6's two-rungs discussion; Turn 9's Concept 6 silence; Turn
   10's variant paragraph; and Section 13's points 1, 2, 4, 5 and 6,
   each now broken into paragraphs with its lettered cases separated.

6. Closing. Section 13 ends with a short paragraph that closes the
   loop opened by WHAT YOU WILL LEARN: the mechanisms worked, the
   parent's content is certified in Turn 9's ledger, and what is
   missing is supply plus a rule that consumes a mixed ledger.

VERIFIED AFTER THE PASS

- No non-ASCII characters (grep -P '[^\x00-\x7F]' returns nothing).
- No line exceeds 78 columns.
- All fourteen headers are single-line.
- All ten turns carry a STATE line.

No number, verdict, tick, score, tally or source reference was added,
removed or altered.

--------------------------------------------------------------------------
## Pass 4 -- 2026-08-06, final-finding application (N-1 + the six minors)
--------------------------------------------------------------------------

Applied review 2's blocker (N-1) and all six of its minors to
implementation-walkthrough.md, in place, preserving the pass-3 prose
style, header format and STATE lines. No other claim, number or source
reference was touched.

WHAT WAS APPLIED

N-1 (Section 11, the two re-election survivals). The false mechanism
claim ("won by the concept that already holds the individual's live
track") is replaced by the true and stronger one: both survivals are
BARE CONCEPT interpretations committing onto a chain that opens on that
very tick (chain 25 at 2126, chain 61 at 6626); Concept 13's earlier
chain ran to 1625 and died in the 500-tick absence, exactly as chain 2
died in Turn 4. The new passage prints tick 2126's full decomposition
(+2.682 = prior -3.997 + features -1.748 + priming +0.754 + count 0.000
+ relations +7.673), states the point it earns -- on a first-glimpse
re-entry token the veteran can only be re-elected on RELATIONAL fit, and
+7.67 nats of it buys only a 3.06-nat margin over novelty -- gives tick
6626 the same treatment (+3.757, relations +8.776, prior -4.553,
features -2.356, margin 4.41), and notes that the best-scoring TRACK
interpretation at 2126 belongs to Concept 18 on the OTHER waltzer's
chain at -4.126. The passage is now consistent with Turn 4's absence
grace and with the following paragraph's tick-2249 contrast.

C-1 (Turn 4 speed arithmetic) -- applied WITH ONE CORRECTION TO THE
REVIEW; see the verification note below. Only the log changed: +2.120 ->
+2.119. The printed bracket 8.327 was already right and is unchanged.

C-2 (absent-channel form without the provenance weight). Turn 4 now
states the implementation's form, log[1 - w_e x (crit - q_f)/(1 - q_f)],
notes that w_e stands at 1 on both of Concept 2's absent edges here, and
prints the w_e = 1 special case as before. No number changes.

C-3 (whole-token weights vs per-channel likelihoods). Turn 5 now says
explicitly that 11.169 and -3.367 are WHOLE-TOKEN interpretation
weights and that what a monitor banks is PER-CHANNEL likelihoods; the
counterpart paragraph now reads "not the -3.367 whole-token weight, but
the seven numbers standing behind it". Section 13 point 2 carries the
same distinction.

C-4 (Section 11 "thinnest evidence the familiarity floor admits").
Replaced with the true characterization: the early heading-change
verdicts were struck on the six and seven events per stream just
printed -- well clear of the floor's two, but a handful against the
hundreds the later ledger carries.

C-5 (Section 13 point 1, "the two visually closest static kinds").
Replaced with "the world's two static kinds, dome and stump".

C-6 (twelve vs seventeen). Section 1's opening now reconciles the two
counts where the tension first appears: nothing in this world dies, but
individuals molt into fresh identity labels, so twelve is the count at
any instant and seventeen the lifetime count of identities, with
pointers to the molting rule below and Section 9's tally. "Immortal"
became "persistent".

VERIFICATION OF THE N-1 NUMBERS

Artifacts: runs/w3fix-threetier-t8000-s1-rabcde (events.jsonl,
truth.jsonl) plus fresh instrumented replays on current src/ under
PYTHONHASHSEED=0 (gym threetier, seed 1, routes abcde, as-written,
per-bucket dedup, pairwise consolidation), hooking
Matcher.interpretations and Matcher.llr, run to ticks 626, 2126 and
6626. Every replayed figure below matched the archived event where the
archive carries it.

- match_committed at tick 2126: chain 25 -> concept 13, score
  2.681820, novelty -0.377381, runner-up Concept 2 -2.570006 (margin
  3.0592 -> 3.06). At tick 6626: chain 61 -> concept 36, score
  3.757221, novelty -0.654588, runner-up Concept 28 -0.961465 (margin
  4.4118 -> 4.41).
- Chain lifetimes from the full commit ledger: chain 13 has 999
  commits, first 627, last 1625, all on Concept 13; chain 25 has 1,000
  commits, FIRST 2126, all on Concept 13; chain 61 has 1,000 commits,
  FIRST 6626, all on Concept 36. Both survivals therefore commit onto
  chains with no prior commit on any tick. (Chain 2: 124 commits, first
  2, last 125 -- the Turn 4 death the new passage compares against.)
- Replayed interpretation set at tick 2126: the winner is
  kind="concept" (no track_id, no w_id), weight +2.6818, components
  prior -3.9966 / llr -1.7480 / priming +0.7537 / count 0.0000 /
  relations +7.6727. No track interpretation for Concept 13 exists in
  that set. Eight track interpretations do exist (one per attended
  individual); the BEST of them is Concept 18 on chain 19 at -4.1256
  with w_id +6.0036. The document now says "best-scoring track
  interpretation" rather than "the only one", which is the accurate
  form of review 2's phrasing.
- Replayed interpretation set at tick 6626: the winner is likewise
  kind="concept", weight +3.7572, components prior -4.5530 / llr
  -2.3557 / priming +1.8902 / count 0.0000 / relations +8.7759, and no
  track interpretation for Concept 36 exists in the set.
- truth.jsonl at tick 2126 identifies token 6 as waltzer#2 (the winner's
  token) and token 1 as waltzer#1, whose chain 19 carries Concept 18 --
  so "the OTHER waltzer's live chain" is right.
- A token-capture replay confirms waltzer#2's tick-2126 token is a
  three-channel first glimpse: hue 0.10790, size 0.45927, shape 0.18004,
  and nothing else. This is what licenses "first-glimpse re-entry token"
  in the new passage.

VERIFICATION NOTE: REVIEW 2's C-1 IS ITSELF OFF BY ONE DIGIT

Review 2 asked for two changes to Turn 4's speed intermediates (8.327
-> 8.328 and +2.120 -> +2.119). A replay at tick 626 that hooks
Matcher.llr and prints edges.absent_term's inputs and output for
Concept 2 gives, at full float precision:

    ABSENT speed  crit 0.9767319324955752  q_f 0.9972055888223553
                  w_e 0.9999999999999999
                  ratio -7.326644156940694  bracket 8.326644156940691
                  O_e +2.119460512695887
                  w_abs 0.9270183757352551  term +1.9647788419143524
    ABSENT curl   crit 0.9767319324955752  q_f 0.6730538922155689
                  bracket 0.07116789877727014  O_e -2.6427134221018793
                  w_abs 0.9270183757352551  term -2.4498439040906420

The bracket is 8.32664, which rounds to 8.327 -- the value already
printed. Review 2's 8.32787 does not reproduce, and it is internally
inconsistent with the same finding's own log (log 8.32787 = 2.11961,
which would round to +2.120, not the +2.119 the finding asks for). The
log is the digit that was actually wrong: O_e = 2.11946 -> +2.119. So
ONE change was applied, not two. The 5-dp inputs the document prints
are too coarse to reproduce the bracket by hand (q_f sits within 0.003
of 1, so 1 - q_f loses three significant figures); the printed
intermediates are the code's, not a recomputation from the printed
inputs. Curl's -2.643 / -2.450 and speed's +1.965 all reproduce
unchanged.

VERIFIED AFTER THE PASS

- No non-ASCII characters (grep -P '[^\x00-\x7F]' returns nothing).
- No line exceeds 78 columns.
- All fourteen headers single-line; all ten STATE lines intact.
- No leftover instances of the corrected strings ("immortal",
  "+2.120", "visually closest", "thinnest evidence", "holds the
  individual's live track").
