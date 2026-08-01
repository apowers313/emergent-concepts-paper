# Gym Proposal: ObjectWorld

Author: independent gym-designer agent, 2026-07-31.
REVISED 2026-07-31 by the gym implementer, applying the adversarial
critic's required modifications O1-O5 (proposals/critic-verdict.md
Section 1.6): O1 conform to the architecture.md GymScene contract (one
gym step = one snapshot with an attended SET of up to m_att = 8 objects;
slots and snapshot_end dropped), O2 add the mimic kind and withdraw the
boulder/pebble mule claim, O3 document the separability requirement in
sigma_f units, O4 late-gate the spinner kind, O5 wire valence (decision
recorded in implementation-choices.md).
Status: revised proposal, implemented in src/gyms/objectworld.py.
Implementable in numpy-only Python 3.10. ASCII only.

This document specifies a continuous 2D object world with 13 ground-truth
object kinds, 6 recurring situation types (the ground truth behind
Contexts), kind-specific and context-conditional dynamics, occlusion, a
saliency/attention model that delivers an attended set of up to m_att = 8
objects per gym step (one gym step = one learner tick = one snapshot,
per architecture.md IC-3 / critic I1), relation measurements between
attended objects, and a hidden ground-truth channel for harness scoring.
Nothing in the ground-truth channel is ever visible to the learner.

Design goals, mapped to the mission brief:

- Enough kinds (13) with overlapping attribute distributions that
  collapse and explosion are both live failure modes.
- An appearance-twin, behavior-distinct kind pair (grazer/mimic, O2):
  static features CANNOT separate them; only behavior over time can.
  This makes the monitor/shadow/bifurcation machinery (spec Section 6)
  load-bearing rather than decorative.
- A late-gated kind (spinner, O4): absent from all rosters until 60% of
  the run's target ticks, testing acquisition after p_new has decayed
  into its floor regime.
- Recurring situation types with distinct rosters, relations, and
  physical parameters, so Contexts are real and re-matchable.
- Kind-specific dynamics (static, ballistic+bounce, pursuit, flee,
  oscillation, rotation, growth, melt, hatch) so transforms are real.
- CONTEXT-CONDITIONAL dynamics (the same kind behaves differently in
  different situation types) so (Concept, Context)-keyed transforms are
  necessary, not decorative -- this is the part most gyms omit and the
  part the architecture most needs tested.
- Occlusion and partial observability at several grains (per-feature
  dropout, lighting-dependent channels, full occlusion behind large
  objects) so expected-but-absent scoring is exercised constantly.
- Rare event-gated features (hardness on contact) so low-criteriality
  edges exist.
- Appearance/disappearance events (hatch, catch/respawn, melt-away) so
  instance tracking and the novelty ledger are stressed.

--------------------------------------------------------------------------
## 1. World and state representation
--------------------------------------------------------------------------

The world is a single square room re-dressed per episode: coordinates
[0, 20] x [0, 20], continuous, discrete time, dt = 1 tick.

### 1.1 Per-object state (numpy struct-of-arrays)

For each live object i:

  kind_id      int in 0..11            (HIDDEN)
  inst_id      int, unique forever     (HIDDEN)
  pos          float[2] in [0,20]^2
  vel          float[2]
  size         float > 0
  color        float[3] in [0,1]^3     (r, g, b)
  texture      float in [0,1]
  hardness     float in [0,1]
  elong        float in [1,4]          (aspect ratio; 1 = round)
  theta        float in [0, 2pi)       (orientation)
  omega        float                   (rotation rate; 0 for most kinds)
  lum          float in [0,1]          (emitted brightness)
  temp         float in [0,1]          (surface temperature)
  phase        float                   (internal oscillator phase)
  age          int (ticks since birth) (HIDDEN)
  mode         int                     (HIDDEN dynamic mode, see 3)
  target_id    int or -1               (HIDDEN: pursuit/graze target)

Per-object attributes are drawn AT BIRTH from per-kind distributions
(Section 2) and then evolve only by the dynamics of Section 3.

### 1.2 Per-episode room state

  situation_type  int in 0..5          (HIDDEN; the ground-truth Context)
  light           float in [0,1]       (drives color/texture visibility)
  ambient_temp    float in [0,1]       (drives melt/hatch dynamics)
  wind_amp        float >= 0
  wind_dir        float in [0,2pi)     (random walk, sigma 0.05/tick)
  episode_len     int (sampled, Section 6)

### 1.3 Global state

  t                global tick counter
  rng              single np.random.Generator(np.random.PCG64(seed))
  attention state  IOR table, current-snapshot slot list (Section 5)

--------------------------------------------------------------------------
## 2. The 13 ground-truth kinds
--------------------------------------------------------------------------

All attribute draws are Normal(mu, sd) clipped to the legal range unless
stated. Color is given as (r, g, b) means with a shared per-channel sd.
"Elong 1.0" means the elongation extractor will not fire (Section 4).

 id  name       size          color (r,g,b)      sd    texture      elong        other birth draws
 --  ---------  ------------  -----------------  ----  -----------  -----------  --------------------------
  0  boulder    N(3.2, 0.4)   (.45,.42,.40)      .03   N(.75,.05)   1.0          hardness N(.95,.02)
  1  pebble     N(0.35,0.08)  (.55,.52,.50)      .04   N(.65,.06)   1.0          hardness N(.90,.03)
  2  bush       N(1.6, 0.3)   (.15,.65,.20)      .05   N(.55,.07)   1.0          hardness N(.20,.05)
  3  grazer     N(1.2, 0.15)  (.55,.38,.20)      .04   N(.45,.05)   1.0          hardness N(.40,.05)
  4  darter     N(0.45,0.07)  (.25,.45,.75)      .05   N(.25,.04)   N(2.2,.25)   speed_pref N(1.6,.2)
  5  drifter    N(0.7, 0.1)   (.85,.80,.88)      .04   N(.15,.04)   1.0          sway_amp N(.15,.03),
                                                                                 sway_omega N(.20,.03)
  6  chaser     N(0.9, 0.12)  (.75,.25,.20)      .05   N(.35,.05)   N(1.6,.20)   accel N(.12,.02),
                                                                                 vmax N(1.9,.15)
  7  glower     N(0.5, 0.08)  (.90,.85,.40)      .05   N(.30,.05)   1.0          lum_omega N(.35,.05),
                                                                                 phase U(0,2pi)
  8  spinner    N(1.0, 0.12)  (.60,.60,.65)      .03   N(.50,.04)   N(3.0,.30)   omega +-N(.25,.04)
                                                                                 (sign 50/50, fixed)
  9  egg        N(0.40,0.05)  (.92,.90,.85)      .02   N(.20,.03)   1.0          temp .75, T_hatch N(90,15)
 10  hatchling  N(0.30,0.04)  (.85,.75,.30)      .05   N(.40,.05)   1.0          temp .70, growth .004/tick
 11  frostling  N(1.1, 0.2)   (.75,.85,.95)      .03   N(.10,.03)   1.0          temp .05, lum .55 const,
                                                                                 melt_rate N(.006,.001)
 12  mimic      N(1.2, 0.15)  (.55,.38,.20)      .04   N(.45,.05)   1.0          hardness N(.40,.05)

Kind 12 (mimic, added per critic O2): its birth APPEARANCE distribution
is IDENTICAL to grazer's on every static channel (size, color, texture,
elong, hardness) -- zero separation in sigma_f units on all of them.
Only DYNAMICS distinguishes them (Section 3): where a grazer SEEKs
bushes and FLEEs chasers, a mimic AVOIDS bushes and FREEZES near
chasers. The mimic is the gym's genuine mule-among-horses instance
(spec Section 13) and the behavior-only bifurcation test (spec 6.4).

Notes on deliberate difficulty:

- boulder/pebble: the original claim that this pair instantiates the
  mule-among-horses regime is WITHDRAWN per critic O2 -- the size gap
  (2.85) is ~7 combined birth-sd, trivially separable. The pair still
  contributes: heavily overlapping color/texture channels mean size and
  (in storm) dynamics carry the split, so edge WEIGHTS matter even
  where the split itself is easy. The mule regime is now carried by
  grazer/mimic (above).
- egg and hatchling share warmth and similar size; they are separated
  by color, dynamics (static vs jitter), and the hatch event.
- glower and frostling both emit brightness; glower's oscillates,
  frostling's is constant. Only dynamics separates the lum channel.
- darter/chaser/spinner are the only elongated kinds; elongation
  presence alone is diagnostic of a 3-way split that values + dynamics
  must finish.

Temp defaults: kinds 0-8 have temp = ambient_temp (so the warmth
extractor, which fires only on DEVIATION from ambient, is absent for
them). Egg/hatchling are warm; frostling is cold.

Lum defaults: 0 for all kinds except glower (oscillating) and frostling
(0.55 constant).

--------------------------------------------------------------------------
## 3. Per-tick dynamics (exact update rules)
--------------------------------------------------------------------------

Order of operations each tick: (1) wind update, (2) per-object dynamics
by kind, (3) interactions (graze, catch), (4) births/deaths (hatch,
melt-away, respawn), (5) wall clamp/bounce, (6) age += 1.

Wind: wind_dir += N(0, 0.05); wind vector w = wind_amp * (cos, sin).

Per kind (all noise Normal unless stated; positions clamped to room):

 0 boulder:   pos' = pos. Nothing ever changes. (Persistence ground
              truth: the terminal fallback rung should succeed here.)
 1 pebble:    pos' = pos + 0.6 * w / max(size, 0.2). In calm rooms
              (wind_amp = 0) a pebble is a small boulder. Context-
              conditional motion.
 2 bush:      size' = size + 0.010 * size * (1 - size / 2.6)  (logistic
              growth, ~+0.01/tick when small). If a grazer is within
              R_graze = 1.5: size' -= 0.02 (floored at 0.4) and that
              grazer's size += 0.002 (capped +0.15 over birth size).
 3 grazer:    mode SEEK if nearest bush within 6.0 else WANDER; mode
              FLEE if any chaser within 3.0 (FLEE overrides).
              WANDER: OU walk  vel' = 0.85*vel + N(0, 0.12)^2,
                      speed capped at 0.5.
              SEEK:   vel' = 0.45 * unit(bush_pos - pos).
              FLEE:   vel' = 1.1  * unit(pos - chaser_pos).
              pos' = pos + vel'.
 4 darter:    ballistic: pos' = pos + vel, |vel| = speed_pref.
              Elastic bounce off walls (reflect component, event
              BOUNCE). Each tick with p = 0.02: re-dart (new random
              heading; event REDART). If a chaser within 2.5: FLEE mode,
              heading = away from chaser, speed = 1.25 * speed_pref.
              theta tracks heading (elongated body points along vel).
 5 drifter:   pos' = pos + 0.5 * w
                     + sway_amp * (sin(sway_omega*t + phase),
                                   cos(sway_omega*t + phase)).
              In calm rooms only the sway remains (small closed loop).
 6 chaser:    target = nearest darter (target_id, re-evaluated each
              tick). vel' = clip(vel + accel * unit(target_pos - pos),
              vmax). pos' = pos + vel'. theta tracks heading.
              CATCH: if distance(chaser, darter) < 0.5: the darter
              DISAPPEARS (event CATCH; instance ends) and a NEW darter
              (fresh inst_id, fresh birth draws) spawns at a uniform
              random wall point 5 ticks later (event SPAWN). Chaser
              vel *= 0.2 (satiation pause).
 7 glower:    pos' = pos + N(0, 0.02)^2 (near-static jitter).
              lum = 0.5 + 0.45 * sin(lum_omega * t + phase).  The
              LEARNABLE structure: delta-lum is a smooth function of
              phase; a persistence prediction is wrong by up to 0.16
              per tick at zero crossings, well above the lum noise
              floor (0.02).
 8 spinner:   theta' = theta + omega (mod 2pi). pos fixed. The
              orientation channel advances by a per-instance constant.
 9 egg:       static. temp' = min(0.9, temp + 0.001) in rooms with
              ambient_temp >= 0.6, else temp' = temp. At age =
              T_hatch (only in ambient_temp >= 0.6 rooms; the clock
              PAUSES in cold rooms): egg instance ENDS, a hatchling
              (fresh inst_id) is born at the same pos (event HATCH).
              Hidden label links the two instances (for auditing how
              the learner handles identity change).
10 hatchling: jitter walk vel' = 0.6*vel + N(0, 0.20)^2, speed cap
              0.35; size' = size + 0.004 (cap 0.9).
11 frostling: in rooms with ambient_temp >= 0.6: size' = size -
              melt_rate; when size < 0.15 the instance ENDS (event
              MELT). In rooms with ambient_temp < 0.6: fully static.
              Context-conditional existence.
12 mimic:     the anti-grazer (critic O2). Mode FREEZE if any chaser
              within 3.0 (vel' = 0; a grazer would FLEE); else mode
              AVOID if nearest bush within 6.0: vel' = 0.45 *
              unit(pos - bush_pos) (a grazer would SEEK toward); else
              WANDER with exactly the grazer's OU parameters. pos' =
              pos + vel'. In bush-free, chaser-free rooms a mimic is
              behaviorally indistinguishable from a wandering grazer
              (acceptable: the separating evidence lives in meadow,
              where bushes are always present). A mimic never grazes,
              so bushes near it keep growing -- a second observable
              contradiction of the grazer transform set.

Interactions produce CONTACT events (used by the hardness extractor,
Section 4): wall bounce (darter), graze contact (grazer-bush), catch
(chaser-darter), and pebble-boulder collision when wind pushes a pebble
within 0.3 of a boulder edge (pebble stops there; event CONTACT).

--------------------------------------------------------------------------
## 4. Feature extractors (the learner's entire percept vocabulary)
--------------------------------------------------------------------------

Every attended object is delivered as a token: a set of (feature_type,
value) pairs. Absent types are simply not in the set. Values are
true_value + N(0, sigma_f), clipped to the range. R_f and sigma_f are
DECLARED to the learner as the innate endowment (spec E1); everything
else is hidden.

 name          range         sigma_f  presence rule
 ------------  ------------  -------  ---------------------------------
 pos_x         [0, 20]       0.05     present unless dropped (occl.)
 pos_y         [0, 20]       0.05     present unless dropped (occl.)
 size          [0.1, 5]      0.02     present unless dropped
 color_r       [0, 1]        0.02     present if vis >= 0.35 (below)
 color_g       [0, 1]        0.02     same
 color_b       [0, 1]        0.02     same
 texture       [0, 1]        0.03     present if vis >= 0.5 and
                                      size >= 0.3
 lum           [0, 1]        0.02     present if emitted lum >= 0.15
 warmth        [0, 1]        0.03     present if |temp - ambient_temp|
                                      >= 0.2 (value = temp)
 elong         [1, 4]        0.05     present if true elong >= 1.2
 orient_cos    [-1, 1]       0.03     present iff elong present
 orient_sin    [-1, 1]       0.03     present iff elong present
 speed         [0, 3]        0.05     present if |pos - prev_pos| >=
                                      3 * 0.05 (3x pos noise floor)
 heading_cos   [-1, 1]       0.04     present iff speed present
 heading_sin   [-1, 1]       0.04     present iff speed present
 hardness      [0, 1]        0.04     present ONLY on a CONTACT event
                                      involving this object this tick

Notes:

- Angles are delivered as (cos, sin) pairs to avoid wraparound; this
  also creates honest feature correlation (cos^2+sin^2=1) that the
  correlation-weight machinery (spec 3.2) should discover in B_fg.
- speed/heading are extractor-level derivatives: the extractor keeps a
  1-tick buffer per attended object holding its last MEASURED position
  (i.e. pos_x/pos_y actually emitted); if the object was not in the
  attended set with a measured position the previous tick, speed and
  heading are ABSENT (partial observability of motion -- attention gaps
  really cost information). Under the O1 attended-set contract most
  scenes fit entirely inside m_att = 8, so these channels are commonly
  present and predictions on them resolve at honest rates (critic 1.4).
- vis (visibility) for the color/texture rules:
  vis = light * (1 - occl_i), occl_i from Section 5.3. In night-glade
  (light 0.15) color and texture are almost always absent; kinds must
  be re-recognized there from size, lum, warmth, and dynamics.
- hardness makes low-criteriality edges real: a darter that has bounced
  is briefly a token with a hardness reading; most tokens never carry
  one.

The 16 extractor types are FIXED for the whole run (primitive
vocabulary; reified compounds are the learner's business, not the
gym's).

--------------------------------------------------------------------------
## 5. Attention, occlusion, and relation measurements
--------------------------------------------------------------------------

### 5.1 Saliency and the attended-set contract (revised per O1)

One gym step = one learner tick = one snapshot (architecture.md IC-3,
binding on all gyms per critic I1). Each step the gym performs
attention itself and returns the full attended SET: the top m_att = 8
objects by saliency (all of them when the scene has <= 8 visible
objects). The spec Section 2 one-token-per-tick binding loop is
compressed under IC-3; within-snapshot arrival (saliency) order is
emulated by the harness's seeded shuffle (IC-4), so the gym emits the
set unordered.

Saliency, used only to pick WHICH objects are attended when more than
8 are visible:

  sal_i = 0.6 * |vel_i|                 (motion)
        + 1.2 * lum_i                   (emitted light)
        + 0.25 * size_i / 3.0           (bulk)
        + 2.0 * new_i                   (1.0 for first 3 ticks of life
                                         or first 3 ticks of episode)
        + 1.5 * event_i                 (1.0 if BOUNCE/HATCH/CATCH/
                                         CONTACT/GRAZE/MELT this tick)
        + 0.3 * U(0, 1)                 (exploration noise)
        - IOR_i

  IOR_i is set to 2.0 when i is attended and halves each tick, so in
  crowded scenes (> 8 visible objects) attention rotates and no object
  is starved forever. Fully-occluded objects (5.3) are excluded.

There are no slots and no snapshot_end flag (both dropped per O1):
tokens are positionally shuffled by the harness every tick, and
cross-time binding is entirely the learner's job (track binding,
spec 2 step 6a).

REVISION (round 3, BUG-7 ruling; implementation-choices.md OW-11):
attention does not attend evidence-free stimuli. If a selected
object's per-channel dropout draws (5.3) leave it with ZERO present
features this tick, the gym filters it out of the attended set
before GymScene emission -- the object was looked at but yielded no
evidence, and an evidence-free token is not a stimulus. The object
stays in the world (and in true_state); its IOR charge stands, so
attention still rotates past it next tick. The emitted attended set
may therefore hold fewer than m_att tokens even in crowded scenes;
saliency selection and the m_att = 8 budget are otherwise unchanged.
Round-2 evidence for the ruling: 26% of probed redundant-spawn views
in ObjectWorld carried zero features (audits/round2-audit-mechanism.md
Section 1, item (iii)) -- views the argmax must hand to novelty by
construction, i.e. gym-validity churn, not learner churn.

### 5.3 Occlusion / partial observability

Three mechanisms, all per tick:

1. PER-FEATURE DROPOUT. Each object has occlusion level
   occl_i = base_occl + crowd_i, clipped to [0, 0.85], where
   base_occl is a situation-type parameter (Section 6) and
   crowd_i = 0.15 * (number of larger objects within 2.0). Each
   non-positional feature is independently dropped with prob occl_i;
   pos_x/pos_y are dropped with prob 0.2 * occl_i.
2. LIGHTING. The vis rule of Section 4 removes color/texture channels
   in dark rooms wholesale.
3. FULL OCCLUSION. If an object's center lies within 0.8 * size_j of
   a boulder j (or any object with size >= 1.5x its own), it is
   invisible: excluded from attention entirely (its track goes dark).
   Moving objects re-emerge; the harness logs OCCLUDE_FULL spans.

This yields the constant partial views the symmetric-absence scoring
must survive: an occluded grazer must keep matching grazer, not spawn
a duplicate.

### 5.4 Relation measurements (revised per O1)

Each step the gym emits relation measurements between every unordered
PAIR of attended objects (at most C(8,2) = 28 pairs per tick). Each
relation observation references the two objects by their indices in
the scene's attended-object list (the harness shuffle remaps them):

 name            range          sigma_r  presence rule
 --------------  -------------  -------  ---------------------------
 rel_dist        [0, 28.3]      0.07     always (both attended)
 rel_bearing_cos [-1, 1]        0.03     always (bearing from the
 rel_bearing_sin [-1, 1]        0.03      lower-index object to the
                                          higher-index one)
 rel_size_ratio  [-3.5, 3.5]    0.05     both size features emitted
                                          this tick (log(s_a / s_b))
 rel_approach    [-6, 6]        0.10     both objects had measured
                                          positions last tick as well
                                          (delta of true rel_dist)

rel_approach is the predator-prey channel: chaser-darter pairs show
persistent negative values (closing) until CATCH; grazer-bush pairs
show closing-then-zero; storm pebbles show common motion (near-zero
mutual approach while both move in room frame).

--------------------------------------------------------------------------
## 6. Situation types, scenes, and episodes (the ground truth of Context)
--------------------------------------------------------------------------

### 6.1 The six situation types

Roster entries are "kind: min-max count", counts drawn uniformly.

 id  name         light  temp  wind_amp     base_occl  roster
 --  -----------  -----  ----  -----------  ---------  --------------------------------
 S0  rock-garden  0.90   0.50  0            0.05       boulder 2-4, pebble 3-6,
                                                       spinner 0-2 [late-gated, O4]
 S1  meadow       0.90   0.75  U(0, .15)    0.05       bush 2-4, grazer 2-3,
                                                       pebble 0-2, frostling 0-1,
                                                       mimic 0-1 [O2]
 S2  pond         0.80   0.50  U(.1, .3)    0.10       darter 2-4, drifter 1-3,
                                                       chaser 1-2, boulder 0-1
 S3  hatchery     0.50   0.80  0            0.15       egg 2-4, hatchling 1-3,
                                                       glower 1-2, bush 0-1
 S4  storm-field  0.60   0.45  U(.8, 1.4)   0.20       pebble 3-6, drifter 2-4,
                                                       boulder 1-2, grazer 0-1,
                                                       mimic 0-1 [O2]
 S5  night-glade  0.15   0.25  U(0, .1)     0.25       glower 2-4, grazer 1-2,
                                                       bush 1-3, frostling 0-1

LATE NOVELTY GATE (critic O4): the spinner kind is absent from ALL
rosters until 60% of the run's target tick count has elapsed (the gym
takes total_ticks at construction; episodes STARTING at tick >=
ceil(0.6 * total_ticks) may include spinners, earlier episodes draw
spinner count 0). No other kind depends on spinners, so the gate does
not distort the rest of the ecology. This tests acquisition when p_new
has decayed to its floor regime and incumbent priors are strong. The
gate tick is recorded in the run config.

MIMIC RARITY (O2): population 0-1 in meadow and storm-field only, so
the mimic is also rare -- the bifurcation evidence arrives slowly, as
the mule-among-horses regime requires.

Every kind appears in at least one type; most appear in two or more,
in different company -- so kind identity must generalize across
contexts while dynamics stay context-keyed. The critical contrasts:

- pebble: static in S0/S1, wind-driven in S4. Same concept, different
  (C, K) transform.
- frostling: melts in warm S1, inert in cold S5. Same.
- drifter: sway-only in calm rooms, wind-dominated in S4.
- egg: hatch clock runs in S3 (warm), pauses if the roster puts one
  elsewhere (it does not by default; noted for extensions).

### 6.2 Episode generation

An EPISODE is one visit to one situation instance:

1. Draw episode_len ~ Uniform{60, ..., 160} ticks.
2. Draw the situation type from the Markov chain below (initial type
   uniform).
3. Draw room params (light, temp, wind) from the type's table row.
4. Draw the roster; instantiate each object with birth draws (Section
   2) at uniform random non-overlapping positions (min pairwise
   center distance 1.0; rejection-sample).
5. Run the dynamics for episode_len ticks.
6. On the first tick of the next episode, emit a SCENE_CUT world event
   in the TRUTH channel (GymScene.events; harness-only per O1 -- the
   learner never sees an episode-boundary signal; its own episode
   boundary is the committed context switch, IC-1).

A hard scene cut (the agent "walks to another room") is the smallest
honest physical realization of the encounter/episode boundary the spec
leaves open (spec Section 13); the learner-side boundary rule is IC-1
and the gym's SCENE_CUT is scoring ground truth only.

### 6.3 Situation-type transition matrix (rows = from, cols = to)

        S0    S1    S2    S3    S4    S5
 S0   0.10  0.30  0.20  0.10  0.15  0.15
 S1   0.20  0.10  0.25  0.10  0.20  0.15
 S2   0.15  0.25  0.10  0.20  0.15  0.15
 S3   0.10  0.15  0.25  0.10  0.10  0.30
 S4   0.25  0.25  0.15  0.10  0.05  0.20
 S5   0.15  0.15  0.10  0.35  0.15  0.10

Off-diagonal structure gives the episodic timeline learnable
before/after edges (e.g. night-glade -> hatchery at 0.35), while the
low diagonal keeps consecutive same-type visits rare but present.

At 20k-50k ticks with mean episode length 110, a run contains roughly
180-450 episodes, i.e. each situation type recurs ~30-75 times --
plenty of re-match opportunities for Contexts.

--------------------------------------------------------------------------
## 7. Gym interface (numpy-only)
--------------------------------------------------------------------------

Revised per O1: ObjectWorld implements EXACTLY the Gym protocol of
src/interfaces.py (architecture.md 2.2); its former bespoke API
(declared_endowment, Obs/Truth dicts, slots, snapshot_end) is dropped.

  class ObjectWorldGym:              # implements interfaces.Gym
      def __init__(self, total_ticks: int = 30000): ...
          # total_ticks feeds the O4 late-novelty gate only
      def extractor_registry(self) -> list[ExtractorSpec]
          # the 16 types of Section 4; quantization_step None on every
          # channel (all values are continuous with additive Gaussian
          # noise -- no Delta_f <= sigma_f waivers needed)
      def relation_registry(self) -> list[RelationSpec]
          # the 5 types of Section 5.4; all compliant likewise
      def action_space(self) -> list[str]      # [] -- no actions
      def reset(self, seed: int) -> GymScene
      def step(self, action: str | None) -> GymScene

Each GymScene carries (interfaces.py Section 2):
  objects        attended set as ObjectObs (features per Section 4;
                 object_id, kind, occlusion_level harness-only)
  relations      RelationObs list per Section 5.4, indices into objects
  context_label  situation-type name (harness-only)
  valence        -1.0 on CATCH ticks, else 0.0 (O5; the decision is
                 recorded in implementation-choices.md)
  events         WorldEvent list: SCENE_CUT/BOUNCE/REDART/HATCH/CATCH/
                 SPAWN/MELT/GRAZE/CONTACT (harness-only)
  lineage        {egg_object_id: hatchling_object_id} on HATCH ticks
  true_state     {object_id: {feature: noiseless value}} for ALL live
                 objects; the harness lags one tick against it to
                 write true_next into truth.jsonl (I2)

The learner-visible view is produced ONLY by gym_api.strip_and_shuffle
(kind, object_id, occlusion, context label, events, lineage, and
true_state never reach the learner; token order is shuffled and
relation indices remapped).

Determinism: one np.random.Generator seeded at reset(seed) drives
everything (birth draws, dynamics noise, saliency noise, dropout).
Identical seed => identical stream.

### 7.1 What the harness scores with the Truth channel

- matching_success_rate / ARI: attended-token -> matched-Concept
  clusterings vs kind_id (purity via majority-label mapping).
- context_matching_rate: matched Context per snapshot vs
  situation_type.
- prediction scoring: predicted per-channel next values vs next_true;
  the brief requires the verification tolerance be derived from
  sigma_f, not tuned -- next_true makes any such rule auditable after
  the fact.
- monitor/bifurcation audit: HATCH and CATCH/SPAWN events give ground
  truth for when identity SHOULD reopen; OCCLUDE_FULL spans give
  ground truth for when it should NOT.
- ledger audit: SPAWN events (new darter instances of a known kind)
  must not inflate concept-level novelty over time.

--------------------------------------------------------------------------
## 8. Predictive scenarios (what "what will it do next tick" means here)
--------------------------------------------------------------------------

Each scenario names the ground-truth regularity, the channel(s) it
lives on, and the structure a working learner should acquire.

 P1  Ballistic continuation: darter pos advances by vel; predictable
     from speed/heading features. Transform on (darter, pond).
 P2  Wall bounce: darter near wall reverses one heading component --
     a conditional transform; persistence fails by ~2 * speed.
 P3  Pursuit closure: chaser-darter rel_approach stays negative and
     rel_dist shrinks; relation-transform structure (spec 10.6 dog-
     and-frisbee analogue), terminating in CATCH + disappearance.
 P4  Flee onset: darter/grazer heading flips away when a chaser
     closes within radius -- context-and-relation-conditional.
 P5  Wind advection: in storm-field only, pebble/drifter displacement
     tracks the (unobserved) wind; per-kind gain differs. The learner
     should acquire (pebble, storm-field) motion transforms while
     (pebble, rock-garden) stays persistence.
 P6  Glower phase: lum advances along a sinusoid; delta-lum is
     locally predictable from recent lum values; persistence is
     measurably wrong at zero crossings.
 P7  Spinner rotation: orient_cos/sin rotate by a per-instance
     constant angle each tick.
 P8  Bush growth and grazing: slow positive size delta, switching to
     negative when a grazer is adjacent (relation-conditional sign
     flip).
 P9  Hatch: egg (static, warm) is replaced by hatchling (jittery,
     yellow) at the same location -- the monitor/bifurcation
     pipeline's natural test: identity must reopen and resolve to a
     different Concept without damaging egg.
 P10 Melt: frostling size shrinks steadily in warm rooms and the
     instance eventually vanishes; in cold rooms persistence is
     exactly right. Context decides which transform wins.
 P11 Persistence baseline: boulders (everywhere) and everything in
     rock-garden; the terminal ladder rung should be sufficient and
     its success rate near 1.
 P12 Respawn: post-CATCH darter spawns are new instances of a known
     kind; correct behavior is recognition (attendance), not
     acquisition -- a direct probe of the novelty ledger.
 P13 Mimic bifurcation (O2): a mimic first matches grazer on sight
     (appearance-identical -- matching it to grazer is CORRECT
     behavior, not an error); its transform outcomes then contradict
     the grazer's (C, K) transforms (away-from-bush headings, freeze
     near chasers, bushes it sits by keep growing), the chain's
     identity monitor accumulates wealth, fires, and re-arbitration
     should BIFURCATE. The spec 6.4 cat-among-dogs sequence, live.
 P14 Late novelty (O4): the first spinner appears after 60% of the
     run; correct behavior is one clean acquisition despite a decayed
     p_new and strong incumbent priors -- the regime where a
     threshold-free argmax could quietly stop acquiring.

--------------------------------------------------------------------------
## 9. Complexity and sizing sanity checks
--------------------------------------------------------------------------

- Objects per scene: 4-13. Attended tokens: up to 8/tick (the full
  scene when it fits inside m_att), 20k-50k ticks total.
- 16 feature types, 5 relation types: comfortably inside the spec's
  "primitive V ~ 10^2-10^3".
- Kind separability, stated in sigma_f units (critic O3). Separation
  on a channel = |mu_a - mu_b| / sigma_f (extractor noise floor);
  cluster-level separability is governed by the COMBINED BIRTH SD,
  quoted alongside, since birth spread dominates extractor noise:
    grazer/mimic:    0 sigma_f on EVERY static channel (identical
                     draws) -- separable by dynamics ONLY. This is
                     the load-bearing inseparable pair.
    egg/hatchling:   size gap 0.10 = 5 sigma_f but only ~1.6 combined
                     birth-sd; color_g gap 0.15 = 7.5 sigma_f, ~2.8
                     birth-sd -- genuinely overlapping clusters.
    glower/hatchling: color channels 0.7-1.4 combined birth-sd apart
                     (critic's computation); re-separated by lum
                     presence and dynamics.
    boulder/pebble:  size gap 2.85 = ~142 sigma_f, ~7 birth-sd --
                     trivially separable (mule claim withdrawn, O2).
  REQUIREMENT (O3, binding on the harness per critic I4): every run
  must compute and report the APPEARANCE-ONLY clustering baseline
  (k-means at k = true kinds + nearest-centroid over noiseless static
  feature vectors) with purity/ARI under the same treatment as the
  learner's, plus the between-kind channel separation table in sigma_f
  units. The learner's matching purity is interpreted AGAINST that
  baseline. The original claim that "purity ~1.0 from features alone
  should NOT be reachable" is downgraded from assertion to MEASURED
  QUANTITY: the appearance baseline can plausibly cluster most
  bright-room kinds, and grazer/mimic guarantee it cannot reach 1.0;
  if the measured baseline nonetheless lands ~1.0, the world constants
  must be revised per Section 10 before any headline run counts.
- Ground truth for failure modes: collapse => purity ~ per-kind base
  rate; explosion => concept count >> 12 with flat creation rate;
  prediction failure => per-scenario success rates (P1-P12) let the
  auditor localize WHICH regularity never got learned.
- Estimated implementation: the dynamics are all O(n^2) worst case
  with n <= 12, so a pure-numpy (even pure-Python-loop) implementation
  runs 50k ticks in well under a minute.

--------------------------------------------------------------------------
## 10. Parameter provenance and tuning discipline
--------------------------------------------------------------------------

Every constant above is a WORLD parameter (physics of the toy
universe), not a learner parameter; the learner receives only
declared_endowment(). Constants were chosen so that:

- every kind's dominant dynamic exceeds its channel's noise floor by
  >= 3x (learnable), and
- at least two kind pairs sit close enough that early coarse merging
  is expected and later splitting is required. The mule-among-horses
  regime (spec Section 13) is instantiated by grazer/mimic (O2:
  appearance-identical, behavior-distinct); the earlier claim that
  boulder/pebble instantiated it is WITHDRAWN (the pair is ~7 combined
  birth-sd apart on size -- trivially separable; critic 1.1).

Valence (O5): CATCH ticks carry valence -1.0 (observer stakes on
predation); all other ticks carry 0.0. This makes the v-dependent
terms (novelty boost, monitor boundary lowering, log(1 + |v|/v0))
execute on real nonzero inputs in pond episodes rather than being dead
code. The decision and its classification are recorded in
implementation-choices.md under the objectworld module heading.

If piloting shows a regularity is unlearnable for a boring reason
(e.g. a channel drowned by dropout), adjust the WORLD constant, log
the change in implementation-choices.md, and re-run all seeds; never
adjust learner-side constants to fit this gym.
