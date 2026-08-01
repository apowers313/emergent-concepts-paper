# Round-2 Adversarial Audit: Do the Metrics Show Success or Failure?

2026-08-01, metrics auditor, round 2. Lens: mission-brief failure modes
(collapse, explosion, prediction failure, structural unusability) judged on
the CORRECTED analysis (coverage-aware R2-A1, fragmentation split from
collapse R2-A2, OD-1 dual-denominator explosion R2-A3), plus the two planted
stresses and the baseline comparisons. Every load-bearing number below was
re-derived from truth.jsonl / events.jsonl / metrics.jsonl / timing.jsonl by
an independent single-pass probe (tmp_r2_audit_metrics_probe.py, output
runs/r2-audit-metrics-probe.json); report.md values were cross-checked
against the re-derivation, not trusted. Where a report number and my
re-derivation differ trivially (nonempty-window vs all-window quarter means,
e.g. 307.4 vs 308.4) I state mine and note the report's.

## 0. Evidence basis and run validity

| run | dir | gym/seed | observed/configured | why short |
|---|---|---|---|---|
| ow-s1 | objectworld-s1-t20000-20260731-203717 | OW/1 | 19564/20000 (97.8%) | external 60-min SIGTERM (R2-OW1-1); clean ontology dump |
| ow-s2 | ow-20k-s2-r2 | OW/2 | 19751/20000 (98.8%) | external 60-min SIGTERM (R2-OW2-1) |
| ow-s3 | ow-20k-s3-r2 | OW/3 | 20000/20000 COMPLETE | - |
| ow-s4 | ow-50k-s4-r2 | OW/4 | 19728/50000 (39.5%) | external 60-min SIGTERM; full 50k was on pace for ~5h (R2-OW50K-1) |
| gc-s2 | gridcreatures-s2-t20000-20260731-203723 | GC/2 | 20000/20000 COMPLETE | - |
| gc-s3 | gridcreatures-s3-t20000-20260731-203715 | GC/3 | 20000/20000 COMPLETE | - |
| gc-s4 | gridcreatures-s4-t50000-20260731-203712 | GC/4 | 50000/50000 COMPLETE | - |

Round-1's headline validity defects are cured: labels in the round-2 matrix
match the dirs' config.json (verified); truncated runs are self-describing
(RUN INCOMPLETE banners, coverage suffix on every verdict line, ontology
dumped on signal); no zero-padded windows (last event tick re-derived per
run and equals the report's observed tick in all 7). The three truncated OW
runs were killed by an external wall-clock cap, NOT by the learner crashing
-- this matters: round 1's OW truncation was the failure; round 2's is
infrastructure. s1/s2 at 97.8/98.8% coverage support trend conclusions;
their gated clauses (EXPLOSION rate, PREDICTION final quarter) are properly
INSUFFICIENT DATA and I judge those questions on ow-s3, the complete run,
with s1/s2 as consistency checks. ow-s4 is 20k-scale evidence only; the 50k
question for OW remains unanswered (now for cost reasons, see 2.5).

One matrix nit: the tasking calls the mimic stress "tick-12000 spinner" for
OW; the spinner gate is ceil(0.6*ticks) = 12000 only for 20k runs; for the
50k config it is 30000 and was never reached in ow-s4's observed prefix, so
ow-s4 contributes nothing to the spinner question (12 true kinds observed,
not 13).

## 1. OBJECTWORLD

### 1.1 Explosion: FAIL (architecture-attributable, post-bugfix)

Re-derived per run (probe):

| run | novelty_won | merges | final concepts | distinct indiv attended | ratio C/I | novelty per 1k: first-qtr -> last-qtr mean |
|---|---|---|---|---|---|---|
| ow-s1 | 4722 | 2740 | 1990 | 1406 | 1.415 | 173.6 -> 277.4 |
| ow-s2 | 4335 | 2371 | 1974 | 1404 | 1.406 | 201.2 -> 227.0 |
| ow-s3 | 4177 | 2522 | 1669 | 1466 | 1.138 | 125.6 -> 307.4 |
| ow-s4 | 4438 | 2471 | 1974 | 1365 | 1.446 | 153.0 -> 234.0 |

- Count clause (OD-1 primary denominator): final concepts EXCEED distinct
  individuals attended in every seed (ratio 1.14-1.45). Even the
  no-kind-tier excuse (A-6: per-individual concepts might be "correct")
  cannot warrant more concepts than individuals. Vs true kinds: 128-165x.
- Rate clause: creation rate RISES in every seed; on the complete run
  (ow-s3) 125.6 -> 307.4 per 1k-tick window. Growth of n_concepts is
  linear, ~85-100 net/1k ticks (s3 trajectory 103 ... 1669), so this is
  churn-driven steady-state growth, not a transient.
- Attribution: the round-1 explosion mechanism (BUG-1 dead merge backstop
  + p_new feedback 0.56->0.99) is FIXED and visibly so: merges now absorb
  ~55-58% of births (2371-2740 per run vs 2-4 in round 1), p_new
  oscillates 0.09-0.55 instead of saturating, and at the same tick depth
  (~3.6k) round 2 holds ~310-370 concepts where round 1 held 1343 -- a
  ~4x reduction. What remains is A-1 re-acquisition churn: novelty wins
  per attended individual 2.96-3.38 (max 24-32 for single individuals),
  concentrated in appearance-drifting kinds (pebble 745-982, drifter
  589-698, grazer 534-787, darter 500-792, bush, glower). 96.3-96.8% of
  matched concepts only ever contain one kind -- extreme purity of tiny
  fragments. This is the architecture failing to re-match drifted
  individuals, surviving two spec-faithful bug fixes.

### 1.2 Collapse: OK. Fragmentation: FAIL

Top concept share 0.015-0.031 -- no collapse. Purity 0.970-0.981 against
inverse purity 0.049-0.063 with 1332-1398 concepts for 12-13 kinds: the
corrected FRAGMENTATION verdict fires in all four runs and is the correct
name for what round 1 mislabeled collapse.

### 1.3 Matching quality vs baselines: FAIL, flat trend

Cumulative ARI 0.024-0.037 vs appearance k-means 0.049-0.056 and
nearest-centroid 0.104-0.170. Both learner and k-means are poor (OW kinds
drift in appearance, so even the baseline is weak), but the learner still
loses to it in all four seeds. Window ARI is FLAT at ~0.15-0.30 for 20k
ticks (s3: 0.213 first window, 0.258 last, no trend) -- the ontology never
consolidates toward kind structure; it runs in place while concept count
triples.

### 1.4 Prediction: mission-mode OK, but the ontology adds little

- Headline: cumulative success 0.967-0.972; final-quarter (s3, complete)
  0.969 vs first-quarter 0.968. Predictions are NOT "rarely successful",
  so the mission's prediction-failure mode does not fire.
- Rung split (re-derived join cross-checked on s3: bold n 43677 =
  37902 L1 + 5775 L2): L6 persistence fallback carries 88.3% of scored
  channels at 0.997. Bold (L1+L2) share 11.7% at 0.769 (L1 0.739,
  L2 0.970). Round 1: bold share ~5.3% at 0.649. Bold predictions got
  both more frequent (+6.4 pts share) and more accurate (+0.12) after
  the fixes -- real improvement, still 1-in-4 wrong.
- Per moving channel, final quarter of s3: learner BEATS persistence on
  pos_x (0.978 vs 0.933) and pos_y (0.986 vs 0.931) -- consistent across
  s1/s2 too (0.984-0.992 vs 0.944-0.953): learned motion transforms
  genuinely extrapolate position better than identity. Learner LOSES on
  6/10 moving channels: heading_cos/sin (0.617/0.498 vs 0.642/0.637),
  lum (0.846 vs 0.977), orient_cos/sin (0.893/0.930 vs 0.982/0.983),
  speed (0.970 vs 0.984). PREDICTION FAILURE: FAIL under the strict
  per-channel clause; net: the ontology's predictive contribution is
  positive on position, negative on orientation-like channels where bold
  transforms overreach.

### 1.5 Context tier: NEW FINDING -- context churn/explosion in OW

Re-derived: 139-144 contexts acquired for 6 true situation types
(hatchery, meadow, night-glade, pond, rock-garden, storm-field);
acquisitions continue steadily to the last windows (~7/1k ticks, last
acquisition at tick 19923 in s3); 99-120 distinct contexts actually
matched; matched-context top share 0.055-0.108; context inverse purity
0.142-0.180; ARI 0.090-0.148. The context tier in OW mirrors the concept
tier's fragmentation churn: high purity (0.778-0.884), no consolidation,
count growing linearly, 20x+ the true situation count. This is the
OPPOSITE failure of GC's context lock (see 2.4) and is new round-2
evidence: A-2 as registered ("second context unbirthable") describes only
the GC regime; the context tier ALSO lacks any merge/consolidation
backstop, so where zero-overlap births are reachable (OW's
roster-changing situations) it explodes instead of locking. The F1
mechanism work must handle both regimes; a lock-only fix would leave OW's
context churn in place. Note context_monitor fired 15-26 times per OW run
-- the monitor channel exists but does not consolidate.

### 1.6 Structural usability: FAIL

Mean candidates scored grows with the concept population, 66 -> 1961
(s1), 70 -> 1634 (s3, complete); throughput decays 34-40 t/s -> 2.8-3.0
t/s over 20k ticks (timing.jsonl, all four seeds). The BUG-2 fix made
the per-token scan O(N); N itself grows linearly (1.1), so matching cost
grows linearly and wall time quadratically: 20k OW ticks costs ~57 min,
and 50k is infeasible inside any reasonable budget (this, not a crash,
is why ow-s4 is 39% covered). Mission mode "matching cost explodes" fires
as a direct corollary of the explosion. GC shows the machinery itself is
cheap when N is bounded (2.6); the cost failure is fully downstream of
A-1/A-6.

### 1.7 Planted stress 1 (spinner late-novelty gate): PASS

Gate = tick 12000 on 20k configs. First spinner truth tick / first
spinner novelty_won: s1 12030/12030, s2 12540/12540, s3 12025/12025 --
acquisition ON the first tick a spinner is ever visible, in all three
seeds, 10k+ ticks after the novelty prior decayed. All spinner commits
land in spinner-majority concepts (933/933, 1392/1392, 1237/1237). The
concept-tier novelty channel demonstrably stays alive late (the OW analog
of round 1's burrower result). Qualifier: spinners fragment like
everything else (12-15 spinner-majority concepts per run).

### 1.8 Planted stress 2 (mimic behavior-only bifurcation): NOT EXERCISED

The intended confusion DOES now occur: 14-20 concepts per run are matched
by BOTH mimic and grazer tokens, holding 17-26% of all mimic+grazer
commits (round 1: zero shared concepts -- the stress never even reached
the machinery). But across all four runs there are ZERO mimic
bifurcations (bifurcation kinds re-derived via the (tick, chain_id)
commit join: pebble 12, drifter 11, darter 5, grazer 5, boulder 2,
chaser 2, bush 1, hatchling 1). Monitors fired only 7-14 times per run
against ~127-132k commits. The mimic/grazer separation that exists
(mimic-majority concepts like c2382/c1089) comes from appearance-drift
fragmentation, not from prediction monitors detecting behavior. So the
behavior-only bifurcation machinery remains UNVALIDATED at 20k scale --
A-4 monitor evidence starvation stands, now with the confusion present
and the monitors still silent. This is a stress FAILURE in the sense
that the designed mechanism did not do the work; it is not a new defect
beyond A-4.

### OW sub-verdict

FAILURE. On the complete 20k run (s3), with the corrected analysis, the
mission's explosion mode fires on both clauses (count: 1669 concepts >
1466 individuals attended, 128x true kinds; rate: 126 -> 307/1k and
rising), and structural unusability follows directly (candidates 70 ->
1634, 2.8 t/s at the end). Fragmentation FAIL, baseline not beaten
(ARI 0.027 < 0.050), context tier explodes (139 contexts / 6 situations).
Predictions are numerically fine (0.97) but 88% persistence-rung;
learned transforms help only on position. The two bright spots: spinner
late-novelty PASS in all seeds, and the bug fixes demonstrably moved
every dial (see section 4) -- the residual failure is the architecture's
(A-1/A-3/A-6, plus the new context-churn face of A-2), not the round-1
bugs'.

## 2. GRIDCREATURES

### 2.1 Concept spine: healthy. Collapse OK, explosion OK

Final concepts 20-23 (s3 FRAGMENTATION verdict is even OK: inverse
purity 0.526); novelty totals 30/30/44 over 20k/20k/50k ticks; creation
rate falls (first-qtr -> last-qtr mean: 3.2 -> 1.0, 3.4 -> 1.8, 1.8 ->
0.6); ratio to individuals 0.002-0.004; top share 0.208-0.408. All
verdict lines re-derived clean. The 50k run adds nothing pathological:
44 births, 27 merges, concept count flat at ~17-21 for 40k ticks.

### 2.2 Matching quality vs baselines: FAIL in all seeds, but seed-split

Cumulative ARI 0.228 (s2) / 0.382 (s3) / 0.165 (s4) vs appearance
k-means 0.558 / 0.588 / 0.581 and nearest-centroid 0.726-0.734. Still a
2-3.5x loss to a trivial appearance clustering everywhere. Seed-matched
round-1 comparison (same seed, same config):

- GC s3 20k: round 1 ARI 0.213 (27 concepts) -> round 2 0.382 (20
  concepts, 11 merges vs 2-4). The merge backstop consolidates some
  fragments and it shows.
- GC s4 50k: round 1 0.175 (31 concepts) -> round 2 0.165 (21 concepts,
  27 merges). Fewer concepts, same bad ARI; window ARI still decays from
  the early peak (0.48-0.69 in w0-2) to ~0.2-0.3 mid-run and never
  recovers (final window 0.378).

So BUG-1's fix helps but does not cure A-3: interchangeable individuals
(fuzzit, warden) still hold parallel concepts the merge test does not
collapse, and long runs still do not improve the clustering.

### 2.3 Prediction: above persistence where it matters; degraded vs round 1

- Bold share is the opposite of OW: L1 carries 90-95% of scored channels
  (s2 54152/58322, s3 90431/95038, s4 137109/152002) at success
  0.923-0.937; L6 4-10% at 0.994-0.998. GC's learner predicts boldly
  almost always.
- The genuinely moving channel, speed (persistence 0.565-0.571 final
  quarter): learner 0.778 (s2) / 0.659 (s3) / 0.765 (s4) -- above
  persistence in every run, margin +0.09 to +0.21. Round 1 margins were
  larger (0.897/0.818/0.801, i.e. +0.23 to +0.33): the seed-matched
  degradation (s3 0.818 -> 0.659, s4 0.801 -> 0.765) is a real round-2
  regression, consistent with R2-V1's finding that LC-15 presence decay
  shifted the mix toward more L1 speed attempts at lower per-attempt
  success. Spec-faithful behavior, but the predictive margin PAID for
  the decay fix.
- Final-quarter success declines mildly within-run: 0.936 -> 0.934 (s2),
  0.951 -> 0.919 (s3), 0.953 -> 0.912 (s4). Not a mission-mode failure
  (nowhere near "rarely successful"), worth watching.
- The PREDICTION FAILURE: FAIL lines on s3 ("tint") and s4 ("light") are
  margins of 0.001 and 0.009 against baselines of 0.985/1.000 --
  technically below, materially a wash. I do not treat these as failure
  evidence.
- METRIC CAVEAT (verified in src/analysis.py): the BASELINE NOT BEATEN
  prediction clause (IC-32, lines ~932-941) compares learner success
  summed over its RESOLVED moving channels against persistence success
  summed over ALL truth transitions on those channels. The populations
  differ: the learner's resolved mix is ~70% speed (the hardest
  channel), the baseline's is uniform across channels. That is why s4
  can show learner 0.833 <= baseline 0.851 while beating or tying
  persistence on every individual moving channel. The per-channel rows
  (persistence_baseline(), lines 328-387, same IC-2 confirm rule) are
  the fair comparison; the aggregate clause overstates the loss. The
  ARI half of BASELINE NOT BEATEN is unaffected and stands.

### 2.4 Context tier: locked, unchanged (A-2, GC regime)

2 contexts acquired, both at ticks 1-2, none ever after; exactly 1 ever
matched (top share 1.000); headline rate 0.696-0.698 = the majority-label
(day-meadow+day-rockfield vs 4 true labels: day/night x meadow/rockfield)
share; ARI 0.000; transition-tick rate 0.136-0.165 (wrong 6 times in 7
exactly when the situation changes). Identical to round 1 -- expected,
since F1-A is designed but explicitly gated on this re-baseline and NOT
in these runs. These runs now provide that clean post-bugfix baseline:
the lock is not an artifact of BUG-1/2/3.

### 2.5 Monitors: still near-inert

0 / 1 / 4 fires per run (s2/s3/s4) against 100k-250k commits; 0/1/4
bifurcations (warden 3, fuzzit 1 kinds on s4). Tracking continuity
0.42-0.44 keeps chains ~5 bindings long; A-4 starvation stands at both
20k and 50k scale.

### 2.6 Usability: OK

Throughput flat 44-86 t/s across all windows including the full 50k run;
mean candidates 16 -> 27-29 over 20k (tracks concept count, no cost
trend). Contexts re-match (vacuously -- one context). Usable structure.

### GC sub-verdict

MIXED, improved at the margin. The concept spine passes every mission
mode (no collapse, no explosion, prediction well above "rarely
successful" and above persistence on the moving channel, stable cheap
matching), the 50k run holds steady, and the merge fix measurably
improved s3's kind recovery. But the ontology still loses 2-3.5x to an
appearance k-means in every seed, the speed prediction margin REGRESSED
relative to round 1 as the price of the presence-decay fix, the context
tier is exactly as locked as round 1 (now cleanly attributable to
architecture, not bugs), and the monitor tier still never does its job.

## 3. SEED STABILITY

OW: four seeds, one behavior. Novelty totals within 12% of each other
(4177-4722), merge fractions 55-58%, C/I ratios 1.14-1.45, creation rate
rising in all, context counts 139-144, spinner PASS in all three eligible
seeds, zero mimic bifurcations in all four. GC: three seeds agree on
spine health, context lock, monitor inertness; ARI varies 0.165-0.382
(seed s3 notably better) -- kind recovery is the one seed-sensitive
number, so single-seed ARI claims should not be leaned on. No conclusion
in this audit rests on a single seed.

## 4. WHAT THE BUG FIXES CHANGED (round 1 -> round 2, quantified)

| quantity | round 1 (F0 registry / audit-metrics) | round 2 | delta |
|---|---|---|---|
| OW run length | died 3069-3794 of 20k-50k (O(N^2) BUG-2) | 19564-20000 of 20k | feasibility restored at 20k |
| OW throughput | 20.6 -> 0.94 t/s by w3 | 34-40 -> 2.8-3.0 t/s over 20 windows | O(N) scan; cost now tracks N, not N^2 |
| OW concepts at tick ~3.6k | 1343 | ~310-370 | ~4x less churn (BUG-1 merge backstop live) |
| OW merges | 2-4 per run | 2371-2740 per run (55-58% of births) | backstop active |
| OW p_new | 0.56 -> 0.99 runaway | 0.09-0.55 oscillating | feedback loop broken |
| OW novelty per individual | ~4.8 in 3.6k ticks | 2.96-3.38 in ~20k ticks | churn per exposure-time down ~7x, still >1 |
| OW bold rung | share ~5.3%, success 0.649 | share 11.7%, success 0.769 | both improved |
| OW explosion verdict | false OK (padding BUG-4) | FAIL on complete run, honest gating on truncated | detector fixed, failure real |
| GC s3 ARI / concepts | 0.213 / 27 | 0.382 / 20 | merge fix consolidates |
| GC s4 ARI / concepts | 0.175 / 31 | 0.165 / 21 | fewer concepts, ARI unchanged |
| GC speed margin over persistence | +0.23 to +0.33 | +0.09 to +0.21 | REGRESSION (LC-15 decay mix shift, R2-V1) |
| GC contexts / monitor fires | 1-2 ctx, 1-2 fires | 1-2 ctx (1 used), 0-4 fires | unchanged (fixes didn't touch, as expected) |
| mimic confusion reached | 0 shared concepts (never reached) | 14-20 shared concepts, 17-26% shared tokens, 0 mimic bifurcations | stress now reaches the machinery; machinery silent |

Bugs BUG-1..BUG-5 are all verified effective in the run artifacts. None
of the remaining failures can be laid on them.

## 5. IMPLEMENTATION vs ARCHITECTURE ATTRIBUTION (round 2)

Implementation/reporting issues found this round (small):
- I-R2-a. IC-32 aggregate prediction clause compares mismatched
  populations (learner resolved-channel mix vs all-truth-transition mix;
  see 2.3). The per-channel comparison should be the cited one; the
  aggregate clause should be reweighted or dropped when the mixes
  diverge. Affects wording of BASELINE NOT BEATEN on GC only; no verdict
  in this audit relies on it.
- I-R2-b. Three OW runs truncated by a 60-min session cap; harmless for
  20k conclusions this round (97.8-98.8% coverage + one complete seed)
  but any future 50k OW attempt needs a detached launcher and, realistically,
  the explosion fixed first (2.8 t/s at tick 20k means ~5h+ for 50k).
- I-R2-c. ow-20k-s1-r2-full and r2-gc-20k-s1 exist as in-progress/stale
  partial dirs (7k and 5k ticks at audit time); exclude from evidence.

Architecture-attributable, on post-bugfix evidence:
- A-1 (re-acquisition churn under appearance drift): CONFIRMED as the
  driver of OW explosion. Residual after BUG-1: 2.96-3.38 novelty wins
  per individual, rate rising, concepts > individuals in all seeds.
- A-2 (context tier): now TWO-FACED. GC regime: lock confirmed on clean
  code (1 effective context, ARI 0.000, transition rate 0.14-0.17). OW
  regime (NEW): churn/explosion -- 139-144 contexts for 6 situations,
  steady ~7/1k creation, no consolidation path. Registry should record
  the OW face so F1 designs are evaluated against both.
- A-3 (fragmentation without consolidation): CONFIRMED both gyms. GC:
  ARI loses to k-means in all seeds even with merges active; OW: flat
  window ARI ~0.2 while purity ~0.98.
- A-4 (monitor starvation): CONFIRMED at full scale. 0-14 fires per run;
  mimic confusion now demonstrably present (17-26% shared tokens) and
  monitors never fire on it.
- A-5 (merge procyclicality): no longer visibly binding -- p_new stays
  off the ceiling and merges run at scale; downgrade to dormant/watch.
- A-6 (no kind tier): unchanged, and OW quantifies its cost: even
  perfect per-individual concepts would leave 1400+ concepts and O(N)
  matching; the observed C/I > 1 shows the system does not even reach
  that granularity cleanly.

## 6. VERDICTS

- OBJECTWORLD: FAILURE. Explosion (both OD-1 clauses, complete run,
  all seeds consistent) + structural unusability (linear candidate
  growth, throughput collapse) + fragmentation + baseline not beaten +
  context-tier explosion. Genuine positives: spinner late-novelty
  acquisition PASSES in all eligible seeds; position channels beat
  persistence; bold predictions improved. The failure is now cleanly
  architectural (A-1, A-3, A-6, A-2/OW-face), not implementational.
- GRIDCREATURES: MIXED. All four mission modes pass on the corrected
  analysis (s3 even passes fragmentation); 50k stability; speed beats
  persistence everywhere. But kind recovery still loses to appearance
  k-means 2-3.5x in every seed, the speed margin regressed as the cost
  of the spec-faithful decay fix, contexts are locked (1 used / 4 true),
  and monitors are inert.
- OVERALL: FAILURE-leaning MIXED for the architecture as implemented,
  and this round the attribution is clean: the round-1 bugs are fixed,
  verified in-artifact, and the mission bar -- stable ontology over tens
  of thousands of steps successfully used to predict -- is still met by
  neither gym. GC gives a stable, usable, weakly-predictive ontology
  that beats persistence but not k-means and has no situation structure;
  OW shows the same architecture in an individual-turnover +
  appearance-drift world diverges structurally. Per the iteration
  discipline these results BLOCK further plain-F0 reruns: nothing new
  will be learned by re-running F0 at these scales.

## 7. REQUIRED NEXT STEPS

1. Registry: mark F0 concept-tier explosion in OW as CONFIRMED
   post-bugfix (A-1 residual), add the OW context-churn face to A-2,
   downgrade A-5 to dormant, keep A-4 confirmed with the new
   mimic-confusion-present-monitors-silent evidence.
2. Proceed with F1-A implementation (its gate -- the post-bugfix
   re-baseline -- is now satisfied) and evaluate against BOTH context
   regimes: GC lock cure criteria as registered, plus OW context count
   not exploding (the f1-evaluation cure criteria already name this).
3. A-1/A-3 need a mechanism-level proposal round of their own (re-match
   vs re-acquire under drift; consolidation). The OW evidence pack for
   proposers: novelty-per-individual 3x, drift kinds dominate churn,
   merges absorb 57% but rate still rises, window ARI flat.
4. Monitor starvation (A-4): before designing, run the planned
   mule-style stress or lengthen chain lifetimes in a probe gym so the
   e-process actually accumulates; the mimic result shows the current
   gyms now CREATE the confusion but chains die before the boundary.
5. Analysis nit: fix or annotate the IC-32 aggregate clause (I-R2-a)
   so future audits don't have to re-litigate it.
6. Do not attempt OW 50k until A-1 is addressed; it is cost-infeasible
   and adds no information beyond the 20k explosion.
