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

### R8. Wave-3 cure round (2026-08-05, author-capped NARROW round) --
### routes landed; FIRST ORGANIC CERTIFIED FULL MERGES (Q-1 census
### POSITIVE on the supply-proven world; Q-1 DISPROVEN-CANDIDATE
### status broken)
- All five Q-1 remaining routes landed, each separately ledgered and
  separately flag-controllable (harness --routes, letters a-e;
  --routes "" = the wave-2 gated build): W3R-FILL-1 (SM-2 band seed
  at nomination, amends INT-FILL-7), W3R-FILL-2 (FILL-14 cold start
  DERIVED from alpha_e -- lands on the same value 5 at alpha_e=1e-3,
  behavior-identity), W3R-FILL-3 (AMD 3.1 familiarity floor at
  certificate terminalization, AUTHOR-FLAGGED), W3R-FILL-4 (monitor
  dedup outcome-change re-arm, AUTHOR-FLAGGED), W3R-FILL-5 (FILL-34
  scope to gym-DECLARED regime-modulated feature channels,
  AUTHOR-FLAGGED). Plus W3R-GYM-1 (SupplyProven world, W2R-4;
  proposals/gym-supplyproven.md holds the design-time supply
  arithmetic) and W3R-FIX-1 (defect: score_event had NO TIER FILTER;
  numerically-colliding context ids fed rung:/agg: channels into
  concept monitors = permanently-OPEN foreign channels = FILL-21
  defer blocking the SM-11 full merge; found by replay probe on the
  supplyproven s2 blocked pair).
- DECISIVE CENSUS (fixed build; runs/wave3-cure-census.py):
  supplyproven 2 seeds x 4k: 2/2 within-kind duplicate pairs
  certified FULL MERGE on BOTH seeds (s1 ticks 69/78, s2 ticks
  37/119), zero one-sided certificates, zero K15 sub-kind-dirty
  merges; routes-off control (2k) ALSO merges 2/2 -- on a
  supply-adequate world the mechanism as written reaches the
  certified full merge. Wave-2's zero census attributes to WORLD
  SUPPLY at the monitor's dedup grain + the W3R-FIX-1 tier leak, not
  to the SMD 2.8/3.1 mechanism. Charter 6.2 D2 route (d) executed;
  DISPROVEN-AS-WRITTEN is OFF the table for SMD 2.8/3.1.
- Rotation worlds (4k mule x2, 4k GC, 8k threetier; all K15-clean,
  zero sub-kind merges): still 0 full merges -- their same-kind pairs
  are above-band-distinct or starved by COMMIT-ROUTING (argmax loser
  never commits; tt 58/58 fires starved with certificates now
  flowing: 503 SHARED / 507 DIVERGENT vs wave-2's zero). Qb at 8k:
  concept_parents still 0 on base threetier -- the remaining blocker
  is the SM-22/FILL-33 starved cap over one-sided commit routing
  (author queue 1), no longer certificates.
- Per-route attribution (mule 4k s1 ablations, runs/w3abl-mule-*):
  route c kills the peer one-sided class 197 -> 0 (direct); route d
  nearly doubles dedup supply (SHARED 110 -> 191, starved fires 19 ->
  8); a+c together cut early DIVERGENT (<= 12 events) 181 -> 74;
  route b behavior-identity (derivation lands on 5); route e inert on
  unmarked worlds (abcd == abcde byte-similar census), untested
  positive on GC at this grain. On supplyproven every single-route
  ablation still merges 2/2 (no single route necessary there).
- Evidence: runs/w3fix-* (headline, fixed build), runs/w3fixabl-*
  (supplyproven ablations), runs/w3cure-*, runs/w3abl-* (pre-fix
  generation, comparison), runs/wave3-cure-census.py,
  runs/wave3-route-attrib.py. Ledger: W3R-FILL-1..5, W3R-GYM-1,
  W3R-FIX-1; INT-FILL-7 and FILL-14 carry AMENDED-BY notes.

### R9. Decisive adversarial evaluation of the wave-3 cure round
### (2026-08-05; audits/decisive-fullmerge-verdict.md) -- VERDICT:
### FIRES; Q-1 CLOSED POSITIVE
- Charter 6.2 mandate discharged by independent recomputation (own
  scanner, not the implementer's scripts): supply proof re-derived
  from src/gyms/supplyproven.py constants; merge census recomputed
  from events with per-fire certificate cross-check (all-SHARED 3/3
  before every fire, zero one-sided, min stream n 27-43 vs the ~27
  expected clock, execution events present); kind join clean on all
  6 merges (zero cross-kind); rotation worlds 0 merges (K15 trivially
  clean); W3R-FILL-2 derivation re-solved independently (c_star
  26.245, n_star 5, scipy-confirmed; stale n_star=6 code comment
  noted); no tuned thresholds found in any W3R entry; self-tests
  re-run PASS (30/30, 17/17, 0, 0, 29/29).
- DECISIVE ATTRIBUTION (stronger than the implementer's claim): the
  PRE-FIX wave-2 build with routes OFF also merges 2/2 on
  supplyproven s1 (w3cure-supplyproven-t2000-s1-roff) -- the
  mechanism AS WRITTEN reaches the certified full merge given
  monitor-grain supply. Wave-2's zero = world supply + the W3R-FIX-1
  tier-leak defect (verified directly on the blocked pre-fix s2 pair
  (2,3): fully SHARED by tick 37, silently deferred; merges at t37
  post-fix). SMD 2.8/3.1 vindicated, not merely unrefuted.
- Attribution corrections (not verdict-bearing): the early-DIVERGENT
  cut 181 -> 74 belongs to route (c) essentially alone (no-a ablation
  scores 71 ~ full 74; route (a) marginal ~nil on mule); mule/GC
  ablation matrix is pre-fix-build only; GC peer-one-sided-0 rests on
  the structural floor argument for 11-29 join-orphan certificates
  (dissolution-view by construction, not by label).
- NOT unlocked: Qb hierarchy on threetier (0 parents at 8k, 58/58
  fires starved) -- residual blocker is COMMIT-ROUTING starvation
  under SM-22/FILL-33 (author queue 1), no longer certificates.
- Open charter debt carried to the final report: context flood (Q-3),
  verdict attrition (Q-4), K7 late-crossover/record-route structure,
  commit-routing starvation, K13/W6 untested, charter-2.3 rows.

### R10. Runner-up consolidation variant (2026-08-05, author-ordered
### TINY round; ledger RU-VAR-1 AUTHOR-FLAGGED + RU-FILL-1) -- BUILT,
### CONFIRMED IN PART: formation deadlock (3.1) BREAKS on threetier
### and the cw/ccw guard HOLDS, but the prequential pool verdict is
### measurably sep-biased and true duplicates no longer reliably merge
- The author's proposal implemented flag-controlled (--consolidation
  pairwise|runnerup, default pairwise BYTE-IDENTICAL to the R8/R9
  build -- twin-proven runs/rucheck-pairwise-twin-sp2000-s1 vs
  runs/w3fix-supplyproven-t2000-s1-roff): concept-tier peer pairs open
  directional ruling-#13 identity monitors (null = runner-up adequate
  on the winner's committed stream; both directions at nomination,
  filled by bid-defined placement) instead of pairwise equivalence
  monitors; verdicts at FILL-1 encounter closes via
  merge.three_way_prequential (the verbatim AMD 2.3 pricing/eta/
  DECISION-11 block) over per-channel forward log-loss records;
  part -> hoist, pool -> full merge through the same executor;
  fired monitors mark pairs divergent. Dissolution route and context
  tier keep the pairwise species (RU-FILL-1). Self-tests all pass.
- (a) threetier 8k s1 (runs/ruvar-threetier-t8000-s1 vs
  runs/w3fix-threetier-t8000-s1-rabcde): THE DEADLOCK BREAKS -- a
  WALTZER KIND PARENT forms at tick 1500 (concepts 2+13) and SURVIVES
  to 8000 (child 13 evicted at 4000); a strider parent forms at 1500,
  dissolves at 2575; 7 within-kind duplicate full merges (ticks
  2000-2500, all K15-clean); final census 1 parent, 0 cross-kind
  spurious; 51 pair refutations (32 cross-kind, 18 same-kind
  individual-grain). Comparator: 0 parents ever, 0 merges, 58/58
  fires starved.
- (b) mule 4k s1/s2 (runs/ruvar-mule-t4000-s{1,2} vs w3fix twins):
  GUARD HOLDS -- sub-kind (cw/ccw) full merges ZERO on both seeds
  (K15-clean); molt/duplicate merges 2 per seed (comparator 0). COST:
  cross-kind REVERSIBLE hoists fire from the verdict path (s1 one,
  dissolved 10 ticks later, plus one mixed-origin standing parent;
  s2 two standing cw/ccw-joining parents at 4k); final cross-kind
  spurious parents 2 (s1) / 3 (s2) vs comparator 0 / 2.
- (c) supplyproven 2k s1/s2 (runs/ruvar-supplyproven-t2000-s{1,2}):
  FAILS AS ORDERED -- full merges 1/2 (s1: blop pair merges t122 via
  early part-hoist -> placement lift -> sibling pool; blip pair NEVER
  pools) and 0/2 (s2: blop pair hoists at t3 and never completes).
  Comparator: 2/2 on both seeds (t69/78, t37/119). DRIVING QUANTITY
  measured (tmp/ru_probe_verdicts.py): the prequential pool
  hypothesis is structurally sep-biased -- own predictives condition
  on own past, the cross predictive only on the rival's stream, so
  undecayed sums keep a permanent ~10-15 nat cold-start transient
  plus ~0.016-0.03 nat/event/channel self-fit drift against a
  SUB-NAT price (log(1/p_new) ~ 0.2-0.7); pool cannot win from a
  root_root standing start. In-rules corrective routes surfaced (not
  chosen) in RU-VAR-1: decayed records, refit pooled predictive,
  record-grain pricing.
- NET READING for the author: the runner-up species answers Section
  3.1's routing starvation (evidence now flows; parents form; the
  destructive guard holds), but the prequential three-way verdict is
  not yet a sound replacement for the certificate path's merge
  decision -- the certified path's full-merge reliability
  (supplyproven 2/2) is traded away. Both halves are now separately
  measurable under one flag.

### R11. Adversarial judgment of the runner-up variant (2026-08-05;
### runnerup-monitor-report.md) -- VERDICT: FAILS as the ordered
### replacement; the EVIDENCE half validated, the VERDICT half unsound
- Independent verification (judge's own census tmp/judge-ru-census.py,
  not the implementer's script; probe re-run; diff-level code review;
  self-tests re-run, all pass): default-build byte-identity CONFIRMED;
  species reuse GENUINE (RunnerUpMonitor wraps an unmodified
  monitors.IdentityMonitor at alpha_s0 = alpha_e, SM-7 accounting,
  R4 dedup; perf record = pure logging of the two lls each wealth
  update consumed; no smuggled thresholds); three_way_prequential
  mirrors three_way_comparison verbatim (same price/placement
  marginal/eta/DECISION-11; only the marginal SOURCE differs); same
  executor, residue and no-shared guards, separate eta registry.
- Census recomputation CONFIRMS R10's numbers: threetier deadlock
  breaks (correct waltzer kind parent t1500 survives to 8k; 7 merges
  all same-individual; comparator 0 parents, 58/58 starved); mule
  cw/ccw guard 0 merges both seeds; supplyproven regresses 1/2 and
  0/2 vs 2/2 (s2 worse than reported: the t3 hoist's children BOTH
  evicted t79/110, final structure zero). Sep-bias reproduced by
  probe: blip-pair sep-pool gap 1.5 nats at t3 -> 27+ at t35, still
  growing, vs price ~0.2 -- structural, not sampling.
- ATTRIBUTION CORRECTION (non-verdict-bearing): mule s2's two
  standing cw/ccw-joining parents (56, 73) are RECORD-ROUTE hoists,
  present-class in the comparator too; the verdict path's own
  cross-kind cost on mule = one 10-tick-reversed hoist (s1 t1015) +
  one standing mixed-origin absorber (parent 54, s1). Variant churn
  signature is volume (16 hoists/24 dissolutions vs 10/13), all
  reversible shapes.
- RULING: split decision recommended to the author -- ADOPT the
  runner-up evidence species (bid-defined placement demonstrably
  fills the missing direction; the Section-3.1 admissibility ruling
  should say yes); GATE the prequential verdict on an RU-VAR-1
  corrective route (cheapest: decay the perf sums on the existing
  effective-evidence schedule, RU-FILL-1(e) alternative) passing the
  supplyproven 2/2 bar. Cheapest next probe defined in the report
  (Section 3.1 next steps). No code changed in judging; no new
  ledger entries required.

### R12. Decay-reading micro-round + FINAL verdict on the runner-up
### experiment (2026-08-05; runnerup-monitor-report.md Section 6) --
### VERDICT: SPLIT STANDS (adopt evidence species; keep certificate
### verdict; prequential verdict stays gated, route (i) eliminated)
- The judge's R11 named probe was run: RU-FILL-1(e) AMENDED (perf
  records decay by the existing RHO_RET factor on the existing
  attendance-clock steps in the same decay_all loop as n_eff; means
  preserved; third appearance of the undecayed-evidence disease
  after R4-F1-5 and the E1(i)/FILL-23 deviation). Code verified;
  self-tests all pass (shadow_monitors 32/32 incl. new (5c) decay
  checks, merge 0, kpi 17/17, hierarchy 0, edges 29/29, matching
  PASS, acquisition PASS); change confined to the ru_monitors loop
  (default pairwise build unreachable).
- Run disposition: THREE rudecay dirs, not the planned four --
  supplyproven 2k s1/s2 complete; mule 4k s1 interrupted by signal
  15 at t3871 with a clean dump (censused); threetier 8k NEVER
  LAUNCHED (that confirmation bar is UNRUN).
- Censuses recomputed by the judge (tmp/judge-ru-census.py,
  PYTHONHASHSEED=0): supplyproven STILL 1/2 (s1: blop via the same
  hoist detour t9/t121/t142; blip pair ZERO fires in 2000 ticks)
  and 0/2 (s2: fire-for-fire identical to undecayed -- t3 hoist,
  evictions t79/t110). Named bar (2/2 both seeds, blip pooling
  directly) decisively MISSED. Mule cw/ccw guard HOLDS (zero glider
  merges; 2 pulser duplicates, K15-clean).
- Mechanism re-measured (tmp/ru_gap_trend.py, decayed build): decay
  cures the retention layer -- the sep-pool gap is now BOUNDED
  (oscillating ~8-34 nats vs undecayed unbounded 27+ and growing)
  -- but the steady-state self-fit asymmetry (own predictive
  conditions on own past, cross does not) persists inside any
  retention window at 10-50x the ~0.7 nat price. No retention
  schedule can close a per-event asymmetry; route (i) is MEASURED
  INSUFFICIENT; route (ii) refit pooled predictive is the
  recommended next probe on the same supplyproven bar.
- FINAL RULING on the complete experiment: SPLIT STANDS. WORKS
  rejected (verdict half still unsound under decay); FAILS rejected
  (evidence half untouched by this round -- its R10/R11 threetier
  validation stands and the guard re-held on the decayed mule run).
  Author asks (report Section 6): ADOPT the evidence species; ADOPT
  the decay reading as hygiene (bars honestly 1 passed / 1 failed /
  1 unrun); KEEP the certificate path as the merge decider.

--------------------------------------------------------------------------
## Open questions (post-wave-2)
--------------------------------------------------------------------------

Q-1. FULL-MERGE ORGANIC REACHABILITY -- CLOSED POSITIVE (R8 census,
  R9 adversarial verdict FIRES; audits/decisive-fullmerge-verdict.md).
  Certified all-SHARED full merges reached organically on the
  supply-proven world: 2/2 pairs on both seeds (fixed build, routes
  on), 2/2 on the routes-off control, and 2/2 on the PRE-FIX wave-2
  build (s1) -- the mechanism as written suffices given monitor-grain
  supply. Wave-2's zero census attributes to world supply at the
  dedup grain plus the W3R-FIX-1 tier-leak defect, NOT to SMD
  2.8/3.1; charter 6.2 DISPROVEN-AS-WRITTEN is off the table. K14
  remains unexercised-positive on any non-purpose-built world (the
  rotation-world pairs are honestly above-band or starved) -- carried
  as a watch item, owner Q-2/commit-routing. Historical driving
  quantities and the route list: wave2-evaluation.md 4.1.

Q-2. FORMATION UNDER FULL CERTIFICATION -- ANSWERED NEGATIVE at the
  charter long horizon (wave 2): base threetier 0 parents at 94,641
  and 60,000 observed ticks; every consolidation fire a starved
  deferral; K5/K6 PRECONDITION-EMPTY routed to K7 (recall 0/6, 0/4).
  All parents anywhere are record-route (FILL-2 reversible) and fail
  the don't-fake-it column (cross-kind-spurious over budget: gc-s2 99
  vs 38.4, ow 31 vs 3.1; depth 5-9 vs 1+1; mule K7 projection BELOW
  flat). Owner: same certificate/starvation family as Q-1; resolved
  by the same route round + W2R-6 forensics on the record route.
  R8/R9 UPDATE: the certificate half is CLEARED (tt 8k: 503 SHARED /
  507 DIVERGENT vs wave-2 zero) but formation is NOT (0 parents,
  58/58 fires starved at 8k); the remaining blocker is COMMIT-ROUTING
  starvation (argmax loser never commits; SM-22/FILL-33 cap) --
  owner now author queue 1 + W2R-6.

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
