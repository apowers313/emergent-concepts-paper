# F2 (blind): Kind formation as the third verdict of the merge test
## Placement arbitration: hierarchical model selection priced by node count

Author: independent mechanism designer (blind to other F2 proposals).
Date: 2026-08-01. ASCII only.

Evidence base read: mission-brief.md; architecture-spec.md sections 1, 3.1,
3.4, 5, 8.3, 8.4 (plus 3.5, 4.1-4.3, 8.5 for load-bearing cross-references);
round3-audit-metrics.md and round3-audit-mechanism.md (A-6 sections);
emergent-concepts.tex sections "Concept Abstraction, Hoisting, Inheritance"
(sec:abstraction), "Iterative / Recursive Abstraction", "Matching", and
"Prediction"; src/ (graph.py, matching.py, merge.py signatures).

--------------------------------------------------------------------------
## 0. Diagnosis and principle
--------------------------------------------------------------------------

The round-3 evidence says the concept tier is CORRECT at the individual
granularity and STERILE above it. In ObjectWorld the learner acquires ~one
concept per distinct individual (778-803 for ~1400 individuals, ratio 0.56),
correctly REFUSES to merge distinct individuals, and predicts well -- but
candidate scan cost tracks N linearly (43 -> 770/tick), kind ARI is noise
(~0.04), and nothing bounds N.

Look at what the system does on every pebble encounter today. A pebble token
co-activates dozens of pebble-individual concepts (they all beat novelty --
that is why confusion events fire constantly). The 8.3 merge test runs, and
its per-feature conjugate marginals discover, every single time, that these
concepts AGREE on warmth, speed, orientation, size-range, texture-like
channels and DISAGREE on position and exact per-individual values. The
verdict is SPLIT (correct), and the agreement evidence -- whole nats of
per-type pooling gain -- is thrown away. Thousands of times per run.

PRINCIPLE: the evidence the merge test discards on every SPLIT verdict is
exactly the marginal-likelihood support for a shared parent. Merge's binary
question ("one node or two?") is the wrong hypothesis space: the missing
option is "two nodes UNDER a third that holds what they share." Price every
hypothesis by its node count times the same novelty cost log(1/p_new) that
prices all acquisition, run the same argmax on the same records, and the
kind node is born the moment the shared structure is worth more than one
novelty purchase. No clustering pass, no cutoff, no new constants: kind
formation is the merge test grown a third verdict.

This is also exactly what the tex asks for: "Co-activation during matching
leads to abstraction and is a different mechanism than reification"
(sec:abstraction). The trigger below IS co-activation during matching (the
confusion event), and the mechanism is distinct from 8.4 reification
(within-concept feature hoisting driven by sculpted pair wealth). Spec 3.5
already gestures at this ("co-stabbing IS co-activation... any persistently
co-stabbed set hoists after finitely many events, wealth crosses the reused
novelty cost log(1/p_new)") but only for index strata; this proposal makes
it the concept-graph mechanism, with exact founding states and semantics.

--------------------------------------------------------------------------
## 1. The evidence statistic: per-type pooling gain
--------------------------------------------------------------------------

All quantities below already exist in merge.py's Lambda machinery; the only
change is keeping the PER-TYPE decomposition instead of summing it away.

For a feature type f and a multiset D of retained instance records (the
type-f column: presence flags and values), define the conjugate log
marginal likelihood exactly as 8.3 pins it (birth-table priors, innate
Beta(1,1), declared novelty value prior (mu0 uniform over R_f, kappa0 = 0,
alpha0 = 1/2, beta0 = sigma_f^2), beta floor at each step; first datum
priced at the base measure 1/R_f):

  log ML_f(D) = log-Beta-binomial(presence column; innate (1,1))
              + prequential Student-t chain over the value column
                (= merge.py _log_beta_binomial + _value_chain)

For two record sets D_A, D_B define the POOLING GAIN of type f:

  delta_f(A, B) = log ML_f(D_A u D_B) - [log ML_f(D_A) + log ML_f(D_B)]

Sign semantics (standard conjugate Bayes-factor behavior, no tuning):
- Children AGREE on f (same distribution): delta_f > 0, growing roughly
  like (1/2) log n with record count (pooling is rewarded).
- Children DIVERGE on f (means separated by many predictive sd):
  delta_f < 0, growing linearly in n times the squared separation
  (pooling is punished hard).

The same construction applies verbatim to every edge species with a
conjugate marginal: transform outcome channels per (context, type) (the
transform_outcomes column of InstanceRecord -- the 8.3 evidence basis
already spans behavior), and relation/count evidence where records carry
it. "Feature type" below means any such per-type column.

The existing 8.3 statistic is recovered as Lambda = -sum_f delta_f: nothing
about merge changes; we simply stop collapsing the vector to a scalar.

--------------------------------------------------------------------------
## 2. The comparison: placement arbitration at confusion events
--------------------------------------------------------------------------

TRIGGER (unchanged from 8.3): a confusion event -- one token on which two
structures U and V both individually beat the novelty score -- plus the
near-spawn test (spawn vs argmax runner-up). No new trigger machinery, no
idle scans; capacity scales with the confusion rate exactly as 8.3 argues.
In an individual-resampling world same-kind individuals co-beat novelty on
essentially every encounter, so the trigger fires precisely where kinds are
needed, at exactly the rate they are needed.

HYPOTHESIS SET AND PRICES. Let c = log(1/p_new) - log(1 + |v|/v0) (the 8.3
structural price, valence-shifted the same way theta_m already is), and let
eta be 8.3's self-measured hysteresis (running mean absolute per-encounter
increment of the pair statistic). Every hypothesis is priced ONLY by its
change in node count times c. Normalizing so SPLIT (status quo) scores 0:

  score(SPLIT)  = 0                                  (delta nodes  0)
  score(POOL)   = sum_f delta_f            + c       (delta nodes -1)
  score(HIER)   = sum_f max(0, delta_f)    - c       (delta nodes +1)

POOL vs SPLIT reduces EXACTLY to the existing 8.3 rule: POOL > SPLIT iff
sum_f delta_f > -c iff Lambda < theta_m. So this is a strict generalization
of the shipped merge test -- the binding author ruling is satisfied because
the kind node earns its existence inside the same
comparison-against-competing-hypotheses argmax that already governs
merge, scored on the same retained records, with the same price and the
same hysteresis band (act only when the winner beats the runner-up by
> eta; fresh-evidence rule via action-provenance tags prevents cycles,
exactly as in 8.3).

HIER's likelihood term is exact, not heuristic: under the per-type
factorization that 8.3's ML already uses, the maximum-likelihood placement
of each type is independent, so log ML_hier - log ML_split =
sum_f max(0, delta_f) with shared set S = {f : delta_f > 0}. HIER wins
against SPLIT iff the shared structure is worth more than one novelty
purchase (plus eta); it wins against POOL iff the divergence penalties
avoided, sum_f max(0, -delta_f), exceed 2c -- i.e. the individuals are
genuinely distinct. Both conditions are computed, not tuned.

TWO ADDITIONAL PLACEMENTS when one side of the pair already has hierarchy
(U is a kind P, or has parent P):

  score(ADOPT O under P) = sum_{f in S_P} max(0, delta_f(D_O; D_P,fam))
                                                     (delta nodes  0)
  score(INTERMEDIATE parent over O and child C, under P)
        = sum over f NOT already hoisted to P of max(0, delta_f(O, C)) - c
                                                     (delta nodes +1)

where D_P,fam is the family-pooled evidence behind P's edges and S_P is
P's edge set. ADOPT creates no node, so it pays no c: an orphan joins an
existing kind whenever pooling its agreeing types with the kind's edges
gains more than eta (types where the orphan diverges contribute 0, not a
penalty -- the orphan keeps them as overrides; see Section 4). A new
INTERMEDIATE level must be funded ONLY by residual shared structure:
types already hoisted to P contribute identical terms to both sides and
cancel exactly. This one cancellation is the anti-stacking theorem
(Section 6).

Note the degenerate-shape exclusions are decided by the same argmax, not
by rules: a new parent over {O, P} whose shared set equals S_P has the
same likelihood as ADOPT but one more node, so ADOPT dominates it; a
parent with a single child has the same likelihood as the flattened node
with one fewer node, so it never wins and, if left behind by later
ejections, is FLATTENED by a re-run of the same test (Section 6).

VERDICT = argmax over the offered placements; SPLIT wins ties and
sub-eta margins (no action). Everything is journaled and invertible
(E7): hoists move edges, they never destroy them, so a flatten retracts
cleanly.

INDIVIDUALS SURVIVE by construction: HIER and ADOPT are additive -- both
children keep their nodes, their instance records, their tracks, their
ledger entries, and their divergent edges. POOL remains available and
remains correctly refused for distinct individuals (its price did not
change). Nothing in this mechanism deletes a concept.

--------------------------------------------------------------------------
## 3. Founding states (exact, from the children's posteriors)
--------------------------------------------------------------------------

When HIER wins for (A, B) with shared set S = {f : delta_f > 0}:

1. Node P is created with an is-a edge to each child (child.parent_id = P;
   P.children = [A, B]). Is-a edges are structural, not sculpted (tex
   line: "inheritance relationships are not sculpted").
2. For each f in S, P's edge is founded as the POOLED posterior over the
   union of the children's retained records -- 8.3's merge mechanics
   applied per-edge:
   - presence Beta: (1,1) + pooled presence/absence tally (innate counted
     once);
   - NG: replay of the VERBATIM tex update from the declared novelty value
     prior (mu0 uniform over R_f, kappa0 = 0, alpha0 = 1/2,
     beta0 = sigma_f^2) over the pooled values, beta floor after every
     step;
   - provenance: Beta counts add with the innate counted once
     ((c_P, d_P) = (c_A + c_B - 1, d_A + d_B - 1)), consistent with 8.3's
     "Beta counts add per shared edge".
   The founded edge IS the winning hypothesis's posterior -- the same
   acquisition identity as birth-table row 5 ("the acquired structure IS
   the winning hypothesis's posterior"), which is what makes this an
   acquisition in the spec's sense rather than a clustering artifact.
3. Children's edges for f in S are HOISTED: removed from the child
   (journaled, invertible -- the same move 8.4 makes for part-concepts),
   so the child now inherits f from P. Children KEEP every edge with
   delta_f <= 0: these are the override edges, born as what they already
   were (the child's own posterior). No re-founding, no discount constant
   (the rejected discounted-copy design of 1.3 stays rejected).
4. Transforms: per (context, type) with pooled-vs-split gains > 0 over the
   transform_outcomes columns, the transform hoists to P keyed the same
   way (presence Beta pooled, channel NGs replayed); divergent transforms
   stay on children. A child with no transform for (K, type) inherits
   P's.
5. Ledger: P's creation is a standard acquisition -- concept-ledger entry,
   first attendance, N1~ increment (E4). Additionally P opens a
   CHILD-SCOPED novelty sub-ledger (n~_P, N1~_P) over its children, with
   the hierarchical smoothing form the spec already uses one level up
   (4.1): p_new(P) = (N1~_P + 2*p_new)/(n~_P + 2). No new formula
   species.
6. Instance records: P stores NONE of its own. Its evidence is always the
   union of its descendants' records (computed lazily for placement
   tests). No double storage, no double counting.
7. Retrieval index: P's shared edges post like any edges; children's
   hoisted postings are removed. Per family, cache U_P = max over
   children of (sum of positive LOCAL sup-gains) and the prior sup --
   maintained refresh-on-sculpt exactly like B_C (3.4). This is what
   makes the scan bound of Section 5 admissible.

When ADOPT wins for orphan O under P: O.parent_id = P; for f in S_P with
delta_f(D_O; D_P,fam) > 0, O's edge is folded into P's (counts add, NG
replayed over the union) and removed from O; O keeps the rest as
overrides. Node count unchanged.

When nu_P wins matching (Section 5), the new child is born directly under
P: birth-table row 5 RESTRICTED to the residue -- edges only for present
types with no active edge anywhere on the inherited chain; everything
else is inherited. No override edges at birth: overrides are EARNED
(Section 4).

--------------------------------------------------------------------------
## 4. Inheritance and override at update time
--------------------------------------------------------------------------

EFFECTIVE STRUCTURE of a concept C = the union up the is-a chain, nearest
edge wins per type: E_eff(C) = local edges of C, plus parent edges for
types C lacks, recursively. Matching scores E_eff; the tex's inheritance
semantics ("children inherit the contexts, feature groups, and transforms
of their parents... children can override") verbatim.

UPDATES LAND ON THE MOST SPECIFIC EXISTING EDGE: on a committed match to
C, each observed type f sculpts the edge that E_eff(C) resolved for f --
C's own edge if present, else the nearest ancestor's. So kind edges keep
learning from every family member (the kind's distributions stay honest),
and child overrides learn only from their own individual. Journaled per
(chain, structure) as today; inversion unchanged.

OVERRIDE ACQUISITION IS A COMPARISON, NOT A THRESHOLD: for child C and
inherited type f, the journal already accumulates C's own observations of
f (they are C's instance-record column). Define
delta_f(C vs P) = log ML_f(D_C u D_P-fam-minus-C) - [log ML_f(D_C) +
log ML_f(D_P,fam minus C)], evaluated incrementally at episode commit for
types the episode touched (O(touched types), bounded). C earns an
override edge -- founded as the conjugate posterior of C's OWN column,
replayed from the declared prior -- exactly when delta_f < -eta_e, i.e.
when C's observations are better explained as their own sample than as
draws from the inherited distribution (the constraint's wording, given
operational form). The override retracts (re-inherits, journaled) when
delta_f > +eta_e. eta_e is the same self-measured hysteresis species as
8.3's eta (running mean absolute per-record increment), so there is a
dead band with no constant in it. Because an override is a tier-1 edge,
it carries no certificate and needs none (5.3): its influence is bounded
by w_e and it is self-correcting.

CONTEXT TIER: context-side keys (member ladders, pooled relation edges,
priming crit(K->C)) resolve UP the is-a chain to the most specific key
present, mirroring edge lookup: a context holding a ladder for
pebble-kind counts any pebble-child instance as a member. New context
structure is acquired at the level recognition committed (kind-level
commits build kind-keyed ladders). Payoff beyond A-6: kind keys survive
individual churn, which directly attacks the BUG-12-shaped membership
rot that the round-3 audit shows feeding the OW context explosion --
contexts keyed to kinds re-match across individuals instead of dying
with them.

PREDICTION: transform lookup for (C, K, type) walks up the chain to the
most specific transform. The fallback ladder of 7.2 acquires an implicit
rung -- "ancestor's transform" -- between the concept's own and the
existing fallbacks, with no ladder change needed: it is just E_eff
applied to transforms. A NEVER-SEEN pebble individual predicts with
pebble-kind transforms from its first tick: bold instead of persistence.
This is the tex's transfer claim made measurable (Section 8, metric M5).

MONITORS AND BIFURCATION: a child's challenger set naturally includes its
parent (= "I am some pebble, not this one") and the shadow. When a
bifurcation fires on a child, the shadow shares all inherited evidence
with the incumbent (those terms cancel in W, as the F1-A audit observed
for shared context evidence), so the certificate is earned on the LOCAL
divergence -- and the new concept is born as a SIBLING under the
incumbent's parent (its evidence on inherited types is the family's, by
construction). Bifurcation stops minting roots; ~20% of OW's final
concepts were monitor-minted roots in round 3, and under this rule they
land inside families instead of inflating R.

--------------------------------------------------------------------------
## 5. Matching over the hierarchy, and the scan-cost bound
--------------------------------------------------------------------------

SCORE FACTORIZATION. For child C under parent P:

  w(g, C) = prior_C [+ priming] + LLR_P(g) + LLR_loc(C; g) + count/rel

where LLR_P is the shared-edge part (computed ONCE per family per token)
and LLR_loc sums only C's local (override + residue) edges, including
the absent terms for local edges, with the co-absence weights of 3.2
computed against the family-resolved absent set. Correctness: E_eff
partitions each concept's active edges into (shared, local), so this is
the exact 3.1 sum, reassociated.

TWO-PHASE SCAN with admissible family bounds (pure 3.4 discipline):

  Phase 1: score all ROOTS (kinds and orphan individuals) exactly, plus
  the global novelty hypothesis nu. R = number of roots.
  Phase 2: for each root P in descending score order, expand its family
  iff  bound(P) = sup-prior_P,fam + LLR_P(g) + U_P  exceeds the current
  best exact score; expansion scores each child's LOCAL terms only.
  U_P = cached max over children of the positive local sup-gain sum
  (Section 3.7); sup-prior spread is bounded by Delta_max (3.1). Every
  dropped child's true score is <= the bound (local edges not stabbed
  have g_e <= 0; absence terms <= A_C,loc^+ analog), so the argmax
  returned is the TRUE argmax over all N concepts union novelty --
  exactness preserved, the index changes who is examined, never what
  wins.

HIERARCHICAL NOVELTY. Alongside global nu, each EXPANDED family P offers
nu_P = "a new child of P": likelihood = LLR_P(g) (the shared part is
explained; the local residue is identically 0 by the symmetric
construction, exactly like global nu), prior = log p_new(P) from the
child sub-ledger (Section 3.5). When nu_P wins, a new individual is
acquired ALREADY PLACED in its kind -- acquisition cost localizes, and
new arrivals never pass through the root tier at all. When the best node
overall is P itself (no child's local evidence and no nu_P beats it),
recognition commits at the KIND: "a pebble, not any known one, and not
confidently a new one" -- the most-specific-node-the-evidence-supports
semantics, with the kind-vs-children activation gap as the measurable
Rosch discontinuity. Kind-level commits sculpt kind edges only
(Section 4).

COMPLEXITY CLAIM. Per token, score work is

  O( R * d-bar  +  sum over expanded families of |children| * d_loc-bar )

with exactness unconditional. CONDITION (stated per 3.5's honesty rule --
sublinearity is a property of the realized ontology): if orphans are
adopted within O(1) confusion events of their kind's birth (Section 7
argues one encounter each) and sibling local structure stays small
(d_loc-bar ~ a few override edges; residual sibling positive-set overlap
low so typically one family expands), then R tracks the KIND count K
plus the adoption-latency backlog, and per-token cost is

  O( K * d-bar + (N/K) * d_loc-bar )   at one level (balanced families),

i.e. the N-dependence drops from slope d-bar per concept to slope
d_loc-bar / 1 per concept ONLY inside the single expanded family --
against flat Theta(N * d-bar) today. Recursive levels, when funded
(Section 6), give the O(m (log E + f log_f N)) shape 3.5 already claims
with f = realized branching. Without the conditions, transient O(N),
bounded by adoption latency exactly as 3.5 bounds it by abstraction
latency. Memory stays O(N) -- individuals are retained deliberately;
forgetting/starvation (8.2) still owns memory, this mechanism owns SCAN.

--------------------------------------------------------------------------
## 6. Anti-stacking without a threshold
--------------------------------------------------------------------------

Three structural facts, none a tuned constant:

1. CANCELLATION FUNDS EACH LEVEL SEPARATELY. In the INTERMEDIATE
   hypothesis, types already hoisted to an ancestor contribute identical
   terms to both sides of the comparison and cancel exactly. A new level
   is paid for ONLY by pooling gains on structure not yet captured above
   it, and must clear the full price c + eta. Total available funding is
   finite (bounded by the total pooling gain over the feature vocabulary
   at the retention-bounded record depth, itself bounded because decay
   contracts counts to ~n_max = 1/(1-rho_ret)); each level burns
   >= c + eta of it. Depth is therefore bounded by an EMERGENT ratio
   (total shareable structure / novelty cost), reported, never set.
2. DOMINATED SHAPES NEVER WIN. A parent duplicating an existing kind's
   shared set loses to ADOPT (same likelihood, one more node); a
   single-child parent loses to the flattened node (same likelihood, one
   more node). The argmax excludes them without a rule.
3. REVERSIBILITY WITH FRESH-EVIDENCE PRICING. FLATTEN (dissolve P,
   returning hoisted edges to children -- exactly invertible from the
   journal) is decided by re-running the same placement test at the
   family level when accrued evidence could flip it (8.3's re-decision
   economics: |score gap| < fresh-evidence magnitude on the eta scale).
   Hoist/flatten pairs obey the 8.3 fresh-evidence rule through the
   action-provenance tags (E8), so cycles consume new encounters with
   fixed-sign expected drift and terminate almost surely -- the same
   argument that closes split/merge cycles.

Note that LEGITIMATE kinds-of-kinds (e.g. a "creature" parent over
grazer-kind and mimic-kind, funded by shared motion transforms) are
allowed and desirable -- this is the tex's iterative abstraction. The
mechanism does not cap depth; it prices it.

LEDGER FEEDBACK: each HIER pays into N1~ like any acquisition, nudging
p_new up and hence c up -- kind formation is self-damping during its own
burst (the mirror of 8.3's procyclical coupling, and in the helpful
direction here: the first kinds are cheapest, later marginal ones face a
higher bar). Flatten does the 8.3-style re-accounting in reverse.

--------------------------------------------------------------------------
## 7. Worked example: ObjectWorld pebbles, measured numbers
--------------------------------------------------------------------------

Setting (round-3 measurements): ~80 pebble-individual concepts among
N ~ 800 total (778-803) for 13 kinds; OW channels per token: pos_x,
pos_y, speed, heading_cos, heading_sin, lum, orient_cos, orient_sin,
size, warmth (10 value channels); p_new quarter means 0.17-0.28 -- take
p_new = 0.20, so c = log(1/0.2) = 1.61 nats (valence 0); eta measured in
the 0.3-0.5 band in prior runs.

STEP 1 -- first HIER. Two pebble individuals A, B, ~20 retained records
each, co-beat novelty on a pebble token (this is the median OW confusion
event; between-individual merge score already sits far above theta_m).
Per-type pooling gains:
- Agreeing channels (warmth identical for the kind; speed = 0; orient_*
  static; lum in the pebble band): delta_f ~ +(1/2) log(pooled n) +
  presence-Beta gain ~ +1.0 to +1.5 nats each. Say 5 channels ~ +6.5
  total = sum max(0, delta_f).
- Divergent channels (pos_x, pos_y distinct locations; per-individual
  exact size/lum offsets at tight posteriors): delta_f strongly negative,
  order -(n/2)*(separation/scale)^2 ~ -10 to -30 nats each; say -40
  total.
Scores: SPLIT = 0; POOL = 6.5 - 40 + 1.61 = -31.9 (refused -- individuals
survive, as today); HIER = 6.5 - 1.61 = +4.9 > eta. HIER wins: pebble-kind
P born holding pooled warmth/speed/orient/lum-band edges (founding states
per Section 3); A and B keep pos/size/lum-offset overrides.

STEP 2 -- adoption sweep. Each of the ~78 remaining pebble orphans
co-beats novelty with P (or a child) on its next pebble encounter. ADOPT
score = sum over S_P of positive pooling gains vs the family evidence
~ +4 to +6 >> eta, node cost 0: adopted on FIRST post-birth confusion
event. Pebble encounters are a constant fraction of ticks, so the whole
family assembles within roughly one encounter-sweep of the pebble
population -- event-driven, O(per-event work) each, no pass. End state:
1 pebble kind + ~80 surviving children, each child carrying ~2-3 local
edges (pos_x, pos_y, size/lum offsets where earned).

STEP 3 -- new pebbles. A never-seen pebble arrives: Phase-1 roots score;
P's family expands; every child's overrides mismatch (their tight local
values are wrong for the new individual) while nu_P offers
LLR_P (~ +10-15 nats of shared-feature evidence) + log p_new(P). nu_P
wins: the new individual is born directly under P, at the child-scoped
novelty price, already predicting with pebble transforms (bold from tick
one). N grows, R does not.

SCAN COST AT N = 800. Today: ~770 candidates * ~10 active edges ~ 7700
edge-score units per token, growing linearly. Stratified (13 kinds + a
handful of not-yet-adopted arrivals ~ 18 roots; one family expanded,
mean family 800/13 ~ 62 children at ~3 local edges):

  Phase 1: 18 * 10 = 180 units;  Phase 2: 62 * 3 = 186 units;
  total ~ 370 units  ~ 21x less than flat, with the SLOPE in N now
  d_loc-bar inside one family instead of d-bar across all of N.

The mean-candidates metric should show a knee at first-kind formation
(first quarter) and then track K + backlog instead of N.

--------------------------------------------------------------------------
## 8. Implementation sketch against src/
--------------------------------------------------------------------------

- graph.py: Concept += parent_id: Optional[int], children: list[int],
  child-scoped ledger fields (n~_P, N1~_P; reuse AttendanceLedger's
  localized machinery, IC-16 clock). Ontology += live_roots(),
  family(cid), resolve unchanged; effective-edge resolver
  e_eff(concept, ftype) walking parent_id.
- merge.py: factor _log_ml to return the per-type vector (it already
  iterates per type); merge_verdict -> placement_verdict(U, V) returning
  SPLIT | POOL | HIER | ADOPT | INTERMEDIATE with the Section 2 scores;
  PairHysteresis reused as the eta source; apply_hier / apply_adopt /
  apply_flatten implementing Section 3 founding states, journaled;
  provenance tags extended with hoist/flatten/adopt actions
  (fresh-evidence rule reused).
- matching.py: llr() consumes e_eff; interpretations() becomes the
  two-phase scan of Section 5 with cached (LLR_P, U_P) per family and
  nu_P hypotheses for expanded families; n_candidates_scored logs
  (full_scores, local_scores) separately so the cost metric stays
  honest.
- acquisition.py: row-5-residue birth for nu_P children; bifurcation
  placement under the incumbent's parent (Section 4).
- learner.py: confusion-event hook calls placement_verdict instead of
  the two-way test; episode-commit hook runs the override
  earn/retract comparisons (Section 4) over journal-touched types.
- prediction.py: transform lookup via e_eff chain walk (most specific
  (C, K, type)).
- contexts.py: member/priming/relation key resolution up the chain
  (most specific key present).
- monitors.py: child challenger sets include parent; no boundary
  changes.
- analysis.py / harness: new metrics below.

--------------------------------------------------------------------------
## 9. New failure modes, and detection in our metrics
--------------------------------------------------------------------------

1. CONTAMINATED KINDS. The round-3 absorption defect (mixed-blob
   concepts, purity 0.849) feeds impure records into delta_f; a kind
   founded over a cross-kind pair then ADOPTS wrongly, and adoption
   cascades amplify one bad hoist. Detect: per-family child purity
   (majority ground-truth kind share among children) and family-level
   ARI (cluster = family) -- the existing kind-ARI metric re-based on
   families; alarm on families < 90% pure with >= 5 children.
   Cross-kind ADOPT rate from harness ground truth.
2. FUNCTIONAL LOSS OF INDIVIDUALS (over-hoisting / override
   starvation). If overrides are earned too slowly, children carry no
   discriminating edges and commits pile up at kinds -- individuals
   survive structurally but die functionally. Detect: parent-commit
   share (fraction of commits landing on non-leaf nodes) trending up;
   individual-level purity of leaf commits; per-child mean override
   count ~ 0 while family size grows.
3. HOIST/FLATTEN FLAPPING. Mirror of split/merge cycling. Detect:
   hoists reversed within horizon H (analog of the redundant-spawn
   rate), from provenance tags; should fall to ~0.
4. ADOPTION AVALANCHE (kind-level rich-get-richer). An early broad kind
   with wide pooled edges adopts everything; the localized prior then
   feeds it. Detect: family-size distribution vs ground-truth kind
   sizes (max family share); ADOPT margin distribution hugging eta.
5. SCAN-BOUND REGRESSION. High sibling override overlap or unbalanced
   families keep U_P large, bounds never prune, cost stays O(N).
   Detect: the mean-candidates metric split into (full, local) scores;
   no knee, or families-expanded-per-token >> 1; report realized
   branching factor and d_loc-bar (both EMERGENT/REPORTED ledger
   entries per 3.5).
6. LEDGER FEEDBACK ANOMALIES. Kind-birth N1~ increments during the
   adoption era could kick p_new; wrongly raising everyone's bar.
   Detect: p_new trajectory spike co-timed with hier events; creation
   rate of ROOTS (new metric n_roots) not falling despite hier
   activity.
7. MONITOR INTERACTION. Sibling-placed bifurcations that should have
   been roots (genuinely novel kind mistaken for a family member)
   would hide new kinds inside old families. Detect: bifurcation
   placement audit -- ground-truth kind of bifurcated children vs
   their assigned family.

Metrics to ADD to the harness: n_roots, n_kinds (non-leaf count), max
tree depth, family-size histogram, parent-commit share, per-family
child purity, cross-kind adopt count, hier/adopt/flatten event counts
per window, hoist reversals within H, (full, local) candidate scores
per tick. The existing headline metrics carry the success signature:
mean candidates knees then flattens; OW kind ARI (family-based) leaves
the ~0.04 noise floor; concept creation continues tracking arrivals
(individuals still acquired -- that is CORRECT); n_roots creation rate
falls toward the true new-KIND rate (~0 after warmup in OW).

--------------------------------------------------------------------------
## 10. Registry framing
--------------------------------------------------------------------------

FAMILY (mathematical idea): hierarchical model selection inside the
merge comparison -- per-feature-type conjugate pooled-vs-separate Bayes
factors, hypotheses priced by node-count times the novelty log-odds
log(1/p_new), is-a tree grown additively by an event-driven placement
argmax at confusion events, matching factored over the tree (shared
terms scored once per family, exactness kept via admissible family
bounds).

Distinct from: A-6 attempts based on offline clustering (violates the
comparison ruling), similarity thresholds (violates no-constants), or
merge-based pooling (destroys individuals). Reuses: 8.3's trigger,
records, prices, hysteresis, fresh-evidence rule; 8.4's hoist move;
E4's localized-ledger form; 3.4's bound discipline. New structure: is-a
edges, per-family caches (U_P), child-scoped novelty sub-ledgers, and
the placement argmax itself.

AUTHOR-FACING flags: (i) is-a edges and hoisting of edges between
concepts are tex sec:abstraction machinery, but the tex leaves the
formation trigger and pricing unstated -- this proposal supplies them
and needs a ruling; (ii) commit-at-kind semantics (recognition
returning a non-leaf) needs a ruling on how it interacts with tracking
(proposed: tracks stay child-level; kind commits sculpt kind edges
only); (iii) bifurcation-as-sibling placement is a change to 6.3's
birth locus and needs a ruling.
