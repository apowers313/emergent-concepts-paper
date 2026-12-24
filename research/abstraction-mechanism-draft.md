# Abstraction / Consolidation Mechanism -- Design Draft

STATUS: DRAFT FOR THE AUTHOR. Nothing in this document is ruled until the
author says so. Every choice that needs ratification is collected in
Section 11 (AUTHOR DECISIONS) and flagged inline as [DECISION n]. This
document formalizes the author's 2026-08-03 vision (Section 1, verbatim)
in the theory's own machinery: the Beta/Normal-Gamma edges of the paper,
the reserved-mass comparison of ruling #12, the structural inheritance of
ruling #5, and the co-activation trigger of ruling #9. It draws on the
gym experiment's measured record and on four independent blind design
proposals that all converged on the same core construction (partial
pooling as a third verdict of the sameness comparison); those materials
are summarized where used, so the document is self-contained.

Sources: emergent-concepts.tex (Probabilistic Edges, Matching,
Acquisition, Sculpting, Concept Abstraction/Hoisting/Inheritance);
research/author-rulings.md rulings #5, #9, #10, #11, #12, #13; the
matching/acquisition architecture spec (scoring, birth table, merge
test); the gym experiment final report (consolidation findings and
follow-up items); the four retained kind-tier design proposals.

--------------------------------------------------------------------------
## 1. The author's vision (2026-08-03, verbatim)
--------------------------------------------------------------------------

- Concepts (or Contexts) that: 1) are close matches (i.e. that match
  similar to each other); and 2) predict the same as each other (same or
  similar transforms) get abstracted to a new concept.
  - The new concept hoists up the common features, relationships, and
    transforms and removes them from the original concepts.
  - The original concepts become child concepts to the newly created /
    abstracted parent concept.
  - Child concepts inherit the features, transforms, and relationships
    of the parent concept (e.g. if the parent has the feature "blue",
    the children have that feature).
  - Child concepts can override parent features with their own (e.g.
    parent "blue", child "red", retaining all other inherited features,
    transforms, relationships).
- Matching prefers the best matching parent concept -- the most
  applicable level. E.g. hierarchy "Bob's Dog Fido" -> "Dogs" ->
  "Mammals" -> "Animals": a new dog matches at the "Dogs" level, not
  Bob's dog's specifics and not Mammals/Animals.
- Acquisition prefers to make new children under a parent concept,
  enabling transfer of inherited structure: a new dog becomes "New Dog"
  under "Dogs", inheriting dog defaults; where it predicts differently,
  that evidence associates with "New Dog", not generic "Dogs".
- Ongoing re-hoisting: if the first dog lacked hair but subsequent dogs
  have it, "hair" eventually hoists to the parent and the original
  child overrides with "no hair".

The rest of this document is the formalization. The spine of the
formalization is a single observation: the theory already contains a
sameness comparison -- the evidence-ratio test that decides whether two
concepts are one thing or two -- and that comparison has been forced to
choose between two corners (fully separate, fully pooled) of a lattice
that has a third point. The third point is the author's parent-with-
children. Abstraction is what happens when the third point wins.

--------------------------------------------------------------------------
## 2. The sameness comparison becomes three-way
--------------------------------------------------------------------------

### 2.1 The three hypotheses

Whenever two concepts A and B are compared for sameness (trigger:
Section 3), three structural hypotheses are scored on the same evidence:

  H_sep  : A and B remain fully separate concepts.        (status quo)
  H_pool : one concept explains all the evidence.         (true merge)
  H_part : one PARENT concept holds the channels the evidence shares;
           A and B become CHILDREN keeping only the channels on which
           they diverge.                                  (abstraction)

H_part is exactly the author's vision: the parent hoists the common
features, relationships, and transforms; the originals become children;
children inherit everything the parent holds and override where they
diverge. "Close matches" is condition (1) of the vision and is what the
trigger detects (Section 3); "predict the same" is condition (2) and is
enforced by the evidence basis: the comparison scores transform outcomes
alongside features and relationships, so a parent can only be born when
the pair's PREDICTIONS pool, not merely their appearance.

There are no similarity thresholds anywhere in this section. Every
boundary below is either a computed evidence ratio, the reserved novelty
mass of ruling #12 (summarized: matching always carries a reserved
hypothesis "this is a concept the ontology does not yet contain" with
probability mass p_new, estimated from experience; new structure is
acquired exactly when that hypothesis wins the comparison), or a
self-measured fluctuation scale (Section 7). [DECISION 1]

### 2.2 Evidence basis and per-channel marginals

The evidence is the union of the pair's retained instance observations
-- the same record both the identity monitors (ruling #13) and the
existing merge test score: feature presences, feature values, context
relationships, AND transform outcomes. A CHANNEL is one adjudicable
unit: a feature type's presence+value pair, a relationship type's
presence+value pair, or a transform type's outcome statistics under a
given context key. For each channel c, two closed-form conjugate
marginal likelihoods are computed under the theory's own edge laws
(Beta presence, Normal-Gamma value, updated by the verbatim tex
sculpting equations):

  ml_sep(c)  = log ML of channel c over A's records
             + log ML of channel c over B's records      (two chains)
  ml_pool(c) = log ML of channel c over the pooled records (one chain)

Both start from the same declared founding priors that matching and
acquisition already use (innate Beta(1,1) presence; the declared novelty
value prior whose one-datum posterior is the birth-table state), so the
comparison and the birth states are the same algebra -- the acquired
structure is literally the winning hypothesis's posterior.

The three total marginals:

  log ML_sep  = sum_c ml_sep(c)
  log ML_pool = sum_c ml_pool(c)
  log ML_part = sum_c [ logsumexp(ml_pool(c), ml_sep(c)) - log 2 ]
                (logsumexp(a, b) = log(e^a + e^b), the smooth maximum)

ML_part places a uniform prior (1/2, 1/2) over the two structural
placements of each channel -- shared at the parent versus overridden at
the children -- and marginalizes. This is a proper Bayesian model
average, not a free per-channel maximization; its cost is at most
log 2 = 0.693 nats per channel, a constant DERIVED from the uniform
structural prior, not tuned. (Alternative considered: score H_part with
the per-channel argmax sum_c max(ml_pool(c), ml_sep(c)); simpler, but a
maximization rather than a marginal. [DECISION 2])

### 2.3 Scores and verdict

Each hypothesis is priced by its node count, in the theory's one
structural currency: a node's existence costs one novelty purchase,
log(1/p_new), shifted by valence exactly as ruling #3/#6 prescribe
(price = log(1/p_new) - log(1 + |v|/v0), the same valence factor that
multiplies the novelty odds in matching). Relative to the two-node
status quo:

  S_sep  = log ML_sep                        (2 nodes; baseline)
  S_pool = log ML_pool + price               (1 node: credit one
                                              novelty purchase)
  S_part = log ML_part - price               (3 nodes: parent + two
                                              children; debit one)

  VERDICT = argmax { S_sep, S_pool, S_part },
  with the incumbent structure retained inside a dead zone of width eta
  around each boundary. Each pair carries THREE etas, one per pairwise
  boundary (sep/pool, sep/part, pool/part): eta = that boundary's
  self-measured running mean absolute per-encounter increment of its
  own score difference -- the same hysteresis construction the merge
  test already uses, kept per pair AND per boundary (Section 7).

  One case the incumbent rule does not reach: dead zones exist to
  protect standing structure, so they guard the boundaries that
  INVOLVE the incumbent. If BOTH challengers clear their incumbent
  boundaries by more than eta (the incumbent is third-placed) but sit
  within their own mutual eta of each other, "retain the incumbent"
  would keep a hypothesis the evidence has already rejected twice
  over. Convention: the flip happens, and the near-tie between the
  challengers resolves to the REVERSIBLE edit -- H_part over H_pool --
  because a hoist can later be completed into a merge by dissolution
  (Section 6) at ordinary evidence prices, while a merge destroys the
  two chains a later un-merge would need. [DECISION 11 covers this
  convention.]

Readings, all in computed quantities. Worked numbers below use the
spec's own founding-grain constants: one-shot predictive scale^2 =
2*sigma_f^2 (Student-t, df 2), value base measure 1/R_f with
R_f/sigma_f = 50, and an illustrative p_new = 0.05, so price =
log(1/p_new) ~ 3.0 nats at neutral valence.

- H_pool beats H_sep exactly under the existing merge rule (the
  evidence ratio falls below the structural saving of destroying one
  node). Nothing about true merge changes; it becomes one corner of a
  three-way argmax.
- H_part beats H_sep when the pooled channels' realized predictive
  advantage exceeds the cost of the parent's existence: the kind pays
  for its node with the structure it deduplicates. Each shared channel
  saves one cold start: the second child's founding datum is priced by
  the first's warm one-datum posterior instead of the flat base
  measure. Worked, at founding grain: with x2 within noise of x1 the
  saving is log[St(x2)/P0(x2)] ~ log( (0.25/sigma_f) / (0.02/sigma_f) )
  ~ +2.5 nats, minus the log 2 placement tax ~ +1.8 net per shared
  channel, growing roughly like (1/2)*log n per channel as pooled
  evidence accumulates (that rate is the standard Occam-factor gap
  between maintaining two estimation chains and one -- (1/2)*log n
  per redundant free parameter -- so it is checkable, not asserted).
  TIMING, honestly: the +1.8 figure is the ZERO-DIVERGENCE special
  case (x2 within noise of x1, as assumed above). At strict age 0 a
  pair therefore needs about two shared CLOSE-VALUED channels to
  clear a 3-nat price. And a channel whose founding values differ by
  more than the noise floor does not merely contribute less: under
  the placement marginal its logsumexp collapses toward ml_sep(c),
  and the channel COSTS up to the log 2 placement tax. So a newborn
  pair can lawfully rest at H_sep inside the dead zone, and the
  verdict flips as shared evidence accumulates rather than at first
  co-activation. Section 9.1 item 1 scopes the F14 claim accordingly.
- H_part beats H_pool when the divergent channels' evidence funds BOTH
  children relative to one pooled node: individuals survive exactly
  when they are evidenced as individuals. Worked: a channel whose two
  chains sit ~3 noise units apart loses roughly a nat per observation
  under pooling (each datum lands ~1.5 scale units from the pooled
  mean), so genuine divergence grows linearly in observations and
  clears any fixed price within a handful of them. For a CLEAN true
  duplicate (no artifactual divergence) it never grows, and H_pool
  wins as today. CAVEAT, from the measured record: "evidenced as
  individuals" means evidenced in the retained statistics, WHATEVER
  produced them. The flagship F13 case (mule pair (6,12)) is a TRUE
  duplicate: its +160..+162-nat behavioral divergence is an artifact
  of the learner's own churn-split transform statistics, while
  feature evidence votes PRO-merge at -70.6 nats. Under this
  three-way test those artifact channels land in the override set,
  and BOTH children carry them. The same wall then blocks both
  exits: H_pool cannot win, and dissolution (Section 6) cannot fire
  either. The pair rests PERMANENTLY at parent-plus-two-children.
  For that case the three-way verdict upgrades "permanently unmerged
  duplicates" to "correct kind node plus two spurious children".
  That is a better failure shape, not a fix. It does NOT answer
  F13's actual question: should matured behavioral evidence be
  discounted, bounded, or otherwise principled in sameness
  comparisons? That question goes back to the author: Section 9.2
  item 5, [DECISION 16].

ABSTRACTION FIRES exactly when H_part wins this comparison. No
clustering pass, no similarity cutoff, no schedule: the parent earns its
existence in the identical comparison-against-competing-hypotheses form
that gates every node under ruling #12, on the identical evidence
stream, at the identical boundary family. [DECISION 3]

### 2.4 Founding states, exact

When H_part wins for (A, B), the channel partition is read off the
winning hypothesis's own posterior: channel c is SHARED iff
ml_pool(c) >= ml_sep(c), else OVERRIDE. Then, journaled and invertible:

PARENT P (a new Concept; no new node species -- ruling #5: a kind is
any concept with children):

- For each SHARED feature or relationship channel c:
  - Presence: Beta counts founded by replaying the pooled
    presence/absence tally from the innate Beta(1,1):
      a_P = 1 + (# pooled observations where c present),
      b_P = 1 + (# pooled observations where c absent).
  - Value: the exact conjugate posterior of the declared novelty value
    prior under the pooled values -- equivalently, replay the VERBATIM
    tex sculpting update over the pooled observations. Closed form,
    with n pooled values x_1..x_n, xbar their mean, S = sum (x_i -
    xbar)^2, and declared prior (mu_0 improper-uniform, kappa_0 = 0,
    alpha_0 = 1/2, beta_0 = sigma_f^2):
      NG_P = ( mu = xbar,
               kappa = n,
               alpha = 1/2 + n/2,
               beta  = sigma_f^2 + S/2 ).
    CONVENTION, pinned: the definitive founding state is the
    SEQUENTIAL replay -- the verbatim tex update applied datum by
    datum in record order WITH the spec's beta floor
    (beta >= alpha * sigma_f^2 after every step; a sensor cannot
    certify precision beyond its own noise floor) enforced at each
    step, exactly as live sculpting would have applied it. The closed
    form above is the no-floor-contact special case (S large enough
    that no step floors); batch-then-floor is NOT the same operation
    as sequential floored replay when readings repeat at quantization
    grain, and where the two disagree the sequential replay wins.
    This keeps "the acquired structure is the winning hypothesis's
    posterior" exactly true under the same update law that will keep
    sculpting the edge afterward.
  - The children's edges on c are REMOVED -- moved up, exactly the
    tex's "adding them to the new parent concept and removing them
    from the common concepts". The move is a journal entry with an
    exact inverse; the tex's "edges are never removed" is honored in
    the sense that the evidence is conserved (it lives once, on P) and
    the move is invertible. [DECISION 4]
- For each SHARED transform channel: the (concept, context)-keyed
  transform is re-keyed to (P, context) with pooled outcome statistics
  (same replay); children's copies removed. This is the "predict the
  same" half of the vision made structural: the common behavior lives
  once, at the parent.
- For each OVERRIDE channel: P holds NO edge; the children's edges are
  untouched. Open-world scoring semantics make the parent's silence on
  these channels free at match time.
- Inheritance edges P -> A and P -> B: PresenceEdges at the standard
  founding state (2,1), but EXEMPT from sculpting: the tex's sculpting
  section rules that "inheritance relationships are not sculpted", so
  these links are structural -- their counts never update, and they
  are created and destroyed only by the journaled moves of this
  document. No new edge species; one exempted behavior, inherited
  from the tex.
- P is born holding NO instance records, and hoisting copies none:
  parent-level record evidence is the LAZY UNION of its children's
  stores (read-time union: queries walk the children's record stores;
  no record is ever copied) PLUS P's own KIND-LEVEL record store --
  the home of observations later committed AT P itself (4.3's
  evidence-poor or genuinely kind-level sightings). A kind-level
  sighting is evidence about the kind attributable to no child; it
  lands once, in P's store, and every record-tier comparison in this
  document (subtree unions, 7.1's P_c, Section 6 dissolution) reads
  it. Single storage; nothing is duplicated. [DECISION 21]

CHILDREN A and B after the hoist:

- Keep: their identities, instance records, tracked chains, monitor
  state, episodic references, context participations, and every edge
  on an OVERRIDE channel.
- Lose: their edges on SHARED channels (now read through P).
- Gain: the inheritance link, and with it the ability to read P's
  shared structure as their own (Section 4).

Ledger accounting at birth: creating P is a node creation and registers
once on the attendance ledger (its price was paid inside the verdict).
No child's counts change. Section 8 gives the full single-counting
discipline; Section 7 the re-accounting rules when structure moves.

--------------------------------------------------------------------------
## 3. Candidate generation: co-activation, without thresholds
--------------------------------------------------------------------------

Ruling #9 (summarized: co-activation = several concepts lighting up and
competing to explain one input during recognition -- the COMPETITION
setting -- and the tex names co-activation during matching as the
trigger for abstraction, distinct from reification's edge-strength
GATHER). The formal trigger is exactly that competition, read off
numbers matching already computes:

  A CO-ACTIVATION EVENT occurs when, on a single instance, two concepts
  BOTH individually outscore the reserved novelty hypothesis in the
  match comparison. The pair tested is (winner, runner-up) of that
  argmax, subject to the admissibility rule of 3.1. Additionally,
  immediately after any acquisition, the newborn
  and the argmax runner-up on its founding instance are tested once
  (the near-spawn case).

Properties:

- No thresholds: "both beat novelty" is a comparison against the
  ruling-#12 reserved hypothesis, which is already the acquisition
  boundary. No similarity cutoff selects candidates; the runner-up
  scores are free -- matching computed them to decide the match.
- No scans: the test is event-driven. Pairs that never co-activate are
  never compared -- correct for INDIVIDUALS (they are not "close
  matches" in the vision's sense), but a real limit for KINDS that
  share structure without ever confusing; 3.2 takes that limit
  seriously instead of claiming it away. Comparison capacity scales
  with the confusion rate.
- The activation gap between winner and runner-up is the same quantity
  ruling #9 identifies with the Rosch discontinuity; abstraction
  consumes it instead of discarding it.
- Per-pair state (cached score decomposition, hysteresis scale, fresh-
  evidence bookkeeping) is retained between events and updated
  incrementally from new records only, so repeated co-activation of a
  persistent pair costs the increment, not a full re-test.

The two vision conditions map onto the construction: "match similar to
each other" = the pair co-activates on real instances; "predict the
same" = the transform channels sit in the pooled set of the winning
partition. A pair that matches alike but predicts differently will
co-activate, but its transform channels land in the override set and,
if divergence dominates, H_part loses to H_sep -- no parent forms on
appearance alone. [DECISION 5]

### 3.1 Pair admissibility (which pairs the three-way test may see)

Co-activation proposes pairs; not every proposed pair is a lawful
input to the Section 2 comparison, because the comparison's evidence
basis assumes the two record stores are DISJOINT. Admissibility rule:

- ANCESTOR PAIRS (one node an ancestor of the other -- e.g. Dogs as
  winner with Mammals as runner-up, a ROUTINE co-activation in any
  hierarchy): EXCLUDED from the three-way test. The ancestor's
  evidence is the lazy union of its subtree, which INCLUDES the
  descendant's records, so the comparison would count that evidence
  on both sides. The child-vs-ancestor question is not sameness but
  PLACEMENT, and it already has owners: the override accumulator
  (4.4), hoist/devolve (7.1), and dissolution (Section 6).
- SIBLING PAIRS (same parent P): ADMITTED, with the comparison basis
  restricted to the pair's override channels plus their records'
  evidence on channels neither holds (shared channels live once at P,
  are identical for both, and cancel from every hypothesis). An
  H_part win founds an INTERMEDIATE parent P' as a child of P,
  holding the pooled override channels; A and B re-parent under P'.
  Anti-stacking argument: P' pays the full node price out of strictly
  finer structure than P's (only channels below P can fund it); each
  further level must do the same from a strictly smaller channel set;
  and a level whose pooled channels later hoist to P loses its
  funding and dissolves by the Section 6 parent rule. Intermediate
  levels are therefore self-limiting, not free. [DECISION 17]
- CROSS-PARENTED PAIRS (A under P1, B under P2, neither an ancestor
  of the other): the record stores are disjoint, so H_sep vs H_pool
  is well-defined (the existing merge machinery, which already
  re-keys parentage on absorption) -- but H_part would require either
  re-parenting both children under a new node or a multi-parent DAG,
  structure this document does NOT design. Convention here: such
  pairs run the two-way (sep/pool) comparison only; a would-be H_part
  win is logged as pressure for a re-parenting mechanism and surfaced
  to the author. [DECISION 18]
- ROOT-ROOT pairs: admitted as written (Section 2). ROOT-PARENT
  pairs: admitted, but the two verdict systems that could claim them
  (Section 2's three-way test and adoption) are ONE argmax -- the
  four-hypothesis verdict of 5.3, in which adoption dominates H_part.

### 3.2 Deep hierarchies: how Mammals can form, honestly

The confusion trigger extends one level up without new machinery:
parent nodes compete in the same match argmax, so two KINDS
co-activate whenever a token's evidence supports both. An
evidence-poor glimpse (a furry four-legged shape at dusk) genuinely
makes Dogs and Cats runner-up to each other; the three-way test over
their disjoint subtree unions can then found Mammals, hoisting the
channels the two kinds share. The tex's iterative abstraction (kinds
abstracting over kinds) is therefore REACHABLE through this trigger.

But it is not GUARANTEED by it: two kinds that never confuse on any
real token (every observation rich enough to separate them) never
co-activate, and no parent over them ever forms, however much
structure they share -- iterative abstraction would stall at the
first tier in such a world. Ruling #9's OTHER co-activation setting
-- GATHER, spreading activation from a shared node to collect its
sharers, the reification trigger -- is the natural complementary
candidate generator (Dogs and Cats both hold "walks", "flees",
fur-adjacent features; a gather from those shared nodes proposes the
pair), but this document does NOT design that route. And one
conflict must be on the table at ruling time: commissioning a
GATHER-side generator FOR ABSTRACTION would amend the tex's explicit
mechanism separation -- the Concept Abstraction section's sentence
"Co-activation during matching leads to abstraction and is a
different mechanism than reification. Reification uses strength of
sculpted edges as a grouping mechanism, not co-activation." An
edge-strength gather feeding abstraction crosses exactly that line,
so DECISION 19's option 2 is a tex amendment for the author to make
knowingly, not a free addition. The gap is flagged rather than
claimed away. [DECISION 19]

--------------------------------------------------------------------------
## 4. Inheritance and recognition (ruling #5 made operational)
--------------------------------------------------------------------------

### 4.1 Effective structure

A child's effective edge set for scoring is its own edges plus, for
every channel it does not itself hold, the nearest ancestor's edge on
that channel (walk the parent chain; depth is bounded, Section 7).
Transforms inherit identically: prediction looks up (child, context),
then (parent, context), and so on, before the generic fallback -- the
most specific transform the evidence supports. This is ruling #5's
structural inheritance verbatim: children inherit all structure and
override it with their own edges.

The match score factorizes exactly:

  LLR(child; g) = LLR(parent; g)
                + sum over the child's override channels c of
                  [ term_child(c; g) - term_parent(c; g) ]

where term_parent(c; g) = 0 when the parent holds no edge on c. At
founding that zero case is the only one (the parent is born holding
nothing on the override channels); after re-hoisting it need not be:
the hair example of 7.1 ends with the parent HOLDING hair and the
founder overriding with no-hair, so a parent can lawfully hold an
edge on a channel some child overrides. The SUBTRACTION FORM is the
invariant -- the child's override replaces the parent's term on that
channel -- not any claim that the parent is silent there. One parent
evaluation is shared by all siblings; each child costs only its
override terms.

### 4.2 Best-level matching EMERGES (Fido / Dogs / Mammals)

No level-preference rule is added anywhere, and in LIKELIHOOD the
existing symmetric scoring produces the vision's "most applicable
level" by itself. (The committed argmax is not likelihood alone,
though; the prior-driven exception is quantified honestly at the end
of this subsection.) Take the hierarchy Fido -> Dogs -> Mammals ->
Animals and a new, unfamiliar dog as the input:

- Fido scores LLR(Dogs) plus his override terms. His overrides are
  exactly what makes Fido Fido -- his particular coat value, size,
  known relationships. The new dog's observed values sit in the tails
  of those override posteriors, so each override term is NEGATIVE
  (bounded, never a veto -- the standard present-but-wrong-value
  penalty). Fido scores BELOW Dogs.
- Mammals holds only the structure shared across all its children --
  fewer, broader channels. Dogs = Mammals plus the dog-level shared
  channels (fur, gait transforms, bark, dog-typical relationship
  patterns), each of which the input CONFIRMS. Dogs scores ABOVE
  Mammals by exactly those confirmed dog-specific gains.
- Therefore the argmax lands at Dogs: the most specific node the
  evidence supports, with the discontinuity to Fido below and to
  Mammals above emerging from the same per-edge terms that score
  everything else. A familiar dog -- Fido himself -- flips the override
  terms positive and wins at Fido: an individual is simply a maximally
  specific child.

The honest condition on this claim -- a hole, not a nicety. The
argument above is exact in LIKELIHOOD, but the committed argmax
(spec 3.1) also carries the tempered attendance prior
log[(1 - p_new) * (a~_C + 1) / Z]. Between two concept candidates
the p_new and Z factors cancel, so the prior gap is
log[(a~_A + 1) / (a~_B + 1)], bounded by Delta_max =
log((n_max + 1)/2) ~ 3.9 nats at rho_ret = 0.99 (n_max =
1/(1 - rho_ret) = 100). And 7.3 item 4 rules that a hoist moves NO
attendance, so a newborn parent sits at a~ ~ 1 against mature
children near n_max. Worked counterexample at those constants: Dogs
is founded over Fido and Rex, each at a~ = 100 (Dogs at a~ = 1;
prior gap log(101/2) = 3.92 nats). An unfamiliar dog whose
observations land ~1.5 nats into the tails of two of Fido's
override posteriors loses only ~3.0 nats of likelihood at Fido, so
the argmax lands AT FIDO -- an outright win, not a tie, so 5.2's
ties-never-write rule does not engage. Through 4.3 the new dog's
evidence then sculpts Fido's overrides and lands in Fido's records,
contaminating one individual's store and W_over with another
individual's data -- exactly the family of corruption 5.1/5.2
exclude at the newborn tier -- with only a bifurcation-grade
monitor as corrective. Worse, the misrouting is self-sustaining:
each misrouted commit feeds FIDO's attendance, never Dogs', so the
prior gap never closes from below (a bootstrap trap). The emergence
claim therefore holds unconditionally only when the input's
override deficits at every mature child exceed Delta_max; beneath
that scale, level preference is decided by attendance, not
evidence. Candidate remedies, none adopted here: (i) accept the
conditioned claim as stated; (ii) an attendance APPORTIONMENT at
hoist -- found the parent's a~ by a CONSERVED transfer of part of
its children's, each historical attendance event counted exactly
once, on exactly one node (never a sum with the children keeping
theirs, which counts every event twice; and note even an
episode-honest UNION must count an episode in which two siblings
both attended as ONE parent event, not two), amending 7.3 item 4;
(iii) scope the attendance prior to
arbitration ACROSS subtrees only -- once the argmax descends into
one parent's family, parent and children compete on likelihood plus
override terms alone. 5.2's encounter-grain arbitration inherits
the same choice (it is stated there in likelihood and override
terms; whether attendance priors enter it is part of the same
ruling). [DECISION 22]

### 4.3 Where updates land

On a committed match to node X, each observed channel sculpts the MOST
SPECIFIC EXISTING edge for X on that channel:

- X holds an override edge on c -> sculpt the override (verbatim tex
  update). Ancestors untouched.
- c is inherited from ancestor P -> sculpt P's edge, once. The update
  is thereby shared with every descendant -- that is what structural
  inheritance is FOR (the vision: a new dog's ordinary dogness sculpts
  Dogs). Simultaneously the divergence accumulator below advances.
- A match committed at a parent itself (evidence-poor view, or a
  genuinely kind-level sighting) sculpts only parent edges and
  contaminates NO child's store; the observation itself lands once,
  in the parent's KIND-LEVEL record store (2.4), so kind-level
  sightings stay visible to every record-tier comparison.

### 4.4 The override divergence test (a comparison, not a threshold)

Ruling #5: "a child earns its own overriding edge only when its
observations diverge from the inherited distribution." Formalized as a
running predictive comparison. For child i and inherited channel c,
each committed observation x of i on c updates

  W_over(i, c) += log pred_local(x) - log pred_inherited(x)

where pred_inherited is the ancestor edge's posterior predictive
(Student-t from its Beta/NG state) and pred_local is the PREQUENTIAL
predictive of the child's OWN observations of c (prequential =
predictive-sequential: each datum scored by the posterior over the
data before it, the chain rule over the record -- a virtual edge
grown datum by datum, the same shadow construction the identity
monitors use). W_over is precisely "how much better would a
child-specific edge have predicted this child than the inherited one
did", accumulated on real data.

The null needs one honest refinement. pred_inherited is a LIVE
posterior, and 4.3 routes the tested child's own inherited-channel
observations into it -- so the null has already partly absorbed
exactly the data being tested against it, biasing override birth
LATE (severely so for small sibling sets, where the child's own mass
dominates the ancestor edge). The spec's identity monitors FREEZE
their null for this reason. Convention adopted here: LEAVE-ONE-OUT --
pred_inherited is the ancestor edge's posterior with the tested
child's own journaled contributions removed (exactly computable: the
journal stores every update with its pre-state, so the subtraction is
a replay -- one that must INTERLEAVE the ancestor edge's decay events
with the surviving updates in journal order, decay being part of the
edge's update law, or the corrected null is not the exactly-computed
counterfactual posterior it claims to be; the per-child correction is
incremental state of the same species the monitors already keep).
This keeps the null live to
the SIBLINGS' evidence -- which is what the child should be tested
against -- while removing the self-contamination. Alternatives the
author may prefer: freeze the null at test start (the monitors'
convention; simpler, but stale for fast-moving kinds), or accept the
bias and state it (cheapest, but wrong in exactly the New Dog
direction the vision cares about). [DECISION 6 covers this choice]

  OVERRIDE BORN  iff W_over(i, c) >  +eta_c
  OVERRIDE RETIRES (re-inherits) iff, after birth, the continuing
                 comparison falls below -eta_c

with eta_c the channel's self-measured fluctuation scale (Section 7)
and the fresh-evidence rule applied to reversals. The override's
founding state is the sequential floored replay of the declared prior
over the child's own retained values on c -- the same pinned replay
convention as Section 2.4. Edges are cheap structure in the acquisition
ladder (bounded influence, self-correcting), so no novelty purchase is
charged; the dead zone alone prevents churn. [DECISION 6]

This same stream also drives EVICTION (5.3), through a signed
aggregate defined here. The child's MEMBERSHIP ADVANTAGE is the
NEGATION of the divergence stream:

  M_i += log pred_inherited(x) - log pred_local(x)    ( = -(W_over
                                                        increment) )

accumulated over the channels child i reads through its ancestors --
"how much reading the inherited structure has EARNED this child over
standing alone", positive when inheritance predicts the child well.
Two accounting rules close the obvious escape hatch. (a) When an
override is born on channel c, the channel stops accruing to M_i
(its updates now land on the override), but the deficit it accrued
up to birth STAYS in M_i: an override birth is retained eviction
pressure, not an exit from the aggregate. If the override later
retires, the channel resumes accruing. (b) M_i is a running
accumulator over the journaled stream, never a recomputation over
the currently-inherited channel set -- so a misfit converting its
divergent channels to overrides one by one cannot pull the aggregate
back toward zero. Eviction fires when M_i falls below its
self-measured band (5.3). Dissolution is deliberately NOT a consumer
of M_i: Section 6's statistic D_i is defined over the child's
RECORDS and never reads override edge state or this aggregate; the
only coupling is that an override retirement under this subsection's
test is one of the events that TRIGGERS a D_i evaluation
(Section 6).

### 4.5 Monitor attribution under inheritance

With inheritance in place, one failed prediction can mean two
different things, and the failure must feed the right accumulator.
Attribution rule: disconfirmation of an INHERITED prediction (the
child was scored by an ancestor's edge or transform on a channel it
does not override) feeds the override accumulator W_over(i, c) of 4.4
-- it is evidence about PLACEMENT (this child may need its own edge),
not about identity. Disconfirmation of an OVERRIDE (the child's own
edge or transform made the failed prediction) feeds the ruling-#13
identity monitor exactly as today -- the structure that failed is the
child's own, so the question raised is WHO THIS IS, not where the
channel should live. One failure feeds exactly one accumulator (the
Section 8 single-counting rule applied at the monitor tier).
Eviction (5.3) then consumes the membership advantage M_i built from
this stream (4.4); dissolution runs its own record-tier statistic
D_i, with override retirement as one of its trigger events
(Section 6); and bifurcation stays driven by the identity monitors:
inherited-channel surprise can no longer masquerade as identity
evidence and split an individual that merely needed an override.
[DECISION 14]

--------------------------------------------------------------------------
## 5. Acquisition prefers new children (the reserved hypothesis splits)
--------------------------------------------------------------------------

### 5.1 The reserved ladder, and an honest degeneracy at token grain

Under ruling #12 matching always carries the reserved novelty
hypothesis. With a hierarchy present, the reserved side becomes a
short ladder: for each parent P that survives candidate generation,
one extra reserved interpretation enters the same argmax alongside the
flat one.

  NEW CHILD OF P:
    w(g, fresh child of P) = log p_new_P + LLR(P; g) + log(1 + |v|/v0)

  NEW ROOT CONCEPT (unchanged):
    w(g, nu) = log p_new + log(1 + |v|/v0)

Readings:

- LLR(P; g) is the fresh-child hypothesis's likelihood: on channels P
  holds, the token is priced by P's posterior predictive (a new dog
  really does look like Dogs' pooled structure); on channels P lacks,
  terms cancel against the base measure exactly as in the flat novelty
  construction. The flat hypothesis's likelihood is identically zero
  by the same symmetric construction; only priors and inherited
  structure separate the two.
- p_new_P is the reserved novelty mass LOCALIZED under P: a per-parent
  attendance sub-ledger of the same species the theory already uses
  for per-context localization, falling back to the enclosing scope
  when young. A kind that keeps producing new individuals (a world
  that resamples pebbles, or a park full of unfamiliar dogs) keeps its
  local novelty rate high -- new children stay cheap exactly where new
  children keep arriving. [DECISION 7]
- "Fresh child of Dogs" beats "new root" exactly when the inherited
  structure genuinely explains the token (LLR(P; g) + log p_new_P >
  log p_new). Transfer is the payoff of winning that comparison; it is
  realized at encounter grain (5.2).
- In the smallest-structure-first acquisition ladder the fresh-child
  rung sits between transform and full concept: edge < transform <
  fresh-child < concept < context. A node with no materialized edges
  is strictly smaller structure than a full founding edge set.
  [DECISION 8]

And one DEGENERACY, stated rather than hidden. A newborn child holds
nothing but its inheritance link, so "fresh child of P" is
LIKELIHOOD-IDENTICAL to "match P itself" at token grain -- both score
LLR(P; g) -- and the argmax between them is decided by PRIORS ALONE:

  fresh child of P :  log p_new_P + log(1 + |v|/v0)
  match P itself   :  log[ (1 - p_new) * (a~_P + 1) / Z ]
                      (the spec's tempered match prior)

For any parent with attendance the match prior generically dominates
(the reserved mass is a small share; a live kind's tempered attendance
prior is not), so read as a per-token rule the fresh-child rung would
essentially NEVER FIRE: every new dog would commit AT Dogs, and --
worse, through 4.3 -- its divergent observations would sculpt Dogs'
SHARED edges, inverting the vision's "that evidence associates with
New Dog, not generic Dogs". The same degeneracy recurs among newborns:
two zero-override siblings tie with P and with each other in the match
argmax, commit routing among them becomes arbitrary, and arbitrary
routing contaminates records and W_over -- the F14 duplicate pathology
reborn one tier down. The ladder is therefore NOT a per-token
decision; 5.2 is the arbitration that makes it well-posed.

### 5.2 The arbitration: kinds win glimpses, children are born from
### records

The arbitration uses machinery the spec already has -- tracks,
per-encounter journaling with episode-close commit, and the
prequential shadow of 4.4. [DECISION 20]

1. TOKEN GRAIN COMMITS TO THE KIND. A token that P explains and no
   child's overrides distinguish commits AT P. That is correct, not a
   failure: on one glimpse, "a dog" is everything the evidence
   supports. Crucially, the commit's observations land first in the
   track's ENCOUNTER JOURNAL -- the spec already journals all
   sculpting during an encounter and commits at episode close under
   the final interpretation -- so nothing is irrevocably written into
   P's edges mid-encounter.
2. ENCOUNTER GRAIN BIRTHS THE CHILD. The tracked instance accumulates
   a record, and a prequential shadow (4.4's construction) grows over
   it. The fresh-child hypothesis's REAL likelihood is this shadow:
   it ties with LLR(P; .) at datum 1 -- the per-token formula of 5.1
   is its degenerate first step -- and gains exactly where the
   individual diverges from the kind. At episode close (what CLOSES
   an episode is exactly the F6/F10 encounter-boundary question; this
   arbitration inherits whatever the author rules there -- 9.2
   item 2) the final
   arbitration compares, over the whole record: (i) each existing
   child of P, by its override terms plus track continuity; (ii) P
   itself; (iii) fresh child of P, scored log p_new_P +
   shadow(record) + log(1 + |v|/v0). (This comparison is stated in
   likelihood and override terms; whether the tempered attendance
   prior ALSO enters it is not decided here -- it is the same hole
   quantified at the end of 4.2, part of [DECISION 22], and if
   priors do enter, 4.2's mature-child counterexample applies at
   encounter grain unchanged.) The journal commits under the
   winner: if the fresh child wins, its divergent observations become
   the child's founding record -- with overrides founded immediately
   by replay wherever the record already clears the 4.4 band -- and
   NEVER sculpt P's shared edges; its convergent observations sculpt
   P once, as 4.3 prescribes. The vision's "a new dog becomes New Dog
   under Dogs" thus happens at encounter close, on record evidence --
   which is also when a dog-shaped blur SHOULD remain just "a dog".
3. TIES NEVER WRITE INTO A CHILD. A token or track that no child's
   overrides separate from its siblings commits at P, full stop --
   never to an arbitrary child. A child's record accrues only through
   (a) track continuity or (b) a positive override-term margin.
   Tie-breaking therefore cannot contaminate records or W_over; the
   cost is stated honestly (a genuinely present but indistinguishable
   individual contributes to the kind until it earns
   distinguishability), and it is the same convention 4.3 already
   states for evidence-poor kind-level commits.

### 5.3 Adoption, eviction, and the root-parent argmax

A related, cheaper verdict: ADOPTION. When a co-activation event pairs
an existing root individual I with a parent P, there are FOUR live
structural hypotheses, and they are scored in ONE argmax -- not two
overlapping verdict systems. Priced by node count exactly as in 2.3:

  S_sep   = log ML_sep              (I stays a root; status quo)
  S_pool  = log ML_pool + price     (I folds entirely into P)
  S_adopt = log ML_part             (I becomes P's child, overriding
                                     where it diverges: node count
                                     unchanged, NO price)
  S_part  = log ML_part - price     (a NEW parent founded over I
                                     and P)

  VERDICT = argmax, with per-boundary dead zones as in 2.3.

The marginals of adoption and H_part COINCIDE: both pool the same
channels (I's evidence against P's subtree union) and two-chain the
same divergent ones; they differ only in which node ends up holding
the override structure, which the record algebra cannot distinguish.
So S_adopt = S_part + price > S_part whenever the node price is
positive -- the dominance fails only at extreme valence, |v|/v0 >=
1/p_new - 1, where the valence-shifted price goes non-positive and
node creation becomes free (an edge inherited from the priced
merge-boundary construction, not new here): for root-parent pairs
ADOPTION DOMINATES H_part, the four-way argmax collapses to
{sep, pool, adopt}, and no separate rule for when adoption outranks a
new parent is needed -- the node price answers it. Adoption's boundary
therefore carries no novelty price, only the dead zone: adopt iff the
pooling advantage of I's shared channels exceeds +eta while I's
divergence keeps funding its own node under the ordinary
separate-vs-pooled rule. This is how a young hierarchy sweeps up the
existing population of individuals without any clustering pass: one
adoption test per co-activation, on the pair's own encounter
schedule. [DECISION 9]

EVICTION, adoption's reversal pair (7.2), invoked by 4.4 and defined
here. Boundary: a child i (adopted or born) whose MEMBERSHIP
ADVANTAGE M_i -- 4.4's aggregate: the NEGATION of the W_over
divergence stream over the child's inherited channels, with
override-birth deficits retained -- falls below -eta_evict, that
aggregate's own self-measured fluctuation scale, is UN-ADOPTED.
Sign check, because an earlier version of this draft inverted this
boundary and that version is WITHDRAWN. The withdrawn version
summed W_over itself and evicted below -eta_evict. But the W_over
sum goes NEGATIVE exactly when the inherited structure predicts the
child WELL, so it evicted the ideal members. Meanwhile a genuine
misfit's positive-drifting channels convert to overrides at +eta_c,
leave the inherited set, and pull the sum back toward zero -- so
eviction could never reach a misfit at all. Under the corrected
definition an ideal member has M_i >= 0 and is never evicted (its
terminal, if it also never diverges, is dissolution, Section 6),
while a misfit's M_i drifts negative and its override births retain
their accrued deficits, so converting divergent channels cannot
rescue it from the boundary. Operation, by journal
inversion: the inheritance link is removed; each channel i was
reading through P is refounded as i's own edge by the pinned
sequential replay of 2.4 over i's own records where those records
carry mass (elsewhere i simply stops holding the channel); i's
records, overrides, monitors, and episodic references travel with it
untouched. Destination: ROOT, always -- never a direct transfer to
another parent; a transfer is an eviction followed by an ordinary
adoption won at the new parent on a later co-activation. Node count
is unchanged, so like adoption the boundary carries no novelty price
-- only the dead zone and the fresh-evidence rule (decided only on
evidence accrued after the adoption or birth it reverses).

WHEN IT RUNS: eviction is event-driven, parallel to dissolution's
schedule (Section 6) -- no scan, no timer. M_i is (re)evaluated when
(a) an episode closes whose committed observations advanced M_i (the
aggregate moves only at such commits), and (b) an override is born
under 4.4 (the event that freezes a deficit into the aggregate).
Per-pair incremental state is kept between events exactly as in
Section 3; the FIRST evaluation obeys the fresh-evidence rule above.
PRECEDENCE, for the one reachable state where both reversals are
licensed at once: a child holding NO overrides has D_i = 0 <
price - eta identically (Section 6), so a diffuse misfit --
per-channel divergence inside each eta_c band, aggregate M_i below
-eta_evict -- can find dissolution and eviction licensed at the same
moment, with opposite outcomes (fold into the kind vs refound at
root). EVICTION TAKES PRECEDENCE: a child leaving because the
inherited structure predicts it badly must not be foldable into that
structure in the same breath, so the dissolution comparison is not
consulted while M_i sits below its band. The choice is
churn-minimizing rather than load-bearing: both routes are
fresh-evidence-ruled reversal pairs, so a wrong pick self-corrects
downstream (re-adoption or re-split) on evidence accrued after it.
[DECISION 9 covers adoption and eviction as one reversal pair,
including this schedule and precedence.]

--------------------------------------------------------------------------
## 6. Child dissolution completes true merge
--------------------------------------------------------------------------

A child whose overrides are indistinguishable from its parent is
redundant structure: the vision's hierarchy should not keep a "New
Dog" node alive if nothing about it ever diverged from Dogs. This is
the PLACEMENT comparison that owns the child-vs-ancestor question 3.1
excludes from the sameness test, and it is built to avoid exactly the
double count that forced the exclusion: the child's records are
compared against its SIBLINGS' evidence read through P (disjoint
stores; P's own kind-level record store, 2.4, counts on the sibling
side), never against a parent union that contains the child itself.
The comparison (the same channel algebra restricted to the pair
(child, parent), where "pooled" now means "the child folds into the
parent's shared structure"):

  DISSOLVE child i into parent P iff
    D_i  <  price - eta,
  where D_i = sum over i's override channels c of
              [ ml_sep(c; i vs siblings-through-P) - ml_pool(c) ]
        (the child's realized divergence evidence -- identical algebra
         to Section 2.2, over the child's records against the pooled
         inherited posteriors)
  and price = log(1/p_new) - log(1 + |v|/v0), the value of the node
  destroyed, credit side.

One definition the pair case does not supply: a CHILD-UNIQUE override
channel (i holds it, no sibling's records touch it, and P holds no
edge on it). There "siblings-through-P" provides no comparison chain,
so on such channels ml_pool(c) is DEFINED as the marginal of i's
records under the channel's background law (base measure and
background presence rate -- the price those observations would fetch
if i's structure did not exist) and ml_sep(c) as the marginal under
i's own chain: a unique channel's contribution to D_i is exactly what
the override structure earns over background.

WHEN IT RUNS: dissolution is event-driven, like every comparison in
this document -- no scan, no schedule. The comparison for child i
(re)evaluates when (a) an ancestor pair involving i co-activates --
the routine Fido-vs-Dogs runner-up event that 3.1 EXCLUDES from the
sameness test routes HERE, so the excluded traffic has an owner and a
time -- and (b) one of i's overrides retires under 4.4 (the event
that moves a child toward redundancy). Per-pair incremental state is
kept between events exactly as in Section 3. The FIRST evaluation is
governed by the fresh-evidence rule of 7.2: dissolution reverses the
birth (or adoption) that created the child's placement, so it may be
decided only on evidence accrued after that action. And when an
evaluation finds eviction (5.3) simultaneously licensed on the same
child -- reachable at zero overrides, where D_i is identically below
the boundary -- eviction takes precedence and the dissolution
verdict is not consulted (5.3's precedence rule).

In words: destroy the child exactly when its accumulated evidence of
being distinct fails to fund its own existence, with the same
hysteresis and fresh-evidence discipline as every other reversal. On
dissolution the child's records fold into the parent's lazy union, its
overrides replay into the parent's channels where they carried any
mass, its identity becomes an alias (episodic references survive), and
the ledger decrements one node -- the same re-accounting as true merge.

This CLOSES the loop that the two-verdict system left open, in two
certified steps: HOIST (shared structure pools at a parent) followed by
DISSOLVE (a child that never diverged evaporates) IS a true merge --
but each step is separately evidence-priced, so a pair that is
genuinely one thing merges (via either route), a pair that is two
individuals of one kind rests at parent-plus-children, and a pair that
is unrelated stays separate. Two newborn species must be kept
distinct at this boundary:

- A FRESH-CHILD newborn (5.2) is born from its encounter record and
  holds whatever overrides that record already funded. If nothing
  about it ever diverges, it dissolves into the parent that holds the
  shared structure -- the right outcome, and nothing certified is
  lost.
- A BIFURCATION newborn is NOT empty: the spec's birth table births
  it as the materialized SHADOW of the entity's record, behavior
  included, with overrides on precisely the channels where the shadow
  out-predicted the frozen null. (An earlier version of this draft
  claimed "a newborn child holds no overrides"; that is false for
  this species and is withdrawn.) And one pin this draft ADDS,
  because overrides alone protect nothing here: D_i is defined over
  the child's RECORDS -- override edge states never enter the
  algebra -- so a bifurcation child whose record store were empty at
  its first evaluation would give D_i = 0 < price - eta and dissolve
  on the spot, the measured reabsorption-at-zero reborn one
  mechanism over. PIN: the observations the shadow replayed -- the
  tracked entity's retained record -- FOLD INTO the newborn's record
  store in the same atomic birth transaction, exactly as 5.2 folds a
  fresh child's founding record at birth (never deferred to a later
  chain end). D_i's first evaluation then replays that record
  against the siblings-through-P chains -- precisely the divergence
  evidence the split certified -- so the comparison cannot cancel
  over emptiness, and the measured zero cases (Section 9, item 2)
  cannot recur. Honesty about the remainder: if the record's
  divergence evidence later washes out or ages away, dissolution
  FOLDS it into the parent -- it does not house it as anything
  separately protected. Whether a monitor-certified newborn should carry its
  firing evidence into this comparison as explicit protection is
  exactly F11's still-open certificate question, which this design
  inherits rather than answers.

A parent left with fewer than two children dissolves symmetrically
(its structure devolves to the last child by journal inversion).
[DECISION 10]

--------------------------------------------------------------------------
## 7. Re-hoisting dynamics, hysteresis, and the re-accounting discipline
--------------------------------------------------------------------------

### 7.1 The hair example

The vision's closing requirement: the first dog lacked hair; subsequent
dogs have it; "hair" eventually hoists to the parent and the original
child overrides with "no hair". Mechanism: channel placement is never
final. For each channel held anywhere in a sibling set, the per-channel
statistic of Section 2.2 keeps accumulating over the FULL sibling set
(not just the founding pair):

  P_c = ml_pool(c over all children's records + P's kind-level store)
      - ml_sep(c held child-by-child as today; P's kind-level
               records, 2.4, form their own chain on this side)

  HOIST c UP   iff P_c > +eta_c   (pooling now wins: the parent gains
                                   the pooled posterior; children's
                                   copies retire; overrides found BY
                                   REPLAY, spelled out below)
  DEVOLVE c    iff P_c < -eta_c   (pooling has stopped winning: the
                                   parent's edge pushes down to the
                                   children that actually carry it)
  else KEEP current placement     (dead zone)

Override founding at hoist, in steps (this feeds DECISION 6).
W_over(i, c) cannot pre-exist the hoist: 4.4 defines it only for
INHERITED channels, and c was not inherited before this moment. So
at hoist time each child's retained records on c are replayed
prequentially against the new pooled posterior (leave-one-out, per
4.4). Any child whose replay clears +eta_c -- the hairless founder
-- founds its override immediately, by the same pinned replay
convention as 2.4.

Channels held by only SOME children -- exactly the hair
configuration -- need one statement the pair case left implicit: the
child-by-child side prices a NON-HOLDER through the Beta presence
law. A non-holder's records on c are ABSENCE observations, scored on
that child's own presence chain from the innate Beta(1,1) (nearly
free: absences under a chain that has only ever seen absences are
near-certain); under pooling the SAME absences score against the
pooled presence posterior the holders have driven up, and cost. The
hairless founder therefore holds the hoist back in exact proportion
to its absence evidence, until the holders' pooled savings outweigh
it -- and the same absences that resisted the flip immediately fund
the founder's no-hair override when it comes.

As dogs 2..n arrive with hair, ml_pool(hair) grows against the
child-by-child accounting (each hairy child paying its own cold start)
until P_c clears the band; hair hoists; the founder's no-hair record
makes its override immediate. No count of dogs, no fraction, no
threshold: the flip happens when the evidence says pooling pays.

### 7.2 Hysteresis, derived

All eta values in this document are one construction, taken from the
existing merge dead zone: eta = the running mean absolute
per-encounter increment of the statistic it guards, measured on that
pair/channel's own history -- and kept PER GUARDED BOUNDARY, never
shared: the three-way verdict of 2.3 carries three etas per pair (one
per pairwise score difference), each channel-placement statistic its
own, each override accumulator its own. A decision flips only when
the statistic clears the boundary by more than one typical
fluctuation of itself.
Additionally, every reversal pair (hoist/devolve, override
birth/retire, adopt/evict, dissolve/re-split) is subject to the
FRESH-EVIDENCE RULE: a reversal may be decided only on evidence accrued
after the earlier action, enforced through each structure's
action-provenance tag (created-by, counterpart, time). Would-be
oscillations therefore consume new encounters whose expected drift has
a fixed sign, and terminate almost surely. No NEW tuned constants: the
one-fluctuation width multiplier (1x the running increment) is itself
an inherited spec convention -- declared, not derived -- and this
document adds nothing to the constants ledger beyond what it inherits.
[DECISION 11]

### 7.3 The re-accounting discipline (the cautionary lesson)

The experiment's implementation history is the evidence for why this
section exists: across nine audited rounds, SIX separate bookkeeping
defects arose specifically at moments when structure moved or was
created, each silently corrupting downstream decisions -- an alias
table applied at the wrong tier (phantom commits); merges and
bifurcations that never re-keyed context membership ladders, pooled
relations, or keyed transforms (stale keys eroding old structure); a
rollback journal that was silently inert; double-counting of births on
the attendance ledger (inflating the reserved novelty mass in
proportion to the birth rate); hysteresis state shared globally
instead of per-pair (disabling the merge backstop entirely); and decay
applied to one conjugate family but not the other. None of these were
design flaws; all were re-accounting omissions, and several ran
undetected for many rounds. Structure movement is where this
architecture is fragile, and abstraction moves more structure than any
mechanism yet.

Therefore: every hoist, devolve, adoption, eviction, dissolution, and
override birth/retirement MUST atomically re-account all of the following, and
the design treats this list as part of the mechanism, not an
implementation detail:

1. RETRIEVAL INDEX: shared channels post once, at the parent; the
   children's postings on moved channels are withdrawn in the same
   transaction.
2. TRANSFORM KEYS: (concept, context) keys re-key to the node that now
   holds the transform; no stale key may keep accumulating evidence.
3. CONTEXT REFERENCES: relationship nodes and context aggregations
   that name a moved or dissolved node follow the alias, at the
   correct tier.
4. ATTENDANCE LEDGER: one increment per node creation, one decrement
   per dissolution, exactly once, from exactly one call site; a hoist
   moves no attendance (children's histories stay theirs -- NOTE:
   this choice is what leaves a newborn parent at a~ ~ 1 against
   mature children in 4.2's attendance-gap hole; remedy (ii) of
   DECISION 22 would amend this item to APPORTION attendance at
   hoist -- a conserved transfer, each event counted once on one
   node, per the pinned sketch in 4.2, never a duplicating sum);
   localized sub-ledgers fold into their enclosing scope on
   dissolution.
5. JOURNAL: every move carries its exact inverse and the inverse is
   exercised (rollback must be provably live, not assumed).
6. MONITOR NULLS: an instance monitor whose frozen null references
   moved edges re-points to the effective structure; otherwise it
   silently scores against structure that no longer exists.
7. DECAY CLOCKS: a pooled edge carries pooled effective evidence and
   decays once, on the parent; the children's retired copies must not
   continue to decay or to count.
8. HYSTERESIS AND PROVENANCE STATE: per-pair and per-channel, never
   shared; carried across aliasing and transitive moves.

An invariant probe (flat recomputation vs incremental state) should be
considered part of the mechanism's definition for any implementation.
[DECISION 13]

--------------------------------------------------------------------------
## 8. Evidence bookkeeping under inheritance: single-counting
--------------------------------------------------------------------------

The rule that makes the hierarchy's accounting exact: EVERY OBSERVATION
LANDS EXACTLY ONCE, on the most specific existing edge for its channel
(Section 4.3). Consequences:

- SHARED EDGES LIVE ONCE, ON THE PARENT. A match committed to any
  descendant sculpts the parent's shared edge directly -- one Beta
  tally, one NG update, one journal entry. There is no child copy to
  double-count, and the parent's statistics are live because every
  descendant's experience feeds them (this is why the parent's
  criteriality is meaningful: it is the kind-level presence rate over
  the whole subtree's matches).
- CRITERIALITY COUNTS: a shared edge's a/b counts aggregate the
  subtree's presence/absence history. A child's override edge counts
  only that child's history. Neither is ever incremented twice for one
  observation, and the divergence accumulator W_over is a derived
  comparison over the same single-counted stream, not a second count.
- BASE RATES: background feature rates are sculpted once per
  extraction event, exactly as today; the hierarchy adds no second
  path to them.
- DECAY CLOCKS: effective evidence (kappa) and presence counts decay
  toward the plasticity floor exactly as the tex's forgetting section
  prescribes, applied once per edge -- parent edges on the parent,
  overrides on the child. A child's override can decay while its
  siblings keep the parent fresh; that is correct (the child-specific
  fact fades; the kind-level fact is maintained by the kind's traffic).
  What clock absence is priced against remains an OPEN item this
  design does not decide (Section 9, not-fixed item 4).
- RECORDS: the exactly-once rule holds at the record tier too.
  Instance records live once, on the child that owns the instance;
  kind-level sightings (matches committed at a parent itself, 4.3)
  live once, in that parent's kind-level store (2.4). Parent-level
  comparisons read the lazy union of both. No record is copied by
  hoist, adoption, or override birth; a bifurcation newborn's
  founding record folds at birth (Section 6, once, from the entity's
  track); only dissolution folds records afterward (once, with the
  ledger decrement).
- The birth of a parent registers once on the ledger, from one call
  site, in one atomic operation with its founding edge moves -- the
  double-accounting lesson of Section 7.3 item 4 baked into the
  definition.

--------------------------------------------------------------------------
## 9. What this design fixes, and what it does not
--------------------------------------------------------------------------

Each item names the measured finding it addresses, summarized so no
external lookup is needed. Findings are from the gym experiment's
final report (its follow-up items are cited as F-numbers, the
author-facing list).

### 9.1 Fixed (addressed by this design)

1. SAME-KIND DUPLICATE ACCUMULATION / KIND RECOVERY (final report
   items F13, F14; the campaign's headline structural failure). On the
   fully spec-compliant build, kind-level recovery failed on ALL four
   seeds of the persistent-individual world (agreement with true kinds
   collapsing to 0.19-0.36 while a trivial appearance clusterer held
   ~0.56-0.59), driven by a measured MERGE DEFICIT: the two-verdict
   sameness test refuses to pool same-kind duplicates -- young pairs
   on genuine feature differences at founding grain (the bulk share,
   F14), old pairs on matured behavioral statistics that grow
   monotonically anti-pooling with age (F13; measured walls of +44 to
   +162 nats that feature evidence could never outvote). What this
   design fixes is the F14 REFUSAL SHARE -- the measured bulk of the
   deficit: young same-kind pairs whose feature evidence genuinely
   two-chains at founding grain stop being a dead end, because the
   channels that refused pooling land in the override set while the
   channels that wanted pooling fund a parent -- kind-level structure
   forms from evidence the two-verdict system discarded, on the
   honest timing of 2.3 (the verdict flips as shared evidence
   accumulates, not necessarily at first co-activation). TWO EXPLICIT
   NON-CLAIMS. (a) F14's MATCHING-side channel is untouched: the s3
   collapse initiates from a commit flip (t468, token 0 committed to
   concept 4 through the licensed commit-gating channel), which no
   change of merge verdict reaches; that share of F14 stays open.
   (b) F13 is NOT fixed: its flagship wall is self-inflicted
   transform-churn statistics on a TRUE duplicate with PRO-merge
   features, and under the three-way test that artifact parks the
   pair permanently at parent-plus-two-spurious-children (2.3) -- a
   changed failure shape, not a cure. F13's real question (discount,
   bound, or admit matured behavioral evidence?) moves to 9.2 item 5
   and [DECISION 16].
2. HOMELESS BIFURCATION CHILDREN (F11). Measured: 9 of 12 bifurcation
   children were re-absorbed by the merge test -- two at a comparison
   value of exactly zero, because a newborn holds no folded records
   and the separate-vs-pooled comparison over an empty record set
   cancels -- so one mechanism certified a split that another
   immediately erased. In this design a bifurcation child is born AS A
   SIBLING under a parent that holds the structure the split certified
   as common (the split's certificate is precisely evidence that
   partial pooling beats full pooling), and it is born NON-EMPTY: the
   materialized shadow of its record, behavior included, with
   overrides on the channels where the shadow beat the frozen null
   (the spec's birth table), and -- pinned in Section 6 -- with the
   record the shadow replayed FOLDED INTO its record store in the
   same birth transaction. The measured zero-evidence cancellation
   therefore cannot recur: the dissolution statistic D_i reads the
   child's RECORDS, and those records carry the split's divergence
   evidence from the first evaluation onward. What remains open is F11's
   certificate question itself: whether firing evidence should
   ADDITIONALLY protect a certified newborn whose overrides later
   decay (Section 6 folds them back into the parent if so); that
   answer is the author's. This design does answer the open note in
   the rulings file that bifurcated variants currently carry no
   parent link. [DECISION 12]
3. THE RULING-#13 POOLED PREMISE (F5). Measured: certification of the
   instance-monitor -> bifurcation path was structurally unreachable
   because its premise -- a pooled, kind-level concept whose instances
   could behaviorally diverge -- never forms: same-kind first
   encounters individuate immediately and nothing ever pools them. The
   parent node IS the pooled premise: kind-level transforms live on
   the parent, instances match at the kind level or as its children,
   and an instance whose behavior diverges from the inherited
   transform accumulates exactly the divergence evidence ruling #13's
   monitors need. The certification scenario becomes constructible.
4. CROSS-CONCEPT TRANSFORM DUPLICATION (part of F7; cost face of the
   consolidation family). Measured: transform mass grew without bound
   (~39,000 transforms on ~a dozen concepts in one run; throughput
   decaying 27.8 -> 3.4 ticks/s; wall cost correlating 0.85-0.90 with
   cumulative unconsolidated structure). The share of that mass caused
   by the SAME transform being re-learned per same-kind concept is
   removed structurally: shared transforms hoist to one (parent,
   context) key and are inherited. (The within-key face is NOT fixed;
   see below.)
5. RETRIEVAL COST IN INDIVIDUAL-RESAMPLING WORLDS (F8; the
   scan-cost failure). Measured: with no kind tier, live concepts grow
   without bound where individuals resample (candidates scored per
   commit 41 -> 400-500; no such run finished inside its time cap).
   With hierarchy, matching scans parents and roots and DESCENDS only
   into parents whose bound (parent score plus a cached maximum
   override gain) could beat the current best -- an admissible
   bound-and-verify whose returned winner is provably the true
   argmax. The bound's admissibility rests on a stated construction,
   not an assumption: a child's gain over its parent is a sum of
   per-override-channel terms, each bounded INPUT-INDEPENDENTLY --
   present-term peaks are capped by the beta floor (peak density
   times grid step stays below ~0.4 * Delta_f/sigma_f, the spec's
   no-clamp guarantee), absent terms by the maturity bound on O_e --
   so B_P = max over children of the sum of those per-channel caps is
   a finite cached constant per parent, recomputed only on override
   birth or retirement. The cache stays VALID between those events
   because each cap is built from state-INDEPENDENT bounds -- the
   beta floor, the maturity cap on O_e, and w_e < 1 hold whatever
   sculpting does to the edge in the meantime. One term needs a
   named bound rather than a shrug: the present-term cap contains
   crit_e/q_f, and q_f is a LIVE background rate, sculpted on every
   extraction event -- ordinary observation CAN move it between
   override births. The cap is therefore constructed with q_f
   replaced by its retention-cap lower bound: the declared decay
   schedule caps effective absence mass at n_max while preserving
   the founding presence endowment, so q_f >= ~1/(1 + n_max) -- a
   constant of the declared decay schedule rather than of the
   edge's state. (Decay itself never pushes q_f down -- it
   contracts counts toward the founding state; sustained absence
   observation is what lowers q_f, and the retention cap bounds how
   far.) With that substitution ordinary observation cannot
   stale the bound; only a change in the override CHANNEL SET (birth
   or retirement) can. Parent score + B_P >= every descendant's
   score on ANY input, which is what makes the descent admissible.
   Steady-state candidates scale like (kinds + unadopted roots +
   children of the descended kind), flat in total individuals at
   fixed kinds. Honest condition, stated not assumed: sublinearity
   requires kinds separated at shared channels by more than their
   children's override spread; the worst case for a flat population of
   near-duplicates remains linear until hoisting restructures it.

### 9.2 NOT fixed (the author's remaining decision list stays honest)

1. CONTEXT BIRTH AGAINST SHARED EVIDENCE (F1; decision D-family item
   on context merging) -- NOW LARGELY DESIGNED, PARTLY OPEN. Measured:
   a second Context cannot be born when situations share their spatial
   signature -- the incumbent's score grows with shared relational
   evidence (+172 to +280 nats) while context novelty stays constant;
   measured prediction cost 0.17-0.31 on regime-dependent motion,
   stable to 50k ticks. The author has since DIRECTED that the context
   tier run the SAME mechanism as concepts (the vision's "Concepts (or
   Contexts)"); the design is Section 10, which replaces the scope
   sketch that formerly stood here. The flank attack is worked in 10.6
   against the recorded magnitudes: H_part hoists the +172..+280-nat
   shared-relational wall into a situation-kind, and the fresh-child
   rung then births a regime sibling against the localized reserved
   prior (~5-9 nats) instead of against the wall -- on the declared
   R4-deduplicated record basis (10.1, [DECISION 23]) a
   single-tenure comparison the tenure's evidence (~3-24 nats)
   STRADDLES rather than clears with margin, with no accumulation
   across tenures (10.6 STEP 2's honest verdict). What REMAINS not
   fixed of F1: the FIRST-split bootstrap (H_part needs a pair of
   contexts to exist before there is anything to abstract; 10.6,
   [DECISION 29]) and the scene-level discriminating term (an
   experiment invention, not theory; [DECISION 28]). Full fixed /
   not-fixed accounting in 10.8; [DECISION 15] ratifies the tier
   design as a whole.
2. ENCOUNTER BOUNDARY / MONITOR ACCUMULATION SEMANTICS (F6, F10; the
   blocking dedup-reading decision). Measured: the two grammatical
   readings of the monitor dedup sentence diverge ~30x in monitor
   evidence supply under never-ending encounters and are
   decision-identical otherwise; the real open item is what defines an
   encounter. Untouched by this design; the monitors it relies on
   (Section 4.4, Section 6) AND the encounter-grain arbitration of
   5.2 (children are born at episode close, so what closes an episode
   decides when children can be born) inherit whatever the author
   rules.
3. WITHIN-KEY TRANSFORM RIVAL GROWTH (the remainder of F7). A
   wide or ambiguous channel still mints a rival transform on every
   failed resolution under a SINGLE key, and nothing merges or retires
   rivals within a key. Hoisting deduplicates across concepts, not
   within a key. Open.
4. BOOKKEEPING CLOCKS (F3, F4; the absence-denominator decision).
   Measured: absence is priced against the global experience clock, so
   an unlucky structure's base rates sag while nothing about the world
   changed (a relation score decaying +7 -> -22 nats over 800 ticks);
   localized novelty masses decay on the shared clock (a scope
   inactive ~100 events loses its local mass); and the multiplicity
   ladder's charge on a lone returnee remains unruled. This design
   ADDS clocked quantities (parent edges, override accumulators,
   per-parent novelty masses) and therefore RAISES the stakes of the
   clock ruling; it does not make it.
5. BEHAVIORAL EVIDENCE TREATMENT IN SAMENESS COMPARISONS (F13's real
   question -- REQUIRED by this design, not answered by it).
   Measured: transform statistics grow monotonically anti-pooling
   with pair age (walls +44..+162 nats; sign near-universal on GC
   same-kind refusals), and in the flagship mule case the wall is an
   artifact of the learner's own churn-split transforms on a TRUE
   duplicate whose features vote PRO-merge (-70.6 nats). The
   three-way verdict re-routes such walls into override sets (2.3),
   changing the failure's shape -- permanent spurious
   parent-plus-children instead of permanent non-merge -- not curing
   it; the same wall also blocks dissolution. Whether matured
   behavioral evidence should be discounted by transform maturity,
   bounded, or admitted at face value in the sep/pool/part comparison
   AND in dissolution is an author ruling this design depends on.
   [DECISION 16]
6. DEEP-HIERARCHY COVERAGE AND RE-PARENTING. The confusion trigger
   reaches kind-over-kind abstraction only where kinds actually
   co-activate; the GATHER-side generator is flagged in 3.2, not
   designed. Cross-parented H_part wins imply a re-parenting or DAG
   mechanism this document defers (3.1). Both are open.

--------------------------------------------------------------------------
## 10. The context tier: situation-kinds by the same mechanism
--------------------------------------------------------------------------

The author has DIRECTED (2026-08-03) that the context tier run the
SAME mechanisms as the concept tier -- the vision's opening words are
"Concepts (or Contexts)". Ruling #10 (summarized: a Context is a
re-matchable node exactly like a Concept -- the current scene's
participants and relations match against stored Contexts, a
successful match re-activates and sculpts the SAME node;
situation-kinds, "kitchen" in general, form above specific Contexts
by the ruling-#5 individual/kind pattern; recognition returns the
most specific Context the evidence supports) already commits the tier
to this shape. This section therefore designs nothing new: it BINDS
Sections 2-8 one tier up, states the few genuinely tier-specific
deltas, and works the attack on the measured day/night wall in the
recorded magnitudes. It replaces the scope sketch that formerly stood
in 9.2 item 1 and the deferral that formerly stood as DECISION 15.
Where a subsection below is silent, the concept-tier section it cites
applies verbatim.

### 10.1 Tier bindings (what each Section 2-8 term means here)

- NODE: a Context. A SITUATION-KIND is any Context with children --
  ruling #5's no-type-distinction applied one tier up; no new node
  species.
- CHANNEL: one adjudicable unit of context evidence, per ruling #11
  (summarized: Concepts relate to a Context only THROUGH Relationship
  nodes; the Context aggregates the Relationship nodes;
  presence/criteriality (Beta) lives on the Context-to-Relationship
  aggregation and the Normal-Gamma value law lives with the
  Relationship; membership is DERIVED -- a Concept participates iff
  the Context aggregates a relation involving it). The roster:
    (a) RELATIONSHIP-AGGREGATION channels: presence = the Beta on
        the Context-to-Relationship aggregation; value = the NG on
        the Relationship (distance, change in distance, orientation,
        etc., plus the ruling-#2 mereotopological relations).
        Same-concept instance pairs pool into one relation
        population (the spec's pooled-relations convention, itself
        awaiting its own ruling).
    (b) COUNT-LADDER RUNG channels: (member concept, rung j)
        presence pairs -- the Beta over "a j-th instance is present
        given j-1 are". The ladder is the spec's construction and is
        AUTHOR-RULING-REQUIRED there; this section inherits that
        dependency rather than settling it.
    (c) CONTEXT-KEYED TRANSFORM channels: the (X, K) outcome
        statistics with K in the context slot -- the same objects
        Section 2.2 already scores, read from the context side.
    (d) TRANSITION channels: (K, action) successor statistics (the
        tex's source Context ~> Action ~> destination Context
        edges, tex l.355). Marginal form, pinned because ruling #4
        (summarized: Dirichlet categorical edges are dropped;
        values are continuous only, categorical attributes are
        presence-only) forbids a categorical law over
        destinations: per-destination Beta PRESENCE chains on the
        successor-edge species, one chain per (K, action,
        destination) -- proposed by Claude, author to confirm as
        part of [DECISION 24].
    (e) the SIGNIFICANCE channel: valence tags Contexts only
        (ruling #6), as an ordinary ValueEdge in the spec; whether
        it enters the sameness comparison as a value channel like
        any other is a tier choice, part of [DECISION 24].
- OBSERVATION (the "token"): one scene -- the snapshot-close set of
  matched instances, measured relations, member counts, and resolved
  transform outcomes.
- ENCOUNTER: one context TENURE -- a committed context spell,
  already the chain unit of the spec's context monitor.
- RECORD STORE: retained TENURE RECORDS -- the R4-DEDUPLICATED
  channel observations of each tenure (relation presences and
  values, member counts, transform outcomes): the same evidence
  stream the context monitor already consumes, RETAINED. The
  GRAIN, stated exactly because arithmetic downstream depends on
  it: rule R4 is normative EVERYWHERE in the spec ("sculpts,
  ledgers, AND monitor events"), and the concept-tier template
  obeys it (2.2's evidence is the R4-accounted retained record) --
  so "same mechanism one tier up" means ONE observation per
  channel per tenure (the first binding of each
  aggregation/relation channel, the first resolution of each
  transform type) plus at most one further increment per type per
  NEW delta bucket. A long static tenure contributes one
  observation per channel, not one per scene: dwell time is not
  evidence, which is exactly the inflation R4 exists to kill. The
  un-deduplicated PER-SCENE stream is NOT the declared basis; it
  is offered to the author only as a knowing R4 amendment, with
  its cost named, inside [DECISION 23]. This is a real tier
  decision, not a free
  translation: every marginal in Section 2 is a replay of retained
  observations, so the tier cannot run the same mechanism without a
  record basis -- and the gym's context-consolidation decision
  family flagged exactly this option ("retained instances for
  contexts") with the caveat that it touches the tex's
  lossy-reconstruction asymmetry. The binding chosen here retains
  PER-CHANNEL observation streams for comparison replays, not scene
  snapshots -- reconstructing a specific past moment remains lossy
  as the tex requires -- but whether that retention respects the
  asymmetry is the author's call. [DECISION 23]
- RESERVED MASS: the reserved context-novelty hypothesis (the
  constant log p_new of the measured record, hierarchically
  smoothed in the spec), which LOCALIZES under a situation-kind
  exactly as 5.1's p_new_P localizes under a parent concept.
- PRICE: a context node's existence costs one context-novelty
  purchase, log(1/p_new at the relevant scope), valence-shifted
  exactly as in 2.3.
- PRIORS: the tempered per-context attendance a~_K, plus one term
  with no concept-tier analog -- the transition prior
  P_trans(K | K_prev, action). Where these enter within-family
  arbitration is DECISION 22's question one tier up (10.4).

### 10.2 The three-way comparison over context channels

For two admissible Contexts A and B (10.3), the identical three
hypotheses of 2.1 are scored on the union of their retained tenure
records:

  H_sep  : A and B remain separate Contexts.
  H_pool : one Context explains all the tenures (true context merge
           -- the machinery whose absence the spec declares and the
           experiment measured).
  H_part : a SITUATION-KIND holds the channels the tenures share;
           A and B become child Contexts keeping only their
           divergences.

Per-channel conjugate marginals are Section 2.2's forms exactly,
and every chain below replays the RETAINED record, which is
R4-deduplicated per tenure (10.1): all tallies are PER-TENURE --
one observation per channel per tenure plus new-delta-bucket
increments -- never per-scene:

- Aggregation presence: Beta chains from the innate (1,1) over the
  retained per-tenure present/absent tallies of the relation type
  (an expected-but-absent relation is an absence observation; the
  occlusion discipline is unchanged).
- Relation values: NG chains under the declared relation-type
  founding prior, by the pinned SEQUENTIAL FLOORED REPLAY of 2.4
  (closed form (xbar, n, 1/2 + n/2, sigma_f^2 + S/2) in the
  no-floor-contact case, with sigma_f the relation type's declared
  measurement scale).
- Count-ladder rungs: Beta chains per rung over pooled multiplicity
  tallies; a context whose tenures never reach rung j contributes
  absence evidence through its own chain, priced exactly as 7.1
  prices non-holders.
- Transform outcomes: the (X, A) / (X, B) outcome statistics pooled
  versus two-chained, as in 2.2.

log ML_part is the same placement marginal (logsumexp minus log 2
per channel); the verdict is the same priced argmax with three
per-boundary self-measured etas; the third-place-incumbent
convention of 2.3 applies unchanged.

FOUNDING STATES when H_part wins, by 2.4's discipline verbatim: the
situation-kind SK's aggregations are founded by replaying the POOLED
tenure tallies (R4-deduplicated, per 10.1) -- Beta counts a_SK = 1 +
pooled presents, b_SK = 1 + pooled absents on each shared
aggregation; NG states by sequential floored replay of the pooled
relation values; rungs replayed over the pooled count tallies;
shared (X, .) transforms re-keyed to (X, SK) with pooled outcome
statistics; shared (A, action) / (B, action) successor statistics
re-keyed to (SK, action) with pooled per-destination Beta presence
tallies (10.1(d)'s form, under the same DECISION-24 confirmation).
One species pin ruling #11 makes load-bearing: on each
shared relation channel the two children's Relationship NODES -- the
NG holders, referencing their argument Concepts -- POOL into ONE
Relationship node aggregated at SK; the retired nodes become
aliases, so concept-side references follow the alias (7.3 item 3 at
the correct tier), and the journal entry carries the exact inverse
(un-pool, un-alias). Children's edges on shared
channels are REMOVED by journaled, invertible moves; SK holds NO
edge on override channels; inheritance edges SK -> A and SK -> B at
the (2,1) founding state, sculpting-exempt; SK is born holding no
tenure records of its own plus a KIND-LEVEL tenure store (2.4's
kind-level record store, one tier up), with parent-level record
evidence the lazy union of the children's stores plus that store.

WHAT REMAINS ON THE CHILDREN: their identities (ruling #10: contexts
re-match as THEMSELVES), their tenure records, monitor state,
episodic-timeline references, valence tags, successor edges,
localized novelty sub-ledgers -- and every override channel: the
geometry that makes MY kitchen mine (relation values diverging from
the kind's pooled posteriors), the regime-discriminating channels
(divergent change-relations and transform outcomes), and the
multiplicity rungs where their counts diverge.

### 10.3 Candidate generation: the co-activation analog

One honest difference from the concept tier, stated first: exactly
ONE context is active per scene, so two Contexts never co-explain a
committed scene the way two concepts co-explain one input. The
runner-up's score is still computed and free -- the candidates are
the retained active context, episodic-successor candidates, index
candidates, and the reserved novelty hypothesis -- but HOW OFTEN
that score exists is a spec ambiguity this trigger must not
silently resolve: spec 4.1 runs the context argmax at snapshot
close (every candidate scored every scene), while spec 4.2 has a
monitor fire "reopen the context decision", implying the argmax is
NOT standing re-run within a tenure between fires. Either reading
supplies co-activation events (the measured fire counts alone are
1212-3780 per run), but the event SUPPLY RATES differ by orders of
magnitude; which reading the trigger binds to is part of
[DECISION 25].

  A CONTEXT CO-ACTIVATION EVENT occurs when, on a single scene, the
  argmax winner and runner-up BOTH individually outscore the
  reserved context-novelty hypothesis. The pair tested is
  (winner, runner-up), subject to 3.1's admissibility rules read one
  tier up. Additionally, immediately after any context acquisition,
  the newborn and the argmax runner-up on its founding scene are
  tested once (the near-spawn case) -- the event that pairs each
  measured episode-cut newborn with the blob it deposed.

The COMPETITION reading of ruling #9 is preserved: the pair competes
to explain one scene. No GATHER is commissioned; 3.2's honesty and
DECISION 19 apply unchanged one tier up (two situation-kinds that
never confuse on any real scene never co-activate, and no
kind-over-kind context forms through this trigger).

PERSISTENT RUNNER-UP ACROSS TENURES: per-pair state (cached score
decomposition, per-boundary etas, fresh-evidence bookkeeping) is
retained between events and updated incrementally from new tenure
records only -- Section 3's discipline verbatim -- so a pair that
keeps trading tenures (the measured serial-monopoly pattern) pays
the increment, not a re-test, and the comparison matures across
tenures rather than resetting each scene.

ADMISSIBILITY, 3.1 one tier up, fed by the same argmax stream:
ancestor pairs (a child context vs its own situation-kind -- the
routine runner-up in any hierarchy) are EXCLUDED and routed to the
placement machinery and dissolution; sibling pairs are admitted on
their override channels (an H_part win founds an intermediate
situation-kind; the anti-stacking argument unchanged); cross-
parented pairs run sep/pool only with H_part pressure logged;
root-kind pairs run the four-hypothesis argmax of 5.3, in which
adoption dominates. [DECISION 25]

The measured record says this trigger is NOT starved at this tier:
the wall itself is the co-activation signal. Blob contexts share the
+172..+280-nat relational signature -- each scores enormously on the
other's scenes -- so every blob pair whose members both beat context
novelty is a candidate pair, every scene either one wins.

### 10.4 Inheritance and recognition: ruling #10 preserved

Effective structure is 4.1 verbatim: a child context's edge set for
scoring is its own overrides plus the nearest ancestor's edge on
every other channel; the match score factorizes as LLR(K; scene) =
LLR(SK; scene) + override terms; transform and transition lookups
walk (K, .) then (SK, .) before the generic fallback. One kind
evaluation is shared by all sibling contexts.

RE-MATCH AS THEMSELVES (ruling #10's behavior, preserved): walking
into MY unchanged kitchen re-matches my-kitchen, not
kitchen-in-general, by the 4.2 emergence argument one tier up: the
scene's relation values sit at the modes of my-kitchen's override
posteriors, so its override terms are POSITIVE, and my-kitchen
outscores both SK (which lacks those channels or holds broader
pooled ones) and every sibling kitchen (whose overrides
disconfirm). The honest condition of 4.2 transfers too: the
committed argmax also carries the tempered attendance prior AND the
transition term, and a newborn SK sits attendance-poor against
mature children -- DECISION 22 is inherited whole, with one
tier-specific note for the author: the transition prior is
EVIDENCE-BEARING (a well-worn successor edge into my-kitchen is
real structure, not bookkeeping), so any likelihood-only remedy
must say whether it strips P_trans along with attendance.

RECOGNITION AT THE KIND LEVEL, legitimately: a NEW kitchen -- every
child's override terms disconfirm while SK's shared aggregations
confirm -- lands AT SK. The tenure lands once, in SK's kind-level
store, and sculpts only kind aggregations (4.3): on one visit, "a
kitchen" is everything the evidence supports. Whether this kitchen
earns its own node is decided at tenure close by the fresh-child
arbitration (10.5), on the tenure's record.

DERIVED MEMBERSHIP UNDER INHERITANCE (ruling #11, without double
counting): membership derives over the EFFECTIVE aggregation set --
a Concept participates in child context K iff K's effective
structure (own overrides plus inherited aggregations, each channel
read at its most specific holder: exactly the 4.1 walk) aggregates
a relation involving it. A stove whose relations are all inherited
is my-kitchen's member THROUGH the kind's aggregations -- no child
edge exists or is needed. The derivation cannot double-count
because a channel lives at exactly one node per lineage (shared at
SK, or overridden at the child -- the override SHADOWS the parent
edge, it never adds to it): a missing stove is priced through the
effective aggregation's absence terms once, at the most specific
holder, and Section 8's exactly-once rule holds with no new
machinery.

SCULPTS land at the most specific existing edge, 4.3 verbatim: a
tenure committed at my-kitchen sculpts my-kitchen's overrides and,
for inherited channels, SK's aggregation once -- every kitchen's
traffic maintains kitchen-in-general. Commits at SK touch no child.

THE OVERRIDE DIVERGENCE TEST is 4.4 verbatim: W_over(K, c) over
committed scene observations, prequential local versus LEAVE-ONE-OUT
inherited predictive, override born above +eta_c and retiring below
-eta_c, with DECISION 6's null conventions inherited unchanged; the
membership advantage M_K accumulates as in 4.4 and feeds eviction
(5.3). Monitor attribution is 4.5 verbatim, with the spec's context
monitor as this tier's ruling-#13 species: disconfirmation of an
INHERITED aggregation or transform feeds W_over (placement -- maybe
this kitchen needs its own edge); disconfirmation of an OVERRIDE
feeds the context identity monitor (identity -- is this still
my-kitchen?).

### 10.5 Acquisition as new child: the reserved context hypothesis
### splits

Section 5, one tier up. For each situation-kind SK surviving
candidate generation, the reserved side of the context argmax
carries one extra interpretation:

  NEW CHILD CONTEXT OF SK:
    w(scene, fresh child of SK) = log p_new_SK + LLR(SK; scene)
                                + log(1 + |v|/v0)
  NEW ROOT CONTEXT (unchanged):
    w(scene, nu_K)              = log p_new + log(1 + |v|/v0)

LLR(SK; scene) prices the scene by SK's pooled aggregations: a new
kitchen really does look like kitchens' pooled relational structure.
"Fresh child of SK" beats "new root" exactly when the inherited
structure explains the scene (LLR(SK; scene) + log p_new_SK >
log p_new); the fresh child inherits SK's aggregations and pays only
for the overrides it later earns. p_new_SK is the localized reserved
mass of 5.1 one tier up -- the same ledger species the spec already
uses for per-context localization of concept novelty. In the
smallest-structure-first escape ladder the new rung sits between
concept and root context -- a node with no materialized aggregations
is strictly smaller structure than a full founding context:

  edge < transform < fresh-child concept < concept
       < fresh-child context < root context          [DECISION 26]

The 5.1 degeneracy and the 5.2 arbitration transfer verbatim at
tier grain. At SCENE grain a fresh child of SK is
likelihood-identical to matching SK, so scene grain commits TO THE
KIND, through the tenure journal (nothing irrevocable mid-tenure).
The fresh-child hypothesis's real likelihood is the prequential
shadow grown over the TENURE record; at tenure close the
arbitration compares (i) each existing child context, on override
terms plus transition continuity, (ii) SK itself, and (iii) the
fresh child at log p_new_SK + shadow(record) + valence. Ties never
write into a child context. One consequence stated here because
10.6 depends on it: the shadow is grown over ONE tenure's record
and dies with the arbitration -- a tenure whose shadow falls short
of the prior commits at SK and leaves NO residue for later tenures
to build on; the fresh child is born in whichever single tenure
first clears, never by accumulation across tenures. What CLOSES a tenure is better grounded
here than at the concept tier -- a tenure ends when the committed
context changes -- but whether a context-monitor fire that reopens
the argmax and re-elects the same context also closes a tenure for
arbitration purposes is this tier's instance of the F6/F10 boundary
family: [DECISION 27].

CONTEXT RE-MATCH IS UNHARMED: a re-encounter of an unchanged known
context is an existing child winning on confirmed overrides (10.4);
the fresh-child rung takes only tenures whose records diverge from
EVERY child's structure. Ruling #10's behavior is the arbitration's
default outcome, not an exception carved around it.

### 10.6 The flank attack on the day/night wall, worked

The measured record (final report F1 and its 3.1-3.2 chain,
summarized): the incumbent Context's per-scene match score grows
through the pairwise relation-value sum -- +172 to +280 nats
measured -- while the reserved context-novelty hypothesis scores a
constant log p_new of -5 to -9 nats. Day and night share the same
creatures at the same distances; the discriminating evidence
(phase-dependent motion) is worth single-digit nats per scene. A
night context can therefore never win the flat argmax -- a deficit
of roughly 180-290 nats per scene, measured stable to 50k ticks --
and the pooled tier pays 0.17-0.31 absolute prediction success on
night motion for phase-dependent kinds while the phase-independent
control loses nothing. Meanwhile the tier accretes: 33-44 blob
contexts for 4 situation types (79 at 50k on the compliant build)
in the returning-member world; serial blob monopoly (1-3 contexts,
the predecessor never matching again) in the episode-cut world;
zero consolidation anywhere.

STEP 1 -- WHAT H_PART HOISTS. The wall IS shared relational
evidence: O(members^2 x relation-types) aggregation channels whose
per-scene sum is the +172..+280-nat signature. Two blob contexts
co-activate on exactly that signature (10.3), and in the three-way
test those channels are the pooled set. At the founding grain of
2.3, each shared close-valued channel nets ~+1.8 nats (cold-start
dedup minus the log 2 placement tax), growing like (1/2) log n
thereafter; a scene of even 8 members and 4 relation types supplies
dozens of such channels, so the hoist advantage is tens of nats
against the tier's OWN measured node price of ~5-9 nats
(log(1/p_new) at the measured reserved context-novelty masses --
the 10.1 PRICE binding, used here and in STEP 2 so both steps
price in the same currency). H_part
clears easily, and the situation-kind SK is founded holding the
shared relational structure. The size of the measured wall is
precisely the certificate that the pooled set is large and strong.
(This step is also insensitive to the record-grain choice of 10.1:
the ~+1.8-nat saving is per shared CHANNEL at founding grain, not
per scene, so the hoist verdict survives on the R4-deduplicated
basis unchanged.)

STEP 2 -- THE SIBLING BIRTH THAT COULD NOT HAPPEN FLAT. Once SK
exists, the fresh-child rung (10.5) changes the birth boundary. At
the close of a night tenure the arbitration compares the day child
D against "fresh child of SK" -- and BOTH read SK's aggregations,
so the +172..+280-nat shared signature CANCELS exactly (the 4.1
factorization). What remains is D's regime channels against the
fresh child's prior:

- D's side: where D's motion channels are INHERITED, its motion
  term reads SK's edge and cancels EXACTLY against both SK and
  the fresh child's baseline -- zero margin; D's disconfirmation
  is decision-relevant only where D holds OVERRIDE motion
  statistics (day-weighted, disconfirming on night scenes). The
  binding comparison is fresh-child-vs-SK either way. Magnitude
  of the night divergence, from the record: the pooled tier loses
  0.17-0.31 absolute success on phase-dependent motion, and
  82-87% of failed night predictions cluster nearer the TRUE
  night mode -- a coherent alternative mode, i.e. divergence of
  the roughly-3-noise-unit kind. Unit price, honestly: 2.3's ~1
  nat per observation is the pure two-chain figure; in the
  blob-first route the null is SK's variance-INFLATED mixture
  posterior (its NG has absorbed the bimodal spread), so the
  prequential gain per observation is nearer the log-sd ratio,
  roughly 0.5-0.7 nats. Count the observations on
  the DECLARED record basis (10.1): R4 retains one observation
  per channel per tenure plus new-delta-bucket increments, so a
  night tenure supplies roughly (3-6 phase-dependent members) x
  (1-2 divergent motion channels each) x (1 + a few new-bucket
  increments) deduplicated observations -- an honest band of
  ~3-24 nats of shadow gain for the fresh child. NOT members x scenes:
  the "few dozen scenes at ~1 nat each -> tens of nats" reading
  is the per-scene arithmetic of the basis DECISION 23 declines
  to declare, and it appears here only as what the R4 amendment
  would buy.
- The fresh child's side: log p_new_SK, ~5-9 nats at the measured
  reserved masses (localization can only cheapen it where new
  regimes keep arriving). And IF the inherited DECISION 22 admits
  priors into the tenure-close arbitration, the incumbent's side
  additionally gains up to Delta_max ~ 3.9 nats of tempered
  attendance plus a transition-prior gap (the incumbent's P_trans
  is well-worn; the fresh child pays escape mass) -- terms a
  likelihood-only ruling strips.

Verdict, honestly: ~3-24 nats of tenure evidence against a 5-9-nat
prior (plus up to ~4 further nats and the transition gap under a
priors-admitted DECISION 22) STRADDLES the boundary. Rich-membered
night tenures clear within the first tenure; sparse ones do not --
and a tenure that falls short leaves NO residue, because 10.5
arbitrates each tenure on its own record: a below-prior night
tenure commits at SK, its observations sculpt SK's kind-level
structure, and the next night tenure starts the shadow from zero.
The night child is born in whichever single tenure first clears
the prior, not by accumulation across tenures. What the flank
attack therefore actually delivers is the BOUNDARY CHANGE: the
flat argmax demanded that single-digit nats of regime evidence
outscore a +172..+280-nat wall re-earned every scene -- measured
never, in 50k ticks -- while after the hoist the same evidence
faces a 5-9-nat localized prior it plausibly clears in one rich
tenure. Dependence on the open rulings, in one place: under the
per-scene record basis (the R4 amendment offered in DECISION 23)
the verdict strengthens to "first tenure, with margin"; under the
priors-admitted reading of DECISION 22 it weakens by the
attendance and transition terms; under the declared basis and a
likelihood-only DECISION 22 it is the straddle stated above.

Once the night child N exists, re-hoisting (7.1) purifies the
regimes: N's overrides hold night motion; the pooled motion
channels at SK stop winning the placement statistic P_c (night
evidence no longer feeds them) and DEVOLVE to the children that
carry them; day children end holding day statistics. The 0.17-0.31
night-motion cost is exactly the mixture mispricing this closes.

WHAT THE NIGHT CHILD'S OVERRIDES ARE, as the theory stands -- the
honest dependency: relationship values (change in distance, change
in orientation, and the other ruling-#11 relation types) and
context-keyed transform outcomes. NOTHING ELSE. Scene-level
channels -- ambient light as a property of the scene itself, the
F1-A prototype's second ingredient -- are an EXPERIMENT INVENTION,
not theory: no context-scoped scene-value edge exists in the tex or
the rulings. In the measured worlds the regime signature was
carried by motion, which IS relational and transform evidence, so
the flank attack applies to the measured record as it stands; a
world whose regimes differ only in ways invisible to relations and
transforms is invisible to this design. Whether to admit
scene-level channels is [DECISION 28].

WHAT THIS DOES AND DOES NOT SOLVE OF F1 -- the bootstrap, honestly.
H_part needs a PAIR, and the very first regime split in a fresh
world has no second context to pair with. Where does the second
context come from? Routes that use only machinery this document
already contains:

  (i) BLOB-FIRST. The flat argmax DOES birth contexts -- from
      member drift and episode cuts (33-44 and 79 measured in the
      returning-member world; 1-3 in the episode-cut world) --
      they are just regime-MIXED. Those blobs co-activate (10.3),
      H_part consolidates them into SK, and the fresh-child rung
      then births the night child against the mixture: STEP 2 runs
      against mixed statistics, and the measured 0.17-0.31 cost IS
      the mixture's night misprediction, so the divergence stream
      exists. The first regime split rides on blob supply.
 (ii) DRAMATIC-SHIFT BIRTHS. Where scene changes are dramatic
      (episode cuts), the flat argmax births directly; the
      near-spawn test (10.3) immediately pairs the newborn with
      the deposed incumbent, and consolidation proceeds as above.
(iii) NEITHER exists in a world with one stable blob and no births
      ever -- a single-location day/night world. This document
      contains NO route there. The natural candidate is context
      BIFURCATION: the tier's identity monitor accumulating regime
      disconfirmation and firing into a birth -- the concept
      tier's monitor -> bifurcation path one tier up -- and the
      F1-A prototype demonstrated sufficiency of that shape
      (day/night acquired within ~300 ticks in all seeds, the
      incumbent's wall measurably absent from the monitor's
      accumulation). But as written the spec's context monitor
      ONLY reopens the argmax, which re-elects the incumbent;
      commissioning monitor fire as a birth route is an amendment
      this document does NOT design.

The bootstrap route is [DECISION 29]. Note what ratifying (i)+(ii)
alone buys: both measured worlds bootstrap (each supplies pairs),
but a pathological quiet world does not; (iii) closes it at the
price of designing context bifurcation.

### 10.7 Dissolution, eviction, re-hoisting, hysteresis,
### re-accounting: the tier-specific deltas only

Sections 5.3, 6, 7.1, 7.2, 7.3, and 8 apply verbatim one tier up:
dissolution's D_K over the child's tenure records against
siblings-through-SK (with SK's kind-level store on the sibling
side, and child-unique channels priced against the background law);
adoption and eviction with the membership advantage M_K; channel
re-placement by P_c; per-pair per-boundary self-measured etas; the
fresh-evidence rule; and the single-counting discipline. TRUE
CONTEXT MERGE -- the machinery the spec declares missing and the
experiment measured the absence of -- is supplied the same way as
at the concept tier: HOIST then DISSOLVE, each step separately
evidence-priced. A blob that is genuinely a duplicate of its
sibling never diverges, its D_K never funds its node, and it folds;
a genuine regime child keeps its overrides funded and stays. This
inherits the over-merge protection the measured naive backstop
lacked (it re-absorbed the night context at its first deferred
test, in 2 of 3 seeds): dissolution here is hysteresis-guarded,
fresh-evidence-ruled, and priced per child.

The genuinely tier-specific deltas:

- EPISODIC TIMELINE REFERENCES resolve at the CHILD tier. The
  timeline references the (re)matched Context (ruling #10). On
  child dissolution the child's identity becomes an alias and
  timeline references FOLLOW THE ALIAS: after dissolution a
  reference resolves to the PARENT kind, through a journaled,
  invertible indirection whose recorded inverse preserves the
  child's specifics -- an auditable re-target, never a silent
  rewrite. The degradation this admits stays within the tex's
  lossy-reconstruction allowance: a dissolved child's divergence
  was by definition below funding, so what the reference loses is
  exactly the structure the evidence declined to keep -- lossy
  degradation, not a tier jump. A tenure committed AT the kind (10.4's
  new-kitchen case) enters the timeline as the kind: the matched
  node WAS SK, and that is what the record says. [DECISION 30]
- SUCCESSOR / TRANSITION STATISTICS under inheritance: a child's
  effective transition prior reads its own successor edges, then
  the kind's -- (K, action) then (SK, action), 4.1's walk applied
  to transition channels. Destinations are never re-pointed to
  kinds: a successor edge's destination is the node the successor
  tenure actually committed to (most specific), and kind-level
  transition structure aggregates only what its children share, by
  the same P_c placement statistic as every other channel.
- RE-ACCOUNTING: the 7.3 list gains, normatively (continuing its
  numbering):
    9.  episodic timeline before/after references follow context
        aliases at the correct tier (the measured phantom-commit
        defect was exactly an alias applied at the wrong tier);
    10. successor/transition tables re-key on hoist, dissolution,
        and eviction BOTH as source and as destination;
    11. the CONTEXT slot of (Concept, Context) transform keys
        re-keys when context structure moves (item 2 covered the
        concept slot);
    12. concept-to-context inverted-index postings re-post at the
        node that now holds the aggregation (shared channels post
        once, at the kind);
    13. per-context localized novelty masses fold into the
        enclosing scope on dissolution (item 4's rule applied at
        this tier), and valence/Significance edges follow the
        journaled moves -- valence tags Contexts only (ruling #6),
        so no move may relocate a valence tag off the context
        tier.

### 10.8 What this fixes of the measured context findings, and
### what it does not

FIXED BY THIS SECTION (same honesty discipline as 9.1):

1. BLOB ACCUMULATION (the returning-member face: 33-44 contexts
   for 4 situation types, 79 at 50k, zero merges, re-match
   consistency falling to 0.176-0.56). Blobs are maximal
   co-activators (10.3); their shared channels hoist into
   situation-kinds; true-duplicate blobs complete to merge by
   hoist + dissolve (10.7). The tier gets the consolidation
   machinery whose absence the spec itself declares and the
   experiment measured.
2. THE SERIAL-MONOPOLY FACE (the episode-cut face: each newborn
   takes ALL commits, its predecessor never matches again, purity
   ~0.2 with 6 situation types pooled). The near-spawn test pairs
   each newborn with the deposed incumbent; the hoist moves their
   shared signature to the kind; after that the deposed child
   competes on OVERRIDE terms only (the shared mass that locked it
   out cancels through the factorization), so it can win again
   exactly where its specifics fit. Timing, scoped honestly: the
   cancellation operates only AFTER the hoist, and the hoist waits
   for the pair's three-way verdict to flip on accumulated shared
   evidence (2.3's honest timing; slower still on the
   R4-deduplicated record basis of 10.1), so the monopoly
   continues between the newborn's birth and the flip. Once the
   shared signature is hoisted, monopoly by shared-evidence mass
   becomes structurally impossible between siblings.
3. PART OF THE COST WALL (F1's birth face, and a share of the
   structure-mass cost). After the first hoist, regime births pay
   only override evidence against a localized prior (10.6 STEP 2)
   instead of the +172..+280-nat wall -- a single-tenure
   comparison the R4-deduplicated tenure evidence straddles
   (~3-24 nats against 5-9) rather than a wall it can never clear;
   and consolidation collapses
   the accreted context mass (79 blobs toward one kind plus few
   children), shrinking the context share of the measured
   structure-proportional wall cost. Scoped honestly: the measured
   cost attribution is FAMILY-LEVEL (transforms + contexts +
   timeline + relationship ledger, mutually collinear), so this
   fixes the context share, not the wall-cost finding.

NOT FIXED (stays on the author's list):

4. THE F1 BOOTSTRAP (10.6): the first regime split needs a pair;
   the blob-first and dramatic-shift routes cover the measured
   worlds but not a quiet single-blob world; context bifurcation
   is the undesigned closure. [DECISION 29]
5. THE SUBTLE-SHIFT / THEORY-OF-MIND REGIME. A regime carried by
   an agent's INTERNAL state -- the dog is hunting, not idling --
   can present IDENTICAL geometry at scene grain; the context tier
   can only split on channels it has, and by the time behavior
   diverges the divergence is attributable to the AGENT, not the
   scene. The alternative home, using this document's CONCEPT
   machinery unchanged: the agent-concept bifurcates into
   state-children (ruling-#13 monitors; the bifurcation-newborn
   discipline of Section 6), and (dog-hunting, K) keys the regime
   through the CONCEPT slot of the transform key, with no context
   split at all. Both homes are lawful under this document; which
   owns agent-internal regimes -- context split, concept-state
   bifurcation, or both with the escape-locus ladder arbitrating
   -- is [DECISION 31]. This document designs neither beyond what
   Sections 2-8 already contain.
6. SCENE-LEVEL CHANNELS ([DECISION 28]), and the inherited
   dependencies: the ruling-#11 Beta/NG placement is
   author-to-confirm, the spec's count ladder is
   AUTHOR-RULING-REQUIRED, and the F3/F4 clock rulings now also
   govern kind aggregations and per-kind novelty masses -- this
   section raises those stakes further and makes none of those
   rulings.
7. F13's TIER INSTANCE (cross-reference): a blob pair whose
   divergence is self-inflicted transform-churn statistics parks
   as a situation-kind with two spurious child contexts -- 2.3's
   mule case, one tier down -- and [DECISION 16] (behavioral
   evidence in sameness AND dissolution comparisons) is written
   tier-generically, so whatever the author rules there governs
   context pairs too.

--------------------------------------------------------------------------
## 11. AUTHOR DECISIONS (everything this document assumes)
--------------------------------------------------------------------------

1. Adopt the three-way sameness comparison (separate / pooled /
   partial-pool) as THE abstraction mechanism, with abstraction firing
   when partial pooling wins the evidence comparison.
2. Score partial pooling as a Bayesian model average over per-channel
   placements (uniform structural prior, cost <= log 2 per channel) --
   or as the simpler per-channel argmax.
3. Price hypotheses by node count in novelty currency (parent debits
   one purchase log(1/p_new), valence-shifted; pooling credits one).
4. Founding-state convention: parent edges = SEQUENTIAL floored replay
   of pooled child observations from the declared founding priors
   (verbatim tex update with the beta floor at every step; the 2.4
   closed form is the no-floor-contact special case); children's
   shared edges removed via invertible journal moves (read as
   consistent with "edges are never removed"); inheritance links
   exempt from sculpting per the tex.
5. Trigger scope: co-activation events (two concepts both beating the
   reserved novelty hypothesis) plus the near-spawn runner-up test are
   the ONLY candidate generators -- no scans, no similarity cutoffs --
   subject to the pair-admissibility rule of 3.1 and with the
   deep-hierarchy gap of 3.2 flagged (decision 19).
6. Override birth/retirement by the prequential divergence accumulator
   W_over with self-measured hysteresis; overrides charge no novelty
   price (edges are tier-1 structure). Null convention: LEAVE-ONE-OUT
   (ancestor posterior minus the tested child's own journaled
   contributions, replayed with the ancestor edge's decay events
   interleaved in journal order, 4.4), with frozen-at-test-start and
   accept-the-bias as flagged alternatives (4.4); override founding
   at hoist runs by prequential replay (7.1).
7. The reserved novelty hypothesis splits into a ladder: "new child of
   parent P" scored log p_new_P + LLR(P; g) with per-parent localized
   novelty mass, alongside the unchanged flat "new root" hypothesis --
   noting that at token grain this hypothesis is likelihood-identical
   to matching P (5.1) and is actually decided at encounter grain
   (decision 20).
8. Ladder placement: edge < transform < fresh-child < concept <
   context in smallest-structure-first acquisition.
9. Root-parent pairs run ONE four-hypothesis argmax (5.3: sep / pool /
   adopt / part), in which adoption -- same marginal as H_part, no
   node price -- dominates H_part; adoption fires at zero node price
   (dead-zone hysteresis only), and EVICTION is its zero-price
   reversal (5.3): a child whose membership advantage M_i (4.4: the
   NEGATION of the W_over divergence stream -- what reading the
   parent has EARNED the child over standing alone -- with
   override-birth deficits retained in the aggregate) falls below
   its self-measured band returns to ROOT (never a direct transfer)
   under the fresh-evidence rule. An earlier draft's sign-inverted
   boundary (evict when the W_over sum falls below -eta_evict) is
   withdrawn; the 5.3 sign check records why it could only ever
   evict the ideal members. Eviction's evaluation is event-driven
   (5.3: episode close of encounters that advanced M_i, and
   override birth), and where eviction and dissolution are both
   licensed on one child (reachable at zero overrides, where D_i is
   identically below its boundary) EVICTION takes precedence --
   confirm or amend; the fresh-evidence rule makes either pick
   self-correcting, so the precedence sets churn, not the end
   state.
10. Child dissolution when divergence evidence fails to fund the
    node (completing true merge as hoist + dissolve); evaluation
    event-driven (ancestor-pair co-activation and override
    retirement; first evaluation deferred by the fresh-evidence
    rule); parent dissolution below two children; child-unique
    override channels priced against the background law; bifurcation
    newborns enter with shadow-founded overrides AND their founding
    record folded into their store at birth, so D_i never evaluates
    over an empty store; F11's certificate question is inherited,
    not answered (Section 6).
11. All hysteresis widths self-measured (running mean absolute
    increment of the guarded statistic), kept per pair AND per
    guarded boundary (three per pair in the three-way verdict), + the
    fresh-evidence rule for every reversal pair -- no NEW tuned
    constants (the one-fluctuation multiplier is an inherited spec
    convention); when the incumbent is third-placed and the two
    challengers sit within their mutual eta, the reversible verdict
    (H_part) is taken over the destructive one (H_pool) (2.3).
12. Bifurcation children are born as siblings under a common parent
    (resolves the rulings-file open question on variant parent links;
    supersedes families-are-discovered for this case if ratified).
13. The re-accounting list of Section 7.3 (index, transform keys,
    context references, ledger, journal, monitor nulls, decay clocks,
    hysteresis state) is normative -- part of the mechanism, not an
    implementation choice.
14. Monitor semantics under inheritance (stated and used in 4.5):
    disconfirmation of an
    INHERITED prediction feeds override wealth (a placement question);
    disconfirmation of an OVERRIDE feeds the identity monitor (an
    identity question). Confirm or amend this attribution rule.
15. THE CONTEXT TIER RUNS THE SAME MECHANISM (Section 10, replacing
    this item's earlier deferral, per the author's 2026-08-03
    direction): situation-kinds are Contexts with children, founded
    by the three-way comparison over context channels, with
    inheritance and derived membership through effective structure,
    fresh-child acquisition, adoption/eviction, dissolution (true
    context merge = hoist + dissolve), and re-hoisting bound one
    tier up exactly as Section 10 specifies. Ratifying this item
    adopts Sections 2-8 at the context tier wholesale; the
    tier-specific choices are items 23-31.
16. Behavioral-evidence treatment in sameness AND dissolution
    comparisons (discount by transform maturity, bound, or admit at
    face value) -- F13's actual question, which this design REQUIRES
    an answer to (a self-inflicted behavioral wall otherwise parks
    true duplicates at parent-plus-two-spurious-children forever) and
    does not make.
17. Sibling pairs are admissible with an override-channel comparison
    basis; an H_part win founds an INTERMEDIATE parent under the
    common parent, with the self-limiting-stack argument of 3.1.
18. Cross-parented pairs run the two-way (sep/pool) comparison only;
    H_part pressure is logged for a future re-parenting/DAG ruling
    (3.1).
19. Deep hierarchy: the confusion trigger reaches kind-over-kind
    abstraction only where kinds actually co-activate; adopt that
    limit, or commission the GATHER-side candidate generator
    sketched in 3.2 -- noting (3.2) that the latter option AMENDS
    the tex's mechanism-separation sentence in the Concept
    Abstraction section ("Co-activation during matching leads to
    abstraction and is a different mechanism than reification.
    Reification uses strength of sculpted edges as a grouping
    mechanism, not co-activation."), so it is a tex amendment for
    the author to make knowingly, not a free addition.
20. Commit arbitration under the hierarchy (5.2): token grain commits
    to the kind; children are born and routed at encounter grain on
    record/shadow evidence; ties never write into a child's store.
21. Parents own a KIND-LEVEL record store (2.4): an observation
    committed at a parent itself lands there, once, and enters every
    record-tier comparison (subtree unions, 7.1's P_c, Section 6
    dissolution), keeping the Section 8 exactly-once rule true at
    the record tier.
22. The attendance-gap hole in best-level matching (4.2, worked
    counterexample there): the spec-3.1 tempered attendance prior
    gives mature children up to Delta_max ~ 3.9 nats over a newborn
    parent (a hoist moves no attendance, 7.3 item 4), so an
    unfamiliar token whose override deficits at a mature child are
    below Delta_max commits AT that child outright -- contaminating
    the child's records and W_over with another individual's
    evidence -- and each misrouted commit feeds the child's
    attendance, so the gap never closes (bootstrap trap). Choose:
    (i) accept the emergence claim conditioned on override deficits
    exceeding Delta_max; (ii) attendance apportionment at hoist (a
    CONSERVED transfer of part of the children's a~ to the parent,
    each historical event counted exactly once, on exactly one node
    -- never a duplicating sum; pinned in 4.2; amends 7.3 item 4);
    or
    (iii) likelihood-only arbitration within a descended family,
    scoping the attendance prior to across-subtree arbitration.
    5.2's encounter-grain arbitration inherits the same choice.
23. Context-tier evidence basis (10.1): Contexts retain TENURE
    RECORDS as the record store the Section 2 marginals replay one
    tier up, at the R4-DEDUPLICATED grain -- one observation per
    channel per tenure (first binding / first resolution) plus
    new-delta-bucket increments; the context monitor's existing
    evidence stream, retained. This is the declared default
    because R4 is normative everywhere in the spec ("sculpts,
    ledgers, AND monitor events") and the concept-tier template
    (2.2) already obeys it; its consequence is worked in 10.6
    STEP 2 (a night tenure supplies ~3-24 nats against the
    5-9-nat prior -- a straddle, with no cross-tenure
    accumulation; the low end prices the divergence against
    SK's variance-inflated mixture null at ~0.5-0.7 nats per
    observation). ALTERNATIVE the author may knowingly choose:
    the un-deduplicated PER-SCENE stream, which strengthens the
    flagship night birth to "first tenure, with margin" -- but it
    is an R4 AMENDMENT at the record tier, and its cost is the
    pathology R4 exists to kill, reborn inside every marginal: a
    long static tenure piles up per-scene observations and
    inflates pooled marginals in proportion to DWELL TIME (the
    same reading family as the open F6/F10 ruling, where the two
    readings measured ~30x apart). Either basis interacts with
    the tex's lossy-reconstruction asymmetry (the gym decision
    family's "retained instances for contexts" option): what is
    retained is per-channel streams, not scene snapshots, but
    whether that retention respects the asymmetry is the
    author's call.
24. Channel roster one tier up (10.1): relationship-aggregation
    channels (Beta presence on the Context-to-Relationship
    aggregation, NG value on the Relationship -- ruling #11's
    proposed placement, author to confirm), count-ladder rungs
    (inheriting the spec's required count-ladder ruling),
    context-keyed transform outcomes, transition/successor
    channels (per-destination Beta presence on the tex l.355
    successor-edge species -- the conjugate form ruling #4's
    continuous-only / presence-only ruling leaves open; proposed,
    author to confirm), and whether the Significance edge enters
    the sameness comparison as an ordinary value channel.
25. Trigger one tier up (10.3): a context co-activation event =
    argmax winner and runner-up both beating the reserved
    context-novelty hypothesis on one scene, plus the near-spawn
    test after every context acquisition; per-pair incremental
    state persists across tenures; the 3.1 admissibility rules
    apply unchanged (ancestor pairs excluded, sibling pairs on
    override channels, cross-parented pairs sep/pool only,
    root-kind pairs in the 5.3 four-way argmax). Includes the
    CADENCE binding 10.3 flags: whether runner-up scores exist
    every scene (spec 4.1's at-snapshot-close argmax) or only
    when a monitor fire or tenure end reopens the context
    decision (spec 4.2's reading) -- either supplies events
    (measured fire counts alone: 1212-3780 per run), but the
    supply rates differ by orders of magnitude.
26. Escape-locus ladder extension (10.5), refining item 8's final
    rung: edge < transform < fresh-child concept < concept <
    fresh-child context < root context (a fresh child of a
    situation-kind is smaller structure than a full founding
    context).
27. Tenure boundary (10.5): a tenure closes when the committed
    context changes; whether a context-monitor fire that re-elects
    the same incumbent also closes a tenure for fresh-child
    arbitration purposes -- this tier's instance of the F6/F10
    encounter-boundary family.
28. Scene-level discriminating channels (10.6): admit context-scoped
    scene-value edges (the F1-A prototype ingredient -- a tex
    amendment, since no such edge species exists in the theory), or
    rely on relationship and transform channels only, accepting
    blindness to regimes invisible to both. The flank attack on the
    measured record does NOT depend on this choice (the measured
    regime signature is motion, which is relational/transform
    evidence); worlds whose regimes have no such signature do.
29. Bootstrap route for the FIRST regime split (10.6): (i)
    blob-first consolidation then fresh-child birth and/or (ii)
    dramatic-shift births then near-spawn consolidation -- both
    using only this document's machinery, and covering both
    measured worlds -- and/or (iii) commission context bifurcation
    (monitor fire as a birth route, amending the spec's
    fire-only-reopens context monitor; the F1-A prototype family
    demonstrated sufficiency), which this document deliberately
    does NOT design.
30. Timeline reference tier (10.7): episodic timeline references
    resolve at the child tier and follow aliases on dissolution --
    never silently re-pointed to the kind -- while a tenure
    committed at the kind itself enters the timeline as the kind.
31. The home for agent-internal regimes (10.8): context split vs
    concept-state bifurcation (the agent-concept's state-children
    keying transforms through the concept slot) vs both, with the
    escape-locus ladder arbitrating. Referenced, not designed.
