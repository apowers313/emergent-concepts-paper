# Gym Experiment -- Final Report (for the author)

2026-08-02. FINAL, closing the nine-round campaign (2026-07-31 to
2026-08-02). This document supersedes final-report-draft.md (kept as
history). It is written for the author, in the theory's own
vocabulary; agent/code shorthand appears only inside [refs] pointing
at evidence files. Everything cited here was independently re-derived
by adversarial auditors from run artifacts, not taken from run owners'
summaries. All paths are relative to tmp/gym-experiment/ unless
stated.

A ONE-PAGE EXECUTIVE SUMMARY IS SECTION 7, AT THE END -- read it
first if you read nothing else.

STATUS AT CLOSE: no learner-code bug is open (16 implementation bugs
found and fixed across the campaign; the round-9 merge-test instrument
is proven pure by byte-identity at full 20k scale). The two analysis
defects flagged in round 8 (AN-2, AN-3) were FIXED in round 9 and
verified by the round-9 audit; one new MINOR analysis defect (AN-2b)
is open and quarantined (no claim in this report rests on it). The
round-8 T-7 merge-deficit hypothesis received its round-9 verdict:
PARTIAL -- confirmed in sign and causal on one seed, refuted in its
age attribution, and split into two follow-up items (F13/F14). The
blocking author decisions are D1-D5 on author-decision-sheet.md;
further large runs are pointless until they are ruled (results would
need re-deriving after any ruling).

Build/reading labels used throughout: [pre-fix] = round-6
non-compliant build (no behavioral monitor evidence, BUG-14);
[post-fix pb] = compliant build, per-bucket R4(b) reading; [post-fix
strict] = compliant build, strict reading; "reading-independent" =
measured identical or equivalent under both readings.

CLAUSE-VERSION RULE (round-9 audit): the round-9 analysis clauses
changed UNUSABILITY from a point comparison to a one-sided
statistical test and made PREDICTION emission-coverage-aware, so
UNUSABILITY/PREDICTION verdict rows are NOT comparable across clause
versions. Rows in this report re-derived under the round-9 clauses
are the default; four run dirs still carry old-clause reports
(r8-gridcreatures-s2-per-bucket, r8-strict-gc-20k-s1, r7-mi-20k-s1,
r7-gc-50k-s4-solo) and rows quoted from them are marked [old-clause]
and never mixed with new-clause rows in one comparison
[audits/round9-audit.md sec 2].

--------------------------------------------------------------------------
## 1. What was tested, and how
--------------------------------------------------------------------------

### 1.1 The claim under test

That the matching / acquisition / prediction architecture -- as written
in emergent-concepts.tex, amended by research/author-rulings.md, and
operationalized in tmp/matching-clean-room/architecture-spec.md -- can,
starting from an EMPTY ontology, acquire Concepts (structures of Beta
presence edges, whose criteriality is a/(a+b), and Normal-Gamma value
edges over extractor features) and Contexts (structures aggregating
Relationship nodes over co-attended Concepts), keep that ontology stable
over tens of thousands of environment steps, and use it to predict next
observations. Four failure modes were declared in advance: collapse
(everything one Concept), explosion (creation rate never falls),
prediction failure, and structural unusability (the ontology stops
supporting prediction or matching cost explodes).

The core mechanisms exercised:
- MATCHING (ruling #12): one argmax per attended instance over existing
  candidate Concepts plus a reserved generative novelty hypothesis --
  exactly the structure one-shot acquisition would create. Symmetric
  scoring: present features earn log(criteriality / base-rate) plus a
  value-density ratio; expected-but-absent features pay
  log((1 - criteriality)/(1 - base-rate)); unknown-to-both cancel.
- ACQUISITION: the novelty hypothesis winning that argmax; the acquired
  structure IS the winning hypothesis's posterior. Smallest-structure-
  first (edge < transform < concept < context). Novelty's prior mass is
  a decayed Good-Turing estimate; incumbents get tempered, floored
  usage priors, localized per Context (spec 8.2(i)).
- CONTEXTS: matched by relationship presence AND value; contexts
  re-match as themselves (ruling #10); membership is derived through
  Relationship nodes (ruling #11), never a direct Concept-Context edge.
- PREDICTION: transforms keyed to (Concept, Context); bold argmax
  selection with a six-rung fallback ladder ending in persistence
  ("nothing changes").
- IDENTITY MONITORS (ruling #13): per-instance e-processes accumulating
  evidence that an instance's behavior does not conform to its matched
  Concept's predictions; crossing the boundary log(1/alpha) reopens
  identity (retain / reassign / bifurcate).

### 1.2 The gyms (ground truth known to the harness, never to the learner)

- GridCreatures (GC): discrete-grid creature ecology. 7 ground-truth
  kinds (incl. a rare late-arriving kind gated to 60% of the run), 4
  situation types built around a day/night phase cycle crossed with
  terrain, phase-dependent behavior (some kinds move at night, sleep by
  day; one patroller kind is phase-INDEPENDENT and serves as a control),
  occlusion, sensor noise, saliency-limited attention (8 attended
  objects per tick), no object identifiers ever exposed.
- ObjectWorld (OW): continuous 2D world, 13 kinds, 6 situation types
  with episode cuts (whole-scene changes), context-conditional dynamics,
  a mimic kind that is appearance-identical to another kind and differs
  only in behavior, spawning and death -- an individual-RESAMPLING
  world, where new individuals keep arriving forever.
- MuleYard (mule): the ruling-#13 certification instrument. 12 immortal
  individuals; the glider kind hides a 50/50 behavioral split (3
  clockwise vs 3 counter-clockwise orbiters) with IDENTICAL appearance
  distributions -- the "mule among horses": the only route to
  separating the halves is accumulated per-instance prediction
  evidence. Attention rotation makes each individual unseen for long
  stretches (~500 ticks), which also makes it the re-encounter-recall
  stress test.
- Mule-insight (MI): the same yard with population 8 = attention 8, so
  NO individual ever leaves the attended set; tracking chains run for
  hundreds-to-thousands of commits, isolating the monitor evidence
  channel from tracking and absence effects. (An earlier "zero
  confounds" description of MI was wrong and is retracted: in one seed
  the RNG lattice let hue alone separate the sub-kinds. Round 7 added
  an adversarial seed screen -- k-means purity in the chance band over
  50 restarts, no single channel linearly separating cw/ccw -- and
  certified seed 1 for the instrument run [R7-MI-1].)

### 1.3 Scoring and baselines

The harness scores the learner against ground truth the learner never
sees: majority-label purity of the instance->Concept clustering,
adjusted Rand index (ARI) vs true kinds, same treatment for Contexts vs
situation types, and per-channel prediction success at the next
observation (verification tolerance derived from extractor noise
floors, not tuned). Baselines: appearance-only k-means over raw feature
columns (does concept formation beat a trivial clusterer?), and
CHANNEL-MATCHED persistence (does prediction beat "nothing changes",
compared per channel so the mixes are fair?). By author directive 6,
the context tier's success criterion is context-conditioned PREDICTION
improvement (e.g. night-tick motion under split vs pooled contexts),
NOT agreement with observer-labeled situation types; the observer-label
numbers are reported as descriptive only. From round 9 the PREDICTION
verdict is emission-coverage-aware (a moving channel the learner stops
emitting counts as below-persistence, R9-AN3-1) and the UNUSABILITY
fire clause is the exact conditional test for comparing two Poisson
rates at honest statistical mass (R9-AN2-1); the 0.05 level is the
standard test's convention, not a tuned domain threshold.

### 1.4 Protocol, and which build each number comes from

Nine rounds, 2026-07-31 to 2026-08-02, under the author's directives:
(1) small runs (800-3000 ticks) before any large run; (2) a BLOCKING
adversarial tex-consistency gate before every launch -- an independent
agent compares the build against the tex + rulings, and every filling
of deliberately-open ground is recorded on an author-facing waiver
sheet; (3) fidelity failures (e.g. a dropped episodic timeline or
ruling-#11 Relationship structure) are remediated and prior experiments
re-run, not excused by good metrics; (4) kind acquisition (abstraction)
is out of experiment scope by author ruling; (5) NO INVENTION -- the
experiment proves or disproves the theory AS WRITTEN; mechanisms
invented mid-experiment (rounds 3-5) were reclassified as PROTOTYPE
EVIDENCE and disabled in headline runs; (6) the directive-6 context
criterion above. Every run is seeded and byte-reproducible (determinism
twins compared by hash); every result was audited adversarially from
the artifacts; implementation bugs were always distinguished from
architectural findings and fixed before judging the architecture.

Rounds 1-5 found and fixed 13 implementation bugs (double-counted
attendance ledgers, a disabled merge backstop, phantom context commits,
structureless re-arbitration scoring, and others -- the full ledger is
in registry.md), plus two fidelity remediations (first-class
Relationship nodes per ruling #11; the episodic timeline). Round 6 ran
the theory-as-written matrix of 10 runs (GC seeds 1-3 at 20k ticks,
seed 4 at 50k; OW seeds 1-3 at 20k; MI seeds 1-2 at 20k; mule seed 1
at 20k) with every invented mechanism disabled [audits/tex-gate-
round6-pass1.md: gate PASS, byte-identity proof that only as-written
branches are new]. The round-6 audit then found three more defects --
BUG-14 (substantive: the behavioral evidence channel to identity
monitors was never wired; Section 3.4), BUG-15 (logging-only), BUG-16
(probe discipline) -- and one instrument blind spot (AN-1). Round 7
fixed all four and re-ran the mule yards plus GC seed 4 solo. Round 8
ran the D5 two-reading comparison and the compliant GC seed matrix
(both arms tex-gate-certified as faithful readings of spec 6.1 R4(b)
[audits/tex-gate-round8.md]; every number adversarially re-derived
[audits/round8-audit.md]).

Round 9 was an INSTRUMENT-AND-VERDICT round (logging and analysis
only; zero learner decision changes, proven by byte-identity):
(a) a merge-test logging instrument -- every spec-8.3 merge test
EVALUATED is now evented, with a per-evidence-family decomposition of
Lambda (feature / transform / relation), because merge REFUSALS were
previously invisible (the round-8 T-7 gap); purity proven by 800-tick
twins and by full-20k byte-identity of the residual stream, truth, and
ontology on all three round-9 runs [R9-T7-1, R9-TWIN-1];
(b) the AN-2/AN-3 analysis fixes plus re-analysis of the round-8
strict dirs (old reports preserved as report.pre-r9.md) [R9-AN2-1,
R9-AN3-1, R9-REAN-1];
(c) three 20k re-runs with the instrument (GC s1, GC s3, mule s1, all
per-bucket as-written) and an adversarial audit that re-derived every
number from artifacts and delivered the T-7 verdict
[audits/round9-audit.md].

BUILD PROVENANCE RULE (from the round-7 audit, R7-A-1): the round-6
numbers were measured on a build that violated spec 6.1 R4(b) / 7.3(b)
-- its identity monitors never received behavioral evidence. Round-6
GC/OW numbers below are labeled [pre-fix] and are evidence about a
near-miss of the theory; the round-8 seed matrix CONFIRMED the
supersession (2.0); round-7/8/9 numbers are the compliant-build
record. Monitor-tier numbers are quoted per D5 reading; everything
else quoted below was measured reading-independent (2.5).

--------------------------------------------------------------------------
## 2. Per-mechanism evidence: what was proven, and at what cost
--------------------------------------------------------------------------

### 2.0 R7-A-1 resolved: the compliant build's kind-recovery failure is
### seed-general, reading-independent, and driven by a merge deficit
### whose anatomy round 9 established -- read first

For six rounds the spec-6 identity-monitor machinery was starved by
BUG-14, so it barely acted; every "stable ontology" number was measured
in its near-absence. Round 7 wired the channel and found the previously
cleanest GC seed (s4, 50k, formally clean in round 6) failing four
verdict clauses. Round 8 re-ran GC seeds 1-3 at 20k on the compliant
build [audits/round8-audit.md sec 2]:

| seed (arm) | ARI (r6 -> r8) | inv purity (r6 -> r8) | concepts | BASELINE | FRAGMENTATION | prediction face |
|---|---|---|---|---|---|---|
| s1 20k (pb AND strict) | 0.680 -> 0.190 | 0.859 -> 0.408 | 12 -> 17 | OK -> FAIL | OK -> FAIL | verdict OK; speed 0.824 -> 0.579 (persistence floor 0.573) |
| s2 20k (pb) | 0.582 -> 0.363 | 0.876 -> 0.609 | 11 -> 12 | OK -> FAIL | OK (eroded) | verdict FAIL -> OK; speed 0.810 -> 0.864 (undamaged) |
| s3 20k (pb) | 0.511 -> 0.258 | 0.853 -> 0.486 | 13 -> 20 | FAIL (deepens) | OK (eroded) | verdict OK; moving-tick success HALVED 0.704 -> 0.398 |
| s4 50k (pb, r7 solo) | 0.684 -> 0.226 | ~0.86 -> 0.406 | -> 16 | -> FAIL | -> FAIL | FAIL: below persistence on light AND speed (0.545 vs 0.565) |

Three findings:

(a) SEED-GENERAL. The structural face -- kind-ARI collapse against a
    flat k-means baseline (0.558-0.592 in both rounds) plus
    inverse-purity erosion (same-kind duplicate accumulation) --
    reproduces 4/4. Seed 4 was NOT an outlier. The prediction face is
    s4/50k-specific, with attenuated damage on s1 (floor-grazing) and
    s3 (moving-tick success halved) and none on s2 -- seed- and
    length-dependent, consistent with churn-split (Concept, Context)
    transform statistics needing time and volume to bite.

(b) READING-INDEPENDENT. The seed-1 strict arm fails FRAGMENTATION and
    BASELINE with EXACTLY the same numbers, because it is
    decision-identical to the per-bucket arm (2.5). R7-A-1 is a
    property of the BUG-14-FIXED BUILD acting through channels present
    under BOTH readings; the D5 ruling cannot cure it. Caveat: strict
    ran on seed 1 only; the inference to the other seeds rests on s1's
    decision-identity plus GC's short-encounter regime (chain median 2
    commits), not direct runs.

(c) MECHANISM: A MERGE DEFICIT, NOT MONITOR-FIRE CHURN -- with the
    round-9 anatomy. Probe-verified fire timing shows fires do NOT
    lead the metric declines on any 20k seed (s1 has FEWER fires than
    round 6 with windowed purity RISING; s2's lead correlation is
    -0.047 and its first degrading event is a novelty win 209 ticks
    BEFORE the first fire; s3's fires are back-loaded). The verified
    common driver is consolidation collapsing: merges fall s1 35 ->
    22, s2 40 -> 33, s3 43 -> 16 against near-flat novelty supply;
    round 6's cleanup was dominated by confusion/rollup-route merges
    (26/35, 34/40, 35/43 -- logged at Lambda 0.0 under BUG-15) that
    the compliant build largely REFUSES (round 8: zero 0.0-Lambda
    merges). Round 8 booked the hypothesis T-7: behavioral outcomes
    now lawfully inside the 8.3 merge evidence space act ANTI-POOLING
    for young same-kind duplicates. Round 9 built the refused-merge
    logging instrument and audited it. VERDICT: PARTIAL
    [audits/round9-audit.md sec 1]:

    - SIGN PROVEN ON GC, NOT GYM-GENERAL: the behavioral (transform)
      family is anti-pooling in 96.5% / 96.7% of same-kind refused
      merge tests (s1/s3); on mule only 40.9% -- there, appearance
      walls of +200..+430 nats do the separating and young
      different-individual behavior terms are typically PRO-pooling.
    - CAUSAL ON s1: the first r6-vs-compliant decision divergence is
      r6's t71 CONFUSION-route merge of fuzzit pair (5,1), which the
      compliant build refuses at t71-74 with the transform family the
      SOLE deciding anti-pooling term (+43.8..+44.4 nats) while
      feature evidence is PRO-merge (-7.99..-2.83). Everything
      downstream of t71 diverges from this one behavior-blocked
      merge. (The round-8 audit's "near-spawn" route label for this
      event was wrong; corrected by the round-9 audit.) Notably the
      same pair's transform term moved from -11.5/-14.1 (pro-merge)
      at t4 to +43.8 by t71: the behavioral wall was built by the
      first ~70 ticks of outcomes.
    - NOT THE NEWBORN-AGE MECHANISM: at the ages where one-shot
      acquisition needs the backstop most, the refusing wall is
      FEATURE evidence -- at first refusal per same-kind pair the
      deciding wall is feature or both-suffice on 42-43/43 GC pairs
      and 39/40 mule; all 20 s3 near-spawn (age-0) refusals are
      feature-decided; age-0 behavior contributes only +0..+3.3
      nats. Transform-only-deciding refusals are ABSENT below age 32
      (s1) / 1024 (s3) / 512 (mule).
    - NOT THE s3 TRIGGER: the r6 and compliant s3 decision streams
      are IDENTICAL through decision-event 2,798 and first diverge at
      t468 on a MATCH COMMITMENT flip (the licensed BUG-14
      commit-gating channel), not a merge refusal. The s3 merge
      deficit is real but downstream of a matching divergence.
    - MINORITY DECIDER OVERALL: the transform family singly decides
      only 12.8% (s1) / 8.7% (s3) / 2.9% (mule) of same-kind
      refusals; the bulk of the merge deficit stands on feature
      evidence alone.
    - PERMANENT AT ESTABLISHED AGE: on the mule T-6 stranded-child
      pair (6,12), from age ~1300 the feature family flips PRO-merge
      (-70.6 nats) while the transform family stands +160..+162 nats
      anti-pooling for the rest of the run -- the behavior wall
      permanently blocks reabsorption of a true duplicate that
      appearance evidence would merge.

    CONSEQUENCE: the round-8 mechanism wording ("noisy young (C,K)
    statistics testify different behavior") was WRONG in its age
    attribution -- young statistics are too small to decide; MATURED
    behavior statistics refuse. The merge deficit splits into two
    author-facing items: the age-monotone behavioral anti-pooling
    wall (F13) and the feature-side refusal of genuinely similar
    YOUNG same-kind duplicates plus the matching-side divergence
    channel (F14), the latter carrying the larger share.

Monitor/reassign churn remains a real seed-dependent AGGRAVATOR (s3's
serial-fire drain of a mis-attractor; mule's speed-transform
splitting), but the round-7 framing "the spec-6 machinery destabilizes
the spine" is sharpened: the compliant build destabilizes GC KIND
RECOVERY chiefly by REFUSING consolidation, with monitor churn
secondary at 20k. The individual-level spine (collapse/explosion)
holds on every compliant run (2.1).

### 2.1 Matching: individual-level spine proven on the compliant build
### (reading-independent); kind-level recovery FAILED on every seed

- [pre-fix] The ruling-#12 reserved-novelty argmax held 9-13 Concepts
  for 7 true kinds over 20k-50k ticks across all four GC seeds. No
  collapse (top Concept's share 0.71-0.76 of what a 7-kind world
  allows), no explosion (Concepts / distinct-individuals-attended
  0.001-0.002; creation falling 5.6 -> 1.0 per 1000 ticks), purity
  0.80-0.89, kind ARI 0.51-0.68 [audits/round6-audit-metrics.md sec
  1-2]. [post-fix pb, reading-independent on s1] On the compliant
  build the individual-level spine still holds -- COLLAPSE OK and
  EXPLOSION OK in all six compliant runs, creation falling every run
  -- but KIND-LEVEL recovery fails on every seed: 12-20 Concepts with
  inverse purity 0.406-0.609 and FRAGMENTATION failing or eroding
  (2.0).
- In the mule yards, matching individuates PERFECTLY in both builds:
  purity 1.000, every Concept kind-pure; [post-fix] MI chain purity
  1.000, tracking continuity intact [round7-audit.md sec 2c].
- [pre-fix] The learner beats appearance-only k-means on purity in OW
  (0.84-0.90 vs 0.32) and on ARI in OW (0.095-0.161 vs 0.043-0.070)
  and in 3 of 4 GC seeds. [post-fix pb] ALL FOUR compliant GC seeds
  now lose (ARI 0.190-0.363 vs k-means 0.558-0.592), and seed 1 loses
  identically under strict: "beats a trivial clusterer" is FAILED on
  the compliant build, reading-independently (2.0).
- Late novelty stays acquirable: a planted late-arriving kind is
  acquired the tick it appears, in every seed, even after the novelty
  prior has decayed (round-2 spinner stress, confirmed in round 6 by
  the falling-but-alive creation channel).
- [post-fix, reading-independent] Re-encounter recall at 20k is
  CLEAN: in the mule absence gym, ALL 155 re-encounters re-match with
  ZERO novelty wins (0.000 vs 0.045 pre-fix), and creation in the
  last quarter is 0.000 [R7-MU-2]. Round 8: the strict arm reproduces
  the IDENTICAL novelty tick list -- re-encounter recall does not
  depend on the D5 reading [round8-audit.md sec 1]. Attribution
  honesty: the matching argmax formula is UNCHANGED -- the cure runs
  through licensed downstream channels (outcome-aware merge evidence,
  terminal-wealth gating, early fires reshaping the glider Concepts
  before the burst epoch). The spec-4.3 count-ladder swing term
  identified in round 6 (3.3(b)) is still in the formula; this world
  no longer presents the configuration that triggered it. Defused,
  not refuted.

### 2.2 Acquisition: proven at the concept tier where its premises
### hold; monitor-fed re-arbitration live under per-bucket, with new faces

- Acquisition-by-comparison works exactly as ruled in both builds:
  every Concept is born by the novelty hypothesis winning the match
  argmax; creation rates FALL in every complete run; fold-in births
  plus the merge backstop keep duplicates transient in GC ([pre-fix]
  35-59 merges per run, concept count stable). Individuals correctly
  never merge across kinds at the concept tier. [post-fix] The merge
  backstop itself is where the compliant build's damage concentrates
  -- see 2.0(c) and F13/F14.
- [post-fix pb] The identity-monitor machinery is live END-TO-END for
  the first time: accumulation across ticks (MI: 249/265 monitors
  accrue events on more than one tick; pre-fix: 0), supply growing
  with chain length (MI mean events per monitor 10.1 -> 175.0 across
  commit-length buckets; corr 0.709), fires (MI 56, mule 36, falling
  over time in both), re-arbitrations with real structure scoring
  (MI 17 retain / 27 reassign / 12 bifurcate), bifurcations
  materializing shadow Concepts, merges re-absorbing children
  [round7-audit.md sec 1-2]. ALL of it specific to the per-bucket D5
  reading: the strict arm is inert (supply hard-capped at 13, 4
  transient fires, the round-6 spine reproduced exactly) (2.5, 3.4).
- [post-fix] Duplicate residue in mule shrank and lost mass: 2.92 live
  Concepts per individual (pre-fix 3.08), with commit concentration
  way up (glider top-Concept share 0.883 vs 0.380) [R7-MU-3]. Round-9
  individual-grain census: 95% of mule same-kind merge refusals are
  CORRECT separations of distinct individuals; true same-individual
  duplicates reduce to 2 pairs -- one of them the permanently
  behavior-walled T-6 child (2.0(c)).
- [post-fix] New faces of the machinery, captured not fixed (directive
  5): bifurcate-then-reabsorb churn (T-6) and stranded zero-commit
  live Concepts -- see 3.4(iv) and F11.

### 2.3 Prediction: mechanism demonstrated at 20k; the headline "beats
### persistence everywhere" did not survive the compliant build, and
### round 9's coverage-aware verdicts retired two artifact rows

- [pre-fix] Final-quarter prediction success 0.90-0.94 (GC, all
  seeds), 0.968-0.975 (OW observed span), 0.897-0.909 (MI), 0.824
  (mule, whose curl channel is ambiguous BY DESIGN). Channel-matched
  persistence was beaten in EVERY run where it existed -- GC 4/4
  (learner 0.875-0.914 vs 0.652-0.789), mule 3 channels won / 0 lost,
  MI 3/0.
- [post-fix pb] At 20k: GC seeds 1-3 still beat channel-matched
  persistence (won 2 / lost 0 / tied 1 on every seed; final-quarter
  success 0.934-0.956, re-verified under the round-9 clauses with all
  moving channels emitted on s1/s3) -- prediction-at-20k HELD on the
  compliant build. The damage sits at 50k (s4 below persistence on
  light and speed [old-clause dir]) and in the mule yards:
  - mule pb: PREDICTION FAIL -- speed emitted-but-losing (0.916 vs
    persistence 0.943) AND, under the round-9 coverage clause, hx
    DIED after Q1 (emitted [12,0,0,0] by quarter).
  - mule strict: PREDICTION FAIL (the round-8 "OK" was the AN-3
    artifact, now retired): speed emission DIES after Q1 (3,507
    emissions in ticks 1-5000, ZERO after; pb emitted 18,746 across
    the run) and hx DIED ([11,0,0,0]). Neither reading yields a
    healthy mule speed channel.
  - Emission death is NOT strict-only and NOT moving-only: mule
    shape/size channels also die after Q1 in BOTH arms
    ([~3520,0,0,0]); they are non-moving, hence verdict-neutral by
    design, but the phenomenon is arm-independent
    [audits/round9-audit.md sec 2].
  - MI strict: PREDICTION still OK but hy DIED ([15,0,0,0]) -- quote
    as 2 wins / 1 dead channel, not 3/0/0. MI per-bucket
    (r7-mi-20k-s1) is an [old-clause] dir; its 3/0 row has not been
    re-checked for emission coverage.
- Suspected common mechanism for the regressions: monitor-driven
  churn splitting the per-(Concept, Context) transform statistics.
  Seed matrices required before any structural claim.
- Bold prediction dominates as designed in every build: stored
  (Concept, Context)-keyed transforms carry 93-100% of resolved
  emissions late in training; the persistence fallback rung nearly
  disappears; the six-rung ladder degrades gracefully (OW, with its
  churn, leans on persistence more -- honestly reflecting a weaker
  ontology there).

### 2.4 Protocol result worth stating as a result

The theory's no-tuned-thresholds claim survived contact through all
nine rounds: no build contains a tuned constant introduced to make a
metric pass; the constants ledger of the spec plus recorded
smallest-fillings sufficed for everything above. Where behavior was
bad, it was captured (Section 3), not tuned away. The round-9
instrument round introduced no domain constants either (the 0.05 in
the UNUSABILITY clause is the standard significance convention of the
exact Poisson-rate test). The one open question of this kind is a
READING, not a constant: D5/R7-G-1 (Section 3.4, F10).

### 2.5 The D5 two-reading comparison and the final headline-claim table

Spec 6.1 R4(b)'s dedup sentence admits two readings (D5 = R7-G-1 =
F10): STRICT (at most ~2 monitor increments per transform type per
encounter) and PER-BUCKET (one increment per distinguishably-new shape
of miss). Round 8 ran identical seeds under both, gate-certified as
faithful readings. The measured comparison [round8-audit.md sec 1;
prediction rows updated per the round-9 re-analysis]:

| regime / run | quantity | per-bucket | strict |
|---|---|---|---|
| GC s1 20k (short encounters; the controlled pair) | all structural decisions + commitments | 16,105 decisions; 119,918 commitments | IDENTICAL -- decision-identity proven at event grain; every verdict identical |
| MI s1 20k (immortal encounters) | behavior evidence events | 22,802; grows with chain length (corr 0.709; max 974/monitor) | 711; hard cap 13/monitor; FLAT vs length |
| MI s1 20k | fires / bifurcations | 56 / 12 -- the only live end-to-end ruling-#13 run | 4 transient / 1; spine reverts to the round-6 row EXACTLY |
| mule s1 20k | fires / bifurcations | 36 / 12 | 13 / 4 |
| mule s1 20k | re-encounter recall | novelty ticks [1 x8, 20, 126, 501]; 0 wins after t1000 | IDENTICAL tick list |
| mule s1 20k | speed channel | emitted, below persistence (0.916 vs 0.943); hx DIED both arms | emission DIES after Q1; PREDICTION FAIL under the round-9 coverage clause (the round-8 "OK" retired as AN-3 artifact) |

The GC decision-identity empirically CONFIRMS the decision sheet's
encounter-boundary analysis: where encounters are short (GC chain
median 2 commits) the readings coincide; where encounters never end
(the mule yards) supply diverges by an order of magnitude -- evidence
that the real open item is the ENCOUNTER BOUNDARY (D5 option (c)), not
the grammatical choice between the poles.

FINAL HEADLINE-CLAIM TABLE, keyed to the D5 ruling. Compliant-build
evidence only (round-6 GC/OW rows superseded per R7-A-1, confirmed by
2.0); "same" = measured reading-independent [round8-audit.md sec 3;
round9-audit.md]:

| mechanism / claim | PER-BUCKET column | STRICT column | does D5 select? |
|---|---|---|---|
| MATCHING: individual-level spine (no collapse, no explosion) | PROVEN: all 6 compliant runs; creation falls every run | same (GC s1 identical; MI = round-6 spine; mule 10 eff / 12 individuals) | no |
| MATCHING: kind-level recovery (beats k-means; stable inverse purity) | FAILED 4/4 GC seeds (ARI 0.190-0.363 vs 0.558-0.592; inv purity 0.406-0.609); round-9 anatomy: feature-side young-duplicate refusals dominant, behavioral age-wall pivotal on s1, matching flip on s3 | FAILED identically on s1 (decision-identity); s2-s4 by regime argument, not direct runs | NO -- reading-independent (2.0); the ruling cannot rescue it |
| MATCHING: resampling-world cost (OW linear scan) | FAILED as written [pre-fix; OW not re-run post-fix] | untested | no (cost structure untouched by dedup) |
| ACQUISITION: reserved-mass comparison (creation falls; late novelty acquired; re-encounter recall) | PROVEN (mule re-encounter novelty 0 after t1000) | same (identical novelty tick lists) | no |
| ACQUISITION: context tier | DISPROVEN as written (43-79 eff contexts / 4 labels; detector fires not falling -- now statistically confirmed under the round-9 clause; night-motion cost stands) | same (context streams identical; the switch does not touch the tier) | no |
| PREDICTION: beats channel-matched persistence at 20k | PROVEN GC s1-s3 (2/0/1 each; 0.934-0.956) + MI 3/0 [old-clause coverage]; mule FAIL (speed losing + hx dead) | same GC s1; MI 2 wins / 1 dead (hy); mule FAIL (speed + hx dead) | weakly -- neither column is clean on mule |
| PREDICTION: long-horizon (50k) | FAILED on s4 (below persistence on light+speed, late-emerging) [old-clause dir] | UNTESTED -- the one materially open cell | unknown until a strict 50k run |
| MONITORS: supply reaches the boundary; ruling-#13 machinery runs | PROVEN LIVE, at cost (fires ~200x alpha budget as misfit alarms; T-6 reabsorb churn 9/12) | INERT (supply capped 13-19, flat; no realizable accumulation path) | YES -- the one row D5 genuinely selects, and only in long-encounter regimes |
| MONITORS: ruling-#13 certification | NOT CERTIFIED, NOT REFUTED (premise/signal disjunction) | same disjunction, plus no accumulation path | no -- blocker is reading-independent |

READING FOR THE AUTHOR: the D5 ruling selects the monitor tier's
character in long-encounter regimes -- live-but-churning (per-bucket)
vs quiet-but-inert (strict) -- and NOTHING else on current evidence.
Both columns carry the same GC kind-recovery failure, the same
context-tier failure, the same OW cost wall, and the same ruling-#13
blockers.

--------------------------------------------------------------------------
## 3. DISPROVEN or gapped in the theory as written
--------------------------------------------------------------------------

Each item below is a measured failure of the theory AS WRITTEN, with
the evidence chain. Per directive 5 none was fixed by design in the
headline runs; where rounds 3-5 prototyped a cure, that prototype is
flagged in Section 4 as an experiment invention that demonstrated
sufficiency, not as theory.

### 3.1 The context-acquisition wall (A-2): a second Context cannot be
### born when situations share their spatial signature

Evidence chain: In round 1-2, GC locked at ONE effective Context for 4
situation types (context ARI 0.000) across all seeds. The driving
quantity was identified and measured: the incumbent Context's match
score grows O(members^2 x relation-types) per snapshot through the
pairwise relation-value sum (+172 to +280 nats measured), while the
reserved context-novelty hypothesis scores a constant log p_new (-5 to
-9 nats). Day and night share the same creatures at the same distances,
so the discriminating evidence (light, and phase-dependent motion)
never outweighs the wall of shared relational evidence; the context
monitor cannot cure it because, as written (spec 4.2), firing only
reopens the same argmax, which re-elects the same incumbent. Round 6
reproduced this deliberately as the headline baseline in all 7 GC/OW
runs: every heavy GC context is a day/night blob (e.g. one context
with 965 day / 154 night commits; another 936/296), context ARI vs
situation types 0.012-0.017 (GC) and 0.000-0.027 (OW), and context-
monitor fires stay flat-to-rising (GC s1 1212 fires over 20k, s4 3780
over 50k, each reopening and re-electing the blob) [round6-audit-
metrics.md sec 2(4); round6-audit-mechanism.md items 3-4]. [post-fix]
The wall persists on the compliant build: GC s4 solo grew 79 contexts
with detector fires 112/window not falling [R7-TF7-3]; under the
round-9 statistical clause the "detector fires not demonstrably
falling" verdict is confirmed at full power on every re-analyzed run
(e.g. GC s3 343 early-quarter vs 440 late-quarter fires, p 1.000).

Measured cost, on the author's own criterion (directive 6): the pooled
tier loses 0.17-0.31 absolute prediction success on night motion for
phase-dependent kinds -- GC speed, final quarter, night vs day: s1
0.582 vs 0.892; s2 0.693 vs 0.858; s3 0.676 vs 0.900; s4 0.595 vs
0.901. The worst kind (burrower, night-mover) sits AT OR BELOW the
persistence fallback (0.507 vs persistence 0.565 in s4): the pooled
tier prices the night-mover at "nothing changes". The phase-INDEPENDENT
patroller control loses NOTHING (night speed 0.965-1.000), and all
non-motion channels are phase-flat -- the loss is specific to exactly
the regime-dependent dynamics a Context exists to capture. Failed night
predictions cluster on a learnable mode (82-87% of failures lie nearer
the true night-mode median than the emitted prediction): a
phase-conditioned transform had a consistent target; the theory as
written cannot key one. The loss is stable to 50k ticks -- length does
not heal it. Same shape in OW: heading channels for phase-dependent
kinds collapse under the pooled tier (hatchery 0.263-0.292 vs pond
0.935-0.974) [round6-audit-metrics.md sec 4].

Verdict: the context tier as written is DISPROVEN on the directive-6
criterion at this scale (build-robust and reading-independent). The
birth MECHANISM is not defective in general -- the prototype (Section
4, item F1) proved the comparison machinery can acquire day/night
within ~300 ticks when shared evidence cancels -- but the theory as
written gives context birth no route around the shared-evidence wall
and no scene-level discriminating term.

### 3.2 Context consolidation absent: the other face of the same gap

The spec itself declares Contexts "currently have no merge machinery"
(spec Section 13 open item). Round 6 measured what that costs, and it
is TWO-FACED depending on world character:

- GC (returning member sets): contexts spawn indefinitely -- 33-44
  contexts for 4 situation types at 20k-50k [pre-fix]; 79 at 50k
  [post-fix]; birth windows do NOT fall; zero merges; re-match
  consistency falls to 0.176-0.56.
- OW (episodic scene cuts): SERIAL BLOB MONOPOLY -- only 1-3 contexts
  ever born (births exactly at episode cuts), each new one taking over
  ALL commits while its predecessor never matches again; purity ~0.2
  with all 6 situation types pooled into whichever blob currently
  reigns. The high re-match consistency there (0.93-1.00) is trivial
  under monopoly and must not be read as context recall working
  [round6-audit-mechanism.md item 4].

Both faces are the same as-written gap: no consolidation machinery and
no discriminating term, so the tier either accretes blobs or serially
re-locks. (For history: the round-3 OW context EXPLOSION -- 392-397
contexts -- was caused by the prototype birth route running without a
merge backstop; as-written OW does not explode, it serially re-locks.
The prototype episode is evidence that birth machinery without
consolidation machinery is unstable, i.e. the two must be ruled on
together.)

### 3.3 The reserved-mass / prior family

The construction that fills ruling #12's reserved comparison (decayed
Good-Turing novelty mass; tempered, floored, per-Context-localized
incumbent priors) produced a family of related pathologies:

(a) RE-ENCOUNTER RECALL (round-5 finding, D3; REVISED round 6;
    RESOLVED IN PRACTICE round 7). In the mule absence gym at 1500
    ticks, a returning, well-known individual LOST the match to
    novelty -- a fresh Concept per re-encounter -- which collides with
    the tex's forgetting commitment (decay reduces EFFECTIVE evidence,
    raw counts and learned means never decay -- savings on
    re-encounter is the point). The round-5 diagnosis blamed prior
    starvation under the localization floor. The round-6 instrumented
    replay OVERTURNED that diagnosis: incumbent priors were HEALTHY
    (-2.6 to -4.0 nats) at every failed re-encounter -- the dominant
    term was the count ladder, see (b). [post-fix] At 20k on the
    compliant build the churn is GONE outright (0/155 re-encounter
    novelty wins). The author decision D3 has been re-framed
    accordingly on the decision sheet: no longer "how should priors
    treat absence" but (1) rule on the spec-4.3 count-ladder term and
    (2) same-individual duplicate consolidation (a D1-family
    comparison question) [author-decision-sheet.md D3 revision block].

(b) THE MULTIPLICITY-LADDER CHARGE ON POOLED CONCEPTS (round-6
    decomposition; T-5). An instrumented replay of the [pre-fix] mule
    run, decision-identical to the headline, decomposed every one of
    its 7 re-encounter novelty wins. The incumbent's prior was HEALTHY
    in all 7. The dominant term is the spec 4.3 count-ladder: when a
    Concept serves all six gliders, its expected-multiplicity
    criteriality saturates (~0.996), and a LONE returning instance
    pays -4.9 to -6.3 nats for the absent co-instances -- while
    well-ordered group re-encounters earn +1.8 to +6.0 from the same
    term. A +/-6-nat swing keyed to anchoring order and attendance
    composition, plus per-tick ambiguity likelihood, plus loss of the
    tracking continuation, plus a transient novelty-prior ratchet.
    Proof the wins were assignment churn, not discovery: 4 of the 7
    newborns were merged BACK into the incumbent the SAME TICK they
    were born [round6-audit-mechanism.md item 5]. [post-fix] STATUS:
    DEFUSED, NOT REFUTED. The formula is unchanged; the post-fix
    ontology (gliders reshaped early by live monitors) simply no
    longer presents the triggering configuration. The term remains an
    author-ruling item (F4).

(c) ABSENCE CLOCKS (D2). Every expected-but-absent term and every base
    rate needs a denominator: out of how many opportunities? The
    theory prices absence against the GLOBAL experience clock, so a
    structure that loses a few matches has its base rates sag
    (numerator frozen, denominator ticking), inflating its absence
    penalties, losing it more matches. Measured: the night context's
    relation score fell +7 -> -22 nats over 800 ticks with NOTHING
    about the night changing [R5-R1-7 probe decomposition]. Note the
    tex already refuses to conflate absence-of-observation with
    observation-of-absence at the NUMERATOR (occlusion is not scored
    as absence); this is the same principle unaddressed at the
    DENOMINATOR.

(d) ABSORPTION (round 3, conditional). Localized priors are
    rich-get-richer: broad-edged attractor Concepts absorb starved
    views; wrong-kind commits climbed to ~29% late-run with purity
    falling 0.974 -> 0.849 in the affected OW runs, and contaminated
    stores then flip the merge test into cross-kind merges. Measured
    on the pre-remediation build; magnitude on later builds not
    re-measured (the round-6 OW runs truncated first) -- carried as
    conditional.

(e) LOCALIZATION HORIZON. Per-Context prior masses decay on the shared
    global attendance clock, so a Context inactive for ~100 events
    loses ALL its local mass -- cross-tenure in-context recall is
    unprotected as written. (In the single-context mule runs this
    never bites; it remains a real property of the construction for
    multi-context worlds.)

### 3.4 Ruling-#13 certification: STILL NOT CERTIFIED, STILL NOT
### REFUTED -- the channel is live under the per-bucket reading, but
### premise and signal never co-occur, and the monitor tier's
### character is exactly what the D5 ruling selects (measured, 2.5)

THE BUG-14 STORY (what was miswired, what changed). Ruling #13 defines
the monitor's evidence as accumulated per-instance PREDICTION evidence;
spec 6.1 R4(b) and 7.3(b) route transform-outcome (behavioral) events
into the identity monitor. For six rounds the build never made that
connection: prediction resolution updated transform statistics but fed
the monitors ONLY feature and absence evidence, so the certification
instrument ran 40,000 combined MI ticks with ZERO fires while the gym
supplied ~0.5-1.6 nats/tick of sub-kind signal -- and the round-6
"monitor evidence channel starves" finding was measured on that
miswired build. Round 7 wired the channel exactly as written: at
prediction resolution, every resolved channel whose semantic type has a
transform on the COMMITTED concept view scores the observed outcome
against that committed transform (the same quantity re-arbitration
scores with); instance records now carry the same tick's resolved
outcomes, so re-arbitration, shadows, and bifurcation materialization
are outcome-aware; types with no committed transform are acquisition
evidence, not identity evidence (skip recorded R7-F-3). Dedup follows
spec R4(b): first resolution per type, plus outcome-change events keyed
by delta bucket; dwell on a constant outcome scores exactly once (the
spec's rolling-dog anchor) [R7-F-1..3; round7-audit.md sec 1].

WHAT THE LIVE CHANNEL SHOWS [post-fix pb, r7-mi-20k-s1 /
r7-mule-20k-s1; all numbers audit-re-derived from certified
pure-logging probe twins]: supply now GROWS with chain length (MI mean
events per monitor 10.1 for short chains -> 175.0 for 1000+-commit
chains; pre-fix: frozen at 3-7 regardless of length); monitors
accumulate across ticks (MI 249/265; pre-fix 0); 39 of 117 MI glider
chains crossed the unlowered boundary 6.908; 56 fires -> 56
re-arbitrations (17 retain / 27 reassign / 12 bifurcate), 11 merges,
fires front-loaded and falling. The machinery downstream of firing --
bifurcation shadows, reassignment, child re-absorption -- ran live for
the first time. BUG-14's first-order consequence is cured.

WHY CERTIFICATION STILL FAILS TO BE REACHED -- four reasons, each
measured:

(i) THE PREMISE STILL NEVER FORMS IN THE INSTRUMENT GYM. MI
    individuates from tick 1 (8 novelty wins, one per individual; a
    9th merged back at t17); every live Concept at dump is
    sub-kind-pure with top-individual share 1.000. The one mixed
    Concept the run ever held did NOT come from pooled acquisition --
    it was a cw individual's home, drained by two bifurcations, then
    colonized by a ccw individual's chains through seven
    monitor-driven REASSIGNMENTS, and finally absorbed into the ccw
    Concept. End state: clean, per-individual. T-3 stands.

(ii) PREMISE AND SIGNAL NEVER CO-OCCUR (the sharpened form of T-3).
    Post-fix mule now PARTIALLY FORMS the pooled premise -- five live
    glider Concepts each span cw AND ccw individuals -- but mule's
    curl is per-tick ambiguous BY DESIGN, so no behavioral signal
    exists there to split them with. MI has the clean curl signal but
    individuates from tick 1, so nothing pooled exists to split. No
    available run supplies premise AND signal simultaneously; the
    certification scenario is structurally out of reach as written,
    without either abstraction-tier pooling (out of scope) or an
    author-ruled route by which simultaneous same-kind first
    encounters pool (F5).

(iii) THE READING DEPENDENCE IS NOW MEASURED (D5/R7-G-1/F10). Spec
    6.1 R4(b)'s "at most one further increment per type when the
    outcome CHANGES to a delta bucket not already scored this
    encounter" admits two readings: a strict cap (max 2 increments
    per type per encounter) or one increment per distinct unscored
    bucket (the implemented reading, following a gate-passed
    context-tier precedent). ~98% of the entire post-fix monitor
    supply flows through the per-bucket keys the strict reading would
    forbid (MI 22,400 of 22,802 behavior events; mule 43,767 of
    44,640). Round 8 MEASURED both readings on identical seeds (2.5):
    under strict the supply reverts as predicted (MI 711 events, hard
    cap 13 per monitor, flat vs chain length; 4 transient fires whose
    spine self-reverts to the round-6 row exactly), while on
    short-encounter GC the two readings are decision-identical.
    D5/R7-G-1 remains the BLOCKING author decision, now with a
    measured column for each reading and the encounter boundary
    (option (c)) indicated as the real open item [tex-gate-round7.md;
    round8-audit.md sec 1, 3; author-decision-sheet.md D5].

(iv) WOULD A TRUE SUB-KIND CHILD SURVIVE? (T-6). 9 of 12 MI
    bifurcation children were merge-absorbed, most at the NEXT
    500-tick episode boundary -- two with Lambda IDENTICALLY 0.0
    (a child born mid-chain holds zero folded instance records, so
    the split-vs-pooled comparison cancels to 0 < theta_m and absorbs
    it mechanically), the rest at Lambda -2 to -83: the 6.3
    re-arbitration said SPLIT while the 8.3 merge test said
    INDISTINGUISHABLE about the same structures. In these runs every
    absorbed child was same-sub-kind as its parent, so absorption was
    arguably correct; but the absorbing mechanism is sub-kind-blind,
    so certification cannot assume a genuine cw/ccw child would fare
    better. UNTESTED -- with one round-9 sharpening: the ONE child
    that escaped absorption (mule pair (6,12)) is now known to be
    protected by the T-7 behavioral wall (+160 nats anti-pooling vs
    feature -70 pro-merge) -- i.e. the same term that blocks wanted
    consolidation is what preserves an (unwanted) child. Every step
    follows the spec as written -- a theory followup, not a bug
    [round7-audit.md sec 2b(iv), 5; round9-audit.md sec 1d].

HONESTY NOTE ON FIRE COUNTS: the fires are model-misfit alarms, not
identity errors. At alpha = 1e-3 per chain, 265 MI chains should
produce well under one lifetime fire if the committed model were an
adequate null; observed 56, ALL on correctly bound chains (chain purity
1.000). Spec 6.2 scopes its guarantee to "committed model adequate";
young transforms and curl multimodality are not adequate, so the
e-process correctly detects MODEL misfit. Fire counts must never be
read as identity-error counts; the retain/reassign verdicts are doing
real disposal work (44 of 56).

### 3.5 Unbounded structure growth: the consolidation gaps beyond
### contexts, with the cost attributed

(a) TRANSFORM RIVAL ACCUMULATION (T-1). The spec acquires the observed
    transform alongside at every failed channel resolution, and
    nothing ever merges or retires transforms. On a wide-unimodal
    channel this runs forever: the mule runs accumulated ~39-40k
    transforms on ~11-13 live Concepts, acquiring ~2 per tick FLAT to
    the end in BOTH builds (post-fix: 39,156 entries, ~2070 per 1k
    forever); MI 29,454; GC rising. This is the transform-tier sibling
    of the context tier's missing consolidation machinery
    [round6-audit-mechanism.md T-1; R7-MU-6(b)]. The round-9 mule
    re-run put a wall-clock number on it: throughput 27.75 -> 3.35
    t/s over 20k ticks with 39,156 live transforms at dump
    [R9-RUN-MULE1-1].

(b) THE COST IS ARCHITECTURAL (TF-7 RESOLVED, round 7). Round 6 left
    the GC s4 wall-cost anomaly unresolved (quadratic wall growth with
    FLAT matching candidates, confounded by box contention). Round 7
    added per-window structure-mass and wall-cost instrumentation
    (proven pure-logging by a byte-identical twin run) and re-ran GC
    seed 4 at 50k SOLO on an idle box. Result: throughput 189.0 ->
    14.2 ticks/s, a 13.3x decay WITHOUT contention, per-window wall
    growing ~linearly (i.e. ~quadratic cumulative), while matching
    candidates stayed flat (14.8 -> 22.0 mean). The linear candidate
    scan is NOT the cost; the structure-proportional paths are. The
    structure-mass rows over the run: live transforms 89 -> 8,861;
    relationship nodes 645 -> 11,915; timeline entries 538 -> 33,282;
    live contexts 9 -> 79; live concepts 9 -> 16 (flat). VERDICT: the
    wall-cost decay is ARCHITECTURAL -- the as-written cost of
    unconsolidated cumulative structure -- with round-6 box contention
    explaining only the severity (floor 2.0 t/s contended vs 11.4
    solo). SCOPE LIMIT (audit): the attribution is FAMILY-LEVEL only.
    All cumulative masses are mutually collinear (wall also correlates
    0.838 with the bare window index), and the solo run decays 13.3x
    while ending at 8,861 transforms where round-6 s4 had 20,144 -- so
    "transform growth dominates" is NOT established; the honest claim
    is unconsolidated structure IN AGGREGATE (transforms + contexts +
    timeline + relationship ledger). Finer attribution needs per-phase
    timing [R7-TF7-1..3; round7-audit.md sec 4].

(c) MATCHING COST IN RESAMPLING WORLDS (A-6). In OW, where new
    individuals arrive forever and kind recovery belongs to the
    out-of-scope abstraction tier, nothing bounds the number of live
    Concepts: candidates scored per commit grew 41 -> 422 and 56 ->
    493 (linear in live Concepts, 414-496 at truncation), throughput
    fell below 1 tick/s, and NO OW run finished 20k ticks inside the
    3-hour cap [pre-fix] -- the mission's "matching cost explodes"
    failure face, scoped to this world class (GC candidates stay flat
    at 13-24 through 50k in both builds). Matching MECHANICS are not
    disproven here; matching-AT-SCALE is unproven because the theory
    as written gives it no sublinear path and no abstraction tier was
    in scope.

### 3.6 Smaller captured items, and the instrument ledger at close

- Kind-level clustering is seed-fragile [pre-fix]: GC beat appearance
  k-means 3/4 seeds; NO GC seed passed all pre-registered verdict
  clauses -- each seed failed a DIFFERENT one. [post-fix] The round-6
  fallback sentence "the full-mission single-run claim rests on GC s4
  alone" is DEAD: the compliant build fails kind recovery on ALL FOUR
  GC seeds, reading-independently (2.0). The honest current headline:
  individual-level spine and prediction-at-20k hold on the compliant
  build; kind-level recovery fails everywhere; context tier failing in
  ALL seeds in both builds.
- Stranded structure faces (no-consolidation family): bifurcation can
  strand a live zero-commit Concept that nothing retires (MI c12,
  mule c21) [round7-audit.md sec 5].
- IMPLEMENTATION-DEFECT LEDGER AT CLOSE (nine rounds): BUG-1 through
  BUG-16 all FIXED or CLOSED (full ledger in registry.md); no
  learner-code bug open. The round-9 merge-test instrument is proven
  pure at 20k scale (residual event stream, truth, and ontology
  byte-identical to the reference runs on all three round-9 runs;
  family decompositions sum to Lambda on all 32,656 non-deferred
  events) [round9-audit.md provenance block].
- ANALYSIS-INSTRUMENT LEDGER AT CLOSE: AN-1 DISCHARGED (round 7,
  structure-mass/wall-cost reporting, pure-logging proven). AN-2 and
  AN-3 FIXED in round 9 (R9-AN2-1: exact Poisson-rate UNUSABILITY
  fire clause with power guard; R9-AN3-1: emission-coverage-aware
  PREDICTION verdict) and verified by the round-9 audit (every quoted
  p-value and coverage vector reproduced exactly by independent
  recomputation). The re-analysis honestly flipped four round-8
  verdict rows [R9-REAN-1]: MI-strict UNUSABILITY FAIL -> OK (the
  AN-2 artifact retired); mule-strict PREDICTION OK -> FAIL (speed
  and hx DIED); MI-strict PREDICTION still OK but hy DIED (quote as
  2 wins / 1 dead); mule-strict UNUSABILITY OK -> FAIL (detector
  fires flat at full power). OPEN, minor: AN-2b -- the AN-2 power
  guard is ineffective at the margin (the clause can FAIL on 5-6
  total fires where no reachable outcome could pass; correct guard:
  require P(X <= 1) < 0.05, i.e. n >= 7 at equal exposures). No
  verdict quoted in this report rests on a sub-7-fire monitor clause
  alone (the one instance, r9 GC s1's monitor sub-clause at 5 fires,
  is independently forced by its detector clause at n = 944). Also
  open: the clause-version comparability caveat and the four
  [old-clause] dirs (header of this report) [round9-audit.md sec 2].

--------------------------------------------------------------------------
## 4. Follow-up items for the theory (numbered, for rulings)
--------------------------------------------------------------------------

Items F1-F14. Where a prototype exists it is marked PROTOTYPE NOTE and
must be read as an EXPERIMENT INVENTION THAT DEMONSTRATED SUFFICIENCY
-- evidence that a mechanism of that shape can work, never as theory
already made. D1-D5 refer to author-decision-sheet.md (D3 as revised by
the round-6 evidence block on that sheet; D5 = R7-G-1 = F10, carrying
the round-8 measured comparison). The sheet blocks further large runs.

Index of theory-followup tags (T-numbers) used across the audits:
T-1 transform rival accumulation -> F7. T-2 monitor accumulation
starvation under persistent tracking -> resolved into the D5
measurement, F6/F10. T-3 pooled premise never forms -> F5. T-4 context
tier as written -> F1/F2. T-5 count-ladder re-encounter charge -> F4
(defused, not refuted). T-6 bifurcate-then-reabsorb -> F11. T-7
behavioral anti-pooling in the merge test -> F13 (round-9 verdict
PARTIAL) + F14 (the feature-side remainder).

F1. HOW IS A CONTEXT BORN WHEN SITUATIONS SHARE THEIR SPATIAL
    SIGNATURE? (the A-2 wall, 3.1)
    Question: does context birth get (a) a cancellation-of-shared-
    evidence route (the comparison that creates a context should not
    have to outscore evidence both hypotheses explain equally), and
    (b) a scene-level discriminating term (some channel of the scene
    itself, e.g. ambient light, visible to context comparison)?
    Evidence: 3.1's chain -- the +172..+280-nat wall vs constant
    log p_new; the 0.17-0.31 night-motion cost; stability to 50k.
    PROTOTYPE NOTE: the round-3 F1-A mechanism (porting the concept
    tier's Section-6 monitor-bifurcation machinery to the context
    tier, so shared evidence cancels pointwise in the birth decision,
    plus scene-level channels as context-scoped value edges) acquired
    day/night within ~300 ticks in ALL GC seeds, with the incumbent's
    27-42-nat wall measurably absent from the monitor's accumulation.
    Three of four independent blind designers converged on this
    family. It is an invention: the tex has neither context-tier
    monitors-as-birth-route nor scene-level edges.

F2. WHAT CONSOLIDATES THE CONTEXT TIER? (3.2; author decision D1)
    Question: what merge/consolidation discipline do Contexts get, and
    -- D1's specific question -- when is it legitimate to merge two
    Contexts, given that summing sculpted-summary evidence over
    channels lets massive agreement outvote a single load-bearing
    disagreement (the same wall as F1, reappearing inside merge)?
    The D1 options on the sheet: (i) retained instances for contexts
    (the concept tier's working precedent, but it weakens the tex's
    lossy-reconstruction asymmetry), (ii) decorrelate the merge
    evidence (correlated channels share one vote -- reuses the
    theory's own correlation-weighting idea), (iii) honor the birth
    certificate (monitor-born contexts count their certified residual
    evidence against pooling).
    Evidence: GC indefinite spawning vs OW serial monopoly (3.2); and
    from the prototype side, the round-4/5 record that a naive
    evidence-ratio backstop OVER-merges (it re-absorbed the night
    context at its first deferred test, in 2 of 3 seeds).
    PROTOTYPE NOTE: the context-merge backstop + its fresh-evidence /
    dead-zone support rules (rounds 4-5) demonstrated that a backstop
    can halve OW's live contexts; its over-merge failure is exactly
    D1's subject matter.

F3. WHAT CLOCK IS ABSENCE PRICED AGAINST? (3.3(c); author decision D2)
    Question: what counts as an opportunity-to-have-been-observed in
    base-rate denominators and expected-but-absent terms? The sheet's
    options: (a) all experience (current -- measured starvation loop),
    (b) attended opportunities (a structure's denominator ticks only
    when it was genuinely testable -- the denominator-side twin of the
    tex's existing occlusion commitment; Claude's read), (c)
    within-tenure clocks (degenerates toward the rejected value-only
    scoring family).
    Evidence: the +7 -> -22-nat starvation decomposition (3.3(c)).

F4. WHAT DOES THE MULTIPLICITY LADDER CHARGE A LONE RETURNEE? (3.3(a),
    (b); author decision D3 AS REVISED on the sheet)
    Question, per the revised D3: (1) is the spec 4.3 count-ladder
    meant to charge a lone re-encountered instance -5 to -6 nats for
    the absence of its usual companions -- i.e. should multiplicity
    evidence be conditioned on attendance composition, or bounded like
    priors? (2) what consolidates same-individual duplicate Concepts
    (a D1-family comparison question)? The original prior-starvation
    framing is retained on the sheet for the record only: the round-6
    decomposition showed incumbent priors healthy at every failure,
    and the round-7 compliant build shows zero re-encounter churn at
    20k -- the ladder term is DEFUSED in that world but unchanged in
    the formula, so the ruling is still owed.
    Evidence: 3.3(a),(b); per-win decomposition table in
    audits/round6-audit-mechanism.md item 5; R7-MU-2.

F5. WHEN DO TWO STRUCTURES FOR ONE KIND POOL? (3.4(i),(ii))
    Question: simultaneous same-kind first encounters individuate
    (each wins novelty in the same snapshot), and the retained-record
    merge comparison then correctly refuses to pool resolvable
    individuals -- forever. Is per-individual granularity the INTENDED
    resting state of the concept tier (with pooling deferred entirely
    to abstraction), or does the theory want a pooling route at the
    concept tier? Round 7 sharpened the stakes: certification of
    ruling #13 requires a pooled premise to CO-OCCUR with a separable
    behavioral signal, and no as-written run can produce both at once
    (3.4(ii)). This interlocks with the F2-closure ruling and with
    A-6: if pooling is abstraction's job, then ruling-#13
    certification and resampling-world cost (F8) both WAIT on the
    abstraction tier. Round 9 adds the individual-grain census: 95%
    of mule same-kind merge refusals are correct per-individual
    separations -- the refusing machinery is doing exactly what
    per-individual granularity implies.
    Evidence: MI 8 concepts = 8 individuals, zero cross-individual
    merges; post-fix mule pools partially but signal-free (3.4(ii));
    R9-RUN-MULE1-4.

F6. WHAT MAY A MONITOR ACCUMULATE WITHIN ONE ENCOUNTER? (3.4(iii);
    the subject matter of D5/F10)
    Question: ruling #13 says monitors ACCUMULATE across observations.
    Round 6 showed the per-encounter dedup freezes accumulation when
    the encounter never ends; round 7 fixed the missing behavioral
    feed and implemented R4(b)'s outcome-change clause per delta
    bucket, which unfreezes supply -- but ~98% of the resulting
    evidence flows through that per-bucket reading, which the spec's
    sentence only ambiguously licenses. What defines an encounter for
    an always-in-view instance, and does repeated CONSISTENT
    misprediction re-arm evidence within an encounter?
    Evidence: 3.4 -- pre-fix 3-7 events per chain regardless of
    length; post-fix supply growing with chain length; the 98%
    conditionality split (MI 402 vs 22,400; mule 873 vs 43,767).

F7. WHAT CONSOLIDATES TRANSFORMS? (3.5(a),(b))
    Question: does the transform tier get merge/retirement machinery
    (it is the same missing-mechanism family as F2), or a
    representation for wide/ambiguous channels that does not mint a
    rival per failed resolution?
    Evidence: ~39-40k transforms / ~2 per tick flat in both builds;
    throughput 27.75 -> 3.35 t/s on the round-9 mule re-run; the TF-7
    attribution that unconsolidated cumulative structure (as a family)
    is what makes wall cost ~quadratic on an idle box (3.5(b)). No
    prototype exists; captured only.

F8. WHAT BOUNDS MATCHING COST IN RESAMPLING WORLDS? (3.5(c), A-6)
    Question: the tex says individual-explosion is "recovered by
    abstraction/hoisting"; that mechanism is not operationalized
    anywhere, and was ruled out of experiment scope. Either the
    abstraction tier supplies the bound (then F5/F8 are one work
    item), or the theory needs an explicit statement of scope for
    resampling worlds.
    Evidence: 41 -> 422/493 candidate growth; all OW runs truncated.

F9. RATIFY, REDIRECT, OR REJECT THE RECORDED FILLINGS (author decision
    D4). The build had to fill deliberately-open ground to run at all;
    every filling is recorded and the tex should adopt each one
    consciously or replace it. The full census is the 11-row table in
    audits/tex-gate-round6-pass1.md section 4, extended by the round-7
    gate's waiver rows (audits/tex-gate-round7.md section 5); the
    three that matter most: (a) the reserved-mass prior construction
    (Good-Turing novelty mass + tempered floored usage priors +
    per-context localization) -- F3/F4 would amend it; (b) the merge
    apparatus (evidence-ratio tests, per-pair hysteresis dead zones
    derived from the novelty prior, near-spawn absorption) -- absent
    from the tex entirely, F2 would shape it; (c) the monitor fillings
    (accumulation form, boundary alpha, challenger mixture, dedup
    keys) -- F6/F10 would amend them. Minors: count ladders as
    multiplicity-only evidence, successor-transition smoothing
    reading, prediction fallback rungs, retained-instance
    representation (FIFO-64 records), the raw-vs-normalized
    challenger-mixture-mass reading, the behavior skip rule (R7-G-2),
    and relationship-type bindings feeding the context monitor rather
    than identity monitors (R7-G-4). Scene-level context channels sit
    in F1 (prototype-only).

F10. RULE THE R4(b) DEDUP READING (D5 = R7-G-1) -- BLOCKING. Spec
    6.1's "at most one further increment per type when the outcome
    CHANGES to a delta bucket not already scored this encounter":
    strict cap (max 2 increments per type per encounter) or one
    increment per distinct unscored bucket? The build implements the
    per-bucket reading (a gate-passed context-tier precedent); ~98%
    of the post-fix monitor evidence supply, all 56+36 fires, all
    bifurcations, and every round-7 monitor conclusion flow through
    it. This is a reading of the spec's own sentence, not a tuned
    constant -- but it is the single highest-leverage undecided item
    in the experiment. Round 8 DELIVERED the measured comparison
    (2.5): the readings are decision-identical in short-encounter
    regimes and diverge ~30x in monitor supply under immortal
    encounters (strict: hard cap 13, 4 transient fires, the round-6
    spine exactly; per-bucket: the only live end-to-end ruling-#13
    run); the ruling selects ONLY the monitor tier's character, and
    the data favor treating the ENCOUNTER BOUNDARY (D5 option (c)) as
    the real open item. One untested cell: a strict GC 50k run.
    Evidence: 2.5; 3.4(iii); tex-gate-round7.md row R7-G-1;
    round8-audit.md sec 1, 3.

F11. BIFURCATE-THEN-REABSORB: THE 6.3-vs-8.3 DISAGREEMENT (T-6).
    Re-arbitration certifies a split on record evidence that the merge
    test then cannot see: 9 of 12 MI bifurcation children were
    absorbed back, most at the next 500-tick merge sweep, two at
    Lambda identically 0.0 because a child born mid-chain holds zero
    folded records (records fold at chain end) and the split-vs-pooled
    comparison over an empty record set cancels to 0 < theta_m. Every
    step follows the spec as written. Questions: should a
    monitor-certified newborn carry its firing evidence into the merge
    test (the concept-tier twin of D1 option (iii))? Should merge
    defer until a child holds folded records? Sub-face: bifurcation
    can strand a live zero-commit Concept that nothing retires.
    Round-9 note: the one child that DID survive (mule (6,12)) is
    protected by the F13 behavioral wall, not by a certificate -- the
    survival route that exists is the unintended one.
    Evidence: 3.4(iv); round7-audit.md sec 2b(iv), 5;
    round9-audit.md sec 1d.

F12. IS THE SPEC-6 MACHINERY, FULLY FED, COMPATIBLE WITH CONCEPT
    STABILITY? (R7-A-1 -- ANSWERED by the round-8 seed matrix, with
    the round-9 anatomy.)
    The compliant-build destabilization of GC kind recovery is
    SEED-GENERAL (4/4 seeds fail the kind-ARI baseline; inverse
    purity erodes on all), READING-INDEPENDENT (the strict arm fails
    identically on the controlled pair, so the D5 ruling cannot cure
    it), and driven chiefly by the MERGE DEFICIT, whose round-9
    anatomy is: feature-side refusal of young same-kind duplicates as
    the bulk carrier (F14), the behavioral age-wall as the pivotal
    early blocker on s1 and the permanent late blocker everywhere
    (F13), a matching-side divergence channel on s3 (t468), and
    monitor churn as a seed-dependent aggravator; the prediction face
    is 50k-specific. The individual-level spine remains stable
    throughout. Remaining open cells: a strict GC 50k run; OW when
    affordable. The question for the theory is now F13/F14's.
    Evidence: 2.0; 2.5; round8-audit.md sec 2; round9-audit.md sec 1.

F13. THE AGE-MONOTONE BEHAVIORAL ANTI-POOLING WALL IN THE MERGE TEST
    (T-7 -- round-9 verdict PARTIAL; reworded from the round-8
    booking).
    Question: with transform outcomes lawfully inside the 8.3 merge
    evidence space (the BUG-14 fix), the evidence space contains a
    term that grows monotonically anti-pooling with pair age on
    GC-like worlds -- so same-kind duplicates that survive their
    feature-similar infancy un-merged become PERMANENTLY unmergeable
    once behavior statistics mature. Is that intended? Should
    behavioral evidence be discounted by transform maturity, bounded,
    or otherwise principled in merge comparisons?
    Round-9 evidence (merge-test instrument, all numbers
    audit-re-derived): sign near-universal on GC (anti-pooling in
    96.5%/96.7% of same-kind refused tests, s1/s3; only 40.9% on
    mule); CAUSAL for the s1 collapse (the t71 confusion-route
    refusal of fuzzit (5,1), transform +43.8..+44.4 nats sole
    deciding term vs feature PRO-merge -7.99..-2.83; r6 merged this
    pair and everything downstream diverges); PERMANENT at
    established age (mule (6,12): transform +160..+162 vs feature
    -70.6 from age ~1300, for the rest of the run); but a MINORITY
    decider overall (12.8%/8.7%/2.9% of same-kind refusals) and NOT
    the newborn-age mechanism (transform-deciding refusals absent
    below age 32/1024/512 per run; age-0 behavior contributes
    +0..+3.3 nats). "Young" in the round-8 booking must read
    "young-but-not-newborn" (~age 30-70+ on s1; ~1k+ on s3).
    No prototype; logging-only instrument (R9-T7-1), proven pure.
    Evidence: 2.0(c); round9-audit.md sec 1; R9-RUN-GC1-4,
    R9-RUN-GC3-4, R9-RUN-MULE1-4.

F14. FEATURE-SIDE REFUSAL OF YOUNG SAME-KIND DUPLICATES, PLUS THE
    MATCHING-SIDE DIVERGENCE CHANNEL (NEW, round 9 -- the LARGER
    share of the merge deficit; belongs to the matching/acquisition
    ledger, not to behavioral evidence).
    Question: genuinely similar NEWBORN same-kind duplicates are
    refused pooling on FEATURE evidence alone (s3 near-spawn 20/20
    feature-decided; first refusal per pair feature-or-both on
    42-43/43 GC pairs, median transform contribution at age 0 a mere
    +1.36 nats vs feature +10.4) -- the retained-record comparison
    finds real feature differences between young same-kind stores
    that ground truth calls one kind. Separately, the s3 collapse
    initiates from a MATCHING-side commit flip (t468, token 0
    committed to concept 4 vs r6's concept 1, through the licensed
    BUG-14 commit-gating channel), so the deficit also has a matching
    channel. What, in the theory, is supposed to pool young same-kind
    duplicates that feature evidence genuinely distinguishes at
    fold-in grain -- the merge test with different evidence
    treatment, a D1-family comparison rule, or (per F5/F8) nothing
    until abstraction? Interlocks with D1, F5, and F13.
    Evidence: round9-audit.md sec 1c-1e ("the feature-side refusals
    of GENUINELY similar young duplicates ... are themselves the bulk
    of the deficit, which is a matching/acquisition-side phenomenon,
    not a behavioral-evidence one"); R9-RUN-GC3-4; R9-AUD-3(iv).

--------------------------------------------------------------------------
## 5. What the experiment deliberately did not test, and why
--------------------------------------------------------------------------

- SUBLINEAR RETRIEVAL. The build matches by scoring every candidate
  (linear scan) because the spec's retrieval story was not the object
  under test; the candidate-count findings (3.5(c)) are therefore
  about the as-written scan, and any future sublinear index would
  change those cost results -- though NOT the TF-7 result, which shows
  the dominant cost at GC scale is structure mass, not the scan.
- ABSTRACTION / KINDS. Author scope ruling 2026-08-01: kind acquisition
  is part of abstraction -- in scope for the THEORY, out of scope for
  this experiment. Consequence: OW fragmentation-vs-kinds and the
  resampling cost wall are REPORTED PHENOMENA, not verdicts on
  machinery that was never built. (For the theory record: all four
  independent designers in the stopped kind-tier design effort
  converged on kind birth as a third verdict of the merge arbitration
  -- full pool vs separate vs partial pool = parent with shared
  structure; retained as material only, proposals/f2-*.md.)
- VALENCE EFFECTS. The gyms carry valence only as -1.0 on catch ticks;
  the valence-dependent mechanisms (boundary shifts per rulings #3/#6)
  exist in the build but were never load-bearing in any measured
  outcome. No claim either way. (One round-9 sighting for the record:
  on mule pair (6,12) at ages 790-1290 the valence-loaded merge
  threshold theta_m - eta sat at -177..-87 nats, refusing even the
  feature-only counterfactual -- noted, not analyzed.)
- MEREOLOGY / REIFICATION (ruling #2). No gym presents part-whole
  structure; the machinery is unexercised (recorded as waiver row 10).
- INTENTION / ACTION SELECTION. All gyms use a passive or trivially
  acting observer; the experiment covers prediction, matching, and
  acquisition only (directive 4).
- STRICT GC 50k AND POST-FIX OW: the two materially untested cells,
  left unrun pending the D1-D5 rulings (results would need
  re-deriving after any ruling).

--------------------------------------------------------------------------
## 6. Where everything lives
--------------------------------------------------------------------------

All under tmp/gym-experiment/ (disposable tier) except the theory
sources.

- Theory sources (read-only to the experiment): emergent-concepts.tex;
  research/author-rulings.md; tmp/matching-clean-room/
  architecture-spec.md (+ 00-summary.md).
- Protocol and status: mission-brief.md (goal, directives, metrics);
  registry.md (approach families, per-round evidence, defect ledger --
  the running status document); implementation-choices.md (EVERY
  recorded filling and run-owner choice, R1-* through R9-*);
  integration-log.md.
- Author decision material: author-decision-sheet.md (D1-D5 in theory
  vocabulary; D3 carrying its round-6 revision block; D5 = R7-G-1 =
  F10 carrying the round-8 MEASURED COMPARISON block; v1-terse variant
  alongside). D5's spec-side statement is waiver row R7-G-1 in
  audits/tex-gate-round7.md; its measured columns are
  audits/round8-audit.md sec 1 and 3.
- Audits (adversarial, per round): audits/ -- round 1 (audit-
  mechanism/-metrics/-validity.md, tex-fidelity-audit.md), rounds 2-3
  (round{2,3}-audit-*.md + round3-addendum), tex gates
  (tex-gate-round5-pass1/2.md, tex-gate-round6-pass1.md -- contains
  the active-fillings waiver table -- tex-gate-round7.md, and
  tex-gate-round8.md -- certifies both D5 arms), round 6
  (round6-audit-mechanism.md, round6-audit-metrics.md), round 7
  (round7-audit.md), round 8 (round8-audit.md), round 9
  (round9-audit.md -- the T-7 verdict and instrument check this
  report closes on).
- Runs: runs/<run-id>/ with events.jsonl, metrics.jsonl, truth.jsonl,
  timing.jsonl, ontology.json, config.json, report.md (pre-round-9
  reports preserved as report.pre-r9.md where re-analyzed). Round-9
  instrumented runs: r9-gc-20k-s1 (GC s1 per-bucket + merge_test
  logging; byte-identical residual to the round-8 arm),
  gridcreatures-s3-t20000-20260802-203632 (GC s3),
  mule-s1-t20000-20260802-203657 (mule s1; per-bucket reference
  r7-mule-20k-s1); T-7 derived data t7_refused_same_kind.json and
  probe logs r9-*.t7*.log; purity twins r9-twin-{gc,mule}-800-s1 with
  baselines r9-base-*. Round-8 D5-arm runs: GC per-bucket matrix
  gridcreatures-s1-t20000-20260802-184242 and
  gridcreatures-s3-t20000-20260802-184301,
  r8-gridcreatures-s2-per-bucket [old-clause]; strict arm
  r8-strict-gc-20k-s1 [old-clause], r8-strict-mi-20k-s1,
  r8-mule-20k-s1-strict (each with a certified pure-logging probe
  twin *-probe). Round-7 compliant-build runs: r7-mi-20k-s1
  [old-clause] (+ probe twin), r7-mule-20k-s1 (+ twin),
  r7-gc-50k-s4-solo [old-clause] (+ tf7probe.json), pure-logging
  proof twin r7-gc-800-s1-tf7twin, MI seed screen r7-mi-seedcheck.log.
  Round-6 pre-fix matrix: r6-gridcreatures-s{1,2,4},
  gridcreatures-s3-t20000-20260802-094502, r6-objectworld-s{1,2,3}
  (all three truncated at the 3-hour cap -- itself a finding),
  mule-insight-s1-t20000-20260802-094516, r6-mi-20k-s2 (+ traced
  twin), r6-mule-20k-s1. Instrumented replays:
  runs/r6-mi-wealth-replay-s1 (per-event monitor wealth),
  runs/r6a-mule-decomp-replay (per-candidate match decomposition;
  decomp-analysis.out is the archived table behind F4). Earlier-round
  runs remain for history; every reserved-mass-derived number from
  before the round-5 ledger remediation is quarantined as biased
  evidence.
- Human-readable traces for the author: runs/trace-gridcreatures-s1,
  trace-gridcreatures-s7, trace-objectworld-s5, trace-mule-insight-s1
  (each trace.txt + TRACE-README.txt: ground truth marked [TRUTH --
  hidden from learner], the learner's view, every match/prediction/
  birth event, and an ontology snapshot every 50 ticks).
- Probes: tmp_*.py in the experiment root (read-only extraction and
  audit probes; file names cited in the audits; replay probes require
  PYTHONHASHSEED=0 exported in the parent environment, BUG-16).
- Gyms and learner: src/ (gyms/gridcreatures.py, objectworld.py,
  mule.py, mule_insight.py; learner and mechanism modules; analysis
  and harness -- harness carries the round-7 per-window structure-mass
  timing rows; analysis carries the AN-1 reporting rows and the
  round-9 R9-AN2-1/R9-AN3-1 clauses). Gym design docs and the
  blind-design proposals: proposals/ (gym-*.md, f1-*.md +
  f1-evaluation.md, f2-*.md retained as theory-side material).

--------------------------------------------------------------------------
## 7. Executive summary (one page -- read this first)
--------------------------------------------------------------------------

WHAT WAS DONE. Nine adversarially-audited rounds (2026-07-31 to
2026-08-02) tested the matching/acquisition/prediction architecture AS
WRITTEN -- no invented mechanisms in headline runs, no tuned constants
anywhere -- from an empty ontology, across three gyms of different
character (persistent-individual GridCreatures, resampling
ObjectWorld, the mule/mule-insight ruling-#13 instruments), 20k-50k
ticks, multiple seeds, every number re-derived from artifacts by
independent auditors. Sixteen implementation bugs were found, fixed,
and re-run before judging the theory; the deepest (BUG-14: identity
monitors never received behavioral evidence, six rounds long) split
the evidence into a pre-fix near-miss record and the compliant-build
record that all final verdicts stand on.

PROVEN, on the compliant build, reading-independently: (1) the
ruling-#12 reserved-novelty argmax holds an individual-level concept
spine with NO collapse and NO explosion in every complete run, with
creation rates falling and late novelty still acquired instantly;
(2) acquisition-by-comparison works as ruled -- and mule re-encounter
recall at 20k is perfectly clean (0/155 novelty wins); (3) prediction
beats channel-matched persistence at 20k in GC (all three seeds) and
MI, with stored (Concept,Context) transforms carrying 93-100% of
emissions; (4) the no-tuned-thresholds claim survived all nine rounds.

FAILED, as written, with evidence: (1) KIND-LEVEL RECOVERY -- all
four compliant GC seeds lose kind-ARI to a trivial appearance k-means
(0.190-0.363 vs 0.558-0.592) with same-kind duplicates accumulating;
round 9's merge-test instrument established the anatomy: the merge
backstop refuses consolidation -- mostly on FEATURE evidence for
newborn duplicates (F14), with a behavioral term that grows
monotonically anti-pooling with age, was the single pivot of the s1
collapse (t71), and makes surviving duplicates PERMANENTLY unmergeable
(F13); the s3 collapse initiates from a matching-side flip instead.
(2) THE CONTEXT TIER -- disproven on the author's own criterion:
blob contexts cost 0.17-0.31 night-motion prediction success, stable
to 50k, in both builds; birth cannot pass the shared-evidence wall
(F1) and nothing consolidates contexts (F2). (3) NOTHING CONSOLIDATES
transforms, timeline, or resampling-world concepts: wall cost is
~quadratic on an idle box (13.3x throughput decay at GC 50k; OW
never finished 20k inside 3 hours) -- architectural, not contention
(F7/F8). (4) RULING #13 is NOT CERTIFIED, NOT REFUTED: the pooled
premise and the separable behavioral signal never co-occur in any
as-written world (F5), and bifurcation children rarely survive the
next merge sweep (F11).

WHAT ONLY YOU CAN DECIDE. D1-D5 on author-decision-sheet.md block
further runs. D5 (the spec-6.1 dedup reading, F10) now has a measured
column per reading: it selects ONLY the monitor tier's character in
long-encounter regimes -- live-but-churning (per-bucket) vs
quiet-but-inert (strict) -- and the data indicate the real open item
is the ENCOUNTER BOUNDARY. Everything else -- the kind-recovery
failure, the context tier, the cost walls, the ruling-#13 blockers --
is reading-independent and needs the F1-F14 rulings (Section 4), of
which F13/F14 (what pools same-kind duplicates, and how behavioral
evidence should age in the merge test) are the newest and sharpest.
Rounds 3-5 prototypes (context birth via cancellation, context-merge
backstop) stand as sufficiency evidence only.

UNTESTED CELLS: strict GC 50k; post-fix ObjectWorld; plus one minor
open analysis defect (AN-2b) and four old-clause report dirs, all
quarantined so no conclusion above rests on them.

BOTTOM LINE. The concept spine, acquisition-by-comparison, and
prediction mechanisms of the theory demonstrably work as written at
20k-tick scale with zero tuned thresholds -- a substantial positive
result. The theory as written fails where structures must be BORN
against shared evidence (contexts) or CONSOLIDATED after birth
(same-kind duplicates, transforms, contexts, resampling concepts):
every deep failure found is a missing-or-miscalibrated comparison in
the birth/merge family, not a failure of the evidence calculus
itself. The fourteen numbered items in Section 4 carry exactly those
questions to you.
