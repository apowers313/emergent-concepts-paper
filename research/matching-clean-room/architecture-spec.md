# The Unified Matching / Acquisition / Prediction Architecture (Synthesis v2)

Status: v1 revised against four adversarial audits (math, framework,
stability, constants/scale). Every fatal and major finding is addressed by
an equation correction, a mechanism change, or an explicit, scoped
reclassification; residual items are recorded in Section 13. Where a
correction changes v1 substantively, a REVISION note says what was wrong
and why the fix is forced. Written for a reader who has read
emergent-concepts.tex but nothing else. Every symbol is defined where first
used and again in the Constants Ledger (Section 11). All content is
proposal: nothing here is authoritative over the tex or the author's
rulings, and every extension beyond current tex machinery is flagged
AUTHOR-RULING-REQUIRED and consolidated in Section 12.

Headline corrections in v2 (details inline): the index posting gain is the
NET gain g_e = G_e - O_e (v1 double-charged present edges' absence terms);
the no-clamp density guarantee now follows from a beta floor at the
extractor noise floor (v1's birth-table argument was false under repeated
quantized readings); the birth state is now literally a conjugate posterior
(value prior alpha0 = 1/2, tex update verbatim from observation 1); the
monitor mixture normalizer Z_mix is defined as the full commit-time
population mass (validity under lazy materialization depends on it);
monitor evidence is per-encounter deduplicated for behavior too (kills the
dwell-time bifurcation ratchet); monitors mask ALL uncommitted overlays
while prediction sees all of them (kills cross-chain leakage AND the
within-episode generality latency); a concept-level encounter rollup gives
sub-boundary distinctions a cross-encounter accumulation channel; the
attendance ledger's singleton mass is keyed to acquisition recency (revisit
storms no longer fake novelty bursts); merge-test evidence explicitly
includes behavior; dormancy re-admission is transactional; context-level
pair state is bounded by attention x retention, not O(N^2); consolidation
is event-driven at episode commit; and the fast path's tex role is honestly
restated as narrowing VERIFICATION, never candidacy.

Notation conventions used throughout: plain ASCII; log means natural log
(units are nats); Greek letters are spelled out (mu, kappa, alpha, beta,
sigma, rho, lambda, eta); "tex" means emergent-concepts.tex.

--------------------------------------------------------------------------
## 0. One-page overview: the decision-theoretic spine
--------------------------------------------------------------------------

Everything in this architecture is one decision pattern applied at different
loci and timescales:

    EVERY IDENTITY DECISION IS AN ARGMAX OVER
    { existing structures } UNION { a fully generative novelty hypothesis },
    AND EVERY STANDING COMMITMENT IS GUARDED BY A MONITOR
    THAT CAN ONLY REOPEN IT.

1. THE NOVELTY HYPOTHESIS IS GENERATIVE, NOT A THRESHOLD. "This is
   something new" is a fully specified model: each feature type f is present
   at the world's background rate q_f (a sculpted global Beta per type) and,
   when present, its value is drawn from a fixed base measure G0_f (Uniform
   over the extractor's calibrated range, smoothed by the extractor's noise
   floor). The novelty hypothesis is charged for absences exactly as
   concepts are (symmetric event space), so its log-likelihood-ratio score
   is identically 0 by construction. Match-vs-acquire is then a pure argmax:
   a concept wins when its sculpted edges out-predict the background on the
   observed evidence by more than the prior gap; otherwise novelty wins and
   the new structure is acquired one-shot. There are no score thresholds
   anywhere: what looks like a threshold is always either (a) the computed
   score of the explicit novelty hypothesis, (b) a computed opportunity-cost
   price in the scene assignment, or (c) a monitor boundary stated as an
   interpretable error rate.

2. THE ACQUIRED STRUCTURE IS THE NOVELTY POSTERIOR. When novelty wins, the
   structure written into the graph is literally the posterior of the
   novelty hypothesis given the founding datum: presence edges at the
   innate-uniform-plus-one-observation state (criteriality 2/3), value
   edges the exact conjugate posterior of the declared novelty value prior
   under the founding datum (Section 5.2; with the v2 prior alpha0 = 1/2
   this is Bayes verbatim -- v1's prior story made the claim false as
   algebra). One-shot acquisition is therefore not a special mechanism; it
   is what Bayes says the winning hypothesis becomes.

3. STRUCTURE IS BOLD; PROBABILITY PRICES IT. Committed structure (a matched
   concept, the current context, a selected transform, an intention) is held
   TRUE and used for prediction as fact -- argmax selection, point values,
   no mixing over rivals. Probability appears only as (a) the ordering key
   inside each argmax and (b) the sculpted precision that prices prediction
   errors afterwards. This is the tex's "bold prediction enabled by graph
   structure, not probability", made operational.

4. MONITORS REOPEN COMMITMENTS; THEY NEVER OVERWRITE THEM. Every bold
   commitment of a tracked entity to a concept starts an always-on e-process
   monitor whose null hypothesis is the commitment itself, frozen at commit
   time (the last COMMITTED state -- every uncommitted overlay masked,
   whoever created it). The monitor accumulates evidence AGAINST the held
   structure -- the asymmetry that encodes "assumed true until a new
   experience proves otherwise" -- and is valid at any saliency-driven
   stopping time (Ville's inequality). When it fires, it does not decide
   what the entity is; it only REOPENS the decision: a one-shot exact
   re-arbitration over the entity's full journaled record, against ALL
   candidates (the incumbent, every rival the record retrieves, and a
   shadow hypothesis grown from the entity's own record), picks the winner.
   The same pattern one level up guards contexts, the same pattern guards
   intentions (plans), and a per-concept rollup of terminal monitor wealth
   carries sub-boundary evidence across encounters (Section 6.5).

5. INSTANCE FIRST, GENERALITY DEFERRED. Episodic/instance structure is
   written unconditionally and immediately (one-shot, never gated).
   Generality updates (sculpts) are journaled during an encounter and
   committed at episode close under the final interpretation; every sculpt
   is an invertible conjugate update, so a reopened decision can retract
   exactly what a misassignment deposited. Deferral defers RETRACTABILITY
   bookkeeping, not use: prediction consults journal overlays live, for
   every concurrent instance (Section 6.1). This journal is what lets bold
   commitment coexist with clean bifurcation.

6. STABILITY IS DESIGNED-IN, NOT HOPED-FOR. Five rules close the known
   churn engines: forgetting decays structure toward the state it would
   have if freshly acquired from its retained instances (so recall always
   beats respawn, with the large-ontology caveat of 8.2 stated); priors
   over structures are tempered and floored (so bounded evidence can always
   beat popularity); the novelty prior is a decayed, deduplicated
   missing-mass estimate keyed to acquisition recency, so neither its own
   errors nor environment revisits can ratchet it; an event-driven merge
   test absorbs duplicates and re-credits the novelty ledger; and splits
   fire only through monitors -- per-chain monitors within an encounter,
   the concept-level rollup across encounters. The convergence argument
   built on these rules is honest but partial: per-pair drift under
   stationarity, not a coupled-system proof (Section 8.5).

The rest of this document instantiates that spine: data structures (1), the
main loop (2), matching (3), context matching (4), acquisition arbitration
(5), identity monitors (6), prediction (7), sculpting/forgetting/merge (8),
complexity (9), walkthroughs (10), constants (11), author rulings (12), and
open gaps (13).

--------------------------------------------------------------------------
## 1. Data structures
--------------------------------------------------------------------------

### 1.1 Tex primitives (used verbatim)

These are exactly the tex's node and edge species; the synthesis adds no new
node types to this list.

- Feature: an atomic output of a modality-specific feature extractor, with a
  type f (from the extractor vocabulary; see E2 for how the vocabulary
  grows) and, for value-carrying types, a scalar value x.
- FeatureGroup (= ConceptInstance): the features bound at one spatiotemporal
  locus by saliency; the physical instance of a Concept. Called a "token"
  when it arrives as input to matching.
- Concept: the locus of prediction and transfer; linked to its retained
  instances, its feature edges, its context relationships, its transforms.
- Context: the point-in-time snapshot node; membership edges to concept
  instances, pairwise relation ValueEdges (distance, orientation, and their
  changes), a Significance/valence tag, and episodic before/after edges.
- ContextRelationship: the relation slots connecting Concepts to Contexts.
- Transform: the recorded change between successive FeatureGroups (a set of
  typed Deltas), keyed to (Concept, Context) pairs by PresenceEdges.
- Episodic Timeline: before/after edges between Contexts, at salience
  cadence; source Context ~> Action ~> destination Context edges.
- Valence nodes: continuous reward/punishment tags on Contexts.
- PresenceEdge: Beta counts (a, b). We adopt the convention that the counts
  INCLUDE the innate endowment Beta(1,1) (see 1.2), so the tex's criteriality
  formula crit = a/(a+b) and its updates a' = a+1, b' = b+1 apply verbatim,
  and a freshly founded edge has (a,b) = (2,1), crit = 2/3. Where source
  documents wrote the smoothed form (a'+1)/(a'+b'+2) over raw counts, it is
  the same number. Consequence: b >= 1 always, so the occlusion contribution
  1 - crit >= 1/(a+b) > 0 -- occlusion is never minus infinity, structurally.
- ValueEdge: PresenceEdge plus a Normal-Gamma summary (mu, kappa, alpha,
  beta) with the tex's sculpting update PLUS the beta floor of 8.1 (beta >=
  alpha * sigma_f^2 after every update); its posterior predictive is a
  Student-t with df = 2*alpha, location mu, scale^2 = beta*(kappa+1) /
  (alpha*kappa), hence always scale > sigma_f.
- Dirichlet edge (tex TODO): needed for real; see Section 12.

### 1.2 Minimal extensions (each AUTHOR-RULING-REQUIRED)

Every item below is graph state beyond the tex's current inventory. Each is
minimal (a scalar, a Beta counter, or a cache of quantities the edges
already define), and each has a specific defect it cures.

E1. BACKGROUND NODES B_f, one per feature type (innate endowment).
    Two roles, deliberately split (this split cures the one-shot birth
    incoherence D2):
    (i)  Presence background: a Beta sculpted on EVERY extraction event
         (type f present in the bound FeatureGroup -> a += 1, else b += 1),
         born at the innate Beta(1,1); its mean q_f is the denominator of
         every presence term in every score. REPRESENTATION NOTE (so no
         implementer writes an O(V)-per-token absent loop): only present
         counts a_f are stored; the absent side is derived by lazy
         differencing from one global bound-token counter T (b_f = T - a_f).
         The per-concept background q_C (Section 4.1) uses the same trick
         against a global snapshot counter.
    (ii) Value base measure G0_f: Uniform over the extractor's calibrated
         range R_f, boundary-smoothed by the extractor noise floor sigma_f;
         density P0_f(x) ~= 1/R_f. G0_f is NEVER sculpted: it prices what a
         new concept's mean could be, and sculpting it would encode the
         existing ontology into the novelty hypothesis (the audited
         mid-range inversion). sigma_f and R_f come from extractor
         calibration: they ARE the tex's "minimal innate endowment" given
         operational form.
    Analogous background nodes exist per relation type, per transform/delta
    type (delta base measure Uniform over 2*R_f, noise floor 2*sigma_f^2),
    per concept (concept base rates for context membership), and for the
    INTENTION type (E10).

E2. BACKGROUND PAIR COUNTERS B_fg (correlation state). Sparse co-presence
    counts over pairs of feature types (including self-pairs for same-type
    bursts), incremented on every bound FeatureGroup. VOCABULARY SCOPE
    (correcting v1's "fixed vocabulary" claim, which the tex's compounded
    features contradict): the vocabulary V = the primitive extractor types
    PLUS reified part-concept types (B_P nodes, 8.4). V grows only at the
    reification rate -- each new type pays the novelty cost log(1/p_new) to
    exist -- never with concept count; and each hoist RETIRES the bundle's
    intra-pair rows to the part-concept one level down, so the active pair
    table is self-limiting. At primitive V ~ 10^2-10^3 a dense table is
    <= ~8 MB; the sparse decayed table stays below that. The counters yield
    the background correlation rho0(f,g) and the per-token evidence weights
    w_f(G) that cure naive-Bayes double counting (Section 3.2). The same
    species one level up: co-change counters for delta types, and -- for
    context-level membership terms -- the per-context pairwise co-member
    records the context already stores. NO GLOBAL CONCEPT-PAIR TABLE EXISTS
    OR IS NEEDED: context-level pair state accrues only for concepts
    co-attended in one snapshot (<= m_att(m_att-1)/2 ~ 28 pairs per
    snapshot at the attention bound m_att = 8; the symbol m is overloaded
    in this document, so each section qualifies it at first use) and is
    decay-pruned, so its size is bounded by
    attention x retention, independent of N (v1's phrasing invited an
    O(N^2) reading; Section 9 now carries the line item).

E3. PROVENANCE WEIGHT w_e (one scalar per feature edge) plus one small
    confirmation ledger per feature type (Beta counts (c_f, d_f) -> pi_f).
    w_e is the posterior probability that edge e is a generative attribute
    of its concept rather than scene clutter; born at pi_f (the sculpted
    confirmation rate of one-shot edges of type f), Bayes-updated at each
    committed match using ratios matching already computes. An edge is
    ACTIVE (scored and indexed) iff w_e >= 1/2 (posterior argmax between
    the two provenance hypotheses; ties resolved active = bold). This
    bounds the influence of liberally acquired one-shot edges (cures edge
    pollution D9) without ever blocking acquisition. WHY THREE RELIABILITY
    TRACKS DO NOT COLLAPSE (minimality defense, owed since v1): crit_e
    prices PRESENCE GIVEN THE CONCEPT (a visibility/typicality statistic);
    w_e prices PROVENANCE (whether the edge is generative at all); pi_f is
    not a third per-edge track but the per-TYPE hierarchical prior from
    which w_e is born. Folding the clutter-bounding role into skeptical b
    counts would corrupt the visibility statistic (occlusion of a genuine
    attribute and absence of a clutter edge would be indistinguishable,
    biasing crit low for real attributes) and acts only at birth, while
    provenance must keep discriminating for the edge's whole life.

E4. THE ATTENDANCE LEDGER (novelty prior state). Decayed, deduplicated
    Good-Turing masses: n~ (total attendance events), N1~ (decayed mass of
    structures ACQUIRED within the memory horizon and not yet attended a
    second time), per-structure decayed attendance a~_C floored at 1, plus
    per-structure bookkeeping (att_C, e_C) and the incrementally maintained
    normalizer Z = sum_C (a~_C + 1). An attendance event is the FIRST
    binding of a tracked instance to a structure within an encounter --
    never per tick; ledger events are journaled during the episode and
    committed at episode close, like all generality updates (8.1).
    SINGLETON MASS IS KEYED TO ACQUISITION RECENCY
    (revision, 8.2): N1~ increments when a structure is CREATED, decays,
    is removed on second attendance, and is restored by merge
    re-accounting; RE-attendance of a floored known structure updates n~
    and a~_C but never N1~ -- recognizing a decayed known kind is evidence
    AGAINST missing mass, and v1's attendance-keyed reset turned every
    environment revisit into a false novelty burst. Yields the novelty
    prior p_new = (N1~ + 1)/(n~ + 2) and the tempered assignment prior
    (Section 3.1). Per-context ledgers with hierarchical smoothing localize
    the novelty rate. LEDGERS ARE SCOPED PER STRUCTURE KIND (concepts and
    contexts keep separate ledgers and separate p_new; context churn cannot
    inflate concept-level novelty). DECAY CLOCK: n~, N1~, a~ all decay per
    attendance event on the global attendance clock with the shared
    rho_ret; the instance-retention horizon is a separate declared
    dependency (Section 11). This one object cures cold-start divergence,
    the churn ratchet, rich-get-richer absorption, and forgotten-concept
    respawn (D1).

E5. COUNT LADDERS for Concept-in-Context membership (the multiset/marbles
    machinery). The single membership PresenceEdge is generalized to a
    chain of ordinary PresenceEdges: rung j = Beta over "a j-th instance of
    C is present given j-1 are". A 1-rung ladder IS the current edge, so
    this is a strict generalization using no new distribution family.
    Scored against a global base duplication ladder (background machinery).
    Section 4.3.

E6. POOLED EXCHANGEABLE RELATION EDGES among same-concept instances in a
    context: pairwise relations between k instances of one concept are
    pooled into one relation ValueEdge population. This removes the
    same-concept part of the quadratic assignment problem and makes
    concept/context statistics provably invariant under marble-identity
    swaps. Section 4.3.

E7. THE JOURNAL (instance-first writes, deferred generality commit,
    invertible sculpts). Per (tracked chain, structure): edge count deltas
    with observed values, NG update tuples, per-event shadow-vs-null signs
    (consumed by the commit gating of 6.3 at zero extra computation),
    created-structure tags. All generality updates during an encounter are
    journaled overlays committed at episode close under the final
    interpretation; conjugate updates (including the beta floor) are
    exactly invertible given the journal, so reopened decisions retract
    cleanly. OVERLAY VISIBILITY RULE (revision): prediction consults live
    structure INCLUDING every overlay, whichever chain created it -- a
    transform acquired for chain A predicts for chain B the same tick, so
    one-shot generality has NO within-episode latency; monitors mask ALL
    uncommitted overlays (Section 6.1). NOTE: this deviates from the tex's
    "sculpt on every successful match" in retraction bookkeeping only (not
    in content, and -- with the visibility rule -- not in use either) and
    needs a ruling.

E8. IDENTITY MONITOR STATE per tracked chain: one wealth scalar W, a lazily
    materialized challenger set with per-component wealths, and the SHADOW
    hypothesis (a virtual concept grown prequentially from the entity's own
    record). Plus, per concept, ONE rollup wealth scalar W_C (the
    cross-encounter accumulator of Section 6.5) and, per structure, an
    action-provenance tag (created-by spawn/split/merge, counterpart id,
    time) supporting the fresh-evidence rule of 8.3. Section 6.

E9. THE RETRIEVAL INDEX: an exact positive-set inverted index over the
    graph's own edges -- per-edge cached positive interval and sup-gain of
    the NET gain g_e = G_e - O_e (Section 3.4; the net form is a v2
    correction), per-concept prepaid-absence scalar B_C and positive-
    absence scalar A_C^+, per-type presence-rate snapshots. A cache of
    quantities the edges already define, never a separate representation
    (the VSA code layer was evaluated and rejected; Section 3.4). Plus
    behavior postings (transform-type postings) used by monitor
    re-arbitration -- an index extension beyond the tex's feature-only
    indexing language.

E10. INTENTION MACHINERY: an INTENTION feature type on the introspective
    saliency channel; anticipated Context instances (ordinary instance-
    layer nodes marked anticipated, with borrowed copy-on-write journaled
    statistics) materialized by Simulation; two Beta counters on the
    INTENTION background node (follow-through rho_ft, derail hazard h_d).
    No new node or edge species. Section 7.4.

### 1.3 What was considered and rejected

- A VSA/holographic code layer as retrieval substrate: rejected for
  (a) completeness -- LSH retrieval is only probabilistically complete, and
  a silent miss becomes a spurious acquisition, i.e. a churn engine;
  (b) tail fidelity -- kernel codes cannot represent Student-t tails and
  evolving degrees of freedom; (c) maintenance coupling -- sculpting forces
  re-coding and bifurcation breaks identity bindings inside bound codes.
  Its one load-bearing idea, the factorization L(F|C) = B_C + sum of
  positive NET gains, is kept as the index's scoring algebra (with the
  net-gain correction of 3.4).
- Loopy factor-graph message passing for scene interpretation: rejected as
  decision machinery (no convergence/MAP guarantee); its lateral-
  consistency intuition survives as deterministic coordinate ascent (ICM +
  2-swap) at snapshot close.
- Discounted-copy seeding of bifurcated concepts (copying the incumbent's
  edges at reduced weight): rejected -- needs a discount constant, imports
  the statistics the entity contradicted, double-counts evidence. Instance-
  record seeding wins; shared structure is recovered later by abstraction.
- Sculpting the global value background and using it as the novelty
  denominator: rejected (the A3 inversion); the base measure stays Uniform.
- Per-concept Chow-Liu dependence trees at match time: rejected (destroys
  the shared-weight trick and index admissibility); the spanning-tree
  computation reappears at consolidation time inside reification.

--------------------------------------------------------------------------
## 2. The main loop, tick by tick
--------------------------------------------------------------------------

A "tick" is one salience-cadence step (the tex's episodic cadence: new
structure when saliency delivers it, not on a clock). A "snapshot" is the
window that becomes one Context. An "encounter" is the span over which a
tracked instance is continuously attended (with inhibition-of-return gaps
bridged by instance tracking); an "episode" is the journal-commit horizon
(context switch; its precise definition is an open item, Section 13).

Per tick:

1. SENSE + EXTRACT. Modality feature extractors produce the feature map.
   Saliency (per modality, plus the introspective channel of Section 7.4,
   with inhibition of return) runs the cross-modal winner-take-all and
   binds the winning locus into a token (FeatureGroup) g. BACKGROUND
   SCULPT: every bound token updates the presence backgrounds q_f (a += 1
   for present types; the absent side is derived by lazy differencing, E1)
   and the pair counters B_fg (co-present pairs). These updates are global
   statistics, not generality sculpts, and are not journaled.

2. WEIGHT PASS. Compute once, before touching any candidate: the token's
   correlation weights w_f(G) = 1/(1 + sum over co-present g' of
   rho0+(f,g')) for each present type f (Section 3.2). These apply
   uniformly to every candidate and leave the novelty score untouched.

3. CANDIDATES. Fast path: the active context K_act's expected members
   (count-ladder rungs with open capacity), episodic-successor contexts'
   expectations, and live track continuations -- proposed, never filtering.
   Slow path: the positive-set index stabbed with g's (type, value) pairs
   (Section 3.4). The slow path ALWAYS runs (exactness); fast-path
   candidates are verified first and their exact scores seed the pruning
   incumbent, so in familiar scenes the index enumeration typically
   verifies no additional candidates -- the tex's "narrowing" realized as
   bound pruning, not as skipping the search (3.3). The union, plus the
   unlimited novelty pool nu, is the interpretation set for g.

4. SCENE INSERTION. Score each interpretation (Section 3.1 equations;
   relation terms linearized against already-interpreted anchor tokens in
   saliency order) and insert g into the running scene assignment by one
   successive-shortest-augmenting-path step at current dual prices; the
   path may reroute earlier tokens whose profit would go negative
   (re-bidding). Provisional interpretation drives within-snapshot priming.
   All writes journaled (E7). [The joint assignment machinery is itself
   AUTHOR-RULING-REQUIRED: Section 12 item 11.]

5. PREDICTION RESOLUTION. For every tracked instance with an open
   prediction, settle it against the observation: compute the observed
   deltas, feed ONE likelihood computation into TWO ledgers -- the sculpt
   journal (credit/debit on the transform used, tex update equations) and
   the monitors (identity monitor of the chain, Section 6, with
   per-encounter event deduplication per 6.1; plan-progress monitor of any
   active intention, Section 7.4; context monitor, Section 4.2).
   Attendance-ledger events are journaled on first bindings (E4) and
   commit at episode close with the rest of the journal (8.1).

6. SNAPSHOT CLOSE (when the salience cadence closes the window):
   a. Exact track binding: Hungarian assignment over tokens x (tracks union
      new-track) -- legal because track terms are linear.
   b. Repair sweeps: ICM (reassign lowest-margin token to its true
      conditional argmax) + 2-swaps until fixpoint under the TRUE
      quadratic objective (capped at the sweep cap of m_att sweeps --
      the attention bound reused -- as an anytime safeguard).
   c. Count bookkeeping: sculpt count ladders at observed multiplicities;
      acquire missing rungs one-shot.
   d. Final per-token verdicts: argmax over {existing} union {nu} at final
      anchors; nu tokens feed the acquisition ladder (Section 5).
   e. Context-level argmax (Section 4): keep K_act, switch, or acquire a
      new Context; write the episodic edge (and Action edge) from the
      previous Context; valence tags attach as sculpted Significance
      ValueEdges (4.1).

7. PREDICT. For each matched (C, K) instance: select transforms by bold
   argmax over smoothed criteriality on (Concept, Context) edges, falling
   back down the ladder of Section 7.2; apply point deltas to produce the
   predicted next state; predictions become open predictions for step 5 of
   the next tick. If an intention frontier is attended, the transition
   mixture of Section 7.4 applies. Action selection reads the predicted
   transitions (habit = strongest sculpted transition; goal bias only via
   the attended-intention mixture).

8. MONITOR BOUNDARIES. Any monitor whose wealth crosses its boundary fires:
   identity monitors trigger the one-shot re-arbitration of Section 6.3
   (reassign / bifurcate / retain); the context monitor triggers context
   re-matching; plan monitors trigger replanning (Section 7.4); the
   concept rollup triggers the retrospective split test (6.5). Firing
   REOPENS; the subsequent argmax decides. SAME-TICK DISCIPLINE
   (revision): simultaneous firings are processed serially, context
   monitor first, then identity chains in decreasing wealth, each
   re-arbitration seeing the structural outcome of the previous one
   (Section 6.3) -- without this, k correlated surprises could mint k
   near-identical spawns.

9. EPISODE COMMIT (at the episode boundary): journal entries commit under
   the final interpretation (bifurcation drops the losing concept's
   entries; terminal-wealth gating per 6.3 applies); merge tests run at
   any confusion events recorded this episode (Section 8.3); reification/
   hoist checks run for concepts whose journaled pair wealth crossed the
   threshold this episode (8.4 -- consolidation is event-driven, no
   schedule constant); chain-end rollup factors accrue (6.5); decay is
   applied lazily on touch (Section 8.2).

--------------------------------------------------------------------------
## 3. Matching in full
--------------------------------------------------------------------------

### 3.1 The scoring equations

Symbols: g = incoming token; f = feature type; x_f = observed value;
E_A(C) = concept C's ACTIVE edges (w_e >= 1/2); crit_e = a_e/(a_e+b_e)
(counts include the innate Beta(1,1)); St_e = Student-t posterior
predictive of edge e (df 2*alpha_e, location mu_e, scale^2 =
beta_e*(kappa_e+1)/(alpha_e*kappa_e), with beta floored per 8.1 so scale >
sigma_f always); q_f = background presence rate; P0_f(x) =
[Phi((rmax-x)/sigma_f) - Phi((rmin-x)/sigma_f)]/R_f ~= 1/R_f = the value
base measure density; w_e = provenance weight; p_eff(e) = w_e*crit_e +
(1-w_e)*q_f; w_f(G), w_f^abs = correlation weights (3.2); p_new, a~_C, Z
from the attendance ledger (E4); v = current valence magnitude; v0 =
valence unit (Section 11).

Per-edge terms:

  PRESENT GAIN   G_e(x) = log[ w_e * (crit_e/q_f) * (St_e(x)/P0_f(x))
                                + (1 - w_e) ]
  ABSENT TERM    O_e    = log[ (1 - p_eff(e)) / (1 - q_f) ]
                        = log[ 1 - w_e * (crit_e - q_f) / (1 - q_f) ]

The second line is an exact identity (substitute p_eff), not a bound.
REVISION: v1 stated a linearized "lower bound" with the inequality
inverted; the exact form matters precisely in the mature-criteriality
regime, where the linear expression understates the penalty by whole nats.

Properties (all load-bearing): G_e >= log(1 - w_e) > -infinity (a present
feature with a badly wrong value is bounded negative evidence, never a
veto); O_e is finite always because w_e < 1 strictly and crit_e < 1
(innate b >= 1); O_e is negative only to the extent C expected f MORE than
background does, and positive for edges born below the background rate.
MATURITY BOUND on O_e: decay (8.2) contracts presence counts toward the
founding state, so the effective a is bounded by ~n_max = 1/(1-rho_ret)
and crit_e <= n_max/(n_max+1); hence O_e >= log(1 - w_e*(n_max/(n_max+1)
- q_f)/(1-q_f)) -- about -3.81 at n_max = 100, w_e = 0.99, q_f = 0.2. A
mature edge's absence penalty is bounded by the retention horizon, never
by lifetime exposure. The quantization step Delta_f multiplies numerator
and denominator of every present term and cancels. PEAK-DENSITY
BOUNDEDNESS comes from the BETA FLOOR (8.1): beta >= alpha*sigma_f^2 after
every update gives predictive scale^2 >= sigma_f^2*(kappa+1)/kappa >
sigma_f^2, so peak density * Delta_f <= 0.399 * Delta_f/sigma_f < 1 for
Delta_f <= sigma_f -- no clamp needed anywhere. REVISION: v1 derived this
from the birth table alone, which is false: under repeated identical
(quantized) readings the tex update leaves beta at ~sigma_f^2 while alpha
and kappa grow, scale^2 ~ 2*sigma_f^2/n falls below sigma_f^2 after ~13
identical readings, and a single hyper-precise edge could come to dominate
every score. The floor is not a score clamp but a statement about sensors:
no reading sequence from an extractor with noise floor sigma_f can certify
precision beyond 1/sigma_f^2; identical quantized repetition is
measurement saturation, not evidence of infinite precision.

Concept score against token g (feature part):

  LLR(C; g) = sum_{f in g, e in E_A(C)}  w_f(G) * G_e(x_f)
            + sum_{e in E_A(C), f not in g}  w_f^abs * O_e

Terms for types not in E_A(C) cancel EXACTLY between the concept hypothesis
and the novelty hypothesis (present: q_f * P0_f on both sides; absent:
(1 - q_f) on both sides) -- unexplained extras are free, which is the
open-world semantics that lets a bear stand in a kitchen. Inactive edges
(w_e < 1/2) are treated as non-edges. This is a DECLARED APPROXIMATION,
not a cancellation (revision): at w_e just below 1/2 with crit >> q_f the
dropped absent term can be ~0.3 nats per edge; the error is bounded by the
activation boundary and corrected as soon as provenance flips. Inactive
edges stay in the graph per the tex's forgetting semantics and reactivate
when one presence-with-matching-value flips their posterior.

Full interpretation weights in the scene assignment (Section 2 step 4),
for token g and interpretation j:

  w(g, j = fresh instance of C [, rung r of context K]) =
      log[(1 - p_new) * (a~_C + 1) / Z]        (tempered prior)
    [ + log(crit(K->C)/q_C) if proposed by the fast path (priming) ]
    + LLR(C; g)                                 (features, above)
    + delta-w_count(r)                          (count ladder, 4.3)
    + sum over anchored tokens h of w_rel(g,h)  (relations, 4.3)

  w(g, j = continuation of track t) = w(g, concept of t) + w_id(g, t)
      where w_id = sum over motion/displacement types of
      log St(d; T_t) - log St(d; B_delta): the observed displacement d
      scored under the track's asserted transform vs the delta background.
      Track capacity = 1 (an instance occupies one locus). New-track
      w_id = 0.

  w(g, j = nu) = log p_new + log(1 + |v|/v0)    (novelty; unlimited pool)

The novelty likelihood is identically 0 by the symmetric construction; only
its prior appears. Valence multiplies the novelty odds (the tex's "valence
multiplies the novelty threshold", derived as a loss ratio; the same factor
lowers monitor boundaries, Section 6.2). The prior gap between any two
concepts is bounded: a~_C in [1, n_max = 1/(1-rho_ret)] gives
Delta_max = log((n_max+1)/2), a constant derived from the retention decay
rho_ret -- e.g. rho_ret = 0.99 gives Delta_max = 3.92 nats. Any likelihood
differential exceeding Delta_max beats any popularity advantage: the
m = 500 dog can no longer absorb cats (D1 cure). SCALE NOTE: Delta_max
bounds the concept-vs-CONCEPT gap only; the concept-vs-NOVELTY gap grows
like log Z with ontology size -- see 8.2's scale honesty and the merge
backstop that bounds its consequence.

DECISION: each token's final verdict is argmax over its interpretation set.
Novelty winning = acquisition (Section 5). This argmax is exactly the
tex's match-vs-acquire, with all thresholds replaced by computed scores.

Worked anchors (condensed from the verified repair examples; operating
points now stated so every figure is reproducible):
- One-shot re-recognition (D2 cure): hue range R_f = 256, sigma_f = 2,
  q_f = 0.1, founding x = 5 -> birth NG (5, 1, 1, 4); re-observation
  x = 5.3 scores +4.67 nats on that edge at w_e = 1/2 (the defective
  conflated design scored +0.001). (At q_f = 0.5 the same case scores
  +3.08 -- the anchor is q_f-dependent, as all presence ratios are.)
- First occlusion (D3 cure): fresh 5-feature concept, 1 occluded, q_f =
  0.1, w_e = 1/2, R_f/sigma_f ~= 19, re-observation at founding values:
  four present terms +2.79 each, occlusion term exactly
  log(1 - 0.5*(2/3 - 0.1)/0.9) = -0.378 (was minus infinity); total
  +10.77 -> match, no duplicate.
- Symmetric absence (D3 cure): 12-edge fresh concept ((2,1) edges, w_e =
  1/2, R_f/sigma_f ~= 33), 3 visible, q_f = 0.5: asymmetric scoring gave
  -2.54 (duplicate spawned); symmetric gives +3.70 (correct match; each
  absent term is exactly -0.182).
- MATURE OCCLUSION (new in v2; the audited inversion regime): 12 edges at
  the decay ceiling (a = 100 = n_max, w_e = 0.99, q_f = 0.2), 3 visible /
  9 self-occluded (first rear view). Exact O_e = -3.81 per occluded edge;
  the 9 occluded types are strongly co-present in the background (one
  kind, ~100 sightings), so with avg rho0+ = 0.5 the co-absence weight is
  w^abs = 1/(1 + 8*0.5) = 0.2 and the absence total is -6.9 -- the
  co-occluded bundle pays roughly one member, which is the design intent
  of 3.2 made load-bearing here. Present side: three mature edges at
  floored scale contribute ~+5.0 each (peak gain ln(0.99 * 4.95 * 50) ~
  5.5), weighted by w_f ~ 0.6 -> ~+9.0; the tempered prior of a
  well-attended concept adds ~+1 against the novelty bar at N = 10^3.
  Total ~ +3: match survives. All three corrections are load-bearing --
  with a linearized O_e, unit absence weights, and no decay ceiling the
  same case scores ~ -25 and spawns a rear-view duplicate. The variant
  with only 1-2 visible features remains a declared stress case (gap 15);
  the near-spawn merge test is its backstop.
- Edge pollution (D9 cure), restated reproducibly: 30 clutter edges from
  one anomalous encounter, each fresh ((2,1), w_e = 1/2), q_f = 0.5: cost
  30 * (-0.182) = -5.5 nats (not -20.8, the pre-provenance asymmetric
  cost) on the next scene-shifted encounter; with the present side at
  +9.3 the match survives at +3.8, after which the clutter edges'
  provenance drops below 1/2 and they deactivate; encounter 3 scores
  clean.

### 3.2 Correlation weights (D6 cure)

Extractor outputs are heavily correlated (a dozen edge detectors on one
contour; fur AND four legs). Naive per-edge summation counts one world
event several times. The key structural fact: inflation is driven by
correlation SHARED between the candidate and the background; that is what
makes the correction concept-independent and cheap.

From the pair counters B_fg (E2), with N = global FeatureGroup count and
one virtual observation at independence:

  p_fg    = (n_fg + q_f*q_g) / (N + 1)
  rho0    = (p_fg - q_f*q_g) / sqrt(q_f(1-q_f) q_g(1-q_g)),
  rho0+   = max(0, rho0)
  w_f(G)  = 1 / (1 + sum over co-present g' in G, g' != f, of rho0+(f,g'))

computed ONCE per token, before any candidate is touched; every candidate's
present terms are multiplied by w_f(G); the novelty score is untouched (its
terms are identically 0). Absent terms get the mirrored weight over the
co-absent set:

  w_f^abs = 1 / (1 + sum over co-absent correlated partners g in
                 (E_A(C) \ G), g != f, of rho0+(f,g))

mirroring w_f(G) with the co-absent set in place of the co-present one
(a co-occluded bundle pays roughly one member's penalty instead of k),
computed incrementally from a cached per-concept row sum during
verification of survivors. The co-absence side
is not a refinement: it is load-bearing in the mature-occlusion regime
(3.1 anchor) -- features of one well-known kind are strongly co-present in
the background, so their joint absence is nearly one event, not nine.

Why this form: for a common mean shift under an equicorrelated block with
correlation rho shared by both hypotheses, the exact joint LLR equals the
row-sum-weighted naive sum POINTWISE (w = 1/(1+(k-1)rho)); for binary
bundles at rho = 1 it recovers exactly log(crit/q) instead of k times it;
for AR(1) chains it is conservative within 2-7 percent (measured). The
positive-part clamp guarantees never-more-than-naive evidence. The ledger
classification is [D under the equicorrelation model] -- exactness is
proven there and only there; no general error bound exists (gap 4).
Verified consequences: the dappled-shadow over-split flips from S(dog) =
-13.45 (duplicate) to +15.24 (match); the shared-contour over-merge flips
from +24.0 (wrong absorb) to -3.10 (correct novelty).

The same construction applies uniformly to: transform-surprise increments
in monitors (weights from co-change counters over delta types; validity
caveat stated in 7.3), and context-level membership terms (pair statistics
from the per-context co-member records, bounded per E2). Tier 2 --
reification as the STRUCTURAL decorrelator that permanently removes
concept-specific excess correlation -- lives at episode commit (Section
8.4).

### 3.3 Fast path and slow path

FAST PATH (top-down): the active context K_act and its episodic successors
supply expected members; each expectation is scored EXACTLY (no
approximation) and contributes candidates plus the bounded priming factor
log(crit(K->C)/q_C). The fast path is a CANDIDATE GENERATOR, never a
filter: it can add interpretations, it can never exclude one. Priming is a
floored, bounded prior term while likelihood accumulates linearly in
observed features -- which is why the bear beats the kitchen's prior
(Section 10.2).

HOW THE FAST PATH "NARROWS THE SEARCH" (honest restatement of the tex's
role; revision): the slow-path stab always runs -- exactness admits no
exception -- but fast-path candidates are verified FIRST and their exact
scores seed the index's pruning incumbent (3.4). In a familiar scene the
expected member's score sits above every remaining admissible bound, so
the enumeration verifies zero further candidates: the tex's narrowing is
realized as narrowing of VERIFICATION via bound pruning, never narrowing
of CANDIDACY. v1 left the two readings ("union always" vs "slow path only
on fast failure") ambiguous; the second reading would falsify the
exact-argmax guarantee and is rejected.

SLOW PATH (bottom-up): the index of 3.4, run over all of g's (type, value)
pairs and relation observations to already-matched instances. ACQUISITION
REQUIRES THE SLOW PATH: no structure is acquired on fast-path failure
alone; novelty must win the global argmax. This single rule derives
bear-in-kitchen (incongruent context cannot cause spurious acquisition or
block recognition).

### 3.4 The retrieval index (D10 cure)

One substrate: an exact positive-set inverted index over the graph's own
edges, scored with the factorization

  L(F|C) = B_C + sum over present types with an active edge of g_e(x_f)

  B_C    = sum over ALL e in E_A(C) of O_e     (prepaid absence, cached)
  g_e(x) = G_e(x) - O_e                        (NET posting gain)

REVISION (the algebra v1 got wrong): v1 posted g_e = G_e, which
double-charges every present edge's absence term -- B_C prepays O_e for
all active edges, so the present gain must REFUND it. The identity at unit
weights: sum_present G_e + sum_absent O_e = sum_all O_e + sum_present
(G_e - O_e) = B_C + sum_present g_e. With v1's g_e the score understates
every concept by sum of O_e over its PRESENT edges (0.94 nats on a 3-edge
toy; worst exactly for concepts whose observed features are most
criterial), and because the same error sat in the cached sup-gains, the
"admissible" bound could fall below the true score and silently prune the
true argmax -- the precise churn engine the exactness claim exists to
exclude. Everything below uses the net gain.

POSTINGS. Each edge caches its positive set P_e = {x : g_e(x) > 0} and its
sup-gain g_e^max = G_e^max - O_e. COMPOSITION SIMPLIFICATION: because the
value base measure P0_f is (near-)constant over the range -- the birth-spec
adjudication -- and O_e is a constant in x, g_e(x) is a monotone transform
of the unimodal St_e(x) shifted by a constant, so P_e is a SINGLE interval
(the multi-component/tail-ray machinery of the donor design arose from
scoring against a sculpted Student-t background, which this synthesis
rejects). Endpoints are found by 1-D root-finding and rounded OUTWARD, so
numeric tolerance can only widen, never break, admissibility. Postings
live in per-type interval trees.

STALENESS DISCIPLINE, split by dependency:
- Edge-side: REFRESH-ON-SCULPT. An edge's cached interval, sup-gain, and
  its concept's B_C / A_C^+ deltas are recomputed transactionally with the
  conjugate update. Only the matched concept's ~d edges sculpt per turn
  (O(d log E) write work), and no query ever sees an edge-stale bound.
  This closes the verified mode-rise hole: sculpting can RAISE peak
  predictive density (bounded now by the beta floor, but a rise is a rise
  -- stale bounds would understate and prune the true argmax).
- Background-side: the index scores against a frozen per-type SNAPSHOT of
  q_f, corrected exactly at query time by a per-type scalar (the value-side
  background G0 never changes, so the correction is value-independent --
  another simplification bought by the uniform base measure). Slack for
  possibly-missed stabs is added to bounds; bounds are provably admissible
  at ANY staleness, so snapshot refresh is a pure-efficiency policy
  (amortized doubling), decision-irrelevant by construction.

BOUNDS AND PRUNING. Exact verification recomputes the direct weighted form
sum_present w_f G_e + sum_absent w_f^abs O_e; the index needs only an
ADMISSIBLE upper bound on it. Writing G_e = g_e + O_e:

  LLR <= sum over stabbed edges of w_f(G) * g_e^max  +  A_C^+  +  slack

where A_C^+ = sum over active edges of max(0, O_e) is the cached
positive-absence scalar (usually 0; nonzero only for edges born below the
background rate). Admissibility: a present edge NOT stabbed has g_e(x) <=
0 by the positive-set property (drop, conservative); every absent term
w^abs * O_e <= max(0, O_e); and 0 < w_f <= 1 only tightens positive gains.
Candidates are verified exactly in decreasing bound order; enumeration
stops when the next bound falls below the best exact score (seeded by the
novelty score and the fast-path candidates' exact scores, 3.3). The
returned argmax is the TRUE argmax over all N concepts union novelty, at
any staleness: the index changes WHO is examined, provably never WHAT
wins. This exactness is not a luxury -- a silently missed candidate
becomes a spurious acquisition, i.e. churn.

MAINTENANCE. Acquisition: d posting inserts + B_C/A_C^+ + stratum entries,
O(d log E); a new concept can win its second encounter the same turn --
and postings inserted mid-tick are visible to later work in the same tick
(consumed by the same-tick discipline of 6.3). Bifurcation: insert the
child's postings; invert the journaled parent sculpts; refresh touched
caches. Decay: lazy on read; a posting whose decayed gain is nowhere
positive is dropped (decision-lossless); a concept with B_C + sum of
positive g_e^max < 0 is bottom-up unreachable for every possible token and
is demoted from the index (lossless) while remaining reachable top-down
via context expectations -- "hard to reach but not gone", at the index
level. RE-ADMISSION IS TRANSACTIONAL (revision): the reachability sum is
recomputed inside the same refresh-on-sculpt transaction that updates a
touched edge's cache -- including top-down sculpts of a demoted concept
via context expectations -- and a sculpt that flips the sum positive
re-admits in that same transaction. The dormancy hysteresis band therefore
operates only on the demotion side, entirely within the unreachable
region, where it is provably decision-irrelevant. (v1 listed the band
among provably-irrelevant conventions while letting it delay re-admission;
during such a delay a bottom-up token whose true argmax was the demoted
concept would be silently missed -- a spurious-acquisition channel that,
worse, never triggers a merge test because the demoted incumbent is never
examined.)

BEHAVIOR POSTINGS (extension flag): transform-type/delta-bucket postings
map behavioral outcomes to concepts, used by monitor lazy materialization
and flip-time retrieval (Section 6). Same machinery; beyond the tex's
feature-indexing language; needs a ruling.

### 3.5 Complexity claims, with their honest conditions

Per token: weight pass O(|G| * pair-degree); stab O(log E_t + R_t) per
observed type; verification O(K * (d + n)) for K surviving candidates,
where d = active edges per concept and n = relation observations
linearized against anchored tokens (symbols defined here and in Section
9). Scene-layer work after candidate generation is constant-bounded
(attention bounds tokens per snapshot at m ~ 4-8).

The honest worst case is Theta(N) stabbed postings, and no exact algorithm
can beat it: any exact-argmax procedure must examine every concept whose
admissible bound exceeds the winner, and a flat population of
near-duplicates makes that Omega(N) (an informal adversary sketch, not a
formal lower bound). SUBLINEARITY IS A PROPERTY OF THE ONTOLOGY, NOT OF
THE ALGORITHM. Expected stab load per type is sum over edges of the
base-measure mass of their positive intervals; hoisting shrinks exactly
this sum (a shared feature appears once at the parent stratum; verified:
10,000 white-hue concepts cost 10,036 accumulator touches flat, 37
hoisted). THE TRIGGER IS NOW CONCRETE (revision -- v1's "persistently
co-stabbed" had no statistic and smuggled a free fan-out): co-stabbing IS
co-activation, and co-activation feeds the SAME pair wealth that drives
reification (8.4). Sibling strata repeatedly stabbed by the same tokens
accumulate pair wealth at the co-stab rate, so any persistently co-stabbed
set hoists after finitely many events (wealth crosses the reused novelty
cost log(1/p_new)); no free constant enters the MECHANISM. The fan-out f
appears only in the COMPLEXITY claim, as the REALIZED post-hoist branching
factor -- an emergent, reported property of the ontology, not a set
constant (ledger entry under EMERGENT/REPORTED) -- and the bound
O(m (log E + f log_f N)) is explicitly conditional on the realized
stratification: balanced strata and sibling residual positive-set overlap
averaging <= 1/f. Without those conditions, O(N) transiently, bounded by
abstraction latency = pair-wealth accumulation (~3-5 co-stabbed events for
strong bundles) + at most one episode (event-driven consolidation, 8.4).

--------------------------------------------------------------------------
## 4. Context matching and acquisition (same machinery one level up)
--------------------------------------------------------------------------

### 4.1 The context-level argmax

At snapshot close, the "token" is the set of matched concept instances with
their measured pairwise relations; the "candidates" are Contexts; the
"features" are memberships and relations. Everything from Section 3 applies
with the substitutions:

- q_f -> q_C: the background base rate at which concept C appears in any
  snapshot (per-concept background node, sculpted on every snapshot via
  the lazy-differencing representation of E1 -- O(members) per snapshot,
  never an O(N) absent loop).
- Value terms -> relation ValueEdges: pairwise distance/orientation values
  scored by their Student-t predictives against relation-type base measures.
- Presence terms -> COUNT LADDER terms (4.3): the likelihood of observing
  k_C instances of member C.
- Priors: per-context attendance ledger entries a~_K with the same
  tempering and floor; novelty prior p_new|X hierarchically smoothed toward
  the global rate: p_new|X = (N1~_X + 2*p_new)/(n~_X + 2), so the
  well-known kitchen is conservative while a new street is open.
- Fast path: episodic-successor edges of the previous Context carry the
  transition prior (the habit statistics); bottom-up candidates come from a
  concept->context inverted index.

Score of context K:

  S(K) = log[(1 - p_new|prev) * (a~_K + 1)/Z_K]
       + log P_trans(K | K_prev, action)          (transition term, smoothed)
       + sum over member concepts C of w_count(k_C; ladder(K, C))
       + sum over instance pairs of w_rel(...)     (relation LLRs)
  S(nu_K) = log p_new|prev + log(1 + |v|/v0)

The transition term uses a SINGLE smoothed successor distribution (the
graph-structural audit's double-count fix): P_trans has escape mass for
novel successors and never charges H_new a transition term it does not
charge incumbents. Membership occlusion is bounded (smoothed hazards); a
context missing one expected member degrades, never disqualifies -- so the
kitchen survives the bear.

SIGNIFICANCE IS SCULPTED, NOT FLAGGED (filling a v1 hole the tex's
sculpted-relationship list requires): the Context ~> Significance edge is
an ordinary ValueEdge -- an NG over the signal's magnitude, datum-seeded
per the birth table on first tagging and sculpted by the tex update on
later visits -- so a context's valence has a learned distribution, and
|v| in the scoring formulas reads its predictive mean when no live signal
is present.

DECISION: argmax over {retained K_act} union {successor candidates} union
{index candidates} union {nu_K}. Acquisition fires when nu_K wins, or (tex
rule) when a concept was matched by the slow path with no associated
context. A fresh Context is written one-shot: member count-ladder rungs at
the founding state for the observed multiplicities, relation ValueEdges
datum-seeded per the birth table, episodic + action edge from the
predecessor, Significance ValueEdge if a signal is present.

### 4.2 The context identity monitor

The current context K_act carries an always-on monitor (null: "still in
K_act"), the same e-process species as Section 6 with the challenger
mixture = episodic successors + nu_K, evidence events = member
arrivals/departures and relation resolutions at snapshot cadence
(per-tenure deduplicated, rule R4). BOUNDARY (declared -- v1 left this
alpha smuggled): the same alpha_s0, spent per CONTEXT TENURE (each
committed context spell is one chain); it appears in the ledger next to
the identity alpha. Firing reopens the context decision (re-run the argmax
of 4.1); it never evicts by itself, and in the same-tick discipline of 6.3
it is processed FIRST, so one context switch can explain many member-level
surprises before any identity monitor spends its alpha. Note the open
stability item: contexts currently have no merge machinery, and
rearrangement-heavy environments can spawn contexts indefinitely (Section
13).

### 4.3 Count ladders and pooled relations [AUTHOR-RULING-REQUIRED]

COUNT LADDER. Membership of C in K is a chain of PresenceEdges; rung j is
a Beta over "a j-th instance is present given j-1 are", with smoothed
hazard theta_j (counts include the innate (1,1)). Likelihood of count k:

  P(count = k) = [prod_{j<=k} theta_j] * (1 - theta_{k+1})
  w_count(k)   = sum_{j<=k} log(theta_j / q_j)
               + [rung k+1 exists] * log((1-theta_{k+1})/(1-q_{k+1}))

scored against a global base duplication ladder q_j (background machinery,
sculpted on every snapshot). OPEN-WORLD NORMALIZATION, STATED (v1 left it
implicit): for a finite ladder the probabilities over k deliberately do
not sum to 1 -- counts beyond the top rung are unscored, exactly as
unexplained feature types are free in 3.1, until the missing rung is
acquired one-shot. Declared semantics, not an oversight. Sculpting on a
committed match with count k: rungs 1..k get a += 1; rung k+1 (if present)
gets b += 1; higher rungs are conditional and untouched. First sight of
count k creates rungs 1..k one-shot; a later k+1-th instance acquires rung
k+1 one-shot (a rung is an edge -- the cheapest rung of the acquisition
ladder). A 1-rung ladder is exactly the tex's current membership edge, so
this is a strict generalization; still, multiset membership is beyond the
tex's Beta machinery and needs a ruling.

Worked anchor (marbles), operating point now stated: hand-with-marbles
context seen 6 times with counts [3,3,3,3,3,2] -> rung thetas (7/8, 7/8,
6/8); base duplication hazards at that point (q_1, q_2, q_3) = (0.50,
0.27, 0.20). Then LLR(count=3) = +3.06 nats (multiplicity is positive
evidence); LLR(count=2) = +0.57 (one occluded marble degrades, never
disqualifies); LLR(count=1) = -1.20, finite (v1 printed -1.95 from an
unstated operating point; the figure above is exact at this one).

POOLED RELATIONS. Same-concept instances are exchangeable: pairwise
relations among the k instances are pooled into ONE relation ValueEdge
population. This (a) removes the same-concept part of the QAP entirely and
(b) makes concept- and context-level statistics invariant under identity
swaps among the marbles -- the swap residue degrades exactly to the tex's
lossy instance memory (Section 10.3). Role-differentiated duplicates
(big-left/small-right) surface later as misfitting pooled statistics and
route through the ordinary prediction-failure/bifurcation machinery.
Needs a ruling as a design choice.

SWAP-CORRUPTION BOUND (margin theorem, verified): if the committed
interpretation differs from the identity-corrected one by a permutation of
same-concept tracks, the excess transform surprisal committed to the
journal equals minus the commitment margin: corruption is over-confirmation
of at most |margin| nats, never high-surprisal junk (large-error deltas
lose by margins growing quadratically in the error and are never
committed; verified -19.5 nats for a gross misbind vs a 0.354-nat margin
for a genuinely ambiguous crossing, with per-event mu bias <= gap/(kappa+1)
= 0.004).

--------------------------------------------------------------------------
## 5. Acquisition arbitration: smallest-structure-first
--------------------------------------------------------------------------

### 5.1 The ladder and the escape-locus rule

Structures are ordered by size: EDGE (feature edge, relation ValueEdge,
count rung) < TRANSFORM < CONCEPT < CONTEXT. The ESCAPE-LOCUS RULE names
which to acquire: acquire the unique SMALLEST structure whose acquisition
turns the failing term positive; a larger structure may be acquired only
when every smaller locus is already explained. This is the
assignment-duality arbitration principle ("the LP localizes blame"), kept
verbatim:

- Match succeeded, but g contains present features -- or measured
  relations to anchored instances -- with no edge on C (or on (C, K)) ->
  FEATURE / RELATION EDGE(S), one-shot, journaled, provenance-weighted
  (E3). The EDGE rung covers all edge species, including new relation
  ValueEdges within an EXISTING context (named explicitly in v2; v1 left
  this branch implicit). No test: liberal acquisition is safe because
  influence is bounded by w_e.
- Match succeeded, count exceeds the ladder -> COUNT RUNG, one-shot.
- Concept and context fine, observed delta of a type with no transform on
  (C, K) -> TRANSFORM, one-shot at the birth state; if an existing
  transform mispredicted, it takes the b += 1 debit AND the observed
  transform is acquired alongside; smoothed-criteriality argmax plus
  forgetting arbitrate rivals over time. (The smoothed birth state 2/3
  cures the audited one-noisy-frame flip: a debited incumbent at, say,
  (10,2) -> 0.83 still outranks a fresh rival at 2/3.)
- No concept interpretation beats novelty for the token -> CONCEPT
  (Section 5.2).
- Concepts fine, co-occurrence/relations unexplained (nu_K wins) ->
  CONTEXT (Section 4.1).
- Cross-time identity failing (monitor fires) -> the re-arbitration of
  Section 6.3, which may REASSIGN (no new structure), BIFURCATE (new
  concept), or RETAIN. Sub-boundary cross-encounter drift -> the rollup of
  6.5 and its retrospective split test.
- Plan-progress failing (intention monitor fires) -> replan (Section 7.4);
  never a world-model acquisition, because perception was never wrong.

### 5.2 The birth table (exact founding states)

All presence counts include the innate Beta(1,1); NG = (mu, kappa, alpha,
beta); sigma_f = extractor noise floor; R_f = calibrated range.

1. Background node B_f (true cold start; innate endowment): presence
   Beta(1,1) -> q_f = 1/2, sculpted on every extraction; G0_f =
   Uniform(R_f), never sculpted; confirmation ledger (1,1) -> pi_f = 1/2.
2. Feature ValueEdge (founding or on-match): presence (a,b) = (1,1) +
   presence/absence tally of f over C's retained instances INCLUDING the
   current one (founding: (2,1) -> crit 2/3; an on-match edge on a concept
   with m_inst prior instances lacking f (m_inst = the prior-instance
   count, not the attention bound): (2, 1+m_inst) -- automatically skeptical in
   proportion to recorded history, derived from stored state, no
   constants); w_e = pi_f; NG = the exact conjugate posterior of the
   DECLARED NOVELTY VALUE PRIOR under the founding datum. The declared
   prior is (mu0 = uniform over R_f (improper limit), kappa0 = 0, alpha0 =
   1/2, beta0 = sigma_f^2); one application of the VERBATIM tex update
   with datum x yields NG = (x, 1, 1, sigma_f^2): df = 2, the minimal
   proper heavy-tailed predictive, and one-shot predictive scale^2 =
   2*sigma_f^2 = exactly the variance of a second reading of the same
   underlying value. REVISION: v1 declared alpha0 = 1 with a datum-init
   that "bypassed the first update", which made the overview's "the
   structure is literally the novelty posterior" false as algebra (the
   true one-datum posterior from alpha0 = 1 is (x, 1, 1.5, sigma_f^2):
   df = 3, predictive scale^2 = (4/3)*sigma_f^2 -- a different state than
   the one declared). With alpha0 = 1/2 the tex
   update applies verbatim from observation 1, there is no bypass and no
   ruling flag on the first update, and the posterior claim is exact; the
   PRIOR itself is the declared convention (ledger).
3. Pure PresenceEdge (concept->instance, context relationship, (C,K) ->
   transform): (2,1), predictive 2/3; occlusion contribution 1/3 > 0
   forever; a fresh transform fires on the very next encounter via argmax
   (no dead zone).
4. Transform delta edge (observed delta d): prior (mu0 uniform over 2*R_f,
   kappa0 = 0, alpha0 = 1/2, beta0 = 2*sigma_f^2) -> posterior after the
   founding delta: NG = (d, 1, 1, 2*sigma_f^2) (a delta is a difference of
   two readings); delta base measure = Uniform(2*R_f), noise-smoothed;
   persistence is NOT part of the base measure -- it is the structural
   terminus of the prediction ladder.
5. Concept: node + row-2 edges for every present feature (each with w_e =
   pi_f) + instance edge + context-relationship edges into the committed
   context with relation ValueEdges seeded per row 2 (relation extractors'
   sigma). Identity: concept state = novelty posterior = G0 combined with
   the datum, materialized only for present features; absent types remain
   implicit in B_f, which the same event sculpts. The ledger records the
   acquisition as the concept's first attendance (and its N1~ increment,
   E4).
6. Context: member count-ladder rungs (1,1) + snapshot tally (founding
   (2,1)) with context-level provenance; relation ValueEdges datum-seeded;
   episodic + action edge from the predecessor; Significance ValueEdge if
   a signal is present (4.1).

Bifurcated concepts are born differently: they are the materialized SHADOW
(the prequential replay of the entity's record; Section 6.3) -- richer than
row 5 because the record already contains behavior.

### 5.3 What acquisition costs and certifies

Because the acquired structure is the winning hypothesis's posterior, the
"model cost" of acquisition is exactly the novelty prior it had to
overcome: log(1/p_new) (+ the valence shift). A bifurcation additionally
carries a certificate: the challenger out-predicted the frozen incumbent by
at least the monitor boundary (>= log(1/alpha_s(v)) nats) on real data
before the new concept existed as structure. A rollup split (6.5) carries
the analogous certificate at the population level. Tier-1 structures
(edges, rungs, transforms, instances) carry no certificate and need none:
their influence is bounded (provenance weights, smoothed criteriality) and
their wrongness is self-correcting through sculpting and decay.

--------------------------------------------------------------------------
## 6. Identity monitors and bifurcation (D4 cure)
--------------------------------------------------------------------------

The design separates WHEN from WHAT. An always-on e-process decides WHEN an
identity commitment is reopened; a one-shot exact re-arbitration over the
full record decides WHAT the entity is. Neither trusts the other's
rankings, and neither trusts the initial match's pruned rankings (the
audited unreliability of runner-up orderings at high evidence).

### 6.1 The e-process construction

When matching boldly commits tracked entity (chain) x to concept C0, a
test-martingale starts with:

- NULL = C0 FROZEN AT COMMIT, implemented by MASKING: the null is the last
  COMMITTED state of C0. Because generality commits are deferred (E7),
  everything acquired during the episode -- by ANY chain -- exists as
  journal overlays, and the monitor scores every event with ALL
  uncommitted overlays masked, whoever created them. REVISION: v1 masked
  only the scoring chain's own overlays; that let a second concurrent
  instance of the same unrecognized kind hand the incumbent credit for
  structure the FIRST instance's record deposited -- two stray cats in one
  episode teaching dog to flee, chain B's wealth stalling below boundary,
  and cat behavior committing into dog at episode close: the greedy-
  absorption defect resurfacing exactly in the common case (litters,
  flocks, pairs). Committed-state masking closes the leak. Prediction, by
  contrast, consults live structure INCLUDING every overlay (E7): bold
  one-shot use is preserved for every concurrent instance -- the flee
  transform acquired for chain A predicts flee for chain B the same tick.
  The incumbent never earns identity credit for structure acquired to
  explain entities still under test; it uses that structure freely.

- CHALLENGER = a predictable mixture of:
  (i)  all other concepts, weighted by their COMMIT-TIME tempered ledger
       masses (a~_j + 1) (frozen at commit: predictable) -- lazily
       materialized by the index (feature bindings and behavior postings
       retrieve rivals; a newly materialized component is retroactively
       scored on the stored record);
  (ii) the SHADOW: a virtual concept seeded empty and grown prequentially
       from this entity's own record -- it scores each event under its
       current state (background for first occurrences), then updates by
       ordinary sculpting; a valid predictable betting strategy that turns
       the entity's self-consistency (second flee, second hiss) into
       wealth; virtual mass 1;
  (iii) the background M0 itself, virtual mass 1.

- EVIDENCE EVENTS, PER-ENCOUNTER DEDUPLICATED (rule R4, now applied to
  behavior too -- revision): (a) the first binding of each feature/
  relationship type per encounter; (b) for behavior, the first resolution
  of each transform type per encounter, plus at most one further increment
  per type when the outcome CHANGES to a delta bucket not already scored
  this encounter. Dwell on a constant behavior therefore contributes
  exactly ONE increment regardless of duration: a known dog rolling in the
  grass for five salience ticks moves the monitor once (~+2 nats), not
  five times. v1's "each transform resolution at a timeline tick" was a
  dwell-time ratchet -- staring at one sustained benign novelty could
  force a bifurcation of a visually identical duplicate (using the cat
  increments, W crossed 6.91 at resolution 5 of a single rolling bout).
  Distinct surprises (flee, hiss, claw) are distinct types and still
  accumulate: the cat walkthrough is unchanged. Pre-commit features are
  spent evidence (they chose the null) and do not enter the monitor; they
  return at re-arbitration.

- INCREMENTS: for event o, each hypothesis X scores the log-ratio r_X(o)
  against background using the Section 3.1 semantics (features) and the
  smoothed transform predictive crit*St_T + (1-crit)*bg (behavior), with
  correlation weights from the co-change counters applied uniformly (with
  the validity caveat of 7.3). Each increment is bounded below by
  log(1-crit): occlusion never disqualifies, no infinities, and genuinely
  stochastic outcomes of a CORRECT concept give negative expected drift
  (no ratchet; verified in the donor audit). Wealth update per event:

    W += log[ (sum_j m_j e^{r_j(o)} + e^{r_shadow(o)} + 1) / Z_mix ]
         - r_C0-masked(o)

  with per-component wealths W_j kept alongside (retrieval hints only).
  THE NORMALIZER, DEFINED (revision -- v1 left Z_mix undefined, and the
  natural "materialized mass" reading destroys validity: E_null[e^inc] ~
  1.5 in a two-rival Gaussian Monte Carlo): the mixture weights are the
  ledger masses m_j = (a~_j + 1) (m_j = ledger mass, not the attention
  bound) and

    Z_mix = sum over ALL concepts j != C0 of (a~_j + 1)  +  2

  are FROZEN AT COMMIT TIME (predictable; computed O(1) as Z_commit -
  (a~_C0 + 1) + 2 from the ledger's incrementally maintained Z). Two rules
  make the construction a valid e-process under lazy materialization:
  (i) the normalizer is ALWAYS the full population mass above -- never the
  mass of the materialized subset; an unmaterialized component contributes
  0 to the numerator, which only UNDERSTATES wealth (conservative);
  (ii) retroactive scoring on materialization restores exactly the wealth
  of the fixed full mixture run from commit. Then E_null[e^increment |
  past] = (sum_j m_j + 2)/Z_mix = 1 with every component materialized and
  <= 1 otherwise, so Ville applies. The "exactly equivalent to a fixed
  mixture" inheritance claim is true UNDER THIS NORMALIZER and commit-time
  weights, and under no other reading.

### 6.2 Firing

FIRE when W >= B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)).

alpha_s0 is the lifetime false-split rate per tracked chain, and its
guarantee is SCOPED (revision -- v1 overstated it): Ville's inequality
bounds sup-wealth crossings when the data are generated by the NULL MODEL,
i.e. the frozen committed P_C0. alpha_s0 is therefore "P(this monitor
ever fires | the committed model is an adequate predictor of this
entity)". It is NOT "P(fires | the entity truly is a C0)": a genuine
instance monitored under a young, badly sculpted C0 (means off,
criterialities miscalibrated) has positive expected drift against its own
concept and fires at rates the guarantee does not cover -- model
misspecification of the null is a distinct error channel from the
attention-selection channel, and both are declared in gap 3. The
architecture's answer to the misspecification channel is that such a
firing is cheap and self-limiting: re-arbitration over the full record
will normally RETAIN (the shadow must beat the incumbent on everything,
including all it got right), the retain backstop enriches the record, and
the restarted monitor runs against a better-sculpted null. But the
error-rate LANGUAGE is model-scoped, and realized early-life reopen rates
will exceed alpha_s0.

Valence lowers the boundary (high-stakes surprises reopen identity sooner)
at an interpretable stake-scaled error rate; the clamp at 0 is declared
(the audit's unclamped form let high valence push alpha past 1). The
guarantee holds at the largest alpha actually used, and each restart after
a retain-verdict spends alpha again (k firings <= k*alpha) -- both stated
honestly rather than hidden. CLAMP ENDPOINT, STATED (revision): at |v| >=
v0*(1/alpha_s0 - 1) (~1000*v0 at alpha_s0 = 1e-3), B(v) = 0 and the
monitor fires on its first positive increment -- the guarantee is traded
away entirely in that regime by declared design (panic reopens
everything), at the cost of a re-arbitration per positive-increment event
while the valence persists.

### 6.3 Flip-time re-arbitration

On firing, assemble the entity's FULL record R (pre-commit features with
values, relationships, transform outcomes -- already stored by
instance-first writes) and score, exactly and from scratch:

  Cand = {C0 frozen} union {materialized components}
         union SlowPathRetrieve(R)          (fresh retrieval keyed on ALL
                                             of R: features AND behavior
                                             postings)
         union {shadow}
  S(X)  = log(mass_X) + sum over o in R of r_X(o)
  X*    = argmax S     (novelty enters as the shadow; priors from the
                        ledger; nothing reused from the initial match's
                        pruned rankings)

Decision:
1. X* = existing rival C' -> REASSIGN: discard C0's entity-tagged
   overlays; downdate any already-committed contributions of this chain via
   the journal (exact conjugate downdating, verified invertible); replay R
   into C' with ordinary sculpting; link the instance; ledger attendance
   for C'. This is why the second cat FEEDS cat instead of spawning cat_2.
2. X* = shadow -> BIFURCATE: materialize the shadow as the new concept
   (its summaries ARE the replay of R), with the certificate of 5.3; same
   cleanup of C0. Seeding adjudication: instance-record seeding beats
   discounted-copy (Section 1.3); shared structure (fur, four legs) is
   recovered later by abstraction/hoisting -- the tex's own division of
   labor.
3. X* = C0 -> RETAIN, with the anti-absorption backstop: events where the
   shadow out-predicted the frozen incumbent are NOT committed into C0's
   generalities (they stay instance-only); the shadow and record persist
   across the chain (decaying with instance retention); the monitor
   restarts at 0 with this enriched, still-predictable state. Insufficient
   evidence DEFERS; it is never erased.

SAME-TICK DISCIPLINE (revision -- v1 left the order unstated, and
correlated surprises are the common case: a predator arrives and all six
tracked birds flee at once): monitor firings arriving in one tick are
processed serially, CONTEXT MONITOR FIRST -- one context switch can turn
all the member-level failing terms positive at once, the escape-locus
principle applied across levels -- then identity chains in decreasing
wealth. Each re-arbitration runs against the CURRENT structure set,
including whatever the previous item in the queue just built or switched
(index postings are same-turn visible, 3.4): after the context switches to
predator-arrival, a bird chain's record re-scores with flee expected and
RETAINS; after one chain bifurcates, the next chain's retrieval finds the
just-materialized concept and REASSIGNS instead of duplicating -- the
second-cat pattern compressed into one tick. Residual: the context-vs-
identity race remains knife-edge in pathological cases (gap 3 note); the
rule guarantees only that whichever fires is adjudicated coherently, never
k duplicate spawns.

TERMINAL-WEALTH COMMIT GATING (revision; extends the retain backstop from
fired chains to all chains -- the cure for the cross-encounter absorption
spiral): at episode commit, a chain whose monitor wealth ended POSITIVE
(W_end > 0: the record as a whole testified against the held generality
even after paying the log Z_mix mixture normalizer -- a high bar, so this
is rare for correct commitments) commits its VALUE sculpts instance-only
on exactly the channels where the shadow out-predicted the frozen null
(the journal already stores each event's shadow-vs-null sign, E7; zero
extra computation); presence/absence counts commit normally (visibility
statistics must keep sculpting). Chains with W_end <= 0 -- the
overwhelmingly common case -- commit everything normally. Without this,
every sub-boundary misfit encounter (each mule filed under horse) inflates
the incumbent's beta by ~(x-mu)^2/2 per shifted channel, monotonically
widening its predictives and SHRINKING future monitor increments: the D4
absorption defect re-created across encounters. The rollup (6.5) uses
W_end computed on the monitor's record BEFORE this gating (no
circularity: gating affects commits, not the monitor's evidence).

RETRO-REASSIGNMENT SCOPE: journal entries per (chain, structure) include
edge count deltas with observed values, NG tuples, absent-edge increments,
transform and context-slot counts, ledger increments, created-structure
tags. Eligibility = journal survives instance retention; an encounter that
outlasts retention gets exact rollback of the retained suffix only, with
the truncated prefix left as bounded, decaying incumbent pollution (honest
partial rollback). Created structures with no other contributors are
deleted; shared ones are downdated only by this chain's contributions.

### 6.4 The second-cat no-churn argument (condensed, verified numbers)

Phase 1 (first cat): initial match S(dog) = +10.65 vs novelty 0 -> bold
commit to dog (correct: one odd feature must not split). Frozen-null
monitor: flee/hiss/claw are DISTINCT transform types, so all three
increments survive per-encounter deduplication: +1.77, +3.15, +2.14 ->
W = +7.06 crosses 6.91 at the third surprise (live-edited dog would have
stalled at +2.21 -- the absorption defect reproduced and cured in the same
run). Re-arbitration: S(shadow) = +6.07 > S(dog) = +2.05 -> BIFURCATE; cat
materialized from the record; dog byte-identical to pre-encounter.
Phase 2 (second cat): initial match still favors dog (+11.37 vs +10.94 --
honest Bayes under a 50:1 base rate against ~3 nats of visual evidence);
commit to dog; the monitor lazily materializes cat (whisker posting);
W crosses the valence-lowered boundary on the SECOND behavioral event;
re-arbitration: S(cat) = +15.28 >> S(dog) = +7.82 >> S(shadow) = +1.93 ->
REASSIGN to cat. No cat_2 is ever created; cat's ledger mass and edges
grow. Phase 3 (third cat): S(cat) = +14.47 > S(dog) = +10.77 -- cat wins
ON SIGHT. The churn loop (dog wins -> flip -> duplicate -> mass frozen) is
replaced by dog wins -> flip -> reassign -> mass grows -> cat wins
directly. KNIFE-EDGE NOTE (honesty, per audit): the 7.06-vs-6.91 crossing
is a 0.15-nat margin of the exemplar constants, as is 10.4's landmark
count; the robust claims are "fires after finitely many distinct
surprises" and the ordering of outcomes, not the specific event index.

### 6.5 Cross-encounter accumulation: the encounter rollup
### [AUTHOR-RULING-REQUIRED]

The per-chain monitor is bounded by what one encounter can show, and
chains restart at W = 0; v1 therefore had NO channel by which sub-boundary
evidence accumulated across encounters -- its 8.5 claim that split
evidence "grows linearly in encounters" was only true once a rival was
already materialized. Concretely: mules among horses at ~3 achievable nats
per sighting against a 6.91 boundary would NEVER fire, every mule
encounter would keep sculpting horse, and the block was permanent, not a
delay. One scalar per concept closes the hole.

Each completed chain's terminal wealth is rolled into a concept-level
e-process. e^{W_end} is a valid e-value against "the committed model was
adequate for this entity" (optional stopping applied to the nonnegative
wealth supermartingale at the chain-end stopping time), and the concept
accumulates

  W_C += log[ (1 - p_new) + p_new * e^{W_end} ]

with p_new the commit-time novelty prior (predictable; the hedge weight is
the REUSED novelty rate -- no new constant, and the interpretation is
exact: each encounter is weighed by the prior probability that an attended
token is of an unmodeled kind). Validity: E_null[(1-p) + p*e^{W_end}] <= 1
per factor, so the product is an e-process over encounters whose composite
null is "each encounter's committed C0 was adequate"; Ville gives the same
boundary log(1/alpha_s0), spent per firing (6.2 accounting).

Properties. Leakage per adequate encounter is bounded: the factor is >=
log(1-p_new) ~= -p_new nats (an ordinary encounter with deeply negative
W_end costs the rollup almost nothing). A sub-kind encounter with terminal
wealth W contributes ~ log(1 + p_new*(e^W - 1)). FIXATION CONDITION (a
conservative (sufficient) first-order condition in p_new, notably
INDEPENDENT of p_new; the exact first-order condition is
share * e^{W_end} > 1): the rollup drifts upward if

  share * (e^{W_end} - 1) > 1

where share is the sub-kind's fraction of the concept's encounters. Mules
at 1-in-5 with W_end = 3: 0.2 * 19.1 = 3.8 > 1 -> positive drift
(+0.049/encounter at p_new = 0.02), boundary crossed after ~143 encounters
(~29 mule sightings). At 1-in-50 the same evidence is blocked (0.38 < 1)
until per-encounter evidence reaches ln(51) ~= 3.9 nats. The permanently
blocked region thus shrinks from "everything below the per-encounter
boundary" (v1) to "rare AND weakly separated", with the tradeoff explicit
and the residual declared (gap 14).

FIRING CONSEQUENCE: there is no single entity record to re-arbitrate, so
the reopening is a RETROSPECTIVE SPLIT TEST -- the merge machinery of 8.3
run in reverse on the concept's retained instances. Partition seed:
instances of positive-terminal-wealth encounters vs the rest. Lambda from
the same closed-form conjugate marginals over the SAME event space
(features, relations, transform outcomes); SPLIT iff Lambda > theta_m +
eta (the symmetric boundary of 8.3's dead zone). A split materializes the
new concept from its seed instances' records (record replay, as in
bifurcation) with the standard journal/ledger cleanup and the certificate
of 5.3; either verdict resets W_C to 0 and spends alpha. Declared caveat:
Lambda is exact GIVEN the partition; the wealth-suggested seed is a
heuristic, not an exhaustive partition search.

--------------------------------------------------------------------------
## 7. Prediction
--------------------------------------------------------------------------

### 7.1 Transform selection: bold argmax

For each matched (concept C, context K) instance: retrieve transforms on
the (C, K) PresenceEdges; group by TransformType (types are disjoint
channels -- color, location, distance -- and non-exclusive types all
fire); within a type select T* = argmax over smoothed criteriality
a/(a+b) (counts include the innate endowment), ties broken by larger
evidence (a+b), then recency (a declared convention, now listed in the
ledger's conventions -- v1 omitted it there). Assert T* -- no averaging
over rivals. The predicted next state applies T*'s deltas as point values
(Student-t predictive means), with the predictive scale carried along
solely to price the error at resolution.

### 7.2 The fallback ladder

Take the FIRST structurally non-empty rung; the trigger is graph
emptiness, never a numeric threshold. "Empty conditional = marginal" is
exact under the hierarchical reading with zero idiosyncratic mass at the
(C, K) conditional and is otherwise a declared modeling choice -- v1
called it "an identity, not a heuristic", which overstates; softened here.

  L1. Transforms keyed to exactly (C, K), most-refined context first
      (refined contexts were evidence-certified splits).
  L2. CONTEXT-MARGINALIZATION: C's transforms across other contexts K',
      weighted by the SAME context-match likelihood used in Section 4
      (how well K' matches the current scene; weights normalized over the
      consulted contexts) -- no new similarity machinery. THE RUNG ENDS IN
      AN ARGMAX (stated in v2; v1 was silent): the single transform with
      the highest context-weighted smoothed criteriality is asserted as
      point deltas -- no mixed prediction, per the no-mixing principle of
      Section 0.
  L3. C's concept-marginal transform pool (aggregate Beta counts across
      all contexts) -- the concept-centric refactor the tex describes.
  L4. Inherited transforms from C's parents (tex inheritance: "all dogs
      are generally nice"); child overrides win automatically because
      L1-L3 fire first. [Placement of inheritance between L3 and L5 is a
      composition choice; the tex mandates inheritance but not its rung.]
  L5. Type-level prior: the sculpted world-marginal delta statistics per
      transform type (empirically dominated by "no change").
  L6. THE PERSISTENCE TRANSFORM: the identity transform as the terminal
      zero-knowledge symbol -- prediction is TOTAL (every matched instance
      always yields a prediction), and the ladder normalizes exactly
      (verified in the donor design, conditional on its donor ladder
      construction). Persistence is structural, not part of any base
      measure. [AUTHOR-RULING-REQUIRED as a named primitive.]

Weak rungs are automatically cheap: wide predictives price their errors
gently, so acting on fallbacks costs little when they fail.

### 7.3 Outcome resolution: one computation, two ledgers

At the next observation of the tracked instance, each predicted channel's
observed delta is evaluated ONCE and fed to:
(a) SCULPTING (journaled): a += 1 and the tex NG update (with the beta
    floor, 8.1) on the used transform when the outcome confirms; b += 1
    debit when it fails; escape-locus acquisition of the observed
    transform when no transform covered the delta type (Section 5.1);
(b) MONITORS: the same likelihood becomes the behavioral increment of the
    chain's identity monitor (6.1, per-encounter deduplicated), the
    context monitor (4.2), and any plan monitor (7.4), with co-change
    correlation weights applied. VALIDITY CAVEAT, stated in one place
    (revision -- v1 scattered it): weighting inside e-process increments
    provably preserves E_null[e^inc] <= 1 only when ONE uniform weight
    multiplies the whole log-ratio (Jensen); heterogeneous per-channel
    weights on correlated channels make the inequality unproven, which is
    a concrete face of gaps 3/4's "approximate alphas". The weights only
    shrink magnitudes (0 < w <= 1), but shrinkage of a mixture's exponent
    is not automatically conservative; treat the monitor alphas as
    approximate upper bounds accordingly.

Successful prediction reinforces exactly the edges used (tex requirement);
failure creates the new temporal association AND moves monitors (tex
requirement, with teeth).

### 7.4 Habit and goal (D7 cure)

HABIT is transition structure: source Context ~> Action ~> destination
Context edges with sculpted counts; the baseline next-context predictive
P_habit(K'|K, action) is a single smoothed successor distribution with
escape mass. With no active goal, this is the whole story (Case D: the
machinery below costs nothing and changes nothing).

INTENTION is not a new primitive: it is an ANTICIPATED EPISODIC BRANCH.
When negative valence (errand pressure) triggers Option Generation,
valence-indexed recall finds a terminal Context predicting relief, and
Simulation plays through temporal links to it, MATERIALIZING what it
visits: anticipated Context instances A_0..A_m on the instance layer,
marked anticipated, with borrowed copy-on-write journaled statistics; a
frontier index j* marks the first unrealized waypoint. The intention stays
active while the sustaining valence signal is un-relieved, and is
introspectable ("recent memory") per the tex.

(1) BIAS WHEN ATTENDED. Introspection is one more modality in the
cross-modal WTA; its saliency inputs are |v| and monitor surprisal;
inhibition of return applies (so the intention cannot dominate every tick
-- which is exactly when mistakes happen). When the internal channel wins
a cycle it emits a token g = (INTENTION, frontier waypoint id) into the
snapshot's evidence. Effects: (a) contexts with a sculpted intention edge
gain log(crit/q_INT) in context matching; goal-ignorant contexts pay
nothing (extras cancel). (b) Next-context prediction becomes the mixture

  P(K_next | K, g attended) = rho_ft * 1[K_next = frontier]
                            + (1 - rho_ft) * P_habit(K_next | K)

where rho_ft = the FOLLOW-THROUGH statistic, a smoothed Beta on the
INTENTION background node (how often attended frontiers were realized) --
sculpted, not chosen. Action selection takes the action on the winning
predicted transition. Unattended: the mixture is unlicensed, pure habit
wins -- the mistake, as phenomenology demands.

(2) ACCUMULATION WHEN HABIT WINS. Nothing accumulates against the
work-route interpretation, and nothing needs to: perception is correct.
The monitor attaches to the INTENTION'S OWN predictions. Anticipated
instances are open predictions, resolved by the global resolution pass
regardless of attention. A per-intention alignment argmax runs the same
pattern as everything else: hypotheses ON(k) ("current context realizes
branch position k", scored by ordinary member LLRs with bounded occlusion),
LAG ("an unanticipated context intervened", paying the borrowed chain-
transition occlusion term), and OFF(tau) ("on-plan until tau, derailed at
tau; ticks after tau at background = 0") -- the fully generative novelty
hypothesis for plan progress, priced by the sculpted DERAIL HAZARD h_d
(second Beta on the INTENTION background node). ACCOUNTING (corrected in
v2): OFF(tau) pays log(h_d) once at tau; ON pays the survival factor
log(1 - h_d) for EVERY ELAPSED TICK it claims the plan is still alive --
survival is about not-derailing, which ON asserts for each tick that
passes, whether or not a waypoint was realized that tick. (v1 charged
survival only on "realized" steps; under that accounting the worked
recovery example fires one landmark LATER than v1 claimed -- the numbers
in 10.4 are now consistent with the equations.) Because ON and OFF share
the pre-divergence prefix, the confirmed prefix cancels (CUSUM/changepoint
structure) and detection latency depends only on post-divergence evidence
-- curing the audited "self-consistent winner, no surprise" trap.
Detection fires at the first t where max_tau OFF(tau) > ON(t); the
per-tick ON deficit (alignment deficit + survival) is bounded away from 0
whenever the borrowed waypoints have any criteriality, so detection is
guaranteed in finitely many ticks (worked numbers in 10.4; never
diverges).

(3) DETECTION CONSEQUENCES. OFF winning is an escape event at the
intention locus: monitor surprisal feeds internal saliency -> the
intention wins the next WTA -> Option Generation re-runs from the CURRENT
(correctly matched) context toward the still-active terminal -> new branch
replaces the frontier. The abandoned branch's borrowed journaled sculpts
ROLL BACK (failing to follow your plan must not sculpt down world-model
edges -- the store did not stop existing); only type-level intention
statistics update (h_d derail count; rho_ft debit only if the frontier was
attended and still not followed). The detection frustration is a valence
event tagging the recent timeline, licensing one-shot acquisition of a
vigilance context (K_divergence + INTENTION token) that primes the
internal channel at the divergence point on later episodes -- divergence-
point vigilance is LEARNED as ordinary structure.

--------------------------------------------------------------------------
## 8. Sculpting, forgetting, merge
--------------------------------------------------------------------------

### 8.1 Update equations (per committed match, applied from the journal)

For each active edge of the matched structure:
- present with value x: a += 1; tex NG update
  mu' = (kappa*mu + x)/(kappa+1); kappa' = kappa+1; alpha' = alpha + 1/2;
  beta' = max( beta + (kappa/(kappa+1)) * (x - mu)^2 / 2,
               alpha' * sigma_f^2 )          <-- BETA FLOOR (v2)
  The floor (deltas: alpha' * 2*sigma_f^2) enforces expected precision
  alpha/beta <= 1/sigma_f^2: no reading sequence can certify precision
  beyond the extractor's noise floor (see 3.1 for what breaks without it).
  The floored update is journaled with the pre-update tuple, so it remains
  exactly invertible. (The first observation is the founding update from
  the declared prior of 5.2 -- the tex update applies verbatim from
  observation 1; no bypass.)
- absent: b += 1 (bounded occlusion sculpt).
- provenance: odds(w_e) *= (crit_e/q_f) * (St_e(x)/P0_f(x)) on presence;
  *= (1-crit_e)/(1-q_f) on absence; ACTIVE iff w_e >= 1/2. Inactive edges
  are not sculpted on absence (they are background) and reactivate on one
  presence-with-matching-value.
- confirmation ledgers: one-shot edges facing their first post-birth
  encounter update (c_f, d_f).
- count ladders: rungs 1..k up, rung k+1 debited (4.3).
- pair wealth (reification input, 8.4): for co-present tracked pairs,
  W_fg += log(P_dep(both)/(crit_f * crit_g)); discordant observations
  decrement. (Per-concept O(co-present pairs) state, decay-pruned; now
  counted in Section 9's memory inventory -- v1 omitted it.)
- attendance ledger: the event updates n~, a~_C, Z per E4 (one event per
  instance per encounter; N1~ moves only on acquisition, second
  attendance, or merge re-accounting -- E4/8.2).

All of the above are journaled during the encounter and committed at
episode close under the final interpretation (E7), subject to the
terminal-wealth commit gating of 6.3.

### 8.2 Forgetting: decay contracts to the acquisition manifold (rule R1)

Decay (lazy, on touch; retention factor rho_ret per event) reduces the
structure TOWARD THE STATE IT WOULD HAVE IF JUST ACQUIRED ONE-SHOT FROM
ITS RETAINED INSTANCES: kappa -> 1 (floor), presence counts -> the
founding state, alpha -> 1 and beta -> alpha * sigma_f^2 (the birth row --
v2 fix: v1 left the NG (alpha, beta) pair undecayed, which contradicted
the manifold claim and made mis-sculpted variance inflation permanent),
mu UNCHANGED, a~_C -> 1 (floor), instance store governed by its own
retention. Consequence (the no-respawn condition, D1(d) cure): a forgotten
concept scores on re-encounter at least as well as the duplicate novelty
would spawn -- same machinery, right mu -- so recall beats respawn by the
one-shot re-encounter margin, INDEPENDENT of the decay RATE: only decay's
TARGET matters. Verified: a fully decayed dog in a 1000-concept ontology
recalls at +11.9 net vs -3.0 for duplicating (+14.9 margin), then restores
confidence by ordinary sculpting -- the tex's "hard to reach but not gone
... quickly increase in confidence", mechanized.

SCALE HONESTY (v2 correction of an unconditional v1 claim): the margin is
independent of the decay rate but NOT of ontology size. Recall beats
respawn iff the one-shot LLR exceeds the concept-vs-novelty prior gap

  bar(C) = log[ p_new * Z / ((1 - p_new) * (a~_C + 1)) ]

which grows like log N: ~3.0 nats at N = 10^3 (p_new = 0.02, floored
concept) but ~9.9 at N = 10^6, where a floored 2-edge structure offering
2 x 4.67 = 9.3 nats loses the argmax and respawns. Three mechanisms bound
the damage: (i) per-context ledgers (E4) localize the prior, so IN-CONTEXT
recall pays the local log Z_X, which stays small; (ii) the near-spawn
merge test (8.3) absorbs the respawn immediately and re-credits the
ledger, so the error costs one transient spawn+merge, never a ratchet;
(iii) each such cycle grants the original an attendance, raising its prior
for the next encounter. The residual is a churn floor: out-of-context
re-encounters of feature-poor floored structures in very large ontologies
route through spawn+merge rather than direct recall (gap 16; PRIMARY 2's
spawn-rate invariant converges to the environment's new-kind rate PLUS
this floor in that regime, and 8.5 says so).

LEDGER ACCOUNTING ON REVISITS (v2 sign fix): when a structure hits the
floor its attendance counter resets (att = 0) FOR PRIOR/TEMPERING PURPOSES
ONLY -- its next attendance re-enters the assignment prior at the fresh
state. It does NOT re-enter the singleton mass: N1~ is keyed to
ACQUISITION recency (incremented at creation, decayed, removed on second
attendance, restored by merge re-accounting; E4). v1 additionally made the
next attendance "first-attendance news" for N1~, which inverts the
estimator's sign: re-recognizing a decayed known kind is evidence AGAINST
missing mass, and under v1's rule a return to a long-unvisited environment
re-recalled hundreds of floored structures as Good-Turing singletons,
spiking p_new with zero world novelty -- raising every match bar and
weakening the merge brake exactly when nothing new was happening.

At the index level, decayed structure is demoted losslessly (3.4). The
plasticity floor's VALUE is derived-by-argument: forgetting reverses
accumulation but cannot un-happen the acquisition event, which carried
exactly one attendance of evidence.

### 8.3 Merge: event-driven absorption with re-accounting (rule R2)

Trigger: a CONFUSION EVENT -- an instance on which two structures BOTH
individually beat the novelty score (whichever wins the argmax). Merge
capacity therefore scales automatically with the churn rate; no idle
scans, no O(N^2) adjacency pass. Immediately after any spawn, the spawn
and the ARGMAX RUNNER-UP on the founding token (the best existing
candidate, by construction the most confusable -- selection rule stated in
v2) run the test once (near-spawn confusion).

Test statistic: Lambda = log ML_split - log ML_pooled, computed by
closed-form conjugate marginal likelihoods over the union of the pair's
retained instance RECORDS. EVIDENCE BASIS, PINNED (v2 -- v1's silence here
was a split-merge cycle waiting to happen): the records span the FULL
event space the monitors score -- feature presences and values, relations,
AND transform outcomes (per-(C,K) outcome counts with their conjugate
Beta/NG marginals). A features-only Lambda would re-absorb behaviorally
split pairs (the flagship cat back into the visually-near-identical dog on
the next confusion event) and cycle against the monitor that split them;
with behavior included, the certificate evidence that justified the split
(realized predictive gain on transforms) is exactly what holds Lambda
above the merge boundary for behaviorally distinct pairs. COMPOSITION
DECISION: the marginal likelihoods use the BIRTH TABLE's priors (presence
from the innate Beta(1,1); values from the declared value prior of 5.2
with the noise floor), not the donor design's mid-range NG convention --
this removes the audited base-measure inconsistency between the merge test
and matching.

Decision, with hysteresis and symmetry to the split boundary:

  MERGE iff Lambda < theta_m - eta,
  theta_m = log(1/p_new) - log(1 + |v|/v0),
  eta = the running mean absolute per-encounter increment of Lambda
        (self-measured hysteresis width).

(The retrospective split test of 6.5 uses the symmetric boundary: SPLIT
iff Lambda > theta_m + eta. The band between is the dead zone.)

Interpretation: maintaining two structures cost one novelty purchase
(log(1/p_new)); merge unless the split's realized likelihood advantage
exceeds that structural cost by more than one typical fluctuation. High
valence lowers theta_m (inhibits merging high-stakes structure) exactly as
it lowers the split boundary (hastens splits) -- symmetric, no knife-edge
band. REVERSALS PAY WITH FRESH EVIDENCE: a merge of a pair created by a
split (or vice versa) may be decided only on evidence accrued after the
earlier action, so would-be cycles consume new encounters whose expected
drift has a fixed sign and terminate almost surely. The rule is enforced
through each structure's ACTION-PROVENANCE TAG (created-by spawn/split/
merge, counterpart id, time -- E8), which survives aliasing and transitive
merges; v1 consumed this bookkeeping without inventorying it.

REPEATED CONFUSION, PRICED (v2 -- persistently confusable distinct pairs
like cat/dog fire a confusion event on EVERY encounter, forever): Lambda
is cached per pair and updated incrementally from new instances only
(O(new instances x features) per event, never O(all pair instances)); a
full re-decision runs only when evidence accrued since the last verdict
could flip it (|Lambda - boundary| < the fresh-evidence magnitude, on the
same self-measured eta scale). Steady-state cost per confusion event is
the incremental update, not the full test.

LEDGER COUPLING, STATED (v2): theta_m falls exactly when p_new rises, so
during a genuine novelty burst merges are hardest exactly when duplicate
spawns are most likely -- the coupling is procyclical IN the burst. It is
also self-terminating: confusion events recur on every co-beating
encounter, and p_new decays back to the world rate after the burst, so
burst-era survivors are re-tested under the restored theta_m and absorbed
then. The false-burst amplifier (v1's revisit spike) is separately removed
by the N1~ sign fix (8.2). The coupled burst regime remains
quantitatively unanalyzed (gap 1).

Mechanics: survivor = larger-mass member; Beta counts add per shared edge;
NG rebuilt by replaying the tex update (with floor) over pooled instances;
instance stores union; the absorbed node becomes an ALIAS to the survivor
(preserving the tex's "edges are not removed" and episodic references;
merging as an operation still needs a ruling). CRITICAL RE-ACCOUNTING: the
merge decrements the ledger's effective structure count and recomputes
singleton status -- the spawn is reclassified as non-novel, which is what
converts the novelty-rate loop from a ratchet into negative feedback
(p_new tracks the world's novelty rate, not the system's churn; verified:
17-spawn/0-match baseline churn becomes 4 spawns, 2 merges, 13 straight
matches, final concept count = true kind count = 2, p_new -> 3/119).

Duplicates that never again beat novelty generate no confusion events and
are STARVED instead: they decay to the floor, never win, cost only memory
(merge is the active absorber, starvation the passive backstop; neither is
load-bearing alone).

### 8.4 Reification as structural decorrelation (tier 2 of D6)

On committed matches, concepts accumulate pair wealth W_fg (8.1). AT
EPISODE COMMIT (v2: consolidation is EVENT-DRIVEN -- v1's "at
consolidation time" named no schedule, leaving the index's Theta(N)
transient unbounded by anything stated): for each concept whose journaled
pair-wealth increments crossed the threshold this episode (an O(1) check
per touched pair as the journal commits), take the connected component of
positive-wealth pairs, compute the maximum spanning tree T, and fire the
hoist when

  S(H_part) = sum over (f,g) in T of W_fg - log(1/p_new) > 0

(the structural cost is the SAME novelty log-odds that gates concept
acquisition -- no new constant; composition note: the donor's partition-
prior expression is replaced by the ledger's p_new). Firing acquires a
part-concept P holding the bundle's edges (moved from C, journaled,
invertible), C keeps a single ValueEdge C -> P, a background node B_P
starts sculpting (the vocabulary-growth event of E2), and the bundle's
intra-pair rows retire to P one level down. The bundle thereafter
contributes ONE term to C's score: double counting for that bundle is
eliminated structurally, and residual within-P correlation is P's own
problem one level down -- emergent stratification IS progressive
decorrelation. Timing: wealth grows at roughly (k-1) * pairwise-MI nats
per match, so strongly dependent bundles hoist after ~3-5 matches; with
the event-driven check, abstraction latency = wealth accumulation + at
most one episode -- the bound 3.5 and 9 cite. The transient over-credit
before hoisting is largest exactly where it is shortest-lived (verified).
This is the tex's reification section given its missing derivation, and
the SAME wealth criterion is the index's hoisting trigger (3.5): the two
halves of the abstraction obligation now share one statistic.

### 8.5 The five stability rules, and the honest status of convergence

Design constraints (violating any one re-opens a known churn engine):

  R1. Forgetting contracts to the acquisition manifold (8.2, now including
      alpha/beta) -- closes the decay/respawn loops (with the large-N
      caveat of 8.2 stated).
  R2. Tempered, floored priors (3.1) and event-driven merge with novelty
      re-accounting (8.3) -- close rich-get-richer absorption and the
      novelty ratchet.
  R3. Deduplicated, decayed novelty ledger keyed to acquisition recency
      (E4, 8.2) -- bounds the worst-case novelty prior, makes it track the
      recent world rate, and makes it revisit-proof.
  R4. Per-encounter evidence accounting (one sample per tracked instance
      per encounter, everywhere: sculpts, ledgers, AND monitor events
      including behavior, 6.1) -- closes dwell-time inflation. Conditional
      on an encounter boundary existing (open item).
  R5. Splits fire only through monitors (per-chain within an encounter;
      the concept rollup across encounters, 6.5); no lagged closed-loop
      controllers anywhere -- every adaptive quantity is a first-order
      estimator of an observable rate.

The supporting argument (growth-rate asymmetry), restated for v2's
machinery: for genuinely distinct pairs whose separation exceeds the
per-encounter boundary, one encounter suffices (chain monitor). For
SUB-boundary distinct pairs, the rollup accumulates log(1 + p_new*(e^W -
1)) per sub-kind encounter against a bounded ~p_new leakage, so evidence
grows linearly in sub-kind encounters whenever share * (e^W - 1) > 1 --
the cross-encounter channel v1 claimed but did not have -- and a constant
threshold delays but does not block those splits. For true duplicates, the
split advantage shrinks LOGARITHMICALLY (overfit cost), so merges fixate;
matching between an owner and a duplicate is a positive-drift
submartingale, so the duplicate wins finitely often (Borel-Cantelli).
HONEST STATUS: these are per-pair drift arguments under stationary
encounter statistics and R4 exchangeability. NOT proven: the fully coupled
system (assignment depends on the evolving structure set; merges/splits
change the pair population; the ledger-merge burst coupling of 8.3),
nonstationary environments, and context-level churn (no context merge
exists; Section 13). PRIMARY 2 gains a mechanism claim and a measurable
invariant -- report (a) precision-weighted error EMA falling and
plateauing, (b) churn intensity (spawns + merges + bifurcations per
encounter) converging to the environment's true new-kind rate, (c) the
redundant-spawn rate (spawns merged within horizon H) falling to 0 in
moderate ontologies and to the declared large-N churn floor of 8.2
otherwise -- but not a theorem.

--------------------------------------------------------------------------
## 9. Complexity and memory, honest worst cases
--------------------------------------------------------------------------

Symbols (all defined here; v1 left several dangling): m = tokens per
snapshot (attention-bounded ~4-8); d = active edges per concept; K =
candidates verified per token; n = relation observations linearized per
candidate (anchored-token terms); E_t = postings per type; k =
interpretations per token in the scene layer; kbar = average k over the
snapshot's tokens; S = repair sweeps (capped at m); N = concepts; V =
vocabulary (E2).

PER TICK:

- Weight pass: O(|G| * stored-pair degree) per token, shared across all
  candidates.
- Retrieval: O(sum over observed types of (log E_t + R_t)) stabs plus
  O(K * (d + n)) verification. EXPECTED R_t = sum over edges of the base-
  measure mass of their positive intervals; under the realized
  stratification conditions (3.5), O(m (log E + f log_f N)). WORST CASE
  Theta(N) -- flat ontologies, and transiently during the abstraction-
  latency window (= pair-wealth accumulation + one episode, 8.4) after a
  new shared-feature cluster appears. The Omega(N) argument for any exact
  algorithm is an informal adversary sketch, not a formal lower bound.
- Scene layer: augmentation O(m*k + k log k) per arrival; snapshot close
  Hungarian O(m^3) + sweeps O(S * m^2 * kbar), S capped at m; constant in
  N.
- CONTEXT ARGMAX at snapshot close (v2 -- unpriced in v1): candidate
  generation from the concept->context inverted index over the snapshot's
  members, O(sum over members of context-degree); scoring O(|members| x
  |candidate contexts|) count-ladder and relation terms. Heavy only under
  ubiquitous members (degenerate case (b)).
- BACKGROUND MAINTENANCE (v2 -- v1's text, read literally, was an O(V)
  loop per token and O(N) per snapshot): O(present types) per token and
  O(members) per snapshot; absent-side counts are never looped -- lazy
  differencing against global counters (E1).
- Monitors: O(materialized components) per event; active monitors =
  O(working set) (attended chains, applied transforms, current context,
  active intentions); dormant monitors are one float each, reclaimed when
  the chain's journal expires from instance retention (population =
  O(chains within the retention horizon) -- v1 left the population
  unbounded on paper).
- Ledger: O(1) per event (lazy decay); Z incremental. Rollup: O(1) per
  chain end.
- Sculpting + cache refresh: O(d log E) per committed match (includes the
  transactional reachability re-check of 3.4).
- Merge test: O(new instances x features) incremental per confusion event
  (8.3); full test only at first confusion, near-spawn, boundary
  proximity, or a rollup firing (retrospective split test = one merge
  test).
- CONSOLIDATION at episode commit (v2): O(touched pairs) threshold checks
  + O(component size) MST per fired hoist; off the match path.
- Plan monitor: O(active intentions * remaining branch length); zero when
  no intention is active.

MEMORY: graph edges (one-shot creation, decay-pruned) + per-edge index
cache (~interval + sup-gain + epoch: a few words) + per-concept scalars
(B_C, A_C^+, ledger entries, rollup wealth W_C) + per-concept pair-wealth
accumulators W_fg (sparse over co-present pairs, decay-pruned; v1 omitted
this line) + per-structure action-provenance tags (O(1) each) + B_f/B_fg
background state: O(V + V^2) sparse, where V = primitive extractor types
plus reified part-concepts -- V grows at the reification rate (each new
type pays the novelty cost), never with concept count, and hoists retire
intra-bundle pair rows (E2); at primitive V ~ 10^3 a dense table is ~8 MB
+ context-level co-member pair records, bounded by attention x retention
(<= m(m-1)/2 ~ 28 new pairs per snapshot, decay-pruned -- NOT O(N^2))
+ journal (bounded by instance retention) + monitors (floats) + count
ladders (O(max observed multiplicity) per (C,K)). Reference points from
the donor verification, labeled honestly (v2): 10^6 concepts x 300 edges
flat = ~19 GB of INDEX-CACHE OVERHEAD ONLY; stratified (~20 residual edges
per leaf) = ~1.6 GB, ASSUMING the stratification shape the abstraction
mechanism must actually deliver (gap 9); the edges' own conjugate state
(7-8 scalars each, comparable order) and the instance/episodic store are
additional and not quantified here. Parallelism: per-candidate scoring and
per-edge sculpting are local; serial depth per observation is O(1) given
parallel candidates -- consistent with the tex's commodity-hardware
commitment.

DEGENERATE CASES STATED PLAINLY: (a) flat near-duplicate populations force
Theta(N) retrieval until hoisting fires; (b) ubiquitous members (wall,
floor) make context candidate generation heavy without concept->context
stratification; (c) a large decayed-but-not-merged population stabs
cheaply but inflates R until absorbed; (d) adversarial scenes can hit the
sweep cap and retain order-dependence in exactly the hard cases.

--------------------------------------------------------------------------
## 10. Sufficiency-test walkthroughs
--------------------------------------------------------------------------

### 10.1 A cat is not a dog (bifurcation; second cat; no churn)

Covered in full in Section 6.4. The mechanism matches the tex's diagnosis
exactly: the split is driven by DIFFERENT PREDICTIONS (transform factors
dominate the monitor's wealth); one odd feature never splits; a SUSTAINED
single novelty never splits either (per-encounter behavior deduplication,
6.1: the rolling dog is one increment, not five); the new concept carries
a certificate of realized predictive gain; the second cat is REASSIGNED
(not re-spawned) at flip time and wins on sight by the third encounter.
Dog is byte-identical to its pre-encounter state after the bifurcation
(journal masking + rollback). Recurring cat/dog confusion events run the
INCREMENTAL merge check (8.3) and keep the split: Lambda includes the
behavioral record, which is exactly where the pair differs.

### 10.2 There's a bear in my kitchen (bottom-up under incongruent context)

Kitchen context matched from the episodic prior as usual. Saliency binds
the bear token. Fast path proposes kitchen members; none scores well (the
priming factor is BOUNDED -- a floored prior term -- while the bear's
features accumulate linear likelihood). The slow path has run regardless
-- it always does (3.3) -- and high-gain postings (fur mass, size, muzzle)
retrieve Bear, which wins the argmax by tens of nats over both the
kitchen's candidates and novelty. The kitchen context SURVIVES: it has no
edge for Bear, so the bear's terms cancel at background (open-world --
contexts fail to predict, they do not forbid), while stoves and counters
keep paying membership evidence; the missing-member occlusion terms are
bounded. One-shot: a kitchen->bear membership rung is journaled
(provenance-weighted, so if bears stop appearing it deactivates rather
than poisoning future kitchen matches). Prediction: (Bear, kitchen) is
L1-empty -> the ladder falls to context-marginalized then concept-marginal
bear transforms: the agent predicts bear-like behavior in the kitchen --
the correct output, produced by the fallback.

### 10.3 A handful of marbles (multiset context; lossy instance recall)

Three marble tokens bind at three loci. Concept copies are unlimited
(concepts are types), so all three match Marble with positive profit --
no false mutual exclusion, no spurious novelty; the count ladder scores
multiplicity as POSITIVE evidence (+3.06 nats for three-of-three;
Section 4.3), and two-of-three still matches (+0.57). Track capacity 1
keeps the three instances distinct across ticks. Pairwise relations among
the marbles are pooled (exchangeable), so if two marbles are swapped in
tracking, concept- and context-level statistics are provably untouched;
what degrades is only WHICH marble went where -- the episodic instance
record -- and the margin theorem bounds committed transform corruption to
mild over-confirmation. Recall replays context + concept generalities:
colors, relative sizes, rough positions (sculpted, criterial) survive;
surface patterns were either never bound by saliency or live on instance
edges whose kappa decayed to the floor. This IS the tex's marbles test:
some features retained, others eliminated, relational structure intact.

### 10.4 Driving to work by mistake -- AND the recovery

MISTAKE: at the divergence context, the work-route transition carries
+5.12 nats of habit advantage (counts 500 vs 2, +1-smoothed per the
innate Beta(1,1) convention used throughout: log(501/3) = 5.12). If the
errand intention is
NOT attended at that tick (inhibition of return; attention on traffic),
the transition mixture is unlicensed and bold habit wins: the agent sails
past the turn. This is designed behavior, not failure.

AVERTED (when attended): the introspective channel wins a WTA cycle, emits
the INTENTION token; the mixture with sculpted follow-through rho_ft =
0.885 gives the errand turn +2.04 nats over habit -> turn taken, no
stored habit edge changed. A previously acquired vigilance context (one
prior mistake) adds +3.51 nats of context evidence.

RECOVERY (when missed): nothing accumulates against the work-route
percept -- it is CORRECT. The plan monitor accumulates on the intention's
own ledger with the corrected accounting of 7.4: each post-divergence
tick, ON pays the alignment deficit (-1.39 in the worked numbers) PLUS the
survival factor log(1 - h_d) = -0.063 for claiming the plan still alive,
i.e. -1.45/tick, against OFF's one-time derail cost log(h_d) = -2.80; the
shared pre-divergence prefix cancels (changepoint structure). Detection
fires at the SECOND post-divergence landmark: 2 x (-1.45) = -2.91 < -2.80.
(v1 charged survival only on realized steps, under which 2 x (-1.39) =
-2.78 > -2.80 and the claim of second-landmark firing did not follow from
its own equations; the 0.11-nat margin is in any case a knife-edge of the
exemplar constants -- the robust claim is finite detection with latency
~= ceil(log h_d / per-tick ON deficit).) Consequences: surprisal wins the
WTA for the intention; Option Generation replans from the current,
correctly-matched context to the still-active valence terminal (u-turn);
the abandoned branch's borrowed sculpts roll back (world model untouched
-- the store still exists); h_d takes a derail count; the frustration
valence tags the recent timeline and licenses one-shot acquisition of the
divergence-point vigilance context that supplies the +3.51-nat term next
weekend. Habit AND recovery from one posterior arithmetic, with zero new
primitives.

### 10.5 The drapes are different in his memory (lossy recall note)

Same mechanism as 10.3's recall half: episodic contexts store members and
relations criterially, with instance-level value detail on edges whose
evidence decays toward the acquisition manifold. Recalling the therapist's
office replays the context's criterial structure (desk, window, drapes AS
drapes-concept) and fills values from the CONCEPT generalities where
instance precision has decayed -- so the drapes render with the concept's
sculpted pattern statistics, not the original percept's. Episodic memory
encodes rough concepts rather than precise feature groups because that is
what survives sculpting and decay; the architecture reproduces the Legion
scene as a structural consequence, not a story.

### 10.6 Dog and frisbee (predicting another agent; added in v2 --
### the one prediction-flavored tex test v1 skipped)

Park context matched; two tracked instances: Dog (matched on sight) and
Frisbee (matched at the throw). The frisbee's motion is ordinary transform
structure: (Frisbee, park) carries a sculpted ballistic delta (location
deltas with tight NG state from prior throws); bold argmax asserts its
point trajectory. The dog's chase is RELATION transform structure, already
in the tex's inventory (relations and their changes): prior chases sculpted
a transform on (Dog, park-with-frisbee-aloft) whose delta channel is the
DOG-FRISBEE DISTANCE relation -- distance shrinks per tick (a pursuit is a
sculpted change in a pairwise relation ValueEdge, not a new primitive).
Prediction composes the two asserted point predictions: frisbee follows
its ballistic deltas, dog closes the distance relation at its sculpted
rate; the predicted interception is where the asserted trajectories bring
the relation to its sculpted terminal value (~0). Both predictions carry
priced scales; resolution feeds transform sculpts and the monitors as
usual. An agent that has never seen a chase has L1-L3 empty for the
relation channel: the ladder falls through inheritance (L4: dogs chase
moving things, if sculpted) to persistence (L6) -- predicting the dog
stays put -- and the first observed interception is a bounded surprise
that acquires the chase transform one-shot at the escape locus (5.1's
transform rung). No reward signal, no goal machinery: interception
prediction is transform structure on relations, exactly as the tex's test
demands.

--------------------------------------------------------------------------
## 11. CONSTANTS LEDGER
--------------------------------------------------------------------------

Classification: [D] derived value (forced by the machinery or measured
from hardware/data); [C] derived meaning, conventional value (the role is
derived; the specific number is a declared convention); [F] free operating
characteristic (a genuine choice, stated with its setting story). No
constant anywhere is a similarity threshold.

INNATE ENDOWMENT (measured properties of the agent's extractors):
- sigma_f, per-extractor noise floor [D: measured by calibration]. Enters
  beta0, the BETA FLOOR (8.1), and base-measure smoothing. Undefined for
  learned compound features (open, Section 13).
- R_f, calibrated output range per extractor [D: measured]. Support of the
  value base measure (deltas: 2*R_f).
- Delta_f, quantization step [D: measured; cancels in every ratio]. The
  no-clamp guarantee needs Delta_f <= sigma_f (any sane extractor;
  declared assumption) PLUS the beta floor -- the birth table alone does
  not deliver it (3.1, v2 revision).
- Sensor range clipping in the index [D: physical].

BIRTH / PRIOR CONVENTIONS:
- Beta(1,1) innate uniform prior, used EVERYWHERE a rate is tracked (edge
  presence, backgrounds, confirmation ledgers, ladder rungs, ledger
  smoothing +1/+2, intention counters) [C: maximum entropy over a rate;
  Jeffreys (1/2,1/2) equally defensible; washes out linearly in data].
- NOVELTY VALUE PRIOR (mu0 uniform over R_f, kappa0 = 0, alpha0 = 1/2,
  beta0 = sigma_f^2; deltas: 2*sigma_f^2) [C in the choice, D in the
  consequence: it is the unique NG prior from which one application of the
  verbatim tex update on the founding datum yields the birth row
  (x, 1, 1, sigma_f^2) -- df = 2, one-shot predictive scale^2 =
  2*sigma_f^2 -- making "the acquired structure is the novelty posterior"
  exact algebra]. REPLACES v1's alpha0 = 1 plus first-update bypass, which
  contradicted the posterior claim.
- BETA FLOOR beta >= alpha * sigma_f^2 (deltas: alpha * 2*sigma_f^2),
  enforced after every NG update [D: the extractor noise floor -- no
  reading sequence can certify precision beyond the sensor's; restores
  the peak-density guarantee, 3.1/8.1].
- kappa0 = 0 (kappa counts real observations) [D: forced by the two-role
  split of the background node].
- G0_f = Uniform(R_f), never sculpted [D: adjudicated -- sculpting it
  double-counts existing structure inside the novelty hypothesis].
- Founding presence counts = innate (1,1) + retained-instance tally
  [D: from stored state].
- Provenance birth w_e = pi_f (sculpted confirmation rate; init 1/2 from
  Beta(1,1)) [D: sculpted state].
- Activation boundary w_e >= 1/2 [D: posterior argmax between two explicit
  hypotheses; the tie-break toward active is a declared boldness
  convention].

DECISION-LAYER QUANTITIES:
- p_new = (N1~+1)/(n~+2) [D: smoothed leave-one-out missing mass from the
  ledger; the +1/+2 is the Beta(1,1) convention; N1~ keyed to acquisition
  recency (8.2); ledgers scoped per structure kind (E4)].
- Assignment prior (1-p_new)(a~_C+1)/Z; floor a~ >= 1 [D: the plasticity
  floor equals the freshly-acquired state -- forgetting cannot un-happen
  the acquisition event].
- Per-context hierarchical smoothing with 2 pseudo-events at the global
  rate [C: the Beta(1,1) convention stretched to a hierarchical role].
- Novelty LIKELIHOOD = 0 [D: identity by construction -- a fresh
  structure explains its trigger exactly at background rates, so every
  likelihood term cancels against the background]. The novelty
  interpretation WEIGHT is NOT 0: w(g, nu) = log p_new + log(1 + |v|/v0)
  (the prior and valence terms of 3.1).
- Track capacity 1 [D: an instance occupies one locus]; concept copies
  unlimited [D: concepts are types]; unlimited-pool price 0 [D: LP
  complementary slackness].
- Correlation weight form w_f = 1/(1 + sum rho0+) [D under the
  equicorrelation model -- pointwise-exact there and only there; measured
  conservative 2-7 percent on chains; no general bound, gap 4 -- retagged
  in v2 from bare [D]]; one virtual observation at independence [C: the
  prior IS the independence assumption the naive score already makes];
  positive-part clamp rho0+ [C: never report more evidence than naive].
- Hoist structural cost = log(1/p_new) [D: reused novelty odds; no new
  constant]; consolidation trigger = pair-wealth crossing checked at
  episode commit [D: event-driven; no schedule constant -- v2 replaces
  v1's unstated cadence].
- Merge threshold theta_m = log(1/p_new) - log(1+|v|/v0) [D: the
  structural cost the split had to pay]; split boundary theta_m + eta
  (rollup, 6.5) [D: symmetric]; hysteresis eta = running mean |Lambda|
  increment [D value, C in choosing the mean rather than another
  quantile]; fresh-evidence rule for reversals, enforced via
  action-provenance tags [D: structural].
- Confusion-event trigger (runner-up also beats novelty) [D: reuses the
  existing comparison]; near-spawn test partner = the argmax runner-up on
  the founding token [D: reuses the existing ranking; stated in v2].
- ROLLUP HEDGE WEIGHT = p_new (6.5) [D: the reused novelty prior -- the
  prior probability that an encounter is of an unmodeled kind; no new
  constant]. Derived fixation condition (conservative first-order; the
  exact first-order condition is share * e^{W_end} > 1, see 6.5):
  share * (e^{W_end} - 1) > 1.
- TERMINAL-WEALTH COMMIT-GATING BOUNDARY W_end > 0 (6.3) [D: zero is a
  monitor's starting wealth -- a chain is gated iff its record as a whole
  testified net against the held generality; no free constant].

MONITOR / ERROR-RATE CONSTANTS:
- alpha_s0, zero-valence lifetime false-split rate per tracked chain
  [F: a genuine operating characteristic -- but auditable: the realized
  later-merge rate of bifurcated concepts estimates it empirically; demo
  used 1e-3 (6.91 nats)]. SCOPE (v2): the guarantee is under the frozen
  MODEL null, not under "truly the same kind" -- model misspecification
  is a declared separate channel (6.2, gap 3). The SAME constant serves
  the context monitor (spent per context tenure, 4.2) and the concept
  rollup (spent per firing, 6.5) -- both declared here, neither smuggled.
- v0, valence units per unit miss-cost multiplier; the form log(1+|v|/v0)
  on novelty odds, monitor boundaries, and merge thresholds [F in scale,
  D in form (loss-ratio argument); the clamp of boundaries at 0 is a
  declared convention, and its endpoint is stated: at |v| >=
  v0*(1/alpha_s0 - 1) the monitor guarantee is traded away entirely
  (6.2)]. This pair is the architecture's honest residue of the tex's
  "valence multiplies the novelty threshold".
- Virtual mass 1 for shadow and M0 in challenger mixtures [C: the
  one-additional-candidate convention]. Mixture weights and Z_mix frozen
  at commit [D: predictability requirement of the e-process, 6.1].
- rho_ret, the retention/decay factor [F: framework-level, from the tex's
  Retention section; sets the forgetting timescale, i.e. plasticity
  latency, NOT convergence -- stability constrains only decay's target].
  Derived consequences: n_max = 1/(1-rho_ret); Delta_max =
  log((n_max+1)/2); worst-case novelty penalty >= -log(n_max+2); mature
  absence bound O_e >= log(1 - w_e*(n_max/(n_max+1) - q_f)/(1-q_f))
  (3.1). Decay clock: per attendance event on the global attendance
  clock, shared across n~, N1~, a~ (E4); the instance-retention horizon
  is a separate inherited dependency (below).
- Plasticity floor (kappa -> 1, alpha -> 1, beta -> alpha*sigma_f^2,
  presence -> founding, a~ -> 1, mu retained) [D by argument; see 8.2 --
  v2 adds the NG pair, which v1 left undecayed].

EMERGENT / REPORTED (not set by anyone):
- Sustainable fan-out f = the REALIZED post-hoist branching factor of the
  stratification (3.5). Not a ledger constant and not a mechanism input
  (the hoist trigger is pair wealth vs log(1/p_new)); the complexity bound
  O(m (log E + f log_f N)) is conditional on the realized f, balanced
  strata, and sibling residual overlap <= 1/f -- measured conditions,
  reported alongside the PRIMARY 2 invariants. (v2: v1 used f as if
  declared while defining it nowhere.)

SCULPTED STATISTICS THAT LOOK LIKE CONSTANTS BUT ARE STATE: q_f, q_C,
q_INT, pi_f, base duplication hazards q_j, rho_ft (follow-through), h_d
(derail hazard), background delta statistics, rho0(f,g). None is free.

ENGINEERING CONVENTIONS, PROVABLY DECISION-IRRELEVANT: snapshot-refresh
schedule (bounds admissible at any staleness); root-finding tolerance
(outward rounding only widens); interval-tree parameters; the DEMOTION-
side dormancy hysteresis band (decision-irrelevant only because
re-admission is transactional on any sculpt that flips the reachability
sum -- 3.4; v1 listed the band here while letting it delay re-admission,
which was NOT decision-irrelevant); transform tie-break (larger a+b, then
recency; 7.1); redundant-spawn reporting horizon H.

DECLARED SAFEGUARDS WITH TEETH IN ADVERSARIAL CASES: the snapshot-close
sweep cap (m sweeps) -- termination is derived, the cap only bounds
latency, but in adversarial scenes it truncates repair and reintroduces
order dependence (flagged, 9).

INHERITED STRUCTURAL DEPENDENCIES (not numbers, but load-bearing):
attention bound m ~ 4-8 and saliency order (supplied by the attention
machinery); the encounter/episode boundary definition (OPEN -- R4, the
journal horizon, and the rollup's chain-end stopping time depend on it);
instance-retention horizon (governs journal rollback scope, merge-test
evidence, and dormant-monitor reclamation); cross-modal WTA
commensurability including the introspective channel's units (inherited
unsolved).

--------------------------------------------------------------------------
## 12. AUTHOR RULINGS REQUIRED and TEX FEEDBACK
--------------------------------------------------------------------------

Consolidated; each item names the mechanism and why the tex as written
does not settle it.

STRUCTURAL EXTENSIONS (new state or decision machinery beyond the tex):
1. Background nodes B_f with the two-role split (presence Beta sculpted on
   every extraction; value base measure Uniform(R_f) never sculpted), and
   extractor noise floors sigma_f / ranges R_f as the operational form of
   the "minimal innate endowment". (E1)
2. Background pair counters B_fg and the correlation-weight pass; same
   species for delta types; context-level co-member records (bounded by
   attention x retention, E2); per-concept pair-wealth accumulators W_fg
   (the reification input, 8.1/8.4 -- inventoried explicitly in v2).
   Vocabulary scope: primitives plus reified types, growing at the
   reification rate (E2).
3. Provenance weights w_e + per-type confirmation ledgers, with the
   explicit non-collapse argument for the three reliability tracks (E3):
   crit = visibility given the concept, w_e = generative-at-all, pi_f =
   the hierarchical birth prior for w_e -- folding clutter-bounding into
   skeptical b counts corrupts visibility statistics and acts only at
   birth. Without E3, symmetric occlusion alone leaves fresh-concept-born-
   in-clutter cases only marginally positive.
4. The attendance ledger (decayed, deduplicated Good-Turing novelty prior;
   tempered floored assignment prior), with N1~ keyed to ACQUISITION
   recency and per-kind ledger scoping (E4, 8.2 -- both v2 decisions the
   author should bless).
5. Count ladders for context membership (multiset/marbles) with declared
   open-world normalization above the top rung; pooled exchangeable
   same-concept relation edges. (E5, E6)
6. The journal: instance-first writes, DEFERRED generality commit,
   invertible sculpts, and the OVERLAY VISIBILITY RULE (prediction sees
   all overlays live; monitors mask all uncommitted overlays). With the
   visibility rule the deviation from the tex's "sculpt on every
   successful match" is retraction bookkeeping only -- no within-episode
   generality latency (v2 closes the concurrent-instance hole). Also
   needs: an episode/encounter boundary definition. (E7)
7. Identity-monitor state (wealth, challenger mixture with commit-frozen
   weights and full-mass normalizer, shadow) and the monitor-then-
   re-arbitrate protocol as the operational form of "assumed true until a
   new experience proves otherwise"; per-encounter deduplication of
   monitor evidence INCLUDING behavior; the same-tick serialization
   discipline (context first, wealth order, same-turn visibility). (E8,
   6.1-6.3)
8. Behavior postings (transform-type postings) in the index, beyond the
   tex's feature-indexing language. (E9)
9. MERGE as a structural operation (aliasing absorbed nodes preserves
   "edges are not removed" in the letter; the operation itself is absent
   from the tex), including its valence symmetry, the behavior-inclusive
   evidence basis, and the action-provenance tags that enforce the
   fresh-evidence rule. (8.3)
10. Intention materialization package T1-T8: Simulation materializes
    anticipated instances; Option Generation outputs a valence-terminal
    branch; the introspective saliency channel with |v| and surprisal as
    inputs; prediction-failure surprisal as a saliency input generally;
    the attended-frontier transition mixture and rho_ft; anticipated
    instances as globally resolved open predictions; the plan-progress
    OFF-hazard argmax with per-elapsed-tick survival accounting; the
    abandonment rollback rule; and the recovery half of the driving
    sufficiency test. (7.4)
11. THE JOINT SCENE-ASSIGNMENT LAYER (v2 -- substantial decision machinery
    v1 used but never flagged): successive-shortest-augmenting-path
    insertion at dual prices with re-bidding, Hungarian track binding at
    snapshot close, ICM + 2-swap repair sweeps, track capacity 1, pooled
    opportunity-cost prices. The tex says only "match a single Concept to
    an incoming FeatureGroup"; joint mutual exclusion across tokens and
    within-snapshot rerouting of provisional commitments go well beyond
    that sentence, and the margin theorem (4.3) and marbles walkthrough
    load-bear on them. Needs an explicit ruling.
12. THE ENCOUNTER ROLLUP, RETROSPECTIVE SPLIT TEST, AND TERMINAL-WEALTH
    COMMIT GATING (v2, Section 6.5 / 6.3 / 8.1): one wealth scalar per
    concept accumulating log[(1-p_new) + p_new e^{W_end}] per completed
    chain; firing runs the merge test in reverse on a wealth-suggested
    partition; chains ending with positive wealth commit shadow-favored
    value channels instance-only. This is the cross-encounter split
    channel (sub-boundary kinds) and the absorption-spiral cure; it is
    new mechanism and needs a ruling.

AMENDMENTS TO EXISTING TEX FORMULAS/SEMANTICS:
13. Smoothed criteriality via the innate Beta(1,1) birth state: fixes the
    tex defect that raw a/(a+b) makes a never-absent feature infinitely
    disqualifying on its first absence. Equivalent to posterior-predictive
    (a+1)/(a+b+2) over raw counts; the tex formula survives verbatim once
    counts include the endowment. Beta(1,1)-vs-Jeffreys is the declared
    convention to bless. NOTE (v2): the tex figure fig:edge-anatomy prints
    a likelihood L = crit x Student-t with no background normalization;
    that printed formula is exactly what item 14 replaces -- the figure
    should be listed for amendment explicitly, not by implication.
14. Symmetric absence normalization: expected-but-absent contributes
    log[(1-crit)/(1-q_f)], not raw (1-crit) -- the novelty hypothesis must
    be charged for absences too (D3). Matching-layer change; edge
    semantics untouched.
15. The novelty value prior (kappa0 = 0, alpha0 = 1/2, beta0 = sigma_f^2)
    with the tex NG update applying VERBATIM from observation 1, plus the
    BETA FLOOR beta >= alpha*sigma_f^2 on every update. (v2: replaces
    v1's datum-init-bypass item; the birth state is now literally the
    conjugate posterior, and the floor is what makes the no-clamp
    guarantee true.)
16. Dirichlet/categorical machinery is needed for real (the tex marks it
    TODO): categorical features, successor-context distributions
    (P_habit), and the categorical analogue of the birth table.
17. The persistence/identity transform as the terminal, always-available
    rung of the prediction ladder (a named structural primitive).
18. Fast-path semantics, stated precisely (v2 revision of v1's item): the
    fast path is a candidate generator, NEVER a filter; acquisition
    requires the global slow-path pass; and the tex's "narrows the scope
    of searching" is realized as narrowing of VERIFICATION (fast-path
    scores seed the index's pruning incumbent) -- never narrowing of
    candidacy. The tex's narrowing language should be amended to match,
    or the exact-argmax guarantee must be given up; this document keeps
    the guarantee.
19. Abstraction/reification section: adopt the derived obligations --
    reification fires on measured pair wealth against the novelty cost
    (decorrelation), the SAME wealth statistic (fed by co-stabbing =
    co-activation, the tex's own trigger) drives index hoisting, checks
    run event-driven at episode commit, and the achieved stratification's
    fan-out/balance/overlap are REPORTED conditions of the complexity
    claims (3.5, 8.4, 9, 11).
20. The valence functional form log(1+|v|/v0) (novelty odds up, monitor
    boundaries down, merge thresholds down) with clamping and the stated
    clamp endpoint, as the operational form of "valence multiplies the
    novelty threshold" (6.2, 8.3).

QUESTIONS WHERE THE TEX IS SILENT AND A PHENOMENOLOGICAL RULING IS NEEDED:
21. Singleton recognition out of context: under tempered priors, a
    once-seen concept can lose the on-sight argmax to a popular confusable
    until behavior or priming decides (the second-cat regime); in very
    large ontologies the same applies to feature-poor FLOORED concepts,
    which may transiently respawn-and-merge (8.2). Is weak out-of-context
    recognition of once-seen or long-unseen things acceptable
    phenomenology? (The flip-time machinery and the near-spawn merge make
    both self-correcting.)
22. sigma_f for learned/compound features (T- and L-detectors): error
    propagation from constituents, or empirical residual calibration?
23. Context merge (the desk-rearrangement churn engine): the confusion-
    event/merge machinery extends structurally, but relational instance
    stores and repeated-member assignment need their own design pass --
    and a ruling that context merging is wanted at all.
24. "Many": counts beyond the attention bound have no representation
    (ladder rungs above m never sculpt); is post-subitizing numerosity an
    extractor question or a structural one?

--------------------------------------------------------------------------
## 13. Honest open gaps
--------------------------------------------------------------------------

1. CONVERGENCE IS PARTIAL. Per-pair drift arguments under stationarity and
   R4; the coupled system (assignment <-> structure set <-> ledger,
   including the procyclical ledger-merge coupling during genuine novelty
   bursts, 8.3), nonstationary environments, and a system-level Lyapunov
   function remain unproven. PRIMARY 2 has a mechanism story and a
   measurable invariant, not a theorem.
2. CONTEXT-LEVEL CHURN IS NOT CLOSED. No context merge exists; sculpted
   relation edges make routine rearrangements spawn contexts at the
   rearrangement rate -- PRIMARY 2's falsifier one level up. Needs its own
   design pass (Section 12, item 23). Context ledgers are at least scoped
   (E4), so this churn cannot leak into concept-level p_new.
3. MONITOR VALIDITY BEYOND THE MODEL NULL. Two declared channels: (i)
   BIASED ATTENTION -- saliency selects extreme values; e-processes are
   indifferent to optional stopping but NOT to value-correlated
   measurement selection (audited: a true-instance monitor can false-fire
   under adversarial extremity selection); partial mitigations (same
   attended stream for all hypotheses, per-encounter dedup, same sculpting
   channel) leave the alphas approximate upper bounds with unquantified
   slack. (ii) MODEL MISSPECIFICATION (v2, scoped in 6.2) -- alpha_s0
   bounds firing under the frozen committed model, not under "truly the
   same kind"; young, badly sculpted concepts fire on their own instances
   at rates above alpha_s0, with the retain path as the systemic answer.
   Additionally: heterogeneous per-channel correlation weights inside
   increments make E_null[e^inc] <= 1 unproven (7.3 -- the concrete link
   between this gap and gap 4); alpha spends linearly across restarts; the
   valence-scaled boundary makes alpha data-dependent (guarantee at the
   largest alpha used); and the context-vs-identity race under correlated
   surprises is serialized but its outcome remains knife-edge in
   pathological cases (6.3).
4. CORRELATION CORRECTION HAS NO GENERAL ERROR BOUND. Exact for
   equicorrelated blocks (and so tagged), conservative on chains,
   unquantified for adversarial correlation matrices; value-channel
   correlation is proxied by presence correlation; transform-channel
   decorrelation is specified by analogy, not exercised end-to-end. Cold
   start scores naively until pair counts accumulate (mitigated by the
   ontology being tiny then).
5. SCENE INTERPRETATION IS LOCALLY, NOT GLOBALLY, OPTIMAL. The true
   objective is a QAP; the committed interpretation is augmenting-path-
   optimal for the linearization and an ICM+2-swap fixpoint of the true
   objective; 3-rotations of identical objects can defeat pairwise swaps;
   the sweep cap truncates repair in adversarial scenes; sustained
   ambiguous tracking (shuffled cups) accumulates unanalyzed variance
   deflation within the margin bound.
6. OCCLUSION VS GENUINE ABSENCE remains undistinguished (no visibility
   model); bounded symmetric terms cap the damage, and the confirmation
   ledger conflates the two causes (biasing pi_f low in high-occlusion
   regimes; partially self-correcting via value-channel reactivation).
7. BOUNDARY DEFINITIONS ARE LOAD-BEARING AND OPEN: encounter/episode
   boundaries (R4, journal horizon, dedup rule, rollup stopping times) and
   instance-retention horizons (rollback scope, merge evidence, the
   unified birth-count rule's skepticism, bursty-environment respawn) are
   consumed from machinery that no design has derived.
8. LONG MISASSIGNMENTS OUTLIVING RETENTION get only partial rollback; the
   surviving pollution is bounded and decaying but unquantified for very
   long chains.
9. INDEX RESIDUALS: multi-dimensional values use outer-box bounds
   (admissible, loose); decayed-but-unmergeable populations inflate stab
   counts; the hoisting trigger now has a concrete statistic (pair wealth
   via co-stabbing, 3.5/8.4) but the REALIZED stratification shape
   (fan-out f, balance, sibling overlap <= 1/f) is an assumption of the
   271x/1.6GB figures that the abstraction mechanism must actually
   deliver, and is only reported, never guaranteed.
10. CATEGORICAL FEATURES are still modeled through NG/Student-t; the
    Dirichlet birth table is "obvious" but unvalidated.
11. THE UNIFORM BASE MEASURE'S HONEST COST: if true concept means cluster
    tightly in a sub-range, novelty is mildly overpriced there and
    underpriced at the empty extremes -- accepted to avoid the audited
    mid-range inversion.
12. INTENTION MACHINERY EDGES: coarse/abstract plans (sparse waypoints,
    described-not-traversed routes) lean on a hop-length survival sketch;
    multiple simultaneous intentions can thrash attention; the
    "I derailed" vs "the world changed" boundary case is only implicit;
    early-life agents have flat rho_ft ~ 1/2 (weak goal bias) -- a
    developmental prediction that may or may not be wanted; the general
    action-selection story (homeostasis, scripts) remains thin in both tex
    and synthesis.
13. w_e INTERACTIONS: decay of provenance weights toward pi_f is asserted,
    not derived; the unified birth-count rule's dependence on however many
    instances happen to be retained is inherited.
14. SUB-BOUNDARY KINDS, RESIDUAL (v2 -- narrowed, not closed): the rollup
    (6.5) gives sub-boundary distinct kinds a linear cross-encounter
    channel, but its fixation condition share * (e^{W_end} - 1) > 1 leaves
    a blocked region: kinds that are BOTH rare among their host's
    encounters AND weakly separated per encounter are still absorbed
    indefinitely (mules at 1-in-50 with 3 nats a sighting). The
    terminal-wealth gating at least stops their encounters from widening
    the host (no absorption spiral), so blocked means "not yet split",
    not "progressively harder to split". Near-duplicate flip-flop:
    hysteresis slows but does not eliminate it; expected flips finite,
    not computed.
15. MATURE OCCLUSION STRESS CASE (v2): with the exact O_e, the decay
    ceiling on crit, and co-absence pooling, a mature concept survives a
    first mostly-occluded view (3.1 anchor); but with only 1-2 visible
    features and weak present-side evidence the argmax can still go to
    novelty. The near-spawn merge test (whose behavior-inclusive Lambda
    sees the pooled front/rear instance records) is the backstop; whether
    it reliably merges view-duplicates rather than certifying them as
    splits has not been exercised numerically.
16. LARGE-ONTOLOGY RECALL CHURN FLOOR (v2): out-of-context re-encounters
    of feature-poor floored structures at N >> 10^4 route through
    spawn+merge rather than direct recall (8.2); the residual churn rate
    equals the rate of such re-encounters, bounded per-concept by the
    attendance mechanism but unbounded in aggregate for adversarial
    long-tail environments. Tied to ruling question 21.
17. WORKED-EXAMPLE DEPENDENCE: all anchor figures are now reproducible
    from stated operating points (v2), but several verified win margins
    (recall vs respawn, one-shot re-recognition) hold at specific
    parameters (q_f 0.1-0.5, particular sigma_f, N = 10^3); extreme
    regimes (ubiquitous features with q_f > 2/3, where founding edges are
    born below background criteriality) are correct in sign but not
    numerically exercised; and two detection claims (6.4's third-surprise
    crossing, 10.4's second landmark) sit within ~0.15 nats of their
    boundaries -- knife-edge illustrations, flagged as such where they
    appear.
18. MECHANISM COUNT VS MINIMALITY: ~16 distinct mechanisms (backgrounds,
    pair counters, provenance, confirmation ledger, ladders, pooling,
    journal, monitors+shadow+rollup, index, intentions, merge, reification
    wealth, correlation weights, scene assignment, fallback ladder, birth
    table). The defense is the one-spine framing (every mechanism is the
    same argmax-plus-monitor pattern at a different locus) plus a
    per-mechanism defect ledger (each exists to cure a named, audited
    failure), and E3 now carries an explicit non-collapse argument -- but
    the tex's "minimal number of mechanisms" principle is confronted by
    argument, not satisfied by proof.

END OF SYNTHESIS v2.
