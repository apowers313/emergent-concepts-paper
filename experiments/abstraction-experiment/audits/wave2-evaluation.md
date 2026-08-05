# Wave 2 -- Adversarial Evaluation (mission rule 6 / charter W-3, W-5)

2026-08-05. WAVE-2 ADVERSARIAL EVALUATOR. Judged against
waves/wave2-manifest.json (registered 2026-08-05, before launch; ledger
frozen at sha256 2c0ad790...e12f54c6) and kpi-charter.md Section 5.
Build: the gate-r5 PASS build plus the wave-2 prep closures R-1/R-2/R-3
(registry.md). Comparator: audits/wave1-evaluation.md. Every
verdict-carrying number in this document was either re-derived by this
evaluator from retained artifacts
(audits/wave2-evaluation-recompute.py -> wave2-evaluation-recompute.txt,
PYTHONHASHSEED=0, own implementations of ARI / sign test / top-share /
vacuous scan / K14 completion / spawn invariant / K25 n=1 tally) or read
from a kpi-report.md whose companion numbers this evaluator
spot-recomputed and matched exactly. Four runs had no KPI report; this
evaluator scored them (Section 1). Run-owner summaries were never used
as evidence (charter 2.4). ASCII only.

--------------------------------------------------------------------------
## VERDICT: WAVE 2 IS FAIL
--------------------------------------------------------------------------

Of the 22 Tier-1 targets in the registered set, TWENTY FAIL at the wave
grain (each fails on at least one powered scored run); K11 PASSES on
all eight scored runs (the campaign's first full-matrix Tier-1 PASS)
and K15 passes on every powered run (UNDERPOWERED on both base-threetier
runs). Both HEADLINE KPIs fail again: K7 loses to the appearance
baseline 8/8 (cumulative 14/14 across the campaign), and K25 fails on
all four twinned runs -- its one clause-(i) PASS (objectworld,
+52/-13, p=0.0000) is refuted as an inheritance result by its own
provenance counterfactual (clause (v): the advantage survives with
inherited emissions excluded, +49/-31, p=0.0283 -- matching-side, the
same signature as wave 1). Multiple Section-4 pairings fail in the same
run set. Five of twelve launches cap-truncated (all in-harness,
SIGTERM-clean -- the wave-1 CV-4 breach class is closed). Under charter
W-2 the wave is FAIL.

CENTRAL-QUESTION OUTCOMES (the two the mission put to this wave):

1. CERTIFIED FULL MERGES DID NOT FIRE ORGANICALLY. Zero in every run
   (third consecutive zero record: wave-1's 6 runs, rem124's 4 runs,
   wave-2's 8 runs), now at 10-47x the rem124 horizon and with the
   REM8-FILL-3 G7 audit showing the failure is NOT starvation-excused
   (per-run UNEXCUSED true-duplicate pairs with world supply >= the
   frozen 27-event clock: mule-s1 183/183, mule-s2 104/104, tt-s1
   152/186, tt-s2 143/177, tth-s1 139/170, gc-s1 4701/5122, gc-s2
   5011/5571, ow-s1 7/8). Charter 6.2 D1 is now SATISFIED for the
   certified-full-merge construction; D2 is NOT -- the decisive
   seeding/floor routes recorded in FILL-21 AMENDED were deliberately
   left unimplemented this round (manifest ledger note). Section 4.1
   states the exact remaining routes. Status: DISPROVEN-CANDIDATE,
   one route round from a mechanism verdict either way.
2. HIERARCHY FORMATION DID NOT SURVIVE THE STRICTER SELECTOR on the
   monitor route. The dedicated 3-level world formed ZERO parents in
   94,641 observed ticks (seed 1) and 60,000 (seed 2); 100 percent of
   its consolidation fires deferred (tt-s1 181/182 starved, tt-s2
   175/175 starved). Every parent that exists anywhere came from the
   record-comparison route (FILL-2 reversible hoists: GC 555/695,
   OW 72, mule 7/6, tth 4), and that structure fails K7 on all 8 runs.

--------------------------------------------------------------------------
## 1. Run disposition (what actually ran)
--------------------------------------------------------------------------

Registered: 12 launches (8 scored + 4 B-FLAT twins). Actual
disposition, verified from timing.jsonl / TRUNCATION-NOTE.md /
config.json (NOT from the work-order run list, whose tick figures for
tt-s1 and gc-s1/gc-s1-bflat disagree with the artifacts; artifacts
govern, charter 2.4):

| registered run | actual dir | observed/config | disposition |
|---|---|---|---|
| threetier 100k s1 | wave2-threetier-t100000-s1 | 94641/100000 | in-harness cap truncation at 10800 s (MOD-6, clean dump). Scored by THIS EVALUATOR (no owner KPI pass). |
| threetier 60k s2 | wave2-threetier-s2-as-written | 60000/60000 | complete, 5120 s. Scored (owner report; spot-matched). |
| threetier-hard 60k s1 | wave2-threetier-hard-s1-as-written | 36482/60000 | cap truncation (10800 s). Scored (owner report; spot-matched). |
| threetier-hard twin | wave2-threetier-hard-s1-b-flat | 37654/60000 | cap truncation on a B-FLAT twin (10536 s wall) -- the wave-1 base-cost component (D-4) is alive on this world. |
| mule 20k s1 | wave2-mule-t20000-s1 | 20000/20000 | complete, 7802 s. Scored (owner report; spot-matched). |
| mule 20k s2 | wave2-mule-t20000-s2 | 16679/20000 | cap truncation. Scored by THIS EVALUATOR. (Absent from the evaluation work order's run list; the registration governs -- included.) |
| gridcreatures 16k s1 | wave2-gridcreatures-t16000-s1 | 16000/16000 | complete, 8226 s. Scored by THIS EVALUATOR with its twin. |
| gridcreatures s1 twin | wave2-gridcreatures-t16000-s1-bflat | 16000/16000 | complete, 1569 s. Twin report also produced by this evaluator. |
| gridcreatures 16k s2 | wave2-gridcreatures-s2-as-written | 16000/16000 | complete, 8460 s. Scored (owner report; spot-matched). |
| gridcreatures s2 twin | wave2-gridcreatures-t16000-s2-bflat | 16000/16000 | complete, 1452 s (owner report). |
| objectworld 10k s1 | wave2-objectworld-t10000-s1 | 9875/10000 | cap truncation. Scored (owner report; spot-matched). |
| objectworld s1 twin | wave2-objectworld-s1-b-flat | 10000/10000 | complete, 1283 s (owner report). |

Pace-cap discipline: ALL truncations were executed by the in-harness
MOD-6 cap with clean dumps -- zero external-poller breaches (wave-1
CV-4 class CLOSED). Throughput at the same worlds improved materially
(threetier cumulative 8.82 t/s at 94.6k vs wave-1's 2.8 t/s at 30.4k;
REM-5/MOD-5 live) but five truncations remain and the charter-2.3
">= 1 seed at >= 100k" row is AGAIN UNFILLED (94641 observed < 100000;
K23(iv) reports UNDERPOWERED with the UNOBSERVED marker, as
pre-registered). The threetier ">= 2 seeds at >= 50k" row IS now
filled (94641 + 60000 observed).

Charter-compliance findings against the wave itself:

- CV-W2-1: five actual run directories differ from the manifest's
  registered run_dir strings (e.g. runs/wave2-threetier-t60000-s2 ->
  runs/wave2-threetier-s2-as-written). Joins re-established from
  config.json gym/seed/config; a registration-traceability defect,
  not an evidence defect. Register with final dir names in wave 3.
- CV-W2-2: three scored runs and one twin were left without a KPI
  pass by their run owners; this evaluator produced their reports
  (retained in the run dirs, kpi-driver.log alongside).
- CV-W2-3: the W2-3 wave-watch item (rem7 probe re-run on wave-2 GC
  artifacts) had not been executed; this evaluator ran it
  (tmp/wave2-rem7-probe-gc-s1-out.txt). Verdict in Section 4.3.
- Byte-identity twin discipline: no fresh instrument-purity twin was
  run this wave; purity carries over from the r2-devolve twin proof
  on the identical instrument build (registry, R-2 closure). Owed
  again at the next instrument change.

--------------------------------------------------------------------------
## 2. Evaluator re-derivation (charter 2.4 / W-5)
--------------------------------------------------------------------------

Spot-recomputed by audits/wave2-evaluation-recompute.py with OWN
implementations (ARI contingency form; one-sided binomial sign test;
top-share tally; vacuous-level scan; K14 completion tally over
oracle-classified SAME-OBJECT nominations; spawn invariant; K25 n=1
case tally incl. the clause-(v) exclusion). Every recomputed number
matched the committed kpi-report.md values exactly. Six Tier-1 KPIs
spot-recomputed (K3, K7, K10, K14, K19, K25 -- charter minimum four,
including the required K25 and K14):

| quantity | gc-s2 | mule-s1 | tth-s1 | ow-s1 |
|---|---|---|---|---|
| K3(i) top kind-grain share / world top | 0.032 / 0.618 | 0.724 / 0.500 | 0.568 / 0.167 | 0.650 / 0.142 |
| K7(i) own-ARI proj_kind | 0.0081 | 0.0282 | 0.040 | 0.0103 |
| K7(i) own-ARI unprojected | 0.0059 | 0.1587 | 0.058 | 0.0111 |
| K7(i) k-means appearance ARI | 0.687 | 1.000 | 0.790 | 0.047 |
| K7(iv) parent recall | 4/5 | 3/3 | 1/6 | 9/13 |
| K10(iii) vacuous levels (own scan) | 129 | 0 | 0 | 0 |
| K14(i) completion | 0/5571 | 0/183 | 0/170 | 20/28 |
| K14 certified FULL MERGES | 0 | 0 | 0 | 0 |
| K14 shapes (defer/dissolve/hoist) | 5723/1404/1 | 117/153/0 | 179/188/2 | 115/297/0 |
| K19(i) spawn invariant violations | 0 | 0 | 0 | 0 |
| K25 transfer cases | 4728 | (no twin) | 51 | 676 |
| K25(i) n=1 learner/twin wins | +4/-2 p=0.344 | n/a | +1/-0 p=0.500 | +52/-13 p=0.0000 |
| K25(v) n=1 excluding inherited rows | +4/-2 p=0.344 | n/a | +2/-1 p=0.500 | +49/-31 p=0.0283 |

Full-merge census re-derived independently by direct event scan over
ALL EIGHT as-written runs (Section 4.1 table): 0 certified full merges
everywhere; the grep census agrees with the RunBundle-joined
recompute on every run.

Spawn invariant: ZERO violations on all four recomputed runs (and the
reports show zero on the other four) -- unlike wave 1 (gc-s2 had 2),
NO alpha-budget PASS is F-6-voided this wave. Budget FAILs stand on
their own numbers.

--------------------------------------------------------------------------
## 3. Per-KPI verdict table (wave grain), with wave-1 deltas
--------------------------------------------------------------------------

Verdict columns are per scored run. W-2 rule: wave PASS only if PASS on
every powered run. UP = UNDERPOWERED, PE = PRECONDITION-EMPTY, NE =
NOT-EXERCISED, TR = truncated (scored at observed span). K25 is NE BY
DESIGN on tt-s1/tt-s2/mule (no twins registered). W1 = wave-1 wave
verdict for comparison.

| KPI | tt-s1 (TR 94.6k) | tt-s2 (60k) | tth-s1 (TR 36.5k) | mule-s1 (20k) | mule-s2 (TR 16.7k) | gc-s1 (16k) | gc-s2 (16k) | ow-s1 (TR 9.9k) | WAVE | W1 | delta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K1 novelty-tracked creation | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | tt fixed (W-4 escalation K1(i) at 56k resolved: 60k now 0.124 vs 0.093); GC/OW births still machinery-driven |
| K2 context + regime assoc | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | NEW: K2(i) regime association now PASSES on GC both seeds (p=0.0102/0.0024; wave-1 ARI 0.000-0.027) -- (ii)/(iii) birth clauses still fail |
| K3 no collapse | PASS | PASS | FAIL | FAIL | FAIL | PASS | PASS | FAIL | FAIL | FAIL | tt now passes; mule 0.724 vs 0.500 and tth 0.568 vs 0.167 concentrate under record-route super-lineages |
| K4 no explosion | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | context tier still the driver on GC (i-context rate RISING); tt fails only late-root sweep (iii) |
| K5 individual purity | PE | PE | UP | UP | FAIL | FAIL | UP | FAIL | FAIL | FAIL | tt PE (no parents -- routed to K7); wave-1 56k purity-decline escalation moot for the same reason |
| K6 kind-level landing | PE | PE | FAIL | UP | UP | FAIL | FAIL | FAIL | FAIL | FAIL | GC L-KIND rate 0.975 (i) passes; wrong-kind landings (iii) and OW misroute trend fail |
| K7 kind recovery [HEADLINE] | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | 8/8 loss to k-means (0.008-0.335 vs 0.523-1.0); mule REGRESSED (0.16 -> 0.028, projection now HURTS: proj 0.028 < flat 0.159, K7(ii) FAIL on 4 runs); tt-s1 best-ever 0.335 vs 0.800 |
| K10 no spurious/stacking | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | vacuous levels COLLAPSED (0 on 6 runs, 129/... on GC vs 22-164 everywhere in wave 1: REM-1/2 live); NEW failure face: cross-kind-spurious parents (W8 oracle live): GC 99, OW 31, mule 7; depth 5-9 vs true 1+1 |
| K11 exactly-once | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | FIRST full-matrix Tier-1 PASS of the campaign; wave-1 D-5 (9-27 unlawful states, growing with length) closed incl. at 94.6k/60k |
| K12 override fidelity [T2] | NE | NE | FAIL | FAIL | FAIL | FAIL | FAIL | PASS | (T2) | NE | first exercise; precision below permutation 95th pct on 5 of 7 |
| K14 duplicate consolidation | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | full merges 0 -> 0 (three consecutive zero records); completion now HONEST (wave-1's 3202/5884 "completions" were the premature hoists REM-1 struck); first nonzero honest completions: ow 20/28 + gc-s1 3 (record-route merges) |
| K15 no sub-kind merge | UP | UP | PASS | PASS | PASS | PASS | PASS | PASS | PASS* | NE (W8) | first exercise; 0 above-band destructive merges anywhere; *UP on both base-tt runs accumulates (W-4) |
| K16 dissolution | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | NE (W8) | first exercise; false dissolutions blow budgets (gc-s2 619 vs 38.4; tth 106 vs 0.86; ow 60 vs 3.1; mule 85 vs 0.92); recall fails (gc-s2 19/192, mule 0/2) |
| K17 verdict matrix | FAIL | UP | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | NE (W8) | first exercise; modal outcome for EVERY true class is an attrition closure (member_dead / retired), not a verdict; destructive off-diagonals over budget on mule/tth/ow |
| K18 false-fire + under-fire | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | new (i) face with W8: false consolidations gc-s2 333 / gc-s1 (fail) / ow 9 over budget; (iii) missed TRUE-NEW 1-2 on tt/tth; (iv) alternations 3 on tth (wave-1's two single-alternation runs now exceeded) |
| K19 cost bounds | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | throughput up ~3x on tt (8.82 t/s cum at 94.6k) but 5 truncations; monitor census slope positive on 6 runs (ow +115.8/window worst); candidates/commit slopes 0.37-7.2; tth B-FLAT twin ALSO truncated (base cost) |
| K20 convergence | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | tt-s2 T_conv 51001 > T/2; GC/OW have NO stationary window at all |
| K21 churn decay | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | tt down to 6-8 unattributed stationary events (near-miss); mule 424; GC/OW no stationary window |
| K22 no oscillation | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | base-tt now clean; zero-fresh-evidence reversals REAPPEARED elsewhere (gc-s2 21, tth 6, ow 2) with rising late reversal rates on mule/tth |
| K23 prediction vs baselines | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | wave-1 D-6 emission deaths CLOSED (FILL-37: zero died channels anywhere); inherited tier EXISTS and beats B-APP on mule/tth/gc-s2 (e.g. mule +5858/-1330) but is below persistence on ow (p=0.0033); (iv) 100k clause UNOBSERVED at 94641 |
| K24 conditioned prediction | FAIL | FAIL | FAIL | UP | UP | FAIL | FAIL | UP | FAIL | FAIL | NEW: tth K24(i) conditioned-vs-B-FLAT PASS (+843/-340 p=0.0000 -- the directive-6 criterion fires for the first time); GC (i) fails (+126/-110 p=0.16); curl/speed below B-PERS on tt/tth |
| K25 first-encounter transfer [HEADLINE] | NE (design) | NE (design) | FAIL | UP | UP | FAIL | FAIL | FAIL | FAIL | FAIL | first full exercise (FILL-36/W10 live). ow (i) +52/-13 p=0.0000 BUT (v) counterfactual FAILS (+49/-31 p=0.0283: advantage is NOT inheritance-borne); gc (i) +4/-2 n.s.; (iii) late crossover fails on all four twinned runs; (iv) veteran-gap fails gc/ow, passes tth |
| K28 STABLE+ACCURATE | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | no run STABLE (no qualifying T_conv) or ACCURATE |

Diagnostics rendered but not targeted (dedicated waves owed): K8 [T2]
gc-s2 PASS / gc-s1 FAIL (seed-fragile) / ow FAIL; K9 PASS on BOTH GC
seeds (own-context recall above chance, monopoly guard HOLDS with
K2(i), post-hoist predecessor recovery 62/162 -- the context tier's
first genuine wins), FAIL elsewhere via the T-G guard; K26 FAIL
(monitor-route regime births exist on GC but latencies 0-398 cycles vs
derived ~2; regimes without births remain); K27 FAIL (accretion rising;
consolidation events now > 0: gc-s2 9, mule 3, ow 8 -- the wave-1
zero-record broken, but 3 orders of magnitude below the birth rate);
K13 NOT-EXERCISED (W6 never built -- second wave; accumulating toward
UNTESTED, W-4).

Section-4 pairing check (same-run rule): the parents-form column
(record-route parents on gc/mule/ow/tth) is unquotable -- its
counterpart K10 FAILs in the same six runs (cross-kind-spurious
parents); individual-purity passes pair with K7 FAILs in the same
runs; prediction-wins is moot (K23 FAIL); cost-bounded pairs fail both
columns (K19 FAIL + K14 completion FAIL). The wave fails the pairing
rule independently of the per-KPI rule.

W-4 length-robustness ledger: the three wave-1 escalations at 56k are
dispositioned -- K1(i) RESOLVED (PASS at 60k and 94.6k); K11(i)
RESOLVED (0 unlawful at 60k/94.6k, the D-5 fix held at scale); K5(iii)
MOOT-BY-ABSENCE (no parent ever forms on base threetier;
PRECONDITION-EMPTY routed to K7). No new pass-short/fail-long
escalation was found this wave; the accumulating items are the
UNDERPOWERED/UNOBSERVED truncation clauses (K23(iv)) and the K15/K17
UPs on base threetier.

--------------------------------------------------------------------------
## 4. WHY -- central questions and diagnosis with attribution (2.5)
--------------------------------------------------------------------------

### 4.1 Qa: the certified full merge remains unreached -- charter 6.2
### assessment [attribution: ledgered-filling defect family
### (INT-FILL-7 seed-0 + FILL-14 cold start) with the mechanism
### attribution now BLOCKED ONLY by the untried route list]

The zero-merge census, re-derived by direct event scan:

| run | full_merge | hoist | dissolution | deferred | starved fires |
|---|---|---|---|---|---|
| tt-s1 94.6k | 0 | 0 | 0 | 182 | 181 |
| tt-s2 60k | 0 | 0 | 0 | 175 | 175 |
| tth-s1 36.5k | 0 | 2 | 188 | 179 | 152 |
| mule-s1 20k | 0 | 0 | 153 | 117 | 109 |
| mule-s2 16.7k | 0 | 0 | 81 | 87 | 81 |
| gc-s1 16k | 0 | 2 | 1416 | 6182 | 5223 |
| gc-s2 16k | 0 | 1 | 1404 | 5723 | 4884 |
| ow-s1 9.9k | 0 | 0 | 297 | 115 | 107 |

The evidence chain, extended from rem124 to scale:

- The rem124 driving quantity REPRODUCES at 20k on the Qa instrument:
  mule-s1 certificates are 4634 DIVERGENT / 307 SHARED / 306 DEAD;
  1654 DIVERGENT certificates closed at n_a+n_b <= 12 events; 2690
  are ONE-SIDED (one stream empty, e.g. tick 16 pair (5,9) f:hy at
  n_a=0/n_b=7). These are terminal per SMD 2.8 and document-lawful
  per SM-21's single-crossing definition (gate-r5 Section 2.4).
- The early certificates are FEATURE channels (f:hy, f:size, f:hue,
  f:shape) on a world with NO regime schedule -- so the REM-4/FILL-34
  conditioning fix cannot and did not touch them (it conditions
  TRANSFORM comparisons only; its scope limit (i) leaves feature
  channels unconditioned, a queued author item). The "conditioning"
  half of this round was therefore structurally incapable of reaching
  the measured driver; the "seeding" half (SM-2 band seed at
  nomination) WAS NEVER IMPLEMENTED -- the manifest's ledger note
  records the four FILL-21 AMENDED routes as deliberately deferred to
  this evaluator round. The work-order premise that this round's
  "conditioning+seeding fixes" have been tried is therefore
  INCORRECT on the seeding half, and the 6.2 test must be scored
  accordingly.
- Starvation closes what DIVERGENT does not: on base threetier 100
  percent of fires are starved deferrals (SM-22 cap via FILL-33)
  while the K14 G7 audit shows world-side supply >= the 27-event
  clock on 143-152 pairs per run. The starvation is therefore
  INTERNAL to the monitor stack (deduplicated per-channel event
  accrual under FILL-1's encounter grain never reaches the clock on
  these 12-channel rotation worlds), not a world-supply artifact.
- FILL-5 reopen supply (route (d)) is now partially measured: 11
  reopens on mule-s1 at 20k -- reopens exist, and still 0 merges.

CHARTER 6.2 SCORING, stated exactly:

- D1: SATISFIED. K14 (Tier-1, carrying the consolidation mechanism)
  fails on the fidelity-gated build on 8 runs across 5 worlds and 2+
  seeds, with the driving quantity identified from artifacts (early
  terminal DIVERGENT certificates on immature/one-sided pair streams;
  internal dedup starvation as the complementary closure) and the
  starvation excuse G7-audited away.
- D2: NOT SATISFIED. Untried routes, in charter D2 categories:
  (a) alternative ledger fillings -- UNTRIED: SM-2 band seed at pair
      nomination (amend INT-FILL-7, whose "costs clock, not
      validity" rationale is now contradicted by measurement twice);
      FILL-14 cold-start length. Both directly target the measured
      3-12-event DIVERGENT crossings.
  (b) alternative source readings (author items, queued, undecided):
      AMD 3.1 familiarity floor on SM-8 nomination (queue 6) -- would
      eliminate the one-sided/newborn certificates; SM-22 cap-permits
      vs shape-requires (queue 1); FILL-34 scope (i) feature-channel
      conditioning (queue 2) -- outcome-relevant on GC where f:light
      DIVERGENT blocks every fuzzit-respawn merge; FILL-1 dedup grain
      at the monitor (the internal-starvation driver) -- NEW author
      surface from this wave.
  (c) in-rules MODs -- available if (a)/(b) fillings are read as
      insufficient: e.g. a tracked MOD making per-channel
      distinctness certification require both streams nonempty.
  (d) gym redesign -- UNTRIED: a duplicate-certification world whose
      channel roster and re-encounter schedule deliver 27
      deduplicated events per channel per stream inside a 3-hour
      wall (no current world provably does at the monitor's grain).
  (e) run/power extension -- WEAKENED but not closed: reopen route
      needs >= 50k mule horizons, infeasible at current cost (50k
      projects ~14 h); blocked behind the cost work, not refuted.
- D3 (which claim would fall): SMD 2.8/3.1 -- that the certified
  all-SHARED full merge is reachable on finite true-duplicate supply
  (with 4.4's worked duplicate-contexts completion). If routes
  (a)-(c) land and true-duplicate pairs still terminal-DIVERGE or
  starve internally with G7-adequate supply, the claim is
  DISPROVEN-AS-WRITTEN (not UNTESTABLE -- the self-test proves the
  species reachable end-to-end, so the gap is between the mechanism's
  nomination/certification statistics and any real evidence stream,
  which IS the claim under test).

VERDICT ON QA: DISPROVEN-CANDIDATE, formally short of DISPROVEN on D2.
The next round is decisive: implement (a)+(c), put (b) to the author,
build (d); if the census is still zero, declare per 6.2.

### 4.2 Qb: formation starves under full certification; the record
### route is the only formation engine and its structure is wrong
### [attribution: same filling family as 4.1 (the selector is
### downstream of the certificates it waits for); K7 owns the [H]
### verdict; not yet mechanism]

- Base threetier: 0 parents at 94,641 and 60,000 observed ticks;
  every fire a starved deferral; certificates 1950 DIVERGENT / 551
  SHARED (s2). K5/K6 PRECONDITION-EMPTY route to K7 (charter 2.1);
  K7(iv) recall 0/6 and 0/4. The FILL-36/REM6-FILL-1 recorded
  deviation ("threetier forms no hierarchy at small horizons") is now
  measured at the charter long horizon -- it is not a horizon effect.
- Where parents DO form (record route): they immediately fail the
  don't-fake-it column -- cross-kind-spurious formations over the
  family alpha budget (gc-s2 99 vs 38.4; ow 31 vs 3.1; mule 7 vs
  0.92), depth 5-9 vs true 1+1, and mule's K7 projection now WORSE
  than flat (0.028 vs 0.159; K7(ii) FAIL on 4 runs) -- the record
  route without monitor-certified consolidation pressure produces
  wrong parents faster than dissolution can remove them.
- NET: the amended selector fixed exactly what it targeted (vacuous
  levels 22-164 -> 0 on six runs; premature hoists ~9000/run -> <= 2)
  at the cost of exposing that NO route produces certified-correct
  structure. Formation is not dead -- it moved to the wrong engine.

### 4.3 Qd: context-tier trigger-filling churn is UNCHANGED
### [attribution: acquisition-trigger filling (spec 4.1 reading /
### INT-FILL-9 family); one more filling-level fix owed before any
### mechanism attribution]

Rem7 probe re-run on wave-2 gc-s1 by this evaluator: 11,303 context
births (1388-1532 per 2k window, NOT decaying); mid-spell residue
80.8-91.7 percent across adjacency windows +2/+1/+0 -- statistically
indistinguishable from the wave-1 baseline 80-92 percent; ~13.5
births per world situation instance; per-spell median 9 births inside
stationary spells. The world-driven positive control SURVIVES
(adjacency excess above chance, p = 0.0018-0.0054). Tier-symmetric
consolidation and re-election are live but three orders of magnitude
too slow (gc-s2: 12,068 births vs 9 context consolidations, 162
context hoists). Live contexts 11,507/12,230 vs the wave-1 13.7k --
a ~13 percent reduction, not remediation. K2(ii)/(iii), K4(i-context),
K27(ii) fail accordingly. GENUINE WINS in the same runs: K2(i) regime
association passes both GC seeds for the first time, and K9 passes
both GC seeds (recall above chance, monopoly guard holding, 62/162
post-hoist predecessor recoveries) -- the context tier's matching face
works; its acquisition face floods it.

### 4.4 Inheritance (Qc): live, measurably predictive, and NOT yet
### the charter's transfer content [attribution: mixed -- carrier
### verified; the headline rides on structure that D-1/D-2 poison;
### plus an OW-specific inherited-tier deficit needing forensics]

- The D-2 closure is REAL: inherited-provenance emissions exist at
  scale (mule 33.7 percent of channel emissions, rising by quarter;
  ow 34.8 percent reaching 59 percent in late windows; tth 298k
  inherited rows in the K25 case stream; base threetier zero -- no
  parents to inherit from, consistent).
- The inherited tier beats B-APP where structure is least wrong
  (mule +5858/-1330; tth +2105/-1898; gc-s2 +742/-588) -- inherited
  transforms carry genuine predictive content (T-H's decorative-
  hierarchy scenario is refuted in those runs).
- But the HEADLINE fails everywhere exercised: gc (i) +4/-2; tth (i)
  1 untied pair (the FILL-32 world un-saturated B-PERS but n=1 ties
  persist); ow (i) +52/-13 p=0.0000 yet (v) shows the advantage is
  NOT inheritance-borne (+49/-31 with inherited rows excluded) --
  matching-side landing, wave-1's signature. And (iii) late
  crossover fails on all four twinned runs: whatever transfers at
  n=1 is later WORSE than flat -- the inherited/own handoff
  (override birth, AMD 4.4) or the underlying wrong parents corrupt
  the veteran regime. ow additionally shows the inherited tier below
  persistence (K23 iii-inherited p=0.0033) -- forensics owed on
  resampling-world inheritance quality.
- CONCLUSION: inheritance cannot be scored for the AMD 33/441 claim
  until the structure under it is certified-correct (4.1/4.2). It is
  NOT PRECONDITION-EMPTY any more -- it is exercised and failing for
  identified structural reasons. No mechanism attribution.

### 4.5 First-exercise findings: the verdict layer closes by
### attrition, and dissolution over-fires [attribution: UNKNOWN --
### forensics owed before any of implementation / filling / oracle
### (gym-instrument) / mechanism can be assigned]

W8/W10 instruments, live for the first time, expose a new failure
cluster nothing in wave 1 could see: (i) K17's modal outcome for
EVERY ground-truth class on every world is pair_monitor_closed:
member_dead or :retired -- monitors mostly outlive their members or
their evidence, not their questions; (ii) false dissolutions exceed
alpha budgets by 1-2 orders (gc-s2 619 vs 38.4); (iii) K16 recall
fails where vacuous children exist (mule 0/2, gc-s2 19/192); (iv)
K22 zero-fresh-evidence reversals reappeared (gc-s2 21, tth 6, ow 2)
alongside the record-route hoist/dissolve churn. These are coupled:
the dissolution shape is now the monitor stack's dominant destructive
outcome (Section 4.1 table). Whether the over-firing is a FILL-17
basis defect, a FILL-2 reversible-class bypass of the budgets, a W8
vacuousness-flag mismatch, or real mechanism behavior is NOT
determinable from the wave artifacts without per-event forensics
(wave-1 D-5 style); attribution is explicitly left open.

### 4.6 Cost [attribution: implementation (monitor census growth +
### base scan) x structure supply; no theory claim at stake (IC-5)
### but K19's Tier-1 forms fail 8/8 and the matrix rows stay unfilled]

REM-5/MOD-5 are real (threetier 3x faster at 3x the span; decision-
identity preserved per gate-r5), but: open-monitor census slopes are
positive on six runs (ow +115.8 [34, 164] per window -- FILL-16
retirement is again not converging the population); candidates/commit
slopes 0.37-7.2; the tth B-FLAT twin truncated on its own (base-scan
cost, wave-1 D-4's config-independent component, still unprofiled on
threetier-hard); five truncations; 100k row missed by 5,359 ticks.

--------------------------------------------------------------------------
## 5. Remediation options (mission rule 6: MOTIVATION / WHY / HOW)
--------------------------------------------------------------------------

All five charter-D2 route classes are represented; no cluster is
no-path. Parallel groups: {W2R-1, W2R-2, W2R-3} (the decisive
full-merge round -- one re-gated build), {W2R-4} (gyms/instruments),
{W2R-5} (cost/power), {W2R-6} (verdict-layer forensics), {W2R-7}
(context trigger).

W2R-1 [route (a): ledger-filling amendment] Realize SM-2's band seed
at pair-monitor nomination (amend INT-FILL-7's seed-0 shortcut).
  MOTIVATION: 4.1 -- 1654 DIVERGENT certificates at n_a+n_b <= 12 on
    the Qa instrument; terminal, document-lawful, merge-blocking; the
    rationale INT-FILL-7 recorded ("costs clock, not validity") is
    now contradicted by direct measurement in two consecutive rounds.
  WHY IT SHOULD WORK: SM-2's 0.798 x floor/scale seed exists exactly
    to price early fluctuation before a variance estimate stabilizes;
    FILL-15's mixing rule is already implemented and self-tested for
    identity monitors; with a seeded band a 3-12-event crossing is
    impossible by construction while the frozen 27-event clock is
    unchanged (the seed decays out on the ordinary schedule; F-8
    intact -- no clock re-derivation).
  HOW IT WORKS: pass per-channel seeds (channel_seeds is already
    wired) at learner._nominate_pair and the context call sites,
    deriving floor/scale from the channel's sigma_f as SM-2 states;
    ledger-amend INT-FILL-7 with the two measurements; confirm on the
    rem124 mule/GC 2k grid, then re-gate.

W2R-2 [route (b): author-decision readings, surfaced not chosen]
Put the four outcome-relevant readings to the author as one batch.
  MOTIVATION: 4.1/4.2 -- four queued readings each independently
    gates the full-merge/formation outcome: (1) AMD 3.1 familiarity
    floor on SM-8 nomination (2690 one-sided certificates, some with
    an EMPTY stream, would be ineligible); (2) SM-22 cap-permits vs
    shape-requires (FILL-33); (3) FILL-34 scope (i) feature-channel
    conditioning (GC f:light blocks every respawn merge); (4) NEW:
    the FILL-1 dedup grain at the monitor (internal starvation on
    rotation worlds while world supply is G7-adequate).
  WHY IT SHOULD WORK: charter D2(b) makes ambiguous-text readings an
    author surface, and each has a measured quantity attached so the
    author decides on evidence; (1) alone removes the one-sided
    certificate class entirely.
  HOW IT WORKS: registry author-queue entries carry the numbers from
    this evaluation; any adopted reading is implemented as a ledgered
    filling amendment, clocks untouched, re-gated with W2R-1.

W2R-3 [route (a)/(c): in-rules filling amendment] FILL-14 cold-start
length derived from the declared error budget.
  MOTIVATION: 4.1 -- the five-event Welford floor still admits the
    measured 14x variance underestimates at the first bets
    (FILL-14's own recorded risk, now realized at scale).
  WHY IT SHOULD WORK: FILL-14's own chi-square arithmetic generalizes:
    choose the smallest count making the fake-crossing-scale
    underestimate an alpha_e-consistent event (not a fixed 5) -- a
    derived constant, no tuning, consistent with the no-tuned-
    thresholds rule; if the derivation is read as a new choice, it is
    a tracked MOD for adopt/reject (route (c)).
  HOW IT WORKS: BettingWealth.bet withholds until the derived count;
    ledger-amend FILL-14 with the derivation; measure the clock cost
    on the 2k grid (expected: a few events per channel).

W2R-4 [route (d): gym + instrument work] Duplicate-certification
world and the owed dedicated-wave instruments (W4-W7).
  MOTIVATION: 4.1(e)/Section 3 -- no current world provably supplies
    27 deduplicated events per exercised channel per stream inside a
    3-hour wall at the monitor's grain; K13 is NOT-EXERCISED for the
    second wave (UNTESTED blocks VALID per W-4); K26(iii) wall
    variants and W5 situation instances and W7 degraded-channel
    lists remain unbuilt.
  WHY IT SHOULD WORK: charter Section 7 already specifies each item;
    a small-roster world with scheduled re-encounters makes the
    full-merge clock arithmetic FEASIBLE BY CONSTRUCTION, so a zero
    there is a mechanism result, not a supply result -- exactly what
    the 6.2 endgame needs (ground-truth honesty preserved: the world
    is honest duplicate pressure, not a rigged oracle).
  HOW IT WORKS: derive per-channel event supply from the generative
    spec at design time and register it in the manifest (G7
    pre-audit); build W5/W6 variants on GC (charter W5/W6 text); emit
    the W7 degraded-channel list (already computed, discarded).

W2R-5 [route (e): power/cost] Monitor-census forensics, wall-model
refit, and the 100k/resampling matrix rows.
  MOTIVATION: 4.6 -- K19(iv) slopes positive on six runs; five
    truncations; 100k missed by 5.4 percent; OW resampling horizon
    unfilled; mule 50k (the reopen-route horizon) infeasible.
  WHY IT SHOULD WORK: the census growth is measured and attributable
    from retained per-window telemetry (which pair classes stay
    open); FILL-16 retirement is the in-rules owner; the wave-2
    timing series is exactly the at-scale fit basis REM-8(b)
    prescribed and now exists to 94.6k.
  HOW IT WORKS: artifact forensics first; any fix ledgered; re-fit
    the wall model on wave-2 series; re-register threetier 100k with
    a cap budget derived from the 94.6k measurement (a ~6 percent
    margin decision, not a model extrapolation), and OW/mule horizons
    after the census fix lands.

W2R-6 [implementation/instrument forensics] Verdict-layer and
dissolution over-fire forensics (K16/K17/K18(i)/K22 cluster).
  MOTIVATION: 4.5 -- first-exercise failures with attribution
    genuinely unknown; false dissolutions 60-619 per run; modal
    attrition closures; reappeared zero-fresh-evidence reversals.
  WHY IT SHOULD WORK: every fire is journaled with evidence stamps
    (REM6-FILL-2) and the W8 oracle classifies every pair, so a
    per-event join attributes each false dissolution to FILL-17
    basis / FILL-2 class bypass / oracle mismatch / mechanism -- the
    same forensics pattern that resolved wave-1 D-5 into the K11 fix
    that now passes 8/8.
  HOW IT WORKS: artifact-only probe over dissolution fires vs
    vacuousness flags and member-death timing on gc-s2 + ow-s1 +
    mule-s1; disposition each class; fix or ledger; re-probe on the
    2k grid before wave 3.

W2R-7 [route (a)/(c): filling or tracked MOD] Context-tier
re-election floor against mid-spell births.
  MOTIVATION: 4.3 -- 80.8-91.7 percent mid-spell residue, unchanged;
    the acquisition trigger out-runs consolidation by 3 orders.
  WHY IT SHOULD WORK: the probe isolates the trigger (births fire
    while the generative situation is unchanged -- the incumbent
    loses to a cold fresh context); the theory already owns the
    devices: INT-FILL-1's evidence floor and FILL-24's reserved-rung
    reference, neither currently applied at the context-acquisition
    boundary. Applying the same floor at the context tier is the
    smallest symmetric reading; if the author reads spec 4.1
    otherwise, it becomes a tracked MOD.
  HOW IT WORKS: probe the incumbent's score at birth ticks
    (artifact-only, one afternoon); implement the floor at the
    context-acquisition call site; re-run the GC 2k probe against
    the mid-spell residue number and the K9/K2(i) positive controls
    (which must SURVIVE -- over-suppression detector).

--------------------------------------------------------------------------
## 6. Campaign status: distance to VALID / DISPROVEN trajectory
--------------------------------------------------------------------------

Against charter 6.1 (VALID requires ALL of V1-V7):
- V1 (gate): CLOSED (gate-r5 PASS; prep items R-1/R-2/R-3 closed). No
  new unledgered omission surfaced this wave.
- V2 (every Tier-1 KPI passes the full matrix): 20 of 22 targeted
  Tier-1 KPIs FAIL at the wave grain. FIRST GENUINE PROGRESS EXISTS:
  K11 passes 8/8 (was FAIL); K15 passes all powered runs. UNTESTED
  ACCUMULATION (W-4): K13 NOT-EXERCISED in both waves (W6 unbuilt)
  -- now the highest-priority instrument debt; K26(iii) wall
  variants never run; K24's C5(b) counterfactual arm NE both waves
  (dump-replay tooling); K8(ii)/(iii) NE (W7 list); K15/K17
  UNDERPOWERED on base threetier both waves. Matrix rows: threetier
  >= 2 x >= 50k FILLED (new); >= 100k row UNFILLED (94,641); OW
  resampling long horizon UNFILLED; 4-seed rows owed.
- V3 (headlines, sign-consistent): failing in the wrong direction.
  K7: 14/14 cumulative loss to the appearance baseline, with a mule
  REGRESSION (projection below flat). K25: exercised at last;
  fails 4/4 twinned runs; the single (i) PASS is provenance-refuted.
- V4 (K28): zero runs STABLE or ACCURATE (GC/OW have no stationary
  window at all).
- V5 (pairings): fails -- parents-form vs K10 in six runs; purity vs
  K7; cost vs completion.
- V6: five truncations (all clean-capped); K23(iv) UNOBSERVED; all
  starvation exceptions now carry G7 audits (REM8-FILL-3 live --
  wave-1 CV-2 class closed).
- V7: SATISFIED for this wave (recompute log retained; every
  spot-recomputed number matched; residues reported: 6182+5723 GC
  deferrals, 181+175 starved tt deferrals, UNTESTED list above,
  UNKNOWN-class pair residues in K17 notes).

DISPROVEN trajectory (charter 6.2): NO mechanism is disproven by this
wave, and one mechanism claim is now formally a DISPROVEN-CANDIDATE:
- CERTIFIED FULL MERGE (SMD 2.8/3.1): D1 SATISFIED (Section 4.1); D2
  OPEN with a concrete, short, and now fully-enumerated route list --
  W2R-1 (band seed), W2R-3 (cold-start), W2R-2 readings 1-4, W2R-4
  duplicate world, W2R-5-gated reopen horizon. The next remediation
  round is DECISIVE: if the organic census is still zero on a
  supply-proven world after W2R-1/2/3, the critic must declare
  DISPROVEN-AS-WRITTEN against SMD 2.8/3.1 per 6.2 (narrative
  example for the final report: mule pair (5,9), f:hy certified
  DIVERGENT at n_a=0/n_b=7 at tick 16 -- a duplicate condemned as
  distinct before its second stream produced a single event).
- INHERITANCE (AMD 33/441): NOT a candidate -- the carrier is live
  and beats B-APP on three runs; its headline test is confounded by
  the structure defects above and cannot be honestly scored until
  they move.
- No other Tier-1 failure has a clean D1 (the K16/K17/K22 cluster
  lacks attribution pending W2R-6; context-tier churn has an untried
  filling-level owner, W2R-7).

IS ANOTHER WAVE WARRANTED? YES -- but as a REMEDIATION ROUND FIRST,
not a broader matrix: (1) the decisive full-merge round
(W2R-1/2/3 + re-gate + the rem124-grid confirmation); (2) W2R-6 and
W2R-7 forensics/fixes; (3) W2R-4 instruments so K13 stops
accumulating and the 6.2 endgame world exists; then register wave 3.
Moving to the final report now would violate mission rule 7 (neither
6.1 nor 6.2 is reached) and would waste the one round that can settle
the campaign's sharpest question either way. The stopping condition
is genuinely close for the consolidation face: one route round.

--------------------------------------------------------------------------
## Evidence index
--------------------------------------------------------------------------

- Re-derivation: audits/wave2-evaluation-recompute.py, .txt (all
  values matched the committed reports; PYTHONHASHSEED=0).
- Scored reports: runs/wave2-*/kpi-report.md (tt-s1, mule-s2, gc-s1,
  gc-s1-bflat scored by this evaluator; kpi-driver.log in each dir).
- Shape census: direct event-scan (this evaluation, Section 4.1
  table) -- agrees with the recompute joins on every run.
- Truncation records: runs/wave2-*/TRUNCATION-NOTE.md (5 files, all
  in-harness MOD-6).
- Context probe: tmp/wave2-rem7-probe-gc-s1-out.txt (this evaluator's
  run of the registered W2-3 probe; script tmp/wave2-rem7-probe-gc-s1.py).
- Run-owner telemetry consulted as pointers only (charter 2.4):
  runs/*/wave-probes.txt, wave2-tt-s2-probe-out.txt,
  wave2-ow-probe-output.txt, analysis*.txt.
- Registration: waves/wave2-manifest.json + wave2-registration.md;
  ledger frozen sha256 2c0ad790...e12f54c6; clocks identical to
  wave 1 (verified in manifest note; none re-derived post hoc).
