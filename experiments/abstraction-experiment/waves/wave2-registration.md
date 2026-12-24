# Wave 2 Registration -- Pre-Registered Run Matrix, Targets, and Clocks

2026-08-05. WAVE-2 REGISTRAR, per charter W-1 (registration before
launch) and F-8 (clocks frozen from the ledger fillings before any
data exist). Machine-readable twin: waves/wave2-manifest.json --
validated by src/kpi.py validate_manifest with ZERO violations before
this document was finalized. NOTHING in this wave launches before this
registration; re-deriving any clock or target after seeing run data is
a charter violation that voids the affected KPI (F-8).

BUILD UNDER TEST: the gate-r5 PASS build (audits/gate-r5.md, rule-4
fidelity clean) plus the three gate REMEDIATE closures recorded at
wave-2 prep (registry.md): R-1 the REM-7(b) context-attribution probe
(waves/rem7-context-attribution.md), R-2 the DECISION-10 devolve
emit-side fields (byte-identity twin proven,
runs/r2-devolve-twin-{pre,post}-gc-t1000-s1), R-3 the trace L4 label.
Module self-tests on this build: merge 0 failures, kpi 17/17,
hierarchy 0 failures, shadow_monitors 30/30. Ledger frozen at sha256
2c0ad7904ebb7cf809eaaee274d8db7cee896f1cd8f105e2981d4643e12f54c6
(Section 4); any ledger change after this point invalidates affected
wave-2 verdicts and forces clock re-derivation and re-registration
(charter 2.6).

--------------------------------------------------------------------------
## 0. The wave-2 questions (from wave-1 evaluation + gate-r5 + registry)
--------------------------------------------------------------------------

Q-a ORGANIC CERTIFIED FULL MERGES AT SCALE. The measured record to
  beat is ZERO certified organic full merges in every as-written run
  of the campaign (wave-1: 0 against 332-5884 nominated true-duplicate
  pairs per run; rem124 confirmation on the amended selector: 0 at
  2000 ticks, 3 mule seeds, with the driving quantity isolated as
  early terminal DIVERGENT on newborn-veteran pairs -- registry Q-1).
  Instrument: mule at long horizon (10x the rem124 horizon), >= 2
  seeds -- scheduled re-encounter duplicate pressure, FILL-5 reopen
  supply first observable beyond 2000 ticks (0 reopens measured at
  2000). Verdict owners: K14 (completion + latency vs the frozen
  27-event clock, G7-audited per REM8-FILL-3), K15/K17 (the W8 pair
  oracle is live for the first time this wave).

Q-b HIERARCHY FORMATION LATENCY UNDER FULL CERTIFICATION. The FILL-21
  AMENDED selector decides shape only at full certification; threetier
  formed NO hierarchy at small horizons on the remediated build (58/58
  consolidations deferred at 8000 ticks; wave2prep 20k probe: 0
  concept parents at 20000 ticks). Wave 2 must measure whether parents
  form within the evidence the worlds actually supply at real horizons
  (K7 [H] precondition owner, K10 depth/headroom, K14 latency), on
  threetier AND threetier-hard -- and if not, whether that is evidence
  supply (G7), a filling defect, or mechanism (charter 2.5).

Q-c INHERITANCE / TRANSFER KPIs NOW TESTABLE. FILL-36 wired the
  prediction L4 rung with W10 provenance (gate-r5: 12326
  inherited-provenance emissions live on GC at 1000 ticks), so
  K25(i)/(v) and K23(iii-inherited) are exercisable for the first
  time. Instruments: gridcreatures and objectworld with same-seed
  B-FLAT twins (K25's verdict form requires the twin; K7's headline
  comparison and K19's resampling clause need them too);
  threetier-hard with its twin (FILL-32 pulls both arms off the D-8
  confirm ceiling so K24/K25 clauses can bite).

Q-d CONTEXT TIER POST-SYMMETRY. The REM-1/2 selector applies
  tier-symmetrically, and the rem7 attribution probe fixed the
  baseline: 80-92 percent of GC context births fire MID-SPELL
  (trigger-filling), with a small real world-driven excess (+0-window
  world-adjacency 8.5/9.4 pct vs 7.6 pct chance, p < 0.0001 both
  seeds). Wave 2 re-scores K2(ii)-family clauses and the context
  population trajectory on gridcreatures: consolidation pressure plus
  re-election must pull the mid-spell residue DOWN, and the
  world-driven excess (positive control) must SURVIVE; a fix that
  flattens world-adjacency below chance is over-suppression.

--------------------------------------------------------------------------
## 1. Run matrix (12 launches; 8 scored runs + 4 B-FLAT twins)
--------------------------------------------------------------------------

Every launch passes --max-wall-seconds 10800 (MOD-6 in-harness cap;
wall-model r5 rule R-2: THE CAP IS THE CONTRACT -- the registration
registers the cap, not a completion promise). Planned walls are
computed from the post-fix probe fits of Section 2; all planned walls
are <= 3 h. PYTHONHASHSEED=0; detached setsid nohup launches; all
evidence retained under runs/.

|  # | run id                                | gym          | seed |  ticks | config     | planned wall (basis)         | risk (R-1) |
|----|---------------------------------------|--------------|------|--------|------------|------------------------------|------------|
|  1 | wave2-threetier-t100000-s1            | threetier    |  1   | 100000 | as-written | 10213 s (2.84 h)             | UNBOUNDED-RISK; 50k checkpoint |
|  2 | wave2-threetier-t60000-s2             | threetier    |  2   |  60000 | as-written |  3956 s (1.10 h)             | UNBOUNDED-RISK; 50k checkpoint |
|  3 | wave2-threetier-hard-t60000-s1        | threetier-hard| 1   |  60000 | as-written |  6059 s (1.68 h) ratio basis | UNBOUNDED-RISK; 50k checkpoint; see 2.3 |
|  4 | wave2-threetier-hard-t60000-s1-bflat  | threetier-hard| 1   |  60000 | b-flat     |  3886 s (1.08 h)             | bounded (see 2.4) |
|  5 | wave2-mule-t20000-s1                  | mule         |  1   |  20000 | as-written |  7839 s (2.18 h)             | UNBOUNDED-RISK |
|  6 | wave2-mule-t20000-s2                  | mule         |  2   |  20000 | as-written |  7839 s (2.18 h, s1 basis)   | UNBOUNDED-RISK |
|  7 | wave2-gridcreatures-t16000-s1         | gridcreatures|  1   |  16000 | as-written |  7465 s (2.07 h)             | UNBOUNDED-RISK |
|  8 | wave2-gridcreatures-t16000-s1-bflat   | gridcreatures|  1   |  16000 | b-flat     |   854 s (0.24 h)             | UNBOUNDED-RISK (small) |
|  9 | wave2-gridcreatures-t16000-s2         | gridcreatures|  2   |  16000 | as-written |  7465 s (2.07 h, s1 basis)   | UNBOUNDED-RISK |
| 10 | wave2-gridcreatures-t16000-s2-bflat   | gridcreatures|  2   |  16000 | b-flat     |   854 s (0.24 h, s1 basis)   | UNBOUNDED-RISK (small) |
| 11 | wave2-objectworld-t10000-s1           | objectworld  |  1   |  10000 | as-written |  5554 s (1.54 h)             | UNBOUNDED-RISK (convex precedent) |
| 12 | wave2-objectworld-t10000-s1-bflat     | objectworld  |  1   |  10000 | b-flat     |  1415 s (0.39 h)             | UNBOUNDED-RISK (convex precedent) |

Roles:

- Run 1: the PRIMARY ABSTRACTION INSTRUMENT at the charter long
  horizon. Q-b formation latency at the longest horizon; K23(iv)
  length robustness scored on the OBSERVED span (REM8-FILL-2); K28
  long-horizon evidence; fills the charter-2.3 >= 100k row IFF the
  observed span reaches 100k.
- Run 2: cross-seed formation latency; directly revisits the wave-1
  W-4 length escalations (K1(i) coincidence, K5(iii) purity trend,
  K11(i) 27 unlawful states, all measured failing at 56k on seed 2)
  at 60k on the remediated build. With run 1 it fills threetier's
  ">= 2 seeds at >= 50k" row (if observed).
- Runs 3-4: the prediction-power instrument (FILL-32). K24/K25 with
  both arms off the confirm ceiling (probe-scale baseline: 0.9371 vs
  0.9501 overall, 1127 vs 880 failed outcomes); Q-b formation latency
  under jitter (molt_period 750 doubles duplicate/transfer supply: 80
  molts in 60k); K14 duplicate pressure at the second world.
- Runs 5-6: the Q-a instrument. Organic certified full merges at
  scale on mule's scheduled re-encounter duplicate supply; K15/K17 on
  glider-cw/ccw sub-kind pairs via the W8 oracle; FILL-5 reopen
  supply. No twins by design: K25 reports NOT-EXERCISED on mule (as
  registered in wave 1).
- Runs 7-10: the verdict-matrix world, 2 seeds with twins. Q-d
  context tier (mid-spell residue, world-adjacency positive control,
  context population vs the 13.7k/4-labels baseline); K7 HEADLINE
  reversal watch (wave-1: ARI 0.006 vs k-means 0.627 and below its
  own flat twin's 0.363); K25/K24 with twins; K14 fuzzit-respawn
  duplicate supply.
- Runs 11-12: the resampling world. K19
  sublinear-in-individuals-vs-B-FLAT; K25 on the richest
  first-encounter supply (wave-1 bright spot: matching-side +139/-77
  p=0.0000 WITHOUT L4 -- wave 2 measures it WITH prediction-side
  inheritance live); MOD-5 base-cost verification at scale on both
  arms.

--------------------------------------------------------------------------
## 2. Wall-clock basis (wall-model r5, rules R-1..R-5 applied)
--------------------------------------------------------------------------

2.1 RE-MEASUREMENT ON THE RE-GATED BUILD (rule R-4). The five
Section-2.2 probes were re-run on THIS build (same seeds, same
2000-tick form), plus a 20000-tick threetier confirmation series, a
5000-tick mule probe, and b-flat re-measures (MOD-5 touched base-scan
paths, so pre-fix b-flat coefficients may not carry; rule R-5 budgets
twins separately). Probe runs retained: runs/wave2prep-* (+ .log
files). Fit script and output retained: tmp/wave2-wallfit.py,
tmp/wave2-wallfit-output.txt (numpy OLS on timing.jsonl 1000-tick
windows; the r5 model form sec/tick = a + b*M,
M = live_concepts + live_contexts + relationship_nodes). Probes ran
concurrently (shared box), so measured paces carry co-load and are
conservative (planned walls err high).

2.2 MEASURED POST-FIX FITS (from tmp/wave2-wallfit-output.txt):

  probe run (runs/wave2prep-*)        a (s/t)    b (s/t/M)   R^2    M range        dM/1000t  cum t/s
  ----------------------------------  ---------  ----------  -----  -------------  --------  -------
  threetier 20k as-written            +0.00935   2.512e-05   0.988  163-1532            72     30.2
  threetier 2k as-written             +0.00337   4.846e-05   (2pt)  163-276            113     71.4
  threetier-hard 2k as-written        -0.01847   1.702e-04   (2pt)  190-261             71     50.2
  threetier-hard 2k b-flat            +0.01342  -3.288e-05   (2pt)  62-118             -56     95.6
  gridcreatures 2k as-written         +0.03180   3.727e-06   (2pt)  14639-29213      14574      8.8
  gridcreatures 2k b-flat             -0.00393   2.780e-05   (2pt)  591-801            210     64.9
  objectworld 2k as-written           -0.04809   8.330e-05   (2pt)  1072-2521         1449      9.8
  objectworld 2k b-flat               -0.01016   2.435e-05   (2pt)  1142-2388         1246     30.5
  mule 5k as-written                  -0.04886   7.670e-04   0.961  82-301              55     12.2

  Post-fix vs pre-fix shape: threetier is ~4x faster at matched span
  (REM-1/2 removed the hoist storm: 0 concept parents, M 1532 at 20k
  vs wave-1's 320 concepts/1605 relationship nodes at 30k);
  gridcreatures is UNCHANGED (the context-tier mass leak is untreated
  at wave grain -- exactly what Q-d measures; dM ~14.6k/1000t);
  objectworld improved ~2x (MOD-5) but remains the steepest
  as-written decay; mule's cost is transform-mass-driven (M stays
  tiny while pace decays; the linear-in-M fit is adequate only
  because M and transform mass co-grow -- same caveat as r5's mule
  row). Negative intercepts (OW, mule, GC b-flat) = convex pace
  growth; projections beyond measured M are UNBOUNDED-RISK (r5
  Section 1) and are covered by the cap, never by optimism.

2.3 PLANNED WALLS (linear-M projections; full table in
tmp/wave2-wallfit-output.txt): threetier 100k = 10213 s (2.84 h,
M_end ~7.3k = 4.8x the fitted range: UNBOUNDED-RISK); threetier 60k =
3956 s; threetier-hard 60k stated on THREE bases, all registered:
base-threetier coefficients (r5 Section 2.2 carry rule) 3910 s
(1.09 h); the measured hard/base window-2 pace ratio 1.55 applied to
the base projection 6059 s (1.68 h) = THE PLANNED WALL; the own
2-point fit (steep because hard's transform mass grows ~2.8x base's)
21862 s (6.07 h) = the pessimistic bound, which EXCEEDS the cap -- if
hard is on that trajectory the cap truncates at ~40-50k observed and
the run scores at its observed span. Mule 20k = 7839 s; 24k projects
3.17 h (over plan) and 50k projects 14.2 h: mule 20000 is the longest
feasible mule horizon. GC 16k = 7465 s; 18k projects 2.60 h but
wave-1 measured dM ACCELERATING on GC, so 16000 keeps a real margin;
20k projects 3.20 h (over plan). OW 10k = 5554 s; 12k projects 2.25 h
with the convex precedent (pre-fix OW b-flat fell to 0.29 t/s), so
10000 is registered.

2.4 TWIN BUDGETS (rule R-5). GC b-flat 16k = 854 s; OW b-flat 10k =
1415 s (both convex-risk, capped); threetier-hard b-flat 60k = 3886 s
by its own (noisy) fit, and bounded above by the only long b-flat
measurement in the campaign (pre-fix threetier b-flat 100k in
10342 s -> 60k <= ~6.2 ks on that basis) -- under the cap on every
basis.

2.5 CHECKPOINT RULE (rule R-3, pre-registered). Runs 1-3 (>= 50k
slots): at the 50000-tick checkpoint the remaining wall is re-derived
from the run's OWN timing.jsonl with the r5 model form (script
re-runnable by any auditor); a run whose re-derived remainder exceeds
its remaining cap budget is expected to cap-truncate and is scored at
its observed span (REM8-FILL-2 observed-span scoring). No external
poller is an enforcement mechanism (CV-4); the in-harness cap is.

2.6 CHARTER-2.3 SHORTFALLS, RECORDED EXPLICITLY (W-4 accounting):
  - The ">= 1 seed at >= 100k per headline gym" row is attempted ONLY
    on threetier (run 1, planned 2.84 h under UNBOUNDED-RISK). If the
    cap truncates below 100k observed, the row remains UNFILLED and
    K23(iv) reports UNDERPOWERED with the UNOBSERVED marker -- never
    PASS, never FAIL (REM8-FILL-2). No other gym can reach 100k under
    a 3 h plan on this build: GC 100k and OW 100k are order 10x-40x
    over budget; mule 50k alone projects 14.2 h.
  - The 20k seed-grain rows: GC registers 16000 (20k projects 3.20 h,
    over plan) and OW registers 10000 (20k projects 6.44 h) -- both
    SHORTFALLS against the 2.3 grain, remediable only by further cost
    reduction or acceptance of truncated spans; mule meets the 20k
    grain.
  - The resampling-world long-horizon clause (2.3 "at least one of
    them a resampling world") remains UNFILLED this wave (OW cost).
  - The 4-seeds-per-headline-world row remains owed across waves
    (this wave adds seeds 1-2 at 16k on GC, seeds 1-2 at 20k on mule,
    seeds 1-2 on threetier at 100k/60k).
  These shortfalls accumulate under W-4: they block the campaign
  VALID verdict until later waves (or further cost work) fill them;
  they do not block this wave's questions.

--------------------------------------------------------------------------
## 3. Frozen derived clocks (charter F-8; computed BEFORE launch)
--------------------------------------------------------------------------

Computed by src/kpi.py derive_clock_register() from the CURRENT
frozen ledger (FILL-25 crossing arithmetic; FILL-3 model-scoped null;
alpha_e = 1e-3 per SMD 2.9/SM-7). The clock-owning fillings were NOT
touched by the remediation round, so every value is IDENTICAL to the
wave-1 registration -- re-verified on this build before launch;
scoring re-derives and any mismatch is a charter violation:

  alpha_e ............................... 0.001
  boundary .............................. ln(1/alpha_e) = 6.907755278982137 nats
  band coefficient ...................... 0.798 (SM-2)
  crossing convention ................... smallest n with n*rate - 0.5*ln(n) >= boundary (FILL-25)
  pair trigger, per stream .............. 27 deduplicated events (SMD 2.6 t*)
  per-channel SHARED certificate ........ 27 deduplicated events of EACH exercised channel (SMD 2.8)
  distinctness at rho = 1.74 ............ 19 events (worked SMD 3.2 case)
  guard at standardized margin 2.5 ...... 3 events

Verdict consumers in wave 2: K14's latency ratio (and the K27-form
context-tier duplicate scoring) is judged against the frozen 27-event
per-channel full-merge clock; the K14(i) G7 audit (REM8-FILL-3)
judges a shared object's ground-truth attended supply against the
SAME frozen clock; the FILL-21 AMENDED deferral earns on this clock
with NO re-derivation. K13/K26/K9-monopoly clocks derive from the
same arithmetic and remain inherited by their dedicated waves.

--------------------------------------------------------------------------
## 4. Ledger freeze (charter 2.6)
--------------------------------------------------------------------------

modification-ledger.md frozen at sha256
2c0ad7904ebb7cf809eaaee274d8db7cee896f1cd8f105e2981d4643e12f54c6,
2026-08-05, BEFORE any wave-2 launch. Entries in force (all STATUS
implemented): FILL-1..FILL-37 (FILL-21 and FILL-23 as AMENDED;
FILL-12 with its gate-R3 DEV-4 addition; FILL-29 with its REM8
amendment), MOD-1..MOD-6, INT-FILL-1..2, INT-FILL-4..9,
INT-MOD-1..3, REM6-FILL-1..2, REM8-FILL-1 (as amended at the R-2
closure)..REM8-FILL-3. Author-decision items remain OPEN and queued
(registry.md queue: SM-22 reading, FILL-34 scope limits, FILL-29 +
INT-MOD-3 adopt/reject, alias vocabulary, UNOBSERVED verdict, Q-1
route (b), MOD adopt/reject) -- wave-2 verdicts turning on any of
them must cite the pending item. The FOUR UNTRIED Q-1 in-rules routes
recorded in FILL-21 AMENDED are deliberately NOT implemented in this
build: wave 2 measures the amended selector as gated, and those
routes belong to the post-wave evaluator round if organic full merges
remain 0 (charter D-2 sequencing, no mid-wave changes).

--------------------------------------------------------------------------
## 5. Tier-1 targets and power requirements (pre-registered)
--------------------------------------------------------------------------

TARGET SET (23 KPIs, validated zero-violation against the charter
pairing table): K1-K7, K10, K11, K12 (Tier-2 diagnostic), K14-K25
except K13, K28. exercises = [] (base machinery): the dedicated-wave
KPIs K8 (occlusion/W7), K9+K27 (context instances/W5), K13
(plant/W6), K26 (regime/W4 variants) remain registered-deferred and
accumulate under W-4 -- deferral is scheduling, never omission.
The wave-1 target definitions (wave1-registration.md Section 4) are
incorporated unchanged EXCEPT the deltas below, which follow from
instruments that now exist:

- K14: clause (i) now carries the wired G7 starvation audit
  (REM8-FILL-3): FAIL iff any incomplete nominated true-duplicate
  pair is unexcused (world-side supply >= the frozen clock);
  UNDERPOWERED only when every exception is audited-starved. The
  record to beat stands: ZERO certified organic full merges.
- K15, K16, K17: EXERCISED for the first time (W8 pair oracle +
  vacuousness flags, REM6-FILL-1; wave-1 CV-1 closes). Confusion-
  matrix rows judged only under the AN-2b power guard (F-4).
- K25: fully scorable for the first time -- provenance
  counterfactual (v) live via FILL-36/W10 provenance tags; clauses
  per FILL-30; POWER: >= 20 transfer cases per scored twinned run
  (design convention; shortfalls remedied by supply, never by
  relaxing). Scored on runs 3, 7, 9, 11 (the twinned scored runs);
  NOT-EXERCISED by design on runs 1, 2, 5, 6 (no twins).
- K23: emission-coverage-aware per tier including the INHERITED tier
  (now emitting); K23(iv) scored ONLY on run 1's OBSERVED span
  (>= 100k observed required; else UNDERPOWERED + UNOBSERVED marker).
- K24: B-FLAT arm carries clause (i) (gate-r5 N-4); the
  pooled-transform counterfactual arm is NOT-EXERCISED (pending
  dump-replay tooling) and must be reported as such, never silently
  absent. Scored where twins exist (runs 3, 7, 9, 11).
- K2: regime-association clause (b) vs the generative schedule as in
  wave 1; the ACQUISITION face (ii) is scored against the rem7
  baseline (Section 0 Q-d): mid-spell residue must fall, the
  world-adjacency excess must survive.
- K19: spawn invariant zero-violation feeds the F-6 guard as before;
  the wall-time verdict uses within-run stationary slope CIs and the
  same-seed twin comparisons only (F-5).

POWER / ADEQUACY (charter 1.4, 2.2, 2.3; Lens C 0.5): 0.05 one-sided
pre-registered; 10000 seeded draws, rng = default_rng(harness_seed +
20260804) (FILL-26); AN-2b power guard on every judged rate/row;
adequacy conditions 0.5(i)-(iii) computed on the stationary window of
every scored run's OBSERVED span (unmet adequacy = UNDERPOWERED,
never PASS, never FAIL); PYTHONHASHSEED=0 for every probe and
analysis pass; alias resolution through structural events (C7-
extended, REM8-FILL-1) precedes every clustering statistic; all
instruments remain pure-logging (byte-identity twin discipline; the
devolve-field twin proof is retained at
runs/r2-devolve-twin-{pre,post}-gc-t1000-s1).

--------------------------------------------------------------------------
## 6. Wave PASS/FAIL rule (charter Section 5, instantiated)
--------------------------------------------------------------------------

WAVE 2 IS PASS iff every Tier-1 KPI in the target set reports PASS on
every POWERED scored run of the matrix (the 8 as-written runs), and
no Section-4 pairing counterpart FAILs in the same run set. Anything
else is wave FAIL, adjudicated by the adversarial evaluator with
per-clause attribution (implementation bug / ledgered-modification
defect / gym defect / G7-audited starvation / MECHANISM; only the
last counts toward disproof -- charter 2.5).

Instantiated notes:
1. UNDERPOWERED / PRECONDITION-EMPTY never convert to PASS and
   accumulate toward UNTESTED (W-4); a clause that passes at a short
   horizon and fails at a longer one escalates with the longer run
   governing. Truncated runs are scored at their OBSERVED spans
   (REM8-FILL-2); an un-audited starvation excuse is a FAIL.
2. F-6 guard: any K19 spawn-invariant violation voids every
   alpha-budget PASS (K10, K17, K18) in that run.
3. K25 is NOT-EXERCISED on runs 1, 2, 5, 6 by design; its verdict
   rests on the four twinned scored runs. K12 is Tier-2, never
   wave-blocking.
4. If no hierarchy forms on a world with G7-adequate trigger supply,
   the failure routes to K7 exactly once as [H] precondition owner
   (charter 2.1) -- the Q-b question answered in the negative is a
   K7 FAIL with attribution owed, not a silent PRECONDITION-EMPTY.
5. Pairing-table enforcement is mechanical (kpi.pairing_check);
   every wave verdict is issued by the adversarial evaluator from
   re-derived numbers over retained artifacts only (charter 2.4/W-5)
   and retained in audits/.
6. Pre-registered wave-watch instruments (manifest wave_watch):
   W2-1 organic-full-merge census + K14 latency vs the frozen clock
   (Q-a; on 0-merge persistence with G7-adequate supply the FILL-21
   AMENDED route list goes to the evaluator); W2-2 first-parent
   formation ticks + deferred-consolidation census vs the 58/58-at-8k
   baseline (Q-b); W2-3 the rem7 probe re-run as-is on wave-2 GC
   artifacts (Q-d; baseline mid-spell residue 80-92 pct, positive
   control preserved); W2-4 per-window throughput telemetry and a
   wave-2 refit of the wall model for wave 3 (K19 forms only, F-5).

Registered before launch. Any amendment to this registration after a
wave-2 launch requires voiding and re-registering the affected runs.
