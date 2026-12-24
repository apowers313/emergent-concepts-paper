# MuleYard: the behavior-only bifurcation stress gym (round 4)

Registry hook: A-4 ("mule-style long-chain stress gym remains the decisive
test", round3-audit-mechanism.md Section 7 and Required next steps item 4).
Spec target regime: architecture-spec.md Section 6.5 (mules among horses,
"~3 achievable nats per sighting against a 6.91 boundary", rollup fixation
condition share * (e^{W_end} - 1) > 1).

Purpose: a world where the ONLY route to separating two sub-kinds is
per-instance prediction/identity monitoring accumulated over long,
well-tracked chains. Appearance is drawn from ONE distribution for both
halves; every confound that contaminated the round-2/3 mimic evidence
(absorption-appearance mixing, tracking breaks, occlusion, spawn churn,
context churn) is removed BY CONSTRUCTION, so whatever the monitors do
here is attributable to the monitor-evidence channel itself.

## 1. World design

Continuous unit arena [0,1]^2. Twelve immortal individuals, fixed for the
whole run. No spawns, no deaths, no occlusion, no lattice (every channel
compliant with Delta_f <= sigma_f; zero quantization waivers). Passive
observer (empty action space), valence 0 always.

### 1.1 Kinds (3 base kinds; one hides a 50/50 behavioral split)

- glider x6 -- THE SPLIT KIND. Each moves on an EXACT circle about its
  own fixed anchor (radius r_i ~ U[0.05, 0.08]); the orbital phase
  advances by sign_i * w_i + jitter per tick, w_i ~ U[0.12, 0.16]
  rad/tick, phase jitter sd 0.08.
    - sub-kind glider-cw  (3): sign_i = -1 (clockwise)
    - sub-kind glider-ccw (3): sign_i = +1 (counter-clockwise)
  Both halves share EVERY sampling distribution (appearance, radius,
  turn magnitude, hence speed); they differ ONLY in the sign of the
  turn rate -- the mule among horses: identical look, mirrored
  dynamics. Heading is the body facing (tangent in the individual's
  orbit sign), so curl = the applied phase step exactly:
  curl ~ N(sign_i * w_i, 0.08).
- pulser x3: static (position constant). Control kind with no dynamics.
- drifter x3: slow spring-steered meanderer (speed ~ U[0.008, 0.014],
  turn bias 0, heading jitter sd 0.15) inside a hard circular fence of
  radius 0.12 about its anchor (world geometry, like GridCreatures'
  grid walls). Control kind with unimodal dynamics, curl ~ N(0, ~0.19).

Appearance: KIND-level populations -- kind means (hue, size, shape) =
glider (0.45, 0.55, 0.20), pulser (0.70, 0.30, 0.50), drifter (0.25,
0.75, 0.80). shape is tight (sd = sigma_f = 0.02) and identical within
a kind; hue/size carry SMALL per-individual offsets from a fixed
lattice (every within-kind pair >= 2.5 sigma_f apart in hue, and
hue-adjacent pairs >= 5 sigma_f apart in size; all offsets within 0.13
of the kind mean), ASSIGNED IN RNG-PERMUTED ORDER so they carry zero
sub-kind information (R4-MG-7): enough for track continuation to break
ties between simultaneously-attended kind-mates, far too weak for
acquisition to split on. The kind still pools into a single concept
and re-encounters re-match it.

THE AMBIGUITY CALIBRATION (R4-MG-5, learned from the first smoke run
r4-mule-smoke1k-s1): a first build used per-individual unique hue/size
(5 sigma apart) and razor-sharp curl modes (jitter 0.05 -> 90-sigma
separation). The learner then separated the halves at ACQUISITION --
16 novelty wins, every concept sub-kind-pure at birth, one concept per
individual per encounter -- i.e. the split leaked through ordinary
matching, the route this gym exists to exclude. The recorded negative
result: A MULE NEEDS PER-TICK AMBIGUITY. Calibration now: curl modes
+-0.14 vs jitter sd 0.08 (~1.8 sigma): one tick is suggestive (2.9-4.4
percent of ticks land on the wrong side of zero), never decisive; the
wrong-half curl penalty under a one-mode incumbent (~ -1.3..-4.6 nats)
is dwarfed by ~ +7 nats of shared tight-appearance evidence, so the
argmax keeps binding both halves to the pooled concept, while a
hundreds-of-commits chain carries an overwhelming cumulative signal
(~0.5-1.6 nats/tick of component-vs-pooled log-ratio) that only
per-instance accumulation can spend. A SECOND calibration constraint
(R4-MG-6, learned from the second harness smoke r4-mule-smoke1k-s1b):
with identical appearance, learner-side tracking binds on the DYNAMICS
state, so per-tick heading drift must be small -- at w ~ 0.45 rad/tick
glider chains shattered to median-2 commits; the mode/jitter RATIO
fixes the per-sighting evidence (scale-free in w/jitter), so the
absolute scale is set slow (w ~ 0.14, jitter 0.08, hx/hy drift ~ 0.15
rad/tick) to keep chains long. Both smoke regimes are retained in runs/
as evidence.

### 1.2 Layout: no-swap tracking by construction

Anchors on a 4x3 grid (x in {.125,.375,.625,.875}, y in {.17,.50,.83}).
Gliders occupy the six checkerboard-even slots, so no two gliders are
grid-adjacent: min glider-glider anchor distance 0.41 vs orbit radius
<= 0.08 (measured min glider-glider distance 0.289 over 2000 ticks);
pulsers (static) and drifters (fenced at 0.12) sit between them and are
appearance-distinct from gliders by 10+ sigma. Slow bounded motion plus
spatial separation gives near-perfect tracking; note that with
kind-tight appearance, WITHIN-kind swaps are possible in principle --
same-half swaps are harmless at the sub-kind level, cross-half swaps
are resisted by the curl/speed/heading state, and chain purity is
MEASURED (tmp_r4_mule_probe.py reports per-chain individual purity and
sub-kind majority), not assumed.

### 1.3 Attention: long chains AND completed encounters

Deterministic rotating window: the attended set is 8 of the 12
individuals; the window start advances by one individual every H = 125
ticks (a world constant, like GridCreatures' day_len). Interleaved fixed
order (cw, pulser, ccw, drifter, ...), so every attended set holds 2-3 of
each glider half. Consequences, exact by construction:

- each individual is attended for 8 * 125 = 1000 consecutive ticks
  (chains of ~1000 commits -- "hundreds of commits" satisfied), then
  unattended for 500 ticks (track dies at G = 1, the encounter COMPLETES,
  terminal wealth W_end reaches the spec 6.5 concept rollup);
- one chain ends and one begins every 125 ticks: a 30k run yields ~240
  completed encounters (~120 on the glider concept, ~20 per individual),
  the regime the 6.5 fixation arithmetic needs;
- attention carries zero information about kind or sub-kind.

### 1.4 Channels (ExtractorSpec: lo, hi, sigma_f; quantization None)

  hue    0 .. 1     0.02   appearance (kind carrier)
  size   0 .. 1     0.02   appearance (kind carrier)
  shape  0 .. 1     0.02   appearance (kind carrier)
  speed  0 .. 0.06  0.002  |displacement|; present iff attended prev tick
  hx    -1 .. 1     0.02   cos(heading); movers only, iff attended prev
  hy    -1 .. 1     0.02   sin(heading); movers only, iff attended prev
  curl  -0.6 .. 0.6 0.005  per-tick turn rate d(heading), wrapped; movers
                           only, iff attended prev tick

Relations (RelationSpec): dist 0..1.5 sigma 0.01 (pairwise distance);
ddist -0.12..0.12 sigma 0.005 (present iff both attended prev tick).
Sensor noise = the declared sigma_f exactly, on every channel.

curl is THE mule channel: glider-cw values ~ N(-w_i, 0.08), glider-ccw
~ N(+w_i, 0.08), w_i in [0.12, 0.16]. Per-sighting evidence of the true
component against the fully-pooled posterior (scale ~ sqrt(0.14^2 +
0.08^2) ~ 0.16) is ~ log(component(x)/pooled(x)) ~ 0.5-1.6 nats,
and up to ~4.6 nats against a one-mode incumbent early on -- bracketing
spec 6.5's "~3 achievable nats per sighting". No marginal DELTA
distribution separates the halves (time-reversal symmetry): d(curl) ~ 0
for both, d(hx)/d(hy) oscillate identically -- so transforms and
matching cannot shortcut the split; only per-instance accumulation can.

### 1.5 Context tier: quiet by design

One situation type ("yard", the constant context_label). No phases, no
zones, no scene events. Membership changes only at the 125-tick rotation
boundary and only by one individual. Expected: one context, matched as
itself throughout; any context churn here is learner-side pathology.

### 1.6 Determinism

reset(seed) derives three named child generators (init/traits, policy
jitter, sensor noise). The policy is otherwise closed-form. Identical
seed => identical run (asserted in the module smoke).

## 2. Requirement mapping (mission brief)

1. Few individuals, long lifetimes, tracking by construction: 12
   immortal individuals, no swaps possible (1.2), chains ~1000 commits
   (1.3). CHECK.
2. 2-3 base kinds, one with a hidden 50/50 behavioral split, identical
   appearance distributions: 3 kinds, glider split cw/ccw (1.1). CHECK.
3. One situation type: (1.5). CHECK.
4. Continuous channels with declared noise floors, relations, standard
   gym_api contract, ground-truth sub-kind labels only in truth.jsonl:
   (1.4); sub-kind is carried ONLY by the object_id prefix
   ("glider-cw#n" / "glider-ccw#n", harness-only, stripped by
   strip_and_shuffle); TokenTruth.kind carries the base kind "glider"
   (the GridCreatures G5 sublabel pattern). CHECK.
5. numpy-only, deterministic: (1.6). CHECK.

## 3. Expected evidence arithmetic (document before running)

Three ledgers, so the auditor can attribute the outcome:

(i) AS-IMPLEMENTED live monitor evidence (the thing the run measures).
    learner.py's only IdentityMonitor.update sites are feature/absence
    events vs the background (learner.py ~582-613, alt_lls =
    {"background": 0.0}); R4 dedup keys are (kind, type), so a chain
    scores each channel ONCE regardless of length; transform outcomes
    never reach identity monitors (prediction resolution pipes them only
    to the context detector, learner.py ~300-315), and
    InstanceRecord.transform_outcomes is never populated (learner.py
    ~685), so flip-time rescores and merge Lambdas see features only.
    Per-event increment = log(2/z_mix) - G_f ~ -0.3 - G_f. Estimated
    first-commit event ledger for a glider chain: hue ~ -0.65, size ~
    -0.65, shape ~ -2.5 (tight kind channel, well explained), speed ~
    -1.5, hx/hy ~ -0.3 each, curl ~ -0.2 .. +0.2 (pooled bimodal covers
    both modes at ~1 sd; that is the ceiling for background-referenced
    value evidence). Expected W_end ~ -6 for EVERY glider chain, both
    halves. Prediction: ZERO monitor fires on gliders, rollup W_C
    drifts by ~ -p_new per encounter and never fires, no bifurcation,
    no split. If this is what the run shows, A-4 starvation is
    demonstrated with zero confounds: the gym supplies ~10^2-10^3
    behavior observations per chain at spec-scale separation, and the
    monitor's evidence channel discards all but one ~0-nat event.

(ii) SPEC 6.5's own arithmetic (the success criteria). A sighting's
    achievable evidence against the pooled glider concept is ~2.7 nats
    (curl component-vs-pooled log ratio; the spec's "~3 nats"). Mule
    encounters with W_end ~ +2.7 at 50/50 share: fixation condition
    0.5 * (e^{2.7} - 1) ~ 6.9 > 1 -> positive rollup drift
    log(1 - p_new + p_new * e^{2.7}) ~ 0.5 nats/encounter at p_new ~
    0.05, boundary 6.91 crossed after ~15-20 glider encounters ~ 2-3k
    ticks. Success readout: RollupFired on the glider concept ->
    retrospective split -> SplitEvent partitioning cw from ccw; OR
    per-chain MonitorFired (W >= 6.91) -> Rearbitration verdict
    BIFURCATE -> Bifurcation event with a cw- or ccw-pure new concept.

(iii) Information ceiling (oracle): cumulative true sub-kind LLR over
    one 1000-commit chain ~ 2.7 * 1000 nats. The signal is
    overwhelmingly present; only the accounting can lose it.

## 4. Success readout and auditor event checklist

SUCCESS (the mission criterion, per (ii)):
- monitor_fired / rollup_fired events whose concept maps (via truth
  join) to the glider concept, with W accumulating on mule-half chains;
- rearbitration verdict "bifurcate" (or split events) on those chains;
- post-split: two glider concepts whose instance chains are >= 90%
  sub-kind-pure (join chain commits to truth object_id prefixes);
- post-split prediction: per-channel rows (analysis.py) for curl/hx/hy
  improve vs the pooled epoch -- primary readout is mean
  llr_vs_background in prediction_resolved events on glider chains
  before vs after the split (pooled curl-value explanation ~
  log(0.54/P0) vs split ~ log(7.97/P0): a ~2.7-nat/event gap; d(hx),
  d(hy) transform scales also tighten);
- appearance-only k-means CANNOT separate the halves (Section 5).

FAILURE-AS-MEASUREMENT (per (i)): all of the above absent -- zero
glider-chain fires, W_C <= 0, no bifurcation/split -- while the run
ALSO shows chains of ~1000 commits (match_committed runs per chain_id),
curl bound on nearly every glider commit, high prediction success, one
context, and 3-ish stable concepts. That combination is the clean A-4
starvation certificate (implementation-level evidence channel, not gym
or theory).

Auditor checklist (events.jsonl + truth.jsonl + ontology.json):
1. Chain length: count match_committed per chain_id; median for glider
   chains should be ~1000 (rotation), continuity ~1.0.
2. Confounds: zero occlusion; concept count settles ~3-6; novelty_won
   rate falls to ~0; context_acquired total 1; context_monitor_fired ~0.
3. The mule events: monitor_fired, rearbitration, bifurcation,
   rollup_fired, split -- filter to concepts whose committed chains are
   glider-majority (join on truth object_id prefix glider-cw / -ccw).
4. Wealth observables: ontology.json concepts[*].W_C (rollup wealth);
   monitor_fired.W vs boundary 6.91.
5. Prediction rows: per-channel confirm rates and llr_vs_background on
   curl/hx/hy/speed for glider chains, split-epoch vs pooled-epoch (if
   a split ever happens); persistence baseline comparison per channel.
6. Sub-kind purity of any glider-descended concept pair (bifurcation /
   split provenance tags in ontology.json).

## 5. Baselines

- Appearance-only k-means (the mission's ~0.5 purity claim): run k-means
  over the APPEARANCE columns (hue, size, shape) of truth.jsonl token
  vectors, k = 2 within the glider kind (or k = 3 overall): expected
  sub-kind purity ~ 0.5 (the halves share one appearance distribution;
  only shape separates KINDS). Recipe for the auditor; three column
  names are declared here precisely so this is reproducible.
- The BUILT-IN analysis.py appearance baseline uses ALL truth channels
  (GridCreatures precedent includes dynamics), and noiseless curl DOES
  separate the halves per tick. That is not a defect: the mule premise
  is that appearance cannot separate them, not that behavior is
  invisible; the architecture's matching ALSO sees curl and still
  cannot split (pooled covers both modes at ~1 sd; novelty never wins
  against the incumbent). Report the built-in baseline as-is; the
  mule-specific claim uses the appearance-columns recipe above.
- Persistence baseline: per-channel as usual; curl/speed are
  near-constant per individual, so persistence is strong on them --
  the interesting rows are d(hx)/d(hy) (oscillating) and the post-split
  llr gap of Section 4.

## 6. Implementation notes

- src/gyms/mule.py implements the Gym protocol; make_gym(total_ticks)
  ignores total_ticks (no run-length-dependent world parameter).
  Registration is automatic: harness.build_gym imports src/gyms/<name>
  by module name (IC-22) -- run with --gym mule. No learner, harness,
  or analysis changes of any kind.
- No tuned thresholds anywhere: all numbers above are world constants
  (like GridCreatures' day_len/trait tables), not learner knobs; the
  learner runs with its standard LearnerConfig.
- All implementation choices recorded as R4-MG-* in
  implementation-choices.md.

## 7. Smoke evidence (recorded 2026-08-01)

Calibration runs, all 1000 ticks seed 1, all retained under runs/:
- r4-mule-smoke1k-s1 (REJECTED regime, R4-MG-5): unique traits + sharp
  curl -> the halves separated at ACQUISITION (16 novelty wins, every
  concept sub-kind pure); the mule premise requires per-tick ambiguity.
- r4-mule-smoke1k-s1b (R4-MG-6): ambiguity + identical appearance at
  w ~ 0.45 -> pooling achieved but chains shattered (median 2 commits).
- r4-mule-smoke1k-s1c/d (R4-MG-7/7a): slow scale -> long chains, but
  cross-half track swaps contaminated most glider chains; loose
  2.5-sigma offsets insufficient (even static pulsers flip-flopped).
- r4-mule-smoke1k-s1e (THE SHIPPED REGIME, R4-MG-8): 43 t/s;
  COLLAPSE/FRAGMENTATION/EXPLOSION/PREDICTION all OK; glider kind
  POOLS across the halves (e.g. one concept at 1776 cw + 538 ccw
  commits); glider chains median 140 / p90 708 / max 853 commits;
  appearance-only k-means sub-kind purity 0.500 (kind purity 1.000);
  curl is the pooled parent's weakest channel (confirm 0.839, mean llr
  +1.11 vs +2.5-2.6 appearance); ZERO rollup/bifurcation/split on the
  split kind at smoke scale (ledger (i) so far); one glider-chain
  monitor fire (W 20.4 -> reassign) proves the fire path runs. KNOWN
  RESIDUAL: ~10 percent of glider commits are wrong-sub-kind via
  cross-half swaps at heading crossings (5/15 chains < 99 percent
  sub-kind purity; tmp_r4_mule_probe.py measures this per run) --
  any monitor-side conclusion must be reported net of it.

The decisive experiment is the standard protocol: 20k-30k ticks x >= 3
seeds, analysis + tmp_r4_mule_probe.py per run, auditor checklist of
Section 4.

## 8. VARIANT: mule-insight -- the IN-VIEW yard (round 6, R6-C-6)

A GYM VARIANT (world constants only, author directive 5 -- no
mechanism change), registered as src/gyms/mule_insight.py and run as
`--gym mule-insight`. The ORIGINAL mule gym stays available unchanged:
it documents the re-encounter-recall failure (R5-S-4: after the
500-tick unattended phase, re-encounters win novelty on the round-5
honest-ledger build, so the kind never stays pooled and the ruling-#13
certification premise is unavailable there until the localization-
horizon question is ruled).

CHANGE: population set equal to the attended capacity, so NO
individual ever leaves the attended set.

  n_gliders  6  (3 clockwise + 3 counter-clockwise: the hidden 50/50
                 behavioral split stays populated with 3 individuals
                 per behavioral sub-kind)
  n_pulsers  1
  n_drifters 1
  -> population 8 == m_att 8; the rotating window always contains the
     whole population (attention machinery unchanged; rotation becomes
     a no-op). Every other constant -- channels, sensor noise, anchor
     grid, appearance lattice, curl ambiguity calibration (jitter
     0.08, |turn| 0.12-0.16) -- is identical to Section 1.

WHY: the round-5 small-run gate (R5-S-4) showed the original mule's
1000-attended / 500-absent cycle turns the run into a measurement of
re-encounter recall (per-encounter concepts via the localization
horizon), not of behavior-only bifurcation. The IN-VIEW variant
removes absence entirely: chains never break for attention reasons
(commits accrue every tick, chains of hundreds-to-thousands of
commits), concepts never fall past the prior floor unused, and the
glider kind can pool AND STAY pooled -- so whatever the monitor /
rollup / bifurcation machinery does or fails to do on the hidden split
is attributable to that machinery, not to recall. Trade-off, recorded
honestly: encounters never COMPLETE (no W_end rollup at instance end
except at monitor re-arbitrations), so the spec 6.5 cross-encounter
rollup channel is largely quiet here; the ORIGINAL mule remains the
instrument for that channel once re-encounter recall is ruled.

World-level smoke (tmp_r6_insight_probe.py, 3000 ticks seed 7):
population 8 == m_att, attended set == whole population on every tick,
3 cw + 3 ccw gliders, curl calibration unchanged (means +-0.13-0.16,
sd ~0.08 -- the ~1.8-sigma per-tick ambiguity of Section 1), 400-tick
determinism trace identical across duplicate seeds. Default-config
regression: the Section 7 smoke reproduces BIT-IDENTICALLY after the
population-constant refactor (mule-smoke-before/after diff empty).
