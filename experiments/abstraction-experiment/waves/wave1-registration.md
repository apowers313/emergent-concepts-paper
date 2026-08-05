# Wave 1 Registration -- Pre-Registered Run Matrix, Targets, and Clocks

2026-08-04. WAVE-1 REGISTRAR, per charter W-1 (registration before
launch) and F-8 (clocks frozen from the ledger fillings before any
data exist). Machine-readable twin: waves/wave1-manifest.json --
validated by src/kpi.py validate_manifest with ZERO violations before
this document was finalized. Build under test: the gate-cleared
post-repair build (audits/gate-r3-final.md, VERDICT: PASS; ledger
modification-ledger.md frozen at sha256 5db0e262c450c0cf... see
manifest for the full hash). NOTHING in this wave launches before this
registration; re-deriving any clock or target after seeing run data is
a charter violation that voids the affected KPI (F-8).

--------------------------------------------------------------------------
## 1. Run matrix (11 launches; 6 scored runs + 5 B-FLAT twins)
--------------------------------------------------------------------------

Design obligations covered: threetier at the charter's long horizon
(Lens C 0.5: >= 100k ticks) on 2 seeds; gridcreatures on 2 seeds;
mule >= 1; objectworld >= 1; B-FLAT twins exactly where K25 (and K19's
twin-comparison clauses) require a same-seed comparator; total 11 runs;
every run's expected wall computed from the int1/rep1 timing evidence
(runs/*/timing.jsonl) and stated against the 3 h per-run cap.

|  # | run id                              | gym          | seed |  ticks | config     | expected wall (measured basis)                  | 3h cap |
|----|-------------------------------------|--------------|------|--------|------------|--------------------------------------------------|--------|
|  1 | wave1-threetier-t100000-s1          | threetier    |  1   | 100000 | as-written | 1.31 h at 21.2 t/s late rate; 2.78 h at 10 t/s floor | UNDER (both bases) |
|  2 | wave1-threetier-t100000-s2          | threetier    |  2   | 100000 | as-written | 1.30 h at 21.9 t/s; 2.78 h at 10 t/s floor       | UNDER (both bases) |
|  3 | wave1-threetier-t100000-s1-bflat    | threetier    |  1   | 100000 | b-flat     | 1.12 h at 24.7 t/s measured b-flat late rate     | UNDER  |
|  4 | wave1-threetier-t100000-s2-bflat    | threetier    |  2   | 100000 | b-flat     | 1.12 h (same basis)                              | UNDER  |
|  5 | wave1-gridcreatures-t20000-s1       | gridcreatures|  1   |  20000 | as-written | 19 min at 17.9 t/s; 1.54 h even at 5x accretion slowdown | UNDER |
|  6 | wave1-gridcreatures-t20000-s2       | gridcreatures|  2   |  20000 | as-written | 16-19 min (s2 measured 20.9 t/s; budgeted at 17.9) | UNDER |
|  7 | wave1-gridcreatures-t20000-s1-bflat | gridcreatures|  1   |  20000 | b-flat     | ~2 min at 163-181 t/s measured                   | UNDER  |
|  8 | wave1-gridcreatures-t20000-s2-bflat | gridcreatures|  2   |  20000 | b-flat     | ~2 min (same basis)                              | UNDER  |
|  9 | wave1-mule-t20000-s1                | mule         |  1   |  20000 | as-written | 18 min at 18.3 t/s; 1.52 h at 5x allowance       | UNDER  |
| 10 | wave1-objectworld-t20000-s1         | objectworld  |  1   |  20000 | as-written | 19 min at 17.6 t/s; 1.58 h at 5x allowance       | UNDER  |
| 11 | wave1-objectworld-t20000-s1-bflat   | objectworld  |  1   |  20000 | b-flat     | <= 13.5 min at the slowest measured b-flat rate (24.7 t/s); likely ~2-3 min | UNDER |

Timing evidence, per run basis (all from runs/*/timing.jsonl,
recomputed by this registrar, never from run-owner summaries):

- threetier as-written: 30.0-30.4 t/s over ticks 1-1000, decaying to
  21.18-21.94 t/s over 1000-1500 (int1 s1/s2, rep1 s1); the
  integration log's worst late reading was ~10-25 t/s (gate-r3-final
  W-3). Expected wall for 100k is 4717-4762 s (~1.31 h) at the
  measured late rate and 10000 s (2.78 h) at the 10 t/s floor -- BOTH
  under the 3 h cap. A breach requires a sustained average below
  9.26 t/s, below anything measured; the pre-registered contingency
  (Section 2) prices that tail.
- threetier b-flat: 30.5-32.7 t/s early, 24.66 t/s late (int1 s1
  twin) -> 4054 s (~1.12 h) for 100k.
- gridcreatures as-written: 17.92 t/s post-repair at 800 ticks with
  107 concepts / 347 contexts already accreted (rep1 s1; int1 s1/s2
  20.9-22.3) -> 1117 s (19 min) for 20k; the accretion wave-watch
  allowance of a 5x average slowdown still lands at 1.54 h.
- gridcreatures b-flat: 162.9-180.8 t/s -> ~2 min for 20k.
- mule as-written: 18.28-19.48 t/s at 1000 ticks -> 1094 s (18 min).
- objectworld as-written: 17.56-20.01 t/s at 800 ticks -> 1139 s
  (19 min); resampling accretion allowance 5x -> 1.58 h.
- objectworld b-flat: unmeasured; conservatively bounded by the
  slowest b-flat rate measured anywhere (threetier's 24.7 t/s ->
  13.5 min), realistically at the GC b-flat scale (~2-3 min).

Launch discipline (mission Infrastructure + gate W-3): detached
setsid nohup launches with polling; PYTHONHASHSEED=0 for all probes
and analysis; ASCII everywhere; ALL evidence retained under runs/
(events.jsonl, truth.jsonl + sidecars, ontology.json, timing.jsonl,
duplicates.jsonl, regime.jsonl, hierarchy_truth.json); the KPI and
analysis pass is budgeted SEPARATELY from run wall (it re-reads full
event streams) and does not count against the 3 h per-run cap.

Roles:

- Runs 1-2 (+3-4 twins): the PRIMARY ABSTRACTION INSTRUMENT at the
  charter's long horizon, 2 seeds. Carries K28 STABLE+ACCURATE at
  >= 100k, the K23 length-robustness clause, W-1 full-merge
  maturation, and long-horizon K25 with same-seed twins.
- Runs 5-6 (+7-8 twins): the verdict-matrix world at the 20k grain
  where the flat build's measured failures live (K7's 4/4 ARI loss;
  the W-2 prediction deficit 57.5 vs 61.9 pct). Twins on BOTH seeds
  make the deficit probe cross-seed.
- Run 9: the duplicate + sub-kind instrument (K14 completion against
  the measured zero-full-merge record; K15/K17 on glider-cw/ccw
  sub-kind pairs). No twin by design: K25 reports NOT-EXERCISED on
  this run and its verdict rests on the five twinned runs.
- Runs 10-11: the resampling world (new individuals forever) --
  K19's sublinear-in-individuals-vs-B-FLAT clause and the richest
  first-encounter supply for K25.

--------------------------------------------------------------------------
## 2. Pre-registered pace-cap contingency (registered NOW, not post hoc)
--------------------------------------------------------------------------

If a threetier 100k run's cumulative average pace falls below 9.5 t/s
at any poll before tick 50000 (the pace at which 100k cannot finish
under the 3 h cap), the run is stopped at the 50000-tick checkpoint
and scored as a 50k run -- still the charter 2.3 standard-stability
horizon -- and the vacated 100k slot re-registers in a later wave.
This contingency prices wall clock only; no clock, target, or verdict
rule changes under it.

--------------------------------------------------------------------------
## 3. Frozen derived clocks (charter F-8; computed BEFORE launch)
--------------------------------------------------------------------------

Computed by src/kpi.py derive_clock_register() from the frozen ledger
fillings (FILL-25 crossing arithmetic; FILL-3 model-scoped null;
alpha_e = 1e-3 declared by SMD 2.9/SM-7 and frozen in the ledger).
Scoring re-derives and any mismatch is a charter violation.

  alpha_e ............................... 0.001
  boundary .............................. ln(1/alpha_e) = 6.907755278982137 nats
  band coefficient ...................... 0.798 (SM-2)
  crossing convention ................... smallest n with n*rate - 0.5*ln(n) >= boundary  (FILL-25)
  pair trigger, per stream .............. 27 deduplicated events (SMD 2.6 t*)
  per-channel SHARED certificate ........ 27 deduplicated events of EACH exercised channel (SMD 2.8)
  distinctness at rho = 1.74 ............ 19 events (worked SMD 3.2 case)
  guard at standardized margin 2.5 ...... 3 events

Verdict consumers in wave 1: K14's latency ratio is judged against
the 27-events-per-exercised-channel full-merge clock (completion
latency / clock-implied supply time, computed on the pair's own
deduplicated event supply). The K13, K26, and K9-monopoly clocks
derive from the SAME frozen arithmetic and are inherited by their
dedicated waves' registrations. The frozen fillings themselves are
the modification-ledger.md entries listed in the manifest
(FILL-1..31, MOD-1..4, INT-FILL-1..9 as renumbered, INT-MOD-1..3),
frozen at sha256 5db0e262...9109c61; any ledger change invalidates
affected verdicts and forces re-registration (charter 2.6).

Statistical conventions (charter 1.4 / 2.2, restated as binding here):
0.05 one-sided pre-registered significance; 10000 seeded draws with
rng = default_rng(harness_seed + 20260804) (FILL-26); the AN-2b power
guard everywhere a rate or row is judged; majority > 1/2 grain
conventions; k for k-means baselines = true kind count
(baseline-favoring); B-APP's declared conservative input narrowing
(FILL-27) applies to every K23/K25 comparison.

--------------------------------------------------------------------------
## 4. Tier-1 KPI register: pre-registered targets and power requirements
--------------------------------------------------------------------------

Wave-1 target set (23 KPIs): K1-K7, K10, K11, K12 (Tier-2
diagnostic), K14-K25 except K13, and K28. Every Tier-1 KPI the
wave-1 worlds can exercise is targeted (W-1); the four dedicated-wave
Tier-1 KPIs are registered as deferred in Section 5. Verdict
vocabulary per charter 2.1; UNDERPOWERED and PRECONDITION-EMPTY never
convert to PASS.

GROUP ACQ
- K1 concept creation tracks true novelty. TARGET: creation
  coincidence beats the 10k-draw time-permutation null at 0.05
  one-sided against the W1 novelty log (novelty classes per F-3);
  genuinely novel late arrivals served in their first closed
  encounter; birth rate falls (D-TREND). POWER: AN-2b on every rate
  clause; adequacy 0.5(ii) >= 10 world-novelty events in the
  stationary window.
- K2 context acquisition + regime association. TARGET: regime-class
  association vs the GENERATIVE schedule (regime.jsonl) under the
  block-permutation null, 0.05 one-sided -- the clause the flat build
  measurably failed (ARI 0.000-0.027), so it is known-discriminative;
  situation-type ARI reported DESCRIPTIVE ONLY (F-2). POWER: AN-2b;
  block permutation preserves schedule autocorrelation.

GROUP SPINE
- K3 no collapse. TARGET: kind-grain (proj_kind, D-LINEAGE) top
  commit share not above the world's top kind marginal by the
  one-sided exact test; >= 2 kind-grain lineages whenever >= 2 kinds
  familiar (FILL-26 familiarity); proj_root share diagnostic only
  (F-1).
- K4 no explosion. TARGET: per-individual, per-kind, per-type
  denominator ratios bounded with falling creation (D-TREND, 0.05);
  root sweep under adoption. The measured near-duplicate accumulation
  (gate W-1: GC 107 concepts / 347 contexts at 800 ticks vs the
  carried learner's 7/14) makes this a live discriminator at 20k+.
- K5 individual purity + re-match. TARGET: re-encounter novelty at
  statistical zero (AN-2b-guarded); L-IND above D-PERM chance (10k
  permutations, 0.05); purity trend not declining. PAIRING: quotable
  only with K7 in the same runs (T-A).

GROUP LEVEL
- K6 kind-level landing. TARGET: A5 clauses on the FILL-31 population
  (individual unfamiliar AND kind familiar at commit tick):
  kind-level landing dominant, misroute detector (DECISION-22 trap
  signature; FILL-7/MOD-1 residual gap) reported with magnitudes,
  clause (iv) per-individual resolution fraction first-vs-last
  quarter with decline forbidden (one-sided exact).
- K7 kind recovery [HEADLINE]. TARGET: canonical proj_kind ARI beats
  the appearance-only k-means baseline (k = true kind count) by the
  10k joint bootstrap at 0.05, per scored run -- REVERSING the flat
  build's measured 4/4 failure (ARI 0.190-0.363 vs k-means
  0.558-0.592); projected not significantly worse than unprojected;
  B1 parent-recall = 1 on trigger-eligible kinds (threetier's 3-level
  hierarchy_truth.json; GC morphs; mule sub-kinds); inverse-purity
  and anti-collapse trends. [H] precondition owner: if no hierarchy
  ever forms, the failure routes HERE exactly once.

GROUP STRUCT
- K10 no spurious parents / no stacking. TARGET: cross-kind spurious
  formations within the family-scoped alpha_e = 1e-3 budget (F-6
  guard: valid only with zero K19 spawn-invariant violations);
  surviving spurious parents zero or audited-starved; zero vacuous
  levels (T1); depth <= true levels + 1 (threetier true levels = 3)
  with the journaled-transient audit; falling intermediate-parent
  creation.
- K11 exactly-once. TARGET: zero unlawful multi-top lineage-channel
  states under the FILL-29 sanctioned-origin enumeration, provenance
  recomputed from events.jsonl at every dump (AMD 7.3 probe);
  deliberately absolute -- no power floor. NOTE: FILL-29 is a pending
  charter amendment (gate W-4); verdicts citing K11(i) must cite it.
- K12 override fidelity [Tier-2]. TARGET: precision/recall vs the
  generative divergent-channel templates (hierarchy_truth.json)
  beats the permutation baseline; improving trends. Diagnostic,
  never wave-blocking; escalatable.

GROUP CONSOL
- K14 true-duplicate consolidation. TARGET: completion for every
  nominated true-duplicate pair (duplicates.jsonl: GC fuzzit
  respawns, mule scheduled re-encounters, threetier molts); latency
  ratio to the FROZEN clock (27 deduplicated events of each exercised
  channel, Section 3); NO AGE WALL (the F13 regression test); must
  beat the measured record of ZERO certified full merges in every
  as-written run to date (gate W-1 -- the wave's first watch item).
  POWER: pairs with supply below the clock-implied requirement report
  UNDERPOWERED via the G7 audit, never PASS, never FAIL.
- K15 sub-kind pairs must not merge. TARGET: above-band destructive
  merges within the alpha_e budget (F-6 guard); SM-25 residue
  visible; modal closure never consolidation; sub-band pairs routed
  to K17's matrix. Instruments: mule glider-cw/ccw, threetier
  sub-kinds, GC morphs.
- K16 dissolution for vacuous children only. TARGET: recall = 1 on
  non-starved vacuous children (W8 vacuousness flags); zero
  zero-evidence dissolutions (T1); false dissolutions within budget;
  no accumulation of vacuous children.

GROUP MONITOR
- K17 verdict confusion matrix. TARGET: per-row correctness against
  the W8 pair oracle under the frozen theory-correct verdict map;
  every row judged ONLY under the AN-2b power guard (F-4: no bare
  count floor) -- rows where both outcomes are unreachable report
  UNDERPOWERED; destructive-error cells zero.
- K18 false-fire AND under-firing. TARGET: false fires within the
  family-scoped alpha_e budget, denominator never pooled across
  families (F-6); clause (iii): ZERO missed in-theory-visible
  TRUE-NEW events with adequate supply (the mandatory T-B
  counterpart; visibility_class per FILL-9 scopes out
  scene-only-regime blindness as UNTESTABLE-by-design, never FAIL).

GROUP STAB
- K19 cost bounds. TARGET: candidate-scan stationary slope CIs;
  per-window wall-time stationary slope CI containing 0 OR the
  same-box same-seed B-FLAT twin comparison (F-5 forms only);
  sublinear-in-individuals vs B-FLAT in the resampling world
  (objectworld twin); spawn invariant <= 1 pair per co-activation
  event, top-two only, ZERO violations (feeds F-6); monitor
  population converges (FILL-16 retirement); every long run
  finishes. PAIRING: unquotable without K14 completion and K18(iii)
  in the same runs (not-by-inertness).
- K20 structural convergence. TARGET: T_conv exists with
  T_conv <= T/2 per run (measured output, window-grain scan);
  stationary slopes world-explained; ground-truth agreement scored
  ONLY via K7 (R-1); transform count series in scope.
- K21 churn decays to the world's rate. TARGET: falling structural
  event rate (exact conditional test, AN-2b-guarded); EVERY
  stationary structural event world-attributable, individually
  adjudicated via the W1 novelty log with novelty classes;
  births-per-novelty ratio DIAGNOSTIC only (F-3).
- K22 no oscillation. TARGET: zero fresh-evidence-rule violations
  (INT-FILL-2 licensing); zero unattributed stationary reversals;
  falling reversal rate; growing evidence-priced gaps; resurrection
  detector zero across FILL-5/FILL-19 reopenings.
- K23 prediction vs baselines. TARGET: per-tier confirm/log-loss
  beats persistence and B-APP (10k bootstrap, 0.05, emission-coverage
  aware -- a silent channel counts below-persistence, T-F); length
  robustness at 100k on the threetier pair (the 50k GC-s4 regression
  precedent makes this clause live); no tier below persistence in
  any quarter.
- K24 context-conditioned prediction. TARGET: conditioned improvement
  over unconditioned (the directive-6 criterion) with the measured
  0.17-0.31 night-loss gap closing on GC; phase-independent controls
  (patroller) unmoved; B15's prediction-recovery clause scored here
  (R-5).
- K25 first-encounter transfer [HEADLINE]. TARGET: C6 in full on the
  five twinned runs -- n = 1 advantage vs the same-seed B-FLAT twin
  on identical paired cases (sign test, 0.05 one-sided); >= B-APP
  and >= B-PERS; no crossover penalty at ANY data-owned n (FILL-30);
  veteran-gap deficit significantly smaller than B-FLAT's (paired
  per-case one-sided sign test, FILL-30 realization); provenance
  counterfactual -- the advantage must VANISH when
  inherited-provenance emissions are excluded (T-H: inheritance
  load-bearing, not decorative); kind-novel control unmoved. B6
  log-loss form as supporting evidence, single-scored. POWER: >= 20
  transfer cases per scored run (charter-owned design convention; a
  shortfall is remedied by longer runs or richer worlds, never by
  relaxing the clause -- expected supply: OW resampling and GC
  respawns are the richest sources).
- K28 composite. TARGET: STABLE(run) = K19-K22 all PASS with
  T_conv <= T/2 and adequacy 0.5(i)-(iii) met; ACCURATE(run) =
  K23 + K24 PASS. Required on BOTH threetier 100k runs (the wave's
  long-horizon evidence for the paramount stability lens) and
  computed on every scored run.

--------------------------------------------------------------------------
## 5. Deferred Tier-1 KPIs (registered, not targeted in wave 1)
--------------------------------------------------------------------------

Per charter Section 3 wave markings and Section 7 instrumentation:

- K9, K27 (context waves): require W5 situation instances, which no
  gym yet emits as generative structure. Deferred to the dedicated
  context wave.
- K13 (plant waves): requires the W6 late-shared channel plant, not
  yet built. Deferred.
- K26 (regime waves): requires the W4 wall-size variant runs; the
  variant gyms exist (threetier_walldouble, threetier_wallhalf) and
  are RESERVED for the dedicated regime wave.
- K8 (Tier-2, occlusion wave): requires the W7 degraded-channel
  verification. Deferred.

W-4 accounting: these accumulate toward UNTESTED and BLOCK the
campaign VALID verdict until a later wave exercises them; deferral
here is scheduling, never omission. Their derived clocks will be
frozen from the same FILL-25 arithmetic at their waves' registration.

--------------------------------------------------------------------------
## 6. Wave PASS/FAIL rule (charter Section 5, instantiated)
--------------------------------------------------------------------------

WAVE 1 IS PASS iff every Tier-1 KPI in the target set (Section 4;
all but K12) reports PASS on every POWERED scored run of the matrix
(the 6 as-written runs), and no Section-4 pairing counterpart FAILs
in the same run set. Anything else is wave FAIL and goes to the
adversarial evaluator for per-clause attribution (implementation bug /
ledgered-modification defect / gym defect / G7-audited starvation /
MECHANISM -- only the last counts toward disproof; charter 2.5).

Instantiated notes:
1. UNDERPOWERED / PRECONDITION-EMPTY never convert to PASS; they
   accumulate per W-4, and a clause passing at 20k but failing at
   100k escalates with the longer run governing.
2. F-6: any spawn-invariant violation voids every alpha-budget PASS
   (K10, K17, K18) in that run.
3. K25 is NOT-EXERCISED on the mule run by design; its verdict rests
   on the five twinned runs. K12 is Tier-2 and never wave-blocking.
4. Pairing table enforcement is mechanical (kpi.pairing_check): every
   targeted do-KPI's counterpart column must be REPORTED in the same
   run set, and a counterpart FAIL blocks the wave.
5. All verdicts are issued by the adversarial evaluator from
   re-derived numbers over retained artifacts only (charter 2.4/W-5)
   and are retained in audits/. Instruments must remain pure-logging
   (byte-identity twin discipline; determinism twins already proven
   at gate).
6. Wave-watch items carried from the gate (pre-registered
   instruments, Section 1 roles and manifest wave_watch): W-1
   full-merge maturation (K14 vs the frozen 27-event clock), W-2 the
   GC prediction deficit (K23/K25 paired probes on both GC twins),
   W-3 throughput telemetry (K19 forms only).

Registered before launch. Any amendment to this registration after a
wave-1 launch requires voiding and re-registering the affected runs.
