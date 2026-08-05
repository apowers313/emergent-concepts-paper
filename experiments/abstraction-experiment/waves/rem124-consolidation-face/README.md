# REM-1 / REM-2 / REM-4 / REM-7 remediation record (consolidation face)

2026-08-05. FIXER 1 of the wave-1 remediation round
(audits/wave1-evaluation.md Section 5). Every change is ledgered:
modification-ledger.md FILL-21 (AMENDED), FILL-33, FILL-34, FILL-35.
Code: src/shadow_monitors.py (selector, residue enumeration),
src/learner.py (REM-4 conditioned transform feed). ASCII only; no new
constants; PYTHONHASHSEED=0 throughout.

## What changed

- REM-1 (FILL-21 amended): consolidation shape decided ONLY at full
  certification (every exercised channel SHARED/DIVERGENT/DEAD);
  full merge iff no DIVERGENT, some SHARED, no residue; else hoist;
  any OPEN remainder ARMs and defers. "Any DIVERGENT -> hoist" struck.
- REM-2 (FILL-33): starved fires defer (ARMED, SM-22 cap recorded on
  the deferred event) or retire via FILL-16 decay; never a parent.
  Both SM-22 readings surfaced in the ledger for the author.
- REM-4 (FILL-34): pair-monitor transform scoring conditioned on the
  committed context (the theory's own (context, transform_type) key);
  unsupported-under-condition members are not scoreable (certificate
  defers to the regime-conditioned stream). Feature channels and the
  context tier remain unconditioned -- AUTHOR-DECISION ITEMS.
- FILL-35: no-residue enumeration repaired to the FILL-11 channel-key
  vocabulary (the old "t:<ctx>:<type>" / tuple-repr names could never
  match exercised support, so full merge was unreachable BY
  CONSTRUCTION -- a silent wave-1 D-1 contributor).
- REM-7: (a)-(c) apply tier-symmetrically (same pool path; context
  relation/rung keys aligned; rung 1 excluded as bookkeeping per
  ruling #11 / round-5 R1).

## Evidence in this directory

- rem4_probe.py -- the REM-4 PROBE-FIRST artifact probe (wave-1 runs
  only): on GC-s2 SAME-OBJECT DIVERGENT concentrates on f:light, the
  one sidecar-modulated channel (1442/5741, largest single channel);
  on mule (no regime) it concentrates on rotation-phase and
  newborn-maturity channels.
- rem124_confirm.py + probe-and-confirm-output.txt -- confirmation
  analysis of runs/rem124-mule-t2000-s{1,2,3} and
  runs/rem124-gridcreatures-t2000-s1.

## Confirmation results (2000-tick runs, vs wave-1 same-window)

- Vacuous-parent formation COLLAPSED (the GC target): starved hoists
  341 -> 0 (gc), 41 -> 0 (mule); vacuous-at-birth hoists (empty
  shared payload) 19 -> 0 (gc), 13 -> 0 (mule); GC monitor hoist
  fires 366 -> 1; record-route hoists (real payload) unimpeded.
- The full-merge species is reachable end-to-end in the module
  self-test (real selector + residue scan: deferral then FULL MERGE
  on an all-SHARED pair with matching committed structure).
- RECORDED DEVIATION: organic certified full merges on mule
  true-duplicate pairs remain 0 at 2000 ticks (3 seeds). Driving
  quantity isolated: terminal DIVERGENT certificates earned at
  n_a+n_b <= 12 events (ticks 9-44, one stream sometimes EMPTY,
  e.g. mule-s1 pair (5,8) f:hy n_a=0/n_b=7) on (newborn, veteran)
  pairs -- a maturity/cold-start transient, not the regime-phase
  confound REM-4 addresses and not the REM-1 fire policy. This is
  wave-1 D-1's "residual mechanism risk", now isolated. Untried
  in-rules routes for the next round are listed in the FILL-21
  AMENDED status: SM-2 band-seed realization (amend INT-FILL-7),
  AMD 3.1 familiarity floor onto SM-8 nomination (author reading),
  FILL-14 cold-start length, FILL-5 reopen supply at longer horizons
  (0 reopens at 2000 ticks).

## Self-tests

python3 -m src.shadow_monitors: 30 checks, 0 failed (includes the new
REM-1/REM-2/FILL-35 checks). edges, background, acquisition,
hierarchy, matching, merge self-tests all pass on the modified build.
