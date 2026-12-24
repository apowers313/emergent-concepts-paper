# Approach-Family Registry (matching/acquisition/prediction design search)

Root-agent working notes. ASCII only. Updated after each round.

## Round 1 (12 explorers, 11 returned; sprt-race failed structured output)

Per-design files: scratchpad/round1/<seed>.json
Fields: approach_summary, matching_algorithm, acquisition_rule, prediction_algorithm,
scalability, threshold_free_justification, sufficiency_tests, known_gaps, self_verdict.

### Family A: Bayes-factor competition vs explicit novelty hypothesis  [DOMINANT ATTRACTOR - 8/11]
Members: seq-bayes, energy-mp, retrieve-verify, prediction-first, graph-structural,
         self-prior-growth, adversarial-constraints, numeric-probe
Shared core (independently converged):
- H_new ("this is a new concept/context") is a fully specified generative model whose
  predictive = the prior a freshly acquired structure would start with (global background
  nodes B_f per feature type, sculpted on every extraction).
- Match-vs-acquire = argmax over {S(C)} u {S(new)}; no threshold. Acquired structure IS
  the novelty hypothesis posterior after one observation (one-shot falls out).
- LLR terms reproduce tex semantics: log(crit/q_f) for present features, log((1-crit)/(1-q_f))
  for expected-but-absent (occlusion), extra features cancel vs background.
- Priors: exchangeable-partition / CRP-style / Laplace rule-of-succession novelty rates,
  estimated online from the graph's own spawn/match history (self-prior-growth: "genesis edges").
- Habit strength = decayed match counts as prior weight. Context priming multiplies in.
- Scalability: inverted (feature-type, value-bin) index, cached per-edge upper bounds,
  WAND/threshold-algorithm pruning; novelty score as admission floor.
- Prediction: (C,K)->Transform by criteriality; fallback = marginalize over context identity
  (similarity-weighted vote over K' where C has transforms); ladder down to persistence prior.
- Valence: multiplies novelty prior / shifts decision boundary as loss ratio (form asserted).
Variants worth noting:
- energy-mp: scene-level joint MAP via factor graph + lateral consistency messages.
- retrieve-verify: SPRT identity tracking; interval-stabbing index; lossless-pruning bounds.
- prediction-first: matching objective literally = min expected prediction loss; Wald stopping.
- self-prior-growth: ALL decision quantities read off existing graph state (genesis edges).
- adversarial-constraints: derived NECESSARY conditions first (good for paper argumentation).
- numeric-probe: actually ran numbers. KEY EMPIRICAL FINDINGS:
  * singleton (1-instance) concept LOSES to novelty in context-free matching (recognition
    of once-seen things depends on context priming or spawn-then-merge; needs author ruling)
  * behaviorally-silent kinds merge until prediction failure splits (early ontology coarse)
  * rejected-candidate ranking unreliable at high evidence (don't seed bifurcation from runner-up)
  * value precision slow to sharpen with range-derived beta0 (extractor noise floor needed)

### Family B: MDL / prequential compression
Members: mdl, online-experts (regret framing; formally adjacent: codelength = -log prob)
Distinct contributions:
- Good-Turing / escape probabilities as novelty rates; PPM-style backoff ladder for transforms
  (exact (C,K) -> C-any-context -> type prior -> persistence).
- online-experts: (C,K) transform sets as experts; sculpting = multiplicative weights;
  explicit "persistence transform t0" as universal birth expert (needs author ruling).
- Prequential view: acquisition has zero model cost upfront, paid via future codelength.

### Family C: Transform algebra / behavioral equivalence
Member: transform-algebra (self_verdict: partial)
Distinct contributions:
- Concepts individuated by DYNAMICS: two-sample conjugate tests of "same transform response
  in shared contexts"; bifurcation = detected behavioral non-equivalence; merge = equivalence.
- Delta group structure (composition, inverses); context-indexed transform fields;
  non-commutativity noted as planning structure (unexploited).
- Weakness: categorical dims unsolved; features only matter via behavior prediction.

## Cross-cutting gaps (appear in nearly every design; the REAL remaining problems)
1. Naive-Bayes independence: correlated features double-count evidence (universal).
   Claimed mitigation: abstraction/reification decorrelates over time. Unproven.
2. Episode/commit boundaries: deferred sculpting, retraction ledgers, when to commit.
3. Instance correspondence across time (tracking); multiset contexts (3 marbles = counts);
   greedy vs Hungarian slot assignment.
4. Bifurcation retro-reassignment: scope of replay (instance retention), incumbent pollution.
5. Valence multiplier: monotone loss-ratio form derived, exact functional form asserted.
6. Worst-case sublinearity fails when discriminative features are shared by many concepts;
   mitigation claimed via abstraction/hoisting; not proven.
7. Categorical features: tex Dirichlet edge marked TODO; every design flags it.
8. Convergence / churn (paper PRIMARY 2): no design proves no spawn/forget limit cycles.
9. NG initialization constants (alpha_0, beta_0): extractor noise floor as innate endowment
   is the recurring proposal -> tex feedback candidate.
10. Cold start: background nodes poorly estimated early; early decisions noisy.

## Round 2 (running): 11 adversarial auditors (one per design) + 5 fresh explorers
Fresh seeds: conformal, evalue-martingale, vsa-substrate, causal-invariance, assignment-duality.
Purpose: break the incumbents; prevent Family A winning by convergence alone.

## Round 2 results (11 audits + 5 fresh; files in scratchpad/round2/)

All 11 audits: FIXABLE (no fatally-flawed, no clean viable-core). Auditors unanimously
name the Family A core (novelty as fully-specified generative hypothesis over learned
background nodes; match-vs-acquire as argmax; LLR reproducing tex occlusion semantics)
as the strongest element that SURVIVES. Defects are in surrounding bookkeeping.

### Named critical defects (verified, several numerically)
D1 NOVELTY-PRIOR INSTABILITY: cold-start gamma divergence (K=gamma*ln(1+t/gamma) has no
   solution when all events are acquisitions -> acquire-forever); churn ratchet (K_total
   never decrements); rich-get-richer log m_C swamps bounded LLR differences between
   confusables (m_dog=500 absorbs cats forever); decayed m_C -> -inf breaks forgotten-
   concept re-recall.
D2 BIRTH-SPEC INCOHERENCE: "acquired = novelty posterior" contradicts itself (global B_f
   kappa huge -> one update stores nothing; energy-mp: mu=127.99 not 5); Beta(1,0) init
   gives criteriality 1 -> log(0) = -inf on first occlusion -> unbounded duplicate spawn
   (energy-mp fatal); datum-init mu=x needs kappa0->0 which is degenerate; alpha0
   conventions (1/2 vs 1) change early tails; Beta smoothing convention changes every
   fresh presence term.
D3 OCCLUSION ASYMMETRY: H_new pays nothing for absences while H_C pays (1-crit) per
   absent edge -> occluded views of familiar objects spawn duplicates (computed: -2.5
   wrong vs +3.7 with symmetric absence terms). H_new must be charged absence terms too.
D4 BIFURCATION ARBITRATION: (i) binary provisional-vs-new at ledger flip -> dog-vs-new,
   never dog-vs-cat-vs-new; second cat still matches dog (S 7.17 vs 6.25), spawns cat_2,
   cat_3 = churn; (ii) greedy per-factor absorption (always-acquire edge/transform)
   patches anomalies so concept-level accumulator never fires (cat stays "weird dog");
   need shadow hypothesis with edits frozen / charge edits to incumbent ledger; (iii)
   retro-reassignment via exact conjugate downdating exists (verified invertible) but
   scope/eligibility unspecified.
D5 SCENE-LEVEL JOINT ASSIGNMENT: greedy per-FG matching cannot handle repeated concepts,
   mutual exclusivity, crossing instances; Hungarian-at-close / auction / factor-graph
   variants exist but unreconciled; multiset context membership (counts) unresolved.
D6 CORRELATED FEATURES: universal naive-Bayes double-counting; inflates everything;
   "abstraction decorrelates" claimed everywhere, derived nowhere.
D7 HABIT-VS-GOAL: driving-to-work RECOVERY needs a top-down goal term absent from all
   designs and arguably underspecified in the tex (option-generation/action sections).
D8 CONVERGENCE (PRIMARY 2): no design proves no spawn/forget limit cycles; several
   churn engines found; needs explicit stability analysis.
D9 EDGE POLLUTION: unconditional feature-edge acquisition on match lets one anomalous
   encounter deposit dozens of low-crit edges whose absence penalties later kill correct
   matches (computed: 30 edges at (1,1) -> -21 nats -> duplicate spawn).
D10 SCALABILITY WORST CASE: all index designs degrade to O(N) under heavy shared-feature
   overlap; abstraction/hoisting is everyone's unproven pressure valve; cached-bound
   staleness under sculpting needs a refresh discipline.

### Fresh-family contributions (to be audited in round 3)
- conformal: per-structure calibrated bands (no cross-concept normalizer!); static
  per-concept thresholds tau_C enable WAND; boldness = small-sample vacuousness of the
  test (k=1 cannot reject at eps<1/2). Weaknesses: selection bias in calibration window,
  no false-accept control, sculpting breaks exchangeability.
- evalue-martingale: STRONG FIT. Bold prediction = null asymmetry (structure is the null,
  monitors only accumulate evidence AGAINST); saliency = optional stopping, e-processes
  stay valid (Ville); one-shot episodic structure ungated, only identity-changing
  decisions gated; wealth at firing = certified predictive gain (>= log(1/alpha) nats on
  real data). alpha = interpretable error rate, not similarity threshold.
- vsa-substrate: exact factorization L(F|C) = B_C + sum of per-edge gains (absence
  prepaid in per-concept scalar B_C) -> dot-product retrieval; codes derived from edges;
  forgetting = sinking toward crosstalk noise floor; graph stays ground truth.
- causal-invariance: split iff entropy-gain > estimation-cost + routing-cost, all
  per-prediction closed-form (no horizon constant); DERIVED preference order sculpt >
  context-extend > bifurcate; invariance-weighted mechanism transfer as fallback;
  features matter only via mechanism discrimination.
- assignment-duality: scene = max-weight bipartite assignment built incrementally;
  dual prices = opportunity costs; acquisition = zero-profit condition (complementary
  slackness with fresh-node pool); joint handling of marbles/exclusivity. Weakness:
  relations make it quadratic assignment (NP-hard), anchor-linearization order-dependent.

### Convergent settled pieces (carry into synthesis)
- Prediction fallback: marginalize over contexts weighted by the SAME context-match
  likelihood; backoff ladder (C,K) -> C-marginal -> type prior -> persistence transform;
  persistence = terminal zero-knowledge symbol (verified normalizes exactly).
- Smallest-structure-first acquisition ladder (edge < transform < concept < context)
  with escape-locus naming which structure to acquire.
- Instance-first writes + deferred generality commit + journaled invertible sculpts.
- Fast path as candidate generator, never a filter; acquisition only after global
  slow-path pass (derives bear-in-kitchen).
- Priming as floored prior, bounded vs linearly-accumulating likelihood (bear beats
  kitchen prior).
- KT/Laplace smoothing of presence counts (also fixes tex defect: raw a/(a+b) makes
  never-absent feature infinitely disqualifying on first absence -> tex feedback).

## Round 3 results (files in scratchpad/round3/)

Fresh audits: evalue-martingale (0 fatal, 9 major) and assignment-duality (0 fatal,
7 major) SURVIVE; conformal (3 fatal: p-vs-tau semantics contradiction, dead bifurcation
tier, b=0 singularities), vsa-substrate (3 fatal), causal-invariance (2 fatal) damaged --
their salvageable pieces were already folded into repair briefs.

All 8 repairs returned (convergence honestly partial). Final composition:
- Birth spec: two-role background split. Presence Beta q_f=(n+1)/(N+2) sculpted every
  extraction; value base measure G0_f = Uniform(calibrated extractor range), noise-floor
  smoothed -- NOT the sculpted global NG (avoids A3 inversion + double-counting).
  Fresh ValueEdge = posterior of G0 given founding datum: (mu=x, kappa=1, alpha=1,
  beta=sigma_f^2); kappa0=0 derived. Smoothed criteriality (a+1)/(a+b+2); symmetric
  hypotheses over full finite type inventory (novelty pays absence terms too).
- Novelty prior: decayed first-attendance-deduplicated Good-Turing ledger;
  p_new=(N1~+1)/(n~+2); defined from n=0; missing-mass estimator reconciles genesis
  edges; tempered/floored assignment prior (bounded prior advantage; habit retained).
- Correlated features: background pairwise co-presence counters B_fg -> per-FeatureGroup
  weight w_f(G)=1/(1+sum_g max(0,rho0(f,g))); applied uniformly to all candidates;
  novelty terms untouched; same construction for absence bundles, transform surprises,
  context level.
- Bifurcation: WHEN = always-on e-process monitor (null = incumbent FROZEN at commit via
  journal-overlay masking -- overlays tagged to entity chain id are excluded from monitor
  scoring, so absorption is charged back exactly); challenger = predictable mixture
  (other concepts lazily materialized + prequential shadow seeded from entity record);
  WHAT = one-shot exact re-arbitration over journaled record vs ALL candidates;
  retro-reassignment by exact conjugate downdating.
- Scene layer: auction/dual-price incremental assignment (zero-profit = argmax-vs-novelty,
  natively incremental, joint correction by re-bidding); Hungarian-at-close SUBSUMED
  (= same algorithm at close time, duplicate-block exact repair); factor-graph lateral
  messages demoted to ICM+2-swap coordinate ascent at snapshot close.
- Retrieval: ONE exact positive-set inverted index using VSA factorization
  L(F|C) = B_C + sum g_e(x) (absence prepaid per-concept scalar); VSA code layer
  REJECTED (silent LSH misses -> spurious acquisitions = churn; Student-t tails;
  maintenance coupling). Relation types indexed identically. Refresh-on-sculpt bounds.
- Habit/goal: intention = anticipated episodic branch (Option Generation + Simulation
  materialize ordinary anticipated Context instances on the timeline, copy-on-write);
  INTENTION feature token enters matching via introspective saliency channel (competes
  in cross-modal WTA, subject to inhibition of return -- which is exactly when mistakes
  happen); monitor on intention's own predictions detects capture; no new primitives.
- Stability: five rules (forgetting contracts to acquisition manifold; tempered priors;
  dedup decayed novelty ledger; merge test; monitor-gated splits); conditional partial
  convergence argument; PRIMARY-2 invariant proposed.

## Round 4 (running): synthesis architect -> 4-lens final audit -> revise -> verify
Deliverables: scratchpad/synthesis/architecture-v1.md, architecture-v2.md

## Ruling/feedback candidates for the author (accumulate here)
- Context membership multiplicity (marbles): PresenceEdges may need expected-count extension
  (Beta-Binomial) beyond tex Beta machinery. [seq-bayes, numeric-probe]
- Persistence/identity transform t0 as universal fallback predictor. [online-experts, self-prior-growth]
- Singleton-recognition phenomenology: out-of-context recognition of once-seen things is
  weak under usage-share priors; acceptable? [numeric-probe]
- NG initialization from extractor noise floor (innate endowment). [numeric-probe, seq-bayes]
- Dirichlet/categorical edge machinery needed for real (tex marks TODO). [nearly all]
