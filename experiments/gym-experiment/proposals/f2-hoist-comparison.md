# F2-HOIST: Parent birth as a partial-pooling comparison
## (the third hypothesis in the 8.3 marginal-likelihood test)

Designer: independent (blind to other f2-* proposals). 2026-08-01.
Target: registry A-6 (no kind tier; sole owner of the remaining ObjectWorld
failures: unbounded N, linear candidate scan 43 -> 770/tick, fragmentation
vs 13 true kinds, kind ARI ~0.04).

Sources: architecture-spec.md sections 1, 3.1, 3.4, 5, 8.3, 8.4;
round3-audit-metrics.md / round3-audit-mechanism.md (A-6 sections);
emergent-concepts.tex sec:abstraction (lines 568-576), Matching (371-379),
Sculpting note on inheritance (388); src/ as of round 3.

--------------------------------------------------------------------------
## 1. Principle
--------------------------------------------------------------------------

Merge (spec 8.3) already runs a fair, reserved-mass comparison on every
confusion event: split (two nodes) versus pooled (one node), scored by
closed-form conjugate marginal likelihoods over the union of the pair's
retained records, decided at the novelty-priced boundary theta_m =
log(1/p_new) - log(1+|v|/v0) with self-measured hysteresis eta. For
distinct individuals of one kind, split correctly wins -- and the evidence
that made it win is then thrown away. That discarded evidence has a
definite shape: SOME channels wanted pooling (the kind-shared channels
kept losing cold-start and presence mass to duplication) and SOME channels
wanted splitting (the individual-specific channels). The mechanism below
makes that shape a third hypothesis in the SAME test:

  H_split  : the two structures stay fully separate            (status quo)
  H_pooled : one structure explains all records                (merge, 8.3)
  H_hier   : one PARENT holds the channels the records share;
             each child keeps only the channels that diverge    (NEW)

A kind node is born exactly when H_hier beats H_split by more than the
same structural price a new node always pays -- log(1/p_new) -- plus the
same hysteresis. No clustering pass, no cutoff, no new constant: the kind
EARNS its existence in the identical comparison-against-a-competing-
hypothesis form that gates every other node (binding author ruling), on
the identical evidence stream (retained records spanning features,
presence, and transform outcomes), at the identical boundary family.

Theory fidelity: the tex says "Co-activation during matching leads to
abstraction and is a different mechanism than reification" (line 570). A
confusion event IS co-activation during matching -- two concepts both beat
novelty on one token. So the trigger below is literally the tex's stated
abstraction trigger, given operational form; and it is disjoint from 8.4
reification (within-concept feature hoisting driven by sculpted pair
wealth), exactly as the tex requires. Individuals survive: hoisting moves
EDGES (journaled, invertible, like 8.4); it never moves or pools instance
records, chains, monitors, or ledger identities.

--------------------------------------------------------------------------
## 2. The comparison, exactly
--------------------------------------------------------------------------

### 2.1 Trigger (no new scan)

The trigger set is exactly spec 8.3's: a CONFUSION EVENT -- an instance on
which two structures both individually beat the novelty score -- plus the
near-spawn test against the argmax runner-up. Both structures may now be
individuals, a parent and an individual, two children of one parent, or
two parents. Test capacity therefore still scales with the confusion
rate; no idle scans, no O(N^2) pass. Pair state (cached Lambda, eta,
fresh-evidence bookkeeping) is the existing PairHysteresis machinery.

### 2.2 The three marginals

Evidence basis, unchanged from 8.3: the union of the pair's retained
instance records (for a parent: the union of its children's records, read
lazily -- parents keep no store of their own), spanning feature presence,
feature values, and transform outcomes, under BIRTH-TABLE priors (innate
Beta(1,1) presence; the declared novelty value prior of 5.2 with the noise
floor; verbatim tex updates with the beta floor, prequential chain rule).
src/merge.py's _log_ml already computes per-channel terms; we need its
per-channel decomposition kept separate rather than summed blindly.

For record groups R_A, R_B (children A, B) and channel c (a feature type's
presence+value pair, or a transform type's outcome pair -- one channel is
adjudicated as a unit):

  ml_pool(c) = log ML of channel c over R_A u R_B         (one chain)
  ml_split(c) = log ML of channel c over R_A
              + log ML of channel c over R_B              (two chains)

  log ML_split  = sum_c ml_split(c)
  log ML_pooled = sum_c ml_pool(c)
  log ML_hier   = sum_c [ logsumexp(ml_pool(c), ml_split(c)) - log 2 ]

The hier marginal places a UNIFORM prior (1/2, 1/2) over the two
structural placements of each channel (shared at the parent vs overridden
at the children) and marginalizes -- a proper Bayesian model average, not
a free per-channel maximization. The price of that flexibility is at most
log 2 = 0.693 nats per channel (reached when one placement decisively
wins), a constant DERIVED from the uniform structural prior, not tuned.
This is the only new number in the mechanism and it is a prior, not a
threshold.

### 2.3 The decision

Define, per pair, on the same cached/incremental footing as 8.3:

  Lambda        = log ML_split  - log ML_pooled     (8.3, unchanged)
  Lambda_hoist  = log ML_hier   - log ML_split      (NEW)

Verdict (three-way, replacing 8.3's two-way; theta_m and eta verbatim):

  MERGE  iff Lambda < theta_m - eta                  (8.3 unchanged:
         pooling wins the whole channel set; the GridCreatures route --
         interchangeable individuals -- is untouched)
  HOIST  iff Lambda >= theta_m - eta  AND  Lambda_hoist > theta_m + eta
         AND the pair are distinct top-level structures (see anti-
         stacking, Section 7, for what "distinct" costs at higher tiers)
  ADOPT  iff the pair is (parent P, top-level individual I) and
         Lambda_hoist > 0 + eta      (no new node is created, so no
         novelty purchase is charged; only the dead-zone hysteresis)
  EVICT  (reverse of adopt) iff for an existing (parent, child) the
         incremental membership advantage M_i (Section 4.3) < 0 - eta
  else   nothing (dead zone; cached, fresh-evidence rule applies)

Interpretation, symmetric with 8.3's: maintaining a parent node costs one
novelty purchase; hoist only if the realized likelihood advantage of
partial pooling over full separation exceeds that structural cost by more
than one typical fluctuation. High valence lowers theta_m and so inhibits
restructuring of high-stakes structure, exactly as it inhibits merge.
REVERSALS PAY WITH FRESH EVIDENCE: hoist/dissolve and adopt/evict pairs
are recorded in the action-provenance tag (E8, extended with values
"hoist"/"adopt"), and a reversal may be decided only on evidence accrued
after the earlier action -- the same cycle-termination argument as 8.3.

### 2.4 What the argmax structure guarantees

- Acquisition remains a comparison: the parent is the winning hypothesis
  of a three-way argmax over hypotheses scored on the same evidence, with
  the reserved side (H_split = "no new structure") holding exactly the
  status quo. No clustering pass, no cutoff.
- Individuals survive by construction: H_hier contains both children as
  live nodes; only H_pooled (merge) destroys a node, and it is gated
  exactly as before.
- The kind is additive structure: the hoist moves edges up and adds two
  inheritance edges; every child keeps its records, chains, monitor
  state, ledger entry, and id.

--------------------------------------------------------------------------
## 3. Founding states (birth-table extension rows; exact)
--------------------------------------------------------------------------

Row 7. PARENT (kind) concept, born from a HOIST verdict on children A, B.
The parent's structure IS the winning hypothesis's posterior:

- Channel adjudication at birth: channel c is SHARED iff
  ml_pool(c) >= ml_split(c) (the posterior argmax over the two placements
  inside the winning hypothesis; ties toward shared = bold). Otherwise
  OVERRIDE.
- For each SHARED feature channel c:
  - presence Beta = (1,1) + pooled presence/absence tally over
    R_A u R_B: (1 + k_pool, 1 + n_pool - k_pool).
  - NG = exact conjugate posterior of the declared novelty value prior
    (5.2) under the pooled values, obtained by replaying the VERBATIM tex
    update with the beta floor in (tick, chain) order -- byte-identical
    procedure to 8.3's merge mechanics ("NG rebuilt by replaying the tex
    update over pooled instances").
  - provenance weight: the children's provenance ledgers add (merge
    mechanics reused; the pooled evidence is the union of the evidence
    that set them).
  - The children's edges on c are REMOVED (moved up), journaled and
    invertible exactly like an 8.4 hoist. This is the tex line 571 hoist:
    "adding them to the new parent concept and removing them from the
    common concepts."
- For each SHARED transform channel: the (C,K)-keyed transform pools the
  same way ((C,K) becomes (P,K)); children's copies removed.
- For each OVERRIDE channel: no parent edge; children keep theirs
  untouched.
- Inheritance edges P -> A, P -> B: ordinary PresenceEdges born (2,1)
  (birth-table row 3). No new edge species.
- Parent instance store: NONE. Parent-level record evidence is the lazy
  union of children's stores (single storage; no duplication).
- Ledger: the hoist is a node creation -- on_created fires (N1~
  increment), the acquisition price log(1/p_new) having been paid inside
  the verdict boundary. A per-parent localized ledger (the E4 per-context
  localization species, keyed by parent id) starts empty and falls back
  to the enclosing scope exactly as the per-context ledgers do.
- Action-provenance: parent tagged created-by hoist with counterpart ids;
  children tagged adopted-by with the parent id and tick.

Row 8. FRESH CHILD of parent P (the hierarchical novelty route,
Section 5.2 below), born when the reserved "new child of P" hypothesis
wins the token argmax:

- node + inheritance edge P -> child at (2,1) + the instance record.
- NO feature edges of its own at birth: every channel is inherited. The
  winning hypothesis was "P's structure plus a fresh individual", and its
  posterior is exactly that: the record lands on the child; the founding
  datum sculpts P's shared edges (one sample, journaled); override wealth
  accumulators (Section 4.3) start from the founding datum's terms.
- Ledger: on_created against the per-parent ledger (localized novelty).

ADOPT verdict (no new node): inheritance edge P -> I born (2,1); I's
channels adjudicated exactly as in Row 7 against P's current shared set:
for each of P's shared channels where ml under P's chain beats I's own
chain, I's edge is removed (hoisted into P's pooled posterior by chain
replay); channels I holds that P does not are kept as overrides/private
edges. Journaled, invertible.

DISSOLVE (parent loses all but one child through evictions/monitors): the
journal restores hoisted edges to the last child, the inheritance edge
and parent are retired through the alias table (tex "edges are not
removed" preserved), and the per-parent ledger folds into the enclosing
scope by the same re-accounting as 8.3's merge decrement.

--------------------------------------------------------------------------
## 4. Inheritance and override at update time
--------------------------------------------------------------------------

### 4.1 Effective structure (read path)

A child's effective edge set for scoring is:

  E_eff(child) = own edges  UNION  { parent-chain edges on channels the
                                     child does not itself hold }

resolved by walking the parent chain (depth is small; Section 7). This is
the paper's structural inheritance verbatim: children inherit all parent
structure and override with their own edges. Transforms inherit the same
way: prediction looks up (child, K), then (parent, K), rung by rung,
before the 7.2 fallback ladder -- the most specific transform the
evidence supports.

### 4.2 Update landing (write path)

Updates land on the MOST SPECIFIC EXISTING edge. On a committed match of
a token to child i, for each present channel c:

- child holds an override edge on c  -> sculpt the override (tex update,
  beta floor, journaled). The parent is untouched.
- channel inherited from parent P    -> sculpt P's edge (one sample; the
  update is thereby shared with every sibling -- that is what structural
  inheritance is for), AND accumulate the child's override wealth:

    W_over(i, c) += log pred_local(x) - log pred_parent(x)

  where pred_parent = P's edge posterior predictive (Student-t), and
  pred_local = the prequential predictive of the child's OWN retained
  records on c (the shadow construction of 6.1: a virtual edge grown by
  chain rule from the child's record store; costs one NG replay step per
  commit, cached). Commits at the parent itself (Section 5.3) sculpt only
  parent edges and touch no child.

### 4.3 Override birth and retirement (no threshold)

An override edge on (i, c) is born when W_over(i, c) > 0 sustained beyond
the pair's self-measured hysteresis eta (same dead-zone species as 8.3):
the child's own observations then predict the child better than the
inherited distribution does -- the paper's "a child earns an overriding
edge only when its observations diverge from the inherited distribution",
as a posterior argmax with hysteresis, not a threshold. Founding state:
the conjugate posterior of the birth prior over the child's retained
values on c (exact; chain replay). After birth the comparison continues
(each commit still scores both predictives and updates W_over); if the
parent's predictive wins persistently (W_over < 0 - eta), the override
retires (journaled, invertible) and the channel re-inherits. The same
accumulator, aggregated over a child's inherited channels, is the
membership advantage M_i used by EVICT in Section 2.3.

--------------------------------------------------------------------------
## 5. Recognition: most-specific semantics and the hierarchical novelty
--------------------------------------------------------------------------

### 5.1 Candidates

Parents are ordinary concepts in the interpretation set. A child is
scored with E_eff(child) (Section 4.1). A parent is scored with its own
edges only. Terms for channels unknown to a hypothesis cancel against
novelty exactly as in 3.1 (open-world semantics unchanged).

### 5.2 The reserved hypotheses, now a ladder

For each parent P that survives candidate generation, ONE extra reserved
interpretation enters the token argmax:

  w(g, fresh child of P) = log p_new_P + LLR(P; g) + log(1 + |v|/v0)

where p_new_P is the per-parent localized novelty prior (per-parent E4
ledger; falls back to the enclosing scope when empty). Reading: on
inherited channels the fresh-child hypothesis prices the token by P's
posterior predictive (that is literally LLR(P; g)); on channels P does
not hold, the terms cancel against the flat novelty hypothesis (base
measure both sides). The flat novelty hypothesis w(g, nu) = log p_new +
valence remains, unchanged, for tokens no kind explains. This is
smallest-structure-first extended one rung: fresh-child (a node with NO
materialized edges) is a strictly smaller acquisition than an orphan
concept (a node with a full row-5 edge set), so the ladder order is
edge < transform < fresh-child < concept < context. Acquiring the 81st
pebble becomes cheap in evidence and in structure -- and it is still a
reserved-hypothesis comparison won in the argmax, never a default.

### 5.3 Most-specific commitment, and what it does to absorption

The argmax now realizes the paper's recognition story directly: children,
parents, fresh-child, and flat novelty compete; the most specific node
the evidence supports wins, and the activation gap between them is the
Rosch discontinuity the tex describes.

- Evidence individuates (override channels visible, one child's values
  fit): that child wins -- most specific.
- Evidence supports the kind but no individual (heavy occlusion; or a
  genuinely NEW individual whose override-channel values fit no child):
  fresh-child wins for new individuals (record starts a new child);
  the bare parent wins for evidence-poor views -- the commit sculpts
  only shared structure and contaminates NO child's store. This is a
  direct counter to round 3's dominant quality defect (absorption:
  wrong-kind commits rising to ~29%, purity 0.974 -> 0.849): the
  starved views that today get hoovered into the cheapest local
  incumbent get a structurally correct, cheaper home.
- Evidence contradicts every kind: flat novelty wins -- orphan concept,
  exactly as today.

--------------------------------------------------------------------------
## 6. The retrieval bound (the load-bearing payoff)
--------------------------------------------------------------------------

### 6.1 Index shape after hoisting

The 3.4 index is unchanged in kind; hoisting changes what is posted.
Shared channels post ONCE, at the parent (spec 3.5: "a shared feature
appears once at the parent stratum; hoisting shrinks exactly this sum").
Children post only their override channels -- for OW pebbles, 3-4
postings instead of ~10. Expected stab load per type = sum over edges of
base-measure mass of positive intervals, so the ~80-fold duplication of
pebble-shared intervals collapses to 1.

### 6.2 Two-stage bound-and-verify (exactness preserved)

Per parent P, cache (refresh-on-sculpt, as 3.4):

  D(P) = max over children i of [ sum over override edges e of i of
         max(0, g_e^max) ]  + Delta_prior(P)

where Delta_prior(P) bounds the prior gap inside the subtree (bounded by
Delta_max = log((n_max+1)/2), spec 3.1). Then for a token g:

  bound(descend into P) = LLR_shared(P; g) + A_P^+ + D(P) + slack

is an admissible upper bound on every child's exact score (a child's
score = parent shared terms + override terms + prior; unstabbed override
edges have g_e <= 0 by the positive-set property; weights only tighten).
Scan = score all parents and top-level orphans via the index as today;
descend (score children exactly) only for parents whose bound exceeds
the current best exact score (seeded by novelty, fresh-child, and
fast-path candidates). Enumeration stops as in 3.4. The returned argmax
is the TRUE argmax over all nodes union the reserved hypotheses: the
hierarchy changes WHO is examined, provably never WHAT wins.

### 6.3 The complexity claim, with its honest condition

Let K = number of parents (kinds), O = top-level orphans, N_k = children
of descended parent k, f_d = realized mean number of parents descended
per token (EMERGENT/REPORTED, like the 3.5 fan-out).

  expected candidates per token = O(K + O + f_d * max_k N_k)
                                = O(K + O + N/K)   when f_d ~ 1 and
                                  strata are balanced.

CONDITION (stated, not assumed): f_d ~ 1 requires the parent-level
evidence gap between the true kind and every other kind to exceed the
other kind's D(P') -- i.e., kinds separated at shared channels by more
than the spread of their children's override sup-gains. Sublinearity
remains a property of the ontology, not the algorithm (3.5 verbatim);
the honest worst case remains Theta(N) for a flat population of
near-duplicates, transiently bounded by hoist latency = confusion-driven
pair-wealth accumulation (a few co-beating encounters) + at most one
episode. Crucially the STEADY-STATE slope changes: in a world with fixed
kinds, dN/dt new individuals add 1/K each to the expected scan, not 1.

At the measured numbers (N = 800, K = 13, pebbles ~ 80): today's
reference scan scores ~770 candidates/tick. Post-hoist with orphans at
~10% (80): 13 parents + 80 orphans + ~80 children of one descended kind
+ 13 fresh-child + novelty ~ 187 (4.1x). With orphans adopted down to a
few dozen: ~75-110 (7-10x), and FLAT in N thereafter at fixed K: at
N = 1600 the same world costs ~13 + 123 ~ 136, not 1540. The metric
"mean candidates scored" should show a knee at first-hoist time -- the
first knee this campaign would ever have produced.

--------------------------------------------------------------------------
## 7. Anti-stacking (kinds of kinds), without a threshold
--------------------------------------------------------------------------

Nothing special-cases depth; the same comparison prices it, and the price
does the bounding:

1. A grandparent can only be born the same way: two PARENTS co-beat
   novelty on a token (confusion event), and H_hier over their pooled
   child stores must beat H_split by theta_m + eta.
2. The saving that funds any hoist is the duplication cost of channels
   genuinely shared BETWEEN the two structures and NOT already hoisted:
   roughly (k-1) cold-start costs per shared value channel plus the
   presence-duplication term (Section 8 numbers). After a hoist, those
   channels have moved UP; re-hoisting the same structure again finds
   NO new shared channels, so the saving is ~0 while the flexibility
   prior still charges up to log 2 per channel and the verdict still
   demands theta_m + eta. A degenerate stack strictly loses.
   Formally: Lambda_hoist for a pair whose shared channels are already
   at a common ancestor is <= 0 < theta_m + eta.
3. A REAL grandparent (pebble-kind + boulder-kind sharing, say, lum,
   warmth, size-adjacent structure) can pay: pooling two mature parent
   chains saves one cold start per genuinely shared channel (~1.7-2.8
   nats each; Section 8) -- so a "stone" superkind forms only when
   several channels are genuinely shared across kinds. That is correct
   abstraction, not runaway.
4. A parent needs two distinct children by construction (the trigger is
   a pair); single-child parents cannot be born, and eviction below two
   children dissolves the parent (Section 3). No chains of trivial
   wrappers.
5. Depth is therefore bounded by the number of genuinely nested
   distributional strata the world's generative process actually has --
   each tier must buy its existence with newly-shared structure worth
   one novelty purchase.

--------------------------------------------------------------------------
## 8. Worked example: ~80 pebble individuals, measured numbers
--------------------------------------------------------------------------

Setting (round-3 OW artifacts): 778-803 concepts for 1383-1431
individuals of 13 kinds; ~80 pebble-individual concepts; 10 feature
channels (pos_x, pos_y, speed, heading_cos, heading_sin, lum,
orient_cos, orient_sin, size, warmth); record cap 64/concept (IC-7);
p_new quarter means 0.17-0.28 -> take p_new = 0.2, theta_m = 1.61; take
eta ~ 1 nat (self-measured scale of per-encounter Lambda increments);
R_f/sigma_f ~ 20 (spec anchor band 19-33).

Assume pebbles share 6 channels (size, lum, warmth, speed~0, heading
pair ~ static) and individuate on 4 (pos_x, pos_y, orient pair).

### 8.1 The founding pair test (two mature pebbles, 32 records each)

Presence part, per always-present channel (k = n): split pays
-log(33) - log(33) = -6.99; pooled pays -log(65) = -4.17; saving 2.82
nats per channel. Value part, per shared channel: the split chains each
pay one cold start (founding datum priced by the base measure, -log R_f)
where the pooled chain prices the second child's data warm
(~ -log(sqrt(2*pi) * ~1.5 sigma_f)); saving ~ log(R_f/sigma_f) -
log(3.8) ~ 1.7 nats per channel (plus a small warm-chain tightening,
~ +0.3). Kind-tight channels pay ~0 widening. So:

  Lambda_hoist ~ 6 * (2.82 + 1.7)     [shared channels pool]
               - 10 * 0.693           [flexibility prior, all channels]
               ~ +27.1 - 6.9 = +20.2 nats  >>  theta_m + eta ~ 2.6

Decisive HOIST. Note the maturity dependence: two 1-record spawns get
presence saving 6 * 0.29 = 1.7 and value saving ~ 6 * 1.7, but with one
record each the individuating channels cannot yet defeat pooling -- for
fresh near-identical pairs H_pooled wins (near-spawn MERGE, exactly
today's behavior); H_hier only wins once per-individual differences have
evidence behind them. The mechanism is therefore naturally conservative
exactly where records are thin.

Meanwhile Lambda (split vs pooled) stays far above theta_m - eta on the
4 individuating channels (the audit's measured refusal), so MERGE stays
correctly off. The pebble parent P is born with pooled posteriors on the
6 shared channels (chain-replayed, floored), the two founders keep 4
override channels each, inheritance edges (2,1), price log(1/0.2) = 1.61
nats paid in the boundary.

### 8.2 Adoption sweep

Every subsequent pebble-vs-P confusion event (they co-beat novelty
constantly -- shared appearance is what made the scan expensive) runs
ADOPT at boundary 0 + eta: each mature orphan pebble brings the same
~4.5-nats-per-shared-channel pooling advantage, adopts, and drops ~6
edges. After the sweep: 1 parent + ~80 children holding 3-4 override
edges each. New pebbles thereafter arrive via the fresh-child reserved
hypothesis (Section 5.2) at cost log(1/p_new_P) against LLR(P; g) --
born with zero materialized edges, growing pos/orient overrides via
W_over within a few sightings.

### 8.3 Scan cost at N = 800

Before: ~770 candidates scored per token, growing ~linearly all run.
After (13 kinds hoisted, orphans ~10%): parents 13 + orphans ~80 +
descended children ~80 + reserved 14 ~ 187 (4.1x); orphans adopted:
~75-110 (7-10x); slope vs N falls from ~1 to ~1/13. The
"mean candidates" curve gets its first knee; throughput decay
(65 -> 5 t/s) reverses accordingly.

--------------------------------------------------------------------------
## 9. Implementation sketch (against src/)
--------------------------------------------------------------------------

- graph.py
  - Concept: add parent_id: Optional[int], children: list[int],
    override wealth store w_over: dict[str, float] (+ per-channel
    hysteresis reuse), provenance values "hoist"/"adopt".
  - AttendanceLedger: generalize the per-context localization keying
    (_context_entry/_a_local/local_scan_state) to accept a scope key
    (context_id | parent_id) -- the math is unchanged.
  - Ontology: subtree helpers (effective_edges walk, lazy record-union
    view for parent-level ML).
- merge.py
  - Keep _log_ml but return the per-channel decomposition
    (ml_pool(c)/ml_split(c) from the same chains _log_ml already runs).
  - New lambda_hoist(a, b, background) and a three-way verdict
    hoist_merge_verdict(...) -> MERGE | HOIST | ADOPT | NONE reusing
    merge_verdict's theta_m/eta plumbing and PairHysteresis.
  - apply_hoist / apply_adopt / apply_evict / apply_dissolve mirroring
    apply_merge mechanics (chain replay with floor, journal entries,
    provenance tags, ledger on_created / re-accounting).
- matching.py
  - llr(): score against E_eff (parent-chain edge resolution).
  - interpretations(): add fresh-child interpretations for scored
    parents (one line of weight algebra: local prior + LLR(P; g) +
    valence); reference full scan stays exact by scoring everything
    (the two-stage bound of 6.2 is the INDEXED path; the reference
    matcher can carry a descend-bound fast-exit behind the same
    exactness argument, reported via n_candidates_scored).
- learner.py
  - Route confusion events to the three-way verdict; commit path
    implements update landing (4.2) and W_over accumulation; override
    birth/retire; eviction/dissolution.
  - Monitors: a chain committed under a subtree includes siblings and
    the parent in its lazily materialized challenger set; a bifurcation
    off a child births the new node under the same parent (inheriting),
    which also removes a BUG-12-adjacent rot source.
- acquisition.py: acquire_child_concept(parent, token) (birth row 8);
  escape-locus ladder order edge < transform < fresh-child < concept <
  context.
- prediction.py: transform lookup walks (child, K) then (parent, K)
  before the fallback ladder.
- analysis.py: metrics of Section 10.

Bounded per-tick work: verdicts only on confusion events (cached,
incremental, fresh-evidence-gated exactly as 8.3); W_over is one cached
chain step per inherited present channel per commit; adoption/hoist
application is O(channels x records) once per verdict, journaled.

--------------------------------------------------------------------------
## 10. New failure modes, and detection in our metrics
--------------------------------------------------------------------------

1. MIS-ADJUDICATED SHARED CHANNELS: coincidentally-close values (e.g.
   two pebbles near each other) pool a genuinely individual channel;
   siblings then drag each other's predictions via shared sculpts.
   Detect: override-birth rate on hoisted channels within a horizon of
   the hoist (high immediate override churn = bad adjudication); per-
   channel bold-vs-persistence deltas pre/post hoist.
2. CONTAMINATED-STORE HOISTS: the round-3 absorption complex feeds
   impure record stores; a parent hoisted over a mixed store spans
   kinds (cross-kind parent), locking contamination in structurally
   (the same arm that produced round 3's cross-kind big-store merges).
   Detect: parent-level majority-kind purity and parent-count vs 13
   (kind ARI computed over PARENT assignment finally becomes the
   meaningful A-3 metric in OW); wrong-kind commit rate should FALL
   post-hoist -- if it rises, the parent tier is amplifying absorption.
3. HOIST/MERGE/DISSOLVE CYCLING near the boundary: three hypotheses
   give more adjacent verdict pairs to flap between. Guard: eta dead
   zone + fresh-evidence rule on hoist/adopt provenance (Section 2.3).
   Detect: reversal counts (hoist-then-dissolve, adopt-then-evict,
   hoist-then-merge) per pair and per 1k ticks; should be ~0 at steady
   state.
4. SCAN-BOUND COLLAPSE: overlapping kinds (parent gaps smaller than
   children's override sup-gain spread) force multi-parent descent and
   the bound degenerates toward O(N). Detect: report f_d (mean parents
   descended) and n_candidates_scored; the UNUSABILITY clause reads the
   knee. f_d is EMERGENT/REPORTED, never tuned.
5. FRESH-CHILD OVER-CAPTURE: the hierarchical novelty rung could
   swallow tokens of a genuinely NEW kind that superficially fits a
   parent's shared channels (kind-level absorption), starving flat
   novelty. Detect: per-parent fresh-child birth rate vs flat novelty
   rate; purity of late-born children within each parent; monitor-fire
   concentration on young children.
6. PARENT STALENESS / ORPHANED PARENTS: children override everything
   (world drifted); parent edges decay while still soaking one sculpt
   per commit. Guard: eviction (M_i < -eta) then dissolution below two
   children. Detect: counts of parents with 0-1 children, mean
   inherited-channel fraction per child over time.
7. LEDGER SCOPE BUGS (the BUG-11 lesson): per-parent ledgers add a
   third localization scope; misapplied scope keys would corrupt
   novelty pricing subtree-wide. Detect: p_new_P traces per parent
   (bounded, falling to the subtree's true arrival rate) + the
   existing ledger-invariant probes extended to parent scopes.

--------------------------------------------------------------------------
## 11. Registry entry (proposed)
--------------------------------------------------------------------------

Family: F2-HOIST -- hierarchical partial pooling as a third hypothesis in
the event-driven marginal-likelihood comparison (8.3), with subtree-
localized novelty. Mathematical idea: a parent node is the Bayes-averaged
shared/override decomposition of two record stores winning a three-way
conjugate-marginal argmax (split / pooled / hierarchical) at the
novelty-priced boundary; recognition then runs most-specific-first with
a reserved fresh-child hypothesis per parent, and the retrieval bound
inherits admissibility from parent-level shared postings plus a cached
max-override term. Distinct from: merge (destroys a node), reification
8.4 (within-concept, wealth-driven), and any clustering-with-cutoff
construction (no pass, no threshold; boundaries are theta_m, eta, a
uniform structural prior log 2, and posterior argmax at 0).
