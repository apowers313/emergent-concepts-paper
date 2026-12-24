# Wall-Clock Model r5 -- corrected pace inputs for wave-2 registration

2026-08-05, REM-9 fixer (wave-1 remediation round). Remediates the
wave-1 registration's wall-model failure (wave1-evaluation.md CV-5 and
run-disposition table: every expected-wall basis was measured at
800-1500 ticks and extrapolated 5-30x wrong at 15k-56k because
throughput decays with accreted structure, D-4). This document gives
(1) the corrected MODEL FORM, (2) measured coefficients on the
CURRENT build, (3) measured milestone walls, (4) binding registration
rules for wave 2.

BUILD STATUS BANNER (read first): these numbers are measured on the
build as of 2026-08-05 -- the wave-1 learner code (src/ learner core
unchanged since the wave-1 launches) PLUS harness.py's REM-8(a)
in-harness wall cap (--max-wall-seconds) PLUS the FILL-32
threetier-hard gym. The REM-1/2/3/4/5 learner fixes had NOT landed
when these probes ran (the remediation fixers were still in flight),
so every as-written coefficient here is the PRE-FIX build's pace: a
FLOOR-SHAPE for planning and a remediation target, NOT the wave-2
registration basis. RULE R-4 below: re-measure on the re-gated build
before registering any as-written slot.

--------------------------------------------------------------------------
## 1. Model form (the CV-5 correction)
--------------------------------------------------------------------------

The wave-1 registration modeled pace as a per-gym CONSTANT measured on
short runs. Wave-1 D-4 showed pace tracks accreted structure, so the
corrected model is linear in structure mass:

    sec_per_tick(window) = a + b * M(window)
    M = live_concepts + live_contexts + relationship_nodes

with (a, b) fitted per gym x config by OLS over timing.jsonl 1000-tick
windows (fields are already in every run's timing.jsonl; fitting
procedure in tmp/rem9-wallmodel.py, ~40 lines, re-runnable by any
auditor on retained artifacts alone).

Fit quality on the wave-1 as-written series: R^2 = 0.98/0.94
(threetier s1/s2), 0.99/1.00 (gridcreatures s1/s2), 0.89
(objectworld), 0.63 (mule -- pace is noisier there; use its measured
cumulative wall directly). The linear-in-M form is adequate WITHIN the
measured M range; nothing here licenses extrapolating M itself.

Predicting a wall therefore needs a MASS TRAJECTORY M(t), and that is
where honesty binds: M(t) growth on the pre-fix build is the D-1/D-3
structure leak (gridcreatures ~12,000 mass/1000 ticks and
ACCELERATING). Projections beyond a run's measured M range are marked
UNBOUNDED-RISK and must be covered by the in-harness cap, never by
optimism.

--------------------------------------------------------------------------
## 2. Measured coefficients, current build
--------------------------------------------------------------------------

### 2.1 Wave-1 long series (the at-scale shape; pre-fix learner)

  run (as-written)        a (s/t)   b (s/t/M)   R^2    M range        dM/1000t
  ----------------------  --------  ----------  -----  -------------  --------
  threetier s1 (30k)       0.00275   2.96e-4    0.984  163-1926       ~58
  threetier s2 (56k)       0.05236   2.43e-4    0.936  163-2254       ~34
  gridcreatures s1 (20k)   0.04605   4.60e-6    0.987  11.0k-254k     ~12600
  gridcreatures s2 (18.8k) 0.04038   4.75e-6    0.998  9.7k-200k      ~11000
  mule s1 (20k)            0.07431   5.80e-4    0.634  227-1448       ~65
  objectworld s1 (15.8k)  -0.20576   1.46e-4    0.894  1.4k-19.3k     ~1259

  (objectworld's negative intercept = convex pace growth; treat its
  fit as descriptive of the measured span only.)

  b-flat twins: threetier s1 100k COMPLETED in 10342 s (9.67 t/s
  cumulative, M -> 403); gridcreatures s1 20k in 520 s (38.5 t/s);
  objectworld s1 b-flat is NOT bounded (13.1 -> 0.29 t/s, 16k in
  20668 s, M -> 14.6k) -- the D-4 base-learner scan component lives in
  the carried flat learner on resampling worlds, independent of
  abstraction.

### 2.2 Fresh 2000-tick probes (this build, 2026-08-05, seed 1)

  probe run (runs/rem9-probe-*)      wall     cum t/s  win1->win2 t/s  M end
  ---------------------------------  -------  -------  --------------  -----
  threetier-2000-s1                   113 s    17.7     22.9 -> 14.5     332
  threetier-hard-2000-s1              117 s    17.1     22.8 -> 13.8     386
  threetier-hard-2000-s1-bflat        102 s    19.6     23.7 -> 16.7     258
  gridcreatures-2000-s1               204 s     9.8     12.7 ->  8.0   21682
  objectworld-2000-s1                 417 s     4.8     12.5 ->  3.0    2112

  Probe consistency with the wave-1 series: every probe's window paces
  sit on (or slightly above) the corresponding wave-1 run's first two
  windows -- the pace model is reproducible on this build; the
  harness wall-cap change did not move pace.

  THREETIER-HARD (FILL-32, new gym): pace is within ~4% of base
  threetier at matched span (117 vs 113 s) -- the added generative
  jitter draws are world-side and cost nothing measurable; cost is
  learner-side scan mass (D-4), and hard's early mass trajectory is
  comparable to base (386 vs 332 at 2k). REGISTER threetier-hard WITH
  THREETIER'S COEFFICIENTS until its own >= 20k series exists.

--------------------------------------------------------------------------
## 3. Measured milestone walls (current build) and projections
--------------------------------------------------------------------------

MEASURED (cumulative, from retained timing.jsonl -- these are facts):

  threetier s1      20k in  5324 s (1.5 h);  30k in 10645 s (3.0 h)
  threetier s2      56k in 21504 s (6.0 h)
  threetier s1 bflt 100k in 10342 s (2.9 h)  -- b-flat 100k fits a 3 h cap
  gridcreatures s1  20k in 12960 s (3.6 h)   (b-flat: 520 s)
  mule s1           20k in 11632 s (3.2 h)
  objectworld s1    15k in 20846 s (5.8 h)   (b-flat 16k: 20668 s)

PROJECTED with the Section-1 model + linear dM (pre-fix build; every
row extrapolates M beyond its measured range => UNBOUNDED-RISK, cap
required):

  threetier 100k as-written: M(100k) ~ 3.6k-6.0k; wall ~ 50-91 ks
    (14-25 h). NOT REGISTRABLE pre-fix under any sane cap; needs
    roughly an 8x cost or mass-slope reduction (REM-5 + REM-1/2
    structure-leak fixes) to approach a 3 h cap.
  gridcreatures 50k as-written: avg M >= ~326k (if dM merely linear;
    it is accelerating); wall >= ~77 ks (>= 21 h). NOT REGISTRABLE
    pre-fix.
  threetier / threetier-hard 20k as-written: ~1.2-1.5 h (measured
    basis, M stays inside the fitted range). Registrable NOW with a
    3 h cap.
  objectworld 20k as-written: measured 15k took 5.8 h. NOT
    REGISTRABLE pre-fix (and its B-FLAT twin is equally unbounded --
    budget both sides).

--------------------------------------------------------------------------
## 4. Binding registration rules for wave 2 (supersedes the wave-1
##    expected-wall method)
--------------------------------------------------------------------------

R-1 MODEL, NOT POINT PACE. Every registered slot states (a, b), the
  M range they were fitted on, the assumed M trajectory, and the
  resulting expected wall. A slot whose predicted M exits the fitted
  range is marked UNBOUNDED-RISK in the registration.

R-2 CAP IS THE CONTRACT. Every launch passes --max-wall-seconds
  (REM-8(a), in-harness, SIGTERM-clean dump); the registration
  registers the cap, not a completion promise. No external poller is
  ever the enforcement mechanism again (CV-4).

R-3 CHECKPOINT RE-REGISTRATION. Long slots (>= 50k) re-derive their
  remaining-wall estimate at the 50k checkpoint from their OWN
  timing.jsonl using this model form; continuing past the checkpoint
  requires the re-derived remainder to fit the remaining cap.

R-4 RE-MEASURE ON THE RE-GATED BUILD. The Section 2 as-written
  coefficients are the PRE-FIX build's. After REM-1..5 land and the
  fidelity gate re-opens, re-run the five Section-2.2 probes (same
  seeds, same script) plus one >= 20k threetier confirmation series,
  and re-fit before registering any as-written >= 50k slot. B-flat
  coefficients may carry (b-flat code paths did not change in the
  remediation round -- verify by twin byte-identity as usual).

R-5 BUDGET THE TWINS. Objectworld's B-FLAT twin is as unbounded as
  its as-written run; twin slots carry their own (a, b) rows and
  caps.

--------------------------------------------------------------------------
## 5. Evidence index
--------------------------------------------------------------------------

- Probe runs (retained): runs/rem9-probe-threetier-2000-s1,
  runs/rem9-probe-threetier-hard-2000-s1,
  runs/rem9-probe-threetier-hard-2000-s1-bflat,
  runs/rem9-probe-gridcreatures-2000-s1,
  runs/rem9-probe-objectworld-2000-s1 (+ .log files).
- Wave-1 series: runs/wave1-*/timing.jsonl (as retained by wave 1).
- Fit script: tmp/rem9-wallmodel.py (OLS, numpy only; method also
  stated in Section 1 so this document is self-contained).
- threetier-hard variant: proposals/gym-hierarchy.md Section 2b,
  ledger FILL-32, src/gyms/threetier_hard.py self-test.
