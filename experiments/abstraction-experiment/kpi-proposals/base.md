# KPI Proposal -- Lens A: Base Acquisition and Matching, Hierarchy-Aware

2026-08-04. KPI PROPOSER, Lens A. Input to the adversarial KPI charter
(mission-brief rule 2). Covers: concept and context acquisition from an
empty ontology (creation tracks true novelty; no collapse; no explosion
against proper denominators); matching purity and re-match consistency
at BOTH the individual and kind levels once a hierarchy exists
(level-correctness defined measurably); and context matching including
regime contexts (the day/night class). Every KPI gives (1) a measurable
definition computable from run artifacts, (2) the ground truth the gym
must expose to the harness (never to the learner), and (3) a
threshold-free pass criterion. No tuned cutoffs anywhere; the only
constants are statistical-significance conventions (0.05, one-sided
where the direction is pre-registered) and ground-truth-derived or
theory-owned comparators.

Sources read: mission-brief.md; emergent-concepts.tex + author-rulings
(esp. ruling #5 inheritance, #10 "recognition returns the most specific
Context node the evidence supports", #12 reserved-mass matching, #13
monitors); research/matching-clean-room/architecture-spec.md;
research/abstraction-mechanism-draft.md (esp. 4.1-4.3 effective
structure and update landing, 4.2 best-level emergence + DECISION 22
attendance-prior hole, 5.1-5.3 fresh-child ladder / "kinds win
glimpses, children are born from records" / adoption-eviction, 10.4-10.6
context tier); research/shadow-monitor-merging-draft.md (merge/hoist
verdicts, birth direction); experiments/gym-experiment/final-report.md
and registry.md (prior evidence base and proven metric machinery).

--------------------------------------------------------------------------
## 0. Carry-over ledger: previous campaign's metric definitions
--------------------------------------------------------------------------

These carry over UNCHANGED (proven machinery in
experiments/gym-experiment/src/analysis.py; copy, never modify, the
original):

C1. MAJORITY-LABEL PURITY and INVERSE PURITY of an instance->node
    clustering (analysis.py _purity/_cluster_stats). Purity maps each
    learner node to its majority ground-truth class; inverse purity
    maps each class to its majority node. Used here per level via the
    projections of Section 1. The "majority" (>1/2) convention is the
    same standard majority-label mapping the previous campaign proved,
    not a tuned constant.

C2. ARI (adjusted Rand index) computation, and its role split:
    concept-tier ARI vs true kinds is a headline quantity ONLY in
    comparison to the appearance-only k-means baseline; context-tier
    ARI vs observer-labeled situation types is DESCRIPTIVE ONLY (author
    directive 6 of the previous campaign, carried over verbatim --
    context-tier pass/fail never rests on observer-label agreement).

C3. APPEARANCE-ONLY K-MEANS BASELINE (analysis.py
    appearance_only_baseline): k-means over raw truth feature vectors,
    same purity/ARI treatment, k set from ground truth. This is the
    baseline the flat build FAILED on all four GC seeds (ARI
    0.190-0.363 vs 0.558-0.592) -- the single most important carry-over,
    because the abstraction tier's central promise is to reverse it.

C4. INDIVIDUALS-ATTENDED DENOMINATORS: explosion is judged against
    distinct-individuals-attended (previous campaign: concepts /
    distinct individuals 0.001-0.002 = OK), never against raw tick
    counts. Carried over for the leaf tier and EXTENDED (Section 1)
    with a distinct-kinds-attended denominator for the parent tier.

C5. CHANNEL-MATCHED PERSISTENCE BASELINES (analysis.py
    persistence_baseline) and the emission-coverage-aware PREDICTION
    verdict (R9-AN3-1): carried over unchanged for the prediction lens;
    referenced by this lens only in KPI-A7's descriptive tie-in. Not
    duplicated here.

C6. EXACT CONDITIONAL POISSON RATE TEST for "rate falls" clauses
    (R9-AN2-1): comparing event counts in two exposure windows via the
    exact binomial conditional test at the conventional 0.05 level.
    Carried over WITH the AN-2b correction the previous campaign left
    open: the power guard must require that a passing outcome is
    reachable, i.e. P(X <= 1) < 0.05 under the null at the observed
    total (n >= 7 at equal exposures); below that mass the clause
    reports UNDERPOWERED, never PASS or FAIL.

C7. ALIAS RESOLUTION through structural events (analysis.py
    _alias_resolver): node ids are resolved through merges before any
    clustering statistic. EXTENDED here (Section 1) to the new event
    species: dissolution aliases child -> parent; adoption and eviction
    preserve identity (no alias); hoist creates a new parent id (no
    alias). The extension is mechanical, not a redefinition.

C8. RE-ENCOUNTER RECALL instrument (mule absence gym convention):
    novelty wins on re-encounters of known individuals, previously
    reported as a count (0/155). Carried over, now stated as a trend
    test (KPI-A4a) so it is threshold-free at any scale.

C9. Reporting conventions: windowed metrics per 1000 ticks + cumulative;
    deterministic seeded runs; all statistics recomputable by an
    auditor from events.jsonl / truth.jsonl / ontology.json alone.

--------------------------------------------------------------------------
## 1. New shared definitions (used by several KPIs)
--------------------------------------------------------------------------

These are definitions, not mechanisms; they live in the harness /
analysis code and touch nothing the learner sees.

D-GRAIN (ground-truth grain of a learner node). After alias resolution
(C7 extended), for each node N with at least one committed instance
token, over N's committed tokens:
  s_ind(N) = max over individuals i of share of N's commits from i
  s_kind(N) = max over kinds K of share of N's commits from K
N is INDIVIDUAL-GRAIN iff s_ind(N) > 1/2 (majority convention, C1);
else KIND-GRAIN iff s_kind(N) > 1/2; else MIXED (reported, counts
against purity KPIs naturally). The same definition applies one tier
up to context nodes with "individual" = ground-truth situation
INSTANCE and "kind" = situation TYPE.
Structural level (leaf / parent / root, from the ontology dump's
parent links) is reported ALONGSIDE grain as the diagnostic
STRUCTURAL-GRAIN AGREEMENT: fraction of parents that are kind-grain
and leaves that are individual-grain. Grain (ground-truth-derived) --
not structural position -- is what level-correctness KPIs score, so a
hierarchy is never rewarded for merely existing.

D-LINEAGE (hierarchy projection). proj_kind(N) = the highest
alias-resolved ancestor of N (inclusive) that is kind-grain for some
kind; if none exists, proj_kind(N) = N's root ancestor. proj_root(N) =
N's root ancestor. Projections are computed from the ontology dump's
parent links at analysis time, using the lineage AT COMMIT TIME logged
in events.jsonl for time-resolved variants.

D-FAM (familiarity, harness-side only).
  - An INDIVIDUAL is FAMILIAR at tick t iff it was attended in at
    least one prior encounter that has CLOSED (encounter boundaries
    from the gym's ground-truth attendance/absence segmentation; the
    close requirement exists because the theory births children only
    at encounter close, draft 5.2 -- before that, the theory itself
    says the correct landing is the kind).
  - A KIND is FAMILIAR at tick t iff at least 2 distinct individuals
    of that kind were previously familiar. The constant 2 is
    theory-owned, not tuned: a parent can first exist only over a
    pair (draft 2.x founding, 3.1 pair admissibility).
  - Same definitions one tier up for situation instances and types.

D-LEVEL-CORRECT (the measurable level-correctness the lens asks for).
For an attended-instance commit of token t to alias-resolved node N:
  L-IND (known individual lands on its own child concept): t belongs
  to familiar individual i, and (a) N is i's OWN node -- the modal
  alias-resolved node of i's prior commits, or a descendant of it
  founded from i's records (the birth event's founding track belongs
  to i in ground truth) -- AND (b) s_ind(N)'s majority individual is i
  (end-of-run evaluation).
  L-KIND (new instance of a known kind lands at the kind level): t
  belongs to an UNFAMILIAR individual of FAMILIAR kind K, and N
  satisfies: majority kind of N is K, AND N is not individual-grain
  for any individual j != i. Landing via the fresh-child-of-P rung
  where P's majority kind is K also counts L-KIND (a new child for a
  new individual is the correct encounter-close outcome, draft 5.2).
  MISROUTE (the DECISION-22 trap signature): t of an unfamiliar
  individual commits to a node that is individual-grain for some
  j != i -- another individual's store is being contaminated.
Context-tier analogs L-CTX-OWN and L-CTX-KIND follow ruling #10
("recognition returns the most specific Context node the evidence
supports") with instance/type in place of individual/kind.

D-PERM (chance baseline for landing rates). The permutation baseline
for any landing-rate KPI: hold the set of commit events fixed;
redraw each commit's target node from the multinomial over nodes
weighted by their commit frequencies within the same 1000-tick window
(attendance-weighted chance); recompute the rate; 10,000 draws, fixed
seed. A rate "exceeds chance" iff its observed value exceeds the
permutation distribution's 95th percentile (one-sided p < 0.05).

D-TREND (threshold-free trend clauses). "Rate falls": C6 exact
conditional Poisson test, first quarter vs last quarter of the run
(or first vs last half where events are sparse), one-sided, 0.05,
with the corrected power guard. "Fraction does not decline /
improves": one-sided two-proportion exact test (Fisher) between first
and last quarters, or Mann-Kendall over windowed values where the
quantity is real-valued; 0.05, direction pre-registered per KPI.

PRECONDITION RULE (hierarchy existence). KPIs marked [H] score
level-correctness "once a hierarchy exists": their clauses are
evaluated over the sub-run during which at least one kind-grain
parent exists for the relevant kind (concept tier) or type (context
tier). If that sub-run is empty, the KPI reports PRECONDITION-EMPTY
-- a failure attributed to the abstraction-formation lens, not judged
here (no silent pass, no double-counted fail).

--------------------------------------------------------------------------
## 2. Ground truth and artifacts the gym/harness must expose
--------------------------------------------------------------------------

Ground truth (harness-side only, never visible to the learner):
G1. Per attended object per tick: true individual id, true kind id.
G2. Attendance ledgers: first-attendance tick per individual and per
    kind; distinct-individuals-attended(t) and
    distinct-kinds-attended(t); per-individual encounter segmentation
    (attended spans separated by absence).
G3. Planted novelty schedule: arrival tick of every late-arriving kind
    and individual (at least one late kind per gym, per the previous
    campaign's spinner-stress convention).
G4. Per tick: situation type, situation instance id, and REGIME CLASS
    (the day/night phase label, plus the phase-INDEPENDENT control
    kind marker so regime KPIs can use the patroller-style control).
G5. First-occurrence schedule for situation types, instances, and
    regime classes.

Run artifacts (events.jsonl additions this campaign must log):
A1. Per commit: tick, track/token id, committed node id, the node's
    parent chain at commit time, and WHICH argmax rung won (existing
    node / fresh-child-of-P with P's id / new root).
A2. Every structural event with ids: hoist (parent founded, over which
    children), adoption, eviction, dissolution, merge, bifurcation --
    enough for the C7-extended alias resolver and D-LINEAGE.
A3. Concept-tier encounter-close arbitration events (which of child /
    kind / fresh-child won, over which record) and the context-tier
    tenure-close analogs.
A4. Per tick: committed context id and its parent chain.

--------------------------------------------------------------------------
## 3. The KPIs
--------------------------------------------------------------------------

### KPI-A1: Concept creation tracks true novelty

DEFINITION. Three computable quantities from events.jsonl + G2/G3:
(a) BIRTH-NOVELTY COINCIDENCE: fraction of concept-birth events
    (new-root wins and fresh-child wins, A1) whose founding token's
    individual has first-attendance (G2) within the same encounter.
(b) NOVELTY CAPTURE: fraction of true first encounters (new
    individual, and separately new kind) that produce either a birth
    or a level-correct kind landing (L-KIND) by that encounter's
    close.
(c) LATE-NOVELTY ACQUISITION: for each planted late arrival (G3), the
    latency from arrival to the first birth or L-KIND landing serving
    it, and whether its structure is individual-pure/kind-pure at
    end of run.
GROUND TRUTH NEEDED: G1, G2, G3; artifacts A1, A3.
PASS CRITERION (threshold-free):
(i)  Coincidence rate (a) exceeds the D-PERM-style time-permutation
     baseline (birth ticks permuted over attended ticks, 10k draws,
     p < 0.05) -- births align with genuine novelty, not with noise.
(ii) Every planted late kind is served within its FIRST closed
     encounter (ground-truth agreement, binary per plant; the
     previous campaign's proven property, kept as-is).
(iii) Concept birth rate falls: D-TREND Poisson clause (C6, with the
     AN-2b-corrected power guard).

### KPI-A2: No collapse, level-aware

DEFINITION. From commits + D-LINEAGE:
(a) TOP-LINEAGE SHARE: the largest share of all commits carried by a
    single root lineage (proj_root), compared to the largest share of
    attended tokens carried by any single ground-truth kind (the
    ground-truth comparator -- what a faithful ontology of this world
    would maximally concentrate).
(b) KIND-PROJECTION SPREAD: number of distinct kind-grain lineages
    receiving commits vs number of distinct kinds attended.
Context-tier analog: top context lineage share of tenures vs top
situation type share of ticks.
GROUND TRUTH NEEDED: G1, G2, G4; artifacts A1, A2, A4.
PASS CRITERION. One-sided exact binomial comparison: the top-lineage
commit share must NOT significantly exceed the ground-truth top-kind
token share (p < 0.05 on the excess); and at least two kind-grain
lineages exist whenever at least two kinds are familiar (ground-truth
agreement). No tuned share cutoff: the comparator is the world's own
kind marginal.

### KPI-A3: No explosion, proper denominators, both tiers

DEFINITION. Windowed and cumulative, from ontology dumps + G2:
(a) leaf/individual-grain concepts per distinct individual attended
    (C4, unchanged);
(b) kind-grain (parent) concepts per distinct kind attended (the NEW
    hierarchy-aware denominator);
(c) live ROOT concepts over time (adoption should sweep roots under
    parents as the hierarchy forms, draft 5.3);
(d) context tier: root contexts per distinct situation type attended
    and child contexts per distinct situation instance attended.
GROUND TRUTH NEEDED: G2, G4, G5; artifacts A1, A2, A4, ontology dumps.
PASS CRITERION.
(i)  Creation rate falls, per tier and per species (root births,
     fresh-child births, context births): D-TREND Poisson clause.
(ii) Each ratio trajectory (a), (b), (d) is non-increasing late-run:
     Mann-Kendall one-sided over windowed values, p < 0.05, or flat
     within its own null (no significant increasing trend).
(iii) Root-concept count (c) does not grow in the last half while
     individuals of familiar kinds keep arriving (one-sided trend
     test) -- adoption is doing its sweeping job.
No count cutoffs anywhere; denominators and trends carry the verdict.

### KPI-A4 [H]: Individual-level match purity and re-match consistency

DEFINITION. Over commits of FAMILIAR individuals (D-FAM), alias-
resolved (C7):
(a) RE-ENCOUNTER RECALL: novelty-win rate (new-root or fresh-child
    rung winning) on re-encounter first-ticks of familiar individuals
    (C8).
(b) OWN-NODE LANDING RATE: fraction of familiar-individual commits
    that are L-IND (D-LEVEL-CORRECT) -- the "known individual lands
    on its own child concept" clause, stated measurably.
(c) INDIVIDUAL PURITY: C1 purity/inverse purity of the familiar-
    commit -> node clustering vs true individuals, windowed.
(d) MODAL-NODE CONSISTENCY: per individual, fraction of its commits
    landing on its modal node (its re-match consistency), reported
    with the distribution over individuals.
GROUND TRUTH NEEDED: G1, G2; artifacts A1, A2, A3.
PASS CRITERION.
(i)  Re-encounter novelty-win rate falls to statistical zero: last
     half vs first half, one-sided exact test (C6 form); and the
     last-quarter rate is consistent with zero (its one-sided 95%
     upper bound excludes the first-quarter rate).
(ii) L-IND rate (b) exceeds the D-PERM attendance-weighted chance
     baseline (p < 0.05) AND does not decline over the run (D-TREND).
(iii) Individual purity (c) is non-decreasing over windows
     (Mann-Kendall, one-sided) -- stability of the individual spine,
     the previous campaign's proven clause restated as a trend.

### KPI-A5 [H]: Kind-level landing for novel instances (level-correctness)

DEFINITION. Over first-glimpse commits of UNFAMILIAR individuals of
FAMILIAR kinds (D-FAM):
(a) L-KIND RATE: fraction that are L-KIND (land at a kind-grain node
    of the right kind, or win the fresh-child rung under such a
    node).
(b) MISROUTE RATE: fraction that are MISROUTE (land on another
    individual's individual-grain node) -- the measurable signature
    of the draft's DECISION-22 attendance-prior bootstrap trap (4.2),
    logged so the charter can see whether the trap is real.
(c) WRONG-KIND RATE: fraction landing anywhere in a lineage whose
    majority kind differs from the token's true kind.
(d) ENCOUNTER-CLOSE RESOLUTION: of those unfamiliar individuals, the
    fraction whose encounter-close arbitration (A3) resolves to a
    fresh child or an own node that is individual-pure for them at
    end of run ("kinds win glimpses, children are born from
    records", draft 5.2, stated as a measurement).
GROUND TRUTH NEEDED: G1, G2; artifacts A1, A2, A3.
PASS CRITERION.
(i)  L-KIND rate exceeds the D-PERM chance baseline (p < 0.05).
(ii) L-KIND rate significantly exceeds MISROUTE rate (one-sided
     two-proportion exact test, p < 0.05), and MISROUTE rate is not
     increasing over the run (D-TREND) -- an increasing misroute
     trend is the bootstrap trap's self-sustaining signature and
     fails this clause even at low absolute rates.
(iii) WRONG-KIND landings fall over the run (D-TREND Poisson clause
     on their counts).
(iv) Among closed encounters of unfamiliar individuals, resolution
     (d) improves or holds from first to last quarter (one-sided
     exact test).

### KPI-A6 [H]: Kind recovery beats the appearance baseline after
### hierarchy projection

DEFINITION. The previous campaign's headline failure, restated
hierarchy-aware. Compute the commit -> proj_kind(N) clustering
(D-LINEAGE) over all attended-instance commits; C1/C2 purity and ARI
vs true kinds; compare against (a) the appearance-only k-means
baseline (C3, unchanged) and (b) the UNPROJECTED (flat, committed-
node) clustering's ARI -- the internal baseline showing the hierarchy
helps rather than harms.
GROUND TRUTH NEEDED: G1; artifacts A1, A2, ontology dumps; C3
baseline machinery.
PASS CRITERION.
(i)  Projected kind-ARI > appearance-only k-means ARI on the same
     run, with significance by bootstrap resampling of commit tokens
     (10k resamples, one-sided p < 0.05), AND the sign consistent
     across all seeds run (>= 3 seeds; sign test).
(ii) Projected kind-ARI >= unprojected ARI (one-sided bootstrap,
     p < 0.05 for strict improvement claims; equality acceptable --
     the clause fails only if projection significantly DEGRADES).
(iii) Inverse purity at the kind projection does not decline over
     windows (D-TREND) -- same-kind duplicate mass is being absorbed
     by the hierarchy rather than accumulating (the F13/F14 wound
     this campaign's mechanisms exist to close).

### KPI-A7: Context acquisition tracks situation novelty; regime
### contexts get born

DEFINITION. Context-tier analog of A1 plus the day/night class:
(a) CONTEXT BIRTH-NOVELTY COINCIDENCE: fraction of context births
    within one tenure of a ground-truth first occurrence (G5) of a
    situation type, instance, or regime class.
(b) REGIME ASSOCIATION: mutual information (or chi-square statistic)
    between the committed context lineage (proj_root of A4's context
    commit) and the ground-truth regime class over ticks, last
    quarter of the run.
(c) CONTEXT BIRTH RATE over time; live context counts vs the A3(d)
    denominators.
(d) DESCRIPTIVE ONLY (C2): ARI of tick -> context vs observer-labeled
    situation types. Reported, never judged.
GROUND TRUTH NEEDED: G4, G5; artifacts A1, A2, A4.
PASS CRITERION.
(i)  Regime association (b) is significant against a within-run
     permutation of regime labels over ticks (block-permutation
     preserving phase run-lengths, 10k draws, p < 0.05). The flat
     build measured context-phase ARI 0.000-0.027 -- it FAILS this
     test -- so the clause is known to be discriminative, and passing
     it is exactly the day/night wall coming down.
(ii) Context birth-novelty coincidence (a) beats its time-permutation
     baseline (p < 0.05).
(iii) Context birth rate falls (D-TREND Poisson clause) -- the
     previous campaign's statistically confirmed "detector fires not
     falling" failure, inverted into the pass clause.
NOTE: the author's directive-6 criterion (context-conditioned
PREDICTION improvement, judged with C5 channel-matched persistence)
is the province of the prediction lens; this KPI covers the matching/
acquisition face only, and the charter should require BOTH.

### KPI-A8 [H]: Context re-match consistency and level-correctness
### (re-match as themselves; new instance of a known type lands at
### the situation-kind)

DEFINITION. Over context tenures, alias-resolved:
(a) OWN-CONTEXT RECALL (L-CTX-OWN): for recurrences of a known
    situation INSTANCE (G4: same instance id, previously visited in
    a closed tenure), the fraction of tenures committed to that
    instance's modal context node -- ruling #10's "walking into MY
    unchanged kitchen re-matches my-kitchen", measured.
(b) TYPE-LEVEL LANDING (L-CTX-KIND): for FIRST visits to a new
    instance of a FAMILIAR situation type, the fraction landing at a
    kind-grain context of the right type (or its fresh-child rung),
    not at another instance's own context.
(c) SUBTREE vs EXACT-NODE consistency: (a) recomputed at proj_root --
    the gap between them is the level-attribution diagnostic.
(d) MONOPOLY GUARD (round-6 lesson, carried over): all clauses of
    this KPI are evaluated jointly with KPI-A7(i); consistency
    numbers computed while a single context monopolizes commits are
    reported but marked TRIVIAL and cannot pass (the OW serial-blob
    false positive: 0.93-1.00 "consistency" under monopoly).
GROUND TRUTH NEEDED: G4, G5; artifacts A2, A4, and tenure-close
events (A3 context analog).
PASS CRITERION.
(i)  Own-context recall (a) exceeds the D-PERM chance baseline
     (p < 0.05) and is non-decreasing over the run (D-TREND).
(ii) Type-level landing rate (b) exceeds its D-PERM baseline
     (p < 0.05), and its MISROUTE analog (landing on another
     instance's own context) is not increasing (D-TREND).
(iii) Clauses (i)-(ii) count only under the monopoly guard (d), i.e.
     KPI-A7(i) must hold in the same window.

--------------------------------------------------------------------------
## 4. Cross-KPI notes for the charter
--------------------------------------------------------------------------

N1. Attribution discipline (carried over from the previous campaign):
    a KPI failure must be attributed implementation-bug vs
    architecture before it counts against the theory; bugs are fixed
    and re-run first (mission-brief rules 3-6).
N2. The [H] precondition rule routes "no hierarchy ever formed" to
    the abstraction-formation lens; Lens A never silently passes or
    fails on an empty precondition set.
N3. Seeds: every pass criterion that uses per-run significance should
    additionally require sign consistency across all seeds run (>= 3
    for headline claims), matching the previous campaign's
    seed-matrix discipline.
N4. All permutation/bootstrap procedures are seeded and their draw
    counts fixed (10,000) so auditors can reproduce every p-value
    exactly.
N5. Nothing in this lens scores prediction quality; the C5 machinery
    is referenced only so the charter can bind A7 to the directive-6
    prediction criterion owned by the prediction lens.
