# KPI Proposal -- Lens B: Abstraction Structure and Shadow-Monitor Behavior

Proposer role: KPI PROPOSER, Lens B, for the adversarial KPI charter
(mission-brief.md rule 2). Status: PROPOSAL. Nothing here is charter
until the adversarial workflow adopts it.

Sources used: mission-brief.md; emergent-concepts.tex as amended by
research/author-rulings.md; research/matching-clean-room/
architecture-spec.md; research/abstraction-mechanism-draft.md (cited
below as AMD, with its DECISION register); research/
shadow-monitor-merging-draft.md (cited as SMD, with its SM register);
the gym campaign's evidence base (experiments/gym-experiment/
final-report.md, cited as FR with its F-item numbers, and registry.md).

--------------------------------------------------------------------------
## 0. Conventions binding every KPI in this lens
--------------------------------------------------------------------------

NO TUNED THRESHOLDS. Every pass criterion below is one of exactly five
threshold-free forms:

  (T1) STRUCTURAL INVARIANT -- a property the theory itself declares
       exact (e.g. the Section-8 exactly-once rule of AMD); pass =
       zero violations in audited artifacts. An invariant is not a
       tuned cutoff: any nonzero violation count is a bookkeeping
       defect of the kind the AMD 7.3 record shows corrupts everything
       downstream.
  (T2) DECLARED-ALPHA BUDGET -- observed error counts tested against
       the error budget the design itself declares (SMD 2.9/SM-7:
       expected false structural verdicts <= monitors_opened x
       families_per_monitor x alpha, with alpha the ledger's reused
       lifetime false-split rate, alpha_e = 1e-3 in the measured
       record). Test: exact one-sided binomial/Poisson test at the
       conventional 0.05 significance level that the observed count
       does not exceed the declared budget.
  (T3) BASELINE COMPARISON -- against (a) the previous campaign's
       measured failure bands (FR, matched worlds and where possible
       matched seeds), (b) a trivial baseline computed on the same run
       (appearance-only k-means as in FR sec 1, permutation/marginal
       nulls for agreement scores), or (c) a flat-ontology ablation of
       the same build (abstraction and equivalence monitors disabled,
       all else identical).
  (T4) TREND TEST -- Mann-Kendall (or equivalent rank-based) trend
       test on a windowed statistic at the 0.05 level, direction
       stated per KPI; used wherever the claim is "does not
       accumulate", "does not collapse", or "improves with evidence".
  (T5) DERIVED-CLOCK CONSISTENCY -- observed latencies compared
       against the certification arithmetic the design itself derives
       (SMD 2.6/2.8 per-channel and pooled clocks under the
       implementation's LEDGERED null-scope choice, SM-3). The
       comparison quantity is the ratio observed/derived; pass forms
       are sign/rank tests on that ratio, never an absolute cutoff.
       If the implementation adopts reading (ii) or (iii) of SM-3,
       the derived clocks MUST be re-derived per SMD 2.5 before
       scoring; scoring reading-(i) clocks against a reading-(ii)
       build is a charter violation.

STATISTICAL CONVENTIONS. Minimum 4 seeds per world (matching the
prior campaign's seed matrix); "in every seed" means all seeds
individually, "across seeds" means a paired one-sided test (Wilcoxon
signed-rank or sign test) at 0.05. All counts of monitor events use
the R4-deduplicated event grain (the same grain the mechanisms
consume); wall-clock appears only in cost KPIs.

RUN ARTIFACTS REQUIRED (all KPIs in this lens are computable from
these; anything not listed here must not be needed):

  A1. Typed event journal: every nomination (pair ids, trigger:
      co-activation / near-spawn / split-child / tenure-runner-up),
      every monitor closure (verdict: consolidation / challenge-death
      / cross-fire / member-death / decay-retirement / starved-stream
      absorb, with terminal wealths, terminal band, per-channel
      certificate ledger), every structural edit (hoist, devolve,
      override birth/retire, adopt, evict, dissolve, merge, birth,
      split) with the channel sets moved and the journal inverse id.
  A2. Periodic ontology dumps: nodes with parent links, per-node
      materialized edge/channel lists with conjugate states,
      attendance, kind-level record store sizes; same for the context
      tier (aggregations, transforms, successor edges).
  A3. Commit log: per token/scene, committed node, winner and
      runner-up scores, reserved-hypothesis score.
  A4. Monitor state traces: per open monitor, wealth scalars, band
      accumulators, per-channel wealth snapshots at closure.
  A5. Ground-truth sidecar emitted by the gym (Section 1 below).
  A6. Cost trace: per-tick wall time, live monitor count, structure
      counts, cross-scoring evaluations per tick.

--------------------------------------------------------------------------
## 1. Ground truth the gyms MUST expose (per-KPI mapping in Section 2)
--------------------------------------------------------------------------

The prior campaign's gyms expose entity ids, kind labels, and
observer situation labels (FR sec 1). Lens B additionally requires,
as a machine-readable sidecar (one record per relevant event or per
generative object, never inferred by the analyst):

  G1. TRUE HIERARCHY: the generative hierarchy of the world --
      individuals, kinds, super-kinds (as many levels as the world
      actually has, including "one level" for flat worlds), and for
      EACH level the channel template: which feature / relationship /
      transform channels are level-shared (same generative
      parameters for all members) and which are individual-divergent
      (per-member parameters differing from the level template),
      with the generative separation recorded in units of the
      channel's declared noise scale. The separation-in-noise-units
      record is what lets auditors classify a channel or pair as
      above-band or sub-band by the design's own identity
      sd[d] = |mu_A - mu_B| / s (SMD 2.3) without inventing a
      threshold.
  G2. TRUE DUPLICATE EVENTS: every event after which two learner
      structures track one generative object (world-driven
      re-encounters, resampling, and any harness-forced churn
      splits), with the generative object id and the tick. The
      analyst maps learner structures to generative objects via the
      commit log (majority attribution over ground-truth entity ids);
      the gym's job is to make the generative object id per token
      unambiguous.
  G3. TRUE REGIME LABELS: per tick, the active regime (day/night
      phase etc.), the regime schedule parameters, and per channel
      whether the regime modulates it (and by how much, in noise
      units). Also the world's regime-visibility class per AMD
      DECISION 28 / SMD SM-16: whether the regime signature is
      carried by relational/transform channels (in-theory-visible) or
      only by scene-level channels (visible only under the SM-16
      amendment) -- KPIs must not penalize the build for blindness
      the theory declares.
  G4. TRUE SITUATION TYPES: per scene, the generative situation-type
      label and the situation-type template (shared relational
      channels across all types vs type-specific channels) -- the
      context-tier instance of G1.
  G5. PAIR CLASSIFICATION ORACLE (derived from G1-G4, emitted for
      audit convenience): for any pair of generative objects, the
      ground-truth class from {SAME-OBJECT (true duplicate),
      SAME-KIND-DISTINCT (siblings; per-channel shared/divergent
      split given), UNRELATED (no shared template channels beyond
      background)}, and per divergent channel whether the separation
      is above or below one predictive noise scale (the sub-band
      flag).
  G6. VACUOUSNESS FLAGS: for any generative object, whether it has
      ANY individual-divergent channel (used to define ground-truth
      vacuous children: a learner child mapped to an object with no
      divergent channels, or mapped to the same object as its
      parent's pooled population).
  G7. ENCOUNTER/TENURE BOUNDARIES as the world defines them (episode
      cuts, tenure ends), so evidence-supply arithmetic (SMD 2.7's
      conditional guarantee) is auditable when a KPI fails for
      starvation rather than mechanism reasons.

--------------------------------------------------------------------------
## 2. The KPIs
--------------------------------------------------------------------------

### Group A -- parents form exactly where warranted

KPI-B1. WARRANTED-PARENT FORMATION (kind recovery through hierarchy).
  DEFINITION: At end of run (and at windowed checkpoints), group
  leaf concepts by their topmost non-root ancestor; compute (a)
  kind-ARI: adjusted Rand index of this induced partition against
  ground-truth kinds (G1) over all committed instances (same
  construction as FR sec 1); (b) parent-recall: fraction of
  ground-truth kinds having >= 2 acquired individual concepts whose
  members ever co-activated (journal A1 -- the trigger's own
  eligibility condition, so the KPI does not demand formation the
  trigger's declared coverage limit excludes, AMD 3.2 / SMD SM-8)
  that end under a common parent.
  GROUND TRUTH: G1; commit log A3 for instance attribution; A1 for
  co-activation eligibility.
  PASS: (i) kind-ARI exceeds the appearance-only k-means baseline
  computed on the same run in every seed, and across seeds by paired
  one-sided test (T3b) -- the exact comparison the compliant build
  FAILED 4/4 (FR: 0.190-0.363 vs 0.558-0.592); (ii) kind-ARI
  exceeds the prior campaign's matched-world measured band in every
  seed (T3a); (iii) parent-recall = 1 for trigger-eligible kinds by
  end of run in every seed (ground-truth agreement); (iv) windowed
  kind-ARI shows no significant negative trend after warm-up (T4)
  -- the anti-collapse clause (the measured failure was a
  mid-run collapse, FR sec 2).

KPI-B2. SPURIOUS-PARENT PRECISION (no parent over unrelated kinds).
  DEFINITION: Map every formed parent to ground truth: a parent is
  CROSS-KIND-SPURIOUS if its child set's majority attributions span
  ground-truth objects/kinds classified UNRELATED (G5) and the
  parent corresponds to no true super-kind level (G1). Count
  cross-kind-spurious parent formations over the run (formations,
  not survivors: a spurious parent later dissolved still spent its
  budget).
  GROUND TRUTH: G1, G5; A1 hoist events; A3 attribution.
  PASS: observed cross-kind-spurious formations consistent with the
  declared alpha budget for structural verdicts (T2: <=
  monitors_opened x families_per_monitor x alpha_e in expectation,
  exact one-sided test at 0.05). Additionally, surviving
  cross-kind-spurious parents at end of run must be zero in every
  seed OR each survivor must carry a journaled pending-dissolution
  state whose evidence supply is demonstrably starved (G7 audit) --
  a conservative-residue report, not a silent pass.

KPI-B3. NO RUNAWAY KIND-STACKING.
  DEFINITION: (a) per lineage, hierarchy depth over time vs the
  ground-truth level count (G1); (b) rate of intermediate-parent
  creation (AMD 3.1 sibling-pair births) per window; (c) VACUOUS
  LEVELS: intermediate parents whose hoisted channel set is empty,
  or wholly duplicates an ancestor's channel set (a violation of the
  AMD 3.1 anti-stacking funding argument).
  GROUND TRUTH: G1 (true level count and per-level channel
  templates); A1, A2.
  PASS: (i) INVARIANT (T1): zero vacuous levels in any ontology
  dump -- every live intermediate parent holds a nonempty
  materialized channel set disjoint from every ancestor's; (ii)
  max depth per lineage <= true level count + 1 at end of run in
  every seed, where the +1 headroom is exactly the in-flight
  hoist-then-dissolve transient the design licenses (AMD Section 6)
  -- any deeper lineage must map to a journaled transient younger
  than its own certification clock (T5), else FAIL; (iii)
  intermediate-parent creation rate shows a significant negative
  trend after warm-up, or is zero throughout (T4).

### Group B -- inheritance correctness

KPI-B4. HOISTED STRUCTURE LIVES EXACTLY ONCE.
  DEFINITION: for every ground-truth level-shared channel of every
  realized lineage (G1), count the nodes in that lineage holding a
  materialized edge for that channel in each ontology dump.
  Lawful states: exactly one holder (the hoist target), or one
  holder plus children holding journaled OVERRIDE edges on that
  channel (the AMD 4.1 subtraction-form case). Unlawful: two
  non-override materializations in one lineage; a retired child copy
  still receiving sculpting or decay (A1 journal cross-check, AMD
  7.3 item 7); a channel counted twice for one observation
  (single-counting probe).
  GROUND TRUTH: G1; A1, A2; the AMD 7.3 invariant probe (flat
  recomputation vs incremental state) run at every dump.
  PASS: INVARIANT (T1): zero unlawful states and zero invariant-
  probe discrepancies across all dumps in all seeds. This KPI is
  deliberately absolute: the prior campaign's six audited
  bookkeeping defects (AMD 7.3) all lived exactly here.

KPI-B5. OVERRIDE FIDELITY (children carry only true overrides).
  DEFINITION: per learner child mapped to a generative object,
  compare its override channel set (A2) to the object's ground-truth
  individual-divergent channel set (G1/G5): per-child override
  precision and recall, aggregated per seed. Channels whose
  ground-truth separation is sub-noise (G1 separations) are excluded
  from the recall denominator (the theory declares them
  unresolvable, SMD 2.3 band-relative semantics) and from the
  precision numerator's error count only if journaled as churn
  artifacts inherited at birth (AMD 2.3's F13 caveat, pending
  DECISION 16 -- report separately either way).
  GROUND TRUTH: G1, G5 with separations in noise units; A2; A3
  attribution.
  PASS: (i) precision and recall each significantly exceed a
  cardinality-matched random-channel-assignment permutation baseline
  per seed (T3b); (ii) recall's windowed value shows a
  non-decreasing trend (T4) -- overrides are earned as evidence
  accrues, the AMD 4.4 construction; (iii) precision shows no
  significant negative trend (no override pollution from misrouted
  commits -- the AMD 4.2/DECISION 22 contamination face, which this
  KPI is the structural detector for).

KPI-B6. INHERITANCE TRANSFER (shared structure predicts for new
  members).
  DEFINITION: for each first-encounter of a new generative
  individual of an already-abstracted kind (G1, G2 event times),
  cumulative deduplicated log-loss of the learner's committed
  predictions over that individual's first k encounters (k = the
  world's own re-encounter supply, reported with the number),
  versus the same quantity from the flat-ontology ablation build on
  the identical world/seed (T3c).
  GROUND TRUTH: G1 (kind membership and templates), G2 (first-
  encounter times); A3; the ablation twin run.
  PASS: hierarchical build's cumulative log-loss on new-member
  early encounters is lower than the ablation's, paired per
  (seed, individual), one-sided Wilcoxon at 0.05 -- the vision's
  "transfer of inherited structure" made measurable; and the gap
  must appear in the FIRST-encounter window specifically (transfer,
  not eventual catch-up): same test restricted to encounter 1.

KPI-B7. RE-HOISTING RESPONSIVENESS (the hair example, AMD 7.1).
  DEFINITION: the gym plants at least one ground-truth LATE-SHARED
  channel per world: absent/divergent in the founding member,
  level-shared across all subsequent members (G1 marks the plant
  and its onset tick). Measure: whether the channel's placement
  flips to the parent with a founder override; flip latency in
  deduplicated observations of that channel since onset; and
  premature-hoist events (flips before the placement statistic P_c
  clears its self-measured band, from A4).
  GROUND TRUTH: G1 plant records; A1 hoist/override events; A4.
  PASS: (i) the flip occurs in every seed before end of run
  (ground-truth agreement), with the founder's override founded in
  the same journaled transaction family (AMD 7.1); (ii) INVARIANT
  (T1): zero premature flips (P_c below its band at flip time) --
  internal-consistency check, not a tuned bound; (iii) flip latency
  in observation counts is consistent across seeds and does not
  grow with total run length (rank correlation of latency with run
  length across variant-length runs not significantly positive) --
  evidence-priced, not schedule-priced.

### Group C -- consolidation and dissolution

KPI-B8. TRUE-DUPLICATE CONSOLIDATION WITHIN BOUNDED CERTIFICATION
  LATENCY.
  DEFINITION: for every ground-truth true-duplicate pair (G2/G5)
  that is nominated (A1) with both streams receiving events
  post-nomination: whether consolidation completes (full merge, or
  hoist followed by dissolution of both/all vacuous children) by
  end of run; completion latency measured in deduplicated
  per-channel events per stream since nomination; and the AGE
  regression: latency vs pair age at nomination.
  GROUND TRUTH: G2, G5; A1 nominations and closures; A4 wealth
  traces; G7 for starvation audits.
  PASS: (i) completion for ALL such pairs in every seed
  (ground-truth agreement; starved-stream pairs may instead reach
  the SM-22 reversible absorb -- counted as completion of the
  reversible stage, with the dissolution completion then tracked
  separately and reported); (ii) LATENCY BOUND (T5): the ratio of
  observed completion latency to the derived per-channel
  certification clock (SMD 2.8: ~t* events per exercised channel
  under the build's ledgered SM-3 reading) has median not
  significantly above 1 across pairs (one-sided sign test at 0.05)
  -- "bounded certification latency" means bounded by the design's
  own arithmetic, not by a chosen number; (iii) NO AGE WALL: rank
  correlation of latency with pair age at nomination not
  significantly positive (the F13 regression test -- the measured
  +44..+162-nat age-monotone wall must be absent from the firing
  path); (iv) the prior campaign's contrast stands: the matched
  mule/GC worlds' measured merge deficit (FR F13/F14: zero
  same-kind pooling, 4/4 seeds) is beaten by any nonzero
  completion, reported as the T3a contrast.

KPI-B9. SUB-KIND PAIRS MUST NOT MERGE.
  DEFINITION: for every nominated pair ground-truth-classified
  SAME-KIND-DISTINCT with at least one divergent channel above one
  predictive noise scale (G5 above-band flag): count destructive
  merges (full merge, or hoist followed by dissolution of a child
  whose ground truth carries above-band divergence). Also record
  the resolution reached (challenge death / hoist-with-DIVERGENT-
  overrides / open).
  GROUND TRUTH: G1, G5 with separations; A1.
  PASS: (i) destructive merges of above-band-distinct pairs
  consistent with the declared alpha budget (T2), with
  decay-confounded cases (SM-25: counterpart widened materially
  under neglect since nomination, from A4/A2) excluded from the
  numerator and reported separately -- the design declares that
  residue, so the charter must count it visibly rather than hide
  it either way; (ii) among such pairs reaching any closure, the
  modal closure in every seed is challenge-death or
  hoist-with-overrides, never consolidation (feeds KPI-B11's
  matrix); (iii) sub-band-only distinct pairs (all divergent
  channels below one noise scale) are EXCLUDED from (i)-(ii): the
  design declares they lawfully consolidate (SMD 2.3); they are
  counted in KPI-B11's matrix under their own ground-truth class
  so the band-relative semantics stays visible to the author, and
  their oscillation (if any) is caught by KPI-B12(iv).

KPI-B10. DISSOLUTION FIRES FOR VACUOUS CHILDREN, AND ONLY FOR THEM.
  DEFINITION: ground-truth VACUOUS children = learner children
  mapped to generative sources with no resolvable divergent channel
  from the parent's pooled population (G6). Measure (a) windowed
  count of live vacuous children; (b) dissolution recall: fraction
  of vacuous children dissolved (or SM-22-absorbed then dissolved)
  by end of run, given evidence supply (G7 starvation audit for
  exceptions); (c) false dissolutions: dissolution of children with
  ground-truth above-band divergent channels.
  GROUND TRUTH: G6, G5, G7; A1 dissolve events; A3 attribution.
  PASS: (i) live-vacuous-child count shows no significant positive
  trend after warm-up (T4) -- the anti-accumulation clause (the
  measured F11 shape: 9/12 reabsorbed wrongly, 2 at exactly-zero
  comparisons, must recur in NEITHER direction: no zero-evidence
  dissolutions, from the A1 record of the D_i / monitor evidence at
  fire time -- INVARIANT (T1): zero dissolutions with empty child
  record stores, AMD Section 6 pin); (ii) dissolution recall = 1 on
  non-starved vacuous children in every seed; (iii) false
  dissolutions consistent with the alpha budget (T2).

### Group D -- shadow-monitor verdict quality

KPI-B11. VERDICT CONFUSION MATRIX VS GROUND TRUTH.
  DEFINITION: every monitor closure and every structural birth/split
  (A1) is a row-event; columns are the fired verdict {birth, split,
  consolidation(full-merge), consolidation(hoist), dissolution,
  challenge-death, cross-fire/reassign, starved-absorb, decay-
  retirement, no-verdict(asymmetric-divergence, SMD 7.2)}; rows are
  the ground-truth class of the monitored object/pair at closure
  time: {SAME-OBJECT, SAME-KIND-DISTINCT(above-band),
  SAME-KIND-DISTINCT(sub-band-only), UNRELATED,
  TRUE-NEW-STRUCTURE-PRESENT (regime or novel entity, G2/G3),
  NO-CHANGE}. The theory-correct verdict map is fixed in the
  charter before runs (from AMD/SMD: SAME-OBJECT -> consolidation;
  above-band SAME-KIND -> challenge-death or hoist-with-overrides;
  UNRELATED -> no nomination survival to structural edit;
  TRUE-NEW -> birth/split; NO-CHANGE -> no fire; sub-band ->
  consolidation, lawfully).
  GROUND TRUTH: G1-G6 (the pair-classification oracle G5 is the
  workhorse); A1, A4.
  PASS: (i) for each ground-truth row with >= 5 closure events in
  a seed, the modal verdict is the theory-correct one, in every
  seed; (ii) each row's correct-verdict rate significantly exceeds
  the rate under a random permutation of verdict labels over
  closures (T3b, per seed); (iii) all DESTRUCTIVE off-diagonal
  cells (false merge, false dissolution, false split of SAME-
  OBJECT, false challenge-death of SAME-OBJECT excluding SM-25
  decay-confounded cases) jointly consistent with the declared
  alpha budget (T2); (iv) the named non-verdict states (hover-
  forever, asymmetric divergence) are reported with counts and
  evidence-supply audits (G7) -- unresolved is conservative, not a
  fail, but silent unresolved is a charter violation.

KPI-B12. FALSE-FIRE RATE VS DECLARED ALPHA.
  DEFINITION: per firing family (identity/split fires; equivalence
  consolidation fires; distinctness/challenge-death fires; birth-
  direction fires; early-hoist fires if the PENDING SM-11 path is
  ever enabled -- ledger-gated), the count of fires adjudicated
  FALSE against ground truth (fired while the family's own null was
  true in the world: split/birth fired with NO-CHANGE ground truth
  (G2/G3); consolidation fired on above-band-distinct (G5);
  challenge-death fired on SAME-OBJECT with both streams live and
  no SM-25 confound), divided by monitors opened in that family.
  Also (iv) OSCILLATION AUDIT: per pair, count of alternating
  split/consolidate verdicts on the same ground-truth-stationary
  pair (the SMD 2.9/SM-24 cycle); classify by the build's ledgered
  SM-24 choice.
  GROUND TRUTH: G2, G3, G5; A1, A4; the modification ledger for
  SM-3/SM-24/SM-26 choices (the budget arithmetic depends on them).
  PASS: (i) per family, observed false-fire count consistent with
  monitors_opened x alpha_e (T2, exact one-sided test) -- under
  SM-26(b) geometric damping the budget is the declared 2 alpha_e
  per pair lifetime, tested accordingly; (ii) the LIFETIME
  accumulation clause: cumulative false destructive verdicts over
  the whole run must not exceed the declared lifetime budget
  arithmetic of the ledgered SM-26 choice (T2) -- if no damping
  choice was ledgered, the linear accumulation must itself be
  reported as the declared semantics (SMD SM-26), and the KPI
  scores against that declared line; (iii) under-firing check:
  TRUE-NEW-STRUCTURE events (G3 regime onsets, G2 novel entities)
  with adequate evidence supply (G7) that never fire any monitor
  are counted as misses and must be zero in every seed for
  in-theory-visible signatures (G3 visibility class) -- blindness
  the theory declares (scene-only regimes without SM-16) is
  excluded and reported; (iv) stationary-pair oscillation cycles:
  zero under a ledgered SM-24(a) build (its own exclusion-by-
  construction claim, T1); under SM-24(c), cycles are lawful but
  must be journaled and their period must match the derived
  arithmetic (T5).

KPI-B13. MONITOR COST BOUNDS.
  DEFINITION: (a) spawn accounting: monitors opened per
  co-activation event; (b) live monitor census over time, split
  into CONSOLIDATING population (pairs that eventually close with
  consolidation/absorb) and PERMANENT-RUNNER-UP residue (SMD
  SM-26); (c) per-event update cost: wealth scalars and channel
  certificates touched per scored event (A6), and cross-scoring
  structure evaluations per tick; (d) throughput: wall time per
  tick vs cumulative structure + monitor mass.
  GROUND TRUTH: none beyond A1/A6 and G5 (to classify the
  permanent-runner-up residue against the true count of
  persistently confusable distinct pairs).
  PASS: (i) INVARIANT (T1): spawn <= 1 pair per co-activation
  event (top-two-only, SM-8) and per-monitor state within the
  SMD 2.9 declared inventory (twelve pair-level wealth scalars +
  per-exercised-channel state + band accumulators + provenance) --
  zero violations; (ii) live monitors in the consolidating
  population show a significant negative trend after the
  consolidation wave (T4: the storm consumes its own fuel, SMD
  7.3); (iii) permanent-runner-up residue is bounded by the world:
  its count shows no significant positive trend after all
  ground-truth distinct pairs are discovered, and its ratio to the
  ground-truth count of co-activating distinct pairs (G5) does not
  grow with run length (T4); (iv) throughput: the ratio of
  last-decile to first-decile wall-time-per-tick must be
  significantly smaller than the prior campaign's measured
  degradation ratio on matched worlds (FR F7/F8: 27.8 -> 3.4
  ticks/s, ~8x) (T3a), and after structure counts stabilize the
  per-tick cost trend slope is not significantly positive (T4).

### Group E -- context-tier equivalents

KPI-B14. SITUATION-KIND FORMATION AND BLOB CONSOLIDATION.
  DEFINITION: in the returning-member world (the FR F1 accretion
  world, copied): (a) context-ARI of committed scenes vs
  ground-truth situation types (G4), windowed; (b) live root/blob
  context count per true situation type over time; (c) existence
  and content of situation-kind parents: hoisted channel set vs the
  ground-truth cross-type shared relational template (G4).
  GROUND TRUTH: G4; A1, A2 (context tier), A3 scene commits.
  PASS: (i) context-ARI exceeds the prior campaign's matched
  measured band (context ARI 0.000; re-match consistency
  0.176-0.56) in every seed (T3a), and exceeds a scene-feature
  k-means baseline on the same run across seeds (T3b); (ii)
  live-context-per-true-type count shows no significant positive
  trend after warm-up (T4) -- the anti-accretion clause against
  the measured 33-44 -> 79 monotone growth; (iii) at least one
  situation-kind forms per world with >= 2 trigger-eligible
  context children (ground-truth agreement, eligibility from A1 as
  in KPI-B1), and its hoisted channels' precision/recall against
  the G4 shared template each beat the cardinality-matched
  permutation baseline (T3b); (iv) context consolidation events
  > 0 in every seed (the measured record is literally zero merges
  ever -- T3a contrast), with true-duplicate blob pairs completing
  per KPI-B8's latency form read one tier up.

KPI-B15. REGIME-CONTEXT BIRTH VIA THE DIVERGENCE DIRECTION.
  DEFINITION: in a regime world with ground-truth schedule (G3,
  the day/night family): (a) whether a distinct context node is
  born for each in-theory-visible regime (G3 visibility class),
  and by which route (birth-direction monitor fire vs flat argmax
  -- from A1); (b) birth latency in regime cycles from regime
  onset; (c) post-birth regime prediction: absolute prediction
  success on regime-modulated channels before vs after birth, and
  vs the phase-independent control channels; (d) wall
  independence: across world variants with scaled shared-signature
  magnitude (the gym must provide >= 2 variants, G3 records the
  wall size), the latency-vs-wall-size relation.
  GROUND TRUTH: G3 (labels, schedule, modulated channels,
  visibility class, wall-size variants); A1, A3, A4 (wealth
  traces showing the pre-fire accumulation).
  PASS: (i) birth occurs in every seed for every in-theory-visible
  regime (ground-truth agreement; the flat-comparison contrast --
  measured NO seed ever, stable to 50k ticks -- reported as T3a);
  (ii) latency: observed latency in cycles has median ratio to the
  derived supply arithmetic (SMD 4.4-4.5 under the build's
  ledgered record basis, AMD DECISION 23) not significantly above
  1 (T5) -- and the prototype's measured ~2-cycle order (FR F1
  PROTOTYPE NOTE; SMD 4.3) stands as the T3a reference; (iii)
  WALL CANCELLATION: rank correlation of birth latency with
  shared-signature magnitude across variants not significantly
  positive (the shared-evidence-cancellation property, SMD 4.2,
  tested rather than assumed); (iv) prediction recovery: post-birth
  success on regime-modulated channels significantly exceeds the
  pre-birth pooled value (paired per seed, T3) and is not
  significantly below the phase-independent control's success --
  closing the measured 0.17-0.31 deficit is the point; (v) the
  born pair is then HELD APART per KPI-B9 read one tier up
  (day/night must not re-merge; SMD 4.4 Phase 2), with any
  situation-kind above them scored by KPI-B14(iii).

KPI-B16. NO SERIAL MONOPOLY; DEPOSED CONTEXTS WIN AGAIN.
  DEFINITION: in the episode-cut world (the FR monopoly face): (a)
  windowed commit share of the top context and windowed commit
  purity vs ground-truth situation types (G4); (b) predecessor
  recovery: after each deposition event (A1: newborn takes over),
  the deposed context's re-match rate on later scenes whose ground
  truth matches its majority situation type, measured before and
  after the pair's hoist event; (c) time from deposition to the
  near-spawn nomination and to the hoist (A1).
  GROUND TRUTH: G4; A1, A3.
  PASS: (i) windowed commit purity vs situation types
  significantly exceeds the measured monopoly band (~0.2) in every
  seed (T3a); (ii) predecessor re-match rate on ground-truth-
  matching scenes after the pair's hoist is significantly above
  zero (exact binomial; the measured record is "never matches
  again" = 0) AND significantly above its own pre-hoist rate
  (paired, one-sided) -- the factorization-cancellation mechanism
  (AMD 10.8 item 2) tested at the behavioral level; (iii) the
  monopoly interval (deposition to hoist) has median ratio to the
  derived nomination + certification arithmetic not significantly
  above 1 (T5) -- the design concedes monopoly persists until the
  flip (AMD 10.8 item 2, "timing, scoped honestly"); the KPI holds
  it to its own clock.

--------------------------------------------------------------------------
## 3. Scoring discipline and known dependency traps (for the charter)
--------------------------------------------------------------------------

1. LEDGER COUPLING. Several pass criteria (KPI-B8 ii, B11 iii, B12,
   B15 ii, B16 iii) are parameterized by the build's ledgered
   decision-register fillings (SM-3 null scope, SM-24 coherence,
   SM-26 damping, AMD DECISION 23 record basis). The charter must
   freeze those fillings (modification-ledger.md) BEFORE waves run,
   and any change re-derives the affected clocks (Convention T5).
2. EVIDENCE-SUPPLY EXCUSES ARE AUDITED, NOT ASSUMED. Wherever a KPI
   admits a starvation exception (B2, B8, B10, B11 iv), the
   exception requires a G7-based audit showing the deduplicated
   event supply was below the derived requirement -- the SMD 2.7
   conditional guarantee made checkable. An un-audited exception is
   a FAIL.
3. VISIBILITY SCOPING. KPIs never penalize declared blindness
   (scene-only regimes without SM-16; never-co-activating kinds
   under DECISION 19's accepted limit) -- but every such scoped-out
   case must be counted and reported, because the author's decision
   registers need the magnitudes.
4. BASELINE TWINS. The flat-ontology ablation (T3c) and the trivial
   clusterers (T3b) run on identical worlds and seeds, under the
   prior campaign's determinism conventions (PYTHONHASHSEED=0,
   seeded runs, hash-compared twins).
5. DOUBLE-COUNTING GUARD FOR THE CHARTER ITSELF: KPI-B9(iii) sends
   sub-band pairs to KPI-B11; KPI-B15(v) sends the born pair to
   KPI-B9; these cross-references are single-scored at the
   receiving KPI to keep pass/fail counts non-duplicated.
