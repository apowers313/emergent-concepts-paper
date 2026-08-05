# Campaign Registry -- Abstraction + Shadow-Monitor Experiment

Wave-by-wave status, open issues, and blocked routes (mission-brief
roadmap; created at wave-2 prep per gate-r5 N-3, in the previous
campaign's registry style). Status vocabulary: ACTIVE | BLOCKED |
OPEN | CLOSED | UNTESTED. Every claim here is a POINTER -- the
verdict-carrying evidence lives in audits/, waves/, runs/, and
modification-ledger.md; run-owner summaries are never evidence
(charter 2.4).

Sources of authority: mission-brief.md (rules), kpi-charter.md (all
pass/fail judgments), modification-ledger.md (every deviation and
filling, frozen per wave registration).

--------------------------------------------------------------------------
## Round-by-round record
--------------------------------------------------------------------------

### R1. KPI charter (2026-08-04) -- CLOSED
- Adversarial consolidation of three lens proposals into kpi-charter.md:
  28 KPIs (K1-K28), 8 defect amendments (F-1..F-8), 5 merges, the
  binding do-it/dont-fake-it pairing table, per-wave PASS/FAIL rule,
  campaign VALID (6.1) / DISPROVEN (6.2) criteria, and the W1-W10 gym
  ground-truth work list.

### R2. Implementation + small-run debug (2026-08-04) -- CLOSED
- src/ scaffolded from the previous campaign's build; abstraction core
  (hierarchy/graph/merge), shadow monitors, context tier, sidecars,
  KPI harness. Ledger seeded: FILL-1..27, MOD-1..4, INT-FILL-1..9,
  INT-MOD-1..3 (numbering repaired at gate-R3, finding B-4).

### R3. Fidelity gate (2026-08-04; audits/gate-r3-A/B/final.md) -- PASS,
### later retroactively reopened
- PASS with ledger frozen (sha256 5db0e262...9109c61). Wave 1 launched
  on this build. The wave-1 evaluation retroactively REOPENED V1: the
  gate missed the prediction-L4 stub (D-2) and the K23(iv) harness
  defect (CV-3).

### R4. Wave 1 (2026-08-04/05; audits/wave1-evaluation.md) -- FAIL
- Registered 11 launches (waves/wave1-manifest.json); 6 scored
  as-written runs + 5 B-FLAT twins; 4 truncations at/past the pace cap.
- ALL 19 exercised Tier-1 targets FAIL at the wave grain; both
  headlines fail (K7 loses to the appearance baseline 6/6 -- GC ARI
  0.006 vs k-means 0.627 and below its own flat twin 0.363; K25
  prediction-side transfer PRECONDITION-EMPTY); K15/K16/K17
  NOT-EXERCISED (W8 missing) and accumulating toward UNTESTED.
- Diagnoses D-1..D-8, none mechanism-attributed: D-1 hoist-instead-of-
  merge monoculture (0 certified full merges anywhere; FILL-21 fire
  policy + SM-22 starved route + D-1b phase confound); D-2 prediction
  L4 inheritance UNIMPLEMENTED (unledgered stub -- fidelity-gate miss);
  D-3 context-tier explosion on GC (13.7k contexts / 4 labels, ~1100-
  1400 births per 2k steady); D-4 cost collapse (throughput ~
  1/structure; +inf descent fallback live); D-5 K11 unlawful states
  growing with length; D-6 threetier emission deaths (base, not
  abstraction); D-7 GC births decoupled from novelty (downstream of
  D-1/D-3); D-8 threetier prediction power desert.
- Charter-compliance findings CV-1..CV-5 against the wave itself.
- Remediation routes REM-1..REM-9 issued (evaluation Section 5).
- One bright spot: ow-s1 K25(i) +139/-77 p=0.0000 -- a real matching-
  side n=1 transfer advantage without any prediction-side inheritance.

### R5. Remediation round + reopened gate (2026-08-05;
### audits/gate-r5.md) -- GATE PASS; wave 2 may register
- Landed, all ledgered: REM-1/2 consolidation selector (FILL-21
  AMENDED: shape only at full certification; FILL-33 starved fires
  defer/retire, both SM-22 readings surfaced); REM-4 committed-context
  conditioning of pair-monitor transform scoring (FILL-34, probe-first
  on wave-1 artifacts; two scope limits queued as author items); REM-3
  prediction L4 inheritance + W10 provenance (FILL-36; FILL-37
  per-channel ladder totality); REM-5 real subtree descent bound
  (FILL-23 AMENDED, decision-identity proven, 6.1% scan reduction at
  800 ticks) + base-learner cost repairs (MOD-5) + in-harness wall cap
  (MOD-6); REM-6 W8 pair oracle (REM6-FILL-1) + W10 evidence stamps
  (REM6-FILL-2); REM-8 discipline fixes (REM8-FILL-1 alias fallback,
  REM8-FILL-2 observed-span scoring, REM8-FILL-3 K14 G7 audit);
  REM-9 power probes (runs/rem9-probe-*; FILL-32 threetier-hard).
- Gate-r5 verdict: PASS on rule-4 fidelity (stub hunt clean; math
  re-derived; instruments honest; ledger complete), with three
  REMEDIATE process items (R-1 REM-7 probe owed, R-2 devolve emit-side
  gap, R-3 stale trace label) and notes N-1..N-5.
- Gate confirmation runs: runs/gate-r5-confirm-gc-t1000-s1 (REM-1/2/3/6
  live; zero starved or premature hoists vs ~360/2k baseline);
  runs/rem124-* (selector operating; organic full merges still 0 --
  see OPEN Q-1); runs/rem5-probe-* (decision identity).

### Wave-2 prep (2026-08-05, this round) -- gate R-1/R-2/R-3 CLOSED
- R-1 CLOSED: REM-7(b) attribution probe run on wave-1 GC artifacts
  (waves/rem7-context-attribution.md + probe + raw output). VERDICT:
  TRIGGER-FILLING dominates -- 80-92 percent of context births fire
  mid-spell with the generative situation unchanged (~11-13 births per
  world situation instance; median 9 births inside a single stationary
  spell); a small real world-driven component rides on top (world-
  adjacency 1-3 points above chance, p < 0.0001 both seeds, all
  windows). Wave-2 baseline number: mid-spell residue share.
- R-2 CLOSED: REM8-FILL-1's owed emit-side gap landed -- additive
  devolved_parent_id / devolved_into_id / devolved_channels fields on
  the dissolution event (DECISION-10 branch), FILL-11 vocabulary.
  Byte-identity twin proof: runs/r2-devolve-twin-{pre,post}-gc-t1000-s1
  + r2-devolve-twin-compare.py (0 failures; only the 64 dissolution
  lines differ, only by the additive fields; 20 devolves exercised;
  every one cross-checks the state alias). Ledger entry AMENDED.
- R-3 CLOSED: trace.py RUNG_LEGEND L4 label updated (stale "empty
  until reification" -> FILL-36 inheritance; pure logging, no decision
  surface).
- Self-tests on the current build: merge 0 failures, kpi 17/17,
  hierarchy 0 failures, shadow_monitors 30/30.

### R6. Wave 2 REGISTERED (2026-08-05; waves/wave2-manifest.json +
### wave2-registration.md) -- ACTIVE, registered BEFORE any launch
- Run matrix: 12 launches (8 scored + 4 B-FLAT twins), every planned
  wall <= 3 h with --max-wall-seconds 10800 as the contract:
  threetier 100k s1 + 60k s2; threetier-hard 60k s1 + twin;
  mule 20k s1/s2 (Q-1 full-merge instrument, longest feasible mule
  horizon -- 50k projects 14.2 h); gridcreatures 16k s1/s2 + twins
  (Q-3 context tier + K7 headline watch; 20k projects 3.20 h, over
  plan); objectworld 10k + twin (resampling; 20k projects 6.44 h).
- Wall basis: wall-model r5 rules R-1..R-5 applied; post-fix
  re-measure probes runs/wave2prep-* (R-4), fits in
  tmp/wave2-wallfit-output.txt. Post-fix shape: threetier ~4x faster
  (no hoist storm; 0 parents at 20k -- the Q-2 question itself), GC
  unchanged (context leak = Q-3), OW ~2x faster (MOD-5), mule
  transform-mass-bound.
- Targets: 23 KPIs (wave-1 set); K15/K16/K17 exercised for the FIRST
  time (W8/W10 live); K25 fully scorable incl. provenance
  counterfactual (FILL-36); K14 G7 audit live (REM8-FILL-3).
  validate_manifest: ZERO violations. Clocks re-derived and identical
  to wave 1 (clock-owning fillings untouched). Ledger frozen at
  sha256 2c0ad790...e12f54c6 before launch.
- Charter-2.3 shortfalls recorded explicitly (registration 2.6):
  >= 100k row attempted only on threetier s1; GC at 16k and OW at
  10k are 20k-grain shortfalls; mule 50k infeasible; resampling
  long-horizon row unfilled; 4-seed rows owed across waves.

--------------------------------------------------------------------------
## Open questions (wave-2 targets)
--------------------------------------------------------------------------

Q-1. FULL-MERGE ORGANIC REACHABILITY -- OPEN; the campaign's sharpest
  mechanism risk. Organic certified full merges remain 0 after REM-1/2/4
  (rem124 confirmation runs, 3 mule seeds + GC at 2000 ticks), though
  the species is proven reachable end-to-end in the shadow_monitors
  self-test. Driving quantity isolated: early terminal DIVERGENT
  certificates on (newborn, veteran) pairs at n_a+n_b <= 12 events,
  sometimes with one stream empty -- document-lawful per SMD 2.8/SM-21
  (gate-r5 Section 2.4), a maturity/cold-start transient, not the
  regime-phase confound. FOUR UNTRIED IN-RULES ROUTES recorded in
  FILL-21 AMENDED: (a) realize SM-2's band seed at nomination (amend
  INT-FILL-7); (b) AMD 3.1 familiarity floor on SM-8 nomination
  (author-decision reading); (c) FILL-14 cold-start length; (d) FILL-5
  reopen supply at horizons > 2000 ticks. If routes are exhausted and
  true-duplicate pairs still never reach all-SHARED, this becomes the
  first D1+D2 candidate against SMD 2.8/3.1 (wave-1 warning).

Q-2. FORMATION LATENCY UNDER FULL CERTIFICATION -- OPEN. The amended
  selector waits for every exercised channel to certify; threetier
  formed NO hierarchy at small horizons (58/58 consolidations deferred
  at 8000 ticks; FILL-36 / REM6-FILL-1 recorded deviations moved their
  demonstrations to GC/mule). Wave 2 must measure whether parents form
  within the frozen derived clocks at real horizons (K7 precondition,
  K14 latency clock, K10 headroom) or whether full certification
  starves formation -- and if the latter, whether that is evidence
  supply (G7), a filling defect, or mechanism.

Q-3. CONTEXT ACQUISITION ATTRIBUTION -- PROBED (R-1), REMEDIATION
  UNVERIFIED. Baseline attribution is trigger-filling-dominated (Q-1's
  tier-symmetric consolidation fixes were never exercised against it at
  wave grain). Wave 2 re-scores K2(ii)/K27(ii)/K4(i-context) on the
  REM-treated build: does context consolidation pressure plus
  re-election absorb the mid-spell churn? The world-driven excess
  (positive control) must survive any improvement.

Carried watch items: K7 headline reversal (the flat build's 4/4 loss
must reverse -- V3); threetier emission deaths D-6 (base-learner);
D-8 power desert (FILL-32 threetier-hard built for it); throughput at
scale (MOD-5/MOD-6 landed; 100k matrix rows still unfilled).

--------------------------------------------------------------------------
## Untested / blocked
--------------------------------------------------------------------------

- K15/K16/K17 (+K12, K22(a)): NOT-EXERCISED in wave 1 (W8/W10 absent);
  instruments now exist (REM6-FILL-1/2) -- wave 2 MUST register them or
  they accumulate toward UNTESTED, which blocks VALID (charter W-4).
- Charter 2.3 matrix: the >= 100k row and the 4-seed rows are unfilled
  (wave-1 truncations); re-register with at-scale pace bases (REM-8(b))
  now that MOD-5/MOD-6 are live.
- Dedicated-wave KPIs K8/K9/K13/K26/K27 await their worlds (W4-W7
  variants; W2(b) 3-level world exists as threetier).
- SM-11 EARLY-HOIST path: absent by the source's own PENDING register
  -- lawful omission, not a blocked route.
- Scene-only regimes: UNTESTABLE-BY-DESIGN (FILL-9, declared).

--------------------------------------------------------------------------
## Author-decision queue (for the final report / next author touch)
--------------------------------------------------------------------------

1. SM-22 starved-fire reading: cap-permits vs shape-requires (FILL-33).
2. FILL-34 scope limits: (i) FEATURE channels unconditioned (GC
   f:light pairs resolve by hoist, never full merge); (ii) context
   tier unconditioned (no tier above contexts).
3. FILL-29 + INT-MOD-3 adopt/reject (carried from gate-R3 W-4).
4. Charter 2.4 alias vocabulary: parent -> last-child devolve species
   (REM8-FILL-1 item (a)); FILL-29's B4 amendment basis (item (b)).
5. UNOBSERVED as a sixth verdict vs UNDERPOWERED+marker (REM8-FILL-2).
6. Q-1 route (b): familiarity floor on monitor nomination (an AMD 3.1
   reading onto SM-8).
7. MOD-1 attendance apportionment, MOD-4 narrowings, MOD-5/MOD-6:
   adopt/reject with the final report (mission rule 1).
