# F2 proposal: Kind birth as the third verdict of the merge arbitration
# (co-activation partial pooling)

Designer: independent (blind to other f2-* proposals). 2026-08-01.
Target: registry A-6 -- no mechanism births a parent kind-concept over
individual concepts; N unbounded in individual-resampling worlds
(ObjectWorld: 43 -> 770 candidates/tick, fragmentation 60x true kinds,
kind ARI ~0.04).

Sources read: mission-brief.md; architecture-spec.md sections 0, 1, 3.1,
3.4, 3.5, 5, 8.3, 8.4, 8.5; round3-audit-metrics.md and
round3-audit-mechanism.md (A-6 sections); emergent-concepts.tex (matching,
acquisition, sculpting, retention, abstraction/hoisting/inheritance,
prediction); src/ (matching.py, merge.py, graph.py, acquisition.py,
learner.py entry points).

==========================================================================
## 1. Principle
==========================================================================

THE MERGE TEST ALREADY CONTAINS THE KIND TEST. IT HAS BEEN THROWING THE
ANSWER AWAY.

Spec 8.3's confusion event -- two structures both beating novelty on one
token -- IS co-activation during recognition: the multi-match competition
the tex says abstraction rides ("Co-activation during matching leads to
abstraction and is a different mechanism than reification", tex sec.
abstraction). Today the system prices that event with a two-way
arbitration: SPLIT (two independent nodes) vs POOL (one node), decided by
Lambda = log ML_split - log ML_pooled against theta_m = log(1/p_new). For
two distinct individuals of one kind, SPLIT correctly wins forever --
their positions diverge linearly in evidence -- and the pair goes on
firing confusion events on every co-encounter, forever, with the verdict
discarded each time.

But Lambda decomposes per channel (src/merge.py:_log_ml literally computes
it channel by channel), and for two pebbles the decomposition is not
uniform: position channels favor SPLIT (linearly in records), while size,
warmth, luminance, speed favor POOL (the pooled conjugate chain
out-predicts two separate chains on identically distributed data). The
two-way arbitration forces an all-or-nothing choice on a signal that is
channel-heterogeneous. The missing option is the obvious lattice point
between the two corners: PARTIAL POOLING -- a parent node holding the
pooled channels, children keeping the diverging ones. That option is
exactly the tex's kind: hoisted common structure, inherited by children,
overridden locally.

So the mechanism is: ADD A THIRD COLUMN TO THE EXISTING ARBITRATION. Kind
birth is the verdict "partially pool", scored on the same evidence (the
union of the pair's retained instance records), by the same closed-form
conjugate marginal likelihoods, priced by the same structural currency
(the novelty log-odds that prices every node), decided at the same
event (the confusion event the system already detects and already caches
per-pair statistics for). No new trigger, no new statistic family, no
threshold, no clustering pass. Individuals survive by construction: the
kind verdict moves shared edges UP and leaves the children standing with
their overrides.

This satisfies the binding acquisition ruling verbatim: the kind node
earns its existence by winning an argmax over competing hypotheses scored
on the same evidence -- it is the challenger that must pay the novelty
price, exactly as a concept pays it against the reserved novelty
hypothesis, exactly as a reification hoist pays it in 8.4
(S = wealth - log(1/p_new) > 0), exactly as a bifurcation pays the
monitor boundary.

==========================================================================
## 2. What the system already computes (reused verbatim)
==========================================================================

- Confusion events: learner.py records pairs where both structures beat
  the novelty score (spec 8.3 trigger; learner.py:_record_confusion), and
  runs merge tests at episode commit (learner.py:~1223). Event-driven,
  scales with churn, no idle scans.
- Per-channel marginal likelihoods: merge.py:_log_ml computes, per
  feature type and per transform type, a Beta(1,1) presence marginal
  (_log_beta_binomial) plus the exact prequential conjugate value chain
  under the declared novelty prior (_value_chain: birth row then verbatim
  tex updates with the beta floor). Lambda is the sum of per-channel
  terms; the decomposition costs nothing extra.
- Per-pair hysteresis: merge.py:PairHysteresis holds the running
  eta (self-measured fluctuation scale) and the cached Lambda per
  unordered pair, updated incrementally (spec 8.3 repeated-confusion
  pricing).
- The structural price: theta_m = log(1/p_new) - log(1+|v|/v0), the
  novelty log-odds with the valence shift (merge.py:merge_verdict) --
  the price of one node's existence, used identically by acquisition
  (5.3), merge (8.3), and reification (8.4).
- Attendance-ledger localization: per-context sub-ledgers with
  hierarchical smoothing already exist (E4, 8.2(i), graph.py:_a_local /
  local_scan_state). The kind sub-ledger below is the same species scoped
  under a parent node instead of under a context.
- The escape-locus rule (5.1) and the birth table (5.2): reused for
  override-edge acquisition and for founding states.

==========================================================================
## 3. The three-way arbitration (exact equations)
==========================================================================

At a confusion event between structures A and B, over the union of their
retained instance records (the full 8.3 evidence basis: feature presences,
values, transform outcomes), compute per channel ch:

  split_ch  = log ML(R_A restricted to ch) + log ML(R_B restricted to ch)
  pool_ch   = log ML(R_A u R_B restricted to ch)
  Lambda_ch = split_ch - pool_ch

(these are the per-channel terms _log_ml already produces; Lambda =
sum_ch Lambda_ch is the existing statistic). Define

  P = sum_ch max(0, -Lambda_ch)     (total POOLING advantage, >= 0)
  D = sum_ch max(0,  Lambda_ch)     (total SPLIT advantage, >= 0)

so Lambda = D - P. The three hypotheses, all scored on the same records,
each debited/credited the structural price of its node count relative to
the split baseline (2 nodes):

  S_split = log ML_split                          (2 nodes; baseline)
  S_pool  = log ML_pooled + theta_m               (1 node; credit one
                                                   novelty purchase --
                                                   this is 8.3 verbatim)
  S_kind  = log ML_kind   - theta_m               (3 nodes: parent + two
                                                   children; debit one
                                                   novelty purchase)

where the kind hypothesis's marginal likelihood takes the per-channel
argmax (each channel either pooled at the parent or split at the
children -- the channel partition is DERIVED by argmax, not chosen):

  log ML_kind = sum_ch max(split_ch, pool_ch) = log ML_split + P

Substituting, the verdict boundaries (with the pair's self-measured
hysteresis eta on every boundary, as in 8.3):

  KIND beats SPLIT   iff  P > theta_m + eta
  KIND beats POOL    iff  D > 2*theta_m + eta
  POOL beats SPLIT   iff  Lambda < theta_m - eta      (8.3 unchanged)

Verdict = argmax of {S_split, S_pool, S_kind}; the dead zones keep the
incumbent structure (KEEP), exactly as 8.3's band does.

Interpretability -- every term is a computed quantity, no constants:

- "P > theta_m": the shared channels' pooled predictive advantage must
  fund the parent's existence -- one novelty purchase, the same price a
  concept pays to exist and the same price a reification hoist pays
  (8.4). A kind is worth a node exactly when the structure it hoists
  predicts better than leaving it duplicated, by at least what a node
  costs.
- "D > 2*theta_m": the diverging channels must fund BOTH children --
  relative to full pooling, the kind keeps two extra nodes alive, and
  the evidence of their distinctness must pay for both. This is the
  guarantee that individuals SURVIVE only when they are evidenced as
  individuals -- and for genuinely distinct individuals D grows linearly
  in records (KL per sample), so it is met almost immediately.
- The existing merge rule is the exact restriction of this argmax to the
  two corners: nothing about 8.3 changes; it acquires a third column.

Consistency checks:
- If A and B are true duplicates: P > 0 on every channel, D ~ 0; POOL
  wins (S_pool - S_kind = 2*theta_m - D > 0). Merge behaves as before.
- If A and B are unrelated (no shared structure): P ~ 0; SPLIT wins.
  No kind forms between a pebble and a grazer's motion signature unless
  channels genuinely pool.
- Fresh-evidence rule (8.3) carries over: a kind formed over a pair that
  a monitor previously split (or vice versa) may be decided only on
  evidence accrued after the earlier action, via the same
  action-provenance tags (E8). Cycles pay with new encounters.
- Repeated-confusion pricing carries over: per-channel Lambda_ch is
  cached per pair and updated incrementally from new records only; the
  full three-way verdict re-runs only when accrued evidence could flip
  it on the eta scale (same discipline, now on three boundaries).

==========================================================================
## 4. Founding states (exact, from the children's posteriors)
==========================================================================

When KIND wins for pair (A, B) with derived channel partition
S = {ch : pool_ch >= split_ch} (shared) and D-set = complement
(divergent), at episode commit (journaled, invertible, like every
generality update):

1. Parent node K is created (a Concept, no new node species; the tex has
   no type distinction -- "a kind is any concept with children").
   - For each ch in S: K.feature_edges[ch] (or transform channel) is THE
     POOLED CONJUGATE POSTERIOR the winning hypothesis already computed:
     presence Beta = (1,1) + pooled presence/absence tally over
     R_A u R_B; NG = the final state of _value_chain's prequential chain
     over the pooled values (birth-table prior (mu0 uniform, kappa0=0,
     alpha0=1/2, beta0=sigma_f^2), verbatim tex updates, beta floor).
     The acquired structure IS the winning hypothesis's posterior --
     spine principle 2, applied unchanged.
     w_e: Bayes-replayed from pi_f over the union of the two edges'
     journaled confirmation events (the same replay convention 8.3 uses
     for NG in merges).
   - For each ch in D-set: K has NO edge. Divergent structure is not
     represented at the kind level at all (open-world semantics makes
     the absence free at match time).
   - K holds no instance records of its own; its evidence view for
     future pair tests is the union of its children's records
     (references, sampled to the IC-7 cap when a test needs a bounded
     set).
2. A and B become children: parent_id = K. Their edges on channels in S
   are MOVED to K (hoisted -- tex: "removing them from the common
   concepts"; the move is a journal entry, invertible). Their edges on
   D-set channels REMAIN and are now overrides. Their instance stores,
   transforms on divergent channels, monitor state, ledger entries,
   context member-ladder keys are UNTOUCHED -- concept ids are stable,
   so the BUG-12 re-keying hazard does not arise; kind birth is purely
   additive plus an upward edge move.
3. Ledger re-accounting: K's creation increments N1~ and registers on
   the concept ledger (it is a novelty purchase; it paid theta_m in the
   arbitration -- the accounting and the price agree, as in 8.3's merge
   re-accounting but with opposite sign). A per-kind attendance
   sub-ledger is founded (E4 species, scoped under K exactly as
   per-context ledgers are scoped under contexts) with A and B as its
   first two attendance entries.

No step involves a free constant: the channel partition is an argmax, the
pooled chains are forced by the birth table, and the price is the ledger's
own novelty log-odds.

==========================================================================
## 5. Recognition over the hierarchy: descent, most-specific, new children
==========================================================================

### 5.1 Score algebra (structural inheritance made operational)

A child c with parent K has effective structure = K's edges overlaid by
c's override edges. Because K has no edge on c's override channels (by
construction at birth; the later-earned override case subtracts the
inherited term), the LLR factorizes exactly:

  LLR(c; g) = LLR(K; g) + sum over c's override edges e of
                [ term_e(g) - term_e^K(g) ]

where term_e is the ordinary present-gain/absent-term of 3.1 and
term_e^K is the parent's term on that channel (zero when K has no edge
there). Computing LLR(K; g) once, each child costs O(|overrides|), not
O(d). Recognition returns the argmax over the whole interpretation set;
because children add terms to their parent's score, the argmax lands on
the MOST SPECIFIC node whose overrides are supported by the evidence --
a child wins over its parent exactly when its overriding edges
out-predict the inherited (or absent) distribution on the observed
values, which is the tex's recognition semantics verbatim. When no
child's overrides are supported, the kind-level interpretation that wins
is "new child of K" (next subsection) -- tokens always commit to a leaf,
because an individual is a maximally specific child.

### 5.2 The interpretation set (spec 3.1 extended one level down)

For a token g, the candidate set is:

  - ROOTS: every unparented live node (kinds and not-yet-adopted
    individuals), scored exactly as today (prior + LLR + priming +
    count + relations).
  - CHILDREN: for kinds admitted by the descent bound (5.4), each child
    scored by the factorization above, with tempered prior =
    (kind's ledger weight) x (child's sub-ledger share) -- the
    hierarchical smoothing E4 already prescribes for per-context
    ledgers. Track continuations carry their child concept directly
    (fast path unchanged).
  - NEW CHILD OF K: for each admitted kind K, one interpretation
    "fresh instance of a new child of K" with weight

      w(g, new child of K) = w_prior(K) + LLR(K; g) + log p_new_K

    where p_new_K is the kind sub-ledger's Good-Turing novelty mass
    ((N1_K~+1)/(n_K~+2)). Its likelihood beyond LLR(K;g) is identically
    zero by the same symmetric construction as the global novelty
    hypothesis: on channels K explains, it scores as K; on divergent
    channels it is the background (cancels). This IS the reserved
    generative novelty hypothesis, localized under K -- the same
    machinery one level down, mirroring how section 4 runs the same
    machinery one level up for contexts. Acquisition of a new
    individual under a kind therefore remains a comparison won against
    siblings and the incumbent leaves; the ruling is preserved with no
    new mechanism.
  - GLOBAL NOVELTY: unchanged (a wholly new root -- how the first
    individual of a genuinely new kind still gets born).

When "new child of K" wins, the child is founded from the birth table:
edges for every present channel K lacks (each the novelty posterior of
its datum, row 2/5), parent link to K, sub-ledger registration under K
(cost log(1/p_new_K) -- paid in the argmax it just won), instance record.
Channels K explains contribute their datum to K's chains (5.3). No
global novelty purchase: the world's supply of new pebble individuals is
priced by the pebble kind's own novelty rate, which correctly stays high
in an individual-resampling world -- this is the same localization move
(8.2(i)) that cured A-1, applied at the kind boundary instead of the
context boundary.

### 5.3 Update semantics (inheritance and override at sculpt time)

On a committed match to child c, each observed channel sculpts the MOST
SPECIFIC EXISTING edge: c's override edge if c has one on that channel,
else K's shared edge (one datum, journaled under the episode like every
sculpt; K's statistics stay live because every child's commits feed
them). A child EARNS a new override on a K-channel only through the
escape-locus rule (5.1 of the spec): while the inherited edge explains
the child's data, no term is failing and nothing is acquired; when the
child's observations diverge (the inherited term is the failing locus and
a fresh edge would turn it positive), an override edge is acquired
one-shot at the birth-table state, provenance-weighted -- tier-1, no
certificate, influence bounded by w_e, decays to inactive if the
divergence was noise. "A child earns an overriding edge only when its
observations diverge from the inherited distribution" is thus enforced
by machinery that already exists, not by a new test.

Retraction: because shared-channel sculpts land on K, the journal entry
for a commit to c names two loci (K's chains, c's overrides). Both are
conjugate and invertible; a reopened identity decision retracts both.
(Failure mode 7 below tracks the enlarged blast radius.)

### 5.4 Adoption: folding the existing 80 pebbles under one kind

Kind birth is pairwise, but growth is not. After K exists, every
unparented individual I that shares structure with K co-activates with K
on I's own tokens (both beat novelty) -- a confusion event between I and
K. The same three-way test runs on (I, K) with one structural
difference: the "kind" column for this pair means I BECOMES A CHILD OF K
(pool I's S-channels into K's chains; I's D-channels stay as overrides),
which creates NO new node -- node count 2 before, 2 after. So adoption's
structural price is zero and the boundaries are:

  ADOPT beats INDEPENDENT  iff  P > eta          (any real pooling gain)
  ADOPT beats FULL-POOL    iff  D > theta_m + eta (I's individuality
                                                   funds its node -- the
                                                   ordinary split rule)

Zero node price is consistent with the spec's economy: nodes pay the
novelty log-odds; edges (here, one is-a link plus journaled edge moves)
are tier-1 and free (5.3 of the spec). Adoption is still a comparison on
the same evidence -- never a clustering pass.

When a confusion event pairs I with a CHILD c of K (rather than K
itself), the per-channel decomposition is computed against c's effective
structure; a would-be KIND verdict whose derived shared set essentially
reproduces K's channel set is realized as adoption under K, decided by
the same argmax: score(adopt under existing K) = base + P_K (no debit)
vs score(new parent over {I, c}) = base + P' - theta_m. The existing
kind wins whenever its pooling gain is within theta_m of the fresh
optimum -- a computed comparison, so near-duplicate parents are
structurally disfavored, and a genuinely better sub-kind can still pay
its way (that is nested kind formation, priced correctly).

Emancipation (the inverse) needs no new machinery: commits to c are
guarded by the ordinary chain monitors with the frozen null = K + c's
overrides; sustained misprediction on inherited channels fires the
monitor, and the re-arbitration's candidate set includes c's shadow
grown from its own records WITHOUT the parent pooling -- if it wins, the
journaled hoists are inverted and c re-roots. Same section-6 machinery,
same certificates.

==========================================================================
## 6. The retrieval bound (the load-bearing payoff)
==========================================================================

### 6.1 Mechanism

Matching scans ROOTS, then descends by branch-and-bound:

- Root pass: score every root exactly (kinds + unadopted individuals).
  The index (3.4) serves this pass unchanged -- roots own postings; a
  kind's postings are its shared-channel intervals, which is exactly the
  hoisting the index's own complexity section (3.5) says it needs
  ("hoisting shrinks exactly this sum") but that 8.4 only provides at
  the feature-bundle level. This mechanism provides it at the concept
  level.
- Descent: for each kind K, cache B_K^over = max over children c of the
  sum of positive sup-gains of c's override edges (refresh-on-sculpt,
  exactly like B_C and the cached sup-gains of 3.4). Descend into K --
  i.e., score its children and its new-child hypothesis -- only if
  score(K) + B_K^over + max-child-prior-gap exceeds the current best
  exact score. Admissible by the same argument as 3.4's bound (a child
  is parent + bounded-positive override terms), so the returned argmax
  is the TRUE argmax over all leaves union novelty, at any staleness:
  the hierarchy changes WHO is examined, provably never WHAT wins --
  the same exactness contract the index already carries, so no silent
  miss and no new churn engine.

### 6.2 Complexity claim

Per token: O(|roots|) exact root scores + sum over ADMITTED kinds of
(|live children| x mean override arity o). With B balanced kinds over N
individuals and typically one admitted kind, this is O(B + N/B + o*N/B);
minimized at B ~ sqrt(N) but in practice B = the world's true kind count.
With nested kinds (earned per section 7) descent recurses and the bound
becomes O(f log_f N) with f the REALIZED branching factor -- exactly the
conditional claim spec 3.5 already states, with its stated condition
(sibling residual positive-set overlap <= 1/f) now carried by override
channels: distinct individuals' positions have essentially disjoint
positive intervals, which is precisely the ObjectWorld regime. Honest
degradation: adversarial override overlap (many individuals at
near-identical positions) admits many children and the scan degenerates
toward O(N) transiently -- the same honest worst case 3.5 declares, with
the same remedy (their shared structure pools and hoists further).

### 6.3 Measured-numbers effect at N = 800 (ObjectWorld, 20k ticks)

Today: 770 candidates/tick, growing linearly all run, throughput 65 ->
5.4 t/s. After kind formation over the 13 true kinds:

- Roots: 13 kinds + standing residual of not-yet-adopted recent arrivals.
  Arrivals ~40-55/1k ticks and adoption happens on the first or second
  co-activation (section 8), so the residual is a few tens: roots ~25-45.
- Descent: 1-2 admitted kinds; the active kind's live children (<= ~80
  for pebbles, most decayed/demoted between re-encounters) scored at
  override arity o ~ 2-4 channels each -- and the track/priming fast
  path proposes the committed child directly for continuing instances,
  so the full-descent path is the cold-encounter case.
- Net: ~50-130 candidate evaluations/tick, FLAT in N -- new individuals
  add children to a kind's fan-out (priced O(1) at match time by the
  bound) instead of adding roots. Versus 770 and rising: a 6-15x cut at
  20k ticks, and the knee the audits keep failing to find, because
  candidate count now tracks (kinds + active fan-out), not lifetime
  individual count.

==========================================================================
## 7. Anti-stacking without a threshold
==========================================================================

Kinds of kinds are allowed -- the paper wants recursive abstraction --
but each level must independently win the same arbitration:

1. EVERY LEVEL PAYS THE SAME PRICE. A parent over two kinds forms only
   at a confusion event between those kinds (they must co-activate on
   real tokens) and only if the residual pooling gain between their
   structures exceeds theta_m while their mutual divergence exceeds
   2*theta_m. The price is the ledger's novelty log-odds -- a computed,
   time-varying quantity, not a constant.
2. HOISTING IS MONOTONE DECREASING IN HOISTABLE MASS. A kind's birth
   MOVES the shared chains up; what remains on siblings is, by the
   argmax partition, the channels where pooling LOST. Residual sharing
   between siblings -- and between kinds -- strictly shrinks with every
   hoist ("emergent stratification IS progressive decorrelation", 8.4's
   own phrase, now at the concept tier). Since each further level
   requires a fresh P > theta_m out of a strictly diminished pool, the
   stack terminates when the world's nested statistical structure is
   exhausted. Height is bounded by the number of genuinely nested
   layers in the environment, not by any parameter.
3. DEGENERATE CHAINS CANNOT FORM. A parent over a single node is
   unreachable: kind birth requires a confusion PAIR, and a
   single-child "kind" hypothesis has P computed over an empty
   comparison (log ML identical to the child's, gain 0) minus theta_m
   -- it loses to the status quo always.
4. NEAR-DUPLICATE PARENTS ARE PRICED OUT. The adoption-vs-new-parent
   comparison (5.4) makes an existing kind beat a fresh parent unless
   the fresh partition is better by more than theta_m, so the kind tier
   does not fragment merely by order of pair arrival. And kinds are
   ordinary concepts: two redundant kinds co-activate on the same
   tokens, fire confusion events, and the SAME 8.3 merge machinery
   absorbs one into the other (children re-parent to the survivor;
   ids stable) -- the duplicate-kind backstop is the existing backstop.

==========================================================================
## 8. Worked example: ~80 pebble concepts -> one pebble kind
==========================================================================

ObjectWorld channels: pos_x, pos_y, speed, heading_cos/sin, lum,
orient_cos/sin, size, warmth (audit table, round 3). Pebbles: static,
kind-typical size/warmth/lum/speed(~0)/heading(noise); per-individual
pos_x, pos_y, orientation. Measured: ~80 pebble-individual concepts
among 778-803 total; in-context p_new|X ~ 0.01-0.10, global 0.43;
take theta_m in the 2.3-4.6 nat range (in-context) for the arithmetic.

Step 1 -- first kind birth. Pebble A (say 6 records) is committed;
pebble B's token co-activates both (near-identical appearance): both
beat novelty -> confusion event -> today, merge test REFUSES (correct)
and the result is discarded; now, the three-way runs on the cached
per-channel decomposition:
  - Shared set S = {size, warmth, lum, speed, heading_cos, heading_sin}:
    pooling gain per channel is dominated by the founding-datum saving
    (split prices TWO founding data under the base measure ~ -log R_f
    each; pooled prices the second under a Student-t near the first:
    ~1-3 nats/channel immediately) plus ~(1/2)log n growth. With a few
    records each: P ~ 6-14 nats.
  - Divergent set = {pos_x, pos_y, orient_cos, orient_sin}: two pebbles
    ~20 world units apart at sigma_pos well under 1: the pooled chain
    pays per-record for straddling both clusters; D ~ 10-40 nats after
    a handful of records, growing linearly.
  - Verdict: P > theta_m (+eta) and D > 2*theta_m (+eta) -- KIND, on
    the first or second co-activation. K_peb is born with pooled
    size/warmth/lum/speed/heading chains (the test's own prequential
    posteriors); A and B keep pos/orient overrides; ledger: N1~ += 1,
    sub-ledger founded with {A, B}.

Step 2 -- adoption sweep. Each of the other ~78 unparented pebble
concepts co-activates with K_peb on its next re-encounter (K_peb scores
high on every pebble token). Adoption boundaries: P > eta (met -- same
distributions) and D > theta_m + eta (met -- distinct position). Each
folds under K_peb at zero structural price, keeping its overrides:
INDIVIDUALS SURVIVE, now as children. The sweep is event-driven (one
test per co-encounter, incremental), spread over the individuals' own
re-encounter schedule -- no pass over the ontology ever runs.

Step 3 -- steady state. A new pebble spawns in the world: K_peb wins
the root pass; existing children's position overrides mispredict (each
a bounded negative term); "new child of K_peb" wins the descent argmax
at price log(1/p_new_K) -- with pebbles arriving constantly, p_new_K
correctly stays high and the price stays low. The new individual is
founded with position/orientation override edges only (2-4 edges
instead of a full 10-edge concept). A revisited pebble is carried by
its track or wins via its overrides -- most-specific recognition. A
despawned pebble's child decays and demotes from the index; K_peb
persists. Kind-level metrics: commits mapped to root ancestor now
cluster 13-way -- kind ARI has a mechanism to leave the ~0.04 noise
floor for the first time.

Scan cost at N = 800: section 6.3 -- ~25-45 roots + one kind's descent
~= 50-130 evaluations/tick, flat, vs 770 rising.

==========================================================================
## 9. Implementation sketch (against src/)
==========================================================================

- merge.py: refactor _log_ml to also return its per-channel terms (it
  already computes them; ~10 lines). Add kind_verdict(P, D, p_new,
  valence, v0, eta) implementing the three boundaries; extend
  PairHysteresis's cached Lambda to cached (P, D). Add
  apply_kind(ontology, a_id, b_id, partition) and
  apply_adoption(ontology, ind_id, kind_id, partition) reusing
  _pool_ng_group / the replay conventions of apply_merge for the pooled
  chains and w_e replay.
- graph.py: Concept gains parent_id: Optional[int] and children:
  list[int]; a child's own feature_edges ARE its overrides (no new edge
  species). Kind sub-ledger: reuse the AttendanceLedger per-context
  localization pattern (_context_entry/_a_local) keyed by kind id.
- matching.py: Matcher.interpretations iterates ontology.live_roots()
  instead of live_concepts(); after the root pass, descend into kinds
  passing the B_K^over bound: children scored as cached LLR(K) +
  override terms; add the "new child of K" interpretation (weight =
  prior_K + LLR(K) + log p_new_K). Track continuations unchanged (they
  name their child concept).
- acquisition.py: acquire_child_concept(kind, token, ...) founding the
  override-only child (birth table rows 2/5 restricted to channels K
  lacks); ordinary acquire_concept remains the global-novelty root
  route.
- learner.py: the episode-commit confusion loop (~line 1223) calls the
  three-way verdict instead of the two-way; KIND -> apply_kind;
  individual-vs-kind pairs -> adoption test. Sculpt routing: commits to
  a child send shared-channel data to the parent's chains (journal
  entries name both loci).
- monitors.py: re-arbitration candidate set for a child includes its
  unpooled shadow (emancipation); frozen null = parent + overrides
  (masking rules unchanged).
- journal.py: hoist/move entries (edge relocation A->K) with exact
  inverses.
- analysis.py / harness metrics: kind_count, roots_scanned,
  children_scanned, adoption_count, emancipation_count, kind-level ARI
  (commit -> root ancestor vs ground-truth kind), per-kind purity, mean
  override fraction per kind.

Estimated size: ~400-600 lines touched; no new node species, no new
statistic families, no schedule.

==========================================================================
## 10. New failure modes and how our metrics detect them
==========================================================================

1. WRONG ADOPTION seeded by absorption blobs. Round 3's dominant defect
   (mixed three-kind concepts, purity 0.849) contaminates record stores;
   a blob adopted into -- or founding -- a kind poisons the pooled
   chains for all children. Detect: per-kind purity (majority
   ground-truth kind share over the kind's subtree commits) and
   kind-level ARI; a kind whose purity falls while its fan-out grows is
   this mode. Mitigation is endogenous (a proper kind out-competes blobs
   on its tokens; emancipation fires on inherited-channel residuals) but
   must be MEASURED, not assumed.
2. PREMATURE KIND from a coincidental pair (two individuals whose
   shared channels pool by luck at small n). Detect: kind churn --
   kinds emancipated down to <= 1 child within the retention horizon
   (analog of the redundant-spawn rate); should fall to ~0 as records
   grow. The eta hysteresis and the linear growth of D vs logarithmic
   growth of P make this self-limiting, but early-n verdicts are the
   exposed surface.
3. KIND-TIER FRAGMENTATION (several kinds per true kind, arrival-order
   dependent). Detect: kind_count vs ground-truth kind count over time
   (should knee at ~13 in OW); kind-kind merge rate (the 8.3 backstop
   absorbing duplicates -- nonzero early, falling). The
   adoption-vs-new-parent comparison (5.4) is the structural guard;
   this metric verifies it.
4. DESCENT-BOUND EXACTNESS BUGS (stale B_K^over prunes the true argmax
   child -> spurious sibling spawns). The precise churn engine 3.4's
   exactness contract exists to exclude, now with a second cache to get
   wrong. Detect: redundant child-spawn rate (children merged/adopted
   into a sibling within horizon); plus an invariant probe run
   periodically: full flat scan vs hierarchical scan must return the
   same argmax (the BUG-2/BUG-6 probe style).
5. RICH-CHILD DOMINATION of parent chains. Frequent children sculpt K's
   shared chains toward themselves; minority children then mispredict
   on inherited channels and spuriously override or emancipate. Detect:
   rising override fraction (mean overridden-channel share per kind --
   a kind whose children override most of its channels is structurally
   hollow) and monitor fires concentrated on low-attendance children.
6. LEDGER DOUBLE-COUNTING at kind formation. K's N1~ increment plus
   unchanged child entries could inflate p_new during a kind-formation
   wave, cheapening further kinds procyclically (the A-5 shape one tier
   up). Detect: p_new trajectory across the formation onset window;
   kind births per 1k should spike once and fall, not ratchet.
7. ENLARGED RETRACTION BLAST RADIUS. Shared-channel sculpts land on K,
   so one misassigned chain's journal now touches structure shared by
   ALL children; an inversion bug corrupts the whole kind. Detect:
   journal invert round-trip invariant tests on kind chains;
   kind-chain posterior drift after bifurcation/reassign storms.
8. INHERITED-TRANSFORM OVERREACH. A kind-level transform predicts for
   all children (inheritance gives one-shot generality across
   individuals -- the desired transfer), so one bad pooled transform
   now loses bold-vs-persistence across a whole kind, amplifying the
   existing heading/orientation losses. Detect: split
   bold-vs-persistence by transform provenance (inherited vs override)
   per channel.

==========================================================================
## 11. Summary of what is claimed
==========================================================================

- Trigger: the existing confusion event (co-activation during
  recognition) -- no new detector, no schedule.
- Comparison: a three-way argmax {split, pool, partial-pool} over the
  same record evidence with closed-form conjugate marginals, each
  hypothesis priced by node count times the novelty log-odds;
  8.3's rule is its exact two-corner restriction. The kind node earns
  existence by winning; new individuals under a kind are born by a
  kind-localized reserved novelty hypothesis winning the same argmax.
- Founding states: pooled prequential posteriors for hoisted channels
  (the winning hypothesis's own chains); no edge at the kind level for
  divergent channels; children keep everything else untouched.
- Inheritance/override: score factorization parent + override deltas;
  sculpts land on the most specific existing edge; overrides earned via
  the escape-locus rule; emancipation via the section-6 monitors.
- Scan bound: root pass + admissible-bound descent; O(B + N/B + o*N/B)
  per token, O(f log_f N) with earned nesting, exactness preserved;
  ObjectWorld ~770 -> ~50-130 candidates/tick, flat.
- Anti-stacking: every level pays theta_m out of a strictly shrinking
  pool of hoistable shared structure; single-child parents structurally
  unreachable; duplicate kinds absorbed by ordinary merge.
- Individuals survive by construction: the kind verdict requires
  D > 2*theta_m -- the children's distinctness must fund their own
  nodes -- and the operation only moves shared edges up.
