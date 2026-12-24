# Adversarial Critic Verdict: Gym Selection

Author: adversarial-critic agent, 2026-07-31. ASCII only.

Inputs read in full: mission-brief.md; matching-clean-room/00-summary.md;
architecture-spec.md Sections 0, 1, 2, 7; gym-experiment/architecture.md;
all three proposals (gym-objectworld.md, gym-gridcreatures.md,
gym-existing-survey.md). Numeric claims in the proposals were spot-checked
by computation, not taken on faith; results are cited inline.

Verdict in one line: the slate is ObjectWorld (modified) plus
GridCreatures (modified), both REQUIRED; Crafter-behind-a-shim is a
CONDITIONAL third for external validity only after both custom gyms have
produced a verdict; MPE is dropped. Both required gyms need real
modifications before they are tests rather than demos, and the architect
owes five interface-contract changes, listed in Section 5.

--------------------------------------------------------------------------
## 1. ObjectWorld critique
--------------------------------------------------------------------------

### 1.1 Diversity: genuinely diverse, with one big hole

12 kinds, 6 situation types, 16 feature types, 5 relation types, and --
the part most gyms omit, correctly identified by the proposal --
context-conditional dynamics (pebble static in rock-garden, wind-driven
in storm-field; frostling melts warm, inert cold). Occlusion is layered
(dropout, lighting, full occlusion) and the hatch/catch/melt events give
honest identity-boundary ground truth. This is the strongest proposal on
raw diversity and on (Concept, Context)-keyed transforms.

The hole: THERE IS NO APPEARANCE-TWIN, BEHAVIOR-DISTINCT KIND PAIR.
Every kind pair is separable from static features alone given enough
glances. Checked numerically: the proposal's own claimed near-merge pair
(boulder/pebble, "differ mainly in SIZE") is separated by ~7 combined
birth-sd on the size channel -- that is not a near-merge pair, it is a
trivially separable pair, and the Section 10 claim that it instantiates
the mule-among-horses regime is wrong as written. The only genuinely
overlapping appearance pair is glower/hatchling (0.7-1.4 sd per color
channel), and those two differ on lum presence, which re-separates them.
Consequence: the e-process monitors, shadow hypothesis, frozen-null
scoring, and reassign-vs-bifurcate arbitration -- the load-bearing
machinery of spec Section 6 -- would be exercised only by the hatch event
in this gym. A learner with matching but broken monitors would pass
ObjectWorld almost clean. That makes it a demo for Section 6.

### 1.2 Ground truth / failure-mode detectability: sound

Custom world, exact hidden labels, per-scenario prediction ground truth
(P1-P12) that localizes WHICH regularity was never learned. Collapse and
explosion are detectable against 12 kinds. HATCH/CATCH give positive
ground truth for when identity SHOULD reopen; OCCLUDE_FULL spans give
ground truth for when it should NOT -- this is exactly the audit the
monitor false-fire rate needs, and no other proposal has it as cleanly.
One caveat: the claim "purity ~1.0 from features alone should NOT be
reachable" (Section 9) is asserted, not demonstrated, and my checks
suggest it is false in bright rooms -- static color+size+elong likely
clusters 10+ of 12 kinds. This must be measured, not assumed (see
modification O3).

### 1.3 Load-bearing mechanism stress

- Occlusion robustness: strongest of the three. Good.
- Novelty-vs-match: adequate; but all 12 kinds appear within the first
  handful of episodes, so late-run novelty arbitration (a new kind
  arriving AFTER p_new has decayed to its floor regime) is never tested.
  That is precisely the regime where a threshold-free argmax could
  quietly stop acquiring. Fixable (modification O4).
- Context re-matching: good (30-75 recurrences per situation type,
  Markov transition structure gives the episodic timeline real edges).
- Behavior-driven bifurcation: NOT STRESSED (Section 1.1). Must be fixed.
- Transform transfer: best of the three (pebble, frostling, drifter).
- Count ladders / marbles: good (3-6 pebbles, 2-4 darters).

### 1.4 Implementability and the interface problem

Numpy-only, n <= 12, trivial to implement -- no concerns.

But the proposal is written against the WRONG INTERFACE. It delivers ONE
token per tick with 8-tick snapshots, slot ids, and snapshot_end flags,
and invents its own API (declared_endowment(), step() -> (Obs, Truth)).
The architecture.md contract (Section 2.2-2.4, IC-3) says: one gym step =
one learner tick = one snapshot; the gym returns up to m_att = 8 attended
objects per GymScene; LearnerScene is produced only by strip_and_shuffle.
The learner implementation (scene.py Hungarian over the scene's tokens)
presumes multiple tokens per step; under one-token-per-tick the entire
scene-assignment layer degenerates and per-tick delta channels
(speed/heading, rel_approach) are mostly absent because IOR prevents
consecutive re-attendance of the same object -- the proposal's own
prediction scenarios would be starved of resolvable predictions. The
one-token-per-tick loop is closer to the SPEC's literal main loop, but
IC-3 already collapsed that, and the experiment must be internally
consistent. Ruling requested from the architect in Section 5; my
recommendation is to keep the contract and make ObjectWorld conform.

### 1.5 Where it is too easy

Bright-room static features probably suffice for high purity (untested
claim); no behavioral twin; no late novelty; boulder/pebble mule-regime
claim false; valence never nonzero so the v-terms (novelty boost, monitor
boundary lowering) are dead code in every run.

### 1.6 REQUIRED MODIFICATIONS (ObjectWorld)

O1. Conform to the architecture.md GymScene contract: emit the full
    attended set (up to 8 objects chosen by the existing saliency + IOR
    model) every gym step; one step = one snapshot. Drop slots and
    snapshot_end. Keep scene_cut as the episode boundary via the truth
    channel. Per-tick deltas (speed/heading, rel_approach) then follow
    the existing "present only if observed last tick" rules against the
    attended set, which makes them commonly present -- predictions become
    resolvable at honest rates.
O2. Add a 13th kind, "mimic": birth appearance distribution IDENTICAL to
    grazer (same size/color/texture draws), dynamics distinct (e.g.
    freezes when a chaser is within 3.0, approaches chasers otherwise --
    anything that contradicts grazer's SEEK/FLEE transforms on observable
    channels). Population 0-1 in meadow and storm-field rosters, so it is
    also RARE: this simultaneously supplies the behavior-only
    bifurcation test (spec 6.4) and a real instance of the
    mule-among-horses regime that Section 10 currently claims falsely.
    Withdraw or correct the boulder/pebble mule claim.
O3. Harness must compute and report an APPEARANCE-ONLY BASELINE:
    nearest-centroid (or k-means at k=true kinds) clustering purity/ARI
    over static feature vectors, per run. The architecture's matching
    purity must be interpreted AGAINST this baseline; if the baseline is
    ~1.0, the gym's feature-space claims are void and the world constants
    must be revised (per the proposal's own Section 10 discipline).
    Also report between-kind channel separations in sigma_f units.
O4. Late novelty: at least one kind (spinner is a good candidate -- no
    other kind depends on it) must be absent from all rosters until a
    late fraction of the run (e.g. first allowed after 60% of target
    ticks; expressed as an episode-count gate, recorded in the config).
    Tests acquisition when p_new is low and incumbent priors are strong.
O5. Wire valence or declare it dead: either attach a modest negative
    valence to CATCH ticks (observer stakes on predation) so the
    v-dependent terms execute at least somewhere, or state in
    implementation-choices.md that all v-terms are untested in this gym.
    Do not leave it silently untested.

--------------------------------------------------------------------------
## 2. GridCreatures critique
--------------------------------------------------------------------------

### 2.1 Diversity: thin in breadth, sharpest in depth

Only 6 kinds, 4 situation types, 8 feature channels. As breadth it is the
weakest custom option. But it holds the two tests no other proposal has,
and both check out numerically:

- skit vs light-fuzzit: 0.26 combined-sd hue gap (computed) -- genuinely
  inseparable on sight; identity is decidable ONLY from behavior over
  time. This makes monitors, shadow, frozen null, and
  reassign-vs-bifurcate load-bearing: appearance argmax CANNOT pass this
  gym. This is the single most valuable test in the entire slate.
- fuzzit LIGHT vs DARK morphs: 8 sensor-sd apart in hue (computed),
  behavior identical -- the widening-vs-splitting test from the other
  direction, deliberately sitting on the declared NG-on-bimodal weak spot
  (spec Section 13), with rock (wide-value inert) as the no-behavior
  control. Deliberately stressing a declared gap is exactly what an
  adversarial gym should do.

Snapper day/night gives real (C, K)-keyed transforms; Warden gives a
determinism ceiling that cleanly separates "environment too noisy" from
"architecture cannot sharpen" -- a genuinely useful attribution device.

### 2.2 Ground truth / detectability: sound, with two dents

Kinds, sublabels, situations, events, positions all exact. Two dents:

(a) The situation label's zone half is defined by the majority zone of
    the ATTENDED set -- the label depends on saliency draws, so identical
    world states can carry different labels. Boundary/mixed ticks will
    add irreducible noise to context_matching_rate.
(b) P4 scores "two stable never-merged morph concepts" as a WRONG
    outcome. That is a theory call, not a fact: the tex individuates
    concepts by what they predict (merge is the principled outcome), but
    the spec's Lambda merge test spans features AND behavior, and the
    hue channel legitimately favors split (ML_split wins on a bimodal
    channel). Whether feature-driven stable splits of behavioral twins
    count as architecture failure is an open author question. Scoring it
    as an automatic failure would let the gym overrule the theory.

### 2.3 Load-bearing mechanism stress

Bifurcation ++, widening/merge ++, context re-matching ++ (the 160-tick
cycle revisits each type hundreds of times; dusk/dawn ramps test the
context monitor at every period), occlusion + (night hue degradation is
well-designed: appearance evidence thins exactly when behavioral evidence
peaks). Novelty arbitration: WEAK late in the run -- all 6 kinds are
visible within the first few hundred ticks, same defect as ObjectWorld.
Count ladders: mild (3-6 same-kind creatures, 10 grass). Transform
transfer: good via snapper.

### 2.4 Implementability and contract problems

Numpy-only, ~500 lines, no concerns. Three contract problems:

(a) TRACK HINTS DEFAULT ON. provide_track_ids=True delivers a per-object
    stable id to the learner. architecture.md Section 4 rules this out
    twice over: instance tracking is learner-side ("not a harness
    convenience: it is part of the architecture under test"), and
    LearnerScene -- the only thing the learner may consume, produced
    solely by strip_and_shuffle -- has no id field at all. A run with
    track hints does not test the architecture as specified. The default
    must be OFF; hinted runs are labeled diagnostics only.
(b) QUANTIZATION VIOLATES THE DECLARED ENDOWMENT. The contract requires
    Delta_f <= sigma_f. Grid displacement is lattice-quantized: speed
    takes values in {0, 1, sqrt(2)} with declared sigma 0.05 --
    quantization 20x the declared noise floor (computed). ddist and dist
    are similar. The NG/Student-t machinery will see strongly trimodal
    "continuous" channels whose declared noise floor is a lie. This is
    not automatically disqualifying -- it stresses the declared
    categorical gap -- but it must be declared, per-channel, not
    smuggled.
(c) The gym defines its own verification tolerance (3 * sigma_f_eff).
    The harness's IC-2 confirm rule (LLR vs background > 0,
    threshold-free) is the single verification definition per the
    mission brief; a per-gym tuned multiplier is exactly the kind of
    constant the experiment is forbidden to introduce.

### 2.5 Where it is too easy

Light is present on every token with zero occlusion, and tint nearly so:
context identity is close to directly observable, so context matching
mostly tests re-matching mechanics rather than inference under
uncertainty (acceptable -- re-matching IS the ruling-#10 behavior under
test -- but worth stating). Six kinds give the novelty ledger and the
retrieval-cost metrics little to do over 30k ticks. No late novelty. No
valence.

### 2.6 REQUIRED MODIFICATIONS (GridCreatures)

G1. provide_track_ids defaults FALSE; track ids go to truth.jsonl only.
    All headline runs are hint-free. A hinted run may be reported only
    as a labeled ablation for tracking-vs-concept attribution.
G2. Quantization honesty: record in implementation-choices.md, per
    channel, where Delta_f > sigma_f (speed, ddist, dist at minimum),
    with the contract line explicitly waived for those channels and the
    rationale (deliberate stress on the declared Dirichlet/categorical
    gap). analysis.py must report prediction success per channel so
    quantized channels cannot silently dominate the global
    prediction-failure verdict; the persistence baseline is computed on
    the same channels, which keeps the comparison fair.
G3. Delete the gym-local 3-sigma verification rule; defer to IC-2.
G4. Context scoring at boundaries: headline context_matching_rate
    excludes dusk/dawn ticks and mixed-zone ticks (attended set spanning
    both zones); those ticks are scored separately (P6 already does this
    for dusk -- extend to zone mixing).
G5. Reclassify P4's "two stable never-merged morph concepts" from WRONG
    to REPORTED-PHENOMENON pending an author ruling; the unambiguous
    failure remains oscillating split/merge churn. Add the open question
    to the run report so the author sees it with data attached.
G6. Late novelty: add one rare late-arriving kind (population 1, first
    spawn gated to after ~60% of target ticks; e.g. a "burrower" that is
    static by day and random-walks at night, appearance distinct). Tests
    acquisition under a decayed novelty prior; symmetric with O4.
G7. Valence: same requirement as O5 (wire catches to modest negative
    valence, or declare v-terms untested in this gym).

--------------------------------------------------------------------------
## 3. Existing-env route (Crafter + MPE shims) critique
--------------------------------------------------------------------------

The survey is good work: it executed installs rather than assuming, and
its Section 4 caveat is the honest heart of the matter -- NO existing
environment emits continuous appearance features, so the shim synthesizes
per-kind feature profiles either way. That concession costs the route its
headline advantage: kind separability -- the variable that decides
collapse vs explosion -- is set by our shim exactly as in a custom gym.
What remains genuinely independent: population frequency skew (grass
everywhere, diamond rare -- the Good-Turing regime), co-occurrence and
spatial structure, and dynamics designed for a game rather than for this
architecture. That residual independence has real scientific value as an
anti-rigging check, but it is a THIRD-gym value, not a first-gym value.

Specific defects:

- Crafter ground truth is the shakiest of any candidate: private
  attributes (env._world, id(obj) as track id), a daylight variable whose
  cycle the survey's own 300-step probe FAILED to observe advancing, and
  a semantic-id table that must be read from engine internals. The
  mission's scoring-soundness bar is higher than this without pinning and
  empirical verification.
- Crafter dynamics are policy-confounded: zombies pursue the PLAYER, and
  the learner observes from the player's viewpoint driven by a scripted
  survival policy. The policy becomes part of the world; every
  prediction metric is conditioned on it. Tolerable if pinned and
  versioned, but it is a confound the custom gyms do not have.
- Most Crafter tokens are static materials, so the prediction metric is
  persistence-dominated -- the exact trap the survey itself flagged for
  minigrid, in milder form. Needs per-class (creature vs material) metric
  splits to mean anything.
- MPE adds too little to justify a slot: 4-6 kinds, one arena, situation
  types manufactured by harness-side scenario cycling (partly
  harness-defined ground truth -- weak), and its distinctive contribution
  (native continuous values, relation-driven pursuit) is already covered
  better by ObjectWorld. DROPPED.

Verdict: Crafter is a CONDITIONAL THIRD, run only after both custom gyms
have produced a stable verdict, under modifications C1-C4 below. It is
the external-validity check, not the proof.

C1. Pin exact package versions in config.json; verify the daylight cycle
    empirically over >= 3 full cycles before day/night enters the
    context labels; if unverifiable, biome-only labels.
C2. Prediction metrics split by kind class (creature/material); the
    persistence baseline reported per class.
C3. The shim's kind->profile generator is seeded and logged; the
    separability report (between-kind distances in sigma_f units) is a
    required run artifact, same standard as O3.
C4. The scripted survival policy is fixed, versioned, and recorded as a
    world component in implementation-choices.md.

--------------------------------------------------------------------------
## 4. The slate
--------------------------------------------------------------------------

REQUIRED GYM 1: ObjectWorld, with O1-O5. Character: continuous 2D
physics, appearance-rich, 13 kinds after O2, 6 roster-defined situation
types, layered occlusion, identity-change events (hatch), strongest
transform-transfer tests.

REQUIRED GYM 2: GridCreatures, with G1-G7. Character: discrete lattice,
appearance-poor at the decision margin, behavior-only identity (skit),
bimodal-appearance widening (morphs), phase-cyclic contexts, determinism
ceiling (warden).

The two are genuinely different in character on every axis that matters:
continuous vs quantized values, appearance-separable vs
behavior-separable kinds, episodic-roster contexts vs phase-cycle
contexts, identity change by replacement (hatch) vs by respawn. A learner
architecture that passes both for the same reason is hard to imagine
passing by accident.

CONDITIONAL GYM 3: Crafter observer shim, with C1-C4, run only after
gyms 1-2 verdicts exist. MPE: dropped.

Cross-cutting requirements binding on both required gyms (already folded
into the modification lists): hint-free tracking, appearance-only
clustering baseline + persistence baseline as the two dumb comparators
every headline metric must beat, late-novelty injection, single IC-2
verification rule, valence either wired or declared dead per gym.

--------------------------------------------------------------------------
## 5. Interface-contract changes the architect must make
--------------------------------------------------------------------------

I1. TICK/SNAPSHOT RULING. Confirm IC-3 (one gym step = one snapshot with
    up to m_att = 8 attended objects) as binding on all gyms, and record
    explicitly in implementation-choices.md that the spec Section 2
    one-token-per-tick binding loop is compressed under it, with
    within-snapshot arrival order emulated by the harness shuffle.
    ObjectWorld as proposed violates the contract; after O1 it conforms.

I2. TRUTH SCHEMA EXTENSION. truth.jsonl currently records only
    {tick, tokens:[{idx, object_id, kind}], context_label}. Extend it
    with: per-tick event labels (HATCH/CATCH/EAT/MELT/RESPAWN/...),
    per-object occlusion level, noiseless true feature values AND
    noiseless next-tick values for attended objects (prediction audit),
    and a lineage map for identity-change events (egg->hatchling).
    Without these, the monitor audit (fire when identity should reopen,
    not during occlusion) and the prediction audit cannot be scored.

I3. INSTANCE-END SEMANTICS. Define in the contract how open predictions
    resolve when the tracked object vanishes (catch/melt/eat): which
    channels count as failed vs excluded, and how the chain's monitor
    terminal wealth is taken. Currently undefined; P7/P9/P10 scoring is
    meaningless until it is. Record as an IC entry.

I4. BASELINE COMPARATORS AS HARNESS FEATURES. analysis.py must compute,
    for every run: (a) the appearance-only clustering baseline
    (purity/ARI) of O3/C3, and (b) the existing persistence baseline,
    per channel and per kind class. The failure-mode verdict lines
    (mission brief) must reference both: matching that does not beat (a)
    or prediction that does not beat (b) is a failed test even if the
    raw rates look respectable.

I5. VERIFICATION RULE CENTRALIZATION. State in gym_api.py's contract
    text that gyms MUST NOT define verification tolerances; IC-2 is the
    single confirm rule. Add the per-channel quantization declaration
    (G2) as a required field of the gym's registry export (e.g. an
    optional quantization_step per ExtractorSpec/RelationSpec, default
    None) so waivers of Delta_f <= sigma_f are machine-readable and
    auditable rather than buried in prose.

--------------------------------------------------------------------------
## 6. What would change this verdict
--------------------------------------------------------------------------

- If O2 (mimic kind) proves awkward to implement without distorting
  ObjectWorld's ecology, the fallback is to accept GridCreatures as the
  sole bifurcation gym -- acceptable but weaker, since a single-gym
  demonstration of the architecture's flagship mechanism invites the
  charge that the gym was built to pass it.
- If piloting shows the appearance-only baseline (O3) already achieves
  ~1.0 purity on ObjectWorld, the world constants must be revised per
  its own Section 10 discipline before any headline run counts.
- If the author rules on the P4 question (feature-driven stable splits
  of behavioral twins: failure or acceptable?), G5's reporting rule
  collapses into an ordinary pass/fail metric in whichever direction the
  ruling goes.
