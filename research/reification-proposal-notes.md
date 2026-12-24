# Reification as a Gather-Side TRIGGER -- Proposal, Round 5

2026-08-06. PROPOSER round 5 (revised in place; rounds 1-4 are
superseded, and the four adversarial reviews appended below carry the
evolution). This is a design proposal for the author, not a ruling and
not a measured result. Nothing here has been run, implemented, or
measured. Every place where the proposal needs the author to amend
emergent-concepts.tex, a ruling, the abstraction draft, or the
architecture spec is marked AMENDMENT and stated as an author decision,
never assumed.

Sources read: emergent-concepts.tex (Reification l.495-498; Concept
Abstraction, Hoisting, Inheritance l.605-615, including the separation
sentence, the hoisting bullet, and the open "red / above / fast" TODO;
fig:edge-anatomy); research/author-rulings.md (#2, #3, #4, #5, #6, #7,
#9, #10, #11, #12, #13); research/abstraction-mechanism-draft.md (2.1,
2.2, 2.3, 2.4, 3.1, 3.2, 4.1, 4.3, 4.4, 5.3, 6, 7.1, 7.2, 7.3, Section
8, 10.3; DECISIONs 1, 2, 5, 9, 11, 16-21);
research/matching-clean-room/architecture-spec.md (E1, E2, E3, 3.4, 5.2,
7.1, 7.2, 7.3, 8.1, 8.4); experiments/abstraction-experiment/
final-report.md and registry.md.

Two label sequences run through this document and they are separate:
AMENDMENTS are R-A .. R-T (author decisions); REBUTTALS are lettered
G, H, I (carried) and R5-1 .. R5-4 (new this round). Round 4's
REBUTTALS J and K are WITHDRAWN, J in round 4 and K this round.

--------------------------------------------------------------------------
## 0. The claim, in one paragraph
--------------------------------------------------------------------------

The measured trigger-gap finding is that abstraction's CANDIDATE
GENERATOR can only see concepts that COMPETE. Two kinds that never
confuse never co-activate, so no parent over them is ever proposed,
however much structure they share -- exactly the "creature over striders
and domes" case. REIFICATION IS THE COMPLEMENTARY CANDIDATE GENERATOR:
ruling #9's other co-activation setting, a GATHER from an already-shared
node to collect its holders. ROUND 5'S ONE STRUCTURAL CHANGE IS THAT
REIFICATION IS NOW A TRIGGER AND NOTHING ELSE. It has no verdict of its
own, no action of its own, no admissibility rules of its own, and no
hysteresis of its own. A gather nominates PAIRS; those pairs enter the
abstraction draft's existing machinery unchanged -- 3.1's admissibility,
2.2/2.3's three-way test, 5.3's root-parent argmax, 7.1's hoist with
immediate override replay, 7.2's per-boundary eta, 6's dissolution. One
amendment to that machinery is requested (R-P, a per-channel BACKGROUND
placement, constructed below so that it costs nothing where it does not
apply), and one amendment to the tex (R-A, the separation sentence,
which is DECISION 19's option 2 and is already on the author's table).

This is the disposition review 4's own verdict pointed at, and I take it
rather than defend the alternative. The route is forced. Review 1.1 is
right that L-c must be scored the way abstraction draft 5.3 scores
adoption; 5.3's ML_part is over ALL channels, valued ones included; so
(S4), round 4's pure-presence restriction, cannot survive the repair.
And once (S4) goes, review 2.1's substrate finding goes with it: the
channels the campaign says striders and domes share -- transform
families, feature structure -- are back inside the verdict, because
abstraction's test already scores transform outcomes and feature values
as channels. ONE REPAIR ANSWERS BOTH OF THE REVIEW'S TWO STANDING
FINDINGS, and it answers them by making the proposal smaller.

What round 5 therefore deletes, in full: reification's separate
three-placement verdict, ml_real and the realized partition, the shatter
floor as a bespoke device, the greedy chain over closed candidates, D*,
the two-stage screen, L-a/L-b/L-c as private admissibility rules, step
4's refounding, and eta_G. Every one of those was a round-4 invention
and every one of them was where review 4 found a defect. What survives
is the part no review has broken in four rounds: THE REACH.

The price is stated up front. Round 5 needs the tex amendment (R-A) and
the placement amendment (R-P); without R-A the mechanism is not
licensed at all, and without R-P it runs but keeps a defect R-P exists
to fix (a gather from a near-universal node hands abstraction pairs
whose shared structure the world already explains). Unlike round 4, it
does NOT need R-L, R-M, R-J or R-I to form anything: feature-type nodes
are shared today (E1, one background node per feature type; 3.4's
per-type postings enumerate the holders), and a gather from one is a
lawful nomination on the theory as written.

--------------------------------------------------------------------------
## 0.1 The five things review 4 asked me to settle first
--------------------------------------------------------------------------

Answered here, plainly, before anything else.

(i) L-c'S BASELINE. Review 1.1 is correct in full and it is the round's
driving finding. Under the moving action P's existing children do not
hold their own laws, so ml_sep over M is not the status quo and round
4's formula charged the pooling saving of P's existing children again on
every adoption, growing with the number of children already there. The
two live alternatives are exactly the ones the review names, and
abstraction draft 5.3 already scores them: S_sep (P as it stands, the
adoptee stays a root) against S_adopt (the adoptee becomes P's child,
its records pooled into P's laws where they agree and overriding where
they diverge). On the review's own worked world -- MAMMALS with nine
children at n = 10, a tenth kind arriving at n = 10, one all-presence
channel -- the incremental structural saving is +2.294 nats and the
verdict's per-channel gain is +1.697, against round 4's +18.958. The
answer to "can reification's three-placement verdict express it at all"
is NO, and the answer to "does that force importing 5.3's all-channel
ML_part" is YES, and I follow it, including into (S4), which is
WITHDRAWN. See Section 3 and REBUTTAL R5-1.

(ii) eta_G. WITHDRAWN ENTIRELY. Review 1.2 is right on every branch: it
is not 7.2's statistic (7.2 measures the mean absolute per-encounter
INCREMENT; I wrote the standard deviation of the LEVELS), the faithful
reading decays to zero exactly where I deployed it, the literal reading
is a multiplicative discount on the price set by an unspecified window,
and both reset whenever M changes, which round 4's own chain caused
constantly. The claim in round 4's Section 13 item 1 that eta_G damps
the commit-routing route is WITHDRAWN. Hysteresis is now 7.2's
construction on the pairwise score differences, verbatim, exactly as
every co-activated pair gets it. Section 7. I do dispute the arithmetic
the review used to close that route, and separately the assignment of
the route to reification at all: REBUTTAL R5-3.

(iii) THE SUBSTRATE. Round 4's answer was "unreachable in principle" and
review 2.1 was right about round 4. On round 5's scope the answer is
that "creature" IS reachable, and the reason is precisely the withdrawal
of (S4). The campaign says striders and domes share transform families
and relation participation. A gather needs a shared NODE to start from
and a verdict that can read the channel; it does not need a presence
tally on the channel. Ruling #9 names TRANSFORM as a shared node that
sends activation to every concept with an edge to it, and abstraction
2.2's evidence basis already scores "a transform type's outcome
statistics under a given context key" as a channel. So a gather from a
location-transform node returns striders, domes AND standers, and the
three-way test separates movers from standers on the outcome evidence --
a separation round 4 could not make, because on presence alone all three
hold the node. What this costs is R-I, downgraded from "commission new
graph state" to "settle whether transform nodes are individuated per
(C,K) as spec 5.2 row 3 has it or shared as ruling #9 has it" -- a
conflict the author owes anyway and which the source hierarchy already
resolves toward the ruling. Section 11 works the case. REBUTTAL R5-2.

(iv) P3'S TIER. Accepted in full and acted on. A P3 hoist gathers
CONTEXTS, founds a parent CONTEXT, and produces a SITUATION-KIND; it
does not deepen the concept hierarchy and it does not touch the tex
TODO. Ranking it second in an inventory headed by "creature" was
misleading and the ranking is gone. P3 is SPUN OUT as a separate
finding against abstraction draft 10.3's stated "No GATHER is
commissioned" at the context tier (Section 8.5), and the concept tier no
longer depends on it. R-J is rewritten to say which way ruling #11's own
justification leans (per-Context, i.e. against P3) and why.

(v) P4'S EXISTENCE. The third reading is added to R-M as review 1.6
states it: under ruling #2 (part-whole lives in CONTEXT.RELATIONS) and
ruling #11 (no concept-side membership edge), part-of is a relation
whose presence lives at the context tier and whose concept side carries
no tally, in which case P4 shares F1's fate and R-L is moot. Spec 8.4's
"single ValueEdge C -> P" is a tier-3 artifact and loses to both rulings
under the source hierarchy. The author is asked which of the three
readings governs. Under round 5 this is survivable: P4 is no longer the
primary supply.

--------------------------------------------------------------------------
## 0.2 Ledger: the round-4 review, item by item
--------------------------------------------------------------------------

ACCEPTED AND REDESIGNED

- 1.1 L-c PRICES ADOPTION AGAINST A BASELINE THAT NO LONGER EXISTS.
  Accepted in full, including the observation that the over-statement
  GROWS with the number of children already present, which is exactly
  backwards. L-c as a private rule is DELETED; adoption is 5.3's, scored
  5.3's way, on 5.3's four-hypothesis argmax (minus one branch, R-T).
  The consequence for (S4) is taken rather than dodged.
- 1.2 eta_G IS NOT 7.2'S CONSTRUCTION. Accepted in full; WITHDRAWN. See
  0.1(ii). The residual multiple-comparisons problem is stated as
  unrepaired and assigned to the certification layer the campaign
  already identifies as missing, not to a bespoke guard invented here.
- 1.3 THE REALIZED PARTITION IS NOT A FIXED POINT; STEP 4 IS AN
  UNREQUESTED EXTENSION OF 7.1. Accepted in full. ml_real and step 4 are
  DELETED. A gather nominates PAIRS, so the founding partition question
  never arises in reification's verdict at all -- with two members,
  "pool or separate" is the whole placement space and 7.1's replay
  decides overrides exactly as designed. The residual question about
  whether 7.1 should refound the parent's law after override births is
  7.1's, is real, and is handed to the abstraction draft as OPEN ITEM
  O-1 rather than answered here.
- 1.4 THE TWO-STAGE SCREEN IS NOT AN UPPER BOUND. Accepted; DELETED. The
  worked counter-example is correct. With pairwise nomination the screen
  has nothing to screen.
- 1.5 P3 GATHERS CONTEXTS. Accepted in full, both halves. See 0.1(iv)
  and Section 8.5. The observation that ruling #11's own justification
  (near vs far are different situations) pushes toward per-Context
  individuation is correct and R-J now says so.
- 1.6 P4 MAY BE DEAD ON RULINGS #2 AND #11. Accepted as a live reading
  and added to R-M as a third option. See 0.1(v).
- 1.7 STEP 1 DOES NOT CLEAR ITS OWN PRICE. Accepted; the arithmetic is
  now carried in Section 11 with the caveat, and it is worse than the
  review computed once R-P is priced correctly (+1.22 rather than
  +1.51 on one presence channel at k = 2, n = 10). The withdrawal of the
  ladder finding is noted with thanks; under round 5 the shape comes
  from 3.1 and 5.3 directly and needs no L-c.
- 1.9 R-Q IS AN UNMARKED TEX AMENDMENT. Accepted. Adoption is no longer
  a separate import (5.3 already owns root-parent pairs), but the point
  stands that a gather-triggered adoption is not "creating a new parent
  concept" and the tex's Reification bullet does not describe it. R-A's
  proposed replacement text now covers both outcomes explicitly, and the
  note about the hoisting bullet's enumeration ("contexts, feature
  groups, and transforms" does not name an edge to a part-concept) is
  carried in R-A.
- 1.10 EVIDENCE BASIS. The withdrawal of the subset charge is noted.
  The added point -- that presence evidence has no measured existence in
  either direction, and that the word "presence" appears once in the
  final report -- is accepted and is now less load-bearing, because
  round 5's verdict is not presence-only.
- 1.11 COST. Accepted in full. The memo's state and index are priced
  (Section 10). The screen is gone. The honest cost is stated as what it
  is: O(s^2) sameness tests per gather in the worst case, collapsing to
  O(s) adoptions once a parent exists.
- 2.1 THE SUBSTRATE. Accepted AGAINST ROUND 4 and rebutted against round
  5: REBUTTAL R5-2.
- 2.3 THE COMMIT-ROUTING ROUTE. The criticism of eta_G is accepted in
  full. The conclusion is disputed: REBUTTAL R5-3.
- 2.4, 2.5, 2.6 are accepted as stated; Section 13 is rewritten
  accordingly, including the concession that L-c's re-accounting load
  disappears with L-c and that reification remains EXEMPT from
  attrition rather than surviving it.

REBUTTED (explicit, labelled at the point of use)

- REBUTTAL R5-1 (against 1.1's closing move and against round-2 1.8).
  Withdrawing (S4) does not re-open round-2 review 1.8, because 1.8's
  objection was that the weaker of two verdicts acts first on less
  evidence, and after round 5 there is only one verdict. Section 12.
- REBUTTAL R5-2 (against 2.1). "No design change can repair the
  substrate because it is a fact about which tallies the theory keeps"
  is false: the theory keeps transform OUTCOME statistics and feature
  VALUE laws, which 2.2 already scores. Only the presence tally is
  missing, and round 5's verdict does not need it. Section 11.
- REBUTTAL R5-3 (against 1.2a's conclusion and 2.3, partial). Section 3.
- REBUTTAL R5-4 (against the verdict's "forms nothing until the author
  rules on R-L/R-M or R-I", partial). Section 1.

CARRIED FORWARD

REBUTTALS G (selectivity is a cost property once the background
placement is in the verdict), H (context aggregation edges do accrue
absences, because contexts re-match under ruling #10) and I (transform
Betas are prediction tallies, not presence tallies) stand; reviews 3 and
4 verified I and H explicitly. REBUTTAL I now carries LESS weight, not
more: it is why round 5 does not run a sign-test prefilter on transform
nodes, but it no longer excludes them, because the verdict does not read
that Beta as a presence tally. REBUTTAL J was withdrawn in round 4.
REBUTTAL K is WITHDRAWN AS MOOT this round: it defended the greedy
chain's rivalry against the charge that it is approximately a maximum-
area criterion, and the chain is deleted.

--------------------------------------------------------------------------
## 1. Scope: what a gather can seed
--------------------------------------------------------------------------

Round 4 had two scope tests, GATHERABLE and HOISTABLE, because it acted
on presence evidence and had to protect itself from committing value
laws it had not evidenced. Round 5 has ONE test, and it is weaker,
because the verdict that follows the gather is the same verdict that
follows a co-activation and it reads whatever the channel holds.

GATHERABLE. A node f is GATHERABLE iff:

  (S1) f is a NODE in the graph that spreading activation can traverse
       from -- ruling #9's "a known shared node" sending activation to
       every concept holding an edge to it.
  (S2) f is SHARED: two or more concepts hold an edge to the same f, so
       the gather returns |S(f)| >= 2.
  (S3) f has a BACKGROUND NODE supplying a world base rate q_f. Needed
       for R-P's background placement and for the optional prefilter.

(S4) IS WITHDRAWN. Round 4 required the channel's entire content to be
presence. That restriction existed to keep reification from founding a
value law on presence evidence. With no separate verdict, nothing is
founded on presence evidence: the pair's value and outcome evidence is
scored by 2.2's marginals on every channel, and 7.1's replay decides
every override. The scope question "which channels may reification act
on" has no answer because reification does not act.

THE SUPPLY, ORDERED BY WHAT IT COSTS THE AUTHOR

  P1. FEATURE-TYPE NODES. AVAILABLE TODAY, NO AMENDMENT. E1 gives one
      background node per feature type; 5.2 row 2's ValueEdges point at
      it; 3.4's per-type postings enumerate the holders. (S1), (S2),
      (S3) all hold. Round 4 demoted these to seed-only because they are
      valued; under round 5 that is exactly why they are useful -- the
      test reads the value law, so a gather from SHAPE returns every
      kind that has a shape and the verdict decides which of them share
      one. This is the design's working supply and it needs nothing from
      the author.
  P2. TRANSFORM-TYPE NODES. AVAILABLE SUBJECT TO R-I's INDIVIDUATION
      QUESTION ONLY. Ruling #9 names TRANSFORM as a shared node; spec
      5.2 row 3 keys transform edges per (C,K), which would make them
      unshareable. The ruling wins by the source hierarchy, and if it
      does, (S1)-(S3) hold and no new graph state is required, because
      the verdict reads 2.2's transform-outcome channel and not the
      (C,K) Beta. REBUTTAL I still says that Beta is a prediction tally
      -- which is now only a reason not to prefilter on it.
  P4. PART-CONCEPT NODES. CONDITIONAL on R-L (part types must be reused
      across concepts, i.e. 8.4 must match-or-acquire) and on R-M's
      first or second reading (if the third reading governs, there is no
      concept-side edge and P4 is dead). Round 4 made this the primary
      supply and staked the design on it; round 5 does not.
  F1. CONCEPT-SIDE RELATION SLOTS. OUT PERMANENTLY: ruling #11 leaves no
      per-concept membership edge, so there is nothing to traverse from
      and nothing to score. AMENDMENT R-H asks the author to ratify.
  P3. CONTEXT-TO-RELATIONSHIP AGGREGATION. NOT A CONCEPT-TIER SUPPLY AT
      ALL. Spun out to Section 8.5 as a separate context-tier proposal.

REBUTTAL R5-4 (against review 4's verdict reasoning, partial). The
review concludes that "even a perfect round 5 ... forms nothing until
the author rules on R-L/R-M (or R-I)". That was true of round 4 and is
false of round 5: P1 is a full participant, not a seed, and P1 exists in
the theory as written and in the campaign's own gym. What I do NOT
dispute, and what the review's larger point survives on, is the rest of
the sentence: round 5 still answers no tex TODO (Section 9), still
fixes no measured issue directly (Section 13), and still demonstrates
nothing, because nothing here has been run. PARTIAL remains the
ceiling. The disagreement is narrow and it is about supply, not about
significance.

--------------------------------------------------------------------------
## 2. The trigger
--------------------------------------------------------------------------

The trigger's only job is to decide WHICH PAIRS the sameness test sees.
It decides nothing else, and everything it gets wrong the test refuses.

SCHEDULE. At EPISODE COMMIT, for each gatherable node f OBSERVED in this
episode's bound tokens, run one gather from f. This is an event
condition, not a threshold, and it is the same shape as abstraction's
own co-activation trigger (event-driven, no scans, no timers).

ENUMERATION. S(f) = the concepts holding an edge to f, read from the
type's postings in 3.4's per-type structure.

THE ACCESS PATH, STATED (review 3's 1.5(ii), still owed). 3.4 posts only
ACTIVE edges (E3: active iff w_e >= 1/2), so the enumeration sees active
edges only, and a concept that has never won a commit is visible only if
its birth provenance pi_f is at or above 1/2. AMENDMENT R-R asks whether
reification should get a non-active access path. Note that under round 5
this matters less: the pairs it would hide are pairs that compete, and
competing pairs are abstraction's trigger's business anyway (REBUTTAL
R5-3).

THE PREFILTER, OPTIONAL AND DERIVED. Where f's owner-side edges carry a
presence Beta, S(f) may be restricted to holders with crit_(C,f) > q_f
-- a sign test between two self-measured posterior means, no constant.
It is a COST device, not a correctness device: R-P's background
placement performs the same exclusion inside the verdict for free
(Section 3), and review 3's 1.5(i) is accepted -- the sign test's
selectivity is small and is anti-correlated with where it is needed.
Where f's edges carry no presence tally (transform nodes, REBUTTAL I),
the prefilter is skipped and the cost is paid. AMENDMENT R-G governs the
reading of the tex's "probability ~1" that this filter implements.

THE REFUSAL MEMO (retained from round 4, and review 4 accepted it as a
genuine cost repair). A pair is re-tested only when its own evidence
changed. Under round 5 this is not a new mechanism: abstraction draft
3.1 already retains "per-pair state (cached score decomposition,
hysteresis scale, fresh-evidence bookkeeping) ... updated incrementally
from new records only". The memo is that same per-pair state, set dirty
by the episode's own sculpting. Review 1.11 is right that it needs a
reverse index from (member, node) to pairs; under round 5 the pairs are
ordinary sameness-test pairs, so the state is abstraction's, not a new
structure of reification's -- but the INDEX is new and is priced in
Section 10.

WHAT IS NOT CLAIMED. The schedule is incomplete for a node that stops
occurring; it is never re-gathered. Benign, because the trigger carries
no decision.

--------------------------------------------------------------------------
## 3. The verdict: abstraction's, with a NESTED background placement
--------------------------------------------------------------------------

Reification has no verdict. A nominated pair enters 2.1-2.3's three-way
test (or 5.3's four-hypothesis argmax when one member is a parent), on
2.2's evidence basis -- feature presences, feature values, context
relationships, and transform outcomes -- with 2.3's node price
log(1/p_new) shifted by valence per rulings #3/#6, and 2.3's per-
boundary dead zones.

ONE AMENDMENT IS REQUESTED, AND ITS CONSTRUCTION MATTERS.

AMENDMENT R-P. Every per-channel placement decision gains a BACKGROUND
option: the world's own base rate already explains this channel, and no
concept-specific law is posited at all. Round 4 asked for this as a
third branch alongside pool and separate, with a log 3 uniform prior
replacing log 2. Review 1.1's analysis of L-c's baseline shows why that
form is wrong, and the same error is in it: a hypothesis whose placement
set is bigger collects a free credit against a hypothesis whose set is
smaller, independent of the evidence. Round 4's own gain formula gave
every candidate +log 2 = 0.693 nats of that credit (its place_flat had
two placements and its place_reif had three), which is where its
starved-loser number of 0.693 per node came from. The correct
construction is NESTED, because "the world explains this channel" is a
statement about the channel that is prior to and independent of the
structural question:

  For each channel c, first place it as WORLD-EXPLAINED or
  CONCEPT-EXPLAINED, uniform (1/2, 1/2). Then, within
  CONCEPT-EXPLAINED, the structural placement is whatever the
  hypothesis offers: one option under H_sep (separate), two under
  H_part (pooled at the parent, separate at the children), uniform.

  ml_bg(c)   = the channel's marginal under the background node's own
               law: q_f for presence, E1's G0_f base measure for value.
  S_sep(c)   = logsumexp( ml_bg(c), ml_sep(c) ) - log 2
  S_part(c)  = logsumexp( ml_bg(c),
                          logsumexp(ml_pool(c), ml_sep(c)) - log 2
                        ) - log 2
  S_pool(c)  = logsumexp( ml_bg(c), ml_pool(c) ) - log 2

and the hypothesis scores are 2.3's, summed over channels and priced by
node count exactly as before.

THREE PROPERTIES, ALL CHECKED, AND THEY ARE WHY THIS FORM AND NOT THE
OTHER:

  (a) R-P COSTS NOTHING WHERE IT DOES NOT APPLY. On a channel the world
      cannot explain, ml_bg is negligible and S_part(c) - S_sep(c)
      reduces EXACTLY to abstraction's existing per-channel gain,
      logsumexp(ml_pool, ml_sep) - log 2 - ml_sep. Every number in
      abstraction draft 2.3 stands unchanged: the +2.5 raw / +1.81 net
      saving on a shared close-valued channel at founding grain, the
      (1/2)*log n growth, the two-shared-channels-at-age-0 statement.
      Round 4's version cost 0.405 nats per channel everywhere and
      changed every designed number; this version changes none of them.
      That is a materially cheaper amendment than the one round 4 asked
      for, and the author should weigh R-P in this form.
  (b) A ZERO-ADVANTAGE CHANNEL CONTRIBUTES EXACTLY ZERO. If pooling
      neither helps nor hurts (ml_pool = ml_sep), S_part(c) = S_sep(c)
      identically. Round 4's form gave +0.288 nats in that case, so a
      candidate with enough mutually irrelevant channels formed on the
      accumulated leak alone. That defect is gone.
  (c) A UNIVERSAL CHANNEL IS NEUTRAL, NOT A GAIN AND NOT A COST. As
      q_f -> 1 with no absences, ml_bg dominates both branches and
      S_part(c) - S_sep(c) -> 0. Worked at k = 2 members with 10
      observations each on an all-present channel: q = 0.99 gives
      +0.014 nats, q = 0.999 gives +0.005. THIS IS THE WHOLE POINT OF
      THE AMENDMENT and it is what a gather needs: a gather from a
      near-universal node returns everything, and the verdict must not
      pay those pairs for sharing what everyone has. Without R-P,
      ml_sep on a universal channel is strictly worse than ml_pool
      (each concept pays separately to learn what the world already
      knows), so H_part collects a real gain from universality --
      and 7.1 never devolves a channel on the grounds that it has
      BECOME universal.

WHAT R-P DERIVES, AND IT IS WORLD-MEASURED. For an all-presence channel
over N pooled observations, pooling beats the background exactly when
N*log(1/q_f) > log(N+1), i.e. the background wins whenever

  q_f > exp( -log(N+1) / N ).

At N = 30 the ceiling is q ~ 0.8918; at N = 120, q ~ 0.9608. A
self-tightening boundary with no constant in it: a common channel can
eventually be worth a shared law, but only once the members have
out-predicted the world's own rate.

ARITHMETIC, ON THE THEORY'S OWN CONJUGATE FORMS. Per-channel gain
S_part(c) - S_sep(c) for k = 2 members holding an all-presence channel
on n observations each, background negligible:

  k=2,  n=10   ->  +1.22 nats        k=3,  n=10   ->  +3.09
  k=4,  n=10   ->  +5.19             k=8,  n=10   ->  +14.10
  k=2,  n=60   ->  +2.76             k=2,  n=100  ->  +3.25

(The k > 2 rows are for the many-member case that arises through
repeated ADOPTION, not through a k-ary test; see Section 5.) Against an
illustrative price of ~3.0 nats: TWO PRESENCE CHANNELS OR ONE
CLOSE-VALUED CHANNEL PLUS ONE PRESENCE CHANNEL clears at k = 2, n = 10;
one presence channel alone does not, at any n below a few hundred. The
HONEST QUALIFICATION from round 3 stands: only the SHAPE of that
statement is derived; its LOCATION is set entirely by p_new, which
ruling #12 leaves open.

HOW A BAD CHANNEL IS PRICED. If two members' laws on a channel disagree,
logsumexp(ml_pool, ml_sep) collapses toward ml_sep and the channel costs
at most the log 2 placement tax -- worked on a three-member pooled case
(A: 20 presences, B: 20, C: 2 presences 20 absences, q = 0.05), all-pool
scores exactly -0.693 against separate. Round 4 built a bespoke "shatter
floor" to get this property; it is abstraction's placement marginal's
own behaviour and needs no device.

REBUTTAL R5-3 (against review 1.2a's arithmetic and 2.3's conclusion,
partial; the criticism of eta_G is accepted in full). The review closes
its case on the commit-routing route with: the gain converges to 0.6931
per node while eta_G decays like 1/n^2, so the route fires. Two things.

FIRST, THE NUMBER. 0.6931 is log 3 - log(3/2), and it is an artifact of
round 4's mismatched placement priors, not a property of the evidence.
On the like-for-like construction above, the starved-loser candidate
(winner at n observations, loser frozen at its founding one-datum state)
scores per channel:

  n = 10   ->  +0.348      n = 1000   ->  +0.405
  n = 100  ->  +0.399      n -> inf   ->  +0.4055 = log(3/2)

So the route's real gain is 0.405 per channel, not 0.693, and eight
shared channels rather than five are needed to clear a 3-nat price. That
is a smaller number but it is still positive, and I do not claim it
closes the route.

SECOND, AND THIS IS THE SUBSTANTIVE HALF: THE ROUTE IS NOT
REIFICATION'S. The commit-routing deadlock pair is by construction a
pair that COMPETES -- the loser is the runner-up that keeps losing the
match argmax. Under abstraction draft 3.1 that pair co-activates on
every one of those instances and is submitted to the three-way test by
abstraction's own trigger, with or without a gather. Whatever the test
does with a one-datum child is therefore a property of the SHARED
verdict, owed to the abstraction draft (and to DECISION 16's question
about evidence maturity), not a formation route this proposal opens.
Round 4 claimed a mitigation it did not have; round 5 claims no
mitigation and claims no responsibility either. What round 5 does keep
is the part review 2.3 said round 4 undersold: once a parent forms over
such a pair, the winner's channel lives at the parent and the starved
loser INHERITS it, which is an evidence-sharing state of exactly the
species final-report 3.1(b) names as a candidate repair. That is
reached through abstraction's trigger, so it is not a claim for
reification either. I record it because it is true and useful.

THE SAMPLING-FRAME CONFOUND, CONCEDED AND UNREPAIRED, CARRIED FORWARD.
q_f is sculpted on every bound token; a concept's own tallies accrue on
tokens that WON the match to it, and a token missing f is systematically
less likely to be routed there. So members' presence counts are biased
upward relative to the world's, and the bias favours CONCEPT-EXPLAINED
over WORLD-EXPLAINED -- it biases toward forming. Exactly zero for a
node never absent anywhere. No repair that does not require counting
absences on tokens the concept did not win. Section 13 item 9.

--------------------------------------------------------------------------
## 4. What a gather submits
--------------------------------------------------------------------------

Round 4 built a Galois closure over an unexplained diagnostic table and
walked it greedily, and review 3's REBUTTAL-K exchange established that
the walk's rivalry is approximately a maximum-area criterion, which is a
known-poor selection rule. THE CHAIN, THE CLOSURE AND D* ARE DELETED.

WHAT A GATHER SUBMITS: the PAIRS of S(f) that 3.1 admits, each to the
verdict 3.1 assigns it. Nothing more. This is the smallest possible
extension of ruling #9's gather -- spreading activation returns the
holders, and the holders are compared pairwise by the machinery that
already compares pairs.

WHERE THE GROUPING SHAPE COMES FROM, since no lattice search chooses it:
from the SEQUENCE of pairwise verdicts, exactly as it does for
co-activation. Two roots that pool found a parent (2.3's H_part); a
third root meeting that parent is ADOPTED or not by 5.3's argmax; a
subset of one parent's children that share further structure founds an
intermediate (3.1's sibling case, funded per DECISION 17 out of strictly
finer structure). Section 11 works it. This is how abstraction's own
hierarchy is built and there is no reason for reification to build it
differently -- indeed round 4's private ladder repair (L-c) was
necessary only because round 4 was building it differently.

THE PRICE OF PAIRWISE NOMINATION, STATED. |S(f)| choose 2 admissible
pairs is O(s^2) sameness tests per gather in the worst case, against
round 4's O(s^2 * d) enumeration plus O(s) verdicts. It is more tests
and cheaper per test, and it is memo-suppressed. It collapses in
practice: once any parent forms over members of S(f), the remaining
members meet it as ROOT-PARENT pairs, which is one adoption test each,
O(s). Section 10.

AMENDMENT R-K, MUCH REDUCED. Ruling #9 licenses reification as
"spreading activation used as a GATHER from a known shared node".
Spreading activation gives S(f). Submitting the ADMISSIBLE PAIRS of
S(f) to the sameness test is slightly more than that and the author
should ratify it -- but it is no longer a structural computation over a
diagnostic table, and if the author refuses even this, the fallback is
to submit only the pair of S(f) with the strongest edges at f, which
costs coverage and nothing else.

--------------------------------------------------------------------------
## 5. Admissibility and outcomes: 3.1 and 5.3, with one branch refused
--------------------------------------------------------------------------

ADMISSIBILITY IS 3.1's, VERBATIM, WITH NO ADDITIONS. Ancestor pairs
excluded (double-counted evidence); sibling pairs admitted on the
restricted basis, an H_part win founding an INTERMEDIATE; cross-parented
pairs run sep/pool only and a would-be H_part win is logged as pressure
(DECISION 18, AMENDMENT R-F); root-root admitted; root-parent admitted
into 5.3's four-hypothesis argmax, in which ADOPTION DOMINATES H_part by
the node price. Round 4's L-a, L-b and L-c were re-derivations of these
four cases and they are deleted along with the "try L-c first" rule --
5.3's dominance argument already orders them.

ONE BRANCH IS REFUSED, AND IT IS A DESIGN CHOICE WITH AN ARGUMENT.

AMENDMENT R-T (NEW). A GATHER-NOMINATED pair may not win H_pool (true
merge). Its argmax is over {S_sep, S_part} at root-root and sibling
grain, and over {S_sep, S_adopt, S_part} at root-parent grain. A
co-activated pair keeps all branches.

The argument: a merge asserts that two concepts are ONE -- that tokens
routed to either are tokens of the same thing. The evidence that
licenses that assertion is competition: these two were rival
explanations of the SAME instance and neither won decisively. A gather
supplies no such evidence; it says only that two concepts share a node.
Grouping on shared structure and asserting identity are different
claims, and only the first follows from a gather. The practical stake is
the campaign's cleanest measured result -- zero false merges -- which
round 4 preserved by accident (its hypothesis space had no H_pool) and
round 5 would forfeit by importing 5.3 whole. What refusing S_pool
costs is small and self-repairing: a gather-nominated pair that ought to
merge instead rests at H_part, and abstraction draft Section 6's
dissolution completes the merge later at ordinary evidence prices --
which is exactly DECISION 11's stated reason for preferring the
reversible edit at a near-tie. If the author would rather have one
uniform argmax, the cost is stated and the choice is theirs.

--------------------------------------------------------------------------
## 6. The action
--------------------------------------------------------------------------

7.1's HOIST, VERBATIM, AND NOTHING ELSE. On an H_part win the parent
takes the pooled posterior, the children's copies retire, and overrides
are founded BY REPLAY -- 7.1's prequential leave-one-out replay against
the pooled posterior, per 4.4, so every override is earned on the
member's own records at founding and ruling #5 is satisfied by
construction. On an S_adopt win, 5.3's adoption operation, verbatim.
Inheritance links are exempt from sculpting (the tex's rule). 4.1's
index scalars and the 7.3 re-accounting discipline apply as designed.

Round 4's step 4 -- refounding the parent's law over the inheritors
after the override births resolve -- is WITHDRAWN. Review 1.3 is right
that it is not 7.1 and that having it would falsify the claim that both
generators execute the same action.

OPEN ITEM O-1, HANDED BACK RATHER THAN ANSWERED. Review 1.3's underlying
observation is a real question about 7.1 itself: the replay that decides
who overrides runs against a posterior pooled over all members, and the
law the inheritors then read still contains the overriders' records. For
a PAIR the exposure is small (one overrider means one child, and 5.3's
dissolution/eviction pair owns the aftermath), which is why round 5 does
not need a fixed point where round 4 did. But the question belongs in
the abstraction draft's open list, phrased as: should 7.1 refound the
parent's law after override births, and if so is the resulting partition
a unique fixed point? It is not this proposal's to decide, and inventing
step 4 to answer it was the round-4 error.

THE BLAST RADIUS. The action moves edges, so member match scores change.
Bounded by construction: a member whose law would materially change is
exactly the member whose replay clears +eta_c, and it keeps its law. The
perturbation on a hoisted channel is therefore within eta_c. Review 1.12
verified this bound and it is unchanged.

--------------------------------------------------------------------------
## 7. Hysteresis, reversal, and the discipline this design does NOT have
--------------------------------------------------------------------------

BEFORE FORMATION: 2.3's per-boundary dead zones, eta = 7.2's running
mean absolute per-encounter increment of that boundary's own score
difference, kept per pair and per boundary. Verbatim, unmodified, and
identical to what a co-activated pair gets. Round 2's eta_e and round
4's eta_G are both dead; review 1.2 was right that inventing a
hysteresis statistic for this trigger was both unnecessary and wrong.

AT FORMATION: eta_c, inside 7.1's replay, decides every override.
Review 1.8's observation that eta_c has no measurement basis at the
instant a newly created parent channel first consults it is correct, is
inherited from 7.1, and is added to the abstraction draft's open list
(OPEN ITEM O-2). Round 5 depends on it exactly as much as abstraction
does, no more.

AFTER FORMATION: 7.1's hoist/devolve, 7.2's eta and the fresh-evidence
rule, 5.3's eviction, and Section 6's dissolution, all verbatim.
AMENDMENT R-E's substantive content survives only as a note: a parent
that loses all its channels dissolves by the Section 6 parent rule, and
the measured dissolution over-fire is inherited and unmitigated.

WHAT THIS DESIGN DOES NOT HAVE, STATED PLAINLY. Review 1.2d's real
charge -- multiple comparisons, unboundedly many chances to say yes --
is NOT answered by any of the above, because per-pair hysteresis is a
per-pair device. A gather submits more pairs than competition does; that
is its entire purpose and it is also its entire risk. I have no
threshold-free device that bounds the number of offers, and I am not
going to invent another one: the two I invented (eta_e, eta_G) were both
wrong, and the campaign has already identified where this discipline
belongs -- the certification layer that final-report 3.3 and author
queue item 10 name as missing. The honest statement is that reification
INCREASES the load on a layer the design does not yet have, and that
this is a reason to build that layer before commissioning this trigger,
not a reason to bolt a guard onto the trigger.

--------------------------------------------------------------------------
## 8. Three defects in the sources, and one spun-out proposal
--------------------------------------------------------------------------

These were round 4's load-bearing supply questions. Under round 5 they
govern P4 only, which is no longer the primary supply -- but they are
defects in the sources whether or not this proposal lives, and reviews 3
and 4 both verified them independently as such.

DEFECT 1: 8.4 MINTS A PRIVATE PART TYPE PER FIRING. 8.4's firing clause
acquires a part-concept with no match-or-acquire step and no reuse rule,
so two concepts that grow structurally identical part bundles get two
types. It is also a ruling violation independently of this proposal:
ruling #12 rules out "any novelty decision made outside the comparison
that decides matching", and 8.4 acquires a Concept on a wealth criterion
with no comparison against the part-concepts the bundle might BE.
(Review 3's qualification recorded: this satisfies #12's spirit rather
than its letter, since the comparison is not the one that decides token
matching.) AMENDMENT R-L.

DEFECT 2: E1'S LAZY DIFFERENCING DEFLATES EVERY LATE-MINTED TYPE. E1
derives b_f = T - a_f against one global counter running since cold
start, so a type minted at time T_0 is charged an absence for every
token observed before it existed, its q sits near zero permanently, and
R-P's background placement is neutralised on exactly the species that
carries the newest vocabulary. AMENDMENT R-O: store a per-node birth
stamp and derive b_f = (T - T_0) - a_f. One scalar per background node,
needed for E1's own correctness.

DEFECT 3: THE C -> P EDGE IS UNTYPED, AND MAY NOT EXIST. 8.4 gives C "a
single ValueEdge C -> P", but E1's value base measure is defined from an
extractor's calibrated range and noise floor, and a part-concept is not
an extractor. AMENDMENT R-M now offers THREE readings, the third from
review 1.6: (1) a pure PresenceEdge; (2) a valued channel carrying the
part's pose/scale, which needs a base measure the spec does not define;
(3) per rulings #2 and #11, part-of is a RELATION whose presence lives
at the context tier and whose concept side carries no tally at all, in
which case P4 shares F1's fate and R-L is moot. Reading 3 is the one the
two author-tier rulings support against a tier-3 spec line, and the
author should say which governs.

### 8.5 P3, SPUN OUT: a context-tier gather (a separate finding)

Review 1.5 is right that P3 does not belong in this document's supply
list. The owner of a context-to-relationship aggregation edge is a
CONTEXT; a gather from a shared Relationship node returns CONTEXTS; the
hoist would found a parent CONTEXT; and the product is a SITUATION-KIND,
which deepens the context hierarchy and not the concept hierarchy.
Nothing in P3 brings "creature" closer and nothing in P3 touches the tex
TODO.

It is nonetheless a real finding, and a cleaner one on its own terms:
abstraction draft 10.3 states that at the context tier "No GATHER is
commissioned" and that DECISION 19's stall applies unchanged one tier
up. So the same reach argument, made about situation-kinds, addresses a
separately documented gap with the same machinery (10.2's context-tier
three-way test, 10.7's tier-specific hoist). It should be proposed as
that, separately, and I am not carrying it here.

ITS PRECONDITION IS UNDER PRESSURE FROM THE RULING IT DEPENDS ON.
AMENDMENT R-J asks whether Relationship nodes are individuated per
Context or by (relation type, argument concepts) and shared. Review 1.5
is right that these are not symmetric options: ruling #11 places the
value law ON the Relationship node and justifies mandatory value
matching by "cat near dog vs cat far away from dog are different
situations with different predictions", which a shared node would
collapse into one wide law. The ruling leans PER-CONTEXT, which would
leave the context tier with no shared node and no gather. R-J now says
so.

--------------------------------------------------------------------------
## 9. Do "red", "above", "fast" fall out? No. STILL WITHDRAWN.
--------------------------------------------------------------------------

Round 2 claimed a partial answer by gathering from "a red-hue interval"
and "a high-speed transform participation". The claim was withdrawn in
round 3 and stays withdrawn. Round 4 said the withdrawal held "twice
over", the second time because (S4) forbade acting on a valued channel;
that leg RETIRES with (S4), and the first leg is sufficient on its own:

  - E1 endows one background node PER FEATURE TYPE. The graph's node is
    HUE; redness is a region of that channel's Normal-Gamma value law.
    Ruling #4 (values are continuous only) and ruling #7 (categorical
    features and Dirichlet edges are dropped ALTOGETHER, not recast)
    forbid minting a node for a value interval. There is nothing for
    spreading activation to gather FROM.
  - "High-speed transform participation" is a delta MAGNITUDE on a
    transform that movers and standers alike hold.
  - Worked correctly, a gather from HUE asks which concepts HAVE a hue.
    It produces COLORED, not RED. Location-transform participation
    produces MOVES, not FAST. A "near" relationship channel produces
    RELATED-TO-SOMETHING, not ABOVE.

All three TODO items are VALUE distinctions and all three would need a
NODE that does not exist. THE TEX'S TODO IS NOT ANSWERED HERE.

ONE THING CHANGES, AND IT IS WORTH THE AUTHOR'S ATTENTION. Round 5's
verdict READS values, so the gap is now precisely locatable: what is
missing is a VOCABULARY-GROWTH EVENT that mints a node for a REGION of a
continuous value law without minting a categorical law (ruling #7), and
supplies it with a base measure so it can be scored like any other
channel. The theory has exactly one vocabulary-growth event today --
8.4's part-concept minting -- and it grows the vocabulary by BUNDLING
channels, not by partitioning one channel's range. The natural candidate
remains a three-way test whose H_pool wins on ONE channel across
otherwise-unlike concepts, and per review 2.2 it belongs in the
abstraction draft's open list. I am handing it back, again.

WHAT SURVIVES OF R-D. A winning candidate whose pooled set is a single
channel founds a one-channel parent. Under 7.1's hoist that parent is
not vacuous -- it holds the channel, its children read it, and it is the
coarser match candidate -- so the design's default is a PARENT, and R-D
reduces to what the tex means by "transforms can be abstracted to
concepts ... such as 'fast'". Ruling #12's scope question rides on it:
is a structure-level acquisition made outside the token-matching
comparison forbidden by #12's letter, and if so how does the tex's own
Reification bullet survive it?

--------------------------------------------------------------------------
## 10. Cost
--------------------------------------------------------------------------

Let N_c be the live concept count, d the mean edge degree, s = |S(f)|,
and r the mean retained-record count per member per channel.

  SCHEDULE     O(number of gatherable types observed this episode)
               gathers per episode, node-driven. 3.4's staleness
               discipline is split, with the background half held as a
               frozen per-type snapshot corrected at query time, so a
               moving q_f does not touch every edge.
  ENUMERATION  O(s) over the type's postings, with the optional sign
               test per entry. s is bounded by N_c and NOT by rarity
               (review 3's 1.5(i), accepted and not re-litigated).
  TESTS        worst case O(s^2) admissible pairs, each an ordinary
               sameness test at abstraction's own cost: O(channels *
               records) for the marginals, plus 7.1's replay on a win.
               COLLAPSES to O(s) once any parent exists over members of
               S(f), because the rest arrive as root-parent adoptions.
  MEMO         the per-pair state is abstraction's (3.1 already keeps
               it). NEW and priced here: a reverse index from (concept,
               node) to the pairs containing it, so the episode's
               sculpting can set dirty bits. Review 1.11 is right that
               round 4 priced this at zero; it is O(pairs) storage and
               O(d) per sculpt.

C-0, ROUND 4'S NAMED REGRESSION, IS RETIRED. Round 4 made its verdict as
expensive as abstraction's three-way test AND kept an unsound screen to
mitigate it. Round 5's verdict IS abstraction's three-way test, so there
is nothing extra to mitigate and no screen. What replaces it is a
different and more honest cost: MORE TESTS. Reification's cost is
exactly "how many additional sameness tests does the gather commission",
which is measurable, is the same currency abstraction is already priced
in, and is the quantity the missing certification layer would have to
bound (Section 7).

C-1. The scary factor is s^2 with s concept-count-bounded and no rarity
bound. The adoption collapse is the mitigation and it is structural
rather than assumed: the second test on a node that has already founded
a parent is a root-parent test, not a root-root one.

C-2. Capping s bounds the gather but makes the outcome depend on which
holders were returned. Recommend uncapped with the cost measured.

--------------------------------------------------------------------------
## 11. Worked cases
--------------------------------------------------------------------------

THE THREE-LEVEL CASE (Dogs / Cats / Horses), WITH THE ARITHMETIC REVIEW
1.7 ASKED FOR. Take abstraction draft 3.2's setting, with fur standing
for a shared channel.

  STEP 1. Dogs and Cats are roots holding fur; the gather from fur
  returns both; 3.1 admits the root-root pair; the three-way test runs
  on ALL their channels. FUR ALONE DOES NOT PAY FOR THE PARENT: one
  all-presence channel at k = 2, n = 10 is +1.22 nats against an
  illustrative ~3.0-nat price, and even at n = 100 it is +3.25, i.e.
  marginal. The parent forms when the pair ALSO pools close-valued
  channels (2.3's +1.81 net each at founding grain) or further presence
  channels: about two shared close-valued channels, or one plus two
  presence channels, at age 0. Round 4 wrote "level 2 achieved and the
  gain is realised" with no number, and the review was right to call
  that the document's most fragile step. On a win, 7.1 hoists the pooled
  channels to MAMMALS and Dogs and Cats keep only what they overrode.
  Note the location caveat: p_new sets the price and ruling #12 leaves
  it open.

  STEP 2. Horses arrives as a root holding fur. The gather from fur now
  returns MAMMALS (which holds it) and Horses. That is a ROOT-PARENT
  pair, so 3.1 sends it to 5.3's argmax, where S_adopt = S_part + price
  dominates: HORSES IS ADOPTED AS A THIRD CHILD. Its records are scored
  against MAMMALS' WHOLE effective structure -- 5.3's ML_part over all
  channels, including 7.1's hair account, where a non-holder's records
  on a pooled channel are ABSENCE observations that score against the
  pooled posterior AND COST. Round 4's intersection-only N deleted that
  term, which is review 1.1's central complaint; importing 5.3 restores
  it. The incremental saving is the right object and the right size:
  with nine children at n = 10 and an adoptee at n = 10, +2.294 nats
  incremental, +1.697 as the verdict scores it -- against round 4's
  +18.958.

  STEP 3. Each further mammal kind repeats step 2. After ten kinds
  there is one MAMMALS with ten children, not a ten-deep spine, and no
  private rule was needed to get there.

  STEP 4. A finer level is 3.1's sibling case: Dogs and Wolves, both
  children of MAMMALS, sharing further structure MAMMALS does not hold,
  found CANIDS as an intermediate, funded out of strictly finer
  structure per DECISION 17.

"CREATURE" OVER STRIDERS AND DOMES -- THE FLAGSHIP CASE, AND REBUTTAL
R5-2 (against review 2.1). The campaign's trigger-gap analysis says this
is a SHARED-STRUCTURE grouping: they all move, they share transform
families, they share relation participation. Review 2.1 concluded that
round 4's scope excluded all three "in principle" and that "no design
change can repair it because it is a fact about which tallies the theory
keeps". The second clause is what I dispute, and the dispute is
checkable against 2.2.

  THEY ALL MOVE / SHARED TRANSFORM FAMILIES. The tally the theory lacks
  is a PRESENCE tally for a transform TYPE (REBUTTAL I, verified four
  times). The tally the theory HAS is the transform's outcome
  statistics, which 2.2 names as a channel of the sameness comparison
  ("a transform type's outcome statistics under a given context key").
  Round 4 could not use it because its verdict read presence only.
  Round 5's verdict reads it directly. So the requirement is not new
  graph state; it is that a transform-type NODE exist to gather from,
  which is R-I's individuation question -- ruling #9 says yes, spec 5.2
  row 3 says no, and the source hierarchy resolves it toward the ruling.
  WORKED: a gather from the location-transform node returns striders,
  domes and standers. The pair (strider, dome) pools its motion outcome
  channels; the pair (strider, stander) does not, because a stander's
  deltas sit at ~0 and the pooled marginal collapses toward ml_sep,
  costing the log 2 placement tax on exactly the channel that was
  supposed to unite them. THIS IS THE SEPARATION ROUND 4 COULD NOT MAKE:
  on presence evidence a stander HOLDS the location transform (with
  delta ~ 0) and is indistinguishable from a mover.
  SHARED RELATION PARTICIPATION, CONCEPT SIDE. Still out (F1, ruling
  #11). Unchanged and conceded.
  SHARED FEATURE STRUCTURE. In, today, via P1.

So the honest entry is: REACH -- addresses the stall, five rounds
running, unbroken. SHAPE -- comes from 3.1 and 5.3 and needs no private
machinery. SUBSTRATE -- reachable, conditional on R-I's individuation
question and on R-P, not on new state. What I do NOT claim is that the
grouping the test returns on any particular world is the one a human
would name; that is a question for a probe world, and nothing here has
been run.

THREETIER: ROUND 5 WOULD FORM SOMETHING, WHERE ROUND 4 FORMED NOTHING.
This is a change of prediction and it should be stated as one, not
buried. Round 4 formed nothing on threetier because all seven feature
channels are emitted on every token (so the presence question is
answered by the background) and because valued channels were out of
scope. Round 5's verdict reads values, and R-P's background placement
scores a VALUE against the world's base measure (E1's G0_f, uniform over
the extractor range) rather than against 1. The gym's docstring says
shape and speed are exact constants WITHIN a super-kind -- so a gather
from SHAPE returns every kind, the pairs within a super-kind pool their
shape and speed channels sharply, and the pairs across super-kinds do
not. THE PREDICTION IS THAT THE SUPER-KIND LEVEL FORMS. Three
qualifications, all of which matter:
  (a) Nothing has been run. This is arithmetic on the conjugate forms
      and the gym's stated generative structure, not a result.
  (b) It is the same level abstraction's confusion trigger might reach
      anyway on that world, since same-super-kind pairs are also the
      pairs that confuse. Threetier therefore tests the VERDICT and the
      background placement, not the REACH. A world that tests the reach
      needs kinds that share structure and never confuse.
  (c) K7's measured headline is that kind recovery through the built
      hierarchy lost to appearance clustering 14 of 14. A mechanism that
      groups on shared feature values is doing something closely related
      to appearance clustering, and the fact that it would produce a
      hierarchy on that world is not evidence that the hierarchy is the
      right one. 2.2's inclusion of transform outcomes in the evidence
      basis is the theory's answer to that objection ("predict the
      same", condition 2 of the vision), and it is untested.

THE PROBE WORLD, CARRIED FORWARD WITH ROUND 4'S CORRECTED TABLE. A world
that tests the REACH needs kinds that share structure without ever
confusing, plus an inert class that shares none. For a shared
all-presence channel at k = 12, n = 10, the gain against the background
falls off with how common the node is:

  q = 0.50  ->  +23.29 nats per channel
  q = 0.79  ->  +22.32
  q = 0.90  ->   +7.16
  q = 0.96  ->   +0.44   (the derived ceiling)
  q = 0.99  ->   +0.01   (neutral, per R-P property (c))

So the probe world's distinguishing channels must be genuinely uncommon,
q well below 0.79, for one shared channel to carry a formation on its
own.

--------------------------------------------------------------------------
## 12. Interrogating the frame: is "two generators, one hierarchy" right?
--------------------------------------------------------------------------

The task says this frame is to be interrogated, not presumed. After four
reviews the interrogation has an answer, and it is NOT the frame as
posed.

THE ANSWER: ONE GENERATOR, TWO TRIGGERS. There is one hierarchy, one
parent form (a Concept with children, ruling #5), one inheritance
semantics, one evidence basis, ONE VERDICT (2.1-2.3 plus 5.3), ONE
ACTION (7.1's hoist with immediate override replay), one structural
currency (log(1/p_new) per node), and one hysteresis construction (7.2).
What differs is only WHICH PAIRS GET TESTED: competition proposes pairs
that confuse; a gather proposes pairs that share a node. Neither reach
contains the other, and the measured trigger-gap finding is exactly that
the first excludes perceptually distinct kinds.

Round 4 defended a second verdict on a SUBSTRATE argument -- abstraction
adjudicates valued channels, reification adjudicates pure-presence ones,
so the two are deciding about disjoint sets of channels. Review 1.1
destroyed the substrate line by showing that adoption cannot be priced
without all-channel scoring, and review 2.1 showed that the same line
excluded the flagship case. Both findings say the same thing from
opposite ends: THE SUBSTRATE SPLIT WAS THE ERROR. Round 5 deletes it.

REBUTTAL R5-1 (against the closing move of review 1.1, and against
round-2 review 1.8, which review 4 correctly says no round has met head
on). Review 1.1 ends: the repair "reintroduces valued channels into the
verdict, which breaks (S4), which is the load-bearing scope decision of
the entire round" -- with the implication that round-2's 1.8 objection
then returns. It does not, and the reason is structural rather than
rhetorical.

Round-2 1.8's objection, stated at its strongest, was: "the two
generators are not reading disjoint material; they are making THE SAME
DECISION on the same channels, one of them on strictly less evidence,
and THE WEAKER ONE ACTS FIRST AND MOVES THE STRUCTURE." Every clause of
that objection presupposes TWO VERDICTS. After round 5 there is one.
There is no weaker verdict, because a gather-nominated pair is scored on
presence AND value AND transform outcomes, by the same marginals, at the
same boundaries, with the same dead zones, as a co-activated pair. The
objection is not answered; it is DISSOLVED, and the thing that dissolves
it is precisely the change review 1.1 forces. That is why I take 1.1's
repair as far as it goes rather than stopping at the scope boundary: the
scope boundary was what kept 1.8 alive.

WHAT THE FRAME NOW COSTS, AND IT IS ONE THING. A gather can hand
abstraction pairs it would never otherwise see, and abstraction's test
will sometimes say yes to them. That is the mechanism, not a bug: the
commitment is that two concepts that share enough structure, and agree
about it, become siblings under a parent, whether or not any instance
ever made them compete. The disciplines are the ones abstraction already
has -- the node price, the placement marginal, the per-boundary dead
zones, the fresh-evidence rule, eviction, and dissolution -- plus R-T's
refusal of the merge branch (Section 5) and R-P's background placement,
which is what stops a gather from a near-universal node paying for
itself. The discipline it does NOT have is a bound on the number of
offers, and Section 7 says so without inventing one.

ALTERNATIVE CONSIDERED AND REJECTED: TWO HIERARCHIES. Let reification
build a shared-structure taxonomy separate from abstraction's. Rejected
on the tex's authority (one is-a hierarchy; ruling #5's "recognition
matches the most specific node the evidence supports" presumes one) and
because the two would immediately need a cross-hierarchy placement rule.

ALTERNATIVE CONSIDERED AND NOT REJECTED, BUT NOT NEEDED: a k-ary lift of
the three-way test, so a gather could submit the whole of S(f) at once.
It is the natural generalization (per-channel pool-vs-separate over k
members, with 7.1's replay producing the overrides), and round 4 needed
something like it. Round 5 does not: pairwise nomination plus 5.3's
adoption reaches the same many-child parents (Section 11 STEP 1-3)
without extending a designed test, and the k-ary version reintroduces
exactly the realized-partition question review 1.3 raised. Recorded here
so the author knows the option exists and that it was declined on
purpose.

--------------------------------------------------------------------------
## 13. What this does NOT touch
--------------------------------------------------------------------------

1. COMMIT-ROUTING FORMATION DEADLOCK (final-report 3.1; author queue 1).
   NOT FIXED, and per REBUTTAL R5-3 not this trigger's route at all: the
   deadlocked pair competes by construction, so abstraction's own
   trigger submits it with or without a gather. Round 4's claim that
   eta_G damps it is WITHDRAWN. What is true and worth recording is that
   an H_part win over such a pair creates an evidence-sharing state
   (the loser inherits the winner's channels), which is one of the two
   repairs final-report 3.1(b) names -- reached through abstraction's
   trigger, not this one.
2. CONTEXT ACQUISITION FLOOD (3.2; author queue 12). NOT FIXED. Every
   parent this trigger causes to form is still a new Concept, and under
   ruling #11 a new Concept enters contexts through fresh Relationship
   nodes -- the cold-start chain the flood was convicted as. Round 4's
   L-c re-accounting load disappears with L-c. If the author grants
   R-J's shared reading, Section 8.5's spun-out context-tier proposal
   would add context-tier nodes directly, which is a reason to decide
   R-J before that proposal, not after.
3. VERDICT ATTRITION AND DISSOLUTION OVER-FIRE (3.3; Q-4; author queue
   10). NOT TOUCHED, and reification is EXEMPT from attrition rather
   than surviving it: it has no pair monitor and no certification layer.
   Review 2.5 is right that the exemption cuts both ways, and round 5
   has fewer formation-side disciplines of its own than round 4 claimed
   to have -- deliberately, because the ones it claimed were wrong. See
   Section 7 for where this discipline belongs.
4. TRANSFER HANDOFF (3.4; author queue 11). NOT TOUCHED and not newly
   broken. REBUTTAL C stays verified across four reviews: (C,K) ->
   transform edges are pure PresenceEdges, 7.1 selects T* by smoothed
   criteriality and asserts T*'s own deltas, so an inherited
   participation edge returns the same predictive object as an own one.
   Under round 5 a parent CAN hold transform structure (P2 is in), so
   the question is live again rather than moot -- and REBUTTAL C is why
   it is not a new problem.
5. RECORD-ROUTE HIERARCHY THEATER (3.5). NOT ESCAPED. The action is
   destructive (it moves edges), so if the author adopts the narrowing
   that reversible-route FORMATION should require the same certificates
   as destructive edits, this trigger is inside that scope.
6. DECISION 16 (matured behavioral evidence). NOT ADDRESSED, and now
   more relevant than in round 4: round 5's verdict reads transform
   outcomes, so F13's question about whether matured behavioral evidence
   should be discounted applies to every gather-nominated pair exactly
   as it applies to a co-activated one.
7. THE K7 HEADLINE. UNADDRESSED; see Section 11's qualification (c).
8. 8.4'S SCHEDULING GATE. Its decision rule is threshold-free but its
   scheduling gate ("increments crossed the threshold this episode") is
   not, and under a threshold-free constraint it should be restated as
   an event condition. Independent of this proposal's fate.
9. THE SAMPLING-FRAME BIAS of Section 3: a concept's tallies accrue on
   tokens it WON, q_f on all bound tokens. Biases toward forming. No
   repair offered.
10. THE NUMBER OF OFFERS. Unbounded, unrepaired, and assigned rather
    than patched (Section 7).
11. Nothing here has been implemented, run, or measured. Every number is
    arithmetic on published constants and the theory's own conjugate
    forms, and where a review recomputed my numbers I have taken its
    values.

--------------------------------------------------------------------------
## 14. The author-decision list
--------------------------------------------------------------------------

THE TWO THAT DECIDE WHETHER THIS EXISTS

R-A  (SUBSTANTIVE TEX AMENDMENT, not clarifying.) The separation
     sentence. This request DELETES a sentence the author wrote
     deliberately, so CLAUDE.md's "never drop or alter a theoretical
     commitment on the strength of a downstream artifact" governs, and
     abstraction draft DECISION 19 (summary: commissioning a gather-side
     generator for abstraction crosses the tex's explicit mechanism
     separation and is a tex amendment for the author to make knowingly,
     not a free addition) is the same request, already on the author's
     table. Round 5 makes it in its strongest form: reification's edge-
     strength gather becomes a TRIGGER for the abstraction test, so the
     tex's "different mechanism" claim is narrowed to "different
     trigger". Proposed replacement, for the author to write, rewrite or
     reject:

       "Two things bring concepts together for comparison. Co-activation
       during matching proposes concepts that competed to explain the
       same input. Reification proposes concepts that share a node: the
       strength of the sculpted edges pointing at that node, weighed
       against how common the structure is in the world, gathers its
       holders. The two triggers reach different pairs -- a gather
       reaches concepts that never compete -- and both hand what they
       find to the same comparison, which weighs one parent concept
       against two separate ones on all the evidence, hoists the
       structure they share, and leaves each concept holding only what
       it overrides."

     Three notes for the author. (a) A gather-triggered comparison can
     end in ADOPTION -- an existing concept becoming a child of an
     existing parent -- which the tex's Reification bullet ("to create
     new parent concepts") does not describe; review 4's 1.9 was right
     that round 4 left this unmarked. (b) The hoisting bullet enumerates
     what a new level hoists as "the common contexts, feature groups,
     and transforms"; an edge to a reified part-concept is none of the
     three as written, so if P4 is ever supplied that list needs a
     fourth item. (c) NAMING: the tex uses "reification" for two things
     -- 8.4's within-concept bundling of correlated structure into a
     part-concept, and this cross-concept grouping. Round 5 makes the
     second a trigger for abstraction, so the author may prefer to keep
     the word for the first and name this one separately.

R-P  (SUBSTANTIVE, and the design's one machinery amendment.) Add a
     BACKGROUND placement to the per-channel placement decision of
     abstraction draft 2.2, NESTED as Section 3 constructs it: place
     each channel as world-explained or concept-explained under a
     uniform (1/2, 1/2) prior FIRST, then apply the structural placement
     inside the concept-explained branch. Round 4 asked for a flat
     three-way placement with a log 3 tax, which changes every number in
     2.3; THIS FORM CHANGES NONE OF THEM, because on a channel the world
     cannot explain it reduces identically to the existing construction.
     Why it is needed: without it, a gather from a near-universal node
     hands abstraction pairs whose shared structure is the world's, and
     H_part collects a real gain from universality; 7.1 also never
     devolves a channel on the grounds that it has BECOME universal.
     Affects abstraction's co-activated pairs too, which is a feature
     (it is the same defect there) and a decision (it is that document's
     algebra).

THE ONE THAT SETS THE SUBSTRATE

R-I  (RETAINED, DOWNGRADED FROM "COMMISSION NEW STATE".) Are transform
     nodes SHARED, as ruling #9 has it ("spreading activation from a
     shared node such as a transform"), or keyed per (C,K), as spec 5.2
     row 3 has it, which makes them unshareable? The ruling wins by the
     source hierarchy and the spec should be corrected, or the ruling
     narrowed. Round 4 additionally needed a per-(C, transform type)
     PRESENCE Beta, new graph state; round 5 does NOT, because the
     verdict reads 2.2's transform-outcome channel. If transform nodes
     are shared, "creature over striders and domes" is reachable
     (Section 11); if not, the flagship case falls back on P4.

THE ONES THAT GOVERN THE PART-CONCEPT SUPPLY (no longer primary)

R-L  (RETAINED) 8.4 must MATCH-OR-ACQUIRE: a hoisting bundle runs the
     ordinary reserved-mass comparison against existing part-concepts
     before acquiring a new one. As written it acquires unconditionally,
     which is a novelty decision outside the comparison that decides
     matching (ruling #12, in spirit if not in letter). Without it every
     part type has exactly one holder and P4 is empty.
R-M  (RETAINED, THREE READINGS) Type the C -> P edge that 8.4 leaves C
     holding: (1) a pure PresenceEdge; (2) a valued channel carrying the
     part's pose/scale, which needs a base measure E1 does not define
     for non-extractors; (3) per rulings #2 and #11, part-of is a
     RELATION whose presence lives at the context tier and whose concept
     side carries no tally, in which case P4 shares F1's fate and R-L is
     moot. Reading 3 is what the two author-tier rulings support against
     a tier-3 spec line (review 4's 1.6). Which governs?
R-O  (RETAINED; SPEC CORRECTION, no theory content) E1's lazy
     differencing should read b_f = (T - T_0) - a_f with T_0 the
     background node's own birth stamp. Needed for E1's correctness
     independently of this proposal.

THE ONES ABOUT WHAT THE TRIGGER MAY DO

R-K  (RETAINED, MUCH REDUCED) Ratify that a gather may submit the
     ADMISSIBLE PAIRS of S(f) to the sameness test, which is slightly
     more than ruling #9's gather (that yields S(f) alone). Refusing it
     leaves the fallback of submitting only the strongest pair.
R-T  (NEW) Refuse H_pool (true merge) to gather-nominated pairs, on the
     argument of Section 5 -- identity is a claim only competition
     evidences -- preserving the campaign's zero-false-merge result;
     dissolution can complete a merge later at ordinary prices. Or run
     one uniform argmax and accept the exposure.
R-G  (RETAINED, NOT FATAL EITHER WAY) Read the Reification bullet's
     "probability ~1" as presence probability ADJUDICATED against the
     node's world base rate, not as an absolute near 1. Under round 5
     this governs an optional cost prefilter only; R-P performs the
     exclusion inside the verdict either way.
R-R  (RETAINED) Should the enumeration go through 3.4's postings, which
     carry only ACTIVE edges (w_e >= 1/2), or should reification have a
     non-active access path over all edges of the type?
R-D  (A QUESTION) Does a winning single-channel candidate found a parent
     or acquire a one-channel Concept? The default under 7.1 is a
     parent; the tex's "transforms can be abstracted to concepts ...
     such as 'fast'" points the other way. Ruling #12's scope question
     rides on it (Section 9).

STANDING, UNCHANGED

R-B  Confirm or reject that the Reification subsection's two bullets are
     a PRODUCER-CONSUMER PIPELINE over two statistics at two loci (8.4's
     pair wealth manufactures vocabulary WITHIN a concept; this
     trigger's gather groups ACROSS concepts), rather than one statistic
     at two loci. See R-A note (c) on naming.
R-E  A parent that loses all its channels dissolves by the Section 6
     parent rule; the measured dissolution over-fire is inherited and
     unmitigated. Round 4's "subtractive reification" needs no bespoke
     journal entry -- 7.1's devolve is the inverse.
R-F  The laminarity rule keeps the hierarchy a forest; cross-parented
     pairs are refused and logged as pressure. Accept the limitation, or
     commission the re-parenting mechanism DECISION 18 flags as missing.
R-H  Confirm that concept-side relation participation is NOT gatherable
     (ruling #11 leaves no per-concept tally).
R-J  (REVISED) Are Relationship nodes individuated PER CONTEXT, or by
     (relation type, argument concepts) and SHARED? These are not
     symmetric: ruling #11's own justification -- "cat near dog vs cat
     far away from dog are different situations with different
     predictions" -- pushes toward PER-CONTEXT, which leaves the context
     tier with no shared node and kills the spun-out proposal of
     Section 8.5. The answer is owed regardless, because it governs how
     context matching generalizes across situations. It no longer
     affects the concept tier.

WITHDRAWN

R-C  (withdrawn round 2) No edge lacks a presence law; ruling #7 stands.
R-N  (withdrawn round 4) Per-law placement across depths. The action
     needs none.
R-Q  (withdrawn round 5) The import of 5.3's adoption is no longer a
     separate amendment: 3.1 already routes root-parent pairs to 5.3's
     argmax, and reification adds no admissibility rules. What survives
     of review 1.9's criticism is carried in R-A note (a).

OPEN ITEMS HANDED TO THE ABSTRACTION DRAFT (not amendments; questions
that document owes independently of this proposal)

O-1  Should 7.1's hoist refound the parent's law over the INHERITORS
     after the override births resolve? As written the replay decides
     divergence against a posterior that still contains the overriders'
     records. Is the resulting partition a unique fixed point?
     (Review 4's 1.3, generalised; round 4 answered it by inventing a
     step, which was the wrong response.)
O-2  eta_c has no measurement basis at the instant a newly created
     parent channel first consults it. (Review 4's 1.8.)
O-3  The number of offers. Per-pair hysteresis does not bound how many
     candidates a system may test; the certification layer final-report
     3.3 identifies as missing is where that bound belongs. A gather
     raises the offer rate, which makes O-3 a precondition for
     commissioning this trigger rather than a consequence of it.

==========================================================================
# Review round 1 -- ADVERSARIAL REVIEWER
==========================================================================

2026-08-06. Adversarial review of "Reification as a Cross-Concept
Generator -- Proposal, Round 1". Design analysis only; nothing run.
Sources re-read for verification: emergent-concepts.tex ll.495-498
(Reification) and ll.605-615 (Concept Abstraction, incl. the separation
sentence and the red/above/fast TODO); research/author-rulings.md (#2,
#4, #5, #7, #9, #10, #11, #12, #13); research/abstraction-mechanism-
draft.md 2.1-2.4, 3, 3.1, 3.2, 4.1, 4.4, 7.2 and DECISIONs 16-21;
research/matching-clean-room/architecture-spec.md 1.2 (E1-E9), 3.4, 5.2,
7.1, 7.2, 8.1, 8.4, 11; experiments/abstraction-experiment/
final-report.md 3.1-3.5 and registry.md.

WHAT I AM NOT ATTACKING. The proposal's DIAGNOSIS is correct and is the
sharpest statement of it anyone has written here: the three-way test
adjudicates a channel as presence-and-value together, so the channels
that make two perceptually distinct kinds both "things" are exactly the
channels whose values disagree, and abstraction therefore reads them as
evidence AGAINST a parent. That is a real structural argument, it
explains the campaign's trigger-gap finding at mechanism level rather
than restating it, and it correctly identifies presence-only evidence as
the complementary basis. Section 10's refusal to claim a "creature" win
on a world that does not evidence one, and the derived probe world, are
exactly the discipline the campaign asked for. Two smaller things are
also right and survive everything below: G-2 (reification's evidence is
the winner's own edges, so it is not blocked behind commit routing) and
the |N| = 1 / |N| >= 2 line in R-D, which is the first non-arbitrary
account of why "red" would be a concept and not a parent.

The MECHANISM does not work. Below, in the order the task asks.

--------------------------------------------------------------------------
## 1. WOULD IT WORK
--------------------------------------------------------------------------

### 1.1 FATAL: Trigger G is undefined for two of its three node species

Trigger G fires "at the moment an edge (C, f) BECOMES ACTIVE", where
ACTIVE means the provenance weight w_e >= 1/2. Architecture-spec E3
(l.226) defines w_e as "PROVENANCE WEIGHT w_e (ONE SCALAR PER FEATURE
EDGE)". There is no w_e anywhere else in the spec: grep returns E3 and
the symbol table, and nothing binding w_e to a relation edge, a
transform edge, or a context edge.

Cross-check against the birth table (5.2). Row 2 (Feature ValueEdge)
sets "w_e = pi_f". Row 3 -- "Pure PresenceEdge (concept->instance,
context relationship, (C,K) -> transform): (2,1)" -- assigns NO w_e.
Row 6 gives contexts "context-level provenance", which is a
context-level scalar, not a per-slot concept-side edge weight.

Consequences, and they are not repairable inside this draft:

- TRANSFORM FAMILIES. The only per-concept transform presence state is
  the (C,K)->transform PresenceEdge (5.2 row 3), which is CONTEXT-KEYED
  and carries no provenance weight. The proposal's "family grain, with
  the context key dropped" corresponds to prediction ladder rung L3
  ("C's concept-marginal transform pool (aggregate Beta counts across
  all contexts)") -- a DERIVED AGGREGATE consulted at prediction time,
  not a sculpted edge with a provenance state. A derived aggregate has
  no activation event. Trigger G cannot fire on it, ever.
- RELATION SLOTS. Ruling #11 (summarized: no direct Concept-Context
  PresenceEdge; concepts reach contexts only through Relationship
  nodes, the Context aggregates the Relationship nodes, and membership
  is DERIVED, priced through the relations' absence terms rather than a
  membership edge) means there is no (Concept, relation-slot) edge to
  activate at all. Spec l.149 confirms the placement: relation
  ValueEdges are pairwise edges among INSTANCES inside a Context, not
  concept-side edges. Trigger G has nothing to fire on.

So Trigger G is defined ONLY on feature edges. Section 2's "All three,
uniformly" is false. This is not a gap the author can rule away with a
sentence, because the missing objects are per-concept sculpted edges
with their own provenance state on two entire species -- new graph
state, i.e. exactly the kind of extension the spec itself files under
"1.2 Minimal extensions (each AUTHOR-RULING-REQUIRED)".

And it lands on the load-bearing places. Section 10's ENTIRE positive
result is a gather on two nodes -- the "changes place" transform family
and the "nonzero-ddist relation slot" -- neither of which can produce
an activation event. Section 6's "creature" story is ordered
1. transform-family participation, 2. relation-slot participation,
3. "whatever feature channels survive G-1". The two species that carry
the design's whole reason for existing are the two it cannot trigger
on.

### 1.2 FATAL: G-1 drops a factor, and the factor it drops dominates

Architecture-spec 8.1 (l.1525, quoted correctly in the proposal's own
Section 1) gives the presence update as

  odds(w_e) *= (crit_e / q_f) * (St_e(x) / P0_f(x))

G-1's argument uses ONLY the first factor: "If f is present on
essentially everything, q_f -> 1; with the innate Beta(1,1) prior
crit_e = (n+1)/(n+2) < 1, so crit_e/q_f < 1, the odds never climb, w_e
stays below 1/2, and the edge is background."

The second factor is silently gone. It is not small. The spec's own
founding-grain constants (11; abstraction draft 2.3) put the value base
measure at P0_f = 1/R_f with R_f/sigma_f = 50 and the one-shot
predictive scale at sqrt(2)*sigma_f, and the draft's own worked number
for exactly this ratio is log[St(x)/P0(x)] ~ +2.5 nats -- a factor of
about 12 PER PRESENCE. Against that, crit_e/q_f ~ (n+1)/(n+2) < 1 is a
rounding error.

So for a universal-presence channel with a diagnostic value -- hue on a
world where every object has a hue but each has ITS OWN hue -- the odds
multiply by ~12 per encounter and the edge is decisively ACTIVE. G-1 is
false.

There is an independent sanity check that settles this without any
arithmetic. Under 3.4, only ACTIVE edges post to the index and score.
If G-1 were true as stated, then in the threetier gym -- where the
proposal asserts "NO FEATURE CHANNEL IN THIS WORLD CAN SEED A GATHER"
because hue, size, shape, speed, hx, hy and curl are universal -- NO
feature edge on any concept would ever be active, and the matcher would
have nothing to score. Matching would not work at all. A reading of the
activation test that disables recognition in the campaign's flagship
world is a reading that has gone wrong somewhere. The proposal never
runs this check on itself.

### 1.3 FATAL: at cold start every edge is born ACTIVE, so the trigger
### has zero selectivity

5.2 row 2 and the constants ledger (l.2027): "Provenance birth w_e =
pi_f (sculpted confirmation rate; init 1/2 from Beta(1,1))". E3 l.232:
"ACTIVE (scored and indexed) iff w_e >= 1/2 (posterior argmax between
the two provenance hypotheses; TIES RESOLVED ACTIVE = BOLD)".

At init pi_f = 1/2 exactly, and ties resolve active. Every feature edge
of every newly acquired concept is BORN ACTIVE. "The moment an edge
becomes active" is therefore, during cold start, "the moment a concept
is acquired", for every one of its edges at once.

This guts the trigger's stated justification. Section 1 claims the
gather fires when a node "has just been certified, by the theory's own
existing test, as diagnostic of one more concept". A birth at the
indifference point certifies nothing; it is the prior. The selectivity
the proposal attributes to the activation event is entirely supplied by
the G-1 argument, and 1.2 shows that argument is an error. Strip the
error and the trigger's content is: FIRE ON EVERY EDGE OF EVERY NEW
CONCEPT.

It also lands worst where the proposal's own C-1 says cost is worst --
early, when R is largest.

### 1.4 FATAL: the verdict is monotone in k and cannot discriminate

Work the per-node saving exactly. With ML_Beta the Beta(1,1)
Beta-Bernoulli marginal, per node

  saving(f) = log( (ML_pool + ML_sep) / 2 ) - log ML_sep
            = log( 1 + ML_pool/ML_sep ) - log 2

With k members each carrying n presences and no absences,
ML_sep = (n+1)^-k, ML_pool = (kn+1)^-1, so the ratio is
(n+1)^k / (kn+1) and the saving is ~ k log(n+1) - log(kn+1) - log 2.
(I re-derived Section 8's table and it is arithmetically correct:
+1.06 / +3.07 / +5.19 / +14.1 / +3.01 for the five rows, and Section
10's +5.27, +10.5 and the probe's +23.3 all check.)

The problem is what the quantity MEANS. It is large and positive
whenever k concepts all have all-presence tallies on f -- and NOTHING
ELSE. It does not measure that the members are alike; pooling
degenerate all-ones tallies is nearly free by construction, so the
saving grows roughly linearly in k for ANY k concepts that happen to
share a node. Only ABSENCES can push it negative, and a member with
many absences has low crit_e and is unlikely to be in S(f) in the first
place -- the candidate set filter and the verdict are selecting on
correlated quantities, so the verdict cannot veto what the trigger
proposes.

Restated: THE TRIGGER IS THE DECISION. Section 4 presents the
comparison as the thing that earns the parent its existence in the
ruling-#12 form, and dresses it in borrowed machinery (log-2 placement
tax, node price, eta). But the comparison has no discriminative work to
do. Contrast the three-way, where H_part genuinely competes against
H_sep and H_pool on divergence-sensitive evidence; here H_flat loses
essentially by default at k >= 3-4.

### 1.5 FATAL: the design forms one universal root and then deadlocks

Combine 1.2, 1.3 and 1.4 on the campaign's own world.

Every feature edge (hue, size, shape, speed, hx, hy, curl) is active on
every individual (1.2, 1.3). So for any feature f, S(f) = all twelve
individuals, M = twelve roots, N = the intersection = all seven feature
channels. Verdict at n = 1 encounter each:

  per node: 12*log(2) - log(13) - log 2 = 8.32 - 2.56 - 0.69 = +5.06
  seven nodes:                                            = +35.4 nats
  price:                                                  =  -3.0 nats

A parent over all twelve individuals forms almost immediately -- and it
is exactly the "one useless root over everything" the proposal declares
"excluded by the theory's own construction, not by a threshold" (G-1).
The failure mode the design claims to have designed out is the design's
FIRST output.

Now the deadlock, which is worse. A-1 lifts S(f) to MAXIMAL ANCESTORS.
Once all twelve are under the root, every subsequent gather has
M = {ROOT}, so |M| = 1 < 2 and no gather is admissible. A-2 refuses any
M that takes "some but not all children of an existing parent", so the
8-mover subset is refused as a split and merely "logged as pressure".
Reification is then permanently inert.

Section 10's headline -- "A MOVER PARENT FORMS AT ORDER 3e3 TICKS ...
1e3 versus never" -- depends on the universal-feature gather being
impossible. It is not impossible; it is the first thing that happens,
it happens earlier (at n = 1, not n = 2), and it forecloses the mover
parent forever. The worked three-level example does not go through at
its stated magnitudes; it goes through in reverse.

The residual dynamics are also degenerate rather than benign. A concept
acquired after the root exists is a new root, so S(f) = {ROOT, C_new},
|M| = 2, and with ML_pool/ML_sep ~ (n_new + 1) the per-node saving is
~ log(n_new+1) - log 2, which over seven nodes clears the 3-nat price
at n_new ~ 3. The result is a TOWER of one-child-at-a-time super-roots.
Section 3's honest note that A-2 makes the reachable structure
"ORDER-DEPENDENT" understates this: the order is not merely
unfavourable, it is forced, and the terminal state is a degenerate
ladder, not a hierarchy.

### 1.6 Ruling conflicts the proposal does not acknowledge

(a) RULING #7, and it is adverse, not neutral. Ruling #7 (summarized:
categorical features and Dirichlet value edges are dropped ALTOGETHER
and must not be recast in another form; presence is the universal
present/absent dimension of EVERY edge, not a categorical-value
representation; every edge carries presence, a continuous feature
ADDITIONALLY carries Normal-Gamma). Section 5 cites this as making the
presence-at-parent / value-at-child split "coherent". It does the
opposite. "Presence is the universal dimension of EVERY edge" forbids
an edge without presence; a value-only child edge is precisely that
object. R-C does not need the author to fill a silence -- it needs the
author to CARVE AN EXCEPTION INTO A STANDING RULING. The proposal
marks R-C as an author decision (procedurally right) but misdescribes
the prior as permissive (substantively wrong), which is the difference
between a decision and a reversal.

(b) RULING #7 AGAIN, on both of Section 10's gathered nodes. The two
nodes are "the changes-place transform FAMILY" (present on movers,
absent on standers) and "the NONZERO-ddist relation slot". Both are
VALUE distinctions recast as presence tallies. ddist is a continuous
relation value; "nonzero-ddist" is a bucketing of that value into a
Beta presence node. A stander's location behavior is a delta of
magnitude ~0 -- and 7.2 rung L5 states the world-marginal delta
statistics are "empirically dominated by 'no change'", i.e. no-change
is a MODELLED OUTCOME of the location channel, not the channel's
absence. On the natural reading a stander holds a location transform
with delta ~ 0, so q = 1 for location participation and there is no
presence distinction to gather on at all. Either way, converting
"delta ~ 0 versus delta > 0" into a presence node is exactly the
recasting #7 prohibits. This is not incidental: a presence-only
evidence basis creates a standing pressure to manufacture presence
nodes out of value distinctions, and the proposal's only worked example
yields to it twice.

(c) RULING #9, on the separation sentence. Ruling #9 (summarized:
spreading activation is the MECHANISM; co-activation is the resulting
STATE, in two settings -- GATHER, spread from an already-shared node to
collect its sharers, used by reification, and COMPETITION, the
multi-match during recognition that abstraction reads) closes with:
"Both ride spreading activation -- IT IS NOT A MECHANISM DIFFERENCE
BETWEEN THEM." Section 9 asserts "Nothing consumes co-activation" and
builds its claim that the separation sentence survives "at mechanism
level" on that. Under #9 the proposal's S(f) read -- spread from a
shared node, collect its sharers -- IS co-activation in the GATHER
setting. The proposal is doing the thing it says it is not doing.

The right argument was available and the proposal missed it: what
separates the two is not co-activation-versus-not, it is SETTING
(gather vs competition) and EVIDENCE (edge strength vs the activation
gap). Made that way the separation sentence holds and R-A becomes a
genuinely low-risk clarification. Made the proposal's way, Section 9's
central claim is refuted by the ruling it cites.

(d) RULING #10, a completeness gap. Ruling #10 (summarized: a Context
is a re-matchable node like a Concept; situation-kinds form above
specific Contexts "by ordinary REIFICATION/abstraction", per the ruling
#5 individual/kind pattern) makes a context-tier reification part of
the theory. This proposal designs none, and Section 11 item 2 files
context as "NOT TOUCHED". That is not an out-of-scope choice; it is an
unmet obligation of the mechanism being proposed. The abstraction draft
carries a full tier-2 treatment (its Section 10); this has no analogue.

### 1.7 An UNMARKED tex amendment -- the constraint the task set

The task requires that where a proposal needs a tex amendment it SAYS
SO. The proposal marks R-A through R-F. It does not mark the biggest
one.

Tex l.496: reification "Uses strength of PresenceEdges (I.E.
PROBABILITY ~1)". The tex names the quantity: the presence probability,
criteriality a/(a+b), at ~1. Trigger G uses a DIFFERENT quantity, the
provenance weight w_e, at a DIFFERENT boundary, 1/2. crit_e and w_e are
not the same statistic and the spec says so explicitly (E3: "crit_e
prices PRESENCE GIVEN THE CONCEPT ...; w_e prices PROVENANCE (whether
the edge is generative at all)... WHY THREE RELIABILITY TRACKS DO NOT
COLLAPSE").

Section 0 calls Trigger G "a literal reading of the tex". It is a
substitution of one statistic for another, and it is the substitution
that buys the threshold-freeness: "probability ~1" is a threshold and
w_e >= 1/2 is a convention. That trade needs to be an author decision
on the record. Compounding it: w_e is itself a tier-3 artifact flagged
AUTHOR-RULING-REQUIRED in the very spec it comes from (1.2 preamble:
"Every item below is graph state beyond the tex's current inventory"),
and the source-of-truth hierarchy rates that material "useful detail,
NEVER AUTHORITY". Section 1's "already in the theory" and "the theory's
own existing test" overclaim on both counts.

### 1.8 Is the trigger threshold-free? Answer: yes, and that is the
### problem

Formally, w_e >= 1/2 is a posterior argmax between two declared
hypotheses -- a convention, not a tuned number. No smuggled cutoff
there. But threshold-freeness was bought by swapping away the tex's
stated basis (1.7), and what was bought is worthless: the boundary is
where every edge is BORN (1.3), so crossing it certifies nothing. The
apparent selectivity comes entirely from G-1, and G-1 is an arithmetic
error (1.2). So: not a smuggled cutoff, but something less useful -- a
trigger whose discriminative content is zero and whose appearance of
content is a mistake.

### 1.9 The parent is NOT the abstraction draft's inherit/override form

The task constrains the parent to "the same inherit/override form the
abstraction draft defines". Section 5 claims it is, "with one
structural novelty". The novelty is what breaks the form.

Abstraction draft 4.1: "A child's effective edge set for scoring is its
own edges plus, for every CHANNEL IT DOES NOT ITSELF HOLD, the nearest
ancestor's edge on that channel", with the invariant

  LLR(child; g) = LLR(parent; g)
                + sum over override channels c [ term_child(c) - term_parent(c) ]

Under R-C a child both holds and does not hold the channel: it holds
the value half, the parent holds the presence half. "Channels it does
not itself hold" is ill-typed. Worse, the subtraction form requires
term_child and term_parent to be commensurable full-channel terms, and
they are not: the scoring algebra is

  G_e(x) = log[ w_e * (crit_e/q_f) * (St_e(x)/P0_f(x)) + (1 - w_e) ]
  O_e    = log[ (1 - p_eff(e)) / (1 - q_f) ],  p_eff = w_e*crit_e + (1-w_e)*q_f

Every term needs crit_e AND w_e AND St_e together. A value-only child
edge has no crit_e and no w_e; a presence-only parent edge has no
St_e. Neither can be evaluated. Section 5's "nothing else moves" is
false: the match likelihood for a split channel is UNDEFINED, and so
are the index's B_C and g_e for it (3.4 computes both from the same
pieces). This is not an author decision awaiting a yes/no; it is
missing mechanism.

It also breaks prediction. A reification parent holding transform-
family PARTICIPATION with no deltas becomes an inherited holder at
ladder rung L4, where 7.1 says "Assert T* -- no averaging over rivals"
and applies "T*'s deltas as point values". A presence-only inherited
transform has no deltas to assert. The proposal files transfer handoff
as "NOT TOUCHED" (11.4); it is not untouched, it is broken in a new
way.

Consequence for the frame the task asked me to interrogate rather than
presume: ONE HIERARCHY, TWO GENERATORS DOES NOT HOLD AS SPECIFIED. The
two generators produce structurally incompatible parents.

### 1.10 The composition claim fails on its own cited machinery

Section 4's closing claim: "reification builds the level, abstraction
then works inside it", via 3.1's SIBLING rule. Two failures.

(a) 3.1 EXCLUDES ancestor pairs precisely because the ancestor's
evidence is the lazy union of its subtree and would be double-counted.
Section 5 keeps DECISION 21's lazy union for reification parents. So
every reification parent converts a previously-admissible root-root
pair into an EXCLUDED ancestor pair. Reification therefore SHRINKS
abstraction's admissible pair set. Under 1.5's universal root, it
shrinks it to nothing: with one root, every co-activation is an
ancestor pair or a sibling pair.

(b) The sibling rule restricts the comparison basis to "the pair's
override channels". Under R-C the children's override channels are
value-only, and by 1.9 their ml computations need presence counts that
now live at the parent. The sibling comparison is as undefined as the
match score.

So the intended division of labour is not merely unproven (as the
proposal concedes) -- it is contradicted by the two rules it invokes.

### 1.11 eta does not transfer

Section 4 sets the dead zone to "the self-measured running mean
absolute per-encounter increment of (S_reif - S_flat) FOR THIS
CANDIDATE SET" and calls it borrowed from 7.2.

7.2's eta is measured "on that PAIR/CHANNEL's own history", and 3's
bullet 4 says the per-pair state "is retained between events and
updated incrementally". That works because a pair is a persistent,
O(N^2)-addressable object that co-activates repeatedly.

A gather candidate set is not. M and N are recomputed from scratch at
each activation event; the identity of the set changes whenever any
member's lineage or active-edge set changes; the space of possible sets
is exponential in the root count. There is no history to measure a
running increment on. Concretely: at the FIRST fire of any candidate
set -- which is when every parent in this design is born -- eta is
undefined or zero, so the design has NO hysteresis at exactly the
moment it acts. The FRESH-EVIDENCE RULE of 7.2 (a reversal may be
decided only on evidence accrued after the earlier action, tracked
through action-provenance tags) is likewise never wired up, which
matters for R-E's subtractive reading, since that is the reversal
partner.

Against the campaign's measured record -- K16 60-619 false dissolutions
against alpha budgets, K18(i) 106 false consolidation-shape fires, all
dissolution shape -- shipping a formation route with no working dead
zone is the wrong direction.

### 1.12 Cost bounds do not hold

Three separate leaks.

(a) THE |S(f)| READ IS NOT FREE AND IS NOT R-BOUNDED. Section 7 gives
"MEMBERS PER GATHER |S(f)| read from the 3.4 inverted index, then
lifted to roots: |M| <= min(|S(f)|, R)" and prices the gather at
O(R*d). But reading S(f) costs O(|S(f)|), and |S(f)| is bounded by the
LIVE CONCEPT COUNT N_c, not by R. Per gather is O(N_c + R*d); whole run
is O(E*(N_c + R*d)), and with E ~ N_c*d that is O(N_c^2 * d). C-1
worries about R^2*d and hides the larger term.

(b) THE INDEX DOES NOT SUPPORT THE QUERY. 3.4's postings are per-edge
cached positive VALUE INTERVALS in per-type interval trees, stabbed by
an observed value; the index is built to return the value-compatible
subset. "All concepts with an active edge on f" is the full posting
list for type f -- retrieving it defeats the pruning the index exists
for and is a different access pattern. "This set is not a new index ...
The gather reads it" is not established.

(c) G-3'S RATE ARGUMENT IS NOT ESTABLISHED. "Edge activations are
bounded by edge births plus reactivations, not by ticks." 8.1 says
inactive edges "reactivate on ONE presence-with-matching-value", and
3.1 (ll.523-526) explicitly flags the w_e ~ 1/2 regime as a live
approximation boundary that edges sit near and cross. An edge
chattering across 1/2 fires a full gather on every crossing, so the
gather count is bounded by activation FLIPS, which in that regime is
per-encounter -- the O(ticks * N_c) shape G-3 claims to avoid.

### 1.13 R-B is internally inconsistent about 8.4

Section 9's R-B asks the author to confirm that 8.4 and this document
are "one mechanism at two loci -- SAME EDGE-STRENGTH EVIDENCE, same
node price...", then two sentences later concedes "they are currently
two different statistics for one claimed mechanism". Only the second
is true. 8.4's evidence is PAIR WEALTH,
W_fg += log(P_dep(both)/(crit_f*crit_g)) -- a co-occurrence/dependence
statistic (pointwise mutual information), accumulated over co-present
pairs and thresholded into a connected component and a maximum
spanning tree. That is not edge strength; it is a correlation measure.
Asking the author to CONFIRM a unification the proposal has already
shown to be false is not a well-formed decision request. R-B should
ask which of the two statistics is reification, not assert they are
one.

(Also worth the author's eye: 8.4 fires "for each concept whose
journaled pair-wealth increments crossed THE THRESHOLD this episode".
If the two are unified under a threshold-free constraint, that
threshold has to go too, and the proposal does not notice it.)

### 1.14 R-D is a reading, not a mechanism, and is nearly unreachable

Two problems beyond the ones the proposal states.

(a) UNREACHABLE. The singleton branch requires |N| = 1, and N is the
INTERSECTION over M of active-edge node sets. Any set of concepts that
share the hue node also share size, shape, position, ... -- by 1.2 all
of them are active. |N| = 1 requires members sharing EXACTLY ONE node,
which for real concepts essentially never happens. The candidate-set
construction forecloses the design's own answer to the tex's TODO.

(b) UNDEFINED. "the members' existing edges are RE-POINTED at it" turns
a feature edge into an edge to a Concept. The scoring algebra for a
feature edge is parameterized by per-TYPE background state -- q_f,
P0_f = 1/R_f, sigma_f, all supplied by the background node B_f (E1).
What is q_f for RED-the-concept? What is its value base measure? E1
does list "per concept (concept base rates for context membership)",
but that is the context tier, not a feature-edge denominator. Nothing
answers this.

And the DAG is deferred rather than avoided. The point of "red" being a
concept is that it can be predicated -- the red car IS red, "above" can
be predicted about. The moment RED participates in a relation whose
other argument is CAR, the multi-parent question DECISION 18 files as
undesigned is back. R-D's "No hierarchy edit, no DAG" is true only
while RED does nothing.

### 1.15 Two smaller things that are right, for the record

- Section 8's arithmetic is correct; I re-derived every row.
- Section 11's characterisations of the measured record check out
  against the sources: 58 of 58 starved fires and zero parents in
  ~95,000 ticks (final-report 3.1); ~12x context birth rate (3.2);
  K16 60-619 false dissolutions and K18(i) 106 false consolidation-
  shape fires (registry ll.160-161, 612-614); K7 14/14 cumulative loss
  (registry l.619); F13 +160..+162 nats behavioral vs -70.6 nats
  feature (abstraction draft 2.3). The proposal's honesty about the
  measured record is not in question anywhere.

--------------------------------------------------------------------------
## 2. WHAT WOULD IT FIX
--------------------------------------------------------------------------

Taking the design AS SPECIFIED (I note separately where a repaired
version could do better, since that bears on whether another round
could move the verdict).

### 2.1 Deep-hierarchy stall (kinds -> super-kinds -> "creature")
### VERDICT: ENABLES A FIX ELSEWHERE (as a direction), NOT FIXED (as
### specified)

The direction is right and is the one abstraction draft 3.2 names
itself: "Ruling #9's OTHER co-activation setting -- GATHER ... is the
natural complementary candidate generator ... but this document does
NOT design that route. [DECISION 19]". A presence-basis generator is
genuinely the missing piece, and the proposal's Section 0 argument for
WHY it is missing is the best statement of it on record.

As specified it does not deliver. Three independent blockers:

- 1.5: the first gather takes all roots, and A-1 + A-2 then make every
  later gather inadmissible. You get one flat level, not a hierarchy,
  and no second level ever.
- Even without 1.5, the mechanism has NO PREFERENCE FOR THE TIGHTER
  GROUPING. 3.2's own example is Dogs and Cats sharing "walks",
  "flees", fur-adjacent nodes. But Horses walk and flee too. M is
  whatever shares the node, so the gather proposes ANIMALS, never
  MAMMALS. There is no competition between alternative groupings
  anywhere in Section 4 -- the verdict scores one candidate set against
  status quo, never against a rival set. Given 1.4's monotonicity in k,
  the broadest available grouping always wins, and it wins by not being
  compared.
- 1.9: even where a parent forms, under R-C it holds presence only. On
  the campaign's own hierarchy world the super-kind content is EXACTLY
  values (shape and speed exact constants across a super-kind, per the
  gym docstring). A presence-only parent over the four orbiters hoists
  nothing of what makes them a super-kind. Section 10 concedes this
  ("orbiter versus walker is carried entirely by VALUES ... no gather
  ever separates them") without drawing the conclusion: on this world
  reification's parents are CONTENT-FREE, so they would not improve
  K7 kind recovery and might worsen it by inserting an empty level into
  the inheritance walk.

### 2.2 The pure-feature / relation / transform TODO ("red", "above",
### "fast")
### VERDICT: NOT FIXED; contributes one idea worth keeping

The |N| = 1 vs |N| >= 2 line -- "the inherit/override form applies
exactly when there is inheritable structure to override; with |N| = 1
there is nothing for a child to override, so parenthood is vacuous" --
is the best thing in the document and is genuinely non-arbitrary. It
also reads the tex correctly ("Transforms can be abstracted to
CONCEPTS", not to parents).

But 1.14: the branch is essentially unreachable given how N is built,
and the promotion operation is undefined in the scoring algebra, and
the DAG question is deferred rather than answered. It is a reading the
author could adopt as a RULING about what the tex means; it is not a
mechanism that produces "red".

### 2.3 Commit-routing tier-1 formation deadlock
### VERDICT: PARTIALLY FIXED -- the one real win, and it is thin

G-2 is correct and I could not break it. Commit routing starves the
RUNNER-UP's monitor stream; reification reads the WINNER's own sculpted
edges plus the loser's (unsculpted but existing, and active per 1.3)
edges. The loser's presence tallies sit at their founding state, but
they exist and are indexed. So a gather CAN nominate the two
same-kind waltzers that the confusion trigger cannot reach. That is a
genuine structural route around author queue item 1, and it is the
proposal's most defensible claim.

Three qualifications that make it thin:

- The margin is marginal. With the loser stuck at n = 1 and the winner
  at large n, the per-node saving tends to log 2 * ... concretely
  log(1 + 2(n_w+1)/(n_w+2)) - log 2 -> log 3 - log 2 = 0.405 nats. Over
  seven shared nodes that is 2.84 nats against a ~3.0-nat price -- it
  MISSES. It clears only with ten or more shared nodes. So even the
  win is knife-edge, and it is knife-edge in a way that depends on
  channel count rather than on evidence.
- Under 1.5 it never happens anyway, because the universal root forms
  first and forecloses it.
- Under 1.9/2.1 the parent it would form carries no value content, so
  it does not produce the kind node the deadlock was blocking.

Honest summary: the ROUTE-AROUND ARGUMENT IS SOUND AND WORTH KEEPING;
the mechanism that would exploit it is not.

### 2.4 Context acquisition flood
### VERDICT: UNAFFECTED, trending worse -- and there is an unmet
### obligation the proposal does not name

Section 11 item 2 is right that reification parents are Concepts and
so add to the relation/context tier. I would put it more strongly. The
flood was convicted as a cold-start chain (final-report: "84-86
[percent]" cold-start chain, a mid-spell birth is ONE TICK, "a
self-sustaining chain"). Under ruling #11 a new Concept enters contexts
through NEW Relationship nodes, each of which is fresh cold-start
structure. Under 1.5's degenerate super-root ladder, new concepts arrive
continuously. "Possibly made slightly worse" understates the coupling.

The unnamed obligation: ruling #10 requires situation-kinds to form
"by ordinary reification/abstraction". No context-tier gather is
designed. The abstraction draft carries a full tier-2 treatment; this
proposal's silence is a completeness gap against a standing ruling, not
a scoping choice.

### 2.5 Verdict attrition
### VERDICT: UNAFFECTED -- and the exemption is itself a finding

Correct as filed. But note WHY it is unaffected: reification has no
pair monitor, no certification, no verdict layer of the monitored kind.
It does not survive attrition; it is exempt from it. Section 11 item 5
half-sees this (record-route hierarchy theater, "reversible wrongness
COMPOUNDS faster than the correction machinery runs"). Given 1.11 (no
working dead zone) and 1.4 (a verdict that cannot say no), this is a
formation route with neither the verdict layer's discipline nor its
attrition -- which is the profile the campaign's third-route lesson
warns about, and R-2 ("cannot fire a merge") only bounds the damage
class, not the rate.

One further point R-2 does not cover: an H_reif win MOVES the members'
presence edges up to the parent. That changes every member's B_C and
its match score, hence commit routing, hence the abstraction
generator's starvation. It is invertible via the journal, but it is not
inert while it stands. "Worst output is a spurious reversible parent"
understates the blast radius of the edge move.

### 2.6 Transfer handoff
### VERDICT: NOT MERELY UNAFFECTED -- newly broken

Section 11 item 4 says the three unresolved pacing questions
(prequential beating before an own transform asserts, override founding
width, whether the NG update excludes the asserting transform's own
failures) "apply to them unchanged". They cannot apply unchanged,
because per 1.9 a presence-only inherited transform family has no
deltas, and 7.1's rung L4 has to ASSERT point deltas. The inherited
rung returns a structurally non-empty but predictively empty entry, so
7.2's ladder ("take the FIRST structurally non-empty rung") stops at a
rung that cannot produce a prediction. That is a new defect introduced
by R-C, not an inherited one.

Section 6's honest treatment of DECISION 16 -- participation is a
coarser, bucketing-invariant functional than outcome statistics, so the
fragile quantity stays at the children -- is a good argument AS FAR AS
IT GOES. It is undercut by 1.1 (there is no transform-family activation
event to gather on) and by 2.6 (a participation-only parent cannot
predict).

### 2.7 Summary table

  deep-hierarchy stall ........ ENABLES A FIX (direction); NOT FIXED
  red / above / fast .......... NOT FIXED (one keepable idea, R-D)
  commit-routing formation .... PARTIALLY FIXED (G-2 sound, thin)
  context flood ............... UNAFFECTED, trending worse; ruling #10
                                obligation unmet
  verdict attrition ........... UNAFFECTED (by exemption, not by fix)
  transfer handoff ............ NEWLY BROKEN by R-C

--------------------------------------------------------------------------
## 3. VERDICT
--------------------------------------------------------------------------

NOT_THE_SOLUTION. confident = FALSE.

WHY NOT_THE_SOLUTION. The design does not abstract on the world it was
worked against. Its trigger is undefined for two of its three node
species (1.1), so it cannot fire on the evidence that carries both its
worked example and its "creature" story. On the species where it CAN
fire it fires on everything, because G-1's exclusion of universal nodes
drops the dominant factor of the theory's own provenance update (1.2)
and because every edge is born at the activation boundary (1.3). Its
verdict cannot veto what its trigger proposes (1.4). The composition of
those four produces one content-free root over the whole ontology and
then a permanent deadlock (1.5) -- the exact failure mode Section 1
claims is "excluded by the theory's own construction". Section 10's
central result reverses. Independently of all that, the parent it
produces is not the inherit/override form the task requires and the
abstraction draft defines: R-C's presence/value split leaves the match
score, the index scalars, the sibling comparison and the inherited
transform rung all undefined (1.9, 1.10, 2.6), so the "one hierarchy,
two generators" frame does not survive interrogation as specified. And
the frame's premise is weaker than presented: the trigger's basis is a
substitution of provenance w_e for the tex's "probability ~1", which is
an unmarked tex amendment (1.7), and R-C is a reversal of ruling #7
presented as a gap in it (1.6a).

WHY confident = FALSE. Another round could plausibly move this, and I
can name the repairs rather than just assert their possibility:

- 1.2 is a one-line arithmetic fix with a real consequence: define the
  gather basis on crit_e/q_f ALONE -- the tex's actual "strength of
  PresenceEdges" -- rather than on the full provenance odds. That
  restores G-1 exactly as argued, kills 1.5's universal root, and
  removes the unmarked amendment of 1.7 in the bargain. It costs the
  threshold-free claim (the tex says "probability ~1"), so it converts
  the proposal's cleanest rhetorical win into an honest author
  question -- which is the right trade and might well be rulable.
- 1.4 is repairable by making the comparison discriminative: score
  absence evidence, or compare rival candidate sets against each other
  rather than each against status quo. There is at least one natural
  construction (score the gather against the best sub-gather) that
  would give the mechanism the preference for tighter groupings that
  2.1 says it lacks.
- 1.9 has an obvious alternative the proposal never considers: let the
  parent hold presence AND a wide pooled value edge, which children
  override under 4.4's existing divergence test. That keeps 4.1's
  subtraction form intact, keeps ruling #7 intact, keeps L4 predictive,
  and costs only the "recognition without knowing which one" reading --
  which 4.2's best-level matching argument may already supply for free.
- 1.5's deadlock is A-2's doing, and A-2 is a convention the proposal
  chose (to dodge DECISION 18), not a derived constraint.
- 1.1 is the hardest and might be genuinely fatal to the CROSS-SPECIES
  ambition -- but a feature-only reification generator with 1.2's fix
  is still a coherent object, and 2.3's commit-routing route-around
  survives it.

A round-2 proposal that took the four repairs above would be a
materially different mechanism, and I cannot rule out that it clears.
The diagnosis it is built on is sound, and abstraction draft 3.2 and
DECISION 19 independently identify this as the right place to look.

WHAT I WOULD ASK THE PROPOSER TO SETTLE FIRST, before any of that:
(i) does the theory contain a per-concept, provenance-weighted presence
edge for relation slots and transform families, or must one be
commissioned (1.1)? Everything downstream turns on it.
(ii) is the gather basis crit_e (tex) or w_e (spec, unratified) (1.7)?
(iii) does R-C survive ruling #7 (1.6a), and if not, does the
presence+wide-value parent do the job instead (1.9)?


==========================================================================
# Review round 2 -- ADVERSARIAL REVIEWER
==========================================================================

2026-08-06. Adversarial review of "Reification as a Cross-Concept
Generator -- Proposal, Round 2". Design analysis only; nothing run,
nothing implemented. Sources re-read for verification:
emergent-concepts.tex (Reification ll.495-498; Concept Abstraction,
Hoisting, Inheritance ll.605-615 with the separation sentence and the
red/above/fast TODO; fig:edge-anatomy); research/author-rulings.md
(#2, #4, #5, #6, #7, #9, #10, #11, #12, #13);
research/abstraction-mechanism-draft.md (2.2-2.4, 3, 3.1, 3.2, 4.1,
4.4, 7.2, 7.3, 10.1, DECISIONs 16-21);
research/matching-clean-room/architecture-spec.md (E1, E2, E3, 3.4,
5.2, 7.1, 7.2, 8.1, 8.4, 9, 11);
experiments/abstraction-experiment/final-report.md 3.1-3.5 and
registry.md.

--------------------------------------------------------------------------
## 0. What round 2 genuinely fixed, stated first
--------------------------------------------------------------------------

This is a materially better document and most of round 1's fatal
findings are cured rather than argued around. Specifically, and I
verified each:

- 1.2 / 1.3 / 1.7 / 1.8 are CURED. Moving the basis from w_e to
  crit_e vs q_f removes the dropped-factor error, removes the
  birth-degeneracy (5.2 row 2 founding is (2,1) -> crit 2/3, which
  certifies something only if the world says f is rarer than 2/3),
  removes the unmarked w_e substitution, and puts the trigger back on
  the tex's own named statistic. R-G is correctly marked as
  load-bearing and correctly framed as reject-the-proposal-if-no.
- 1.5 is CURED. The laminarity rule is the right repair and it is
  taken from machinery that exists. (L-b) admitting a subset of one
  parent's children as an intermediate is abstraction draft 3.1's
  SIBLING construction, and I checked it composes: once N hoists to
  P, the members no longer HOLD those channels, so they fall out of
  S(g) for g in N and a later gather at that tier can only run on
  their remaining override channels -- which is exactly 3.1's
  restricted basis and exactly DECISION 17's anti-stacking funding
  argument. The deadlock is gone and the fix is not ad hoc.
- 1.6a / 1.9 / 1.10b are CURED by withdrawing R-C. Ruling #7 stands
  unamended, 4.1's subtraction form is intact, the index scalars are
  computable, and the parent is the abstraction draft's form.
- 2.6 is WITHDRAWN and REBUTTAL C is CORRECT. I re-read 5.2 row 3 and
  7.1. The (C,K)->transform edge is a pure PresenceEdge in every
  case; 7.1 selects T* by smoothed criteriality of those presence
  edges and then asserts T*'s OWN deltas. My round-1 2.6 was a typing
  error. Transfer handoff is not newly broken.
- 1.14a is CURED IN FORM. Restricting D(C) to diagnostic nodes makes
  intersections small, so N_0 = {f} is genuinely reachable rather
  than "essentially never". (It is broken for a different reason --
  1.7 below.)
- 1.6b is ACCEPTED and Section 12's retraction is the right call. I
  agree with the retraction and with the conclusion that reification
  correctly forms nothing in threetier.
- The arithmetic checks. I re-derived Section 10's table
  (+1.058 / +3.067 / +5.185 / +14.10 / +3.015) and the probe's
  12*log(11) - log(121) - log 2 = +23.29. All correct.
- Section 11's honesty about the measured record, and Section 13's
  refusal to claim fixes it does not have, are not in question
  anywhere.

The mechanism still does not work, and the reasons are new rather
than recycled.

--------------------------------------------------------------------------
## 1. WOULD IT WORK
--------------------------------------------------------------------------

### 1.1 FATAL: the species rule is ill-typed on P2 and P3 -- S1 and S2
### are satisfied by DIFFERENT objects

Section 1 declares a node f gatherable iff (S1) f has a background
node supplying q_f, and (S2) the concept-side edge (C, f) carries a
stored Beta presence tally. The two conditions must hold OF THE SAME
f. Check each species against the sources.

P1, FEATURE TYPES. S1: E1 gives B_f "one per feature type". S2: 5.2
row 2's edge is (C, f) with f the feature type. SAME OBJECT. P1 is
well-typed, and it is the only species that is.

P2, TRANSFORMS. S1: E1 says "Analogous background nodes exist ... per
transform/delta TYPE". So q lives at TYPE grain. S2: 5.2 row 3's
stored edge is (C,K) -> TRANSFORM -- a specific transform node, the
one 7.1 retrieves and then argmaxes among: "retrieve transforms on
the (C,K) PresenceEdges; group by TransformType ... within a type
select T* = argmax over smoothed criteriality". The plural is 7.1's,
and it is load-bearing: a concept can hold SEVERAL transforms of one
type in one context. So the tally lives at INSTANCE grain, keyed by
(C,K). There is no per-concept edge whose head is the transform TYPE.

REBUTTAL A is therefore only half right. It correctly establishes
that a presence tally exists on transform edges. It does not
establish that the tally is on the node that has the background, and
that is the whole of (S1)+(S2). Section 1's F2 sees the problem and
mis-diagnoses it as a context-marginalisation question ("Gathering
runs at the STORED grain (P2): the node is the transform type, and
the concept-side tally consulted is the (C,K) edge"). Those two
clauses name two different nodes in one sentence. The proposal takes
crit from an instance-grain edge and q from a type-grain background
and subtracts them.

The consequence is not just untidiness -- it destroys the gather.
Spreading activation from a shared node collects the concepts with an
edge to THAT NODE. If f is the transform type, no concept has an edge
to it, so S(f) is empty. If f is a specific transform node, then two
concepts share it only if they point at the SAME transform, and
transforms are keyed per (C,K) -- so |S(f)| = 1 and the gather cannot
reach |M| >= 2. Either way P2 yields no candidate, ever, in any
world.

P3, CONTEXT->RELATIONSHIP. Identical defect, one tier up. S1: E1's
analogous backgrounds are "per relation TYPE". S2: ruling #11 puts
the Beta on the Context-to-RELATIONSHIP aggregation -- a specific
Relationship node. Section 8's MEMBERS line ("Contexts whose
aggregation edge on that Relationship is diagnostic") silently
assumes Relationship nodes are SHARED ACROSS CONTEXTS. Nothing in
ruling #11 or 5.2 row 6 says they are; 5.2 row 6 gives each newborn
Context its own "relation ValueEdges datum-seeded", and ruling #11
puts the NG value law ON the Relationship, which forces a distinct
Relationship node per distinct geometry (ruling #11's own "cat near
dog vs cat far away from dog are different situations"). On the
natural reading, |S(Relationship)| = 1 and the context tier -- which
Section 8 calls "the cleanest instance of the whole mechanism" --
produces nothing.

If the author instead rules that relationship channels are keyed by
(relation type, argument concepts) and shared across Contexts -- the
reading the abstraction draft's 10.1(a) roster is compatible with --
then the grain mismatch reappears as a SELECTIVITY failure instead
of an emptiness failure. See 1.3.

Either way, Section 0's central claim -- "REIFICATION IS THE
GENERATOR FOR THE PURE-PRESENCE HALF OF THE GRAPH" -- has no
mechanism behind it. Both pure-presence species are unreachable. What
survives is a generator on feature ValueEdges, i.e. on the
VALUE-BEARING half, which is precisely the half Section 0 says it is
not for.

This is not a wording repair. Giving P2 and P3 a type-grain
per-concept tally is NEW GRAPH STATE -- exactly the thing Section 1
promises it never commissions ("No new graph state is commissioned
anywhere in this proposal") and exactly what round 1's 1.1 named as
the hard blocker. Round 2 did not clear 1.1; it re-described it.

### 1.2 FATAL: the primary supply (part-concept types) is unreachable
### as 8.4 is written

Sections 9 and 12 make part-concept presence the design's largest and
most diagnostic supply, and the producer-consumer reformulation is
the round's most important structural claim. It rests on part-concept
TYPES being SHARED across concepts. 8.4 does not produce that.

8.4's firing clause, verbatim: "Firing ACQUIRES a part-concept P
holding the bundle's edges (moved from C, journaled, invertible), C
keeps a single ValueEdge C -> P, a background node B_P starts
sculpting (the vocabulary-growth event of E2)". Acquires. Per firing.
There is no match-or-acquire step, no comparison of the candidate
bundle against existing part-concepts, and no reuse rule anywhere in
8.4 or E2. So when concept C mints P and concept C' later mints a
structurally identical bundle, C' gets P', with its own B_P'. Then
S(B_P) = {C} and S(B_P') = {C'}, forever, and no gather on a
part-concept type ever reaches |M| >= 2.

Section 12 identifies the dependency as "it depends entirely on 8.4
firing, which the campaign has not measured". That is the wrong
binding constraint. 8.4 firing OFTEN makes the problem worse, not
better: every firing mints a new private type. The binding constraint
is CROSS-CONCEPT PART-TYPE IDENTITY, which does not exist.

This is plausibly repairable -- a part-concept is a Concept, and
ruling #5 says Concepts re-match, so a rule that a candidate bundle
runs the ordinary reserved-mass comparison against existing
part-concepts before acquiring is a small and natural ruling. But it
is a ruling, it is new mechanism at 8.4, and this proposal neither
asks for it nor notices it is needed. The document's most important
structural claim is unsupported by its own cited source.

A second, independent problem with B_P even if reuse were ruled in.
E1's representation note derives the absent side by lazy
differencing: "only present counts a_f are stored; the absent side is
derived ... from one global bound-token counter T (b_f = T - a_f)".
T counts ALL bound tokens since cold start, including every token
observed BEFORE B_P existed. So a newly minted part type has
a_{B_P} ~ 0 against a large T, and q_{B_P} ~ 1/(T+2) ~ 0 --
permanently deflated by the entire pre-existence history, with no
mechanism to forget it. Any concept holding a C -> P edge is then
diagnostic at founding (crit 2/3 >> 0) and stays diagnostic forever
regardless of how common the part actually becomes. On the species
that carries the supply, TRIGGER D DEGENERATES TO "ALWAYS FIRES".
That is round 1's 1.3 zero-selectivity defect, relocated from feature
edges to part-concept edges.

### 1.3 FATAL: the trigger is selective exactly where there is no
### supply, and has no selectivity exactly where the supply is claimed

Put 1.1 and 1.2 together and the pattern is systematic. The
selectivity of crit_e > q_f depends entirely on numerator and
denominator being measured at the SAME grain over the SAME
population.

- FEATURE TYPES (P1): same grain. D-1 works exactly as argued -- and
  I verified the arithmetic against E1(i) ("a Beta sculpted on EVERY
  extraction event ... a += 1, else b += 1"), so for a universal f,
  q_f = (T+1)/(T+2) with T the global bound-token count, against
  crit_e <= (n+1)/(n+2) with n the concept's encounters, and T > n
  always. The exclusion holds. And it is exactly this exclusion that
  empties the supply on the only well-typed species.
- TRANSFORM TYPES (P2, granting the grain fix): the numerator is a
  (C,K) transform edge born at (2,1) -> crit 2/3; the denominator is
  the world rate of that transform type, which 7.2's rung L5 says is
  "empirically dominated by 'no change'". So for any change-type,
  q << 2/3 and EVERY newborn transform edge is diagnostic on its
  first encounter. No selectivity.
- RELATIONSHIP CHANNELS (P3, granting the grain fix): the numerator
  is the presence rate of ONE specific relationship within ONE
  Context -- which is ~1 by construction, because a relationship that
  was not present would not be aggregated. The denominator is the
  world rate of the relation TYPE. Every relationship channel in
  every context is diagnostic. No selectivity.

So the trigger has real content on one species (primitive feature
types), where D-1 then removes most of the candidates; and no content
on the two species the design was built to serve. Section 2's
"WHAT THIS FIXES, POINT BY POINT" is verified only for the species
that Section 12 concedes is nearly empty.

The residue that survives -- Section 12's row 4, "the residue of
primitive channels that are genuinely rare in the agent's world" --
is real and I am not going to dismiss it. In a rich extractor
vocabulary (E2 puts primitive V at 10^2-10^3) plenty of types are
genuinely absent on plenty of tokens, and on those the whole chain
works: well-typed, selective, laminar, priced. But that is a
FEATURE-EDGE-ONLY generator on VALUE-BEARING channels, which is not
what the document says it is, and it takes 1.8 below with it.

### 1.4 The dead zone is a category transfer, and it sits inside the
### noise at every n

Trigger D fires when (crit_e - q_f) crosses +eta_e, "where eta_e is
the edge's own self-measured running mean absolute per-update
increment of that quantity", claimed as the same construction as
7.2's eta. It is not the same construction applied to the same kind
of statistic, and the difference is decisive.

7.2's eta guards score DIFFERENCES -- accumulated log-likelihood
ratios. Those have per-update increments of O(1) and drift of O(n),
so a self-measured mean increment is O(1) while the signal grows
without bound: eta separates drift from fluctuation, which is what it
is for.

crit_e - q_f is a BOUNDED, CONVERGING statistic. Its per-update
increment is |x - crit|/(n+2) ~ 2p(1-p)/(n+2), so the running mean
over the edge's history is ~ 2p(1-p)*ln(n)/n. Its sampling
fluctuation about the true difference is sd(crit_e) ~
sqrt(p(1-p)/n). The ratio

  eta_e / noise ~ 2*sqrt(p(1-p)) * ln(n) / sqrt(n)

is BELOW 1 at every n that matters and goes to zero. Concretely at
p = 1/2: n = 10 gives eta ~ 0.115 against sd ~ 0.158; n = 100 gives
eta ~ 0.023 against sd ~ 0.050. The dead zone is inside the sampling
noise from the start and falls further inside it forever.

Consequence for D-4. The claim that "an edge sitting near
crit_e = q_f does not fire per encounter" is TRUE, but not for the
stated reason. The rate suppression comes from the statistic
CONVERGING (a martingale of shrinking scale up-crosses a level
O(log n) times), not from the dead zone doing any work. Strip eta_e
out entirely and D-4's rate claim is unchanged. So the design has, in
substance, NO hysteresis before formation -- and Section 7's honest
gap is wider than Section 7 admits: it concedes there is no dead zone
for the FORMATION VERDICT, but it presents the per-edge dead zone as
a working chatter suppressor for the TRIGGER, and it is not one.

REBUTTAL E's symmetry argument survives this (abstraction's first
co-activation is undamped too), so I do not withdraw the concession
that this is a shared gap. But the reification side is worse than
symmetric: abstraction's eta becomes effective on the SECOND
co-activation of a persistent pair, because the guarded statistic
accumulates. Reification's eta never becomes effective, because the
guarded statistic converges. The asymmetry I drew in round 1 was
wrong in its stated form and right in its conclusion.

### 1.5 crit_e and q_f are measured on different sampling frames

A smaller but real confound. q_f is sculpted on EVERY BOUND TOKEN
(E1(i), and step 1 of the tick loop: "every bound token updates the
presence backgrounds q_f"). crit_e is sculpted on tokens that WON the
match to C. Those are not the same population: a token missing f
scores worse against a concept holding f (the absence term
1 - crit_e), so it is systematically less likely to be routed to C.
Every concept's crit_e is therefore biased UPWARD relative to the
true P(f present | C), while q_f is unbiased.

For an exactly-universal f this is harmless (there are no absences to
select on) and D-1 survives intact. For a near-universal f -- which
is what the theory's own occlusion model guarantees, since
fig:edge-anatomy prices "expected but absent (occluded)" as a
first-class outcome -- the bias pushes crit_e - q_f positive on every
concept for every channel. Combined with 1.4 (a dead zone inside the
noise), near-universal channels will produce onsets. Not many, and
not fast; but the design's cleanest claim ("A node cannot seed a
gather unless it is somewhere absent") should read "unless it is
NOWHERE absent", and the boundary case is not clean.

### 1.6 Trigger D structurally misses the onsets driven by its own
### background half, and Section 11's O(1) trigger cost is not
### supported by 3.4

Trigger D is evaluated "at episode commit, FOR EACH EDGE (C,f)
SCULPTED THIS EPISODE". But the quantity crit_e - q_f has two moving
parts and q_f moves on every bound token in the world, independently
of whether any given edge is sculpted. So:

- A dormant edge whose q_f drifts DOWN (the node becoming rarer in
  the world) becomes diagnostic and NEVER FIRES, because it was not
  sculpted. For rare nodes -- the only ones D-1 admits -- q_f drifts
  down monotonically as the world accumulates tokens lacking f, so
  this is the COMMON case, not an edge case. The design misses the
  majority of the onsets its own statistic defines.
- Section 11 prices the trigger at "O(1) per edge sculpted ... The
  quantity crit_e - q_f is already recomputed transactionally by
  3.4's refresh-on-sculpt". I checked 3.4. Its staleness discipline
  is deliberately SPLIT: "Edge-side: REFRESH-ON-SCULPT ...
  Background-side: the index scores against a FROZEN per-type
  SNAPSHOT of q_f, corrected exactly at query time by a per-type
  scalar." 3.4 goes out of its way NOT to touch every edge when q_f
  moves, because doing so is the O(V-postings)-per-token loop it
  exists to avoid. So the q_f half of the trigger's quantity is not
  refreshed on sculpt, and making it so blows the cost bound.

Both halves of this are repairable in principle (evaluate the
type-level posting list when a type's q_f crosses a stored per-edge
crit, e.g. a per-type sorted structure). But as written the trigger
both undercounts its firings and misprices its cost.

### 1.7 FATAL: Section 10 violates rulings #4 and #7, and contradicts
### the document's own Section 1 and Section 12

This is the sharpest internal inconsistency in the round.

Section 12, accepting round 1's 1.6b, states the rule correctly:
turning a continuous VALUE distinction into a presence node is
forbidden ("the relations are continuous (dist, ddist);
'nonzero-ddist' is a bucketing of a value, which ruling #7 forbids").
Section 1's GRAIN NOTE restates it and draws the honest consequence:
the presence distinctions available on transforms are "transform
TYPES a kind never exhibits at all -- a kind that never changes color
has no color-change transform", explicitly NOT magnitudes, because "a
stander whose observed location deltas are ~ 0 STILL acquires a
location transform with delta ~ 0 and therefore HOLDS the edge".

Section 10 then says: "for a node like A RED-HUE INTERVAL or A
HIGH-SPEED TRANSFORM PARTICIPATION shared by otherwise unrelated
concepts, that top has N = {f}".

A red-hue interval is not a node. E1 endows one background node PER
FEATURE TYPE; the graph's hue node is HUE, and redness is a region of
its Normal-Gamma value law. Ruling #4 (values are continuous only)
and ruling #7 (categorical features and Dirichlet edges are dropped
ALTOGETHER, not recast in another form; "do not describe categorical
features or a categorical mechanism in the paper at all") forbid
minting a node for a hue interval. "High-speed transform
participation" is the same move on the transform species and is
refuted verbatim by the document's own GRAIN NOTE two sections
earlier: speed is a delta MAGNITUDE on a transform every mover and
stander alike holds.

Work what the mechanism actually produces if you obey Section 1.
Gather from the HUE node. The trigger asks whether hue is present on
C more often than in the world -- a question about whether C HAS a
hue, entirely blind to WHICH hue. S(hue) is therefore "concepts that
reliably have a hue" (and by D-1, in most worlds, empty). Pool their
values and you get the world's hue marginal. The concept produced is
COLORED, not RED. Same for the other two: participation in a location
transform gives MOVES, not FAST; presence of a "near" relationship
channel gives RELATED-TO-SOMETHING, not ABOVE.

The tex's three TODO items -- "red" (a pure feature), "above" (a pure
relationship), "fast" (a pure transform) -- are ALL VALUE
DISTINCTIONS. A presence-only evidence basis is structurally
incapable of producing any of them. That is not a defect that a
better trigger fixes; it follows from the design's founding
commitment. Section 10 is not "partly" an answer to the TODO; it is
zero of an answer, and it gets its apparent traction by committing
the exact error the document elsewhere identifies as fatal.

REBUTTAL F is correct on the two points it addresses (promotion
re-points nothing, and predication is a relation not an is-a link, so
DECISION 18 is genuinely not reached). Both are answers to round 1's
1.14b, and I withdraw 1.14b. They do not touch this.

One further, smaller conflict that R-D does not name. Ruling #12
rules out "any novelty decision made OUTSIDE THE COMPARISON THAT
DECIDES MATCHING". R-D acquires an ordinary Concept from a gather
verdict, which is not that comparison. There is a reading on which
this is fine (reification's verdict is itself a comparison and pays
log(1/p_new)), and the tex already lets reification create Concepts.
But R-D asks the author to rule "parent or concept" and does not ask
the question ruling #12 actually poses. It should.

### 1.8 Section 0's "disjoint evidence" is false on P1 -- and P1 is
### all that survives

Section 0's justification for the whole frame is that the two
generators "read structurally different edge material", made precise
as: pure-presence nodes have no value law to disagree, so a
presence-only verdict is "a complete account" of the evidence rather
than a restriction of it.

By 1.1 the pure-presence species are unreachable. By 1.3 the only
working species is P1, feature ValueEdges -- which carry BOTH a
presence law and a value law (5.2 row 2, fig:edge-anatomy). On P1 the
presence-only verdict IS a restriction of the evidence, by the
document's own definition. So the claim "One hierarchy, one parent
form, two generators, DISJOINT EVIDENCE" is false on the only species
where the mechanism runs.

Section 5's cancellation argument is the acknowledgement of this, and
it is honest about being an argument rather than a bound. But note
what the argument licenses. Reification hoists a value-bearing
channel across k concepts on PRESENCE EVIDENCE ALONE, and defers the
value question to 4.4's override test after the fact. The abstraction
generator's entire three-way apparatus exists to make exactly that
decision correctly, on presence-and-value together. So the two
generators are not reading disjoint material; they are making THE
SAME DECISION on the same channels, one of them on strictly less
evidence, and the weaker one acts first and moves the structure.

Section 5's own "why H_pool is not on the table" is right and worth
keeping (reification cannot fire a merge, so the campaign's zero
false merges is safe). But it bounds the damage CLASS, not the
damage: Section 13 item 4 correctly concedes that the hoist changes
every member's B_C, hence match score, hence commit routing -- i.e.
the weaker generator perturbs the inputs to the stronger one.

Also note the cancellation argument does not type-check on the
species Section 9 calls the main supply. 8.4 gives C "a single
ValueEdge C -> P". What continuous value does an edge to a reified
part-concept carry, and what is its base measure? E1's G0_f is
"Uniform over the extractor's calibrated range R_f, boundary-smoothed
by the extractor noise floor sigma_f" -- a part-concept is not an
extractor and has no R_f or sigma_f. So P1's inclusion of "edges to
REIFIED PART-CONCEPT types" imports an undefined value half. That is
8.4's pre-existing gap rather than this proposal's, but the proposal
leans on it and should name it.

### 1.9 The chain: what it actually buys, exactly, and what it does
### not

This is the repair for 1.4 and 2.1 and it is a real improvement, so
it deserves an exact accounting rather than a verdict.

The formal core is sound: D and S are a Galois connection and closed
candidates are the maximal rectangles of the diagnostic table. That
is standard and is derived from graph state with no parameter. Good.

The trade-off claim is directionally right but its stated
justification is loose, and the exact condition is more revealing
than the loose one. Compare candidate A = (M, N), |M| = k, |N| = m
against candidate B obtained by dropping one member and gaining q
nodes. With L = log(n+1) and the -log(kn+1) - log 2 corrections
subleading:

  S(A) ~ m*k*L,  S(B) ~ (m+q)*(k-1)*L
  B WINS IFF q*(k-1) > m

So the rivalry is real -- MAMMALS beats ANIMALS iff the two extra
shared nodes times two members exceed the five nodes ANIMALS already
has, and so on. Round 1's "the broadest set always wins" is CURED.
Credit.

But three things follow from the exact condition that Section 3 does
not draw.

(a) L CANCELS. The choice among groupings is INDEPENDENT of how much
evidence there is. The verdict's discriminative work reduces to a
combinatorial criterion on the shape of the diagnostic table --
approximately "maximize k*m", the rectangle AREA. Area is a known-poor
concept-selection criterion in exactly this lattice (it is biased
toward large rectangles and is not stable under noise in the table).
It is not wrong, but it should be presented as what it is: the
adjudication among rivals is structural, not evidential, which is a
different thing from what "argmax over Beta marginals" suggests.

(b) THE SEARCH IS GREEDY AND STOPS AT THE FIRST PLATEAU. The chain
visits at most |S(f)| of exponentially many closed candidates, by
one-at-a-time removal, and "stop when a step fails to grow N". A
natural kind that requires dropping a COALITION (two members must
both go before any new node is shared) is unreachable: the greedy
step finds no single removal that grows N, and the chain terminates.
Section 3 presents the chain as walking a lattice; it walks one
greedy path and stops early. On the Dogs/Cats/Horses example it
happens to work; there is no argument that it works generally.

(c) THE CHAIN IS NOT A GATHER. Ruling #9 licenses reification as
"spreading activation used as a GATHER from a known shared node".
Spreading activation from f gives you S(f). It does not give you
each member's full D(C), the iterated intersections, the member-side
closures, or a greedy search over them. Section 3 is a global
structural computation over the graph's diagnostic table, run at
episode commit. That may well be a fine thing to commission, but it
is MORE than ruling #9's gather, and the document does not mark it as
an extension. Given that the whole frame rests on reification being
the gather and abstraction being the competition, quietly widening
"gather" to "gather plus a formal-concept-analysis lattice walk"
weakens the frame's own load-bearing distinction.

HONEST CONCESSION accepted. Section 3's own concession -- that the
verdict's work is in WHICH grouping, not WHETHER -- is correct and I
agree with its reading that this is the right shape.

### 1.10 Cost

Mostly holds now, with two corrections.

- O(s^2 * d) per gather is ACHIEVABLE but not by the stated algorithm.
  "Drop the single member whose removal maximises |N_{i+1}|" evaluated
  naively is |M| intersections per step, i.e. O(s^2 d) per step and
  O(s^3 d) per gather. It comes back down to O(s*d) per step with a
  counting pass (for each node g, count holders in M; g enters
  N_{-c} iff count(g) = |M|, or count(g) = |M|-1 with c the unique
  non-holder). The bound is defensible; the document should state the
  construction rather than assert the bound.
- The trigger is not O(1) per sculpted edge in the sense claimed
  (1.6): 3.4 explicitly does not refresh the q_f half on sculpt.
- C-1's mitigations are fair, and "every successful reification
  reduces the number of independent frames" is a genuine
  self-limiting argument. C-2's recommendation (uncapped, measure it)
  is the right call.

### 1.11 Threshold-freeness: the honest answer

Trigger D itself is threshold-free in form: a sign test between two
Beta means, with a self-measured dead zone. No smuggled cutoff. That
is a real improvement over round 1 and I could not find a hidden
constant in it. The qualifications are 1.4 (the dead zone is
inoperative, so what is left is a bare sign test) and 1.3 (the sign
test has no selectivity on two of three species).

The PRICE is where a constant remains, and it is inherited rather
than introduced: price = log(1/p_new) - log(1 + |v|/v0), with the
abstraction draft's illustrative p_new = 0.05. Ruling #12 explicitly
leaves open "how the reserved mass is set (fixed, learned, or
estimated from the agent's own experience)". So Section 10's headline
psychological prediction -- "a single-property concept needs three or
four moderately observed exemplars, or about eighty observations of
two" -- is not "a derived prediction ... with nothing tuned". The
crossover k* is set ENTIRELY by p_new: at p_new = 0.5 (price 0.69)
two exemplars at n = 10 suffice; at p_new = 0.01 (price 4.6) three do
not. The SHAPE (a few exemplars, or many observations of few) is
derived; the LOCATION is a restatement of an undecided constant. The
overclaim should come out.

Section 9's closing observation -- that 8.4's scheduling gate
("increments crossed the threshold this episode") is a threshold that
should be restated as an event condition -- is correct and is a
useful independent finding regardless of this proposal's fate.

### 1.12 Tex amendments: marked, unmarked, and mislabelled

R-G is correctly marked and correctly framed as fatal-if-refused.
R-D, R-E, R-F, R-H are properly marked. I found no unmarked amendment
of round 1's 1.7 kind. Two labelling problems:

(a) R-A IS LABELLED "CLARIFYING, RECOMMENDED". It is not clarifying.
It deletes a sentence the author wrote deliberately ("Reification
uses strength of sculpted edges as a grouping mechanism, NOT
co-activation") and replaces it with text that additionally moves
hoisting and inheritance under reification -- structure the tex
currently places in the Abstraction subsection -- without amending
that subsection. CLAUDE.md's rule ("never drop or alter a theoretical
commitment on the strength of a downstream artifact") applies
squarely: the sentence being deleted is a tex commitment and the
thing motivating the deletion is ruling #9 plus two Claude-authored
documents. The right framing is a SUBSTANTIVE amendment with the
conflict surfaced, which is close to what abstraction draft DECISION
19 already says ("a tex amendment for the author to make knowingly,
not a free addition"). R-A should be re-labelled and DECISION 19
should be cited as the prior instance of the same request.

(b) The proposed R-A replacement text asserts that reification
"groups concepts that share structure however differently valued".
Per 1.8 the design does not deliver that on the working species (it
hoists the value channel and hopes 4.4 re-splits it) and cannot reach
the species where it would be true. The sentence promises the
mechanism the document does not have.

--------------------------------------------------------------------------
## 2. WHAT WOULD IT FIX
--------------------------------------------------------------------------

Assessed on the design as specified, with a separate note where a
repaired version would do better, since that bears on confidence.

### 2.1 Deep-hierarchy stall (kinds -> super-kinds -> "creature")
### VERDICT: ENABLES A FIX ELSEWHERE. Not fixed; strictly better than
### round 1; conditional on a supply the document has not established.

The direction is right, abstraction draft 3.2 and DECISION 19
independently name it, and round 2 removes the two structural
blockers round 1 had. The laminarity rule genuinely deepens
hierarchies: the broad parent forms, hoists N, the members fall out
of S(g) for g in N, and a tighter gather on their remaining override
channels founds an intermediate under (L-b) -- funded, per DECISION
17, out of strictly finer structure. I could not break that
composition. And the rivalrous chain gives the tighter grouping a
genuine chance to win (1.9's q(k-1) > m). Both of round 1's blockers
are gone.

What blocks it now is supply, and the supply argument is the part
that does not hold:

- On threetier: nothing, ever. Section 12 says so and I agree.
- On part-concept types, which Section 12 calls the largest supply
  and "the one that makes 'creature' a shared-structure grouping
  rather than a confusion grouping": unreachable, per 1.2, because
  8.4 mints a private type per firing. This is the exact case the
  task names -- "creature" over striders and domes as a
  SHARED-STRUCTURE grouping -- and it is the case the design cannot
  currently reach.
- On transform types and relationship channels: unreachable per 1.1.
- On rare primitive feature types (Section 12 row 4): REACHABLE and
  the machinery works end to end. This is the honest residual claim.
  In a world with a rich extractor vocabulary where some channels are
  genuinely absent on some kinds, a gather from a rare shared channel
  proposes Dogs+Cats without needing them to confuse, the chain
  prefers MAMMALS over ANIMALS when the node arithmetic says so, and
  laminarity inserts it under an existing parent. That IS the missing
  complementary generator, and it does address the measured
  trigger-gap finding.

So: the mechanism that would fix the stall exists on one species and
is blocked on the three the document leans on. "Enables a fix" rather
than "fixes", and the gap between them is one 8.4 ruling plus one
grain decision -- which is why I am not confident.

### 2.2 The pure-feature / relation / transform TODO ("red", "above",
### "fast")
### VERDICT: NOT FIXED, and the document's claim to partly fix it is
### a ruling violation.

Per 1.7. The reachability repair is real (|N| = 1 is now the lattice
top and the first candidate evaluated -- I checked, and it follows
from N_0 = intersection over S(f), which is the smallest node set on
the chain). REBUTTAL F disposes of round 1's promotion and DAG
objections correctly. Both are genuine advances.

But the mechanism cannot produce any of the three TODO items,
because all three are VALUE distinctions and the generator is
presence-only by construction. Section 10 produces the appearance of
an answer only by treating "a red-hue interval" and "high-speed
transform participation" as nodes, which rulings #4 and #7 forbid and
which the document's own Section 1 GRAIN NOTE and Section 12
retraction explicitly forbid.

The R-D READING -- inherit/override applies exactly when there is
inheritable structure to override, so |N| = 1 acquires a concept
rather than a parent -- remains, as in round 1, the single best idea
in the document. It is a defensible thing for the author to rule
about what the tex means. It is still not a mechanism that produces
"red".

I will note the constructive consequence, since it is short: whatever
answers this TODO has to read VALUES. That is abstraction's evidence,
not reification's. The TODO may simply belong to the other generator
(a gather on a value INTERVAL is forbidden, but a three-way test
whose H_pool wins on one channel across otherwise-unlike concepts is
not obviously forbidden), or to a third mechanism. Assigning it to
reification looks, on this evidence, like a category error at the
level of the frame rather than a gap in this design.

### 2.3 Commit-routing tier-1 formation deadlock
### VERDICT: ENABLES A FIX ELSEWHERE, weaker than round 1's version.

D-5 is structurally sound and I could not break it in either round.
The gather reads the winner's sculpted edges and the loser's
founding-state edges; both exist and are indexed; no runner-up
monitor stream is required. That is a genuine structural route around
final-report 3.1, which is the campaign's highest-leverage open
issue, and it remains the proposal's most defensible claim.

But round 2 makes the route NARROWER than round 1, not wider, and the
document does not say so. Round 1's trigger admitted any active edge;
round 2's admits only DIAGNOSTIC edges, i.e. rare ones. So the two
starved same-kind waltzers can only be nominated if they share a RARE
node. On the measured world they share seven universal channels and
nothing rare, so the route is empty exactly where the deadlock was
measured. My round-1 knife-edge arithmetic (0.405 nats per node over
seven nodes = 2.84 against a ~3.0 price) is superseded: under Trigger
D the candidate never forms at all on that world.

Note also that this is the one place round 2's trigger repair COSTS
something relative to round 1, and Section 13 item 1 does not price
it. It should.

### 2.4 Context acquisition flood
### VERDICT: UNAFFECTED. Section 8's hoped-for mitigation is
### unreachable.

Section 8(b) is admirably honest that the sign is unclear. I can
resolve half of it against the proposal. The mechanism by which a
situation-kind would HELP is that newly born Contexts inherit from a
parent instead of cold-starting -- but per 1.1 the context tier's
gather has no shared node to fire on (Relationship nodes are
per-Context on the reading 5.2 row 6 and ruling #11 support), so no
situation-kind forms and the help never arrives. The mechanism by
which it HURTS -- reification Concepts entering contexts through
fresh Relationship nodes, per ruling #11 -- is unaffected by anything
in round 2. So on the sources as they stand: no help, some harm, same
as round 1's assessment even though the document is now more careful.

I also correct my round-1 1.6d. Ruling #10's obligation is not unmet
by the theory -- abstraction draft Section 10 carries a full tier-2
treatment via the three-way test, and ruling #10 says "reification /
abstraction". So Section 8 is a SECOND context-tier generator, not
the discharge of an unmet obligation. Section 8's framing ("ruling
#10's obligation, met") overstates what was missing.

### 2.5 Verdict attrition and dissolution over-fire
### VERDICT: UNAFFECTED, and Section 13 item 3's self-assessment is
### correct and should be read as the finding it is.

Section 13 item 3 concedes everything I would have argued:
reification is EXEMPT from attrition rather than surviving it, having
no pair monitor and no certification layer, and Section 7's formation
gap leaves it with neither the verdict layer's discipline nor its
attrition. The two named mitigations are real but partial.

I add one thing round 2's own repairs make worse, not better. Per
1.4, the per-edge dead zone does no work, so the trigger's only
discipline is the price and the chain. And per 1.3, on two of three
species the trigger fires on everything. A formation route that fires
on everything, has no working hysteresis, no certification, and moves
structure (Section 13 item 4) is precisely the profile final-report
3.5's record-route lesson warns about -- which Section 13 item 6
concedes. On this axis round 2 is not better than round 1; it is
better-described.

### 2.6 Transfer handoff
### VERDICT: UNAFFECTED. Round 1's "newly broken" is WITHDRAWN.

REBUTTAL C is correct and I verified it against 5.2 row 3 and 7.1.
The (C,K)->transform edge is a pure PresenceEdge in every case, own
or inherited; deltas live on the transform node (5.2 row 4); 7.1
selects T* by the presence edges' smoothed criteriality and asserts
T*'s own deltas. An inherited transform-participation edge returns
the same predictive object as an own one, so L4 is not degraded and
7.2's ladder does not stop at a rung that cannot predict. My round-1
2.6 was a typing error; I withdraw it in full. The three open pacing
questions apply to reification parents unchanged, as both rounds
said.

(This is moot in practice given 1.1 -- a reification parent will not
hold transform participation because no transform gather can fire --
but the typing point is correct and should stand on the record.)

### 2.7 Summary table

  deep-hierarchy stall ........ ENABLES A FIX; blockers cured, supply
                                unestablished (1.1, 1.2)
  red / above / fast .......... NOT FIXED; the claimed partial answer
                                violates rulings #4/#7 (1.7)
  commit-routing formation .... ENABLES A FIX; route sound, now
                                narrower than round 1 and empty on the
                                measured world (2.3)
  context flood ............... UNAFFECTED; the helping half is
                                unreachable (1.1)
  verdict attrition ........... UNAFFECTED by exemption; the design's
                                own item 3 is the correct reading
  transfer handoff ............ UNAFFECTED (round 1's finding
                                withdrawn)

--------------------------------------------------------------------------
## 3. VERDICT
--------------------------------------------------------------------------

NOT_THE_SOLUTION. confident = FALSE.

WHY NOT_THE_SOLUTION. Round 2 clears essentially every finding round 1
made, and I want that on the record before the reasons it still
fails. What defeats it is a defect round 1 did not reach because
round 1's trigger failed earlier.

The design declares three gatherable species. Two of them (transform
participation, context relationship participation) are ill-typed: the
background node that supplies q_f lives at TYPE grain (E1's
"analogous background nodes ... per transform/delta type", "per
relation type") while the stored per-owner presence tally lives at
INSTANCE grain (5.2 row 3's (C,K)->transform, ruling #11's
Context-to-Relationship aggregation). (S1) and (S2) are satisfied by
different objects, and worse, the instance-grain node is not SHARED
across owners, so spreading activation from it returns a sharer set
of size one and no candidate can form. Fixing this requires
per-concept type-grain presence state -- new graph state, the thing
Section 1 promises it never commissions and the thing round 1's 1.1
identified as the hard blocker. Round 2 rebutted 1.1 on the wrong
axis (provenance weight vs presence tally) and left the grain
question untouched.

That removes "the pure-presence half of the graph", which is Section
0's entire mechanism-level justification for the separation sentence
and for the one-hierarchy-two-generators frame. What survives is a
generator on feature ValueEdges, i.e. on value-bearing channels,
where the presence-only verdict is by the document's own definition a
RESTRICTION of the evidence rather than a complete account of it --
so the surviving mechanism makes the same hoist decision the
three-way test makes, on strictly less evidence, and acts first.
Reduced to what works, this is not a complementary generator on
disjoint evidence; it is a weaker competitor on the same evidence.

On that surviving species the declared primary supply is also
unreachable. Sections 9 and 12 make part-concept types the largest
supply and the thing that makes "creature" a shared-structure
grouping. 8.4 ACQUIRES a fresh part-concept and a fresh B_P on every
firing, with no match-or-reuse step anywhere in 8.4 or E2, so every
part type has exactly one sharer and no gather on one is possible.
Section 12 names the dependency as "8.4 firing"; the binding
constraint is cross-concept part-type identity, which does not exist.
And E1's lazy differencing (b_f = T - a_f against a global
bound-token counter) leaves a newly minted B_P with q ~ 0 forever, so
even with reuse the trigger would fire on every part edge -- round
1's zero-selectivity defect relocated.

Independently, the answer to the tex's TODO is a ruling violation.
"Red", "above" and "fast" are value distinctions; Section 10 reaches
them by treating a red-hue interval and a high-speed transform
participation as nodes, which rulings #4 and #7 forbid and which the
document's own Section 1 GRAIN NOTE and Section 12 retraction
explicitly forbid two sections earlier. A presence-only generator
cannot produce a value-defined concept, and the TODO is not partly
answered.

Two smaller things that would not alone decide it but bear on the
frame: the per-edge dead zone is a category transfer (7.2's eta
guards accumulating statistics; crit_e - q_f converges, and the dead
zone sits below the sampling noise at every n), so the trigger has no
working hysteresis at all; and Section 3's chain, which is the repair
that gives the verdict real work, is a global lattice computation
rather than a gather, which widens ruling #9's mechanism without
marking it.

WHY confident = FALSE. Round 1 named five repairs, round 2 took all
five, and I could not break any of the repaired parts -- the trigger
basis, the laminarity rule, the withdrawal of R-C, the rivalrous
chain, REBUTTAL C. That is a strong prior that a round 3 could move
this again, and the remaining defects are not obviously of a
different kind:

- 1.2 (part-type reuse) is plausibly ONE RULING: a part-concept is a
  Concept and ruling #5 says Concepts re-match, so a rule that a
  candidate bundle runs the ordinary reserved-mass comparison against
  existing part-concepts before acquiring is small, natural, and
  restores the entire claimed supply.
- 1.1 (grain) requires new graph state and is the hard one, but a
  round 3 could honestly SCOPE THE PROPOSAL TO P1 plus part-concept
  types, drop the pure-presence framing, replace Section 0's
  disjoint-evidence argument with a weaker and true one (the two
  generators differ in TRIGGER REACH -- gather reaches non-confusing
  kinds, competition does not -- which is what the measured
  trigger-gap finding actually establishes), and still be a coherent
  and useful object. That version would plausibly reach
  PARTIAL_OTHER_ISSUES_REMAIN: it addresses the deep-hierarchy stall
  and the commit-routing trigger reach, and concedes the rest.
- 1.7 is not repairable -- a presence-only basis cannot produce
  "red" -- but it is DROPPABLE. Conceding the TODO costs the document
  nothing it has actually earned.
- 1.4 and 1.6 are guard-and-schedule choices, replaceable.

WHAT I WOULD ASK THE PROPOSER TO SETTLE FIRST:
(i) For each of P2 and P3, name the SINGLE node f that has both a
background node and a per-owner stored presence tally, and show two
distinct owners with an edge to that same f. If that cannot be done
without commissioning new graph state, say so and scope the proposal
to P1.
(ii) Does 8.4 reuse part-concept types across concepts? If not, the
supply argument of Sections 9 and 12 is empty and the ruling that
would fix it should be requested explicitly.
(iii) Withdraw Section 10's red/fast/above claim on rulings #4/#7
grounds, keep the R-D reading as a reading, and say plainly that the
tex's TODO is not answered by a presence-only generator.
(iv) Re-label R-A as SUBSTANTIVE and cite abstraction draft DECISION
19 as the prior instance of the same amendment request.


==========================================================================
# Review round 3 -- ADVERSARIAL REVIEWER
==========================================================================

2026-08-06. Adversarial review of "Reification as a Cross-Concept
Generator -- Proposal, Round 3". Design analysis only; nothing run,
nothing implemented, no code written. Sources re-read for verification:
emergent-concepts.tex (Reification ll.495-498; Concept Abstraction,
Hoisting, Inheritance ll.605-615, including the separation sentence, the
hoisting bullet, and the red/above/fast TODO; fig:edge-anatomy);
research/author-rulings.md (#2, #4, #5, #6, #7, #9, #10, #11, #12, #13);
research/abstraction-mechanism-draft.md (2.1, 2.2, 2.3, 2.4, 3.1, 3.2,
4.1, 4.2, 4.3, 4.4, 7.1, 7.2, Section 8, DECISIONs 1, 2, 17, 18, 19, 21,
22); research/matching-clean-room/architecture-spec.md (E1, E2, E3, 3.4,
5.2, 7.1, 7.2, 8.1, 8.4); experiments/abstraction-experiment/
final-report.md 2.4, 3.1-3.5 and registry.md.

--------------------------------------------------------------------------
## 0. What round 3 fixed, stated first and in full
--------------------------------------------------------------------------

Round 3 takes every repair round 2's review named, and takes them
honestly rather than rhetorically. I verified each:

- THE SCOPING IS DONE, AND DONE RIGHT. (S3) is the condition my 1.1
  actually turned on, and Section 1 now states it as a condition rather
  than discovering it. P2 and P3 are out with the specific decision that
  would reverse each; F1 is out permanently. The pure-presence framing
  is withdrawn. This is exactly the settle-first item (i) I asked for.
- REBUTTAL I IS CORRECT AND IS A BETTER ARGUMENT THAN MINE. I checked
  7.3 and 8.1: the (C,K)->transform Beta is sculpted on prediction
  CONFIRM/FAIL, so it is not a presence/absence tally for the type at
  any grain, and no aggregation recovers one. That kills P2 without
  needing my ruling-#9-vs-5.2-row-3 inference, which was indeed a tier-3
  reading presented as a fact. I accept the correction and the conflict
  is properly surfaced in R-I rather than resolved unilaterally.
- REBUTTAL H IS CORRECT. Under ruling #10 Contexts re-match and are
  sculpted on re-match, so an aggregation edge does accrue absences. My
  "criteriality ~1 by construction" was wrong. P3's exclusion now rests
  on the individuation question (R-J), which is the right place for it.
- THE BACKGROUND PLACEMENT IS A GENUINE STRUCTURAL REPAIR, not a patch.
  It converts D-1 from an asymptotic trigger argument into an identity
  in the verdict, it survives an over-firing trigger, and -- the part
  that matters most -- it gives the verdict the ability to say NO on a
  node for the first time in three rounds. I verified the algebra:
  place_reif - place_flat = log( (2/3) * (1 + e^ml_pool / (e^ml_bg +
  e^ml_sep)) ), which is negative exactly when ml_pool < place_flat.
  Round 1's 1.4 ("the verdict cannot veto what the trigger proposes")
  is CURED at node grain.
- eta_e IS DELETED RATHER THAN DEFENDED, and Section 7 states the
  absence of formation hysteresis as a fact with no claim attached. My
  1.4 refinement (abstraction's eta becomes effective on the second
  co-activation because its statistic accumulates; a guard on a
  converging statistic never does) is recorded accurately.
- THE CHAIN NOW RUNS TO |M| = 2. My 1.9b is taken. Consecutive-drop
  coalitions are reachable, and the document makes no claim that the
  best closed candidate is on the greedy path.
- THE COUNTING-PASS CONSTRUCTION IS STATED, with credit. 1.10 taken.
- SECTION 9 IS THE BEST SECTION IN THE DOCUMENT. Withdrawing the
  red/above/fast claim in full, working what a gather from HUE actually
  produces (COLORED, not RED), and then handing the TODO back with a
  statement of what would be needed to answer it, is the right move and
  the analysis is correct. "The theory has exactly one vocabulary-growth
  event today, and it grows the vocabulary by BUNDLING channels, not by
  partitioning one channel's range" is a real finding independent of
  this proposal's fate.
- R-L AND R-O ARE REAL, INDEPENDENT FINDINGS AND THE DOCUMENT IS RIGHT
  TO SAY SO. I re-read 8.4 and E1. 8.4's "Firing acquires a part-concept
  P" has no match-or-acquire step anywhere in 8.4 or E2, and a
  part-concept is a Concept, so ruling #12's "no novelty decision made
  outside the comparison that decides matching" does bind it. E1's
  b_f = T - a_f against one global counter does charge every late-minted
  type an absence for all pre-existence history. Both are defects in the
  sources that the campaign should fix whatever happens here. (One
  qualification on R-L: a bundle-vs-part-concept comparison is still not
  the comparison that decides token matching, so it satisfies #12's
  spirit rather than its letter -- worth a sentence, not a problem.)
- THE ARITHMETIC I CAN CHECK, CHECKS. Section 3's five-row table
  (+1.51 / +3.38 / +5.47 / +14.4 / +3.05) is exact. The ceiling
  exp(-log(N+1)/N) gives 0.8918 at N = 30 and 0.9608 at N = 120, both as
  stated. 12*log(11) - log(121) = 23.98.

Two small corrections to the document's own statements, both in its
favour, recorded so they do not propagate:

- Section 3's sentence "pooling beats the background exactly when
  N*log(1/q_f) < log(N+1)" is INVERTED. That inequality is the condition
  under which the BACKGROUND beats pooling, which is what the very next
  line correctly concludes.
- "gain(f) -> 0" for a universal node is wrong: with ml_bg -> 0 and
  ml_pool, ml_sep -> -inf, gain -> log(2/3) = -0.405 nats, not 0. A
  universal node in N is a small COST, not a null. That strengthens the
  claim that a NO on R-G costs cheapness rather than correctness, so I
  am correcting it in the proposal's direction.

The mechanism still does not work. The reasons are new, and they are
concentrated in the one thing round 3 changed on its own initiative
rather than in response to a finding: the ADDITIVE ACTION.

--------------------------------------------------------------------------
## 1. WOULD IT WORK
--------------------------------------------------------------------------

### 1.1 FATAL: the verdict scores a structure the action does not build

This is the round's central defect and it is a direct consequence of the
repair for review 1.8.

The gain that pays the node price is

  gain(M, N) = sum over f in N of [ place_reif(f) - place_flat(f) ]

and place_reif earns its advantage over place_flat entirely from the
ml_pool branch: ONE SHARED LAW AT A PARENT, replacing the members'
separate laws. That is a description-length saving, and it is real --
but only for a structure in which the members' presence data are
thereafter explained by one chain.

Section 6 does not build that structure. "NOTHING IS MOVED AND NOTHING
IS REMOVED. The members keep every edge they held, including the edges
on N." So after formation, on channel f, the graph contains the members'
k separate presence chains AND a parent chain founded by replaying their
pooled counts. Now apply abstraction draft 4.3, which the proposal
adopts wholesale ("the machinery that already owns channel placement"):
on a committed match to node X, each observed channel sculpts the MOST
SPECIFIC EXISTING edge for X on that channel; a channel is sculpted at
an ancestor only when the child does NOT hold it. Every member holds its
edge on f. Therefore:

  THE PARENT'S POOLED PRESENCE LAW IS NEVER SCULPTED AGAIN. It is a
  frozen snapshot taken at founding, and under the tex's forgetting rule
  (ruling #6: effective evidence kappa and presence counts decay toward
  a plasticity floor, and decay is per-edge) it is a snapshot that
  DECAYS with no traffic to refresh it.

So the built structure's actual per-channel accounting is ml_sep -- the
members keep scoring with their own laws, exactly as before -- plus a
dead parent edge, plus one node price. The pooled law that justified the
purchase is never the law anything uses. The saving is not deferred; it
is never realised. Under the abstraction draft's own invariant ("the
acquired structure is literally the winning hypothesis's posterior",
2.2), the acquired structure here is the winning hypothesis's posterior
PLUS the entirety of the losing hypothesis's structure, retained and
live.

Priced in the design's own currency: the action taken has a NEGATIVE
score against the status quo it replaces -- identical laws in operation,
one extra node at log(1/p_new), one extra frozen edge set -- while the
verdict that licensed it computed a large positive one. The verdict and
the action are about different objects.

There are exactly two ways out, and the proposal takes neither:

(a) RULE THAT A COMMIT TO A MEMBER ALSO SCULPTS THE PARENT'S POOLED
    EDGE. Then the pooled law is live and the gain is real -- and
    abstraction draft Section 8's exactly-once invariant is violated by
    construction ("EVERY OBSERVATION LANDS EXACTLY ONCE, on the most
    specific existing edge for its channel... SHARED EDGES LIVE ONCE, ON
    THE PARENT. There is no child copy to double-count"). Every
    observation would land twice, the parent's criteriality would be a
    double count of its subtree, and 7.1's later placement statistics
    would run against contaminated states. Section 8 is not a
    convenience; it is the rule the draft says makes the hierarchy's
    accounting exact.
(b) MOVE THE CHANNEL AND LET DIVERGENT MEMBERS RE-EARN IT IMMEDIATELY.
    This is the destructive action round 2 took and review 1.8
    criticised -- but note that 7.1 ALREADY DEFINES the humane version
    of it, and the proposal quotes the section without using its
    procedure: at hoist, "each child's retained records on c are
    replayed prequentially against the new pooled posterior
    (leave-one-out, per 4.4). Any child whose replay clears +eta_c --
    the hairless founder -- founds its override immediately." A
    reification founding that MOVED the channel and ran that replay at
    once would keep single-counting, keep 4.1's subtraction form, keep
    updates landing correctly, and let perceptually distinct members
    re-earn their divergent value laws in the same atomic operation.
    Whether that survives review 1.8's objection is a separate argument
    -- but it is the obvious repair and the document does not consider
    it.

I want to be precise about what this finding is and is not. It is not
"additive is philosophically wrong". It is that ADDITIVE plus 4.3 yields
an inert, decaying parent, and the gain function does not describe it.

### 1.2 FATAL: the additive founding creates a state ruling #5 forbids

Ruling #5, author tier, top of the source hierarchy: "Updates land on
the most specific existing edge; A CHILD EARNS ITS OWN OVERRIDING EDGE
ONLY WHEN ITS OBSERVATIONS DIVERGE FROM THE INHERITED DISTRIBUTION."

After an additive founding, every member holds its own edge on every
channel the parent holds. In the operative vocabulary of 4.1 ("a child's
effective edge set is its own edges plus, for every channel IT DOES NOT
ITSELF HOLD, the nearest ancestor's edge") that is an override, and the
theory has no third category between "holds its own" and "inherits". So
the design's normal post-formation state is: k children each holding an
unearned override on every pooled channel, none of them having diverged
from anything.

This is not a spec-tier technicality. It is the ruling that defines what
inheritance MEANS in this theory, and the proposal's REBUTTAL J -- the
defence of the proposed separation-sentence clause "however differently
valued" -- rests entirely on the forbidden state ("the members' value
laws are untouched BY CONSTRUCTION"). The rebuttal is true of the
mechanism and the mechanism is the thing ruling #5 excludes.

The proposal does not surface this conflict, and CLAUDE.md requires
that it be surfaced rather than resolved downstream. It should become an
explicit author question: does founding a parent additively, leaving
every child holding a non-divergent copy of the parent's channel, count
as "earning an overriding edge"? A NO is a NO on Section 6 as written.

### 1.3 FATAL: R-N is either inert or it re-opens R-C, and the document
### claims the benefits of one while defending the other

R-N is marked LOAD-BEARING and correctly so: the proposal says a NO on
R-N is a NO on the proposal. Its defence against re-opening R-C is:
"R-N splits no edge: every edge in the graph, parent and child alike,
still carries a presence law and, where its species has one, a value
law. What is split is the QUESTION 7.1 asks about a channel."

Take that literally and follow it into the algebra. If nothing but the
question is split, then every edge continues to score with its OWN laws
(3.4: G_e(x) = log[w_e*(crit_e/q_f)*(St_e(x)/P0_f(x)) + (1-w_e)], with
crit_e and St_e necessarily the same edge's), every edge continues to be
sculpted by 4.3's most-specific rule, and the parent's presence law
therefore affects NOTHING: not the members' match scores (they hold
their own edges), not their sculpting, not their routing. It is
consulted by exactly one consumer, 7.1's decomposed P_c, and 7.1
computes P_c FROM RECORDS, not from the parent's edge state. So under
the literal reading the parent's pooled presence law is a write-once
decoration with no reader. That is 1.1 restated from the other side.

Give it teeth instead -- let the parent's presence law be authoritative
for the channel while the child's value law is authoritative -- and you
need (i) a scoring term that multiplies one edge's crit by another
edge's St, which is not what 3.4 computes and not what its cached
positive interval P_e and sup-gain g_e^max are functions of; (ii) an
update rule that splits ONE observation's presence half and value half
across two edges, which 4.3 does not have and Section 8's exactly-once
rule is stated in terms of whole edges; (iii) 4.1's subtraction form to
remain well-typed on a channel whose two halves live at different
depths, which is precisely round 1's 1.9 objection to R-C.

So R-N as stated buys nothing, and R-N with teeth is R-C wearing a
different label. The document's "WHY THIS DOES NOT RE-OPEN R-C" is
correct about the STORAGE (no edge lacks a presence law) and silent
about the two things that actually broke R-C: update routing and the
scoring algebra. The author cannot rule on R-N as posed, because as
posed it does not say which of the two it is.

One further problem with R-N even granting it. The parent's value law on
a presence-evidenced channel is founded by "2.4's pinned sequential
floored replay over the members' POOLED VALUES" and tagged a backoff.
On the design's target case -- perceptually distinct kinds, striders and
domes -- the pooled value distribution is multimodal and a Normal-Gamma
replay over it is a wide unimodal blob centred in the mode gap. As a
backoff it predicts, for a novel member recognised at the parent's
level, a value no member ever exhibits; and as a match candidate it is
maximally likely exactly on tokens that sit BETWEEN the kinds, i.e. on
non-members. R-N then exempts precisely this law from the statistic
(7.1's value term) that would detect it is bad. There is a strictly
better option the document does not consider: found the parent's value
law from the DECLARED NOVELTY PRIOR rather than from pooled member
values -- an honest "no value claim", which is what a presence-only
verdict actually licenses, and which does not require exempting anything
from 7.1.

### 1.4 The placement authority does not share the generator's
### hypothesis space -- an unrequested amendment

Section 0's frame rests on "a single placement authority downstream of
both". Reification's verdict places each node under a uniform prior over
THREE placements (background, separate, pooled). 7.1's P_c is a TWO-way
statistic (ml_pool vs ml_sep child-by-child) and abstraction's H_part is
a two-way per-channel mixture (2.2, DECISION 2). There is no background
placement anywhere in the authority.

Consequences, both live:

- A channel that reification's own verdict would assign to BACKGROUND
  can be hoisted to a parent by 7.1, because 7.1 never asks whether the
  world's base rate already explains it. The round's headline selectivity
  repair does not survive contact with the machinery that owns
  placement.
- Symmetrically, 7.1's devolve side never devolves a channel on the
  grounds that it has become universal, so a reification parent can
  persist indefinitely on channels that carry no information.

Extending 7.1 (and, for consistency, 2.2's H_part) to a three-way
per-channel placement is a substantive amendment to the abstraction
draft, with numeric consequences for every abstraction verdict already
designed. The proposal needs it and does not ask for it. Marked as an
UNREQUESTED amendment, which is the constraint the task set.

### 1.5 The trigger is threshold-free, and round 3 converted it into a
### ratchet

THE FORM. I could find no smuggled cutoff. "For each feature type
observed this episode" is an event condition. crit_(C,f) > q_f is a sign
test between two Beta posterior means, both self-measured, and it is the
tex's own named statistic read as a comparison (R-G, properly marked).
On the letter of the constraint, round 3 passes -- better than round 2,
which still had eta_e.

THE CONSEQUENCE, WHICH IS WORSE THAN ROUND 2'S. Demoting the trigger to
a schedule means the same gather from the same node is re-evaluated at
EVERY episode in which the node is observed, forever, with no memory of
prior refusals, no dead zone (Section 7 concedes this), and no
fresh-evidence rule at formation (7.2's rule governs reversals only).
Meanwhile the statistic being tested drifts monotonically upward: for
k members with n observations each and negligible background,
gain per node ~ log(1 + exp( k*log(n+1) - log(k*n+1) )) grows like
(k-1)*log n without bound. So for ANY closed candidate whose background
term does not dominate, the gain crosses ANY fixed price eventually, and
the schedule guarantees the crossing is observed.

That is a ratchet: unboundedly many chances to say yes, one yes is
sufficient, and the yes is undone only by a separate statistic that must
clear a dead zone the formation side does not have. Round 2's converging
statistic at least gave O(log n) up-crossings; round 3's replaces that
with one evaluation per episode. Section 2 presents (a), (b), (c) as
three fixes; (b) and the schedule together are a regression on the axis
the campaign's measured record cares about most (final-report 3.5:
reversible wrongness compounds faster than the correction machinery
runs). Formation here is not a decision the evidence forces; it is a
deadline the evidence eventually meets.

TWO SMALLER TRIGGER PROBLEMS.

(i) THE SIGN FILTER'S SELECTIVITY IS ANTI-CORRELATED WITH WHERE IT IS
NEEDED. 5.2 row 2 founds a feature edge at (2, 1+m_inst), so crit at
first sight is ~2/3. Any node with q_f < 2/3 -- which in a rich
extractor vocabulary (E2: primitive V ~ 10^2-10^3) is most nodes, and is
by construction every node the design targets -- admits EVERY holder on
its first observation. The filter prunes only holders of COMMON nodes,
which Section 3's background placement then rejects for free. So C-1's
mitigation ("s is the count of concepts sharing a comparatively rare
node rather than the ontology") does not follow: rarity is a statement
about how often the node appears in the WORLD, not about how many
concepts hold it. A part type on 3 percent of tokens can be held by
every wheeled or limbed kind in the ontology, and all of them pass.

(ii) THE ENUMERATION SILENTLY INHERITS THE ACTIVE-EDGE FILTER. Section 2
enumerates S(f) from "the type's postings in 3.4's per-type structure".
3.4 posts only ACTIVE edges (E3: active iff w_e >= 1/2). Round 3
deliberately abandoned w_e as a basis, but it has re-entered through the
access path. This matters most exactly where the proposal claims its
best win: D-5's starved loser has never had a committed match, so its
w_e has never been Bayes-updated and sits at its birth value pi_f -- the
type-level confirmation rate of one-shot edges -- which may be below 1/2
in any cluttered world, in which case the loser is not posted and the
gather cannot see it. Either the enumeration is over postings (and D-5
carries an unstated provenance dependency) or it is over all edges
regardless of activity (and it is a different access path than the one
cited). The document should say which.

### 1.6 The verdict cannot see disconfirming structure, and its veto is
### capped at 0.405 nats

N is the INTERSECTION of the members' unexplained diagnostic sets. A
node that member A holds and member B lacks is not scored as evidence
against the grouping; it is simply not in N. So the only disconfirming
evidence the verdict can ever see is WITHIN-node absences (m_C > 0) on
nodes all members hold -- a second-order quantity that the D* filter
already selects against, since a member with many absences has low crit
and is less likely to pass crit > q.

Quantitatively the asymmetry is stark. Per node the gain is bounded
BELOW by log(2/3) = -0.405 nats (the placement tax), and unbounded
above, growing like (k-1)*log n. So no amount of per-node
disconfirmation can outweigh a handful of confirmations, and unshared
structure -- the thing that makes two kinds different kinds -- is
invisible by construction.

The proposal can answer that this is the design commitment: reification
groups on shared structure and is deliberately blind to unlike
structure. Accepted as a commitment. But then Section 12's residual
("reification may found a parent where abstraction, given value
evidence, would have refused one") is understated. It is not a
possibility; it is the operating regime. Any two concepts sharing any
node rarer than 2/3, with enough observations, get a parent, no matter
what else is true of them. Section 12's mitigation (it cannot fire a
merge) bounds the damage class, not the rate, and the rate is now
governed by the ratchet of 1.5.

### 1.7 The three-level example does not go through -- when worked, it
### produces a LADDER

Round 3 has no worked three-level example. Section 11 retracts round 1's
and replaces it with an assertion ("Reification addresses it exactly in
worlds with presence structure") plus a citation of abstraction draft
3.2's Dogs/Cats case. So I worked it, on the document's own rules
(Section 4's D* with the ancestor exclusion, Section 5's L-a/L-b,
Section 6's additive founding), with fur/limbs standing for a supply
that R-L and R-O have restored.

  STEP 1. Dogs and Cats are roots holding fur. S(fur) = {Dogs, Cats},
  both roots, L-a founds MAMMALS as a new root. Level 2 achieved. Dogs
  and Cats KEEP their fur edges (additive), and fur leaves their D* by
  the ancestor exclusion. So far so good, and the self-limiting argument
  works.

  STEP 2. Horses arrives as a root holding fur. D*(Dogs) no longer
  contains fur; D*(MAMMALS) does (MAMMALS holds it and has no ancestor);
  D*(Horses) does. So S(fur) = {MAMMALS, Horses}. BOTH ARE ROOTS. L-a
  fires: a NEW ROOT is founded over MAMMALS and Horses.

  (The same thing happens under Section 2's version of the enumeration,
  which omits the ancestor exclusion -- Section 2 and Section 4 define
  S(f) differently, which is its own small defect -- because Section 5
  then lifts Dogs and Cats to their nearest common frame, MAMMALS, and
  you arrive at the same M.)

  STEP 3. Each further mammal kind repeats step 2. After ten kinds you
  have a ten-deep left-spine chain of two-child parents, ordered by
  arrival, not a MAMMALS node with ten children.

Check that it clears the price: with MAMMALS' frozen fur tally at
n = 120 and Horses at n = 10, d = log(121) + log(11) - log(131) = 2.32,
so the per-node gain is ~2.0 nats and two or three shared nodes clear a
3-nat price. It forms.

The reason is structural and simple: THE ADMISSIBILITY RULES HAVE NO
ADOPTION CASE. L-a covers roots; L-b covers a subset of one parent's
existing children; the natural action -- attach a new member as an
additional child of the existing parent -- is not in the design. The
abstraction draft has adoption (5.3, root-parent pairs, "adoption
dominates H_part"), but that is the confusion generator's verdict and
reaching it requires the co-activation the gather exists to substitute
for.

Three consequences, all bad and none acknowledged:

- The answer to the deep-hierarchy stall is a chain whose levels encode
  ARRIVAL ORDER, not shared structure. That is a sharper version of
  final-report 3.5's "record-route hierarchy theater" than the proposal
  files under Section 13 item 6.
- 4.1's inheritance walk assumes bounded depth. A ladder of depth O(new
  kinds) is not bounded, and every match at a leaf walks it.
- Every rung is a new Concept, and under ruling #11 a new Concept enters
  contexts through fresh Relationship nodes. So reification's
  contribution to the context flood is proportional to the ladder depth,
  which makes Section 13 item 2's "unaffected... the half that hurts is
  unaffected" an understatement rather than a concession.

This is repairable (import 5.3's adoption as a third admissibility case)
and that bears on my confidence below. It is not repairable by
argument, and as specified the design does not build the levels it
exists to build.

### 1.8 The probe world's arithmetic does not hold at the boundary it
### cites

Section 11's only quantitative claim: "with a shared channel present on
k = 12 members at n = 10 observations each and a world rate below the
derived ceiling (q < ~0.96 at N = 120), the gain is 12*log(11) -
log(121) = +23.98, minus the log(3/2) placement tax, about +23.6 nats
per node against a ~3-nat price."

The two derived quantities are being combined in a way that cannot be
right, because the ceiling is BY DEFINITION the q at which pooling ties
the background, i.e. where the gain is approximately zero. Computing the
full three-placement gain at k = 12, n = 10:

  q = 0.50  ->  +23.57 nats per node   (the quoted regime)
  q = 0.79  ->  +22.94
  q = 0.90  ->   +7.44
  q = 0.96  ->   +0.34               (the cited ceiling)
  q = 0.99  ->   -0.38

So the stated +23.6 requires q well below 0.79, not "below 0.96", and at
the cited boundary the gain is seventy times smaller than claimed --
0.34 nats per node, needing nine or more shared nodes to clear a 3-nat
price rather than one. The probe world is still constructible; the
sentence describing it conflates "beats the background" with "gains
23.6", and the ceiling it cites is the wrong number to quote next to
that gain. The document's closing line -- "the arithmetic is not the
hard part" -- is the one place in three rounds where the arithmetic is
the part that is wrong.

### 1.9 The tex's hoisting bullet is an unmarked conflict

The tex, Concept Abstraction subsection: "WHEN A NEW LEVEL OF CONCEPT IS
CREATED, it hoists up the common contexts, feature groups, and
transforms -- ADDING THEM TO THE NEW PARENT CONCEPT AND REMOVING THEM
FROM THE COMMON CONCEPTS." The subject is "a new level of concept", not
"abstraction"; and the Reification bullet two subsections earlier says
reification "create[s] new parent Concepts", i.e. new levels.

Section 6's additive founding does the opposite of the bullet's second
clause, deliberately. Section 14's note to the author says only that the
proposed R-A text "does not move" hoisting and inheritance out of the
Abstraction subsection. That is not the same as telling the author that
the tex's hoisting bullet, read as written, would require a reification
parent to hoist-and-remove, and that adopting Section 6 requires ruling
the bullet abstraction-scoped. Under the source hierarchy the tex wins,
so this is a tex amendment, and it is the one the round's central change
depends on. It should be a numbered AMENDMENT, not a note.

(For the record, R-A itself is now correctly labelled SUBSTANTIVE with
DECISION 19 cited, per my 1.12a. That part is taken.)

### 1.10 Cost

The per-gather bound O(s^2 * d) is defensible now that the counting-pass
construction is stated; I re-checked it and it holds. Three things the
document does not price:

- REPETITION. Cost is not per gather, it is per gather per observed type
  PER EPISODE, forever, including for candidates that were refused in
  every prior episode. There is no memoisation, no refusal cache, and no
  onset condition. This is the O(ticks * N_c) shape round 1's 1.12c
  warned about, now adopted deliberately as the price of completeness.
  It should be stated as such.
- s IS NOT BOUNDED BY RARITY (1.5(i)). The document's two informal
  bounds on s both go through the D* filter, and the filter does not
  prune holders of rare nodes.
- THE SELF-LIMITING ARGUMENT IS WEAKENED BY 1.7. "The ancestor exclusion
  shrinks the table monotonically as the hierarchy deepens, so the
  mechanism eats its own cost driver" is true per member, but the ladder
  keeps re-introducing a top node whose D* is unrestricted, so the
  shrinkage does not compound the way C-1 assumes.

C-2's recommendation (uncapped, measure it) remains right.

### 1.11 Evidence basis against the campaign's behavioral finding

The task asks whether the evidence basis is sound given the campaign's
behavioral-evidence findings. It is the weakest basis in the design
space, and the document's Section 13 item 7 disposes of the question too
quickly ("MITIGATED AT BEST, and only for P2, which is now out of
scope").

The measured record says: behavioral evidence separates kinds and
feature evidence does not (F13's +160..+162 nats behavioral against
-70.6 nats feature), and the built hierarchy's kind recovery loses to
appearance clustering 14 of 14 cumulatively (K7). Reification's basis is
PRESENCE ONLY -- a strict subset of the feature evidence that already
lost, with the values dropped and the behavior never consulted. Nothing
in round 3 argues that the presence sub-channel is better-behaved than
the feature evidence as a whole; Section 12 concedes the reverse
("reification acts on less evidence about the same channels").

The honest defence available -- and the document half-makes it -- is
that reification is not trying to recover kinds; it is trying to found a
node whose only claim is that its members share structure, and it defers
every kind-like claim to 7.1. That defence works only if the founding is
cheap and inert. Per 1.1 and 1.2 it is inert but not cheap: it costs a
node price, a ladder rung, a context-tier entry, and a state ruling #5
forbids.

--------------------------------------------------------------------------
## 2. WHAT WOULD IT FIX
--------------------------------------------------------------------------

### 2.1 Deep-hierarchy stall (kinds -> super-kinds -> "creature")
### VERDICT: ENABLES A FIX ELSEWHERE. Not fixed. The reach argument is
### sound; the level-forming behavior is a ladder and the founding is
### inert.

What survives all three rounds, and I have not been able to break it in
any of them: A GATHER FROM A SHARED NODE REACHES CONCEPTS THAT NEVER
COMPETE. That is exactly the measured trigger-gap -- the built trigger
is CONFUSION, and two perceptually distinct kinds never confuse -- and
it is what abstraction draft 3.2 and DECISION 19 independently name as
the missing generator. Round 3's Section 12(i) states it in its correct
and modest form. If the author commissions anything out of this campaign,
this is the part with a mechanism-level argument behind it.

Everything downstream of the reach fails as specified:

- The supply is conditional (R-L + R-O) for the case that matters --
  part-concept presence, the thing that would make "creature" a
  shared-structure grouping over striders and domes. The document says
  so plainly. "Today: unreachable" is the correct entry.
- Where supply exists, the levels produced are an arrival-ordered ladder
  (1.7), not kinds -> super-kinds.
- The parent produced is inert and decaying (1.1), holds a value law
  nobody's evidence supports and that is exempted from the test that
  would catch it (1.3), and leaves every member in a state ruling #5
  forbids (1.2).

So: the generator's REACH addresses the stall; the generator's ACTION
does not yet build anything that deepens a hierarchy correctly.

### 2.2 The pure-feature / relation / transform TODO ("red", "above",
### "fast")
### VERDICT: UNAFFECTED, correctly and completely withdrawn.

Section 9 is right, its analysis of what a gather from HUE actually
produces is right, and handing the TODO back with a specification of
what would answer it is more useful than a patch would have been. My
1.7 from round 2 is fully discharged. Two notes:

- The constructive pointer (whatever answers the TODO must read VALUES,
  so the natural candidate is a three-way test whose H_pool wins on ONE
  channel across otherwise-unlike concepts) is the right next place to
  look, and it belongs in the abstraction draft's open list rather than
  here.
- R-D is now correctly reduced to a question about what the tex means,
  with the supporting argument withdrawn. That is the right disposition.
  Its ruling-#12 sub-question (is a structure-level acquisition outside
  the token-matching comparison forbidden by #12's letter, and if so how
  does the tex's own Reification bullet survive it?) is a real question
  the author owes an answer to independently of this proposal.

### 2.3 Commit-routing tier-1 formation deadlock (final-report 3.1;
### author queue 1)
### VERDICT: NOT FIXED, and honestly declared NOT FIXED -- but the route
### it does offer has a defect the document does not name.

D-5's structural core survives a third reading: reification reads the
winner's sculpted edges plus the loser's founding-state edges, so it
needs no runner-up monitor stream and is not blocked behind the routing
deadlock. Round 3 also prices the narrowing I asked for in review 2.3
(only comparatively rare shared nodes nominate; the measured world has
none, so the route is empty there). Both are correct and creditable.

What the document does not say:

- THE ROUTE DEPENDS ON THE STARVED CONCEPT BEING IN THE INDEX (1.5(ii)).
  A concept that never wins a commit never updates w_e, so whether its
  edges are posted at all is decided by the birth value pi_f. If they
  are not posted, the gather cannot see the loser and D-5 is empty for a
  second, independent reason.
- THE STRUCTURE IT WOULD FORM IS BUILT ON ONE-SIDED EVIDENCE, which is
  the exact thing the campaign's honest selector was installed to
  refuse. Work it: winner at large n, loser frozen at its founding (2,1)
  i.e. one real observation, gain per node -> log 3 - log(3/2) = 0.69
  nats, so five shared rare nodes clear a 3-nat price. The arithmetic
  correctly reflects the loser's weak evidence -- I am not accusing the
  design of building from noise -- but the resulting parent has a child
  with one observation, and reification has no starved-fire cap, no
  certification, and (Section 7) no formation hysteresis. Final-report
  3.1's own summary of the two failure modes applies: "The old permissive
  build would have built a parent here out of noise; the honest build
  builds nothing at all. Both are wrong." This route is a third position
  between them, and the document should say which one it is nearer.

### 2.4 Context acquisition flood (final-report 3.2; author queue 12)
### VERDICT: UNAFFECTED, TRENDING WORSE -- and more so than the document
### admits.

Section 13 item 2 is correct as far as it goes (the helping half is out
of scope pending R-J; the hurting half is unaffected), and the
acceptance of my 2.4 correction about ruling #10's obligation is
accurate. What is new in round 3 is that the ladder of 1.7 manufactures
a new Concept per arriving kind per shared node set, and under ruling
#11 each new Concept enters contexts through fresh Relationship nodes --
which is the cold-start chain the flood was convicted as. The coupling
is now quantitative rather than speculative: ladder depth is a direct
multiplier on the flood's input rate.

### 2.5 Verdict attrition and dissolution over-fire (final-report 3.3;
### Q-4; author queue 10)
### VERDICT: UNAFFECTED by exemption, and the formation side is worse
### than round 2.

Section 13 item 3's self-assessment remains correct and I would not
improve it. The one thing to add: the exemption cuts both ways, and
round 3's schedule (1.5) removes the last rate limit the formation side
had. A route that is exempt from attrition, has no formation
hysteresis, no certification, no fresh-evidence rule at formation, and
re-evaluates every candidate every episode forever, is maximally
permissive by construction. The three mitigations named (cannot fire a
merge; must beat every rival on its chain; additive and reversible) are
real, but the second is a comparison among rivals rather than against
doing nothing, and the third is the property that 1.1 shows makes the
formation pointless in the first place.

### 2.6 Transfer handoff (final-report 3.4; author queue 11)
### VERDICT: UNAFFECTED. Nothing in round 3 changes it.

REBUTTAL C stays verified: (C,K)->transform edges are pure
PresenceEdges, 7.1 selects T* by their smoothed criteriality and asserts
T*'s own deltas, so an inherited participation edge returns the same
predictive object as an own one. With P2 out of scope a reification
parent holds no transform structure at all, so the question is moot in
practice as the document says. The three open pacing questions apply
unchanged.

### 2.7 Summary table

  deep-hierarchy stall ........ ENABLES A FIX (reach); NOT FIXED
                                (ladder 1.7, inert founding 1.1)
  red / above / fast .......... UNAFFECTED; correctly withdrawn (2.2)
  commit-routing formation .... NOT FIXED (declared); route narrower
                                still, with an unnamed index
                                dependency and a one-sided-evidence
                                profile (2.3)
  context flood ............... UNAFFECTED, trending worse; the ladder
                                is a direct multiplier (2.4)
  verdict attrition ........... UNAFFECTED by exemption; formation side
                                regressed by the schedule (2.5)
  transfer handoff ............ UNAFFECTED (2.6)

--------------------------------------------------------------------------
## 3. VERDICT
--------------------------------------------------------------------------

NOT_THE_SOLUTION. confident = FALSE.

WHY NOT_THE_SOLUTION. Round 3 clears the scoping, typing and honesty
findings of round 2 completely, and its background placement is the
first genuinely load-bearing improvement any round has made to the
verdict. But the change it made on its own initiative -- the additive
action, introduced to answer review 1.8 -- breaks the correspondence
between what the verdict scores and what the mechanism does. The gain
that pays the node price is the description-length saving of replacing
the members' separate presence laws with one shared law; the action
replaces nothing, so under 4.3's most-specific-edge rule the parent's
pooled law is never sculpted again, decays under the tex's forgetting
rule, and is read by no consumer that matters. Ruling it live instead
violates abstraction draft Section 8's exactly-once invariant. Either
horn is fatal to Section 6 as written (1.1).

The same change puts every member in a state ruling #5 forbids -- a
non-divergent child holding its own copy of an inherited channel -- and
REBUTTAL J, the defence of the proposed separation-sentence clause,
rests on exactly that state (1.2). R-N, marked load-bearing and
correctly identified as fatal-if-refused, is not answerable as posed: on
its literal reading it changes nothing and the parent's presence law has
no reader; given teeth it requires split update routing and a cross-edge
scoring term, which is R-C's algebra under a new name (1.3). And the
"single placement authority downstream of both" does not share the
generator's three-way hypothesis space, so the background placement --
the round's headline repair -- evaporates at the first 7.1 evaluation
(1.4).

Independently of the action, the mechanism does not build the levels it
exists to build. Worked on the document's own admissibility rules, the
three-level case yields an arrival-ordered ladder of two-child parents,
because L-a and L-b contain no adoption case and the natural action
(attach a new member to the existing parent) is unreachable without the
co-activation the gather exists to replace (1.7). And the schedule that
replaced the trigger converts a converging statistic with O(log n)
crossings into an unbounded per-episode retry against a monotonically
growing gain, which makes formation eventually certain rather than
evidence-forced (1.5).

Smaller, but on the record: the probe world's headline number is right
only far inside the region and is off by ~70x at the ceiling it is
quoted against (1.8); and the tex's hoisting bullet ("removing them from
the common concepts"), read as written, applies to any new level and
therefore to reification's, which makes Section 6 an unmarked tex
amendment (1.9).

WHY confident = FALSE. Three rounds, three sets of named repairs, three
times the proposer took them and the document improved materially. The
same is true of the defects above: none of them is of a different kind
from the ones that were repaired, and for the two central ones the
repair already exists in the sources.

- 1.1/1.2/1.3 have one joint repair the document quotes without using:
  7.1's HOIST PROCEDURE. Found the parent by MOVING the channel and
  running 7.1's prequential leave-one-out replay for every member in the
  same atomic operation, so any member whose values diverge founds its
  override immediately (7.1's hairless-founder path, verbatim). That
  keeps single-counting, keeps 4.1's subtraction form, keeps updates
  landing where 4.3 says, keeps ruling #5's earning condition satisfied
  (the overrides are earned by replay, at founding), makes the gain
  describe the structure actually built, and delivers "shared structure
  however differently valued" as an outcome rather than as an exemption
  -- without R-N at all. It re-exposes review 1.8's objection (a
  presence verdict moving a value-bearing channel), which would then
  have to be met head-on rather than sidestepped; but round 3 has two
  new tools for that argument it did not have when 1.8 was written (the
  background placement, and the immediate-override replay). I cannot
  predict how that argument comes out, which is precisely why I am not
  confident.
- 1.7's ladder is one admissibility case: import abstraction draft 5.3's
  adoption as a third branch alongside L-a and L-b, so a gather over
  {existing parent, new root} adopts rather than stacks. Small, and
  taken from designed machinery.
- 1.5's ratchet is a schedule choice: fire on onset (with the dormant-
  edge gap accepted and stated) or require the winning gain to exceed
  the price by a self-measured fluctuation of the gain itself, which is
  7.2's construction applied to a statistic that actually accumulates.
- 1.4 is an amendment request the proposer can simply make.
- 1.8 and 1.9 are corrections, not defects.

A round-4 document that founded parents by 7.1's own hoist procedure,
added adoption, and fired on onset would be a materially different
mechanism from all three rounds so far, and I cannot rule out that it
clears to PARTIAL_OTHER_ISSUES_REMAIN. What it would still not do is
answer the tex's TODO (correctly conceded), fix the context flood, fix
attrition, or demonstrate anything on the campaign's flagship world --
so PARTIAL is the ceiling, not FIXES_ABSTRACTION.

WHAT I WOULD ASK THE PROPOSER TO SETTLE FIRST:
(i) Under 4.3's most-specific-edge rule, WHICH EDGE DOES A MEMBER'S NEXT
observation of a pooled channel sculpt, and what reads the parent's
pooled presence law? If the answer is "the member's own edge" and
"nothing", say so, and either withdraw the gain function or withdraw the
additive action. If the answer is "both edges", state the exception to
abstraction draft Section 8 as an amendment.
(ii) Does the additive founding leave every member holding an overriding
edge it has not earned (ruling #5)? Surface the conflict for the author;
do not resolve it here.
(iii) Work the three-level case on the document's own L-a/L-b rules, with
a third kind arriving after the first parent exists, and say whether the
result is a parent with three children or a chain of two-child parents.
If it is a chain, ask for adoption.
(iv) State the price of the schedule: one evaluation per observed type
per episode, forever, against a gain that grows without bound in n.

==========================================================================
# Review round 4 -- ADVERSARIAL REVIEWER
==========================================================================

2026-08-06. Adversarial review of "Reification as a Cross-Concept
Generator -- Proposal, Round 4". Design analysis only; nothing run,
nothing implemented, no code written. Every number below is arithmetic on
the theory's own conjugate forms and was computed, not asserted.

Sources re-read for verification: emergent-concepts.tex (Reification
ll.495-498; Concept Abstraction, Hoisting, Inheritance, including the
separation sentence, the hoisting bullet, the "transforms can be
abstracted to concepts" bullet, and the red/above/fast TODO);
research/author-rulings.md (#2, #4, #5, #6, #7, #9, #10, #11, #12, #13);
research/abstraction-mechanism-draft.md (2.2, 3.1, 3.2, 4.1, 4.3, 4.4,
5.3, 7.1, 7.2, 7.3, Section 8, Section 10.3, DECISIONs 6, 9, 17, 18, 19,
25); research/matching-clean-room/architecture-spec.md (E1, E2, E3, 3.4,
5.2, 7.1, 7.3, 8.1, 8.4); experiments/abstraction-experiment/
final-report.md 3.1-3.5, 4.5 and registry.md.

--------------------------------------------------------------------------
## 0. What round 4 fixed, stated first and in full
--------------------------------------------------------------------------

Round 4 takes review 3's central finding and redesigns around it rather
than defending. Verified, each:

- 1.1 IS CURED, AND CURED CORRECTLY. The moving action is review 3's
  option (b) executed as specified. Under 4.3's most-specific-edge rule an
  inheriting member does not hold the channel, so its next observation
  sculpts the parent's edge exactly once; Section 8's exactly-once
  invariant holds with no exception requested; the parent's pooled law is
  live and decays against live traffic (ruling #6). The answer to
  settle-first item (i) is right.
- 1.2 IS CURED BY CONSTRUCTION. Every override in the post-formation state
  is founded by 7.1's leave-one-out prequential replay clearing +eta_c,
  which IS 4.4's formalization of ruling #5's earning condition. REBUTTAL
  J is withdrawn along with the state it defended. This is the right
  disposition and the process criticism is accepted rather than argued.
- 1.3 IS CURED BY WITHDRAWAL. R-N is gone, the two-horned argument is
  accepted, and the multimodal-blob objection is answered by scope rather
  than by patch. On a pure-presence channel there is genuinely no value
  law to found, so the objection has nothing to attach to.
- ml_real DESCRIBES A REAL OBJECT AND THE SHATTER FLOOR IS A GENUINE
  PROPERTY. |I(f)| <= 1 gives ml_real = ml_sep identically and hence
  gain(f) = log(2/3) = -0.405 exactly. I verified it. It is the first
  device in four rounds that prevents the design from buying a parent with
  structure it is about to fragment, and REBUTTAL R4-3 is correct that my
  round-3 sentence ("any two concepts sharing any node rarer than 2/3 get
  a parent") does not survive it as stated.
- 1.5(i), 1.5(ii), 1.8, 1.9, 1.10, 1.11 ARE TAKEN HONESTLY, including the
  ones that cost the design something (the rarity bound withdrawn; C-0
  named as a regression the round introduced; the probe-world table
  adopted verbatim; the S(f) discrepancy repaired by deletion; the
  provenance dependency on 3.4's postings stated and offered to the author
  as R-R rather than buried).
- THE ARITHMETIC I RE-CHECKED, CHECKS. Section 3's saving table
  (+1.51 / +3.38 / +5.47 / +14.4 / +3.05) is exact; the ceiling
  exp(-log(N+1)/N) is exact; the corrected probe-world table is exact; the
  starved-loser limit log 3 - log(3/2) = 0.6931 is exact.
- THE FRAME SECTION IS BETTER THAN THE MECHANISM IT DEFENDS. Section 12's
  concession -- "the honest description of round 4 is 'abstraction's
  verdict and action, with a background placement, driven by a
  gather-side generator and restricted to pure-presence channels'" -- is
  the most useful sentence in the document and I return to it in Section 3
  below.
- THE PRICE OF THE NARROWING IS STATED UP FRONT AND NOT SOFTENED: with no
  amendment, reification forms nothing. That is the correct thing to say
  and it is said in the first section rather than the thirteenth.

Round 3's fatal findings are therefore all discharged. The mechanism still
does not work, and -- as in every prior round -- the new fatal defects sit
in what the round changed on its own initiative: L-c, and eta_G.

--------------------------------------------------------------------------
## 1. WOULD IT WORK
--------------------------------------------------------------------------

### 1.1 FATAL: L-c prices adoption against a baseline that no longer
### exists, over-stating the gain by ~8x, with no node price to absorb it

This is the round's central defect and it is the direct consequence of the
repair for my 1.7.

Under L-c the gain is "scored against the same three placements with
M = P's existing children plus the adoptees", and "no node price is paid,
because no node is created". Both halves are individually defensible.
Together they are not, because ml_sep over M is not the status quo for
L-c. Under the MOVING action, P's existing children do not hold their own
edges on f -- that is the whole point of Section 6 -- so the "each member
keeps its own law" placement is not an alternative the world could return
to. It was already litigated and paid for when P formed.

The live alternatives for an adoption are exactly two: (i) P's children
stay pooled and the adoptee keeps its own law, or (ii) everything pools.
Worked on the document's own conjugate forms, with MAMMALS holding nine
children at n = 10 each and a tenth kind arriving with n = 10, one
all-presence node:

  status quo   log ML_Beta(90,0) + log ML_Beta(10,0)  = -6.909
  adopted      log ML_Beta(100,0)                     = -4.615
  TRUE INCREMENTAL SAVING OF ADOPTION                 = +2.294 nats

  Section 3's formula, M = ten members
  ml_sep  = 10 * log ML_Beta(10,0) = -23.979
  ml_real = log ML_Beta(100,0)     =  -4.615
  d = 19.364,  gain = log(1+e^d) - log(3/2) = +18.958 nats

The document's L-c gain is EIGHT TIMES the structural improvement it
licenses. The excess is precisely the pooling saving of P's existing
children, re-earned once per adoption, forever. And it GROWS WITH |P's
children|: the more children a parent already has, the larger the
phantom gain for admitting the next one. That is exactly backwards --
adoption should get harder to justify as the pool matures and the marginal
member adds less, and under this formula it gets monotonically easier.

Now compose that with the second half. Under L-a and L-b the node price
log(1/p_new) is the design's only structural cost and it is a real guard;
my round-3 arithmetic and the document's own Section 3 both turn on it.
L-c deletes it. So the round's headline repair converts the design's
most common formation event -- every kind after the first two, by the
document's own STEP 3 -- into a price-free decision made on an eightfold
over-stated gain, guarded only by eta_G, which 1.2 below shows is not a
guard.

Concretely, on the document's own worked world: a root that shares ONE
hoistable node with MAMMALS is adopted. N is the INTERSECTION of D* over
M, so a root holding {limb} and nothing else, with MAMMALS holding {fur,
limb}, yields N = {limb}; fur is not in N, is not scored, and the adoptee
inherits it. Review 1.6's intersection blindness -- which round 4 accepts
as a design commitment -- is benign when the action is "found a new parent
holding only N". Under L-c it is not benign: adoption imposes P's ENTIRE
effective structure on the adoptee (ruling #5: children inherit all
structure), including every channel the verdict priced at zero because it
could not see it.

This is not the machinery R-Q claims to import. Abstraction draft 5.3's
adoption is scored as log ML_part -- "both pool the same channels (I's
evidence against P's SUBTREE UNION) and two-chain the same divergent
ones". ML_part is over ALL channels, and 7.1's hair account is explicit
that a non-holder's records on a pooled channel are ABSENCE observations
that "score against the pooled presence posterior the holders have driven
up, AND COST". That absence term is exactly what makes 5.3's adoption safe
against the robot-joins-MAMMALS case, and it is exactly what round 4's
intersection-only N deletes. R-Q says "the machinery is designed; what
needs ratifying is running it under reification's verdict rather than
abstraction's". Running it under reification's verdict IS the deletion of
the term that makes it safe. That should be the amendment's headline, not
its unstated consequence.

Two smaller consequences of the same import, for completeness. (a) 5.3's
adoption is one branch of a FOUR-hypothesis argmax including S_pool
(I folds entirely into P). L-c takes one branch and runs it alone, so a
root whose structure is wholly contained in P's is adopted as a redundant
child rather than merged -- churn that Section 6's dissolution then has to
clean up, on the campaign's measured over-firing dissolution. Section 12's
"reification structurally cannot fire a MERGE" is true and is now a cost,
not a bound on damage. (b) 5.3 defines adoption for "an existing root
INDIVIDUAL I"; L-c applies it to roots that may be kinds with their own
subtrees, which pulls a whole subtree under P on an intersection-scored
verdict. Unremarked.

REPAIRABLE? Yes, and the repair is stated in the sources: score L-c as
5.3 scores it, over the adoptee's records against P's whole effective
structure. But that reintroduces valued channels into the verdict, which
breaks (S4), which is the load-bearing scope decision of the entire round.
See Section 3.

### 1.2 FATAL: eta_G is not 7.2's construction, and under either reading
### it fails in the exact case the document builds it for

7.2 defines eta, verbatim: "eta = the RUNNING MEAN ABSOLUTE PER-ENCOUNTER
INCREMENT of the statistic it guards, measured on that pair/channel's own
history". Section 2 defines eta_G as "the self-measured STANDARD DEVIATION
of gain(M, N) across the candidate's own evaluations since the last change
to M". Those are different statistics of different objects: 7.2 measures
the size of a typical STEP; eta_G as written measures the spread of the
LEVELS. On an accumulating statistic -- which is the document's own reason
for believing eta_G is legitimate where eta_e was not -- the spread of the
levels is dominated by the TREND, not by the fluctuation. So the document
either (a) means 7.2's construction, in which case it is misdescribed and
1.2a below applies, or (b) means what it says, in which case it is a NEW
statistic under 7.2's name and 1.2b applies. Neither is stated, and 7.2's
"no NEW tuned constants: the one-fluctuation width multiplier (1x the
running increment) is itself an inherited spec convention" does not cover
a statistic 7.2 does not define.

1.2a, THE FAITHFUL READING. Take eta_G = mean |delta gain| per evaluation.
The document's own answer to my direct question about commit-routing
(Section 13 item 1) is: "a candidate whose gain rests on one observation
has a gain fluctuation of the same order as the gain, so it does not
clear." That is false, and it is checkable. Work the starved-loser
candidate: winner at n observations, loser frozen at its founding (2,1),
i.e. one real observation.

  n = 10      gain/node = 0.6360
  n = 100     gain/node = 0.6866
  n = 1000    gain/node = 0.6925
  n = 10000   gain/node = 0.6931      limit log 3 - log(3/2) = 0.6931

The gain does not grow here; it CONVERGES, and fast -- the per-observation
increment falls off like 1/((n+1)(n+2)). So eta_G decays to zero like
1/n^2 while the gain sits permanently at 0.693 per node. With the
document's own five shared rare nodes, gain - price = 3.466 - 3.0 = 0.466
nats sitting above an eta_G that is heading to zero. THE ROUTE FIRES. The
document's claim that eta_G damps it is the opposite of what its own
construction does, and the confusion is precisely the one flagged above:
a fluctuation is a per-step quantity, and "the gain rests on one
observation" bounds the LEVEL, not the STEP.

1.2b, THE LITERAL READING. Take eta_G = sd of the gain levels since M last
changed. Then it is not a fluctuation scale at all: for a monotone ramp
from 0 to G it is approximately 0.29*G, so the formation condition
degenerates to gain > ~1.4 x price -- a multiplicative discount on the
price whose value is set by the SHAPE OF THE EVALUATION HISTORY WINDOW,
which nothing in the design specifies. A cutoff whose numeric strictness
is an artifact of how many times the memo happened to let the candidate be
re-scored is a smuggled cutoff, not a self-measured statistic. It also
inverts the document's own claim about the regime: it is LARGE when the
history contains a long ramp (mature, stable, agreeing evidence) and SMALL
when the history is short (few observations -- the regime it was built
for).

1.2c, THE RESET DEFECT, WHICH BITES UNDER BOTH READINGS. "Since the last
change to M." M is recomputed from D* at every gather, and D* changes for
every concept in a subtree whenever anything is hoisted anywhere (the
ancestor exclusion). The greedy chain of Section 4 additionally MANUFAC-
TURES a fresh (M, N) at every step of every gather. So the modal candidate
is one whose history contains zero or one evaluation, for which eta_G is
undefined or zero, and the document does not say what happens then. The
guard is systematically absent for exactly the candidates the chain
invents. The document's assertion that eta_G "is large precisely in the
regime review 1.5 and review 2.3 are worried about -- few observations,
one-sided evidence, an UNSTABLE MEMBER SET" is exactly inverted on the
third clause: an unstable member set means a short history means fewer
samples means a weaker or undefined guard.

1.2d, AND IT IS THE WRONG SHAPE OF GUARD ANYWAY. My round-3 charge was
multiple comparisons: unboundedly many chances to say yes. eta_G is a
per-candidate guard and does nothing about the number of candidates. The
refusal memo (which I accept as a genuine and correct cost repair, see
1.7) reduces recomputation but explicitly "changes no verdict", so the
OFFER count is unchanged, which the document concedes in C-3. REBUTTAL
R4-1's consistency argument is right as far as it goes -- I accept that
the unbounded growth of a Bayes factor is not itself a defect, and I
withdraw that half of my 1.5 -- but consistency is a statement about a
FIXED hypothesis under repeated evidence, and what is repeated here is the
SELECTION of the hypothesis from an exponential closed-candidate lattice
by a greedy walk (REBUTTAL K's own "known-poor and noise-sensitive
selection rule"). Consistency of each candidate's Bayes factor does not
bound the false-formation rate of an unbounded search over candidates.

### 1.3 The realized partition is not a fixed point, and step 4 is an
### unrequested extension of 7.1 that breaks the round's own frame

Section 3 defines O(f) by replay "against the pooled posterior", and
Section 6 founds that posterior in step 2 "by replaying the members'
POOLED presences and absences" -- pooled over all of M. Step 4 then
REFOUNDS the parent's law "over the INHERITORS' records only". So:

  the test that decided who inherits ran against the M-pool;
  the law the inheritors actually end up reading is the I(f)-pool;
  ml_real prices the I(f)-pool.

These are three different objects and nothing reconciles them. A member
classified as an inheritor against the M-pool may diverge from the
I(f)-pool it actually inherits -- most sharply in the case the shatter
floor is designed to catch, where the M-pool was dragged toward an
overrider whose records then leave. 4.4's W_over starts accumulating
against the refounded law from the next observation, so the design's
normal post-formation behaviour includes override births immediately after
a founding that just certified those same members as non-divergent. That
is churn manufactured by the founding, and it is the fresh-evidence rule's
problem the moment anything tries to reverse it. A fixed-point definition
(iterate the partition until stable) is the obvious repair and is not
specified; nor is it obvious that it is unique.

Separately: step 4 is NOT 7.1. 7.1's hoist is "the parent gains the pooled
posterior; children's copies retire; overrides found BY REPLAY". It does
not refound the parent's law over the inheritors after the override births
resolve. So the document's "executed by abstraction draft 7.1's own hoist
procedure ... No new machinery" is not accurate, and the consequence is
not cosmetic: Section 12's central structural claim is "ONE FOUNDING
ACTION, 7.1's hoist procedure with immediate override replay, EXECUTED
IDENTICALLY BY BOTH GENERATORS". If reification's founding includes step 4
and abstraction's does not, the two generators do not execute the same
action and do not deposit the same object. Either step 4 is withdrawn (and
ml_real is wrong, since it pools over I(f)) or 7.1 is amended for both
generators (an unrequested amendment of the same species as R-P, and one
that changes every abstraction hoist already designed).

### 1.4 The two-stage screen is not an upper bound -- worked counter-
### example, and it screens out exactly the candidates round 4 added

C-0 states the mitigation as "the all-inherit pool upper-bounds the
realized pool for agreeing tallies. I have NOT proved that it upper-bounds
in general, so the screen is a heuristic ordering". It does not merely
fail to upper-bound; it fails in the direction that defeats the round's
own new machinery. Take three members on one node, q_f = 0.05:

  A: (20 presences, 0 absences)   B: (20, 0)   C: (2, 20), crit 0.125 > q

  ml_bg = -126.847   ml_sep = -14.667
  ml_real (pool A,B; C overrides)      = -12.291   EXACT GAIN  = +2.059
  ml_all-inherit (pool A,B,C together) = -40.902   SCREEN GAIN = -0.405

The screen returns the shatter floor -- a hard refusal -- on a candidate
whose exact verdict is a clear +2.06. Any candidate whose value comes from
the OVERRIDE path is invisible to the screen, and the override path is the
entire content of round 4's redesign. Since "the exact VERDICT [is
computed] only for the chain's screen-leading candidates", the design
systematically discards the class of candidates it was rebuilt to handle.
The screen is not a heuristic ordering with unknown error; it is
anti-correlated with the round's new signal.

### 1.5 P3 gathers CONTEXTS, not Concepts -- and the reading of R-J that
### makes it work contradicts ruling #11's own stated requirement

The document's fallback supply, and the only one not conditional on R-L
and R-M, is P3. Section 1 calls it "a fully working, fully typed tier with
no other condition attached, and it is the only such tier the proposal
has"; R-J calls it "the design's ONLY hoist target that does not also
depend on R-L and R-M". Two things are not said, and both matter.

FIRST, THE OWNER OF A P3 EDGE IS A CONTEXT. (S2) requires "the owner-side
edge (C, f) carries a stored Beta tally". Under ruling #11 the presence
tally lives on the CONTEXT-TO-RELATIONSHIP AGGREGATION, and a Concept has
no membership edge at all ("Membership is DERIVED ... not a membership
edge") -- which is precisely why F1 is out permanently. So S(f) for a
shared Relationship node f is a set of CONTEXTS, the hoist founds a parent
CONTEXT, and what P3 produces is a SITUATION-KIND, not a super-kind over
concepts. Nothing in P3 deepens the concept hierarchy, nothing in P3
brings "creature" any closer, and nothing in P3 touches the tex TODO.
Section 11's inventory says "at the context tier" in passing and then
ranks P3 second in a list headed "THE GATHERABLE-AND-HOISTABLE INVENTORY"
whose first entry is explicitly about making "creature" reachable. A
reader takes the list as one supply for one job. It is two supplies for
two jobs in two tiers, and R-M reading 2 leaves the concept tier with
NOTHING, not with "R-J as the design's only supply".

(P3 is not worthless -- abstraction draft 10.3 states plainly that "No
GATHER is commissioned" at the context tier and that DECISION 19's stall
applies unchanged one tier up, so a gather-side generator for situation-
kinds addresses a real, separately-documented gap. It is a different
finding from the one this document is making, and it deserves to be
proposed as such rather than carried as the concept tier's fallback.)

SECOND, THE SHARED READING OF R-J IS IN TENSION WITH RULING #11 ITSELF.
Ruling #11 places the Normal-Gamma value law ON the Relationship node, and
justifies mandatory value matching thus: "identical participant sets with
different geometry (cat near dog vs cat far away from dog) are different
situations with different predictions." If Relationship nodes are
individuated by (relation type, argument concepts) and SHARED across
Contexts, then one node carries one value law across all geometries of
that participant pair, and near-vs-far collapses into one wide law -- the
exact distinction ruling #11 exists to preserve. So R-J's "shared" branch
is not a free choice the author may take to rescue P3; it is under
positive pressure from the ruling to answer "per-Context", which kills P3.
R-J presents the two readings as symmetric. They are not, and the document
should say which way the ruling leans and why.

### 1.6 P4 may be dead on rulings #2 and #11 independently of R-M -- a
### third reading R-M does not offer

R-M offers exactly two readings of the C -> P edge: pure PresenceEdge
(hoistable) or valued channel (seed-only). There is a third, and the
rulings point at it. Ruling #2, author tier: "Mereology (part-whole
structure) is part of the theory ... In current pseudocode, part-whole
lives in CONTEXT.RELATIONS (part of, connected to, separate from)."
Ruling #11, author tier: a Concept has no direct edge carrying presence
into the relational structure; presence lives on the Context-to-
Relationship aggregation; concept-side membership is derived, not stored.
Composed, they say that PART-OF IS A RELATION, its presence tally lives at
the context tier, and the concept side carries no tally -- which is F1's
disposition applied to mereology.

Spec 8.4's "C keeps a single ValueEdge C -> P" is a tier-3 artifact and
loses to both rulings under the source hierarchy. If part-of is a relation
in the ruling #2 / #11 sense, then (S2) FAILS on P4 for the same reason it
fails on F1, and the design's primary and target supply is dead
independently of how R-M types the edge -- which also moots R-L, since
match-or-acquire on part-concepts would no longer produce a concept-side
gatherable node.

I am not asserting that this is the right reading; I am asserting that it
is a live reading, that it is the one the two author-tier rulings support
against a tier-3 spec line, and that a document whose primary supply
depends on the opposite reading must surface it. As written, R-M asks the
author to choose between two options both of which presuppose that a
concept-side part edge exists at all.

### 1.7 The worked three-level case does not clear its own price at
### STEP 1, and STEP 1 is where the mechanism has to start

Section 11's STEP 1: "Dogs and Cats are roots holding fur. S(fur) =
{Dogs, Cats}, both roots, L-a founds MAMMALS as a new root ... Level 2
achieved and the gain is realised." No magnitudes are given. Supply them
from the document's own Section 3 table: k = 2, n = 10, one node, all
presences, no absences, negligible background -> +1.506 nats, against the
document's own illustrative price of ~3.0. It does not form. It forms only
if Dogs and Cats share TWO OR MORE hoistable pure-presence nodes (+3.01 at
k=2 on two nodes, marginal), or each has ~60 observations (+3.05), and
that is before eta_G takes its cut. Since the whole ladder in STEP 2-4
hangs off MAMMALS existing, the worked case's first step is its most
fragile, and it is the one step given no arithmetic. (Section 3 states the
honest qualification that the location of this boundary is set entirely by
p_new, which ruling #12 leaves open. Agreed -- which is why STEP 1 should
carry the number and the caveat rather than the word "realised".)

STEP 2-4 are structurally right and I withdraw my round-3 1.7 as to the
ladder: L-c does produce one MAMMALS with ten children rather than a
ten-deep spine, the three ladder consequences I drew are removed, and L-b
does give a route to finer levels. The repair works AS A REPAIR OF THE
SHAPE. What it does not survive is 1.1's pricing.

### 1.8 Threshold-freeness: the gather is clean; eta_G is where a cutoff
### re-enters

THE GATHER TRIGGER IS GENUINELY THRESHOLD-FREE, for the third round
running. "For each feature or part type observed in this episode's bound
tokens" is an event condition. crit_(C,f) > q_f is a sign test between two
Beta posterior means, both self-measured, and R-G is properly marked as
the reading it needs. The refusal memo is a dirty bit derived from
sculpting the episode already did, changes no verdict, and is correctly
described as not a threshold. The three placements and the uniform prior
over them introduce log 2 / log 3 and nothing else; the price is ruling
#12's reserved mass and ruling #3/#6's valence shift, both declared.

THE CUTOFF IS IN eta_G, per 1.2b: under the literal reading its numeric
strictness is a multiplicative discount on the price set by the shape of
an unspecified evaluation-history window. Under the faithful reading
(1.2a) it is not a cutoff but it is also not a guard. There is no third
option in the document.

One further unowned quantity, minor: Section 6 step 3 and Section 3 both
route the divergence decision through eta_c, "the channel's self-measured
fluctuation scale". At founding, the parent's channel has NO history --
it was created in step 2 of the same atomic operation -- so eta_c's own
measurement basis does not exist at the moment it is first consulted. 7.1
inherits this problem too (it is a pre-existing gap, not round 4's), but
round 4 makes eta_c load-bearing for ruling #5 compliance, so the design
now depends on it.

### 1.9 Tex amendments: R-A is correctly marked; R-Q is not

R-A IS RIGHT AND IS RIGHTLY MARKED. It is labelled SUBSTANTIVE, it cites
DECISION 19 as the prior instance, it states that it DELETES a sentence
the author wrote deliberately, and the proposed replacement is offered for
the author to write, rewrite or reject. The round-3 clause "however
differently valued" is withdrawn with its rebuttal. I have no criticism of
the handling. The note that round 4's action complies with the tex's
hoisting bullet literally is correct and the self-assessment ("confirming
evidence for the redesign, not a point I earned") is the right tone.

R-Q IS AN UNMARKED TEX AMENDMENT. The tex's Reification bullet says
reification "Uses strength of PresenceEdges (i.e. probability ~1) TO
CREATE NEW PARENT CONCEPTS". L-c creates no parent concept. It performs
structural surgery on an existing root -- stripping its root status,
moving its edges into an existing parent's law, and subjecting it to that
parent's entire inherited structure -- on a verdict that never sees most
of what it will inherit (1.1). That is a second action for reification,
not described by the tex's bullet, and it is the action the round depends
on for every kind after the second. R-Q frames the decision as ratifying
"running [5.3's adoption] under reification's verdict rather than
abstraction's". The author should be told (a) that this gives reification
an action the tex does not attribute to it, and (b) per 1.1, that
reification's verdict is not 5.3's verdict on the channels that matter.

SMALLER, FOR THE RECORD. The hoisting bullet enumerates what a new level
hoists: "the common CONTEXTS, FEATURE GROUPS, AND TRANSFORMS". A C -> P
part-participation edge is an edge to a Concept and is none of the three
as written. The claim that round 4's action "is what the tex already says"
holds for the removal clause and is a stretch for the object being moved.
Worth one sentence in R-A's note rather than an amendment of its own.

### 1.10 Evidence basis: R4-2 is half right, and the untested half is now
### the whole claim

REBUTTAL R4-2 IS ACCEPTED AS TO SCOPE. Part participation and relationship
participation are not a subset of seven primitive extractor channels, and
calling them one was a category error in my 1.11. I withdraw it. The
concession the document pairs it with is the correct one and I would not
improve it: "this basis is UNTESTED, not vindicated, and nothing in the
measured record predicts it will do better ... the campaign has never
built a world in which the basis exists."

TWO THINGS TO ADD, NEITHER FATAL. First, the campaign's one measured
adjudication between presence and value evidence went against presence:
MOD-4's encounter-close arbitration is computed from "(a) VALUE CHANNELS
ONLY (presence terms cancel between the hypotheses)". I state the
qualification myself so it is not overread -- presence terms cancel there
for an algebraic reason (the same concept's channels appear on every
branch) that does NOT apply to cross-concept pooling, where the members'
tallies differ. So this is not evidence against reification's verdict. It
is evidence that the only place the built system had to decide how much
presence evidence carries, it carried none, and the word "presence"
appears exactly once in the entire final report. The design's evidence
basis has no measured existence at all, in either direction.

Second, and this is the substantive one: the basis is not merely untested,
it is (per Section 2 of this review) ANTI-CORRELATED WITH THE TARGET CASE.
That belongs under "what would it fix" and I develop it at 2.1.

### 1.11 Cost

C-0 is accepted as stated and the document deserves credit for naming its
own largest regression rather than burying it. The refusal memo is a real
and correct repair to my 1.10 and I take it. Three things still unpriced:

- THE MEMO'S STATE. A dirty bit "on the candidate" requires persisting
  candidate identity (M, N) across episodes, plus a reverse index from
  (member, node) to every candidate containing it, so that the episode's
  sculpting can set the bits. Candidates are generated fresh by the greedy
  chain at every gather from a lattice with exponentially many closed
  elements. Neither the store nor the index is in the cost table, and
  neither exists in the theory. The memo is priced as free; it is a new
  persistent data structure.
- eta_G's HISTORY is per-candidate state with the same requirement, and
  per 1.2c it is reset by member-set changes that the chain itself causes.
- THE SCREEN IS UNSOUND (1.4), so the two-stage structure that mitigates
  C-0 does not do the job C-0 assigns it. The honest cost of an exact
  verdict on every chain candidate is O(s^2 * d) enumeration PLUS
  O(s * |N| * |M| * r) replay per gather, which is the same order as
  running abstraction's three-way test s times per observed type per
  episode.

C-1's withdrawal of the rarity bound and C-2's uncapped recommendation are
both right and unchanged.

### 1.12 Corrections in the proposal's favour

- The eta_c blast-radius bound of Section 6 is correct and is a better
  claim than round 3's: a member whose law would materially change is by
  construction the member that overrides, so the perturbation on a hoisted
  channel is bounded by eta_c. I checked it against 4.4 and it holds.
- REBUTTAL R4-3 is correct against my 1.6 as stated, and I have withdrawn
  the sentence. What survives of 1.6 is the intersection blindness, which
  the document accepts as a commitment -- and which 1.1 above shows is
  NOT merely a blindness once L-c can act on it.
- REBUTTALS G, H, I, K stand. I verified I and H again; nothing in round 4
  disturbs them.
- Section 9 remains the best section in the document and (S4) strengthens
  its withdrawal correctly: a gather cannot act on HUE because HUE is
  valued. That is the right reason on top of the right conclusion.

--------------------------------------------------------------------------
## 2. WHAT WOULD IT FIX
--------------------------------------------------------------------------

### 2.1 Deep-hierarchy stall (kinds -> super-kinds -> "creature")
### VERDICT: ENABLES A FIX ELSEWHERE (the reach). NOT FIXED, and round 4's
### own scope narrowing makes the flagship case UNREACHABLE IN PRINCIPLE.

THE REACH ARGUMENT SURVIVES A FOURTH ROUND AND I STILL CANNOT BREAK IT. A
gather from a shared node reaches concepts that never compete; the built
trigger is CONFUSION; two perceptually distinct kinds never confuse.
Abstraction draft 3.2 and DECISION 19 name this gap independently. If the
author commissions one thing out of this campaign, it is this.

THE SHAPE OF THE HIERARCHY IS FIXED, AND THAT IS NEW. My round-3 ladder is
gone. STEP 2-4 of Section 11 produce a parent with many children and a
route to finer levels through L-b. Credit where it is due: that is the
level-forming behaviour the mechanism exists to produce and no prior round
had it.

BUT THE SUBSTRATE NOW EXCLUDES THE TARGET CASE BY CONSTRUCTION. The
campaign's trigger-gap analysis says "creature" over striders and domes is
a SHARED-STRUCTURE grouping because THEY ALL MOVE, THEY SHARE TRANSFORM
FAMILIES, AND THEY SHARE RELATION PARTICIPATION. Take those three and
check them against round 4's scope:

  they all move / shared transform families
      P2, OUT on (S2) per REBUTTAL I -- the (C,K) Beta is a prediction
      confirm/fail tally, not a presence tally, at any grain. Reversing it
      needs R-I's new graph state.
  shared relation participation, concept side
      F1, OUT PERMANENTLY per ruling #11 (R-H asks the author to ratify
      the deletion).
  shared relation participation, context tier
      P3, and per 1.5 it gathers CONTEXTS and founds SITUATION-KINDS. It
      cannot produce a parent over striders and domes at all.

Every channel the campaign identified as the basis for "creature" is
outside round 4's hoistable set. What remains is PART-CONCEPT PRESENCE --
compositional structure, i.e. shared PARTS. Section 11's inventory asserts
that this is "the one that would make 'creature' a shared-structure
grouping rather than a confusion grouping". The document never argues that
a strider and a dome share a part type, and the campaign's own account of
what they share says they do not. Worse, the argument runs the wrong way:
two kinds that share enough part structure to pool a presence law over it
are structurally similar in appearance, and structurally similar kinds are
disproportionately the ones that DO confuse -- which is where abstraction's
existing generator already reaches. The surviving substrate is
concentrated where the reach advantage is weakest, exactly as my round-3
1.5(i) found for the sign filter's selectivity. Round 4 accepted that
finding; this is the same shape of finding one level up, about the scope
rather than the filter.

So the honest entry is: REACH -- addresses the stall, robustly, four
rounds running. SHAPE -- fixed this round. SUBSTRATE -- the flagship case
is now unreachable in principle, not merely unsupplied, unless the author
grants R-I (new state for transform-type presence) or a reading of R-M
that 1.6 argues the rulings do not support. "Today: unreachable" remains
the correct entry and is now correct for a deeper reason than the document
gives.

### 2.2 The pure-feature / relation / transform TODO ("red", "above",
### "fast")
### VERDICT: UNAFFECTED. Correctly and completely withdrawn, twice over.

Section 9 is right and (S4) makes it righter: a gather cannot act on HUE
because HUE is valued, so the withdrawal now rests on scope as well as on
the ruling #4/#7 argument about minting a node for a value interval. The
constructive hand-back ("whatever answers the TODO reads VALUES ... the
natural candidate is a three-way test whose H_pool wins on ONE channel
across otherwise-unlike concepts") is the right next place to look and
belongs in the abstraction draft's open list. R-D's ruling-#12 scope
sub-question is a real question the author owes independently. Nothing
here to attack.

### 2.3 Commit-routing tier-1 formation deadlock (final-report 3.1;
### author queue 1)
### VERDICT: NOT FIXED. The route is real, is genuinely improved by the
### moving action, and is now the design's most dangerous branch.

BE HONEST IN BOTH DIRECTIONS, as asked.

WHERE GATHER HELPS, AND IT HELPS MORE THAN THE DOCUMENT CLAIMS. D-5's
structural core survives a fourth reading: reification reads the winner's
sculpted edges plus the loser's founding-state edges, so it never touches
the pair monitor whose starvation IS the deadlock. And round 4 adds
something round 3 could not: under the MOVING action, a formed parent puts
the winner's live channel at the parent and the starved loser INHERITS it.
That is an evidence-sharing state between winner and loser, created
structurally -- which is one of the two candidate mechanisms final-report
3.1(b) names ("letting sustained co-activation license an evidence-sharing
state"), arrived at from the other direction. Round 3's additive action
delivered nothing here because the parent's law was inert. This is a real
gain and the document undersells it.

WHERE IT DOES NOT HELP, AND THE DOCUMENT'S DEFENCE FAILS. It does not fix
the routing: the loser still never wins a commit, so the parent's law is
100 percent the winner's evidence and the loser is a child with one
observation forever. That is a parent built from one-sided evidence, which
is precisely what the honest selector was installed to refuse. The
document answers my direct question -- which of final-report 3.1's two
wrong positions is this nearer? -- with "nearer the OLD PERMISSIVE BUILD,
and that is exactly the case eta_G is for". Per 1.2a, worked at the
document's own magnitudes, ETA_G DOES NOT DAMP THIS ROUTE: the gain
converges to 0.693 per node while the per-evaluation increment falls off
like 1/n^2, so the guard vanishes and the formation fires on five shared
rare nodes. The self-assessment "I claim this damps the route, not that it
fixes the deadlock" is not supported by the guard the document offers, and
the answer to my question stands without its mitigation: this route is the
old permissive build.

There is also the unrepaired R-R dependency (the starved loser is in 3.4's
postings only if its birth pi_f >= 1/2), correctly stated and offered to
the author.

### 2.4 Context acquisition flood (final-report 3.2; author queue 12)
### VERDICT: UNAFFECTED. My round-3 "trending worse" is WITHDRAWN; one new
### coupling replaces the one L-c removed.

The ladder multiplier is genuinely removed by L-c and I withdraw the
finding. Round 4 is neutral rather than worsening on the concept-tier
side: L-c manufactures no new Concept per arriving kind, and only L-a and
L-b do.

Two things keep it from being an improvement. (a) Every L-a and L-b parent
is still a new Concept, and under ruling #11 a new Concept enters contexts
through fresh Relationship nodes -- the cold-start chain the flood was
convicted as. (b) L-c is not free at the context tier either: 7.3 item 3
requires every adoption to atomically re-account "relationship nodes and
context aggregations that name a moved or dissolved node ... at the
correct tier", and per 1.1 L-c will now fire often and cheaply. The flood's
input rate is unchanged; the RE-ACCOUNTING load on the context tier is up.
And if the author grants R-J's shared reading to rescue P3, reification
starts founding parent CONTEXTS directly (1.5), which is a new source of
context-tier nodes in the tier that is already flooding. That is worth the
author knowing before R-J is answered.

### 2.5 Verdict attrition and dissolution over-fire (final-report 3.3;
### Q-4; author queue 10)
### VERDICT: UNAFFECTED by exemption, and L-c makes the exemption worse.

Section 13 item 3's self-assessment remains correct and I would not
improve it: reification is EXEMPT from attrition rather than surviving it,
having no pair monitor and no certification layer. The formation-side
disciplines the document lists (eta_G, the refusal memo, the shatter
floor, the rivalry on the chain, the background placement) are real, and
the document is right that none of them is a certificate.

What is new and worse: L-c is a formation route with NO node price (1.1),
NO certificate, an eightfold over-stated gain, and a guard that is either
absent or ill-defined (1.2). It is the least-disciplined structural edit
in the entire design, and per Section 11's STEP 3 it is the one that fires
most often. Meanwhile 1.3's non-fixed-point partition manufactures
immediate post-formation override births, and R-E inherits the measured
dissolution over-fire unmitigated -- so the design now feeds the two
measured failure modes from both ends.

### 2.6 Transfer handoff (final-report 3.4; author queue 11)
### VERDICT: UNAFFECTED. Nothing in round 4 changes it.

REBUTTAL C stays verified across four reviews: (C,K) -> transform edges are
pure PresenceEdges, 7.1 selects T* by smoothed criteriality and asserts
T*'s own deltas, so an inherited participation edge returns the same
predictive object as an own one. With P2 out of scope a reification parent
holds no transform structure, so the question is moot in practice. The
three open pacing questions apply unchanged.

### 2.7 Summary table

  deep-hierarchy stall ........ ENABLES A FIX (reach, robust); SHAPE
                                FIXED this round (L-c removes the
                                ladder); NOT FIXED -- the flagship case
                                is now unreachable IN PRINCIPLE because
                                (S4) + P2 + F1 exclude every channel the
                                campaign says striders and domes share
                                (2.1)
  red / above / fast .......... UNAFFECTED; correctly withdrawn (2.2)
  commit-routing formation .... NOT FIXED; the moving action creates a
                                genuine evidence-sharing state (new, and
                                undersold), but the route forms parents
                                from one-sided evidence and eta_G
                                provably does not damp it (2.3, 1.2a)
  context flood ............... UNAFFECTED; my "trending worse" withdrawn
                                (L-c removes the multiplier); new
                                re-accounting load, and R-J's rescue
                                would add context-tier nodes (2.4)
  verdict attrition ........... UNAFFECTED by exemption; L-c is now the
                                least-disciplined edit in the design
                                (2.5)
  transfer handoff ............ UNAFFECTED (2.6)

--------------------------------------------------------------------------
## 3. VERDICT
--------------------------------------------------------------------------

NOT_THE_SOLUTION. confident = FALSE.

WHY NOT_THE_SOLUTION. Round 4 discharges every fatal finding of round 3,
and the redesign is the right one: the moving action makes the verdict and
the action describe the same object, satisfies ruling #5 by construction,
keeps Section 8's exactly-once invariant, and retires R-N. The shatter
floor is a genuine new property. The reach argument survives a fourth
attack. None of that is in dispute.

It fails on the two things the round changed on its own initiative.

L-c, the repair for the ladder, prices adoption against a baseline that
the moving action itself destroyed. On the document's own worked world the
formula returns +18.96 nats where the structural improvement is +2.29, and
the over-statement grows with the number of children the parent already
has -- so adoption gets EASIER as the pool matures. Composed with L-c's
deliberate absence of a node price, and with the intersection-only N that
cannot see the structure the adoptee will inherit, the design's most
frequent formation event becomes a price-free decision on an eightfold
inflated gain. Abstraction draft 5.3's adoption is safe precisely because
ML_part scores the adoptee's records against P's whole subtree union and
7.1 prices a non-holder's absences; running it "under reification's
verdict" is the deletion of that term, and R-Q does not tell the author so
(1.1, 1.9).

eta_G, the repair for the ratchet, is not 7.2's construction -- 7.2
measures the mean absolute per-encounter INCREMENT, the document measures
the standard deviation of the LEVELS. Under the faithful reading the guard
decays to zero exactly where the document deploys it: on the commit-
routing route the gain CONVERGES to 0.693 per node while the increment
falls off like 1/n^2, so the route the document says eta_G damps is the
route eta_G cannot reach, and the answer to my round-3 question (iv) loses
its mitigation. Under the literal reading it is a multiplicative discount
on the price whose strictness is an artifact of an unspecified evaluation
window -- a cutoff in self-measured clothing. Under both readings it
resets whenever M changes, which the greedy chain causes constantly, so
the modal candidate has no guard at all (1.2).

Three further defects are independently sufficient to block adoption as
written: the realized partition is not a fixed point and step 4 is an
unrequested extension of 7.1 that falsifies Section 12's "one founding
action executed identically by both generators" (1.3); the two-stage
screen is not an upper bound and, worked, refuses exactly the
override-path candidates the round exists to handle (+2.06 exact against
-0.405 screened, 1.4); and the fallback supply P3 gathers CONTEXTS, founds
SITUATION-KINDS, contributes nothing to the concept hierarchy, and depends
on a reading of R-J that ruling #11's own justification argues against
(1.5). P4, the primary supply, may be dead on rulings #2 and #11 together
independently of how R-M types the edge -- a third reading R-M does not
offer (1.6).

And the scope decision that makes the round coherent is the one that makes
it unable to do its job. The campaign's trigger-gap analysis says
"creature" over striders and domes is a shared-structure grouping because
they move, share transform families, and share relation participation.
(S4) plus P2-out plus F1-out removes all three from the hoistable set. The
flagship case is not merely unsupplied pending an author decision; on
round 4's scope it is unreachable in principle (2.1).

WHY confident = FALSE. Four rounds, four sets of named repairs, four times
the proposer took them and the document improved materially; and this
round's fatal defects are, again, not of a different kind from the ones
that were repaired. Two of the three have repairs sitting in the sources:

- 1.1 is one substitution -- score L-c the way 5.3 scores adoption, over
  the adoptee's records against P's whole effective structure, incremental
  to the existing pool. That restores the disconfirming term and the
  correct baseline in one move.
- 1.2 is a definition -- use 7.2 verbatim, state that the resulting guard
  is weak, and drop the claim that it damps the commit-routing route.
- 1.3 is a fixed-point clause and an amendment request.
- 1.4 is a screen the document already flags as unproven; deleting it
  costs cost, not correctness.

But note where 1.1's repair leads, because it is the interesting part.
5.3's ML_part is scored over ALL channels, valued ones included. Adopting
it breaks (S4) -- the load-bearing scope decision of the whole round --
and hands the verdict back to abstraction's machinery with a background
placement bolted on. Section 12 already says so, in the document's most
useful sentence: "if R-P is granted, ALTERNATIVE 1 BECOMES NEARLY
EQUIVALENT TO THIS PROPOSAL, and the honest description of round 4 is
'abstraction's verdict and action, with a background placement, driven by
a gather-side generator and restricted to pure-presence channels'". Drop
the last clause -- which 1.1's repair forces -- and what is left is
DECISION 19's option 2: a gather-side candidate generator feeding
abstraction's existing three-way test, plus R-P's background placement.
That is a materially different and much smaller proposal, it needs one tex
amendment the author already has on the table (R-A / DECISION 19), and it
inherits none of L-c's or eta_G's problems because it inherits 5.3, 7.1
and 7.2 whole.

I cannot predict how that argument comes out. It would have to meet round
2's review 1.8 head-on at last -- a gather-side generator moving
value-bearing channels -- which no round has done, and it would still face
2.1's substrate finding, which no design change can repair because it is a
fact about which tallies the theory keeps. So I judge PARTIAL_OTHER_
ISSUES_REMAIN to be a plausible round-5 outcome and FIXES_ABSTRACTION not
to be one: even a perfect round 5 answers no tex TODO, fixes no measured
issue, demonstrates nothing on the campaign's flagship world, and forms
nothing until the author rules on R-L/R-M (or R-I). PARTIAL is the
ceiling, as it was after round 3.

WHAT I WOULD ASK THE PROPOSER TO SETTLE FIRST:

(i) L-c'S BASELINE. Under the moving action, P's children do not hold
their own laws. State the two live alternatives for an adoption, price the
incremental saving, and say whether reification's three-placement verdict
can express it at all. If the answer is "only by importing 5.3's
all-channel ML_part", say so and follow it -- including into (S4).

(ii) eta_G. Say which statistic it is. If it is 7.2's mean absolute
increment, withdraw the claim in Section 13 item 1 that it damps the
commit-routing route, and show the arithmetic for the case you claim it
covers. If it is the standard deviation of the levels, justify it as a NEW
construction, specify the window, and defend it against the charge that
its strictness is an artifact of the window.

(iii) THE SUBSTRATE. The campaign says striders and domes share
transforms and relation participation. Round 4's scope excludes both. Say
plainly whether "creature" is reachable at all on round 4's hoistable set,
and if it is not, say what the design IS for -- because the deep-hierarchy
stall is the reason it exists.

(iv) P3'S TIER. State that a P3 hoist founds a parent CONTEXT, that it
does not deepen the concept hierarchy, and that R-J's shared reading is
under pressure from ruling #11's own justification. If P3 is worth
proposing, propose it as a context-tier gather against abstraction draft
10.3's stated "No GATHER is commissioned" -- a separate and, on its own
terms, cleaner finding than the one this document is making.

(v) P4'S EXISTENCE. Add the third reading of R-M: that under rulings #2
and #11 part-of is a relation whose presence lives at the context tier and
whose concept side carries no tally, in which case P4 shares F1's fate and
R-L is moot. Ask the author which of the three readings governs.

==========================================================================
# Review round 5 -- ADVERSARIAL REVIEWER
==========================================================================

2026-08-06. Adversarial review of "Reification as a Gather-Side TRIGGER
-- Proposal, Round 5". Design analysis only; nothing run, nothing
implemented, no code written. Every number below is arithmetic on the
theory's own conjugate forms, worked by hand, and is quoted only where I
checked it.

Sources re-read for verification: emergent-concepts.tex (Reification
ll.495-498, including the "strength of PresenceEdges (i.e. probability
~1)" clause; Concept Abstraction ll.605-615, the separation sentence,
the hoisting bullet's "contexts, feature groups, and transforms", the
"transforms can be abstracted to concepts" bullet, the red/above/fast
TODO); research/author-rulings.md (#2, #4, #5, #6, #7, #9, #10, #11,
#12, #13); research/abstraction-mechanism-draft.md (2.2, 2.3, 3.1, 3.2,
4.4, 5.3, 6, 7.1, 7.2, 7.3, 10.3, DECISIONs 2, 3, 9, 11, 16, 17, 18,
19); research/matching-clean-room/architecture-spec.md (E1, E3, 3.4,
5.1, 5.2, 7.1, 7.2, 8.1, 8.4, and the merge-test evidence-basis pin at
l.1615); experiments/abstraction-experiment/final-report.md 3.1-3.5, 5;
registry.md R4/R9; src/gyms/threetier.py (the gym docstring the document
predicts against); src/sidecars.py (the hierarchy sidecar's level
templates).

--------------------------------------------------------------------------
## 0. What round 5 fixed, stated first and in full
--------------------------------------------------------------------------

Round 5 does the thing four rounds of review have been pointing at: it
takes the repair, follows it past the scope boundary it breaks, and
deletes the machinery that the boundary existed to protect. That is the
right disposition and it is executed honestly. Verified, each:

- 1.1 IS CURED AT THE ROOT. L-c is gone; adoption is 5.3's, scored 5.3's
  way. I re-checked the numbers the document adopts: status quo
  log ML_Beta(90,0) + log ML_Beta(10,0) = -log 91 - log 11 = -6.9088;
  adopted log ML_Beta(100,0) = -log 101 = -4.6151; incremental +2.2937.
  And the verdict's own per-channel figure, logsumexp(-4.6151, -6.9088)
  - log 2 - (-6.9088) = +1.6951, which the document rounds to +1.697.
  Both exact. The 8x over-statement is gone and the disconfirming
  absence term is back.
- 1.2 IS CURED BY WITHDRAWAL. eta_G is gone, the Section 13 item 1 claim
  is withdrawn, and hysteresis is 7.2 verbatim. The document does not
  argue; it concedes on every branch and then disputes only the
  arithmetic and the assignment, which is the correct shape of response.
- 1.3 AND 1.4 ARE CURED BY DELETION. ml_real, step 4, the closure, the
  greedy chain, D*, the two-stage screen: all gone, and O-1 is handed
  back to the abstraction draft as that document's own question rather
  than answered by invention. This is the single best judgement call in
  the round.
- 1.5 AND 1.6 ARE TAKEN IN FULL. P3 is spun out with the correct tier
  analysis and R-J is rewritten to say which way ruling #11 leans;
  R-M gains the third reading and P4 is demoted out of the critical
  path.
- 1.7 IS ANSWERED WITH THE ARITHMETIC IT ASKED FOR, and answered against
  the document's own interest (+1.22, not "realised").
- THE ARITHMETIC I RE-CHECKED, CHECKS, with one exception in 1.4 below.
  k=2,n=10 -> +1.2183; k=3 -> +3.0891; k=4 -> +5.1878; k=8 -> +14.096;
  k=2,n=60 -> +2.765; k=2,n=100 -> +3.253. The starved-loser series
  0.3484 / 0.399 / 0.405 / log(3/2) = 0.40546 is exact, and the
  correction of round 4's 0.6931 to 0.4055 is right: 0.6931 was an
  artifact of the mismatched log-3 prior, exactly as the document says.
  The background ceiling exp(-log(N+1)/N) is exact (0.8918 at N=30,
  0.96082 at N=120). The three-member shatter case (A 20/0, B 20/0,
  C 2/20, q=0.05) does come out at exactly -log 2 against separate, and
  the document is right that this is the placement marginal's own
  behaviour and needs no bespoke floor.
- R-P PROPERTIES (a) AND (b) ARE EXACT, and this is a materially better
  amendment than round 4's. (a): the -log 2 outer tax is common to every
  hypothesis, so it cancels in every difference, and with ml_bg
  negligible S_part(c) - S_sep(c) reduces identically to
  logsumexp(ml_pool, ml_sep) - log 2 - ml_sep. Every designed number in
  2.3 survives. (b): ml_pool = ml_sep gives S_part(c) = S_sep(c)
  identically, so round 4's +0.288-per-irrelevant-channel leak is gone.
  Asking for the nested form rather than the flat one is the right call
  and the author should be told that it is a strictly cheaper request.
- REBUTTAL R5-4 IS CORRECT AGAINST MY ROUND-4 VERDICT SENTENCE. P1 is a
  real supply that exists in the theory as written: E1 endows one
  background node per feature type, ruling #9 names "feature" as a
  shared node activation spreads from, and no author decision is needed
  to have the node. My "forms nothing until the author rules on
  R-L/R-M or R-I" was true of round 4 and is false of round 5, and I
  withdraw it.
- SECTION 12 IS THE RIGHT ANSWER TO THE FRAME QUESTION. "One generator,
  two triggers" is what the interrogation actually returns, the
  substrate split is correctly identified as the error, and the
  dissolution of round-2 1.8 is valid on its own terms (1.8's every
  clause presupposes two verdicts). I have one narrow objection at 1.9
  below and no general one.

Round 4's fatal findings are therefore all discharged, and this is the
first round in which the mechanism is made of nothing but designed
parts. The pattern also holds for the fifth time: the new defects are in
what the round changed on its own initiative -- the withdrawal of (S4),
which puts value channels into a gather-driven verdict for the first
time, and the demotion of the prefilter from a filter to an optional
cost device, which removes the last selectivity from the enumeration.

--------------------------------------------------------------------------
## 1. WOULD IT WORK
--------------------------------------------------------------------------

### 1.1 FATAL AS WRITTEN: the enumeration is not ruling #9's gather.
### It drops "weighted by edge precision", which is the ruling's and the
### tex's entire account of what makes a gather a GROUPING

Ruling #9, verbatim: "SPREADING ACTIVATION = the mechanism: a shared
node (feature, transform, context) sends activation to every concept
with an edge to it, WEIGHTED BY EDGE PRECISION." The tex's separation
sentence, verbatim: "Reification uses STRENGTH of sculpted edges as a
grouping mechanism". The tex's Reification bullet: "Uses STRENGTH of
PresenceEdges (i.e. probability ~1)". Three independent sources, two of
them author-tier, all say the same thing: the grouping content of a
gather is the WEIGHT.

Round 5's enumeration is unweighted. Section 2: "S(f) = the concepts
holding an edge to f, read from the type's postings". The one weighting
device that survived round 4 -- crit_(C,f) > q_f -- is demoted to "THE
PREFILTER, OPTIONAL AND DERIVED ... a COST device, not a correctness
device", and R-R then asks the author whether even the active-edge line
(w_e >= 1/2) should be dropped so that reification sees inactive edges
too. Follow both and the trigger is: every concept that has ever had an
edge of this type, paired with every other. That is not a gather
weighted by edge precision. It is the type's support set.

Three consequences, and they are not cosmetic.

(i) R-A'S PROPOSED REPLACEMENT TEXT DESCRIBES A MECHANISM THIS DOCUMENT
DOES NOT HAVE. The text the author is asked to write says "the strength
of the sculpted edges pointing at that node, weighed against how common
the structure is in the world, gathers its holders". Under Section 2 the
strength does not gather anything; the postings do, and the strength
enters only in an optional filter the document says R-P makes
unnecessary. An amendment request whose text asserts a property the
mechanism has deleted is worse than no amendment request, because the
author would be ratifying the old reading while commissioning the new
one. This must be fixed before the author sees it.

(ii) THE AMENDMENT IS LARGER THAN THE DOCUMENT MARKS, AND IT IS NOT ONLY
A TEX AMENDMENT. R-A is presented as narrowing "different mechanism" to
"different trigger". But ruling #9 has ALREADY done that half: "Both
ride spreading activation -- it is not a mechanism difference between
them." Under the source hierarchy (tex as amended by the rulings), the
"different mechanism" clause is already superseded. What is left of the
separation sentence, and what round 5 actually needs deleted, is the
GROUPING-BY-STRENGTH commitment -- and deleting that also departs from
ruling #9's "weighted by edge precision" clause, which is an amendment
to a RULING and is not marked anywhere. CLAUDE.md's "never drop or alter
a theoretical commitment on the strength of a downstream artifact"
governs precisely here. The honest request to the author is: "your
rulings already permit a gather to feed abstraction; what I additionally
need is your permission to make the gather UNWEIGHTED, which is the part
of the separation sentence that ruling #9 did not touch." That is a
different and much more pointed question than R-A asks.

(iii) THE REPAIR IS SITTING IN THE SOURCES, AND IT IS BETTER THAN THE
MECHANISM AS WRITTEN. Spec 3.4's postings are not a flat holder list:
"postings live in per-type INTERVAL TREES", each edge caching its
positive set P_e = {x : g_e(x) > 0}, a single interval. The retrieval
operation the architecture actually supports is a STAB by an observed
value x_f, returning the holders whose law gives positive net gain on
that value -- which is exactly "spreading activation weighted by edge
precision", exactly the tex's "strength of sculpted edges as a grouping
mechanism", and exactly threshold-free (the positive-set boundary is
derived from the base measure, not tuned). Enumerating ALL holders of
type f is not a stab; it is a full traversal of the type's index.

So the mechanism the theory already contains is: at episode commit, for
each bound token, the value it presented on channel f stabs the type's
index; S(f) is the stab set; those are the concepts whose f-law is
compatible with what was actually seen. That gather is selective,
weighted, sub-linear, needs no R-R, needs no prefilter, and needs a
strictly smaller tex amendment than R-A as drafted. I cannot see what
round 5 gains by refusing it, and 1.2 and 1.3 below are both direct
consequences of the refusal.

### 1.2 FATAL AS WRITTEN: with P1 as the working supply, s = N_c by
### construction, so every episode runs an all-pairs sameness pass --
### the clustering pass DECISION 3 says this design does not have

E1: "BACKGROUND NODES B_f, ONE PER FEATURE TYPE (innate endowment)."
There is exactly one SHAPE node, one HUE node, one SIZE node. Every
concept that has ever seen a shape holds an edge into the SHAPE node.
Therefore, for the supply the document calls "the design's working
supply and it needs nothing from the author", |S(f)| is not "bounded by
N_c" as Section 10 says; it IS N_c, for every f, on every episode.

Work the consequence with the document's own cost model. Section 10:
"TESTS worst case O(s^2) admissible pairs, each an ordinary sameness
test at abstraction's own cost: O(channels * records)". Substitute
s = N_c. On a 50-concept ontology with seven feature types that is
7 * 1225 = 8,575 full three-way sameness tests on the first episode, and
the memo does not retire that: the memo suppresses only pairs whose
evidence did not change, and every episode's sculpting dirties every
pair containing a matched concept -- O(touched * N_c * types) tests per
episode, forever. With five bound tokens and seven types that is ~1,750
full marginal recomputations per episode, against abstraction's own
trigger, which offers a handful of co-activated pairs per episode.

Two claims of the document do not survive this.

FIRST, "This is an event condition, not a threshold, and it is THE SAME
SHAPE AS ABSTRACTION'S OWN CO-ACTIVATION TRIGGER (event-driven, no
scans, no timers)." The schedule is event-driven; the ENUMERATION is a
scan. Traversing a per-type interval tree to recover every holder is an
O(N_c) sweep of the ontology, performed once per observed type per
episode. It is not the same shape.

SECOND, and more seriously, abstraction draft 2.3 closes with: "ABSTRACTION
FIRES exactly when H_part wins this comparison. NO CLUSTERING PASS, no
similarity cutoff, no schedule" [DECISION 3]. An unweighted gather from
a universal node, submitting all admissible pairs of the ontology to a
pairwise similarity comparison every episode, IS a clustering pass. It
has no cutoff -- that much is true and I do not withdraw the
threshold-freeness finding of 1.10 -- but "no cutoff" was never the whole
of DECISION 3's claim. The document should either say plainly that it is
asking the author to commission a per-episode all-pairs pass (and price
it against the campaign's measured cost collapse, D-4, "throughput ~
1/structure"), or take 1.1(iii)'s stab set, which reduces the same
enumeration to the holders compatible with what was actually observed.

The "adoption collapse" mitigation (C-1) is real but arrives late: it
bites only after parents exist, and its magnitude is one member removed
from S(f) per formation. The expensive regime is the cold-start regime,
which is the regime the mechanism exists to escape.

### 1.3 FATAL AS WRITTEN: the placement marginal rewards agreement
### without bound and caps disagreement at log 2, so an unweighted
### gather turns the verdict into a shared-channel COUNTER

This is the defect that the withdrawal of (S4) creates, and no previous
round could have found it because no previous round put value channels
into a gather-driven verdict.

The abstraction draft's own two rates, from 2.3 verbatim: a shared
close-valued channel saves "~ +1.8 net per shared channel, GROWING
ROUGHLY LIKE (1/2)*log n per channel as pooled evidence accumulates";
a divergent channel "COSTS UP TO THE LOG 2 PLACEMENT TAX". Check the
limits directly on the per-channel expression logsumexp(ml_pool, ml_sep)
- log 2 - ml_sep: as ml_pool - ml_sep -> +inf it goes to
(ml_pool - ml_sep) - log 2, unbounded; as ml_pool - ml_sep -> -inf it
goes to -log 2 = -0.6931 exactly, bounded. R-P does not change this on
value channels: E1's G0_f gives the background about 1/50 sigma of
density against the concept branch's ~1/4 sigma at founding grain, so
ml_bg is ~2.5 nats per observation behind and is negligible within two
or three observations. The asymmetry is therefore the operative rule for
every gather-nominated pair.

So the verdict is: with C scored channels of which a agree, H_part wins
when a*g(n) - (C-a)*0.693 > price. Worked at C = 7 and the draft's
illustrative 3.0-nat price:

  founding grain, g = 1.81  ->  a >= 4 of 7
                                (a=3: 5.43 - 2.77 = +2.66, refused;
                                 a=4: 7.24 - 2.08 = +5.16, forms)
  n = 100, g ~ 1.81 + (1/2)log 100 = 4.11  ->  a >= 2 of 7
                                (a=2: 8.22 - 3.47 = +4.76, forms)

TWO AGREEING CHANNELS OUT OF SEVEN BEAT FIVE DISAGREEING ONES ONCE THE
PAIR IS MATURE, and the five may disagree by any amount whatever -- ten
noise units, a hundred -- because their cost is capped. Under
co-activation this asymmetry is masked, because the trigger only ever
offers pairs that already agree on most channels; that is what
confusability means. An unweighted gather offers every pair in the
ontology, and it is the FIRST mechanism in this design that routinely
submits pairs whose channels mostly disagree. The document is
transferring a workload onto a designed test that no one has argued the
test is right for.

The same arithmetic, on the document's own presence table, produces a
second consequence it states backwards. Section 3: "one presence channel
alone does not [clear], at any n below a few hundred." Its own table row
k=2, n=100 -> +3.25 exceeds the illustrative 3.0 price; solving, one
shared presence channel clears at n ~ 85-90, not "a few hundred". So
consider the pair a gather is DEFINED to produce: two concepts whose
vocabularies are otherwise disjoint (each holds channels the other does
not, all of which contribute exactly zero because ml_pool = ml_sep on a
channel only one member has records for), sharing exactly one
non-universal presence node. At n ~ 90 that pair founds a parent, on one
shared node, with nothing else in common.

Which is to say: SECTION 9, READ FORWARD, PREDICTS WHAT THIS MECHANISM
WILL ACTUALLY BUILD. Section 9 argues, correctly and well, that "a
gather from HUE asks which concepts HAVE a hue. It produces COLORED, not
RED. Location-transform participation produces MOVES, not FAST." The
document offers that as a reason the tex TODO is unanswered. It is also
a description of the mechanism's modal product: one-channel parents over
otherwise-unrelated concepts. R-P kills the fully universal cases (that
is exactly what property (c) is for, and it works, modulo 1.4), but it
does not touch the common-but-not-universal ones, which are the majority
of the interesting vocabulary. The document owes the author that
prediction explicitly, next to the "creature" prediction, because it
falls out of its own arithmetic more directly than "creature" does.

WHAT I AM NOT CLAIMING, because I checked it and it failed. My first
line of attack here was random coincidence: with an all-pairs offer
rate, some pairs agree on enough channels by chance. It does not work,
and the reason is the same asymmetry read the other way. At founding
grain the bar is 4 of 7 agreeing within the noise floor; with an
agreement window of roughly 2 sigma against R_f = 50 sigma, per-channel
coincidence is ~5 percent and P(a >= 4) ~ 2e-4, so even 1,225 offered
pairs yield ~0.2 spurious formations. And at maturity the window shrinks
like sigma/sqrt(n) as fast as the reward grows like (1/2)log n. So R-P
plus the placement tax genuinely do control accidental formation, and I
withdraw that attack before making it. The finding above is not about
accidents; it is about pairs that share a real but taxonomically
worthless channel, which is precisely the population a gather selects
for.

### 1.4 R-P's property (c) is arithmetically wrong: a universal channel
### is not neutral, and the document's two worked numbers are both
### understated

Property (c) claims "As q_f -> 1 with no absences, ml_bg dominates both
branches and S_part(c) - S_sep(c) -> 0", with "q = 0.99 gives +0.014
nats, q = 0.999 gives +0.005" at k = 2, n = 10.

Algebra first, because it settles the limit without numbers.

  S_part(c) - S_sep(c) = log[ (e^ml_bg + e^inner) / (e^ml_bg + e^ml_sep) ]
  with inner = logsumexp(ml_pool, ml_sep) - log 2

Both ml_bg terms are common; the difference is governed by
e^inner - e^ml_sep, which does not depend on q at all. As q -> 1,
e^ml_bg -> 1, and the expression tends to log[(1+e^inner)/(1+e^ml_sep)],
a STRICTLY POSITIVE constant whenever ml_pool > ml_sep. It does not tend
to zero.

Numbers at the document's own worked point, k = 2 members, n = 10 all
present, so N = 20. ml_sep = 2*log(1/11) = -4.79579, e^ml_sep = 1/121 =
0.0082645. ml_pool = log(1/21) = -3.04452, e = 0.047619. inner =
log(0.047619 + 0.0082645) - log 2 = -2.88444 - 0.69315 = -3.57759,
e^inner = 0.027941.

  q = 0.99   ml_bg = 20*log 0.99 = -0.201007, e = 0.817907
             S_part - S_sep = log(0.845848/0.826171) = +0.02353
  q = 0.999  ml_bg = -0.020010, e = 0.980189
             = log(1.008130/0.988453) = +0.01971
  q -> 1     = log(1.027941/1.008264) = +0.01933

So the document's +0.014 should be +0.024, its +0.005 should be +0.020,
and the limit is +0.019, not 0. (The +0.014 figure appears to have been
lifted from the k = 12 probe-world row, where the same computation does
give +0.0137 -- there the limit is +0.0041, because the residual scales
as roughly (1/2)*(e^ml_pool - e^ml_sep) ~ 1/(2(N+1)) and N is six times
larger.)

HOW MUCH THIS MATTERS. Quantitatively, little: +0.019 against +1.22
unsuppressed is a 98 percent kill, and the residual decays like 1/N, so
mature pairs leak less. Qualitatively, it matters twice. First, the
document calls property (c) "THE WHOLE POINT OF THE AMENDMENT" and
scores the amendment's worth on a limit that is not the limit. Second,
the residual is per channel and positive, so a gather from a
near-universal node returning the whole ontology collects a small
positive credit on every universal channel simultaneously -- the
accumulated-leak failure mode the document correctly kills in property
(b) reappears in property (c), an order of magnitude smaller. With seven
universal channels at k=2, n=10 the leak is ~+0.14 nats per pair. That
is not a formation on its own, but it is not zero and it should not be
advertised as zero. Correct the property to "suppressed by ~1/(2(N+1)),
not neutralized", and it remains a good amendment.

### 1.5 R-P's suppression is anti-correlated with the flagship target,
### and the document should say so

This is the shape of finding review 3 made about the sign filter
(selectivity smallest where it is needed most), one level up, and it
applies to R-P.

R-P's derived ceiling is q_f > exp(-log(N+1)/N): at N = 120, a structure
present on more than 96 percent of bound tokens can never fund a parent
on that channel. But a SUPERORDINATE category is by definition defined
by widely-shared structure. The tex's own target, "creature", is a
grouping over what most animate things have; the more creature-dominated
the world, the higher q_f on exactly the channels that define
creature-hood, and the closer R-P comes to pricing them as
world-explained.

I am not saying this is wrong -- it is arguably exactly right, and it is
the honest Bayesian answer ("if everything has it, it is not a kind
distinction"). I am saying it is a stated CEILING ON HOW SUPERORDINATE A
GATHER-FORMED PARENT CAN BE, it is derived rather than tuned, and it
bears directly on the one case the design exists for. The document
presents property (c) purely as a safety property. It is also a reach
limitation, and the author deciding R-P should be told both halves.

### 1.6 The transform supply does not compose: 2.2's transform channel
### is keyed per (C, K), so REBUTTAL R5-2's repair is incomplete

R5-2 is right about the half it argues: the theory does keep transform
OUTCOME statistics, 2.2 does score them as a channel, and review 2.1's
"no design change can repair it because it is a fact about which tallies
the theory keeps" is therefore too strong. Credit taken.

But 2.2's channel definition, verbatim, is "a transform type's outcome
statistics UNDER A GIVEN CONTEXT KEY", and the spec agrees at both ends:
5.1's acquisition rung is "observed delta of a type with no transform on
(C, K) -> TRANSFORM", 5.2 row 3 is the "(C,K) -> transform" PresenceEdge,
7.1 retrieves "transforms on the (C, K) PresenceEdges", and the
merge-test evidence basis is pinned at "per-(C,K) outcome counts". The
concept-marginal pool exists only as prediction ladder rung L3, a
derived aggregate consulted at prediction time -- which is the object
review 1 (round 1, 1.1) already established has no sculpted existence.

So for a gather-nominated pair to gain ANYTHING on a transform channel,
the two concepts must have records under a SHARED context key. Where
they do not, the channel is held by one member only, ml_pool = ml_sep
identically, and the channel contributes exactly zero -- not a little,
zero. Section 11's worked flagship silently assumes the shared key:
"the pair (strider, dome) pools its motion outcome channels". Two kinds
that never co-occur, which is a plausible reading of "never confuse",
are the least likely pairs in the ontology to share a context key, and
the campaign's measured context flood (3.2: births at ~12x the world's
situation rate, no decay) makes key sharing rarer still.

Two further individuation problems the document folds away:

(a) THE HOLDER OF A TRANSFORM EDGE IS A (C, K) PAIR, NOT A CONCEPT. A
gather from a transform node returns (C, K) instances; projecting to
concepts is an aggregation step the document does not describe and which
2.2's channel definition explicitly does not perform.

(b) R-I OFFERS TWO OPTIONS AND THE ONE THAT WOULD WORK IS NOT AMONG
THEM. R-I asks: shared node (ruling #9) or keyed per (C,K) (spec 5.2)?
There is a third: transform INSTANCES (a specific delta law) matched or
acquired across concepts, so that two concepts that move the same way
hold an edge to the SAME transform node. That reading makes the gather
genuinely diagnostic -- sharing it already means sharing the motion law
-- and it is the exact analogue of R-L for parts (5.1 acquires a
transform with no match-or-acquire against existing transforms, the same
defect DEFECT 1 identifies in 8.4). If the author is to be asked about
transform individuation at all, that is the question worth asking, and
it is the one that would make the flagship case work.

### 1.7 The flagship worked case is contradicted by the campaign's own
### world: in threetier, domes ARE standers

Section 11: "a gather from the location-transform node returns striders,
domes AND standers. The pair (strider, dome) pools its motion outcome
channels; the pair (strider, stander) does not, because a stander's
deltas sit at ~0."

The only world in the campaign in which striders and domes both exist is
threetier, and its docstring says:

  super-kind WALKER  (shape 0.50, speed 0.030 ...) kind strider
  super-kind STANDER (shape 0.80, STATIC = shared dynamics) kind dome

DOME IS A STANDER. It is the static kind. Its shape (0.80) and speed
(static) are the STANDER super-kind constants; strider's are WALKER's
(0.50, 0.030). And the hierarchy sidecar asserts the rest: "Every level
carries genuinely shared structure except root (SUPER-KINDS SHARE ONLY
THE INNATE ENDOWMENT)". So in the campaign's own generative truth,
strider and dome share nothing above the innate endowment, do not share
a dynamics family, and dome does not move.

The worked case therefore has its two roles exactly inverted: on the
campaign's world, (strider, dome) is the pair whose motion channels
cannot pool, and it is the pair the mechanism must and does refuse. This
does not by itself refute the reach argument -- "creature" over
genuinely shared-structure kinds is still the right target, and the
probe world of Section 11 is still the right instrument -- but it does
mean the flagship worked example is not merely unrun, it is
counterfactual against the only world where its objects are defined. The
document should either name the world it intends (and show that world
has the sharing) or state that the example is hypothetical. The
inherited framing from the task brief does not excuse it: the gym file
is in the campaign the document cites.

### 1.8 Adoption: right arithmetic, wrong rate, and an unaddressed
### carry-over

The magnitudes are now correct (verified above). Three things are not.

(a) ADOPTION IS THE DESIGN'S ONLY UNPRICED STRUCTURAL EDIT, AND ROUND 5
MAKES IT THE MODAL ONE. 5.3: "Adoption's boundary therefore carries no
novelty price, only the dead zone." Section 11 STEP 3: "Each further
mammal kind repeats step 2." Round 4's 1.1 criticised price-freeness in
L-c; round 5 fixed the baseline and inherited the price-freeness from
5.3, which is legitimate. What is not inherited is the RATE. 5.3 is
explicit about its own rate assumption: "one adoption test per
co-activation, ON THE PAIR'S OWN ENCOUNTER SCHEDULE." A gather deletes
that schedule and replaces it with "every holder of every observed node,
every episode". The design's cheapest, unpriced, unreversed-by-price
edit is now offered O(N_c) times per episode instead of O(1). That is
the concrete form of O-3 and it deserves to be stated as such rather
than as a generic "more offers".

(b) 5.3 SCOPES ADOPTION TO A ROOT INDIVIDUAL. Verbatim: "When a
co-activation event pairs an existing root INDIVIDUAL I with a parent
P". Section 11 STEP 2 adopts Horses, a root KIND that may carry its own
subtree, which pulls a whole subtree under P on one verdict. I raised
this in round 4 (1.1(b)); the ledger records 1.1 as "accepted in full"
but the document does not address this half. Under round 5 the verdict
does at least score the adoptee's whole subtree union, so the pricing
objection is gone -- but the scope extension of 5.3 is still unmarked.

(c) SECTION 13 ITEM 2 IS WRONG ABOUT THE RE-ACCOUNTING LOAD. It says
"Round 4's L-c re-accounting load disappears with L-c." It does not.
7.3's discipline attaches to the OPERATION, not to the scoring rule:
"every hoist, devolve, ADOPTION, eviction, dissolution, and override
birth/retirement MUST atomically re-account" all eight items, including
item 3, "relationship nodes and context aggregations that name a moved
or dissolved node follow the alias, at the correct tier". Round 5 keeps
adoption and increases its rate (a), so my round-4 2.4(b) survives round
5 unchanged and is reported as retired. Worse, 7.3 opens with the reason
it exists: "across nine audited rounds, SIX separate bookkeeping defects
arose specifically at moments when STRUCTURE MOVED or was created ...
Structure movement is where this architecture is fragile." A trigger
whose entire content is "move more structure, more often" is a direct
amplifier of the design's one measured fragility, and that belongs in
Section 13, not in a sentence claiming a load was removed.

### 1.9 R-T is a second verdict in miniature, and its safety argument
### routes through the mechanism the campaign measured as over-firing

I like R-T's instinct and its argument (identity is a claim only
competition evidences) is the best short piece of reasoning in the
document. Two objections.

(a) IT FALSIFIES SECTION 12'S LOAD-BEARING SENTENCE. Section 12 rests
the dissolution of round-2 1.8 on "There is no weaker verdict, because a
gather-nominated pair is scored ... by the same marginals, at the same
boundaries, with the same dead zones, as a co-activated pair." With R-T
the hypothesis SPACE is trigger-conditioned: {sep, part} or
{sep, adopt, part} for a gather, {sep, pool, part} or all four for a
co-activation. That is one verdict function evaluated on two different
domains, which is defensible, but it is not "the same verdict", and the
frame section should say so. The dissolution of 1.8 survives (a
restricted argmax is more conservative, not weaker, so "the weaker one
acts first" still does not apply) -- but it survives on a repaired
sentence, not the one written.

(b) THE SAFETY IS PARTLY NOMINAL. R-T's stated cost is "a
gather-nominated pair that ought to merge instead rests at H_part, and
abstraction draft Section 6's dissolution completes the merge later at
ordinary evidence prices". Dissolution is the campaign's worst-measured
mechanism: final-report 3.3 records false dissolutions at "60 to 619 per
run against budgets under 40", and the closeout records "the
DISSOLUTION-OVER-FIRE half -- the 106 false consolidation-shape fires,
all dissolution-shaped, REPRODUCE UNCHANGED ON BOTH CLOSEOUT ARMS". So
R-T preserves the zero-false-merge result by converting merge exposure
into dissolution exposure on the one mechanism that is measured to fire
wrongly by one to two orders of magnitude over budget. That is not
obviously a good trade, and the author cannot evaluate it from the
document, which cites Section 6 as though it were sound.

### 1.10 Threshold-freeness: the trigger is clean for the fifth round,
### and it is now clean because it selects nothing

THE SCHEDULE IS AN EVENT CONDITION (episode commit, observed types). THE
ENUMERATION introduces no constant. THE OPTIONAL PREFILTER is a sign
test between two self-measured posterior means. R-P introduces uniform
(1/2, 1/2) priors and log 2, both derived, and its ceiling
exp(-log(N+1)/N) is world-measured with no constant in it. eta is 7.2
verbatim. The node price is ruling #12's reserved mass with rulings
#3/#6's valence shift. The only numeric line anywhere is E3's
active-edge convention w_e >= 1/2, which is a declared spec convention
and which R-R proposes to remove. I find no smuggled cutoff. This is the
fifth consecutive round the gather survives this attack and I do not
expect to break it.

The honest gloss, though, is that round 5 achieved perfect
threshold-freeness in the trigger by removing everything the trigger
used to decide (1.1), and pushed the entire decision load onto a verdict
that has no offer-count discipline (Section 7, conceded) and onto a
placement marginal whose asymmetry has never been exercised on
disagreeing pairs (1.3). "No thresholds" and "no discipline" are not the
same property, and the document's Section 7 is admirably clear that it
has the first and not the second. The location caveat is also correctly
carried: p_new sets where every boundary sits and ruling #12 leaves it
open, so every number in the document is a shape, not a location.

### 1.11 Evidence basis, against the campaign's behavioral-evidence
### findings: the flagship now depends on the one channel family the
### campaign measured to be artifact-dominated

Round 4's 1.10 accepted that presence evidence has no measured existence
in either direction. Round 5 changes the exposure: with (S4) withdrawn,
the flagship case is now carried by TRANSFORM OUTCOME evidence (Section
11: movers separate from standers "on the outcome evidence"). That is
the evidence family the campaign has measured, and the measurement is
bad news in the direction that matters:

- Abstraction draft 2.3's own flagship caveat, from the measured record:
  the mule pair's "+160..+162-nat behavioral divergence is AN ARTIFACT of
  the learner's own churn-split transform statistics, while feature
  evidence votes PRO-merge at -70.6 nats". Artifactual transform
  divergence at 160 nats will, under the placement marginal, drive a
  motion channel straight to the -0.693 cap. For a gather-nominated pair
  that is not a wash: the transform channels are the ONLY channels that
  can distinguish "creature" from appearance clustering (1.12(c)), so an
  artifact that suppresses them removes the theory's distinctive
  contribution and leaves feature values doing all the work.
- DECISION 16 (should matured behavioral evidence be discounted or
  bounded in sameness comparisons?) is open, and Section 13 item 6 says
  so -- but files it as "not addressed" rather than as a precondition of
  the flagship claim. It is a precondition. If the answer is "discount
  it", the flagship weakens; if "do not", the mule artifact governs.
- The campaign's own merge-test pin (spec l.1615) exists because "a
  features-only Lambda would re-absorb behaviorally split pairs". The
  same logic says a features-mostly H_part will form appearance
  groupings. Which is 1.12(c).

I am not claiming this sinks the basis. I am claiming the document's
one-line treatment ("now more relevant than in round 4") understates it:
round 5 moved its flagship onto the campaign's least reliable channel
family, and that move should be argued, not noted.

### 1.12 Corrections and credits in the proposal's favour

(a) EVERY ARITHMETIC TABLE I RE-DERIVED IS EXACT except property (c)
(1.4). The correction of round 4's 0.6931 starved-loser figure to
log(3/2) = 0.4055 is right and is made against the document's own
interest.

(b) MY RANDOM-COINCIDENCE ATTACK FAILS, and I record the failed attack
because it is the one an author would worry about: R-P plus the log 2
placement tax on disagreeing channels make accidental formation rare
(4 of 7 channels must agree at founding grain; ~2e-4 per pair), and the
agreement window shrinks like 1/sqrt(n) as fast as the reward grows like
(1/2)log n. The design is better protected against noise than I expected
and than round 4 was.

(c) THE K7 ARGUMENT RUNS BOTH WAYS AND THE DOCUMENT ONLY GIVES ONE. Its
qualification (c) says a mechanism grouping on shared feature values "is
doing something closely related to appearance clustering, and the fact
that it would produce a hierarchy on that world is not evidence that the
hierarchy is the right one". True. But the measured result is that
appearance clustering BEATS the built hierarchy 14 of 14 (GC ARI 0.627
vs 0.006, and the flat reading 0.159 vs the hoisted projection 0.028).
So a mechanism that behaves like appearance clustering would, on the
campaign's own instrument, IMPROVE the headline. That is a real argument
for commissioning it and the document declines to make it. The
uncomfortable corollary -- that success on K7 would then be
indistinguishable from k-means, and only the transform channels of
1.11 could make it more -- is the sharper point, and it is the one that
should be in the document.

(d) SECTION 9 REMAINS THE BEST SECTION and its constructive hand-back
(the missing vocabulary-growth event that mints a node for a REGION of a
continuous law without a categorical law) is exactly right and correctly
placed in the abstraction draft's open list rather than answered here.

(e) DEFECT 2 (E1's lazy differencing charging every late-minted type for
absences before it existed) is correct, is independent of this proposal,
and is a genuine spec bug the author should fix regardless. I verified it
against E1's text: b_f = T - a_f against one global counter.

--------------------------------------------------------------------------
## 2. WHAT WOULD IT FIX
--------------------------------------------------------------------------

### 2.1 Deep-hierarchy stall (kinds -> super-kinds -> "creature")
### VERDICT: ENABLES A FIX ELSEWHERE (the reach, unbroken in five
### rounds). NOT FIXED. The flagship remains undemonstrated, and for
### two reasons round 5 does not name.

THE REACH SURVIVES A FIFTH ATTACK AND I STILL CANNOT BREAK IT. It is a
set-theoretic property of the two triggers: competition can only offer
pairs that compete; a gather can offer pairs that never do; neither
reach contains the other; abstraction draft 3.2 and DECISION 19 name the
gap independently of this proposal. If the author commissions one thing
out of this campaign it is still this.

THE SHAPE IS NOW RIGHT AND COSTS NOTHING. Round 4 needed L-c to avoid a
ten-deep spine; round 5 gets one parent with ten children out of 3.1 and
5.3 unmodified. That is a real simplification and it is the correct
answer to "one hierarchy, two generators": one generator, two triggers.

THE SUBSTRATE IS BETTER THAN ROUND 4 AND STILL NOT ESTABLISHED. R5-2
correctly defeats my "unreachable in principle": the theory does keep
transform outcome tallies and feature value laws, and round 5's verdict
reads both, so P1 alone gives a working supply with no author decision.
But the flagship specifically does not go through as worked: the
transform channel is keyed per (C, K) and cross-kind pooling therefore
requires shared context keys that nothing establishes (1.6); the
transform holder is a (C, K) pair, not a concept (1.6a); the reading of
R-I that would make it diagnostic is not among R-I's options (1.6b); and
the worked example is inverted against the campaign's own gym, in which
domes are the static kind (1.7). Meanwhile R-P prices the broadest
shared structure as world-explained, which is exactly the structure a
superordinate needs (1.5).

So: REACH -- addresses the stall, five rounds running, unbroken. SHAPE
-- correct and now free. SUBSTRATE -- feature values today, transform
outcomes conditional on an individuation question R-I does not ask, and
the flagship case unworked. And the honest summary the document itself
gives stands: it demonstrates nothing, because nothing has been run.

### 2.2 The pure-feature / relation / transform TODO ("red", "above",
### "fast")
### VERDICT: UNAFFECTED. Correctly withdrawn, and the withdrawal is
### better argued than in round 4.

Round 4 had two legs and (S4) took one with it; the surviving leg
(rulings #4 and #7 forbid minting a node for a value interval, so there
is nothing for activation to gather FROM) is sufficient and is stated
plainly. The new observation -- that round 5's verdict READS values, so
the gap is now precisely locatable as a missing VOCABULARY-GROWTH EVENT
for a region of a continuous law -- is the most useful new sentence in
the document and belongs in the abstraction draft's open list exactly
where it is sent. R-D's ruling-#12 sub-question (is a structure-level
acquisition made outside the token-matching comparison forbidden by
#12's letter, and if so how does the tex's own Reification bullet
survive it?) is a real question the author owes independently of this
proposal. Nothing to attack.

I add one thing per 1.3: Section 9's analysis of what a gather from HUE
returns (COLORED, not RED) is not only a limitation on answering the
TODO, it is a prediction about the mechanism's modal output, and the
document should carry it as both.

### 2.3 Commit-routing tier-1 formation deadlock (final-report 3.1;
### author queue 1)
### VERDICT: NOT FIXED. The disclaimer is half right; the other half is
### that a gather manufactures one-sided-evidence pairs that
### abstraction's trigger cannot.

BE HONEST IN BOTH DIRECTIONS, as the task asks.

WHERE THE DISCLAIMER IS RIGHT. R5-3's structural point is correct and I
accept it: the deadlocked pair is by construction the argmax winner and
its runner-up, so it co-activates on every one of those instances and is
submitted to the three-way test by abstraction's own trigger. Whatever
the test does with a one-datum child is the shared verdict's problem and
DECISION 16's, not this trigger's. Round 4 claimed a mitigation it did
not have; round 5 claims none and disclaims responsibility, and the
disclaimer is sound FOR THAT PAIR. The recorded observation -- that an
H_part win puts the winner's channel at the parent and the starved loser
inherits it, which is the evidence-sharing state final-report 3.1(b)
names as a candidate repair -- is true, is reached through abstraction's
trigger, and is correctly not claimed.

WHERE IT IS INCOMPLETE. A starved concept is starved with respect to ONE
competitor; a gather nominates it against EVERY holder of every node it
touches. Those pairs do not compete, so abstraction's trigger cannot
produce them, so they are this trigger's responsibility by the
document's own division of labour. In that population the starved member
contributes essentially one record, and the arithmetic is the
document's own: the presence route yields +0.405 per channel (converging,
with per-pair eta decaying like 1/n^2 -- my round-4 1.2a, which round 5
accepts), and R-P suppresses it only where the channel is universal. The
value route is worse, because a one-datum member's cold start is priced
by the mature member's posterior: the full +1.8 net at founding grain,
on any channel where the single datum happens to sit within the mature
law's noise. So a gather does create formations from one-sided evidence,
in pairs abstraction would never see, and the document owes that
population an entry rather than a general disclaimer.

WHAT MAKES THIS more than theoretical is that the campaign MEASURED this
species. Final-report 3.5: with the monitor route starved, the
record-comparison route "became the ONLY formation engine -- and its
structure is measurably wrong: cross-kind SPURIOUS PARENTS far over the
declared error budget (99 against a 38.4 budget in one run; 31 against
3.1 in another), hierarchy depth 5-9 where the true depth is 2". A
gather is a record-comparison route with no certificates and an offer
rate raised by O(N_c). Section 13 item 5 cites 3.5 only for the
reversible-route scope question. It is also the closest thing the
campaign has to a measurement of what round 5 would do, and it is
negative.

### 2.4 Context acquisition flood (final-report 3.2; author queue 12)
### VERDICT: UNAFFECTED, TRENDING MILDLY WORSE -- and the document
### reports one load as retired that is not.

The document's own entry (every parent is a new Concept, and under
ruling #11 a new Concept enters contexts through fresh Relationship
nodes) is right and is honestly given. Two corrections.

(a) "Round 4's L-c re-accounting load disappears with L-c" is false, per
1.8(c): 7.3 attaches atomic context re-accounting to every ADOPTION, and
round 5 keeps adoption and raises its rate. My round-4 2.4(b) survives
unchanged.

(b) The concept-side pressure is up, not neutral, because the offer rate
is up by O(N_c) (1.2). More parents, more relationship nodes, more
aliasing under 7.3 item 3, in the tier already flooding at 12x.

The R-J observation (deciding it before the spun-out Section 8.5
proposal, because the shared reading would add context-tier nodes
directly) is right and is well placed.

### 2.5 Verdict attrition and dissolution over-fire (final-report 3.3;
### Q-4; author queue 10)
### VERDICT: UNAFFECTED by exemption, and R-T actively loads the
### over-firing half.

The self-assessment is correct and I would not improve it: reification
is EXEMPT from attrition rather than surviving it, having no pair
monitor and no certification layer, and Section 7 says so without
inventing a guard, which is the right response to my round-4 1.2d.

What the document does not connect: R-T's stated fallback for refused
merges is Section 6 dissolution (1.9b), and dissolution is the half of
3.3 that the closeout could NOT attribute -- "the 106 false
consolidation-shape fires, all dissolution-shaped, reproduce unchanged
on both closeout arms; the single-stream verdict-basis question remains
the suspect and remains an author surface". So round 5 adds load to the
one measured failure it does not inherit passively but actively feeds.

The attrition half is also relevant in the trigger's favour and unclaimed:
54.8 percent of monitor retirements are ONE-SIDED, i.e. the same
starvation as 3.1 seen from the monitor side. A gather is not routed
through monitors at all, so it is genuinely immune to that failure mode.
That is worth one honest sentence in the document -- it is the strongest
"what would it fix" the mechanism actually has, and the document does
not make it.

### 2.6 Transfer handoff (final-report 3.4; author queue 11)
### VERDICT: UNAFFECTED. The document's entry is correct.

REBUTTAL C stays verified across five reviews: (C,K) -> transform edges
are pure PresenceEdges, 7.1 selects T* by smoothed criteriality and
asserts T*'s own deltas, so an inherited participation edge returns the
same predictive object as an own one. The document is right that the
question is live again rather than moot (a round-5 parent can hold
transform structure), and right that REBUTTAL C is why it is not a new
problem. The three open pacing questions apply unchanged. Nothing to
attack; note only that 1.6's keying problem applies here too -- an
inherited transform channel is inherited per (C, K), and which K the
child reads under a parent's key is not stated anywhere.

### 2.7 Summary table

  deep-hierarchy stall ........ ENABLES A FIX (reach, unbroken 5
                                rounds); SHAPE now correct and free;
                                NOT FIXED -- transform channel keyed
                                per (C,K), R-I omits the reading that
                                would work, R-P suppresses the broadest
                                structure, and the worked flagship is
                                inverted against the campaign's own gym
                                (2.1, 1.5-1.7)
  red / above / fast .......... UNAFFECTED; correctly withdrawn; the
                                hand-back is the document's best new
                                content (2.2)
  commit-routing formation .... NOT FIXED; the disclaimer is sound for
                                the deadlocked pair and incomplete for
                                the pairs a gather manufactures; 3.5 is
                                the measured precedent and it is
                                negative (2.3)
  context flood ............... UNAFFECTED, mildly worse; one load
                                reported as retired that 7.3 attaches
                                to the surviving operation (2.4, 1.8c)
  verdict attrition ........... UNAFFECTED by exemption; R-T feeds the
                                over-firing half; the one-sided-monitor
                                immunity is a real unclaimed credit
                                (2.5)
  transfer handoff ............ UNAFFECTED (2.6)

--------------------------------------------------------------------------
## 3. VERDICT
--------------------------------------------------------------------------

PARTIAL_OTHER_ISSUES_REMAIN. confident = TRUE.

WHY PARTIAL AND NOT NOT_THE_SOLUTION. For the first time in five rounds
the mechanism is made entirely of designed parts. Every private device
that carried a fatal defect -- eta_e, eta_G, ml_real, the shatter floor,
the greedy chain over a Galois closure, D*, the two-stage screen,
L-a/L-b/L-c, step 4 -- is deleted rather than patched, and what replaces
them is 2.1-2.3, 3.1, 5.3, 6, 7.1 and 7.2 verbatim. The frame question
is answered correctly and against the frame as posed: ONE generator, TWO
triggers. The reach argument, which is the whole reason to want this,
survives a fifth attack unbroken and is a set-theoretic property rather
than an assertion. The adoption arithmetic is now exact, the hysteresis
is 7.2's, the cost is stated in abstraction's own currency, and the
document concedes -- correctly and in its own voice -- that it answers
no tex TODO, fixes no measured issue, and demonstrates nothing. Those
are the concessions of a proposal that has stopped over-claiming.

The remaining defects are real and block adoption AS WRITTEN, but they
are defects of BREADTH and of BOOKKEEPING, not of kind, and every one of
them has a repair in the sources:

- The enumeration drops ruling #9's "weighted by edge precision" and the
  tex's "strength of sculpted edges", which is an unmarked amendment to
  a RULING, and R-A's proposed replacement text asserts the weighting
  the mechanism deleted (1.1). Repair: spec 3.4's stab set.
- With P1 -- the only supply that needs no author decision -- s = N_c by
  construction, so the trigger is a per-episode all-pairs pass, which is
  the clustering pass DECISION 3 disclaims, and the O(s^2) bound is
  stated without stating that s is the ontology (1.2). Same repair.
- The placement marginal rewards agreement without bound and caps
  disagreement at log 2, so at maturity two agreeing channels out of
  seven beat five disagreeing ones; under co-activation that asymmetry
  is masked, and an unweighted gather is the first mechanism to exercise
  it (1.3). This one is not reification's to repair -- it is the
  abstraction draft's semantics of a KIND -- but it is reification's to
  surface.
- R-P's property (c) limit is +log[(1+e^inner)/(1+e^ml_sep)] ~ 1/(2(N+1)),
  not 0; the two worked numbers are understated by 1.7x and 4x (1.4).
- The flagship transform route needs shared context keys (2.2's channel
  is per (C,K)), returns (C,K) holders rather than concepts, and needs a
  third reading of R-I that R-I does not offer (1.6); and the worked
  example is inverted against threetier, where domes are standers (1.7).
- Adoption is unpriced by inheritance and now offered O(N_c) times per
  episode instead of once per encounter (1.8a); 5.3's root-INDIVIDUAL
  scope is still unmarked (1.8b); and 7.3's re-accounting load is
  reported as retired when it attaches to the surviving operation
  (1.8c).
- R-T is a trigger-conditioned hypothesis space, so Section 12's "one
  verdict" sentence needs repair, and R-T's fallback routes through
  dissolution, the mechanism measured to over-fire by one to two orders
  of magnitude (1.9).

None of these is a defect that the frame cannot survive; several make
the proposal SMALLER again, which has been the direction of travel for
two rounds. That is PARTIAL, not NOT_THE_SOLUTION.

WHY confident = TRUE, which no prior round claimed. The verdict is
bounded on both sides by structural facts rather than by the state of
the argument.

The CEILING is structural. FIXES_ABSTRACTION would require the proposal
to fix abstraction, and it cannot, for reasons no further round can
change: nothing here can be run (the exercise is a paper exercise, and
the document says so eleven times); the tex TODO is closed against this
mechanism by rulings #4 and #7 and correctly handed to a different,
undesigned mechanism (a vocabulary-growth event over a region of a
continuous law); the campaign's own priority ordering puts the
commit-routing ruling FIRST and every hierarchy question downstream of
it ("Everything else about hierarchy is downstream. One ruling, one
re-run"); and the flagship case cannot be demonstrated without a probe
world that does not exist. A perfect round 6 answers exactly as many
TODOs and fixes exactly as many measured issues as round 5 does: zero.

The FLOOR is structural too. NOT_THE_SOLUTION would require the frame to
break, and after five rounds the frame is a single sentence -- a gather
proposes pairs that share a node; the pairs go to abstraction's existing
test -- resting on a set-theoretic property (neither trigger's reach
contains the other) that is not the kind of claim a further draft can
falsify. Round 5 has no private machinery left in which a fatal defect
could hide; the defects above live in the trigger's breadth and in one
limit, and repairing them makes the proposal more conservative, not less
sound. The one way to fall to NOT_THE_SOLUTION would be a round 6 that
re-invents private devices to fix 1.2 and 1.3, and the correct repair for
both is a deletion (use 3.4's stab set), not an invention.

So the interval is closed: PARTIAL is both the ceiling and the floor,
and I do not expect a sixth round to move it. What a sixth round CAN do
is make the author's decision cheaper, and that is what I would ask for.

WHAT I WOULD ASK THE PROPOSER TO SETTLE FIRST, if there is a round 6:

(i) THE ENUMERATION. Take 3.4's stab set -- the holders whose positive
set contains the observed value -- as S(f), and say what it costs and
what it saves. It restores ruling #9's precision weighting, restores the
tex's "strength of sculpted edges", removes R-R, removes the prefilter
question, removes the all-pairs pass, and shrinks R-A. If you decline
it, say why the unweighted support set is the right object in the face
of three sources that say the weight is the mechanism.

(ii) R-A's TEXT. Rewrite it to describe the mechanism you have. And tell
the author which half of the separation sentence ruling #9 has already
superseded ("Both ride spreading activation") and which half you are
asking to delete (grouping by STRENGTH). Those are different requests
and only the second is yours.

(iii) PROPERTY (c). Correct the limit and the two worked numbers, and
restate the property as suppression by ~1/(2(N+1)) rather than
neutrality. Then say, in the same place, that the suppression is
strongest for the broadest shared structure, which is the flagship
target (1.5).

(iv) THE ASYMMETRY. State plainly that H_part's per-channel reward is
unbounded above and its penalty capped at log 2, work the a-of-C
arithmetic, and ask the author whether "two agreeing channels out of
seven, with the other five in total disagreement" should be a KIND. That
is the abstraction draft's question, but a gather is what makes it
operative, and no one has asked it.

(v) THE FLAGSHIP. Either name a world in which striders and domes share
structure, or drop the example: in threetier, dome is the STATIC kind of
the STANDER super-kind, super-kinds "share only the innate endowment",
and the worked pair is the pair that must not pool. Replace it with the
probe world you already specify, and state the transform channel's
(C, K) keying as a precondition rather than assuming it.
