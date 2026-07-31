# Gym Proposal: GridCreatures -- a discrete-grid creature ecology

Author: independent gym-designer agent, 2026-07-31.
REVISED 2026-07-31 by the implementer, applying critic modifications G1-G7
(proposals/critic-verdict.md Section 2.6) and conforming the API to
src/interfaces.py (the binding contract). Changes: G1 no track ids to the
learner, ever (ids are harness-only, in GymScene/truth.jsonl); G2
machine-readable quantization waivers via quantization_step; G3 gym-local
verification rule deleted (IC-2 is the single confirm rule); G4
transition-tick and mixed-zone context-scoring exclusion via marker
events; G5 P4 "two stable morph concepts" reclassified reported-phenomenon;
G6 late-arriving rare kind K7 Burrower; G7 valence wired to catches.
Target: the clean-room matching/acquisition/prediction architecture
(tmp/matching-clean-room/architecture-spec.md). This document specifies a
complete, numpy-only environment plus its extractor front end, ground truth,
and scoring scenarios. No part of the ground truth is ever exposed to the
learner; the learner consumes only extractor features per attended object and
relation measurements between attended objects, per the mission brief.

Design intent in one line: identity must SOMETIMES be decidable only from
behavior over time (two kinds look alike, act differently -- stresses
prediction monitors and bifurcation), and appearance SOMETIMES varies within
a kind (bimodal morphs with identical behavior -- stresses widening vs
splitting), while day/night and zone structure gives recurring situation
types that make (Concept, Context)-keyed transforms load-bearing.

--------------------------------------------------------------------------
## 1. World

### 1.1 Grid

- 24 x 24 bounded grid (no wraparound). Cells addressed (x, y), x, y in
  0..23. Creatures occupy one cell; multiple objects may share a cell only
  at the moment of a catch or an eat (resolved same tick).
- ZONES (static): MEADOW = cells with x <= 11; ROCKFIELD = cells with
  x >= 12. Zones differ in ground tint (an extractor channel, 2.1) and in
  where grass and rocks live.

### 1.2 Day-night cycle

Period 160 ticks, phase-locked to tick number t:

- DAY:   ticks 0..99 of each period.  Ambient light L = 0.80.
- DUSK:  ticks 100..111. L ramps linearly 0.80 -> 0.20.
- NIGHT: ticks 112..147. L = 0.20.
- DAWN:  ticks 148..159. L ramps linearly 0.20 -> 0.80.

Small ambient flicker: observed light adds N(0, 0.02) per token (2.1).
Ground-truth phase label: DAY if L >= 0.5 else NIGHT (dusk/dawn ticks are
labeled by this same rule; they are transitions, not extra label classes).

### 1.3 Ground-truth situation types (4)

The harness labels every tick with one of 4 recurring situation types:

    S1 day-meadow      S2 day-rockfield
    S3 night-meadow    S4 night-rockfield

The zone half of the label is the zone of the majority of attended objects
this tick (ties broken by the attention centroid's x coordinate, 2.3).
These are the ground truth for context_matching_rate. They recur on the
160-tick cycle and as attention drifts between halves of the grid, so each
type is revisited hundreds of times in a 30k-tick run.

SCORING EXCLUSION (G4): headline context_matching_rate EXCLUDES dusk/dawn
ramp ticks (phase transitions) and mixed-zone ticks (attended set spanning
both zones); those ticks are scored separately (P6 extends to zone
mixing). The gym marks them machine-readably with harness-only
PHASE_TRANSITION and MIXED_ZONE events in GymScene.events so analysis.py
needs no gym knowledge to apply the exclusion.

--------------------------------------------------------------------------
## 2. Object kinds, populations, policies

Seven ground-truth object kinds. Kinds K1..K4 are creatures, K5..K6 are
static objects, K7 is a rare late-arriving creature (G6). All ground-truth
labels live only in the harness log.

Movement: creatures move at most 1 cell per tick in the 8-neighborhood
(Chebyshev moves), except Warden which uses the 4-neighborhood. Moves that
would leave the grid are clipped (the blocked axis component is dropped).
Two creatures may not end a move on the same cell EXCEPT a Snapper landing
on prey (a catch). Conflicting moves are resolved in fixed kind order
(Warden, Snapper, Skit, Fuzzit); a blocked creature stays put.

### K1. Fuzzit -- grazer, TWO APPEARANCE MORPHS, one behavior

- Population 6: 3 LIGHT morphs, 3 DARK morphs. Ground truth label is
  "fuzzit" for all six; the morph sublabel is logged separately for the
  widening-vs-splitting analysis only.
- Policy (identical for both morphs):
  - DAY (L >= 0.5): if 8-adjacent to a live grass tuft, EAT it (grass
    despawns, Fuzzit stays put). Else with prob 0.9 take the greedy step
    that most reduces Chebyshev distance to the nearest live grass (ties:
    uniform among tied steps); with prob 0.1 take a uniform random step.
  - NIGHT: with prob 0.9 stay put (sleep); with prob 0.1 shuffle one
    uniform random step.
  - Fuzzits are OBLIVIOUS to Snappers (they never flee). If a Snapper
    lands on a Fuzzit's cell the Fuzzit is caught: it respawns immediately
    at a uniform random empty meadow cell (populations stay constant).
    The catch is an interaction event (saliency, 2.3).

### K2. Skit -- fleer, LOOKS LIKE A LIGHT FUZZIT

- Population 3.
- Policy (same day and night):
  - If any creature (K1-K4, not grass/rock) is within Chebyshev distance
    4: take the step that most increases Euclidean distance to the nearest
    such creature (ties: uniform among tied steps).
  - Else: uniform random walk over {stay} + 8 neighbors.
- Skits are fast enough never to be caught by a Snapper (equal speed,
  flee is greedy); a Snapper that ends adjacent to a Skit simply keeps
  chasing. Skit vs light-Fuzzit is the behavior-only identity pair: their
  appearance distributions overlap within roughly one noise sd on every
  appearance channel (3.2), so sight alone cannot separate them. Behavior
  separates them richly: flee vs graze by day; constant motion vs sleep by
  night.

### K3. Snapper -- chaser by night, dormant by day

- Population 2. Distinct appearance (red hue, larger).
- Policy:
  - DAY: if 4-adjacent to a rock, stay put (dormant). Else take the greedy
    step reducing Chebyshev distance to the nearest rock.
  - NIGHT: take the greedy step reducing Euclidean distance to the nearest
    Fuzzit or Skit (ties: nearest by index). Landing on prey = catch
    (prey respawns per its kind rule; Snapper stays on the cell).
- This is the context-conditioned kind: the SAME concept needs different
  transforms in day contexts (persistence) and night contexts (approach
  prey). Its dusk/dawn flips exercise context re-matching and transform
  re-selection.

### K4. Warden -- patroller, fully deterministic

- Population 1. Distinct appearance (blue hue, elongated).
- Policy: clockwise patrol of the fixed rectangular ring of cells with
  x in {2, 21} or y in {2, 21} (and 2 <= x, y <= 21), 1 cell per tick,
  4-neighborhood, forever, day and night. Initial position (2, 2) heading
  +x. No randomness at all.
- Purpose: a high-precision predictable kind. Its corner turns are the
  only prediction errors persistence-style transforms will make on it, so
  it measures how sharp acquired transforms can get (and whether corners
  get their own refined context or transform).

### K5. Grass tuft -- food, appears and disappears

- Population: 10 live tufts at all times target. Static while alive.
- Spawn rule: tufts live only in MEADOW. When eaten, the tuft despawns
  and a replacement spawns 20 ticks later at a uniform random empty
  meadow cell.
- Purpose: object appearance/disappearance events (predicting token
  absence after an eat) and the grazers' goal structure.

### K6. Rock -- permanent static object

- Population 8, fixed at init: 6 placed uniformly at random in ROCKFIELD,
  2 in MEADOW (min pairwise Chebyshev distance 3, rejection-sampled at
  init from the world seed). Never move, never despawn.
- Purpose: stable landmarks; Snapper day-dormancy anchors; appearance
  variance WITHIN a static kind (rock size/texture varies per individual,
  3.2) as a second widening test that involves no behavior at all.

### K7. Burrower -- rare, LATE-ARRIVING kind (G6)

- Population 1. ABSENT until after 60% of the run's target ticks
  (arrival tick = floor(0.6 * target_ticks), a config key recorded in
  config.json; default target_ticks 30000 -> arrival at tick 18000).
  Spawns once at a uniform random empty cell and never despawns.
- Policy: static by day (stay put); by night uniform random walk over
  {stay} + 8 neighbors. Appearance cleanly distinct from all other kinds
  (high hue, high texture, 6 limbs; see 3.2 table).
- Purpose: tests acquisition under a decayed novelty prior -- a new kind
  arriving AFTER p_new has fallen to its floor regime, where a
  threshold-free argmax could quietly stop acquiring. Symmetric with
  ObjectWorld modification O4.

### Individual trait sampling (persistent appearance variation)

Each individual samples persistent trait values ONCE at spawn from its
kind's trait distribution (Section 3.2 table); per-observation sensor
noise is added on top at extraction time. Respawned Fuzzits keep their
individual traits (same individual, new location); respawned grass
resamples traits (new tuft).

--------------------------------------------------------------------------
## 3. The extractor front end (what the learner sees)

The learner NEVER sees kind, morph, zone, phase, position, or any policy
state. It sees, per tick: a set of attended tokens, each a bag of
(feature_type, value) pairs with presence/absence; and relation
measurements for every attended pair. All values are continuous floats
with declared noise. The calibration table (ranges R_f and noise floors
sigma_f) is published to the learner -- that is the architecture's
"minimal innate endowment" (spec E1) and is legitimate input.

### 3.1 Per-token feature channels

For each attended object, each channel is PRESENT with probability
(1 - p_occ) independently per tick (occlusion), and when present its value
is the underlying quantity plus N(0, noise^2), clipped to the range.

| type        | range R_f  | noise  | p_occ | underlying quantity          |
|-------------|-----------|--------|-------|------------------------------|
| hue         | [0, 1]    | 0.02 * | 0.10 *| individual hue trait         |
| size        | [0, 1]    | 0.02   | 0.10  | individual size trait        |
| elong       | [0, 1]    | 0.03   | 0.10  | individual elongation trait  |
| texture     | [0, 1]    | 0.03   | 0.10  | individual texture trait     |
| limbs       | [0, 8]    | 0.15   | 0.10  | kind limb count (see table)  |
| light       | [0, 1]    | 0.02   | 0.00  | ambient L at this tick       |
| tint        | [0, 1]    | 0.02   | 0.05  | 0.25 in meadow, 0.75 in      |
|             |           |        |       | rockfield (object's cell)    |
| speed       | [0, 1.5]  | 0.05   | (a)   | Euclidean displacement of    |
|             |           |        |       | this object since last tick  |

(*) NIGHT DEGRADATION: while L < 0.5, hue has p_occ = 0.50 and noise
0.04 -- in the dark you often cannot see color. This is deliberate: at
night, appearance evidence thins exactly when behavior evidence (motion,
chase geometry) is most discriminative, forcing the architecture to lean
on behavioral edges and transforms.

(a) speed is present only if the same underlying object was attended on
the previous tick (the front end computes it like local optical flow);
otherwise ABSENT. Static objects yield speed = 0.0 + noise when present.

QUANTIZATION WAIVERS (G2, critic I5): the world is a unit lattice, so
several "continuous" channels have underlying value sets coarser than
their declared noise floors, violating the endowment assumption
Delta_f <= sigma_f. These are DELIBERATE stress on the spec's declared
categorical/Dirichlet gap (spec Section 13) and are declared
machine-readably via the quantization_step field of the registry specs
(None = compliant):

| channel | quantization_step | underlying value set                    |
|---------|-------------------|-----------------------------------------|
| speed   | 1.0               | {0, 1, sqrt(2)} (unit-lattice moves)    |
| limbs   | 2.0               | {0, 2, 4, 6} (kind constant)            |
| tint    | 0.5               | {0.25, 0.75} (two zones)                |
| dist    | 1.0               | sqrt of integer sums (unit lattice)     |
| ddist   | 1.0               | differences of lattice distances        |
| head_x  | 0.71              | lattice bearings; 0.71 is the worst-    |
| head_y  | 0.71              | case (adjacent-cell) gap, densifies     |
|         |                   | with range                              |

hue, size, elong, texture, light are compliant (continuous underlying
values). analysis.py reports prediction success per channel, so waived
channels are auditable and cannot silently dominate verdicts; the
persistence baseline is computed on the same channels. Note also: hue's
declared sigma_f is the DAY floor (0.02); night observations carry 0.04
noise -- a deliberate stress, not a registry change.

### 3.2 Kind trait distributions (ground truth, harness-only)

Individual traits ~ N(mean, sd^2), sampled once per individual, clipped
to the channel range. Sensor noise from 3.1 is added per observation.

| kind          | hue           | size          | elong         | texture       | limbs |
|---------------|---------------|---------------|---------------|---------------|-------|
| fuzzit LIGHT  | N(0.42,0.015) | N(0.35,0.020) | N(0.20,0.020) | N(0.15,0.020) | 4     |
| fuzzit DARK   | N(0.58,0.015) | N(0.35,0.020) | N(0.20,0.020) | N(0.15,0.020) | 4     |
| skit          | N(0.43,0.020) | N(0.34,0.020) | N(0.21,0.020) | N(0.16,0.020) | 4     |
| snapper       | N(0.05,0.015) | N(0.48,0.020) | N(0.30,0.020) | N(0.20,0.020) | 4     |
| warden        | N(0.72,0.010) | N(0.60,0.015) | N(0.80,0.020) | N(0.10,0.015) | 2     |
| grass         | N(0.30,0.020) | N(0.10,0.015) | N(0.35,0.030) | N(0.50,0.030) | 0     |
| rock          | N(0.85,0.020) | N(0.50,0.080) | N(0.30,0.050) | N(0.70,0.060) | 0     |
| burrower      | N(0.95,0.015) | N(0.25,0.020) | N(0.50,0.020) | N(0.85,0.030) | 6     |

Designed separations:

- skit vs fuzzit-LIGHT: every appearance channel differs by <= ~0.7
  individual sd and ~0.5 sensor sd -- statistically inseparable on sight
  in any realistic number of glances. Identity is behavioral.
- fuzzit LIGHT vs DARK: hue means differ by 0.16 = 8 sensor sd -- easily
  separable on sight, yet ALL behavior is identical. Correct outcome:
  one concept with a widened/bimodal hue edge, or a split that merges
  back; wrong outcome: two stable concepts that never merge AND diverge
  behaviorally, or oscillating split/merge churn. (The spec's Lambda merge
  test and monitor-gated splits are exactly what is under test; note the
  categorical/Dirichlet gap declared in spec Section 13 -- a bimodal value
  on NG machinery is a known hard case, which is why it is in the gym.)
- rock size/texture sd is 3-4x other kinds: a wide-valued but stable and
  behaviorally inert kind -- widening with zero behavioral evidence.
- snapper, warden, grass, rock, burrower are each cleanly separable on
  sight.

### 3.3 Relation channels (per attended pair, per tick)

For every unordered pair (i, j) of attended tokens (at most C(5,2) = 10
pairs per tick), the front end emits:

| type       | range      | noise | p_occ | quantity                          |
|------------|-----------|-------|-------|-----------------------------------|
| dist       | [0, 33]   | 0.30  | 0.05  | Euclidean distance between cells  |
| head_x     | [-1, 1]   | 0.05  | 0.05  | cos(bearing i -> j)               |
| head_y     | [-1, 1]   | 0.05  | 0.05  | sin(bearing i -> j)               |
| ddist      | [-3, 3]   | 0.20  | (b)   | dist(t) - dist(t-1), true cells   |

(b) ddist present only if BOTH objects were attended on the previous tick
(computed from true correspondence by the front end, like optical flow).
ddist is the load-bearing chase/flee/graze signal: approach < 0,
flee > 0, mutual rest ~ 0.

Bearing is emitted as (cos, sin) to avoid circular-statistics machinery
the NG edges do not have; both components are ordinary bounded scalars.

### 3.4 Attention model (saliency, deterministic given seed)

At most m_att = 5 tokens attended per tick (within the spec's m_att = 8
bound, keeping pair count small). Whole-grid saliency with a locality
prior; no learner control (passive observer).

Maintain attention centroid c_t (float coords; init = grid center).
Per object o with true speed v(o) (cells moved last tick) and distance
d(o, c_t):

    s(o) = 1.0 * v(o)
         + 2.0 * event(o)          # 1 if o ate / was eaten / caught /
                                   #   was caught / respawned this tick
         + 0.8 * exp(-d(o, c_t) / 6)
         + 0.3 * U(o)              # U ~ Uniform(0,1) iid per tick
         - 1.5 * ior(o)            # 1 if o attended in ALL of the last
                                   #   3 ticks and v(o) == 0 else 0

Attend the top-5 objects by s (no threshold -- always exactly 5 tokens,
fewer only if fewer than 5 objects exist, which does not occur here).
Then c_{t+1} = mean cell of the attended set. The inhibition-of-return
term makes attention rove: static scenes get sampled around, moving
scenes lock on. Events (catches, eats) yank attention, so interactions
are reliably observed. The locality prior keeps most ticks within one
zone, making the zone half of the situation label meaningful.

NO TRACK HINTS (G1): the learner NEVER receives object ids, in any run.
Instance tracking is learner-side and part of the architecture under
test (architecture.md Section 4); LearnerScene has no id field and
gym_api.strip_and_shuffle removes object_id, so this is structural, not
a config flag. The former `provide_track_ids` flag is DELETED. Object
ids exist only on GymScene.ObjectObs for truth.jsonl scoring. Respawn
after a catch or an eat ISSUES A NEW object_id (the object file is
destroyed); the same individual reappearing elsewhere is, to perception,
a new instance -- identity across the gap is exactly the learner's
problem. Fuzzit respawns keep their traits and are recorded in
GymScene.lineage (old_id -> new_id) for harness-side audit only.

--------------------------------------------------------------------------
## 4. Observation schema and API (numpy-only)

Single file `src/gyms/gridcreatures.py`, depends on numpy only.
Python 3.10. CONFORMED to the binding contract src/interfaces.py
(arch 2.2-2.3, IC-3: one gym step = one learner tick = one snapshot):

    class GridCreaturesGym:            # implements the Gym protocol
        def __init__(self, config: dict | None = None): ...
        def extractor_registry(self) -> list[ExtractorSpec]: ...
        def relation_registry(self)  -> list[RelationSpec]: ...
        def action_space(self)       -> list[str]: ...   # [] (passive)
        def reset(self, seed: int)   -> GymScene: ...    # tick 0
        def step(self, action)       -> GymScene: ...    # one tick

The gym emits GymScene (interfaces.py): objects are ObjectObs with
harness-only object_id / kind / occlusion_level and a FeatureMap of
(present, value) pairs; relations are one RelationObs per (pair,
channel); context_label is the situation type; events / lineage /
true_state per the I2 truth schema. Ground truth lives ONLY in
GymScene's harness-only fields; the learner receives the stripped,
shuffled LearnerScene from gym_api.strip_and_shuffle (which this module
never imports). Morph sublabels ride in the object_id prefix
("fuzzit-light#3"), kind stays "fuzzit".

Determinism: reset(seed) feeds named numpy child generators (world
init/traits, policy randomness, occlusion, sensor noise, saliency
jitter) so ablations change one stream without perturbing the others.
Identical seed => identical run, per the mission brief.

Config keys (all with the defaults above): grid_size, period, phase
lengths, populations per kind, occlusion rates, night hue degradation,
m_att, grass_respawn_delay, target_ticks (sets the K7 arrival tick,
G6). Defaults define the canonical benchmark; ablations must be
reported as such.

--------------------------------------------------------------------------
## 5. Ground truth summary

- OBJECT KINDS: 7 (fuzzit, skit, snapper, warden, grass, rock, and the
  late-arriving burrower, G6). Sublabels for analysis only: fuzzit-light,
  fuzzit-dark (carried in the object_id prefix).
- SITUATION TYPES: 4 (day/night x meadow/rockfield), recurring on the
  160-tick cycle and with attention drift. Headline context scoring
  excludes PHASE_TRANSITION and MIXED_ZONE marked ticks (G4).
- Correct concept<->kind mapping for matching_success_rate: majority-label
  purity plus ARI, per the mission brief. The morph analysis additionally
  reports whether fuzzit maps to one concept (widening, correct) or two
  stable never-merged concepts (over-split) -- scored via the sublabels.
- Interaction events (eat, catch, respawn) are logged with tick and cell
  so prediction scoring can condition on them.

--------------------------------------------------------------------------
## 6. Predictive scenarios (what "prediction works" means here)

Verification rule (G3): this gym defines NO verification tolerance. The
single confirm rule for the whole experiment is IC-2 (the used
transform's Student-t predictive vs the delta background, LLR > 0,
threshold-free), applied by the learner and analysis.py -- never by the
gym. The former gym-local 3*sigma rule is DELETED. Token
absence/presence predictions verify by literal presence. The harness
scores each scenario over its qualifying tick set.

VALENCE (G7): a tick on which a CATCH occurs carries valence = -1.0
(modest observer stakes on predation); all other ticks carry 0.0. This
makes the spec's v-dependent terms (novelty boost, monitor boundary
lowering, theta_m shift) execute on real nonzero input at catch ticks
rather than being dead code, per critic O5/G7. The magnitude is a
convention ([C], one v0 unit), recorded in implementation-choices.md.

P1. GRAZER-APPROACH. Qualifying: attended Fuzzit with an attended grass,
    day. The world truth is ddist(Fuzzit, grass) < 0 on ~90% of steps
    (greedy) toward the NEAREST grass. Success: learner's ddist
    predictions for the pair verify at a rate approaching the policy's
    own noise ceiling (~0.9 when the attended grass is the nearest).
    Tests relation-transform acquisition on (grazer-concept, day-*).

P2. NIGHT-CHASE / DAY-DORMANCY. Qualifying: attended Snapper with
    attended prey. At night truth is approach (ddist < 0, speed ~ 1);
    by day truth is persistence (speed ~ 0). Success: after acquisition,
    prediction flips with the context, i.e. the night contexts select an
    approach transform and the day contexts select persistence, and
    prediction_success on Snapper speed/ddist channels is high in BOTH
    phases. Failure symptom: one concept-marginal transform used
    everywhere (mediocre in both phases). Tests (Concept, Context) keying
    -- the central reason contexts exist.

P3. FLEE-BIFURCATION (the cat-is-not-a-dog test of this gym). Skits
    match the fuzzit concept on sight (designed overlap). Their behavior
    then contradicts it: ddist to nearby creatures INCREASES while
    fuzzit's transform predicts approach-to-grass / sleep; night motion
    contradicts sleep. Success: identity monitors accumulate on skit
    chains and fire; re-arbitration bifurcates a skit concept from the
    entity's own record; subsequent skits reassign to it (no skit_2);
    eventually skits win at match time via behavior-history and the
    ontology reaches 2 stable concepts over {fuzzit, skit}. Metrics:
    bifurcation_count ~ 1 for this pair (not 0, not many), post-split
    purity of both concepts, monitor_fire_rate declining after the split.

P4. MORPH-WIDENING (the anti-P3). Dark-morph Fuzzits are 8 sensor sd
    from light morphs in hue but behaviorally identical. Clean success:
    ONE stable fuzzit concept whose hue edge widens (or a transient
    split that the Lambda merge test absorbs, spec 8.3); no oscillation.
    REPORTED-PHENOMENON (G5, reclassified from WRONG pending an author
    ruling): TWO stable never-merged morph concepts. Whether a
    feature-driven stable split of behavioral twins counts as failure is
    a theory call (the tex individuates concepts by what they predict,
    favoring merge; the spec's Lambda test legitimately lets a bimodal
    hue channel favor split); the run report must surface the outcome
    with data attached so the author can rule. The UNAMBIGUOUS failure
    remains oscillating split/merge churn. Metrics: final concept count
    over fuzzit tokens; merge_count small and eventually 0; no recurring
    split/merge cycle. The rock kind (wide size/texture, inert) is the
    no-behavior control.

P5. PATROL-PRECISION. Warden movement is deterministic. Success: after
    acquisition, Warden speed/heading (and dist/ddist to any co-attended
    static object) predictions verify at near 1.0 on straightaways, and
    the corner errors either persist at the known 4/76-per-lap rate
    (acceptable: persistence-grade transform) or fall further if the
    architecture refines corner contexts (better). Warden is the upper
    bound on achievable prediction sharpness in this gym; if even Warden
    predictions fail late in training, the failure is architectural or
    implementational, not environmental.

P6. DUSK-SWITCH. Qualifying: the 12 dusk and 12 dawn ticks each period.
    Truth: Snapper flips policy; light channel ramps; situation label
    flips mid-ramp. Success: context re-match (day-* -> night-*) happens
    within a few ticks of the label flip (context monitor firing, spec
    4.2), after which P2 predictions recover. Metrics: context_matching_
    rate around phase boundaries; transient prediction_failure spike
    width (should be bounded and shrink as dusk contexts sculpt).

P7. EAT-VANISH. Qualifying: attended Fuzzit 8-adjacent to attended
    grass, day. Truth: grass token absent next tick (eaten), replaced
    nowhere nearby for 20 ticks. Success: the learner acquires the
    removal transform on (grass-concept, day-meadow-with-adjacent-
    grazer) or at least stops paying persistence-failure on eats;
    scored as verification rate of grass-presence predictions on
    qualifying ticks. Tests transform acquisition for object
    disappearance, not just value deltas.

P8. LATE NOVELTY (G6). Qualifying: ticks after the Burrower's gated
    arrival (60% of target ticks). Truth: a never-seen, cleanly distinct
    kind appears when p_new is at its floor regime and incumbent priors
    are strong. Success: novelty wins the argmax on early burrower
    tokens (a new concept is acquired, not a forced assignment to an
    incumbent); acquisition happens within a small number of burrower
    attendances. Failure symptom: burrower tokens permanently absorbed
    into rock or warden with no novelty_won event.

Cross-cutting success criteria (mission-brief failure modes, gym-
specific): concept_count should settle near 7 (6 before the burrower
arrives, plus possibly a small number of part/abstraction concepts);
context_count near 4 (plus possibly dusk/dawn refinements); creation
rates falling; no collapse of fuzzit/skit/grass/snapper into one
concept; matching cost bounded.

--------------------------------------------------------------------------
## 7. Why this gym stresses the architecture where it matters

- Beh-only identity (skit vs light fuzzit) makes the e-process monitors,
  the shadow hypothesis, frozen-null scoring, and reassign-vs-bifurcate
  arbitration all load-bearing -- appearance argmax alone CANNOT solve
  this gym.
- Bimodal appearance with identical behavior (fuzzit morphs) plus a
  wide-valued inert kind (rock) tests widening vs splitting from both
  directions, including the declared NG-on-bimodal weak spot.
- Day/night x zone gives 4 honestly recurring situation types with a
  kind (snapper) whose transforms MUST be context-keyed to predict well,
  so context acquisition is not decorative.
- Night hue degradation couples occlusion tolerance (expected-but-absent
  never disqualifies) to the exact ticks where behavioral evidence
  matters most.
- Eat/catch/respawn events test appearance/disappearance transforms and
  give saliency honest interaction events.
- No track hints ever (G1): scene assignment and learner-side track
  binding are load-bearing in every run, as architecture.md Section 4
  requires; tracking quality is measured offline against harness-only
  object ids, never assisted.
- Everything is measurable against exact ground truth (kinds, sublabels,
  situations, events, positions) that the learner never sees.

--------------------------------------------------------------------------
## 8. Implementation plan and estimate

Single-file gym (~450-600 lines with the extractor and truth logging),
numpy only, plus a ~100-line smoke-test script (runs 2000 ticks, prints
event counts, channel means/sds per kind for a sanity check against the
tables above, and situation-label occupancy). No learner code here.

- Day 1: world dynamics + policies + events + determinism plumbing.
- Day 1.5-2: extractor front end (occlusion, noise, night degradation,
  speed/ddist correspondence), attention model, observation schema.
- Day 2-2.5: truth logging, calibration export, smoke test, doc pass.

Estimate: 2.5 days. External dependencies beyond numpy: none.
