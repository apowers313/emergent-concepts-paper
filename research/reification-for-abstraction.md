# Reification as a Second Way to Propose Concepts for Comparison

A report for the author. 2026-08-06.

This document is self-contained. Every term of art is defined where it
is first used, and the small glossary in Section 0 covers the ones that
recur. Nothing described here has been implemented, run, or measured;
it is a design proposal plus the record of five rounds of adversarial
review of that proposal. All numbers are hand arithmetic on the
theory's own conjugate formulas, and where a reviewer recomputed a
number, the reviewer's value is the one printed.

--------------------------------------------------------------------------
## 0. Glossary (read once; everything after this uses these words)
--------------------------------------------------------------------------

NODE. Anything in the graph that edges point at: a Concept, a feature
type (SHAPE, HUE, SIZE), a transform, a Context, a Relationship.

EDGE. A Concept's sculpted link to a node. Every edge carries a
PRESENCE distribution (Beta counts: how reliably this concept shows
this structure; its mean is the CRITERIALITY) and, where the node is a
measurable quantity, a VALUE distribution (Normal-Gamma: what values
this concept shows on that node).

CHANNEL. One scored dimension of comparison between two concepts: one
feature's presence, one feature's value law, one transform's outcome
statistics, one context relationship. When two concepts are compared,
they are compared channel by channel.

BACKGROUND NODE. One per feature type, part of the innate endowment.
It holds the world's own base rate q_f for that feature type: how often
anything at all shows it, and what the raw range of values is. It is
what "the world already explains this" is measured against.

SPREADING ACTIVATION. The theory's existing mechanism: a shared node
sends activation to every concept that holds an edge to it, weighted by
edge precision.

GATHER. Spreading activation run outward from one known shared node to
collect the concepts that hold it. This is the reification side.

COMPETITION. Spreading activation run inward from an input, so several
concepts light up at once and compete to explain it. Two concepts that
both light up are CO-ACTIVATED. This is the abstraction side today.

THE SAMENESS COMPARISON. The existing test that decides what to do with
two concepts placed side by side. It scores, on all the evidence both
concepts hold, three or four rival hypotheses:
  - SEPARATE: they are two unrelated concepts, each with its own laws.
  - PARENT: they are two children of one new parent concept; the
    channels they agree on live once, at the parent; each child keeps
    only the channels where it genuinely differs (its OVERRIDES).
  - MERGE: they are one concept, and tokens routed to either are tokens
    of the same thing.
  - ADOPT (only when one of the two is already a parent): the other
    becomes a further child of it.
The winner is whichever scores highest. There is no similarity cutoff
and no threshold; the score is a marginal likelihood (the probability
of all the recorded evidence under that hypothesis) minus a structural
price for each new concept posited.

NATS. The unit those scores are in (natural-log probability units). A
gain of about 3 nats is the illustrative price of positing one new
concept, used throughout as a yardstick. The true price is set by a
quantity the theory deliberately leaves open (the reserved novelty
mass), so every number below is a SHAPE, not a LOCATION: it says how
the gain grows with evidence, not exactly where the boundary sits.

POOLING. Letting two concepts' records on one channel be explained by a
single shared law rather than two private ones. Pooling wins when their
records agree.

HOIST. The action taken when PARENT wins: the shared channels move up
to the new parent, the children's copies retire, and each child's own
records are replayed against the pooled law so that a child which
genuinely diverges earns back its own overriding edge on the spot.

DEAD ZONE / HYSTERESIS. The existing anti-flapping device: a structural
change only fires when it wins by more than the running average
per-encounter wobble of that same score difference. It is measured from
the system's own history, not tuned.

--------------------------------------------------------------------------
## 1. One-page summary
--------------------------------------------------------------------------

THE PROBLEM. Concept abstraction currently has exactly one way to
decide which two concepts to compare: they must have COMPETED to
explain the same input. The measured trigger-gap analysis makes the
consequence precise. Two kinds that are perceptually distinct never
confuse, so they never co-activate, so no parent over them is ever
proposed, no matter how much structure they share. "Creature" over
striders and domes is exactly that case: it is a SHARED-STRUCTURE
grouping (they move, they share transform families, they participate in
the same kinds of relations), not a confusion grouping. As long as
competition is the only proposer, deep hierarchies stall at the first
tier in any world whose kinds are easy to tell apart.

THE PROPOSAL, IN ONE SENTENCE. Reification becomes a second TRIGGER and
nothing else: at the end of an episode, for each shared node the
episode touched, gather the concepts holding an edge to it and hand the
resulting PAIRS to the sameness comparison that already exists. It has
no verdict of its own, no action of its own, no admissibility rules of
its own, and no hysteresis of its own.

THE VERDICT, PLAINLY. PARTIAL. The proposal is worth having and it is
not ready to build.

  WHAT IS SOUND. The reach argument survived five adversarial rounds
  unbroken, and it is not an assertion but a set-theoretic fact:
  competition can only offer pairs that compete; a gather can offer
  pairs that never do; neither one's reach contains the other's. The
  final round is made entirely of parts the theory already has -- every
  private device invented in earlier rounds was found defective and has
  been deleted rather than patched. The frame question ("one hierarchy,
  two generators?") has an answer, and it is a simpler one than the
  question assumed: ONE generator, TWO triggers.

  WHAT IS NOT ESTABLISHED. Nothing here has been run, so nothing is
  demonstrated. It answers none of the paper's open TODO ("how do red,
  above, fast become concepts?") -- that question is closed against
  this mechanism by your own rulings and needs a different, undesigned
  mechanism. It fixes none of the four measured problems from the
  experimental campaign, and it makes two of them mildly worse. And the
  flagship case it exists for -- "creature" -- is reachable in
  principle but does not go through as worked, for three separate
  reasons given in Section 5.

  WHAT BLOCKS IT AS WRITTEN. Three things, all repairable, all pointing
  the same direction (make the trigger SMALLER and more selective).
  The largest is that the proposal's enumeration step ignores edge
  strength, which is the one thing your paper and your own ruling both
  say the reification grouping IS. The repair already exists in the
  architecture: use the value-indexed lookup the matching layer already
  performs, instead of listing every holder of the node.

WHAT YOU HAVE TO DECIDE. Two decisions gate everything (Section 6):
whether to amend the paper's sentence separating reification from
abstraction, and whether to add a "the world already explains this
channel" option to the per-channel scoring. Everything else is either
downstream of those or is a defect in supporting documents that you
should fix regardless.

--------------------------------------------------------------------------
## 2. The final proposed approach
--------------------------------------------------------------------------

### 2.1 The mechanism, stated completely

Reification, in this proposal, does exactly one thing: it decides WHICH
PAIRS OF CONCEPTS GET COMPARED. It decides nothing else, and anything
it gets wrong the comparison refuses.

  1. TRIGGER (new). At episode commit, for each shared node the
     episode's bound tokens actually touched, run one gather from that
     node.
  2. ENUMERATION (new). Collect the concepts holding an edge to that
     node. Call that set S.
  3. NOMINATION (new). Submit the admissible pairs of S to the existing
     sameness comparison.
  4. EVERYTHING AFTER THAT IS EXISTING MACHINERY, VERBATIM: which pairs
     are admissible, the three- or four-way scoring, the structural
     price per new concept, the dead zones, the hoist with immediate
     override replay, eviction, and dissolution.

That is the whole design. Its smallness is the point: four earlier
rounds each added private machinery to this trigger, and in each round
the reviewer found the fatal defect inside the private machinery rather
than inside the idea (Section 3).

### 2.2 What can be gathered from

A node can be gathered from when three things hold: activation can
spread from it (it is a real node in the graph); two or more concepts
hold an edge to it; and it has a background node supplying the world's
base rate, so the comparison can ask whether the world already explains
it.

  AVAILABLE TODAY, NO DECISION NEEDED: FEATURE TYPE NODES. The innate
  endowment already gives one background node per feature type, every
  valued edge already points at it, and the matching index already
  enumerates the holders. A gather from SHAPE returns every concept
  that has a shape, and the comparison decides which of them share one.
  This is the working supply.

  AVAILABLE IF YOU RULE ONE WAY: TRANSFORM NODES. Your ruling on
  spreading activation names "transform" as one of the shared nodes
  activation spreads from. A supporting spec keys transform edges per
  (concept, context key), which would make them unshareable. The ruling
  outranks the spec, but the conflict is real and unresolved, and the
  flagship "creature" case depends on it (Section 5, issue 2).

  CONDITIONAL, AND NO LONGER PRIMARY: PART CONCEPT NODES. The
  within-concept form of reification (features that move together and
  keep constant relations get bundled into a part concept, "fingers are
  part of hand") mints a part concept per firing with no reuse rule, so
  today every part type has exactly one holder and there is nothing to
  gather. Making it reuse part types is a separate fix (Section 6).

  OUT PERMANENTLY: CONCEPT-SIDE RELATION PARTICIPATION. Your ruling
  that concepts reach contexts only through Relationship nodes leaves
  no per-concept tally to gather from.

  WRONG TIER, SPUN OUT: CONTEXT-TO-RELATIONSHIP AGGREGATION. A gather
  from a shared Relationship node returns CONTEXTS and would build a
  parent CONTEXT (a situation-kind). That is a real and separately
  documented gap, but it deepens the context hierarchy, not the concept
  hierarchy, and it is not carried here.

### 2.3 The evidence the comparison reads

The nominated pair is scored on everything both concepts hold: feature
presences, feature values, context relationships, and transform outcome
statistics. This is a change from earlier rounds, which restricted
reification to presence evidence only, and it is the change that makes
the flagship case reachable at all: what striders and domes are
supposed to share is transform families and feature structure, not a
presence tally.

ONE ADDITION TO THE SCORING IS REQUESTED, AND ITS SHAPE MATTERS.

Today, each channel is placed either "pooled at a parent" or "separate
at the children". The proposal adds a third possibility, BACKGROUND:
the world's own base rate already explains this channel, and no
concept-specific law is posited at all. The construction is NESTED, not
flat: first decide, on a fair coin, whether the channel is
world-explained or concept-explained; then, inside concept-explained,
apply the existing pooled-or-separate decision.

Why nested rather than flat matters, in one line: a flat three-way
choice hands every candidate a free credit just for having a bigger
menu, which is what an earlier round did, and it changed every designed
number in the abstraction machinery. The nested form changes none of
them, because on a channel the world cannot explain, the background
term is negligible and the whole expression collapses exactly onto the
existing one.

WHAT THIS BUYS. A gather from a very common node returns almost the
whole ontology, and without this addition every such pair collects a
real reward simply for sharing what everyone has (each concept
otherwise pays separately to learn what the world already knows). With
it, the reward for a near-universal channel is suppressed by roughly
1/(2(N+1)) where N is the pooled observation count -- at two members
with ten observations each, the reward falls from +1.22 nats to about
+0.019. Suppressed, not zero: the proposal's claim that it goes to zero
is arithmetically wrong and is corrected in Section 5, issue 5.

WHAT IT DERIVES, WITH NO CONSTANT IN IT. For an all-present channel
over N pooled observations, a shared law beats the world's base rate
exactly when q_f, the world's rate, is below exp(-log(N+1)/N). At N=30
that ceiling is about 0.89; at N=120, about 0.96. A common channel can
eventually earn a shared law, but only after the members have
out-predicted the world's own rate. This is a self-tightening boundary
measured from the world, not a tuned threshold.

### 2.4 The comparison it feeds, and the one branch refused

An admitted pair goes to the existing argmax. Ancestor pairs are
excluded (their evidence is already double counted). Sibling pairs can
found an intermediate level. A root paired with an existing parent goes
to the four-way argmax in which ADOPTION dominates founding a new
parent, because adoption posits no new concept and so pays no
structural price.

ONE BRANCH IS REFUSED, DELIBERATELY. A gather-nominated pair may not
win MERGE. The argument: merging asserts that two concepts are ONE, and
the evidence that licenses that assertion is competition -- these two
were rival explanations of the same instance and neither won
decisively. A gather supplies no such evidence; it says only that two
concepts share a node. Grouping on shared structure and asserting
identity are different claims and only the first follows from a gather.
The practical stake is the campaign's single cleanest measured result,
zero false merges. The cost of refusing is small in principle: a pair
that ought to merge rests at PARENT instead, and the existing
dissolution mechanism can complete the merge later. The reviewer's
objection to that fallback is in Section 5, issue 7.

### 2.5 Worked example 1: how a three-level hierarchy actually forms

This is the case the design is shaped by, worked with arithmetic.

  STEP 1. Dogs and Cats are two unparented concepts that both hold FUR.
  A gather from FUR returns both; the pair is admitted; the comparison
  runs on ALL their channels, not just fur. FUR ALONE DOES NOT PAY FOR
  A PARENT: one all-present shared channel at two members with ten
  observations each is worth +1.22 nats against an illustrative 3.0-nat
  price, and even at 100 observations each it is only +3.25, i.e.
  marginal. The parent forms when the pair ALSO pools close-valued
  channels (about +1.8 nats each at founding grain) or further presence
  channels: roughly two shared close-valued channels, or one plus two
  presence channels, at age zero. On a win, the shared channels hoist
  to MAMMALS and Dogs and Cats keep only what they overrode.

  STEP 2. Horses arrives, also holding fur. The gather from fur now
  returns MAMMALS (which holds it) and Horses. That is a root-parent
  pair, so it goes to the four-way argmax, where adoption dominates:
  HORSES BECOMES A THIRD CHILD. Its records are scored against MAMMALS'
  whole effective structure, including the channels Horses does NOT
  hold, which score as absences and COST. With nine existing children
  at ten observations each and an adoptee at ten, the incremental
  saving is +2.294 nats.

  STEP 3. Each further mammal kind repeats step 2. After ten kinds
  there is ONE MAMMALS WITH TEN CHILDREN, not a ten-deep spine, and no
  private rule was needed to get there. (Getting this shape right cost
  an earlier round a bespoke device, which is Section 3's story.)

  STEP 4. A finer level comes free: Dogs and Wolves, both children of
  MAMMALS, sharing further structure MAMMALS does not hold, found
  CANIDS as an intermediate.

### 2.6 Worked example 2: the flagship, and why it does not yet go
### through

"Creature" over striders and domes is the case the trigger gap names.
The argument for reachability is: the theory does keep transform
OUTCOME statistics and feature VALUE laws, and the comparison scores
both, so a gather from a location-transform node would return movers
and standers alike, and the comparison would separate them on outcome
evidence -- a separation impossible on presence evidence alone, where a
stander HOLDS the location transform with a delta of about zero and
looks identical to a mover.

THE REVIEWER ESTABLISHED THAT THIS WORKED EXAMPLE DOES NOT HOLD, ON
THREE COUNTS, AND THE AUTHOR SHOULD SEE ALL THREE:

  (a) The transform channel is keyed per (concept, context key). Two
      concepts gain nothing on a transform channel unless they have
      records under a SHARED context key. Two kinds that never confuse
      are among the least likely pairs to share one, and the measured
      context flood makes key sharing rarer still.
  (b) The holder of a transform edge is a (concept, context key) pair,
      not a concept. Projecting a gather's return to concepts is an
      aggregation step nothing in the design describes.
  (c) In the only experimental world where striders and domes both
      exist, DOME IS THE STATIC KIND. Its shape and speed are the
      STANDER super-kind's constants; strider's are WALKER's; and the
      world's own documentation says super-kinds share only the innate
      endowment. So on that world the pair (strider, dome) is precisely
      the pair whose motion channels must NOT pool. The worked example
      is not merely unrun, it is inverted against the world it names.

None of that breaks the reach argument -- "creature" over kinds that
genuinely do share structure is still the right target -- but the
example must be replaced by a probe world that does not yet exist: one
containing kinds that share structure and never confuse, plus an inert
class that shares nothing. For a shared all-present channel at twelve
members and ten observations each, the gain against the background
falls off sharply with how common the node is: about +23 nats at a
world rate of 0.50, +22 at 0.79, +7.2 at 0.90, +0.4 at 0.96, and
essentially nothing at 0.99. So such a world's distinguishing channels
must be genuinely uncommon for one shared channel to carry a formation
by itself.

--------------------------------------------------------------------------
## 3. Why this shape: the designs that were tried and killed
--------------------------------------------------------------------------

The proposal went through five drafts, each adversarially reviewed. The
useful summary is that EVERY FATAL DEFECT WAS FOUND INSIDE MACHINERY
THE PROPOSAL INVENTED FOR ITSELF, and the final draft is what is left
after all of it was deleted. Reading the graveyard is the fastest way
to see why the surviving shape is the shape.

DRAFT 1: REIFICATION AS ITS OWN SCORE. A bespoke per-node statistic
decided which nodes were "strong enough" to group on, and a bespoke
verdict decided what to build. Killed on: the statistic was undefined
for two of the three kinds of node it claimed to cover; it dropped a
factor that dominated the one it kept; at cold start every edge is born
active so the statistic had zero selectivity; it was monotone in the
number of holders, so it could not discriminate; and run forward it
formed one universal root and then deadlocked. Also flagged: the parent
it built was not the inherit-and-override parent the abstraction design
defines, and the paper amendment it required was unmarked.

DRAFT 2: A SEPARATE VERDICT ON PRESENCE EVIDENCE ONLY. Reification got
its own three-way placement decision but was restricted to pure
presence channels, so that it could never found a value law it had not
evidenced. Killed on: the restriction made the primary supply
unreachable; the trigger was selective exactly where there was no
supply and unselective exactly where supply was claimed; a section of
it violated your rulings dropping categorical features; and the
deepest objection, which took three more rounds to answer -- TWO
VERDICTS MAKING THE SAME DECISION ON THE SAME CHANNELS MEANS THE
WEAKER ONE ACTS FIRST AND MOVES THE STRUCTURE.

DRAFT 3: PLACEMENT ACROSS DEPTHS, AND AN ADDITIVE FOUNDING. Killed on:
the verdict scored a structure the action did not build; the additive
founding created a state your structural-inheritance ruling forbids;
and worked through, the mechanism produced a LADDER (a deep spine of
nested parents) rather than levels.

DRAFT 4: THE LARGEST ONE, AND THE ONE WITH THE MOST PARTS. It added a
private adoption-pricing rule, a bespoke hysteresis statistic, a
"realized partition" and a refounding step, a two-stage screen to
control cost, a greedy walk over a lattice of candidate groupings, and
a "shatter floor" to stop bad channels from being pooled. Killed,
item by item:
  - the adoption rule priced adoption against a baseline that does not
    exist under the moving action, over-stating the gain by about 8x,
    and the over-statement GREW with the number of children already
    present, which is exactly backwards;
  - the hysteresis statistic was not the theory's statistic (it
    measured the standard deviation of levels where the theory measures
    the mean absolute per-encounter increment), and under the faithful
    reading it decayed to zero exactly where it was deployed;
  - the refounding step was not the designed hoist, and having it would
    have falsified the claim that both triggers execute the same
    action;
  - the two-stage screen was not an upper bound, and a worked
    counter-example showed it screened out exactly the candidates the
    round had added;
  - the greedy walk's selection rule turned out to be approximately a
    maximum-area criterion, which is a known-poor rule;
  - the flat three-way placement (with a uniform prior over three
    options) handed every candidate a free credit of about +0.29 nats
    per irrelevant channel, so a candidate with enough mutually
    irrelevant channels formed on accumulated leakage alone;
  - and the presence-only restriction, inherited from draft 2, excluded
    all three of the things the flagship case is supposed to share.

DRAFT 5, THE PROPOSAL IN SECTION 2. Every one of those parts is
deleted, not patched. What replaced them is the existing machinery
used verbatim. The one repair that forced all the others was this: the
adoption pricing had to be the existing all-channel one, and once it
is, the presence-only restriction cannot survive, and once THAT goes,
the flagship's evidence (values, transform outcomes) is back inside the
scoring and draft 2's "two verdicts" objection dissolves, because there
is now only one verdict. One repair answered both standing findings,
and it answered them by making the proposal smaller.

TWO ALTERNATIVES WERE CONSIDERED AND SET ASIDE, ON PURPOSE:
  - TWO HIERARCHIES (let reification build a shared-structure taxonomy
    of its own, separate from abstraction's). Rejected on the paper's
    authority: there is one is-a hierarchy, and recognition returning
    the most specific node presumes one. Two would immediately need a
    cross-hierarchy placement rule.
  - COMPARING ALL MEMBERS AT ONCE rather than pairwise. It is the
    natural generalization and was declined because pairwise nomination
    plus adoption reaches the same many-child parents (Section 2.5)
    without extending a designed test, and the all-at-once version
    reintroduces a question about which partition is the right one that
    the pairwise version never has to ask.

--------------------------------------------------------------------------
## 4. How it integrates with abstraction
--------------------------------------------------------------------------

### 4.1 The answer to the framing question is not the framing question

The framing offered was "one hierarchy, two generators". After five
rounds the honest answer is narrower and better:

  ONE GENERATOR, TWO TRIGGERS.

There is one hierarchy, one parent form (a concept with children), one
inheritance semantics, one evidence basis, one verdict, one action
(hoist with immediate override replay), one structural currency (the
price per new concept), and one hysteresis construction. What differs
is ONLY WHICH PAIRS GET TESTED.

  COMPETITION proposes pairs that CONFUSE. It can nominate any two
  concepts that were rival explanations of one input. It cannot
  nominate two concepts that are always easy to tell apart, however
  much structure they share. That is the measured gap.

  A GATHER proposes pairs that SHARE A NODE. It can nominate two
  concepts that have never once competed. It cannot nominate two
  concepts that share no node at all, and it carries no evidence
  whatsoever about identity, which is why the merge branch is refused
  to it.

Neither reach contains the other. That is the whole argument for having
both, and it is the part no review could break.

WHAT THE FRAME COSTS, AND IT IS ONE THING. A gather hands abstraction
pairs it would never otherwise see, and the comparison will sometimes
say yes to them. That is the mechanism, not a bug: the commitment being
made is that TWO CONCEPTS THAT SHARE ENOUGH STRUCTURE, AND AGREE ABOUT
IT, BECOME SIBLINGS UNDER A PARENT, WHETHER OR NOT ANY INSTANCE EVER
MADE THEM COMPETE. If you do not want that commitment, this proposal is
not for you, and the trigger gap stays open.

### 4.2 The paper amendment this needs, stated as your decision

Your paper currently says, in the Concept Abstraction subsection:

  "Co-activation during matching leads to abstraction and is a
  different mechanism than reification. Reification uses strength of
  sculpted edges as a grouping mechanism, not co-activation."

That sentence, as written, forbids this proposal. Commissioning a
gather-side proposer for abstraction crosses exactly that line. This
report does not assume the amendment; it asks for it, and it is your
decision to make knowingly, not a free addition.

TWO HALVES, AND ONLY THE SECOND IS ACTUALLY BEING REQUESTED HERE. This
distinction was the reviewer's, and it is important:

  (a) "A DIFFERENT MECHANISM". Your own ruling on spreading activation
      has already superseded this half. It says both reification and
      abstraction ride spreading activation, and that "it is not a
      mechanism difference between them" -- the difference is gather
      versus competition. Nothing new is needed here.
  (b) "USES STRENGTH OF SCULPTED EDGES AS A GROUPING MECHANISM". This
      half is untouched by any ruling, and the proposal as written
      DELETES it: its enumeration lists every holder of a node and
      ignores edge strength entirely. That is the actual request, and
      it is a request to alter a commitment that appears in your paper,
      in your ruling ("weighted by edge precision"), and in the
      Reification bullet ("uses strength of PresenceEdges") -- three
      places, two of them author-level.

      THE REVIEWER'S POSITION, WHICH THIS REPORT ENDORSES, IS THAT YOU
      SHOULD NOT GRANT (b), BECAUSE THE MECHANISM DOES NOT NEED IT.
      See Section 5, issue 1: the architecture already contains a
      strength-weighted retrieval that does the same job better.

PROPOSED REPLACEMENT TEXT, IF YOU GRANT THE AMENDMENT. This is the
proposal's draft, offered for you to write, rewrite, or reject:

  "Two things bring concepts together for comparison. Co-activation
  during matching proposes concepts that competed to explain the same
  input. Reification proposes concepts that share a node: the strength
  of the sculpted edges pointing at that node, weighed against how
  common the structure is in the world, gathers its holders. The two
  triggers reach different pairs -- a gather reaches concepts that
  never compete -- and both hand what they find to the same comparison,
  which weighs one parent concept against two separate ones on all the
  evidence, hoists the structure they share, and leaves each concept
  holding only what it overrides."

WARNING ABOUT THAT TEXT AS IT STANDS. It says the STRENGTH gathers the
holders. The proposal as written does not do that. Either the
mechanism adopts the strength-weighted retrieval (Section 5, issue 1)
and the text is true, or the text must be rewritten to say that the
node's support set gathers the holders. Ratifying the text while
commissioning the current mechanism would leave the paper describing
something the design does not do.

THREE FURTHER NOTES ON THE PAPER TEXT:
  - A gather-triggered comparison can end in ADOPTION, an existing
    concept becoming a child of an existing parent. The Reification
    bullet says reification is used "to create new parent Concepts",
    which does not describe adoption.
  - The hoisting bullet enumerates what a new level hoists as "the
    common contexts, feature groups, and transforms". An edge to a
    reified part concept is none of those three, so if part concepts
    are ever made gatherable that list needs a fourth item.
  - NAMING. The paper uses "reification" for two different things: the
    within-concept bundling of correlated structure into a part concept
    (fingers into hand), and this cross-concept grouping. This proposal
    makes the second one a trigger for abstraction. You may prefer to
    keep the word for the first and give the second its own name.

--------------------------------------------------------------------------
## 5. Remaining issues, ranked
--------------------------------------------------------------------------

Ranked by what they block. Issues 1-3 block building the thing at all.
Issues 4-7 block trusting what it builds. Issues 8-11 are inherited
context you should have when deciding.

### ISSUE 1 (BLOCKING). The enumeration ignores edge strength, which
### makes it an all-pairs comparison pass over the whole ontology

WHAT IS WRONG. The proposal's step 2 is "collect the concepts holding
an edge to this node". There is exactly ONE background node per feature
type -- one SHAPE, one HUE, one SIZE. So every concept that has ever
seen a shape holds an edge into SHAPE, and for the one supply that
needs no decision from you, the gathered set is not "bounded by the
concept count", it IS the concept count, for every node, on every
episode. On a fifty-concept ontology with seven feature types that is
about 8,575 full sameness comparisons on the first episode, and the
per-pair caching does not retire it, because every episode's sculpting
re-dirties every pair containing a matched concept.

WHAT IT BLOCKS. Three things at once. (i) It is a clustering pass over
the ontology every episode, which the abstraction design explicitly
disclaims having ("no clustering pass, no similarity cutoff, no
schedule"). (ii) It is what forces the larger half of the paper
amendment in Section 4.2. (iii) It is the mechanism behind issue 3.

THE REPAIR, WHICH IS ALREADY IN THE ARCHITECTURE. The matching layer
does not store a flat list of holders; it stores per-type interval
indexes in which each edge caches the range of values on which its law
beats the world's base rate. The retrieval operation the architecture
actually supports is a LOOKUP BY AN OBSERVED VALUE, returning the
holders whose law gives positive gain on that value. Make that the
gather: at episode commit, for each bound token, the value it actually
presented on a channel looks up that channel's index, and the returned
holders are the gathered set. That gather is selective, is weighted by
edge strength (so it IS your paper's "strength of sculpted edges as a
grouping mechanism" and your ruling's "weighted by edge precision"), is
sub-linear rather than a full sweep, introduces no constant of any
kind, and shrinks the paper amendment to almost nothing.

NEXT STEP. Adopt the value-lookup enumeration and re-cost it, or state
why the unweighted support set is the right object in the face of three
sources saying the weight is the mechanism. This is the single highest-
value change left and it makes the proposal smaller again.

### ISSUE 2 (BLOCKING THE FLAGSHIP). The transform supply does not
### compose, so "creature" is reachable in principle and unworked in
### practice

WHAT IS WRONG. Three separate things, all covered in Section 2.6: the
transform channel is keyed per (concept, context key) so cross-kind
pooling silently requires a shared context key that nothing
establishes; the holder of a transform edge is a (concept, context key)
pair rather than a concept; and the worked example is inverted against
the only experimental world where its objects exist.

WHAT IT BLOCKS. The one case the whole proposal exists for. Feature
values alone give a working supply, but a mechanism that groups on
shared feature values is doing something close to appearance
clustering; transform outcomes are the only channels that could make it
more than that.

THE MISSING OPTION. The individuation question as posed offers two
answers -- transform nodes shared (per your ruling) or keyed per
(concept, context key) (per the spec). The reviewer identified a third
that neither source offers and that would actually work: TRANSFORM
INSTANCES MATCHED OR ACQUIRED ACROSS CONCEPTS, so that two concepts
that move the same way hold an edge to the SAME transform node. That
makes the gather genuinely diagnostic, because sharing the node already
means sharing the motion law. It is the exact analogue of the
match-or-acquire fix needed for part concepts.

NEXT STEP. Rule on transform individuation with the third option on the
table; then specify a probe world (kinds that share structure and never
confuse, plus an inert class) rather than reusing the existing one.

### ISSUE 3 (BLOCKING TRUST, AND NOT REIFICATION'S TO FIX). The
### per-channel scoring rewards agreement without bound but caps
### disagreement at 0.693 nats

WHAT IS WRONG. In the existing comparison, a channel the two concepts
agree on is worth about +1.8 nats at founding and GROWS like half the
log of the evidence count as records accumulate. A channel they
disagree on costs AT MOST 0.693 nats, no matter how badly they
disagree. So with seven scored channels and the illustrative 3.0-nat
price: at founding grain, four agreeing channels out of seven form a
parent; once the pair is mature (about a hundred observations), TWO
AGREEING CHANNELS OUT OF SEVEN BEAT FIVE DISAGREEING ONES, and the five
may disagree by any amount whatever.

WHY IT SURFACES NOW. Under competition this asymmetry is invisible,
because the trigger only ever offers pairs that already agree on most
channels -- that is what confusability means. A gather is the first
mechanism in the design that routinely offers pairs whose channels
mostly disagree. The proposal is transferring a workload onto a
designed test that no one has argued the test is right for.

A RELATED PREDICTION THE PROPOSAL OWES YOU. The proposal argues,
correctly, that a gather from HUE asks which concepts HAVE a hue, so it
produces COLORED, not RED. Read forward, that is also a description of
what this mechanism will MOSTLY BUILD: one-channel parents over
otherwise-unrelated concepts. The background option kills the fully
universal cases, but not the common-but-not-universal ones, which are
the majority of the interesting vocabulary. Two concepts with otherwise
disjoint vocabularies sharing exactly one non-universal presence node
found a parent at around ninety observations each.

WHAT IT BLOCKS. Confidence in what gets built. Not the mechanism's
existence.

NEXT STEP. This is a question about the abstraction design's semantics
of a KIND, not about reification, but a gather is what makes it
operative: SHOULD "TWO AGREEING CHANNELS OUT OF SEVEN, WITH THE OTHER
FIVE IN TOTAL DISAGREEMENT" BE A KIND? No one has asked it. Any fix
must come from the theory (for example, a principled reason the
disagreement penalty is capped, or a derived weighting of channels)
rather than from a tuned floor.

### ISSUE 4 (PRECONDITION). Nothing bounds how many candidates the
### system may test, and this trigger raises the number sharply

WHAT IS WRONG. Per-pair hysteresis stops one pair from flapping. It
does nothing about the number of DIFFERENT pairs offered, and a gather
exists precisely to offer more of them. Two earlier drafts invented a
device to bound this; both devices were wrong, and the final draft
declines to invent a third.

The concrete form is adoption. Adoption is the design's cheapest
structural edit -- it posits no new concept and so pays no novelty
price, only the dead zone -- and the existing design is explicit that
it is offered "once per co-activation, on the pair's own encounter
schedule". A gather replaces that schedule with "every holder of every
observed node, every episode". The design's cheapest unpriced edit
becomes the modal one, offered on the order of the concept count times
per episode instead of once per encounter.

WHAT IT BLOCKS. Commissioning. The measured campaign already identifies
the missing layer that would bound this (a certification layer that
decides when a comparison has earned a verdict); it does not exist yet.

NEXT STEP. Build that layer BEFORE commissioning this trigger. The
honest statement is that reification increases the load on a discipline
the design does not yet have, and that is a reason to build the
discipline first, not to bolt a guard onto the trigger.

### ISSUE 5 (CORRECTION, PLUS A REACH LIMIT YOU SHOULD SEE). The
### background option suppresses but does not neutralize, and it
### suppresses hardest exactly where the flagship lives

THE CORRECTION. The proposal claims that as a node becomes universal
the reward for sharing it goes to zero, with worked values of +0.014
and +0.005 nats. The limit is not zero. Both background terms are
common to the two branches and cancel, and the residual tends to a
strictly positive constant of roughly 1/(2(N+1)) with N the pooled
observation count. At the proposal's own worked point the correct
values are +0.024 and +0.020, with a limit of +0.019. Quantitatively
this is small (a 98 percent suppression, decaying as evidence grows).
Qualitatively it matters twice: the proposal calls this property "the
whole point of the amendment" and scores the amendment on a limit that
is not the limit; and the residual is positive and PER CHANNEL, so a
gather returning the whole ontology collects a small credit on every
universal channel at once (about +0.14 nats per pair with seven
universal channels). Restate the property as "suppressed by about
1/(2(N+1))", not "neutralized", and it remains a good amendment.

THE REACH LIMIT. The derived ceiling says a structure present on more
than about 96 percent of observations can never fund a parent on that
channel. But a SUPERORDINATE CATEGORY IS BY DEFINITION DEFINED BY
WIDELY SHARED STRUCTURE. "Creature" is a grouping over what most
animate things have, and the more creature-dominated the world, the
closer this amendment comes to pricing exactly those channels as
world-explained. This is arguably the right Bayesian answer ("if
everything has it, it is not a kind distinction"), but it is a CEILING
ON HOW SUPERORDINATE A GATHER-FORMED PARENT CAN BE, and you should see
that half when deciding, not only the safety half.

NEXT STEP. Correct the property statement and state both halves next to
each other.

### ISSUE 6 (BOOKKEEPING, AND IT AMPLIFIES A MEASURED FRAGILITY).
### Adoption's scope and its re-accounting load

Three items, all small individually:
  (a) The existing adoption rule is scoped to a root INDIVIDUAL being
      adopted by a parent. The worked example adopts a root KIND that
      may carry its own subtree, which pulls a whole subtree under a
      parent on one verdict. The pricing objection is gone (the scoring
      now covers the adoptee's whole subtree), but the scope extension
      is unmarked.
  (b) The proposal states that a re-accounting load "disappears" with
      the deleted draft-4 rule. It does not. The atomic re-accounting
      discipline attaches to the OPERATION, not to the scoring rule,
      and adoption survives and gets more frequent.
  (c) That discipline exists because, across nine audited rounds, six
      separate bookkeeping defects arose specifically at moments when
      structure MOVED or was created. A trigger whose entire content is
      "move more structure, more often" is a direct amplifier of the
      design's one measured fragility. That belongs in the risk list,
      not in a sentence claiming a load was removed.

NEXT STEP. Mark the scope extension; correct the claim; add structure
movement to the risk list.

### ISSUE 7 (A GOOD IDEA WITH A BAD FALLBACK). Refusing the merge
### branch converts merge risk into dissolution risk

The argument for refusing merges to gather-nominated pairs (Section
2.4) is the best short piece of reasoning in the proposal, and it
preserves the campaign's cleanest measured result. Two objections
survive:
  (a) It makes the hypothesis space depend on which trigger nominated
      the pair, which is a defensible design but is NOT literally "the
      same verdict for both triggers". The frame claim in Section 4.1
      needs that one repaired sentence: it is one verdict function
      evaluated on two different domains, and the restricted one is
      more conservative, not weaker.
  (b) The stated fallback -- a pair that should merge rests at PARENT
      and dissolution completes the merge later -- routes through the
      campaign's WORST measured mechanism. False dissolutions ran at 60
      to 619 per run against declared budgets under 40, and the
      dissolution-shaped false fires reproduced unchanged on both
      closeout arms. Trading merge exposure for dissolution exposure is
      not obviously a good trade, and it cannot be evaluated from a
      document that cites dissolution as though it were sound.

NEXT STEP. Repair the frame sentence; state the dissolution trade
explicitly so it can be weighed.

### ISSUE 8 (MEASURED PRECEDENT, AND IT IS NEGATIVE)

The campaign already ran something structurally similar. Two formation
routes existed: destructive edits required monitor certificates, while
reversible edits (hoist, devolve, adopt, evict) could also fire from
direct record comparisons. When the certificate route starved, THE
RECORD-COMPARISON ROUTE BECAME THE ONLY FORMATION ENGINE, and its
output was measurably wrong: cross-kind spurious parents far over
budget (99 against a 38.4 budget in one run, 31 against 3.1 in
another), and hierarchy depth 5 to 9 where the true depth is 2.

A gather is a record-comparison route with no certificates and a raised
offer rate. That is the closest thing the campaign has to a measurement
of what this proposal would do, and it is negative. It is not
dispositive -- the earlier run had no background option, no
strength-weighted enumeration, and no dead zones on these pairs -- but
it should be on the table.

### ISSUE 9 (CONCEDED, UNREPAIRED). A sampling bias that pushes toward
### forming

The world's base rate for a node is measured on every bound token; a
concept's own tallies accrue only on tokens that WON the match to it,
and a token missing a feature is systematically less likely to be
routed to a concept that has it. So members' presence counts are biased
upward relative to the world's, and the bias favors "concept-explained"
over "world-explained" -- that is, it biases toward FORMING. The bias
is exactly zero for a node never absent anywhere. No repair exists that
does not require counting absences on tokens the concept did not win.

### ISSUE 10 (INHERITED). What this does not fix, honestly listed

  - THE PAPER'S OPEN TODO ("how do red, above, fast become concepts?")
    IS NOT ANSWERED, and the answer is not a near miss. Your rulings
    say values are continuous only and that categorical features and
    their edges are dropped altogether, so there is no node for "a red
    interval" to gather from. The graph's node is HUE; redness is a
    region of that channel's value law. Worked correctly, a gather from
    HUE produces COLORED, not RED; from a location transform, MOVES,
    not FAST; from a proximity relation, RELATED-TO-SOMETHING, not
    ABOVE. All three TODO items are VALUE distinctions and all three
    need a node that does not exist.
    WHAT IS NEW AND USEFUL: the gap is now precisely locatable. What is
    missing is a VOCABULARY-GROWTH EVENT that mints a node for a REGION
    of a continuous value law without minting a categorical law, and
    supplies it with a base measure so it can be scored like any other
    channel. The theory has exactly one vocabulary-growth event today
    (part-concept minting), and it grows vocabulary by BUNDLING
    channels, not by partitioning one channel's range. That is a
    separate mechanism, undesigned, and it is where the TODO should go.
  - THE COMMIT-ROUTING FORMATION DEADLOCK is not fixed. The deadlocked
    pair (a persistent winner and its persistent runner-up) COMPETES by
    construction, so competition already offers it; whatever the
    comparison does with a starved one-record child is the shared
    verdict's problem. But the disclaimer is incomplete in one
    direction: a starved concept is starved with respect to ONE
    competitor, while a gather nominates it against EVERY holder of
    every node it touches, and those pairs do not compete, so they are
    this trigger's responsibility. In that population the starved
    member contributes essentially one record, and a single datum
    sitting inside a mature member's noise collects the full agreeing-
    channel reward. A gather does manufacture one-sided-evidence
    formations that competition never could.
  - THE CONTEXT ACQUISITION FLOOD is unaffected and mildly worse. Every
    parent this trigger forms is a new concept, and a new concept
    enters contexts through fresh Relationship nodes, which is the
    cold-start chain the flood was convicted as.
  - VERDICT ATTRITION is untouched, and reification is EXEMPT from it
    rather than surviving it: it has no pair monitor and no
    certification layer.
  - TRANSFER HANDOFF is untouched and not newly broken.

### ISSUE 11 (THE ONE UNCLAIMED CREDIT, FOR BALANCE)

The campaign measured that 54.8 percent of pair-monitor retirements are
ONE-SIDED -- the same starvation seen from the monitor side. A gather
is not routed through monitors at all, so it is genuinely immune to
that failure mode. That is the strongest "what would this fix" the
mechanism actually has, and the proposal never claims it.

Separately, and uncomfortably: the campaign's headline is that
appearance clustering recovers true kinds far better than the built
hierarchy does (agreement 0.627 against 0.006). A mechanism that groups
on shared feature values behaves somewhat like appearance clustering,
so on the campaign's own instrument it would probably IMPROVE the
headline. The sharp corollary is that success measured that way would
be indistinguishable from ordinary clustering, and only the transform
channels of issue 2 could make it more than that.

--------------------------------------------------------------------------
## 6. Decisions this needs from you
--------------------------------------------------------------------------

Grouped by what they gate. Working labels from the design notes are in
parentheses so the two documents can be lined up; each decision is
stated in full here so you do not need them.

### THE TWO THAT DECIDE WHETHER THIS EXISTS AT ALL

DECISION 1 (R-A). AMEND THE PAPER'S SEPARATION SENTENCE. Substantive,
not clarifying: it deletes a sentence you wrote deliberately. Full
discussion and proposed replacement text in Section 4.2. Note that your
existing ruling has already superseded the "different mechanism" half;
what is genuinely being asked is permission for a gather to feed
abstraction, and, IF the current unweighted enumeration is kept,
permission to drop grouping-by-edge-strength as well. Recommendation:
grant the first, refuse the second, and take Decision 3 instead.

DECISION 2 (R-P). ADD A "THE WORLD ALREADY EXPLAINS THIS" OPTION TO THE
PER-CHANNEL SCORING, in the NESTED form: place each channel as
world-explained or concept-explained on a fair coin first, then apply
the existing pooled-or-separate decision inside the concept-explained
branch. This form changes none of the existing designed numbers,
because on a channel the world cannot explain it collapses identically
onto the current construction. It is needed because without it a gather
from a near-universal node hands abstraction pairs whose shared
structure is really the world's, and the comparison collects a genuine
reward for universality. It also affects competition-nominated pairs,
which is a feature (the defect is the same there) and a decision (it is
the abstraction design's algebra). Correct its stated limit per Section
5, issue 5, before adopting.

### THE ONE THAT DECIDES WHAT THE TRIGGER ACTUALLY IS

DECISION 3 (NEW, FROM THE FINAL REVIEW). MAKE THE GATHER
STRENGTH-WEIGHTED by using the architecture's existing value-indexed
lookup instead of listing every holder of a node: the observed value on
a channel looks up that channel's index and returns the holders whose
law is compatible with what was actually seen. This restores your
ruling's "weighted by edge precision" and the paper's "strength of
sculpted edges", removes the per-episode all-pairs pass, removes
Decisions 8 and 9 below entirely, and shrinks Decision 1. See Section
5, issue 1. If you decline it, the design owes you an argument for why
the unweighted support set is the right object.

### THE ONE THAT SETS THE FLAGSHIP SUBSTRATE

DECISION 4 (R-I, PLUS THE MISSING THIRD OPTION). TRANSFORM
INDIVIDUATION. Are transform nodes SHARED, as your spreading-activation
ruling has it; keyed per (concept, context key), as a supporting spec
has it, which makes them unshareable; or -- the option neither source
offers -- are transform INSTANCES matched or acquired across concepts,
so that two concepts that move the same way hold an edge to the same
transform node? The ruling outranks the spec, so at minimum the spec
should be corrected or the ruling narrowed. The third option is the one
that would make "creature" work. See Section 5, issue 2.

### THE ONES ABOUT WHAT THE TRIGGER MAY DO

DECISION 5 (R-T). REFUSE THE MERGE BRANCH TO GATHER-NOMINATED PAIRS, on
the argument that identity is a claim only competition evidences,
preserving the zero-false-merge result -- or run one uniform comparison
for both triggers and accept the exposure. If you refuse merges, note
that the fallback routes through dissolution, which is the campaign's
worst-measured mechanism (Section 5, issue 7).

DECISION 6 (R-K). RATIFY THAT A GATHER MAY SUBMIT THE ADMISSIBLE PAIRS
of the gathered set to the comparison. Your ruling licenses the gather
itself (it yields the holders); submitting their pairs is slightly more
than that. If you refuse, the fallback is to submit only the single
strongest pair, which costs coverage and nothing else.

DECISION 7 (R-D). DOES A WINNING SINGLE-CHANNEL CANDIDATE FOUND A
PARENT, OR ACQUIRE A ONE-CHANNEL CONCEPT? Under the existing hoist the
default is a parent, and such a parent is not vacuous (it holds the
channel, its children read it, and it is the coarser match candidate).
Your paper's line that "transforms can be abstracted to concepts...
such as 'fast'" points the other way. A sub-question rides on this: is
a structure-level acquisition made OUTSIDE the token-matching
comparison forbidden by your reserved-mass acquisition ruling, and if
so how does the paper's own Reification bullet survive it?

DECISION 8 (R-G). READ THE REIFICATION BULLET'S "probability ~1" as
presence probability ADJUDICATED AGAINST THE NODE'S WORLD BASE RATE,
rather than as an absolute near one. Under the final design this
governs only an optional cost filter, and Decision 2 performs the same
exclusion inside the comparison either way. Moot if Decision 3 is
taken.

DECISION 9 (R-R). SHOULD THE ENUMERATION SEE ONLY ACTIVE EDGES (the
declared convention that an edge is active at weight one half or more),
or should reification get an access path over all edges of the type?
Moot if Decision 3 is taken.

### THE ONES THAT GOVERN THE PART-CONCEPT SUPPLY (no longer primary)

DECISION 10 (R-L). THE WITHIN-CONCEPT REIFICATION STEP MUST MATCH OR
ACQUIRE: when a bundle of correlated structure is reified into a part
concept, it should run the ordinary reserved-mass comparison against
existing part concepts before minting a new one. As written it mints
unconditionally, which is a novelty decision made outside the
comparison that decides matching (your acquisition ruling, in spirit if
not in letter), and which guarantees that every part type has exactly
one holder, so part concepts can never be gathered from.

DECISION 11 (R-M). TYPE THE CONCEPT-TO-PART EDGE. Three readings: (1) a
pure presence edge; (2) a valued channel carrying the part's pose or
scale, which needs a base measure the spec does not define for
non-extractors; (3) per your rulings that part-whole lives in context
relations and that concepts carry no membership edge, part-of is a
RELATION whose presence lives at the context tier and whose concept
side carries no tally at all -- in which case part concepts are not
gatherable and Decision 10 is moot. Reading 3 is what your two rulings
support against a supporting-spec line. Which governs?

DECISION 12 (R-O). SPEC CORRECTION, NO THEORY CONTENT. The background
nodes derive their absence counts against one global counter running
since cold start, so a feature type first seen late is charged an
absence for every token observed before it existed, and its world rate
sits near zero permanently. That neutralizes Decision 2's background
option on exactly the newest vocabulary. Fix: store a per-node birth
stamp and count absences only since then. One scalar per background
node, needed for that spec's own correctness regardless of this
proposal.

### STANDING CONFIRMATIONS

DECISION 13 (R-B). CONFIRM OR REJECT that the Reification subsection's
two bullets are a producer-consumer pipeline over two different
statistics at two different places (within-concept bundling
manufactures vocabulary; this trigger groups across concepts), rather
than one statistic applied twice. Naming follows from the answer.

DECISION 14 (R-H). CONFIRM that concept-side relation participation is
NOT gatherable, because your ruling leaves no per-concept tally.

DECISION 15 (R-F). ACCEPT that the hierarchy stays a forest: a pair
whose members already have different parents is refused and merely
logged as pressure, because re-parenting has no mechanism. Or
commission that mechanism.

DECISION 16 (R-J). ARE RELATIONSHIP NODES INDIVIDUATED PER CONTEXT, or
by (relation type, argument concepts) and shared? These are not
symmetric options: your own justification for mandatory value matching
("cat near dog versus cat far from dog are different situations with
different predictions") pushes toward PER CONTEXT, which would leave
the context tier with no shared node to gather from at all. The answer
is owed regardless, because it governs how context matching generalizes
across situations. It no longer affects the concept tier.

### QUESTIONS HANDED TO THE ABSTRACTION DESIGN (not amendments; that
### document owes them whether or not this proposal lives)

  O-1. Should the hoist refound the parent's law over the inheritors
       after the override births resolve? As written, the replay that
       decides who overrides runs against a pooled law that still
       contains the overriders' own records. Is the resulting split a
       unique fixed point?
  O-2. The dead-zone scale has no measurement basis at the instant a
       newly created parent channel first consults it.
  O-3. Nothing bounds the number of candidates offered. Per-pair
       hysteresis is a per-pair device. This is Section 5, issue 4, and
       it is a PRECONDITION for commissioning a gather rather than a
       consequence of it.
  O-4. Should "two agreeing channels out of seven, with the other five
       in total disagreement" be a KIND? Section 5, issue 3. A gather
       is what makes this operative, but the answer belongs to the
       abstraction design's semantics.
  O-5. The missing vocabulary-growth event that would mint a node for a
       REGION of a continuous value law without minting a categorical
       law. This is where the paper's red/above/fast TODO belongs.

--------------------------------------------------------------------------
## 7. Closing note on status
--------------------------------------------------------------------------

Five adversarial rounds converged, and the final reviewer recorded the
verdict as bounded on both sides. It cannot rise: nothing here can be
run in a paper exercise, the paper's TODO is closed against this
mechanism by your own rulings, the campaign's own priority ordering
puts the commit-routing question first with every hierarchy question
downstream of it, and the flagship case cannot be demonstrated without
a probe world that does not exist. It cannot fall: after five rounds
the idea is one sentence -- a gather proposes pairs that share a node,
and the pairs go to the comparison that already exists -- resting on a
set-theoretic property that no further draft can falsify, and there is
no private machinery left in which a fatal defect could hide.

So the recommendation is: the REACH is worth commissioning, the SHAPE
is now right and free, and the SUBSTRATE and the DISCIPLINE are not
ready. Decisions 1, 2 and 3 are the ones to make first, and Decision 3
in particular makes the other two smaller.
