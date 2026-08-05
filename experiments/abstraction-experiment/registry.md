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
### wave2-registration.md) -- CLOSED (ran; evaluated in R7),
### registered BEFORE any launch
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

### R7. Wave 2 evaluated (2026-08-05; audits/wave2-evaluation.md) -- FAIL
- Disposition: 8 scored runs + 4 twins; 5 in-harness cap truncations
  (CV-4 breach class CLOSED; all clean dumps); tt-s1 observed 94641
  (100k row missed by 5.4 pct; threetier >= 2 seeds at >= 50k row
  FILLED). Evaluator scored tt-s1, mule-s2, gc-s1, gc-s1-bflat (owners
  left them unscored, CV-W2-2) and re-ran the W2-3 rem7 probe.
- 20 of 22 targeted Tier-1 KPIs FAIL at wave grain. FIRST PROGRESS:
  K11 PASSES 8/8 (wave-1 D-5 closed at scale -- first full-matrix
  Tier-1 PASS of the campaign); K15 passes all powered runs; spawn
  invariant 0 violations everywhere (no F-6 voids); vacuous levels
  22-164 -> ~0 (REM-1/2 live); D-6 emission deaths closed (FILL-37);
  K2(i) regime association + K9 PASS on both GC seeds (context
  matching face works); tth K24(i) conditioned-vs-B-FLAT PASS
  (+843/-340 p=0.0000, first directive-6 win).
- Qa NO: certified full merges 0 on all 8 runs (third consecutive
  zero record), G7-unexcused (e.g. mule 183/183 pairs with supply >=
  clock). Charter 6.2 D1 SATISFIED for SMD 2.8/3.1; D2 OPEN --
  DISPROVEN-CANDIDATE; next round decisive (see Q-1).
- Qb NO: base threetier 0 parents at 94.6k/60k; 100 pct of fires
  starved deferrals; all existing parents are record-route and fail
  K7 (8/8 loss, 14/14 cumulative; mule projection REGRESSED below
  flat). Qc: inheritance LIVE (33-59 pct emission shares; beats
  B-APP on 3 runs) but K25 fails 4/4 twinned runs; the one (i) PASS
  (ow +52/-13) is provenance-refuted by (v). Qd NO: mid-spell context
  births 80.8-91.7 pct (baseline 80-92); populations 11.5k/12.2k.
- NEW first-exercise failure cluster (W8/W10 live): K16 false
  dissolutions 60-619 vs alpha budgets; K17 modal outcome = attrition
  closures (member_dead/retired) for every true class; K22
  zero-fresh-evidence reversals reappeared. Attribution OPEN (W2R-6
  forensics owed).
- Remediation routes W2R-1..W2R-7 issued (evaluation Section 5);
  decisive full-merge round = W2R-1 (SM-2 band seed at nomination,
  amend INT-FILL-7) + W2R-3 (FILL-14 cold-start derivation) + W2R-2
  (author readings batch) + W2R-4 (duplicate-certification world).

--------------------------------------------------------------------------
## Open questions (post-wave-2)
--------------------------------------------------------------------------

Q-1. FULL-MERGE ORGANIC REACHABILITY -- DISPROVEN-CANDIDATE (charter
  6.2 D1 SATISFIED, D2 OPEN). Wave 2: 0 certified full merges on all 8
  runs at 10-47x the rem124 horizon, G7-unexcused supply (mule-s1
  183/183, gc-s2 5011/5571 UNEXCUSED pairs). Driving quantity
  REPRODUCED at scale: mule-s1 4634 DIVERGENT / 307 SHARED
  certificates; 1654 terminal DIVERGENT at n_a+n_b <= 12; 2690
  one-sided (one stream EMPTY) -- FEATURE channels, so the REM-4
  conditioning could not touch them; plus INTERNAL dedup starvation
  (tt 100 pct starved fires while world supply >= clock). REMAINING
  ROUTES, exactly (evaluation 4.1): (a) SM-2 band seed at nomination
  [W2R-1, UNTRIED -- deliberately deferred at wave-2 registration];
  (b) author readings batch [W2R-2: AMD 3.1 familiarity floor on SM-8;
  SM-22 reading; FILL-34 scope (i) feature channels; NEW: FILL-1 dedup
  grain at the monitor]; (c) FILL-14 cold-start derivation [W2R-3];
  (d) reopen supply at >= 50k [measured live at 20k: 11 reopens, 0
  merges; blocked behind W2R-5 cost work]; (e) duplicate-certification
  world with supply proven at design time [W2R-4]. If the census is
  still zero after (a)-(c) on a supply-proven world: declare
  DISPROVEN-AS-WRITTEN against SMD 2.8/3.1. Narrative example on
  file: mule pair (5,9) f:hy DIVERGENT at n_a=0/n_b=7, tick 16.

Q-2. FORMATION UNDER FULL CERTIFICATION -- ANSWERED NEGATIVE at the
  charter long horizon (wave 2): base threetier 0 parents at 94,641
  and 60,000 observed ticks; every consolidation fire a starved
  deferral; K5/K6 PRECONDITION-EMPTY routed to K7 (recall 0/6, 0/4).
  All parents anywhere are record-route (FILL-2 reversible) and fail
  the don't-fake-it column (cross-kind-spurious over budget: gc-s2 99
  vs 38.4, ow 31 vs 3.1; depth 5-9 vs 1+1; mule K7 projection BELOW
  flat). Owner: same certificate/starvation family as Q-1; resolved
  by the same route round + W2R-6 forensics on the record route.

Q-3. CONTEXT ACQUISITION -- REMEDIATION MEASURED INEFFECTIVE (wave 2).
  Mid-spell residue 80.8-91.7 pct vs baseline 80-92 (evaluator re-ran
  the rem7 probe: tmp/wave2-rem7-probe-gc-s1-out.txt); 11,303 births
  on gc-s1 at a NON-decaying 1388-1532 per 2k; consolidation 3 orders
  of magnitude slower (9 events vs 12,068 births on gc-s2). Positive
  controls SURVIVE (world-adjacency excess p <= 0.0054; K2(i) + K9
  now PASS both GC seeds). Next owner: W2R-7 re-election floor
  (INT-FILL-1/FILL-24 devices applied at the context-acquisition
  boundary); one more filling-level attempt owed before mechanism
  attribution.

Q-4 (NEW). VERDICT-LAYER ATTRITION + DISSOLUTION OVER-FIRE -- OPEN,
  attribution UNKNOWN (first exercise of W8/W10): false dissolutions
  60-619 per run vs alpha budgets; K17 modal outcome = attrition
  closures for every true class; K22 zero-fresh-evidence reversals
  reappeared (gc-s2 21). W2R-6 per-event forensics owed before any
  attribution (FILL-17 basis / FILL-2 class bypass / W8 oracle
  mismatch / mechanism).

Carried watch items: K7 headline reversal (now 14/14 cumulative loss;
mule REGRESSED below flat -- V3 further away); K25 provenance-honest
transfer (ow (i) PASS refuted by (v); blocked behind Q-1/Q-2
structure); D-6 emission deaths CLOSED (FILL-37, zero died channels
wave-2); D-8 power desert PARTIALLY closed (FILL-32 un-saturated
B-PERS on tth; n=1 ties persist); throughput (tt 3x faster; 5
truncations remain; 100k row missed by 5359 ticks; monitor-census
slopes positive -- W2R-5).

--------------------------------------------------------------------------
## Untested / blocked
--------------------------------------------------------------------------

- K15/K16/K17: EXERCISED in wave 2 (W8/W10 live). K15 PASS on all
  powered runs (UP on base threetier x2 waves); K16/K17 FAIL (Q-4).
- K13: NOT-EXERCISED in BOTH waves (W6 plant world never built) --
  highest-priority UNTESTED accumulation; blocks VALID (W-4). K26(iii)
  wall variants and K24's C5(b) counterfactual arm also NE both waves;
  K8(ii)/(iii) NE (W7 degraded-channel list).
- Charter 2.3 matrix: threetier >= 2 seeds at >= 50k FILLED (wave 2:
  94,641 + 60,000 observed). Still unfilled: >= 100k row (94,641,
  missed by 5.4 pct), OW resampling long horizon, 4-seed rows.
- Dedicated-wave KPIs K8/K13/K26 await their worlds (W4-W7 variants);
  K9/K27 partially exercised on GC (K9 PASS both seeds).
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
8. (NEW, wave-2 evaluation 4.1) FILL-1 dedup grain at the pair
   monitor: on rotation worlds 100 pct of consolidation fires starve
   internally while world-side supply is G7-adequate (>= the 27-event
   clock on 139-152 pairs per threetier run) -- whether the monitor's
   deduplicated per-channel accrual is the intended reading of
   SMD 2.7/SM-9's conditional guarantee is an author surface.
9. (NEW, wave-2 evaluation 4.1) AMD 3.1 familiarity floor on SM-8
   nomination is now OUTCOME-CRITICAL (2690 one-sided DIVERGENT
   certificates on mule-s1, some with an empty stream) -- decision
   requested with the W2R-2 batch (supersedes the priority of item 6).
