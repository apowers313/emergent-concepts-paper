# KPI Proposal -- Lens C: Stability and Prediction (PARAMOUNT)

2026-08-04. KPI proposer, lens C, for the abstraction + shadow-monitor
campaign (mission-brief.md). The author calls this lens PARAMOUNT: "the
entire structure is stable and accurately predicts behavior." Every KPI
below has (a) a measurable definition computable from run artifacts,
(b) the ground truth the gym must expose, and (c) a threshold-free pass
criterion -- trend tests, baseline comparisons, or ground-truth
agreement; the only bare constants are standard statistical-significance
conventions (alpha = 0.05 on pre-registered one-sided tests, the same
convention the previous campaign's round-9 clauses used) and scales the
architecture itself derives (never a tuned domain cutoff).

Sources this proposal is grounded in: emergent-concepts.tex +
research/author-rulings.md; research/matching-clean-room/
architecture-spec.md; research/abstraction-mechanism-draft.md (esp.
secs 2, 4, 5-7: three-way verdict, inheritance, dissolution,
re-hoisting, hysteresis + fresh-evidence rule); research/
shadow-monitor-merging-draft.md (esp. 1.2, 2.8-2.9: five verdicts of
one monitor family, per-channel certificates, merge vs hoist);
experiments/gym-experiment/final-report.md (prior evidence base:
channel-matched persistence and appearance k-means baselines, the
round-9 emission-coverage-aware prediction clause and exact
conditional Poisson rate clause, the T-1 transform accumulation, the
TF-7 architectural wall-cost finding, the 50k-only prediction
regression on GC s4).

--------------------------------------------------------------------------
## 0. Shared conventions the KPIs below depend on
--------------------------------------------------------------------------

### 0.1 Structural event taxonomy and the boundary key

A STRUCTURAL EVENT is any journaled ontology revision, typed:

  BIRTH (novelty win / fresh child 5.2 / bifurcation newborn),
  MERGE (full merge, SM 2.8), HOIST (parent founded / channel hoisted
  up 7.1), DEVOLVE (channel pushed down 7.1), DISSOLVE (child into
  parent, sec 6; parent devolution at <2 children), SPLIT (bifurcation),
  ADOPT / EVICT (5.3), OVERRIDE-BIRTH / OVERRIDE-RETIRE (4.4),
  and the context-tier analogs of each (sec 10; SM sec 5).

Every structural event must be logged with: tick, type, the structures
involved (canonical ids through the alias table), the channel (for
per-channel placements), and the action-provenance tag the drafts
already require (created-by, counterpart, time -- abstraction draft
7.2). The BOUNDARY KEY of an event is (mechanism, canonical
structure-or-pair id, channel-or-aggregate) -- exactly the granularity
at which the drafts keep hysteresis state ("per guarded boundary,
never shared"). Reversal pairs, verbatim from draft 7.2: hoist/devolve,
override birth/retire, adopt/evict, dissolve/re-split; plus, at pair
grain, merge followed by re-birth of an extension-equivalent structure
(defined in C3). These logs are the same journal/event stream the
previous campaign already emits, extended with the new event types --
no new instrument species.

### 0.2 Ground truth the gyms must expose (superset for this lens)

Per tick, per object (harness-side only, never to the learner):
true individual id, true kind id, the kind's true parent lineage if
the gym designs one in (a ground-truth kind hierarchy is REQUIRED in
at least one gym for this lens -- best-level claims are untestable
without one), occlusion level and which channels it degrades, true
situation-type label, per-channel true next value. Per run: a WORLD
NOVELTY LOG -- every tick at which the world first presents something
structurally new: first appearance of a new kind, first appearance of
a new individual, first occurrence of a new situation type, and any
scripted regime change. This log is the "world's true rate" that C2
tests against. The prior harness already exposes truth rows with
kind / individual / occlusion / context_label; the novelty log is a
derivation of them plus spawn events and must be emitted explicitly.

### 0.3 Baselines (all run on identical seeds and identical
### observation streams)

  B-PERS: channel-matched persistence -- "nothing changes", scored per
    channel with the same noise-floor-derived tolerance as the learner
    (prior campaign convention, unchanged).
  B-APP: appearance-cluster predictor -- online k-means over the same
    attended raw feature vectors (k = true kind count, the prior
    campaign's convention), each attended instance assigned to its
    nearest cluster; per (cluster, channel) the baseline maintains the
    running mean per-tick delta and predicts current value + that
    delta; same tolerance scoring. This is the trivial route to
    kind-level transfer: clustering by appearance and predicting the
    cluster's average motion. The hierarchy must beat it or the
    abstraction machinery is unjustified against a clusterer.
  B-FLAT: the no-hierarchy ablation twin -- the same build with the
    abstraction and shadow-monitor mechanisms disabled (i.e. the prior
    campaign's architecture), run on the same seed and world stream.
    This is the control that isolates the value of inheritance; it is
    the comparison the author's transfer claim is about.

### 0.4 Statistical conventions (inherited from the prior campaign)

- Rate comparisons between run windows: the exact conditional test for
  two Poisson rates (round-9 AN-2 clause), one-sided, alpha 0.05, with
  the same power guard (a comparison with too little mass to detect a
  halving is reported UNDERPOWERED, never PASS).
- Trend tests on per-window series: Mann-Kendall for monotone trend;
  Theil-Sen slope with 95% CI for magnitude. "Bounded" / "converged"
  claims are slope-CI statements, never point comparisons.
- Paired accuracy comparisons on identical tick-channel sets: paired
  one-sided sign test (or Wilcoxon signed-rank when the paired
  differences are quantitative), pairing by (tick, object, channel).
- All prediction verdicts are EMISSION-COVERAGE-AWARE (round-9 AN-3
  clause): a channel the learner stops emitting counts as
  below-persistence for its silent span; per-quarter emission vectors
  are reported for every channel and every tier.
- All analyses computed from retained artifacts (events, truth,
  ontology dumps, per-window telemetry) by code in analysis/, never
  from run-owner summaries; adversarial audit re-derives them.

### 0.5 Windows, convergence tick, and "stable over long runs" in ticks

  T        = run length in ticks.
  Windows  = the prior harness's fixed per-window telemetry grain.
  T_conv   = the earliest tick after which the live structure count
             series (concepts + parents + contexts, alias-resolved)
             has Theil-Sen slope CI containing 0 over [T_conv, T].
             Computed by scanning candidate start points at window
             grain; T_conv is a MEASURED OUTPUT of each run, not a
             parameter.
  STATIONARY WINDOW = [max(T_conv, T/2), T]. All "late-run" clauses
             below evaluate here.

DEFINITION (stable over long runs): a run is STABLE iff C1, C2, C3 and
C8 all PASS with T_conv <= T/2 -- i.e. the ontology reaches a
statistically flat structure regime by mid-run and spends at least
half the run there exhibiting only world-attributable revision, no
oscillation, and bounded cost.

RUN LENGTHS THE CAMPAIGN NEEDS (from the prior campaign's measured
failure horizons, not from taste):

- Debug: 800-3000 ticks (mission rule 3; carried over).
- Verdict matrices: >= 3 seeds x 20k ticks per gym (the grain at which
  the prior campaign's seed-generality claims were adjudicated).
- Standard stability evidence: 50k ticks on >= 2 seeds per gym. 20k is
  PROVEN insufficient for this lens: the prior campaign's
  below-persistence prediction regression emerged only at 50k (GC s4),
  and the architectural wall-cost decay (13.3x) needed 50k to
  manifest.
- Long-horizon: >= 100k ticks on >= 1 seed of each headline gym,
  subject to the following ADEQUACY CONDITIONS on the stationary
  window (extend T or redesign the gym until they hold, and report
  them per run):
    (i)   spans >= 3 full cycles of the world's slowest ground-truth
          periodicity (e.g. day/night), so regime-keyed structure is
          exercised repeatedly after convergence;
    (ii)  contains >= 10 world-novelty events (power guard: the C2
          Poisson comparison must be able to detect a rate halving);
    (iii) spans >= 20x the median encounter length, so
          encounter-boundary-dependent machinery (monitor dedup,
          re-encounter recall) is exercised at scale.
- At least one long-horizon run must be in a RESAMPLING world (new
  individuals arriving forever, OW-class): that is where the prior
  campaign's cost wall and the abstraction tier's whole justification
  live.

--------------------------------------------------------------------------
## C1. Structural convergence with ground-truth agreement
--------------------------------------------------------------------------

DEFINITION. Per window, from the events stream + ontology dumps
(alias-resolved): live concept count, live parent count and hierarchy
depth histogram, live context count, live transform count, override
edge count. Three computed quantities:
  (a) T_conv as defined in 0.5, per run;
  (b) the stationary-window Theil-Sen slope CI of each count series;
  (c) ground-truth agreement of the converged shape: map each live
      node to its ground-truth extension (majority mapping over its
      stationary-window commits, the prior campaign's purity
      machinery): leaf-level nodes to individuals, interior nodes to
      kinds (or designed super-kinds), contexts to situation types.
      Report: kinds covered by >= 1 interior node, interior nodes per
      kind, cross-kind (impure) interior nodes, individuals per leaf,
      and kind-ARI / context-conditioning agreement.

GROUND TRUTH NEEDED. True kind set and designed kind hierarchy, true
individual ids, true situation types (0.2). The world's true structure
counts (kinds alive, individuals alive, situation types) per tick.

PASS CRITERION (threshold-free).
  (i)   T_conv exists and T_conv <= T/2 (existence of a flat regime is
        itself the claim under test);
  (ii)  every count series' stationary slope CI contains 0 OR its
        residual positive slope is fully explained by the world:
        regressing per-window net structure growth on per-window
        world-novelty events leaves an intercept CI containing 0
        (structure grows only when the world does). This clause is
        what the T-1 transform accumulation (prior campaign: ~2 new
        transforms per tick FLAT forever) must now fail or pass
        honestly -- transform count is in scope, not exempted;
  (iii) agreement: interior structure tracks true kinds better than
        chance and better than B-FLAT's flat concept set -- kind-ARI
        of the hierarchy's kind-level assignment strictly above
        B-FLAT's kind-ARI on the same seed (paired across seeds, sign
        test), and above the appearance k-means clustering ARI (the
        clause the compliant flat build FAILED 4/4; abstraction is the
        theory's own proposed remedy, so this is the direct re-test).

--------------------------------------------------------------------------
## C2. Churn decay to the world's true revision rate
--------------------------------------------------------------------------

DEFINITION. Per window: structural event count by type (0.1
taxonomy). ATTRIBUTION: a structural event is WORLD-ATTRIBUTABLE iff
a world-novelty event (0.2) whose ground-truth referent overlaps the
event's structures' extensions occurred within the lag L before it,
where L = the involved structures' own evidence horizon (the number
of ticks over which their monitors/accumulators gathered the evidence
that fired the event -- readable from the event's provenance tag;
self-scaled, not tuned). Everything else is EXCESS CHURN. Computed
series: total structural event rate; excess-churn rate; per-type
rates.

GROUND TRUTH NEEDED. The world novelty log (0.2) with referents (which
kind / individual / situation each novelty event introduces).

PASS CRITERION.
  (i)  the total structural event rate FALLS: last-quarter vs
       first-quarter exact Poisson comparison, one-sided, significant
       (the shape the prior campaign already demanded of creation and
       fires);
  (ii) in the stationary window, the excess-churn rate is
       statistically indistinguishable from zero: the observed
       unattributable event count is within the exact Poisson
       acceptance region of expectation zero given the attribution
       procedure's audited false-negative floor -- operationally,
       every stationary-window structural event must carry a verified
       world attribution, and each failure is individually listed and
       adjudicated by the audit (ground-truth agreement, not a rate
       cutoff);
  (iii) matched rates: stationary-window BIRTH events per
       world-novelty event has a CI containing 1 (one revision per
       genuinely new thing -- the world's true rate, stated as
       agreement, not as a count limit).

--------------------------------------------------------------------------
## C3. No oscillation: the structural oscillation detector
--------------------------------------------------------------------------

The drafts claim oscillations "terminate almost surely" via per-boundary
hysteresis plus the fresh-evidence rule (abstraction draft 7.2). This
KPI operationalizes the claim as a detector over the event log.

DEFINITION. For each boundary key (0.1), extract its time-ordered
structural event sequence. A REVERSAL is an event whose type is the
counterpart of the boundary's previous event (hoist after devolve,
override-retire after override-birth, evict after adopt, re-split
after dissolve, and -- pair grain -- a BIRTH whose founding extension
matches a previously MERGED-away or DISSOLVED structure's extension
(same majority ground-truth referent set: an extension-equivalent
resurrection). A CYCLE is two consecutive reversals (the placement
returned to a previous state: A -> B -> A). For each boundary with
>= 1 cycle, compute the inter-reversal gaps measured in the boundary's
OWN deduplicated evidence events (not ticks -- the fresh-evidence rule
consumes evidence, so gaps in evidence units are what the theory says
must grow). The detector flags a boundary OSCILLATING iff any of:
  (a) a reversal fired without fresh evidence -- zero deduplicated
      evidence events on that boundary since its counterpart action
      (a direct fresh-evidence-rule violation; implementation-visible
      from provenance tags);
  (b) with >= 3 reversals, the gap sequence fails a one-sided
      growth test (Spearman rank correlation of gap index vs gap
      length, positive alternative, alpha 0.05) -- reversals are NOT
      consuming increasing evidence;
  (c) any stationary-window reversal that is not world-attributable
      under C2's attribution rule (late flip with nothing in the
      world to flip about).
Report: total reversal count, cycle count, flagged boundaries, and
the family-wise reversal rate per window, all per tier (concept /
context) and per reversal species.

GROUND TRUTH NEEDED. Same as C2 (novelty log + referents), plus
ground-truth extensions for the resurrection clause -- all already
required above. No new gym machinery; the detector is pure analysis
over the event log and provenance tags.

PASS CRITERION.
  (i)   ZERO boundaries flagged OSCILLATING by clause (a) (rule
        violation), on any run;
  (ii)  ZERO boundaries flagged by clause (c) in any stationary
        window (ground-truth agreement: nothing flips late without a
        worldly cause);
  (iii) family-wise, the reversal rate falls: last-quarter vs
        first-quarter exact Poisson, one-sided, significant on every
        long-horizon run; boundaries flagged by clause (b) are
        permitted only outside the stationary window and must
        individually resolve (their final placement stops changing
        before T_conv) -- any clause-(b) boundary still flipping
        inside the stationary window is a FAIL.

--------------------------------------------------------------------------
## C4. Prediction vs channel-matched persistence AND vs the
## appearance baseline -- overall and per tier, coverage-aware
--------------------------------------------------------------------------

DEFINITION. Per emitted prediction: channel, tick, committed node,
and EMISSION PROVENANCE -- which structure's transform produced it
(own-level override transform / inherited from ancestor at depth d /
context-conditioned vs generic key / fallback rung). Prior harness
prediction rows extended with the provenance field. Computed, on the
final quarter of every run and additionally on the stationary window
of long-horizon runs:
  (a) overall per-channel success vs B-PERS on the identical
      tick-channel set (channel-matched, prior convention) and vs
      B-APP likewise;
  (b) PER TIER: the same two comparisons restricted to emissions of
      each provenance class (own-level, inherited-at-depth-d,
      context-conditioned), each on its own tick-channel set with
      baselines evaluated on that same set;
  (c) per-quarter emission-coverage vectors per channel AND per
      provenance class (the AN-3 clause extended to tiers: a tier
      that silently dies mid-run is a finding, not a denominator
      trick).

GROUND TRUTH NEEDED. True next values per channel and the noise-floor
tolerances (already exposed); nothing new beyond 0.2.

PASS CRITERION.
  (i)   overall: on every moving channel, learner success >= B-PERS
        with the paired one-sided test significant for at least one
        channel and never significantly below on any emitted channel;
        NO moving channel dead (coverage vectors nonzero in all
        quarters) -- the clause the mule runs failed;
  (ii)  overall: learner beats B-APP (paired across channels and
        seeds, sign test) -- the hierarchy must out-predict
        appearance clustering plus average motion, or abstraction
        buys nothing over a clusterer;
  (iii) per tier: no tier is significantly below B-PERS on its own
        emission set (a tier that under-performs persistence is
        negative-value structure), and the inherited tier
        specifically beats B-APP on its emission set (inherited
        transforms must be better than cluster-average motion --
        that is the content of "kind-level knowledge");
  (iv)  long-horizon: clauses (i)-(iii) hold on the final quarter of
        the >= 100k runs (the 50k regression precedent makes
        length-robustness an explicit clause, not an assumption).

--------------------------------------------------------------------------
## C5. Context-conditioned prediction improvement (regime channels)
--------------------------------------------------------------------------

The author's directive-6 criterion from the prior campaign, carried
forward: the context tier is judged by conditioned PREDICTION
improvement, not by label agreement.

DEFINITION. For each ground-truth regime pair (e.g. day/night) and
each phase-DEPENDENT kind: per-channel success on regime ticks under
the learner's committed context conditioning, vs (a) B-PERS on the
same ticks, (b) the learner's own pooled-context counterfactual
(transform lookup forced to the generic key on the same ticks --
computable offline from dumped transform state), and (c) B-FLAT on
the same seed. Phase-INDEPENDENT kinds are the control and must show
no significant change under conditioning.

GROUND TRUTH NEEDED. Situation-type / phase labels per tick,
phase-dependence classification of each kind (part of gym design),
per-channel truth. All in 0.2.

PASS CRITERION.
  (i)   on regime channels of phase-dependent kinds, conditioned
        success significantly exceeds the pooled counterfactual
        (paired per tick-channel, one-sided) -- the measured
        0.17-0.31 night-motion loss is the quantity this must
        recover;
  (ii)  no regime channel of a phase-dependent kind sits at or below
        B-PERS in the final quarter (the burrower-at-persistence
        finding must not recur);
  (iii) the phase-independent control kinds show no significant
        conditioning effect (guards against contexts hallucinating
        regime structure the world does not have).

--------------------------------------------------------------------------
## C6. First-encounter transfer: the payoff that justifies abstraction
--------------------------------------------------------------------------

The single clearest measurable benefit of inheritance (author's
vision, draft sec 1: "a new dog becomes New Dog under Dogs,
inheriting dog defaults").

DEFINITION. A TRANSFER CASE is an individual j of kind k whose first
attended tick t_j satisfies: at least one OTHER individual of kind k
was attended before t_j (kind is KNOWN to the world-experience, no
condition on the learner's internal state -- forming the parent is
the learner's problem and exactly what is under test). A KIND-NOVEL
CONTROL is the first-ever individual of a new kind (inheritance
cannot help there and must not hurt). For each transfer case, the
PER-INDIVIDUAL LEARNING CURVE: per-channel prediction success as a
function of n = the count of that individual's own resolved
prediction events so far (n = 1, 2, 3, ...), computed for the
learner, B-FLAT, B-APP, and B-PERS on the identical stream. Also
recorded per emission: provenance (C4) -- whether the winning
transform was inherited.

GROUND TRUTH NEEDED. Individual ids, kind ids, first-attended ticks,
per-channel truth (0.2). GYM REQUIREMENT: at least one headline gym
must spawn new individuals of already-known kinds throughout the run
(OW-class resampling does; GC's gated late kind gives the kind-novel
control), with enough transfer cases in the stationary window for
paired tests (>= 20 cases; a power condition on gym design, not a
learner threshold).

PASS CRITERION.
  (i)   IMMEDIATE TRANSFER: at n = 1 (the very first resolvable
        prediction for the new individual), learner success across
        transfer cases significantly exceeds B-FLAT's (paired per
        case, one-sided sign test) on moving channels -- this is the
        no-hierarchy contrast that makes inheritance's value
        measurable, and it is the KPI's headline clause;
  (ii)  learner at n = 1 also >= B-APP (inheritance must beat
        cluster-average motion at first sight) and >= B-PERS;
  (iii) NO CROSSOVER PENALTY: at no n is the learner significantly
        below B-FLAT (inheritance must not poison late individual
        learning -- the draft 4.2 attendance-trap contamination would
        surface here);
  (iv)  VETERAN-GAP COMPARISON: the learner's first-encounter deficit
        (veteran same-kind success at the same run phase minus
        transfer-case success at n = 1) is significantly smaller
        than B-FLAT's same deficit -- "predicted well IMMEDIATELY"
        stated as a comparison, not a cutoff;
  (v)   MECHANISM ATTRIBUTION: the clause-(i) advantage disappears
        when inherited-provenance emissions are excluded from the
        learner's n = 1 set (i.e. the advantage is carried by
        inherited transforms, verified counterfactually, not
        asserted);
  (vi)  CONTROL: on kind-novel controls the learner is not
        significantly below B-FLAT at any n (no inheritance, no
        harm).

--------------------------------------------------------------------------
## C7. Prediction at the correct level under occlusion
--------------------------------------------------------------------------

DEFINITION. Using the gym's per-tick occlusion state: an OCCLUDED
SIGHTING is an attended object whose occlusion degrades at least one
identity-bearing channel. Map each live node to its identity level by
ground-truth extension (C1(c)): individual-level leaf, kind-level
interior, super-kind. For each occluded sighting: the committed
node's CORRECTNESS CLASS --
  CORRECT-SPECIFIC (the true individual's own leaf),
  CORRECT-LEVEL    (an ancestor whose extension contains the true
                    individual -- the right kind at the right
                    generality),
  WRONG-IDENTITY   (another individual's leaf or a wrong-kind node).
Computed: (a) wrong-identity commit rate on occluded vs unoccluded
sightings, for the learner and for B-FLAT on the identical stream;
(b) per-channel prediction success on occluded-sighting ticks vs
B-PERS and vs B-FLAT (channel-matched, on the non-degraded channels
whose truth is still scored); (c) emission provenance on those ticks
(are predictions coming from the ancestor's transforms when
commitment is at the ancestor?).

GROUND TRUTH NEEDED. Per-tick per-object occlusion level AND the list
of degraded channels (the harness knows what it occluded); true
individual and kind ids. GYM REQUIREMENT: occlusion must sometimes
strip individual-identifying channels while leaving kind-identifying
ones (partial occlusion), or backing off to the kind level is never
the right answer and the KPI is vacuous -- a gym-design obligation
recorded here.

PASS CRITERION.
  (i)   the learner's wrong-identity rate on occluded sightings is
        significantly below B-FLAT's on the identical sightings
        (paired two-proportion / McNemar-style, one-sided): the
        hierarchy gives the learner a correct place to stand under
        uncertainty that the flat build lacks;
  (ii)  occluded-sighting prediction success >= B-PERS
        (channel-matched) and significantly above B-FLAT on moving
        channels;
  (iii) level appropriateness is evidence-driven: among occluded
        sightings whose individual-identifying channels are stripped,
        CORRECT-LEVEL commits dominate WRONG-IDENTITY commits
        significantly (one-sided binomial against 1/2 -- a
        head-to-head comparison, not a rate cutoff), while on
        UNOCCLUDED sightings CORRECT-SPECIFIC dominates CORRECT-LEVEL
        likewise (the argmax descends when evidence returns --
        best-level matching, draft 4.2, observed from outcomes).

--------------------------------------------------------------------------
## C8. Cost trajectory bounded over long runs
--------------------------------------------------------------------------

DEFINITION. Per window (the R7 pure-logging instrument, carried over):
matching candidates evaluated per commit (mean and max), live
structure masses (concepts, parents, contexts, transforms, override
edges, relationship nodes, shadow/equivalence monitors open), and
wall-clock time per window. Computed:
  (a) stationary-window Theil-Sen slope CI of candidates-per-commit;
  (b) stationary-window Theil-Sen slope CI of per-window wall time;
  (c) in resampling worlds: log-log regression slope of
      candidates-per-commit against cumulative distinct individuals
      encountered, for the learner and for B-FLAT;
  (d) monitor-population accounting: open pair-monitor count vs the
      shadow-monitor draft's own lifecycle bound (2.9) -- open
      monitors per co-activating pair, with retirement rate.

GROUND TRUTH NEEDED. Cumulative distinct individuals encountered per
tick (harness-side truth join); everything else is learner telemetry.

PASS CRITERION.
  (i)   candidates-per-commit: stationary slope CI contains or is
        below 0 in stable-population worlds; in resampling worlds the
        log-log slope CI excludes 1 (sublinear in individuals
        encountered) AND is significantly below B-FLAT's slope --
        abstraction is the theory's own answer to the A-6 cost wall,
        so this is its direct test;
  (ii)  per-window wall time: stationary slope CI contains 0
        (per-tick cost flat after convergence), or -- fallback
        comparative clause if the platform confounds absolute
        timing -- wall growth significantly below B-FLAT's on the
        same seed and box (the 13.3x TF-7 decay is the disproven
        alternative);
  (iii) structure mass: covered by C1(ii) (converges or grows only
        with the world) -- restated here because wall cost was
        previously proven to follow aggregate unconsolidated mass;
        transform count is explicitly in scope (T-1 must close);
  (iv)  monitor population: open equivalence/shadow monitors per
        window converge (slope CI contains 0) -- the new mechanism
        must not become the new unbounded mass;
  (v)   every long-horizon run FINISHES: no run may be truncated by
        cost (the OW-never-finished precedent is an automatic FAIL of
        this KPI, not an excuse).

--------------------------------------------------------------------------
## C9. Long-run stability composite (the paramount verdict)
--------------------------------------------------------------------------

DEFINITION. The conjunction verdict the author asked for, computed per
long-horizon run: STABLE(run) = C1 PASS and C2 PASS and C3 PASS and
C8 PASS over that run's stationary window with T_conv <= T/2 (0.5),
AND the run's stationary window meets the adequacy conditions
0.5(i)-(iii) (else the verdict is UNDERPOWERED, not PASS).
ACCURATE(run) = C4 PASS and C5 PASS on the same run. The campaign
lens-C verdict aggregates over the run matrix.

GROUND TRUTH NEEDED. Union of the above; nothing additional.

PASS CRITERION. Every long-horizon run is STABLE and ACCURATE; the
verdict-matrix runs (>= 3 seeds x 20k, 2 seeds x 50k per gym) show
the same sign on every clause that is powered at their length
(seed-generality: no clause may pass only on one seed -- the prior
campaign's seed-fragility lesson); and no clause passes at 20k while
failing at 50k+ without the failure being escalated as a finding
(length-robustness is part of the verdict, not a footnote). C6
(transfer) and C7 (occlusion) are reported alongside as the
mechanism-payoff KPIs; the campaign cannot claim the IDEAL OUTCOME
without C6(i) -- the first-encounter inheritance advantage -- since
that is the measurable content of "inheriting from parents".

--------------------------------------------------------------------------
## Artifact checklist (what runs must retain for these KPIs)
--------------------------------------------------------------------------

1. Events stream with the 0.1 structural-event taxonomy, boundary
   keys, and action-provenance tags (created-by, counterpart, time,
   evidence-horizon).
2. Prediction rows extended with emission provenance (node, tier
   depth, context key vs generic, fallback rung).
3. Per-window telemetry: structure masses, candidates per commit,
   wall time, open monitor counts (R7 instrument + monitor
   extension), proven pure-logging by byte-identity twins (prior
   campaign discipline).
4. Truth stream: kind, individual, kind lineage, occlusion level +
   degraded channel list, situation label, per-channel next values;
   plus the explicit world-novelty log with referents.
5. Ontology dumps at quarter boundaries (extension mapping, level
   classification).
6. Baseline runs B-PERS / B-APP (analysis-side) and B-FLAT (twin
   run, same seed) retained with identical artifact sets.
