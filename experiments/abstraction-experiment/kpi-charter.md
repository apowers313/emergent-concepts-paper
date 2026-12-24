# KPI Charter -- Abstraction + Shadow-Monitor Campaign

2026-08-04. ADVERSARIAL KPI CRITIC, consolidating the three lens
proposals (kpi-proposals/base.md = Lens A, kpi-proposals/structure.md
= Lens B, kpi-proposals/stability.md = Lens C) after attack. This
charter is the single authority for every pass/fail judgment in this
campaign (mission-brief rule 2). Where this charter amends a proposal,
the charter wins; where it adopts one unamended, the proposal text is
normative and is incorporated by reference (the proposals are retained
campaign artifacts). Nothing in a proposal is charter unless listed in
the register below.

Layout: Section 1 records the adversarial findings (what was attacked
and why). Section 2 is the binding conventions and constants register.
Section 3 is the consolidated KPI register. Section 4 is the
do-it / don't-fake-it pairing table. Section 5 is the per-wave
PASS/FAIL rule. Section 6 is the campaign-level VALID and DISPROVEN
criteria. Section 7 is the gym ground-truth work list for R2.

--------------------------------------------------------------------------
## 1. Adversarial findings and dispositions
--------------------------------------------------------------------------

The three proposals are unusually disciplined -- threshold-free forms,
proper denominators, carry-over of proven machinery -- but the attack
found real defects. Each is dispositioned here; the register in
Section 3 applies them.

### 1.1 Defective clauses (amended)

F-1. A2 COLLAPSE TEST SCORES THE WRONG GRAIN. A2(a) compares the top
  ROOT-lineage commit share against the world's top-KIND token share.
  If the mechanisms lawfully build a super-kind root over several
  kinds (which the theory permits and W2's 3-level world will invite),
  proj_root concentrates most commits under one root and a CORRECT
  build fails A2. AMENDED: collapse is scored at the kind-grain
  projection (proj_kind, D-LINEAGE), with the comparator the world's
  kind marginal; proj_root share is reported as a diagnostic only.

F-2. B14(i) VIOLATES THE CARRIED AUTHOR DIRECTIVE. Lens A's C2
  carry-over states (previous campaign, author directive 6, verbatim):
  context-tier pass/fail never rests on observer-label agreement.
  B14(i) makes context-ARI vs situation types a pass criterion.
  AMENDED: all situation-type-ARI clauses are DESCRIPTIVE ONLY,
  campaign-wide. The context tier is judged on: conditioned
  PREDICTION improvement (K24), regime-class association against a
  generative schedule (K2 -- lawful, because the regime schedule is
  generative ground truth, not an observer labeling), structural
  trends (accretion, monopoly, consolidation: K27, K9), and
  situation-kind template precision/recall against the generative
  template (K27).

F-3. C2(iii) RATIO-1 CLAUSE PUNISHES CORRECT ABSTRACTION. "Births per
  world-novelty event has a CI containing 1" is wrong in a world like
  GC where grass respawns as new trivially-novel individuals every
  few ticks: a learner that correctly lands new grass at the kind
  level (exactly what K6 rewards) produces far fewer than one birth
  per novelty event, and a learner in a duplicate-heavy world can
  lawfully produce more (fresh children at encounter close). AMENDED:
  C2(iii) is demoted to a reported diagnostic; the judged churn
  clauses are C2(i) and C2(ii) (every stationary structural event
  world-attributable, individually adjudicated). The novelty log must
  carry a NOVELTY CLASS field (W1) so the attribution audit can
  distinguish new-kind / new-individual-of-known-kind /
  duplicate-respawn referents.

F-4. B11 SUPPORT FLOOR IS A TUNED CONSTANT. ">= 5 closure events per
  row" is a bare count cutoff. AMENDED: replaced by the AN-2b-style
  power guard already adopted for rate tests: a confusion-matrix row
  is judged only if both a passing and a failing outcome are
  statistically reachable at the observed event mass under the row's
  own test; otherwise the row reports UNDERPOWERED (never PASS, never
  FAIL).

F-5. B13(iv) CROSS-CAMPAIGN WALL-CLOCK COMPARISON IS NOT MEASURABLE
  HONESTLY. Comparing this build's throughput-decay ratio against the
  prior campaign's measured 8x assumes matched machine load and code
  paths across campaigns. AMENDED: dropped. Cost verdicts use C8's
  forms only: within-run stationary slope CIs and the same-box
  same-seed B-FLAT twin comparison. B13(i)-(iii) (spawn invariant,
  consolidating-population decay, runner-up residue) are retained.

F-6. B2's ALPHA BUDGET IS INFLATABLE BY OVER-SPAWNING. The spurious-
  parent budget monitors_opened x families x alpha_e grows with
  monitors opened, so a build that spawns promiscuously buys itself
  error budget. AMENDED: the budget clauses (K10, K17, K18) are valid
  only in runs where the spawn invariant K19(i) (<= 1 pair per
  co-activation event, top-two-only) holds with zero violations; any
  spawn-invariant violation voids every budget-based PASS in that
  run. Additionally the denominator is monitors opened in the SAME
  firing family, never pooled across families.

F-7. B7 / B15 "IN EVERY SEED BEFORE END OF RUN" IS SCHEDULE-PRICED.
  A ground-truth-agreement clause of the form "the flip/birth occurs
  before end of run" silently depends on run length vs evidence
  supply. AMENDED: these clauses carry a mandatory G7 evidence-supply
  audit: if the deduplicated supply since onset is below the derived
  requirement (SMD 2.7 arithmetic under the ledgered fillings), the
  clause reports UNDERPOWERED and the wave must extend the run or
  the world, not record a FAIL -- and never a PASS.

F-8. DERIVED-CLOCK (T5) SCORING CAN BE TUNED POST-HOC. Latency
  verdicts scored against "the design's own arithmetic" are only
  threshold-free if the arithmetic is fixed before the numbers exist.
  ADOPTED AS BINDING (from Lens B scoring discipline 1): all derived
  clocks (K13, K14, K26, K9-monopoly) are computed from the frozen
  modification-ledger fillings and written into the wave's
  registration BEFORE launch; re-deriving a clock after seeing run
  data is a charter violation and voids the KPI for that wave.

### 1.2 Redundancies (merged; single-scored)

R-1. KIND RECOVERY: A6, B1, and C1(iii) are the same headline test
  with three different hierarchy projections (proj_kind; topmost
  non-root ancestor; interior-node extension mapping). Three
  projections invite verdict shopping. MERGED into K7 with ONE
  canonical projection: Lens A's D-LINEAGE proj_kind. The other two
  projections are computed and reported as diagnostics; they never
  carry a verdict.

R-2. FIRST-ENCOUNTER TRANSFER: B6 and C6 both test new-member
  transfer against B-FLAT. MERGED into K25 (C6's form, which has the
  controls, the no-crossover clause, and mechanism attribution);
  B6's deduplicated log-loss variant is retained inside K25 as
  supporting evidence, single-scored.

R-3. COST: B13 and C8 merged into K19 (see F-5).

R-4. GROWTH/EXPLOSION: A3, B3, and C1's count series overlap; A3 owns
  the denominator ratios (K4), B3 owns depth/vacuous levels (K10),
  C1 owns convergence (K20). Each quantity is judged exactly once.

R-5. REGIME: A7 owns the matching/acquisition face (K2), B15 owns
  birth mechanics and wall cancellation (K26), C5 owns conditioned
  prediction (K24). B15(iv) prediction-recovery clause is scored as
  part of K24, not twice.

### 1.3 Trivial-pass routes (the broken-mechanism audit)

Every route below names the KPI a broken build would pass and the
counterpart that catches it. Section 4 makes the pairings binding:
a PASS on the left column is quotable only alongside the right
column's verdict in the same run set.

  T-A. NEVER ABSTRACT: individual purity (K5), override precision
    (K12), convergence (K20), oscillation (K22) all pass on a flat
    build -- the prior campaign proved the flat individual spine
    holds. Caught by: K7 (parent-recall = 1 on trigger-eligible
    kinds; kind-ARI must beat the appearance baseline the flat build
    lost to 4/4), K25(i), K26(i).
  T-B. NEVER FIRE MONITORS: false-fire budget (K18 i-ii), oscillation
    (K22), verdict-precision cells (K17), cost (K19) all pass a build
    with monitors disabled. Caught by: K18(iii) under-firing (zero
    missed in-theory-visible TRUE-NEW events), K14 (completion
    required for every nominated true-duplicate pair), K16(ii)
    (dissolution recall = 1), K13 (the flip must happen).
  T-C. NEVER MERGE (the measured F13/F14 failure): purity and
    anti-merge (K15) pass trivially. Caught by: K14 completion +
    latency clock, K27(iv) context consolidation > 0, K7(iii)
    inverse-purity trend (duplicate mass must be absorbed).
  T-D. MERGE EVERYTHING: K14 passes trivially. Caught by: K15 (no
    above-band merges beyond budget), K5 purity, K17 destructive
    cells.
  T-E. FREEZE AFTER WARM-UP (no structural edits ever again):
    stability lens passes wholesale. Caught by: K1(ii) late plants
    served, K13 flip, K26 birth, K21's world-attribution demanding
    revision when the world genuinely changes.
  T-F. EMISSION DODGING (stop predicting hard channels): caught by
    the emission-coverage-aware clause carried into every prediction
    verdict (K23-K25); a silent channel counts below-persistence.
  T-G. CONTEXT MONOPOLY (the OW serial blob, measured 0.93-1.00 fake
    consistency): caught by the monopoly guard -- K9's consistency
    clauses are unquotable in any window where K2(i) regime
    association fails (guard carried from A8(d)).
  T-H. HIERARCHY THEATER (parents that exist but carry nothing):
    caught by K11 (exactly-once materialization, zero vacuous
    levels), K12 (override precision/recall vs generative templates),
    K25(v) (the transfer advantage must disappear when inherited
    provenance emissions are excluded -- inheritance must be
    load-bearing, not decorative).

### 1.4 Constants audit

Verdict-carrying constants and their owners; anything not in this
table or the modification ledger is forbidden (mission-brief
"no tuned thresholds"):

  0.05 significance, one-sided pre-registered ..... statistical convention
  10,000 permutation/bootstrap draws, seeded ...... reproducibility convention
  majority > 1/2 (purity, grain) .................. carried C1 convention
  kind familiar at >= 2 individuals (D-FAM) ....... theory-owned (pair founding, AMD 3.1)
  depth headroom "+1" (K10) ....................... theory-owned (AMD sec 6 transient),
                                                    valid only with the journaled-
                                                    transient audit
  alpha_e = 1e-3 error budgets .................... design-declared (SMD 2.9/SM-7),
                                                    frozen in ledger pre-wave
  k for k-means baselines = true kind count ....... baseline-favoring (conservative
                                                    against the learner), carried
  T_conv <= T/2; adequacy conditions 0.5(i)-(iii);
  >= 20 transfer cases; seed minima ............... charter-owned POWER/DESIGN
                                                    conventions: they decide
                                                    POWERED vs UNDERPOWERED and
                                                    run/gym design obligations;
                                                    a near-miss is remedied by
                                                    longer runs or more cases,
                                                    never by relaxing the clause
  B11 ">= 5 events" ............................... STRUCK (F-4)
  prior-campaign 8x throughput band ............... STRUCK (F-5)

--------------------------------------------------------------------------
## 2. Binding conventions
--------------------------------------------------------------------------

2.1 VERDICT VOCABULARY. Every KPI clause reports exactly one of:
  PASS / FAIL / UNDERPOWERED / PRECONDITION-EMPTY / NOT-EXERCISED.
  UNDERPOWERED and PRECONDITION-EMPTY never convert to PASS.
  PRECONDITION-EMPTY (e.g. no hierarchy ever formed for an [H] KPI)
  routes the failure to the owning KPI (K7/K26) exactly once -- no
  silent pass, no double-counted fail (Lens A precondition rule,
  adopted campaign-wide).

2.2 STATISTICAL FORMS. Adopted verbatim: Lens A's D-GRAIN, D-LINEAGE,
  D-FAM, D-LEVEL-CORRECT, D-PERM, D-TREND definitions; Lens B's
  T1-T5 forms (T5 under F-8); Lens C's 0.1 event taxonomy and
  boundary keys, 0.3 baselines, 0.4 conventions, 0.5 windows and
  run-length table. The exact conditional Poisson test carries the
  corrected AN-2b power guard everywhere. All permutations and
  bootstraps seeded, 10k draws.

2.3 SEEDS AND GENERALITY. Minimum 4 seeds per headline world at 20k;
  >= 2 seeds at 50k; >= 1 seed at >= 100k per headline gym, at least
  one of them a resampling world. "Proven" requires sign consistency
  across all seeds run plus the paired across-seed test; no clause
  may pass on one seed's significance alone (prior campaign's
  seed-fragility lesson).

2.4 AUDITABILITY. Every quantity recomputable by an independent
  auditor from retained artifacts (events.jsonl, truth.jsonl +
  sidecars, ontology dumps, telemetry) alone; run-owner summaries
  are never evidence. All instruments proven pure-logging by
  byte-identity twins (carried discipline). Alias resolution through
  structural events (C7-extended: dissolution aliases child ->
  parent; adoption/eviction preserve identity; hoist creates a new
  id) precedes every clustering statistic.

2.5 ATTRIBUTION DISCIPLINE. A KPI failure is attributed to exactly
  one of: implementation bug / ledgered-modification defect /
  gym-or-ground-truth defect / evidence starvation (G7-audited) /
  MECHANISM. Only mechanism-attributed failures count toward
  disproof; the others are fixed and re-run first (mission rules
  3-6). An un-audited starvation excuse is a FAIL (Lens B scoring
  discipline 2, binding).

2.6 LEDGER COUPLING. All decision-register fillings (SM-3, SM-24,
  SM-26, AMD DECISION 22/23/28, etc.) are frozen in
  modification-ledger.md before the first wave; every derived clock
  is computed from them at wave registration (F-8). A ledger change
  invalidates affected waves' verdicts and re-derives clocks.

--------------------------------------------------------------------------
## 3. The KPI register
--------------------------------------------------------------------------

Tier-1 = gate KPIs (campaign verdict rests on them). Tier-2 =
diagnostic (reported, escalatable to Tier-1 findings, never silently
dropped). "AS PROPOSED" incorporates the cited proposal text
(definition, artifact source, ground-truth requirement, pass
criterion) unamended; amendments per Section 1. Artifact and
ground-truth codes are the proposals' own (Lens A sec 2, Lens B sec
0-1, Lens C 0.1-0.2, checklist), unified by the W1 sidecar schema.

GROUP ACQ -- acquisition and novelty
  K1  [Tier-1] Concept creation tracks true novelty.
      AS PROPOSED: A1 (coincidence vs time-permutation baseline; late
      plants served in first closed encounter; birth rate falls).
      GT: G1-G3(A); artifacts A1,A3(A).
  K2  [Tier-1] Context acquisition + regime association.
      AS PROPOSED: A7, with F-2 note: clause (b) regime association
      is judged against the GENERATIVE regime class (block
      permutation null); situation-type ARI (d) descriptive only.
      The flat build measurably fails (b) (ARI 0.000-0.027), so the
      clause is known-discriminative. GT: G4,G5(A) + W4 sidecar.

GROUP SPINE -- no collapse, no explosion, individual matching
  K3  [Tier-1] No collapse, level-aware. A2 AMENDED per F-1:
      kind-grain projection share vs world kind marginal (one-sided
      exact test); >= 2 kind-grain lineages whenever >= 2 kinds
      familiar; proj_root share diagnostic only.
  K4  [Tier-1] No explosion, proper denominators, both tiers.
      AS PROPOSED: A3 (per-individual, per-kind, per-type
      denominators; falling creation; root sweep under adoption).
  K5  [Tier-1] Individual purity and re-match consistency.
      AS PROPOSED: A4 (re-encounter novelty to statistical zero;
      L-IND above D-PERM chance; purity trend). Pairing T-A applies.

GROUP LEVEL -- matching at the correct abstraction level
  K6  [Tier-1] Kind-level landing for novel instances; misroute
      detector (the DECISION-22 trap signature). AS PROPOSED: A5.
  K7  [Tier-1, HEADLINE] Kind recovery beats the appearance baseline
      through the hierarchy. MERGED per R-1: A6's projected-ARI
      clauses (canonical proj_kind projection; must beat
      appearance-only k-means, the exact test the flat build failed
      4/4 at ARI 0.190-0.363 vs 0.558-0.592; must not be worse than
      unprojected; inverse-purity trend) + B1's parent-recall = 1 on
      trigger-eligible kinds + B1(iv) anti-collapse trend. [H]
      precondition owner for the concept tier.
  K8  [Tier-2; Tier-1 in its dedicated wave] Occlusion
      level-correctness. AS PROPOSED: C7 (wrong-identity below
      B-FLAT; correct-level dominates under stripped identity
      channels; correct-specific dominates unoccluded). Requires W7.
  K9  [Tier-1 in context waves] Context-tier level-correctness +
      deposed-context recovery. MERGED: A8 (own-context recall,
      type-level landing, monopoly guard binding per T-G) + B16
      (post-hoist predecessor recovery above zero and above pre-hoist
      rate; monopoly interval vs derived clock per F-8). Requires W5.

GROUP STRUCT -- abstraction structure correctness
  K10 [Tier-1] No spurious parents; no runaway stacking. MERGED:
      B2 (cross-kind-spurious formations within the family alpha
      budget, F-6 guard binding; surviving spurious parents zero or
      audited-starved) + B3 (zero vacuous levels, T1 invariant;
      depth <= true levels + 1 with journaled-transient audit;
      falling intermediate-parent creation).
  K11 [Tier-1] Hoisted structure lives exactly once. AS PROPOSED: B4
      (T1 invariant, zero unlawful states, AMD 7.3 probe at every
      dump). Deliberately absolute.
  K12 [Tier-2] Override fidelity. AS PROPOSED: B5 (precision/recall
      vs generative divergent-channel sets, permutation baseline,
      trends). The structural detector for K6's contamination face.
  K13 [Tier-1 in plant waves] Re-hoisting responsiveness (the hair
      example). AS PROPOSED: B7, with F-7 starvation audit on
      clause (i). Requires W6.

GROUP CONSOL -- consolidation and dissolution
  K14 [Tier-1] True-duplicate consolidation within derived-clock
      latency. AS PROPOSED: B8 (completion for all nominated
      true-duplicate pairs; latency ratio to the frozen derived
      clock; NO AGE WALL -- the F13 regression test; beats the
      measured zero-merge record). Context-tier duplicates scored by
      the same form via K27(iv). Requires W3.
  K15 [Tier-1] Sub-kind pairs must not merge. AS PROPOSED: B9
      (above-band destructive merges within budget, SM-25 residue
      visible; modal closure never consolidation; sub-band pairs
      routed to K17's matrix).
  K16 [Tier-1] Dissolution fires for vacuous children and only them.
      AS PROPOSED: B10 (no accumulation; recall = 1 on non-starved;
      zero zero-evidence dissolutions, T1; false dissolutions within
      budget). Requires W8 vacuousness flags.

GROUP MONITOR -- verdict quality
  K17 [Tier-1] Verdict confusion matrix vs ground truth. B11 AMENDED
      per F-4 (power guard replaces the >= 5 floor). The
      theory-correct verdict map is frozen in this charter before
      runs, as B11 specifies. Requires W8 pair oracle.
  K18 [Tier-1] False-fire vs declared alpha AND under-firing.
      AS PROPOSED: B12, F-6 guard binding. Clause (iii) -- zero
      missed in-theory-visible TRUE-NEW events with adequate supply
      -- is the mandatory counterpart to every never-fire trivial
      pass (T-B).

GROUP STAB -- stability and cost (PARAMOUNT lens)
  K19 [Tier-1] Cost bounds. MERGED per F-5/R-3: C8 (candidate-scan
      slopes, sublinear-in-individuals vs B-FLAT in resampling
      worlds, wall-time slope or B-FLAT comparison, monitor
      population convergence, every long run finishes) + B13(i)
      spawn invariant (feeds F-6) + B13(ii,iii) monitor-population
      accounting.
  K20 [Tier-1] Structural convergence with ground-truth agreement.
      AS PROPOSED: C1 (T_conv exists, <= T/2; stationary slopes
      world-explained; agreement clause (iii) scored ONLY via K7 per
      R-1). Transform count explicitly in scope (T-1 must close).
  K21 [Tier-1] Churn decays to the world's rate. C2 AMENDED per F-3
      (clause (iii) demoted to diagnostic; (i) falling event rate,
      (ii) per-event world-attribution adjudication are the verdict).
  K22 [Tier-1] No oscillation. AS PROPOSED: C3 (zero fresh-evidence-
      rule violations; zero unattributed stationary reversals;
      falling reversal rate; growing evidence-priced gaps;
      resurrection detector).
  K23 [Tier-1] Prediction vs persistence and vs appearance baseline,
      per tier, coverage-aware. AS PROPOSED: C4 (incl. the 100k
      length-robustness clause; the 50k GC-s4 regression precedent).
  K24 [Tier-1] Context-conditioned prediction improvement (the
      directive-6 criterion). AS PROPOSED: C5 (+ B15's prediction-
      recovery clause scored here per R-5; the 0.17-0.31 night loss
      must close; phase-independent controls unmoved).
  K25 [Tier-1, HEADLINE] First-encounter transfer. MERGED per R-2:
      C6 in full (n=1 advantage vs B-FLAT; >= B-APP and B-PERS; no
      crossover penalty; veteran-gap; provenance counterfactual;
      kind-novel control) + B6's log-loss form as supporting
      evidence. The measurable content of "inheriting from parents".
  K26 [Tier-1 in regime waves] Regime-context birth via divergence.
      AS PROPOSED: B15(i)-(iii),(v) (birth for every in-theory-
      visible regime, F-7 audit; latency vs derived supply clock;
      wall cancellation across W4 variants; born pair held apart).
  K27 [Tier-1 in context waves] Context accretion and consolidation.
      B14 AMENDED per F-2: clause (i) ARI demoted to descriptive;
      judged clauses are (ii) anti-accretion trend (vs the measured
      33-44 -> 79 growth), (iii) situation-kind formation with
      template precision/recall vs the generative shared template,
      (iv) consolidation events > 0 with K14's latency form.
  K28 [Campaign composite] STABLE(run) = K19-K22 PASS with
      T_conv <= T/2 and adequacy met; ACCURATE(run) = K23 + K24
      PASS. As proposed in C9, with C9's seed-generality and
      length-robustness clauses.

--------------------------------------------------------------------------
## 4. Do-it / don't-fake-it pairing table (binding)
--------------------------------------------------------------------------

A PASS in either column is quotable only with the same-run verdict of
its counterpart. A wave that reports one column without the other is
in charter violation.

  DO (mechanism acts)                 DON'T FAKE IT (counterpart)
  ----------------------------------  --------------------------------
  Parents form (K7 recall; K26)       No spurious parents/stacking (K10);
                                      controls unmoved (K24 iii, K25 vi)
  Duplicates consolidate (K14,        Distinct pairs survive (K15);
  K27 iv)                             purity holds (K5); no destructive
                                      matrix cells (K17 iii)
  Vacuous children dissolve (K16 ii)  No false dissolution (K16 iii);
                                      no resurrection churn (K22)
  Monitors fire on true change        False fires within alpha (K18 i-ii);
  (K18 iii; K13; K26 i)               no oscillation (K22)
  Structure revises with the world    Structure converges (K20); churn
  (K1 ii; K13; K21 attribution)       world-attributable only (K21 ii)
  Individual purity high (K5)         Kind recovery passes in the SAME
                                      runs (K7) -- purity via never
                                      abstracting is unquotable
  Context consistency (K9)            Monopoly guard: K2(i) holds in the
                                      same windows, else TRIVIAL
  Prediction wins (K23-K25)           Emission coverage nonzero all
                                      quarters; no tier below persistence
  Transfer at first sight (K25 i)     Advantage vanishes without
                                      inherited provenance (K25 v); no
                                      late poisoning (K25 iii)
  Cost bounded (K19)                  Not by inertness: K14 completion
                                      and K18(iii) in the same runs

--------------------------------------------------------------------------
## 5. Per-wave PASS/FAIL rule
--------------------------------------------------------------------------

W-1. REGISTRATION BEFORE LAUNCH. Each wave registers: worlds, seeds,
  run lengths, the target KPI set, the frozen ledger fillings, and
  every derived clock (F-8). The target set MUST include every
  Tier-1 KPI its worlds can exercise, and for every targeted "do"
  KPI its Section-4 counterpart. Omitting an exercisable Tier-1 KPI
  is a charter violation.

W-2. VERDICT. Per run, each target KPI reports PASS / FAIL /
  UNDERPOWERED / PRECONDITION-EMPTY per clause (2.1). The wave is
  PASS iff every target Tier-1 KPI is PASS on every powered run and
  no Section-4 counterpart FAILs. Anything else is wave FAIL.

W-3. ON FAIL: the adversarial evaluator attributes each failing
  clause per 2.5, identifies WHY, and lists remediation options with
  MOTIVATION / WHY IT SHOULD WORK / HOW IT WORKS (mission rule 6).
  Bug- gym- and ledger-attributed failures are fixed and re-run
  before any mechanism verdict. Starvation claims require the G7
  audit.

W-4. NO QUIET DEGRADATION. UNDERPOWERED clauses accumulate: a Tier-1
  KPI that is UNDERPOWERED or PRECONDITION-EMPTY on every run of the
  whole campaign is UNTESTED and blocks the VALID verdict (it is not
  a FAIL, and it is never skipped silently). A clause that passes at
  20k and fails at >= 50k is escalated as a finding and the longer
  run's verdict governs.

W-5. AUDIT. Every wave verdict is issued by the adversarial
  evaluator from re-derived numbers (2.4) and retained in audits/.

--------------------------------------------------------------------------
## 6. Campaign-level VALID and DISPROVEN
--------------------------------------------------------------------------

### 6.1 VALID (the mechanisms are declared valid) -- ALL of:

  V1. The fidelity gate (mission rule 4) passed with the ledger
      frozen; no unresolved gate item.
  V2. Every Tier-1 KPI passes per Section 5 on the full matrix (2.3:
      >= 4 seeds x 20k, >= 2 x 50k, >= 1 x >= 100k per headline gym,
      incl. one resampling world), with adequacy conditions met, and
      no Tier-1 KPI left UNTESTED (W-4).
  V3. The two HEADLINE KPIs hold with cross-seed sign consistency:
      K7 (kind recovery beats the appearance baseline -- reversing
      the flat build's 4/4 measured failure) and K25(i)
      (first-encounter transfer vs B-FLAT, provenance-verified).
  V4. K28: every long-horizon run is STABLE and ACCURATE.
  V5. Both columns of every Section-4 pairing hold in the same runs.
  V6. No length-robustness escalation (W-4) is unresolved, and every
      starvation exception carries its G7 audit.
  V7. All evidence audit-re-derived; conservative residues (pending
      dissolutions, non-verdict monitor states, scoped-out
      blindness) are reported with magnitudes for the author.

VALID is claimable per-mechanism: the final report states, for each
mechanism (abstraction formation, inheritance, consolidation,
dissolution, re-hoisting, shadow-monitor verdicts, context tier,
stability), which Tier-1 KPIs carry its verdict. The IDEAL OUTCOME
as a whole requires the full conjunction V1-V7.

### 6.2 DISPROVEN (per the mission stopping condition) -- a mechanism
### claim is disproven when ALL of:

  D1. A Tier-1 KPI carrying that mechanism fails with MECHANISM
      attribution (2.5) on the fidelity-gated build, reproduced on
      >= 2 seeds or >= 2 worlds, with the failure's driving quantity
      identified from artifacts (the prior campaign's standard --
      e.g. the measured shared-evidence wall).
  D2. Remediation routes are exhausted: every route on the critic's
      list has been attempted or shown inapplicable, each documented
      per mission rule 6 with measured outcome. The route list must
      at minimum consider: (a) alternative ledger fillings of the
      open decision registers the sources license; (b) alternative
      readings of ambiguous source text (an author-decision item,
      surfaced, not silently chosen); (c) in-rules modifications
      recorded as MODs; (d) gym redesign within ground-truth honesty
      (the failure must not be a gym artifact); (e) run-length /
      power extension. Routes requiring NEW mechanisms are recorded
      as such and offered to the author -- they cannot rescue a
      verdict inside this campaign (mission rule 1).
  D3. The critic names WHICH source claim is refuted (document and
      section), with a narrative example for the final report, and
      distinguishes DISPROVEN-AS-WRITTEN from UNTESTABLE (a claim no
      honest gym in this campaign could exercise is reported
      UNTESTABLE, never DISPROVEN).

The campaign stops only at 6.1 or 6.2 per mechanism (mission rule 7);
partial outcomes (some mechanisms VALID, others DISPROVEN) are an
acceptable terminal state and are reported per-mechanism.

--------------------------------------------------------------------------
## 7. Gym ground-truth work list for R2
--------------------------------------------------------------------------

What the EXISTING gyms already expose (verified in
experiments/gym-experiment/src/): per-token object_id, kind,
occlusion_level (scalar), true_features, true_next_features; per-tick
context_label (situation TYPE string), WorldEvents with object ids,
lineage (replaced id -> successor), full true_state. Two-level
generative structure exists ONLY as id prefixes: GC fuzzit morphs
(sublabel -> kind via _KIND_OF) and mule glider-cw/ccw sub-kinds. GC
fuzzit catch->respawn (same traits, NEW id, via WorldEvent + lineage)
is the one organic true-duplicate species; mule's 155 absence
re-encounters are same-object duplicate pressure. GC day/night is
derivable from context_label + the light channel; the patroller is a
phase-independent control kind. NO existing world has: a true
super-kind level, channel templates or separations-in-noise-units,
situation INSTANCES distinct from types, a regime schedule sidecar,
wall-size variants, a planted late-shared channel, a degraded-channel
list (GC computes n_dropped/n_eligible but discards WHICH channels),
or an explicit novelty log. Hence:

  W1. TRUTH SIDECAR SCHEMA (all copied gyms; harness-side only):
      per-token kind lineage; per-tick situation type, situation
      instance id, regime class; encounter/tenure boundaries (G7);
      world-novelty log with referents and NOVELTY CLASS (new-kind /
      new-individual-of-known-kind / duplicate-respawn) per F-3;
      first-occurrence schedules. Serves K1, K2, K6, K21.
  W2. TRUE HIERARCHY: (a) emit the existing 2-level structure (GC
      sublabels, mule sub-kinds) as an explicit hierarchy sidecar
      with per-level shared vs divergent channel templates and
      separations in noise units, derived from the generative trait
      specs; (b) design ONE world with a true 3-level hierarchy
      (individual -> kind -> super-kind, per-level channel
      templates). Serves K7, K10 depth, K12, K17, K20; level-
      correctness scoring is otherwise impossible. LARGEST ITEM.
  W3. TRUE-DUPLICATE EVENT SIDECAR: typed log of duplicate-creating
      events (fuzzit respawns, lineage successions, scheduled
      re-encounters); generative object id per token is already
      unambiguous. Ensure >= 1 world supplies scheduled duplicate
      pressure at both tiers. Serves K14, K17.
  W4. REGIME SIDECAR + VARIANTS: per-tick regime class, schedule
      parameters, per-channel modulation magnitudes in noise units,
      visibility class (AMD DECISION 28 / SM-16), phase-independent
      control marker; >= 2 wall-size variants of the regime world
      (scaled shared-signature magnitude) for K26(iii). Serves K2,
      K18(iii), K24, K26.
  W5. SITUATION INSTANCES: extend GC (or add a world) with recurring
      NAMED situation instances carrying per-instance parameter
      offsets under shared type templates, with instance ids and
      first-occurrence schedule. Without this, K9's own-context
      recall (ruling #10's kitchen) is unscorable. Serves K9, K27.
  W6. LATE-SHARED CHANNEL PLANT: >= 1 channel per plant world,
      absent/divergent in the founding member, level-shared across
      subsequent members, onset tick recorded. Serves K13.
  W7. PARTIAL OCCLUSION: emit the degraded-channel list (already
      computed, currently discarded); verify occlusion sometimes
      strips individual-identifying channels while leaving
      kind-identifying ones, extend if not (else K8 is vacuous).
  W8. PAIR ORACLE + VACUOUSNESS FLAGS: harness-side module deriving,
      from generative specs, the pair classification (SAME-OBJECT /
      SAME-KIND-DISTINCT above-band / sub-band / UNRELATED) and
      per-object divergent-channel existence; emitted per run.
      Serves K15, K16, K17.
  W9. BASELINE TWINS: B-FLAT ablation build (abstraction + shadow
      monitors disabled), B-APP / B-PERS analysis baselines, wired
      for every world/seed under the determinism-twin discipline.
      Serves K19, K23-K25, K8.
  W10. LEARNER ARTIFACT SCHEMA: Lens B A1-A6 journals, Lens C 0.1
      structural-event taxonomy with boundary keys and provenance
      tags, prediction emission provenance, C7-extended alias
      events, per-window telemetry -- proven pure-logging by
      byte-identity twins before any wave.

Ordering note for R2: W1, W2(a), W9, W10 block the first wave (no
Tier-1 KPI is scorable without them); W2(b), W4-W6 block their
dedicated waves only; W3, W7, W8 are cheap derivations from state the
gyms already hold.
