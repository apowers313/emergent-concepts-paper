# Survey of Existing Installable Gym Environments

2026-07-31. Independent survey per mission-brief.md. Question answered:
is any EXISTING installable Python environment suitable as a test gym for
the clean-room matching/acquisition/prediction architecture, and what shim
would each need? All install and runtime claims below were actually
executed on this machine (Python 3.10.12, numpy 2.0.1); nothing is assumed
from memory.

## 0. What the learner needs from a gym (from the spec)

From architecture-spec.md Sections 0-2 and 7, the learner consumes, per
tick:

- One or more attended object tokens (FeatureGroups), each a set of typed
  features: presence of feature type f, and for value-carrying types a
  scalar value x with a declared extractor noise floor sigma_f and
  calibrated range R_f. The value base measure is Uniform over R_f, so
  the harness must be able to state R_f and sigma_f honestly.
- Relation measurements between attended objects (distance, orientation,
  and their changes) feeding Context matching.
- Per-object next-step outcomes: the learner predicts typed deltas
  (transforms keyed to (Concept, Context)) and each prediction is settled
  against the next observation.

So a suitable gym must NATURALLY yield:

1. Multiple ground-truth OBJECT KINDS (roughly 5-20) whose instances
   recur, so Concepts have something to converge to.
2. Recurring SITUATION TYPES (co-occurrence patterns / scene regimes), so
   Contexts have something to converge to, ideally with context-
   conditional dynamics (same kind behaves differently in different
   situations -- this is what exercises (Concept, Context) transforms).
3. RELATIONS between simultaneously present objects (positions at
   minimum).
4. Predictable PER-OBJECT DYNAMICS that differ by kind (and ideally by
   situation), with enough regularity that a correct ontology predicts
   well and an incorrect one predicts badly. If almost everything is
   static, the persistence transform (fallback rung L6) trivially wins
   and the prediction metric measures nothing.
5. RECOVERABLE GROUND TRUTH: the harness (never the learner) must be able
   to read each attended instance's true kind, the scene's true situation
   type, and instance identity over time, for purity/ARI scoring.
6. Long stable runs: 20k-50k steps per run without the environment
   degenerating.

One requirement that NO existing environment provides directly and every
candidate needs a shim for: continuous, noisy APPEARANCE features from
which kind must be inferred bottom-up. Existing environments represent
kind as a categorical label (a type enum, a semantic id, a sprite). The
learner must never see that label; the shim has to synthesize a
continuous feature profile per ground-truth kind (e.g. a fixed per-kind
vector of feature-type values, emitted with sigma_f noise each
observation). This is a real and honest caveat, discussed in Section 4.

## 1. Install reality check (executed, not assumed)

The mission brief says "gymnasium is NOT installed; network installs may
not be available." Both halves turned out FALSE on this machine as of
2026-07-31:

- gymnasium 0.29.1 was ALREADY installed (with ale-py 0.8.1 and pygame
  2.5.1) and ran CartPole successfully.
- pip install --user WORKS with network access. Actually executed:
  - minigrid: already present (3.1.0), imports and runs.
  - crafter: installed cleanly (1.8.3), runs.
  - pettingzoo: installed 1.26.1; this UPGRADED gymnasium to 1.3.0.
    Side effect noted: pip check now reports stable-baselines3 2.1.0
    wants gymnasium<0.30 (we do not use SB3, so harmless). minigrid
    still runs under gymnasium 1.3.0 (verified).
  - MPE: pettingzoo 1.26 no longer ships pettingzoo.mpe; the scenarios
    moved to the separate package mpe2. Installed mpe2 1.1.0; runs, and
    exposes full entity ground truth.
  - procgen: installed 0.10.7, imports, and creates envs at runtime
    (coinrun verified) -- but see Section 2.5, it is unsuitable anyway.
  - ocatari: installed 2.2.1. Needed ale-py upgraded to 0.12.0 (bundles
    Atari ROMs, no AutoROM step); after the upgrade OCAtari extracts
    object lists from Pong (verified: Player/Ball/Enemy with xy and wh).
  - nle (NetHack): installed 1.3.0 and imports. Not runtime-stress-tested.

So the custom-vs-existing decision can be made on MERIT, not on install
feasibility. Caveat for reproducibility: the environment now has
gymnasium 1.3.0 (upgraded as a side effect); any harness should pin what
it imports.

## 2. Candidate assessments

### 2.1 Classic control (CartPole, MountainCar, Pendulum, LunarLander...)

Unsuitable, plainly. One controlled body, zero object diversity, no
kinds, no situations, no relations. The observation is a single state
vector, not a scene of objects. Nothing to acquire an ontology OF.
Mentioned only to rule the family out explicitly.

### 2.2 Minigrid / BabyAI (minigrid 3.1.0, runs; BabyAI envs bundled)

- Object kinds: key, door, ball, box, goal, lava, wall, agent -- about 8
  types, times 6 colors as a natural value-carrying feature. Verified
  ground truth: env.unwrapped.grid.get(i,j) returns typed objects with
  color and state (e.g. door open/locked), plus agent_pos/agent_dir/
  carrying. Ground truth is PERFECT and trivial to read.
- Situation types: per-env layouts recur across procedural resets
  (DoorKey room-pair, MultiRoom chains, Dynamic-Obstacles arena). Cycling
  3-5 env ids gives 3-5 coarse ground-truth situation types, plus
  within-env phases (before/after door opened).
- Relations: grid coordinates give distance/orientation directly.
- Dynamics: THE WEAK POINT. Almost every object is static; the only
  changes are agent-caused (pickup, door toggle) and, in
  Dynamic-Obstacles, drifting balls. With a random-walk attention policy
  the overwhelmingly correct prediction is "no change", so the
  persistence rung dominates and prediction_success_rate saturates
  without testing transform acquisition. Doors opening on key contact is
  a genuine context-conditional event but rare per run.
- Steps: episodes are short but resets are cheap; 50k steps fine.
- Shim: iterate the grid (or the 7x7 egocentric view for honest partial
  observability), emit one token per non-wall cell within an attention
  budget; synthesize per-kind continuous appearance features (Section 4);
  positions as value features with declared sigma_f; door/box state as a
  feature. Small: 1-2 days.
- Verdict: GOOD for acquisition/identity/context metrics, WEAK for the
  prediction half of the mission. Usable as a secondary gym only if
  paired with a dynamics-rich one, and even then Dynamic-Obstacles
  variants should be in the mix.

### 2.3 Crafter (1.8.3, runs) -- BEST SINGLE-ENV FIT

- Object kinds: verified ground truth on reset seed 0: internal world
  object registry held Player 1, Cow 44, Zombie 18, Skeleton 7 (each with
  .pos, .health); the semantic map (info['semantic'], 64x64 int ids)
  showed 14+ distinct material ids in one world (grass, water, stone,
  tree, sand, coal, iron, diamond, lava, table, furnace, plant, ...).
  Roughly 16 material kinds + 4 creature kinds ~= 20 ground-truth kinds,
  naturally frequency-skewed (grass everywhere, diamond rare) -- which is
  exactly the regime the Good-Turing novelty prior is supposed to handle.
- Situation types: the strongest of any candidate. Biomes (grassland,
  forest, beach/water, cave/mountain, lava zone) are spatial regimes with
  distinct member distributions; day/night is a temporal regime that
  CHANGES DYNAMICS (zombies appear and are aggressive at night). Biome x
  day/night gives ~8 ground-truth situation types, derivable by the
  harness from the semantic map around the player plus the world daylight
  variable (env._world.daylight exists, verified readable; its cycle
  period was not observed to advance in a 300-noop probe -- the day
  length is long -- so the harness must verify the cycle empirically
  before using it as a label).
- Relations: all positions on one grid; distance/orientation trivial.
- Dynamics: genuinely diverse and kind-dependent: cows random-walk,
  zombies pursue the player (context-conditional: mostly at night),
  skeletons keep distance and shoot arrows (arrows are fast linear
  movers), materials persist, saplings grow. This is the only installable
  single-agent env surveyed where (kind, situation) -> transform
  structure is real and learnable.
- Ground truth: semantic map for materials; internal ._objects for
  creatures with exact positions -- instance identity for creatures is
  recoverable by reading the object registry directly (objects are
  persistent Python objects, so the harness can use id(obj) as the
  ground-truth track id; no tracking heuristic needed).
- Steps: continuous open world; on player death the env resets, which the
  harness treats as an episode boundary. 20k-50k steps fine. The player
  needs a policy; a scripted random-walk-with-survival policy (avoid
  lava/water, flee zombies) is ~half a day and keeps episodes long. The
  learner OBSERVES; it does not control.
- Shim: attended-token selection from the local view around the player
  (attention budget m_att ~ 8: nearest creatures first, then salient
  materials), per-kind synthesized appearance features + position
  features, relation measurements between attended tokens, ground-truth
  logging (kind, situation, track id) on the side. 2 days.
- Risks: creature counts fluctuate (spawning/despawning); semantic-id ->
  kind mapping must be read from crafter's engine tables rather than
  hardcoded; pixels are never used (ignore obs, read state), which is
  fully supported.
- Verdict: RECOMMENDED PRIMARY. It is the only existing env that supplies
  all of kinds + recurring situations + context-conditional per-kind
  dynamics at once, with cheap perfect ground truth.

### 2.4 PettingZoo MPE, now mpe2 (1.1.0, runs) -- BEST CONTINUOUS FIT

- Object kinds: entity classes are agent / adversary / lead-adversary /
  landmark / food / forest (simple_world_comm holds all six; verified:
  6 agents + 5 landmarks with named roles). Only 4-6 kinds, but kinds
  differ in native continuous properties (size, max speed, color) --
  appearance needs less synthesis than in grid worlds.
- Situation types: THE WEAK POINT. One arena, no biomes, no phases. The
  harness can manufacture situation diversity by cycling scenarios
  (simple_tag / simple_spread / simple_world_comm) as ground-truth
  situation types, plus regime labels within a scenario (chase-active vs
  idle by adversary-prey distance). Workable but partly harness-defined.
- Relations: continuous 2D positions and velocities; relations are the
  native currency of these scenarios (pursuit = approach relations).
- Dynamics: verified double-integrator physics with damping: per-step
  position deltas follow the velocity state (probe: delta tracks
  0.075*vel within damping). Adversaries pursue, prey flees; landmarks
  are static. Per-kind, relation-driven, honestly noisy through the
  agents' action randomness. Prediction is a real test: persistence loses
  to a learned inertial transform, which is exactly the discrimination
  the metric needs.
- Ground truth: perfect: env.unwrapped.world.entities exposes every
  entity's name (role), p_pos, p_vel each step; instance identity is
  free (fixed entity list).
- Steps: max_cycles is a constructor arg (verified accepted at 10^6);
  agents need a policy -- uniform random actions produce meandering
  pursuit, or one pip-free scripted heuristic per role makes dynamics
  crisper. Learner observes only.
- Shim: the SMALLEST of any candidate: read entities, emit noisy feature
  tokens + pairwise relations, log ground truth. 1 day.
- Verdict: RECOMMENDED SECONDARY. Complements Crafter with genuinely
  continuous values (native fit to the NG/Student-t machinery and the
  sigma_f/R_f endowment) and relation-driven dynamics; its situation
  story is thin and must be harness-augmented.

### 2.5 Procgen (0.10.7, installs AND runs)

Unsuitable despite installing. Observation is 64x64x3 RGB only (verified:
obs dict has only 'rgb'); object state lives in a C++ core with no Python
API. Recovering ground-truth kinds would mean writing a vision system,
whose errors would corrupt the scoring. Rejected.

### 2.6 OCAtari (2.2.1 + ale-py 0.12.0, runs) -- viable third option

- Verified: OCAtari('ALE/Pong-v5', mode='ram', obs_mode='obj') yields
  per-frame object lists with category, xy, wh (Pong: Player, Ball,
  Enemy). Supports ~40 games; ROMs bundled with ale-py 0.12, no license
  step needed.
- Kinds: 3-10 per game; cycling several games (Pong, Breakout, SpaceInvaders,
  Freeway) gives kind diversity AND makes each game a natural ground-truth
  situation type with radically different dynamics -- a strong test that
  contexts gate transforms.
- Dynamics: rich per-kind (ball ballistics + bounces, enemy sweeps, car
  streams in Freeway). Positions are integer pixels; sigma_f is honest
  (RAM extraction is near-exact, so declare sigma_f ~ 1px).
- Concerns: instance identity across frames is only partially maintained
  by OCAtari (needs a nearest-neighbor track layer in the harness, whose
  errors then contaminate "ground truth" -- flagged honestly); a policy
  is needed per game to keep play non-degenerate; per-game extraction
  quirks are known in the OCAtari literature. Shim 2-3 days.
- Verdict: good third environment for a later cross-context
  generalization run; not first choice for the initial prove/disprove
  runs because its ground-truth tracking is the least clean.

### 2.7 NLE / NetHack (1.3.0, installs and imports)

Installable, but a poor first test: enormous kind vocabulary (hundreds of
glyphs), extremely nonstationary dynamics, random policies die in dozens
of steps, and dynamics are event-driven and hard to score for per-object
prediction. Would be an interesting STRESS gym after the architecture
survives controlled ones. Not recommended now.

### 2.8 Not tested, ruled out on spec

- dm_control / MuJoCo: continuous physics but no object-kind diversity or
  situation structure; bodies are a fixed articulated morphology.
- Griddly, MiniHack, VMAS, gym-sokoban: nothing they add over the
  candidates above for THIS test (sokoban static; MiniHack rides on nle;
  Griddly adds engine complexity for grid worlds minigrid already gives).

## 3. Comparison table

Legend: ++ strong, + adequate, - weak, x fails.

  Candidate    kinds  situations  relations  dynamics  ground-truth  shim
  classic ctrl   x        x          x          x           x         n/a
  minigrid       +        +          +          -          ++         1-2d
  crafter       ++       ++          +         ++          ++          2d
  mpe2           -        -         ++         ++          ++          1d
  procgen        x        x          x          x           x         n/a
  ocatari        +        ++         +         ++           +         2-3d
  nle           ++        +          +          -           +         big

## 4. The honest cross-cutting caveat: appearance features are ours

No existing environment emits continuous appearance features per object;
they all represent kind categorically. Whatever we choose, the shim must
map ground-truth kind -> a synthesized continuous feature profile
(fixed per-kind means over a feature-type vocabulary, emitted with
declared sigma_f noise, some types present per-kind with some
probability to exercise presence/occlusion machinery). Consequence: the
SEPARABILITY of kinds in feature space is set by our shim parameters,
not discovered in the wild -- the same criticism a fully custom gym
faces. What existing environments still contribute that a custom gym
would have to invent (and might unconsciously rig): object populations
and frequency skews, spatial co-occurrence structure, situation
recurrence, and per-kind dynamics that were designed for a game, not for
our architecture. That independence is the main scientific value of the
existing-env route, and it is worth the shim. The shim's feature-profile
generator must be seeded and logged so auditors can check that kinds were
neither trivially separable nor impossibly overlapped (e.g. report
between-kind profile distances in sigma_f units).

## 5. Recommendation

Existing environments ARE suitable; the custom route is not forced.
Concretely:

1. PRIMARY: Crafter behind an observer shim. Approx. 20 ground-truth
   kinds, ~8 situation types (biome x day/night), context-conditional
   creature dynamics, perfect cheap ground truth, indefinite run length.
2. SECONDARY (different character, per the protocol): mpe2 (MPE)
   scenarios behind a thin shim. Continuous native values and velocities,
   relation-driven pursuit dynamics, fixed entity identity; situation
   types provided by scenario cycling.
3. OPTIONAL THIRD, later: OCAtari multi-game for a strong
   contexts-gate-transforms test, once its track-layer caveat is priced.

Shared work either way: the kind->feature-profile synthesizer, the
attended-token selector (attention budget, nearest/salient first), the
relation measurer, the ground-truth logger (kind, situation, track id
per attended token), and the JSONL metrics writer -- one shim library
used by both gyms. Estimate: shim library 1.5 days + Crafter adapter and
survival policy 1.5 days + MPE adapter 1 day = about 4 days of
implementation before learner integration.

If the orchestrator prefers total control of ground-truth statistics
(exact kind frequencies, exact situation schedules, dial-a-difficulty),
a custom numpy gym remains a defensible alternative -- but it should be
justified on that ground, not on installability, which this survey
disproves as an obstacle.
