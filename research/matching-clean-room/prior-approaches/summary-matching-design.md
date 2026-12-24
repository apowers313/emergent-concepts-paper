# Prior Approach Review: tmp/matching-design/ (2026-07-27..29 effort)

Source: tmp/matching-design/ files 00-90. Reviewed 2026-07-29. ASCII only.

## 1. Charter (00-charter.md, 2026-07-27)

First-principles design of matching + acquisition. Constraints: sources = tex +
charter only (no research/, no other tmp/); no categorization literature (Anderson,
Tenenbaum, prototype/exemplar, ART, SUSTAIN, clustering); work backwards from
prediction; principled -- no thresholds/magic numbers; time-effective over unbounded
ontology; not top-down. Author rulings framing the work: Q1 explore both context
representations; Q2 commit to top candidate immediately + cheap runner-up links; Q3
fixed feature alphabet -- "acquiring a feature" = adding/extending an edge (WIDEN),
motivated by the black swan; Q4 explore both novelty regimes. Acceptance = tex tests
T1-T9 + T10 black swan (deviant feature + identical behavior must WIDEN, mirror of T1
where deviant behavior + similar features must BIFURCATE).

## 2. Approaches considered

Approach A -- commit-and-repair (20): discrete identity commitment per salient FG;
candidates scored as log-likelihood ratio against a learned background model BG (one
distinguished node: per-channel Beta+NG edge sculpted by every attended FG, plus locus
and relation base rates, plus learned concept/context novelty rates). Commit iff
score(K*) > eta_nov (learned log-odds of novelty), else mint one-shot. Instance
records gain runner_ups, a two-part prequential ledger (L_feat, L_trans), own-record
edges. Repair via resolution verdict taxonomy; bifurcation by ledger sign.

Approach B -- record-and-consolidate (21): nothing decided at seeing time; every
observation written as its own node (step-FG, instance record, concept node -- all
concept-shaped); identity is a standing election (strongest link treated as certain
for action; resolved-prediction scores absorbed by links; leader can be overtaken);
categories emerge post hoc by hoist/merge + decay. Contributed: disown floor, mode
edges, retrospective fire seeding (a=2, b=1+n_res), pooled-vs-separate conjugate
evidence comparison for hoist/merge.

Second phase (59-64), replacing BG: decomposed BG into four jobs (J1 units/
normalization, J2 novelty null, J3 diagnosticity, J4 scale anchoring) and seven
criticisms (C1 wrong reference class ... C7 cold start). Ablation: only J2 truly
breaks without BG.
- Direction A deferred novelty (60): J2 eliminable by deferring match-vs-acquire to
  next resolution; irreducible residue = innate scales only (per-channel range density
  r_c = 1/range_c, presence 1/2). Pure deferral fails (bear glimpsed once never
  learned); recommended "A-prime" = stateless new-Concept rival at bind time +
  deferral as repair.
- Direction B local normalization (61): fan-out survives only demoted to retrieval
  ordering + discovery stop; divisive normalization over retrieved set does not
  survive. Real product: relocate base rates onto Feature nodes (data-structure
  change).
- Direction C description length (62): DL as acquisition rule REFUTED BY PROOF
  (observed-value terms cancel exactly because a one-shot Concept re-encodes its
  founding observation; the remaining together-claim cost can never be paid by one
  observation). Survives as retention criterion, innate code, variation-robustness
  ceiling.
- Wildcards (63): concept-local calibration (own_fit/other_fit pair over scalar fit z,
  updated only at verdict-certified resolution); Good-Turing novelty prior from the
  agent's own singleton fraction; descent-only acquisition; habituation inversion.

## 3. Red-team findings

Math (30): Student-t mapping CONFIRMED; score(BG)=0 by construction CONFIRMED
including absent terms; bear branch-and-bound certificate CONFIRMED (~2e2 ops vs 2e8
naive at N=1e6); hoist Beta-function pooling CONFIRMED. BLOCKER V4: A has two
contradictory novelty lines (bind gated at eta_nov, resolution novelty at 0). BLOCKER
V10: B's quiet-dwell banking accrues unbounded incumbent credit. V8/V9: B's -220-nat
deviation figures were Gaussian; honest Student-t ~-57 -- still fatal, so T10
unreachable on any continuous channel without the floor.

Fidelity (31): A's uniform Beta(1+w,1) fire init contradicts adopted transform
semantics; "consistent observation" (tex:345) is a completion contest neither owns;
B weaker on bold prediction (arithmetic result, not structural stance). Decision
matrix: A wins operational rows, B wins T1/T10 -- but every B win traces to a
transplantable component, not the election core.

## 4. Recommendation

40-recommendation.md: "corrected A-core hybrid" -- A's skeleton (discrete commit,
verdict-driven repair), B's organs, audit corrections applied.
- Scorer: score(X;O) = sum over X's edges of log-likelihood minus same under BG;
  score(BG;O) = 0 fixed origin. Rare expected features earn -log q_f. No feature
  weights, no similarity thresholds.
- Disown floor (pending ruling): value term floored at ln(1 - criteriality); floor-
  takers to a residual list, re-enter only as a new MODE.
- Match-vs-acquire: bind iff score > 0 (frozen origin), else one-shot create
  (mu = observed, kappa0=1, alpha0=1, beta0 = channel scale^2, Beta(1,1)+obs).
  Learned eta_nov rejected as incoherent. Runner-ups = every candidate above the same
  line (derived list, not a k).
- Context: "priming schedules, features decide" -- context proposes candidates, never
  adds score (forced by T2); the FG's actual observed relationships to already-bound
  Concepts do add score.
- Prediction: transforms store per-feature deltas, selected by fire weight +
  condition-edge likelihood on CURRENT RELATION VALUES (not context identity), argmax
  boldly; resolution runs before matching, argmax over five completed accounts
  {M_pred, M_stay, M_alt, M_rebind, M_bg} names which structure to acquire/repair.
- Scalability: graph-as-index; strength-ordered reverse feature lists; three-channel
  cascade; admissible head bounds + branch-and-bound; no per-step term contains N.
- Widen (T10): residuals accumulate only at confirmed resolutions; mode-vs-noise
  prequential comparison, derived two-observation minimum; valence multiplies
  summands. Bifurcate (T1): L_feat and L_trans prequential sums; trigger = SIGN;
  both positive = sibling split; L_trans>0 & L_feat<=0 = child override (Fido);
  L_feat>0 & L_trans<=0 = widen.
- Plus: retrospective fire seeding; instance records as lawful bind targets;
  hoist/merge by pooled-vs-separate comparison; contexts reified by recurrence
  (deletes eta_ctx); fallback = ONE argmax over five frontiers (pair index, discounted
  runner-up contexts, global fire weights, parent inheritance, innate persistence T0);
  valence as evidence weight w = 1 + |v|/c_v on sculpting/init/ledger increments,
  never in matching or prediction scoring.

70-options-and-recommendation.md (later, partially overturning 40), backed by three
simulations:
- R1 fix split trigger: sign trigger false-splits 42.6% (one sum) / 6.6% (both);
  replace with: split when sum > log(confirmed_instances / valence); valence moved
  OUT of increments INTO the threshold; Ville/martingale argument bounds lifetime
  false-split probability at 1/n; valence-scaled increments destroy the guarantee.
- R2 replace the feature side: feature sum crosses 100% of the time for a mildly
  atypical individual under every threshold (drift, not noise) -- "own record beats
  Concept on features" is the definition of being an individual; use atypicality vs
  the Concept's other confirmed instances (own_fit double duty). Else Fido becomes his
  own species by waiting.
- R3 relocate base rates onto Feature nodes; add log(density * g) unit cancellation.
- R4 "the central conceptual result": DIFFERENT REFERENCES FOR THE TWO DECISIONS --
  learned base rates for ranking (discriminative), innate flat scale for the novelty
  line (generative). Simulation (3000 concepts, 300 feature types, 35% visibility):
  learned recovers correct concept 20.7% vs flat 5.3% (chance 0.03%), disagree 66.5%
  of trials.
- R5 demote fan-out to retrieval ordering only.
- Also recommends: bear test should demand an ordering (context sets standard of
  comparison, does not advocate); tex never says WHEN acquisition decides (recommend:
  within the encounter); one-shot must be justified functionally; minimal-mechanisms
  needs a metric; transform selection keyed to (Concept, Context) identity blocks the
  gym-transfer experiment -- condition on relationship VALUES.

## 5. Status

All proposals awaiting author decisions: Q-I introspection (discrete novelty event vs
graded readout), Q-II offline consolidation, Q-III disown floor + mode edges +
routing + NG-vs-Dirichlet endowment; 18 component sign-offs AD1-AD18 (AD18: supersede
tex "most features in common" with the information-weighted scorer). External sources
= candidate references (unread by author); strongest precedent: speaker-verification
GMM-UBM (independent invention of the background model; hit C1; replaced by cohort
normalization).

## 6. Distinctive commitments a different design might contradict

1. Novelty line lives at bind time, compared against a reference; per R4 the reference
   is flat/innate while ranking uses learned rates.
2. Normalization = per-observation subtraction of a reference from each candidate's
   completed score; completion rule scores uncovered channels at the reference.
3. What is compared: FG features vs Concept ValueEdges (never concept-to-concept
   similarity); five completed accounts at resolution; instance-own-record vs bound
   Concept pre-update for bifurcation; pooled vs separate for hoist/merge.
4. Context never adds score in matching (40) -- relaxed by 70 to a bounded-vs-
   unbounded ordering.
5. Prediction conditions on relationship VALUES, not Context identity.
6. Zero decision thresholds; only innate constants (kappa0=1, alpha0=1,
   beta0=c_f^2, Beta(1,1), c_v, decay tau + floor, uniform structural prior odds);
   log(n) split threshold defended as parameter-free.
7. Deviant values floored, not absorbed (disown floor + mode edges); widening needs
   >= 2 recurring residuals + confirmed behavioral verdict.
8. Fan-out is not a scoring statistic.
9. Description length cannot justify acquisition (proved); only retention.
10. Instance records are first-class bind targets; hoist comparison owns class
    creation; ledger owns only self-vs-incumbent divorce.
