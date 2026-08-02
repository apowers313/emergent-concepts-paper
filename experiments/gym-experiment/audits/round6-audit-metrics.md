# Round 6 Adversarial Audit -- Metrics Lens (theory-as-written headline round)

Auditor: adversarial, metrics lens. Date: 2026-08-02.
Runs audited: the 10 headline as-written runs (GC seeds 1-4, OW seeds 1-3,
mule-insight seeds 1-2, mule seed 1). Verification probe:
tmp_r6_audit_metrics_verify.py (re-derives every quoted number from
metrics.jsonl / events.jsonl / timing.jsonl / ontology.json /
wealth.jsonl; nothing below is taken from a run owner's summary without
an independent re-read). Governing rules: mission-brief AUTHOR DIRECTIVES
1-6; directive 5 (NO INVENTION -- failures are CAPTURED as theory
follow-ups, not fixed); directive 6 (context success = context-conditioned
prediction improvement); F2 closure (kind/abstraction tier out of
experiment scope); OD-1 explosion denominator.

## 0. Validity of the round

VALID with recorded caveats. All 10 runs carry config_mode "as-written"
at both config.json levels (verified); the round-6 tex gate passed
(audits/tex-gate-round6-pass1.md) with a byte-identity proof that only
the as-written branches are new; zero context_merge /
context_rearbitration / scene edge events in any headline run (verified
in events.jsonl -- the invention switch held). Caveats: (a) all three OW
runs truncated at the 3-hour pace cap (13012 / 10645 / 11580 of 20000
ticks); truncation is ITSELF a cost finding (Section 3), and analysis
correctly gates EXPLOSION / PREDICTION verdicts to INSUFFICIENT DATA;
(b) mule-insight seed 2 has a gym-validity anomaly (RNG lattice makes hue
alone separate the sub-kinds, R6-MI-4(c)) -- it does not touch the
starvation certificate, which is evidence-channel-structural, but any
future appearance-separability claim needs a lattice-mixed seed;
(c) heavy box contention (10-18 sibling runs) confounds absolute
throughput everywhere; only load-independent quantities (candidate
counts, event counts) are used for cost claims below.

## 1. Verification results (independent re-derivation)

Every headline number in the round-6 run matrix that this audit relies on
was re-derived and MATCHES. Spot list:

- GC ARI: s1 0.6797 (km 0.5918), s2 0.5818 (km 0.5581), s3 0.5107
  (km 0.5882), s4 0.6843 (km 0.5810). Concepts 12/12/13/9 for 7 kinds;
  purity 0.884/0.839/0.805/0.887.
- GC final-quarter prediction: 0.931 / 0.897 / 0.939 / 0.928;
  channel-matched persistence: 0.914 vs 0.789, 0.892 vs 0.765,
  0.875 vs 0.652, 0.913 vs 0.787 (learner wins every seed).
- Phase-conditioned speed rows (directive 6), final quarter, re-read
  from prediction_final_quarter_phase_split -- see Section 4 table.
- OW: 414/331/496 concepts at truncation; mean candidates scored per
  window 41.3 -> 422.3 (s1), 56.1 -> 493.5 (s3) -- verified monotone.
- mule s1: novelty_won ticks exactly [1 x8, 20, 126, 501, 12079, 12148,
  12876, 13203, 13237, 13376, 13876]; window profile
  [11,0,...,0,3,4,0,...,0] -- matches the re-encounter claim. Transform
  registry: 39,704 entries total in the dump (top: concept 11 = 12,545,
  7 = 11,314, 8 = 10,848 -- the drifters), verified.
- mule-insight: monitor_fired = 0, bifurcation = 0, split = 0,
  rollup_fired = 0 in BOTH seeds over 20k ticks (verified in events);
  s1 wealth replay: 2013 wealth events, max W ever 7.805 (the one
  intra-tick peak above the 6.908 boundary, clawed back same tick,
  never fired at the serial boundary check); s2 max glider W +4.543
  (cert-probe.out line 58). ARI 0.178 both seeds; 8 concepts = 8
  individuals both seeds.

Discrepancies found (minor, recorded, none change a verdict):
- D-1: mule dump has 20 concept entries (live + absorbed) vs 11 live in
  metrics; the 39,704 transform total is over all 20 -- the top-3
  drifters carry 34,707 of them, so the R6-MU-5 claim stands.
- D-2: GC s2 FRAGMENTATION line says 11 concepts, final_n_concepts = 12
  (matching-observed vs live-at-dump counting; already recorded as
  R6-GC2-2(c), not silently reconciled).
- D-3: run-matrix mi-s1 dir given relative ("runs/..."); actual dir
  runs/mule-insight-s1-t20000-20260802-094516. Bookkeeping only.

## 2. Proof-state verdicts per mechanism (on the documented theory ONLY)

### (1) Matching: CONDITIONAL (proven in persistent-individual worlds;
### unusable as-written in individual-resampling worlds)

PROVEN side, decisive numbers: in GC, the ruling-#12 reserved-mass argmax
holds 9-13 concepts for 7 kinds over 20k-50k ticks across 4 seeds with
zero collapse (top share 0.71-0.76 with 7 kinds), zero in-scope explosion
(concepts/attended-individuals ratio 0.001-0.002, creation falling
5.6 -> 1.0 per 1k), purity 0.80-0.89, and kind ARI 0.51-0.68. In mule /
mule-insight, matching individuates perfectly (purity 1.000, every
concept kind-pure; MI chains 94/94 sub-kind pure, continuity 0.9996). In
OW the learner beats appearance k-means on both purity (0.84-0.90 vs
0.32) and ARI (0.095-0.161 vs 0.043-0.070).

CONDITIONAL side: (a) kind-level clustering is seed-fragile -- GC beats
appearance k-means 3/4 seeds; seed 3 LOSES 0.511 vs 0.588 (BASELINE NOT
BEATEN: FAIL), so the "beats a trivial clusterer" claim does not survive
the seed matrix as-written. (b) In resampling worlds the as-written
linear scan is the binding constraint: mean candidates scored grows
linearly with live concepts (41 -> 422, 56 -> 493), throughput falls
under 1 tick/s, and NO OW run could finish 20k ticks inside 3 hours.
With the abstraction tier out of scope nothing bounds N (A-6). Matching
mechanics are not disproven anywhere; matching-at-scale is unproven
because the theory as written gives it no sublinear path.

### (2) Acquisition: CONDITIONAL (concept tier proven where premises
### hold; two structural failure faces captured)

PROVEN side: acquisition-by-comparison works as ruled -- creation rates
fall in every complete run (GC 5.6 -> 1.0-3.0 per 1k; mule last-quarter
0.000; MI 0 after tick 1 cohort + early merges); re-encounter recall
MOSTLY works at 20k (Section 5); fold-in births + near-spawn merges keep
duplicates transient in GC (35-59 merges per run, concepts stable).

FAILURE faces (theory follow-ups, directive 5):
- F-A (pooling): simultaneous same-kind first encounters individuate
  (8 novelty wins at tick 1 in MI, one per individual) and the
  record-based Lambda then REFUSES pooling forever (zero
  cross-individual merges in 20k x 2; the 2.5-5 sigma per-individual
  offsets are resolvable by FIFO-64 records). Stable outcome: 3.08 live
  concepts per individual in mule, glider top-concept share 0.380 vs
  calibration premise ~1.0.
- F-B (context acquisition as-written): both failure faces observed in
  one round. GC: contexts spawn indefinitely (33-44 for 4 labels; births
  not monotone-falling, s4 per-5k [11,3,1,5,0,6,1,0,4,2] at 50k; zero
  merges -- spec Section 13's "no merge machinery" open item observed at
  scale). OW: lock face (1-3 contexts for 6 labels; s3 last quarter
  puts 100% of 2895 context commits on ONE context; purity 0.195-0.263,
  falling in s3). The briefed OW "accumulation" expectation was wrong --
  round-3 OW context explosion was the prototype-only detector route;
  as-written OW LOCKS (consistent across all 3 seeds).
- F-C (resampling worlds): OW creation never approaches zero (last
  observed quarter 41.3/window in s3) -- correct behavior per OD-1
  (real new individuals) but unbounded without the out-of-scope
  abstraction tier (A-6).

### (3) Prediction: PROVEN as a mechanism at this scale; ruling-#13
### certification NOT ACHIEVED (premise never arises; channel starved)

PROVEN side, decisive numbers: final-quarter success 0.90-0.94 (GC),
0.824 (mule, curl-ambiguous by design), 0.897-0.909 (MI); OW cumulative
0.968-0.975 over observed span. Channel-matched persistence baseline
beaten in EVERY run where the comparison exists: GC 4/4 (learner
0.875-0.914 vs 0.652-0.789; channels won 2/lost 0/tied 1 in three seeds,
1/1/1 in s2), mule won 3/0 (0.792 vs 0.593), MI won 3/0 (0.888 vs
0.657). Bold (C,K)-keyed transform selection dominates: L1 share
0.93-1.00 of resolved emissions at 0.93+ success in GC; persistence rung
almost unused late. One regression captured: GC s2 PREDICTION FAILURE
FAIL -- tint below persistence on 1/3 moving channels and final-quarter
0.897 < first-quarter 0.943 (only seed; theory follow-up TF-6).

RULING-#13 CERTIFICATION VERDICT: NOT CERTIFIED, and -- important for
the paper -- not REFUTED either: the experiment shows the behavior-only
bifurcation path is STRUCTURALLY UNREACHABLE as written, in two
independent ways, before its correctness could even be tested.
(i) The premise never forms: certification requires a POOLED kind
concept whose sub-kinds only behavior separates; as-written acquisition
produces per-individual concepts from tick 1 (MI, both seeds: 8 concepts
= 8 individuals, ~20k commits each) or per-encounter/duplicate concepts
(mule), and nothing above the individual exists to pool into with
abstraction out of scope. (ii) Even with ideal chains (MI: median 739 /
max 6945 commits, 94/94 pure, one context, prediction 0.909 -- zero
confounds) the monitor evidence channel is starved by the per-chain
dedup key: 3-7 deduplicated events per chain REGARDLESS of length
(0.0065 events/commit), max wealth +4.543 (s2) and one +7.805 intra-tick
peak clawed back below the 6.908 boundary before the end-of-tick check
(s1); ZERO monitor fires / re-arbitrations / bifurcations / splits /
rollups in 40,000 combined ticks while the gym supplies ~0.5-1.6
nats/tick of sub-kind signal. A-4 starvation certificate: CLEAN.
Note the honesty point recorded in R6-MI-4: all bindings were CORRECT,
so zero fires is also the benign outcome here -- the structural fact is
that the channel CANNOT accumulate, independent of binding correctness.

### (4) Context tier as written: DISPROVEN as-written on the
### directive-6 criterion; the lock and its prediction cost are now
### documented with numbers (see Section 4)

The tier assigns and re-matches (in-scope purity 0.74-0.76 GC ~ day base
rate; re-match consistency 0.39-0.56 GC, 0.93-1.00 OW under lock) but
NEVER acquires the regime distinction that would differentiate
transforms: every heavy GC context is a day/night blob (censuses e.g.
ctx16 965 day / 154 night s1; ctx13 936/296 s3), ctx-ARI vs situation
types 0.012-0.017 (GC) / 0.000-0.027 (OW); context monitor fires are
flat-to-RISING (GC s1 ~68/window flat, 1212 total; s4 per-5k 333 -> 441,
3780 total) and as-written firing only reopens the 4.1 argmax, which
re-elects the same blob every time -- the A-2 lock quantity, now on the
honest ledger with all prototype machinery disabled. Two seeds carry the
lock as a formal FAIL verdict (s1 UNUSABILITY via detector-fire clause;
s2 CONTEXT IN-SCOPE via falling re-match + accelerating growth), and
GC s4's OK is clause weakness, not health (R6-GC4-4(b): last-window-only
test misses the rising per-5k trend).

By directive 6 the tier's success measure is context-conditioned
prediction improvement. Measured cost of the pooled/locked tier is in
Section 4: night motion for phase-dependent kinds loses 0.17-0.31
absolute success vs day, with the worst kind AT OR BELOW the persistence
fallback, while the phase-independent control loses nothing. That is the
documented, quantified failure of the context tier as written.

### (5) Mule absence run (re-encounter recall): the R5-S-4 catastrophic
### regime does NOT reproduce; duplicate-concept face persists

Verified: 155 re-encounters, 7 novelty wins (rate 0.045), all gliders,
confined to ticks 12079-13876; 5/7 newborns merged back within ~1.9k
ticks; novelty creation last quarter 0.000; 148/155 re-encounters
re-match with zero novelty. So at the 20k horizon on the honest ledger,
re-encounter recall MOSTLY WORKS -- the round-5 blocking projection
(per-encounter concept churn) was a 1500-tick transient, not the
steady state. What persists: (a) duplicate concepts (F-A above);
(b) the transform-rival anomaly -- 39,704 transform entries (verified),
concentrated on the wide-unimodal drifter curl concepts, acquired
~2/tick FOREVER with no consolidation/pruning mechanism in the spec;
throughput fell 19.8 -> 2.2 t/s while matching candidates stayed flat
(~20) and the UNUSABILITY clause read OK -- a real structural-cost
family the verdict instrument cannot see (TF-4, TF-8).

### (6) Seed stability: mechanisms stable, claims clause-fragile

Stable across seeds: GC concept spine (9-13 concepts, purity 0.80-0.89,
prediction 0.90-0.94, persistence beaten 4/4); OW cost trajectory and
context lock (3/3); MI outcome (identical structure both seeds).
Fragile: GC kind ARI spans 0.511-0.684 (beats k-means 3/4); and NO GC
seed passes all seven verdicts -- each seed fails a DIFFERENT clause
(s1 UNUSABILITY, s2 PREDICTION + CONTEXT IN-SCOPE, s3 BASELINE, s4 none
formally but carries the rising-fire / wall-cost anomalies). The
headline "all failure modes absent" claim is supported by s4 alone and
does not survive the matrix; the honest statement is: concept spine and
prediction robust in all seeds, context tier failing in all seeds (in
clause-dependent ways), kind-level baseline marginal.

## 3. The as-written cost trajectory (OW truncations)

All three OW runs hit the 3-hour cap at 10.6-13.0k of 20k ticks. The
load-independent quantity is mean candidates scored per commit: 41 -> 422
(s1), 36 -> 334 (s2), 56 -> 493 (s3), tracking live concepts 414 / 331 /
496. This is the as-written linear-scan matching cost in an
individual-resampling world with no in-scope abstraction tier: A-6
observed as an unusability truncation, exactly the "matching cost
explodes" failure mode of the mission brief -- scoped to this world
class (GC candidates stay flat 13-18 through 50k ticks). Separately,
GC s4 wall cost is ~quadratic in ticks (193.8 -> 2.0 t/s verified from
timing.jsonl; per-1k wall 5.2 s -> 501.6 s) with FLAT candidates --
correlated with cumulative structure (timeline, relationships, 33
contexts x sub-ledgers, 20,144 transforms) but confounded by box
contention; attribution implementation-vs-architecture is UNRESOLVED
(TF-7) and must not be quoted as an architecture defect without a
clean-box rerun.

## 4. Directive-6 exhibit: measured prediction cost of the locked
## context tier (final quarter, speed / motion channels; verified)

GC channel level (speed): night vs day success
- s1 0.582 (n=1868) vs 0.892 (n=6634) loss 0.310
- s2 0.693 (n=2370) vs 0.858 (n=5872) loss 0.165
- s3 0.676 (n=1676) vs 0.900 (n=5414) loss 0.224
- s4 0.595 (n=5242) vs 0.901 (n=15167) loss 0.306

GC per-kind (speed, night), the phase-dependent kinds:
- burrower 0.323 / 0.328 / 0.312 / 0.507 (s1/s2/s3/s4) -- at or BELOW
  the persistence fallback (s4 persistence speed 0.565): the pooled
  tier prices the night-mover at no better than "nothing changes".
- snapper 0.656 (s2) / 0.621 (s3); s1/s4 final-quarter rows n-starved
  (attention phenomenon, recorded; cumulative 0.634 / 0.92 n=25).
- skit 0.597-0.839 night vs 0.820-0.944 day; fuzzit near-flat (night =
  sleep ~ persistence).
- CONTROL (phase-independent warden): 1.000 (s1 n=28), 1.000/1.000
  (s3), 0.965 (s4 n=86); phase-flat on its other channels in s2 --
  the patroller loses NOTHING under the pooled tier.

OW (observed last quarter, s3; heading channels): heading_cos hatchery
0.274 / meadow 0.447 vs pond 0.974; heading_sin 0.263 / 0.411 vs 0.954;
per-kind grazer meadow 0.474, hatchling hatchery 0.381 vs night rows
0.85-1.00. Same shape in s1 (hatchery 0.292/0.287 vs pond 0.946/0.935).

Non-motion channels are phase-flat everywhere (tint 0.995-0.998, size
0.986-0.988), so the loss is SPECIFIC to regime-dependent dynamics --
precisely what a working context tier exists to capture (directive 6),
and what the as-written tier measurably does not deliver.

## 5. Overall round verdict

MIXED, with high confidence in the numbers. The theory as written is
PROVEN at this scale for: concept-tier matching/acquisition stability in
persistent-individual worlds, and instance-level prediction with bold
(C,K) transforms beating persistence in every comparable run. It is
DISPROVEN as written for: the context tier delivering
context-conditioned prediction (the directive-6 criterion) -- the lock
is reproduced deliberately in all 7 GC/OW runs with its cost quantified;
and the ruling-#13 certification path, which is structurally unreachable
(pooling premise never forms; monitor evidence channel starved). It is
UNPROVEN at scale for resampling worlds (matching cost) pending the
out-of-scope abstraction tier. Every failure is captured as a theory
follow-up (StructuredOutput theory_followups; TF numbers in the text
above); none was fixed by design, per directive 5.
