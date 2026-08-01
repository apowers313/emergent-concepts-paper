# F2 proposal: Kind hoisting from merge-refusal evidence
## (retrieval-payoff-first design for registry gap A-6)

Author: independent mechanism designer (F2, retrieval-cost lens).
Status: proposal, not implemented. ASCII only.

Inputs read: mission-brief.md; architecture-spec.md sections 1, 3.1, 3.4,
5, 8.3, 8.4 (plus 3.5, 8.5 for the complexity and stability language);
round3-audit-metrics.md and round3-audit-mechanism.md A-6 material;
emergent-concepts.tex sections on Reification, Concept Abstraction /
Hoisting / Inheritance, and Prediction/recognition; src/ (matching.py,
merge.py, graph.py, acquisition.py) for implementation anchoring.

==========================================================================
## 0. One-paragraph summary
==========================================================================

The merge test (spec 8.3) already computes, at every confusion event, a
per-edge ledger of split-vs-pool marginal-likelihood advantages; today it
keeps only the sum (Lambda) and throws the signs away. Every time merge
correctly REFUSES to pool two distinct individuals, the discarded
per-edge signs say exactly which channels the pair nonetheless shares.
The proposal: promote the 8.3 two-way verdict (pool vs split) to a
three-way argmax (pool vs split vs KIND = shared core hoisted to a new
parent + per-child overrides), priced in the same currency the spec
already uses for every structure -- the novelty cost c = log(1/p_new) per
node -- with the same self-measured hysteresis eta. A kind node is born
exactly when the pooling advantage restricted to the agreeing channels
exceeds one novelty purchase; it is born as the pooled conjugate
posterior over the union of the children's retained records (merge
mechanics, applied to the shared part only). Individuals survive as thin
children holding only their divergent edges. Matching then descends
kind-first using hull-admissible bounds (the 3.4 index lifted one
stratum), which is what bounds the scan: verifications per token go from
Theta(N) to O(#kinds + descended children), ~770 -> ~20 at ObjectWorld's
measured operating point. No new constants enter anywhere: the price is
p_new, the dead zone is eta, and every decision is an argmax between
fully specified hypotheses on the same record evidence.

==========================================================================
## 1. Principle
==========================================================================

RETRIEVAL INVARIANT FIRST. The index of spec 3.4 is exact because every
cached bound is admissible: a candidate is skipped only when a provable
upper bound on its score falls below the incumbent's exact score. For a
hierarchy to bound the scan soundly, one tree property must hold:

  HULL DOMINANCE: for every internal node P and every token g, the
  cached subtree bound UB(P; g) >= LLR(C; g) + prior(C) for EVERY
  descendant C of P.

If hull dominance holds, matching may verify top-stratum nodes first and
descend only into subtrees whose bound beats the incumbent; the returned
argmax is still the true argmax over all N concepts union novelty (the
3.4 guarantee, unchanged: the tree changes WHO is examined, never WHAT
wins). If it fails, a silently pruned true winner becomes a spurious
acquisition -- the exact churn engine 3.4 exists to exclude.

Hull dominance is cheap to MAINTAIN for any tree (Section 5: it is a
max/union cache with upward propagation on sculpt). What it cannot
supply is USEFULNESS: a parent whose bound is always high prunes
nothing. The bound over a subtree is tight exactly when the children
share structure -- when their per-type positive intervals and sup-gains
nearly coincide on many channels, the parent hull is nearly one child's
posting and the whole subtree costs one stab instead of k. So the
online kind-formation rule should fire precisely when a set of concepts
demonstrably shares per-channel structure strong enough to pay for one
more node. That statistic already exists in the system: it is the
negative part of the merge test's per-edge decomposition, measured on
real records at exactly the moments (confusion events) when the
candidates in question co-activate. Kind formation is therefore driven
by the same events that drive merge, scored by the same marginals,
priced by the same novelty cost -- a comparison, never a clustering
pass, and never a threshold.

This also lands exactly on the theory's own account: the tex
(sec:abstraction) says co-activation during matching leads to
abstraction, parents hoist the common structure up and remove it from
the children, children inherit and override; the state doc says the
co-activation set IS the candidate parent, discovered as a byproduct of
recognition with no ontology search, and that the activation gap below
the co-active set is the Rosch discontinuity read off recognition. A
confusion event (spec 8.3: two structures both individually beat the
reserved novelty hypothesis on one instance) is precisely a recognition
moment where multiple concepts co-activate and compete; merge refusal is
precisely the verdict "distinct individuals"; and the leftover shared
evidence is precisely the parent candidate.

==========================================================================
## 2. The mechanism, exactly
==========================================================================

### 2.1 The per-edge ledger (already computed, currently discarded)

Spec 8.3 / src merge.py compute, over the union of the pair's retained
instance records,

  Lambda = log ML_split - log ML_pooled

where log ML factorizes over feature types and transform types (see
merge._log_ml: per type, a Beta-Binomial presence marginal plus a
sequential Student-t value chain from the birth-table prior). Define the
per-type components explicitly:

  lambda_f = [log ML_f(A) + log ML_f(B)] - log ML_f(A u B)

so Lambda = sum_f lambda_f. lambda_f > 0 means type f's evidence favors
keeping the pair separate on that channel (values or presence diverge);
lambda_f < 0 means type f's evidence favors pooling that channel (the
pair agrees, and pooling avoids paying the vague birth prior twice).
Transform-outcome types are included identically (the 8.3 evidence-basis
pin: behavior counts). No new computation: keep the per-type terms
instead of only their sum.

### 2.2 The three-way verdict (replaces 8.3's two-way, supersedes nothing)

At every confusion event between structures A and B (including the
near-spawn test), score three fully specified hypotheses on the same
records, each priced at c_v = log(1/p_new) - log(1 + |v|/v0) per node of
structure (the exact price and valence coupling of 8.3's theta_m; p_new
from the attendance ledger, localized per BUG-6 where an active context
exists):

  S_pool = log ML_pooled          - 1 * c_v      (one node)
  S_flat = log ML_split           - 2 * c_v      (two nodes; status quo)
  S_kind = log ML_kind            - 3 * c_v      (parent + two children)

  log ML_kind = sum_f max( log ML_f(pooled), log ML_f(split) )
              = log ML_split + Gain_shared,
  Gain_shared   = sum_f max(0, -lambda_f)
  Gain_override = sum_f max(0, +lambda_f)

Verdict = argmax, with the existing self-measured hysteresis eta as the
dead zone around the incumbent verdict (8.3 verbatim; the current
verdict is sticky unless the winner leads by more than eta). Note the
pairwise reductions:

  pool beats flat  iff Lambda < c_v            -- EXACTLY spec 8.3's
                                                  merge rule; untouched.
  kind beats flat  iff Gain_shared > c_v       -- the shared channels'
                                                  pooling advantage must
                                                  buy one more node.
  kind beats pool  iff Gain_override > 2*c_v   -- the divergent
                                                  channels must justify
                                                  keeping BOTH children
                                                  under the parent.

Three regimes fall out with no tuning: true duplicates (all lambda_f ~
<= 0) -> pool wins, merge fires as today. Unrelated pairs (no channel
agrees) -> Gain_shared ~ 0, flat wins, nothing happens, as today.
Distinct individuals of one kind (strong agreement on some channels,
strong divergence on others) -> kind wins: this is the A-6 case, and it
is also the "Fido bites" case -- when today's absorb-then-bifurcate
oscillation would either pool a behaviorally divergent pair or churn, the
kind verdict gives the pooled appearance core AND the per-child behavior
override simultaneously.

CONSTRAINT CHECK (binding ruling): the kind node's existence is decided
by a comparison against competing hypotheses (flat and pooled) scored on
identical record evidence, with the reserved-structure price c_v; it is
event-driven at confusion events, exactly like merge; there is no
clustering pass, no cutoff, and no constant beyond p_new, v0, and the
self-measured eta -- all pre-existing ledger quantities.

EVIDENCE ACCUMULATION. Like the repeated-confusion pricing of 8.3, the
per-pair per-edge lambda_f are cached and updated incrementally from new
instances only (extend merge.PairHysteresis); the three-way argmax
re-runs only when accrued evidence could flip the verdict (|score gap| <
fresh-evidence magnitude on the eta scale). Weak pairs therefore
accumulate Gain_shared across encounters and fire later; strong pairs
fire on the first refusal. The decision executes at episode commit with
the journal (8.4's event-driven timing), so it is online, incremental,
and per-tick bounded.

### 2.3 Founding state of the kind node P (birth-table row, exact)

When the kind verdict fires for pair (A, B):

- NODE P: new concept node; action-provenance tag (created-by: hoist,
  counterparts: A, B, time) per E8, feeding the fresh-evidence rule.
  Ledger: P's creation increments N1~ exactly like any acquisition (it
  paid c_v); A and B keep their ledger entries.
- IS-A LINKS: A -> P, B -> P. Structural links, NOT PresenceEdges: the
  tex states inheritance relationships are not sculpted (tex line ~388).
  They are created by hoist/adopt verdicts and removed only by
  dissolution or merge re-keying; they carry no counts.
- CORE EDGES of P: for every type f with lambda_f <= 0 at verdict time
  (the pooling-favored set), P receives the edge and A, B lose theirs.
  Founding state = the merge mechanics of 8.3 applied to that edge only:
  presence Beta = (1,1) + (presence tally, absence tally) of f over the
  UNION of A's and B's retained instance records; NG rebuilt by
  replaying the verbatim tex update (with the beta floor) over the
  union's values from the declared value prior (mu0 uniform over R_f,
  kappa0 = 0, alpha0 = 1/2, beta0 = sigma_f^2); provenance w_e replayed
  over the same events (equivalently: the pooled posterior the winning
  hypothesis asserted -- "the acquired structure IS the winning
  hypothesis's posterior", spec 0/5.2, holding at this tier too).
- OVERRIDE EDGES: for every type f with lambda_f > 0, A and B simply
  KEEP their existing edges, statistics untouched. Nothing is copied,
  so no evidence is double counted.
- TRANSFORMS: same rule per (transform-type, context) key: pooled
  outcome statistics hoist to (P, K) when their lambda <= 0; divergent
  ones stay on the child. Context-relationship edges hoist identically
  (shared-context membership pools; the tex's "hoists up the common
  contexts ... and transforms").
- INSTANCES: retained instance records STAY on the children (they are
  records of individuals; P holds no instances of its own). P's core
  statistics summarize them; nothing is destroyed. Individuals survive
  by construction.
- INDEX: insert P's core postings; delete the hoisted postings of A and
  B; found P's hull caches (Section 5) from A's and B's remaining
  postings. O(d log E), transactional, same as acquisition maintenance
  in 3.4.

### 2.4 Growth: adoption and new children (no clustering, ever)

ADOPTION. After P exists, a confusion event between a root concept C and
any child D of P (or between C and P's core via nu_P, below) runs the
same three-way with one change in the price: "C joins P" creates no new
node, so S_adopt = log ML(C's pooling-favored channels pooled into P's
core; C keeps the rest) - 0 extra c_v. Adoption therefore wins over flat
whenever its Gain_shared > 0 (+ eta) -- the sign of a Bayes factor, not
a threshold. Mechanics: pooled channels replay into P's core (8.3 pool
mechanics), C's is-a link is created, C's hoisted postings retire.
Pre-kind roots are swept into P lazily, at the rate they co-activate
with the family -- which is the rate at which they cost scan time, so
sweep effort is automatically proportional to retrieval pain.

NEW CHILDREN AT MATCH TIME. The interpretation set of 3.1 gains, for
each kind P whose core the token stabs, a reserved hypothesis

  w(g, nu_P) = log p_new + log(1 + |v|/v0) + LLR_core(P; g)

= "a previously unseen individual of kind P": prior identical to root
novelty (same ledger; localized per BUG-6), likelihood = P's core score
(the shared channels are explained by the inherited core; the residual
channels cancel against background exactly as in the root novelty
construction). nu_P beats root novelty by exactly LLR_core(P; g) > 0 --
a new pebble is acquired AS A PEBBLE. Root novelty keeps its slot in the
same argmax, so acquisition remains a single comparison including all
reserved hypotheses. When nu_P wins, acquisition creates a child of P:
node + is-a link + birth-row-5 edges ONLY for present types not covered
by P's core (typically the individuating channels: position, pose),
instance edge, ledger N1~ increment. Children are born THIN (4-6 edges
instead of ~10 in OW), and never re-pay for the core.

MOST-SPECIFIC SEMANTICS. Recognition returns the most specific node the
evidence supports, operationalized: existing children compete with their
full scores (core + overrides + residuals, Section 5); committing to "P
generically" is realized as nu_P, which immediately materializes a
maximally specific child -- because tokens are individuals, the most
specific supportable node for a never-seen individual is a fresh leaf
under P. This matches the paper: an individual is a maximally specific
child; a kind is any concept with children; no type distinction (P is an
ordinary Concept node that happens to have is-a in-links).

### 2.5 Update time: inheritance and override earning

- A committed match to child C updates, per observed type f, the MOST
  SPECIFIC existing edge on C's path: C's own edge if present, else P's
  core edge (else grandparent's, transitively). Core edges therefore
  sculpt on evidence pooled across all children -- that is what a kind
  is -- with criteriality bounded by the decay ceiling n_max as always.
  All updates journaled per E7; refresh-on-sculpt maintains the touched
  caches and hulls.
- OVERRIDE EARNING. Per (child, inherited-type) pair, the journal keeps
  the same incremental per-edge statistic as 2.1: lambda_f(C) = child-
  specific marginal minus pooled marginal, over C's own journaled
  observations of f versus P's core. When the per-edge argmax flips to
  child-specific (lambda_f(C) > 0 + eta), the escape-locus ladder's EDGE
  rung acquires the override: born as the conjugate posterior of the
  declared prior over C's OWN journaled observations of f (birth row 2
  recipe over own records; no copy of the parent's statistics, so no
  double counting -- the instance-record-seeding principle of 1.3
  applied per edge). This is the constraint's clause made operational: a
  child earns an overriding edge exactly when its observations diverge
  from the inherited distribution, by a two-hypothesis argmax on its own
  evidence, at tier-1 cost (no certificate needed; influence bounded by
  w_e as for all edges).
- OVERRIDE RETIREMENT. If lambda_f(C) flips back below -eta, the
  override deactivates (w_e provenance route; the edge folds back to
  inherited). Hysteresis eta bounds flip churn.

==========================================================================
## 3. Anti-stacking: why kinds of kinds of kinds do not run away
==========================================================================

1. RESIDUAL-EVIDENCE EXHAUSTION (the main argument, threshold-free).
   A hoist MOVES the pooling-favored edges out of the children. The
   surviving sibling pair ledger contains only edges whose lambda_f was
   POSITIVE at verdict time -- channels where split beat pool on real
   evidence. A second parent over the same children would need
   Gain_shared > c_v computed over exactly those channels, i.e. the
   per-edge signs must flip on fresh evidence. Each successive level
   must pay the same price c_v out of pooling structure not yet
   captured; the total pooling structure in the data is finite (bounded
   by records x channels x per-channel agreement), so depth is bounded
   by TotalSharedNats / c_v with no depth constant. Stacking that DOES
   happen (grazer + snapper cores sharing an animal core) is legitimate
   abstraction, fires through the identical confusion-event route one
   tier up (two kind cores both beat novelty on one token, core-merge
   refuses, three-way runs on the pooled child records), and pays c_v
   again.
2. NO SINGLE-CHILD CHAINS. The verdict is pairwise between distinct
   structures; a parent over one child has ML_kind = ML_split and costs
   c_v for zero gain -- it can never win the argmax. Degenerate
   P -> P' -> P'' chains cannot form.
3. FRESH-EVIDENCE RULE (8.3, extended). Hoist/dissolve/adopt/evict all
   write action-provenance tags; a reversal may be decided only on
   evidence accrued after the prior action, so cycles consume new
   encounters with fixed-sign expected drift and terminate a.s., the
   same argument as merge/split cycling.
4. DISSOLUTION EXISTS AND IS PASSIVE. If children's overrides grow until
   the core's edges all deactivate (provenance/decay), P's reachability
   sum goes negative and 3.4's demotion removes it from the index
   losslessly; is-a links lapse with it (children re-root lazily). A
   wrong kind decays out through machinery that already exists.

==========================================================================
## 4. Worked example: ObjectWorld pebbles, measured numbers
==========================================================================

Operating point from the round-3 audits: ~1400 individuals of 13 kinds
over 20k ticks; 778-803 final concepts (~80 pebble-individual concepts);
candidates/tick 43 -> 770; windowed p_new ~ 0.2 (quarter means
0.17-0.28), so c = log(1/0.2) ~ 1.6 nats; extractor channels per token:
pos_x, pos_y, speed, heading_cos/sin, lum, orient_cos/sin, size, warmth.

BIRTH. Two pebble-individual concepts A, B, retained stores nA = nB = 8,
collide on a confusion event (both beat novelty on one attended pebble;
this is common -- the audit's absorption data shows same-kind candidates
routinely co-score). Merge refuses (audit: median between-individual
Lambda far above the boundary; the divergence is carried by position).
Per-edge ledger:

- Shared channels (size, warmth, lum, speed ~ 0; take 4-5): presence
  pooling gain per always-present channel = log(nA+1) + log(nB+1) -
  log(nA+nB+1) = 2*log 9 - log 17 = +1.56 nats; value pooling gain
  (split pays the vague birth prior's base-measure price for its first
  datum twice, pooled pays it once and scores the second group under an
  informed Student-t; at R_f/sigma_f ~ 30 the first-datum swap alone is
  ~ log(0.28 * 30) ~ +2.1) -> roughly +3 to +4 nats per shared channel.
  Gain_shared ~ 4.5 channels * ~3.5 ~ +15 nats.
- Divergent channels (pos_x, pos_y, orientation; pebbles sit ~tens of
  units apart at sigma ~ 2): pooling pays Student-t tail costs of tens
  of nats -> lambda_f >> 0; Gain_override ~ +30 or more.

Verdict: kind beats flat by 15 - 1.6 - eta ~ +12 nats; kind beats pool
trivially (Gain_override >> 2c). P_pebble is born with core edges
size/warmth/lum/speed rebuilt over the 16 pooled records; A and B keep
only their position/orientation edges (thin children).

GROWTH. Every subsequent attended pebble stabs P's core; nu_P scores
log p_new + LLR_core ~ -1.6 + (4 channels * ~+3.5) ~ +12.4 versus root
novelty at -1.6: new pebble individuals are acquired as children of P
from then on, born with ~4 edges. The ~78 pre-existing pebble roots are
adopted one by one as they co-activate with the family (Gain_shared > 0
suffices; no new node, no scan): sweep rate = their co-activation rate.
Monitor bifurcations of a pebble child (audit: ~20% of concepts are
bifurcation-minted) birth SIBLINGS under P, not new roots.

END STATE: 1 pebble kind + ~80 surviving thin pebble children; repeated
for the 13 kinds: top stratum ~ 13 cores + a decaying tail of unswept
stragglers.

SCAN EFFECT AT N = 800. Today: 770 candidates verified per tick, linear
in N, throughput 65 -> 5 t/s. With the hierarchy: verify 13 kind cores
(cheap: 4-6 core edges each); typically one core's bound beats the
incumbent (cross-kind cores separate on size/warmth/lum ranges); descend
into its ~62-80 children through the kind-scoped per-type interval trees
-- each child's individuating postings (pos_x, pos_y) have positive
intervals a few sigma wide, so a token's position stabs O(1) children.
Exact verifications per token ~ 13 + O(1)-to-5, i.e. ~ 20 versus 770
(~40x), and CONSTANT in the number of individuals: N grows with arrivals
but the top stratum grows with KINDS. Per-child verification is also
cheaper than today's per-concept cost because LLR_core is computed once
per kind and shared (children add only override/residual terms).

==========================================================================
## 5. The retrieval bound, precisely
==========================================================================

INDEX EXTENSION (a cache of quantities the edges already define, per the
E9 doctrine). Each internal node P carries:

- Its own core postings: exact, as any concept (3.4 unchanged).
- Per type f appearing on any descendant override/residual edge: a HULL
  posting = the smallest interval containing all descendants' positive
  intervals for f, with hull sup-gain = max over descendants of that
  type's net sup-gain g_e^max. Within the kind, children's postings
  live in kind-scoped per-type interval trees (the same machinery one
  level down).
- Scalars: Amax(P) = max over descendants of A_C^+; priormax(P) = max
  over descendants of the tempered prior term (bounded by Delta_max of
  3.1, so this max is tight).

SUBTREE BOUND. For token g:

  UB(P; g) = sum over stabbed CORE types of w_f(G) * g_core^max
           + sum over stabbed HULL types of w_f(G) * g_hull^max
           + A_P^+ + Amax(P) + priormax(P) + slack

ADMISSIBILITY: for any descendant C, every present term of C is either a
core term (bounded by the core sup-gain, which C inherits) or an
override/residual term (bounded by the hull sup-gain since C's posting
interval is inside the hull and its sup-gain <= the max); a present edge
not stabbed has net gain <= 0 by the positive-set property (dropped,
conservative); absent terms are bounded by A^+ scalars; the prior by
priormax; 0 < w_f <= 1 only shrinks positive gains. This is exactly the
3.4 admissibility argument plus one max over members -- hull dominance
holds by construction.

DESCENT RULE. Verify top-stratum nodes (kind cores + roots) in bound
order; descend into a kind only while UB(P; g) exceeds the best exact
score (seeded, as today, by the novelty score and fast-path exacts);
inside a kind, stab the kind-scoped trees and verify children in bound
order with the shared-core partial sum reused. Enumeration stops when
the next bound falls below the incumbent. The argmax returned is the
true argmax at any staleness -- WHO changes, WHAT wins does not.

MAINTENANCE. Refresh-on-sculpt extends upward: a child sculpt that
pushes a posting outside the parent hull widens the hull transactionally
(O(depth) amortized; hulls only widen on growth, shrink lazily on decay
like all postings). Hoist/adopt/dissolve rebuild the touched hulls in
the same transaction as their posting moves. No query ever sees a stale
hull on the widening side, so no silent miss.

COMPLEXITY CLAIM (with its honest conditions, in 3.5's own style). Per
token per type: one stab of the top-stratum tree O(log E_top + R_top)
plus, per descended kind, one stab of its scoped tree. Total per-token
verification work:

  O( K_top + sum over descended kinds P of (d_core(P) + k_hit(P) * d_ov) )

where K_top = kinds + unadopted roots, k_hit = children whose bound
survives. Under realized stratification -- cross-kind cores
discriminable (positive-interval overlap between different kinds' cores
small) and sibling residual positive-interval overlap <= 1/f (spec 3.5's
own condition, here naturally supplied by individuating channels like
position) -- this is O(m (log E + f log_f N)) with f the realized
branching factor, and in the two-level OW case ~ 13 + O(1) versus the
measured 770 at N = 800. WORST CASES, honestly: a world with no pooling
structure never forms kinds and stays at the declared Theta(N)
exact-argmax bound (3.5: sublinearity is a property of the ontology --
this mechanism is precisely what makes the ontology acquire that
property when the world has it); indistinguishable siblings (no
individuating channel) make within-kind descent O(children of that
kind) = O(N/kinds) -- still a 13x cut in OW; and the pre-hoist transient
is O(N), bounded by hoist latency = one confusion event for strong pairs
(Section 4) plus at most one episode (event-driven commit), the same
latency form 3.5/8.4 already state.

==========================================================================
## 6. Implementation sketch against src/
==========================================================================

- graph.py: Concept gains parent_id (Optional[int]) and children
  (list[int]); Ontology.resolve extended so merge aliasing re-keys is-a
  links on BOTH sides (the BUG-12 lesson, applied on day one);
  live_roots() helper for the top stratum.
- merge.py: _log_ml refactored to also return the per-type components
  (it already iterates types; keep the dict instead of summing);
  _lambda_records returns (Lambda, {ftype: lambda_f}); merge_verdict
  becomes the three-way argmax of 2.2 (S_pool/S_flat/S_kind with node
  counts and c_v; existing Hysteresis/PairHysteresis reused, caching
  per-edge sums incrementally); new found_kind(a, b, per_edge) builds P
  by replaying pooled records per pooling-favored edge (reuse
  _pool_ng_group and _floor_sigma2), moves edges, sets is-a, writes
  provenance tags, does index/ledger bookkeeping (N1~ increment);
  adopt(c, p, per_edge) for the zero-new-node variant.
- matching.py: Matcher caches LLR_core per (kind, token) and scores
  children as core + override/residual deltas; interpretations() adds
  nu_P per stabbed kind core (prior = novelty prior, likelihood =
  LLR_core); candidate enumeration goes two-level. The reference
  full-scan stays available as the exactness shadow (verify WHO/WHAT
  invariance on sampled ticks).
- acquisition.py: acquire_child_concept(token, kind_id, ...) = row-5
  birth restricted to non-core present types + is-a link; escape_locus
  gains the override-edge rung driven by the journaled per-(child, type)
  lambda_f flip (2.5).
- learner.py: episode-commit hook runs pending three-way re-decisions
  (with the journal, where 8.4's check already conceptually lives);
  update routing sends sculpts to the most specific edge on the path.
- monitors.py: bifurcation of a child creates a sibling under the same
  parent; shadow construction unchanged (records live on children).
- analysis.py / metrics: n_kinds, n_roots (top-stratum size),
  kind_purity and kind-stratum ARI (instance -> ancestor-kind clustering
  vs ground-truth kinds), core_commit_share, override edges per child,
  adoption_count, kind_churn (adoptions + evictions + dissolutions per
  1k), exactness-shadow mismatch count.

Estimated scope: ~600-900 lines touched/added; no change to edges.py
scoring primitives, backgrounds, contexts, or prediction selection.

==========================================================================
## 7. New failure modes, and how our metrics detect them
==========================================================================

1. WRONG-KIND ADOPTION (absorption, one tier up). Contaminated child
   stores (the round-3 absorption defect) could pull cross-kind
   concepts into a kind via polluted shared channels, locking
   contamination into the core. DETECT: kind_purity (majority
   ground-truth kind over descendants' commits) and kind-stratum ARI --
   the currently-noise OW kind ARI (~0.04) becomes the primary A-6
   success metric and must rise toward the GC band; inverse purity of
   parent nodes; cross-kind adoption count against harness ground
   truth.
2. HULL ROT / UNSOUND PRUNING (implementation, not architecture). A
   stale hull silently prunes the true winner -> spurious acquisition.
   DETECT: exactness shadow -- periodic full-scan argmax on sampled
   ticks must match the descended argmax with mismatch rate exactly 0;
   any nonzero count is a bug gate, per the mission's bug-first rule.
3. CORE STARVATION BY OVERRIDE CREEP. If override earning is too eager,
   commits route to child edges, the core decays, kinds dissolve, scan
   cost reverts. DETECT: core_commit_share per window (should be stable
   and high for static channels); override edges per child (should
   plateau near the true individuating-channel count, ~2-4 in OW);
   dissolution count.
4. KIND CHURN (hoist/dissolve or adopt/evict oscillation). DETECT:
   kind_churn per 1k falling over the run; fresh-evidence violations
   loggable directly from provenance tags (count must be 0).
5. PREMATURE TINY KINDS from one lucky refusal between small stores
   (Section 4 shows first-event firing is possible by design). Mostly
   benign (the kind grows by adoption) but a wrong tiny kind wastes a
   node. DETECT: kind size histogram mass at size 2 over time; kinds
   per true kind (kind-tier fragmentation ratio) -- should approach 1.
6. STRAGGLER ROOTS. Adoption reaches only concepts that co-activate;
   rarely re-attended individuals linger in the top stratum and keep it
   growing. DETECT: n_roots trend must flatten (this, with candidates/
   tick, is the headline A-6 knee); mean candidates/tick must show the
   knee the round-3 audit says is missing (43 -> 770 linear must bend).
7. PRIOR/LEDGER DRIFT AT THE KIND TIER. nu_P shares the novelty ledger;
   if kind cores make novelty too cheap (every new individual wins
   nu_P), p_new could be held high by genuine arrivals -- which is
   correct (OW's world HAS a high arrival rate) -- but ledger Z now
   includes thin children. DETECT: p_new trajectory vs the harness's
   true arrival rate (they should track, the mission's own creation-
   rate criterion); concepts per attended individual staying ~<= 1.

Failure modes this mechanism does NOT address (scope honesty): the
context-tier explosion (A-2/BUG-11/BUG-12) is untouched; the absorption
complex is only partially mitigated (the kind verdict gives absorb-vs-
bifurcate a third, correct outlet, but the localized-prior form remains
the author-facing issue); GC seed fragility is orthogonal.

==========================================================================
## 8. Constraint compliance checklist
==========================================================================

- No tuned thresholds / magic numbers: prices are c_v = log(1/p_new) -
  log(1+|v|/v0) per node (existing ledger + valence unit); dead zones
  are the self-measured eta (existing); all other decisions are argmax
  signs of closed-form Bayes factors.
- Acquisition-as-comparison: kind birth is a three-way argmax against
  the status-quo and pooled hypotheses on identical record evidence;
  new children arrive through the standard matching argmax against the
  reserved root-novelty hypothesis (nu_P is itself a reserved generative
  hypothesis: exactly the structure child acquisition would create).
- Inheritance semantics: children inherit parent structure via is-a
  (unsculpted) links; recognition returns the most specific supported
  node; updates land on the most specific existing edge; overrides are
  earned by per-edge divergence argmax on the child's own observations.
- Individuals survive: hoisting moves shared edges up and never removes
  a child node; instance records stay on children; merge still exists
  for true duplicates and still refuses distinct individuals.
- Online/incremental/bounded: event-driven at confusion events and
  episode commit; per-event cost is the incremental per-edge ledger
  update the merge test already pays; index maintenance O(d log E) +
  O(depth) hull propagation.
- No categorization-literature imports: every statistic is the spec's
  own conjugate marginal machinery (8.3) and novelty pricing (E4/5.3);
  the only "clustering" is the sign structure of pairwise Bayes factors
  at co-activation events.
