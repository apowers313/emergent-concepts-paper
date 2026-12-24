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

### R13. Track-3 closeout -- verdict attrition + late crossover
### (2026-08-05, LEAN round; track3-verdict-transfer-report.md;
### ledger TRK3-FIX-1, TRK3-LOG-1, TRK3-FILL-1 AUTHOR-FLAGGED) --
### forensics landed; attrition fix SPLIT (ratio bar MET, false-
### verdict guard BREACHED -> route stays gated); crossover chain
### identified as MECHANISM and documented
- (a) ATTRITION forensics (wave-2 artifacts, per-episode): gc-s1
  concept tier 82.3 pct attrition decomposes into 54.8 pct one-sided
  starvation (commit routing -- the KNOWN Q-2/author-queue-1 surface;
  context tier 88-100 pct same shape under the Q-3 flood), a 5301-
  monitor two-sided class retired holding ONLY certified-DIVERGENT
  channels vs 46 challenge deaths (the pooled SM-21 quorum is
  structurally uncrossable on multi-channel partially-divergent
  pairs), and lapsed-traffic decay per SM-13 as designed (TRK3-LOG-1
  instrument on the 6k arms: p50 close-minus-last-event 191 ticks,
  active-traffic retirements 0.1 pct). Lifecycle-events-not-feeding-
  the-pool EXONERATED (zero base-route merges on any wave-2 run).
  BUG convicted+fixed: 100 pct of member_dead closures journaled at
  the literal tick 0 (TRK3-FIX-1; twin-proven event-content-only,
  runs/trk3-twin-gc-t4000-s1-rabcde, 0 failures).
- TRK3-FILL-1 (route "f", --routes f, default off): challenge death
  read at the SMD 2.8 per-channel grain (no-SHARED ledger; one
  certified-DIVERGENT channel with BOTH home crossings). The
  totality-scoped first cut measured EMPTY (2k anatomy probe: 1117/
  1118 retirements die with OPEN remainder; totality-scoped 6k arm
  BYTE-IDENTICAL to control -- preserved as -ftight). The widened
  (SMD-faithful) reading on the 6k confirmation pair
  (runs/trk3-confirm-gc-t6000-s1-rabcde vs -rabcdef): verdict-to-
  attrition ratio 0.0663 -> 0.0948 (+43 pct; challenge deaths 19 ->
  297, above-band class 0 -> 83, structure byte-equal, K18(i)
  unchanged) -- ratio bar MET -- but K17(iii) destructive off-
  diagonal BREACHES budget (43 SAME-OBJECT distinctness closures vs
  11.93; control has the same leak within budget only because the
  pooled quorum rarely fires: 9/19) and K18(iv) alternations 1 ->
  16. VERDICT: route f stays GATED default-off; the grain reading
  plus the measured same-object crossing leak (bands/floors under-
  protect real within-law variation at the channel grain) go to the
  author queue (item 10).
- (b) LATE CROSSOVER forensics (wave-2 twinned runs, matched-row and
  provenance-split): suspects (ii) wrong parents and (iii) inherited-
  tier-bad EXONERATED (holder-purity split flat: gc 0.958 impure vs
  0.962 pure; ow inherited n=1 0.989, above twin at every phase).
  CONVICTED CHAIN (mechanism, tex-ruled -- documented, not changed):
  override handoff births own transforms at evidence_n p50=11 that
  are WORSE than both the inherited tier they displace and the flat
  twin on the same rows (ow: equal error 0.0228 vs 0.0229 but ~26
  pct tighter emitted scales -> pure calibration loss, own deficit
  p=0.0000; gc: 2.1x error on tint at similar scale, own deficit
  +892/-491 p=0.0000 while inherited BEATS the twin +2053/-911);
  AMD 4.1's L1 auto-win asserts them unconditionally, tex
  sec:sculpting's consistent-observation NG update excludes exactly
  the failures that would repair them, and the same loop shields
  them from AMD 4.4 retirement (fires on 1.5-6.6 pct of births).
  Every link ruled; the composition is the defect. Mechanism branch
  of the track bar taken; author questions queued (item 11).
- Self-tests: shadow_monitors 36/36 (four new 5f checks), merge 0,
  kpi 17/17, hierarchy 0, edges 29/29, matching PASS, acquisition
  PASS, prediction PASS, background 21/21.

### R14. LEAN closeout -- joint adversarial judgment of tracks 1-3
### (2026-08-05; every bar recomputed from artifacts by the judge;
### final-report 3.2-3.4 + Section 6 amended; runnerup-monitor-report
### Section 7 added) -- TRACK 1 CLOSED-FIXED (refit passes the
### supplyproven gate bar; threetier "formation" claim WITHDRAWN as
### oracle-invalid), TRACK 2 CLOSED-MECHANISM-DOCUMENTED (flood =
### cold-start chain; floor GATED on a breached recall control),
### TRACK 3 verdicts CONFIRMED (one overclaim corrected)
- TRACK 1 (RU-FILL-2 refit pooled predictive, flag-scoped to
  --consolidation runnerup). Supplyproven bar MET, recomputed
  (tmp/judge-ru-census.py + pre-merge commit split): 2/2 full merges
  BOTH seeds at t3, DIRECT pool verdicts (no hoist detour, 0 starved,
  0 challenge deaths), and the SAME concept pairs (1,3)/(2,4) the
  certificate comparator merges at t69-98. The R11/R12 gating
  condition on the prequential verdict ("a corrective route passing
  the supplyproven 2/2 bar") is SATISFIED; the sep-bias is removed by
  construction (both legs refit via ml_record_channel over recorded
  outcomes; code reviewed, no smuggled thresholds; ripeness/refutation
  kept on the decayed prequential records). Mule guard bar MET on the
  covered span (run interrupted by signal 15 at t3669/4000, clean
  dump): zero cw/ccw merges (3 merges, all same-individual,
  K15-clean). Cost documented: 110 challenge deaths vs comparator 3,
  and one standing cross-kind absorber parent (38 children spanning
  glider/drifter/pulser -- the R11-3.2 record-route present-class,
  larger here). Threetier bar MISSED AS WRITTEN (0 final parents at
  8k; the two same-individual pacer hoists dissolve by t3263) -- and
  the judge finds THE BAR ITSELF ORACLE-INVALID: R10's "waltzer kind
  parent" (concepts 2+13) sat over the pair (waltzer#0, waltzer#2),
  which pair_oracle.json marks SAME-OBJECT (waltzer#2 = the t1501
  scheduled re-encounter, lineage_root waltzer#0). The refit resolves
  that same pair as a DIRECT FULL MERGE at t1500 -- the oracle-correct
  dedup -- and lands 8/8 sanctioned merges, 0 false, 0 starved (vs
  comparator 58/58 starved), 0 spurious parents. CONSEQUENCE: the
  runner-up species' "formation deadlock breaks" evidence is
  WITHDRAWN; NO build has ever formed a GENUINE two-individual kind
  parent on threetier; formation remains wholly owned by the
  commit-routing ruling (Q-2, author queue 1/9). Amended final
  verdict: runnerup-monitor-report.md Section 7.
- TRACK 2 (TRK2-LOG-1 pure logging + TRK2-FILL-1 incumbent floor,
  --context-floor, default off, twin-proven). Part-A probe CONVICTS
  the cold-start chain on the wave-2 artifacts
  (runs/track2-incumbent-probe-artifact-out.txt): 83.8/86.3 pct of gc
  births displace an incumbent ITSELF born the previous tick; median
  incumbent tenure at mid-spell births 1 tick. Confirmation pair
  TRUNCATED by signal 15 (nofloor t1802, floor t2024 of a planned
  6000; clean dumps; judge scored the common horizon t<=1802): births
  1232 -> 540 (-56 pct; per-2k 1367 -> 599; monitor-route births 10
  -> 23); 479 deferrals, all at incumbent evidence >= 0, and births
  displacing an evidence-covered incumbent fall 43.9 -> 0.0 pct (the
  floor provably binds at exactly the FILL-24 flat reference);
  population 1252 -> 616; K2(iii) birth-rate-falls FAIL -> PASS
  (P=0.0085). Mid-spell SHARE unchanged (~90 pct both arms): the
  floor scales the flood, it does not re-time it. POSITIVE-CONTROL
  BREACH: K9(i) own-context recall PASS (0.046 vs chance 0.043, perm
  p=0.028) -> FAIL (0.016 vs 0.031, p=0.858); between-arm Fisher
  p~0.017. The over-suppression detector the bar named FIRES; K2(i)
  regime association is UNDERPOWERED in BOTH arms at this horizon
  (block-perm p=0.18/0.28). Floor stays GATED default-off; author
  queue item 12. Cheapest next probe IF adoption is considered:
  re-run the registered pair to its full 6k horizon (powers
  K2(i)/K9(i)).
- TRACK 3 (R13) verified by recomputation: twin proof PASS 0 failures
  (764 member_dead ticks repaired; all other diffs additive);
  attrition decomposition reproduced exactly (82.3 pct retired, 54.8
  pct one-sided, 5,301 all-DIVERGENT retirements vs 46 challenge
  deaths, member_dead tick==0 2,387/2,387, context tier 88.2 pct
  one-sided); 6k confirmation pair reproduced exactly (challenge
  deaths 19 -> 297 by independent grep; ratio 0.0663 -> 0.0948;
  K17(iii) 43 vs 11.93 BREACH with the control at 9 in budget;
  K18(iv) 1 -> 16; K18(i) 106 UNCHANGED both arms; ontology sections
  byte-equal except a 1-byte learner_state delta; -ftight arm's
  events.jsonl byte-identical to control, confirming the empty
  totality scope). Crossover chain reproduced (override births
  evidence_n p50=11; own-provenance deficit concentrated on the
  moving channels: speed own 0.778 vs twin 0.819, tint 0.953 vs
  0.984, hue 0.869 vs 0.899; inherited beats the twin late).
  ONE OVERCLAIM CORRECTED: "zero base-route merge/context_merge
  events exist on ANY wave-2 run" is false --
  wave2-objectworld-t10000-s1 carries 16 base-route matching-face
  merges (theta_m/eta/lambda events). The EXONERATION STANDS: zero on
  the three forensics runs (gc/tt/mule), and on ow zero pair-monitor
  events reference an absorbed id after its merge tick. Ledger
  amended (TRK3-FILL-1, RU-FILL-2, TRK2-FILL-1).
- Self-tests re-run by the judge, all pass: shadow_monitors 36/36,
  merge 0, kpi 17/17, hierarchy 0, edges 29/29, matching PASS,
  acquisition PASS, prediction PASS, background 21/21.
  PYTHONHASHSEED=0 throughout; all closeout runs within the LEAN
  2k-8k cap (the track-2 "6k" pair actually covered ~1.8-2k before
  the orchestrator's signal).

### R15. SCREEN-2 attribution matrix + confirmation set, adversarially
### judged (2026-08-07; arms-bc-report.md; ledger SCR2-FILL-1/2/3,
### SCR2-LOG-1, SCR2-CENSUS-1, CONF-CENSUS-1, ARMSBC-JUDGE-1
### AUTHOR-FLAGGED; ledger sha256 37c60aba...2d40) -- VERDICT: PRIMARY
### BAR NOT MET, but its FORMATION half fell for the FIRST time,
### oracle-verified; arms b and c both REJECTED as ordered
- Rounds judged: SCREEN-2 (13 detached cells, threetier s1 8k, arms
  {a, b, c, cstate} x levers {none, basis, suff, basis+suff}, PREP-2
  build) + confirmation (14 cells: tt s2, mule 4k, supplyproven 2k,
  B-FLAT twins).  All 27 reached full horizons.  Judge recomputed
  every headline with an independently written probe (no import of
  the implementers' census scripts) and re-ran self-tests (all pass:
  46/46, merge 0, hierarchy 0, kpi 17/17, edges 29/29, 21/21,
  matching/acquisition/prediction PASS).
- FORMATION PROVEN (the Q-2 deadlock breaks honestly for the first
  time): SIX genuine kind parents, independently oracle-checked --
  two distinct lineage_roots, one kind, all four kind constants
  (curl/hue/shape/speed) hoisted, size left as child override,
  surviving to t8000 -- all in arm CSTATE (SCR-FILL-1's sustained-
  co-activation sharing state), seed 1: none 3 (waltzer c18 t1477;
  twirler c53, c63), basis 1, suff 2.  NOT the R14 lineage-pair
  error: e.g. c18 = (waltzer#0-lineage, waltzer#1).  Secondary-bar
  shape (orbiter over waltzer+twirler, shape/size/speed hoisted,
  curl/hue override) payload-verified on BOTH seeds under
  cstate/suff and once under b/suff.
- BUT EVERY PBAR CELL DISQUALIFIED on mandatory guards (multiple
  independent trips, all recomputed): (1) prediction below the flat
  twin on channel-matched confirm outcome, p ~ 0 all three cells
  (+259/-2252, +262/-2326, +296/-2195); only cstate/none offsets
  partially on llr (+0.0036, p=4.6e-52); (2) FALSE MERGES -- the
  campaign's first outside a smoke: certified full merges collapse
  dome+stump (kind grain) in EVERY threetier cstate cell BOTH seeds
  (t63/t36 et al., 2-5 per cell) plus same-kind two-individual
  collapses on s2; K15's cw/ccw grain is blind to them; (3)
  fabrication on the mule guard cell: cstate/none 4 cross-kind
  spurious formations vs 0.280 budget OVER, 3 surviving absorbers,
  depth 5 vs true 1; (4) purity 0.905/0.813/0.767 (commit-weighted)
  vs control 0.9998 -- impure leaves ARE the merge survivors; (5)
  churn rising on all three s1 cells; (6) seed 2: ZERO genuine
  parents (one-seed result).
- CAUSE localized (arms-bc-report 3.1): stream photocopying under the
  sharing state + DEAD-exclusion from the all-SHARED condition --
  the SCR-FILL-1 PREP-1 contamination class, now systematic.
  Cheapest probe defined: DEAD-blocks-merge + independence gate on
  the full-merge shape only, two cells.
- ARMS AS ORDERED: b cures starvation (0/58 starved) but forms
  almost nothing (1 payload-failing GENKD in 4 cells); c (runner-up
  species, certificate machinery replaced) fabricates -- depth 4-7
  vs true 2, 3-10 surviving cross-kind spurious, 0 payload-passing
  parents (even correct strider pairings hoist hx/hy and miss
  hue/shape/speed), though its merges are almost all correct lineage
  dedup.  CERTIFICATE MACHINERY CANNOT BE RETIRED: every
  payload-correct parent of the round was certificate-fired.  Levers
  not load-bearing for the primary bar (none 3 > suff 2 > basis 1 >
  basis+suff 0); suff load-bearing for the secondary shape only;
  basis rejected (cost, purity, formation loss).
- N-ARY NOTE (author): co-activation sets >= 3 cover 53-75 pct of
  all commits on threetier (control 71.4 pct, sizes to 13-17); ZERO
  adoptions in all 13 cells -- no parent ever gained a third member;
  cstate/none built TWO disjoint twirler parents over the same two
  individuals.  Pairwise-only comparison is a LIVE limitation; the
  N-ary nomination lever is not the fix (it decomposes to more pairs
  and measurably hurts).
- Author-queue additions: 13 (shared-evidence admissibility split:
  SHARED-certification/hoist vs full-merge distinctness), 14
  (guard-grain gaps: kind-grain false merges invisible to K15;
  fabrication budget on formations vs surviving absorbers).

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
  R14 UPDATE: the R10/R11 runner-up counter-evidence ("threetier
  deadlock breaks; waltzer kind parent survives to 8k") is WITHDRAWN
  as oracle-invalid -- that parent sat over the SAME-OBJECT pair
  (waltzer#0, waltzer#2 = its scheduled-re-encounter lineage
  duplicate), which the refit build correctly resolves as a direct
  full merge. No build on any route has formed a genuine
  two-individual kind parent on threetier. Q-2's negative stands in
  full, and commit routing (author queue 1/9) is its sole owner.
  R15 UPDATE -- FORMATION HALF ANSWERED POSITIVE, BAR STILL UNMET:
  under the cstate evidence-sharing state (SCR-FILL-1), six
  oracle-verified genuine two-individual kind parents formed and
  survived on threetier seed 1 with correct payload -- the first
  honest formation in the campaign (arms-bc-report.md).  The cells
  are disqualified by mandatory-guard trips (kind-grain false
  merges, prediction below the flat twin, mule fabrication, rising
  churn, no seed-2 replication).  Q-2's blocker moves from "commit
  routing starves the stream" to "shared evidence contaminates the
  full-merge corner" (author queue 13); the starvation half is
  demonstrably curable by an evidence-admissibility ruling alone.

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
  R14 UPDATE -- MECHANISM ATTRIBUTION LANDED: the flood is a
  COLD-START CHAIN (84-86 pct of births displace a 1-tick-old
  incumbent; median incumbent tenure at mid-spell births 1 tick;
  runs/track2-incumbent-probe-artifact-out.txt). The owed
  filling-level attempt (TRK2-FILL-1 incumbent floor) halves births
  and flips K2(iii) to PASS but BREACHES the K9(i) own-context
  recall control on the truncated confirmation pair -- floor GATED
  default-off. What remains is the AUTHOR TRIGGER RULING
  (final-report 3.2 NEXT STEPS -- THEORY; author queue item 12),
  now with measured stakes on both sides.

Q-4. VERDICT-LAYER ATTRITION + DISSOLUTION OVER-FIRE -- ATTRIBUTION
  LANDED for the attrition half (R13, track3-verdict-transfer-
  report.md): one-sided starvation = commit routing (owner Q-2 /
  author queue 1); the certified-DIVERGENT dead-end = the pooled
  SM-21 quorum grain (TRK3-FILL-1 route f built and measured -- ratio
  bar met, false-verdict guard breached, GATED; author queue 10);
  the remainder = SM-13 lapsed-traffic decay as designed (now
  instrumented, TRK3-LOG-1) plus world mortality (the monitor-
  lifetime theory question of final-report 3.3 stands). member_dead
  tick defect fixed (TRK3-FIX-1). STILL OPEN: the dissolution
  over-fire half (K16 false dissolutions 60-619 vs budgets; K18(i)
  106 false consolidation-shape fires -- all dissolution shape --
  reproduced UNCHANGED on both R13 6k arms) and K22 reversals --
  the FILL-17 single-stream basis question remains the suspect
  (final-report 3.3 NEXT STEPS -- THEORY).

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
10. (NEW, R13 track-3) SM-21 challenge-death quorum GRAIN: pooled
   pair-level (implemented; structurally uncrossable on multi-channel
   partially-divergent pairs -- the wave-2 5301-monitor dead-end) vs
   the SMD 2.8 per-channel reading (TRK3-FILL-1 route f, GATED:
   ratio bar met, +43 pct verdicts, but 43 SAME-OBJECT distinctness
   closures vs 11.93 budget on the 6k arm). The leak itself is
   informative: per-channel home crossings fire above alpha on true
   same-law pairs, so the SM-2 band / W3R-FILL-3 floor machinery
   under-protects real within-law variation at that grain. Adopt /
   reject / order a corrective reading (e.g. a derived per-channel
   crossing floor) with the W2R-2 batch.
11. (NEW, R13 track-3) Transfer handoff (final-report 3.4, chain now
   measured): (i) should the override-born own transform have to
   BEAT the inherited holder prequentially before AMD 4.1's L1
   auto-win asserts it; (ii) should override founding inherit the
   holder's predictive WIDTH (ow deficit is pure calibration: equal
   error, 26 pct tighter scales); (iii) does sec:sculpting's
   consistent-observation NG update intend to exclude the asserting
   transform's own failures (the measured confirmation-bias freeze
   that also disables AMD 4.4 retirement, firing on 1.5-6.6 pct of
   births). Numbers in track3-verdict-transfer-report.md Section 2.
12. (NEW, R14 track-2) Context-tier incumbent floor (TRK2-FILL-1,
   --context-floor, GATED default-off): the flood is convicted as a
   cold-start chain (84-86 pct of births displace a 1-tick-old
   incumbent). The smallest in-theory floor (defer displacement when
   the incumbent's evidence-only terms cover the snapshot at least
   as well as the FILL-24 flat reference) halves births and makes
   the birth rate FALL (K2(iii) FAIL -> PASS) but BREACHES the
   K9(i) own-context recall positive control (0.046 -> 0.016,
   between-arm p~0.017) on the truncated ~2k pair. Decide: (a)
   adopt a floor reading -- likely needing a form that spares
   later-recallable births; (b) rule the flood lawful and order
   fast consolidation instead (final-report 3.2 THEORY names both
   readings); or (c) order the full-6k confirmation pair first
   (K2(i)/K9(i) are underpowered at the truncated horizon).
13. (NEW, R15 arms-b/c judgment) SHARED-EVIDENCE ADMISSIBILITY SPLIT
   (arms-bc-report.md 3.1, the round's highest-leverage ruling): the
   cstate sharing state is the ONLY configuration that forms genuine
   payload-correct kind parents, and the same photocopied streams
   let the certified full-merge shape collapse two kinds (dome+stump
   in every threetier cstate cell, both seeds; DEAD-certified
   discriminating channel excluded from the all-SHARED condition).
   Decide: may counterfactually shared observations certify the
   DISTINCTNESS side (the full-merge shape), or only the SIMILARITY
   side (SHARED certification and hoist)?  The proposed reading --
   full merge requires independently-attributed evidence; hoist does
   not; DEAD blocks the merge shape -- is a two-cell probe on the
   existing build.
14. (NEW, R15) GUARD-GRAIN GAPS exposed by the round (arms-bc-report
   3.5): (a) the K15 sub-kind guard is blind to KIND-grain false
   merges (dome+stump scored 0 on it while collapsing two kinds);
   (b) the fabrication budget counts hoist-time FORMATIONS, so a
   standing cross-kind absorber grown by later merges passes it.
   Adopt the kind-grain false-merge clause and the surviving-parent
   budget reading (both applied, flagged, in ARMSBC-JUDGE-1 /
   CONF-CENSUS-1) or rule alternatives.
