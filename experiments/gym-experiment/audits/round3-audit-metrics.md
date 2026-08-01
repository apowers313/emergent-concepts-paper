# Round-3 Adversarial Audit: Do the Metrics Show Success or Failure?

2026-08-01, metrics auditor, round 3. Lens: mission-brief failure modes plus
the round-3 REQUIRED questions: (1) F1-A cure criteria, (2) BUG-6
localization effect in OW, (3) kind ARI vs k-means (A-3), (4) bold vs
persistence per channel, (5) seed stability, (6) whether the overall
mission criterion is now met. Every load-bearing number was re-derived from
the run artifacts (events.jsonl / metrics.jsonl / timing.jsonl / report.md)
by a single-pass probe (tmp_r3_audit_metrics_probe2.py, output
runs/r3-audit-metrics-probe2.json); report.md values were cross-checked,
not trusted. Round-2 comparison numbers are taken from registry.md and
audits/round2-audit-*.md as instructed.

ATTRIBUTION WARNING (applies throughout): round 3 landed FOUR bundled
changes -- BUG-6 per-context prior localization, BUG-7 gym-side
zero-feature-token filtering (~a quarter of OW churn removed AT THE SOURCE,
per OW-11's explicit warning), R3-L1/R3-M2 (first-ever activation of the
priming/count/relation matching terms plus the relation-value unit fix),
and the full F1-A context machinery. No round-3 delta can be attributed to
any single one of these from the shipped runs alone.

## 0. Evidence basis and run validity

| run | dir | observed/configured | notes |
|---|---|---|---|
| ow-s1 | r3-objectworld-s1-t20000 | 20000/20000 COMPLETE | clean dump, 37.4 min |
| ow-s2 | r3-ow-20k-s2 | 20000/20000 ticks ran | NEVER ANALYZED: no metrics.jsonl, no report.md; events/timing/ontology present; EXCLUDED from the matrix without a note -- evidence-hygiene defect, see 7 |
| ow-s3 | r3-ow-20k-s3 | 20000/20000 COMPLETE | 40.6 min |
| gc-s1 | r3-gridcreatures-s1 | 20000/20000 COMPLETE | |
| gc-s2 | gridcreatures-s2-t20000-20260801-074238 | 20000/20000 COMPLETE | |
| gc-s3 | r3-gc-20k-s3 | 20000/20000 COMPLETE | |
| gc-s4 | r3-gc-50k-s4 | 50000/50000 COMPLETE | first-ever complete 50k GC round-3 run |

All six matrix runs are complete with clean dumps -- the first round in
which every configured run finished (detached setsid launches cured the
round-2 wall-clock truncations; the OW 20k that cost ~57 min in round 2 now
costs 37-41 min under 6-7x machine contention). Matrix verdict lines match
the reports verbatim for all six runs (verified). Throughput caveat
(R3-RUN-OW3-1): up to seven sibling runs shared the machine, so absolute
t/s understates single-run speed; within-run DECAY and candidate growth
remain valid signals. ow-s2's event-level totals (novelty 849, contexts
362, concept-monitor fires 164, merges 206) sit inside the s1/s3 band, so
its omission does not change any conclusion; it should still be analyzed
or explicitly excluded.

## 1. REQUIRED (1): F1-A cure criteria (registry, F1-A entry) -- PASS/FAIL

Registered criteria: "GC 20k x 3 seeds -> 3-6 stable contexts, context ARI
> 0.5 non-decreasing, light-channel prediction >= persistence, detector
fires falling over time, no context explosion in OW."

### 1.1 GC 3-6 stable contexts: FAIL (1 of 3 seeds)

Nominal n_contexts trajectory (windowed), contexts acquired by quarter,
and effective contexts (distinct committed) in the last quarter:

| seed | n_contexts w0 -> w19 | acq by quarter | eff. last qtr | verdict |
|---|---|---|---|---|
| gc-s1 | 5 -> 20 | [6, 3, 1, 10] | 8 | FAIL: count quadruples; HALF of all births in Q4 |
| gc-s2 | 6 -> 24 | [6, 2, 1, 15] | 7 | FAIL: 15 of 24 births in Q4, accelerating |
| gc-s3 | 3 -> 5 | [3, 1, 1, 0] | 4 | PASS: 5 nominal / 3-5 effective, quiet Q4 |
| gc-s4 (50k, extra) | 6 -> 15, flat from w22 | [14, 1, 0, 0] | 5 | stability PASS, count 15 > 6 nominal (effective 3-5 per window) |

s1 and s2 show a LATE-RUN CONTEXT CHURN ONSET: context births accelerate
in the final quarter with detector flares (s1 w19: 55 fires; s2 w16: 40
fires) and reassign-storm verdict mixes (s1: 82 reassign / 4 retain / 1
bifurcate; s2: 113 / 2 / 1). s4 at 50k shows the OPPOSITE -- zero births
and near-zero fires for the final 27k ticks -- so the churn onset is not
inevitable, but it hit 2 of the 3 specified seeds inside the specified
horizon. Criterion FAIL.

### 1.2 Context ARI > 0.5 non-decreasing: FAIL (0 of 3 seeds)

Windowed context ARI (metrics.jsonl context_matching.ari; cumulative in
parentheses):

- gc-s1 (cum 0.179): 0.59-0.94 for w0-9, COLLAPSE w10-17 (0.085-0.392,
  one 0.604), w18-19 recover 0.78/0.53. Non-monotonic; cum << 0.5. FAIL.
- gc-s2 (cum 0.198): 0.60-0.88 w0-12, collapse to ~0.0 w13-18 (-0.035 to
  0.026), w19 0.825. FAIL.
- gc-s3 (cum 0.431): rises -0.03 -> 0.73 by w2, then holds 0.48-0.92 with
  final window 0.558. Windowed picture is genuinely non-decreasing and
  mostly above 0.5 (16 of 20 windows >= 0.496), but the cumulative
  headline stays below the bar. NEAR-PASS, formally FAIL.
- gc-s4 (cum 0.460, extra): after settling (w16+) holds 0.46-0.82, median
  ~0.57. Same shape as s3: windowed criterion roughly met, cumulative not.

Round-2 baseline for all of this: ONE effective context, ARI 0.000 flat,
in every GC run. The lock (A-2 GC face) is unambiguously BROKEN -- day and
night contexts exist, are re-matched at snapshot cadence, and carry
0.43-0.46 cumulative / ~0.5-0.9 windowed ARI on the two well-behaved runs.
The criterion as registered is still not met on any seed.

### 1.3 Light-channel prediction >= persistence (final qtr): FAIL (0 of 4)

| run | learner light | persistence light | margin |
|---|---|---|---|
| gc-s1 | 0.981 | 1.000 | -0.019 |
| gc-s2 | 0.981 | 1.000 | -0.019 |
| gc-s3 | 0.985 | 1.000 | -0.015 |
| gc-s4 | 0.984 | 1.000 | -0.016 |

Not improved vs round 2 (round-2 s4 margin was -0.009); the context cure
did NOT buy the light channel. Note the baseline sits at 1.000: under the
IC-2 tolerance, light is effectively static off-transition, so the entire
contest is the handful of phase-transition ticks; a persistence baseline
that scores 1.000 on a "moving" channel means the learner can only tie or
lose unless transition ticks are isolated. The criterion fails, and the
metric itself is nearly unwinnable as constructed (see 7, item 4).
Meanwhile tint, below baseline in round 2 (s3), is now ABOVE persistence
in all four GC runs (0.993-0.996 vs 0.985-0.988), and speed margins
recovered to round-1 levels: +0.21 to +0.34 (round 2: +0.09 to +0.21).

### 1.4 Detector fires falling over time: FAIL (1 of 3 seeds)

Context-detector fires by quarter: gc-s1 [10, 2, 4, 71] RISING (flare at
run end); gc-s2 [54, 4, 0, 58] U-shaped, rising at end; gc-s3 [5, 10, 9,
1] falling PASS; gc-s4 [27, 5, 3, 0] falling PASS (extra). The fires track
the 1.1 churn onset exactly. Criterion FAIL on the specified seed set.

### 1.5 No OW context explosion: DECISIVE FAIL -- WORSE than round 2

| quantity | round 2 (registry/audits) | round 3 s1 / s3 (s2 events) |
|---|---|---|
| contexts acquired / 6 situation types | 139-144 | 397 / 392 (362) |
| acquisition trend per quarter | steady ~7/1k | [117, 99, 92, 89] / [115, 92, 94, 91] per 5k -- flat, ~18-20/1k |
| effective contexts (ever matched) | 99-120 | 326 / 320 (300) |
| effective contexts, last quarter | - | 88 / 84 (98) |
| context detector fires | 15-26 per run | 1206 / 1445 (1323), flat-to-rising by quarter |
| context ARI (cum) | 0.090-0.148 | 0.043 / 0.055 |

Decomposition (context_rearbitration verdicts): s1 596 reassign / 346
retain / 264 BIFURCATE; s3 853 / 347 / 245. Since every bifurcation births
a context (IC-F1-1), roughly 245-264 of the ~392-397 births are the NEW
F1-A detector route; the residual ~130-150 zero-overlap argmax births
match round 2's 139-144. F1-A did not merely fail to cure the OW churn
face of A-2 -- it ADDED a second birth channel on top of it, tripling the
context population and HALVING the already-poor context ARI. The
registered fear ("a lock-only fix would leave OW's context churn in
place") understated it. The scheduled context-merge backstop (IC-F1-20(v),
deliberately excluded from this rerun) is now measurably load-bearing, not
optional.

### F1-A verdict

FAIL on the registered cure criteria: 1.1 FAIL (1/3), 1.2 FAIL (0/3, one
near-pass), 1.3 FAIL (0/4), 1.4 FAIL (1/3), 1.5 decisive FAIL. What is
nonetheless real and new: the GC context LOCK is broken (first mechanism
in three rounds to put any situation structure into the ontology --
windowed context ARI 0.5-0.9 where round 2 had 0.000), s3/s4 hold a small
stable context set for tens of thousands of ticks, and the argmax itself
re-routes day->night at snapshot cadence. The cure produced two NEW
instabilities in exchange: late-run GC context churn (2/3 seeds) and an
amplified OW context explosion via the bifurcation birth route.

## 2. REQUIRED (2): localization effect in OW (BUG-6, vs round-2 registry)

| quantity | round 2 (registry / round2 audits) | round 3 s1 / s3 | delta |
|---|---|---|---|
| final concepts | 1669-1990 | 778 / 803 | halved |
| concepts per distinct individual | 1.14-1.45 (EXCEEDS individuals) | 0.563 / 0.561 | below 1 for the first time |
| novelty wins total | 4177-4722 | 805 / 852 | ~5x fewer |
| novelty wins per individual | 2.96-3.38 | 0.58 / 0.60 | ~5x fewer |
| creation rate, first-qtr -> last-qtr per 1k | 126 -> 307 RISING | 55.0 -> 52.4 / 58.4 -> 39.8 | flat-to-falling; EXPLOSION verdict flips FAIL -> OK |
| merges (spawn+merge treadmill) | 2371-2740 (55-58% of births) | 188 / 216 | treadmill gone |
| p_new | saturated 0.45-0.56 | windowed 0.02-0.55, quarter means 0.17-0.28 | off the ceiling |
| mean candidates scored | 70 -> 1634-1961 | 43 -> 770 / 58 -> 795 | halved but STILL LINEAR GROWTH |
| throughput t/s | 34-40 -> 2.8-3.0 | 65 -> 5.4 / 39 -> 5.0 (6-7x contention) | wall 57 -> 37-41 min; decay pattern unchanged |
| concept-monitor fires / bifurcations | 14 / 14 | 160/159, 165/164 | monitors ENGAGE post-localization |
| rollup / split | 0 / 0 every run, every round | 2/2, 3/3 | first ever nonzero |

The A-1 churn treadmill is broken: individuals are no longer re-acquired
several times each, the creation rate no longer rises, and the reserved
novelty channel stops winning evidence-poor re-encounters. Two caveats:
(i) attribution is bundled -- OW-11 warns ~a quarter of the redundant-spawn
mass was removed at the gym (BUG-7), and the relation/priming terms
changed every argmax score (R3-L1/M2), so "localization plausibly flips
the majority of the residual churn" (round-2 prediction) is CONSISTENT
with, but not isolated by, these runs; the controlled evidence is the
2k-tick A/B in R3-F3. (ii) What localization did NOT fix: FRAGMENTATION
still FAILS (720/761 concepts for 13 kinds, inverse purity 0.109-0.115,
59.8-61.8x true kinds) and UNUSABILITY still FAILS -- mean candidates grow
linearly all run (no knee), so matching cost still scales with an
unbounded N. The residual is A-6-shaped (nothing above the concept tier
bounds N in an individual-resampling world), exactly as the round-2
mechanism audit predicted.

Also new: the round-2 "absorption monopolist" worry from the 2k validation
probe (R3-F3: one concept at 35.8% of commits, purity collapse) did NOT
materialize at 20k -- top concept share is 0.061/0.070 and purity holds
0.847-0.849. The engaged monitors (159-164 bifurcations) appear to be
doing that policing; COLLAPSE stays OK.

## 3. REQUIRED (3): kind ARI vs appearance k-means (A-3), all runs

| run | learner ARI | k-means ARI | result | round-2 same seed |
|---|---|---|---|---|
| gc-s1 20k | 0.620 | 0.592 | WIN (first ever) | - (r2 seeds 2-4: 0.165-0.382, all losses) |
| gc-s2 20k | 0.508 | 0.558 | loss by 0.050 | 0.228 vs 0.558 |
| gc-s3 20k | 0.297 | 0.588 | loss | 0.382 vs 0.588 |
| gc-s4 50k | 0.653 | 0.581 | WIN | 0.165 vs 0.581 |
| ow-s1 20k | 0.059 | 0.056 | nominal win, both ~0 | 0.024-0.037 vs 0.049-0.056 |
| ow-s3 20k | 0.040 | 0.054 | loss, both ~0 | same band |

GC kind recovery moved from "loses 2-3.5x in every seed and worsens with
length" (round 2) to 0.297-0.653 with wins in 2 of 4 runs -- and the 50k
run is now the BEST, not the worst (0.653 vs round-2's 0.165), killing the
round-2 "worsens with length" claim. This is the largest single-round
metric improvement in the campaign, but it is seed-fragile (s3 sits at
0.297, HALF its round-2 value on the same seed) and its attribution is
again bundled (context-conditioning + relation-term fix + localization).
WATCH ITEM: gc-s4's windowed kind ARI collapses in its last three windows
(0.885 at w46 -> 0.430 / 0.355 / 0.334 at w47-49) while n_concepts ticks
11 -> 13 and purity falls 0.963 -> 0.821 -- a late fragmentation onset
that the cumulative 0.653 masks. OW kind ARI remains noise (~0.04-0.06
against a ~0.05 baseline that is itself junk); A-3 in OW is untouched and
still owned by A-6.

## 4. REQUIRED (4): bold vs persistence, per channel (final quarter)

GC moving channels (all four runs):

| channel | s1 | s2 | s3 | s4 | verdict |
|---|---|---|---|---|---|
| speed | 0.780 vs 0.573 | 0.909 vs 0.571 | 0.873 vs 0.570 | 0.823 vs 0.565 | WIN all, +0.21..+0.34 (round-1-level margins restored) |
| tint | 0.995 vs 0.988 | 0.993 vs 0.987 | 0.996 vs 0.985 | 0.995 vs 0.986 | WIN all (was a round-2 loser on s3) |
| light | 0.981 vs 1.000 | 0.981 vs 1.000 | 0.985 vs 1.000 | 0.984 vs 1.000 | LOSS all (see 1.3) |

OW moving channels:

| channel | s1 | s3 |
|---|---|---|
| pos_x | 0.983 vs 0.934 WIN | 0.984 vs 0.910 WIN |
| pos_y | 0.990 vs 0.931 WIN | 0.971 vs 0.909 WIN |
| speed | 0.992 vs 0.989 win | 0.974 vs 0.984 loss |
| heading_cos | 0.539 vs 0.601 LOSS | 0.717 vs 0.667 win |
| heading_sin | 0.460 vs 0.585 LOSS | 0.603 vs 0.661 LOSS |
| lum | 0.854 vs 0.974 LOSS | 0.881 vs 0.971 LOSS |
| orient_cos | 0.916 vs 0.985 LOSS | 0.932 vs 0.984 LOSS |
| orient_sin | 0.919 vs 0.985 LOSS | 0.955 vs 0.985 LOSS |
| size | 1.000 vs 1.000 (below at rounding) | 0.997 vs 1.000 loss |
| warmth | tied 1.000 | tied 1.000 |

Same shape as round 2: position genuinely learned (persistent +0.05..+0.07
wins), orientation-like channels lost to bold overreach, lum lost. The
channel-matched aggregate (BUG-9's corrected clause) favors the learner in
ALL SIX runs: GC 0.947-0.960 vs 0.822-0.829, OW 0.966-0.973 vs
0.930-0.942. The structural change is bold share in OW: L1+L2 now carry
75-81% of scored channels at 0.97 success (round 2: 11.7% at 0.769, with
88% riding the persistence rung). The ontology is, for the first time,
actually DOING most of the predicting in OW rather than deferring to
persistence -- the strongest evidence yet on mission clause (b), even
though six channels individually still lose.

## 5. REQUIRED (5): seed stability

- OW: tight agreement across s1/s3 (and s2's event-level totals):
  concepts 778/803 (849n s2), contexts 392-397 (362), novelty 805-852,
  monitor fires 160-165, candidates 770-795, verdict lines identical
  except s3's marginal ARI/monitor clauses. OW conclusions rest on
  consistent multi-seed evidence.
- GC: NOT stable where it matters. Contexts acquired 5 / 20 / 24 across
  the three 20k seeds; context ARI trajectories qualitatively different
  (s3 clean rise-and-hold; s1/s2 mid-run collapse episodes plus Q4 churn
  onset); kind ARI spread 0.297-0.653 (the two BASELINE wins are s1 and
  s4; the two losses s2 and s3); concept-tier spine (counts, creation
  fall, cost) IS stable across seeds. Single-seed GC claims -- in either
  direction -- should not be leaned on, exactly as in round 2, and the
  headline "F1-A works in GC" is a 1-of-3-seeds result at 20k plus a
  favorable 50k.

## 6. REQUIRED (6): is the overall mission criterion met? -- plainly

The bar: from an empty ontology, acquire Concepts and Contexts into an
ontology that (a) remains stable over tens of thousands of steps and (b)
is successfully used to predict next steps.

- OBJECTWORLD: NO. The explosion verdict line flips to OK (ratio 0.56,
  creation flat), but the ontology is not stable in the mission sense:
  concept count grows linearly all run with no knee (58 -> 803 net live,
  ~60x true kinds), FRAGMENTATION fails, matching cost grows linearly
  (UNUSABILITY fails in both analyzed seeds), and the context tier
  explodes at triple round-2 volume with flat creation. Prediction is
  numerically strong (0.977-0.981, majority-bold, aggregate above
  persistence) -- clause (b) is arguably satisfied -- but clause (a) is
  not, on any seed.
- GRIDCREATURES: NOT YET, but for the first time the answer is not a
  plain no. gc-s4 (50k) passes every mission failure mode, holds 13
  concepts / 15 contexts essentially flat for 27k+ ticks at stable cost,
  predicts at 0.966 with the moving channel +0.26 over persistence and
  the channel-matched aggregate +0.05, and beats the appearance k-means
  baseline 0.653 vs 0.581. That single run is the first artifact in the
  campaign consistent with the mission claim end-to-end (caveats: light
  -0.016, context ARI 0.460 vs the 0.5 bar, and the w47-49 kind-ARI dip).
  But the claim does not survive the seed matrix: 2 of 3 20k seeds
  develop late-run context churn, 2 of 4 GC runs still lose the kind-ARI
  baseline, and every seed loses the light channel. VERDICT: mission
  criterion NOT met in either gym; GC is one defect (late context churn)
  and one robustness pass away from a defensible SUCCESS claim; OW still
  fails structurally on the concept tier (A-6) and now doubly on the
  context tier.

## 7. Findings for the registry / next steps

1. F1-A: record as PARTIAL -- lock face of A-2 CURED (first situation
   structure ever acquired; GC windowed ctx ARI 0.5-0.9 vs 0.000), cure
   criteria FAILED (1.1-1.5), and a NEW defect introduced: detector-route
   bifurcation births amplify the OW context explosion ~3x (245-264 of
   ~395 births) and drive late-run GC churn (reassign storms 82-113 with
   Q4 birth bursts). The context-merge backstop (IC-F1-20(v)) is now
   evidence-backed as REQUIRED, not scheduled-optional. Investigate why
   s4 stabilizes while s1/s2 churn (candidate driver: scene-edge drift
   across accumulated tenure; the flares co-locate with birth bursts).
2. BUG-6 localization: record as EFFECTIVE against the A-1 treadmill
   (novelty/individual 3.0 -> 0.6, creation flat, p_new off ceiling,
   monitors engaged, first rollup/splits) with attribution shared with
   BUG-7 and R3-L1/M2. A-1 can be downgraded from "confirmed driver of
   explosion" to RESIDUAL; the OW binding failure is now cleanly A-6:
   unbounded N -> linear candidate growth -> unusability, plus
   fragmentation. No concept-tier mechanism left in F0 addresses it.
3. Evidence hygiene: analyze or explicitly exclude r3-ow-20k-s2 (complete
   but unanalyzed, silently missing from the matrix). Minor: matrix
   "contexts" column mixes acquired totals (GC s1 20) with the report's
   matched counts (12); cite both.
4. Analysis gaps for round 4: (a) the UNUSABILITY monitor clause reads
   CONCEPT monitor fires only -- GC s1/s2 pass "monitor fires falling or
   zero" while the CONTEXT detector flares 55/40 in late windows; add
   context-tier fires to the clause. (b) The light criterion is nearly
   unwinnable as constructed (persistence scores 1.000 off-transition
   under IC-2 tolerance); score phase-transition ticks separately if
   light is to remain a cure criterion. (c) gc-s4's terminal kind-ARI
   collapse (w47-49) needs a probe before any 50k-stability claim is
   reused.
5. Do NOT rerun plain F1-A in OW: the bifurcation route without a merge
   backstop demonstrably worsens the context tier. Land context
   consolidation first, then re-measure 1.5.
