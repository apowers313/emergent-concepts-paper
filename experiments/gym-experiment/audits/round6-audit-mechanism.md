# Round-6 Adversarial Audit -- Mechanism Lens

2026-08-02. Auditor: adversarial, mechanism lens. Scope: the round-6
HEADLINE (theory-as-written) matrix -- GC s1/s2/s3/s4(50k), OW s1/s2/s3,
mule-insight s1/s2, mule s1 -- verified from artifacts (events.jsonl,
truth.jsonl, ontology.json, metrics.jsonl, wealth/trace replays), not
from the runners' summaries. Probes: tmp_audit6_config.py,
tmp_audit6_mi_monitor.py, tmp_audit6_gc_phase.py, tmp_audit6_ow_ctx.py,
tmp_audit6_mule_decomp_replay.py + tmp_audit6_mule_decomp_analyze.py
(instrumented replay, runs/r6a-mule-decomp-replay). ASCII only.

VERDICT SUMMARY
- Item 1 (as-written really ran): CONFIRMED, zero exceptions.
- Item 2 (ruling-#13 certification): the spec-6 machinery CANNOT certify
  ruling #13 as built -- for TWO separable reasons, one theory-as-written
  (premise never arises; evidence accumulation dedup-frozen), one an
  IMPLEMENTATION GAP (BUG-14: behavioral evidence never wired to identity
  monitors, despite spec 6.1 R4(b), 6.3/6.4, 7.3(b) and ruling #13's own
  evidence definition). The runner's "zero confounds" framing is
  OVERSTATED until BUG-14 is fixed and re-run.
- Item 3 (GC lock cost): decomposition re-derived independently;
  the night-motion loss is real, stable to 50k, and mechanically
  attributable to phase-straddling blob contexts.
- Item 4 (OW context tier): NOT accumulation -- SERIAL BLOB MONOPOLY
  (1-3 contexts, each new one takes over all commits; predecessor
  abandoned). Captured with numbers.
- Item 5 (mule re-encounter mechanics): the round-5 "prior starvation /
  localization horizon" hypothesis is NOT what the artifacts show --
  the incumbent's prior is healthy in all 7 wins; the dominant term is
  the spec 4.3 COUNT-LADDER charge against pooled concepts (plus
  ambiguity llr and joint-binding track loss), with a small p_new
  ratchet. Same-tick novelty-win-then-near-spawn-merge pairs prove the
  wins are assignment churn, not discovery (numbers below).
- Item 6 (bugs): one substantive implementation gap (BUG-14), one
  logging bug (BUG-15), one analysis blindness (AN-1), plus verified
  theory-followup phenomena that must NOT be booked as bugs.

----------------------------------------------------------------------
## 1. The as-written configuration really ran (probe tmp_audit6_config.py)

All 10 headline runs: config_mode == "as-written" at BOTH config.json
levels; ZERO context_rearbitration, ZERO context_merge, ZERO
scene/scene_delta edge_acquired events; zero scene edges and zero
context aliases in every ontology dump. TOTAL FAILURES: 0.

Spec 4.2 context monitor is ACTIVE and firing where evidence exists:
GC s1/s2/s3 1212/1570/1356 fires (flat per quarter, e.g. s1
337/282/267/326), GC s4 3780 over 50k, OW 237-298, mule s1 68,
mule-insight 0 (s1) / 1 (s2). Zero same-tick context births at fire
ticks -- fires only reopen the 4.1 argmax, as R6-C-2 specifies. The
mule-insight zero is consistent: a single never-changing 8-member scene
supplies no member-arrival/departure evidence after birth.

## 2. Mule-insight: the ruling-#13 monitor evidence chain, end-to-end
   (probe tmp_audit6_mi_monitor.py; per-event wealth replay
   runs/r6-mi-wealth-replay-s1/wealth.jsonl, sha-verified twin)

(a) THE PREMISE NEVER ARISES -- verified in both seeds. Live concepts
map one-to-one onto individuals: s1 all 8 concepts top-individual share
1.000; s2 shares 0.993-1.000. Concepts genuinely pooling >1 individual
(top share < 0.9): 0/8 in both seeds. Births: 8 novelty wins at tick 1
+ 4 redundant spawns each near-spawn-merged back the SAME tick (s2
ticks 54/68/992/1033). With abstraction (A-6/F2) out of scope, nothing
above the individual exists to pool into. The certification scenario of
ruling #13 (a pooled parent only monitors can split) is unreachable in
this regime. CONFIRMS R6-MI-4(a).

(b) EVIDENCE-SUPPLY DIAGNOSIS -- three distinct starvation mechanisms,
verified per-event:

  (b1) R4 DEDUP EXHAUSTS AT THE CHAIN'S FIRST TICK. 259 monitors born
  (s1 replay); n_events histogram {3: 14, 4: 1, 7: 244}; in every case
  ALL events land on the monitor's BIRTH TICK (first binding scores each
  of the 7 feature types once; ("absence", f) keys add nothing later in
  this always-in-view gym). A chain of 20,000 commits carries the same
  7 monitor events as a chain of 3 commits. Under ruling #13's
  "monitors ACCUMULATE across observations", accumulation is structurally
  impossible once the per-encounter dedup keys are spent and the
  encounter never ends. The spec itself flags the encounter boundary as
  OPEN (R4 "conditional on an encounter boundary existing"); immortal
  in-view tracking is exactly the regime where that open item bites.
  THEORY FOLLOWUP, not a bug.

  (b2) BUG-14 (implementation gap, substantive): BEHAVIORAL/TRANSFORM
  EVIDENCE NEVER REACHES IDENTITY MONITORS ANYWHERE. Verified in code
  and in artifacts:
    - learner.py feeds tr.monitor.update() at exactly two sites
      (~641/648), both feature/absence events with alt_lls =
      {"background": 0.0}; prediction resolutions pipe transform
      outcomes ONLY to the context monitor (learner.py ~1032-1034).
    - InstanceRecord.transform_outcomes is NEVER populated
      (learner.py ~720 constructs records with features only), so
      monitors._record_events() sees zero behavior events -- the
      re-arbitration shadow can never out-predict on behavior, and
      _materialize_from_records can never seed a behavioral transform
      from a real record.
    - Artifact proof: the s1 wealth log's event-key census is
      {"feature": 1754} -- not one behavior key in 20k ticks.
  The spec REQUIRES this channel: 6.1 R4(b) ("for behavior, the first
  resolution of each transform type per encounter, plus at most one
  further increment ... when the outcome CHANGES"), 7.3(b) ("the same
  likelihood becomes the behavioral increment of the chain's identity
  monitor"), and the 6.4 second-cat arithmetic runs ENTIRELY on
  behavioral increments (flee/hiss/claw, "W crosses the valence-lowered
  boundary on the SECOND behavioral event"). Ruling #13's own text
  defines the monitor as recording "how well the instance's observed
  BEHAVIOR conforms to the PREDICTIONS its matched Concept dictates" --
  the one evidence stream the implementation omits. The omission was
  RECORDED in round 4 (R4-MG-4, "audit material only") but never fixed
  and never entered the gate waiver sheet; the round-5/6 gates verified
  the monitor SPECIES math and missed the missing feed. Under the
  mission's fix-first rule this must be fixed and the mule gyms re-run
  before any "the theory's monitor channel fails" conclusion is drawn
  from these runs.

  (b3) ROLLUP IS FED BUT SUB-BOUNDARY. Contrary to the in-view design
  intent (R6-C-6 "re-encounter regime never arises"), TRACKING breaks
  still end chains: 251/259 chains completed (median 176 commits), so
  spec 6.5 accrual did run. But w_end is feature-only (b2) and mostly
  negative; final W_C across live concepts: max +1.52 (s1), +0.94 (s2),
  +4.54 (mule s1) vs boundary log(1/alpha) = 6.91. Zero rollup_fired
  in either MI seed (1 in mule s1, tick 6626, which led to a
  KEEP-side merge of the trial).

(c) CORRECTION TO THE RUNNER'S NUMBERS (R6-MI-4(b)): "max glider wealth
+4.543" was read from 50-tick trace snapshots and UNDERSAMPLES. The
per-event replay (s1) shows chain 189 (concept 4, born tick 13650)
TRANSIENTLY at W = +7.805 -- above the unlowered boundary 6.908 --
inside its birth tick: a single wrong-sign curl feature event scored
null_ll = -8.14 (one tick of the mule ambiguity premise), then the
well-fitting features (size/shape/hue, +2.9 each) pulled W back to
+4.78 by end of tick. No fire was missed by the implementation's own
rules: boundaries are checked at step 8 per tick (spec 2.8 serial
discipline), and the within-tick ordering of feature events is a set-
iteration artifact with no evidential meaning. But the episode is the
clearest artifact evidence that the monitor MACHINERY is sound and
sharp (one ambiguous-channel event moves W by 8 nats) -- what fails is
the SUPPLY: dedup spends the curl key at the first event, and the next
~6,300 curl observations of that chain contribute nothing.

(d) Certification bottom line: the zero-fire outcome is OVERDETERMINED
(correct bindings AND supply starvation AND missing behavior feed), so
these runs CANNOT certify ruling #13 either way. Not run-invalidating
for the other verdicts; the FRAGMENTATION/kind readouts stand as
reported phenomena.

(e) Seed-2 gym-validity anomaly (R6-MI-4(c)) confirmed as recorded: the
permuted appearance lattice made hue alone separate the sub-kinds
(within-glider k-means purity 1.000); s1 does not have this defect
(0.672 ~ chance). Any future certification seed needs the lattice
check first.

## 3. GridCreatures: the context lock's phase-conditioned prediction
   cost (probe tmp_audit6_gc_phase.py; independent of analysis.py)

Re-derived from events+truth joins (emission-tick phase, chain-commit
kind). Final-quarter SPEED, day vs night, all four seeds: s1 0.892 vs
0.581 (n=6634/1866), s2 0.858 vs 0.693 (5872/2368), s3 0.900 vs 0.676
(5414/1676), s4-50k 0.901 vs 0.595 (15166/5242). Night loss -0.165 to
-0.311, on speed ONLY -- every other channel is phase-flat (e.g. s1
tint 0.998/0.995, size 0.988/0.986). Matches the runners' numbers
independently, and the loss is STABLE with run length (50k does not
heal it).

Mechanism attribution, three artifact facts:
  (i) BLOB CONTEXTS STRADDLE PHASES: contexts serving speed emissions
  with >= 20 rows in BOTH phases: 31/35 (s1), 26/43 (s2), 22/33 (s3),
  27/33 (s4) -- and the heavy ones all straddle. The (C,K) transform
  key therefore cannot carry phase information -- K does not encode
  it.
  (ii) THE NIGHT FAILURES CLUSTER ON A LEARNABLE MODE: share of failed
  night speed resolutions whose observed delta lies NEARER the failure-
  mode median than the emitted prediction: skit 458/548 (84%, s1),
  1129/1383 (82%, s4); burrower 182/210 (87%, s1), 598/712 (84%, s4).
  I.e. a phase-conditioned transform had a consistent target to learn;
  the pooled predictive misses it systematically, not randomly.
  (iii) THE CONTROL IS CLEAN: warden (phase-independent patroller)
  night speed 1.000 (n=28, s1; n=87 at 0.966, s4); its other channels
  phase-flat. The loss is specific to phase-dependent kinds' motion.

Also visible in the same probe: per-concept speed-transform registries
carry rival discriminators up to #55 (s1) / #103 (s4) -- see item 6,
transform accumulation.

## 4. ObjectWorld: context dynamics without merge machinery
   (probe tmp_audit6_ow_ctx.py)

The as-written OW context tier is NOT the round-3 explosion face and
NOT stable coverage either -- it is SERIAL BLOB MONOPOLY:
  - s1 (13,011 ticks observed, 112 episode cuts, 6 labels): 3 births
    (ticks 1, 112, 4773 -- the latter two exactly AT cuts). Census:
    ctx1 110 commits then abandoned; ctx2 4660 commits (quarters
    3140/1520/0/0); ctx3 8239 (0/1731/3252/3256). Each new context
    takes over ALL commits; the predecessor never matches again.
    Every label commits to the current monopoly blob (purity 0.223-
    0.227).
  - s2 (10,644 ticks): ONE context for the whole run, all 6 labels,
    purity 0.195, by-quarter share flat 2660/2661/2661/2662.
  - s3 (11,579 ticks): same succession pattern (births 1, 69, 5221 at
    cuts; ctx2 2825/2326/0/0 -> ctx3 0/567/2894/2898).
The high "re-match consistency" (0.925-1.000) in the verdict lines is
TRIVIAL under monopoly -- there is only one live attractor at a time;
it should not be read as context recall working. Context-monitor fires
(237-298) reopen the argmax, which re-picks the monopoly context.
Mechanically this is the round-1 A-2 lock driver as written: incumbent
score grows with member/relation mass while S(nu_K) stays at log
p_new|prev; a birth happens only when a cut leaves the incumbent's
members largely unresolvable at the new scene. GC differs only in
degree (returning member sets let MANY blobs survive: 33-44 contexts,
births accelerating -- s2 n_contexts 9 -> 44 with last-quarter net
additions 4.2/window and re-match falling to 0.176; the spec Section
13 "spawn contexts indefinitely" face). Both faces are the SAME
as-written gap: no consolidation and no phase-discriminating term.
THEORY FOLLOWUP (spec 13 open item), captured, not fixed -- as
directed.

## 5. Mule (absence run): re-encounter failure mechanics
   (instrumented replay runs/r6a-mule-decomp-replay + probe
   tmp_audit6_mule_decomp_analyze.py; prefix determinism asserted
   against the headline events stream)

Verified re-encounter census (tmp_r6_mule_reencounter.py re-run):
155 re-encounters, 7 novelty wins (rate 0.045), all gliders, ticks
12079-13876; glider individuals carry 3-4 live concepts each; pooled
glider attractors 4/5/20 (each serving all six gliders, mixed
cw+ccw).

THE SMOKING GUN, from the headline event stream alone: 4 of the 7
novelty-born concepts were near-spawn-merged back into the incumbent
THE SAME TICK they were born (14->4 @12079, 15->4 @12148, 17->12
@13203, 18->12 @13237) with Lambda = -2.39/-2.44/-4.67/-1.86 far below
theta_m ~ +3.9 -- i.e. the merge test judged the newborn's structure
INDISTINGUISHABLE from the incumbent at the very tick the matching
argmax judged novelty the better explanation. The argmax and the
merge test disagree about the same structures at the same tick; the
disagreement can only live in the PRIOR terms, since the merge test
sees only structure.

DECOMPOSITION (instrumented replay; full per-candidate component log
archived at runs/r6a-mule-decomp-replay/decomp-analysis.out; replay
verified decision-identical to the headline through tick 13900 --
391,815 event lines, 3 diffs, all last-ulp monitor-W floats (BUG-16),
zero structural, all 7 novelty wins reproduced at the exact
(tick, token)).

Per-win components (novelty weight vs the individual's HOME concept;
comp = prior + llr + priming + count + relations):

  tick  home  novelty_w   home_total  prior   llr    count  margin
  12079   4     -8.52       -9.07     -3.11  -2.57   -5.71   0.56
  12148   4     -8.51      -10.06     -2.94  -1.78   -5.78   1.55
  12876   4     -8.52      -11.96     -2.61  -4.14   -6.33   3.44
  13203  12     -4.74      -11.11     -3.40  -3.57   -4.86   6.37
  13237  12     -4.75       -8.85     -3.14  -1.45   -4.97   4.10
  13376   6     -4.81       -5.19     -3.99  -3.77   +0.69   0.37
  13876  12     -4.72       -5.25     -3.15  -4.77   -0.25   0.54

FINDINGS, against the two hypotheses in the mission question:

(i) PRIOR STARVATION: NOT OBSERVED in this run. The home concept's
tempered prior is healthy in every case (-2.6 to -4.0 nats; the single
always-active context keeps local ledger mass n_x ~ 97-98, so the
localization horizon never bites). The D3 "decayed local mass" story
does not describe r6-mule-20k-s1.

(ii) LIKELIHOOD: contributory but not sufficient. Home llr is -1.4 to
-4.8 (the per-tick curl ambiguity plus the individual's 2.5-5-sigma
offset from the POOLED centroid); on its own it would not push the
home concept below novelty in 5 of 7 cases.

(iii) THE ACTUAL DOMINANT TERM, wins 1-5 (mid-encounter, ticks
12079-13237): the spec 4.3 COUNT-LADDER charge against the pooled
concept, -4.9 to -6.3 nats. Concepts 4/12 serve all six gliders, so
their context member-ladder rung-2 criteriality saturates (~0.996 at
the win epoch; a lone instance pays log((1-theta_2)/(1-q_2)) ~ -5.5
as the expected co-instances are charged absent at the sequential
per-token argmax). The successful CONTROL re-matches show the same
term with OPPOSITE sign (+1.8 to +6.0) when several gliders anchor in
order -- i.e. the multiplicity ladder is a huge swing term (+6 to -6)
for pooled concepts depending on anchoring order and attendance
composition.

(iv) TRACK CONTINUATION lost or absent: in the controls, w_id (+3.4)
plus relations (+1.6 to +3.1) rescue matches with llr as low as -7.9.
At the wins, the track interp was either taken by a rival token in
the snapshot-wide joint binding (12079: track w -4.32 outranked
novelty but was bound elsewhere), mispredicting that tick (12148 w_id
-0.42; 13237 -2.38), or nonexistent (encounter starts).

(v) NOVELTY-PRIOR RATCHET, small but visible: p_new|X rose from
~2e-4 (novelty_w -8.5, wins 1-3) to ~0.01 (novelty_w -4.7, wins 4-7)
BECAUSE the first wins minted new structures -- each win halves the
next win's bar. Merge re-accounting (spec 8.3) later restores it,
but within the ~1.8k-tick burst the feedback is live -- consistent
with the wins clustering in ticks 12079-13876 and stopping after.

(vi) The 4-of-5 same-tick near-spawn merge-backs (Lambda -1.9 to
-4.7 vs theta_m ~ +3.9) certify that the newborn structure was
indistinguishable from the incumbent -- the wins are pure assignment
churn, not discovery.

CLASSIFICATION: theory followup (T-5 revised), not a bug -- every
term is computed as specified (4.3 ladder formula, sequential
anchoring, joint binding, E4 ledger). The as-written interaction
"pooled concept + multiplicity ladder + per-tick ambiguity" is what
converts re-encounters into novelty churn; the round-5 D3 framing
(localization-horizon prior decay) is NOT supported by this run's
evidence and the decision sheet should be updated with these numbers.

## 6. Bugs vs theory followups

BUGS (fix-first rule applies):
- BUG-14 (substantive): identity monitors never receive behavioral/
  transform evidence; InstanceRecord.transform_outcomes never
  populated. Spec sites violated: 6.1 R4(b), 6.3 record enumeration,
  6.4 arithmetic, 7.3(b); ruling #13's evidence definition. Known
  since R4-MG-4 but neither fixed nor waivered; both gates missed it.
  First-order consequence: the ruling-#13 instrument cannot fire on
  behavior, re-arbitration shadows cannot win on behavior, rollup
  w_end is feature-only. FIX REQUIRED before any monitor-channel
  theory verdict; mule + mule-insight must be re-run after the fix.
- BUG-15 (logging only): MergeEvents from the confusion route
  (learner.py ~1483) and rollup route (~1565) carry lam/theta_m/eta =
  0.0 defaults -- apply_merge's contract says the caller fills them
  and only near_spawn_test does. Artifact: mule s1 merges at ticks
  6626/11000/14000/16000 all-zero while the decision internally used
  real Lambda/eta. Misleads merge forensics; fix is one-line at each
  call site.
- BUG-16 (probe infrastructure, root cause of a recorded mystery): the
  monkey-patch replays (tmp_r6_mi_wealth_replay.py and this audit's
  tmp_audit6_mule_decomp_replay.py) set os.environ["PYTHONHASHSEED"] =
  "0" INSIDE the already-running interpreter. That suppresses
  harness.main's re-exec (as intended, to keep the patches) but does
  NOT pin the CURRENT process's hash seed -- Python reads it only at
  interpreter startup. The replay therefore runs with a RANDOM hash
  seed; the only hash-ordered iteration in the learner is the feature
  SET in _monitor_feature_evidence, so monitor wealth sums re-associate
  and differ at the last ulp. Verified: this audit's mule replay
  matches the headline stream in 268,139 of 268,142 event lines
  through tick 9500; the 3 diffs are monitor_fired W values at
  1 ulp, zero structural/decision differences. This is the ROOT CAUSE
  of the R6-MI-2 "two W_C floats differ at the last ulp" residual
  (previously unexplained). Fix for future probes: launch with
  PYTHONHASHSEED=0 in the parent environment.
- AN-1 (analysis blindness, verdict-integrity): the UNUSABILITY clause
  reads monitor fires, mean candidates scored, and late context
  re-match -- NO structure-mass or learner-cost term. It therefore
  passed mule s1 "matching cost stable" while the transform registry
  grew ~2,000/1k ticks to 39,704 transforms on 11 concepts and SOLO
  throughput (this audit's uncontended replay) fell 32.7 -> 9.3
  ticks/s by tick 8k (headline, contended: 19.8 -> 2.2 by 20k). The
  mission's "matching cost explodes" failure face is under-
  instrumented; candidates-scored alone does not measure it.

THEORY FOLLOWUPS (captured, NOT to be fixed by design work; report to
the author):
- T-1 TRANSFORM RIVAL ACCUMULATION WITHOUT CONSOLIDATION. Spec 5.1
  ("the observed transform is acquired alongside") births a rival
  transform at every failed channel resolution; nothing ever merges or
  retires them. Numbers: mule s1 39,704 transforms (12,545 on one
  drifter concept), FLAT acquisition ~2,000/1k ticks; MI 29,454
  (16,956 on one concept); GC s1 8,642 with acquisition RISING
  296 -> 671/1k; discriminator keys reach #103 (GC s4). Cost is
  superlinear in run length (solo throughput curve above) and every
  transform-scanning path pays it (bold selection, monitors'
  _transform_ratio, FrozenConceptView). This is the transform-tier
  sibling of the context tier's "no merge machinery" open item.
- T-2 MONITOR ACCUMULATION STARVATION UNDER PERSISTENT TRACKING
  (item 2(b1)): R4 per-encounter dedup + no encounter boundary =
  monitors frozen after the first tick of each chain. The spec's own
  open item (encounter boundary definition) is the load-bearing gap.
- T-3 RULING-#13 PREMISE UNREACHABLE WITHOUT AN ABSTRACTION TIER
  (item 2(a) + R5-S-4): rotation-absence yields per-encounter
  concepts, in-view yields per-individual concepts; no pooled parent
  exists in either regime, so behavioral bifurcation has nothing to
  split. Interlocks with author decision D3 and A-6.
- T-4 CONTEXT TIER AS WRITTEN: GC accelerating blob accumulation
  (9 -> 44 contexts, re-match falling to 0.176) and OW serial blob
  monopoly (1-3 contexts, purity ~0.2) are two faces of spec Section
  13's declared gap (no merge machinery, no scene-level
  discriminating term). Reproduced deliberately as the headline
  baseline; the round-3-5 prototype mechanisms that cured the GC face
  remain prototype evidence.
- T-5 RE-ENCOUNTER CHURN, REVISED MECHANISM (item 5): in
  r6-mule-20k-s1 the driver is NOT localization-horizon prior decay
  (incumbent priors healthy, -2.6 to -4.0). It is the as-written
  interaction of (a) the spec 4.3 multiplicity-ladder charge on
  POOLED concepts (-4.9 to -6.3 nats when a lone instance faces a
  saturated rung-2; +1.8 to +6.0 for well-ordered co-anchoring -- a
  12-nat swing term), (b) per-tick ambiguity llr, (c) joint-binding
  track loss, and (d) a transient p_new|X ratchet (2e-4 -> 0.01
  inside the win burst). Proven churn: 4 of 5 merged-back newborns
  were near-spawn-merged the SAME tick they were born, Lambda -1.9 to
  -4.7 vs theta_m +3.9. Author decision D3 should be revisited with
  these numbers; the round-5 R5-S-4 narrative describes a different
  (small-run) regime.

## 7. Corrections to the run-matrix summaries

- R6-MI-4(b) "clean certificate with zero confounds": WRONG as
  stated -- BUG-14 is a confound for the evidence-starvation claim
  (though the non-pooling finding (a) stands and independently blocks
  certification). "Max glider wealth +4.543" is a snapshot
  undersample; true per-event max on s1 is a +7.8 transient inside a
  birth tick.
- Mule s1 "5 of 7 newborns merged back within ~1.9k ticks": 4 of the
  5 merged the SAME TICK they were born (near-spawn); only 19->6 was
  deferred (624 ticks). The same-tick pairs are the mechanically
  informative fact.
- GC s2 FRAGMENTATION line "11 concepts" vs final_n_concepts 12: the
  verdict prints clusters observed in matching, the summary prints
  live-at-dump; definitional, already recorded (R6-GC2-2(c)), not a
  bug.
- OW "re-match consistency 0.925-1.000" should not be quoted as
  context recall working; under serial monopoly it is trivially high
  (item 4).

## 8. Required next steps

1. Fix BUG-14 (wire spec 7.3(b) behavioral increments into
   tr.monitor.update with R4(b) dedup keys incl. the outcome-change
   bucket key; populate InstanceRecord.transform_outcomes) and BUG-15;
   re-run mule + mule-insight (a lattice-checked seed per item 2(e))
   before any ruling-#13 conclusion.
2. Add a structure-mass row (transforms, relationship nodes, timeline
   length) and a windowed learner-cost row to analysis UNUSABILITY
   (AN-1) -- reporting only, no new thresholds.
3. Book T-1..T-5 as author-facing theory followups in the final
   report; T-1 (transform consolidation) and T-4 (context
   consolidation) are the two unbounded-growth faces of the same
   missing-mechanism family and should be presented together.
4. Author decisions D1-D4 remain the blocking items for the context
   and re-encounter families; no new large runs before rulings.
