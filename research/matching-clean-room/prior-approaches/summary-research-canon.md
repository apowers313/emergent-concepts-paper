# Prior Approach Review: Canonical Research Record

Source: research/ (state doc v3.8, v6/v7 session specs, author rulings, option and
review docs, v9.py). Reviewed 2026-07-29. ASCII only.

## 1. The canonical matching/recognition mechanism (state doc 4.x/5.x + v6/v7 specs)

Edge primitives. Every edge carries presence (Beta a,b; presence prob a/(a+b) =
criteriality, which gives occlusion robustness) and, for continuous features only, a
value law (Normal-Gamma mu, kappa, alpha_NG, beta). Per-edge likelihood:

    value edge, present    : a/(a+b) * StudentT(x | mu, kappa, alpha, beta)
    presence edge, present : a/(a+b)
    expected but absent    : 1 - a/(a+b)
    StudentT: df = 2*alpha, loc = mu, scale = sqrt(beta*(kappa+1)/(kappa*alpha))

Feature nodes hold no statistics -- they are extractor-channel addresses (12.15);
typicality lives only on concept edges; new edges are born vague, centered on the
spawning observation (4.3, 4.4).

Concept fit. State doc 4.6: naive-Bayes product L_k = prod_e ell_e. v6/v7 replace the
raw product with a geometric mean of log-likelihoods (fixing wrinkle 2, the
richer-concept penalty), plus: (a) an opportunity gate -- transform/context edges with
no chance to be expressed return gated and are excluded from both mean and count;
(b) an active-but-unmodeled reserve for channels the concept has no edge on:
theta_edge/(n_k + theta_edge) * vague_density(ch, x). Amendment E-4 restricts that
penalty to MONADIC kinds (FEATURE, TRANSFORM_TYPE) and never CONTEXT, so
bear-in-kitchen still recognizes bottom-up.

Prior and decision rule. CRP: prior[c] = usage_c/(N_stratum + theta), prior[NOVELTY] =
theta/(N_stratum + theta), N_stratum = lifetime seated count (v6 fixed a v5 bug that
normalized over the gathered candidate subset, restoring theta/N self-annealing and
sub-linear structure growth = Primary Stake 2). score[c] = prior[c] * concept_fit;
score[NOVELTY] = prior[NOVELTY] * vague_baseline_fit (a temporary born-vague concept
scored over the SAME channel kinds). Winner = argmax of the normalized posterior.
"The vigilance threshold is emergent, never hand-set" (4.6) -- novelty wins when every
L_k collapses.

MATCH structure. Two passes: pass 1 bottom-up over FEATURE channels only (the anchor
pass; "context-based recognition never runs without a feature anchor", 5.4); pass 2
refines over FEATURE+TRANSFORM_TYPE+CONTEXT and multiplies in a top-down member prior
P(c|ctx) = n_both/(n_both+n_right_only), but only if pass 1 has a confident winner.
Candidate gathering = inverted index, intersect the rarest-3 discriminative channels,
union fallback (9C; required architecture, not optimization). One MATCH shape at every
stratum (concepts, contexts, transform-types).

Thresholds / theta. theta = CRP concentration (ruling #8), per stratum: theta_concept,
theta_ctx, theta_transform, theta_ttype, theta_edge. Localization is contextual
(12.22, the chess/castling test): reserve ~ theta_stratum/(n_context + theta_stratum);
node n governs only within-node width. v6/v7 formalize the open wrinkle as the
compound reserve (flag F3, proposal awaiting endorsement):
reserved = (1 - ctx_conf) + ctx_conf * theta/(n_ctx + theta). The reserve is consumed:
conf = conf_raw * (1 - reserved) -- making 12.21's "premium" (log-score gap between
hedged and unhedged prediction) real.

Unified spawn rule (D-3 option i, v6.1). One inequality for every structural birth,
replacing spawn_threshold, significance_bonus, LEDGER_DECAY, NOISE_EPS:

    llr_inc  = prediction.conf * (logL_new - logL_exist)
    boundary = log( max(1, n_raw) / (theta_transform * stakes_gain(significance)) )
    led.llr  = max(0, led.llr + llr_inc)     # Page's CUSUM, floored at 0
    fire VIOLATED when led.llr >= boundary; then discharge (spent on firing)

Edge-level (black-swan) form: llr_edge = log vague_density - log edge_predictive >
log(n_k/(theta_concept*stakes_gain)) -> CARVE_concept_variant; below the bar the
anomaly is absorbed by ordinary sculpting. Properties: chess = one-step crossing on
n=1; bear = stakes_gain multiplies prior openness; mumbling sky = ~20-frame
accumulation, born sharp (kappa = ledger.instances); pure noise provably never fires
(E[llr_inc] < 0 with zero floor); establishment resists because the boundary grows
with n. Birth uses the hybrid seed (9D Interface 2): inherit source parameters at high
kappa, vague only on the triggering dimension. Trigger ledger is spent; fill ledger
sets birth strength from real instances.

## 2. Author rulings bearing on matching/acquisition/novelty/prediction

- #1 (07-15) Source of truth = .tex + state doc; .py illustrative. Author-decided:
  D-1 online-only consolidation, D-3 unified spawn rule, abandoning
  significance-driven retention.
- #2 (07-15) Mereology is theory; v9's PartEdge drop was an error, not a decision.
- #3 (07-15) Significance does not drive retention. It is a retrieval index plus a
  stakes multiplier on the novelty/spawn boundary only.
- #4 + #7 (07-15, 07-18) Dirichlet/categorical edges dropped altogether; values
  continuous only; presence (Beta) is the universal present/absent dimension; do not
  describe categorical mechanisms at all.
- #5 (07-16) Is-a hierarchy with structural inheritance: children inherit
  features/transforms/contexts and override with their own edges. Recognition matches
  the most specific node the evidence supports. Individual = maximally specific child;
  kind = any concept with children. Updates land on the most specific existing edge.
  Scope note: 12.2/4.5 "composition, not inheritance" is about seeding a new node's
  priors, not forbidding structural inheritance down real is-a links.
- #6 (07-18) Valence tags contexts only and amplifies acquisition, not recall and not
  edge sculpting -- kept inside #3's stakes-on-spawn scope. Reward-gated plasticity
  (12.13) not adopted. Forgetting = decay of kappa/presence to a plasticity floor;
  edges never removed; raw counts and learned means never decay (savings).
- #8 (07-20) theta = CRP concentration; alpha_NG = Normal-Gamma shape.
- #9 (07-20) Spreading activation = the mechanism; co-activation = the resulting state
  (GATHER and COMPETITION settings). Reification and abstraction both ride spreading
  activation. State-doc terminology cleanup pending in 4.3A, 6B, 9, 9A, 12.16, 13,
  A10, A14.
- #10 (07-24) A Context is a re-matchable node like a Concept: the scene matches
  against stored Contexts, a match re-activates and sculpts the same node, a clear
  mismatch ACQUIREs a new one. Situation-kinds form above by ordinary
  reification/abstraction; recognition returns the most specific Context. Rejected:
  immutable-snapshot Contexts.
- #11 (07-24) No direct Concept-Context presence edge. Concepts relate to Contexts
  only through Relationship nodes; membership is derived; a missing participant is
  priced through its relations' absence terms (1 - p_r). Context matching must include
  Relationship nodes, presence AND value. Consequences: the drafted matching factor
  pi_{k|c} is obsolete; state doc Section 3 superseded on membership edges; v9.py
  match_context reading ctx.members presence edges directly is a known deviation.
- Open, not ruled: whether bifurcated variants stay parentless (families-are-
  discovered) or are born as siblings under a common parent (sits against #5).

## 3. acquisition-matching-options.md (exploration, no ruling)

Six trigger options: recruit-on-surprise; category utility (knob-free); MDL
(knob-free); predictive-profile divergence (the "north star"); pattern
separation/completion; Bayesian model expansion / reserve-state (the honest CRP
mirror). Findings: a CRP with reserved novelty mass IS Anderson's RMC and mismatches
the project's stance on five axes (hard partition vs graded overlap decisive); most
alternatives only relocate the granularity knob -- only CU and MDL eliminate it.
Cross-cutting: self-calibrating threshold from edge confidence; spawn fast on
surprise, retain slow on utility; individuate by predictive profile; keep graded
membership; feature-creation escape hatch. Claude's recommendation (awaiting author):
surprise-driven recruitment with self-calibrated threshold for ACQUISITION, CU/MDL at
ABSTRACTION. Killer test: "a cat is not a dog" -- a feature-space CRP or "novelty =
not similar to others" both fail; only transform-edge predictive divergence passes.
Tensions: never-remove (#6) blocks prune/merge-based size control; bold projection is
structural, not probabilistic.

## 4. matching-worked-example.md conclusions

A faithful Student-t recomputation of state doc 4.6 REVERSES its headline: marble wins
at 98.67% (not ball at 55%), because L_marble/L_ball ~ 372 vs n_ball/n_marble = 5. The
divergence is entirely at the edge level (the doc tacitly treated ball's size edge as
nearly flat). Conclusions: the winner is a knife-edge on edge sharpness (diffuse fits
-> count decides; sharp fits -> one edge dominates); L_k is an unnormalized density,
only ratios meaningful; L_new is observation-independent by construction = a fixed
novelty floor. Glowing cube confirms emergent vigilance; occlusion case confirms
graceful degradation. Status OPEN: author to rule on presentation and whether 4.6's
numbers get annotated or revised.

## 5. theta-global-parameter-review verdict

Recommendation A + D: keep fixed per-stratum theta but reframe honestly (a design
prior among ~6 interpretable constants, not empirically pinned; disclaim cluster-count
meaning; cite Miller & Harrison; name MFM / learned-theta as upgrade paths) AND make
the effective novelty gain explicitly neuromodulatory (significance/stakes +
context-indexing = NE/ACh gain story). Three hits survive the steelman: theta is
under-identified; "never hand-set vigilance" is overstated (threshold LOCATION is
emergent; the RATE prior theta is hand-set); birth rate theta/(theta+N) anneals with
age (rescued for new domains by context-indexing, but within-domain differentiation
genuinely gets harder).

## 6. Tenenbaum / Anderson / CRP contrast doc

Labels "our CRP model" rejected and describes a "v2 model" whose novelty is a
unit-free predictive-interval outlier test (typicality vs tau_min), not a model
comparison. Sharpest contrasts: size principle (conservative, strong sampling) vs bold
projection (liberal, defeasible, no sampling assumption); hypothesis-space inference
vs incremental graph growth; optimality vs bounded mechanism. Honest costs: v2 escapes
the concentration parameter but loses the derivation of novelty from the same
objective as recognition. CAUTION: "our CRP rejected / v2 current" is a
downstream-artifact claim; author-rulings.md contains no ruling rejecting the CRP, so
per the source-of-truth hierarchy the CRP machinery is still canonical.

## 7. Distinctive commitments

- Novelty is scored, not thresholded; emergent vigilance is load-bearing but
  overstated per the theta review.
- Normalization: geometric mean / mean log-likelihood (v6/v7); count-vs-fit balance
  (linear n_k) an explicitly open knob ("one knob in one place", the n in the spawn
  boundary).
- Edge semantics: presence + continuous value only; absent = (1-p); active-but-
  unmodeled = new-edge reserve; edges never removed; raw counts and means never decay.
- Prediction linkage: recognition and spawn are the same computation; trigger =
  precision-weighted prediction error (primary), significance secondary, sample
  accumulation as low-precision fallback (12.25/12.26, 9D).
- Known deviations/open items: v9.py drops PartEdge (error per #2) and reads Context
  member presence edges directly (deviation per #11); v6/v7 pseudocode carries stale
  CATEGORICAL branches (stale under #4/#7); v7 CARVE writes no parent link (the open
  variant-parentage question); flags F1-F5; type/instance Context duality resolved by
  ruling #10.
