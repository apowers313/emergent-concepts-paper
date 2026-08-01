# Adversarial Audit: Do the Metrics Show Success or Failure?

2026-07-31, metrics auditor. Lens: mission-brief failure modes only
(collapse, explosion, prediction failure, structural unusability), judged
from raw run artifacts, not from any implementer's report. Every claim
below was re-derived from truth.jsonl / events.jsonl / metrics.jsonl /
timing.jsonl / console logs; report.md numbers were cross-checked, not
trusted.

## 0. VALIDITY FINDINGS FIRST (these gate everything else)

### 0.1 The run matrix given to auditors is mislabeled

The (gym, seed) labels in the audit tasking do not match the run dirs.
Verified from each dir's config.json (gym_name, gym_seed, ticks):

| dir | actual gym | seed | configured ticks | actually ran |
|---|---|---|---|---|
| gridcreatures-s1-t20000-20260731-162634 | gridcreatures | 1 | 20000 | 20000 (complete) |
| gridcreatures-s3-t20000-20260731-162643 | gridcreatures | 3 | 20000 | 20000 (complete) |
| gridcreatures-s4-t50000-20260731-162647 | gridcreatures | 4 | 50000 | 50000 (complete) |
| objectworld-s2-t20000-20260731-162643 | objectworld | 2 | 20000 | 3587 (KILLED) |
| ow-20k-s3 | objectworld | 3 | 20000 | 3069 (KILLED) |
| objectworld-s4-t50000-20260731-162651 | objectworld | 4 | 50000 | 3794 (KILLED) |
| gridcreatures-s2-t20000-20260731-162643 | gridcreatures | 2 | 20000 | incomplete, no metrics/report |
| objectworld-s1-t20000-20260731-162651 | objectworld | 1 | 20000 | incomplete, no metrics/report |

E.g. the matrix entry "objectworld, seed 3" points at a gridcreatures
seed-1 dir. All per-run verdict strings in the matrix belong to the DIR,
not to the labeled (gym, seed). Any downstream document quoting the
matrix's labels is wrong.

### 0.2 Every objectworld "completed" run is actually truncated at ~3-3.8k ticks

Evidence (raw): truth.jsonl for objectworld-s2 ends at tick 3586 (3586
lines); ow-20k-s3 at tick 3067; objectworld-s4 at tick 3793. events.jsonl
ends at ticks 3587 / 3069 / 3794. ow-50k-s4-console.log ends in a
KeyboardInterrupt inside matching.py line 157 -> graph.py _Z (the O(N)
ledger normalizer scan). timing.jsonl for all three OW runs stops at
window 3 with throughput collapsing 20.6 -> 2.7 -> 0.94 ticks/sec.
No OW run has an ontology.json (killed before dump), contradicting the
tasking's claim that every run dir has one.

The reports nevertheless say "ticks 20000" / "ticks 50000" and render
windows 4..19 (resp. 4..49) as rows of zero creations and n/a stats.

### 0.3 Analysis-tool defect: truncated runs pass the EXPLOSION detector

src/analysis.py (~lines 760-773) computes
`last_rate = windows[-1]["concept_creation"]` over the window list padded
to the CONFIGURED tick count. A run that died at tick 3587 while creating
concepts at 250-500/window therefore gets last window = 0 creations and
"EXPLOSION: OK". The same padding produces "PREDICTION FAILURE:
INSUFFICIENT DATA (no resolved predictions in final quarter)" -- there
are no resolved predictions because the process was dead, not because of
any property of the learner. Nothing in analysis.py checks last observed
tick vs configured ticks. The OW verdict lines "EXPLOSION: OK" and
"PREDICTION FAILURE: INSUFFICIENT DATA" are artifacts and must be
discarded.

## 1. OBJECTWORLD (judged on the alive portion, ~3.0-3.8k ticks, 3 seeds)

### 1.1 Explosion: REAL, and worse than OD-1's framing

OW s2 alive portion (re-derived from events + truth):
- 1343 novelty_won acquisitions in 3587 ticks for 278 distinct ground
  truth individuals across 12 kinds. That is ~4.8 concepts PER
  INDIVIDUAL, not the "one concept per individual" OD-1 hypothesizes.
- Creation rate RISING while alive: 188, 367, 532 per 1000-tick window
  (window 3 partial, 259 in 587 ticks ~ 441/1000). The mission's
  explosion definition (far more concepts than kinds AND creation rate
  not falling) is met on the live data.
- Acquisition churn concentrates in appearance-changing kinds:
  glower 279, drifter 244, grazer 235, pebble 219, bush 148 novelty wins,
  vs chaser 11, frostling 13. Individuals whose appearance drifts get
  re-acquired as fresh concepts instead of re-matched: 626 of 710
  matched concepts only ever matched a single individual.
- OD-1's "no abstraction tier, so per-individual concepts may be
  correct" does NOT cover this: even at per-individual granularity the
  right count is ~278, not 1343 and climbing.

### 1.2 Structural unusability: REAL

- mean_candidates_scored 100 -> 1263 in four windows (full scan over a
  growing concept population).
- Throughput 20.6 -> 0.94 ticks/sec by window 3 (timing.jsonl); the 50k
  run was hand-killed mid-scan. Note the O(N^2)-per-token cost is partly
  an implementation choice (IC-5 full scan x IC-19a Z-recomputed-on-read
  in graph.py), but the input to that cost -- unbounded concept growth --
  is the architecture's behavior.

### 1.3 Prediction: the global number is persistence in disguise

Cumulative OW s2: success 0.977 over 85216 scored channels. Rung split:
L6 (persistence fallback) n=80657 success 0.996 = 94.6% of all scored
channels; bold L1 n=4558 success only 0.649; L2 n=1. The 0.977 headline
is dominated by the fallback rung; where the learner asserted a learned
transform it was wrong 1 time in 3. Per the audit lens this is NOT
prediction success.

### 1.4 The two OW-specific probes never executed

- Late-gated kind (spinners, gate at tick >= 0.6 * total = 12000/30000
  per OW-2): spinners never appear in any OW truth.jsonl (first-kind
  scan confirms; runs died at ~3.5k). UNTESTED.
- Mimic bifurcation (behavior-only split of an appearance twin): mimic
  first appears tick 859; 16 novelty wins created 17 mimic-majority
  concepts; ZERO concepts ever contained both mimic and grazer tokens,
  so the appearance-twin challenge the gym was designed to pose never
  reached the monitors. The 3 bifurcations that did fire (ticks 807,
  1078, 3421) are unrelated. UNTESTED.

### 1.5 Seed stability

All three OW seeds died identically (explosion -> cost collapse -> kill
at tick 3.0-3.8k). The failure is robust to seed.

### OW sub-verdict

As-labeled (20k/50k complete runs): INVALID -- the runs do not exist.
On the live 3-3.8k tick prefix: FAILURE by two mission modes, explosion
(creation rate rising, 1343 concepts / 278 individuals / 12 kinds) and
structural unusability (matching cost growth ended the runs). Prediction
additionally fails the bold-rung test (L1 0.649, 5% share). Purity 0.995
with inverse purity 0.067 and ARI 0.054 < k-means 0.099 is fragmentation,
not learning.

## 2. GRIDCREATURES (3 genuinely complete runs: s1 20k, s3 20k, s4 50k)

### 2.1 Explosion: no. Creation rate falls and stays low

s1: 16 concepts in window 0, then 0-1/window; final 23 vs 7 kinds.
s3: final 27. s4 (50k): final 31; novelty ticks show the trickle stops
at 36486 with nothing in the last 13.5k ticks. A slow trickle persists
(s1 acquires in windows 16/18/19) but nothing resembling runaway growth.

### 2.2 Collapse: no -- and the reports' "COLLAPSE: FAIL" flags are mislabeled

Top concept share 0.20-0.33 (vs fuzzit's ~59-64% token share), 23-31
clusters. Nothing aggregated into one concept. The detector's
`inverse_purity < 0.5 * purity` clause (src/analysis.py ~747-752) is
what fires; that clause detects FRAGMENTATION (kinds split across many
concepts), the opposite topology of the mission's collapse mode. The
underlying symptom is real (see 2.3) but belongs under matching quality,
not collapse.

### 2.3 Matching quality: loses to the appearance baseline in all three runs, and degrades with run length

- Cumulative ARI: s1 0.319, s3 0.213, s4 0.175 vs appearance k-means
  0.592 / 0.588 / 0.581 and nearest-centroid 0.725 / 0.726 / 0.720.
- s4 window ARI decays from ~0.50 (w0) to ~0.18-0.31 (w30-49); purity
  stays 0.86-0.96 throughout. The clustering never improves.
- Mechanism (re-derived from events x truth, s1): fuzzit split across 8
  concepts (largest holds 48% of fuzzit tokens), warden across 6 (38%),
  rock 3, snapper 2; merges almost never fire (2-4 per run) so the
  fragments never consolidate.
- The 13.7% of commits whose runner_up_score exceeds the committed score
  (13665/99976 in s1) were checked for a fast-path argmax violation:
  they are assignment-constrained commits (track capacity 1 at snapshot
  close; the full scan always runs, matching.py lines 172-177), i.e.
  spec-conformant stickiness, not a matcher bug. But it quantifies how
  often a rival concept outscores the committed identity -- evidence the
  fragments genuinely overlap.

### 2.4 Prediction: genuine, qualified success

Per-quarter rung mix (re-derived from events, excluding expired):
- s1: L1 share 90-92% of scored channels, success 0.961 / 0.989 / 0.986
  / 0.968 by quarter; L6 8-10% at 0.99+.
- s4: L1 share 83-94%, success 0.962 -> 0.945 (mild decline).
- The one substantially moving channel, speed (persistence baseline
  0.565-0.573): learner 0.897 (s1 final qtr), 0.818 (s3), 0.801 (s4) --
  clearly above baseline everywhere. tint slightly above baseline
  (0.993-0.997 vs 0.985-0.988). s4's "light below baseline" flag is
  0.994 vs 1.000 -- marginal, not a failure signal by itself.
- Caveat: most GC channels are static, so most L1 volume is near-trivial
  delta-zero content; the speed margin (+0.23 to +0.33 over persistence)
  is the real predictive evidence. No L1 predicted delta is literally
  0.0, but only speed/tint/light move.
Prediction-failure mode: NOT triggered. Success is high, stable early to
late, and above the persistence baseline on the channels that move.

### 2.5 Context acquisition: fails (OD-3 confirmed from artifacts)

1 context (s1) / 2 contexts (s3, s4, second acquired at tick 2) for four
ground-truth situation types; context ARI 0.000; headline context rate
0.727-0.733 equals the majority-label (day) share, i.e. zero situation
discrimination. transition-tick rate 0.14-0.16. "Late context re-match
rate 1.000" is vacuous with a single live context. The day/night cycle
-- the gym's designed context signal -- never produced a night context.

### 2.6 Monitors / bifurcation machinery: effectively inert at this scale

s1: 1 monitor fire, 1 bifurcation in 99976 commits. s4: 2 fires in
~250k commits. Chains average ~5 bindings (47306 chains / ~250k tokens,
s4) under 0.40-0.43 tracking continuity (OD-2's same-kind swaps), so
per-chain e-process wealth rarely nears the 6.91-nat boundary before the
chain dies. Whatever the monitor design would do, these runs barely
exercised it.

### 2.7 Late-gated kind: acquired, promptly, in all three runs

Burrower first appears at tick 18001 (90% into a 20k run; same absolute
tick in the 50k run). Novelty wins AT tick 18001 in s1 (concept 24,
truth-labeled burrower; second at 19182), s3 (18001, 19189), s4 (18001,
18364, 18908). s1's largest burrower concept holds 89% of burrower
tokens. The novelty channel demonstrably stays live for a genuinely new
kind after the novelty prior has decayed -- the concept-level analog of
the context lock does NOT occur.

### 2.8 Usability

Candidates scored grow only with concept count (18 -> 29 over 20k; 36 at
50k); throughput steady at ~47-60 ticks/sec across all 20/50 windows;
no cost trend. Usable.

### GC sub-verdict

No mission failure mode strictly fires: no collapse, no explosion,
prediction succeeds (including above-baseline on moving channels), the
structure remains usable, and late novelty acquisition works. But the
ontology the learner builds is WORSE than an appearance k-means at
recovering kinds in every seed, degrades with run length, and the
context/monitor subsystems that were supposed to carry the interesting
structure (situations, behavior-only splits) are respectively locked
(one incumbent forever) and dormant. GC is at best a partial success:
"predicts well through a fragmented, baseline-losing ontology with no
situation structure."

## 3. SEED STABILITY

Consistent within each gym: all three OW seeds explode and die the same
way at the same scale; all three GC runs land at 23-31 concepts, ARI
0.18-0.32, speed-above-baseline, one-or-two contexts, 1-2 monitor fires.
Nothing here is a single-seed accident.

## 4. IMPLEMENTATION vs ARCHITECTURE ATTRIBUTION

Implementation/reporting defects (fix before re-judging):
- I-A. analysis.py explosion / prediction detectors read zero-padded
  windows after run death; no completeness check vs configured ticks
  (src/analysis.py ~761). Produced false "EXPLOSION: OK" on all OW runs.
- I-B. Truncated OW runs were surfaced to auditors as completed 20k/50k
  runs with scrambled (gym, seed) labels; OW s1 and GC s2 exist as
  partial dirs with no metrics/report at all.
- I-C. O(N) ledger normalizer recomputed per candidate inside the full
  scan (graph.py _Z, IC-19a) makes matching O(N^2) per token; this is
  what physically killed the OW runs. Decision-identical incremental Z
  would restore feasibility without touching any decision.
- I-D. No OW ontology.json (consequence of I-B/I-C kills).

Architecture-attributable observations (survive the bug filter):
- A-1. Novelty re-acquisition churn under appearance drift: individuals
  whose features change (glower, drifter, grazer, pebble) defeat
  re-matching and are re-acquired ~5x each; creation rate rises while
  the run lives. One-shot-founded concepts plus the decayed Good-Turing
  novelty prior do not reabsorb their own individual's variation.
- A-2. Context incumbent lock (OD-3, verified): accumulated context
  evidence (+211-nat margins) makes a second context unbirthable in GC;
  4 ground-truth situations -> 1 effective context, ARI 0.
- A-3. Fragmentation without consolidation: interchangeable individuals
  spawn parallel concepts (fuzzit x8) and the merge/rollup path (2-4
  merges, 0 rollups per run) never consolidates them; kind-level ARI
  loses to appearance k-means in every completed run and worsens with
  length.
- A-4. Identity monitors are structurally starved at gym timescales:
  ~5-binding chains cannot reach the 6.91-nat boundary, so
  re-arbitration/bifurcation (including the mimic test, when it becomes
  reachable) is untested machinery, not validated machinery.

## 5. VERDICTS

- objectworld: FAILURE on the live data (explosion + structural
  unusability; bold predictions at 0.649), and INVALID as a 20k/50k
  experiment -- the configured runs never completed. The gym's two
  designed probes (late spinner gate, mimic bifurcation) were never
  reached.
- gridcreatures: MIXED. Prediction and late-kind acquisition genuinely
  work; no collapse/explosion/unusability; but the ontology loses to a
  trivial appearance baseline everywhere, situation structure never
  forms, and the monitor tier is dormant.
- OVERALL: FAILURE-leaning MIXED for the architecture as implemented.
  The mission bar ("stable ontology, tens of thousands of steps,
  successfully used to predict") is met by neither gym: OW cannot reach
  tens of thousands of steps, GC's stability is stability of a
  baseline-losing fragmentation. Per the mission's own discipline, the
  OW verdict must be re-established on completed runs after I-A..I-C are
  fixed before any THEORY-level conclusion is drawn from it; A-1..A-4
  stand as the evidence-backed architectural questions.

## 6. REQUIRED NEXT STEPS

1. Fix I-A (analysis completeness check: mark runs whose last event tick
   < configured ticks as TRUNCATED in every verdict line) and re-emit
   all reports.
2. Fix I-C (incremental ledger Z; validate decision-identity on a
   sampled prefix) and re-run objectworld 20k x 3 seeds to completion;
   only then judge OW explosion, the tick-12000 spinner gate, and mimic
   bifurcation.
3. Correct the run registry/matrix labels; finish or delete the two
   orphan dirs (objectworld-s1, gridcreatures-s2).
4. Registry entries (mathematical, per iteration discipline): A-1
   (re-match vs re-acquire under drift), A-2 (context evidence
   magnitude vs bounded novelty prior), A-3 (merge inactivity /
   consolidation), A-4 (monitor evidence starvation under short chains).
   None of these should be "fixed" with tuned counterweights; they need
   mechanism-level proposals.
