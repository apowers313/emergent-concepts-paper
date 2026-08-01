# Approach-Family Registry

Grouped by mathematical idea. Status: ACTIVE | BLOCKED | SUPERSEDED | SUCCEEDED.
Every variant tried gets an entry with run evidence. Blocked routes are only
reopened for a materially new mechanism, invariant, or construction.

## F0. Baseline: spec-faithful generative-novelty argmax
- Mechanism: symmetric LLR scoring vs Feature-node base rates; Good-Turing
  reserved mass; fold-in births; per-instance e-process monitors; (C,K)-keyed
  transforms with six-rung fallback; smallest-structure-first acquisition.
- Status: ACTIVE (round-1 verdict MIXED; bugfix round 2 in progress)
- Evidence (round 1, 2026-07-31; audits/ dir):
  - GridCreatures (valid, complete 20k/50k runs): concept spine mostly healthy
    (23-31 concepts for 7 kinds, falling creation rate, prediction 0.978, speed
    channel beats persistence 0.897 vs 0.573, 50-60 ticks/sec). FAILS: kind ARI
    0.175-0.319 loses to appearance k-means 0.581-0.592 and WORSENS with length
    (fragmentation without consolidation); context lock (1 effective context
    for 4 situation types, context ARI 0.000).
  - ObjectWorld: ALL runs truncated at ~3.1-3.8k of 20k-50k ticks (O(N^2)
    ledger-Z bug + concept explosion 1280-1346 concepts for ~230-280
    individuals, 82% redundant churn driven by the eta merge bug). All OW
    mission questions UNANSWERED, not failed, until bugs fixed and reruns done.
- Implementation bugs found (round 1, being fixed in round 2):
  BUG-1 eta merge bug: one global Hysteresis instead of spec 8.3 per-pair
    Lambda/eta; disabled the merge backstop; drove the p_new 0.56->0.99
    explosion feedback loop. learner.py:112.
  BUG-2 O(N^2) matching: AttendanceLedger._Z recomputed per candidate
    (graph.py:194-200); spec 6.1 says incrementally maintained.
  BUG-3 presence counts never decay (spec 8.2/R1 violated; only NG decayed).
  BUG-4 analysis.py verdicts: truncation-blind window grid (false EXPLOSION:OK),
    COLLAPSE verdict actually detects fragmentation, no coverage checks.
  BUG-5 harness: nondeterministic summation order (unpinned hash seed) in OW;
    scrambled run-matrix labels; no ontology dump on truncation; orphan dirs.
- Test-design ruling (validity auditor, OD-1): fair explosion denominator =
  distinct individuals attended (primary) + true kinds as abstraction-target
  reference; rate clause over last NONEMPTY windows, gated on full coverage.

## Architectural-defect ledger (design-level; no tuned counterweights allowed)

- A-2 CONTEXT ACQUISITION UNREACHABILITY (OD-3) -- CONFIRMED on valid runs.
  Driving quantity identified: incumbent context score grows O(m^2 x
  relation-types) per snapshot via the pairwise relation-value sum (+172->+280
  nats measured) while S(nu_K) = log p_new|prev stays -5..-9; situation types
  sharing the spatial signature (day vs night) can never birth a second
  context; context score carries no scene-level discriminating term; context
  monitor cannot cure it (re-runs same argmax; per-tenure dedup freezes wealth
  at -0.36 in an endless tenure). Independent design exploration OPEN (F1.x).
- A-1 novelty re-acquisition churn under appearance drift: individuals
  re-acquired ~5x each. PARTLY explained by BUG-1; residual unknown until
  reruns. Status: RE-TEST AFTER BUGFIX.
- A-3 fragmentation without consolidation (GC): parallel concepts per
  interchangeable individual never merge; kind ARI loses to k-means. PARTLY
  BUG-1; kind-tier question below. Status: RE-TEST AFTER BUGFIX.
- A-5 merge-boundary procyclicality: theta_m = log(1/p_new) -> 0 exactly when
  p_new -> 1 (brake weakest during spawn bursts; spec 8.3 gap 1 declared
  unanalyzed). Status: OPEN EMPIRICAL QUESTION after BUG-1 fix.
- A-6 no kind tier operationalized: individuals correctly never merge; spec
  6.3's "recovered by abstraction/hoisting" not operationalized anywhere; in
  individual-resampling worlds N grows without bound. AUTHOR-FACING: either an
  abstraction-tier mechanism or an explicit scope ruling.
- A-4 monitor evidence starvation + undeclared monitor-side scale honesty:
  every 6.1 evidence event pays -log Z_mix (grows with ontology mass); with
  short chains monitors almost never reach the boundary; rollup/split channel
  unreachable; mimic behavior-only bifurcation UNTESTED (runs died early; also
  gyms present little sub-kind pressure -- a mule-style stress gym is needed).
  Status: RE-TEST AFTER BUGFIX + STRESS GYM.

## Round/variant families

- F1 (context-acquisition mechanisms): 4 independent blind designers +
  adversarial evaluation complete 2026-07-31. Proposals in proposals/f1-*.md,
  evaluation in proposals/f1-evaluation.md.
  - F1-A (WINNER): Sequential prequential-residual comparison -- port the
    concept-tier Section 6 bifurcation machinery to the context tier. Keep the
    4.1 argmax for assignment and zero-overlap birth; refinement-type births
    happen via a frozen-null e-process whose challenger mixture contains a
    prequential shadow context inheriting shared structure, so shared evidence
    cancels pointwise (the +250-nat incumbent wall never enters the birth
    decision); firing -> flip-time re-arbitration; birth = shadow winning THAT
    argmax (ruling #12 comparison preserved). Plus scene-level channels as
    context-scoped ValueEdges so the comparison can see regime variables.
    THREE of four independent designers converged on this family
    (f1-novelty-side > f1-evidence-scope > f1-reference per evaluator).
    Status: ACTIVE -- implementation gated on round-2 bugfix landing +
    re-baseline. Cure criteria: GC 20k x 3 seeds -> 3-6 stable contexts,
    context ARI > 0.5 non-decreasing, light-channel prediction >= persistence,
    detector fires falling over time, no context explosion in OW.
  - F1-B (fallback, ranked 2nd): population-marginal calibration -- novelty
    predictive at each tier = sculpted population marginal over the tier's
    already-explained parts (context-invariant evidence scores exactly 0);
    birth stays in the snapshot argmax. Genuinely different math; simplest
    build; decisive limit: birth must be won within ONE snapshot (fails
    weak-separation and dynamics-only regimes). Its per-term S(K)
    decomposition probe should be adopted regardless.
  - Known open holes inherited: spec 6.1 bucket width undefined (recorded as
    implementation choice, not claimed as ruled); five author-ruling asks
    listed in f1-evaluation.md (scene edges, bifurcation birth route, alpha
    per chain, bucket width, merge backstop).

## Blocked-route ledger

(none yet)
