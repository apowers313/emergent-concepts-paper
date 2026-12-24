# Mechanism audit: bug vs architecture (adversarial auditor, 2026-07-31)

Scope: the 20k/50k run matrix, open defects OD-1..OD-5, and every
zero-count category. Every claim below was verified from run artifacts
(events.jsonl / truth.jsonl / metrics.jsonl / ontology.json / timing.jsonl),
the source under src/, or a probe script written for this audit:

  tmp_audit_ctxterms.py  per-term decomposition of the context argmax (OD-3)
  tmp_audit_od1.py       concept-vs-individual join for ObjectWorld (OD-1)
  tmp_audit_merge.py     near-spawn Lambda / theta_m / eta instrumentation
  tmp_audit_swaps.py     chain->object continuity decomposition (OD-2)

Classification key, per the tasking:
  (a) implementation bug        (violates the spec; cite section + code)
  (b) staged-out machinery      (spec has it; we did not build it)
  (c) architectural defect      (faithful implementation produces the outcome)

==========================================================================
## 0. HEADLINE: the run matrix itself is partly invalid
==========================================================================

FINDING 0.1 (INVALID TESTS). None of the four ObjectWorld runs completed.
All were killed (KeyboardInterrupt visible in runs/ow-50k-s4-console.log)
after ~3000-4500 of 20000/50000 ticks:

  run                      ticks completed / target   windows with data
  objectworld-s1-...       ~3000 / 20000              (no metrics.jsonl at all)
  objectworld-s2-...       ~4500 / 20000              5 of 21
  ow-20k-s3                3068  / 20000              4 of 21
  objectworld-s4-...       ~4500 / 50000              5 of 51

No ObjectWorld 20k/50k run has an ontology.json. Every ObjectWorld verdict
line in the matrix was computed by analysis.py over a truncated prefix with
16-46 EMPTY trailing windows, without any "run incomplete" marker.
Three concrete verdict corruptions follow:

  - "EXPLOSION: OK (creation rate last window 0 ...)" is vacuous: the last
    window has zero events of any kind. The observed creation rates while
    data existed were RISING (ow-20k-s3 windows 0/1/2: 272, 250, 738 new
    concepts). On the observed prefix the explosion detector should FAIL.
  - "PREDICTION FAILURE: INSUFFICIENT DATA (no resolved predictions in
    final quarter)" is a truncation artifact: the run never reached the
    final quarter. Windows 0-2 contain 18k-25k resolved predictions each.
  - Cumulative ARI/purity/top-share for OW are prefix numbers from the
    churn-burst regime, not end-state numbers.

Also: the gym/seed labels in the orchestrator-supplied matrix do not match
the run dirs (e.g. "objectworld seed 3" points at gridcreatures-s1-...).
The dirs and their config.json are self-consistent; the matrix labels are
scrambled. Trust config.json ("gym_name", "gym_seed").

The VALID completed runs are exactly: gridcreatures s1 (20k), s3 (20k),
s4 (50k). gridcreatures-s2 was also killed early (no metrics.jsonl).

FINDING 0.2 (WHY the OW runs died) -- classification (a) implementation
bug (performance), with a staged-out (b) component:

  - graph.py:194-200: AttendanceLedger._Z() recomputes
    Z = sum(a_eff) over ALL structures on every read, and
    prior_weight() calls it once per candidate (graph.py:256-260).
  - matching.py:157: the reference full scan (IC-5) calls
    ledger.prior_weight(rid) for every concept for every token.

  Per-token cost is therefore O(N^2) ledger reads. timing.jsonl shows the
  collapse: ow-20k-s3 throughput 11.4 -> 3.7 -> 0.68 ticks/sec over the
  first three windows as N grew ~270 -> ~1280. The kill traceback lands
  inside the _Z() generator expression. Spec 6.1 explicitly assumes Z is
  "incrementally maintained" by the ledger; IC-19a chose summation-on-read
  as "decision-identical ... at experiment scale N ~ 10^1-10^2", an
  assumption the OW concept explosion (Finding 1) destroyed. The full scan
  itself is the declared IC-5 stage-out of the spec 3.4 index (b);
  the O(N) Z-on-read stacked on top of it is (a). Neither changes any
  decision; together they invalidated two-thirds of the planned tick
  budget. Fix is mechanical (maintain Z incrementally; hoist p_new/Z out
  of the per-candidate loop).

==========================================================================
## 1. OD-1 / EXPLOSION / UNUSABILITY (ObjectWorld concept growth)
==========================================================================

Decomposed with tmp_audit_od1.py on ow-20k-s3 (3068 ticks of data):

  concepts created: 1280 (646 ever bound); DISTINCT INDIVIDUALS SEEN: 232
  concept -> object majority purity: 0.970
  553 of 646 bound concepts bound exactly ONE individual
  105 of 232 objects have exactly one concept; 40/88 (probe run) multi
  objects reached up to 19 concepts each
  novelty_won per 500 ticks: 143, 129, 61, 189, 346, 392, ...
  new individuals per 500 ticks: 46, 43, 31, 30, 41, 32, ...

So the integrator's OD-1 story ("one concept per individual, maybe correct
without an abstraction tier") is only HALF the phenomenon. Individuals do
get individuated (purity 0.97 against object ids), but the majority of
spawns are REDUNDANT: the same already-conceptized individual spawning
another concept. tmp_audit_merge.py (fresh 1200-tick OW run, seed 1):
190 spawns; 110 redundant vs 80 genuinely new objects. On ow-20k-s3, 1051
of 1280 spawns (82 percent) were for objects that already had a concept.

Why the incumbent loses those argmaxes (join of novelty_won to truth):

  redundant spawns: mean score_novelty -0.17, mean best-existing -2.16
  (new-object spawns: best-existing -5.51 -- correctly rejected)

score_novelty = log p_new with p_new inflated to 0.85-0.99; the incumbent
pays prior = log[(1-p_new)(a~+1)/Z] ~ -7 to -9 nats (Z ~ 2600 at N ~ 1300)
against a partial-view LLR of ~+5. This is exactly spec 8.2's
"scale honesty" bar(C) = log[p_new * Z / ((1-p_new)(a~_C+1))], realized at
N ~ 10^3 because p_new was driven up by the churn itself.

The spec's OWN designated backstop for this loop is the near-spawn merge
test (8.2 mechanisms (ii)-(iii); 8.3 "CRITICAL RE-ACCOUNTING ... converts
the novelty-rate loop from a ratchet into negative feedback"). It is
disabled by an implementation bug:

FINDING 1.1 -- classification (a) IMPLEMENTATION BUG, the dominant defect
of the whole experiment. learner.py:112 creates ONE global
merge.Hysteresis instance; every near-spawn test feeds ITS pair's Lambda
into the same sequence (merge.py near_spawn_test -> hysteresis.observe).
Spec 8.3 defines eta as "the running mean absolute per-encounter increment
of Lambda" where "Lambda is cached PER PAIR and updated incrementally from
new instances only" -- i.e. eta is the per-pair fluctuation scale (order a
few nats). The global sequence instead measures CROSS-PAIR Lambda
dispersion. Instrumented on a 1200-tick OW run:

  391 near-spawn Lambda tests
  Lambda: median +18.6 (genuinely distinct pairs), p10 -1.93, min -33.1
  theta_m = log(1/p_new): mean 0.61, max 1.05
  tests with Lambda < theta_m (merge-eligible before eta):   68
  global eta: 8.2 after 10 tests, median 160.6, final 163.2
  tests with Lambda < theta_m - eta (merge-eligible after):   0

Corroboration from the real runs: ow-20k-s3's only 3 merges happened at
ticks 5-9, with eta still 8.6-10.5 and Lambda ~ -9 to -11; none after eta
inflated. So at least ~17 percent of near-spawn tests SHOULD have merged
(duplicate absorptions, ledger re-accounting, p_new pulled back down) and
zero did. The consequence chain: no merges -> redundant concepts pile up
as ledger singletons -> N1~/n~ -> p_new rises (0.56 -> 0.85 -> 0.99) ->
novelty near-free AND incumbent priors crushed -> more redundant spawns.
The measured runaway (creation accelerating 272/250/738 per window) is
this loop, not an architectural verdict.

FINDING 1.2 -- classification (c) ARCHITECTURAL, conditional and
secondary. Two genuine architecture-level observations survive even after
the eta bug is fixed:

  (i) The merge boundary theta_m = log(1/p_new) goes to ZERO exactly when
      p_new goes to 1 (spec 8.3 "LEDGER COUPLING ... procyclical IN the
      burst ... quantitatively unanalyzed (gap 1)"). In the probe, theta_m
      was 0.009 nats while p_new = 0.991: during the burst, merges must
      prove Lambda < ~0 - eta, so even a correct per-pair eta leaves the
      brake weakest exactly when it is most needed. Whether the spec's
      claimed self-termination wins after the bug fix is an open empirical
      question -- the current runs cannot answer it.
  (ii) Kind-level convergence is NOT a property of this build even in
      principle: median between-individual Lambda is +18.6 >> theta_m, so
      distinct individuals will never merge (correctly -- OW draws
      per-individual traits many sigma apart), and nothing above the
      concept tier exists to group them: L4 inheritance is structurally
      empty (IC-13), reification (spec 8.4) is staged out (IC-14) and is
      in any case WITHIN-concept feature-bundle hoisting, and the spec's
      only cross-concept kind story is "recovered later by abstraction/
      hoisting" (6.3), which no section operationalizes. With ~40
      genuinely new individuals per 500 ticks, N grows linearly forever,
      and with it Z, bar(C), and matching cost. Judging this against
      "true kinds = 12" (the EXPLOSION denominator) is a test-design
      decision; the honest statement is: the architecture AS SPECIFIED
      individuates individuals and offers no mechanism that would ever
      produce 12. OD-1's closing question stands, now with the sharper
      form: the concept tier explodes with the INDIVIDUAL count, not the
      kind count, and 82 percent of the observed explosion was bug-driven
      churn on top of that.

UNUSABILITY (candidates growing 100 -> 1277): real, but the metric equals
N by construction under IC-5 (b); the operative failure is Finding 0.2's
throughput collapse plus Finding 1.1's N growth.

==========================================================================
## 2. OD-3 / single context in GridCreatures (the +211-nat margin)
==========================================================================

FINDING 2.1 -- classification (c) ARCHITECTURAL DEFECT, the cleanest one
in the experiment. tmp_audit_ctxterms.py instrumented every term of spec
4.1's S(K) on a 3000-tick GC run (matches the shipped runs: 1 context):

  segment        S(K_inc)   prior  transition  count_ladder  RELATIONS   S(nu_K)
  first tenth     +172.3    -0.97     -0.02        +0.82      +172.4     -5.19
  mid             +254.5    -0.69     -0.00        +0.93      +254.3     -7.83
  last tenth      +280.1    -0.69     -0.00        +0.73      +280.0     -8.60

The margin is the RELATION-VALUE SUM, full stop. The driving quantity in
the spec's equation (4.1): sum over instance pairs of w_rel, where each
observed pair-relation measurement contributes
log[w_e*(crit/q_r)*(St(x)/P0(x)) + (1-w_e)] (3.1 semantics, pooled edges
of 4.3). Per snapshot GC yields ~14-16 pooled keys covering ~30
measurements (5 tokens x pairs x relation types), each worth ~+5-9 nats
(pooled Student-t at near-founding scale vs Uniform base measure gives
log St/P0 ~ +1.7..+5; crit/q_r adds ~+1; presence crits saturated, see
Finding 5.2). The novelty side is S(nu_K) = log p_new|prev + valence: a
CONSTANT around -5..-9 that DECLINES as attendance accumulates.

Spec 4.1's DECISION rule: a context is acquired only "when nu_K wins" the
argmax. That requires S(K_inc) < S(nu_K), i.e. the incumbent's absolute
score to fall below ~-8. But the incumbent's relation sum is collected in
EVERY situation type -- the same creatures at the same lattice distances
recur day and night -- and each present term is bounded below by
log(1-w_e), while confirmed terms are large positive. Day/dusk/night/dawn
differ in ambient light and noise levels, which appear ONLY in
concept-level feature edges: the context score (memberships + relations,
4.1) contains no term that distinguishes them even in principle. So a
second context is unreachable by ~250 nats and growing, REGARDLESS of how
distinct the situation types are. This is not the failure mode the spec
worried about (gap 2 fears context EXPLOSION from rearrangements); it is
the opposite arm: context STARVATION, because acquisition is gated on the
incumbent's absolute score against a constant, while the incumbent's
score grows O(m^2 x relation-types) per snapshot with no counterweight.

Two subsidiary mechanisms confirm the lock-in is total:

  - Context monitor (4.2): fired once in 20k ticks (GC s1); firing re-runs
    the same argmax, incumbent wins by hundreds of nats, tenure continues.
    IC-11's per-tenure dedup (faithful to 4.2's "per-tenure deduplicated")
    then exhausts the evidence set: wealth froze at -0.36 from tick ~200
    (integration log, confirmed live). In a tenure that never ends, the
    monitor is structurally inert -- the spec implicitly assumed tenures
    end. Classification: (c), a corollary of the same defect.
  - ObjectWorld contexts DO spawn (29 by tick 3029) precisely because its
    fresh per-episode rosters have NO ladders and NO pooled relation edges
    in the incumbent context: open-world semantics give the incumbent ~0
    and nu_K wins on the prior. I.e. context acquisition works if and only
    if membership overlap is near zero -- confirming the mechanism.

Downstream effects on the matrix: context ARI 0.0 in all GC runs; GC s4's
"PREDICTION FAILURE: FAIL on ['light']" (light 0.994 vs baseline 1.000, a
marginal shortfall concentrated on dusk/dawn ramp ticks) is this defect
surfacing in prediction: light dynamics are context-conditional and there
is one context. Any fix by counterweight would be a tuned constant; this
needs a design-level answer (comparative/context-relative acquisition,
context features, or split-driven context refinement) -- i.e. a registry
entry for a materially new mechanism, and probably an author ruling.

Caveat noted for fairness: the presence-decay bug (Finding 5.2) inflates
pooled-relation crits (a=240 undecayed vs the spec's ~100 ceiling); at the
spec ceiling the relation sum shrinks by only ~log(0.996/0.99) per term --
the margin stays in the hundreds of nats. A1 stands independent of that bug.

==========================================================================
## 3. OD-2 / same-kind track swaps (GridCreatures)
==========================================================================

Verified from artifacts with tmp_audit_swaps.py (chain->object joins):

  gridcreatures-s1: 81345 continuation steps:
     correct 40.5 pct, same-kind swap 51.2 pct, cross-kind 8.3 pct
     same-kind swaps: fuzzit 35403 of 41621 (85 pct)
  ow-20k-s3:        97.8 pct correct, 2.0 pct same-kind, 0.15 pct cross

Classification: NOT a defect; (c)-by-design degradation plus gym
endowment. GC gives the learner no stable position channel; its
identity-bearing channels are lattice-quantized (GC-1 waivers: dist 1.0,
head_x/y 0.71, speed 1.0), and 59 percent of tokens are interchangeable
fuzzits, so w_id (IC-6) carries ~0 information between same-kind
neighbors. Spec 4.3's pooled relations + swap-corruption bound (margin
theorem) is exactly the designed response: swaps among exchangeable
instances commit only bounded over-confirmation. The evidence is
consistent: cross-kind swaps (the harmful ones) are 8.3 pct, prediction
success 0.978, no monitor pathology. OW, with positions and individuated
traits, tracks at 0.978. The integration log's numbers (43/53/9)
reproduce within rounding. One real consequence to keep in view: in GC,
chain-level machinery (identity monitors, prediction resolution,
instance records) rides object-swapped chains most of the time; nothing
in these runs shows it biting, but a sub-kind stress test would inherit
this noise floor.

==========================================================================
## 4. The zero categories
==========================================================================

4.1 rollup_fired = 0, split = 0 (all runs). Machinery is live (W_C moves;
probe range 0..-22.8 OW, 0..-12.1 GC). Two reasons, both consistent with
the spec as written:
  (i) (c)-quantitative: every monitor evidence event pays -log Z_mix in
      the 6.1 wealth update (monitors.py:100, faithful to spec). Z_mix =
      full population mass + 2: log Z_mix ~ 4.9 in GC (Z ~ 130 from the
      ontology dump), ~7.9 in OW at death. A chain can end with W_end > 0
      only if shadow/rivals sustain a per-event advantage above that tax;
      with per-encounter dedup capping events at ~10-16, the rollup
      increment log[(1-p_new) + p_new*e^{W_end}] is ~log(1-p_new) < 0 for
      every observed chain, so W_C only drifts down and split is
      unreachable. The identity-doubt bar therefore grows like log Z with
      ontology mass -- the same scale-honesty phenomenon spec 8.2 declares
      for matching, UNDECLARED for monitors. Flag for the theory record.
  (ii) These gyms give the monitors nothing to doubt: OW concepts are
      per-individual exact; GC's fuzzit morphs are already separated at
      match time. Zero firings is also the correct output here. The
      rollup's actual target regime (mule-style sub-kinds inside one
      concept, 6.5's worked example) is UNTESTED by this gym pair --
      absence of evidence, not evidence of function.

4.2 merge acceptance ~ 0: implementation bug, Finding 1.1. (The GC s1
    run's 2 merges and OW's 3 all occurred in the first ticks while the
    global eta was still small -- exactly the bug's signature.)

4.3 context_monitor inert in GC: corollary of Finding 2.1 (eternal tenure
    + per-tenure dedup). Not a wiring fault; wired and fired once.

4.4 Prediction rungs L3/L4/L5 = 0:
  - L4: (b) staged out, IC-13 (no parent structure exists; spec 7.2 L4
    needs the abstraction tier that was never built).
  - L5: (b) staged out in effect: prediction.py:357 reads
    background.world_delta_stats via getattr; NOTHING ever creates that
    attribute (grep: single occurrence in the codebase), so the rung is
    structurally empty forever. Spec 7.2 L5 requires sculpted
    world-marginal delta statistics; Background never sculpts them
    (declared in IC-P3, confirmed in source).
  - L3: reachable only with no committed context (IC-P3 composition);
    after tick 1 a context is always committed. Faithful composition,
    not a bug; but note L1+L2 therefore carry everything, and the
    OW window-0 rung mix (L6 persistence = 93 percent of scored
    predictions, L1 success only 0.635) shows the early regime leans
    almost entirely on the persistence terminus. In completed GC runs L1
    matures to 91 percent of predictions at 0.976 success, and the one
    strongly-moving channel (speed) beats its persistence baseline 0.897
    vs 0.573 -- the single clearest POSITIVE architectural result in the
    matrix. Caveat: 45 percent of predicted channels expire unresolved
    (IC-18/IC-P5 exclusion) and are absent from all success rates.

==========================================================================
## 5. Additional defects found (not in OD-1..OD-5)
==========================================================================

5.1 (a) REPORTING: the COLLAPSE verdict line conflates fragmentation with
collapse. analysis.py fires COLLAPSE on inverse_purity < 0.5*purity (the
IC-32 reading of arch 3.4's "inverse-purity << purity"). Every
"COLLAPSE: FAIL" in the matrix has top-share 0.007-0.223 -- there is no
collapse anywhere in any run; those lines are detecting FRAGMENTATION
(the same phenomenon as EXPLOSION/OD-1) under the wrong name. Paired with
Finding 0.1's vacuous "EXPLOSION: OK" on truncated runs, the matrix
manages to report the one failure that did happen as the one that did not.

5.2 (a) SPEC VIOLATION: presence counts never decay. learner._touch_edge
(learner.py:587-593) decays only edge.ng; decay_presence_toward_founding
exists in edges.py but its ONLY caller is the edges.py self-test. Count
ladders, feature-edge presences, transform presences and pooled-relation
presences all accumulate lifetime counts (GC context ladder rung 1:
a = 12125; pooled relation a = 240 vs the rho_ret = 0.99 ceiling of
~100). This violates spec 8.2/R1 ("presence counts -> the founding
state") and voids 3.1's MATURITY BOUND (crit_e <= n_max/(n_max+1), absence
penalty bounded at ~-3.81), one of the five stability rules. At 20k-50k
ticks the numeric effect is modest (crits saturate slightly harder,
absence penalties can exceed the declared bound), but R1 is load-bearing
for the no-respawn/churn arguments, so no long-horizon stability
conclusion can be attributed to the architecture until this is fixed.

5.3 (minor, (a)/[C]-consequence) In GC the 500-tick episode-commit safety
valve (IC-1) IS the episode structure: episode_valve_hits = 40 of 40
possible (s1), 99 of 100 (s4). Journal commit horizon, terminal-wealth
gating and rollup accounting all ride an arbitrary bookkeeping constant
in single-context worlds -- a direct consequence of Finding 2.1 meeting
spec gap 7 (open encounter/episode boundary). Not separately harmful in
these runs, but any future result that depends on episode cadence in GC
is measuring IC-1's 500, not the theory.

==========================================================================
## 6. Verdict summary
==========================================================================

Per phenomenon:

  OD-1 explosion       (a) dominant: global-eta merge blockade
                           (learner.py:112 / merge.py Hysteresis vs spec
                           8.3 per-pair eta); plus (c) conditional: no
                           kind tier exists (L4/reification staged out;
                           spec has no operational cross-concept
                           abstraction), theta_m -> 0 procyclicality
                           (spec gap 1); plus (b) index/hoisting staged
                           out. RE-RUN REQUIRED after the eta and Z fixes
                           before any architectural explosion verdict.
  OW run deaths        (a) O(N^2): Z-on-read (graph.py:199, IC-19a) under
                           the IC-5 full scan; spec says Z incremental.
  OD-3 context lock-in (c) confirmed architectural: relation-value sum in
                           S(K) (+172..+280 nats, 100 pct of margin) vs
                           constant S(nu_K) = log p_new|prev (-5..-9);
                           acquisition gated on nu_K winning an absolute
                           argmax it can never win; context score carries
                           no situation-discriminating term for the
                           day/night axis. Needs design work, not tuning.
  OD-2 track swaps     benign / by-design (spec 4.3 margin bound), gym
                           endowment bounds identity information.
  rollup/split zero    (c)-quantitative (-log Z_mix tax, undeclared
                           monitor-side scale honesty) AND untested regime
                           (no sub-kind pressure in either gym).
  merge zero           (a) = OD-1's bug.
  ctx monitor inert    (c) corollary of OD-3 + IC-11 under eternal tenure.
  L3/L4/L5 zero        (b) staged out / composition, as declared.
  COLLAPSE verdicts    (a) reporting: all "COLLAPSE: FAIL" lines are
                           fragmentation mislabeled; no collapse occurred.
  Prediction           genuinely healthy in completed GC runs (0.978,
                           L1-dominated, speed beats persistence); OW
                           prediction claims invalid (truncation); 45 pct
                           expiry exclusion caveats all success rates.

Overall: the completed evidence does NOT support "the architecture fails"
on explosion/collapse -- the explosion evidence is contaminated by a
first-order implementation bug and the collapse verdicts are mislabeled
fragmentation. It DOES support one clean architectural defect (context
acquisition unreachability, OD-3) and one clean architectural risk
(monitor/rollup bar scaling with log Z). The concept/prediction spine on
the one environment that ran to completion works: stable 23-31 concepts,
falling creation rate, 0.98 prediction success with learned transforms
beating persistence where motion exists, at 50-60 ticks/sec.

Required next steps, in order:
  1. Fix the eta bug: per-pair cached Lambda with per-pair increment eta
     (spec 8.3 verbatim); keep the near-spawn path otherwise unchanged.
  2. Fix ledger Z to incremental maintenance; hoist p_new out of the
     candidate loop (restores O(N) per token; spec 6.1's stated form).
  3. Wire presence-count decay (8.2/R1) at the existing _touch_edge sites
     plus ladder/transform touches.
  4. analysis.py: rename/split the fragmentation detector out of
     COLLAPSE; make every verdict INSUFFICIENT DATA when the final
     window(s) are empty or ontology.json is missing; EXPLOSION last-rate
     must be the last window WITH data.
  5. Re-run the full matrix (OW especially) and only then re-judge
     EXPLOSION / UNUSABILITY / BASELINE architecturally. Expect OW
     concept count ~ individuals seen (hundreds), not 12: decide the
     denominator question (OD-1) as a test-design ruling first.
  6. Open registry entries: (i) context acquisition mechanism that can
     fire under high membership overlap (OD-3; materially new mechanism,
     author-facing); (ii) sub-kind stress gym for the rollup/6.5 channel
     once merges work; (iii) kind-abstraction tier or an explicit ruling
     that kind-level clustering is out of scope for the concept tier.
