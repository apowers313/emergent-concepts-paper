# Reviews of research/abstraction-mechanism-draft.md

Adversarial review record. Each pass is appended below with its date and
verdict. Nothing here is ruled; this is reviewer material for the author
and for the drafting loop.

==========================================================================
## PASS 1 -- Adversarial review (2026-08-03)
## Verdict: NOT APPROVED -- 3 major issues, 13 minor issues
==========================================================================

Scope of this pass: (1) math on the tex's edge laws; (2) consistency with
rulings #5/#9/#10/#11/#12/#13 and the tex; (3) fit to the gym experiment's
measured findings; (4) completeness; (5) readability. All line numbers
refer to the draft as of this pass. Checks were done against
emergent-concepts.tex (sculpting update l.390-392, abstraction section
l.568-588, forgetting l.561-563), research/author-rulings.md,
tmp/matching-clean-room/architecture-spec.md (3.1, 5.2, 8.1-8.3), and
tmp/gym-experiment/final-report.md (2.0, F1-F14).

--------------------------------------------------------------------------
### What checks out (verified, not taken on trust)
--------------------------------------------------------------------------

- THE THREE-WAY MARGINAL IS WELL-DEFINED. ml_sep and ml_pool per channel
  are closed-form conjugate marginals under the Beta/NG laws; given the
  same cross-channel independence the existing merge test already
  assumes, log ML_part = sum_c [logsumexp(ml_pool(c), ml_sep(c)) - log 2]
  is exactly the marginal of a per-channel-independent uniform placement
  prior. The bound "cost at most log 2 per channel" is correct
  (logsumexp(a,b) - log 2 lies in [max(a,b) - log 2, max(a,b)]). The
  nesting of both corners inside H_part is handled correctly by the
  pricing: when all channels favor one corner, H_part scores that corner
  minus C*log 2 minus/plus the node price and loses, as it should.
- THE UNFLOORED FOUNDING STATE IS EXACT. From the declared prior
  (kappa0 = 0, alpha0 = 1/2, beta0 = sigma_f^2), the batch NG posterior
  is (xbar, n, 1/2 + n/2, sigma_f^2 + S/2), and sequential application of
  the verbatim tex update reproduces it (the beta increments telescope to
  S/2). The Beta replay from the innate (1,1) matches the spec 5.2
  convention (counts include the innate endowment), and inheritance-edge
  founding (2,1) matches birth-table row 3. (But see minor 1: the beta
  floor breaks the closed form as stated.)
- PRICING IS CONSISTENT WITH SPEC 8.3. S_pool - S_sep > 0 iff
  Lambda < price, which is exactly "MERGE iff Lambda < theta_m" with
  theta_m = log(1/p_new) - log(1 + |v|/v0); the dead zone matches. The
  valence direction is coherent on both new boundaries: high |v| lowers
  the price, which inhibits pooling (as spec 8.3 already does) and
  cheapens the parent purchase (consistent with rulings #3/#6, valence
  amplifies acquisition).
- NO SMUGGLED SIMILARITY THRESHOLDS FOUND in Sections 2, 3, 5, 6, 7.
  Every boundary is an evidence ratio, the ruling-#12 reserved mass, a
  declared prior (the 1/2-1/2 placement prior, flagged as DECISION 2), or
  the spec's pre-existing self-measured dead-zone construction. The
  co-activation trigger ("both beat novelty") is spec 8.3's confusion
  event verbatim, and it is the COMPETITION setting of ruling #9, not the
  GATHER of reification -- the tex l.570 distinction is respected.
- WITHIN ONE CANDIDATE'S SCORE, inheritance does NOT double-count: the
  4.1 factorization replaces override channels and shares the parent
  evaluation; each observation lands once (Section 8's discipline is
  coherent). The double-counting hazard that DOES exist is across
  candidates in ancestor-pair comparisons -- see major 3.
- THE MATURE-HIERARCHY WORKED EXAMPLE HOLDS. For a hierarchy whose
  children hold real overrides, the 4.2 argument is sound: Dogs = Mammals
  + confirmed dog-specific terms (positive), Fido = Dogs + tail-valued
  override terms (negative, bounded), so the argmax lands at Dogs for an
  unfamiliar dog and at Fido for Fido. The failure is at the newborn
  boundary -- see major 2.
- EVIDENCE CITATIONS ARE ACCURATE where they are quantitative: ARI
  0.19-0.36 vs k-means ~0.56-0.59 (4/4 seeds), the +43.8..+44.4 and
  +160..+162 nat walls, F11's 9-of-12 with two Lambda-0.0 reabsorptions,
  F7's ~39k transforms and 27.75 -> 3.35 t/s, F8's 41 -> 422/493
  candidates, F1's +172..+280 nat wall and 0.17-0.31 cost. The claim
  that all four blind proposals converged on partial pooling as a third
  verdict is confirmed by the proposals and by final-report Section 5.
- Sections 9.2 and 10 are honest about what is not designed (context
  tier, encounter boundary, within-key rivals, clocks), and every choice
  I could find is in the DECISION list.

--------------------------------------------------------------------------
### MAJOR 1 (evidence fit): the design mishandles F13's flagship measured
### case -- a TRUE duplicate behind a behavioral wall -- and item 9.1(1)
### overclaims "fixed"
--------------------------------------------------------------------------

Draft 9.1 item 1 claims that under the three-way comparison the
behavioral wall "stops being a bug and becomes the signal that the pair
are siblings, not duplicates." But the final report's flagship F13
measurement is the mule stranded-child pair (6,12): a TRUE duplicate
(a bifurcation child that should have been reabsorbed) whose feature
family flips PRO-merge (-70.6 nats) from age ~1300 while the transform
family stands +160..+162 nats anti-pooling "for the rest of the run --
the behavior wall permanently blocks reabsorption of a true duplicate
that appearance evidence would merge" (final report 2.0(c)). The wall in
this case is an ARTIFACT of the learner's own churn-split (C,K) transform
statistics, not a fact about the world.

Run this pair through the draft's machinery: feature channels pool,
transform channels land in the override set, H_part beats both corners,
and a parent is born over two "siblings" that ground truth calls one
individual. Dissolution (Section 6) then never fires for either child,
because each child's override channels carry the same +160-nat divergence
evidence that blocked the merge -- D_i is permanently above price. Net:
the design converts F13's permanent non-merge into PERMANENT SPURIOUS
STRUCTURE (three nodes for one individual). That is arguably less bad
than the status quo (the shared structure is at least recovered and
deduplicated at the parent), but it is not "the correct partial-pool
verdict," and 9.1 item 1's blanket "BOTH refusals become the correct
partial-pool verdict" is an overclaim against the report's own record.

The deeper problem: F13's actual question to the author is "should
behavioral evidence be discounted by transform maturity, bounded, or
otherwise principled in merge comparisons?" The draft answers this by
REINTERPRETING matured behavioral divergence as always-signal
(sibling evidence). For pairs whose behavioral statistics diverged
through the learner's own bookkeeping (split keys, churned chains) --
which is precisely the measured (6,12) etiology -- that reinterpretation
is wrong, and nothing in the draft can ever undo it. The draft must
either (a) answer F13's discounting question head-on (e.g. behavioral
channels' sep-vs-pool contributions weighted by something like the
monitors' certificate discipline, or transform-maturity-aware evidence),
(b) provide a route by which a spurious sibling pair with
artifact-divergent behavior can later fold (currently none exists -- the
override evidence only grows), or (c) honestly downgrade item 9.1(1) to
"partially addressed; the true-duplicate-behind-a-behavior-wall case
becomes housed spurious structure rather than merged" and put the
discounting question in 9.2 as an open item with a DECISION number.

--------------------------------------------------------------------------
### MAJOR 2 (math + vision fit): "fresh child of P" is likelihood-
### degenerate with "match P itself", so the boundary that the vision's
### acquisition preference depends on is never stated -- and as priced,
### it mostly goes the WRONG way
--------------------------------------------------------------------------

Section 5 scores the fresh-child hypothesis as
w(g, fresh child of P) = log p_new_P + LLR(P; g) + valence, and compares
it only against the flat novelty hypothesis. But the same argmax
contains MATCHING P ITSELF, at
w(g, P) = log[(1 - p_new) * (a~_P + 1) / Z] + LLR(P; g)
(spec 3.1). A fresh child holds nothing but its inheritance link
(Section 5: "born holding NOTHING but its inheritance link and its
founding record"), so its likelihood is IDENTICALLY LLR(P; g). The
fresh-child-vs-match-P decision is therefore decided by priors alone:
fresh child wins iff log p_new_P + log(1 + |v|/v0) >
log[(1 - p_new)(a~_P + 1)/Z]. For any parent with attendance (a~_P
large -- and a kind's attendance aggregates its whole subtree's traffic)
and ordinary novelty mass, the match-P prior dominates: THE FRESH-CHILD
RUNG ESSENTIALLY NEVER FIRES while the parent exists. Consequences:

- The vision's "Acquisition prefers to make new children under a parent"
  is not delivered by the scoring as written; the draft never states this
  boundary, never works an example of it, and never says under what
  measured conditions p_new_P beats the tempered match prior.
- Worse, the evidence-routing promise inverts. If the new persistent dog
  commits to Dogs (kind-level match), then by 4.3 every one of its
  observations -- INCLUDING its divergent ones -- sculpts Dogs' shared
  edges. The vision explicitly requires the opposite: "where it predicts
  differently, that evidence associates with 'New Dog', not generic
  'Dogs'." There is no child node to hold W_over, so no override can ever
  be born for an individual that keeps matching at the parent; the only
  escape is a ruling-#13 monitor firing at the parent level, a route the
  draft does not wire to child creation.
- The symmetric degeneracy: a JUST-BORN child with zero overrides scores
  exactly LLR(P; g) too, so parent, newborn siblings, and the fresh-child
  hypothesis all tie in likelihood on every same-kind token, and commit
  routing among them is decided entirely by prior bookkeeping the draft
  does not analyze. Whichever newborn child happens to win commits
  collects other individuals' records into its store and its W_over
  stream -- re-creating the duplicate-contamination problem one tier
  down, exactly the failure family (F14) the draft claims to fix.

What is needed: an explicit subsection giving the parent-vs-fresh-child-
vs-existing-child arbitration (all three hypotheses, their priors, the
boundary in closed form), a statement of when a kind-level commit is the
CORRECT resting outcome (genuinely anonymous sightings) versus a bug
(persistent individual starved of a node), and the tie-breaking story for
zero-override newborns -- or an honest DECISION item saying instance
identity (tracking) supplies the missing term and how. Without this, the
draft's central transfer story (Section 5) and the worked example of 4.2
hold only for hierarchies that already have differentiated children, and
the mechanism that is supposed to CREATE differentiated children is
unspecified at its most important boundary.

--------------------------------------------------------------------------
### MAJOR 3 (completeness): comparisons among hierarchically related or
### already-parented pairs are undefined, and the trigger has no route to
### the tex's iterative abstraction over non-confusable kinds
--------------------------------------------------------------------------

Section 2 defines the three-way comparison for two free-standing concepts
A and B. Section 3's trigger, however, hands it arbitrary (winner,
runner-up) pairs from the match argmax -- and once a hierarchy exists,
the runner-up on a dog token will routinely be Fido, a sibling, or
MAMMALS (the parent's parent). None of these pair types is defined:

- ANCESTOR PAIRS, e.g. (Dogs, Mammals): Mammals' "retained instance
  observations" are the lazy union of its children's stores (2.4), which
  INCLUDES Dogs' records. ml_sep then counts Dogs' evidence on both sides
  of the comparison, and H_part would propose a parent over a node and
  its own ancestor. The draft handles (child, its parent) in Section 6
  and (root, parent) in Section 5, but not (node, its ancestor) beyond
  one level, and nothing in Section 3 filters the pair.
- CROSS-PARENTED PAIRS: if A is under P1 and B is under P2 and H_part
  wins for (A, B), the new parent implies re-parenting or multiple
  inheritance (a DAG). Nothing specifies which, what happens to the old
  inheritance links, or how the already-hoisted channels (owned by P1 and
  P2, not by A and B) even enter the comparison's evidence basis.
- SIBLING PAIRS: two children of P that co-activate get compared over --
  what? Their override channels only, or all channels through the lazy
  read? If residual shared override channels can fund an INTERMEDIATE
  parent between P and the pair, repeated pairwise events can stack
  near-empty intermediates; the node price bounds this per event, but the
  draft offers no anti-stacking argument (e.g. that an intermediate must
  beat the alternative of hoisting those channels to P itself -- a
  hypothesis the comparison never scores).
- NON-CONFUSABLE KINDS: the trigger is confusion-only. Dogs and Cats that
  are individually unambiguous may NEVER co-activate (no single instance
  makes both beat novelty), so Mammals never forms, and the tex's
  iterative/recursive abstraction (l.575, l.583-588 -- explicitly "not
  requiring grounded concepts", climbing to "democracy") has no route.
  Faithfulness to the vision's "close matches" condition explains the
  choice, but the draft should either show that parent-tier co-activation
  eventually supplies these events (parents get broader, hence more
  confusable, as they hoist) or flag the gap as a DECISION -- currently
  Section 3 claims sufficiency ("Pairs that never co-activate ... are not
  'close matches' in the vision's sense") without noting what the tex
  loses.

At minimum the draft needs a pair-admissibility rule for the trigger
(e.g. exclude ancestor/descendant pairs, route sibling pairs to the 7.1
placement statistic, define the cross-parented case or defer it with a
DECISION number) and an explicit statement about deep-hierarchy formation
and anti-stacking.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

m1. FOUNDING CLOSED FORM vs BETA FLOOR (2.4). The stated NG_P
    (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) is the UNFLOORED posterior. With
    the spec 8.1 floor (beta >= alpha * sigma_f^2 after EVERY update),
    low-variance pooled data gives floored beta ~= (1/2 + n/2) * sigma_f^2
    != sigma_f^2 + S/2, and sequential floored replay is not the same as
    batch-then-floor (an early floor lift plus later increments can exceed
    both). Say which convention founds the parent (batch posterior with a
    final floor application is the clean choice) -- otherwise "replay the
    VERBATIM tex sculpting update" and the closed form quietly disagree.

m2. FALSE INVARIANT IN 4.1. "Because a parent holds no edge on its
    children's override channels ..." is true at founding (2.4) but FALSE
    after re-hoisting: in the draft's own hair example (7.1) the parent
    holds "hair" while the founder overrides with "no hair". The
    factorization formula survives (the term_parent subtraction is exactly
    the replacement), but the prose invariant and the "silence is free"
    remark need rewording to "a child's override SHADOWS the ancestor edge
    on that channel".

m3. W_over'S NULL IS CONTAMINATED (4.4 vs 4.3). pred_inherited is the
    ancestor edge's LIVE posterior predictive, but 4.3 routes the child's
    own inherited-channel observations INTO that edge. With few siblings
    the null is substantially built from the very child being tested,
    biasing W_over toward zero and delaying override birth (worst for the
    two-child founding state, where the parent is half this child's
    data). The spec's identity monitors freeze their null for exactly this
    reason. Decide: frozen null, leave-one-child-out predictive, or accept
    and state the bias.

m4. 7.1 ASSERTS THE FOUNDER'S ACCUMULATOR "IS ALREADY POSITIVE AT HOIST
    TIME", but 4.4 defines W_over only for INHERITED channels, and before
    the hoist "hair" was not inherited (the parent held no hair edge). The
    override must be founded by REPLAY of the founder's records against
    the newly pooled posterior (which the 2.4/4.4 replay machinery can
    do); say that, instead of implying an accumulator was running.

m5. INHERITANCE EDGES vs TEX l.388. The tex says "inheritance
    relationships are not sculpted"; the draft founds P -> child links as
    "ordinary PresenceEdges", which by default would be sculpted on every
    committed match. State explicitly that inheritance links are exempt
    from sculpting (or ask the author to amend l.388) -- as written the
    two documents conflict.

m6. SECTION 6 vs THE SPEC'S SHADOW BIRTH. "A newborn child holds no
    OVERRIDES either" contradicts spec 5.2's bifurcation birth state (the
    materialized SHADOW of the entity's record -- "richer than row 5
    because the record already contains behavior"). A monitor-certified
    child born as a sibling SHOULD hold its certified divergence as
    override structure; then the empty-override dissolution case applies
    only to the measured mid-chain zero-record pathology. As written,
    Section 6 dissolves certified newborns and calls the certificate
    "housed" at the parent, but the parent holds only the SHARED
    structure -- the divergent half of the certificate is folded away.
    Reconcile with F11's actual question (should the certificate enter
    the comparison?).

m7. CONTEXT TIER (DECISION 15). The vision's first line is "Concepts (or
    Contexts)", and ruling #10 already says situation-kinds form above
    Contexts "by ordinary reification/abstraction, per the ruling #5
    individual/kind pattern". Deferring the design is defensible, but the
    draft should at least sketch the mapping (what is a channel one tier
    up: relationship-type aggregations per ruling #11; what is the
    co-activation event: two Contexts both beating context novelty) so
    the author can judge whether one DECISION covers both tiers.

m8. F14'S MATCHING-SIDE CHANNEL IS INSIDE THE "FIXED" CITATION BUT NOT
    FIXED. The s3 collapse initiates from a MATCH COMMITMENT flip (t468),
    which no merge-verdict change touches; final-report F14 explicitly
    includes this channel. 9.1 item 1 should scope its claim to the
    refusal share of the deficit and name the matching channel as
    untouched (it may partially heal via best-level matching, but that is
    a conjecture, not a fix).

m9. NEWBORN-PAIR TIMING OVERCLAIM (9.1 item 1). At age ~0 the H_part
    advantage over H_sep is a handful of cold-start nats on shared
    channels MINUS log 2 per channel across the whole channel set MINUS
    the node price; for the measured founding-grain pairs this plausibly
    still favors H_sep, and the per-shared-channel pooling advantage
    grows only like (1/2) log n thereafter. The honest claim -- which
    still fixes F14's kind-recovery consequence -- is that the verdict
    FLIPS to partial pooling as shared evidence accumulates, not that
    newborn refusals immediately become partial-pool verdicts. State the
    crossover qualitatively or give a worked numeric example at founding
    grain.

m10. HYSTERESIS HONESTY (2.3, 7.2). Three pairwise boundaries exist in
    the three-way argmax; say whether eta is per-boundary or per-pair,
    and which score difference each guards. And "No tuned constants
    anywhere" should read "no NEW constants": the width "one running
    mean absolute increment" carries an implicit unit multiplier that is
    an inherited spec convention, not a derivation. Claiming exactly
    what the spec already claims is fine; claiming more invites attack.

m11. THE 9.1 ITEM 5 RETRIEVAL BOUND IS ASSERTED, NOT CONSTRUCTED. An
    admissible "cached maximum override gain" must bound the override
    terms over all possible inputs g; that bound exists (presence terms
    are bounded by log(crit/q), value-term peak density is bounded by
    the beta floor), but the draft should say so in one sentence --
    "provably the true argmax" currently rests on an unstated
    construction.

m12. DISSOLUTION EVIDENCE BASIS UNDERSPECIFIED (Section 6). For an
    override channel c held only by child i, what are the "siblings-
    through-P" observations of c that ml_sep/ml_pool compare against --
    the parent's pooled edge (which may not exist for that channel), the
    sibling lazy union (possibly empty)? One sentence pinning the
    comparison when the channel is child-unique would close it.

m13. READABILITY NITS. "Prequential", "lazy union", and "logsumexp"
    are used before being glossed (each needs half a sentence for the
    author); Section 2.3's "Readings" bullets carry load-bearing
    derivations (cold-start saving, linear-growth claim) compressed past
    checkability -- one short worked number each would let the author
    verify rather than trust. Otherwise the document is self-contained,
    the inline ruling summaries are accurate, and the DECISION register
    is complete relative to everything this pass found except the items
    named in majors 1-3.

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

The core construction is sound and genuinely threshold-free: the
three-way marginal is well-defined on the theory's edge laws, the pricing
is the existing merge rule extended symmetrically, the founding states
are (modulo the beta floor) exact conjugate replays, and the mature-
hierarchy best-level story survives a worked example. The three majors
are all at boundaries the draft does not yet look at: the measured
true-duplicate-behind-a-behavior-wall case (F13's actual open question,
reinterpreted rather than answered), the likelihood-degenerate
parent/fresh-child/newborn-sibling arbitration (where the vision's
acquisition preference and evidence routing are decided), and the
pair-admissibility / deep-hierarchy rules for a trigger that will
routinely emit ancestor and sibling pairs. All three look repairable
within the draft's own machinery.

==========================================================================
## PASS 2 -- Adversarial review (2026-08-03)
## Verdict: NOT APPROVED -- 1 major issue, 10 minor issues
==========================================================================

Scope: full re-review of the revised draft against emergent-concepts.tex
(sculpting update l.390-392, abstraction l.568-588, forgetting l.560-564,
"inheritance relationships are not sculpted" l.388), author-rulings.md
(#5, #9, #10, #11, #12, #13, plus #3/#6 valence and the open
variant-parent-link question), architecture-spec.md (3.1 scoring, 5.1-5.3
acquisition/birth table, 6.3 re-arbitration, 8.1-8.3), the gym final
report (2.0, 2.1, F11, F13, F14), and the four f2 proposals. Line numbers
refer to the draft as of this pass.

--------------------------------------------------------------------------
### Pass-1 majors: all three verified REPAIRED
--------------------------------------------------------------------------

- MAJOR 1 (F13 mishandling) is repaired honestly. 2.3 now works the mule
  (6,12) case through the three-way test and states the outcome
  correctly (artifact channels land in the override set, the pair parks
  permanently at parent-plus-two-spurious-children, dissolution is
  blocked by the same wall); 9.1 item 1 carries the explicit non-claim,
  the discounting question moves to 9.2 item 5, and [DECISION 16] puts
  it before the author. The numbers cited (+160..+162 transform,
  -70.6 feature, +43.8..+44.4 on fuzzit (5,1), t468/t71, walls
  +44..+162) all match the final report.
- MAJOR 2 (fresh-child degeneracy) is repaired. 5.1 now states the
  likelihood identity and the prior-only argmax openly, including the
  newborn-sibling tie and its contamination consequence; 5.2 supplies
  the arbitration (token grain commits to the kind through the
  encounter journal; the fresh-child hypothesis's real likelihood is
  the prequential shadow, degenerate at datum 1 and separating on
  record evidence; episode-close argmax over existing children / P /
  fresh child; ties never write into a child) -- comparison-based
  throughout, no threshold smuggled, flagged as [DECISION 20].
- MAJOR 3 (pair admissibility / deep hierarchy) is repaired. 3.1
  excludes ancestor pairs (with the correct double-count reason and the
  correct re-routing to placement machinery), admits sibling pairs on
  an override-channel basis with an intermediate-parent verdict and a
  self-limiting anti-stacking argument [DECISION 17], defers
  cross-parented H_part to a logged re-parenting decision [DECISION
  18], and 3.2 states honestly that the confusion trigger makes deep
  hierarchies reachable but not guaranteed, flagging the GATHER-side
  generator as undesigned [DECISION 19].

--------------------------------------------------------------------------
### Math re-verified this pass (not taken on trust)
--------------------------------------------------------------------------

- Founding closed form (2.4): from the declared prior (kappa0 = 0,
  alpha0 = 1/2, beta0 = sigma_f^2), sequential application of the
  verbatim tex update gives kappa = n, alpha = 1/2 + n/2, mu = xbar,
  and the beta increments telescope to S/2 -- the stated
  (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) is exact. The pinned
  sequential-floored-replay convention (m1 of pass 1) resolves the
  floor/batch discrepancy correctly, including the honest note that
  batch-then-floor differs at quantization grain.
- Worked numbers in 2.3: the Student-t df-2 peak density at the
  location is 1/(2*sqrt(2))/scale = 0.25/sigma_f at scale^2 =
  2*sigma_f^2; against P0 = 0.02/sigma_f (R_f/sigma_f = 50) the
  cold-start saving is log 12.5 = 2.53, minus the placement tax ->
  ~+1.8 net; the ~1 nat/observation loss for chains ~3 noise units
  apart is right (each datum ~1.5 scale units off the pooled mean,
  penalty ~1.125 nats vs at-mean). Price arithmetic at p_new = 0.05
  is 3.0 nats. All check.
- Pricing consistency: S_pool > S_sep iff Lambda < price reproduces
  spec 8.3's merge rule exactly; valence direction is coherent on all
  boundaries (cheapens the parent purchase, inhibits pooling).
- Inheritance scoring does not double-count: the 4.1 subtraction form
  (now correctly stated as replacement, not parent-silence -- pass-1
  m2 fixed), the sibling basis restricted to override channels, the
  ancestor-pair exclusion, and the dissolution comparison against
  siblings-through-P are each constructed to keep the two sides
  disjoint. Section 8's single-counting discipline is coherent.
- Hysteresis honesty (pass-1 m10) fixed: three etas per pair, one per
  pairwise boundary, and the one-fluctuation multiplier is now
  correctly labeled an inherited declared convention, not a
  derivation.
- No similarity thresholds found anywhere in Sections 2-7: every
  boundary is an evidence ratio, the ruling-#12 reserved mass, a
  declared structural prior, or a self-measured dead zone.
- Best-level matching (4.2): the argument now holds at both ends --
  the mature-hierarchy case as in pass 1, and the newborn boundary via
  5.1/5.2 (the degeneracy is admitted and arbitrated rather than
  claimed away). Consistency with rulings #5/#9/#10/#11/#12/#13
  re-checked; the inheritance-link sculpting exemption now matches tex
  l.388 (pass-1 m5 fixed); pass-1 m3/m4/m6/m7/m8/m9/m11/m12/m13 all
  verifiably addressed in the revision.

--------------------------------------------------------------------------
### MAJOR 1 (evidence fit, internal contradiction): the F11 fix claim
### rests on evidence the dissolution statistic never reads -- as
### defined, a mid-chain bifurcation newborn still dissolves at zero
--------------------------------------------------------------------------

Section 6 (l.700-715) claims the measured reabsorption-at-zero "cannot
recur in this form" because a bifurcation newborn is born non-empty,
and grounds this claim: "the child-vs-parent comparison runs over real
override evidence from birth" (9.1 item 2, l.929-932). But the draft's
own dissolution statistic reads RECORDS, not override edges: D_i is
defined (l.660-664) as "identical algebra to Section 2.2, over the
child's RECORDS against the pooled inherited posteriors", and the
child-unique-channel rule (l.671-677) likewise prices "i's records"
against the background law. Override edge STATES never enter the
marginal computation anywhere in Section 2.2's algebra -- the chains
are replays of retained observations from the declared priors.

Now recall F11's measured anatomy: the two Lambda-identically-0.0
reabsorptions happened because "a child born mid-chain holds zero
folded records (records fold at chain end) and the split-vs-pooled
comparison over an empty record set cancels to 0" (final report F11).
The draft changes the newborn's EDGE state (shadow-founded overrides,
correct per spec 6.3, whose summaries ARE the replay of R) but nowhere
changes or pins the RECORD-fold timing. So run the measured case
through the draft's machinery: a bifurcation child born mid-chain
holds overrides but an empty record store; every ml_sep/ml_pool term
of D_i is a marginal over zero observations and cancels; D_i = 0 <
price - eta; the child dissolves at the first evaluation -- the
identical zero-evidence cancellation, one mechanism over. (And the
evaluation can genuinely arrive before chain end: ancestor-pair
co-activation is routine per 3.1, and child-parent confusion is
exactly what a fresh split produces.)

The draft even contains the repair for the OTHER newborn species: 5.2
explicitly makes the fresh child's divergent observations "the child's
founding record". The bifurcation bullet needs the symmetric pin --
one of: (a) a bifurcation child's founding record R folds into its
record store AT BIRTH (not at chain end), so D_i's chains replay R
from datum 1; or (b) D_i defined to read the journaled founding
replay (the shadow's observation stream) when the store has not yet
folded. Either is one or two sentences and makes the "cannot recur"
claim true; as written the claim is contradicted by the draft's own
definition, and 9.1 item 2's "Fixed" status does not hold. The
grounding sentence ("runs over real override evidence") should also be
corrected -- the comparison runs over the founding RECORD, which the
overrides were replayed from; the edges themselves are never evidence
in the marginal.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

n1. DISSOLUTION HAS NO STATED TRIGGER. Section 6 gives the boundary
    but never says when the comparison runs. 3.1 implies ancestor-pair
    co-activation events route here ("it already has owners: ... and
    dissolution"), but Section 6 should say so explicitly -- an
    unstated schedule is exactly how the measured build ended up with
    500-tick sweeps.

n2. ROOT-PARENT PAIRS: TWO OVERLAPPING VERDICT SYSTEMS, NO SINGLE
    ARGMAX. 3.1 admits root-parent pairs "as written (Section 2, and
    the adoption verdict of 5.3)". For pair (I, P) that yields four
    live hypotheses -- sep, pool (I folds into P), adopt (I becomes
    P's child, no new node), and H_part (a NEW parent over I and P) --
    but the draft never writes them as one comparison or says how
    adoption competes with H_part (presumably adoption dominates
    whenever P's existing shared structure fits, being the same
    partial-pool structure at zero node price, so H_part-with-new-node
    should win only when I shares with P's union something P does NOT
    already hoist -- which for a root vs parent is conceptually
    murky). One paragraph writing out the root-parent hypothesis set
    would close it.

n3. WHERE DO PARENT-COMMITTED RECORDS GO? 2.4 rules "P holds NO
    instance records of its own" (lazy union only), but 4.3 allows
    commits AT P (evidence-poor kind-level sightings) that sculpt
    parent edges. Those observations then appear in no record store,
    so every record-based statistic -- P_c in 7.1, the subtree-union
    sameness comparisons of 3.2, dissolution -- silently excludes
    kind-level sightings, and Section 8's "every observation lands
    exactly once" is false at the record tier (they land zero times).
    Probably acceptable (the edges carry the evidence), but the
    convention should be stated and its exclusion from P_c
    acknowledged.

n4. DEAD-ZONE SEMANTICS WITH A THIRD-PLACE INCUMBENT (2.3). If the
    incumbent is H_sep and both S_pool and S_part clear their
    sep-boundaries by more than their etas but sit within the
    pool/part eta of EACH OTHER, which wins? Presumably the higher
    score with the pool/part dead zone applying only to subsequent
    flips between them, but the rule as written ("incumbent retained
    inside a dead zone around each boundary") does not decide the
    three-cornered case.

n5. DECISIONS 13 AND 14 HAVE NO INLINE FLAGS, and decision 14's
    attribution rule (inherited-prediction disconfirmation feeds
    W_over; override disconfirmation feeds the identity monitor)
    appears ONLY in Section 10 -- no body section states, motivates,
    or uses it. Give it an owning subsection (4.3/4.4 or Section 6)
    or it will be ratified without ever being designed.

n6. EVICTION IS NAMED BUT NOT DEFINED. 4.4 ("re-tested for a better
    placement") and 7.2 (the adopt/evict reversal pair) both invoke
    eviction, but no boundary, comparison, or destination is ever
    given, and it has no DECISION number. Either define it (the
    membership-advantage aggregate below -eta triggers what,
    exactly?) or flag it as undesigned alongside re-parenting in 9.2
    item 6.

n7. THE "ABOUT TWO SHARED CLOSE-VALUED CHANNELS" TIMING NUMBER (2.3)
    is the zero-divergence special case. By the draft's own algebra
    every strongly divergent channel costs up to ~log 2 relative to
    H_sep under the placement marginal, so a founding-grain pair with
    k close channels and m divergent ones needs roughly
    1.8k - 0.7m > 3, not k >= 2. The qualitative sentence that
    follows covers this, but the worked number should state its
    assumption.

n8. 5.2 INHERITS THE F6/F10 ENCOUNTER-BOUNDARY DEPENDENCY. Child
    birth and commit routing happen "at episode close", which is
    exactly the undefined boundary F6/F10 puts before the author. 9.2
    item 2 names the monitors of 4.4 and Section 6 as dependents but
    not 5.2 -- add it, since the vision's acquisition-prefers-children
    behavior now hangs on that ruling too.

n9. B_P CACHE VALIDITY (9.1 item 5). The claim "recomputed only on
    override birth or retirement" is safe only if the per-channel caps
    are computed from state-INDEPENDENT bounds (crit <= n_max/(n_max+1)
    from the maturity bound, scale >= sigma_f from the floor, w_e < 1)
    rather than from live edge state, which sculpting moves between
    recomputes. The cited ingredients are exactly those bounds, so the
    intent is evidently state-independent -- one clause saying so
    closes the staleness hole.

n10. P_c FOR PARTIALLY-HELD CHANNELS (7.1). When only some children
    hold channel c, say in one clause how the child-by-child side
    prices the non-holders (their records' absence evidence through
    the Beta law), so the hair example's accounting is fully
    determined at the moment it matters (founder lacks the channel
    the others hold).

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

The revision is substantially stronger: all three pass-1 majors are
genuinely repaired, the math re-verifies end to end, the evidence
citations match the final report including the honest non-claims, and
the decision register (now 20 items) captures every choice found except
eviction (n6) and the record-fold pin (major 1). The one remaining
major is narrow and internal: the F11 "cannot recur" claim is grounded
on override edges that the dissolution statistic never reads, while the
statistic as defined reproduces the measured zero on a mid-chain
bifurcation child's empty record store. The draft already contains the
repair pattern (5.2's fresh-child founding record); pinning the
symmetric convention for bifurcation newborns -- and re-grounding the
9.1 item 2 claim on the record rather than the edges -- should be a
two-sentence fix, after which nothing at major severity remains from
this pass.

==========================================================================
## PASS 3 -- Adversarial review (2026-08-03)
## Verdict: NOT APPROVED -- 2 major issues, 6 minor issues
==========================================================================

Scope: full re-review of the revised draft (1301 lines, 21 decisions)
against emergent-concepts.tex (NG update l.391, "inheritance
relationships are not sculpted" l.388, forgetting l.560-564, abstraction
l.568-588, reification-vs-abstraction l.570), author-rulings.md (#5, #9,
#10, #11, #12, #13, plus #3/#6 and the open variant-parent-link
question), architecture-spec.md (3.1 scoring and tempered prior, 5.2
birth table, 8.1 update + beta floor, 8.3 merge), the gym final report
(2.0(a)-(c), F11, F12, F13, F14), and the four f2 proposals. Line
numbers refer to the draft as of this pass.

--------------------------------------------------------------------------
### Pass-2 major and minors: all verified REPAIRED
--------------------------------------------------------------------------

- PASS-2 MAJOR (F11 record-fold) is repaired exactly as demanded:
  Section 6 now pins the bifurcation newborn's founding record folding
  into its store "in the same atomic birth transaction" (l.808-820),
  9.1 item 2 is re-grounded on RECORDS rather than override edges
  (l.1060-1065), and Section 8's record bullet carries the once-only
  fold discipline. D_i can no longer evaluate over an empty store for
  the measured mid-chain case.
- Pass-2 n1-n10 all verifiably addressed: dissolution's trigger is
  stated ("WHEN IT RUNS", l.767-777); root-parent pairs run ONE
  four-hypothesis argmax with the adoption-dominates-H_part proof
  (5.3); kind-level record store defined and threaded through P_c,
  subtree unions, and dissolution (2.4, [DECISION 21]); the
  third-place-incumbent convention is decided (reversible edit wins,
  2.3, inside [DECISION 11]); decision 14 now has an owning body
  section (4.5); eviction is defined (5.3 -- but see MAJOR 1);
  the founding-grain timing number states its zero-divergence
  assumption and the divergent-channel log-2 cost (2.3); 5.2's F6/F10
  dependency is named in 9.2 item 2; the B_P cache validity argument
  is stated as state-independent bounds (but see minor p2); 7.1
  prices non-holders through the Beta absence law.

--------------------------------------------------------------------------
### Math re-verified this pass (independently recomputed)
--------------------------------------------------------------------------

- Tex NG update (l.391) vs the 2.4 closed form: from (mu0 improper,
  kappa0 = 0, alpha0 = 1/2, beta0 = sigma_f^2), sequential replay gives
  kappa = n, alpha = 1/2 + n/2, mu = xbar, and the beta increments
  telescope to S/2 (checked by hand at n = 2: (1/2)(x2-x1)^2/2 =
  (x1-x2)^2/4 = S/2). Exact. The pinned sequential-floored-replay
  convention correctly supersedes the closed form on floor contact.
- Worked numbers in 2.3: Student-t df 2 peak = 1/(2*sqrt(2)*scale) =
  0.25/sigma_f at scale^2 = 2*sigma_f^2; vs P0 = 0.02/sigma_f gives
  log 12.5 = 2.53, minus log 2 -> +1.8 net; price = log 20 = 3.0 at
  p_new = 0.05; two close-valued channels 3.6 > 3.0; divergent-channel
  cost bounded by log 2 = 0.693 under the placement marginal
  (logsumexp collapse); ~1 nat/obs pooling loss at 3-noise-unit
  separation (1.5^2/2 = 1.125). All check.
- Pricing: S_pool - S_sep = -Lambda + price reproduces spec 8.3's
  MERGE iff Lambda < theta_m - eta exactly, dead zone included;
  S_part's one-node debit and the sibling/adoption node counts are
  consistent; the adoption-dominates-H_part argument (identical record
  marginals, price difference only) is sound as record algebra.
- No smuggled thresholds found in Sections 2-7: every boundary is an
  evidence ratio, the ruling-#12 reserved mass, the declared 1/2-1/2
  placement prior ([DECISION 2]), or the inherited self-measured
  dead-zone construction; the hysteresis section correctly claims no
  NEW constants (the 1x multiplier labeled an inherited convention).
- Evidence citations re-checked against the final report: ARI
  0.190-0.363 (draft: 0.19-0.36), k-means 0.558-0.592, walls
  +43.8..+44.4 (t71, fuzzit (5,1)) and +160..+162 vs -70.6 (mule
  (6,12), age ~1300), 9-of-12 with two Lambda-0.0, t468 token-0
  commit flip, ~39k transforms / 27.8 -> 3.4 t/s, 41 -> 422/493
  candidates, F1's +172..+280 and 0.17-0.31. All match, and the
  non-claims (F13 parked not cured, F14 matching channel open) match
  the report's own anatomy.

--------------------------------------------------------------------------
### MAJOR 1 (math/correctness): the eviction boundary is SIGN-INVERTED
### -- as defined it evicts exactly the best-fitting children and can
### never fire on a misfit
--------------------------------------------------------------------------

4.4 defines W_over(i, c) += log pred_local(x) - log pred_inherited(x),
with OVERRIDE BORN iff W_over > +eta_c (l.512-533). So W_over is
POSITIVE when the child DIVERGES from the inherited distribution and
NEGATIVE when the inherited edge predicts the child well. 4.4 (l.543-546)
then names the sum of W_over over a child's inherited channels its
MEMBERSHIP ADVANTAGE, and 5.3 (l.712-716) defines eviction as firing
when that aggregate "falls below -eta_evict" (repeated in [DECISION 9],
l.1237-1240).

Run the two ends through it:

- A child that fits its parent perfectly (every inherited channel
  well-predicted) has every W_over drifting NEGATIVE; its aggregate is
  the first to cross -eta_evict; the design EVICTS the ideal member to
  root, destroying exactly the placement the hierarchy is for. (A
  redundant child should DISSOLVE into P via Section 6, not be
  refounded at root with its own edges; eviction-at-negative is both
  wrong-direction and colliding with dissolution's territory.)
- A genuinely MISPLACED child (wrong parent; every inherited channel
  mispredicting) has every W_over climbing POSITIVE -- but each channel
  that clears +eta_c births an override and thereby LEAVES the
  inherited set, so the aggregate over remaining inherited channels is
  pulled back toward zero. The misfit ends as a fully-overriding child
  that never reads P and never evicts; the boundary that exists for it
  cannot fire in its direction.

The intended semantics is clearly the reverse: membership advantage
should be the negation (sum of log pred_inherited - log pred_local --
what reading P's structure earns the child over standing alone), with
eviction when THAT falls below its band; equivalently, keep W_over's
sign and evict when the aggregate rises ABOVE +eta_evict, evaluated
over channels before they convert to overrides (or counting override
births as eviction pressure -- a child most of whose channels have
gone override is paying for a membership it no longer uses). Either
fix is two lines, but as written both 4.4 and 5.3 state the inverted
direction consistently, so this is the design, not a typo -- and the
boundary is load-bearing (invoked by 4.4, defined in 5.3, ratified as
[DECISION 9], and relied on by 4.5's placement/identity split).

--------------------------------------------------------------------------
### MAJOR 2 (consistency/completeness): the best-level-matching argument
### (4.2) omits the tempered attendance prior, and there is a concrete
### regime where the argmax lands on a mature CHILD, not the parent --
### with record contamination as the consequence
--------------------------------------------------------------------------

4.2 claims "No level-preference rule is added anywhere. The existing
symmetric scoring produces the vision's 'most applicable level' by
itself" -- and argues it purely in LIKELIHOOD terms (override terms
negative for an unfamiliar dog, dog-specific confirmations positive).
But the spec-3.1 interpretation weight the argmax actually uses is
log[(1 - p_new)(a~_C + 1)/Z] + LLR(C; g): every candidate carries a
TEMPERED ATTENDANCE PRIOR, and the spec bounds the concept-vs-concept
prior gap at Delta_max = log((n_max + 1)/2) -- about 3.9 nats at
rho_ret = 0.99. The draft's own re-accounting rule (7.3 item 4) says
"a hoist moves no attendance (children's histories stay theirs)", so
at founding the parent P sits at attendance ~1 while its children keep
their mature attendance (~n_max).

Worked counterexample at that boundary: Dogs is founded over Fido and
Rex, each with a~ = 100; Dogs has a~ = 1; prior gap log(101/2) = 3.92
nats in Fido's favor. A new, unfamiliar dog arrives whose values sit
in the tails of Fido's overrides at, say, two override channels of
-1.5 nats each: likelihood deficit -3.0 > -3.92, so the ARGMAX LANDS
AT FIDO -- not a tie (5.2's ties-never-write-into-a-child rule does
not apply), an outright win. 4.3 then routes the new dog's
observations into Fido's override edges, contaminating an
individual's record and W_over stream with another individual's data
-- the same contamination family the draft works hard to exclude
everywhere else (5.1's degeneracy analysis, 5.2 item 3) -- and the
only corrective route is Fido's ruling-#13 identity monitor
(4.5), a bifurcation-grade repair for a routine misroute. There is
also a bootstrap trap: every misrouted commit feeds the child's
attendance, not P's, so the prior gap that caused the misroute does
not close.

Note 5.2's encounter-grain arbitration does not escape this: its
comparison set ("each existing child of P, by its override terms plus
track continuity; P itself; fresh child of P") never says whether the
tempered priors enter. If they do (as spec 3.1 requires), the worked
case above misroutes at encounter grain too; if they deliberately do
not, that is a NEW scoring convention (a likelihood-only level argmax)
that changes matching and needs its own DECISION entry.

What is needed (any one suffices, all are author-visible): (a) analyze
the prior term in 4.2 and state the honest condition -- best-level
emergence holds when child override deficits exceed Delta_max, with
the young-parent/mature-child regime named as the exception and the
monitor route as its corrective; (b) state where kind-level attendance
comes from (e.g. commits at P count toward a~_P from birth, and
whether that suffices to close the gap on the pair's own encounter
schedule); or (c) rule that within a sibling set the level argmax is
likelihood-only (priors cancel by construction), as an explicit
DECISION. As written, the vision's central matching claim rests on an
argument that is incomplete at exactly the newborn-parent boundary
the mechanism itself creates.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

p1. DISSOLUTION DOES NOT CONSUME THE MEMBERSHIP ADVANTAGE. 4.4
    (l.543-546) and 4.5 (l.562-564) both say dissolution "consumes"
    the W_over aggregate, but Section 6 defines D_i over RECORDS only
    and stresses that "override edge states never enter the algebra";
    the actual coupling is merely that an override RETIREMENT (a
    W_over event) triggers a D_i evaluation. Tighten both
    cross-references or the author will ratify two different
    dissolution statistics.

p2. B_P STATE-INDEPENDENCE OVERLOOKS q_f (9.1 item 5). The present-
    term cap is a function of crit/q_f, and q_f is a LIVE background
    rate sculpted on every extraction event -- ordinary observation
    CAN move it between override birth/retirement events, unlike the
    beta floor and the maturity cap. The claim survives because decay
    bounds q_f away from 0 by the same retention-horizon argument
    (background counts contract toward founding), but that bound must
    be named in the cap construction; as written "ordinary observation
    cannot stale the bound" is false for the q_f factor.

p3. LEAVE-ONE-OUT UNDER DECAY (4.4). "The subtraction is a replay"
    needs one clause: parent edges decay (Section 8), so the
    leave-one-out null must replay the DECAY CLOCK interleaved with
    the surviving updates, not just the surviving updates; otherwise
    the corrected null is not "exactly computable" as claimed. The
    journal + per-child incremental state can do it, but say so.

p4. THE 3.2 GATHER SUGGESTION TOUCHES TEX l.570. The tex rules
    "Co-activation during matching leads to abstraction and is a
    different mechanism than reification. Reification uses strength of
    sculpted edges as a grouping mechanism, not co-activation."
    Commissioning GATHER as an abstraction candidate generator
    ([DECISION 19] option 2) would amend that sentence's mechanism
    separation; the decision item should name the tex line it would
    amend so the author sees the conflict at ruling time.

p5. UNSOURCED GROWTH RATE (2.3). "growing roughly like (1/2)*log n
    per channel" is the standard Occam-factor gap between one chain
    and two, but it is asserted bare; half a sentence of provenance
    (parameter-count difference over accumulated evidence) would make
    it checkable by the author like every other number in 2.3.

p6. READABILITY. Two load-bearing passages are single sentences
    spanning 12-15 lines: the mule caveat in 2.3 ("CAVEAT, from the
    measured record ...") and the HOIST parenthetical in 7.1
    (override-founding-by-replay). Both carry content the author must
    ratify ([DECISION 16], [DECISION 6]); breaking each into two or
    three sentences would materially lower the risk of a misread
    ruling. Otherwise the document remains self-contained: prequential,
    lazy union, and logsumexp are glossed at first use, rulings are
    summarized inline, and the 21-item decision register captures
    every choice this pass found (the two majors are defects in
    decided items 9 and the 4.2 argument, not missing registrations).

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

The pass-2 repair is genuine and complete, the math re-verifies end to
end (including an independent recomputation of the founding telescoping
and every worked number in 2.3), the evidence record matches the final
report including all honest non-claims, and no smuggled threshold was
found anywhere. The two remaining majors are new, narrow, and internal:
the eviction boundary's sign is inverted relative to W_over's own
definition (it evicts ideal members and cannot reach misfits), and the
best-level-matching claim of 4.2 is argued without the tempered
attendance prior that the spec's argmax actually carries -- with a
concrete young-parent/mature-child worked case where the commit lands
on a child and contaminates its records. The first is a two-line sign
fix plus a collision-with-dissolution paragraph; the second needs
either an honest condition on 4.2's claim, an attendance-bootstrap
statement, or an explicit likelihood-only-within-siblings DECISION.
Neither undermines the core three-way construction.

==========================================================================
## PASS 4 -- Adversarial review (2026-08-03)
## Verdict: APPROVED -- 0 major issues, 4 minor issues
==========================================================================

Scope: full re-review of the revised draft (1437 lines, 22 decisions)
against emergent-concepts.tex (l.388 inheritance-not-sculpted, l.570
reification-vs-abstraction -- both quotes verified verbatim),
author-rulings.md, architecture-spec.md (3.1 tempered prior l.534 and
Delta_max l.553-556, E4 attendance ledger l.246-268,
acquisition-as-first-attendance l.1030, 8.2/8.3), and the gym final
report (2.0(c), F11, F13, F14 -- mule (6,12), +160..+162 vs -70.6,
t468, ARI 0.190-0.363 vs 0.558-0.592 all re-checked against the
report). Line numbers refer to the draft as of this pass.

--------------------------------------------------------------------------
### Pass-3 MAJOR 1 (eviction sign): VERIFIED FIXED -- sign logic
### independently re-derived
--------------------------------------------------------------------------

The corrected 4.4 defines the membership advantage as the NEGATION of
the divergence stream: M_i += log pred_inherited(x) - log pred_local(x)
= -(W_over increment), and 5.3 evicts when M_i falls below -eta_evict.
Re-derivation of both ends:

- IDEAL MEMBER: pred_inherited is the mature leave-one-out sibling
  posterior; pred_local is the child's own prequential chain grown from
  the founding prior. For a child whose channel distributions match the
  kind's, the cumulative difference is the child's cold-start deficit
  vs the inherited predictive -- the (1/2)*log n Occam gap per channel
  -- so M_i accrues >= 0 and never approaches -eta_evict. Its terminal,
  if it also never diverges, is dissolution; 5.3 says exactly this.
- MISFIT: increments are negative and M_i drifts below the band
  linearly in observations. The pass-3 escape hatch (converting
  divergent channels to overrides pulls the aggregate back to zero) is
  closed by the two accounting rules: (a) the deficit accrued up to an
  override birth STAYS in M_i, and (b) M_i is a running accumulator
  over the journaled stream, never a recomputation over the
  currently-inherited channel set. I also checked the frozen-deficit
  corner: a fast-converting misfit whose channels all go override
  freezes M_i at roughly one band's deficit per converted channel,
  comparable to eta_evict at conversion time -- but eta_evict is the
  running mean absolute PER-ENCOUNTER increment of M_i, and once the
  channels stop accruing the increments are zero, so the band contracts
  toward zero over subsequent encounters while M_i stays frozen
  negative. The boundary is therefore eventually reached in the misfit
  direction and never in the ideal direction. Correct dynamics, not
  just a correct sign.

4.4, 5.3, and DECISION 9 now state the same direction consistently;
the withdrawn-version sign-check paragraph in 5.3 accurately records
why the old boundary could only evict ideal members; the
dissolution/eviction decoupling is explicit (4.4: "Dissolution is
deliberately NOT a consumer of M_i"; D_i reads records only). The
pass-3 p1 cross-reference defect is gone with it. But mutual
exclusivity is not fully achieved -- see minor q1.

--------------------------------------------------------------------------
### Pass-3 MAJOR 2 (attendance prior gap in 4.2): VERIFIED FIXED --
### counterexample re-run against the revised text
--------------------------------------------------------------------------

The revision takes repair route (a) from pass 3 (analyze the prior and
state the honest condition), plus registers the remedy choice as
[DECISION 22] with cross-references in 5.2 and 7.3 item 4. Checks:

- The spec-3.1 quantities are quoted correctly: tempered prior
  log[(1-p_new)(a~_C+1)/Z] (spec l.534); between two concept
  candidates p_new and Z cancel, leaving log[(a~_A+1)/(a~_B+1)],
  bounded by Delta_max = log((n_max+1)/2) (spec l.553-556); at
  rho_ret = 0.99, n_max = 100 and Delta_max = ln(50.5) = 3.92. All
  recomputed and exact.
- The worked counterexample runs correctly: Dogs founded over Fido and
  Rex (a~ = 100 each), Dogs at a~ ~ 1 (E4 floors a~ at 1 and
  registers acquisition as first attendance; 7.3 item 4 moves none at
  hoist), prior gap 3.92 nats; two override channels at -1.5 nats give
  a -3.0 likelihood deficit at Fido; -3.0 > -3.92 so the argmax lands
  AT FIDO as an outright win, and 5.2's ties-never-write rule
  correctly does not engage. The bootstrap-trap claim is right under
  E4: attendance accrues to the committed structure only, and nothing
  in the draft routes a child commit to the parent's a~, so the gap
  never closes from below.
- The honest condition ("holds unconditionally only when the input's
  override deficits at every mature child exceed Delta_max; beneath
  that scale, level preference is decided by attendance, not
  evidence") is stated in the body, not buried; the three remedies are
  author-visible; 5.2 explicitly inherits the choice; 7.3 item 4
  carries the NOTE tying its no-attendance-moves rule to the hole.
  For a document whose contract is that every open choice sits in the
  decision register, this is a complete repair.

--------------------------------------------------------------------------
### Pass-3 minors p1-p6: all verified addressed
--------------------------------------------------------------------------

p1 fixed (4.4/4.5 now say dissolution runs its own record-tier D_i,
with override retirement only a trigger); p2 substantively fixed (the
B_P cap substitutes a decay-schedule constant for live q_f -- but see
minor q3 on the naming); p3 fixed (leave-one-out replay must
interleave the ancestor edge's decay events in journal order, stated
in 4.4 and DECISION 6); p4 fixed (3.2 and DECISION 19 quote tex l.570
verbatim -- verified against the tex -- and name the option as a
knowing amendment); p5 fixed (the (1/2)*log n rate now carries its
Occam-factor provenance); p6 fixed (the mule caveat and the 7.1
override-founding passage are broken into checkable sentences; the
latter is now a stepped paragraph explicitly feeding DECISION 6).

--------------------------------------------------------------------------
### Hunt for issues introduced by the fixes
--------------------------------------------------------------------------

Checked and clean:

- The MAJOR-2 fix as CHOSEN (honest condition + DECISION 22)
  contradicts nothing in spec 8.2/E4: it changes no ledger behavior.
  The remedy-(ii) SKETCH has an internal inconsistency -- minor q2.
- The MAJOR-1 fix keeps 4.4, 5.3, 4.5, and DECISION 9 mutually
  consistent, and eviction (misfit, M_i negative) vs dissolution
  (never-diverged, D_i below price) are correctly disjoint in their
  INTENDED domains -- but not provably exclusive at one reachable
  state; minor q1.
- The three-way verdict's third-place convention (2.3), the four-way
  collapse in 5.3 (S_adopt = S_part + price so the argmax reduces to
  {sep, pool, adopt}), the kind-level record store threading
  (2.4/4.3/7.1/Section 6/Section 8), and the P_c non-holder pricing
  in 7.1 all re-verified coherent; no smuggled thresholds anywhere in
  Sections 2-7 (every boundary remains an evidence ratio, reserved
  mass, declared prior, or self-measured band).
- Evidence citations spot-checked against the final report once more
  (mule (6,12) +160..+162 vs -70.6 from age ~1300, t468 matching
  flip, ARI 0.190-0.363 vs k-means 0.558-0.592): all match, and the
  9.1 item 1 non-claims still scope F14's matching channel and F13's
  parked-not-cured shape correctly.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

q1. EVICTION AND DISSOLUTION OVERLAP AT ZERO OVERRIDES, AND EVICTION
    HAS NO STATED EVALUATION SCHEDULE. D_i is a sum over the child's
    OVERRIDE channels only, so a child holding no overrides has
    D_i = 0 < price - eta identically: dissolution is licensed at its
    next trigger event regardless of what its records say on
    still-inherited channels. Meanwhile a DIFFUSE misfit -- per-channel
    divergence below each eta_c, aggregate beyond eta_evict (reachable,
    since M_i sums across channels at a comparable band scale) -- has
    eviction licensed at the same moment. Two verdicts with OPPOSITE
    outcomes (fold into the parent vs refound at root) can be
    simultaneously licensed on one child, and no precedence is stated;
    nor does 5.3 say WHEN M_i is checked (dissolution got its "WHEN IT
    RUNS" paragraph after pass 2; eviction never did). Both routes are
    fresh-evidence-ruled reversal pairs, so the wrong pick
    self-corrects downstream (re-split or re-adoption) at the cost of
    churn and a contamination window -- which is why this is minor,
    not major. One paragraph fixes it: state eviction's evaluation
    events, and give precedence when both boundaries are cleared
    (eviction first is the natural order: a child leaving for
    divergence reasons should not be foldable into the kind in the
    same breath).

q2. REMEDY (ii) OF DECISION 22 IS DESCRIBED TWO DIFFERENT WAYS, AND
    ONE OF THEM DOUBLE-COUNTS. 4.2 says "found the parent's a~ from
    its children's (e.g. their sum)"; 7.3 item 4's NOTE calls the same
    remedy "apportion attendance at hoist". These are different
    operations: APPORTION conserves attendance mass (moves some from
    children to parent); SUM with children keeping theirs counts each
    historical E4 attendance event twice (E4: an attendance event is
    the FIRST binding of a structure in an episode -- the children's
    past episodes were never parent bindings), inflating Z and
    violating the exactly-once ledger discipline that 7.3 item 4
    itself declares normative -- attendance double-counting is
    literally on 7.3's list of measured defects. Also, even an
    episode-honest union double-counts episodes in which two siblings
    both attended (one parent event, not two). Since the author could
    ratify remedy (ii) as written, pin the sketch: conserved
    apportionment or per-episode union, not sum.

q3. THE q_f BOUND IN 9.1 ITEM 5 NAMES THE WRONG MECHANISM. The cap
    construction substitutes "the plasticity floor below which the
    decay law never pushes a background rate" for live q_f. But decay
    contracts counts toward the founding state -- it never pushes q_f
    DOWN; what pushes q_f down is sustained absence observation, and
    the state-independent lower bound comes from the RETENTION CAP:
    effective absence mass is bounded by n_max while the founding
    presence endowment is preserved, giving q_f >= ~1/(1 + n_max), a
    constant of the declared decay schedule (exactly the
    retention-horizon argument pass 3 named). The conclusion --
    state-independent, cache-safe between override births -- survives;
    the attribution should be corrected so the author ratifies a true
    sentence.

q4. "S_adopt = S_part + price > S_part ALWAYS" (5.3) HOLDS ONLY WHILE
    price > 0. price = log(1/p_new) - log(1 + |v|/v0) goes
    non-positive when |v|/v0 >= 1/p_new - 1 (about 19 at the
    illustrative p_new = 0.05) -- extreme valence, but the draft
    elsewhere treats valence as unbounded. At price <= 0 adoption no
    longer dominates and a new parent over (root, parent) could win.
    Spec 8.3's theta_m has the same construction, so this is an
    inherited edge, not a new one; one clause ("for positive price,
    i.e. below the valence level at which node creation becomes
    free") keeps the dominance claim exact.

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

Both pass-3 majors are genuinely repaired and were verified by
independent re-derivation, not by reading the changelog: the eviction
boundary now has the right sign AND the right dynamics (retained
deficits plus the contracting band reach frozen misfits; ideal members
provably never approach the boundary), and the best-level-matching
hole is quantified with spec-exact constants, a correct worked
counterexample, a correct bootstrap-trap argument, and an
author-facing remedy choice (DECISION 22) threaded through 5.2 and
7.3. All pass-3 minors are addressed. The four remaining minors are
small and localized: an unstated precedence/schedule where eviction
and dissolution can both be licensed on a zero-override child, an
inconsistently described (and in one variant double-counting)
attendance remedy sketch, a misattributed q_f bound, and a
valence-extreme edge on the adoption-dominance "always". None rises
to major: each has a one-clause-to-one-paragraph fix and none
undermines a decided boundary or a fixed-status claim. The draft is
approved at this pass; the decision register (22 items) captures
every choice found.

==========================================================================
## Review pass 5 (minor-fix application, 2026-08-03)
==========================================================================

Not a re-review: the four pass-4 minors were applied to the draft,
exactly and minimally. What was applied:

- q1: 5.3 gained a WHEN IT RUNS paragraph for eviction, parallel to
  dissolution's (evaluation events: episode close of encounters that
  advanced M_i, and override birth; per-pair incremental state; first
  evaluation fresh-evidence-ruled). Precedence stated for the
  overlapping reachable state (zero-override child, D_i identically
  below its boundary, diffuse misfit beyond eta_evict): EVICTION takes
  precedence, with the rationale (a child leaving because the
  inherited structure predicts it badly must not be foldable into
  that structure in the same breath) and the self-correction note
  (both routes are fresh-evidence-ruled reversals, so the precedence
  sets churn, not the end state). Section 6's WHEN IT RUNS paragraph
  cross-references the precedence; DECISION 9 registers schedule and
  precedence as confirm-or-amend.
- q2: the DECISION-22 remedy (ii) sketch is pinned to a CONSERVED
  apportionment in all three places it appears (4.2, 7.3 item 4,
  DECISION 22): a transfer of part of the children's a~ to the
  parent, each historical attendance event counted exactly once on
  exactly one node -- never a sum with the children keeping theirs,
  with the episode-honest-union caveat (two siblings attending one
  episode is ONE parent event) stated in 4.2. The author can no
  longer ratify a double-count from the sketch.
- q3: 9.1 item 5's q_f lower bound re-attributed to the retention
  cap (absence mass capped at n_max, founding presence endowment
  preserved, q_f >= ~1/(1 + n_max)), with a parenthetical noting
  decay contracts toward the founding state and only sustained
  absence observation lowers q_f. Conclusion (state-independent,
  cache-safe between override births) unchanged.
- q4: 5.3's dominance claim now reads "S_adopt = S_part + price >
  S_part whenever the node price is positive", with the failure
  point named (|v|/v0 >= 1/p_new - 1, price non-positive, node
  creation free) and marked as inherited from the priced
  merge-boundary construction, not new.

No other text was touched; voice, structure, and ASCII preserved.
The draft remains APPROVED as of pass 4 with these minors applied.

==========================================================================
## CONTEXT-TIER PASS 1 -- Adversarial review of Section 10 (2026-08-03)
## Verdict: NOT APPROVED -- 1 major issue, 6 minor issues
==========================================================================

Scope: adversarial review of the new context-tier section (Section 10,
decisions 23-31, the rewritten 9.2 item 1 and register item 15), read
against the whole draft (Sections 2-8 as the template Section 10 must
reuse), emergent-concepts.tex (Context l.216-251, Episodic Timeline
l.255-259, edge list l.350-355, valence l.463-465), author-rulings.md
(#10, #11, #12, #13, #6), architecture-spec.md Section 4 (4.1 context
argmax, 4.2 context monitor, 4.3 count ladders / pooled relations; rule
R4 l.1732-1736; monitor dedup l.1101-1110), and the gym final report
(3.1 the +172..+280 wall and 0.17-0.31 cost, 3.2 blob accumulation and
serial monopoly, F1 and the F1-A prototype notes). Line numbers refer
to the draft as of this pass (2099 lines, 31 decisions).

--------------------------------------------------------------------------
### What checks out (verified against the sources, not taken on trust)
--------------------------------------------------------------------------

- NO DIVERGENT PARALLEL MACHINERY. Section 10 genuinely BINDS Sections
  2-8 rather than paralleling them: the three hypotheses, placement
  marginal, priced argmax, per-boundary etas, third-place convention,
  founding replays, 4.1 factorization, 4.3 routing, 4.4/4.5 tests,
  5.1/5.2 arbitration, 5.3 adoption/eviction, Section 6 dissolution,
  7.1 P_c, 7.2 hysteresis, 7.3/8 accounting are all cited and applied,
  with the tier deltas confined to 10.7. The only tier-new objects --
  transition channels/prior, the tenure as encounter, the kind-level
  tenure store -- are declared as bindings of existing species, and
  the transition prior's lack of a concept-tier analog is flagged for
  DECISION 22 rather than slipped in (10.1, 10.4).
- RULING #11 EDGE PLACEMENT CORRECT AT FOUNDING. 10.1(a) puts Beta
  presence on the Context-to-Relationship aggregation and NG value on
  the Relationship, verbatim per ruling #11, and correctly carries the
  ruling's own "proposed by Claude, author to confirm" status into
  DECISION 24 instead of treating it as settled. The 10.2 founding
  replays (a_SK = 1 + pooled presents, b_SK = 1 + pooled absents;
  sequential floored NG replay with the relation type's declared
  sigma_f) are 2.4's discipline applied without modification. Channel
  identity is well-defined given the pooled-relations convention
  (relation type x concept pair), and 10.1(a) correctly inherits that
  convention's own pending-ruling status rather than resolving it.
- RULING #10 PRESERVED UNDER INHERITANCE. 10.4's re-match-as-themselves
  argument is the 4.2 emergence argument one tier up (positive override
  terms at my-kitchen), with the honest condition (DECISION 22
  attendance gap) inherited rather than hidden, and one genuinely new
  honest note (the transition prior is evidence-bearing, so a
  likelihood-only remedy must say whether it strips P_trans). Timeline
  references resolve at the child tier and follow aliases on
  dissolution (10.7, DECISION 30) -- consistent with ruling #10's
  "timeline references the (re)matched Contexts" and the tex's lossy
  asymmetry; a kind-level commit entering the timeline as the kind is
  consistent with "most specific node the evidence supports".
- RULING #11 DERIVED MEMBERSHIP NOT DOUBLE-COUNTED. Membership derives
  over the EFFECTIVE aggregation set with each channel read at its most
  specific holder (10.4); a channel lives at exactly one node per
  lineage, a missing stove prices once through absence terms at that
  holder, and Section 8's exactly-once rule transfers with no new
  machinery. Checked for the concept-tier side too: concept scoring
  reads context participation through one effective channel, so
  inheritance adds no second path.
- RULING #12 EVERYWHERE, ZERO THRESHOLDS. Every boundary in Section 10
  is an evidence ratio, the reserved context-novelty mass, the declared
  placement prior, or an inherited self-measured band. The measured
  magnitudes (5-9 nats, tens of nats) appear only as worked
  illustrations, never as boundaries. No similarity cutoff, count, or
  schedule found.
- EVIDENCE CITATIONS ACCURATE. +172..+280 nat wall; log p_new -5..-9;
  0.17-0.31 absolute night-motion cost with the phase-independent
  control losing nothing; 82-87% of failures nearer the true night
  mode; 33-44 contexts for 4 situation types, 79 at 50k; serial
  monopoly 1-3 contexts, purity ~0.2; re-match consistency 0.176-0.56;
  the F1-A prototype's ~300-tick acquisition in all seeds; the naive
  backstop re-absorbing the night context at its first deferred test in
  2 of 3 seeds -- all match the final report (3.1, 3.2, F1 notes,
  l.557, l.901, l.922-923).
- HONESTY LARGELY DELIVERED. The F1 bootstrap gap is stated plainly
  (10.6 routes (i)-(iii); (iii)'s quiet-world hole named; context
  bifurcation explicitly NOT designed; DECISION 29). Scene-level
  channels are marked as an experiment invention and a tex amendment
  (DECISION 28), with the correct observation that the measured regime
  signature is motion (relational/transform evidence), so the flank
  attack does not depend on the choice. The concept-state alternative
  for agent-internal regimes is presented fairly, with both homes
  lawful and neither designed (10.8 item 5, DECISION 31).
- REGISTER CLEAN. Decisions 23-31 continue the numbering, each has an
  inline flag at its owning passage, item 15 is rewritten as the tier
  ratification pointing at 23-31, item 26 cross-references the item-8
  ladder it refines, and 9.2 item 1 correctly re-scopes F1 into
  fixed/not-fixed with pointers to 10.6/10.8. The 10.7 re-accounting
  additions (items 9-13: timeline aliases at the correct tier,
  successor tables as source AND destination, the context slot of
  transform keys, inverted-index re-posting, localized novelty folds
  and valence staying on the context tier) extend 7.3 normatively and
  cover the successor and timeline surfaces the task list names.
- STEP 1 OF THE FLANK ATTACK RE-DERIVED AND SOUND (dedup-insensitive).
  The wall is O(members^2 x relation-types) shared aggregation
  channels; at founding grain each close-valued shared channel nets
  ~+1.8 nats (2.3's number, re-verified in earlier passes); 8 members
  x 4 relation types gives ~112 channels, so "tens of nats" against a
  single node price is conservative and the hoist verdict is robust to
  every open convention below. The size of the measured wall really is
  the certificate that the pooled set is large.
- SERIAL-MONOPOLY REPAIR MECHANISM CORRECT IN SHAPE. The near-spawn
  test pairs each newborn with the deposed incumbent (10.3); after the
  hoist the deposed child competes on override terms because the
  shared mass cancels through the factorization (10.8 item 2). The
  cancellation is exact under 4.1. (Timing overclaim: minor r5.)

--------------------------------------------------------------------------
### MAJOR 1 (math/internal consistency): the declared record basis
### (DECISION 23) is the R4-DEDUPLICATED monitor stream, but the
### founding replays of 10.2 and the flank-attack arithmetic of 10.6
### STEP 2 are computed on the UN-deduplicated per-scene stream -- and
### the "clears within the FIRST night tenure, with margin" verdict
### only holds on the latter
--------------------------------------------------------------------------

DECISION 23 (10.1, l.1398-1412) binds the record store to "the same
evidence stream the context monitor already consumes, RETAINED". That
stream is defined by spec 4.2 as "per-tenure deduplicated, rule R4",
and R4 (spec l.1732-1736) is normative EVERYWHERE ("sculpts, ledgers,
AND monitor events"): one sample per channel per encounter -- first
binding of each feature/relationship type per encounter, first
resolution of each transform type plus at most one further increment
per type per NEW delta bucket. The draft's own concept-tier template
obeys this: Section 2.2's evidence is "the same record both the
identity monitors (ruling #13) and the existing merge test score",
i.e. the R4-accounted retained record. So the tier binding, as
declared, retains a stream in which a tenure contributes roughly ONE
to a FEW observations per channel, not one per scene.

But two load-bearing passages compute on the per-scene stream:

- 10.2 (l.1441-1443) founds aggregation Betas "over PER-SCENE
  present/absent tallies of the relation type" -- under R4 the
  retained tally is per-tenure-deduplicated, and the two conventions
  differ by the tenure length (dozens of scenes; the same family of
  divergence F6/F10 measured at ~30x for monitor evidence supply).
- 10.6 STEP 2 (l.1690-1707) prices the fresh night child's shadow
  gain as "3-6 phase-dependent members resolving motion EACH SCENE,
  a night tenure of a FEW DOZEN SCENES accrues on the order of TENS
  of nats" -- i.e. members x scenes x ~1 nat. Under the declared
  basis the same tenure supplies members x (1 + a few new-bucket
  increments) deduplicated observations: roughly 6-24 nats TOTAL for
  3-6 members with 1-2 divergent motion channels each -- against a
  fresh-child prior of 5-9 nats, PLUS (if DECISION 22's inherited
  choice admits priors at tenure grain) up to ~3.9 nats of tempered
  attendance for the mature blob and a transition-prior gap (the
  monopoly incumbent's P_trans is well-worn; the fresh child pays
  escape mass). That range STRADDLES the boundary: rich-membered
  night tenures clear, sparse ones do not, and nothing accumulates
  across tenures -- 10.5 arbitrates each tenure on ITS OWN record,
  and a below-prior tenure commits at SK and leaves no residue for
  the next night tenure to build on. "Clears within the FIRST night
  tenure, with margin" is therefore not a theorem of the design as
  declared; it is a theorem of the per-scene reading DECISION 23
  does not choose.

Why this is major and not a wording nit: (a) it is an internal
contradiction between a registered decision and the section's
flagship worked result -- exactly the thing the author will ratify
from; (b) the choice is forced-or-flagged, not free: the concept-tier
template (2.2) uses the R4-accounted record, so "same mechanism one
tier up" REQUIRES the deduplicated basis unless the author knowingly
carves an R4 exception for the record tier -- and un-deduplicated
records would re-open dwell-time inflation inside every marginal (a
long static tenure piles up per-scene presence and value observations
that inflate pooled marginals in proportion to dwell time, the
pathology R4 exists to kill, reborn one tier up in the sameness
comparison); (c) the draft elsewhere treats precisely this reading
family (F6/F10) as an inherited open ruling, so silently computing on
one reading violates its own discipline.

The repair is bounded, and the mechanism survives it: (1) recompute
10.2's founding replays and 10.6 STEP 2 on the R4-deduplicated
stream, stating the honest verdict -- the night birth clears when a
tenure's DISTINCT divergent channel count (members x divergent
channel types, plus new-bucket increments) outweighs the prior side,
which the measured 3-6-member phase-dependent scenes plausibly but
not overwhelmingly supply -- and state the no-cross-tenure-
accumulation consequence next to it; or (2) have DECISION 23
explicitly offer the per-scene record basis as an option the author
may choose, NAMED as an R4 amendment with the dwell-time cost on the
table. Either keeps the flank attack alive; neither is what the text
currently says.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

r1. RECORD-STORE PHRASE SELF-CONTRADICTORY AS TEXT (10.1, l.1398-1399).
    "the per-tenure, per-tenure-deduplicated channel observations at
    snapshot cadence" -- per-tenure dedup and snapshot cadence are the
    two DIFFERENT conventions of major 1; whichever the author
    ratifies, this sentence currently asserts both. Reword once major
    1's choice is made.

r2. STEP 1 PRICES THE KIND NODE AT THE ILLUSTRATIVE CONCEPT-TIER
    CONSTANT (10.6, l.1676-1677: "a ~3-nat node price (illustrative
    p_new = 0.05)") while STEP 2, two paragraphs later, uses the
    MEASURED context reserved mass (5-9 nats) for the fresh-child
    prior. The tier's own measured price is available and should be
    used in both steps (10.1 PRICE binds it); the hoist verdict
    survives trivially (tens-to-hundreds of nats vs 5-9), so this is
    consistency, not correctness.

r3. STEP 2 OMITS THE INCUMBENT-SIDE PRIOR TERMS UNDER THE INHERITED
    DECISION 22 (10.6 vs 10.4). 10.4 correctly says the tenure-close
    arbitration inherits DECISION 22 (do tempered attendance and the
    evidence-bearing P_trans enter?), but the worked step-2 arithmetic
    silently uses the likelihood-only reading: the day/blob incumbent's
    a~ advantage (bounded by Delta_max ~ 3.9 nats) and its well-worn
    transition prior vs the fresh child's escape mass never appear. On
    the per-scene reading the tens-of-nats margin absorbs them; on the
    deduplicated reading (major 1) they bite. One sentence stating the
    verdict's dependence on (or robustness under) each DECISION-22
    outcome would make the worked example exact.

r4. TRIGGER PREMISE READS ONE SIDE OF A SPEC AMBIGUITY (10.3,
    l.1491-1493). "the context argmax SCORES every candidate every
    scene ... so the runner-up's score is computed and free" follows
    spec 4.1's at-snapshot-close argmax; but spec 4.2 says a monitor
    fire "reopens the context decision (re-run the argmax of 4.1)",
    which implies the argmax is NOT standing re-run every snapshot
    within a tenure. Either reading supplies co-activation events (the
    measured fire counts alone are 1212-3780 per run), but the event
    SUPPLY RATE differs by orders of magnitude; DECISION 25 should
    name which reading the trigger binds to.

r5. "MONOPOLY ... BECOMES STRUCTURALLY IMPOSSIBLE" OVERCLAIMS TIMING
    (10.8 item 2, l.1849-1850). The cancellation that breaks monopoly
    operates only AFTER the hoist, and the hoist waits for the pair's
    three-way verdict to flip on accumulated shared evidence (2.3's
    honest timing -- which the draft itself applies to newborn pairs;
    slower still under major 1's deduplicated basis). Between the
    newborn's birth and the flip, the monopoly continues. Scope the
    claim: impossible BETWEEN SIBLINGS once the shared signature is
    hoisted; live until then.

r6. RELATIONSHIP-NODE FATE AT HOIST UNSTATED (10.2 founding
    transaction). Under ruling #11 the NG lives on the Relationship
    NODE, which references its argument Concepts and is aggregated by
    the Context. When a shared relation channel hoists, SK gains an
    aggregation edge -- but the two children's Relationship nodes (the
    NG holders) must be pooled into one node aggregated at SK, and the
    retired nodes aliased so concept-side references and the journal
    inverse stay exact. 7.3 item 3 covers "references follow the
    alias" generically; one clause in 10.2 pinning the
    Relationship-node move (pool + alias, invertible) would make the
    founding transaction complete at the species ruling #11 makes
    load-bearing.

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

The context tier is a genuine binding of Sections 2-8, not a parallel
construction: rulings #10 (re-match as themselves, timeline at the
child tier), #11 (Beta on the aggregation, NG on the Relationship,
derived membership without double counting), #12 (comparisons
everywhere, no thresholds found), and #13 (monitor attribution one
tier up) all survive verification, the register extension (23-31) is
clean and complete, and the honesty items (F1 bootstrap, scene
channels, agent-internal regimes) are stated plainly and fairly. Step
1 of the day/night flank attack re-derives soundly and is robust to
every open convention. The one major is internal and quantitative:
the declared record basis (the R4-deduplicated monitor stream,
DECISION 23) and the evidence stream the founding replays and the
step-2 birth arithmetic actually use (per-scene) are different
conventions -- the same F6/F10 reading family the draft elsewhere
treats as an open ruling -- and the flagship "clears within the first
night tenure, with margin" verdict holds only on the reading the
draft does not declare. The repair is bounded (recompute on the
declared basis and state the honest straddle plus the
no-cross-tenure-accumulation consequence, or register the per-scene
basis as a knowing R4 amendment), and the mechanism survives either
choice. The six minors are one-clause-to-one-paragraph each.

==========================================================================
## CONTEXT-TIER PASS 2 -- Adversarial review of Section 10 (2026-08-03)
## Verdict: APPROVED -- 0 major issues, 5 minor issues
==========================================================================

Scope: full re-review of the context-tier section (Section 10, decisions
23-31, the rewritten 9.2 item 1 and register item 15) after the pass-1
repairs, read against the whole draft (Sections 2-8 as the template),
emergent-concepts.tex (Context l.217, Episodic Timeline l.254-259,
successor edge l.355, mechanism-separation sentence l.570, valence
l.461-466), author-rulings.md (#4, #5, #9, #10, #11, #12, #13),
architecture-spec.md Section 4 (4.1 candidate set and argmax l.867, 4.2
monitor and R4-deduplicated stream l.878-889, R4 l.1732-1736), and the
gym final report (3.1-3.2, F1 and the F1-A notes). Line numbers refer to
the draft as of this pass (2207 lines, 31 decisions). Every pass-1 issue
was re-verified against the current text, and the worked example was
re-derived from the spec constants and the report's measured magnitudes,
not taken from pass 1.

--------------------------------------------------------------------------
### Pass-1 repairs verified in place
--------------------------------------------------------------------------

- MAJOR 1 (record basis) FIXED AND INTERNALLY CONSISTENT. DECISION 23
  now declares the R4-deduplicated per-tenure grain as the default,
  names R4's normativity ("sculpts, ledgers, AND monitor events" --
  matches spec l.1732-1736 verbatim) and the concept-tier template's
  compliance (2.2), and offers the per-scene stream only as a knowing
  R4 amendment with the dwell-time cost stated. 10.2 recomputes all
  tallies per-tenure ("never per-scene"); 10.6 STEP 2 recomputes the
  night child's evidence on the declared basis (6-24 nats) and states
  the honest STRADDLE against the 5-9-nat prior, with the
  no-cross-tenure-accumulation consequence derived where it belongs
  (10.5: the shadow dies with the arbitration) and restated at the
  point of use. The straddle is stated identically in 10.6, 9.2 item
  1, 10.8 item 3, and DECISION 23 -- no residual internal
  contradiction found.
- r1 fixed (10.1 no longer asserts both conventions); r2 fixed (STEP 1
  and STEP 2 both price in the tier's own measured 5-9-nat reserved
  mass, and 10.6 says so explicitly); r3 fixed (STEP 2 names the
  incumbent-side attendance bound ~3.9 nats and the transition-prior
  gap under a priors-admitted DECISION 22, and the closing dependence
  paragraph gives the verdict under each combination of DECISION 22
  and 23); r4 fixed (DECISION 25 now carries the cadence binding;
  re-verified against spec l.867 argmax-at-snapshot-close vs l.884
  "Firing reopens the context decision", and the 1212-3780 fire counts
  against the report); r5 fixed (10.8 item 2 scopes the monopoly
  repair: live until the hoist flips, impossible between siblings
  after); r6 fixed (10.2 pins the Relationship-node fate: the two
  children's NG-holding nodes POOL into one aggregated at SK, retired
  nodes alias, journal inverse un-pool/un-alias).

--------------------------------------------------------------------------
### (1) MATH -- re-derived, not trusted
--------------------------------------------------------------------------

- FOUNDING STATES CORRECT ON RULING #11. Beta presence founded on the
  Context-to-Relationship AGGREGATION (a_SK = 1 + pooled presents,
  b_SK = 1 + pooled absents from the innate (1,1)); NG founded on the
  pooled RELATIONSHIP node by the pinned sequential floored replay
  under the relation type's declared sigma_f -- exactly the ruling's
  placement, with its "proposed by Claude, author to confirm" status
  carried into DECISION 24 rather than laundered. Inheritance edges at
  (2,1), sculpting-exempt; SK born with an empty kind-level tenure
  store and lazy-union read semantics -- 2.4's discipline verbatim.
- MARGINALS WELL-DEFINED for channel classes (a)-(c): Beta chains over
  per-tenure present/absent tallies (absence via the occlusion
  discipline), NG sequential floored replays, count-ladder rungs with
  non-holders priced through their own absence chains (7.1's rule),
  transform outcomes pooled vs two-chained. Class (d) transitions is
  the one gap -- minor c1 below. Class (e) significance is explicitly
  deferred to DECISION 24, which is the correct disposition (the spec
  makes it an ordinary ValueEdge, l.859-864, so either answer is
  conjugate).
- STEP 1 RE-DERIVED. Student-t(df 2, scale sqrt(2) sigma_f) peak =
  0.3536/(sqrt(2) sigma_f) = 0.25/sigma_f; base measure 1/R_f =
  0.02/sigma_f; log(12.5) = 2.53, minus log 2 = +1.83 net per shared
  close-valued channel at founding grain. Eight members x 4 relation
  types = C(8,2) x 4 = 112 pair channels, so the hoist advantage is
  order 10^2 nats against the tier's own measured 5-9-nat price --
  robust, and genuinely insensitive to the record-grain choice (the
  saving is per channel, not per scene; one R4-retained observation
  per chain suffices). The claim that the measured wall's size
  certifies the pooled set's size is arithmetically right: the wall
  IS the per-scene sum over exactly those channels.
- STEP 2 RE-DERIVED ON THE DECLARED BASIS. R4 retains one observation
  per channel per tenure plus new-bucket increments: 3-6
  phase-dependent members x 1-2 divergent motion channels x ~2 =
  6-24 observations; at the ~1-nat-per-observation pricing of 2.3
  that is 6-24 nats of shadow gain against a 5-9-nat localized prior
  (plus up to ~3.9 nats attendance and the transition gap if
  DECISION 22 admits priors at tenure grain). STRADDLE confirmed --
  the draft's verdict is the correct reading of its own arithmetic,
  and it does NOT overclaim: "rich-membered night tenures clear
  within the first tenure; sparse ones do not", with no cross-tenure
  accumulation. The binding boundary is fresh-child-vs-SK (the day
  child's terms cancel or go negative through the 4.1 factorization),
  which is the comparison the arithmetic actually prices. One
  softness in the ~1-nat unit price is minor c3.
- WHAT OVERRIDE EVIDENCE, UNDER THEORY-AS-WRITTEN: the draft answers
  precisely -- relationship values (change in distance, change in
  orientation, the ruling-#11 roster) and context-keyed transform
  outcomes, NOTHING ELSE; scene-level channels are named an
  experiment invention requiring a tex amendment (DECISION 28), and
  the flank attack's independence from that choice is correctly
  argued (the measured regime signature is motion, which is
  relational/transform evidence). Verified against the report: the
  0.17-0.31 cost and the 82-87% true-mode clustering are motion
  findings.
- RE-HOISTING PURIFICATION (post-birth): once N exists, P_c over the
  full sibling set (night records now two-chained) drives the mixed
  motion channels below the band and devolves them -- the 7.1
  statistic gives this without new machinery. (10.6's parenthetical
  "night evidence no longer feeds them" describes the sculpt routing;
  the P_c mechanism works on records either way.)

--------------------------------------------------------------------------
### (2) RULINGS
--------------------------------------------------------------------------

- #10 PRESERVED UNDER INHERITANCE. My-kitchen re-matches as ITSELF via
  positive override terms (4.2's emergence argument one tier up), with
  the honest DECISION-22 condition inherited rather than hidden, plus
  the genuinely new and correct note that the transition prior is
  evidence-bearing (a likelihood-only remedy must say whether it
  strips P_trans). A new kitchen landing AT SK, once, in the
  kind-level store, is ruling #10's "most specific node the evidence
  supports", not a violation. The fresh-child rung takes only tenures
  diverging from EVERY child (10.5's closing paragraph), so re-match
  is the default outcome, not an exception.
- #11 DERIVED MEMBERSHIP NOT DOUBLE-COUNTED. Membership derives over
  the EFFECTIVE aggregation set; each channel lives at exactly one
  node per lineage (override SHADOWS, never adds); a missing stove
  prices once, at the most specific holder. Record tier: a tenure
  lands once (child store or kind-level store), D_K reads
  siblings-through-SK with the kind store on the sibling side, and
  ancestor pairs are excluded from the sameness test (10.3) -- the
  subtree-union double count cannot arise. Section 8 transfers
  intact.
- #12 EVERYWHERE, ZERO THRESHOLDS. Re-swept Section 10 line by line:
  every boundary is an evidence ratio, a reserved mass (localized
  p_new_SK included), the declared placement prior, or a
  self-measured eta. The 5-9 / 6-24 / +172..+280 figures appear only
  as worked illustrations of measured record, never as boundaries.
  No count, fraction, schedule, or cutoff found.
- EPISODIC TIMELINE CONSISTENT WITH THE TEX. Timeline references the
  (re)matched Context (ruling #10; tex l.254-259 before/after
  cadence); references resolve at the child tier; kind-level commits
  enter as the kind; dissolution aliases rather than rewrites --
  consistent with the lossy-reconstruction asymmetry (tex l.217).
  One wording tension in the alias sentence is minor c2. The
  re-accounting list's items 9-10 give the timeline and successor
  surfaces normative coverage.

--------------------------------------------------------------------------
### (3) HONESTY
--------------------------------------------------------------------------

- THE F1 BOOTSTRAP GAP IS STATED PLAINLY: H_part needs a pair; routes
  (i) blob-first and (ii) dramatic-shift cover both measured worlds;
  the quiet single-blob world has NO route in this document; context
  bifurcation is named as the closure and deliberately NOT designed
  (spec's monitor only reopens the argmax -- verified, l.884);
  DECISION 29 puts the choice to the author with the cost of each
  option named. 10.8 item 4 keeps it on the not-fixed list. Not
  papered over.
- SCENE-CHANNEL DEPENDENCY IS A DECISION (28), marked as an experiment
  invention and a tex amendment, with the measured-record independence
  argued rather than assumed, and the blind spot (regimes invisible to
  relations and transforms) admitted.
- THE CONCEPT-STATE ALTERNATIVE for agent-internal regimes (10.8 item
  5, DECISION 31) is presented fairly: both homes lawful under this
  document's existing machinery, neither designed, the escape-locus
  ladder named as the arbiter if both are admitted. No thumb on the
  scale detected.
- The flagship verdict itself is honest: the flank attack is sold as a
  BOUNDARY CHANGE (wall -> localized prior), not as a guaranteed
  first-tenure birth, and the dependence paragraph gives the verdict
  under every combination of the open rulings in one place.

--------------------------------------------------------------------------
### (4) COMPLETENESS
--------------------------------------------------------------------------

- CANDIDATE GENERATION WORKABLE under one-active-context-per-scene:
  the trigger reads the argmax the spec already runs (candidate set
  verified at l.867: retained K_act, successor candidates, index
  candidates, nu_K), the winner/runner-up pair is well-defined per
  scene, the cadence ambiguity (4.1 every-snapshot vs 4.2
  reopen-on-fire) is correctly a DECISION (25) rather than an
  assumption, and either reading supplies events (measured fire
  counts 1212-3780 per run verified against the report). Supply is
  not starved: blobs share the wall signature, so each beats context
  novelty on the other's scenes. Near-spawn covers the
  serial-monopoly world.
- DELTAS COMPLETE: dissolution (D_K over tenure records, kind store
  on the sibling side, child-unique channels vs background),
  adoption/eviction (M_K, root destination), re-hoisting (P_c over
  the full sibling set), hysteresis and fresh-evidence inherited,
  event schedules inherited (tenure close, override birth/retire,
  ancestor-pair co-activation). True context merge = hoist +
  dissolve, with the measured naive-backstop failure (re-absorption
  in 2 of 3 seeds, verified) answered by hysteresis + fresh-evidence
  + per-child pricing.
- RE-ACCOUNTING ADDITIONS COMPLETE, including the two surfaces this
  pass was asked to press: item 9 (timeline before/after references
  follow context aliases at the correct tier -- the measured
  phantom-commit defect's exact shape) and item 10
  (successor/transition tables re-key as source AND destination);
  plus the transform-key CONTEXT slot (11), index re-posting (12),
  and novelty-mass folds with valence pinned to the context tier per
  ruling #6 (13). Numbering continues 7.3's cleanly.
- REGISTER CLEAN: items 23-31 sequential, each with an inline flag at
  its owning passage (23/24 in 10.1, 25 in 10.3, 26/27 in 10.5,
  28/29 in 10.6, 30 in 10.7, 31 in 10.8); item 15 rewritten as the
  wholesale ratification pointing at 23-31; item 26 cross-references
  the item-8 ladder it refines; 9.2 item 1 re-scoped with correct
  pointers.

--------------------------------------------------------------------------
### (5) READABILITY
--------------------------------------------------------------------------

Dense but self-contained: every ruling is summarized where used, the
measured findings are restated with magnitudes, the one worked example
carries its own dependence paragraph, and "where silent, the cited
concept-tier section applies verbatim" gives the author a single
reading rule. The bind-don't-parallel structure means an author who has
ratified Sections 2-8 reads only deltas. No divergent parallel
machinery found on this pass either.

--------------------------------------------------------------------------
### Minor issues
--------------------------------------------------------------------------

c1. TRANSITION CHANNELS HAVE NO MARGINAL FORM OR FOUNDING CLAUSE
    (10.1(d) vs 10.2). Class (d) is a declared channel class,
    participates in placement (10.7's P_c sentence) and re-keying
    (item 10), but 10.2's marginal roster covers only (a)-(c) and the
    founding transaction re-keys shared transforms without mentioning
    shared successor statistics. Under ruling #4 (no categorical law)
    the (K, action) successor statistic needs one sentence naming its
    conjugate form -- the natural binding is per-destination Beta
    presence on the tex l.355 successor-edge species -- or an explicit
    exclusion from the sameness basis pending DECISION 24-style
    confirmation. No worked arithmetic depends on it (the day/night
    example uses relations and transforms only), so this is a
    one-to-two-sentence completeness fix.

c2. TIMELINE ALIAS SENTENCE INTERNALLY TENSE (10.7 delta 1). "FOLLOW
    THE ALIAS, still resolving to the specific committed structure --
    they are never silently re-pointed to the kind": after
    dissolution the alias's only live TARGET is the parent, so as
    written the sentence promises a resolvable specific node that no
    longer exists. The intended distinction (a journaled, auditable
    indirection whose inverse preserves the child's specifics, vs a
    silent rewrite of the reference) is sound and consistent with the
    lossy allowance -- a dissolved child's divergence was by
    definition below funding -- but the sentence should say what the
    reference resolves TO post-dissolution and why that is within the
    tex's lossy degradation, not a tier jump.

c3. STEP 2's UNIT PRICE IS TAKEN FROM THE PURE TWO-CHAIN CASE (10.6).
    The ~1-nat-per-observation figure is 2.3's pricing for two chains
    ~3 noise units apart, but in the blob-first route the null is
    SK's variance-INFLATED mixture posterior (its beta has absorbed
    the bimodal spread), so the prequential gain per observation is
    nearer the log-sd ratio -- roughly 0.5-0.7 nats for modes ~3
    noise units apart -- putting the honest band nearer 3-24 than
    6-24 nats. The straddle verdict and the dependence paragraph
    survive unchanged (the band still brackets the 5-9-nat prior
    from both sides); one clause acknowledging the mixture-widened
    null would make the worked band exact. The measured 0.17-0.31
    cost is evidence the gain is material, not evidence of its nat
    value.

c4. D's BULLET IN STEP 2 IS LOOSE FOR THE INHERITED CASE (10.6). "its
    (inherited or override) motion statistics ... On night scenes
    they disconfirm": when D's motion is INHERITED, its term reads
    SK's edge and cancels exactly against both SK and the fresh
    child's baseline, contributing ZERO margin to the arbitration --
    the disconfirmation is decision-relevant only in the override
    case. Harmless (the binding comparison is fresh-child-vs-SK
    either way), but the bullet invites the wrong reading that D's
    night deficit funds the birth.

c5. F13's TIER INSTANCE UNNAMED (10.8 not-fixed list). DECISION 16 is
    written tier-generically ("sameness AND dissolution
    comparisons"), so it does govern context pairs -- but 10.8 never
    says that a blob pair whose divergence is self-inflicted
    transform-churn statistics would park as a situation-kind with
    two spurious child contexts, exactly as 2.3's mule case does one
    tier down. One cross-reference line in 10.8's not-fixed list
    would keep the tier's failure inventory complete.

--------------------------------------------------------------------------
### Summary for the drafting loop
--------------------------------------------------------------------------

All pass-1 issues are verifiably repaired, and the repaired text is
internally consistent: the declared R4-deduplicated record basis is now
the basis the founding replays and the flank-attack arithmetic actually
use, and the flagship verdict is the honest straddle (6-24 nats against
5-9, no cross-tenure accumulation), stated identically at every point
of use, with its dependence on DECISIONs 22/23 collected in one
paragraph. The founding states are exact on ruling #11's placement
(Beta on the aggregation, NG on the pooled Relationship node, pool +
alias journaled); rulings #10 and #12 survive adversarial re-checks;
the timeline and successor re-accounting surfaces are normatively
covered; the register is clean and complete at 31 items; and the three
honesty items (bootstrap, scene channels, concept-state alternative)
are stated plainly and fairly. The five minors are one-clause-to-one-
paragraph each: a marginal form for transition channels (c1), the
post-dissolution alias target (c2), the mixture-null unit price (c3),
the inherited-case bullet (c4), and F13's tier instance in the
not-fixed list (c5). None blocks ratification. APPROVED.

==========================================================================
## Context-tier pass: minor-fix application (2026-08-03)
==========================================================================

The five approved minors of CONTEXT-TIER PASS 2 were applied to the
draft, minimally, ASCII only:

- c1: 10.1(d) now pins the transition-channel marginal form --
  per-destination Beta presence chains on the tex l.355
  successor-edge species, the form ruling #4's continuous-only /
  presence-only ruling leaves open -- marked proposed / author to
  confirm under DECISION 24; the 10.2 founding transaction re-keys
  shared successor statistics to (SK, action) with pooled
  per-destination Beta tallies; DECISION 24's register entry names
  the binding.
- c2: 10.7 delta 1 rewritten: after child dissolution a timeline
  reference resolves to the PARENT kind through the journaled,
  invertible indirection (inverse preserves the child's specifics;
  auditable re-target, never a silent rewrite), and the degradation
  is placed inside the tex's lossy-reconstruction allowance (the
  dissolved child's divergence was below funding), not a tier jump.
- c3: 10.6 STEP 2 now names the mixture-widened null: 2.3's ~1
  nat/observation is the pure two-chain price; against SK's
  variance-inflated mixture posterior the per-observation gain is
  ~0.5-0.7 nats, so the honest band is ~3-24 nats (was 6-24). The
  STRADDLE verdict is unchanged and the band is updated identically
  at every point of use (10.6 verdict, 9.2 item 1, 10.8 item 3,
  DECISION 23).
- c4: the STEP 2 day-child bullet now states the inherited-case
  cancellation (D's inherited motion term reads SK's edge, zero
  margin); disconfirmation is decision-relevant only in the
  override case; binding comparison fresh-child-vs-SK either way.
- c5: 10.8's not-fixed list gains item 7 naming F13's tier
  instance (transform-churn blob pair parks as a situation-kind
  with two spurious child contexts -- 2.3's mule case one tier
  down), governed by the tier-generic DECISION 16.

No other text was touched; voice, structure, and ASCII preserved.
Section 10 remains APPROVED as of pass 2 with these minors applied.
