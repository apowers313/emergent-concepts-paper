# REM-7(b) Context-Acquisition Attribution Probe (gate-r5 R-1)

2026-08-05. Wave-2 prep, closing gate-r5 REMEDIATE R-1: the REM-7 work
order's owed ARTIFACT PROBE -- context_acquired events joined against
the W1 situation sidecar on the wave-1 gridcreatures runs, attributing
the residual ~1100-1400 context births per 2k ticks (wave-1 D-3) to
TRIGGER-FILLING vs WORLD-DRIVEN acquisition. Wave-1 artifacts only
(charter 2.4); no learner code touched; PYTHONHASHSEED=0; FILL-26
statistical seed (default_rng(harness_seed + 20260804)), 10k draws.

Probe script: waves/rem7-context-attribution-probe.py
Raw output:   waves/rem7-context-attribution-probe-out.txt
Inputs:       runs/wave1-gridcreatures-t20000-s1 (complete, 20000 ticks)
              runs/wave1-gridcreatures-t20000-s2 (truncated, 18761 ticks)

No tuned thresholds: boundary-adjacency windows {+0, +1, +2 ticks} are
reported as a spectrum (+0 = same tick as the generative situation
event; +1 covers the learner's one-snapshot commit lag under FILL-1;
+2 for robustness); the verdict is stated at every window.

--------------------------------------------------------------------------
## VERDICT: TRIGGER-FILLING dominates -- 80-92 percent of context
## births fire MID-SPELL, while the generative situation is unchanged.
## A small, statistically real world-driven component exists on top
## (~1-3 percentage points above chance at every window, p < 0.0001).
--------------------------------------------------------------------------

## 1. Measured numbers

| quantity | gc-s1 | gc-s2 |
|---|---|---|
| context births total (one-shot + monitor-route) | 13399 (13321 + 78) | 11342 (11240 + 102) |
| births per 2k window | 956..1522 steady | 451..1382 steady |
| world situation types / instances (spells) | 4 / 1046 | 4 / 998 |
| tenure boundaries / regime switches | 1045 / 499 | 997 / 468 |
| births per world situation instance | 12.8 | 11.4 |
| world-adjacent births, window +0 | 1135/13399 (8.5%; chance 7.6%) | 1067/11342 (9.4%; chance 7.6%) |
| world-adjacent births, window +1 | 1965/13399 (14.7%; chance 13.3%) | 1837/11342 (16.2%; chance 13.4%) |
| world-adjacent births, window +2 | 2675/13399 (20.0%; chance 18.2%) | 2457/11342 (21.7%; chance 18.3%) |
| MID-SPELL residue at +0 / +1 / +2 | 91.5% / 85.3% / 80.0% | 90.6% / 83.8% / 78.3% |
| one-sided p (world-adjacency above chance) | 0.0000 at all windows | 0.0000 at all windows |
| interior births (>= 2 ticks past spell start) | 12057 across 525 spells | 10023 across 477 spells |
| interior births per spell, median / max | 9 / 107 | 9 / 107 |

Births by situation type track TICK EXPOSURE, not situation change --
the machinery-rate signature (share of births vs share of ticks):

  gc-s1: day-meadow 70.5% of births vs 69.7% of ticks; night-meadow
  21.3% vs 21.5%; night-rockfield 7.8% vs 8.5%; day-rockfield 0.4%
  vs 0.3%.

## 2. Attribution (charter 2.5 discipline)

(a) TRIGGER-FILLING (the dominant component, ~80-92 percent): the
    world offers ~1000 situation instances (spells) over the run, but
    the learner births ~11-13 contexts PER instance, median 9 births
    inside a single stationary spell (max 107 inside one spell). These
    births fire while situation type, instance, and regime class are
    all unchanged for >= 2 ticks: nothing world-side changed, so the
    one-shot trigger (nu_K wins the snapshot argmax, spec 4/5.2) is
    firing because no EXISTING context wins re-election on a scene the
    world regards as the same situation -- acquisition churn feeding
    on the matcher's own failure to re-elect, exactly the wave-1 D-3
    "births track machinery" reading. The steady 1100-1500/2k rate
    with no decay (both seeds, all windows) confirms it: world novelty
    at the instance grain is steady too, but 12x smaller.

(b) WORLD-DRIVEN (real but minor): the +0-window excess over chance
    (8.5-9.4 percent observed vs 7.6 percent chance, p < 0.0001 both
    seeds) shows the trigger IS world-coupled at the margin -- births
    do concentrate at tenure boundaries / regime switches above what
    uniform machinery churn would place there. The context-acquisition
    trigger is not world-blind; it is swamped.

NOT charged to the mechanism yet: wave-1 D-3 already attributes the
no-consolidation half of the context explosion to D-1 (shared root,
now REM-1/2-treated and tier-symmetric per FILL-21 AMENDED); this
probe isolates the ACQUISITION half. Whether the mid-spell births are
(i) an implementation defect in context re-election (matching face),
(ii) a ledger-filling defect (FILL-8's every-snapshot argmax cadence
supplying ~20k trigger opportunities against ~1000 world instances),
or (iii) a mechanism-level property of the one-shot trigger under the
theory as written, is for the wave-2 evaluator: the wave-2 runs on the
REM-treated build (consolidation live at the context tier) will show
whether consolidation pressure absorbs the churn (route (iii) becomes
mechanism-suspect only if K2(ii)/K27(ii) still fail there -- charter
D1/D2 sequencing).

## 3. What wave 2 inherits from this probe

- K2(ii)/K27(ii) scoring on GC starts with attribution in hand: the
  acquisition face is trigger-filling-dominated at wave-1 baseline;
  the wave-2 comparison number is the MID-SPELL residue share (80-92
  percent at baseline), which consolidation pressure plus re-election
  must pull down.
- The world-driven component (excess-over-chance at +0) is the
  positive control: it must SURVIVE any remediation (a fix that
  flattens world-adjacency below chance would be over-suppression).
- Probe form is reusable as-is on wave-2 artifacts (same sidecar
  schema, same conventions).
