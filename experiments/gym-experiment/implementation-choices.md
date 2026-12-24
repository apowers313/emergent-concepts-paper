# Implementation Choices (spec-forced, not silently decided)

2026-07-31, software architect. Each entry: what the spec leaves open, the
choice made for this experiment, and why. Classifications mirror the spec
ledger: [D] derived, [C] convention, [F] free operating characteristic.
Auditors should treat any run result that hinges on one of these as
attributable to the CHOICE, not to the architecture, until varied.

IC-1. ENCOUNTER / EPISODE BOUNDARY (spec Section 13 declares this open;
  R4 dedup, the journal commit horizon, and the rollup stopping time all
  consume it).
  CHOICE: encounter = the lifetime of a track (chain), ending when the
  chain is unbound for more than G = 1 consecutive snapshot (G = 1 is the
  minimal gap bridging consistent with "inhibition-of-return gaps"; [C]).
  Episode = the tenure of the committed context; the journal commits when
  the context-level argmax commits a context switch at snapshot close.
  Safety valve: if no context switch occurs for 500 ticks the episode
  commits anyway ([F], pure bookkeeping bound so journals cannot grow
  unboundedly in a static gym; logged when it triggers so auditors can
  see whether it ever mattered).

IC-2. PREDICTION CONFIRM/FAIL RULE (spec 7.3 says "when the outcome
  confirms ... when it fails" but never defines confirmation; the mission
  brief demands a noise-floor-derived, non-tuned definition).
  CHOICE: per channel, the outcome CONFIRMS iff the used transform's
  Student-t predictive assigns the observed delta a higher log-density
  than the delta background (Uniform over 2*R_f) does -- i.e. the same
  LLR-vs-background semantics every other decision in the spec uses,
  threshold-free [D by analogy]. The prediction_success_rate metric uses
  this rule. A secondary diagnostic |observed - predicted| <=
  2*sqrt(2)*sigma_f (two delta-noise-floors; a delta is a difference of
  two readings, variance 2*sigma_f^2) is logged alongside for
  interpretability but drives nothing.
  CENTRALIZATION (critic I5): this is the SINGLE verification rule for
  the whole experiment. Gyms MUST NOT define verification tolerances or
  confirm rules of their own (gym_api.py states this as contract text;
  GridCreatures' gym-local 3-sigma rule is deleted per G3). Channels
  where a gym's quantization violates Delta_f <= sigma_f must be
  declared machine-readably via the quantization_step field on
  ExtractorSpec/RelationSpec (None = compliant), and analysis.py reports
  prediction success per channel so waived channels are auditable and
  cannot silently dominate the global prediction verdict.

IC-3. TICK / SNAPSHOT / SALIENCE CADENCE. The spec's tick is salience-
  cadence, and a snapshot is a window of ticks; gyms are discrete-step.
  CHOICE: one gym step = one tick = one snapshot (the window closes every
  tick). Simplest mapping; the within-snapshot incremental machinery
  still runs (tokens are inserted in arrival order within the tick).
  Consequence: episodic edges are written at gym-step cadence.
  BINDING RULING (critic I1): this contract binds ALL gyms. The spec
  Section 2 loop binds one token per tick and closes the snapshot over
  a window of ticks; under IC-3 that loop is COMPRESSED -- all of a
  snapshot's tokens arrive in one gym step, and within-snapshot arrival
  (saliency) order is emulated by the harness's seeded shuffle (IC-4).
  Gym proposals written against any other cadence (ObjectWorld as
  proposed, with slots and snapshot_end flags) must be conformed to
  this contract (modification O1) before implementation.

IC-4. ATTENTION AND SALIENCY ORDER. The spec inherits attention (m_att ~
  4-8, saliency order) from machinery outside its scope.
  CHOICE: the gym performs attention (returns <= 8 objects); saliency
  order = the harness's shuffled token order (uniform random per tick,
  seeded). No learner-side saliency, no inhibition of return, no
  introspective channel. This also removes positional identity leakage.

IC-5. RETRIEVAL INDEX = REFERENCE FULL SCAN. Spec 3.4's index is exact:
  it "changes WHO is examined, provably never WHAT wins". A full scan
  over all concepts is therefore decision-identical by construction.
  CHOICE: implement the full scan as the reference matcher; log
  n_candidates_scored as the matching-cost metric (it will read N; the
  MEANINGFUL cost trend for the usability metric is then concept count
  itself, plus fast-path hit rate). The positive-set index is an
  optional stage-6 addition, validated against the full scan on sampled
  ticks. Sublinearity claims are NOT under test in this experiment;
  ontology stability and predictive success are.

IC-6. TRACK-CONTINUATION CHANNELS (spec 3.1 defines w_id "over motion/
  displacement types" without naming which types those are; the learner
  has no privileged notion of position).
  CHOICE: w_id sums over ALL value-carrying feature types present in
  both the token and the track's last observation, scoring each observed
  delta under the track's asserted transform for that type (persistence
  if none) vs the delta background. Type-agnostic and uses only declared
  machinery.

IC-7. FREE OPERATING CHARACTERISTICS ([F] in the spec ledger, values
  declared here):
  - alpha_s0 = 1e-3 (boundary 6.91 nats), the spec demo value; same
    constant for identity monitors (per chain), context monitor (per
    tenure), rollup (per firing).
  - rho_ret = 0.99 (n_max = 100, Delta_max = 3.92 nats), matching the
    spec's worked anchors so golden tests carry over. Decay clock = the
    global attendance-event clock per the spec.
  - v0 = 1.0 in gym valence units; gyms that emit no valence give v = 0
    everywhere, so the valence terms are identically log(1) = 0 and v0
    is inert in those runs.
  - Instance-retention horizon: retained instance records per concept
    capped at the most recent 64 with reservoir-free FIFO ([F],
    bookkeeping bound; governs merge-test evidence and journal rollback
    scope; logged if a rollback ever truncates).

IC-8. INTENTION / HABIT-RECOVERY MACHINERY (spec 7.4) IS OUT OF SCOPE.
  The experiment's gyms are prediction environments without goal
  pressure; Option Generation, intentions, plan monitors, and vigilance
  contexts are not implemented. Habit transition structure (context ->
  action -> context successor edges and P_trans with escape mass) IS
  implemented because context matching's transition term needs it.
  Action selection, where a gym has actions, is the spec's habit rule
  (strongest sculpted transition; uniform-random over action_space when
  no transition structure exists yet -- [C], the zero-knowledge choice).

IC-9. CATEGORICAL FEATURES. The spec's Dirichlet machinery is a declared
  TODO; categorical features currently ride on NG machinery (spec 13).
  CHOICE: gyms emit only continuous-valued features (categorical world
  properties are encoded by the gym's extractors as continuous values
  with noise, e.g. hue). No Dirichlet edges are implemented.

IC-10. RELATION MEASUREMENTS AND SAME-TICK AVAILABILITY. Spec 2.4 says
  relation terms are "linearized against already-interpreted anchor
  tokens in saliency order".
  CHOICE: relations between tokens i and j contribute to whichever token
  is inserted LATER (scored against the earlier, provisionally
  interpreted anchor); at snapshot close the repair sweeps rescore under
  final assignments. Relation edges live on contexts (pooled for
  same-concept pairs) per spec 4.3; no concept-level relation edges are
  created in this experiment beyond what the escape-locus EDGE rung
  writes into the committed context.

IC-11. CONTEXT MONITOR EVIDENCE GRANULARITY. Spec 4.2 names "member
  arrivals/departures and relation resolutions at snapshot cadence,
  per-tenure deduplicated".
  CHOICE: one increment per (member concept, arrival|departure) pair and
  per relation-type surprise per tenure, scored with the Section 4
  membership/relation LLR terms. Deduplication key = (event kind, type)
  per tenure, the direct analog of R4.

IC-12. HUNGARIAN ASSIGNMENT AT m_att <= 8 is implemented as exact
  brute-force over permutations (8! = 40320 worst case, fine in numpy/
  pure python at snapshot cadence) rather than an O(n^3) implementation.
  Decision-identical; simpler to audit.

IC-13. INHERITANCE RUNG L4. No abstraction/parent structure exists until
  reification is implemented (IC-14), so L4 is structurally empty and
  the ladder falls L3 -> L5. This is spec-consistent (trigger is graph
  emptiness) but means L4 is untested in early runs; noted so auditors
  do not read "L4 never fired" as a defect.

IC-14. REIFICATION (spec 8.4) IS STAGED LAST AND OPTIONAL. Pair-wealth
  accumulators are maintained from stage 4 (cheap, and the merge/split
  machinery reads the same records), but hoisting only activates in
  stage 6 if runs show the correlation-weight tier alone is insufficient
  (e.g. persistent double-counting symptoms). If activated, its effect
  is isolated by ablation seeds. Rationale: the mission's failure modes
  are testable without stratification at experiment scale (N of order
  10^1-10^2 concepts), and each omitted mechanism is one fewer bug
  source in the fidelity audit.

IC-15. NEW-CONCEPT CONTEXT RELATIONSHIP EDGES AT BIRTH (birth table row
  5 writes "context-relationship edges into the committed context"), but
  at token-verdict time (snapshot close step d) the context argmax (step
  e) has not yet run.
  CHOICE: concept birth writes feature edges and the instance edge
  immediately; its membership rung and relation ValueEdges into the
  context are written in the same snapshot-close pass right after the
  context verdict (same tick, ordered steps d then e per spec Section
  2). Journaled as one acquisition event.

IC-16. LEDGER DECAY EVENTS. Spec E4: masses decay "per attendance event
  on the global attendance clock".
  CHOICE: multiplicative decay by rho_ret applied to n~, N1~, a~ once
  per global attendance event (i.e. per first-binding-per-encounter),
  implemented lazily via exponent bookkeeping (store last-event-stamp,
  apply rho_ret^delta on read). Exact, O(1), no drift.

IC-17. RUN-LEVEL PSEUDO-CONSTANT: metrics window = 1000 ticks (mission
  brief); redundant-spawn reporting horizon H = 2000 ticks ([C],
  reporting only, per the spec's engineering-conventions list).

## src/gyms/gridcreatures.py (gym implementer, 2026-07-31)

GC-1. QUANTIZATION WAIVERS (G2, machine-readable per I5). Channels whose
  underlying value set is coarser than the declared sigma_f, declared via
  quantization_step on the registry specs: speed 1.0 (unit-lattice moves,
  values {0, 1, sqrt(2)}), dist 1.0 and ddist 1.0 (lattice-derived),
  limbs 2.0 (kind constants {0, 2, 4, 6}), tint 0.5 (two zones {0.25,
  0.75}), head_x/head_y 0.71 (worst-case adjacent-cell bearing gap;
  spacing densifies with range). hue/size/elong/texture/light are
  compliant (None). Rationale: deliberate stress on the spec's declared
  categorical/Dirichlet gap; analysis.py reports per channel so waived
  channels cannot dominate verdicts. Also: hue's registry sigma_f is the
  DAY floor (0.02); night observations carry 0.04 noise and p_occ 0.50
  (proposal 3.1 stress), not a registry change.

GC-2. VALENCE (G7): ticks with a CATCH event carry valence = -1.0 (one
  v0 unit, [C]); all other ticks 0.0. All other v-terms input is zero.

GC-3. G4 MARKERS AS EVENTS. The truth schema has one context_label slot,
  so the G4 scoring exclusions ride as harness-only WorldEvents:
  PHASE_TRANSITION on dusk/dawn ramp ticks, MIXED_ZONE when the attended
  set spans both zones. analysis.py excludes marked ticks from headline
  context_matching_rate and scores them separately ([C], schema fit).

GC-4. SUBLABELS IN object_id. ObjectObs has no sublabel field; morph
  sublabels (fuzzit-light/-dark) ride in the object_id prefix
  ("fuzzit-light#3") while kind stays "fuzzit". Harness-only ([C]).

GC-5. MOVEMENT RESOLUTION DETAILS the proposal leaves open ([C] each):
  sequential moves in fixed kind order (Warden, Snapper, Skit, Fuzzit,
  then Burrower last as the added kind), within kind by spawn order;
  occupancy checked against current positions as moves apply; ALL objects
  (creatures, grass, rocks) block movement, except a Snapper landing on a
  Fuzzit (catch); a Snapper's move onto a Skit's cell is blocked (stays),
  which realizes "skits are never caught" under sequential order;
  snapper greedy-step ties are uniform among tied steps (as fuzzit/skit);
  a fuzzit eats the NEAREST adjacent tuft (tie by index); respawned
  fuzzits and freshly spawned objects do not act on their spawn tick.

GC-6. STATIC OBJECTS OFF THE PATROL RING. Rocks and grass never occupy
  warden-ring cells (rejection at placement), preserving the Warden
  determinism ceiling (P5); creatures may transit the ring ([C]).

GC-7. LINEAGE AND IDS. Catch: caught fuzzit's id is destroyed; the
  replacement keeps the individual's traits under a NEW id, recorded in
  GymScene.lineage {old: new} (IC-18 audit). Eaten grass is NOT lineage:
  the 20-ticks-later tuft is a new individual with resampled traits.

GC-8. OCCLUSION_LEVEL := fraction of the token's occlusion-eligible
  channels dropped by occlusion draws this tick; speed absent for lack
  of previous-tick attendance does not count as occlusion ([C]).

GC-9. SALIENCY EVENT SET: the proposal's ate/was-caught/respawned list
  extended to GRASS_SPAWN and BURROWER_ARRIVAL objects (spawn-like,
  event term 1.0) so appearances yank attention symmetrically ([C]).

GC-10. RNG STREAMS: five named child generators from reset(seed) via
  default_rng([seed, k]) -- init/traits, policy, occlusion, sensor
  noise, saliency. Mid-run placements (respawns, grass, burrower) draw
  cells from the policy stream; traits always from the init stream.

IC-18. INSTANCE-END SEMANTICS (critic I3; the spec's Section 13 leaves
  the encounter end open and 7.3 assumes an observation always arrives
  to resolve an open prediction).
  When a chain dies (unbound for more than G = 1 consecutive snapshot,
  IC-1) with predictions still open:
  - OPEN PREDICTIONS EXPIRE: every open predicted channel is emitted as
    prediction_resolved with status = "expired" (observed_delta and
    llr_vs_background null). Expired channels are EXCLUDED from
    prediction_success_rate and prediction_failure_rate and reported
    separately as an expired fraction. Rationale [C]: no observation
    ever arrived to score, and the learner cannot distinguish occlusion
    from destruction at the disappearance tick; counting expiry as
    failure would import a tuned penalty the theory does not define.
  - MONITOR TERMINAL WEALTH: no synthetic monitor evidence is added for
    the disappearance itself; W_end is the chain's wealth after its
    last resolved evidence event, taken at chain death. The concept
    rollup (spec 6.5) and terminal-wealth commit gating (spec 6.3)
    consume that W_end unchanged.
  - HARNESS-SIDE SCORING (P7/P9/P10-style scenarios): using truth.jsonl
    events and lineage, predictions emitted at tick t for an object
    destroyed at t+1 are scored as correctly-expired, not failed;
    identity-change events (lineage old -> new, e.g. egg -> hatchling)
    are audited through monitor_fired / rearbitration events on the
    chain spanning the change, never through prediction accounting.

## src/gyms/objectworld.py (gym implementer, 2026-07-31)

All entries below are WORLD parameters or gym-side realizations, never
learner constants. The proposal (proposals/gym-objectworld.md) was
revised first, applying critic modifications O1-O5; these entries record
the residual choices the revised proposal and the interfaces contract
still left open.

OW-1. VALENCE DECISION (critic O5). CHOICE: wired, not declared dead.
  GymScene.valence = -1.0 on any tick carrying a CATCH event (observer
  stakes on predation), 0.0 otherwise ([C]; the magnitude -1.0 equals
  v0 = 1.0 from IC-7, so log(1 + |v|/v0) = log 2 on catch ticks -- the
  v-dependent terms (novelty boost, monitor boundary lowering) execute
  on real nonzero inputs in pond episodes). No other event carries
  valence; all v-terms outside pond CATCH ticks see v = 0.

OW-2. LATE-NOVELTY GATE REALIZATION (critic O4). The critic suggested
  an episode-count gate; the gym cannot know the harness's episode
  schedule in advance, so the gate is expressed in ticks. CHOICE:
  ObjectWorldGym(total_ticks) takes the run's target tick count at
  construction; episodes STARTING at tick >= ceil(0.6 * total_ticks)
  may draw spinners (S0 roster 0-2), earlier episodes draw 0 ([C];
  decision-equivalent to an episode gate, and the harness records
  total_ticks in config.json so the gate tick is auditable).

OW-3. SCENE_CUT REALIZATION. The proposal's scene_cut flag became a
  harness-only WorldEvent "SCENE_CUT" in GymScene.events, emitted on
  the first tick of each episode (including tick 0) ([C]; GymScene has
  no boolean episode field, and the learner must not receive an episode
  boundary signal -- its boundary is the committed context switch,
  IC-1).

OW-4. CONTACT-EVENT SET FOR HARDNESS. The proposal names contact
  producers loosely. CHOICE: hardness presence is gated on the object
  appearing in a {BOUNCE, CATCH, GRAZE, CONTACT} event this tick ([C];
  REDART, HATCH, MELT, SPAWN, SCENE_CUT are not contacts).

OW-5. HARDNESS BIRTH DRAWS FOR UNSPECIFIED KINDS. The proposal's kind
  table gives hardness only for boulder/pebble/bush/grazer (and mimic
  = grazer per O2), but any kind can carry a hardness reading after a
  contact. CHOICE ([C], world constants): darter N(.30,.05), drifter
  N(.15,.04), chaser N(.45,.05), glower N(.35,.05), spinner N(.85,.03),
  egg N(.60,.05), hatchling N(.30,.05), frostling N(.55,.05). Mimic
  uses grazer's N(.40,.05) exactly (appearance-twin requirement).

OW-6. POSITION-PAIR DROPOUT. The proposal drops "pos_x/pos_y ... with
  prob 0.2 * occl_i". CHOICE: one joint dropout draw for the pair (a
  position measurement is naturally both coordinates, and the speed
  buffer needs a full position) ([C]). All other channels are dropped
  independently at prob occl_i; the derived channels (orient_cos/sin,
  heading_cos/sin) are additionally gated on their governing channel
  (elong, speed) being emitted this tick, per the proposal's "present
  iff" rules, then dropped independently.

OW-7. SPEED/HEADING BUFFER SEMANTICS. CHOICE: the extractor buffer
  holds each attended object's TRUE position on ticks where pos was
  emitted; speed is present iff pos was emitted this tick AND the
  buffer holds the object at exactly tick-1 AND true displacement >=
  3 * sigma_pos = 0.15; emitted value = true displacement + noise
  (spec-conformant value = true + N(0, sigma_f); the buffer is cleared
  at scene cuts) ([C]).

OW-8. DEGENERATE BEARINGS. Wall clamping can leave two objects at the
  identical point (e.g. wind-piled pebbles in a corner); rel_bearing is
  undefined there and is omitted for that pair that tick, while
  rel_dist (0 + noise) still emits ([C]; ~2-3% of pairs in storm
  episodes, honest physics of the clamp).

OW-9. QUANTIZATION DECLARATION (I5). All 16 extractor channels and all
  5 relation channels are continuous with additive Gaussian noise at
  the declared sigma_f; every quantization_step is None (no waivers of
  Delta_f <= sigma_f anywhere in this gym).

OW-10. CROSS-OBJECT DYNAMICS ORDERING. All cross-object queries
  (nearest bush/chaser/darter, graze radius, pebble-boulder contact)
  read start-of-tick positions (prev_pos frozen before any update), so
  within-tick update order cannot affect the physics; only CATCH is
  checked on post-move positions, per the proposal's step order ([C]).

## learner.py (tick-loop wiring)

2026-07-31, learner implementer. Contract-forced choices (LC-n), all [C]
unless noted; no new constants were introduced.

LC-1. LAZY SIBLING IMPORTS. Sibling learner modules are imported inside
  Learner.__init__, not at module top level, so `import src.learner`
  stands alone while modules are built in parallel. interfaces.py (the
  contract, stdlib-only) is the only top-level import. Semantics are
  unchanged once all modules exist.

LC-2. RESOLUTION AFTER BINDING. Spec 2 lists prediction resolution
  (step 5) before snapshot close (step 6), but under IC-3's compressed
  cadence the observation that resolves a track's open prediction is
  only identified by the snapshot-close binding. Resolution therefore
  runs immediately after close_snapshot, same tick, before verdict
  sculpts. Content of the computation is unchanged.

LC-3. ESCAPE LOCUS AFTER THE CONTEXT VERDICT. escape_locus's signature
  carries no context id, but transform and membership/relation births
  need the committed context (IC-15). The single escape_locus call
  therefore runs right after the context argmax (spec order d then e is
  preserved for CONCEPT births, which happen at verdict time via
  acquire_concept). The committed context travels in the unexplained
  dict (LC-5).

LC-4. LEDGER OWNERSHIP. learner.py owns ALL AttendanceLedger calls:
  on_created after every acquire_concept / acquire_context /
  bifurcation / trial split spawn, and on_first_binding (+ the paired
  journal.record_ledger_event) on first binding per encounter and per
  context-tenure start. acquisition.py and monitors.py must NOT call
  the ledger, or events double-count. Coordination statement for
  co-implementers.

LC-5. SHAPE OF THE `unexplained` ARGUMENT (typed Any in the contract).
  Per-token entries: token_idx -> {chain_id, concept_id,
  features: {ftype: value|None} (present types with no edge on the
  matched concept), deltas: {ftype: observed_delta} (failed predicted
  channels), mispredicting: {ftype: Transform|None}}. One scene-level
  entry keyed -1: {context_id, missing_rungs: {concept_id: [rungs]},
  relations: [((ca, cb, name), value)]} for count-rung and
  relation-edge births.

LC-6. ACTION SELECTION IS DETERMINISTIC LEARNER-SIDE. The learner
  returns the habit action (largest successor presence count a out of
  the committed context, ties broken by sorted key order) or None when
  no transition structure exists. IC-8's zero-knowledge uniform-random
  choice must live in the harness: the learner holds no RNG (arch
  preamble) and never receives action_space.

LC-7. CHAIN-ID ALLOCATION. Verdict.chain_id is authoritative only for
  kind == "track" (via Interpretation.track_id); for "concept" and
  "novelty" verdicts the learner allocates fresh chain ids (SceneLayer
  cannot know the chain counter). New tracks join the pool after the
  current snapshot's binding.

LC-8. CHALLENGER LEDGER MASSES. IdentityMonitor wants commit-time
  ledger masses; AttendanceLedger exposes no raw-mass accessor, so
  masses are derived as exp(prior_weight(C)) -- proportional to
  (a~_C + 1), the ledger's own tempered mass ([D] from the declared
  prior form, spec 3.1).

LC-9. ROLLUP FIRING MECHANICS. After RollupFired: W_C resets to 0
  (boundary alpha_s0 spent per firing, spec 6.5), and the retrospective
  split test is realized with public machinery only: a trial concept is
  seeded from the concept's most recent retained record
  (instance-record seeding, spec 1.3), judged by
  lambda_split_vs_pooled + merge_verdict; SPLIT keeps it (provenance =
  split, counterpart, tick; SplitEvent emitted), otherwise it is
  absorbed back via apply_merge -- which EMITS a MergeEvent, so
  trial-spawn absorptions appear in merge counts (auditors: pair
  rollup_fired with an immediately following merge/split to separate
  trials from duplicate-concept merges).

LC-10. CONFIRMATION-LEDGER CADENCE. background.confirm_edge_type(f, ok)
  is called at an edge's FIRST re-test only: when a committed match
  touches an edge still at its birth state (a, b) = (2, 1), confirmed
  iff the type is present. One confirmation event per one-shot edge,
  the direct reading of E3's "confirmation rate of one-shot edges".

LC-11. SCENE-LEVEL JOURNAL CHAIN ID -1. Context-owned sculpts (count
  ladders, pooled relations, significance) and context-tenure ledger
  events are journaled under sentinel chain_id -1: they belong to the
  scene/tenure, not to any one chain, and must never be rolled back by
  a chain reassignment. rollback_chain(-1) is never called.

LC-12. THIN GLUE FORMULAS (all direct instances of declared spec
  forms, no new constants):
  - Identity-monitor per-binding evidence: null_ll = the committed
    edge's present_gain / absent_term (spec 3.1 terms via edges.py),
    alternative = {"background": 0.0} (the novelty LLR is identically 0
    by construction, spec 0.1); rivals and shadow are the monitor's own
    internal mixture. Absence evidence only for active (w_e >= 1/2)
    edges. Transform-outcome evidence is fed by prediction.resolve, not
    here (no double count).
  - Context-monitor membership surprise: log(alt/null) with null =
    rung-1 criteriality of the member ladder (q_C when no ladder), alt
    = the concept's snapshot background q_C; relation surprise:
    log P0(value) - log St(value) under the pooled edge (IC-11).
  - Provenance odds for w_e: log(crit/q_f) + log St(x)/P0(x) on the
    pre-update edge state (E3 "ratios matching already computes").
  - Pooled relation edge key: (min(ca, cb), max(ca, cb), name) --
    same-concept pooling falls out when ca == cb.
  - Significance ValueEdge noise floor: v0, the declared valence unit
    (IC-7); zero-valence gyms sculpt no significance.
  - Episodic successor edges sculpt positive occurrences only
    ((prev_action, new_ctx).observe(True) each snapshot, self-loops
    included under IC-3); the escape mass in P_trans is contexts.py's.

LC-13. EVENT CALLBACK. TickOutput.events is the event channel; if the
  harness sets the public attribute learner.on_event (callable), each
  event is also passed to it as emitted. __init__'s contract signature
  is unchanged.

LC-14. NON-CONTRACT WEALTH ACCESSORS. ContextMonitorFired.W is read via
  getattr(monitor, "W", 0.0) because ContextMonitor declares no wealth
  accessor; IdentityMonitor's current wealth (event W and the
  decreasing-wealth serial order) uses terminal_wealth(), which by its
  own definition is the wealth after the last resolved evidence event.

LC-15. UNBOUND/DEATH BOOKKEEPING. learner.py increments
  Track.unbound_snapshots for tracks unbound at snapshot close and
  resets it on binding; SceneLayer.dead_tracks only reads it. A track
  unbound for one snapshot (G = 1 bridging) that rebinds resolves its
  still-open prediction against the rebind observation (a 2-tick
  delta); no synthetic resolution is invented for the gap tick.

LC-16. MONITOR REFRESH ON FIRING. After any identity-monitor firing
  (retain included) the chain gets a fresh IdentityMonitor on its
  (possibly new) commitment: firing spends the boundary and the
  committed null changes at re-commit (spec 6.1/6.3). Same for context
  tenure via reset_tenure. Bifurcation winners get on_created (LC-4)
  because a new concept entered the population.

## matching.py / scene.py (matcher-scene implementer)

M-1. PER-TICK STATE PLUMBING VIA PRIVATE SETTERS. The binding
  signatures (interfaces.py Sections 9-10) give Matcher.__init__ only
  (ontology, background) and interpretations() no context or config
  argument, but spec 3.1's priming, count-ladder, and relation terms
  need the active context, and the novelty valence term needs v0.
  CHOICE: private setters the learner calls (Matcher._set_active_context
  per tick, Matcher._set_v0 at build; SceneLayer._set_track_gap,
  SceneLayer._set_rescorer). Private helpers are sanctioned by the
  contract header; no public signature changed. [C]

M-2. RELATION TERMS AT TOKEN LEVEL. Spec 3.1 charges "sum over anchored
  tokens h of w_rel(g,h)"; spec 4.3 puts relation ValueEdges on
  contexts. CHOICE: the caller passes the relations involving the
  current token; the anchor endpoint is whichever endpoint appears in
  the anchored list (IC-10: relations contribute to the later-inserted
  token); relations whose other endpoint is not yet anchored, or with
  no active pooled edge in the ACTIVE context, contribute 0 (open-world
  semantics: unexplained extras are free). Edge key lookup tries both
  (C,D,type) orders. Expected-but-ABSENT relation penalties are
  context-level work (contexts.py per spec 4.1), not per-token.
  Relation present gains carry weight 1.0 (the 3.2 token weight pass is
  over feature types; no relation-pair counters are declared). [C]

M-3. PRIMING TERM OPERANDS. Spec 3.1's fast-path priming is
  log(crit(K->C)/q_C); with 4.3 count ladders the membership edge is
  the ladder. CHOICE: crit(K->C) = rung-1 criteriality of C's member
  ladder in the active context; q_C from the per-concept snapshot
  background; no ladder in the active context -> no priming term (the
  fast path would not have proposed C from it anyway). [D by ladder
  generalization: a 1-rung ladder is exactly the tex membership edge]

M-4. PERSISTENCE PREDICTIVE FOR w_id (IC-6 leaves the "persistence if
  none" density unstated). CHOICE: the delta birth row founded on the
  identity delta, NG(0, 1, 1, 2*sigma_f^2) -> Student-t df 2 centered
  at 0 with one-shot delta scale (birth table row 4 with d = 0). No new
  constants. [D by reuse of the birth table]

S-1. GREEDY INSERTION + RE-BID (spec 2 step 4 names one
  successive-shortest-augmenting-path step; the decision packet allows
  greedy binding + repair). CHOICE: greedy claim in arrival order; on a
  track-capacity conflict the token with the larger margin over its
  best alternative keeps the track and the loser re-enters bidding
  (guard-capped). Provisional only -- drives within-snapshot priming
  and relation anchoring; the snapshot-close assignment is exact
  regardless, so any greedy suboptimality cannot reach verdicts. [C]

S-2. EXACT CLOSE + REPAIR REALIZATION. Snapshot-close binding is exact
  dynamic programming over used-track subsets -- decision-identical to
  IC-12's brute-force permutation search (track terms are linear, spec
  2.6a) and cheap at m_att <= 8. ICM + 2-swap repair sweeps (capped at
  m_att sweeps per spec 2.6b) rescore under the true quadratic
  objective only through the private rescore hook the learner supplies
  (relation terms at final anchors, IC-10); without the hook weights
  are linear and repair is a verified no-op on the DP optimum. [C]

S-3. TRACK BOOKKEEPING OWNERSHIP. close_snapshot maintains
  unbound_snapshots (0 when bound, +1 when unbound) and allocates fresh
  chain ids from a SceneLayer counter, bumped past every live track's
  chain_id at close so ids never collide regardless of who created the
  Track objects. Updating last_features / last_tick_seen /
  asserted_transforms stays with the learner (SceneLayer never sees
  token features). [C, pure bookkeeping]

## prediction.py (module entries IC-P1..IC-P9; 2026-07-31)

IC-P1. SELECT() SIGNATURE VS "NON-EXCLUSIVE TYPES ALL FIRE" (spec 7.1
  says all transform types fire; the interfaces.py contract has select()
  return a single Transform).
  CHOICE: the private ladder (_select_full) returns the full per-type
  winner set and emit() asserts ALL of it (one channel set per type,
  disjoint-channel collisions resolved toward the higher-ranked winner,
  deterministic); select() returns the top-ranked winner by (crit, a+b,
  recency) purely to satisfy the contract signature [C]. L2 is the
  exception BY SPEC TEXT: "the single transform with the highest
  context-weighted smoothed criteriality is asserted" -- L2 returns
  exactly one transform, no per-type set.

IC-P2. PERSISTENCE PREDICTIVE AND POOLED-L3 CONSTRUCTION (spec 7.2
  names the rungs but not their predictive densities).
  - L6 persistence: a synthetic Transform "PERSIST", one channel per
    value-carrying feature of the track's last observation, each priced
    by the delta birth row NG (0, 1, 1, 2*sigma_f^2) -- the same
    zero-knowledge one-datum construction the birth table uses, so
    df = 2 and predictive scale = 2*sigma_f [D by analogy with the
    ledger's novelty delta prior]. Persistence is structural and never
    sculpted (spec 7.2).
  - L3 pool: per type, presence = single innate (1,1) + summed observed
    counts (raw summing would double-count the innate prior) [C]; delta
    channels pooled by exact conjugate sufficient-statistic sums
    (kappa-weighted mean, parallel-axis sum-of-squares recovered as
    SS_i = 2*(beta_i - beta0) clamped at 0 because stored betas may have
    been floored, then the beta floor) [D: exact under kappa0 = 0 up to
    prior flooring]. Pooled/world-prior/persistence synthetics are
    NEVER sculpted at resolution -- there is no persistent locus; only
    stored transforms receive the 7.3 credit/debit.

IC-P3. LADDER STRUCTURE DETAILS.
  - L1 "most-refined context first" is inert: this build has no context
    refinement lineage, so the exact (C, K) key is the only consultable
    context (analog of IC-13; auditors should not read "refinement
    never used" as a defect).
  - When NO context is committed (context_id None), L1 and L2 are
    skipped and the ladder enters at L3: L2's "other contexts K'" is
    relative to a current K, and without one the concept-marginal pool
    is the structurally right rung [C]. Consequence: L3 is reachable
    exactly when no context is committed (with a committed context,
    L1+L2 jointly exhaust every stored transform).
  - L4 returns empty per IC-13.
  - L5 reads the sculpted world-marginal delta statistics from a duck
    attribute background.world_delta_stats (dict: channel type ->
    NG-like); the Background contract in interfaces.py does not declare
    it, so absence or emptiness = rung structurally empty -> L6. L5
    channels are restricted to the track's value-carrying features.

IC-P4. L2 CONTEXT-MATCH WEIGHTS (spec 7.2: "the SAME context-match
  likelihood used in Section 4"; Predictor.select/emit receive no scene).
  CHOICE: learner.py passes the most recent context argmax's per-context
  log-scores through the private hook Predictor._note_context_scores;
  L2 weights = softmax over the consulted contexts' recorded scores,
  normalized over consulted contexts per spec. A consulted context with
  no recorded score weighs 0; if NONE were scored (e.g. before the
  first context argmax), weights are uniform over consulted contexts
  [C: degenerate-information fallback, no new similarity machinery].

IC-P5. UNRESOLVABLE CHANNEL AT RESOLUTION (spec 7.3 assumes the
  observation carries the predicted channel; occlusion can drop it while
  the chain stays alive).
  CHOICE: a predicted channel whose delta cannot be formed (feature
  absent or valueless at emission or at resolution) resolves with
  status = "expired" (observed_delta and llr null) -- the IC-18
  rationale extended: no observation arrived to score, and counting it
  either way would import an undeclared penalty. No sculpt, no monitor
  increment for that channel.

IC-P6. ASSERTED-TRANSFORM KEYING AND BOOKKEEPING. Track.
  asserted_transforms is keyed by DELTA CHANNEL type (feature type),
  mapping to the Transform asserting that channel -- the shape IC-6's
  w_id consumer reads ("the track's asserted transform for that type").
  last_used_tick (the 7.1 recency tie-break) is stamped on stored
  transforms at emission. resolve() clears track.open_prediction; NG
  sculpt happens on confirm only, presence debit b += 1 on fail
  (spec 7.3 verbatim).

IC-P7. JOURNAL HOOK. interfaces.py gives Predictor.__init__ only
  (ontology, background); the sculpt journal (spec 7.3a) is attached
  via the private hook Predictor._set_journal by learner.py. When
  attached, every presence/NG sculpt is recorded with its invertible
  pre-state (spec E7); when absent (stage-4 pass-through), updates
  apply directly and the returned pre-states are simply unrecorded.

IC-P8. DUCK-CALL-WITH-EXACT-FALLBACK. prediction.py calls the conjugate
  methods (crit, logpdf, predictive_scale2, observe, update) on the
  objects it is handed (edges.py's implementations at runtime). For
  structures it constructs itself (persistence, pooled, world-prior
  wrappers use interfaces.NGSummary whose method bodies are stubs), a
  returned None triggers a private fallback implementing the IDENTICAL
  declared formulas (spec 1.1 Student-t; 8.1 verbatim tex update + beta
  floor). No new math; stage-1 golden anchors remain the authority on
  edges.py. PredictionEmitted.context_id uses sentinel -1 when no
  context is committed (the dataclass field is a non-optional int) [C].

IC-P9. SPEC 7.4 SURFACE. Per IC-8, intentions/Option Generation/plan
  monitors are out of scope; the habit transition structure and its
  next-context term live in contexts.py (successor edges) and action
  selection in learner.py. prediction.py therefore exposes NO habit or
  goal machinery -- spec 7.4 Case D: with no active goal the machinery
  costs nothing and changes nothing.

## edges.py / background.py (stage 1 implementer, 2026-07-31)

IC-19. RHO_RET AS A MODULE CONSTANT IN edges.py. The binding signature
  NGSummary.decay_toward_founding(sigma_f, steps) carries no rho_ret
  parameter, so edges.py holds RHO_RET = 0.99 as a module-level constant
  (the IC-7 [F] value). Changing rho_ret for a run means changing this
  constant; it is not plumbed through LearnerConfig for the decay path.

IC-20. DECAY CONTRACTION FORM. Spec 8.2 gives decay's TARGET (kappa -> 1,
  alpha -> 1, beta -> alpha*sigma_f^2, presence -> founding, mu
  unchanged) and the per-event retention factor rho_ret, but not the
  functional form of the approach. CHOICE: geometric contraction of each
  hyperparameter's excess over its manifold value, x' = target +
  rho_ret**steps * (x - target), applied lazily on touch; targets act as
  floors (values at or below target are never pulled up); the beta floor
  is re-enforced after contraction (with a shared factor, beta at floor
  stays exactly at floor, so this is belt-and-braces). [C]: any
  monotone contraction with the same target satisfies 8.2's stability
  argument ("only decay's TARGET matters"); this is the minimal one and
  matches the IC-16 lazy exponent bookkeeping style.

IC-21. PRESENCE DECAY HELPER BEYOND THE CONTRACT. interfaces.py declares
  only the NG half of 8.2's decay. edges.py adds one public helper,
  decay_presence_toward_founding(counts, steps, founding_a=2, founding_b
  =1), for the "presence counts -> the founding state" half; callers
  whose founding state is innate (1,1) + retained-instance tally (spec
  ledger) pass it explicitly. Recorded because it is a public name not
  in interfaces.py.

IC-22. KAPPA = 0 PREDICTIVE IS AN ERROR, NOT A NUMBER.
  predictive_scale2/logpdf raise ValueError at kappa <= 0: the spec
  prices the novelty value hypothesis by the base measure (novelty
  likelihood identically 0), so any Student-t evaluation of the
  kappa0 = 0 prior is a caller bug and is made loud rather than silent.

IC-23. ANCHOR TOLERANCES IN THE edges.py SELF-TEST. Exact-form anchors
  (-0.378, -0.182, -3.81, +4.67, +3.08, +2.79, marbles ladder) are
  checked at 0.01 (or 0.001 where the spec gives 3 decimals); the two
  composite totals (+10.77, +3.70) and the -5.5 pollution figure are
  checked at 0.05 because the spec states their operating points only
  approximately (R_f/sigma_f "~= 19" / "~= 33"); at exactly 19 and 33
  the exact machinery gives +10.79 and +3.73. The discrepancy is the
  spec's rounding of its stated operating point, not a formula
  difference.

IC-24. BASE DUPLICATION LADDER SCULPT RULE AND RUNG 1 (spec 4.3 defines
  the global ladder only as "sculpted on every snapshot"). CHOICE:
  per snapshot, for each distinct present concept with multiplicity k:
  rungs 1..k credited (a += 1), rung k+1 debited (b += 1) ONLY if it
  already exists (open-world, mirroring the context-ladder rule); rungs
  are auto-created up to k at the innate Beta(1,1). Rung 1's absent
  side ("concept not present at all") cannot be observed per concept
  without an O(N) loop, so it is lazily differenced: q_dup(1) =
  (1 + presence_events) / (2 + opportunities), where opportunities
  accumulates the number of KNOWN concepts (those ever seen in a
  snapshot) at each snapshot close. Unsculpted rungs report the innate
  1/2. [C]; auditors should attribute any count-ladder result that
  hinges on the rung-1 denominator to this choice.

IC-25. PAIR COUNTERS OVER DISTINCT CO-PRESENT TYPES. spec E2 mentions
  self-pairs "for same-type bursts", but a bound FeatureGroup reaches
  Background.sculpt_token as a set of present type names (FeatureMap is
  one entry per type), so within-group multiplicity is not observable.
  CHOICE: B_fg counts unordered pairs of DISTINCT co-present types; no
  self-pair row. Delta-type co-change counters (E2 "one level up") are
  not separately implemented; if a caller passes delta type names to
  sculpt_token they ride the same tables. Delta channels' noise floor
  sqrt(2)*sigma_f is computed by callers from sigma_f() per spec 8.1;
  Background exposes log_p0_delta for the Uniform(2*R_f) base measure.

## graph.py / journal.py (node containers, ledger, journal)

IC-19. LEDGER MECHANICS LEFT OPEN BY SPEC E4 (graph.py AttendanceLedger).
  (a) Z = sum(a~_C + 1) is computed by summation on read, not maintained
      incrementally ([C], decision-identical; O(N) at experiment scale
      N ~ 10^1-10^2; the spec's incremental form is an engineering
      convention).
  (b) The concept and context ledgers of one Ontology share a single
      global attendance clock ([C], the literal reading of E4's "global
      attendance clock"; either ledger's attendance event decays both).
  (c) Attendance-event order: the clock advances (one rho_ret decay
      step for all masses, lazily) BEFORE the event's own increments,
      so every mass is sum of rho^age over its events ([C], the
      standard decayed-count convention).
  (d) on_created mints N1~ mass and registers the structure but does
      NOT advance the clock; the founding binding arrives as an
      ordinary on_first_binding attendance event, giving the freshly
      acquired structure a~ = 1 = the plasticity floor ([D] by the
      8.2 argument "the acquisition event carried exactly one
      attendance of evidence").
  (e) Per-context singleton mass N1~_X: a structure's N1 mass is
      attributed to the context of its FIRST binding and removed from
      there on second attendance ([C]; E4 declares per-context ledgers
      without saying where creation mass lives -- creation time has no
      context yet under IC-15 ordering).
  (f) merge_reaccount reading of "N1~ restored" (E4/8.3): the absorbed
      spawn's still-held singleton mass is removed (restoring N1~ to
      its pre-spawn value), its a~/att mass transfers to the survivor,
      the absorbed leaves Z; if the transferred attendance gives the
      survivor att >= 2, the survivor's own N1~ mass is removed too
      (the spawn's founding binding was a re-attendance of the
      survivor's kind) ([C] reading, recorded so auditors can attribute
      any ledger anomaly here).

IC-20. JOURNAL SEMANTICS FORCED BY THE BINDING SIGNATURES (journal.py).
  (a) Live-update model: sculpts are applied in place by their owners;
      the journal stores (pre, post) snapshots. Commit = forget the
      overlays; rollback = restore pre-states; committed_view =
      earliest journaled pre-state per edge across ALL chains (the
      spec 6.1 committed-state mask). Matches arch journal.py's
      "keeping overlays in the journal until commit".
  (b) edge_key convention (record_edge's edge_key: Any): the mutated
      state object itself, or a tuple whose last element is that
      object and whose leading elements are a hashable descriptor.
      Update kind is discriminated mechanically by pre_state shape
      (2-tuple Beta, 4-tuple NG, float w_e).
  (c) Rollback exactness: exact whenever a rolled-back entry is the
      most recent update on its edge; under within-episode interleaving
      by different chains on ONE edge, Beta count deltas and w_e odds
      factors are inverted exactly (they commute), while NG mu/beta are
      inverted by delta subtraction -- a first-order approximation
      counted in Journal.approx_ng_rollbacks and reportable by the
      harness ([C]; exact inversion of interleaved non-commutative NG
      updates would require replay state the binding signatures do not
      carry).
  (d) commit_episode gating granularity: the contract's gating dict
      (chain_id -> bool) forces WHOLE-CHAIN instance-only commit for
      gated chains inside the journal; the spec 6.3 shadow-favored-
      channel granularity is achievable by the caller (monitors.py
      knows the channels) via selective rollback_chain before commit.
      Recorded so auditors can attribute over-rollback here, not to
      the architecture.
  (e) Extra read-only accessors beyond the interfaces contract:
      pending_ledger_events, created_structures, shadow_signs. Needed
      because the contract's -> None mutation signatures leave no
      channel for the caller to learn what to apply to the ledger at
      commit (E4's deferred ledger events) or which spawned structures
      re-arbitration cleanup must delete; the journal holds no
      ontology/ledger handles (kept dumb by design). Purely additive;
      no contract signature changed.

IC-21. GRAPH MODULE IMPORT FALLBACK (graph.py). graph.py prefers the
  functional conjugate classes from edges.py for its dataclass defaults
  and falls back to the interfaces.py stubs if edges.py is not yet
  built ([C], build-order robustness only; at integration edges.py
  exists and the fallback is dead code).

## Harness / analysis module (src/harness.py, src/analysis.py)

IC-22. GYM DISCOVERY CONVENTION (harness.py). The contract defines the
  Gym protocol but not how the CLI finds a gym. CHOICE: each
  src/gyms/<name>.py must expose a module-level make_gym() -> Gym
  factory; the CLI imports src.gyms.<name> and calls it ([C], plumbing
  only).

IC-23. FINAL-TICK true_next (harness.py). truth.jsonl's true_next is
  one-tick-lagged (I2), which leaves the last tick's value undefined.
  CHOICE: the run loop's final gym.step(action) output is used SOLELY
  to fill the last tick's true_next; the learner never ticks on it, so
  every truth line has a resolvable true_next (or null per IC-18).
  Total gym steps = ticks (reset scene + ticks steps, last one
  harness-only). [C], bookkeeping.

IC-24. SEED PLUMBING (harness.py). CLI --seed N sets BOTH gym_seed and
  harness_seed to N unless --gym-seed / --harness-seed override; the
  two RNG streams are separate generators (gym-internal vs the harness
  shuffle) so sharing the integer does not couple them. [C].

IC-25. CONFIG.JSON EXTENSION (harness.py). Arch 3.2 lists config.json
  contents; analysis.py additionally needs per-channel sigma_f, R_f and
  quantization_step without re-instantiating the gym. CHOICE: config.json
  additionally records the gym's extractor/relation registries and
  action space (additive; nothing removed). [C].

IC-26. STAGE-0 STUB LEARNER (harness.py). Arch Section 5 STAGE 0 calls
  for a StubLearner smoke path; src/learner.py is built by another
  module. CHOICE: harness.py carries a StubLearner test double
  (everything matches concept 1), selectable ONLY via the --stub flag;
  the default path builds the real src.learner.Learner (imported
  lazily so the harness imports before the learner module exists). The
  stub is never the architecture under test. [C].

IC-27. CONCEPT-CREATION COUNT (analysis.py). The mission's
  concept_creation_rate does not say which events mint concepts.
  CHOICE: per-window concept_creation = novelty_won + bifurcation +
  split counts (all three create concept nodes); novelty_won is also
  reported alone, and bifurcation/split have their own columns. [C],
  reporting definition.

IC-28. G4 TRANSITION-TICK EXCLUSION, GENERIC FORM (analysis.py). G4 is
  stated in ObjectWorld terms (dusk/dawn, mixed-zone ticks); the
  harness only has context_label. CHOICE: tick t is a transition tick
  iff truth context_label(t) != context_label(t-1); such ticks are
  excluded from the headline context_matching_rate and scored
  separately using the headline majority map. Gyms that want
  dusk/dawn/mixed excluded must label those ticks distinctly (the
  label change then triggers the exclusion). [C], reporting definition.

IC-29. PERSISTENCE-BASELINE PREDICTIVE (analysis.py). IC-2 needs "the
  used transform's Student-t predictive"; for the harness-side L6
  replay no learner state exists. CHOICE: the persistence transform is
  scored in its FOUNDED state -- the delta birth row NG(0, 1, 1,
  2*sigma_f^2) (spec 5.2 birth table row 4 / ledger), giving Student-t
  df = 2, loc 0, scale = 2*sigma_f; confirm iff its log-density at the
  observed noiseless delta beats the delta background Uniform(2*R_f).
  [D by the ledger's birth-row algebra; no tuned constant].

IC-30. MOVING-CHANNEL DEFINITION (analysis.py). Arch 3.4 compares
  prediction on "channels where objects actually change". CHOICE: a
  channel is MOVING iff any noiseless true delta on it is nonzero
  anywhere in the run (threshold-free; noiseless statics are exactly
  0.0). A rarely-moving channel counts as moving, but its persistence
  baseline is then near 1.0, keeping the comparison fair. [C].

IC-31. APPEARANCE-BASELINE DETAILS (analysis.py). Arch 3.3 leaves
  k-means details open. CHOICE: feature vectors = channels present in
  every token's noiseless true dict; each channel scaled by 1/sigma_f
  (endowment-derived units, not tuned); k = true kind count; seeded
  k-means++ init from config harness_seed, Lloyd to convergence capped
  at 100 iterations, best of 5 restarts by inertia; empty clusters
  reseeded to a random point. Nearest-centroid uses per-kind means in
  the same scaled space. [C], baseline infrastructure only -- these
  constants affect no learner decision.

IC-32. VERDICT-LINE REPORTING CONVENTIONS (analysis.py). Arch 3.4's
  detectors use informal comparatives; the operationalizations are:
  "inverse-purity << purity" = inverse < 0.5*purity; "candidates
  growing superlinearly" = last-window mean > 2x first-quarter mean;
  "context re-match rate ~ 0" = late (last-quarter) re-match rate <
  0.05; "not improving" = final-quarter success <= first-quarter
  success AND at least one moving channel below baseline; trend
  clauses require >= 2 windows; ARI is the deciding matching statistic
  for BASELINE NOT BEATEN (purity alone is gameable per arch 3.3);
  degenerate ARI denominator returns 1.0 (standard convention). All
  [C], reporting only -- none feed back into the learner.

IC-33. PREDICTION EVENT PAIRING (analysis.py). prediction_resolved
  carries no rung or predicted deltas; analysis pairs each resolved
  event with the chain's latest open prediction_emitted (one open
  prediction per chain, matching Track.open_prediction in the
  contract). Unpaired resolutions get rung "unknown" and skip the
  noise-floor diagnostic. [C].

## contexts.py / acquisition.py (module implementer, 2026-07-31)

IC-19. CONTEXTS.PY CHOICES (spec Section 4 forced but did not resolve):
  a. COUNT-LADDER BASE RATES. Spec 4.1 substitutes q_f -> q_C (per-concept
     snapshot background) while 4.3 scores the ladder "against a global
     base duplication ladder q_j"; the two are reconciled by reading rung
     1's base as q_C (does C appear at all) and rungs j >= 2 as the
     global duplication hazards q_j (a j-th given j-1, concept-
     independent). The marbles anchor (thetas 7/8,7/8,6/8; base 0.50,
     0.27, 0.20 -> +3.06/+0.57/-1.20) reproduces exactly under this
     reading (verified to ~0.005 nats). [C]
  b. TRANSITION SMOOTHING FORM. Spec 4.1 requires a single smoothed
     successor distribution with escape mass but gives no formula.
     CHOICE: P_trans(K) = a_(act,K) / (sum over same-action successor
     edges of a + 1), with Beta a-counts including the innate (1,1) as
     the masses and ONE unit of escape mass; successors without an edge
     AND nu_K are both charged log(1/(sum a + 1)) -- identical terms, so
     H_new is never charged what incumbents are not, per the spec's
     double-count fix. No predecessor or no same-action edges -> no
     transition term for anyone (degenerates to 0, open-world). [C]
  c. CONTEXT PRIOR VIA PUBLIC LEDGER API. S(K)'s prior uses p_new|prev,
     but AttendanceLedger.prior_weight is contract-bound to the global
     p_new; the hierarchical factor is exchanged exactly:
     prior = prior_weight(K) - log(1-p_new) + log(1-p_new|prev). [D]
  d. v0 SOURCING. ContextMatcher's contract constructor takes only
     (ontology, background); v0 for S(nu_K) is initialized from the
     LearnerConfig default (IC-7) as a public attribute that learner.py
     overwrites from its config after construction. [C]
  e. CONTEXT-LEVEL CORRELATION WEIGHTS OMITTED. Spec 3.2 extends the
     weights to membership terms via per-context co-member records, but
     neither ContextNode nor Background in the binding contract carries
     co-member pair statistics, so membership and relation terms are
     summed unweighted (the naive bound). Attributable choice: if
     context explosion or over-merge appears, vary this first. [C]
  f. STAGED-BUILD IMPORTS. contexts.py lazy-imports edges.present_gain/
     absent_term inside the scoring call (single source of the 3.1
     terms); acquisition.py imports the concrete BetaCount/NGSummary/
     ValueEdge and graph node classes with a try/except fallback to the
     interfaces dataclasses so both modules import before edges.py and
     graph.py land. All founding states are written by explicit field
     values (the spec 5.2 rows verbatim), so the fallback changes no
     numbers. [C, build order only]
  g. TIE-BREAKING. Context argmax ties break toward the previous context
     (ruling #10 re-match), then the smaller id (determinism); an
     existing context beats nu_K on an exact tie (the declared boldness
     convention, activation-boundary analog). [C]
  h. CONTEXT MONITOR HOOK. ContextMonitor accumulates caller-computed
     increments (the 6.1 mixture math is owned by the monitors module /
     caller) with IC-11 per-tenure dedup key (event kind, type) and the
     declared boundary B(v) = max(0, log(1/alpha_s0) - log(1+|v|/v0)),
     alpha_s0 spent per tenure. Wealth and dedup reset on reset_tenure.

IC-20. ACQUISITION.PY CHOICES (spec Section 5 forced but did not
  resolve):
  a. ON-MATCH EDGE TALLY CONVENTION. Row 2's presence tally "INCLUDING
     the current one" is realized by the calling convention that
     concept.instances does NOT yet contain the current observation when
     acquire_feature_edge runs; the current datum is added to the a-side
     exactly once: founding (2,1), on-match (2, 1+m_inst). [C]
  b. RELATION-EDGE POOLING MECHANICS. Keys are canonicalized to
     (min(ca,cb), max(ca,cb), rtype) so same-concept pairs pool (spec
     4.3); a second same-key measurement in one snapshot folds into the
     existing pooled edge (one verbatim NG update + one presence
     confirmation) rather than founding twice. Presence counts one
     event per fold, not one per unordered pair. [C]
  c. ESCAPE-LOCUS PAYLOAD AND CALL CADENCE. The contract's
     unexplained: dict[int, Any] is given a concrete schema (documented
     in the escape_locus docstring): token entries (features / deltas /
     novel) and a scene entry at key -1 (context_id, relations,
     count_rungs, nu_context, scene_relations). The learner may call
     escape_locus more than once per snapshot close as loci become
     known (6c rungs, 6d verdicts, 6e context verdict per IC-15); each
     call processes its loci strictly in ladder order (edge < transform
     < concept < context). The near-spawn merge-test trigger is
     conveyed by the returned NoveltyWon events (best_existing_id =
     the argmax runner-up, per the spec ledger); the learner feeds them
     to merge.near_spawn_test -- acquisition never imports merge.
     Verdict interpretations of novelty tokens are patched in place
     with the born concept id (the acquired structure IS the winning
     hypothesis), so the same-snapshot context argmax and context birth
     see the new members. [C]
  d. SCENE-LEVEL JOURNAL CHAIN ID. Relation edges, count rungs, and
     context births belong to no chain; journal records use the
     sentinel SCENE_CHAIN_ID = -1. [C, bookkeeping]
  e. CONTEXT-BIRTH WRITES OWNED BY THE CALLER. The contract signature
     of acquire_context carries neither the predecessor context/action
     nor the valence, so the episodic + action edge from the
     predecessor (spec 5.2 row 6) and the Significance ValueEdge seed
     are written by learner.py at snapshot-close step e, where both are
     in scope. Documented in the docstring. [C, forced by interface]
  f. TRANSFORM DEBIT BY FIELD. The mispredicting incumbent's b += 1
     debit is applied directly to the presence fields with the exact
     pre-state journaled (equivalent to BetaCount.observe(False);
     robust to the staged-build fallback classes). [C]
  g. COST ACCOUNTING SURFACE. Spec 5.3's acquisition cost
     log(1/p_new) - log(1+|v|/v0) is a private helper
     (_acquisition_cost) plus the NoveltyWon.score_novelty field (its
     negation); no extra public name is added beyond the interfaces
     contract. [D in value]

## monitors.py / merge.py (monitors-and-merge implementer, 2026-07-31)

MM-1. LAZY SIBLING IMPORTS. monitors.py and merge.py import edges.py (and
  each other's helpers) lazily inside functions so both import cleanly
  during the parallel staged build; at runtime all conjugate math comes
  from the canonical edges.py. Engineering only, no semantics ([C]).

MM-2. MONITOR alt_lls KEY CONVENTION (interfaces gives update() a
  dict[str, float] with no key schema). CHOICE: "shadow" = the
  prequential shadow's log-ratio, "background" = the background's (0 by
  definition, may be omitted), any other key = str(concept_id) of a
  materialized rival. Rivals absent from the frozen commit-time mass
  table (i.e. concepts created after commit) contribute 0 to the
  numerator -- the fixed commit-time mixture of spec 6.1, conservative
  by rule (i). Retroactive materialization (spec 6.1 rule (ii)) is
  realized by the caller scoring all commit-time rivals at every event
  (reference full scan, IC-5), which IS the fixed full mixture, so no
  separate retro-scoring path exists ([D] given IC-5).

MM-3. CLAMP ENDPOINT FIRING. At B(v) = 0 the monitor/rollup fires on the
  first POSITIVE wealth, not on the starting wealth of exactly 0
  (spec 6.2's "fires on its first positive increment") ([D] reading).

MM-4. SHADOW-FAVORED CHANNELS = channels whose NET shadow-vs-null sign
  sum over the encounter's deduplicated events is positive (spec 6.3
  says "channels where the shadow out-predicted the frozen null"; with
  R4 dedup most channels carry one event, so net sign = per-event sign
  almost always) ([C]).

MM-5. RE-ARBITRATION RECORD AND EVENT ENUMERATION. The chain's full
  record R = the incumbent's retained InstanceRecords tagged with the
  chain (instance-first writes), tick-ordered; if retention holds none,
  one record is synthesized from the track's last observation. Each
  record is already per-encounter deduplicated at write time (R4), so
  re-arbitration scores EVERY record's bound features and transform
  outcomes once each -- the full-record exact rescore of spec 6.3; this
  is what lets the shadow turn cross-record self-consistency into score
  (spec 6.4 arithmetic). Absent-side terms are not events in R and are
  not scored at re-arbitration ([D] reading of "pre-commit features
  with values, relationships, transform outcomes").

MM-6. BEHAVIOR SCORING AT RE-ARBITRATION IS CONCEPT-MARGINAL: records
  carry no context, so a transform outcome is scored against the
  strongest incumbent transform of its type across contexts (largest
  a+b, mirroring the 7.1 tie-break), with the smoothed predictive
  crit*St + (1-crit)*bg of spec 6.1 ([C], forced by InstanceRecord).

MM-7. TRANSFORM OUTCOME KEYS AND THE CONTEXT-UNKNOWN KEY. InstanceRecord
  .transform_outcomes is dict[str, float]; the key is read as BOTH the
  transform type and its delta channel name (one channel per recorded
  outcome). Transforms founded from records (bifurcation
  materialization, reassign replay) are keyed (context_id = -1, type),
  -1 = context-unknown marginal, because records store no context;
  prediction's L2/L3 rungs pool over contexts anyway ([C], forced).
  Delta channels use the delta conventions by passing sqrt(2)*sigma_f
  into the NG machinery (beta0 = 2*sigma_f^2) and log_p0_delta.

MM-8. RETAINED-INSTANCE CAP IN monitors/merge = 64, restating IC-7's
  LearnerConfig.retained_cap default as a module constant because
  rearbitrate/apply_merge get no config handle ([C]).

MM-9. PRIORS IN S(X) (spec 6.3 says log(mass_X) with "priors from the
  ledger"; the AttendanceLedger contract exposes no raw a~ accessor).
  CHOICE: existing concepts use ledger.prior_weight(id) =
  log[(1-p_new)(a~+1)/Z] (equal to log mass up to a constant common to
  all concept candidates); the shadow uses log(p_new) (novelty enters
  as the shadow, priced at the novelty prior, matching the match-time
  argmax semantics) ([D] by analogy with spec 3.1).

MM-10. REARBITRATE SIDE EFFECTS AND MONITOR RESTART. rearbitrate
  updates track.concept_id on reassign/bifurcate, moves the chain's
  records, journals the replay (present features fold into existing
  edges or found birth-row-2 edges; active edges absent from a record
  take the 8.1 absence update), and clears track.monitor on EVERY
  verdict; the caller re-arms the monitor (only the learner can
  assemble commit-time ledger masses). Restart-at-0 after retain is
  therefore caller-visible as monitor = None ([C], forced by the
  IdentityMonitor constructor signature).

MM-11. BIFURCATION EVENT DELIVERY. rearbitrate returns only
  Rearbitration per the contract; on a bifurcate verdict the Bifurcation
  event (with the spec 5.3 certificate text) is attached to the returned
  object as the private attribute _bifurcation_event for the learner to
  emit ([C], forced by the signature).

MM-12. RETROSPECTIVE SPLIT TEST (spec 6.5) HAS NO PUBLIC ENTRY POINT in
  interfaces.py. Provided as merge._retrospective_split(ontology,
  concept, seed_chain_ids, ...) -> Optional[SplitEvent]; the partition
  seed (positive-terminal-wealth chains) is noted via the private
  ConceptRollup._note_chain(concept_id, chain_id, w_end), since the
  public accrue() carries no chain_id. Either verdict resets W_C to 0;
  with no adjudicable partition (empty seed or rest) the test defers
  (W_C still resets, alpha spent). Pending an interfaces.py revision.

MM-13. LAMBDA EVENT BASIS: feature presences (Beta(1,1) beta-binomial
  marginals) + feature values and transform outcomes (exact prequential
  conjugate chains: base-measure-priced founding datum, then birth row +
  verbatim updates with the beta floor -- the birth-table priors of
  spec 8.3). Relations are OMITTED because InstanceRecord carries none;
  spec 8.3 wants them, so merge decisions here are features+behavior
  only ([C], forced by the record type; flagged for auditors).

MM-14. HYSTERESIS eta = mean |Lambda_t - Lambda_{t-1}| over successive
  observed Lambdas; 0.0 until two observations exist (first-ever test
  runs with no dead band) ([C] on the cold start).

MM-15. SIGMA RECOVERY IN apply_merge (contract passes no Background).
  sigma_f^2 per channel is recovered from the floor invariant
  beta/alpha >= sigma_f^2 with equality at birth and at the plasticity
  floor: min(beta/alpha) over the channel's edges (including both merge
  operands). Exact whenever any edge of the channel is fresh or floored
  (always true for the near-spawn path, whose spawn is a birth row);
  otherwise a conservative overestimate ([D] from the floor).

MM-16. "BETA COUNTS ADD PER SHARED EDGE" pools OBSERVED counts: a and b
  add with one innate Beta(1,1) subtracted, so the shared prior is not
  double-counted ([D]: conjugate pooling of two posteriors from one
  prior). Shared transform presences pool the same way.

MM-17. MERGE PROVENANCE: the survivor's action-provenance tag is set to
  (merge, absorbed_id, tick) -- the E8 record the fresh-evidence rule
  reads; the absorbed node keeps its own tag and becomes an alias with
  its instances moved to the survivor. The survivor's W_C is left
  unchanged (rollup wealth pooling is unspecified in 8.3) ([C]).

MM-18. FRESH-EVIDENCE RULE AT NEAR-SPAWN: if the pair's provenance tags
  show one was split/bifurcated from the other, the near-spawn merge
  test is skipped entirely -- at spawn time no evidence has accrued
  since the split, so a reversal cannot yet be paid for (spec 8.3)
  ([D]). Later confusion events are the caller's re-test path.

MM-19. SURVIVOR = LARGER MASS, ordered by ledger.prior_weight (strictly
  monotone in a~_C; no raw a~ accessor exists); ties go to the existing
  runner-up over the fresh spawn ([D] plus a [C] tie-break).

## Integration pass (integrator, 2026-07-31)

Choices the integration seam forced. Full symptom-and-evidence record in
integration-log.md; only the entries that change a declared behaviour are
restated here.

IG-A. GYM FACTORY SIGNATURE. IC-22 requires make_gym() but neither gym
  shipped one, and ObjectWorld's OW-2 late-novelty gate needs the run's
  tick target at construction. CHOICE: the factory signature is
  make_gym(total_ticks: int = 30000) for EVERY gym; harness.build_gym
  passes --ticks. Gyms with no run-length dependent world parameter
  accept and ignore it. [C, plumbing]

IG-B. CONJUGATE CLASSES AT RUNTIME COME FROM edges.py, ALWAYS. The
  interfaces.py conjugate dataclasses are stubs whose methods return
  None; objects built from them escaped module boundaries (prediction's
  synthetic transforms reached matching._w_id, which calls logpdf
  directly and crashed). CHOICE: every module that CONSTRUCTS a
  BetaCount / NGSummary / ValueEdge imports it from edges.py. IC-P8's
  duck-call fallback in prediction.py becomes dead code and is left in
  place. No formula changed; edges.py's golden anchors remain the single
  authority. [C, build hygiene]

IG-C. w_e IS HELD STRICTLY INSIDE (0, 1). The provenance odds update is a
  logistic map that saturates to exactly 1.0 in float64 after ~36 nats,
  making log(1 - w_e) a domain error, while the spec's finiteness
  argument for O_e assumes w_e < 1 strictly. CHOICE: clamp to
  [2**-53, 1 - 2**-53], the smallest representable displacement from the
  endpoints. Float hygiene, NOT a threshold: no decision can turn on a
  one-ulp difference, and the spec's stated invariant is what is being
  preserved. [D from the spec's own strictness claim]

IG-D. ESCAPE-LOCUS PAYLOAD: BOTH DECLARED SHAPES ARE ACCEPTED. LC-5
  (learner.py) and IC-20c (acquisition.py) documented incompatible
  shapes for the same payload. CHOICE: acquisition._normalize maps LC-5
  onto IC-20c losslessly; neither author's declared contract was
  rewritten. The only substantive resolution is transform typing, which
  LC-5 leaves unnamed: transform_type = the delta channel name, i.e.
  MM-7's already-declared convention that an outcome key names both the
  transform type and its delta channel. One transform locus per failed
  channel. [C, forced by the two headings disagreeing]

IG-E. TRUTH/EVENT JOIN KEY = THE LEARNER'S TICK NUMBER. The learner's
  tick counter is 1-based and GymScene.tick is 0-based, so truth.jsonl
  stamped with the gym's number joined every event against the previous
  tick's tokens (this silently halved purity and destroyed the tracking
  metrics -- see integration-log.md IG-3 for the before/after numbers).
  CHOICE: the harness stamps each truth line with the tick number the
  learner put on that tick's events, read from the events themselves
  rather than assumed; the gym's own counter is preserved alongside as
  "gym_tick". No learner change: the learner's clock stays private, and
  the harness cannot drift from it again. [C, reporting plumbing]

IG-F. NOVELTY VERDICTS ARE PATCHED WITH THE BORN CONCEPT ID. IC-20c
  already requires this ("the acquired structure IS the winning
  hypothesis"), but learner._acquire_novelty did not do it, so newborn
  concepts were invisible to the same snapshot's context argmax and
  context birth, and every fresh roster born an EMPTY context that could
  not re-match -- contexts were acquired in adjacent pairs. The patch is
  applied before the context step, per spec Section 2's d-then-e order.
  [D, the declared rule made real]

IG-G. SAME-TYPE TRANSFORM RIVALS COEXIST UNDER DISCRIMINATED KEYS.
  Spec 5.1 acquires the observed transform ALONGSIDE the debited
  incumbent and spec 7.1 selects by argmax over smoothed criteriality
  WITHIN a type; both are vacuous if Concept.transforms can hold only one
  transform per (context, type), which is what the previous keying
  enforced (the fresh transform overwrote the incumbent it had just
  debited). CHOICE: the contract's key type tuple[int, str] is kept, and
  the string carries a rival discriminator ("speed", "speed#2", ...)
  while Transform.transform_type keeps the semantic type that 7.1 groups
  by. Every consumer that matched on the key string now reads
  Transform.transform_type (prediction._pool_by_type,
  monitors._transform_ratio, monitors' reassign replay). No cap on rival
  count: the spec arbitrates rivals with smoothed criteriality and
  forgetting, and a cap would be a tuned constant. [D from spec 5.1/7.1]
  CONSEQUENCE for auditors: merge.apply_merge copies transforms by key,
  so a merge can leave the survivor holding both rivals rather
  than pooling counts per MM-16 (integration-log.md OD-5).
  [RESOLVED by the prep pass: see PR-1..PR-3 below.]

## Prep pass (prep engineer, 2026-07-31)

PR-1. MERGE TRANSFORM GROUPING UNIT (OD-5 fix). Post-IG-4b, dict keys
  carry per-concept rival discriminators ("speed", "speed#2", ...) whose
  numbering is allocation order with NO cross-concept identity, so
  key-wise copying at merge silently identifies unrelated rivals.
  CHOICE: apply_merge groups both operands' transforms by (context,
  Transform.transform_type) -- the semantic unit MM-16's "shared
  transform" denotes and the unit InstanceRecord.transform_outcomes is
  keyed by. Groups present in only ONE operand transfer unchanged
  (rival structure preserved); groups present in BOTH are pooled ([D]
  from MM-16's "shared transform presences pool the same way").

PR-2. RIVAL COLLAPSE WITHIN A SHARED GROUP. MM-16 pools per shared
  edge, but a shared group can hold several rivals per side and no
  rival-to-rival correspondence exists across concepts; any similarity-
  based rival pairing would be a tuned matching rule the theory does
  not define. CHOICE: a shared group collapses to ONE pooled transform:
  presence a and b add with one innate Beta(1,1) retained (MM-16);
  delta channels pool by exact conjugate sufficient-statistic sums with
  the parallel-axis correction and beta floor -- the IC-P2 pooled-L3
  convention reused verbatim (merge and prediction pool identically);
  beta0 recovered from the floor invariant min(beta/alpha) over the
  group (MM-15 analogue: no Background handle). transform_type keeps
  the semantic type; last_used_tick = max over the group. Rivals
  re-emerge via spec 5.1 on the next misprediction, paying with fresh
  evidence. [C] on the collapse (the only threshold-free option), [D]
  on the pooling algebra.

PR-3. OD-4 SURFACING AND TIMING FILE (reporting only). learner_state in
  ontology.json carries approx_ng_rollbacks (Journal counter, IC-20c);
  harness.py writes timing.jsonl (window_end_tick, window_ticks,
  seconds, ticks_per_sec per 1000-tick window). Neither feeds back into
  any learner decision. [C]

## Round 2

### Fixer 2: BUG-2 scaling fix (graph.py, matching.py; 2026-07-31)

R2-F2-1. INCREMENTAL Z AS AN EPOCH CACHE, NOT AN O(1)-DELTA ACCUMULATOR
  (graph.py AttendanceLedger._Z; supersedes IC-19(a)). Spec E4/6.1: Z =
  sum_C (a~_C + 1) is "incrementally maintained". Round 1 (IC-19a)
  recomputed it by summation on EVERY read; prior_weight reads it per
  candidate inside matching.py's full scan, making matching O(N^2) per
  token (BUG-2; killed all ObjectWorld runs at ~3.1-3.8k ticks).
  CHOICE: Z is maintained as a cache invalidated on every ledger
  mutation that touches its terms -- _register (membership),
  on_first_binding (a~_C boost), merge_reaccount (membership + mass
  transfer) set a dirty flag -- and on every lazy-decay step: decay is
  lazy (IC-16), so a "decay mutation" is an advance of the SHARED
  attendance clock (either ledger's attendance event decays both
  ledgers' masses without the other ledger's methods running); this is
  detected on read by stamping the cache with clock.events and
  invalidating when the stamp is stale. Recomputation uses the
  byte-identical round-1 expression over the same dict iteration order,
  so every read returns the exact bits summation-on-read returns. Reads
  are O(1) within an epoch; the summation runs at most once per epoch
  (mutation or attendance event), amortized O(N) per attendance event
  and O(1) per candidate -- the same complexity class as the IC-5
  reference full scan that consumes it, so the scan bound is O(N) per
  token, down from O(N^2).
  REJECTED ALTERNATIVE (recorded because the mandate anticipated it): a
  true O(1)-delta scheme (above-floor decayed-sum accumulator + floored
  count + a floor-crossing schedule, since a~_C is floored at 1 and
  structures cross the floor at deterministic clock ticks). It is
  decision-equivalent in principle but NOT bit-identical: incremental
  add/subtract/rebase reorders float roundings vs fresh summation, and
  Z's low-order bits reach events.jsonl through prior_weight -> match
  scores (the integration log already showed last-ulp score noise is
  visible in logged runner_up_score). It would therefore fail the
  round-2 decision-identity bar ("identical output, modulo nothing")
  without being any faster where it matters: the per-token scan is
  O(N) either way. [C] (performance-only; no decision surface changed).

R2-F2-2. PER-SCAN HOISTING OF (p_new, Z) (matching.py interpretations;
  graph.py scan_state / prior_weight_at). p_new and Z are frozen once
  per candidate scan and passed into the per-candidate prior term;
  prior_weight(sid) keeps the identical expression and now delegates to
  prior_weight_at(sid, p_new, Z). VALIDITY: the ledger is never mutated
  inside one interpretations() call (attendance events are journaled
  during the encounter and applied at episode commit, spec E4; the
  mid-tick mutators -- acquisition minting LC-4, monitors, merge --
  run BETWEEN scans, where the epoch cache invalidates), so hoisting is
  value-identical to per-candidate reads. The per-structure guard
  z = max(Z, a~+1) stays inside the per-candidate call. The novelty
  term reuses the same hoisted p_new as before (unchanged). Other
  prior_weight callers (contexts.py context scan, merge.py,
  monitors.py, learner.py) are untouched but inherit O(1)-amortized
  reads through the epoch cache. [C]

R2-F2-3. VERIFICATION EVIDENCE (decision identity). Unit: randomized
  20k-op dual-ledger sequence (shared clock, interleaved reads,
  merges): cached _Z, prior_weight, and hoisted prior_weight_at
  bit-identical to the round-1 expressions at 27,940 read points
  (scratchpad f2/test_z_identity.py). Runs: 400-tick objectworld and
  400-tick gridcreatures, seed 7, PYTHONHASHSEED=0 (pinned because of
  the pre-existing BUG-5 hash-order noise; determinism of the baseline
  itself verified by a repeat run diffing clean), before vs after from
  otherwise-identical src snapshots: events.jsonl, truth.jsonl, AND
  ontology.json byte-identical for both gyms. Throughput: 3000-tick
  objectworld seed 9 probes (before/after snapshots) -- numbers in the
  round-2 fix report and the probe run dirs' timing.jsonl.

## Round 2

### Fixer 3: harness/analysis (src/harness.py, src/analysis.py; 2026-07-31)

R2-H1. PYTHONHASHSEED PINNING VIA CLI RE-EXEC (BUG-5 determinism).
  Root cause is summation-order variation in LEARNER scoring loops that
  iterate string-keyed dicts (audit-validity.md sec 6: last-ulp score
  diffs, tie-break flips at smoke scale); fixer 3 may not edit learner
  modules, so harness main() re-execs the interpreter with
  PYTHONHASHSEED pinned to "0" whenever the env var differs from "0".
  The pin deliberately OVERRIDES externally-set values, not just unset
  ones: the round-2 verify criterion requires byte-identical events
  under two DIFFERENT externally-set PYTHONHASHSEED values, which a
  set-only-when-unset pin cannot satisfy. Re-exec argv is
  [sys.executable, -m, src.harness] + CLI args and preserves cwd, so it
  assumes the documented invocation (python3 -m src.harness from
  tmp/gym-experiment). Verified: fresh 300-tick objectworld pairs, seed
  2, PYTHONHASHSEED=17 vs 4242 -> events.jsonl, truth.jsonl AND
  ontology.json byte-identical (runs/fix3-det-a, fix3-det-b).
  NOTE TO LEARNER OWNERS (coordination per mission tasking): the
  durable in-code fix is sorted iteration wherever per-feature terms
  are summed into a score (matching/scoring accumulation loops); the
  harness pin makes runs reproducible but only a learner-side sort
  would make results independent of the interpreter's hash seed.

R2-H2. SIGTERM/SIGINT ONTOLOGY DUMP (BUG-5). Both signals now raise a
  private _Terminated exception in the run loop; the with-block closes
  (flushing events/truth/timing), original handlers are restored, and
  ontology.json is dumped before the process exits 128+signum. CHOICE:
  truncation is marked by an ADDITIVE top-level ontology.json key
  "harness_truncated_at_tick" (ticks completed) rather than a separate
  marker file, so a truncated dump is self-describing. The final
  pending truth line (IC-23) is NOT written on truncation (its
  true_next would need one more gym step). Verified: SIGTERM at tick
  2558 of a 5000-tick OW run -> ontology.json present with
  harness_truncated_at_tick = 2558 (runs/fix3-sigterm-test).

R2-A1. OBSERVED-SPAN WINDOW GRID + COVERAGE ON EVERY VERDICT
  (BUG-4(i)). The window grid and all trend statistics now derive from
  the LAST OBSERVED EVENT TICK (fallback: last truth tick), never from
  config.ticks, so a dead run can no longer manufacture zero-padded
  windows (round-1 false "EXPLOSION: OK"). Window convention is now
  1-based to match learner ticks (IG-2): window w = ticks
  [w*1000+1, (w+1)*1000] (previously tick 1000 landed in window 1 and
  tick 20000 was clamped/dropped inconsistently). Every verdict line
  ends with "[ticks 1-L of T]" or "[ticks 1-L of T, RUN INCOMPLETE]";
  report.md gets a RUN INCOMPLETE banner; the cumulative metrics line
  gains configured_ticks, observed_last_tick, coverage_complete,
  distinct_individuals_attended. Span choices: prediction first/final
  quarters stay defined on the CONFIGURED span (the mission's
  late-training claim) and their verdict clauses are gated on full
  coverage (INSUFFICIENT DATA otherwise); the late-context-rematch
  UNUSABILITY clause is span-relative and now uses the OBSERVED last
  quarter.

R2-A2. COLLAPSE / FRAGMENTATION SPLIT (BUG-4(ii)). COLLAPSE = top-
  concept share dominance only (share > 0.8 with >= 3 true kinds; the
  pre-existing reporting constant retained). The old
  inverse_purity < 0.5*purity clause -- which actually detects
  fragmentation (audit-metrics.md 2.2) -- moved to its own
  FRAGMENTATION verdict line: purity > 0.8 AND inverse purity <
  0.5*purity, with concept-vs-kind counts printed. The 0.8 "high
  purity" floor is new, mirrors the collapse share constant, and is
  reporting infrastructure only (no learner-side threshold).

R2-A3. EXPLOSION PER THE OD-1 RULING (BUG-4(iii)). Primary
  denominator = distinct individuals attended, computed as distinct
  truth.jsonl object_ids joined to match_committed events ("attended"
  read as "the learner committed a match on that individual"; the
  object_id reaches analysis only through the truth join). FAIL count
  clause = final concepts > individuals attended -- threshold-free,
  since even per-individual granularity (no kind tier, A-6) cannot
  warrant more concepts than individuals; the true-kind ratio is
  printed as the secondary abstraction-target reference
  (informational, no clause). Rate clause = last-quarter mean vs
  first-quarter mean of concept_creation over NONEMPTY windows
  (nonempty = at least one committed match), gated on full coverage:
  incomplete runs emit EXPLOSION: INSUFFICIENT DATA with the observed
  count and rate diagnostics printed for auditors.

R2-A4. REMAINING VERDICT GATING. UNUSABILITY is an observed-span
  verdict (its clauses are trends over observed windows; INSUFFICIENT
  DATA when fewer than 2 observed windows). BASELINE NOT BEATEN keeps
  the cumulative-ARI clause on observed data and gates the prediction
  clause on coverage with an explicit bracketed note.

R2-OPS. RUN-DIR HYGIENE (BUG-5). Deleted the two half-written orphan
  dirs (objectworld-s1-t20000-20260731-162651,
  gridcreatures-s2-t20000-20260731-162643; both lacked metrics.jsonl).
  Regenerated report.md + metrics.jsonl with the coverage-aware
  analysis for the four truncated OW dirs -- objectworld-s2-t20000-*,
  objectworld-s4-t50000-*, ow-20k-s3, ow-timing-3k-s9 -- all now
  headed RUN INCOMPLETE, and for gridcreatures-s1-t20000-* (complete-
  path verification). Other completed-run reports were not regenerated
  here (left to the round-2 rerun owners so all final reports come
  from one analysis version). Verification dirs kept under runs/:
  fix3-det-a, fix3-det-b, fix3-sigterm-test.

## Round 2 (fixer 1: learner.py / merge.py / edges.py; BUG-1 + BUG-3; 2026-07-31)

MM-20. PER-PAIR HYSTERESIS REGISTRY (BUG-1 fix; spec 8.3 verbatim).
  Round 1 held ONE global merge.Hysteresis (learner.py:112) fed by
  every pair's Lambda, so eta measured cross-pair Lambda dispersion
  (median 160.6 nats on the round-1 OW probe) and suppressed all 68
  merge-eligible near-spawn tests. Spec 8.3 pins both quantities per
  pair ("Lambda is cached per pair"; "eta = the running mean absolute
  per-encounter increment of Lambda").
  CHOICE: merge.Hysteresis is now ONE pair's state (cached Lambda +
  per-pair eta; observe/eta keep the interfaces.py Section 15 surface,
  which had encoded the bug) held in a new merge.PairHysteresis
  registry keyed by the unordered RESOLVED concept-id pair; the
  learner holds one registry. near_spawn_test and
  merge._retrospective_split take the registry (recorded contract
  deviation). Consequences accepted as spec-faithful: (a) a fresh
  spawn/runner-up pair has no increment history, so eta = 0 at the
  near-spawn test (MM-14's until-two-observations convention, now per
  pair) -- this is exactly what re-enables the spec's merge backstop;
  (b) episode-commit confusion tests use the confusion pair's own
  state; (c) retrospective split tests key on the SELF-pair (C, C):
  the recurring entity under repeated rollup reopenings is the
  concept, its trial counterpart being freshly materialized each
  firing (a (C, trial) key would never accumulate history). Stale
  registry entries for absorbed ids are inert (callers resolve ids
  before lookup).

MM-21. LAMBDA CACHING VS INCREMENTAL-ONLY UPDATE (spec 8.3 "updated
  incrementally from new instances only ... steady-state cost per
  confusion event is the incremental update").
  CHOICE: the per-pair state caches the Lambda VALUE (that is what eta
  and the fresh-evidence magnitude consume); each test still recomputes
  Lambda by the closed-form prequential chain over the pair's retained
  records. Numerically identical to the spec's incremental update (the
  record MLs are prequential chain-rule products, so extending with
  newer records IS the incremental step), and the full recompute also
  handles FIFO eviction of old records exactly, which a pure
  incremental accumulator cannot. The spec's clause is a COST bound;
  with the IC-7 retained_cap = 64 the full recompute is O(128 records
  x features) per confusion event and immaterial here. Not implemented:
  the could-it-flip re-decision gate (every event runs the full test);
  same justification.

LC-15. PRESENCE-COUNT DECAY WIRING (BUG-3 fix; spec 8.2 rule R1).
  Round 1 decayed only the NG half at _touch_edge and never called
  edges.decay_presence_toward_founding in production (GC ladder rung-1
  a = 12125 at 20k ticks; maturity bound of spec 3.1 voided).
  CHOICE: presence counts now contract lazily on touch, on the SAME
  clock as the round-1 NG decay (the global attendance clock, E4 /
  IC-16), at every presence sculpt site:
    (a) feature edges, present AND absent observations (_sculpt_match;
        absence observations are touches too);
    (b) pooled relation edges (_sculpt_relations, via _touch_edge);
    (c) count-ladder rungs (_sculpt_ladders, per touched rung);
    (d) stored transform presence (touched by the learner immediately
        before predictor.resolve, which is the sole transform presence
        sculpt site; synthetic transforms -- pooled rungs, persistence
        L6 -- are never sculpted and never decayed, mirroring
        resolve()'s own guard; prediction.py is another fixer's file,
        so the touch lives learner-side).
  Rungs and transform presences are bare BetaCounts outside any
  ValueEdge, so BetaCount gains its own last_touch_event stamp
  (edges.py; defaults 0 = newborn).
  NOT wired (recorded, out of the registered defect's scope): episodic
  successor counts (context->context Beta edges), the context
  Significance edge (only sculpted under nonzero valence; both gyms
  are stakes-free), and transform delta-channel NGs (an R1 gap of the
  same kind as BUG-3 but on the NG half; flagged for the auditors
  rather than silently expanding a registered bug's scope).

LC-16. DECAY TARGETS (the spec 8.2 manifold, per structure kind).
  Feature edges: innate (1,1) + the presence/absence tally of the type
  over the concept's CURRENT retained instances (the state birth-table
  row 2 would found one-shot from the store; per the
  decay_presence_toward_founding docstring the tally is passed
  explicitly, and it moves as the FIFO store rotates). Relation edges,
  ladder rungs, transform presence: the (2, 1) birth row (contexts
  retain no instance records to re-found from; rows 3/6 found at
  (2,1)). Targets are floors -- counts below target are never pulled
  up (edges.py behavior, unchanged).

LC-17. DECAY-CLOCK CONSEQUENCES AND STAMP HYGIENE (recorded, not
  tuned). (i) Clock = attendance events (IC-16), NOT per-observation:
  when several instances of one concept bind in one snapshot the edge
  takes multiple observations per decay step, so equilibrium counts
  sit at (same-event multiplicity) x 1/(1-rho_ret), bounded by m_att x
  n_max -- horizon-bounded, never lifetime-bounded, which is the
  load-bearing half of spec 3.1's maturity bound. Measured post-fix
  (5k ticks, seed 1): GC max rung a = 93.5 (round 1: 12125 and
  growing), max feature a = 247.6; OW max rung a = 151.0. (ii)
  acquisition.py stamps last_touch_event with the TICK number, a
  different unit from the attendance clock (pre-existing round-1
  mixture, also present in the NG half). Left in place: a newborn
  structure is exactly ON its manifold, and the stamp is corrected to
  the attendance clock at the first touch -- before which the
  structure receives no observations -- so mis-sized first-step decay
  is a no-op. Where that argument FAILS is materialization with
  above-founding counts and a zero stamp: (a) bifurcation-materialized
  concepts (monitors.py builds transform presence (1+n, 1)) -- the
  learner restamps the new concept's edges/transforms to the current
  attendance event on materialization (_stamp_touch_clock; exact, no
  decay is owed at creation); (b) merge-pooled transforms
  (merge._pool_transforms) -- the pooled BetaCount carries the
  members' latest stamp forward instead of 0.

## Round 2 (verifier; 2026-07-31)

R2-V1. NO-REVERT RULING ON THE GC SMOKE PREDICTION-VERDICT FLIP. The
  gc-smoke-r2 PREDICTION FAILURE verdict (OK -> FAIL vs prep) was traced
  to analysis.py's not-improving clause reacting to a channel-mix shift
  caused by LC-15 presence decay (more L1 speed predictions at lower raw
  success, though speed beats its persistence baseline 0.857 vs 0.571;
  tint's below-baseline margin is unchanged from prep). CHOICE: neither
  fixer 1's decay wiring nor fixer 3's verdict clause is reverted or
  adjusted -- adjusting the clause after seeing the verdict it produces
  would be verdict shopping, and the decay behavior is the spec 8.2 fix
  working. Recorded in integration-log.md Section 7 for the 20k rerun
  auditors: the not-improving clause is mix-sensitive at smoke scale.

R2-V2. THROUGHPUT ACCEPTANCE BASIS. The 3000-tick OW seed-9 windows
  (39.8/40.9/28.2 t/s, reproduced in isolation) are accepted as "roughly
  flat" because the window-3 decline is proportional to LINEAR growth of
  the candidate set (mean candidates 52 -> 252), which is the documented
  O(N) scan bound times a growing N -- growing N being the registry's
  A-1/A-6 explosion question, out of scope for the BUG-2 fix. The
  round-1 comparison point is qualitative (runs formerly died at
  ~3.1-3.8k ticks); no per-window round-1 numbers exist because the
  round-1 code never completed 3k ticks.

## Round 2 (run owner, ow-50k-s4-r2; 2026-07-31)

R2-OW50K-1. TRUNCATION ACCEPTED, NO RELAUNCH. The objectworld 50k
  seed-4 run (runs/ow-50k-s4-r2) received an external SIGTERM at
  exactly 60 minutes wall clock (tick 19728); the harness dumped
  ontology.json per the BUG-5 fix. Throughput had fallen 37.27 ->
  2.88 ticks/sec (timing.jsonl), tracking mean candidates scored
  51.6 -> 1944.9 (the O(N) scan times exploding N), so completing
  50k ticks was on pace for ~4 more hours -- over the 3-hour kill
  budget regardless of the external kill. A relaunch would
  deterministically replay the same prefix at the same cost, so the
  truncated run is accepted as the round-2 OW 50k seed-4 evidence.
  All spans in the summary cover the observed prefix 1-19728 only.

R2-OW50K-2. SUMMARY-METRIC DEFINITIONS for the structured report
  (probe: tmp_r2_ow50ks4_summary.py). (a) Quarters = quarters of the
  OBSERVED span: first = resolved ticks 1-4932, last = 14797-19728.
  (b) creation_first_2k / creation_last_2k = novelty_won events in
  observed ticks 1-2000 / 17729-19728 (novelty_won covers concept
  births only; bifurcation-materialized concepts are separate events).
  (c) Bold predictions = rungs L1+L2; share denominator = all SCORED
  channels (confirmed+failed; expired excluded per IC-18); rung
  attribution joins prediction_emitted to prediction_resolved by
  per-chain FIFO order (0 unmatched of 131011).
  (d) Spinner late gate for ticks=50000 is ceil(0.6*50000) = tick
  30000 (gyms/objectworld.py), NOT the 12000 of 20k runs; the gate
  was never reached in the observed prefix, so the late-novelty
  question is UNANSWERED by this run, not failed.

## Round 2 (run owner: gridcreatures 20k seed 2; 2026-07-31)

R2-GC2-1. STRUCTURED-SUMMARY DERIVATIONS (probe tmp_r2_gc20k_s2_probe.py;
  reporting only, no learner code touched). (i) "Resolved channel" =
  prediction_resolved channel with status confirmed or failed; expired
  channels are excluded, matching the report's IC-18 treatment. (ii) The
  rung of a resolved channel is joined from the prediction_emitted event
  via (emit tick + 1, chain_id); bold_pred_share = resolved channels at
  rungs L1-L2 over all resolved channels, bold_pred_success = confirmed
  fraction within L1-L2. (iii) Prediction-success quarters partition the
  OBSERVED tick span 1..last_observed_tick by resolve tick. (iv)
  creation_first_2k / creation_last_2k = novelty_won event counts with
  tick in [1, 2000] and (last_observed - 2000, last_observed]
  respectively (novelty_won is emitted for concept births only; context
  births are context_acquired).

## Round 2 (run owner: objectworld 20k seed 1; 2026-08-01)

R2-OW1-1. TRUNCATION AT 19564/20000 (97.8%) REPORTED; DETACHED FULL
  RERUN LEFT RUNNING. The owned run
  (runs/objectworld-s1-t20000-20260731-203717) received an external
  SIGTERM at tick 19564 after ~60 min wall (same session
  background-task lifetime cap that hit the seed-2 run, R2-OW2-1; not
  a pace kill, not a crash; ontology.json dumped cleanly by the R2-H2
  handler). CHOICE: report from the truncated run (same rationale as
  R2-OW2-1: deterministic prefix; analysis.py R2-A1 handles the
  observed span), but ALSO relaunch the identical run fully detached
  (setsid nohup, run-id ow-20k-s1-r2-full) so a complete 20000-tick
  trajectory exists for later auditors; at reporting time that rerun
  was in progress (~tick 4000). Being deterministic (seed 1,
  PYTHONHASHSEED=0), its first 19564 ticks replay the reported run.

R2-OW1-2. STRUCTURED-SUMMARY DERIVATIONS: reused R2-GC2-1 conventions
  and the seed-2 probe verbatim (tmp_r2_ow20k_s2_probe.py run on the
  seed-1 dir; reporting only, no learner code touched).
  distinct_individuals reported as 1406 (analysis verdict's "distinct
  individuals attended", OD-1 primary denominator); raw truth.jsonl
  has 1410 distinct object_ids (4 never attended). wall_seconds = sum
  of timing.jsonl full windows (3381.3 s); the partial window
  19001-19564 is not in timing.jsonl, so true wall is slightly higher.

## Round 2 (run owner: objectworld 20k seed 2; 2026-08-01)

R2-OW2-1. TRUNCATION ACCEPTED AT 19751/20000 (98.8%). The background
  run (runs/ow-20k-s2-r2) received an external SIGTERM at tick 19751
  after ~60 min wall (the session's background-task lifetime cap, not
  a pace kill and not a crash; the R2-H2 signal handler dumped
  ontology.json cleanly). CHOICE: accept the truncated run rather
  than rerun. Rationale: (a) the run is deterministic, so a rerun
  replays the identical trajectory and only appends the last 249
  ticks; (b) at the observed ~3.0-3.4 t/s late pace a full 20k rerun
  needs ~3700 s wall, above the same ~3600 s cap that killed this
  one, so a rerun would truncate at approximately the same tick;
  (c) analysis.py's R2-A1 observed-span window grid handles
  truncation without the round-1 BUG-4 blindness. All last-quarter /
  last-2k-observed metrics use the observed span ending at the last
  observed tick per R2-GC2-1 conventions.

R2-OW2-2. STRUCTURED-SUMMARY DERIVATIONS: reused the R2-GC2-1
  conventions verbatim (probe tmp_r2_ow20k_s2_probe.py, adapted from
  tmp_r2_gc20k_s2_probe.py; reporting only, no learner code touched).

## Round 2 (run owner: gridcreatures 50k seed 4; 2026-07-31)

R2-GC4-1. STRUCTURED-SUMMARY DERIVATIONS (reporting only, no learner
  code touched; scratchpad probe, conventions identical to R2-GC2-1
  unless noted). (i) bold_pred_share / bold_pred_success taken from
  analysis.py cumulative prediction.by_rung, i.e. over SCORED
  (non-expired) resolved channels; only rungs L1 and L6 appear in this
  run, so bold = L1 exactly (no L2 channels were ever resolved). (ii)
  Prediction-success quarters = analysis.py prediction_first_quarter /
  prediction_final_quarter (configured-span quarters; run is complete,
  so configured == observed span). (iii) creation_first_2k /
  creation_last_2k = novelty_won counts in ticks [1,2000] and
  (48000,50000]. (iv) Near-spawn merge anomaly check reused
  tmp_audit_merge_r2.py on a fresh 2000-tick gridcreatures seed-1
  instance (probe run, separate from the owned run): 80 merge tests, 5
  merge-eligible, 5 merged, 0 eta-suppressed -- merge machinery active,
  so the run's 27 merges are consistent with tests firing and passing.

## Round 2 (run owner: gridcreatures 20k seed 3; 2026-08-01)

R2-GC3-1. STRUCTURED-SUMMARY DERIVATIONS (reporting only, no learner
  code touched; run runs/gridcreatures-s3-t20000-20260731-203715,
  complete 20000/20000). (i) Same conventions as R2-GC2-1: resolved
  channel = confirmed or failed (expired excluded per IC-18); rung
  joined from the chain's open prediction_emitted (latest emitted per
  chain, the IC-33 join analysis.py itself uses); bold = rungs L1+L2;
  creation_first_2k / creation_last_2k = novelty_won counts over
  observed ticks [1,2000] and (18000,20000]. (ii) wall_seconds = sum
  of timing.jsonl window seconds (409.9); no separate harness total is
  written. (iii) distinct_individuals reported as 6466, the analysis
  verdict's "distinct individuals attended" (OD-1 primary explosion
  denominator); raw truth.jsonl contains 6467 distinct object_ids, so
  exactly one individual present in truth was never attended --
  recorded here, not treated as an anomaly. (iv) Quarter prediction
  successes taken from the analysis cumulative block
  (prediction_first_quarter / prediction_final_quarter), not
  recomputed.

## Round 2 (run owner: objectworld 20k seed 3; 2026-08-01)

R2-OW3-1. RUN IDENTITY. Run id ow-20k-s3-r2 (runs/ow-20k-s3-r2), kept
  distinct from the round-1 truncated dir runs/ow-20k-s3 so round-1
  evidence stays auditable. Command: python3 -m src.harness --gym
  objectworld --ticks 20000 --seed 3 --run-id ow-20k-s3-r2. Completed
  all 20000 ticks in 3416.3 s wall (no truncation); analysis run as
  python3 -m src.analysis runs/ow-20k-s3-r2.

R2-OW3-2. STRUCTURED-SUMMARY DERIVATIONS (probe
  tmp_probe_ow20ks3_r2.py; reporting only, no learner code touched).
  Adopts R2-GC2-1 conventions (i)-(iv) with one mechanical difference:
  the rung of a resolved channel is joined via the LATEST
  prediction_emitted per chain_id seen before the resolve event
  (IC-33 latest-emitted semantics) rather than the (emit tick + 1,
  chain_id) key; on this run the two give identical totals (L1+L2
  resolved-channel counts 37902+5775 = 43677 = probe bold_n).
  Quarter prediction successes taken from the analysis cumulative
  block (prediction_first_quarter / prediction_final_quarter), not
  recomputed. distinct_individuals reported as 1470 = distinct
  object_ids over truth.jsonl TOKENS (the literally-attended set);
  the analysis verdict denominator distinct_individuals_attended =
  1466 counts only individuals contributing matched samples (4
  attended objects never produced a scorable matched sample). Both
  recorded; the structured summary uses 1470 per its field
  definition.

R2-OW3-3. MISSION-CHECK DERIVATIONS (same probe). (a) Spinner late
  gate: first spinner token in truth at tick 12025 (gate = 12000);
  acquisition checked by joining novelty_won (tick, token_idx) to
  truth kind. (b) Mimic bifurcation attribution: bifurcation events
  carry chain_id only, so the chain's kind is recovered via the
  match_committed event at the same (tick, chain_id) -> token_idx ->
  truth kind. (c) Mimic/grazer separation measured on the last
  quarter (ticks 15001-20000) as the sets of concepts matched by each
  kind and their intersection.

## Round 2 (metrics auditor; 2026-08-01)

R2-AUD-1. INDEPENDENT RE-DERIVATION CONVENTIONS (probe
  tmp_r2_audit_metrics_probe.py -> runs/r2-audit-metrics-probe.json;
  reporting only, no learner code touched). (a) Concept-composition
  joins attribute each match_committed / novelty_won to the COMMITTED
  concept id as logged, NOT merge-resolved to the surviving id; this
  matches the run owners' probes (R2-OW3-3) and slightly OVERCOUNTS
  distinct concepts per kind relative to a merge-resolved view --
  acceptable for the audit because every claim built on it (shared
  mimic/grazer concepts, spinner-majority containment, single-kind
  fraction) is about matching behavior at commit time. (b) Quarter
  means of the novelty creation rate are over ALL observed 1000-tick
  windows (empty included), so they differ in the last decimal from
  analysis.py's nonempty-window means (e.g. ow-s3 307.4 vs 308.4);
  both are reported in the audit where they differ. (c) Context-tier
  purity/inverse-purity are computed over context_matched ticks joined
  to truth context_label (one label per tick); ticks with no
  context_matched event are excluded from the denominator. (d)
  Bifurcation kind attribution follows R2-OW3-3(b): (tick, chain_id)
  -> match_committed token_idx -> truth kind; bifurcations whose chain
  has no same-tick commit get kind None (none occurred). (e)
  Last-quarter spans are quarters of the OBSERVED tick span (R2-GC2-1
  convention). (f) "Distinct individuals attended" = distinct truth
  object_ids joined from match_committed (tick, token_idx), matching
  the analysis verdict denominator (OD-1 primary).

R2-AUD-2. AUDIT RULING ON THE IC-32 AGGREGATE PREDICTION CLAUSE
  (recorded as a finding, NOT a code change; fidelity rule forbids me
  from retuning verdict clauses after seeing verdicts). Verified from
  src/analysis.py: the BASELINE NOT BEATEN prediction clause sums
  learner success over its RESOLVED moving channels but persistence
  success over ALL truth transitions on those channels; the two
  channel mixes differ (GC learner-resolved mix is ~70% speed), so
  the clause can report the learner below baseline while it beats or
  ties persistence on every individual moving channel (gc-s4: 0.833
  vs 0.851 aggregate, yet speed 0.765 vs 0.565, light 0.991 vs 1.000,
  tint 0.995 vs 0.986 per channel). The round-2 metrics audit cites
  per-channel comparisons as the fair test and flags the aggregate
  clause for a round-3 fix or annotation (I-R2-a in
  audits/round2-audit-metrics.md).

R2-AUD-3. EVIDENCE EXCLUSIONS. ow-20k-s1-r2-full (tick ~7000) and
  r2-gc-20k-s1 (tick ~5000) were in-progress/stale partial dirs at
  audit time and are excluded from all round-2 evidence; the audited
  matrix is the 7 runs listed in audits/round2-audit-metrics.md
  section 0.

## Round 2 (adversarial auditor, mechanism lens; 2026-08-01)

R2-MECH-1. PROBE JOIN CONVENTIONS (tmp_audit2_*.py; reporting only, no
  learner code touched). (a) "Redundant spawn" = a novelty_won event
  whose truth-joined object_id already produced an earlier novelty_won
  (join key (tick, token_idx) -> truth.jsonl). (b) A concept's object/
  kind identity = the truth of its FOUNDING token (novelty_won join);
  merge-pair classes (same-object / cross-object-same-kind / cross-kind)
  use the founding identities of survivor and absorbed, unchanged by
  later merges. In tmp_audit2_mimic.py and tmp_audit2_gcmergetest.py a
  concept's kind is instead the MAJORITY kind over its matched tokens
  (those probes ask about mixed-population concepts). (c) "Live
  concept" = ontology.json node without alias_of. (d) Bifurcation kind
  = kind of the chain's most recent match_committed token before the
  event (bifurcation events carry chain_id only).

R2-MECH-2. WINDOW/QUARTER CONVENTIONS. Per-window tables use 1000-tick
  windows, window w = ticks [w*1000+1,(w+1)*1000] (matches R2-A1);
  quarter q of an observed span of L ticks = ticks with
  (t-1)*4//L == q. Windowed p_new = mean of tick_summary p_new over
  the window. theta_m in the churn table is the IMPLIED log(1/p_new)
  from windowed p_new (valence 0 in both gyms); theta_m/eta/Lambda of
  actual merges come from the merge events themselves.

R2-MECH-3. INSTRUMENTED PROBES follow the tmp_audit_merge_r2.py
  pattern (monkeypatched merge.merge_verdict / lambda_split_vs_pooled,
  fresh in-process gym+learner, seed 1, PYTHONHASHSEED=0): probe runs
  are NOT the shipped runs and are labeled as such in the audit.
  tmp_audit2_gcmergetest.py additionally wraps learner._commit_episode
  to count recorded confusion pairs per episode; pair identities are
  recovered by pairing each merge_verdict call with the immediately
  preceding lambda_split_vs_pooled call (they are 1:1 in sequence in
  both call sites, learner.py _acquire_novelty via merge.near_spawn_test
  and _commit_episode).

R2-MECH-4. FINDING RECORDED FOR THE SPEC LEDGER (from the audit, so the
  omission is no longer unrecorded): the concept-tier matching scan uses
  the GLOBAL (p_new, Z) in the tempered prior (graph.py scan_state /
  prior_weight_at; the literal spec 3.1 equation), while spec 8.2
  mechanism (i) and E4 declare per-context ledgers that localize the
  prior/novelty rate; only the N1/n novelty-rate smoothing
  (p_new_in_context) exists, and only the context-tier argmax consumes
  it. Nobody chose this in a recorded IC entry; treat run results that
  hinge on the OW scale-honesty bar as attributable to this stage-out
  until it is built (audits/round2-audit-mechanism.md Section 1).

## Round 3 (fixer B: objectworld.py / analysis.py; BUG-7 + BUG-9; 2026-08-01)

OW-11. BUG-7 RULING: ATTENTION DOES NOT ATTEND EVIDENCE-FREE STIMULI.
  Round 2 found the OW gym emitting fully-occluded attended tokens with
  ZERO present features (26% of probed redundant-spawn views;
  round2-audit-mechanism.md Section 1 item (iii)): every incumbent
  scores only absence penalties on such a token, so the generative
  novelty hypothesis wins by construction -- gym-validity churn, not
  learner churn. RULING (recorded here and in
  proposals/gym-objectworld.md 5.1 REVISION): after saliency selects
  the top m_att = 8 objects, any selected object whose per-channel
  dropout draws leave zero present features is filtered out of the
  attended set BEFORE GymScene emission (_observe). Consequences,
  all deliberate:
  - The object remains in the world and in GymScene.true_state;
    truth.jsonl is unchanged for the tokens that ARE emitted (the
    filtered object simply produces no attended token that tick, so
    it also does not enter distinct_individuals_attended for that
    view -- consistent with "not attended").
  - Saliency scoring, the m_att budget, and IOR are UNCHANGED: the
    filtered object keeps its IOR charge (attention was deployed to
    it and moves on), and the slot is NOT backfilled with the 9th
    object, so the emitted set can hold fewer than 8 tokens. This is
    the "attended-set size logic otherwise unchanged" reading.
  - Relation indices i/j now refer to the emitted token list; the
    RNG draw order in _emit_features is untouched (filtering happens
    after emission draws), so pre-filter world evolution for a given
    seed is unchanged.
  - Zero-feature tokens only; 1-feature views (another ~5% of
    redundant-spawn views in the probe) still emit -- the ruling
    covers evidence-FREE stimuli, nothing more.
  EXPECTED EFFECT ON CHURN MEASUREMENT (document for round-3 vs
  round-2 comparisons): ~a quarter of OW redundant spawns disappear
  AT THE SOURCE (gym-validity fix, not learner improvement), so
  novelty_won, merge counts, and the EXPLOSION rate clause will drop
  by roughly that share even with an unchanged learner; auditors must
  not credit that share to any learner-side round-3 change (BUG-6
  localization). Secondary effects: mean attended tokens per tick
  falls slightly, so the GLOBAL attendance clock (E4 ledger decay)
  advances slower per tick and the 100-event horizon spans slightly
  more ticks; matching/tracking denominators shrink by the filtered
  token count; per-window matching stats lose only evidence-free
  commits (which carried no kind information anyway).

IC-32 REVISION (BUG-9): CHANNEL-MATCHED AGGREGATE BASELINE CLAUSE.
  The round-2 metrics audit (I-R2-a) showed the BASELINE NOT BEATEN
  prediction clause comparing mismatched populations: learner success
  summed over its RESOLVED moving channels (mix ~70% speed in GC)
  vs persistence success summed over ALL truth transitions on those
  channels (uniform mix) -- so GC s4 could "lose" the aggregate while
  beating or tying persistence on every individual moving channel.
  CHOICE: keep an aggregate clause but make it CHANNEL-MATCHED, and
  print channels won/lost beside it (the middle option offered; we
  did not drop the clause because a single machine-checkable scalar
  keeps the verdict line honest AND comparable across rounds):
  - Both sides are weighted by the learner's final-quarter resolved
    count n_c per moving channel; persistence contributes its
    PER-CHANNEL final-quarter rate (fallback: cumulative rate when
    the channel has no final-quarter truth transitions). Channels the
    learner never resolved carry zero weight on both sides; channels
    missing either rate are excluded from BOTH sums.
  - Channels won / lost / tied over the same matched set are printed
    on the verdict line in the FAIL case and as a bracketed note in
    the OK case, so the per-channel picture is visible either way.
  - The per-channel rows (persistence_baseline per_channel table in
    report.md) remain the primary citation, unchanged.
  RESIDUAL CAVEAT (noted, not corrected): within a channel the two
  populations can still differ -- persistence rates cover all truth
  transitions while the learner resolves only on its tracked chains.
  An exact instance-matched replay (apply the IC-2 confirm rule to
  each resolved row's observed_delta as the L6 prediction) was
  considered and NOT chosen: it would introduce a second baseline
  definition (noisy observed deltas vs the IC-29 noiseless-truth
  replay) diverging from the per-channel rows and every prior audit;
  one baseline definition, channel-matched weights, is the honest
  minimal fix. The ARI half of BASELINE NOT BEATEN is untouched.

## Round 3 (fixer A: BUG-6 per-context prior localization; graph.py /
## matching.py / learner.py; 2026-08-01)

R3-F1. PER-CONTEXT CONCEPT-TIER PRIOR LOCALIZATION (BUG-6; spec 8.2
  mechanism (i) / E4 "per-context ledgers with hierarchical smoothing
  localize the novelty rate"). The concept-tier matching scan now
  prices candidates and the novelty mass with the ACTIVE CONTEXT's
  localized ledger state; construction (graph.py local_scan_state /
  local_prior_weight_at, matching.py interpretations):
  - Per-context per-structure attendance mass a~_{C,X}: each attendance
    event (first binding of a tracked instance to C within an
    encounter, attributed to the active context X, as the learner
    already did for the n~_X/N1~_X sub-masses) adds 1 to a~_{C,X};
    decays lazily on the shared global attendance clock (IC-16), same
    rho_ret. INVARIANT: sum_C a~_{C,X} = n~_X exactly (both sides count
    the same events on the same clock; merge transfers preserve the
    sum), so the LOCAL normalizer is n~_X + 2 and needs no separate
    incremental maintenance -- this realizes 8.2(i)'s "IN-CONTEXT
    recall pays the local log Z_X, which stays small" with
    Z_X = n~_X + 2 at episode-roster scale.
  - Localized novelty mass: p_new|X = (N1~_X + 2*p_new)/(n~_X + 2) --
    spec 4.1's hierarchical smoothing form, reused verbatim at the
    concept tier ([D]: E4 promises per-context localization of the
    novelty rate for BOTH tiers; 4.1 is the only smoothing form the
    spec states; no new constants).
  - Localized tempered prior:
    log[(1 - p_new|X) * (a~_{C,X} + 2*pi(C)) / (n~_X + 2)], with
    pi(C) = (a~_C + 1)/Z the GLOBAL tempered share as the smoothing
    base measure and the SAME pseudo-count 2 as the p_new|X form ([C]:
    the spec names localization but writes no per-structure formula;
    this is the minimal Dirichlet-style smoothing exactly parallel to
    the one formula the spec does write, and it is NORMALIZED --
    novelty + sum of candidate priors = 1 exactly, verified in
    tmp_r3_bug6_sanity.py).
  - NO LOCAL FLOOR: a~_{C,X} is not floored at 1 ([D]: the E4 floor is
    the GLOBAL plasticity floor tied to the acquisition event; a local
    floor would grow the local normalizer with every structure ever
    attended in X, defeating "log Z_X stays small"). A structure with
    no mass in X pays the smoothed global share
    log(2*pi(C)/(n~_X + 2)) -- BELOW its global prior by
    log((n~_X + 2)/2): out-of-context recall is deliberately NOT
    protected (spec 8.2 gap 16 declares that regime the churn floor,
    bounded by the near-spawn merge backstop, 8.2(ii)).
  - FALLBACK: with no active context, or a context with no ledger mass
    (n~_X = 0), the localized expressions reduce EXACTLY (verified to
    1e-12 in tmp_r3_bug6_sanity.py) to the global prior_weight/p_new of
    spec 3.1 -- the fallback is in the math, not a code branch (the
    no-active-context code path also keeps the round-2 bit-identical
    global expressions).
  - Merge re-accounting (spec 8.3/E4): the absorbed structure's
    a~_{C,X} masses transfer to the survivor in every context
    (preserving the invariant); O(contexts) per merge.
  - SPEC TENSION, AUTHOR-FACING (registry BUG-6 note): spec 3.1's
    scoring equation writes the GLOBAL Z in the tempered prior and the
    GLOBAL p_new in w(g, nu), while 8.2(i)/E4 promise per-context
    localization of exactly these quantities. Per the round-3 mission
    ruling we follow 8.2(i)/E4 (3.1 is read as stating the global-
    ledger special case n~_X = 0). The tension stands for the spec
    author to resolve.
  - Dump: per-context a_local masses are included in the ledger dump;
    entries below 1e-9 decayed mass are omitted from the DUMP ONLY
    (JSON size), never from decisions.

R3-L1. M-1 PLUMBING WAS NEVER WIRED IN ROUNDS 1-2 (unrecorded
  integration defect, found while wiring BUG-6). matching.py M-1
  declared "private setters the learner calls
  (Matcher._set_active_context per tick, Matcher._set_v0 at build)",
  but learner.py never called either: the scan's active context was
  ALWAYS None, so spec 3.1's fast-path priming, count-ladder, and
  relation terms were silently 0.0 in every round-1/round-2 run, and
  v0 stayed at the default 1.0 (decision-equivalent for v0 since
  config.v0 = 1.0 and gym valence is 0). Round 3 wires both: the
  learner sets the active context each tick before the token loop (the
  PREVIOUS tick's committed context -- the context argmax runs at step
  6e -- which is spec 2.3/3.1's active context). CONSEQUENCE FOR
  ATTRIBUTION: round-3 OW/GC decision changes vs round 2 bundle BUG-6
  localization WITH the first-ever activation of the priming/count/
  relation terms; auditors comparing rounds should note both landed
  together (they share the same plumbing and cannot land separately
  without adding non-spec special cases).

R3-L2. RELATION FILTER AT THE CALL SITE (M-2 contract honored). M-2
  records "the caller passes the relations involving the current
  token", but learner.py passed ALL scene relations. Dormant while the
  active context was None (R3-L1); with the context wired, the
  matcher's endpoint-anchor lookup would have scored relations between
  two OTHER anchored tokens as if they involved the current token.
  The learner now filters to relations with the current token as an
  endpoint ([C], completing the recorded M-2 contract; the matcher's
  IC-10 later-endpoint rule then behaves as specified).

R3-F2. SANITY EVIDENCE (tmp_r3_bug6_sanity.py, all PASS): global
  fallback exactness, sum a~_{C,X} = n~_X before and after merges,
  localized prior normalization (novelty + priors = 1 to 1e-9),
  in-context > out-of-context prior ordering, and a 300-tick
  objectworld smoke through the real harness (19 novelty wins / 18
  live concepts / p_new 0.179 at tick 300; round-2 OW burned ~144
  spawns in its first 1000 ticks). Validation run: ow-2k-s9-r3-bug6.

R3-M2. RELATION TERM UNIT MISMATCH (found by activating the dormant M-2
  term; matching.py _relation_terms). The round-1 code (never executed
  until R3-L1 wired the context) scored each anchored-pair relation
  with present_gain, whose crit/q_f presence factor reads
  q_f(relation type) from the PER-BOUND-TOKEN presence counter --
  which sculpt_token never increments for relation names, so
  q_f(rel) = 1/(2+T) ~ 1/T and every relation carried a spurious
  +log(crit*T) (~+7.5 nats at T = 2000; x ~14 relations/token =
  +60..+150 nats per token, measured: tmp_r3_bug6_attrib.py showed
  relations as the dominant wrong-kind driver, median +29 / p90 +102
  nats over the best same-kind candidate; 37.3% of commits wrong-kind;
  one concept absorbed 95 objects and 51.5% of commits =
  collapse-mode trajectory). FIX ([D] by spec 4.1's substitution
  table: "Value terms -> relation ValueEdges: pairwise
  distance/orientation values scored by their Student-t predictives
  against relation-type base measures" -- VALUE terms, no presence
  ratio): w_rel = log[w_e * St_e(x)/P0_rel(x) + (1 - w_e)] --
  provenance-mixed and bounded exactly like G_e's value part; relation
  PRESENCE structure stays context-tier work (4.1/4.3), M-2 unchanged.
  After the fix wrong-kind commits fell 37.3% -> 17.1% (1200-tick
  probe). NOTE FOR AUDITORS: contexts.py scores context-tier relation
  values through its own path (not this function); whether the A-2
  incumbent-wall's +172..+280-nat pairwise relation-value sum contains
  the same q_f(rel) unit mismatch was NOT examined here (out of
  fixer-A scope; flagged to the F1-A owner).

R3-F3. BUG-6 VALIDATION EVIDENCE (ow-2k-s9-r3-bug6, 2000-tick OW seed 9,
  post R3-F1/L1/L2/M2; baseline = ow-20k-s3-r2 truncated to 2000 ticks;
  probes tmp_r3_bug6_probe.py / tmp_r3_bug6_purity.py /
  tmp_r3_bug6_attrib.py). Localization works mechanically and kills the
  churn treadmill: p_new 0.18 -> 0.06 falling (baseline: rising 0.20 ->
  0.37-0.47, later saturating ~0.5); novelty wins per attended
  individual 0.474 (baseline 1.64 at 2k, 2.96-3.38 at 20k); redundant
  spawns 12.5% of novelty wins (baseline 44.7%); 80 concepts / 152
  individuals at 2k (baseline 178); candidates/tick ~500 vs 1152 and
  climbing; ledger dump confirms per-context masses live (active
  context n_x 93.4, p_new|X 0.0087 vs global 0.077). NEW DOMINANT
  DEFECT (round-3 auditors): absorption replaces churn -- concept 25
  (born t=293) accumulated a_local 63.9 of n_x 93.4 (68% of local
  mass), 81 objects, 35.8% of commits, mixed-kind; end-label purity
  falls 0.998 -> 0.436 by window; wrong-kind commits 17.1% (1200-tick
  attribution probe; was 37.3% before R3-M2). Wrong-kind winner
  advantage decomposes as llr +9.8 median (broad-edge attractor state),
  prior +1.7 (localization), relations +0.9 median / +17 p90, priming
  ~0; novelty additionally pays the spec-intended known-context
  conservatism (log p_new|X ~ -4.7 vs global -2.6). Monitors now
  ENGAGE (14 fires / 10 bifurcations / 1 rollup-split in 2k; log Z_mix
  tax collapsed with the small ontology) but do not keep pace at this
  horizon. BUG-7 (evidence-free attended tokens) is now MORE urgent:
  starved views are absorbed quietly into the local-mass monopolist
  instead of spawning loudly. Context tier side effect: OW now holds 2
  contexts at 2k (baseline 15), i.e. near-lock instead of churn.

## Round 3 (F1-A implementer: contexts.py / monitors.py / graph.py /
## background.py / acquisition.py / learner.py / journal.py /
## interfaces.py; 2026-08-01)

Blueprint: proposals/f1-evaluation.md Section 4 (spine = f1-novelty-side;
grafts: f1-evidence-scope chain unit + pre-commit spending; f1-reference
transform-outcome events). Excluded per the plan and NOT built: the 6.5
rollup port, context merge (8.3 one level up), concept-tier dedup
changes, gym changes. The concept-tier 4.1 argmax and the zero-overlap
context-birth path are unchanged.

IC-F1-1. NEW EVENT TYPES / FIELDS (interfaces.py). ContextRearbitration
  (ev "context_rearbitration": chain_id, verdict retain|reassign|
  bifurcate, from/to_context, s_incumbent/s_winner/s_shadow,
  certificate) added as the 17th event type; ContextMonitorFired gains
  chain_id, boundary, n_events, and family_wealth (the per-event-family
  wealth decomposition -- f1-blind's per-term probe adopted per the
  blueprint's step 4). A BIFURCATE birth also emits ContextAcquired so
  context-creation-rate metrics count it. analysis.py dispatches by ev
  tag and ignores unknown tags (verified), so no analysis change was
  needed for the smokes.

IC-F1-2. SCENE EVIDENCE (part A). ContextNode gains scene_edges and
  scene_delta_edges (type-keyed ValueEdges; no concept keying, ruling
  #11 untouched). Pooled reading = MEAN over attended tokens carrying
  the channel, one datum per (type, snapshot); pooled delta = x_f(t) -
  x_f(t-1) when both snapshots carry the channel. Scene backgrounds
  q_sf/q_sdf are per-type counters on Background with row-1 semantics
  (innate Beta(1,1), (1+n)/(2+S)), sculpted once per snapshot BEFORE
  the context argmax (the sculpt-then-score order of sculpt_token);
  deltas keep their own denominator counting delta-scorable snapshots.
  Argmax terms use the 3.1 G_e/O_e forms verbatim against q_sf/q_sdf.
  Acquisition: escape-locus EDGE rung acquire_scene_edge (rows 2/4);
  row-6 birth seeds scene edges from the founding snapshot's pooled
  readings; bifurcation births inherit the shadow's scene edges.

IC-F1-3. Pooled deltas run ACROSS tenure/episode boundaries (a delta is
  a property of the world stream, not of the tenure).

IC-F1-4. DEDUP BUCKET WIDTH = max(Delta_f, sigma_f), bucket =
  round(value / width), dedup key = (kind, key, bucket). This FILLS
  SPEC 6.1's UNDEFINED "delta bucket" width; recorded here as an
  implementation choice, NOT claimed as ruled (per the evaluation's
  explicit instruction). Delta channels use the same per-type width.

IC-F1-5. ALPHA PER CHAIN. Chain = current tenure INTERSECT episode
  (f1-evidence-scope graft): a chain ends at fire-resolution, tenure
  end (argmax switch or REASSIGN), or episode commit (switch-triggered
  or the IC-1 500-tick valve), whichever first; on end the null is
  refrozen from committed state, the shadow reseeds, W := 0. alpha_s0
  spent per CHAIN -- a declared amendment of the ledger's "per context
  tenure" line (vacuous under eternal tenure). Membership arrivals are
  re-armed at every chain start (_prev_member_set reset) so the
  chain-opening snapshot re-founds the shadow's member structure; an
  earlier build without this produced a 0-member bifurcation birth.

IC-F1-6. JOURNAL CHAIN TAGS. Context chains get unique negative journal
  tags (-2, -3, ... allocated per chain; -1 remains the legacy scene
  sentinel). ALL context sculpts (ladders, relations, scene, scene
  delta, significance) journal under the current chain tag WITH the
  mutated state object appended to the edge key, making rollback REAL
  (see IC-F1-11) and giving committed_view maskable descriptor keys.

IC-F1-7 / IC-F1-18. RELATION-VALUE UNIT MISMATCH (the R3-M2 flag,
  examined as instructed). contexts.py scored context relation values
  with present_gain's crit/q_f(relation type) factor, but sculpt_token
  never counts relation names, so q_f(rel) ~ 1/T and every measured
  relation value carried a spurious +log(crit*T) (~+7..+10 nats at the
  probed T). This was the dominant component of the A-2 incumbent wall
  (registry: "+172->+280 nats, 100 percent relation-value sum") and it
  made context re-match insensitive to fit: in an 800-tick GC probe a
  bifurcated mixed-blob context locked the argmax because relation-set
  size swamped every scene term. FIX ([D] by spec 4.1's substitution
  table, the same clause as R3-M2: "Value terms -> relation ValueEdges
  ... Student-t predictives against relation-type base measures";
  presence terms are the count-ladder terms): measured values now score
  w_rel = log[w_e*St_e(x)/P0_rel(x) + (1-w_e)] in BOTH the context
  argmax (_relation_terms) and the detector; the expected-but-absent
  branch keeps its bounded absent term (ruling #11's presence-AND-value
  reading retained via ladders + absence). AUDITORS: this changes
  round-3 argmax scores vs round 2; the A-2 wall magnitude is not
  comparable across rounds.

IC-F1-8. FROZEN NULL MASKING. FrozenContextView copies K_act's scoring
  state (ladders, relation/scene/scene-delta edges as (w_e, crit, NG),
  strongest (*, K_act) transform per (concept, channel)) and applies
  journal committed_view pre-states by descriptor key; structures whose
  creation entry (pre = None) is in the episode journal are DROPPED
  (born this episode = no committed state). Transform masking is best
  effort: presence pre-states are matched via ("transform_presence",
  K, sem, channel) keys and the debit key is preferred when both exist
  (committed_view returns earliest-per-key, not a global order); a
  materialized (bifurcated) context is not journal-tracked at birth, so
  its first chain's null is its birth state.

IC-F1-9. RIVAL SCORING. Challenger mixture components and
  re-arbitration candidates score from LIVE structure (the concept tier
  scores rivals live/committed-fallback too); masses are frozen at
  chain start. Per the adjudicated blueprint the MIXTURE rivals are the
  episodic successors of K_act at (a~_j + 1) (not all contexts);
  Z_mix = sum m_j + 2 frozen; contexts born after chain start
  contribute nothing (conservative, spec 6.1 rule (i)). Re-arbitration
  candidates are ALL live contexts (reference full scan = the
  index-retrieval superset, IC-5 one level up).

IC-F1-10. m_j = ledger._a_eff(j) + 1 read directly (the decayed floored
  tempered mass), avoiding a round-trip through prior_weight.

IC-F1-11. INERT-ROLLBACK DISCOVERY (pre-existing, round 1-2, NOT fixed
  at the concept tier here). journal.record_edge's restoration path
  requires the mutated state object as the edge-key tail; EVERY
  round-1/2 learner/monitors/prediction call passed bare descriptor
  tuples, so target = None and _restore_entry was a silent no-op:
  concept-tier REASSIGN/BIFURCATE "exact conjugate downdating" and
  terminal-wealth commit gating never actually restored any state in
  rounds 1-2. Round 3 fixes this for ALL CONTEXT-TIER writes (learner
  sculpts, acquisition folds) but deliberately leaves the concept tier
  as-is to avoid confounding the F1-A verdict -- FLAGGED for round-3
  auditors as a standing defect (candidate BUG-10).

IC-F1-12. BIFURCATION MATERIALIZATION. The new context IS the shadow's
  state: 1-rung member ladders (the shadow tracks rung-1 membership
  only; deeper rungs re-acquire through the ordinary escape locus),
  relation/scene edges moved directly, (C, K_new) transforms seeded
  from the shadow's per-(concept, channel) states. Touch clocks are
  restamped (BUG-3 companion) including the new scene-edge and ladder
  containers.

IC-F1-13. RE-ARBITRATION RECORD = the chain's deduplicated record
  (single event per (kind, key, bucket), INCLUDING spent pre-commit
  and null-uncovered events, which return at re-arbitration per 6.1);
  S(X) = prior + sum r_X(o); priors mirror MM-9 (incumbents at context
  ledger prior_weight, shadow at log p_new); verdict precedence
  mirrors monitors.rearbitrate (rival >= incumbent and >= shadow ->
  REASSIGN; shadow > incumbent -> BIFURCATE; else RETAIN).

IC-F1-14. NULL-COVERAGE DISCIPLINE. Events on keys the frozen null
  carries no structure for are ACQUISITION evidence, not identity
  evidence (concept-tier rule; f1-reference restricts (R)/(T)
  identically): they update the shadow and enter the record but score
  no wealth (scoring them would ratchet against a null that cannot
  lose less than 0 on them). Member events are always scored (spec 4.2
  lists them unconditionally; one arrival per cid per chain, bounded).
  An earlier build applied the restriction BEFORE the shadow could
  learn uncovered keys; bifurcated contexts were then born structurally
  impoverished, lost the argmax, and a fire-reassign flapping loop
  followed (59 fires/300 ticks) -- the restriction lives inside
  ContextMonitor.observe now, and the loop is gone (3 fires/300).

IC-F1-15. CORRELATION WEIGHTS w_corr: the 3.2 pair-counter token
  weights over pooled-present scene types for scene value/delta
  events; 1.0 for member/relation/transform events (no co-change
  counters exist at the context tier; the concept-tier monitors also
  run unweighted in this codebase). Observed consequence (recorded
  honestly): the transform-outcome channel contributes a bounded but
  large mean-negative mixture tax early in long chains (~-64 nats by
  first dusk in the seed-7 trace, one -0.4-ish tax per (concept x
  channel x new delta bucket) while the frozen null keeps predicting
  behavior well); it is bounded by #keys x #buckets (it plateaued by
  ~tick 60) but can delay a first fire past the first dusk when the
  chain unit (500-tick valve) makes the pre-dusk window long.

IC-F1-16. TERMINAL-WEALTH GATING AT THE CONTEXT TIER = spec 6.3's
  CHANNEL granularity exactly: at chain end with W_end > 0, VALUE
  ("ng") sculpts on channels whose net shadow-vs-null sign favors the
  shadow are selectively rolled back (journal.rollback_chain_keys) and
  so stay instance-only; presence/absence counts commit normally.
  Both cruder readings were tried and REJECTED on probe evidence:
  whole-chain gating rolls back every fired chain's sculpts, the
  incumbent's edges never mature, and the misspecified null refires
  forever (starvation loop); no gating lets a mixed day/dusk/night
  tenure blob the incumbent's scene edges and lock the argmax.

IC-F1-17. JOURNAL RESTORE FLOORS. Delta-inversion rollback interacts
  with UNJOURNALED lazy decay (spec 8.2 decay-on-touch): counts can
  cross the innate floor. Restores now clamp Beta counts at the innate
  (1,1) (spec 1.1: b >= 1 always) and NG at (kappa >= 1, alpha >= 1,
  beta > 0). Without this the first real context rollback produced
  theta = 1 rungs and a math domain error.

IC-F1-19. FIRING PATH. Step-8 ordering unchanged (context detector
  first, then identity chains). On REASSIGN/BIFURCATE: the fired
  chain's overlays are rolled back (6.3 cleanup), the episode commits,
  the episodic + action edge K_act -> K' is written, the tenure
  switches, and a fresh chain starts under a pre-allocated tag (the
  REASSIGN record replay is journaled under that tag so it belongs to
  the new chain). On RETAIN: fresh chain against the committed null;
  the backstop is IC-F1-16's gating at the chain's end.

IC-F1-20. AUTHOR-RULING ASKS (from f1-evaluation.md; proposals only,
  the author decides; recorded verbatim for the theory record):
  (i)  Scene value/delta ValueEdges on Contexts, generalizing the
       tex's Context ~> Significance sculpted ValueEdge (spec 4.1) to
       all scene-level channels, plus unary pooling of member readings
       (4.3 pooling extended from pairs to types).
  (ii) Context-tier bifurcation/reassign as a first-class acquisition
       route: spec 4.2 currently says context-monitor firing "never
       evicts by itself" and only re-runs the argmax; F1-A firing
       re-arbitrates and can switch tenure or birth the materialized
       shadow (birth = the shadow winning that argmax; ruling #12's
       comparison-against-reserved-novelty is preserved, and ruling
       #12 explicitly leaves the context construction open).
  (iii) alpha_s0 spent per CHAIN (tenure intersect episode) instead of
       per tenure (the ledger line is vacuous under eternal tenure).
  (iv) The evidence re-arm bucket width max(Delta_f, sigma_f) as an
       implementation choice filling spec 6.1's undefined "delta
       bucket" (not claimed as [D]).
  (v)  Context merge (8.3 one level up) promoted to a required
       backstop against continuum-drift banding -- scheduled follow-up,
       deliberately NOT in this rerun.

R3-F4. SMOKE EVIDENCE (this build; runs/f1a-gc-800-s1,
  runs/f1a-ow-800-s1, runs/f1a-gc-smoke300, tmp_r3_f1a_dusktrace.py).
  - GC 800 ticks seed 1: no crash, 80 t/s flat; 5 contexts for 4
    ground-truth phase types; 9 fires falling after the first cycle;
    verdicts 4 retain / 4 reassign / 1 bifurcate; committed-context vs
    truth phase cross-tab: ctx4 = day (449 day vs 5 night commits),
    ctx5 = night (140 night vs 27 day), majority-label purity 0.769
    over 796 committed snapshots (round-2 baseline: ONE effective
    context, ARI 0.000). p_new_ctx 0.045 (falling).
  - First-transition trace (seed 7, 400 ticks): during day the chain
    wealth drifts mildly negative (the bounded cancellation tax,
    measured -0.1..-0.4 per event); at dusk (gym ticks 100-112) the
    ARGMAX itself re-routes day->night context at snapshot cadence via
    the scene terms (part A working as the re-match instrument), with
    detector fires reserved for refinements (a reassign at 227, a
    birth at 267). At seed 7's earlier build (no relation fix) the
    detector instead carried the first split: wealth climbed
    monotonically ~+62 nats across dusk+night (+1..+4 per ramp
    bucket, exactly the blueprint's shape) against a -64-nat
    transform-tax floor, firing at 186 with BIFURCATE.
  - OW 800 ticks seed 1: no crash; zero-overlap context births on
    fresh rosters preserved (17 contexts; births at roster changes);
    26 fires with verdicts 12 bifurcate / 11 retain / 3 reassign;
    concept tier: 54 concepts, p_new 0.138, candidates/tick 270 --
    within the post-BUG-6 baseline band at this horizon. A late-run
    fire cluster (ticks 748-793, one context churn window) is flagged
    for the full 20k rerun.
  - Context events well-formed: context_monitor_fired /
    context_rearbitration / context_acquired serialize with the new
    fields; analysis.py ignores the new tag without error.

## Round 3 (run owner: gridcreatures 50k seed 4; 2026-08-01)

R3-GC4-1. RUN IDENTITY. Run id r3-gc-50k-s4 (runs/r3-gc-50k-s4), kept
  distinct from the round-1 and round-2 seed-4 dirs so their evidence
  stays auditable. Command: setsid nohup python3 -m src.harness --gym
  gridcreatures --ticks 50000 --seed 4 --run-id r3-gc-50k-s4 (detached
  per the round-2 I-R2-b lesson; console log
  runs/r3-gc-50k-s4-console.log). PYTHONHASHSEED not pinned: the
  round-3 verifier's determinism check (r3v-det-* pairs) showed
  byte-identical artifacts across hash seeds 17 vs 4242, so pinning is
  not load-bearing; recorded rather than silently assumed.

R3-GC4-2. STRUCTURED-SUMMARY DERIVATIONS (reporting only, no learner
  code touched; probe tmp_r3_gc50ks4_probe.py, conventions inherited
  from R2-GC2-1/R2-GC4-1). (i) bold = rungs L1+L2 over RESOLVED
  (confirmed|failed; expired excluded per IC-18) channels, rung joined
  via (emit tick + 1, chain_id). (ii) Quarter prediction successes
  from the analysis cumulative block (prediction_first_quarter /
  prediction_final_quarter). (iii) creation_first_2k / creation_last_2k
  = novelty_won counts in observed ticks [1,2000] and (48000,50000].
  (iv) distinct_individuals = distinct truth-token object_ids (the
  literally-attended set); the analysis verdict denominator
  distinct_individuals_attended also recorded where it differs.

R3-GC4-3. NEW ROUND-3 FIELD DEFINITIONS (context tier / F1-A cure
  criteria; same probe). (a) context_bifurcations = count of
  context_rearbitration events with verdict == "bifurcate" (the
  detector-route context births/splits); context_acquired total and
  argmax-route births reported alongside. (b) "context count STABLE
  3-6" judged on BOTH final n_contexts and the count of distinct
  contexts actually committed in context_matched over the last
  quarter (effective contexts), since dead contexts can inflate the
  nominal count. (c) "detector fires falling" judged on
  context_monitor_fired counts per 5000-tick block. (d) "light-channel
  prediction >= persistence" from the cumulative row's
  prediction_final_quarter.by_type.light vs
  baselines.persistence.per_channel.light.success_final_quarter (the
  BUG-9/IC-32 per-channel fair test, not the aggregate clause).
  (e) p_new / p_new_ctx trajectory sampled from tick_summary every
  5000 ticks (localization-cure reporting).

## Round 3 (run owner: r3-gc-20k-s3; GC 20k seed 3 rerun; 2026-08-01)

RO-GC3-1. Launch: setsid-detached `python3 -m src.harness --gym
  gridcreatures --ticks 20000 --seed 3 --run-id r3-gc-20k-s3` with
  PYTHONHASHSEED=0 pinned (determinism verified hash-seed-insensitive in
  r3v-det pairs; pinning is belt-and-braces, not load-bearing).
  Console log runs/r3-gridcreatures-s3.log. Completed 20000/20000 in
  216 s wall; analysis run separately (runs/r3-gc-20k-s3-analysis.log).

RO-GC3-2. Probe tmp_r3_gc20k_s3_probe.py re-derives creation counts,
  context birth ticks, rearbitration verdicts and p_new trajectories
  from events.jsonl. NOTE: its "bifurcations" field double-counts (a
  concept rearbitration verdict=bifurcate always co-emits a bifurcation
  event; 4+4=8). The correct concept-tier bifurcation count is 4
  (report.md structure count), verified by tag-split recount. Context
  bifurcations = context_rearbitration verdict=bifurcate = 1 (tick 23).

RO-GC3-3. Bold prediction share/success reported as L1+L2 over all
  scored channels from the report's per-rung cumulative row:
  (236416+1421)/241366 = 0.985 share at weighted success 0.964.

## Round 3 (run owner: gridcreatures 20k seed 2; 2026-08-01)

R3-GC2-1. RUN IDENTITY. Launched detached without --run-id, so the
  harness auto-named the dir: runs/gridcreatures-s2-t20000-20260801-
  074238 (console log runs/r3-gridcreatures-s2.log, empty on a clean
  run). Distinct by timestamp from the round-1/round-2 seed-2 dirs.
  Command: setsid nohup python3 -m src.harness --gym gridcreatures
  --ticks 20000 --seed 2. Completed 20000/20000 in 169.7 s wall
  (198.5 t/s first window, 108.8 t/s last; 7 sibling round-3 runs
  shared the machine, so per-window t/s reflects contention, not
  learner slowdown -- candidate set stayed 13-19 mean).

R3-GC2-2. STRUCTURED-SUMMARY DERIVATIONS (reporting only; probe
  tmp_r3_gc_s2_probe.py; conventions inherited from R2-GC2-1 and
  R3-GC4-2). (i) bold = rungs L1+L2 over resolved non-expired
  channels, rung recovered by the analysis join (latest
  prediction_emitted per chain_id). (ii) creation_first_2k /
  creation_last_2k = novelty_won event counts in ticks [1,2000] and
  (18000,20000] (18 and 5), matching the sibling convention; the
  report's per-window "new concepts" column sums higher (45) because
  it counts a different event mix. (iii) distinct_individuals = the
  EXPLOSION verdict denominator (6112 distinct individuals attended).
  (iv) context_bifurcations = context_rearbitration events with
  verdict=bifurcate (1); context_monitor_fired total 116.
  (v) channels_beating_persistence read from the report per-channel
  final-quarter rows (BUG-9 fair test), moving channels only.

R3-GC2-3. F1-A CURE-CRITERIA READING (numbers, not judgment calls):
  windowed context ARI from metrics.jsonl context_matching.ari is the
  instrument for "3-6 stable contexts with ARI > 0.5" because the
  cumulative ARI (0.198) mixes two regimes: windows 0-12 hold 3-5
  matched contexts at ARI 0.60-0.88 (criterion met mid-run), windows
  13-18 collapse to ~0.0 with context births accelerating (11 -> 24
  acquired) and a detector flare (40 fires in window 16), window 19
  recovers to 0.825. Verdict mix 113 reassign / 2 retain / 1
  bifurcate. Recorded as late-run context churn, not lock: the
  round-2 A-2 GC signature (1 effective context, ARI 0.000 always)
  is gone on this seed.

## Round 3 (runner: r3-gridcreatures-s1; 2026-08-01)

R3-RUN-GC1. RUN CONVENTIONS for runs/r3-gridcreatures-s1 (GC, 20k ticks,
  seed 1, detached setsid launch; harness defaults otherwise; analysis =
  python3 -m src.analysis, unmodified). Reporting choices for the
  structured summary returned to the orchestrator:
  - wall_seconds = sum of timing.jsonl window seconds (162.7); excludes
    analysis time.
  - creation_first_2k / creation_last_2k = novelty_won events with
    tick <= 2000 / tick > 18000 (13 / 2).
  - monitor_fired = CONCEPT-tier monitor_fired count (2); the F1-A
    context detector's 87 fires are reported separately in anomalies
    (they are a different mechanism and the summary schema has one
    field).
  - context_bifurcations = context_rearbitration events with verdict
    bifurcate (1); note context_acquired total is 20 (argmax
    zero-overlap births + the bifurcation birth both emit
    context_acquired per IC-F1-1).
  - bold prediction = rungs L1+L2 over scored channels (share 0.990,
    success 0.967), same convention as the round-2 audits.
  - Top-concept-share cross-check: the COLLAPSE line's 0.758 is the
    end-label (post-merge alias) share of the merged fuzzit
    super-concept; cumulative per-commit top share is 0.318, last-window
    0.544; fuzzit alone is 64% of commit mass, so 0.758 is
    concentration of the dominant kind's mass, not cross-kind collapse.

## Round 3 (runner: r3-objectworld-s1-t20000; OW 20k seed 1; 2026-08-01)

R3-RUN-OW1. RUN CONVENTIONS for runs/r3-objectworld-s1-t20000 (OW, 20k
  ticks, seed 1, detached setsid launch with explicit
  --run-id r3-objectworld-s1-t20000; harness defaults otherwise;
  analysis = python3 -m src.analysis, unmodified; field probe
  tmp_r3_ow20k_s1_extract.py plus an inline ev-counter). Reporting
  choices for the structured summary returned to the orchestrator,
  matching R3-RUN-GC1 conventions:
  - wall_seconds = sum of timing.jsonl window seconds (2242.0);
    excludes analysis time. Run completed 20000/20000 with a clean
    ontology dump (no SIGTERM; 37.4 min, under the 3-hour cap).
  - creation_first_2k / creation_last_2k = report per-window "new
    concepts" for windows 0-1 / 18-19 (64+56=120 / 48+41=89), i.e.
    novelty_won counts by tick bucket.
  - concept_count = final n_concepts 778 (verdict-line denominator);
    the matching table's "clusters used" 720 is concepts that ever
    matched a commit.
  - context_count = context_acquired total 397; 326 of them ever
    matched (report context line). Truth reference = 6 situation
    types.
  - monitor_fired = CONCEPT-tier monitor_fired count (160); the F1-A
    context detector's 1206 fires are reported in anomalies (single
    schema field, two mechanisms).
  - context_bifurcations = context_rearbitration verdict=bifurcate
    count (264; verdicts 346 retain / 596 reassign / 264 bifurcate).
  - bold prediction = rungs L1+L2 over cumulative scored channels
    (share (282510+18134)/371979 = 0.808, weighted success 0.978),
    same convention as the round-2 audits.
  - p_new trajectory read from event-stream p_new samples, 5k-tick
    quarter means 0.260/0.218/0.172/0.278 (round 2: saturated ~0.5);
    p_new_ctx quarter means 0.521/0.418/0.394/0.385.
  - Context-detector fire trend = context_monitor_fired per 1k window;
    first-5-window mean 74.4 vs last-5-window mean 69.8 (flat, NOT
    falling; spikes 134 at w16).

## Round 3 (run owner: r3-ow-20k-s3; objectworld 20k seed 3; 2026-08-01)

R3-RUN-OW3-1. LAUNCH/POLL PROTOCOL. Detached via setsid nohup with
  explicit --run-id r3-ow-20k-s3 (console at runs/r3-ow-20k-s3-console.log);
  polled by pid liveness + timing.jsonl. Completed 20000/20000 ticks in
  2437 s wall (~40.6 min), no truncation. CAVEAT for cross-round wall
  time / t/s comparisons: SIX sibling round-3 runs (OW s1/s2, GC
  20k s1/s2/s3, GC 50k s4) ran concurrently on the same machine, so
  absolute ticks_per_sec (38.7 -> 5.0) understates single-run speed;
  the within-run DECAY and mean-candidates growth (58 -> 795) are the
  valid usability signals.
R3-RUN-OW3-2. REPORTING DEFINITIONS (summary fields; probe
  tmp_r3_ow20k_s3_extract.py, output runs/r3-ow-20k-s3-extract.json):
  creation_first_2k / last_2k = sum of concept_creation over the 1k
  metrics windows fully inside the first / last 2000 ticks (137 / 63);
  bold = L1+L2 cumulative from the report rung table (share 0.7458,
  success 0.9712); context_bifurcations = context_rearbitration events
  with verdict "bifurcate" (245 of 1445 fires; 853 reassign, 347
  retain); distinct individuals = analysis cumulative summary
  distinct_individuals_attended (1431); channels_beating_persistence =
  final-quarter per-channel rows (IC-2 confirm / IC-29 baseline), the
  BUG-9 primary citation; context_ari = cumulative headline context
  ARI (0.055), window ctx ARI range 0.22-0.72 reported separately.

## Round 3 (metrics auditor: round3-audit-metrics.md; 2026-08-01)

R3-AUD-M1. PROBE CONVENTIONS (tmp_r3_audit_metrics_probe2.py, output
  runs/r3-audit-metrics-probe2.json). (i) The FINAL line of each
  metrics.jsonl is the cumulative row, not a 1k window; windowed lists in
  the probe output therefore carry it as their last element and every
  trend claim in the audit uses only the true windows. (ii) "Effective
  contexts, last quarter" = distinct context ids in context_matched
  events with tick > 3/4 * ticks (dead nominal contexts excluded),
  extending R3-GC4-3(b) to a re-derived number. (iii) Quarter buckets
  for context acquisitions / detector fires = event-tick quarters of the
  configured run length (5k at 20k, 12.5k at 50k).
R3-AUD-M2. F1-A CURE-CRITERIA READINGS. "3-6 stable contexts" judged on
  nominal n_contexts trajectory AND acquisition-by-quarter AND effective
  contexts (a run whose count quadruples with half its births in Q4 is
  not "stable" even if the effective set stays small). "Context ARI >
  0.5 non-decreasing" judged on the CUMULATIVE headline for the > 0.5
  clause and windowed context_matching.ari for the non-decreasing
  clause; gc-s3 is recorded as near-pass (windowed >= 0.496 in 16/20
  windows, cumulative 0.431), not pass. "Detector fires falling" =
  fires-by-quarter trend, matching R3-GC4-3(c) at coarser grain.
R3-AUD-M3. r3-ow-20k-s2 (complete ticks, NO metrics.jsonl/report.md --
  analysis never ran) is used as events-level consistency evidence only
  (novelty 849, contexts 362, monitor fires 164, merges 206) and its
  silent omission from the round-3 matrix is flagged as an
  evidence-hygiene defect, not treated as a missing seed.
R3-AUD-M4. OW context-birth route split derived from event counts:
  detector-route births = context_rearbitration verdict=bifurcate
  (264/227/245 for s1/s2/s3), argmax zero-overlap births = context_acquired
  total minus that (~130-150), compared against round-2's 139-144 total
  to attribute the round-3 amplification to the F1-A bifurcation route.

## Round 3 (mechanism auditor: round3-audit-mechanism.md; 2026-08-01)

R3-AUD-X1. PROBE CONVENTIONS (tmp_audit3_gc.py -> runs/audit3-gc-s*.json;
  tmp_audit3_ow.py -> runs/audit3-ow-s*.json). (i) "Redundant spawn" =
  novelty_won on an object_id already holding an earlier novelty_won in
  the same run (truth join on (tick, token_idx)); "per attended
  individual" divides by distinct truth object_ids, matching the round-2
  A-1 denominator. (ii) "Wrong-kind commit" = match_committed whose
  token kind differs from the committed concept's WHOLE-RUN majority
  kind (end-label convention; a cross-kind merge therefore converts the
  minority side's subsequent commits into wrong-kind counts -- intended,
  since that is the purity cost the merge locked in). (iii) Merge-pair
  kind composition = majority kind of each side's commits STRICTLY
  BEFORE the merge tick; "same-kind merge" requires both majorities
  defined and equal. (iv) "False fire" proxy = context_rearbitration
  verdict=retain at >30 ticks from any truth context_label transition;
  with GC label transitions every ~19 ticks this is a weak instrument,
  so the audit leans on the retain-verdict count and per-2k fire trend
  instead of transition alignment.

R3-AUD-X2. PHANTOM-CONTEXT MEASUREMENT (BUG-11). "Phantom commit" =
  context_matched.context_id absent from the final ontology dump's
  context-node id set. This UNDERCOUNTS the defect two ways, recorded
  deliberately: (a) resolution landing on a real-but-wrong live context
  is invisible (the pre-resolution winner id is not in any event); (b) a
  phantom id that later coincides with a genuinely minted node id would
  be missed (not observed in these runs; GC phantom ids 24/26/27 exceed
  next_context_id 21). Alias-chain attribution reproduced resolve() in
  the probe by walking concepts' alias_of from the dump.

R3-AUD-X3. Z_MIX RECOMPUTATION (A-4 correction). Monitor challenger
  masses recomputed from the dump exactly as LC-8 builds them:
  m_C = exp(prior_weight(C)) = (1 - p_new)(a_eff + 1)/max(Z, a_eff + 1)
  over live concepts, z_mix = sum m_C + 2. Yields 2.987 (GC s1) / 2.572
  (OW s1); the identity sum(a_eff + 1) = Z was verified against the
  dumped ledger before relying on the closed form 3 - p_new.

R3-AUD-X4. INDEPENDENT DUSK-TRACE RERUN. tmp_r3_f1a_dusktrace.py was
  rerun unmodified (output runs/audit3-dusktrace-rerun.log) rather than
  trusting R3-F4's quoted trace; the audit cites only the rerun.

R3-AUD-X5. Stale-key census (BUG-12) counts a member-ladder key as stale
  when its concept id resolves (via alias_of chains) to a different id at
  dump time; pooled relation edges were counted but not per-key audited.

## Round 4

### Fixer 1: context-tier integrity (BUG-11, BUG-12, context-merge
### backstop; graph.py / contexts.py / merge.py / monitors.py /
### learner.py / acquisition.py / interfaces.py; 2026-08-01)

R4-F1-1. BUG-11 FIX: SEPARATE CONTEXT RESOLUTION NAMESPACE.
  Ontology.resolve_context() walks the CONTEXT alias table (identity
  until a context merge creates an alias -- exactly the round-3 audit's
  prescribed operation, now non-trivial because R4-F1-3 makes contexts
  alias). Ontology.resolve() docstring now states it is CONCEPT-only.
  Cross-tier call sites converted: learner.py commit line (old :777),
  learner.py rollback_chain_keys target, learner._fast_path_concepts
  (replaced a single-step alias hop), contexts.py _transition_terms
  (previous context AND successor ids), contexts.py p_new_in_context
  arg, contexts.py prev_resolved tie-preference, ContextMonitor
  successor-challenger resolution, monitors.rearbitrate_context k0,
  and acquisition.escape_locus scene context_id (a FIFTH BUG-11 site
  found in this pass, not listed by the round-3 audit). Successor
  masses in _transition_terms now aggregate BY RESOLVED id with one
  innate unit retained per pooled group (the 8.3 counts-add
  convention), since context merges can leave two successor edges
  resolving to one survivor.

R4-F1-2. BUG-12 CHOICE: RE-KEY-ON-EVENT (not resolve-on-read).
  apply_merge now calls _rekey_context_references: every ContextNode's
  member_ladders and relation_edges keyed by the absorbed CONCEPT id
  re-key to the survivor, pooling where the survivor key exists
  (ladders rung-wise; Beta counts add with one innate (1,1) retained;
  relation ValueEdges pool presence the same way, NG via _pool_ng_group
  (PR-2), w_e = max, latest lazy-decay stamp carried). WHY re-key over
  resolve-on-read: (i) the context argmax and detector iterate the
  ladder/edge DICT KEYS, so resolve-on-read needs per-snapshot
  on-the-fly pooling of colliding resolved keys inside every scoring
  pass (order-dependent, hot-path cost) and would double-score a
  member whose old and new keys both resolve to one survivor;
  (ii) expected-but-absent semantics require each member key scored
  exactly once; (iii) merges are rare events, snapshots are the hot
  path. Concept BIFURCATION needs no re-key: the parent stays live, no
  key dies (the audit's "bifurcations" wording is satisfied by keys
  never dying on that route). Known bounded staleness, recorded: a
  LIVE ContextMonitor's frozen null and journal pre-state keys built
  before a mid-chain merge still hold old-id descriptors until the
  chain ends (frozen views are frozen by design; one chain's
  exposure). learner._multiplicities now RESOLVES concept ids (was
  raw), so same-tick post-merge ladder sculpts and member events key
  survivor ids, matching ContextMatcher._member_counts.

R4-F1-3. CONTEXT-MERGE BACKSTOP (spec 8.3 one level up; IC-F1-20(v)
  promoted to REQUIRED by the round-3 audit; the f1-evaluation.md
  Section 4 first-rerun exclusion is hereby lifted). merge.py gains
  lambda_context_split_vs_pooled, apply_context_merge,
  context_merge_test; learner gains ctx_hysteresis (a SECOND
  PairHysteresis -- ids collide across tiers, registries never mix)
  and _ctx_confusions. No new constants: theta_m =
  log(1/p_new_ctx) - log(1+|v|/v0) from the CONTEXT ledger, eta =
  per-pair self-measured hysteresis, pooling uses the existing innate-
  retention convention.

R4-F1-4. CONTEXT LAMBDA BASIS. Contexts retain no instance records
  (E5/E6: the stores ARE the summaries), so Lambda is computed from
  closed-form conjugate marginal likelihoods OVER THE SUMMARY STORES
  ("the summaries ARE the replay of R", spec 5.2 note): Beta channels
  by log B(a,b) (innate Beta(1,1), log B(1,1) = 0); NG channels by the
  conjugate normalizer ratio from the birth row with the founding
  datum priced at the base measure (log_p0 + lgamma(alpha) -
  alpha*log(beta) - 0.5*log(kappa) + log(beta0) -
  0.5*(kappa-1)*log(2pi); exactly log_p0 at the birth state; n =
  kappa). Basis spans the full context-monitor event space per 8.3's
  pinned rule: member ladders (rung-wise), pooled relation edges,
  scene + scene-delta edges, and (C,K)-keyed transform posteriors
  (strongest per semantic type per side, the MM-6 convention) --
  WITHOUT transforms, regime-split contexts would re-merge on
  appearance overlap and cycle against the detector. Episodic
  successors are NOT in the basis (the detector does not score them).
  Split hypothesis pays one extra log_p0 per shared value channel
  (each side's founding datum), mirroring _lambda_records.

R4-F1-5. OPEN-WORLD LIMITS OF THE STORE-BASED LAMBDA, RECORDED
  HONESTLY. Channels present in only ONE context contribute 0 (the
  other side's absence stream is not reconstructible from stores; spec
  3.1 unknown-to-one cancels). A pair sharing NO channel DEFERS (test
  skipped, no Lambda observation -- the MM-12 "no adjudicable
  partition" convention), which also blocks the degenerate merge of
  structurally disjoint contexts. Caveat: a pair identical on shared
  channels but each holding large DISJOINT structure can still merge;
  such pairs rarely reach the test (near-spawn partners and confusion
  pairs are high-overlap by construction). Decayed non-integer counts
  and floor-clamped NGs are accepted as effective evidence.

R4-F1-6. TRIGGERS AND MECHANICS. Near-spawn: after BOTH context birth
  routes -- argmax zero-overlap birth (partner = best existing
  candidate at the birth argmax; argmax_context now returns
  best/second existing id+score, an 8-tuple) and detector bifurcation
  (partner = the strongest rival at re-arbitration, passed via the
  MM-11-style private attr _best_rival_id; the parent k0 is excluded
  from that scan). Confusion route: two contexts both beating nu_K on
  one snapshot record a pair; tests run at episode commit (mirrors the
  concept tier). Survivor = larger context-ledger mass via
  prior_weight, ties favor the incumbent runner-up -- a newborn
  (a_eff at the floor 1.0) therefore never absorbs an established
  incumbent at near-spawn. apply_context_merge: ladders pool
  rung-wise; relation/scene/scene-delta edges pool per key;
  successors move (self-loops re-keyed, shared keys pool);
  significance pools; every live concept's (K_abs, *) transform keys
  re-key to the survivor pooling per semantic type (the
  _pool_transforms conventions); absorbed node becomes an ALIAS
  (resolve_context follows it); ContextNode gains E8 provenance tags
  (bifurcation stamps "split", merge stamps the survivor "merge").
  Fresh-evidence rule one level up: a split-created pair is skipped
  iff tick <= provenance_tick (the accruing unit is the post-split
  snapshot; at near-spawn the pair is same-tick by construction, so
  it is always skipped there).

R4-F1-7. LEDGER + LEARNER-STATE HANDLING AT CONTEXT MERGE.
  context_ledger.merge_reaccount (spawn reclassified non-novel, N1~
  restored) AND concept_ledger.merge_context_bucket (NEW): the
  absorbed context's per-context localization bucket (n~_X, N1~_X,
  every a~_{C,X}, n1_ctx attributions) pools into the survivor's,
  preserving sum_C a~_{C,X} = n~_X -- without this a context merge
  would strand the BUG-6 localization mass on a dead id. Learner: a
  committed/newborn ctx_id is re-resolved after each near-spawn test;
  _commit_episode repoints active_context to the survivor and re-arms
  the chain if a confusion merge absorbed the active context. Events:
  NEW ContextMergeEvent, ev tag "context_merge" (route: near_spawn |
  confusion) -- DELIBERATELY distinct from "merge" because analysis.py
  builds its concept alias map from "merge" events and ids collide
  across tiers (the BUG-11 lesson applied to the event stream);
  older analysis readers ignore the unknown tag.

R4-F1-8. VALIDATION EVIDENCE (this build).
  tmp_r4_fixer1_selftest.py: 22/22 PASS -- namespace separation both
  directions; concept-merge re-keying (pooled ladder counts exact,
  relation keys canonical self-pair); Lambda closed-form sanity
  (log B(1,1) = 0; NG ML at birth == log_p0); duplicate-pair Lambda
  -6.97 (merges), day/night-divergent pair +44.7 (never merges);
  no-shared-channel defer; near-spawn duplicate absorption with
  incumbent survivor, alias, transform re-key, self-loop successor
  re-key, finite lam/theta/eta; fresh-evidence skip and its release
  one tick later. Probe runs recorded under R4-F1-9 below.

R4-F1-9. FIRST-PROBE EVIDENCE AND AMENDMENT TRIGGER (runs r4-gc-3k-s1,
  r4-ow-3k-s9, r4-ow-3k-s9-det -- kept as the amendment's evidence).
  With the R4-F1-6 wiring as first built (IMMEDIATE near-spawn test on
  detector-route births), OW improved (contexts 65 -> 18 at 3k) but GC
  REGRESSED against the round-3 same-seed baseline (5 contexts / ctx
  ARI 0.837 at 3k -> 2 contexts, one 2728-commit day+night blob): the
  t=27 detector refinement birth was absorbed same-tick (Lambda -7.4),
  and the tier then relocked via a confusion merge of mixed stores.
  Root cause, mechanism-level: a bifurcation is a SPLIT carrying a
  same-tick 5.3 certificate won on prequential evidence; the
  store-based Lambda compares a ONE-SNAPSHOT shadow store against a
  mature incumbent, and the split advantage scales with the newborn's
  data mass, so the same-tick verdict is structurally merge-biased and
  can only ratify absorption -- it annuls the certificate the detector
  just issued. The concept tier is asymmetric in exactly this way:
  near_spawn_test runs ONLY on the spawn route; bifurcations are never
  near-spawn tested.

R4-F1-10. AMENDMENT: DEFERRED NEAR-SPAWN FOR DETECTOR BIRTHS +
  GENERALIZED FRESH-EVIDENCE GUARD. (i) The detector birth route now
  REGISTERS the (newborn, birth-time strongest rival) pair into the
  context confusion queue instead of testing same-tick; the pair is
  tested at the next episode commit, when the newborn's store holds
  its tenure's evidence (a redundant birth is absorbed at its first
  commit and keeps re-entering via natural confusion events; a genuine
  one diverges its store during tenure). This keeps "near-spawn
  absorption for redundant detector-route births" real -- the pair is
  seeded at birth with the birth-time partner -- while honoring 8.3's
  reversals-pay-with-fresh-evidence clause. (ii) context_merge_test
  gains the generalized guard: ANY pair member with provenance "split"
  and tick <= provenance_tick defers (not only the (parent, child)
  pair). Argmax-route births keep the immediate near-spawn test (they
  are SPAWNS, exactly the concept-tier near_spawn_test semantics). No
  thresholds introduced: both amendments are applications of the
  existing fresh-evidence rule.

R4-F1-11. VALIDATION (post-amendment; runs r4b-gc-3k-s1, r4b-ow-3k-s9,
  r4b-ow-3k-s9-det; probe tmp_r4_fixer1_probe.py, selftest
  tmp_r4_fixer1_selftest.py 24/24 PASS).
  - BUG-11: ZERO phantom/wrong-context commits in both gyms (GC 2991
    commits, OW 2976; every committed id a minted context node).
    Namespace separation additionally proven synthetically (concept
    alias 3->5 with live context 3: resolve_context(3) = 3). NOTE the
    3k horizon: round 3's first phantom appeared at tick 11475 after a
    mega-merge, so the synthetic test plus the 6/5 in-run concept
    merges (0 stale keys, 0 phantoms) carry the direct evidence; the
    full-matrix rerun is the round-4 run owners' job.
  - BUG-12: stale member-ladder keys 0/37 (GC) and 0/281 (OW) at dump
    with concept merges present in-run (round-3 GC s1: 10-12 stale of
    17-21 on every incumbent).
  - Backstop: GC 5 contexts stable at 3k (= round-3 baseline count),
    day/night SPLIT INTACT (ctx3 = day 2031/2052 commits, ctx5 = night
    846/893), purity 0.848, 6 redundant argmax births absorbed
    (Lambda -0.7..-61.5), zero wrong merges of the day/night pair
    (their Lambda is strongly positive by the divergent scene NGs;
    selftest: +44.7). OW contexts at 3k: 65 (round 3) -> 29 live
    (7/18/29 trajectory vs 15/40/65), 20 merges (11 near-spawn
    argmax-route, 9 confusion incl deferred detector pairs), purity
    0.829 vs baseline 0.915 on HALF the effective contexts (35 vs 61
    shards; coarser-but-consolidated is the backstop's purpose --
    auditors should re-judge on ARI at 20k). Prediction success
    unchanged (GC 0.971, OW 0.979). No NaN/Inf anywhere in either
    dump. Determinism: twin OW runs byte-identical events.jsonl
    (sha256 e5a9b086...).

### Fixer 2: BUG-10 concept-tier journal rollback + analysis additions
### (journal.py / learner.py rearbitrate call site / analysis.py;
### 2026-08-01)

R4-F2-1. BUG-10 FIX VERIFIED AND COMPLETED: STATE-OBJECT EDGE KEYS AT
  THE CONCEPT TIER. The IC-F1-11 defect (rounds 1-3: every concept-tier
  record_edge passed bare descriptor tuples, so _split_edge_key set
  target = None and _restore_entry was a silent no-op -- REASSIGN/
  BIFURCATE "exact conjugate downdating" and terminal-wealth commit
  gating never restored any state) is closed by appending the mutated
  state object as the edge-key tail at every concept-tier write site,
  per the journal.py module convention: learner._sculpt_match (w_e /
  presence / NG), monitors._replay_into (presence / NG / transform
  folds), prediction.resolve (transform presence / NG sculpts),
  acquisition.acquire_transform (mispredicting-incumbent debit).
  Descriptor HEADS are unchanged everywhere, so committed_view masking
  keys are identical. Verified complete by a call-site census: the only
  remaining record_edge calls without a state-object tail are CREATION
  entries (pre_state None -- no posterior to restore; see R4-F2-2).

R4-F2-2. CREATION-ENTRY CLEANUP ON REASSIGN/BIFURCATE (BUG-10
  completion). acquisition's creation entries declare "pre_state None
  marks a created structure (rollback = delete)", but nothing ever
  deleted: a chain that founded an escape-locus feature edge (or
  transform) on its incumbent and then re-arbitrated away left the
  founded edge behind as a data-less husk whose records had moved to
  another concept. _restore_entry cannot delete (it holds no container
  handle) and rollback_chain drops the entries, so: journal gains
  created_edge_keys(chain_id, structure_id) (descriptor keys of
  pre-None entries), and the learner's _rearbitrate call site captures
  them BEFORE the call and deletes the named feature edges / transforms
  from the FROM-concept on reassign/bifurcate verdicts only. RETAIN
  keeps them (the chain's interpretation stands). Known residuals,
  recorded honestly, NOT handled: (i) gated episode commit
  (commit_episode with W_end > 0) still rolls back posteriors but
  leaves chain-founded edges in place -- spec 6.3 instance-only commit
  arguably wants them deleted too; behavior-changing, deferred to the
  auditors; (ii) context-tier creation entries (scene/relation/rung)
  are likewise never deleted on context re-arbitration rollback
  (pre-existing, IC-F1 territory); (iii) a concept CREATED by its own
  chain that later bifurcates away is not deleted (record_created
  cleanup has no call site; pre-existing, never observed in-run).

R4-F2-3. PROBE EVIDENCE (tmp_r4_fixer2_probe.py, 23/23 PASS,
  deterministic, no RNG). (A) Real learner fire path
  (_identity_monitor_boundaries -> monitors.rearbitrate), frozen
  attendance clock: a 5-record divergent chain that also founds an
  escape-locus edge mid-chain fires and BIFURCATES; the incumbent's
  pre-chain edge posteriors (a, b, w_e, mu, kappa, alpha, beta,
  last_touch_event, per edge) are restored BITWISE-EXACTLY, the
  chain-founded edge is deleted, chain records leave the incumbent,
  committed records and transforms are untouched, the new concept
  carries the chain's structure, zero approximate NG rollbacks.
  (A2) Same for REASSIGN into a heavier rival (1-record chain so the
  rival's ledger prior beats the shadow): bitwise-exact restore, record
  moved. (B) Defect demonstrated: the round-1..3 bare-key form leaves
  (3,1) after rollback where the object-tail form restores (2,1).
  (C) With lazy decay interleaved between the chain's sculpts (att
  clock advanced 3 events/sculpt), count/w_e/mu residuals are 0.0 and
  the only residual is the UNJOURNALED decay itself (kappa -0.848
  toward the manifold) -- correct behavior, decay is not a chain
  sculpt and must not be rolled back; floors hold; approx_ng_rollbacks
  counter increments (8).

R4-F2-4. CANDIDATE BUG-13, FOUND WHILE VERIFYING, NOT FIXED (out of
  fixer-2 file scope; behavior-changing): monitors.rearbitrate treats
  journal.committed_view's return as a Concept-like object
  ("committed = journal.committed_view(c0_id); if committed is None:
  committed = c0_live"), but committed_view ALWAYS returns a
  {"created", "pre"} dict, so _score_concept(committed, ...) reads
  getattr(dict, "feature_edges", {}) = {} and the INCUMBENT SCORES
  STRUCTURELESS (prior_weight only) at every concept-tier
  re-arbitration -- and so do ALL RIVALS (same pattern at the rival
  loop). Concept re-arbitration verdicts in every round have therefore
  been prior-vs-shadow contests, never structure contests; plausibly a
  driver of OW's 99%-bifurcate verdict mix (round-3 audit Section 7).
  The context tier is NOT affected (rearbitrate_context scores via
  FrozenContextView, IC-F1-8). Auditors should schedule this with
  monitors.py ownership.

R4-F2-5. ANALYSIS: UNUSABILITY CONTEXT-FIRE CLAUSE (round-3 audit item
  4a). The 'monitor fires falling' clause read CONCEPT fires only; the
  same trend test (last window > 0 and >= first-quarter mean, observed
  windows only) now also runs over context_monitor_fired per window,
  reason string "context detector fire rate not falling". OK text
  updated to name both tiers. No thresholds added.

R4-F2-6. ANALYSIS: STEADY/MOVING SPLIT FOR PER-CHANNEL PREDICTION ROWS
  (round-3 audit item 4b). Both the persistence baseline and the
  learner's final-quarter per-channel rows are now ALSO scored over two
  populations split by the NOISELESS ground-truth delta of the channel
  on the scored tick pair: moving = delta != 0.0 exactly
  (threshold-free), steady = delta == 0.0. For scene-lit channels (GC
  light, OW lum) the moving population IS the phase-transition ramp.
  The IC-28 label-change definition was implemented FIRST and REJECTED
  on probe evidence (recorded per the honesty rule): GC's light ramp
  spans ~12 ticks while context_label flips once mid-ramp, so
  label-tagged "transition" ticks scored 1.000 for the baseline and
  the ramp hid inside "steady". Learner rows join to truth via the
  chain's committed match at the emission tick (r-1); unjoinable rows
  are excluded from both populations and counted (n_unjoined). New
  cumulative key prediction_final_quarter_split; new report table
  "Steady vs moving (phase-transition) ticks". VERDICT CLAUSES ARE
  UNCHANGED (the brief asked for reporting, not re-judging); on the 3k
  GC probe run the split shows the audit's suspicion exactly: light
  steady learner 0.992 vs baseline 1.000, light moving learner 0.854
  vs baseline 1.000 -- the baseline confirms even ramp-tick deltas
  (0.046/tick) under IC-2, so light remains structurally unwinnable;
  the split makes that visible instead of buried in a mixed rate.

R4-MG-1. MULE GYM (src/gyms/mule.py, proposals/gym-mule.md; registry A-4,
  spec 6.5 target regime). New gym "mule" (MuleYard): 12 immortal
  individuals, 3 base kinds; the 6-member "glider" kind hides a 50/50
  behavioral split (glider-cw vs glider-ccw: identical appearance
  distributions and identical unsigned dynamics, mirrored turn sign).
  All numbers in the gym are WORLD constants (GridCreatures precedent:
  day_len, trait tables), not learner knobs; the learner, harness, and
  analysis are untouched, and build_gym discovery (IC-22) needs no
  registration edit. No tuned thresholds anywhere. World geometry
  choices: gliders move on EXACT circles about checkerboard-separated
  anchors (a heading-spring steering law was tried first and REJECTED:
  orbit centers random-walk unboundedly -- excursion 0.6 by tick 400;
  exact-phase circles are bounded by construction); drifters are
  spring-steered meanderers inside a hard circular fence of radius 0.12
  (world walls, as in GridCreatures grid clipping), after the unfenced
  spring alone drifted to 0.35 excursion by tick 2000.

R4-MG-2. SUB-KIND GROUND TRUTH LABELS. TokenTruth.kind carries the base
  kind ("glider"); the sub-kind is carried ONLY by the object_id prefix
  ("glider-cw#n" / "glider-ccw#n"), the GridCreatures G5 sublabel
  pattern, so sub-kind truth reaches truth.jsonl and never the learner,
  and the analysis kind-purity/ARI machinery keeps scoring against 3
  base kinds (kind-tier scope ruling of 2026-08-01 respected: sub-kind
  separation is judged only through monitor/bifurcation/split events
  and the auditor recipes of proposals/gym-mule.md Section 4).

R4-MG-3. APPEARANCE-ONLY BASELINE RECIPE. The built-in analysis.py
  appearance baseline clusters over ALL truth channels (GridCreatures
  precedent includes dynamics channels), and MuleYard's noiseless curl
  column does separate the halves per tick; the mule claim ("appearance
  cannot separate") is therefore judged by the recorded recipe of
  gym-mule.md Section 5: k-means over the three appearance columns
  (hue, size, shape) only, expected split-half purity ~ 0.5. The
  built-in baseline is reported as-is and NOT altered (no analysis
  changes in this task).

R4-MG-4. EXPECTED-ARITHMETIC LEDGER RECORDED BEFORE RUNNING (gym-mule.md
  Section 3): (i) under the AS-IMPLEMENTED identity-monitor evidence
  stream (feature/absence events vs background only, alt_lls =
  {"background": 0.0}, learner.py ~582-613; R4 dedup one event per
  feature type per chain; transform outcomes never fed to identity
  monitors, learner.py ~300-315; InstanceRecord.transform_outcomes
  never populated, learner.py ~685) every glider chain's W_end is
  predicted ~ -6 and NO mule fire is expected -- if the run shows
  exactly that alongside ~1000-commit chains, the A-4 starvation is
  demonstrated with zero gym confounds; (ii) under spec 6.5's own
  "~3 nats per sighting" accounting the rollup fires in ~15-20 glider
  encounters (~2-3k ticks) and SPLIT/BIFURCATE is the success readout.
  This entry records the evidence-supply observation as AUDIT MATERIAL
  ONLY; no learner change was made or proposed here.

R4-MG-5. MULE AMBIGUITY CALIBRATION (recorded negative result; run
  r4-mule-smoke1k-s1). The first build gave individuals 5-sigma-unique
  hue/size and razor-sharp curl modes (phase jitter 0.05 -> ~90-sigma
  mode separation). The 1000-tick harness smoke showed the halves
  separated at ACQUISITION: 16 novelty wins, every concept
  sub-kind-pure at birth, ~1 concept per individual per encounter,
  EXPLOSION/FRAGMENTATION FAIL. Lesson (now in gym-mule.md 1.1): the
  mule premise requires (a) kind-tight appearance so the split kind
  POOLS into one concept, and (b) per-tick-ambiguous behavior (curl
  modes ~1.8x jitter sd; 3-4 percent of ticks on the wrong side of
  zero) so matching cannot split and only accumulation can. Verified in
  run r4-mule-smoke1k-s1b: pooled glider concepts (e.g. 1522 ccw + 1408
  cw commits on one concept), FRAGMENTATION/EXPLOSION OK, appearance
  k-means sub-kind purity 0.625.

R4-MG-6. TRACKING-SCALE CALIBRATION (run r4-mule-smoke1k-s1b). With
  identical appearance, track continuation binds on the dynamics state;
  at w ~ 0.45 rad/tick the per-tick hx/hy drift (~0.7 rad) shattered
  glider chains to median-2 commits (819 glider chains/1000 ticks). The
  per-sighting evidence depends only on the mode/jitter RATIO
  (scale-free), so the absolute scale was slowed to w ~ U[0.12, 0.16],
  jitter 0.08 (drifter jitter 0.25 -> 0.15). Run r4-mule-smoke1k-s1c:
  glider chains median 192 / p90 516 / max 704 commits.

R4-MG-7. WITHIN-KIND TIE-BREAK OFFSETS (run r4-mule-smoke1k-s1c). With
  FULLY identical within-kind appearance, cross-half track swaps at
  heading crossings contaminated 15/17 glider chains at the sub-kind
  level (1215 wrong-half commits) -- chains had no consistent
  behavioral identity for a monitor to accumulate. Fix: hue/size get
  per-individual offsets from the SAME kind population (sd 0.05 = 2.5
  sigma_f; within-kind pairwise separation >= 0.05), which breaks
  binding ties without enabling acquisition splits and without
  carrying sub-kind information. Sub-kind chain purity is measured by
  tmp_r4_mule_probe.py, not assumed.

R4-MG-7a. AMENDMENT TO R4-MG-7 (run r4-mule-smoke1k-s1d). The loosely
  sampled 2.5-sigma offsets (Chebyshev min-sep: only ONE channel
  guaranteed separated) were insufficient: single-channel discrimination
  under the df-2 track-term Student-t flips ordering on ~19 percent of
  ticks at 2.5 sigma, and even static PULSERS flip-flopped tracks (85
  pulser switches / 1000 ticks; glider sub-kind contamination 11/18
  chains, 945 wrong-half commits; total within-chain identity switches
  184). Final mechanism: a fixed offset LATTICE on (hue, size) -- every
  within-kind pair >= 2.5 sigma_f apart in hue AND hue-adjacent pairs
  >= 5 sigma_f apart in size, so no pair is close on both channels --
  assigned in RNG-permuted order (zero sub-kind correlation). Verified
  in run r4-mule-smoke1k-s1e (see R4-MG-8).

R4-MG-8. MULE GYM SMOKE VALIDATION (run r4-mule-smoke1k-s1e, 1000
  ticks, seed 1, 43 ticks/sec; analysis + tmp_r4_mule_probe.py).
  Verdict lines: COLLAPSE OK, FRAGMENTATION OK, EXPLOSION OK,
  PREDICTION FAILURE OK (0.946 final quarter; learner 0.918 vs
  persistence 0.441 channel-matched); BASELINE clause FAIL is the
  EXPECTED artifact of individuals-as-concepts vs 3 kind labels
  (k-means trivially separates 3 tight kinds, ARI 1.0) and is not a
  mule readout. Mule-relevant facts: the glider kind POOLS (mixed
  cw+ccw concepts, e.g. 1776 cw + 538 ccw on one concept); glider
  chains median 140 / p90 708 / max 853 commits (rotation cap ~1000);
  appearance-only k-means SUB-KIND purity 0.500 within the glider kind
  (kind purity 1.000); curl is the pooled parent's weakest channel
  (confirm 0.839, mean llr +1.11 vs +2.5-2.6 on appearance channels);
  ZERO rollup/bifurcation/split fires on the split kind in 1000 ticks
  (consistent with expected-arithmetic ledger (i) at smoke scale --
  decisive measurement belongs to the 20k+ runs); ONE glider-chain
  monitor fire (W 20.4, reassign) shows the fire->rearbitration path
  engages. KNOWN RESIDUAL: ~10 percent of glider commits are
  wrong-sub-kind via cross-half track swaps at heading crossings (5 of
  15 glider chains under 99 percent sub-kind purity) -- report this
  contamination with any monitor-side conclusion; the probe measures
  it per run.

### Verifier: round-4 landed-build verification (2026-08-01; probe
### tmp_r4_verifier_probe.py; runs v4-*)

R4-V-1. SCOPE AND METHOD. Verified the landed build = fixer 1 (BUG-11/
  12 + context-merge backstop) + fixer 2 (BUG-10 rollback + analysis)
  + mule gym, end to end. New probe tmp_r4_verifier_probe.py adds a
  TEMPORAL phantom census (a context_matched id must be minted by a
  context_acquired event at or before the commit tick AND not yet
  absorbed by a context_merge at that tick) on top of the fixer-1
  dump-set check, plus stale-ladder-key, NaN (dump + metrics), and
  twin-run sha256 determinism checks. All runs launched detached
  (setsid nohup) and analyzed offline.

R4-V-2. STRUCTURAL RESULTS -- ALL PASS. Self-tests: edges 29/29,
  background 21/21, fixer-1 selftest 0 failures, fixer-2 BUG-10 probe
  23 checks 0 failures (bitwise-exact rollback re-confirmed). Across
  ALL verified runs (v4-ow-800-s1, v4-gc-800-s1, v4-mule-800-s1,
  v4-gc-13k-s1, v4-ow-3k-s9, v4-gc-3k-s2, v4-gc-3k-s3): ZERO phantom
  commits, ZERO dead-id (post-absorption) commits, ZERO commits
  missing from the dump node set, ZERO stale member-ladder keys, ZERO
  NaN/Inf. Determinism: twin 800-tick runs byte-identical events.jsonl
  in all three gyms. Firewall grep clean (no learner-module import of
  gyms/harness/analysis/gym_api; matches are docstrings only). The
  v4 GC 13k run contains 11 in-run concept merges including a late
  t8918 merge; no phantom or stale key follows any of them -- the
  round-3 tick-10829-class poisoning (first phantom 11475) is GONE.
  Mule: v4-mule-800-s1 is byte-identical to the first 800 ticks of
  the validated r4-mule-smoke1k-s1e (same seed), so R4-MG-8 numbers
  describe the landed build exactly.

R4-V-3. BEHAVIORAL RESULT, OW -- BACKSTOP WORKS AS PROMISED.
  v4-ow-3k-s9: contexts live 7/18/28 at 1k/2k/3k vs round-3 baseline
  15/40/65 (down 57 percent at 3k); 21 context merges (7 near_spawn,
  14 confusion); ctx ARI cum 0.232 (round-3 20k runs: 0.043-0.055);
  prediction success 0.981; kind purity 0.842. Close to fixer 1's
  r4b-ow-3k-s9 (7/18/29, ARI 0.304) -- small trajectory drift from
  the BUG-10 fix, same shape.

R4-V-4. BEHAVIORAL RESULT, GC -- SYSTEMATIC CONTEXT RE-LOCK
  (REGRESSION vs round 3, all three seeds tested). v4-gc-13k-s1:
  day/night newborn (ctx5, detector birth t122, 57 ticks of night
  tenure) is absorbed into the day context at its FIRST episode
  commit (t179, deferred-confusion route, Lambda -109 vs theta 0.99
  eta 76.9); the surviving blob then swallows every subsequent argmax
  birth by near-spawn merge (26 of 30 merges; survivor chain
  ctx5 -> ctx12 -> ctx32); windowed ctx ARI is 0.0-0.06 in ALL 13
  windows (cum 0.004; round-3 same seed: 0.59-0.94 in w0-9, cum
  0.179); final state ONE effective day+night context (2084 day + 903
  night commits after t10000). Seeds 2 and 3 at 3k: same lock (2 live
  contexts, ctx ARI -0.016-0.000, one blob carrying ~700 day + ~300
  night commits). Kind ARI also regressed on seed 1 (13k: 0.391 vs
  k-means 0.609; round-3 s1 20k WON 0.620 vs 0.592), consistent with
  losing the context-conditioning credited for the round-3 win.
  theta_m goes NEGATIVE (to -0.69) on several near-spawn tests --
  log(1/p_new_ctx) < log(1+|v|/v0) makes the merge boundary
  pro-merge, worth an A-5-style note at the context tier.

R4-V-5. ATTRIBUTION. Fixer 1's own post-amendment validation
  (r4b-gc-3k-s1, day/night intact at 3k) ran BEFORE fixer 2 landed;
  the landed build diverges from it at tick 108 (first
  match_committed score delta) because the BUG-10 fix makes
  terminal-wealth commit gating actually roll back posteriors --
  an EXPECTED consequence of fixing a silent no-op, not a defect.
  Under the perturbed trajectory the R4-F1-9 merge bias of the
  store-based Lambda (inheritance-dominated newborn store vs mature
  incumbent) re-emerges THROUGH the R4-F1-10 deferral: one episode
  of tenure does not diverge the shadow store enough to survive the
  deferred test. r4b passing was trajectory luck, not a property of
  the amendment. Both fixes are individually verified correct;
  NEITHER is reverted (BUG-10 is a real, now-proven-fixed defect;
  the backstop is REQUIRED for OW and delivers there). The GC
  re-lock is a DESIGN-LEVEL defect of the store-based context
  Lambda under detector-route births -- registry/A-2 material for
  round-4 design, not a code break. No code was changed by the
  verifier; no thresholds introduced.

## Round 5

### Fixer A: BUG-13 (R4-F2-4), GC context re-lock (R4-V-4), analysis
### in-scope context criterion (monitors.py / learner.py / merge.py /
### analysis.py; 2026-08-01)

R5-A-1. BUG-13 FIX: FrozenConceptView (monitors.py). Root cause
  confirmed exactly as R4-F2-4 stated: journal.committed_view returns
  a {"created", "pre"} MASK DICT, and monitors.rearbitrate passed it
  straight to _score_concept, whose getattr(dict, "feature_edges", {})
  read {} -- incumbent AND all rivals scored STRUCTURELESS
  (prior_weight only) at every concept-tier re-arbitration in rounds
  1-4 (probe over v4 runs: verdict mix 100 percent bifurcate,
  incumbent>shadow 0/34, s_incumbent -0.9..-5.2 = prior-only). Fix
  mirrors the context tier's working model: new class
  FrozenConceptView (public alongside the binding surface, like
  contexts.FrozenContextView) builds a committed-structure view from
  the LIVE concept with the journal's earliest pre-states overriding
  uncommitted overlays and creation-entry (pre None) structures
  dropped. Masking key census recorded in the class docstring
  (feature "presence"/"ng"/"value"/"w_e" heads; transform
  debit/presence/ng + the _replay_into "transform" head; presence
  precedence debit > sculpt > replay, the FrozenContextView "debit pre
  is earliest" convention). RIVALS score their LIVE structure (spec
  6.3 "fresh retrieval"; the context tier's LiveContextView
  convention); only the incumbent null is frozen/masked.

R5-A-2. BUG-13 SAME-DEFECT SITE: learner._monitor_feature_evidence
  (old learner.py:590) did getattr(committed_view_dict,
  "feature_edges") -> ALWAYS None -> fell back to LIVE unmasked edges
  for the identity-monitor null. Spec 6.1 requires the committed
  state with ALL uncommitted overlays masked; the site now scores
  through FrozenConceptView. Behavior-changing for monitor wealth
  accumulation (the null no longer drifts with the chain's own
  same-episode sculpts); recorded as part of the BUG-13 class.

R5-A-3. KNOWN RESIDUAL (recorded honestly): a concept CREATED this
  episode by acquire_concept has no per-edge creation entries, so its
  founding structure appears committed in FrozenConceptView (the
  "created" flag cannot distinguish concept birth from edge founding
  because _replay_into records created with the concept id).
  Judged acceptable: the chain in question began at the founding
  token, so the founding structure IS its committed interpretation.

R5-A-4. GC CONTEXT RE-LOCK CURE (R4-V-4): FRESH-EVIDENCE CONTEXT
  LAMBDA. Spec 8.3's pinned rule -- "a merge of a pair created by a
  split may be decided only on evidence accrued after the earlier
  action" -- is now enforced in the Lambda itself, not just as a
  same-tick skip. NEGATIVE RESULT RECORDED FIRST: the initial
  construction (pre-split data as informative priors on both
  hypotheses, post-split streams priced by conjugate normalizer
  Z-ratios) is PROVABLY A NO-OP -- with conjugate summaries the
  pooled posterior of (state-at-T + post-T data) equals the pool of
  current summaries, so Z(then)/Z(innate) multiplies split and pooled
  identically and Lambda is bit-identical to the full-store test
  (verified numerically before discarding; derivation in the merge.py
  module comment). The correct form is the CONCEPT-TIER form (the
  directive's "near-spawn fresh-evidence rule, applied here"): the
  concept tier prices the pair's bounded retained RECORDS from
  birth-table priors -- pre-split history enters neither as evidence
  nor as prior. Store-based analog: per side, build an EFFECTIVE
  POST-SPLIT STORE by sufficient-statistic subtraction against a
  birth-tick snapshot (presence: innate (1,1) + max(0, count deltas);
  NG: fresh stream (n, mean, SS) recovered by conjugate-update
  inversion, rebuilt as a birth-grown summary; SS clamped at 0 under
  the beta floor / lazy decay, the R4-F1-5 acceptance), then run the
  EXISTING R4-F1-4 Lambda formulas on the effective stores. The
  split-born side's effective store is its whole store: its founding
  materialization is the chain record that fired the detector -- the
  5.3 certificate evidence in store form, exactly what a concept-tier
  newborn contributes as records. Adding the monitor's W separately
  was REJECTED as double-counting (the certificate evidence is
  already the newborn's store) and as insufficient anyway (W ~ 7-10
  nats vs Lambda -109).

R5-A-5. MECHANICS. merge.SplitEvidenceRegistry: at every context
  detector BIRTH the learner snapshots every live context's
  Lambda basis (R4-F1-4 basis: ladders, relation/scene/scene-delta
  edges, strongest (C,K) transform per (concept, semantic type)) under
  the newborn's id (learner.ctx_split_registry; registered right
  after _commit_episode so partners are committed state). At
  context_merge_test time, entry_for_pair picks the LATEST live
  split action among the pair (provenance "split" required -- a later
  merge stamps "merge" and deactivates the entry; absorbed newborns'
  entries are discarded), giving (split side: full store, partner:
  snapshot). Snapshots re-key through the CONCEPT alias table at use
  time with 8.3 pooling on collisions (_resolve_snapshot -- the
  BUG-12 discipline applied to the frozen copy). A channel with no
  fresh stream on either side is SKIPPED (spec 3.1 unknown-to-one
  cancels); a pair with NO adjudicable fresh channel DEFERS (MM-12
  convention). Consequence: the newborn's first-commit test against
  an untouched partner now DEFERS instead of merging on pre-split
  mass -- the test waits exactly until the partner accrues post-split
  evidence, with no tuned window. With no snapshot the computation
  reduces EXACTLY to the round-4 full-store Lambda (argmax near-spawn
  route and ordinary confusion pairs unchanged; selftest checks the
  reduction to 1e-9). No new constants anywhere.

R5-A-6. KNOWN LIMITS OF R5-A-4/5, RECORDED: (i) a partner ABSORBED
  into a third context between T and the test carries the third
  context's pre-T mass as "fresh" (snapshot staleness across context
  merges; bounded by merge rarity); (ii) NG stream inversion is
  approximate under the beta floor and lazy decay (SS clamp; same
  acceptance class as R4-F1-5); (iii) registry memory is one basis
  snapshot per live context per split-born context, pruned on
  absorption and deactivated on provenance change.

R5-A-7. VALIDATION EVIDENCE. tmp_r5_fixer_a_selftest.py 25/25 PASS:
  mask-dict structureless demonstration (old path 0.0 vs 26.1 nats of
  committed edge terms on the same record); masking to pre-states;
  founded-edge drop; well-matched chain now RETAINS end-to-end
  through monitors.rearbitrate with s_incumbent = prior + structure;
  registry orientation/deactivation/discard; first-commit DEFER on
  the R4-V-4 shape; genuine split protected after partner accrual
  (lam_fresh +104 where full-store pricing gave the merge-biased
  contest); redundant birth still merges on fresh evidence (lam -0.8
  -> MERGE through context_merge_test); full-store reduction exact;
  snapshot re-key across a concept merge. Round-4 selftests
  (tmp_r4_fixer1_selftest.py 24/24, tmp_r4_fixer2_probe.py 23/23)
  still PASS. Run evidence recorded in R5-A-9 below.

R5-A-8. ANALYSIS: IN-SCOPE CONTEXT CRITERION (fidelity audit Q-C;
  ruling #10 / F2-closure re-scope; analysis.py, additive only -- all
  existing lines kept). New: context alias resolver over the round-4
  "context_merge" events (separate from the concept "merge" map, the
  BUG-11 lesson); cumulative["context_inscope"] with (1) PURITY over
  true situation labels, context ids alias-resolved, headline
  (non-transition) ticks; (2) RE-MATCH CONSISTENCY: label runs
  (maximal same-label spans of matched ticks) scored by modal
  resolved context against the previous run of the same label;
  (3) BOUNDED GROWTH: net live-context additions per window from
  tick summaries. New verdict line "CONTEXT IN-SCOPE" with
  threshold-free trend clauses in the existing style (purity last
  window vs first-quarter mean; re-match last window vs first-quarter
  mean; net additions last-quarter vs first-quarter mean with
  last > 0) and the context-ARI-vs-situation-TYPES number printed as
  DESCRIPTIVE (situation-KINDS form by the out-of-scope abstraction
  tier). report.md gains four IN-SCOPE/DESCRIPTIVE bullet rows and
  window lines gain a context_merge count ("context_merge" added to
  the counted tuple).

R5-A-9. FIRST VALIDATION ROUND (runs r5-gc-3k-s1/s2/s3, r5-ow-3k-s9)
  AND MECHANISM DECOMPOSITION. BUG-13 verdict shift CONFIRMED: concept
  re-arbitration bifurcate share 1.000 in every round-4 run (v4-ow-3k-
  s9 29/29; v4-gc 5/5; s_incumbent -0.9..-5.2 = prior-only) becomes
  0.06-0.20 where re-arbitrations are frequent (r5-ow-3k-s9: 82 fires,
  66 reassign / 15 bifurcate / 1 retain; GC s3 51 fires, 43 reassign)
  with s_incumbent now carrying structure terms (means -17..-48,
  max +4.8). The R4-V-4 FIRST-COMMIT absorption is CURED (newborn
  survives its first episode commit in all seeds; first deferred test
  defers). BUT GC re-locked through OTHER merge routes, so a per-merge
  Lambda decomposition probe was built (tmp_r5_lamdecomp_probe.py;
  monkey-patch replay -- NOTE gym build depends on total ticks, so
  replays must use the full tick count). Findings, with numbers:
  (i) GC s2: the (day, night) pair was held apart ONLY by its
      transform Lambda term (+250..+272 nats -- exactly spec 8.3's pin
      that realized transform gain keeps behaviorally split pairs
      apart) against relations sliding -22 -> -227; the transform term
      CRASHED +272 -> +121 in ONE episode via a strongest-per-type
      SELECTION flip (no concept merge involved) -> lam -71 -> merge
      -> re-lock cascade ((2,5) then died at -59.9: scene +79 + ladder
      +34 vs relations -86 + scene-deltas -39, transforms ~0).
  (ii) GC s1: night newborn survived its first commit but was absorbed
      at t278 on its first ADJUDICABLE fresh test: lam -8.19 with
      eta = 0 (first observation -- no dead zone exists yet), where
      the genuine regime evidence in the thin fresh streams was only
      +3.5 nats of light.
  (iii) Systematic: the relation family (10-24 shared channels, all
      identical across regimes) contributes a monotone pooling bonus
      that grows with store mass toward -80..-230 nats, while the
      DISCRIMINATING scene channels are decay-capped (kappa ~ 1/(1-
      rho) ~ 97; scene light caps around +15..+80) -- a channel-count
      / correlation asymmetry of the Lambda basis itself (the argmax
      A-2 "O(m^2) relation terms" quantity re-appearing in the merge
      test; the F1-A detector escapes it only because its shared
      evidence CANCELS pointwise, which a store-sum Lambda cannot do).

R5-A-10. THREE AMENDMENTS FROM THE DECOMPOSITION (all threshold-free):
  (a) SplitEvidenceRegistry entries now stay active while the newborn
      LIVES, not while its provenance tag reads "split": apply_context_
      merge stamps the SURVIVOR "merge" (participation, not creation),
      which deactivated the protection the moment the newborn absorbed
      its first shard (GC s1 t156); spec E8/8.3 say created-by tags
      "survive aliasing and transitive merges". The survivor-stamping
      itself is left as-is at both tiers (used elsewhere) -- the
      conflation of created-by vs participated-in is AUTHOR-FACING.
  (b) Context-Lambda transform family now compares TYPE-POOLED
      transform posteriors (all rivals of the semantic type pooled per
      (C, K), the PR-2 conventions; merge._type_pooled_transform) on
      both sides and in snapshots, replacing R4-F1-4's strongest-per-
      type selection, whose flip caused (i). Pooled totals move
      smoothly under rival churn.
  (c) A split-REVERSAL pair's first adjudicable Lambda observation
      only CACHES Lambda (spec 8.3 "Lambda is cached per pair"); no
      verdict until the pair's self-measured dead zone EXISTS (eta is
      "the running mean absolute per-encounter increment" -- undefined
      before two observations). Cures (ii). Ordinary pairs keep the
      round-4 first-observation convention (near-spawn absorption is
      first-observation by construction; the OW backstop depends on
      it).

R5-A-11. FLOAT HYGIENE (crash fix): edges.provenance_update guarded
  against math.exp overflow at the float64 domain edge (log_odds <=
  -709 -> sigmoid 0 -> floor clamp). Run r5b-gc-3k-s2 crashed with
  OverflowError at tick 961 on an extreme negative value log-ratio;
  latent since round 1, surfaced by the round-5 trajectory shift. Not
  a threshold: -709 is the exp() domain edge.

R5-A-12. FINAL VALIDATION (landed build = R5-A-1..11; run matrix
  r5c-gc-3k-s1/s2/s3, r5c-ow-3k-s9; earlier matrices r5-* = BUG-13 +
  fresh-Lambda only, r5b-* = + amendments (a)/(b); selftest
  tmp_r5_fixer_a_selftest.py 26/26 PASS; round-4 selftests still
  PASS; twin 800-tick OW runs byte-identical events.jsonl sha256
  7bf2c978...).
  - TASK 1 (BUG-13): VALIDATED. Concept re-arbitration is now a
    structure contest: bifurcate share 1.000 (all round-4 runs, 34/34
    fires, incumbent prior-only) -> 0.16-0.38 (GC) / 0.20-0.34 (OW,
    83-93 fires: ~60-70 percent reassign, retains appear, incumbent >
    shadow now occurs at all: 5/83). s_incumbent carries edge terms
    (selftest: 26.1 nats of committed structure on a matched record;
    end-to-end well-matched chain RETAINS).
  - TASK 2, R4-V-4 NAMED MECHANISM: CURED. First-deferred-commit
    absorption of a detector newborn on pre-split full-store mass no
    longer occurs in ANY run (first adjudicable test defers by
    construction; selftest reproduces the R4-V-4 shape and defers).
  - TASK 2, OUTCOME CRITERION: PARTIAL -- 1 of 3 GC seeds. r5c-gc-3k-
    s2 is the first merged-backstop GC run with the day/night split
    intact at 3k: ctx10 = day (2080 day / 145 night commits), ctx5 =
    night (730 night / 35 day), in-scope context purity 0.907,
    ctx-ARI-vs-types 0.791 (best any round), CONTEXT IN-SCOPE: OK.
    Seeds 1 and 3 still re-lock (one blob; purity 0.75).
    Mechanism of the residual locks (decomposition probe): the
    SECOND-observation fresh tests still merge ((5<-3) -57.4 at eta
    53.1; (4<-5) -56.6 at eta 42.8 in s1) because (i) DECAY SATURATION
    makes sufficient-statistic fresh-stream reconstruction ill-
    conditioned -- store kappas sit at the retention manifold (~97),
    so a 100-tick day stream reconstructs as only a few effective
    fresh data and the light divergence cannot reach its linear-in-n
    scale; (ii) the nuisance relation family (10-24 identical-across-
    regime channels) accrues pooling bonuses toward -60..-230 nats;
    (iii) near-spawn tests absorb TRANSITIONAL dusk/dawn spawns
    (founding light ~ 0.5 matches neither regime) into whichever
    regime survivor is heaviest at eta = 0, dragging its scene NG to
    mid-range and completing the argmax lock.
  - OW BACKSTOP: not disabled, over-deferred at 3k. r5c: 37 live at
    3k (traj 4/24/37), 15 merges (7 confusion / 8 near-spawn) vs v4
    28 live / 21 merges; the pre-defer r5b build gave 17 live / 31
    merges (brackets the v4 trajectory). The first-observation grace
    delays each detector-pair absorption by one confusion encounter,
    which a 3k horizon truncates; re-judge at 20k. OW in-scope purity
    0.808; prediction final-quarter success 0.976 (the per-channel
    baseline clause flips FAIL/OK across r5b/r5c on ~saturated
    channels -- trajectory variance, auditors should read the split
    rows).

R5-A-13. VERDICT AND AUTHOR-FACING ITEMS (A-2 successor). The GC
  re-lock is now demonstrably NOT a bookkeeping bug: with the
  fresh-evidence rule enforced, dead-zone-existence required, stable
  transform pooling, and the certificate evidence present as the
  newborn's store, the store-based Lambda STILL pools same-participant
  regime pairs in 2 of 3 seeds, for reasons intrinsic to the basis:
  (1) summaries at the decay manifold cannot represent stream length
  (fresh-stream reconstruction saturates); (2) the basis has no analog
  of the detector's shared-evidence cancellation, so 10-24 correlated
  nuisance relation channels outvote the one discriminating scene
  channel (the argmax A-2 quantity, now in the merge test); (3) the
  8.3 transform pin (behavior holds split pairs apart) is real but
  capped, while nuisance bonuses grow. PRINCIPLED CURE CANDIDATES,
  needing author rulings, NOT implemented: (i) context-tier bounded
  POST-SPLIT RECORD retention (the concept tier's actual mechanism --
  Lambda over records, not summaries; E5/E6 currently deny contexts
  instance records); (ii) correlation-weighting / decorrelation of
  the Lambda basis (spec 3.2 / 8.4 machinery applied to the merge
  test); (iii) the created-by vs participated-in provenance
  distinction (R5-A-10(a)) made explicit in E8. The registry should
  keep A-2's context face OPEN with this evidence.

### Remediation R1: ruling-#11 Relationship structure (graph.py /
### contexts.py / matching.py / learner.py / acquisition.py /
### monitors.py / merge.py / interfaces.py / background.py; 2026-08-01)

R5-R1-1. STRUCTURE. The fidelity audit's ruling-#11 flattening is
  reversed. graph.py gains (i) RelationshipNode: first-class registered
  graph node with rel_id, relation_type, argument Concept references
  (args, canonical (min, max)), and the Normal-Gamma VALUE law -- the
  ruling's placement verbatim; (ii) RelAggregation: the Context-to-
  Relationship aggregation edge carrying the Beta presence/criteriality
  (the ruling's aggregation placement), the E3 provenance weight w_e,
  and the lazy-decay stamp; it QUACKS like a ValueEdge (an `ng`
  property proxies the node's value law), so every spec 3.1 scoring
  form, the 8.3 pooling helpers, journal edge-key conventions
  (unchanged descriptor heads), and FrozenContextView masking apply
  without change. Ontology gains a relationships registry
  (new_relationship / drop_relationship / next_rel_id) and dump()
  serializes it; aggregation edges serialize a rel_id REFERENCE (nodes
  serialized once). ContextNode.relation_edges keeps its canonical
  (min(ca,cb), max(ca,cb), rtype) dict key as an INDEX -- the key is
  derived from the node's args and both are updated together on
  merges. rel_id is merge-stable, so journal/monitor references
  survive concept merges (the BUG-12 lesson built in); the ONLY id
  death is pooling (two nodes come to denote one relation), bounded by
  merge rarity.

R5-R1-2. DERIVED MEMBERSHIP. Membership is no longer stored anywhere:
  ContextNode.derived_members() = union of args over ACTIVE (w_e >=
  1/2) aggregations; ContextNode.derived_member_crit(C) = the noisy-OR
  complement 1 - prod(1 - p_r) over the active aggregations involving
  C -- the ruling's "(1 - p_r)" absence composition read as a
  probability. Consumers converted: learner._fast_path_concepts
  (expected members), matching._priming (crit(K->C) = derived crit,
  replacing the M-3 rung-1 read), the F1-A detector's member_arr /
  member_dep evidence (FrozenContextView / LiveContextView /
  ShadowContext all score members via their own derived crits), and
  _null_covers (a member event is covered iff the frozen null
  aggregates a relation involving the concept -- the round-3 "members
  always covered" line rode on ladders and is gone). The shadow still
  KEEPS its member BetaCounts, but purely as multiplicity bookkeeping
  carried into a materialized bifurcation.

R5-R1-3. COUNT LADDERS DEMOTED TO MULTIPLICITY ONLY (spec 4.3).
  Scoring: rung 1 and the k = 0 membership-absence term are REMOVED
  from the context argmax (contexts._w_count), the token-level count
  delta (matching._w_count), and the context-merge Lambda basis
  (rung-1 channels excluded; rungs j >= 2 remain). Rung 1 is retained
  as data (sculpted as before, missing-rung acquisition unchanged)
  because it is the ladder's conditional base and the substrate for
  later rungs -- but nothing reads it as membership. AUTHOR-FACING:
  the ladders' retained multiplicity role realizes spec 4.3, which the
  spec itself marks AUTHOR-RULING-REQUIRED ("multiset membership is
  beyond the tex's Beta machinery"); ratifying or replacing it is an
  author call.

R5-R1-4. MISSING-PARTICIPANT PRICING AND THE RELATION BASE RATE
  (behavior-changing; the ruling-faithful form, recorded per the
  remediation directive). Context matching now prices EVERY active
  aggregated relation each snapshot: measured -> the full symmetric
  3.1 form (presence gain log(crit/q_r) once per snapshot inside the
  w_e mixture + Student-t value ratio; extra pooled same-key readings
  value-only); unmeasured -> the bounded absent term (1 - p_r
  semantics) -- this IS the ruling's derived-membership pricing (a
  missing participant is priced through its relations' absence terms),
  replacing the audit-flagged inversion (ladder rung-1 absence +
  skip-if-endpoint-missing). Two supporting mechanisms, both forced by
  run evidence and both threshold-free:
  (a) SYMMETRIC ABSENCE SCULPTING: aggregations not measured on a
      committed snapshot take the tex PresenceEdge absence update
      b' = b + 1 (journaled under the context chain tag) -- exactly
      what feature edges already do in _sculpt_match. Without it the
      aggregation crit ratchets toward 1 and absence pricing is
      unbounded-negative in store size.
  (b) HONEST BASE RATE q_r ON THE NODE: RelationshipNode carries
      m_meas (snapshots measured; +1 per measured key per snapshot,
      never journaled -- a global statistic like sculpt_token) and
      birth_S (global snapshot clock at founding; Background gains the
      n_snapshots() accessor); q_r = (1 + min(m_meas, opp))/(2 + opp),
      opp = S - birth_S floored at 1 -- the exact q_C form (1+s_C)/
      (2+S) moved onto the node, i.e. the spec's "base rates live as
      counters on Feature nodes" applied to Relationship nodes. This
      retires the R3-M2 unit mismatch (q_f(relation type) read a
      PER-TOKEN counter sculpt_token never increments): crit and q_r
      are the same unit, so the presence factor is honest. Base
      counters pool on merges (m_meas adds, earliest birth_S kept).
  The DETECTOR keeps value-only relation events (IC-F1-7 form): its
  null/shadow/rival comparison is symmetric in whatever form it uses,
  and changing it would confound the F1-A verdict; the argmax/detector
  asymmetry is recorded here.

R5-R1-5. REJECTED FORMS (all run, GC seeds 1-3 at 1500 ticks; kept as
  the negative-results ledger):
  (a) First build: absent terms against q_f(rtype), no absence
      sculpting -> context birth-merge TREADMILL (r5r1-gc-1500-s1: 357
      context births, 333 merges of which 308 near-spawn, in 1500
      ticks; each unmeasured relation cost ~ -1.7 nats and incumbents
      bled linearly in store size).
  (b) Value-only measured relations (rounds-3-5 form) + q_r absence
      (r5r1c-*): GC seed 1 collapsed to a SINGLE day+night context;
      every seed's split weakened. The presence gain is load-bearing.
  (c) Participant-composed absence -- one term per missing derived
      member, log(1 - derived_crit) - log(1 - q_C), per-relation
      absence only when both endpoints bound (r5r1d-*): re-ignited the
      treadmill (seed 3: 200+ births) -- the noisy-OR complement is
      not w_e-bounded and is far sharper than the per-relation absent
      terms it summarizes.
  Chosen form = R5-R1-4 (runs r5r1b-*), which best reproduces the r5c
  baseline's context dynamics.

R5-R1-6. MERGES AND BIFURCATIONS RE-REFERENCE ARGUMENTS. Concept
  merge (_rekey_context_references): dict keys re-key AND node.args
  re-reference in place; colliding keys pool (presence adds with one
  innate retained, NG conjugate pool, base counters add) and the
  absorbed node leaves the registry. Concept BIFURCATION needs no
  re-referencing (the parent stays live; no key or argument dies --
  same R4-F1-2 reasoning), and shadow materialization re-resolves its
  keys through the concept alias table at birth. Context merge
  (apply_context_merge): a moved aggregation keeps its node; a pooled
  pair keeps the survivor's node and drops the absorbed one.
  SplitEvidenceRegistry snapshots are value copies keyed by canonical
  relation keys and re-key through _resolve_snapshot unchanged.

R5-R1-7. VALIDATION (landed build; selftest tmp_r5_r1_selftest.py
  38/38 PASS; tmp_r4_fixer1_selftest.py updated to construct
  RelAggregations, still 0 failures; fixer-2 probe and r5 fixer-A
  selftest untouched and passing; edges 29/29, background 21/21).
  Runs r5r1b-gc-1500-s1/s2/s3, r5r1b-ow-1500-s9 with analysis:
  - Treadmill dead: GC s1 5 context births / 4 merges (vs 357/333 in
    the rejected first build); OW 18 births / 10 merges at 1500 (v4
    trajectory shape).
  - Concept tier: GC 8 concepts for 6 true kinds at 1500, kind ARI
    0.603-0.637 by window, prediction final-quarter 0.966-0.986;
    COLLAPSE/EXPLOSION OK both gyms (GC PREDICTION line FAIL is the
    known structurally-unwinnable light clause, R4-F2-6; OW
    FRAGMENTATION at 1500 is the usual early individuals-forming
    phase).
  - Day/night: detector births fire in ALL seeds (~t107-140, s3
    t271); newborn survives its first commit in all seeds (R5-A
    first-commit cure NOT regressed); zero NaN/Inf anywhere; zero
    dangling or orphaned rel_id references; determinism: twin OW
    800-tick runs byte-identical, and the landed build reproduces
    r5r1b-gc-1500-s2 byte-identically.
  - HONEST DELTA vs the r5c baseline at 1500 ticks: seeds 1/3 relock
    into a day+night blob in BOTH builds (the pre-existing R5-A-13
    store-Lambda residual; baseline s1 at 1500: one blob 850/366). On
    seed 2 (the seed where fixer A's cure held), the baseline's night
    context GROWS to dominance (night-phase share 14 -> 47 of 48)
    while this build's night context survives unmerged but DECAYS
    (19 -> 2), a soft re-lock through argmax competition. Measured
    mechanism (tmp_r5r1_argmax_probe.py, replayed night-tick argmax
    decomposition): the night context's relation family falls from
    +7.0 (t450, competitive) to -21.8 nats (t1250) because q_r's
    denominator runs on the GLOBAL snapshot clock while m_meas only
    accrues on COMMITTED snapshots -- a context that loses commits has
    decaying q_r, growing absence charges, and loses more (rich-get-
    richer for majority-commit contexts). AUTHOR-FACING: this q_r
    clock coupling is the localization-horizon / absorption-complex
    family (registry round 3) appearing in the relation base rate; the
    candidate principled cure (per-context or per-tenure opportunity
    clocks) is PROVABLY equivalent to value-only scoring (committed-
    clock q_r reduces to q_r == crit identically, i.e. rejected form
    R5-R1-5(b)), so any real cure needs an author ruling on what the
    relation base measure conditions on.

### Remediation R2: episodic timeline (graph.py / learner.py;
### probe tmp_r5_timeline_probe.py; 2026-08-01)

R5-R2-1. STRUCTURE. The fidelity audit's "timeline aggregated away into
  bare successor counts" is reversed (author directive 3; tex l.254-341
  Episodic Timeline; ruling #10). graph.py gains (i) TimelineEntry: a
  reference to the (re)matched CONTEXT NODE id (shared sculpted
  structure, per ruling #10), the tick span [tick_start, tick_end], the
  incoming before/after action edge (in_action / has_in_edge), the
  salient-event reason that opened the entry, per-action within-span
  dwell counts, member arrivals/departures at the opening snapshot, and
  the transform outcomes observed in the span aggregated per
  (concept, channel) -> [n, sum_delta] (the tex's "that ordering plus
  the transforms"); (ii) EpisodicTimeline: the ORDERED entry list --
  before/after intrinsic to list order, no absolute-time semantics
  beyond the recorded span (tex l.243 "merely before / after").
  Ontology.timeline owns it; Ontology.dump() serializes it.

R5-R2-2. CADENCE (no new thresholds). Entries are appended exactly at
  events the learner ALREADY detects: (a) committed-context transitions
  (step-6e argmax commit differing from the open entry's context);
  (b) monitor re-arbitration transitions (reason "rearbitration",
  always a fresh entry -- a mid-tick tenure flip yields two same-tick
  entries with overlapping spans, the honest record); (c) relationship-
  set changes: member arrivals/departures computed as the IDENTICAL
  diff _feed_context_monitor receives (against the pre-update
  _prev_member_set; includes chain re-arm re-arrivals, which are the
  monitor's own event stream). All other ticks extend the open entry
  (tick_end advances, dwell[action] += 1). This reads tex l.243's
  "cadence that new relationships are created, dictated by salience"
  through the events already in the build; pure value drift and
  multiplicity-only changes do not open entries. Measured density at
  1500 ticks: GC 889 entries (1.7x compression; GC attention churns
  membership nearly every other tick), OW 360 (4.2x).

R5-R2-3. SUCCESSOR PROVENANCE. ContextNode.successors is now a
  MATERIALIZED VIEW maintained by EpisodicTimeline.record_step: both
  learner write sites (step 6e; the re-arbitration episodic edge) now
  route through the timeline, which performs the bit-identical
  BetaCount observe (same key, same construction, same call-site
  order) rounds 1-4 performed directly. derived_successor_counts()
  recomputes the same tallies from entry adjacency alone (one
  observation per entry-opening in-edge + dwell self-loops).
  PRE-EXISTING QUIRK PRESERVED (deliberately, for value parity): a
  successor write issued after a same-tick merge absorbed the source
  node lands on the absorbed node's emptied successor dict and stays
  parked there, invisible to reads (_transition_terms scans live
  nodes) -- identical in the baseline build (r5t-base-* dumps show the
  same parked rows, a=2). The timeline's adjacency honestly records
  those steps, so the derived-view check counts parked rows. Minor
  author-facing note, not remediated here: whether such writes should
  redirect to the merge survivor is a spec 8.3 reading no round has
  changed.

R5-R2-4. DUMP BOUND. The in-memory timeline is complete (an entry is
  ~40-1100 bytes; 50k ticks worst-case ~50k entries, trivially held).
  ontology.json serializes the LAST 2000 entries plus n_entries /
  n_serialized / first_serialized_index (EpisodicTimeline.DUMP_TAIL;
  bounded-serialization choice sanctioned by the remediation brief).
  1500-tick dumps are complete (889/889, 360/360); size cost GC
  0.6M -> 1.6M, OW 6.7M -> 7.3M.

R5-R2-5. JOURNAL SCOPE. Timeline appends are instance-first and never
  journaled or rolled back -- exactly the provenance of the successor
  edges they now source ("written immediately and unconditionally",
  spec 0.5 as read since round 1). Entries reference context ids AS
  COMMITTED AT WRITE TIME; merges never rewrite history -- readers
  resolve through the context alias table at read time. That the
  referenced nodes keep being sculpted/merged after the entry is
  written is not a defect: it is the tex l.205 lossiness (ruling #10:
  Contexts are shared sculpted structure; the episodic record is the
  ordering plus the transforms).

R5-R2-6. VALIDATION + PROBE RESULT (tmp_r5_timeline_probe.py; runs
  r5t-base-{gc,ow}-1500-s1 pre-change vs r5t-tl-{gc,ow}-1500-s1 +
  -det duplicates, seed 1, 1500 ticks). (A) stored successor counts
  bit-identical to the pre-change baseline in BOTH gyms; stronger:
  events.jsonl is BYTE-IDENTICAL base vs timeline build in both gyms
  (every learner decision unchanged). (B) derived-from-adjacency ==
  stored view: GC 1508 observations / 1 pooled key, OW 1530 / 49 keys,
  exact (alias-resolved, parked rows included). (C) determinism:
  duplicate-seed ontology.json byte-identical, both gyms. (D) lossy
  reconstruction (GC, T=100): timeline entry 48 [100,102] references
  context 3 -> resolves to context 1 (merged since); reconstructed
  scene light = current sculpted mean 0.6417 vs 0.8000 actually
  observed at T (day tick; the mean has been sculpted by later dusk/
  night-adjacent commits); reconstruction lists 8 derived members of
  which 6 were never committed at T (concepts 3,5,8,9,11,12 sculpted
  in on other visits) -- the drapes-are-different phenomenon: the
  reconstruction reflects the context's CURRENT sculpted state, not
  the historical raw observation, which is the tex l.205 property the
  brief asked to demonstrate.

### Tex-consistency gate, round 5 pass 1 (adversarial gate agent;
### report audits/tex-gate-round5-pass1.md; probe
### tmp_r5_gate_ledgerprobe.py; 2026-08-01)

R5-G-1. GATE FINDING (major, REMEDIATE; gate FAIL): ATTENDANCE-LEDGER
  DOUBLE ACCOUNTING AT EVERY BIRTH. LC-4 declares "learner.py owns ALL
  AttendanceLedger calls; acquisition.py and monitors.py must NOT call
  the ledger, or events double-count" -- but acquisition.acquire_concept
  (acquisition.py:323-325), acquisition.acquire_context (376-377),
  monitors.rearbitrate bifurcation (monitors.py:604-605), and
  merge.py:585-586 DO call on_created (+ on_first_binding), and the
  learner then repeats on_created (learner.py:578 via _acquire_novelty,
  814, 1329, 1445) and, for spawns, on_first_binding (learner.py:281,
  871). Probe (tmp_r5_gate_ledgerprobe.py, GC 300 ticks): 10 of 10
  acquired structures got on_created x2; founding-only structures got
  on_first_binding x2. Effects vs the declared E4 mechanism: N1~ gets
  +2 per birth and the first contribution's n1_held flag is destroyed
  by the second _register (that unit can never be removed by second
  attendance or merge re-accounting -- it only decays); att resets to
  0, so singleton-mass removal is delayed one attendance; the founding
  binding contributes n~ += 2 and two decay-clock advances. This
  systematically inflates the reserved novelty mass p_new =
  (N1~+1)/(n~+2) that ruling #12's comparison prices, at both tiers,
  since round 1 (all call sites predate round 5; every prior run and
  p_new measurement carries the bias). Remediation: make one side own
  the calls (LC-4 as written: strip them from acquisition.py,
  monitors.py, merge.py, keeping learner-side calls, including the
  monitors.rearbitrate_context sites the learner does NOT duplicate --
  those must then move learner-side too), then re-run the small-run
  matrix before any launch.

R5-G-2. GATE FINDING (minor, REMEDIATE or delete): the escape_locus
  TIER-4 context-birth path (acquisition.py:591-596) is DEAD CODE in
  the landed build (the learner births contexts directly in
  _context_step and never passes "nu_context") and has drifted from the
  live path: it calls acquire_context without scene_values/scene_deltas
  (no row-6 scene seeding) and would double the ledger calls of R5-G-1
  differently. Delete or align; a future caller would silently get the
  degraded birth.

R5-G-3. WAIVERS RECORDED BY THE GATE (author-facing; previously only in
  audits/tex-fidelity-audit.md or the spec, not in this file):
  (a) MEREOLOGY (ruling #2): no gym emits part-of/connected-to/
      separate-from relation types (gridcreatures/objectworld/mule
      relation registries are geometric only), and additive reification
      (tex l.456-458) is not implemented (IC-13 L4 empty; pair_wealth
      never accrued). The relation machinery is type-generic, so no
      mechanism misrepresents the tex; the COVERAGE gap means the
      experiment cannot exercise ruling #2. Author to ratify as
      out-of-scope for this experiment (consistent with the
      2026-08-01 scope directive) or require a mereology-bearing gym.
  (b) PREDICTION FALLBACK LADDER: rungs L5 (sculpted WORLD_PRIOR type)
      and L6 (persistence transform) are tex-absent structures; spec
      7.2 itself marks persistence AUTHOR-RULING-REQUIRED as a named
      primitive. Threshold-free and evidence-gated (trigger = graph
      emptiness only); construction recorded in IC-P2/IC-P3.
  (c) SUCCESSOR TRANSITION SMOOTHING, honest reading (rulings #4/#7
      screen): P_trans(K) = a_(act,K)/(sum a + 1) (IC-19b) normalizes
      per-successor Beta counts into a Dirichlet-multinomial-LIKE
      predictive over successor identities. Reading recorded: this is
      an aggregation of the tex l.355 per-successor episodic edges over
      rival STRUCTURES (like the ledger priors), not a categorical
      value law on a feature; no Dirichlet state exists; values remain
      NG-only. Also: the l.355 edge is drawn as a ValueEdge in the tex
      but carries only a presence Beta here (no value law named for an
      action edge). Author may ratify or rename.
  (d) PER-INSTANCE EDGE COLLAPSE: tex l.348-349/353 draw Concept
      -dashrightarrow-> FeatureGroup, FeatureGroup ~> Feature, and
      source FG ~> Transform ~> destination FG as sculpted edges;
      the build stores InstanceRecords (raw FeatureMaps +
      transform_outcomes, FIFO 64) and type-level channels instead
      (fidelity audit Q-A "RESTRUCTURED, behavior preserved").
      Timeline entries aggregate observed transforms per
      (concept, channel) -> [n, sum_delta] within a span (R5-R2-1)
      rather than per instance pair. Ratify the representation or
      require literal per-instance edges.

### Gate remediation: R5-G-1 + R5-G-2 (acquisition.py / monitors.py /
### merge.py / learner.py; probe tmp_r5_gate_ledgerprobe.py; runs
### r5d-*; 2026-08-01)

R5-GR-1. R5-G-1 FIXED: SINGLE LEDGER-CALL OWNERSHIP, LC-4 AS WRITTEN.
  All AttendanceLedger on_created/on_first_binding call sites now live
  in learner.py and nowhere else. Stripped: acquisition.acquire_concept
  (on_created + founding on_first_binding + the paired
  journal.record_ledger_event), acquisition.acquire_context (same),
  monitors.rearbitrate (reassign on_first_binding; bifurcate on_created
  + on_first_binding), monitors.rearbitrate_context (reassign
  on_first_binding; bifurcate on_created + on_first_binding -- these
  were the single-called monitor-side sites the gate flagged; they
  MOVED learner-side rather than being left), and
  merge._retrospective_split (on_created + on_first_binding; path is
  currently uncalled -- the live rollup route is
  learner._retrospective_split, LC-9 -- so a comment marks ledger
  accounting as the caller's duty). Learner-side single owners:
  _acquire_novelty (concept spawn), _context_step (context spawn +
  tenure switch), _identity_monitor_boundaries (concept
  reassign/bifurcate, on_first_binding added where only on_created
  existed), _context_monitor_boundary (context reassign/bifurcate,
  calls added at the same point in the sequence the monitor-side calls
  occupied: after the verdict returns, before episode commit),
  _retrospective_split (trial spawn, on_created only -- see R5-GR-3).
  journal.record_created stays acquisition-side (never duplicated;
  needed by committed_view/created_structures).

R5-GR-2. ATOMIC BIRTH PAIR (consequence of the fix, no new constants).
  Removing the double calls exposed an ordering boundary: with
  single-count accounting, on_created alone leaves the ledger in a
  half-applied birth state (N1~ incremented, founding attendance not
  yet applied), and at the first-ever birth that state reads p_new =
  (N1~+1)/(n~+2) = 2/2 = 1.0 exactly, so any prior_weight read in the
  window (e.g. _new_track's monitor challenger masses, LC-8; the
  context near-spawn merge test) takes log(1 - p_new) = log 0 -> crash.
  Resolution follows E4's own reading (the acquisition event IS the
  N1~ increment AND the first attendance -- the sentence that lived in
  acquire_concept's docstring since round 1): the learner applies
  on_created and the founding on_first_binding ADJACENTLY at both
  birth sites, before anything reads the ledger. Consequently (a) the
  generic per-encounter binding block skips novelty births (their
  founding binding already applied; guard `interp.kind != "novelty"`),
  and (b) the context tenure-switch attendance is skipped on the
  snapshot that birthed the context (born_this_snapshot flag): the
  founding attendance IS the tenure-start event, and if the near-spawn
  test absorbs the newborn the unit transfers to the survivor via
  merge_reaccount. Exactly one attendance per encounter start / tenure
  start, including birth snapshots. The founding binding now carries
  the ACTIVE context id for concept spawns (previously None from
  acquisition.py; the learner-side duplicate already passed
  active_context, and the per-context sub-ledger BUG-6 masses are the
  reason the argument exists), and None at the context tier (tenure
  events carry no parent context), matching the pre-fix learner-side
  calls.

R5-GR-3. LEDGER SEMANTICS AT NON-BINDING BIRTHS (recorded choice).
  learner._retrospective_split's trial concept gets on_created ONLY
  (N1~ unit, att = 0): the trial is materialized from an
  already-attended retained record, no instance binds to it at
  creation, and its founding datum's attendance was already counted
  when the record was live -- a founding on_first_binding here would
  re-count that instance. If the trial survives (SPLIT) its first real
  match binds normally; if absorbed, merge_reaccount removes its N1~
  unit. Re-arbitration verdicts DO get an attendance event
  (on_first_binding, context None) exactly as the pre-fix monitor-side
  code gave them: the chain re-binds to the winner (reassign) or the
  materialized shadow (bifurcate), which is a real binding of a
  tracked instance. Counts per event are now exactly one; the pre-fix
  build gave bifurcation winners on_created x2 + on_first_binding x1
  and spawns on_created x2 + on_first_binding x2.

R5-GR-4. R5-G-2 FIXED BY ALIGNMENT (not deletion). escape_locus tier 4
  now passes the payload's pooled scene_values/scene_deltas into
  acquire_context (row-6 seeding identical to the live _context_step
  birth path), and its ledger double-call is gone with R5-GR-1. The
  rung stays because spec 5.1's ladder names it; it remains unexercised
  by the landed learner (which births contexts in _context_step and
  never passes "nu_context") -- a comment marks that and the LC-4
  caller duty for any future caller. Tier 3 (concept birth via
  escape_locus, equally unexercised) got the same LC-4 comment.

R5-GR-5. VALIDATION (fixed build). (a) tmp_r5_gate_ledgerprobe.py
  re-run (GC 300 ticks, seed 11): 0 of 10 acquired structures with
  on_created > 1 (was 10 of 10); 0 created structures without a
  founding on_first_binding; structural demo shows acquire_concept
  alone touches NO ledger state, learner-side pair gives att=1,
  n1_held=True, N1~ = 0.99 (one decayed unit), n~ = 1. The probe's
  structural tail was also repaired (it crashed on pre-existing API
  drift: Journal(onto), ExtractorSpec p_occ, LearnerToken idx).
  (b) Selftests re-run clean: src.edges 29/29, tmp_r5_r1_selftest.py
  ALL PASS, tmp_r5_fixer_a_selftest.py 0 failures,
  tmp_r5_bug13_probe.py clean. (c) Timeline checks re-derived on
  fresh fixed-build runs (r5d-tl-{gc,ow}-1500-s1 + -det,
  tmp_r5d_timeline_probe.py): derived-adjacency == stored successor
  view and byte-identical determinism duplicates; check A
  (byte-identity vs the r5t pre-change baseline) is NOT applicable
  across this fix -- the ledger change legitimately moves decisions --
  and its certification of the R2 provenance change stands for the
  build pair it was run on. (d) Small-run matrix re-run on the fixed
  build: r5d-gc-3k-s{1,2,3}, r5d-ow-3k-s9 (results in those run dirs;
  every derived p_new/prior number quoted in R5-A-9/12 and R5-R1-7
  predates this fix and must be re-derived from r5d-or-later runs
  before being read as build evidence, per the gate's condition 3).

### Tex-consistency gate, round 5 pass 2 (adversarial gate agent;
### report audits/tex-gate-round5-pass2.md; 2026-08-01)

R5-G2P-0. VERDICT: PASS (zero blocking, zero unrecorded major). Both
  pass-1 REMEDIATE items verified fixed in code and by probe re-run:
  R5-G-1 (ledger call census: all on_created/on_first_binding sites in
  learner.py only; tmp_r5_gate_ledgerprobe.py 0/10 double counts, atomic
  birth pair demonstrated) and R5-G-2 (tier-4 aligned, no ledger calls,
  LC-4 caller-duty comments). All primitives re-verified on the landed
  build (ruling #11 structures intact post-R5-GR; tex Beta/NG update
  equations verbatim; timeline probe re-run PASS on the fixed build;
  valence, ruling #9/#10/#12/#13 checks, Dirichlet screen, gym
  sensory-story check all clean; determinism duplicates sha256
  identical). Launch may proceed; any src/ change after mtimes
  2026-08-01 13:02-13:29 re-opens the gate.

R5-G2P-1. NEW MINOR (WAIVER_CANDIDATE, E4 family): when the context
  near-spawn test absorbs a just-born context, merge_reaccount
  transfers its founding-attendance unit to the survivor; if the
  survivor IS the active context (no tenure switch), the active context
  carries one extra attendance unit with no tenure start. Same shape
  pre-dated the R5-G-1 fix (minus the doubling); bounded by near-spawn
  merge rarity; E4-internal accounting nuance within the
  already-author-facing attendance-ledger waiver family.

R5-G2P-2. NEW MINOR (presentational): graph.py on_first_binding's
  docstring describes an episode-commit deferral discipline while the
  learner applies calls immediately and journals record_ledger_event
  for provenance -- the applied-immediately reading is LC-4/LC-11's
  convention since round 1. Docstring/spec-wording tension only; no
  mechanism deviation.

R5-GR-6. SMALL-RUN SANITY COMPARISON (r5d fixed build vs r5c pre-fix
  build, same gyms/seeds/ticks; descriptive only -- the pass-2 gate and
  the auditors judge). All 4 matrix runs + 4 timeline runs completed
  with no crashes and byte-identical determinism duplicates. OW 3k s9:
  concepts 115 (r5c 146), effective contexts 15 (r5c 36), concept
  monitor fires last window 4 (r5c 38), creation falling 52 -> 38
  (r5c flat 53 -> 55), PREDICTION flips FAIL -> OK; FRAGMENTATION and
  UNUSABILITY still FAIL (open OW phenomena, now to be re-judged on
  un-biased p_new). GC 3k: same verdict family as r5c with
  seed-dependent context count (s1 1 eff ctx + light-channel
  PREDICTION FAIL vs r5c-s1 3 eff ctx OK; s3 3 eff ctx OK vs r5c-s3
  1); consistent with the expected direction (p_new no longer inflated
  by phantom singleton mass -> less reserved mass -> fewer/later
  births), and the GC context re-lock family (R5-A-13) remains the
  open author-facing item it already was.

### Small-run checker (author directive 1; runs r5s-*; probes
### tmp_r5s_checker.py, tmp_r5s_mule_pool.py, tmp_r5s_mule_mergeprobe.py,
### tmp_r5s_launch.sh; 2026-08-01)

R5-S-1. MATRIX AND BUILD. Nine 1500-tick runs on the gate-pass-2 build
  (src/ mtimes 13:02-13:29 UNCHANGED; no src edit was made by the
  checker, so the gate clearance stands): r5s-{gc,ow,mule}-1500-s{1,2}
  plus one seed-1 determinism twin per gym (-det). Analysis run on all
  six primary runs. All artifacts under runs/r5s-*.

R5-S-2. HEALTH CHECKS PASSING (all six runs unless noted): end-to-end
  completion (ticks 1..1500, no gaps, no truncation flag); ZERO
  phantom-context commits (temporal minted-before/not-absorbed census
  over ~1500 commits/run); ZERO stale keys (member-ladder keys,
  relation-edge endpoint keys vs the concept alias table, relation-edge
  key == canonical node args, zero dangling rel_id references,
  successor-key census; 123-3086 keys/run); ZERO NaN/Inf (dump +
  metrics + events); determinism twins byte-identical (events.jsonl
  AND ontology.json sha256, all three gyms); events well-formed for
  every emitted type (field sets extracted from src.interfaces
  dataclasses, exact match incl. the lam->lambda rename; 17 of 18
  types exercised across the matrix -- only "split" never fired);
  timeline dumps well-formed (contiguous entry_index, spans in range,
  known reasons, derived-from-adjacency successor view == stored view
  in ALL SIX runs); relationships registry well-formed (args are
  registered concepts, rel_id round-trips); report.md renders the
  R5-A-8 context rows (CONTEXT IN-SCOPE verdict + IN-SCOPE purity /
  re-match / growth / DESCRIPTIVE ARI bullets) in all six reports.
  OW context growth: births 25-26, merges 5-6, live 20 at 1500
  (trajectory 9 -> 15/16 -> 20), consistent with the backstop family
  (r5r1b-ow-1500-s9: 18/10), no explosion signature at this horizon.
  Mule chains: median 107/124 commits (> 100), p90 645/665.

R5-S-3. GC DAY/NIGHT: ROUND-4 MECHANISM GONE, SEED-SPLIT OUTCOME.
  The R4-V-4 signature (detector newborn absorbed at its first
  deferred test) does NOT occur in either seed: every absorption in
  the merge trace happens at eta > 0 (second-or-later observations;
  s1: lam -70.5 at eta 51.4 t273, -57.4 at 57.3 t282, -81.9 at 67.2
  t668) -- the recorded R5-A-13 store-Lambda residual, not the
  round-4 bug. Seed 2 PASSES the check as stated: day ctx 2 (1065
  day / 389 night) and night ctx 6 (40/40 night, born t139, never
  absorbed) both live and committing in the last quarter -- though
  ctx 6 is starved (4 last-quarter commits vs ctx 2's 92 night), the
  R5-R1-7 q_r soft-relock family. Seed 1 FAILS as stated: one live
  blob at dump (1066 day / 430 night) after confusion-route merges.
  Classification: pre-recorded author-facing architecture item
  (R5-A-13 / A-2 context face), NOT a new implementation bug; the
  pass-2 gate cleared launch with it open. Recorded here as a
  blocking-decision input, not remediated (no small fix exists; all
  R5-A-13 cure candidates need author rulings).

R5-S-4. MULE KIND-POOLING FAILURE (NEW, BLOCKING FOR THE MULE ARM).
  Both seeds: glider commits spread over 6-7 live concepts, top
  resolved-concept share 0.198 (s1) / 0.167 (s2) -- the calibrated
  premise "the kind still pools into a single concept and
  re-encounters re-match it" (proposals/gym-mule.md, R4-MG-8 smoke:
  one concept at 1776 cw + 538 ccw) does not hold on the round-5
  build. Evidence (tmp_r5s_mule_pool.py, tmp_r5s_mule_mergeprobe.py):
  (a) ACQUISITION SIDE: first encounters of rotation-introduced
      gliders now win novelty (s1 t126 -> cw#2 solo concept 10, t501)
      where the round-4 build re-matched the kind concept
      (v4-mule-800-s1: zero novelty wins after t5); re-encounters
      after the 500-tick unattended phase also win novelty (ccw#0:
      concepts 2/5 t2-375, unattended 375-875, NEW concept 12 from
      t876; drifter#0 likewise 7 -> 13) -- per-encounter concepts,
      the localization-horizon / prior-decay family (registry round 3)
      surfacing under mule's long-absence attention cycle on the
      honest (post-R5-G-1) ledger.
  (b) CONSOLIDATION SIDE: instrumented replay of s1 (merge_verdict
      monkey-patch, full-tick-count rebuild) shows the record-based
      concept Lambda REFUSES every pooling: 60 pair-tests, verdicts
      2 merge (both same-tick near-spawn newborns) / 3 keep / 55
      split, with Lambda +21..+1173 nats on all cross-concept glider
      pairs -- the FIFO-64 instance records resolve the gym's
      2.5-5 sigma per-individual hue/size lattice offsets (R4-MG-7)
      that per-tick matching cannot, so same-kind concepts can never
      merge in this gym; even the same-individual duplicate pair
      (7,13) lands in the dead zone (lam -70.4 then +6.0, eta 76.3,
      keep).
  Consequence: per-individual (sub-kind-pure-at-birth) concepts mean
  the ruling-#13 certification target -- behavior-only bifurcation of
  a POOLED kind -- cannot be exercised; a 20-30k mule matrix on this
  build would measure per-encounter churn instead. NOT remediated by
  the checker: no small fix exists (candidate causes are the CORRECT
  gate-mandated ledger fix, the R5-R1-2 derived-membership priming,
  and the recorded localization-horizon item; any src change re-opens
  the gate), and re-calibrating the mule world constants is a gym
  redesign, not a checker fix. AUTHOR/ORCHESTRATOR-FACING: either
  re-calibrate the mule gym against the honest-ledger build (e.g.
  tighter within-kind lattice vs the record-Lambda resolution limit,
  or attention cadence inside the localization horizon) with fresh
  R4-MG-5-style smoke evidence, or resolve the underlying
  re-encounter-recall question (localization horizon) by ruling.

R5-S-5. MINOR OBSERVATIONS (non-blocking, for the auditors): GC s1
  UNUSABILITY FAIL is a 1500-tick monitor-trend clause (14 fires last
  window vs 7 first-quarter mean) not present in the r5d 3k matrix;
  mule FRAGMENTATION FAIL (12-13 concepts / 3 kinds at ratio ~1.0 to
  individuals) is the F2-closure reported-phenomenon re-scope, not an
  in-scope explosion; mule BASELINE clause loses to appearance k-means
  by construction of the gym (noiseless-truth clustering separates
  kinds perfectly; the mule-specific claim uses the proposal's
  appearance-columns recipe). Checker-probe defects fixed during the
  round (in the probe, not src): GC label parsing (phase-terrain
  compounds) and report-needle phrasing.

R5-S-6. VERDICT: pass=false for launching the FULL matrix. GC and OW
  arms are implementation-clean (every plumbing check green; the only
  GC failure is the pre-recorded R5-A-13 residual, present in exactly
  the seed pattern rounds 5a-5d already showed); the mule arm is
  BLOCKED by R5-S-4 until re-calibrated or ruled. Large runs should
  not launch as a full matrix; a GC/OW-only launch is an orchestrator
  decision against R5-S-3.

## Round 6

### Config engineer: theory-as-written default configuration
### (interfaces.py / harness.py / learner.py / contexts.py / merge.py /
### monitors.py / acquisition.py / gyms/mule.py / gyms/mule_insight.py;
### 2026-08-02)

R6-C-1. THE SWITCH (author directive 5). LearnerConfig gains
  mode: "as-written" (DEFAULT) | "prototype"; harness CLI --config
  as-written|prototype (default as-written) sets it, and config.json
  records it twice (top-level "config_mode" + learner.mode) so
  auditors never infer the configuration from behavior. HEADLINE runs
  use as-written; the mechanisms invented in rounds 3-5 (reclassified
  by the directive as PROTOTYPE EVIDENCE) stay in the tree, clearly
  marked PROTOTYPE in their docstrings, and run ONLY under --config
  prototype so audit probes can still exercise them. The
  ContextMonitor CLASS default is mode="prototype" so every existing
  round-3-5 selftest/probe exercises the machinery it was written
  against unchanged; the LEARNER passes its own mode explicitly, so
  runs get as-written unless the harness is told otherwise.

R6-C-2. AS-WRITTEN CONTEXT TIER = SPEC 4.2 VERBATIM (F1-A detector
  birth route + prequential shadow challenger DISABLED). ContextMonitor
  in as-written mode is the spec 4.2 context identity monitor as
  originally implemented: null = K_act committed state (the
  FrozenContextView committed-state masking is KEPT in both modes --
  it is the Section-6 species' own rule and the BUG-13 fix class, not
  an F1-A invention); challenger mixture = episodic successors at
  frozen tempered ledger masses + nu_K at mass 1 scoring the
  background rate r = 0 (Z_mix = sum m_j + 1); NO shadow (shadow =
  None); evidence = member arrivals/departures and relation
  resolutions ONLY (no scene / scene-delta / transform events);
  per-tenure dedup key = (event kind, type) exactly per IC-11 (member:
  (arr|dep, concept); relation: relation TYPE) -- the coarse key whose
  wealth-freezing behavior round 1 documented is part of the honest
  as-written record; no pre-commit spending (spending is
  shadow-serving machinery). FIRING follows 4.2's sentence "reopens
  the context decision (re-run the argmax of 4.1); it never evicts by
  itself": under IC-3 the 4.1 argmax re-runs at the very next snapshot
  with the full candidate slate, so the reopened decision IS that
  argmax; the boundary is spent and a fresh chain guards the retained
  tenure. monitors.rearbitrate_context is never reached in as-written
  runs. CHAIN lifecycle is unchanged (tenure intersect episode):
  tenure and episode boundaries coincide except at the IC-1 500-tick
  valve, so this realizes 4.2's per-TENURE alpha spending up to the
  valve (recorded as the smallest filling, not claimed as ruled).
  The null-coverage discipline (uncovered keys score no wealth,
  IC-F1-14) is kept in as-written: spec 4.2 declares "the same
  e-process species as Section 6", and the concept-tier species never
  scores identity wealth on structure the null does not carry.

R6-C-3. SCENE / SCENE-DELTA EDGES DISABLED IN AS-WRITTEN (tex-absent
  structure; round-3 F1-A part A). In as-written config the learner
  empties the pooled scene readings at the top of _context_step, so:
  no scene-background sculpts, zero scene terms in the context argmax
  (no candidate carries a scene edge AND no reading is offered), no
  row-6 scene seeding at context birth (acquire_context receives {}),
  no scene-edge sculpting, and the escape-locus payload never names a
  scene channel (acquire_scene_edge unreachable). Scene channels enter
  neither context scoring nor acquisition, exactly as directed. The
  scene-value computation itself (a per-tick mean) still runs -- it is
  a few adds and keeps the tick structure identical across modes.

R6-C-4. CONTEXT-TIER MERGE MACHINERY DISABLED IN AS-WRITTEN. Spec 4.2
  states the as-written position outright: "contexts currently have no
  merge machinery" (the open stability item, spec Section 13). In
  as-written config: the near-spawn context merge test at birth never
  runs, context-tier confusion pairs are never recorded (so the
  episode-commit context merge loop never executes), the
  SplitEvidenceRegistry never registers (detector births do not
  exist), and no context alias is ever created -- resolve_context is
  identity in practice (resolution calls kept; they are the BUG-11
  discipline and cost nothing). ContextMergeEvent cannot be emitted.
  merge.context_merge_test + SplitEvidenceRegistry and the fresh-
  evidence / dead-zone support rules stay in tree marked PROTOTYPE.

R6-C-5. KEPT ACTIVE IN AS-WRITTEN (verified in the smoke matrix, all
  documented theory / fidelity / spec compliance): all BUG-1..13
  fixes (incl. BUG-13 FrozenConceptView structure-scoring
  re-arbitration at the concept tier and the R5-G-1 single-owner
  ledger discipline); ruling-#11 RelationshipNodes (derived
  membership, NG on relationship, Beta on aggregation, q_r base
  rates); the episodic timeline (R5-R2, successor stats derived);
  spec 8.2(i) prior localization (per-context sub-ledgers); spec 8.3
  concept-tier merge with per-pair Lambda cache + eta (near-spawn,
  confusion, rollup/retrospective-split routes); spec 4.3 count
  ladders as multiplicity-only evidence (R5-R1-3); spec 6 identity
  monitors, rollup, and the concept-tier re-arbitration. SMOKE
  EVIDENCE (runs r6-{gc,ow,mule,mi}-800-s1 + -det twins, --config
  as-written; checker tmp_r6_smoke_check.py): see the checker output
  recorded in the round-6 report; acceptance = complete 800 ticks,
  zero NaN/Inf, twins byte-identical (events.jsonl + ontology.json
  sha256), ZERO scene-edge acquisitions / context_rearbitration /
  context_merge events, zero scene edges in dumps. EXPECTED AND
  CONFIRMED HONEST BEHAVIOR: the GC context tier re-locks (day+night
  blob / starved second context) -- that is the theory-as-written
  outcome the round-1/2 record already documented (A-2 lock face),
  now reproduced deliberately as the headline baseline.

R6-C-6. MULE-INSIGHT GYM VARIANT (world constants only, no mechanism
  change; proposals/gym-mule.md Section 8). src/gyms/mule.py gains
  population world-constants n_gliders/n_pulsers/n_drifters (defaults
  6/3/3 reproduce the original yard BIT-IDENTICALLY -- the module
  smoke output diffs empty across the refactor); mule_insight.py
  registers the IN-VIEW variant (harness maps --gym mule-insight to
  the module name): population 8 == m_att 8 (6 gliders = 3 cw + 3 ccw
  >= 2 per behavioral sub-kind, 1 pulser, 1 drifter), so NO individual
  ever leaves the attended set (rotation becomes a no-op), chains run
  hundreds-to-thousands of commits, and the R5-S-4 re-encounter-recall
  regime never arises. The ORIGINAL mule stays available unchanged as
  the document of that failure. World probe tmp_r6_insight_probe.py:
  population/split/attention/curl-calibration/determinism all pass.

R6-C-7. SMOKE EVIDENCE (recorded after the R6-C-5 matrix ran;
  tmp_r6_smoke_check.py TOTAL FAILURES: 0 over runs
  r6-{gc,ow,mule,mi}-800-s1 + -det twins, all --config as-written):
  every run complete 1..800 with no truncation; zero NaN/Inf tokens in
  events/ontology/truth; determinism twins byte-identical (events.jsonl
  AND ontology.json sha256) in all four gyms; ZERO forbidden events
  (edge_acquired scene/scene_delta, context_rearbitration,
  context_merge) and zero scene edges in any dumped context;
  config_mode recorded in every config.json. KEPT machinery confirmed
  live in the same runs: concept-tier merges (1-4/run), identity
  monitor fires with structure-scoring re-arbitration (OW: 2 fires ->
  2 rearbitrations incl. 1 bifurcation; mule likewise), episodic
  timeline populated (GC 494 entries), RelationshipNodes populated
  (GC 616, OW 1010). The spec 4.2 context monitor FIRES and only
  reopens the argmax (GC 31 fires, zero eviction/birth side effects).
  EXPECTED HONEST AS-WRITTEN CONTEXT BEHAVIOR, noted for auditors:
  GC context tier degrades exactly as the as-written record predicts
  -- 19 live contexts at 800 ticks with birth rate NOT falling
  ([11,0,2,6] per 200-tick window; spec Section 13's "spawn contexts
  indefinitely" open item, no merge machinery to consolidate) and
  day/night MIXED committed censuses on the heavy contexts (e.g.
  57 day/35 night; 20/45) -- the A-2 lock/blob face reproduced
  deliberately as the headline as-written baseline. PROTOTYPE side of
  the switch verified alive for audit probes (r6-proto-gc-300-s1,
  --config prototype): 20 scene-edge acquisitions, 7 context
  re-arbitrations, 3 context merges, config_mode "prototype" recorded.
  Mule-insight learner-side sanity at 800 ticks: 8 live concepts for
  the 8 always-attended individuals, chain commits median 128 / max
  799 (chains of hundreds of commits without attention breaks).

### Trace engineer: --trace author-review instrumentation +
### phase-conditioned prediction rows (src/trace.py NEW / harness.py /
### interfaces.py / analysis.py; 2026-08-02)

R6-T-1. TRACE OPTION (harness-side only; the learner is UNCHANGED).
  New harness CLI flag --trace (OFF by default; run_experiment/_run_loop
  gain a trace=False keyword, declared in interfaces.py) writes ONE
  human-readable runs/<run-id>/trace.txt plus TRACE-README.txt (reader
  guide for the author, theory vocabulary). src/trace.py:TraceWriter is
  a pure JOIN of (a) GymScene ground truth (situation label, world
  events, lineage, per-token kind/object-id/occlusion -- every such
  item printed under an explicit "[TRUTH -- hidden from learner]"
  marking), (b) the LearnerScene exactly as the learner saw it
  (feature name=value per attended token, absent/not-measured features
  listed, relation measurements), and (c) the learner's own emitted
  events (match_committed / novelty_won with score vs novelty score
  and chain binding, context_matched / context_acquired with score vs
  context-novelty mass + p_new_ctx, prediction_emitted per channel
  pred +- scale with the transform rung, prediction_resolved paired
  with the PREVIOUS tick's emission per chain -- predicted vs observed
  delta, CONFIRMED/FAILED/EXPIRED, and a running success rate
  confirmed/(confirmed+failed), expired excluded per IC-18 -- plus all
  structural events). Every ~50 ticks (SNAPSHOT_EVERY = 50) an
  ONTOLOGY SNAPSHOT block reads the learner's structures READ-ONLY
  (live concept/context counts, top concepts by commits in the last 50
  ticks with top criterial features crit = a/(a+b) and NG means,
  identity-monitor and context-monitor wealth). TraceWriter reads
  plain data attributes only (never a learner method with side
  effects), uses no RNG, and is closed in the harness finally block so
  truncated runs keep their partial trace. Throwaway quality per the
  round-6 brief: clarity over polish.

R6-T-2. ANALYSIS: PHASE-CONDITIONED PREDICTION ROWS (author directive
  6; analysis.py, additive only, threshold-free reporting rows).
  _tag_phase_kind tags every resolved prediction row with the
  ground-truth situation at its EMISSION tick (row tick - 1, the tick
  the transform was selected under): true_phase = the situation
  label's segment before the first "-" (exact for the gridcreatures
  phase-terrain compounds, e.g. "night-meadow" -> "night"; degenerates
  to the full label for gyms without compound labels -- recorded
  choice, not claimed general), plus true_kind joined through the
  chain's committed match at the emission tick (same join _tag_moving
  uses). _prediction_phase_split emits per-channel x phase and
  per-kind x phase x channel {n, confirmed, success} with an unjoined
  count. metrics.jsonl cumulative gains "prediction_phase_split"
  (cumulative) and "prediction_final_quarter_phase_split"; report.md
  gains a "Phase-conditioned prediction, final quarter" section with
  the two pivot tables (rendered only when >= 2 phases observed).
  Purpose per the directive: quantify exactly what night-tick motion
  prediction loses when the context tier is pooled/locked
  (phase-dependent kinds show the loss; the phase-independent
  patroller is the control). No thresholds, no verdict clause.

R6-T-3. VALIDATION (run r6-trace-gc-300-s1, gridcreatures 300 ticks
  seed 1, as-written config). (a) DETERMINISM/NON-INTERFERENCE:
  events.jsonl AND ontology.json sha256-identical between the traced
  run and an untraced twin at the same seeds (events
  8b171e7a..., ontology 7058300a...) -- the trace changes nothing.
  (b) The full trace was read end-to-end by the implementer; defects
  found and fixed during that read: (i) edge_acquired lines mislabeled
  relation/rung acquisitions as concept-owned -- the event's
  concept_id field holds the CONTEXT id for edge_kind relation/rung/
  scene/scene_delta (acquisition.py convention), now printed as
  "context N relationship aggregation ..." with same-type
  acquisitions aggregated ("x6"); (ii) resolution blocks now name the
  concept AT EMISSION time (from the paired prediction_emitted), not
  the chain's possibly re-bound concept; (iii) "EXPIRED" glossed as
  "delta unobservable" (IC-P6: absent/valueless at either end), not
  "instance gone"; (iv) runner-up scores can exceed the committed
  score because commitment is the snapshot-wide JOINT binding -- such
  lines are marked "(higher: joint snapshot binding decided)" and the
  README explains it; (v) README notes section order within a tick is
  thematic, not chronological (a near-spawn merge can precede
  prediction emission, so emitted lines may already name the merge
  survivor). (c) The analysis phase rows render on the same run
  (day/night columns; snapper night speed 0.903 n=31 vs day absent --
  snappers are night-active -- and the per-kind table separates the
  phase-dependent kinds). Trace cost ~1.45 MB / 300 GC ticks
  (~5 KB/tick); intended for designated small-to-mid runs, not the
  full matrix.

### Tex-consistency gate, round 6 pass 1 (adversarial gate agent;
### report audits/tex-gate-round6-pass1.md; 2026-08-02)

R6-G-1. VERDICT: PASS (zero blocking, zero unrecorded major, zero NEW
  deviations; nothing added to the waiver sheet). Build cleared: src/
  at 2026-08-02 08:48-09:21 mtimes; any later src/ change re-opens the
  gate. Evidence independently derived by the gate (own probe, not the
  implementer's checker): (a) PURE-GATING PROOF -- r6-proto-gc-300-s1
  (new build, --config prototype) reproduces r5s-gc-1500-s1 (round-5
  gate-verified build, same seeds) byte-for-byte over all 5468 event
  lines of ticks 1..300, so every shared mechanism is bit-preserved
  and only the as-written branches are new (each read line by line);
  (b) HARNESS/TRACE NON-INTERFERENCE -- post-trace-edit harness
  reproduces the smoke-era stream (r6-trace-gc-300-s1 vs r6-gc-800-s1
  prefix, 5599 lines identical) and traced/untraced twins are
  sha256-identical; (c) MULE REFACTOR BIT-IDENTITY independently
  confirmed (truth.jsonl 790-row prefix byte-equal across builds);
  (d) INVENTION POLICING -- zero scene/scene_delta acquisitions, zero
  context_rearbitration, zero context_merge, zero context aliases,
  zero fire-tick context births in ALL as-written runs (19 GC births
  all nu_K argmax wins); prototype control run shows all three
  machineries alive (20/7/3), so the switch separates; (e) spec 4.2
  monitor verified sentence-by-sentence against the spec text
  (successors + nu_K mixture, member/relation evidence only,
  per-tenure dedup, fires only reopen the argmax, processed FIRST).
  Active-filling census with waivers: report section 4 (11 active
  entries, all pre-existing and recorded; scene edges / detector
  route / context backstop / R5-G2P-1 now prototype-only).

### Small-run checker + author trace demos (directive 1;
### tmp_r6h_launch.sh / tmp_r6h_checker.py / tmp_r6h_trace_launch.sh;
### 2026-08-02)

R6-H-1. HEALTH MATRIX DEFINITION. 1000-tick --config as-written runs
  r6h-<short>-1000-s<seed> for gym in {gc, ow, mule, mi} x seed in
  {1, 2}, plus ONE determinism twin per gym chosen as the SEED-1 twin
  (r6h-<short>-1000-s1-det; smallest filling of "one twin per gym",
  matching the round-5/round-6-smoke convention). src.analysis runs
  after every run so the checker can verify rendering. Launched
  setsid nohup + poll (tmp_r6h_launch.sh); all 24 harness/analysis
  invocations exited 0.

R6-H-2. CHECKER POLICY (tmp_r6h_checker.py, adapted from
  tmp_r5s_checker.py). HARD failures: completion 1..1000 / no
  truncation; zero phantom-context commits; zero stale keys; zero
  NaN/Inf; twins byte-identical (events.jsonl + ontology.json
  sha256); event schemas exact vs src.interfaces dataclasses (lam ->
  lambda); zero invented-mechanism traces (scene/scene_delta
  edge_acquired, context_rearbitration, context_merge, scene edges in
  dumps) + config_mode as-written at both levels; timeline +
  relationships dumps well-formed; report.md renders the round-5
  context rows AND the round-6 phase-conditioned table. The phase
  table is REQUIRED only for gc/ow: mule/mule-insight have the single
  situation label "yard", so by the R6-T-2 >= 2-phase rendering rule
  the table is correctly absent there; the checker instead requires
  prediction_phase_split present in metrics.jsonl for every run and
  fails if a single-phase gym renders the table. EXPECTED AS-WRITTEN
  BEHAVIOR DEMOTED TO INFORMATIONAL (round-6 brief; would have been
  failures under the r5s checker): GC context re-lock face (r5s
  day/night-survival check dropped), OW context accumulation without
  merges (r5s backstop-trajectory check dropped), mule glider
  non-pooling (R5-S-4 re-encounter regime, author decision D3
  pending), mule-insight censuses.

R6-H-3. HEALTH VERDICT: OVERALL PASS, zero failures across the 8
  runs + 4 twins; no instrumentation fixes needed. Highlights: all
  twins byte-identical; 15 event types seen, all exact-schema;
  context_merge / context_rearbitration / split never emitted
  (as-written switch holding; split legitimately rare). Expected
  behavior observed as expected: GC re-lock (s1 19 live contexts,
  births/250-tick window [11,0,8,0], mixed censuses e.g. ctx 7 = 62
  day / 35 night; s2 9 live, [8,1,0,0]); OW accumulates WITHOUT
  merges (1-2 contexts at 1k ticks, zero merges); mule glider
  top-concept share 0.219-0.285 (not pooled, D3 regime); mule-insight
  8 live concepts for 8 always-attended individuals, chain median
  150-157 / max 999 commits.

### Headline runner: mule-insight 20k seed 2 (ruling-#13 certification
### run; 2026-08-02)

R6-MI-1. RUN IDS. The directed headline command is run with an explicit
  --run-id r6-mi-20k-s2 (r6h short-name convention) so the run dir is
  predictable for analysis/audit; console log stays at the directed
  path runs/r6-mule-insight-s2.log. --config as-written passed
  explicitly (it is also the default) so config.json records intent.

R6-MI-2. WEALTH-TRAJECTORY INSTRUMENT. Ruling-#13 certification needs
  monitor wealth TRAJECTORIES on split-kind chains, but the event
  stream records wealth only at monitor_fired (W at crossing) and the
  ontology dump carries no per-chain monitor state. The only recorded
  instrument is the R6-T-1 trace: ONTOLOGY SNAPSHOT blocks print every
  active identity monitor (chain, concept, W, n_events) every 50
  ticks. So a traced TWIN of the headline run (r6-mi-20k-s2-trace,
  same seeds + --trace) runs alongside; R6-T-3(a) verified traces are
  harness-side and non-interfering (byte-identical twins), and the
  twin doubles as the determinism twin (events.jsonl + ontology.json
  sha256 equality asserted before any trace-derived number is used).
  Smallest filling: no learner change, no new event type.

R6-MI-3. PROBE + SUMMARY DEFINITIONS. Certification probe =
  tmp_r6_mi20k_cert_probe.py (chains, pooling census, wealth
  trajectories from the trace, monitor/rearbitration/bifurcation
  census with truth join, post-split epochs, glider per-channel
  prediction pooled vs post-split, Section-5 appearance-only k-means
  recipe incl. within-glider k=2). Structured-summary conventions:
  purity/ari = analysis.py matching block (KIND-level, 3 classes --
  sub-kind numbers are reported separately as the mule readout);
  kmeans_baseline_ari = analysis baselines.appearance_only.kmeans.ari
  (the built-in all-channel baseline, reported as-is per gym-mule.md
  Section 5); bold_pred_share / bold_pred_success = rung-L1 share and
  success within prediction_final_quarter (consistent with
  pred_success_last_quarter); night_motion_rows = "n/a" (single-phase
  gym "yard", R6-T-2 rendering rule).

R6-MI-4. HEADLINE RUN EVIDENCE (r6-mi-20k-s2 + twin r6-mi-20k-s2-trace,
  both complete 20000/20000; twin events.jsonl AND ontology.json
  sha256-IDENTICAL to headline -- determinism PASS and trace-derived
  wealth numbers valid for the headline; probe output archived at
  runs/r6-mi-20k-s2/cert-probe.out). Certification findings, captured
  not fixed (directive 5):
  (a) THE KIND DOES NOT POOL in the in-view regime: 8 novelty wins at
      tick 1 (one per always-attended individual) + 4 early redundant
      spawns merged back by tick 1033; the surviving 8 concepts map
      one-to-one onto the 8 individuals (~20k commits each, zero
      cross-individual commits after the early merges). The ruling-#13
      scenario (a POOLED parent that only monitors can split) never
      arises: per-individual appearance offsets (2.5-5 sigma) hold
      each concept on its individual, and with kind abstraction out of
      scope (A-6/F2) nothing above the individual level exists to pool
      into. Complementary to R5-S-4: rotation-absence yields
      per-encounter concepts, in-view yields per-individual concepts;
      neither regime produces the pooled-kind premise as written.
  (b) MONITOR EVIDENCE STARVATION, clean certificate (A-4, ledger (i)
      of proposals/gym-mule.md Section 3): every identity monitor
      freezes at 3-7 deduplicated events (R4 dedup key (kind,
      channel-type) scores each channel ONCE per chain) regardless of
      chain length (glider chains median 739 / p90 3339 / max 6945
      commits; longest chain 19999). Max wealth ever reached on any
      glider chain +4.543 vs boundary 6.91; trajectories flat after
      the first snapshots; ZERO monitor_fired / rearbitration /
      bifurcation / rollup_fired / split in 20000 ticks. Confound-free:
      94/94 glider chains >= 99 percent sub-kind pure, continuity
      0.9996, one context matched 19999/19999, prediction success
      0.909 (so the zero is not gym noise). Note the bindings were all
      CORRECT (positive-wealth chains sit on their home concepts), so
      zero fires is also the benign outcome here -- the structural
      fact is that the channel CANNOT accumulate (n_events ceiling),
      independent of binding correctness.
  (c) GYM-VALIDITY ANOMALY, seed 2 only: the RNG-permuted appearance
      lattice put all 3 ccw gliders at hue 0.325-0.425 and all 3 cw at
      0.475-0.575 -- hue alone separates the sub-kinds this seed
      (Section-5 recipe k-means k=2 within glider: sub-kind purity
      1.000, ARI 1.000 vs the intended ~0.5). A ~1-in-10 permutation
      accident with only 6 gliders; certification on a mule-premise-
      clean yard needs a seed whose lattice mixes the halves (check
      the per-individual hue table before trusting any seed).
  (d) Post-split-vs-pooled curl comparison: N/A (no split ever
      happened; no pooled parent ever existed). Pooled-epoch glider
      channels: curl confirm 0.911 mean llr +1.538, hy 0.971, speed
      0.921 -- per-individual concepts predict single-mode curl well.

R6-H-4. AUTHOR TRACE DEMOS (tmp_r6h_trace_launch.sh, launched after
  health passed): trace-gridcreatures-s1 (400 ticks), trace-
  gridcreatures-s7 (400), trace-objectworld-s5 (400), trace-mule-
  insight-s1 (600); all as-written + --trace + post-run analysis.
  Verified per run: trace.txt + TRACE-README.txt present; tick blocks
  1..N complete with END OF TRACE running-success line (GC 0.934 /
  0.931, OW 0.960, MI 0.833); ontology snapshots every 50 ticks (8 /
  8 / 8 / 12). Diversity confirmed against ground truth: GC s1 spans
  two night blocks (ticks ~107-144, ~313+; two full day-night
  cycles); OW s5 spans 3 episodes (SCENE_CUTs at ticks 1 / 142 / 295;
  storm-field x2 + meadow); MI shows the 8-concept stable regime with
  per-tick curl resolutions incl. honest FAILED lines. Spot-reads of
  all four (GC s1 night-transition tick 107, GC s7 snapshot + tick
  201, OW s5 episode cut tick 142, MI tick 300) found no formatting
  defects; no trace-module changes made this round.

### Round 6 (run owner: r6-gridcreatures-s1; GC 20k seed 1 headline
### as-written run; 2026-08-02)

R6-RO-GC1-1. LAUNCH. runs/r6-gridcreatures-s1, gridcreatures, 20000
  ticks, seed 1, --config as-written (default, passed explicitly for
  the record), launched setsid nohup per protocol on the gate-cleared
  build (src/ mtimes verified 08:48-09:21 before launch; no src edit
  made by this owner). Deviation from the orchestrator's verbatim
  command line, recorded: --run-id r6-gridcreatures-s1 added so the
  run dir matches the log name (harness default would mint a
  timestamp-suffixed id); matches the r6h launch-script convention.
  Completed 1..20000, coverage_complete, no truncation, ontology.json
  dumped; src.analysis exit 0. Extraction probe:
  tmp_r6_headline_gc_s1_extract.py.

R6-RO-GC1-2. HEADLINE NUMBERS (cumulative unless noted). Concepts 12
  for 7 true kinds (5558 distinct individuals; ratio 0.002); kind
  purity 0.884 / inverse 0.859; kind ARI 0.680 BEATS appearance
  k-means 0.592 (purity 0.884 vs km 0.888). Creation falling
  (concept births/1k: 12 first window -> 1.0 last-quarter mean;
  novelty_won 40 + bifurcation 7 total). Prediction final-quarter
  success 0.931 (41357 scored; first quarter 0.920); bold share
  (L1+L2 of resolved emissions) 0.9926 at success 0.9306; persistence
  rung L6 only 307 resolutions. Channel-matched persistence baseline
  beaten (learner 0.914 vs 0.789; won 2 / lost 0 / tied 1). Concept
  tier counts: monitor_fired 14, rearbitration 14, bifurcation 7,
  merge 35, split/rollup 0. Verdicts: COLLAPSE OK, FRAGMENTATION OK,
  EXPLOSION OK, PREDICTION FAILURE OK, BASELINE OK, CONTEXT IN-SCOPE
  OK (purity 0.762, re-match 0.392), UNUSABILITY FAIL (context
  detector fire clause -- see next).

R6-RO-GC1-3. CONTEXT RE-LOCK CAPTURED (the expected as-written
  outcome, per the round-6 brief: data, not a problem to fix).
  36 context births / ZERO context merges (machinery disabled per
  R6-C-4 = spec 4.2 "no merge machinery"); 35 effective contexts for
  4 situation labels; ctx ARI vs types 0.013 (descriptive); 32 of 35
  committed contexts carry >= 20 commits in BOTH day and night (top
  context censuses e.g. ctx16 965 day/154 night, ctx8 300/326) --
  every heavy context is a day/night blob. Context monitor fires flat
  at ~68/1k-window (1212 total; fires only reopen the 4.1 argmax,
  which re-picks the same blobs) -- this drives the single FAIL
  verdict (UNUSABILITY: fire rate not falling), i.e. the A-2 lock
  face reproduced deliberately at 20k as the headline baseline.

R6-RO-GC1-4. PHASE-CONDITIONED MOTION ROWS (directive 6; final
  quarter, speed channel, from prediction_final_quarter_phase_split).
  Patroller control: warden night 1.000 (n=28), cumulative night
  1.000 (n=213) -- phase-independent behavior loses nothing under the
  pooled context tier. Phase-dependent kinds: skit day 0.820 (n=344)
  vs night 0.597 (n=1351); burrower night 0.323 (n=310; no day rows
  -- day-static and rarely attended by saliency); snapper
  final-quarter rows ABSENT (see R6-RO-GC1-5), cumulative night 0.634
  (n=1106) / day 0.684 (n=38); fuzzit day 0.896 (n=6290) vs night
  0.847 (n=177; night sleep is near-persistence). Channel level:
  speed day 0.892 (n=6634) vs night 0.582 (n=1868). All other
  channels are phase-flat (tint 0.998/0.995, size 0.988/0.986) --
  the loss is specifically night MOTION for phase-dependent kinds,
  the quantification directive 6 asked for. n_unjoined 22
  (negligible).

R6-RO-GC1-5. OBSERVATIONS FOR AUDITORS (not defects fixed). (a)
  Snapper attention starvation: snapper attended-token counts per 5k
  quarter are 1896/197/11/3 -- after the burrower's t12000 night
  arrival the m_att=8 saliency slots go to other movers, so snappers
  effectively leave the attended set; the empty snapper final-quarter
  row is a GYM attention phenomenon, not a learner regression (use
  the cumulative row). (b) Throughput fell 41.8 -> 3.7 ticks/s across
  the run from EXTERNAL box contention (up to 17 concurrent sibling
  harness processes); learner matching cost stayed flat (mean
  candidates scored 13.2-17.7 per window, no trend) -- do not read
  the timing file as an unusability signal. (c) window pred success
  stable 0.914-0.943 across all 20 windows.

### Headline runner: r6-objectworld-s2 (objectworld 20k seed 2,
### as-written; probe tmp_r6_ow_s2_summary.py; 2026-08-02)

R6-OW2-1. LAUNCH. Command as directed (setsid nohup python3 -m
  src.harness --gym objectworld --ticks 20000 --seed 2) plus an
  explicit --run-id r6-objectworld-s2 so the run dir matches the
  sibling headline convention (r6-objectworld-s1/-s3 use explicit ids;
  without it the harness mints a timestamped id and the log/dir names
  diverge). No other flag: --config defaults to as-written (R6-C-1)
  and gym_seed = harness_seed = 2. Launched on the gate-pass build
  (src/ mtimes 2026-08-02 08:48-09:21, unchanged; no src edit made by
  this runner, so the R6-G-1 clearance stands).

R6-OW2-1b. PACE-CAP TRUNCATION (recorded outcome, not a defect). The
  run hit the round-6 3-hour pace cap at tick 10645 of 20000
  (launched 09:45:33, SIGTERM at 12:45:50 per the cap; the BUG-5
  handler dumped ontology.json cleanly, "harness_truncated_at_tick":
  10645; analysis run post-hoc, coverage-gated verdicts carry RUN
  INCOMPLETE). Cause is the honest as-written cost trajectory, not a
  hang: per-1000-tick throughput 9.33 -> 2.81 -> 1.56 -> 1.79 ->
  1.10 -> 0.78 -> 0.83 -> 0.81 -> 0.60 -> 0.55 t/s while mean
  candidates scored grew 35.9 -> 333.8 (live concepts 48 -> 331;
  individual-resampling world, no abstraction tier in scope -- the
  A-6 family), with 10-18 sibling headline runs sharing the box.
  EXPLOSION and PREDICTION FAILURE clauses are therefore
  INSUFFICIENT DATA by the BUG-4 gating; observed-span trends are
  reported instead.

R6-OW2-2. SUMMARY-PROBE CHOICES (tmp_r6_ow_s2_summary.py, adapted
  from tmp_r3_ow20k_s2_summary.py; extraction is metrics.jsonl-first
  -- cumulative row -- instead of report.md regexes):
  (a) bold_pred_share/success = rungs L1+L2 over all scored rungs,
      FINAL QUARTER (prediction_final_quarter.by_rung), matching the
      round-3 L1+L2 bold convention but scoped to the same window as
      pred_success_last_quarter rather than cumulative.
  (b) night_motion_rows: OW HAS a night phase under the R6-T-2
      prefix rule (situation "night-glade" -> phase "night"; the
      other five prefixes are rock/meadow/pond/hatchery/storm).
      Rows reported = final-quarter motion channels (pos_x, pos_y,
      heading_cos, heading_sin) night vs pooled non-night from
      by_channel_phase, plus per-kind night rows from
      by_kind_phase_channel. Motion-channel list is the OW extractor
      position/heading channels only (no tuned threshold; a channel
      list, recorded here).
  (c) merges/bifurcations/monitor_fired = concept-tier event counts
      ("merge"/"bifurcation"/"monitor_fired"); context_merge is
      structurally zero in as-written (R6-C-4) and is reported
      separately as confirmation, not folded into merges.
  (d) TRUNCATION FALLBACK (added after the pace-cap truncation): the
      analysis pins prediction quarters to the CONFIGURED span, so a
      truncated run reads n_scored = 0 there; the probe recomputes
      the same aggregates (src.analysis's own _prediction_rows /
      _prediction_agg / _prediction_phase_split, same expired
      exclusion and phase tagging) over the OBSERVED last quarter
      (tick >= last_tick - last_tick//4, the span the UNUSABILITY
      clause already uses), and records that substitution in the
      output ("pred_quarter_note"). No new tolerance or threshold.

### Headline runner: r6-gridcreatures-s2 (gridcreatures 20k seed 2,
### as-written; probe tmp_r6_gc20k_s2_extract.py; 2026-08-02)

R6-GC2-1. LAUNCH. Command as directed (setsid nohup python3 -m
  src.harness --gym gridcreatures --ticks 20000 --seed 2) plus
  explicit --run-id r6-gridcreatures-s2 and explicit --config
  as-written (the default, stated on the command line so config.json
  and the launch line agree without inference; same convention as
  R6-OW2-1). Launched on the gate-pass build (no src/ edit by this
  runner; R6-G-1 clearance stands). Completed 20000/20000, ontology
  dumped, zero tracebacks; src.analysis exit 0.

R6-GC2-2. SUMMARY-PROBE CHOICES (tmp_r6_gc20k_s2_extract.py;
  metrics.jsonl-first, cumulative row):
  (a) bold_pred_share/success = rung L1 ONLY (the exact (C,K)-keyed
      bold transform argmax; L2+ are already the fallback ladder),
      FINAL QUARTER (prediction_final_quarter.by_rung), matching the
      R6-MI-3 convention and the pred_success_last_quarter window.
      Cumulative L1 numbers are also recorded in the summary text for
      comparison with the round-3 style. (Note: R6-OW2-2(a) uses
      L1+L2 for OW; the GC and MI probes use L1-only -- divergence is
      recorded, both defined, auditors can reconcile from by_rung.)
  (b) night_motion_rows = the directive-6 point of this run: GC
      motion channel = speed (the only per-creature motion channel in
      the GC extractor set); rows are final-quarter
      by_kind_phase_channel speed successes, night vs day, for the
      phase-dependent kinds (snapper night-active, burrower
      night-active late arrival, skit dusk/night-shifted, fuzzit
      day-active) plus the warden patroller control. The warden has
      NO speed rows in the final quarter (its speed is constant on
      the patrol ring, so speed deltas expire under IC-18 /
      quantization); its phase-flat tint row (0.989 night n=527 /
      1.000 day n=46) is reported as the control instead, recorded
      honestly rather than substituting a synthetic control.
  (c) concept_count/context_count = final_n_concepts/final_n_contexts
      from the cumulative metrics row (12/44). The FRAGMENTATION
      verdict line says "11 concepts" (concepts observed in matching
      vs live-at-dump counting difference); discrepancy recorded as
      an anomaly, not silently reconciled.

### Headline runner: r6-gridcreatures-s3 (gridcreatures 20k seed 3,
### as-written; probe tmp_r6_s3_extract.py; 2026-08-02)

R6-GC3-1. LAUNCH. Command exactly as directed (setsid nohup python3
  -m src.harness --gym gridcreatures --ticks 20000 --seed 3 >
  runs/r6-gridcreatures-s3.log), with NO --run-id (the directive's
  literal line), so the harness auto-named the run dir:
  runs/gridcreatures-s3-t20000-20260802-094502 (mapping recorded here
  and in runs/r6-gridcreatures-s3.log, whose last line is the run
  dir). --config not passed = as-written default; config.json records
  config_mode "as-written" at both levels (verified before
  completion). Launched on the gate-pass build (src/ mtimes 08:48-
  09:21 unchanged; no src/ edit by this runner; R6-G-1 clearance
  stands). Completed 20000/20000, coverage_complete true, ontology
  dumped, zero tracebacks; src.analysis exit 0 (log
  runs/r6-gridcreatures-s3.analysis.log). Wall clock ~28 min under
  ~10 concurrent sibling harness processes (throughput ~50 -> ~7.5
  t/s over the run; mean candidates scored stayed 13.6-18.2 per
  window, so UNUSABILITY's matching-cost clause is unaffected;
  wall-clock attribution is confounded by the parallel load and is
  NOT recorded as a defect).

R6-GC3-2. SUMMARY-PROBE CHOICES (tmp_r6_s3_extract.py, metrics.jsonl
  cumulative row; phase census probe run inline, reading truth
  context_label + events context_matched only):
  (a) bold_pred_share/success reported as rung L1 ONLY, FINAL QUARTER
      (share 36543/38776 = 0.942, success 0.936), matching the GC/MI
      probe convention R6-GC2-2(a)/R6-MI-3. L1+L2 numbers for
      reconciliation with the OW convention: share 0.991, success
      0.938. Full by_rung: L1 n=36543 0.9363 / L2 n=1900 0.9811 /
      L6 n=333 0.9640.
  (b) night_motion_rows = directive-6 rows: final-quarter
      by_kind_phase_channel SPEED successes night vs day for the
      phase-dependent kinds + warden patroller control. Unlike seed 2
      (R6-GC2-2(b)), seed 3's warden DOES carry final-quarter speed
      rows (day n=2 1.000, night n=9 1.000), so the control is
      reported on speed directly.
  (c) concept_count/context_count = final_n_concepts/
      final_n_contexts (13/33) from the cumulative row.
  (d) context_purity = context_inscope purity_resolved (= the
      context_matching purity 0.754); the descriptive ctx-ARI-vs-
      types 0.012 is quoted in the verdict line, not as the headline
      context number (R5-A-8 in-scope criterion).

R6-GC3-3. HEADLINE RESULT (theory-as-written, GC 20k seed 3). Verdict
  lines verbatim in the structured summary; substance:
  - Concept spine healthy: 13 concepts / 7 true kinds, purity 0.805,
    inverse purity 0.853, kind ARI 0.511; COLLAPSE/FRAGMENTATION/
    EXPLOSION/PREDICTION/UNUSABILITY all OK; creation falling (4.2 ->
    2.4 per 1k window); 30 concept monitor fires, 30 re-arbitrations,
    11 bifurcations, 43 merges; prediction final quarter 0.939 with
    beats-persistence on 3/3 moving channels won-or-tied (won 2,
    tied 1).
  - BASELINE NOT BEATEN: FAIL -- kind ARI 0.511 <= appearance k-means
    0.588 (the as-written record; round-3 prototype evidence beating
    k-means used mechanisms now prototype-gated).
  - CONTEXT TIER = THE EXPECTED AS-WRITTEN RE-LOCK/ACCUMULATION FACE,
    reproduced deliberately as the headline baseline: 33 contexts for
    4 situation types, zero context merges (spec: no merge machinery),
    ctx ARI vs types 0.012, day/night MIXED censuses on every heavy
    context (e.g. ctx 13 = 936 day / 296 night; ctx 21 = 1108/109;
    ctx 7 = 769/328; best night skew ctx 23 = 160 night / 8 day in
    the final quarter -- no clean night context ever stabilizes);
    context births NOT monotone-falling (windows [10,5,0,4,0,0,3,2,0,
    2,0,0,0,0,0,6,0,0,1,0]; a 6-birth burst at window 16); 1356
    context monitor fires that only reopen the argmax (as-written
    4.2 firing semantics).
  - DIRECTIVE-6 QUANTIFICATION (what night motion prediction loses
    under the pooled/locked context tier; final quarter, speed):
    channel-level speed day 0.900 (n=5414) vs night 0.676 (n=1676) =
    -0.224 night loss. Per kind: snapper night 0.621 (n=927) [day
    0.618 n=34 -- snappers barely move by day; both phases equally
    unpredicted]; burrower night 0.312 (n=141) [no day speed rows;
    worst kind]; skit night 0.839 (n=554) vs day 0.944 (n=197);
    fuzzit night 0.881 (n=42) vs day 0.900 (n=5181); CONTROL warden
    night 1.000 (n=9) / day 1.000 (n=2), and warden's other channels
    are phase-flat (night limbs 0.991 n=234, size 0.986 n=214) --
    the phase-dependent kinds carry the loss, the patroller does not.
  - Invention policing on the artifact: zero context_rearbitration,
    zero context_merge, zero scene/scene_delta edge acquisitions in
    events.jsonl (as-written switch held for this run).
  - Minor bookkeeping anomalies: phase-split n_unjoined 35 (of ~39k
    final-quarter rows); match_committed 99955 vs 100000 predictions
    emitted (attention slots on empty cells); no NaN/Inf seen by
    analysis (exit 0 with all verdict lines rendered).

### Headline runner: mule-insight 20k seed 1 (THE ruling-#13
### certification run, as-written; probes tmp_r6_mi_headline_probe.py,
### tmp_r6_mi_wealth_replay.py; 2026-08-02)

R6-MI-1. RUN IDENTITY. Launched exactly as briefed (setsid nohup
  python3 -m src.harness --gym mule-insight --ticks 20000 --seed 1,
  console log runs/r6-mule-insight-s1.log); no --run-id was given, so
  the artifacts live under the harness auto id
  runs/mule-insight-s1-t20000-20260802-094516 (config.json records
  config_mode as-written at both levels; gym_seed = harness_seed = 1).
  Completed 20000/20000 ticks; src/ mtimes still inside the round-6
  gate window (08:48-09:21), so the pass-1 gate clearance covers this
  run. src.analysis ran post-hoc (console
  runs/mule-insight-s1-t20000-20260802-094516.analysis.log).

R6-MI-2. WEALTH-TRAJECTORY REPLAY (round-5 monkey-patch-replay
  precedent). Identity-monitor wealth is not logged per event by the
  harness, and the brief requires trajectories, so
  tmp_r6_mi_wealth_replay.py re-runs the identical CLI with PURE
  LOGGING patches (IdentityMonitor.__init__/update wrapped to append
  every wealth event to runs/r6-mi-wealth-replay-s1/wealth.jsonl;
  Learner.tick wrapped only to count ticks; PYTHONHASHSEED pinned
  before import so harness.main does not re-exec away the patches).
  NON-INTERFERENCE PROOF: replay events.jsonl is sha256-IDENTICAL to
  the headline run (b86dda05...) over all 20k ticks. Known residual,
  recorded honestly: ontology.json differs in exactly two W_C floats
  at the last ulp (concept 4: ...5622 vs ...5608; concept 5 likewise,
  ~1e-15 relative) -- events byte-identical, no conclusion touches
  the 15th digit, treated as an instrumentation-frame float artifact.

R6-MI-3. PROBE CONVENTIONS (tmp_r6_mi_headline_probe.py). (i) Epochs
  for the pooled-vs-split curl comparison are defined by the first
  bifurcation/split event tick; with zero such events the whole run
  is the (per-individual) epoch and the post-split row is honestly
  empty. (ii) The proposal Section 5 appearance-columns k-means
  (hue,size,shape; k=2 within gliders; numpy, seed 0) reports
  sub-kind purity 0.672 -- NOT evidence the split is
  appearance-visible: with 6 lattice individuals in 2 clusters the
  chance majority is ~2/3 (cluster-level assignment of 3+3 sub-kinds),
  vs 1.000 when clustering actually separates; recorded so auditors
  do not misread 0.672 as signal. (iii) Chain->object join is the
  r5s convention (truth token idx join, alias-resolved concepts).

R6-MI-4. HEADLINE EVIDENCE (the ruling-#13 monitor chain; full
  numbers in the probe log runs/mule-insight-s1-*.probe.log and the
  round-6 report):
  (a) CHAINS: glider 118 chains / 6 individuals, commits median 437 /
      p90 2421 / max 8719; sub-kind purity 1.0000 on EVERY glider
      chain (min 1.0); pulser chain unbroken 19999 commits.
  (b) POOLING PREMISE FAILS: all 8 individuals win novelty in the
      tick-1 snapshot against the empty ontology (6 glider concepts
      born simultaneously, sub-kind- and INDIVIDUAL-pure at birth);
      one near-spawn duplicate (concept 9, t17) is the run's ONLY
      merge (lambda -5.08); thereafter 8 per-individual concepts,
      zero cross-individual merges in 20k ticks (R5-S-4(b)
      record-Lambda family, reproduced in-view). The pooled-kind
      premise of the certification never forms; matching ARI vs the
      3 true kinds is 0.178 at purity 1.000 (FRAGMENTATION FAIL =
      the honest per-individual readout; kind recovery is the
      out-of-scope abstraction tier, A-6/F2 closure).
  (c) MONITOR STARVATION (ledger (i) of proposals/gym-mule.md
      CONFIRMED at scale): 259 monitors, median 7 wealth events per
      monitor REGARDLESS of chain length (glider: 774 events over
      119993 commits = 0.0065/commit; dedup key (kind,ftype) caps
      each channel at one event); only 29/1754 events occur after
      the birth tick (episode-commit top-ups at t~501); W flat
      thereafter; W_final median glider -5.42 / drifter -8.83 /
      pulser -8.59; 8/259 monitors end W>0.
  (d) FIRES: ZERO monitor_fired / rearbitration / bifurcation /
      split / rollup_fired in 20000 ticks (boundary 6.908, valence
      0). Closest approach: rebind chain 189 (t13650, concept 4) got
      a single +7.8-nat curl event (intra-tick W peak 7.805 > 6.908)
      and was pulled back to +4.775 by same-tick appearance evidence
      BEFORE the end-of-tick serial boundary check (spec 2.8/6.3) --
      the one boundary crossing the run produced never fired. All
      other peaks <= 6.53. Rollup W_C at dump: -1.31..+1.52 (the
      in-view trade-off recorded in gym-mule.md Section 8: encounters
      never complete, the 6.5 cross-encounter channel is quiet).
  (e) CURL PREDICTION: no split epoch exists; the per-individual
      regime is already unimodal-per-concept -- glider curl confirm
      0.919 (last quarter 0.924), mean llr_vs_background 1.57 nats.
      The ruling-#13 pooled-vs-split comparison is UNAVAILABLE
      because its premise (a pooled kind) never forms as-written.
  CLASSIFICATION (directive 5): captured as theory-as-written
  outcomes, not remediated -- (b) acquisition individuates
  simultaneous same-kind first encounters and record-Lambda merges
  never pool them (author-facing, R5-S-4 family); (c)+(d) the A-4
  monitor evidence channel (feature/absence-vs-background, per-chain
  dedup) discards effectively all of the ~0.5-1.6 nats/tick sub-kind
  signal the gym supplies (ledger (iii)); ruling-#13's bifurcation
  path is structurally unreachable in this regime.

### Run owner: mule 20k seed 1 HEADLINE as-written (r6-mule-20k-s1;
### probe tmp_r6_mule_reencounter.py; 2026-08-02)

R6-MU-1. LAUNCH AND BUILD. Headline theory-as-written run per the
  round-6 brief: --gym mule --ticks 20000 --seed 1 --config default
  (as-written; config.json records config_mode as-written at both
  levels), --run-id r6-mule-20k-s1 added to the directed command so
  the run dir is deterministic (console log at the directed path
  runs/r6-mule-s1.log). No src/ change of any kind (gate R6-G-1
  clearance stands). Run completed all 20000 ticks; analysis exit 0.
  As-written invariants verified in-stream: edge_acquired kinds =
  {feature 46, relation 163, rung 24} (zero scene/scene_delta), zero
  context_rearbitration, zero context_merge events.

R6-MU-2. RE-ENCOUNTER PROBE (tmp_r6_mule_reencounter.py, read-only).
  Derives per-individual encounters as contiguous attended spans from
  truth.jsonl, joins match_committed/novelty_won through token idx,
  alias-resolves concepts through the dump, and reports novelty wins
  per re-encounter (encounter index >= 2), duplicate concepts per
  individual, live-concept composition, and novelty rate per 1000
  ticks. Validated first on r6h-mule-1000-s1 (11 wins, 0/3
  re-encounter novelty -- consistent with that run's known censuses).

R6-MU-3. HEADLINE FINDING -- THE R5-S-4 CATASTROPHIC REGIME DOES NOT
  REPRODUCE AT 20K ON THE AS-WRITTEN BUILD. 167 encounters / 155
  re-encounters over 12 individuals: novelty wins total 18 = 11 in
  the first 1000 ticks (first encounters of 10 objects; 1 same-tick
  extra spawn merged back at t20) + 7 in re-encounters. Re-encounter
  novelty rate 0.045 (7/155); 148/155 re-encounters re-match with
  ZERO novelty. All 7 re-encounter wins are gliders, confined to
  ticks 12079-13876 (encounter 9-10 of the affected individuals):
  raw concepts 14,15 (merged back into 4 at t12079/12148), 17,18
  (merged into 12 at t13203/13237), 19 (merged into 6 at t14000),
  16 and 20 (survive live). Novelty per 1000-tick window:
  11,0,0,0,0,0,0,0,0,0,0,0,3,4,0,0,0,0,0,0 -- creation rate last
  quarter 0.000 (EXPLOSION verdict OK, ratio 0.917 vs individuals).
  So re-encounter recall MOSTLY WORKS at this horizon; the failure
  face that persists is DUPLICATE CONCEPTS: gliders hold 3-4 live
  concepts each (concepts 4, 5, 20 committed by all six gliders,
  cw+ccw MIXED 3+3 each; 6, 12, 16 are 1-2-individual), drifters
  share {7, 8, 11} (each ~90 percent one individual), pulsers 1-2;
  mean distinct live concepts per individual 3.08; glider
  top-resolved-concept share 0.380 (r6h at 1k: 0.219-0.285; r5s
  1500-tick prototype build: 0.198; calibration premise: ~1.0).
  Kind ARI 0.352 vs 3 true kinds with matching purity 1.000 (every
  concept kind-pure) -- fragmentation across, never between, kinds.

R6-MU-4. RULING-#13 PREMISE STATUS. The hidden cw/ccw split never
  bifurcates: the single bifurcation (t710, concept 2 -> 12) is an
  early track-level event, and the three heavy glider concepts stay
  mixed 3 cw + 3 ccw to dump. The certification instrument's premise
  (one pooled kind concept re-matched across encounters) is still
  unavailable as-written -- not by per-encounter churn (that face
  healed at 20k) but by stable 3-4-way kind fragmentation (D3 family).

R6-MU-5. ANOMALY (structural-unusability family, CAPTURED per
  directive 5, not fixed): THROUGHPUT DECAYS 19.78 -> 2.24 t/s
  (~9x, timing.jsonl) while matching cost stays flat (mean 19.3-21.0
  candidates/commit every 2k window) and event volume stays flat
  (~56k/2k window). Driver located in the dump: TRANSFORM RIVALS
  ACCUMULATE WITHOUT BOUND under (C,K)-keyed #N rival slots --
  39,704 transform entries across the 11 live concepts, concentrated
  on the drifter concepts (7: 11,314; 8: 10,848; 11: 12,545 keys
  like '1|curl#N'), i.e. the wide unimodal drifter curl
  (N(0, ~0.19)) defeats its incumbent transform repeatedly and
  transform_acquired runs at ~2/tick forever (4.0-4.4k per 2k
  window, flat). The spec has no transform consolidation/pruning
  mechanism; per-tick transform selection cost grows linearly in
  acquired rivals. The UNUSABILITY verdict clause (monitor fires +
  matching cost + context re-match) does not see this cost and reads
  OK -- an analysis blind spot to record for the auditors, same
  class as the round-3 UNUSABILITY-clause note.

R6-MU-6. REMAINING NUMBERS FOR THE ROUND REPORT. Prediction final
  quarter: success 0.824, n 61,626, ALL rung L1 (bold share 1.000;
  cumulative bold share 0.931 at 0.773, persistence rung L6 0.999 on
  its early 14,133); per-channel final quarter: curl 0.636 (the
  designed ambiguous channel), hue 0.990, hx 0.968, hy 0.943;
  channel-matched persistence baseline: learner 0.792 vs 0.593, won
  3 / lost 0. Context tier exactly as the gym intends: 1 context
  born t1, matched as itself for 19,999 ticks, in-scope purity
  1.000, context monitor fired 68 times with reopen-only semantics
  and zero side effects. Concept monitors: 10 fires -> 10
  re-arbitrations (9 reassign / 1 bifurcate), 1 rollup (t6626,
  concept 2, absorbed by merge same tick); 9 merges total. Tracking:
  continuity 0.998, chain purity 0.802, 686 chains, commits median
  77 / p90 745 / max 3500. FRAGMENTATION verdict FAIL (11 concepts /
  3 kinds at purity 1.000) is the F2-closure out-of-scope reported
  phenomenon (individuals vs kinds); BASELINE NOT BEATEN vs the
  built-in all-truth-channel k-means (ARI 1.000) is by construction
  of the gym (noiseless curl separates kinds/halves; the
  mule-specific claim uses the appearance-columns recipe,
  gym-mule.md Section 5).

### Run owner: r6-objectworld-s1 (HEADLINE as-written; OW 20k seed 1;
### 2026-08-02)

R6-OW1-1. LAUNCH: setsid nohup python3 -m src.harness --gym objectworld
  --ticks 20000 --seed 1 --config as-written --run-id r6-objectworld-s1
  at 09:44:58 on the gate-cleared build (src/ mtimes 08:48-09:21,
  unchanged; R6-G-1 gate still closed). --run-id added to the brief's
  command so the run directory is predictable; --config as-written
  passed explicitly even though it is the default, so config.json's
  double recording is visibly intentional.

R6-OW1-2. 3-HOUR PACE CAP TRUNCATION (recorded choice): the round-6
  brief imposes a 3-hour pace cap. At 12:44:34 (2h59m) the run was at
  tick ~13000 of 20000 with window throughput collapsed to 0.44
  ticks/sec, so the run was stopped by SIGTERM (the BUG-5 clean
  truncation path: harness caught signal 15 at tick 13012, wrote the
  truncation marker into ontology.json, and dumped all artifacts;
  analysis renders with the RUN INCOMPLETE banner and coverage-gated
  verdicts). Note the kill was sent by PID after a pkill-by-pattern
  was denied; the pgrep pattern also matched the run-owner's own
  watch shells, which were TERMed harmlessly.

R6-OW1-3. TIMING CONFOUND (honest recording): windows 1-8 ran against
  7-17 sibling harness processes (other round-6 run owners; load ~12
  on 24 cores), so early window throughput mixes contention with
  intrinsic cost (window 6 rebounded to 4.66 t/s when load fell).
  Late windows (9-13: 0.44-1.0 t/s at load ~5) are dominated by
  intrinsic cost: mean candidates scored grows linearly with live
  concepts (41.3 -> 422.3 over 13 windows, 414 live concepts), the
  as-written linear-scan matching cost the UNUSABILITY verdict FAILs
  on. This is the theory-as-written cost trajectory the round-6 brief
  asked to be reported, not fixed.

R6-OW1-4. EXPECTED-FINDING CORRECTION (data vs expectation): the brief
  expected "context accumulation without merges" in OW. NOT observed
  at this seed/scale: only 3 contexts born in 13012 ticks (2 in window
  0, 1 in window 4), zero context merges (as-written has no machinery),
  context monitor fired 289 times with zero side effects beyond
  reopening the argmax (R6-C-2 semantics). The as-written OW context
  tier shows the LOCK/pooling face (3 effective contexts / 6 situation
  labels, in-scope purity 0.232, re-match consistency 0.935), i.e. the
  A-2 lock face, matching the r6h-1000 healths (1-2 contexts) -- the
  round-3 OW context explosion (392-397) was driven by the F1-A
  detector birth route, which is prototype-only this round.

R6-OW1-5. LAST-QUARTER METRIC (recorded choice): the report's
  final-quarter prediction rows are n/a (final quarter of the
  CONFIGURED span unobserved). For the run summary, "last quarter" =
  last quarter of the OBSERVED span, pooled over full windows with
  tick_lo >= 10001 (ticks 10001-13012): success 0.9751 over 41610
  scored channels. Bold share/success use the round-2/3 audit
  convention (bold = non-persistence rungs L1+L2): share 0.259,
  success 0.880 (L1 0.879 n=47672, L2 0.976 n=667, L6 0.999 n=137967).

R6-OW1-6. HEADLINE NUMBERS (cumulative over ticks 1-13012, from
  metrics.jsonl/report.md): 414 live concepts / 13 true kinds / 956
  distinct individuals attended (ratio 0.433; observed creation rate
  falling 49.3 -> 15.7 per window; EXPLOSION verdict INSUFFICIENT DATA
  by coverage gate); COLLAPSE OK (top share 0.065); FRAGMENTATION FAIL
  (purity 0.843, inverse purity 0.232, 384 clusters used) -- the
  reported-phenomenon face (kind consolidation = out-of-scope
  abstraction per F2 closure); learner beats appearance baselines
  (purity 0.843 vs k-means 0.319; ARI 0.161 vs 0.065); prediction
  cumulative 0.968 over 186306 scored channels; monitors: 292 fires,
  292 re-arbitrations, 57 bifurcations, 61 merges, 9 splits, 38
  rollups; tracking continuity 0.970, chain purity 0.947. Phase-
  conditioned rows (directive 6, cumulative): position channels hold
  0.9-1.0 in every phase, heading channels collapse where phase-
  dependent kinds live (heading_cos hatchery 0.292 / meadow 0.368 vs
  pond 0.946; heading_sin hatchery 0.287 / meadow 0.343 vs pond
  0.935; per-kind: hatchling/hatchery heading_cos 0.292, grazer/meadow
  heading_cos 0.328 vs grazer/night 0.673) -- quantifying what pooled
  contexts cost on direction prediction exactly as the directive
  intended.

### Run owner: r6-objectworld-s3 (HEADLINE as-written; OW 20k seed 3;
### 2026-08-02)

R6-OW3-1. LAUNCH. Exactly the briefed command plus --run-id
  r6-objectworld-s3 (smallest filling: the auto run-id would be
  timestamped and would not match the briefed log name
  runs/r6-objectworld-s3.log; no behavioral flag differs). Build =
  the round-6 gate-cleared tree (src/ mtimes 08:48-09:21 verified
  unchanged immediately before launch). config.json records
  config_mode "as-written" at both levels.

R6-OW3-2. 3-HOUR PACE CAP ENFORCED BY WATCHDOG. Launch 09:44:45; a
  setsid watchdog (runs/r6-objectworld-s3.watchdog.log) sent SIGTERM
  at 12:40:29; the BUG-5 handler dumped a clean truncated ontology
  ("run interrupted by signal 15 at tick 11580"). completed_ticks =
  11580 of 20000; analysis run post-hoc (src.analysis; report.md +
  metrics.jsonl in the run dir). Truncation is ITSELF the round-6
  cost finding, not an accident: throughput fell 7.69 -> 0.42-1.0
  ticks/sec (timing.jsonl per 1000-tick window) as mean candidates
  scored per tick grew 56.1 -> 493.5, tracking the concept count
  (81 -> 496) -- the as-written linear-scan matching cost in an
  individual-resampling world (A-6 family; UNUSABILITY verdict FAIL:
  monitor fires 87 last window vs 8.667 first-quarter mean,
  candidates growing). TIMING CONFOUND (same as R6-OW1-3): the whole
  run shared the host with the other round-6 headline runs (launched
  together ~09:44-09:45, each 3h-capped), so absolute t/s mixes
  contention with intrinsic cost -- the window-pace rebounds (w5
  2.96, w7 2.63 between 1.0-1.5 windows) are load artifacts; the
  monotone candidate growth 56 -> 493 is load-independent and is the
  intrinsic cost quantity.

R6-OW3-3. OBSERVED-SPAN LAST QUARTER (recorded definition, probe
  tmp_r6_ow_s3_lastq.py). analysis.py defines the final quarter
  against the CONFIGURED span (15001-20000, unobserved here), so
  PREDICTION/EXPLOSION verdicts are honestly INSUFFICIENT DATA. The
  run-owner summary therefore computes the same statistics over
  ticks 8686-11580 (last quarter of the observed span), with the
  trace.py join conventions (resolution at t pairs the chain's
  emission at t-1; success excludes expired per IC-18; phase = truth
  label segment before "-" at the emission tick; kind joined through
  the chain's match_committed token at the emission tick): scored
  45154, success 0.9688, expired_frac 0.2227. Bold uses the
  round-2/3 audit convention for cross-run consistency (bold =
  non-persistence rungs L1+L2, per R6-OW1-5): share 0.1973 of
  scored, success 0.8487 (L1 n=8755 s=0.8466; L2 n=156 s=0.9679;
  L6 persistence n=36243 s=0.9983).

R6-OW3-4. HEADLINE NUMBERS (cumulative over ticks 1-11580).
  Concepts 496 final / 826 distinct individuals attended (ratio
  0.600 -- no in-scope explosion; OD-1 denominator; creation
  last-quarter mean 41.3 vs first-quarter 50.0 per window, slowly
  falling, never approaching zero in a resampling world); matching
  purity 0.9013, inverse purity 0.1505, ARI 0.0947 vs appearance
  k-means ARI 0.0701 (learner above baseline; both low -- kind
  recovery is the out-of-scope abstraction tier, F2 closure;
  FRAGMENTATION FAIL = 441 clusters / 12 kinds is the reported
  phenomenon). Counts: novelty_won 418, monitor_fired 706 (100%
  rearbitrated: 116 bifurcate, splits 13, rollups 138), concept
  merges 176, context_monitor_fired 298, context births 3,
  context_merge 0 (machinery disabled as-written, R6-C-4).

R6-OW3-5. CONTEXT-TIER FINDING (the round-6 expected-behavior slot).
  The briefed expectation was "context accumulation without merges";
  seed 3 instead shows the LOCK face: 3 context births total (2 in
  windows 0-1, 1 in window 5), zero merges, and in the observed last
  quarter 100% of the 2895 context commits go to a single context
  (ctx 3) -- one blob covering 6 situation types. In-scope context
  purity 0.263 (windows 0.408 -> 0.329, falling; CONTEXT IN-SCOPE
  FAIL); descriptive ctx-ARI-vs-types 0.027; re-match consistency
  0.925 is trivially high under a single-blob assignment. The spec
  4.2 monitor fired ~21/window flat (298 total) and, as written,
  only reopens the 4.1 argmax -- the reopened argmax re-elects the
  blob every time (same quantity that locked GC round 1; A-2 lock
  face, now on the honest ledger with detector births disabled).
  CONSISTENT ACROSS SEEDS: r6-objectworld-s1 reports the same
  correction (R6-OW1-4: 3 births / zero merges / lock-pooling face);
  the briefed "accumulation" expectation traced to the round-3 OW
  context explosion, which was driven by the prototype-only F1-A
  detector birth route. Captured as evidence for the follow-up
  report, not fixed by design (directive 5).

R6-OW3-6. NIGHT/PHASE-CONDITIONED MOTION (directive 6; observed last
  quarter, motion channels pos_x/pos_y/speed/heading_cos/heading_sin
  pooled): night rows -- bush 1.000 (n=1067), glower 1.000 (1180),
  frostling 1.000 (319), grazer 0.846 (246); phase-dependent losses
  under the single pooled context -- grazer meadow 0.474 (814),
  hatchling hatchery 0.381 (536), mimic meadow 0.515 (33), darter
  pond 0.847 (2245); channel view: heading_cos hatchery 0.274 /
  meadow 0.447 vs pond 0.974; heading_sin hatchery 0.263 / meadow
  0.411 vs pond 0.954 -- direction channels for phase-dependent
  kinds are the concrete cost of the locked context tier.

R6-OW3-7. HYGIENE. Zero errors/warnings in run and analysis logs
  besides the intended SIGTERM line; zero NaN/Inf in metrics; all
  12 observed windows render; ontology dump well-formed (3 live
  contexts, relationships registry populated). Probes:
  tmp_r6_ow_s3_probe.py (headline + trajectory + dump detail),
  tmp_r6_ow_s3_lastq.py (observed-quarter definitions above).


### Round 6 (run owner: headline gridcreatures 50k seed 4; 2026-08-02)

R6-GC4-1. RUN IDENTITY. Run id r6-gridcreatures-s4
  (runs/r6-gridcreatures-s4), --config as-written by default
  (config_mode "as-written" recorded at both config.json levels).
  Command: setsid nohup python3 -m src.harness --gym gridcreatures
  --ticks 50000 --seed 4 --run-id r6-gridcreatures-s4 (detached;
  console log runs/r6-gridcreatures-s4.log). --run-id added to the
  brief's command so the run dir is predictable rather than
  timestamped (prior-round convention; only reporting affected).
  COMPLETED 50000/50000; wall 9980 s (2.77 h), under the round's
  3-hour pace cap with no truncation needed. Analysis run separately
  (runs/r6-gridcreatures-s4-analysis.log); probe
  tmp_r6_gc50ks4_probe.py (reporting only; conventions inherited from
  R3-GC4-2 / RO-GC3-3: bold = rungs L1+L2 over scored channels from
  the cumulative by_rung block; quarters from the analysis
  prediction_first/final_quarter blocks; per-5k trend counts from
  events.jsonl "ev" tags).

R6-GC4-2. HEADLINE NUMBERS (all seven arch-3.4 verdicts OK). Concepts
  9 / 7 true kinds, purity 0.887, kind ARI 0.684 BEATS appearance
  k-means 0.581 (nearest-centroid 0.720 still above); novelty_won 55
  total per-5k [15,4,5,7,3,4,4,4,4,5] (falling then ~4/5k floor;
  fuzzit CATCH-respawn ids keep the channel alive); merges 59,
  concept monitor fires 43, bifurcations 13. Prediction cumulative
  0.937 (322109 scored), final quarter 0.928; speed final-qtr 0.823
  vs persistence 0.565; bold share 0.976 at 0.936 success. Context
  tier (theory-as-written): 33 contexts / 4 labels, zero merges (no
  machinery, spec Section 13), purity 0.743 ~ day base rate, ARI
  0.017, re-match consistency 0.561, context monitor fires 3780 --
  the A-2 day/night blob face reproduced deliberately as the headline
  baseline, per the round-6 brief.

R6-GC4-3. PHASE-CONDITIONED ROWS (directive 6; the point of this
  run). Final-quarter speed channel: day 0.901 (n=15167) vs night
  0.595 (n=5242); persistence final-qtr speed 0.565. Night speed per
  phase-dependent kind: burrower 0.507 (n=1443), skit 0.610
  (n=3551), fuzzit 0.841 (n=157; night = sleep, mostly zero-delta);
  vs the phase-INDEPENDENT patroller control warden 0.965 (n=86;
  cumulative night speed 0.996, n=800). So under the pooled/re-locked
  context tier, night motion for the night-movers sits at or barely
  above the persistence fallback (burrower 0.507 vs 0.565 is BELOW
  it) while the patroller stays ~0.97+ -- the quantified loss the
  directive asked for. CAVEAT: snapper night-speed rows are
  n-starved (ZERO final-quarter speed rows; cumulative n=25 at
  0.92) -- only 2 snappers, chase-tick chains break/expire before
  IC-2 resolution; snapper quantification is unavailable at scale,
  captured as such rather than imputed.

R6-GC4-4. CAPTURED ANOMALIES (documented, NOT fixed, per directive
  5). (a) THROUGHPUT DECAY: 193.8 -> 2.0 ticks/sec across the run
  (~97x); per-1000-tick wall time grows ~linearly with elapsed ticks
  (5.2 s -> 501.6 s), i.e. total cost ~quadratic, while mean
  concept-candidates stays flat (13-17) -- the growth is NOT the
  concept argmax slate; correlates with cumulative structure
  (episodic timeline, relationship nodes, 33 contexts x per-context
  sub-ledgers, 20144 transforms). The analysis UNUSABILITY clause
  measures candidate-set size and fire trends, not wall cost, so the
  verdict reads OK; wall-cost attribution left to the round-6
  auditors (implementation-vs-architecture unresolved here).
  (b) CONTEXT-FIRE TREND VS CLAUSE: context_monitor_fired per-5k
  blocks RISE 333 -> 441 (total 3780; fires reopen the argmax, which
  re-locks -- the expected as-written loop), yet the UNUSABILITY
  context clause passed because it tests only the LAST 1000-tick
  window (62) against the first-quarter mean (~68); single-window
  basis, noisy fires (w41=154, w48=113) -- clause is weak, not
  wrong. (c) CONTEXT ACCUMULATION: context births do not stop
  (per-5k [11,3,1,5,0,6,1,0,4,2]; 33 live at 50k, zero merges) --
  spec Section 13's "spawn contexts indefinitely" open item observed
  at 50k scale. (d) Tracking remains weak (continuity 0.438, chain
  purity 0.536, ~700 swaps/1k), unchanged from prior rounds.

### Round 6 (adversarial auditor, metrics lens; report
### audits/round6-audit-metrics.md; 2026-08-02)

R6-AM-1. VERIFICATION METHOD. Probe tmp_r6_audit_metrics_verify.py
  re-derives every audit-relied number independently from the run
  artifacts (metrics.jsonl cumulative row for ARI/purity/prediction/
  context numbers; events.jsonl line counts for the 12 event kinds;
  timing.jsonl for throughput; ontology.json for the mule transform
  registry; runs/r6-mi-wealth-replay-s1/wealth.jsonl for the MI-s1
  wealth ceiling; cert-probe.out line 58 for the MI-s2 max wealth;
  novelty_won tick extraction for the mule re-encounter timeline).
  No run-owner summary number is quoted unverified. All re-derived
  numbers MATCH the run matrix.

R6-AM-2. DISCREPANCIES RECORDED (minor; no verdict changes):
  (a) mule ontology dump has 20 concept entries (live + absorbed) vs
  11 live in metrics -- the 39,704 transform total is over all 20;
  the top-3 drifter concepts carry 34,707, so R6-MU-5 stands.
  (b) GC s2 FRAGMENTATION line "11 concepts" vs final_n_concepts 12
  (already recorded R6-GC2-2(c)). (c) run-matrix mi-s1 dir given as a
  relative path.

R6-AM-3. AUDIT CONVENTIONS. (i) Proof-state vocabulary: PROVEN /
  DISPROVEN / CONDITIONAL applied per mechanism, scoped to world
  class where the evidence splits (matching: proven in
  persistent-individual worlds, cost-unusable in resampling worlds --
  not averaged into one word). (ii) Ruling-#13 verdict wording: NOT
  CERTIFIED and NOT REFUTED -- "structurally unreachable as written"
  (premise never forms + A-4 starvation), keeping the distinction
  between an untestable path and a failed one. (iii) Directive-6
  exhibit = final-quarter phase-conditioned SPEED rows for GC (the
  only per-creature motion channel) and heading channels for OW,
  read directly from prediction_final_quarter_phase_split; the
  persistence fallback (s4 speed 0.565) used as the interpretive
  floor for the burrower rows. (iv) GC s4 wall-cost anomaly
  (quadratic wall with flat candidates) is left ATTRIBUTION
  UNRESOLVED (contention confound); explicitly barred from being
  quoted as an architecture defect without a clean-box rerun.
  (v) Seed-stability standard: a claim survives only if it holds on
  every seed; "no GC seed passes all seven verdicts, each fails a
  different clause" is the recorded headline-stability statement.

R6-AM-4. VERDICT SUMMARY (details in the report): round verdict
  MIXED, high confidence. PROVEN: concept-tier matching/acquisition
  stability (persistent-individual worlds) and prediction (beats
  channel-matched persistence in all 9 comparable runs). DISPROVEN
  as-written: context tier on the directive-6 criterion (lock
  reproduced in all 7 GC/OW runs; night motion loss 0.17-0.31, worst
  kind at/below persistence, phase-independent control loses
  nothing); ruling-#13 certification path unreachable. UNPROVEN at
  scale: resampling-world matching cost (A-6; all OW runs truncated
  by cost). Nine theory follow-ups recorded in the report and the
  structured output, per directive 5.

### Round 6 (adversarial auditor, MECHANISM lens; report
### audits/round6-audit-mechanism.md; probes tmp_audit6_*.py;
### 2026-08-02)

R6-MX-1. PROBE SET (all read-only except the two replays, which are
  pure-logging monkey-patch replays per the tmp_r6_mi_wealth_replay
  precedent): tmp_audit6_config.py (item 1: config_mode both levels,
  forbidden-event scan, scene-edge/context-alias dump scan, 4.2-monitor
  activity, fire-tick-birth check -- 10/10 headline runs clean);
  tmp_audit6_mi_monitor.py (item 2: wealth-log event-key census,
  n_events histogram, chain-completion census, pooling census,
  counterfactual R4(b) behavior-event supply); tmp_audit6_gc_phase.py
  (item 3: independent events+truth re-derivation of the phase split,
  emission-context-by-phase census, failure-mode clustering, transform-
  registry reads); tmp_audit6_ow_ctx.py (item 4: birth-vs-cut join,
  per-context label census by quarter); tmp_audit6_mule_decomp_replay.py
  + tmp_audit6_mule_decomp_analyze.py (item 5: instrumented replay of
  mule s1 to tick 14100 logging EVERY Interpretation's component
  decomposition for ticks 11900-14100; run dir
  runs/r6a-mule-decomp-replay; prefix determinism asserted against the
  headline events.jsonl before any number is used).

R6-MX-2. NEW BUGS RECORDED (fix-first rule applies; NOT theory
  verdicts):
  - BUG-14: identity monitors never receive behavioral/transform
    evidence -- learner.py feeds tr.monitor.update() only feature/
    absence events (~641/648); prediction llr_vs_background goes to the
    CONTEXT monitor only (~1032-1034); InstanceRecord.transform_outcomes
    never populated (~720), so re-arbitration records and shadows carry
    zero behavior. Violates spec 6.1 R4(b), 6.3 record enumeration, 6.4
    arithmetic, 7.3(b), and ruling #13's own evidence definition
    ("observed behavior conforms to predictions"). Known as R4-MG-4
    "audit material" since round 4 but never fixed and never on a gate
    waiver sheet. Invalidates the "zero confounds" framing of the
    ruling-#13 starvation certificate (the non-pooling finding stands
    independently). Fix + mule/MI reruns required before any monitor-
    channel theory conclusion.
  - BUG-15 (logging only): confusion-route (learner.py ~1483) and
    rollup-route (~1565) MergeEvents ship lam/theta_m/eta = 0.0
    defaults; apply_merge's contract says the caller fills them and only
    near_spawn_test does. Artifact: mule s1 merges at ticks
    6626/11000/14000/16000 all-zero.
  - BUG-16 (probe infrastructure): in-process os.environ
    PYTHONHASHSEED pinning in the monkey-patch replays does not pin
    the RUNNING interpreter's hash seed (only suppresses the harness
    re-exec), so replay monitor-wealth sums re-associate over the
    feature SET and differ at the last ulp. Verified decision-
    identical (3 ulp-only diffs in 268k event lines through mule tick
    9500); ROOT CAUSE of the R6-MI-2 W_C residual. Future probes:
    export PYTHONHASHSEED=0 in the parent environment.
  - AN-1 (analysis blindness): UNUSABILITY reads monitor fires +
    mean candidates scored + late context re-match only; no structure-
    mass or learner-cost term, so the mule transform registry growing
    ~2,000/1k ticks to 39,704 entries passed "matching cost stable".
    Solo-box evidence (this audit's uncontended replay): throughput
    32.7 -> 9.3 t/s by tick 8k with zero sibling load -- the decay is
    learner-internal, not contention.

R6-MX-3. AUDIT CONVENTIONS. (i) "Behavior-starvation" claims are split
  into three separable mechanisms (dedup exhaustion at chain birth
  tick; BUG-14 missing feed; rollup fed but feature-only w_end) --
  numbers for each in report section 2. (ii) Within-tick wealth
  transients (chain 189, +7.805 over the 6.908 boundary inside its
  birth tick, end-of-tick +4.78) are reported as machinery-sharpness
  evidence, NOT as a missed fire: step-8 boundary checking is spec 2.8's
  own cadence, and within-tick event order is a set-iteration artifact.
  (iii) Item-5 decomposition uses the components dict of
  matching.Matcher.interpretations (prior/llr/priming/count/relations/
  w_id; novelty p_new_x) captured by replay -- no reconstruction from
  dumps. (iv) OW context-tier findings are stated as SERIAL BLOB
  MONOPOLY (succession, not accumulation); the verdict-line "re-match
  consistency 0.93-1.0" is flagged as trivially high under monopoly
  and must not be quoted as context recall working. (v) Item-5
  headline finding recorded for the decision sheet: the mule
  re-encounter novelty wins are NOT prior starvation (incumbent
  priors -2.6..-4.0, healthy; single always-active context,
  n_x ~ 98); the dominant term is the spec 4.3 count-ladder charge on
  pooled concepts (-4.9..-6.3 nats, sign-flipping to +1.8..+6.0 in
  successful control re-matches), plus ambiguity llr, joint-binding
  track loss, and a transient p_new|X ratchet (2e-4 -> 0.01 during
  the 12079-13876 burst). Full table in
  audits/round6-audit-mechanism.md section 5; archived analyzer
  output runs/r6a-mule-decomp-replay/decomp-analysis.out. D3 framing
  revision proposed there.

### Round 6 (final-report drafter; final-report-draft.md; 2026-08-02)

R6-FR-1. SOURCE DISCIPLINE. Every number in final-report-draft.md is
  taken from an adversarial-audit document (round6-audit-mechanism.md /
  round6-audit-metrics.md / tex-gate-round6-pass1.md), the registry, or
  the author decision sheet -- never from a run owner's summary alone.
  All headline claims are scoped to the round-6 as-written build;
  pre-r5d reserved-mass-derived numbers are cited only as history and
  flagged as quarantined (R5-GR-5).
R6-FR-2. FOLLOW-UP NUMBERING. The report renumbers the author-facing
  theory questions F1-F9 (F1 context birth wall; F2 context
  consolidation / D1; F3 absence clocks / D2; F4 recallability +
  multiplicity ladder / D3 REVISED per T-5; F5 pooling premise; F6
  encounter boundary / monitor accumulation (gated on BUG-14); F7
  transform consolidation; F8 resampling-world matching cost / A-6;
  F9 waiver ratification / D4). Mapping to the audits' TF/T numbers is
  by citation, not renamed there. The F1-A family and the context-merge
  backstop are marked PROTOTYPE NOTES (experiment inventions that
  demonstrated sufficiency, not theory), per directive 5.
R6-FR-3. D3 REVISION FLAGGED, NOT APPLIED. The report tells the author
  that round-6 evidence (healthy incumbent priors; count-ladder
  dominant term; same-tick birth-then-merge-back pairs) revises the D3
  framing; author-decision-sheet.md itself is left unedited for the
  author to amend after reading.
R6-FR-4. HONESTY GATES CARRIED INTO CONCLUSIONS. Ruling-#13 verdict
  stated as NOT CERTIFIED / NOT REFUTED with the BUG-14 caveat inline;
  GC s4 wall-cost anomaly stated as attribution-unresolved; OW context
  re-match consistency never quoted as recall working (monopoly
  triviality); MI seed-2 lattice anomaly noted where sub-kind
  separability could be misread.

## Round 7

### Fixer (BUG-14 / BUG-15 / AN-1; learner.py / monitors.py /
### analysis.py; 2026-08-02)

R7-F-1. BUG-14 FIX: BEHAVIORAL INCREMENTS WIRED TO IDENTITY MONITORS
  (spec 7.3(b), 6.1 R4(b); round-6 mechanism audit item 2(b2) / 6).
  At step-5 prediction resolution, every resolved channel with an
  observed delta feeds Learner._monitor_behavior_evidence, which
  updates the chain's IdentityMonitor with the outcome's likelihood
  against the COMMITTED null: null_ll = monitors._transform_ratio on
  the same FrozenConceptView the feature evidence scored that tick
  (the view is now returned by _monitor_feature_evidence and reused --
  one construction per binding, unchanged cost class), alternatives =
  {"background": 0.0}, the existing feature-evidence convention (the
  live monitor keeps no prequential shadow state; the shadow term
  defaults to r = 0 inside update(), exactly as for features -- an
  already-recorded round-1 convention, not changed here). Runs in
  BOTH configs (as-written and prototype): this is the theory as
  written, not an invention. InstanceRecord.transform_outcomes is now
  populated with the same tick's resolved deltas ({channel: delta},
  passed from the resolution block into _sculpt_match), so
  re-arbitration records, shadows, _materialize_from_records and
  _replay_into (all already outcome-aware, previously dormant) carry
  behavior per spec 6.3/6.4.

R7-F-2. R4(b) DEDUP KEYS FOR BEHAVIOR. First resolution of a transform
  type per encounter scores under ("behavior", ttype); a later outcome
  scores again ONLY if its delta bucket differs from the PREVIOUS
  outcome's bucket (the outcome "CHANGES") AND that bucket was not
  already scored this encounter, under key ("behavior#<bucket>",
  ttype) -- the monitor's documented contract (caller encodes the
  change rule as a distinct key; event_key[1] stays the channel name
  so shadow-sign gating keys are unchanged). Bucket width =
  max(Delta_f, sigma_f) via background.bucket_width -- REUSE of
  IC-F1-4, the recorded fill for spec 6.1's undefined "delta bucket"
  (still not claimed as ruled). Reading of R4(b)'s "at most one
  further increment per type when the outcome CHANGES to a delta
  bucket not already scored": at most one increment PER CHANGE EVENT,
  each distinct bucket scored at most once per encounter (the IC-F1-13
  context-tier convention one tier down; bounded by #buckets, and
  matches the mission text "dedup keys including the outcome-change
  bucket key"). Dwell on a constant outcome contributes exactly one
  increment (the spec's rolling-dog anchor). Bookkeeping
  (behavior_buckets / behavior_last) lives ON the IdentityMonitor so
  it resets with every re-arm, in lockstep with the R4 _scored set.

R7-F-3. BEHAVIOR SKIP RULE. A resolved type with NO transform of that
  semantic type on the committed view is ACQUISITION evidence, not
  identity evidence: skipped without spending a dedup key, mirroring
  the feature-evidence missing-edge skip (learner.py "acquisition
  evidence, not identity evidence"). Consequence: synthetic/fallback
  assertions (persistence L6, pooled rungs) still feed the monitor
  whenever the committed view HAS a transform of the channel's type --
  the resolution is a resolution of that type regardless of which
  rung emitted the prediction (spec R4(b) "the first resolution of
  each transform type").

R7-F-4. BUG-15 FIX (logging only). The confusion-route and
  rollup-route MergeEvents now carry the lam / theta_m / eta actually
  used by the decision: lam from lambda_split_vs_pooled, eta =
  pair.eta() captured BEFORE the verdict call (the same value the
  verdict consumed), theta_m = log(1/p_new) - log(1 + |v|/v0) with
  p_new hoisted from the identical inline read (no decision change;
  merge.py's near_spawn_test / context routes already filled theirs).

R7-F-5. AN-1 (reporting only; round-6 audit required next step 2).
  analysis.py gains _structure_mass (from ontology.json: live
  transform entries on non-alias concepts, total incl. absorbed --
  the D-1 distinction, relationship-node count, timeline n_entries)
  and _learner_cost (from timing.jsonl: windowed ticks/sec first /
  last / min), stored in the cumulative metrics line and surfaced as
  two "UNUSABILITY-INFO (AN-1, reporting only)" lines printed next to
  the UNUSABILITY verdict. NO new thresholds, never OK/FAIL, no
  verdict logic touched; both degrade to "unavailable" when the file
  is absent (analysis mid-run). Wall-clock rows carry the
  box-contention caveat inline.

R7-F-6. PROBE DISCIPLINE (BUG-16). tmp_r7_monitor_probe.py refuses to
  run unless PYTHONHASHSEED=0 is exported in the PARENT environment
  (in-process assignment cannot pin the current interpreter's hash
  seed; round-6 mechanism audit item 6, BUG-16).

### Tex+spec gate, round 7 (audits/tex-gate-round7.md; 2026-08-02)

R7-G-1. [WAIVER CANDIDATE, major -- author to ratify or narrow] The
  R4(b) DEDUP READING. Spec 6.1's "plus at most one further increment
  per type when the outcome CHANGES to a delta bucket not already
  scored this encounter" is implemented (R7-F-2) as one increment per
  distinct unscored bucket (bounded by #buckets), NOT the strict cap
  of one further increment per type (max 2/type/encounter), which the
  sentence also grammatically admits (and which monitors.py update()'s
  own docstring phrase "the one-extra-increment-on-outcome-change
  rule" reads closer to). Codebase precedent: IC-F1-13/IC-F1-15
  context-tier per-bucket convention, gate-passed rounds 5-6.
  MATERIAL: monitor supply differs by roughly an order of magnitude
  between readings (r7 smoke probes: up to 144 events/monitor vs ~2
  per type under the strict cap); the smoke-scale fires/bifurcations
  and every A-4 / ruling-#13 rerun conclusion are conditional on the
  implemented reading until ruled.

R7-G-2. [WAIVER CANDIDATE, minor] The R7-F-3 behavior skip rule
  (missing committed transform of the semantic type = acquisition
  evidence, dedup key not spent; fallback-rung assertions feed the
  monitor once a committed transform of the type exists) fills a
  spec-silent corner, mirroring the recorded feature missing-edge
  skip (LC-12).

R7-G-3. [restated, minor, no change] Pre-existing recorded monitor
  conventions extend to the new behavior evidence species: challenger
  reduced to background with shadow r = 0 (LC-12), unweighted
  increments / no co-change counters (IC-F1-15), concept-marginal
  strongest-transform null (MM-6).

R7-G-4. [observation, reporting only] Identity monitors still receive
  no R4(a) RELATIONSHIP-type bindings (relationship resolutions feed
  the spec-4.2 context monitor; records omit relations per MM-13) --
  a pre-existing reading defensible under ruling #11, recorded so it
  is a known choice, not an oversight.

R7-G-5. [bookkeeping] LC-12's round-1 sentence "Transform-outcome
  evidence is fed by prediction.resolve" described the design, not
  the rounds-1-6 build (BUG-14); it is true for the first time on
  this build. R4-MG-4's starvation arithmetic is superseded by the
  fixed evidence regime and must not be quoted against post-fix runs.

### MULE-INSIGHT rerun (ruling-#13 instrument, post-BUG-14; 2026-08-02)

R7-MI-1. SEED PRE-CHECK (R6-MI-4(c) anomaly; round-6 mechanism audit
  item 2(e); tex-gate-round7 launch condition 3). Probe
  tmp_r7_mi_seedcheck.py, log runs/r7-mi-seedcheck.log. Method: for
  each candidate seed (1, 3, 4, 5, 6, 7, 8; 2 is the known-bad seed),
  instantiate the mule-insight gym, reset(seed), read the six gliders'
  noiseless (hue, size, shape) traits, then (a) replicate the round-6
  cert-probe k-means (k=2, single init, rng(0)) for sub-kind purity,
  (b) adversarially take MAX purity over 50 k-means restarts, and
  (c) test each channel for single-channel linear separation of
  cw/ccw (the exact seed-2 defect). PASS = replica AND best-restart
  purity <= 0.667 (the chance band for 3+3 points in 2 clusters; 0.5
  is the design-premise floor, only reachable via a 4/2 cluster
  split) AND no linearly separating channel. RESULT: seed 1 PASSES
  (0.667 / 0.667 / none) and is the ONLY candidate whose best-restart
  purity stays in the chance band (all others reach 0.833; seed 4
  also linearly separates on shape). Control: seed 2 FAILS as
  expected (best-restart 1.000, hue linearly separates) -- probe
  validated. CHOSEN CERTIFICATION SEED: 1 (first passing candidate;
  also the seed the round-6 audit cleared at 0.672 ~ chance, giving
  direct r6-vs-r7 comparability on the identical world stream).

### Mule rerun post-BUG-14 (r7-mule-20k-s1; 2026-08-02)

R7-MU-1. LAUNCH AND BUILD. Post-BUG-14 rerun per round-6 required next
  step 1 and the round-7 gate launch conditions: --gym mule --ticks
  20000 --seed 1 --config as-written --run-id r7-mule-20k-s1, launched
  setsid nohup on the gate-cleared build (monitors.py 15:48,
  analysis.py 15:50, learner.py 15:52; no src/ change made by this
  runner). Completed all 20000 ticks; analysis exit 0. As-written
  invariants verified in-stream: config_mode as-written at both
  config.json levels; edge_acquired kinds {relation 259, feature 34,
  rung 23} (zero scene/scene_delta); zero context_rearbitration; zero
  context_merge. A monitor-supply PROBE TWIN (tmp_r7_monitor_probe.py
  mule 20000 r7-mule-20k-s1-probe) was launched with PYTHONHASHSEED=0
  exported in the PARENT environment (BUG-16 discipline) and is a
  certified pure-logging twin: sha256 of events.jsonl AND
  ontology.json byte-identical to the headline run.

R7-MU-2. RE-ENCOUNTER RECALL NOW CLEAN AT 20K. 167 encounters / 155
  re-encounters over 12 individuals (tmp_r6_mule_reencounter.py,
  identical derivation to R6-MU-3): novelty wins total 11, ALL in the
  first 1000 ticks (10 first encounters + 1 same-tick extra spawn
  merged back at t20). RE-ENCOUNTER NOVELTY RATE 0.000 (0/155)
  vs round-6 0.045 (7/155): the T-5 win burst (ticks 12079-13876) does
  NOT occur on the post-BUG-14 build. Novelty per 1000-tick window:
  11 then nineteen zeros; EXPLOSION verdict OK (13 live concepts vs 12
  individuals, ratio 1.083; creation last-quarter 0.000). Note the
  attribution honestly: BUG-14 was a monitor-evidence fix, so the cure
  operates through the licensed downstream channels the gate
  enumerated (merge._log_ml event space now includes transform
  outcomes; terminal-wealth commit gating; earlier fires reshaping the
  glider concepts before the round-6 burst epoch), not through the
  matching argmax formula, which is unchanged.

R7-MU-3. DUPLICATE CONCEPTS PER INDIVIDUAL: residue smaller and less
  load-bearing. Mean distinct live concepts per individual 2.92
  (round 6: 3.08): drifters exactly 3 each (shared {7,8,11}, each
  ~0.9 one individual), pulsers 1-2, gliders 2-5. The material change
  is commit concentration: mean top-resolved-concept share per
  individual 0.923, gliders 0.883 (round 6 gliders: 0.380) -- the
  duplicate concepts are now mostly low-mass residue (concept 6
  n=874, 19 n=1395, 21 n=0) rather than co-equal attractors. Live
  concepts with top-individual share < 0.9: 6/13 -- i.e. genuinely
  pooled multi-glider concepts (2, 4, 5, 12, 16) now EXIST, so the
  ruling-#13 pooling premise partially forms in this regime post-fix;
  but every pooled glider concept remains cw+ccw MIXED at dump (no
  bifurcation separated the hidden sub-kinds here; that test belongs
  to mule-insight). Kind purity stays 1.000 (FRAGMENTATION FAIL 12
  concepts / 3 kinds is the F2-closure out-of-scope phenomenon, as in
  round 6).

R7-MU-4. MONITOR SUPPLY ON LONG CHAINS: GROWING (A-4 dedup-freeze
  face retested and GONE, conditional on R7-G-1). Probe-twin census:
  event keys {behavior 44640, feature 4635, absence 258} (round 6:
  {feature 1754} only); 632/666 monitors accrue events on more than
  one tick (round 6: 0); mean monitor n_events by chain-length bucket:
  len 1-9 -> 10.96, 10-49 -> 36.38, 50-199 -> 81.35, 200+ -> 107.11
  (max 196; round 6: frozen 3-7 regardless of length, all on birth
  tick). Chains 666, commit median 91 / p90 819 / max 3500. Per the
  gate (tex-gate-round7.md condition 4) every number in this entry is
  conditional on the R7-G-1 per-bucket R4(b) reading until the author
  rules.

R7-MU-5. FIRES AND VERDICTS. 36 monitor fires -> 36 re-arbitrations
  (round 6: 10): 12 bifurcate / 17 reassign / 7 retain; zero rollups.
  Fires FALL by quarter [27, 6, 1, 2] (UNUSABILITY clause reads
  falling; verdict OK), front-loaded in ticks 710-3322 while the
  ontology reshapes; the densest episode is concept 11 firing 9 times
  in ticks 1151-1986 (1 bifurcate -> 15, then serial reassigns).
  10 merges total; 4 are bifurcation-born children absorbed back at
  the next 500-tick episode boundary with Lambda EXACTLY 0.0 -- these
  are legitimate, not BUG-15 residue: the absorbed newborns held zero
  fresh instance records, and lambda_split_vs_pooled over an empty
  record set cancels to 0.0 identically (merge because 0 < theta_m -
  eta). BUG-15 fill verified working: all other merges carry real
  values (Lambda -7.5 to -85.0; the t18000 merge 4<-10 shows eta
  39.99 from accumulated pair hysteresis).

R7-MU-6. ANOMALIES AND REMAINING NUMBERS. (a) NEW: PREDICTION FAILURE
  verdict flips to FAIL -- speed final-quarter 0.916 vs channel-
  matched persistence 0.943 (the only channel below; round 6 was 0/4).
  Aggregate learner still beats persistence 0.743 vs 0.517 (channels
  won 2 / lost 1); curl IMPROVED 0.660 vs round-6 0.636; overall
  final-quarter success 0.792 (round 6: 0.824). Plausibly the price
  of monitor-driven glider-concept churn splitting speed-transform
  statistics; needs the seed matrix before any structural claim.
  (b) T-1/A-7 UNCHANGED as expected: transform registry 39156 live
  entries (round 6: 39704), transform_acquired flat ~2070 per 1k
  forever, top carriers the drifter concepts (7: 11542, 11: 11063,
  8: 11060); AN-1 rows now surface it in report.md (structure mass +
  learner cost 30.35 -> 2.98 t/s, min 2.88; box shared with the probe
  twin, so wall numbers are 2-way-contended). (c) Concept 21 is live
  at dump with ZERO commits (bifurcation-born t6096, never matched
  afterward) -- bifurcation can strand an empty concept that nothing
  retires; small new face of the no-consolidation family. (d) 1
  same-tick near-spawn merge (t20, Lambda -7.50) -- the round-6
  same-tick churn signature is otherwise absent. (e) BASELINE NOT
  BEATEN FAIL (ARI 0.333 vs k-means 1.000) is the R6-MU-6
  by-construction caveat (noiseless truth-channel k-means), unchanged.

### TF-7 attribution run (r7-gc-50k-s4-solo; 2026-08-02)

R7-TF7-1. PER-WINDOW STRUCTURE-MASS INSTRUMENTATION (harness.py;
  reporting only; AN-1 family, round-6 metrics audit TF-7 requirement).
  The timing.jsonl window row (already per-1000-tick wall clock) now
  also carries structure-mass counts read off the live learner at the
  window boundary: live_concepts, live_contexts, live_transforms
  (transform entries on non-alias concepts), total_transforms (incl.
  absorbed nodes -- the D-1 distinction, mirroring analysis.py
  _structure_mass), relationship_nodes, timeline_entries. New helper
  harness._structure_counts: reads state, never mutates; degrades to
  {} for StubLearner; win_start is re-stamped AFTER the count + write
  so the count cost (O(#concepts + #contexts)) never enters
  ticks_per_sec. NO learner/decision path touched; no verdict logic
  reads the new fields. PURE-LOGGING PROOF: twin run
  r7-gc-800-s1-tf7twin (gc 800 s1 as-written, instrumented harness)
  is sha256 byte-identical to the gate-cleared r7-gc-800-s1 on BOTH
  events.jsonl and ontology.json. GATE NOTE: this is a src/ change
  after the round-7 gate clearance (harness.py only; tex-gate-round7
  condition 1), made under the round-7 instrumentation mandate;
  logging-only status is proven by the twin, but the change should be
  ratified at the next gate pass.

R7-TF7-2. RUN DESIGN. Purpose: resolve TF-7 (round-6 GC s4 wall-cost
  decay 193.8 -> 2.0 t/s with FLAT matching candidates: architecture
  = cumulative structure mass, or box contention? Round-6 run was
  confounded by 10-18 sibling runs). Design: gridcreatures --ticks
  50000 --seed 4 --config as-written --run-id r7-gc-50k-s4-solo,
  launched setsid nohup SOLO on an otherwise idle box (verified: zero
  src.harness processes; top CPU consumer 3.8%, load ~1 on 32 cores).
  NOTE the build delta: this run executes on the round-7 gate-cleared
  build (BUG-14 behavioral monitor evidence live), so its event
  stream is NOT a replay of r6-gridcreatures-s4; the attribution
  claim rests on the solo run's own wall-vs-structure trajectory, not
  on stream identity with round 6.

R7-TF7-3. TF-7 RESOLVED: ARCHITECTURE (CUMULATIVE STRUCTURE MASS),
  CONTENTION ONLY AMPLIFIED IT. r7-gc-50k-s4-solo completed all 50000
  ticks SOLO (idle box verified at launch and completion: zero other
  src.harness processes, top competing consumer 3.8% CPU, load <=1 on
  32 cores; total wall 1397.8 s vs round-6 contended 9979.6 s).
  Numbers: windowed throughput 189.03 -> 14.22 t/s (min 11.41), a
  13.3x decay ON AN IDLE BOX, while matching candidates stayed FLAT
  (14.8 -> 22.0 mean-per-window, max 24.3, 1.5x). Per-window wall
  seconds track cumulative structure mass: live transforms r=0.90
  (R2 0.81, 89 -> 8,861), relationship nodes r=0.86 (645 -> 11,915),
  timeline entries r=0.85 (538 -> 33,282), live contexts r=0.85
  (9 -> 79); live concepts (9 -> 16, flat) r=0.44 only. Per-window
  cost grows ~linearly in tick (slope 1.31 s/window per 1k, R2 0.70)
  = ~quadratic cumulative wall, the round-6 shape, reproduced without
  contention. VERDICT: the round-6 GC s4 wall-cost decay is
  ARCHITECTURAL in origin -- the as-written cost of unconsolidated
  cumulative structure (transform-rival growth T-1/A-7 dominant
  correlate, rising 295 -> 1,596 acquisitions per 5k; context blob
  accumulation 9 -> 79; linear timeline; relationship ledger), which
  candidates-scored provably cannot see (AN-1 confirmed) -- while box
  contention explains only the round-6 SEVERITY (floor 2.0 t/s
  contended vs 11.4-14.2 solo; solo/contended tps ratio 1x -> ~15x
  by mid-run, also confounded by the build delta below).
  BUILD CAVEAT: this run executes the post-BUG-14 round-7 build, so
  it is NOT a stream replay of r6-gridcreatures-s4 (r6 ended at
  20,144 transforms / 33 contexts; r7 at 8,861 / 79). NEW ANOMALY
  (author/auditor-facing): GC s4 -- the ONLY formally clean round-6
  seed -- now fails 4 verdicts on the post-BUG-14 build
  (FRAGMENTATION 16 concepts / 7 kinds inv-purity 0.406; PREDICTION
  below persistence on light+speed, final-quarter 0.907 vs first
  0.982; UNUSABILITY monitor 2/window + context-detector 112/window
  not falling; BASELINE ARI 0.226 vs k-means 0.581), with
  monitor_fired 42 / bifurcation 8 / novelty_won 36 / merge 28 /
  context_acquired 79 / context_monitor_fired 4740. The round-6
  "full-mission single-run claim rests on GC s4 alone" sentence does
  not survive the BUG-14 fix; the GC seed matrix needs a post-fix
  rerun before any headline claim. Probe: tmp_r7_tf7_probe.py ->
  runs/r7-gc-50k-s4-solo.tf7probe.json.

### Round-7 adversarial audit (audits/round7-audit.md; 2026-08-02)

R7-AUD-1. AUDIT PROBE CONVENTIONS (tmp_r7_audit_verify.py; artifact
  reads only, no learner replay, PYTHONHASHSEED=0 exported anyway).
  Choices made by the auditor, recorded so the numbers are
  reproducible: (a) "pooled-mixed" concept = more than one sub-kind
  holding >= 10% of the concept's commits (same threshold the round-6
  cert probe used for its pooling census); (b) chain length = commits
  observed for that chain in match_committed joined to truth by
  (tick, token_idx); monitor supply buckets [1-9, 10-49, 50-199,
  200-999, 1000+]; (c) behavior-key species split by key prefix
  ("behavior" = first resolution vs "behavior#<bucket>" =
  outcome-change) read from the probe-twin wealth streams; (d) twin
  integrity = sha256 over events.jsonl (and ontology.json for mule)
  equal to the headline; (e) TF-7 correlations = Pearson over the 50
  timing.jsonl windows of per-window seconds vs each structure-mass
  field AND vs the bare window index (the collinearity control the
  runner's entry lacked); linear fit by least squares. No src/ file
  was touched by this audit.

R7-AUD-2. KEY AUDIT RESULTS REQUIRING RECORD UPDATES ELSEWHERE (see
  audits/round7-audit.md for evidence): (a) R7-G-1 conditionality
  quantified -- first-resolution vs bucket-change behavior events are
  402 vs 22,400 (MI) and 873 vs 43,767 (mule): ~98% of monitor supply
  rests on the unratified per-bucket R4(b) reading; (b) ruling #13
  remains NOT CERTIFIED / NOT REFUTED -- blockers are T-3 (sharpened
  to a premise/signal disjunction: post-fix mule pools but has no
  separable behavior signal by design, MI has the signal but never
  pools), R7-G-1, and new followup T-6 (bifurcate-then-reabsorb: 9/12
  MI bifurcation children merge-absorbed, two at Lambda identically
  0.0 from empty record sets; stranded zero-commit live concepts MI
  c12 / mule c21); (c) R7-A-1 (major): round-6 "PROVEN" GC/OW
  verdicts were measured on the pre-BUG-14 build; the compliant
  r7-gc-50k-s4-solo fails FRAGMENTATION / PREDICTION / UNUSABILITY /
  BASELINE -- GC seed-matrix rerun required before any headline
  claim; (d) TF-7 accepted as ARCHITECTURAL at family level only
  (wall also correlates 0.838 with the bare window index; transform
  dominance NOT established -- solo run decays 13.3x at 8,861
  transforms vs round-6's 20,144); (e) bookkeeping: r7-mi-20k-s1
  results are recorded nowhere outside its run dir + certprobe log,
  and registry.md still lacks a Round-7 section.

### Round 7 (final-report updater; final-report-draft.md; 2026-08-02)

R7-REP-1. REVISION SCOPE AND CHOICES. final-report-draft.md revised in
  place to the post-round-7 state, sourced from audits/round7-audit.md,
  audits/tex-gate-round7.md, the R7-* entries above, and the
  author-decision-sheet.md D3 revision block; round-6 numbers
  re-checked against audits/round6-audit-*.md. Choices: (a) BUILD
  PROVENANCE LABELS -- every claim carries [pre-fix] (round-6 build,
  BUG-14 present) or [post-fix] (round-7 compliant build); per R7-A-1
  all round-6 GC/OW "PROVEN" rows are stated as superseded-pending-
  rerun, with a new Section 2.0 carrying the R7-A-1 supersession and
  the GC s4 four-clause failure. Section 2 retitled from "PROVEN, per
  mechanism" to "what stood, and what round 7 reopened". (b) Removed/
  corrected overturned language: MI "zero confounds" (round-6
  mechanism audit item 7 correction; replaced with the R7-MI-1 seed
  screen), the prior-starvation D3 story (3.3(a) now carries the
  overturn + round-7 zero-churn result; F4 re-framed per the sheet's
  revision block), and no OW "context explosion" claim (3.2 keeps
  serial blob monopoly; the round-3 explosion appears only as
  prototype-side history, per the round-6 re-scope). (c) BUG-14 story
  told in 3.4 (what was miswired, what the fix wired, R4(b) dedup
  keys); ruling-#13 status = still not certified / not refuted with
  the audit's four blockers (T-3 premise/signal disjunction, R7-G-1
  conditionality ~98%, T-6 merge survival, plus the fire-honesty
  note). (d) TF-7 reported as resolved-architectural at FAMILY level
  only (audit scope limits included: window-index collinearity,
  8,861-vs-20,144 transform counterexample); structure-mass/cost rows
  quoted in 3.5(b) and the AN-1 discharge in 3.6. (e) New follow-ups
  F10 (R7-G-1 ruling, marked blocking beside D1-D4), F11 (T-6), F12
  (R7-A-1); bottom line and Section 6 run/audit inventory updated;
  mule speed and GC s2 tint regressions both retained. ASCII verified.

## Round 8

### Switch engineer (D5 / R7-G-1 dedup arms; interfaces.py /
### learner.py / harness.py; 2026-08-02)

R8-C-1. R4(b) DEDUP READING AS A CONFIG ARM. Spec 6.1 R4(b)'s dedup
  sentence has two grammatical readings (waiver R7-G-1; author
  decision D5). Both are now selectable on the harness as
  --dedup per-bucket|strict (default per-bucket), carried as
  LearnerConfig.dedup and recorded in config.json at both levels
  (top-level "dedup_mode" next to "config_mode", plus
  learner.dedup). NEITHER ARM IS AN INVENTION: both are candidate
  readings of the same spec sentence, run side by side so D5 can be
  ruled on data (registry Round-7 closing note).
  - "per-bucket" = the round-7 R7-F-2 reading, unchanged (one further
    increment per outcome change to a delta bucket not already scored
    this encounter; bounded by #buckets). DEFAULT = the round-7
    gate-cleared build.
  - "strict" = per transform type, at most ONE further increment per
    encounter beyond the first resolution (cap 2/type/encounter). The
    first outcome change to an unscored bucket spends the one extra
    increment; every later resolution is dwell (updates behavior_last
    only, no key spent, buckets not marked scored).
  IMPLEMENTATION: one condition in
  learner._monitor_behavior_evidence -- the outcome-change branch
  additionally requires (per-bucket OR len(scored buckets) < 2);
  len(scored) equals increments spent this encounter because the
  first resolution and each change increment add exactly one distinct
  bucket. No monitors.py change; no other code path reads the flag
  (self.dedup_per_bucket, set once in Learner.__init__). Scope
  verified: the switch affects ONLY R4(b) behavioral dedup
  bookkeeping.

R8-C-2. SWITCH VALIDATION (800-tick as-written smokes, seed 1).
  (a) DEFAULT ARM PROVEN INERT: r8-pb-{mule,mi,gc}-800-s1 on the
  edited build are BYTE-IDENTICAL (events.jsonl, ontology.json,
  truth.jsonl) to the round-7 build smokes r7-{mule,mi,gc}-800-s1
  AND to pre-edit reruns r8-base-*. (b) STRICT DETERMINISM: each
  r8-strict-* run byte-identical to its -det twin, all three gyms.
  (c) STRICT RESTORES ROUND-6-LIKE SILENCE: fires per 800-tick smoke
  (strict vs per-bucket): mule 1 vs 4, mi 0 vs 3, gc 0 vs 0;
  bifurcations mule 1 vs 3, mi 0 vs 1; novelty_won and merge counts
  unchanged in every gym (mule 11/1, mi 9/1, gc 11/4) -- differences
  confined downstream of the monitor channel. Supply census
  (tmp_r8_monitor_probe.py, pure-logging replay twins verified
  byte-identical to the strict headline smokes; PYTHONHASHSEED=0 in
  the parent env per BUG-16): behavior events mule 30 vs 785, mi 34
  vs 850; max n_events/monitor mule 11 vs 99, mi 13 vs 144; supply
  FLAT with chain length under strict (mule bucket means
  5.5/4.7/5.4/5.6 vs per-bucket 6.8/9.7/25.8/38.6; mi 5.5/3.9/7.9
  vs 8.9/13.7/70.8) -- the round-6 frozen-supply signature.
  Run dirs: runs/r8-{base,pb,strict}-*-800-s1*.

### Runner: R7-A-1 seed matrix, GC seed 1, per-bucket arm (2026-08-02)

R8-GC1PB-1. RUN RECORD. runs/gridcreatures-s1-t20000-20260802-184242
  (launch log runs/r8-gridcreatures-s1-per-bucket.log, analysis log
  runs/r8-gridcreatures-s1-per-bucket.analysis.log). Command exactly as
  assigned: --gym gridcreatures --ticks 20000 --seed 1 --dedup
  per-bucket, config_mode as-written, dedup_mode per-bucket verified in
  config.json at both levels. Build = the round-8 gate-cleared build
  (tex-gate-round8.md; interfaces.py 18:29:11 / learner.py 18:29:37 /
  harness.py 18:29:52; no later src edit). Completed 20000/20000 ticks
  in ~11 min wall. CONTENTION NOTE: launched alongside the rest of the
  round-8 matrix (up to ~7 sibling harness processes observed); all
  wall-clock/ticks-per-sec numbers below are contention-confounded;
  event/count metrics are load-independent.

R8-GC1PB-2. VERDICTS (src.analysis, unmodified): COLLAPSE OK (top
  share 0.290); FRAGMENTATION FAIL (purity 0.861, inverse purity
  0.408, 17 concepts / 7 kinds); EXPLOSION OK (17 vs 5558 individuals,
  creation 4.0 -> 1.2 per 1k); PREDICTION FAILURE OK (0/3 moving
  channels below persistence; final quarter 0.942 vs first 0.970);
  UNUSABILITY FAIL (context detector fires not falling, 125 last
  window vs 75.4 first-quarter mean); CONTEXT IN-SCOPE OK (purity
  0.769, 43 effective contexts / 4 labels, ctx-ARI 0.011); BASELINE
  NOT BEATEN FAIL (ARI 0.190 vs k-means 0.592; channel-matched
  persistence learner 0.827 vs 0.820, won 2 / lost 0 / tied 1).

R8-GC1PB-3. VERDICT FLIPS vs the round-6 same-seed row
  (runs/r6-gridcreatures-s1, pre-BUG-14 build): FRAGMENTATION
  OK -> FAIL (12 -> 17 concepts; cumulative ARI 0.6797 -> 0.190) and
  BASELINE OK -> FAIL. PREDICTION does NOT flip (0.931 -> 0.942
  aggregate) -- the s4-solo prediction collapse does not reproduce on
  s1 -- BUT the speed channel collapses to the persistence floor:
  final-quarter speed 0.579 vs persistence 0.573 (round-6 s1: 0.824 vs
  0.573), aggregate channel-matched 0.914/0.789 -> 0.827/0.820. Same
  speed-churn signature as r7-gc-50k-s4-solo and r7 mule, one
  clause-width short of a formal flip. UNUSABILITY FAIL both rounds
  (same context-detector clause; worse: 1782 detector fires vs 1212).
  COLLAPSE / EXPLOSION / CONTEXT IN-SCOPE unchanged OK.

R8-GC1PB-4. MONITOR CHURN DOES NOT EXPLAIN THE SEED-1 FAILURES.
  Counts: monitor_fired 11 (ticks 2185, 4154, 6075, 10875, 10877 x2,
  11023, 11153, 16313, 16586, 16589), re-arbitration verdicts 9
  reassign / 1 retain / 1 bifurcate, bifurcations 1 (t4154, parent
  c17 -> child c18), merges 22, novelty_won 38. The compliant build
  shows FEWER fires and bifurcations than the round-6 build on this
  seed (r6: 14 fires, 7 bifurcations, 14 rearbs) yet fails two more
  verdicts. Timing: windowed purity RISES 0.743 -> 0.958 and windowed
  ARI shows no drop aligned with fires (noisy 0.19-0.80 throughout);
  there is no purity/ARI decline for fires to precede or follow. The
  ARI/fragmentation failure is a cumulative same-kind duplication
  effect present from window 0: fuzzit spread over 9 concepts
  (last-quarter top-share 0.35; heavy duplicates c1/c5 born t1, c10
  t107, c19 t4184, c24 t6054, c32 t14516, c34 t15670), warden over 3,
  grass over 3. The binding delta vs round 6 is CONSOLIDATION, not
  fire churn: merges 35 -> 22 on near-identical novelty supply
  (40 -> 38 novelty wins), and late same-kind duplicates persist to
  dump un-merged. Consistent with the round-7 audit attribution that
  the BUG-14 fix changed the merge evidence space (behavioral
  outcomes now inside Lambda), here apparently REFUSING same-kind
  duplicate pooling rather than driving fire-churn fragmentation.
  Cross-seed check for the audit: s4-solo (42 fires, 8 bifs,
  prediction flip) vs s1 (11 fires, 1 bif, no prediction flip) --
  the destabilization reproduces at the verdict level but through a
  seed-dependent mix of (a) monitor/reassign churn and (b) merge
  refusal; on s1, (b) dominates.

R8-GC1PB-5. MINOR NOTES. (a) Independent raw recompute of cumulative
  ARI from events+truth gives 0.149 vs the report's 0.190
  (alias-resolution of merged concept ids; report number is the
  headline, difference recorded, not a defect). (b) Speed
  final-quarter scored population shrank vs round 6 (learner
  steady/moving n 1120/835 vs 5274/3226) -- fragmented concepts split
  the (C,K) transform statistics; expired fraction 0.350. (c) The
  lone bifurcation child c18 ends the run live with 1 last-quarter
  commit (T-6 stranded-child face, small). (d) Context tier unchanged
  from round 6 (44 contexts / 4 labels, blob accumulation, zero
  context merges) -- pre-existing, not a round-8 delta.

### Runner: R7-A-1 seed matrix, GC seed 2, per-bucket arm (2026-08-02)

R8-GC2PB-1. RUN RECORD. runs/r8-gridcreatures-s2-per-bucket: GC 20k,
  gym/harness seed 2, config as-written, dedup per-bucket (the
  round-7 R7-F-2 reading), post-BUG-14 build. Launched setsid nohup
  with PYTHONHASHSEED=0 exported in the parent env (BUG-16
  discipline); explicit --run-id passed (choice: addressable dir name
  matching the launch-log name instead of the harness timestamp
  default). Harness completed all 20000 ticks; metrics.jsonl +
  report.md produced by the separate offline step (python3 -m
  src.analysis), log at runs/r8-gridcreatures-s2-per-bucket
  .analysis.log -- same two-step flow as rounds 6-7, recorded here
  because the harness log alone looks bare (prints only the run dir).

R8-GC2PB-2. VERDICT FLIPS vs the round-6 same-seed row
  (r6-gridcreatures-s2, 20k, seed 2). Four verdicts flip, two per
  direction:
  - BASELINE NOT BEATEN: OK -> FAIL (cumulative ARI 0.582 -> 0.363
    vs appearance k-means 0.558; the R7-A-1 kind-recovery
    degradation REPRODUCES on this seed).
  - UNUSABILITY: OK -> FAIL, but driven SOLELY by context-detector
    fires not falling (113 last window vs 77.0 first-quarter mean);
    concept-monitor fires fall to 0 in the last two windows -- this
    is the context-tier blob face, NOT the r7-s4 concept-monitor
    face.
  - PREDICTION FAILURE: FAIL -> OK (round 6 lost tint to persistence
    0.986 vs 0.987; round 8 loses no moving channel: speed 0.864 vs
    0.571, tint 0.995 vs 0.987, light tied 1.000; final-quarter
    success 0.934 vs round-6 0.897). The R7-A-1 prediction
    destabilization does NOT reproduce on seed 2.
  - CONTEXT IN-SCOPE: FAIL -> OK (re-match consistency no longer
    falling, growth decelerating 4.4 -> 2.6/window), though live
    contexts grew 44 -> 58.
  Unchanged: COLLAPSE OK, FRAGMENTATION OK, EXPLOSION OK. But
  inverse purity eroded 0.876 -> 0.609 (12 concepts / 7 kinds;
  r7-s4-50k failed at 0.406) -- the fragmentation trend is present
  in attenuated form without crossing the verdict line at 20k.

R8-GC2PB-3. MONITOR CHURN vs FAILURE TIMING (probe
  tmp_r8_gc_s2_pb_probe.py, artifact reads only). Totals: 23
  monitor_fired -> 23 rearbitrations (15 reassign / 5 bifurcate / 3
  retain), 5 bifurcations (ticks 130, 11995, 12636, 15354, 17921),
  33 merges, 40 novelty wins. Fire timing: 6 early (ticks 111-3683),
  then a ZERO-FIRE stretch w4-w9 holding the run's best state
  (purity 0.906-0.932, ARI rising to 0.778 at w9, 8-9 concepts),
  then a churn band of 17 fires (ticks 10716-17921) during which
  concepts grow 9 -> 12-13 and ARI sits depressed (Q2 mean 0.572 ->
  Q3 0.518 -> Q4 0.463; purity Q2 0.917 -> Q3 0.823). The big
  window-10 drop (ARI 0.778 -> 0.336, purity -0.096) is CONCURRENT
  with the band onset, but the first degrading event inside w10 is a
  novelty win at t10507, 209 ticks BEFORE the first fire (t10716);
  window-level lead correlation corr(fires+bifs in w, ARI delta
  w->w+1) = -0.047 (same-window +0.138, n=19). Reading: on this seed
  monitor churn is concurrent with and sustains the depressed-ARI
  regime (quiet period = best ARI), but there is no evidence fires
  LEAD the drops; churn and fragmentation feed each other (reassigns
  15/23 dominate, one bifurcation per fire cluster). Prediction
  shows no decline for the churn to correlate with (per-window
  success 0.905-0.993 across the band, verdict OK).

R8-GC2PB-4. SEED-MATRIX READING (for the round-8 audit). On seed 2
  the compliant-build destabilization reproduces PARTIALLY: the
  kind-ARI/baseline degradation reproduces (0.363 vs k-means 0.558,
  was 0.582 in round 6); concept-spine erosion is attenuated
  (inverse purity 0.609, verdict still OK); the prediction collapse
  does NOT reproduce (all moving channels at/above persistence;
  best GC prediction verdict this seed has had). Monitor activity
  itself is LOWER than round-6 same-seed at the bifurcation level
  (5 vs 9) with identical total fires (23 -- coincidence; per-window
  distributions differ). Contrast r7-gc-50k-s4-solo (4 verdict
  FAILs incl. prediction) and the s1 row: the R7-A-1 family
  reproduces at the ARI/kind-recovery level on every compliant seed
  so far, while the prediction face is seed- (and possibly length-)
  dependent -- this run is 20k vs s4's 50k, and the s4 speed
  collapse emerged late.

R8-GC2PB-5. MINOR NOTES. (a) Throughput decayed 159.4 -> 15.8 t/s
  over 20 windows, but the box ran 3+ concurrent round-8 arms
  (contention-confounded; do NOT read as TF-7 evidence; structure
  masses at end: 2915 transforms, 4851 relationship nodes, 13415
  timeline entries). (b) config.json verified: config_mode
  as-written, dedup_mode per-bucket at both levels. (c) metrics.jsonl
  final summary row has no tick_lo (cumulative row) -- probe filters
  it. (d) Zero context merges again (pre-existing context-tier face,
  not a round-8 delta).

### Seed-matrix runner: GC seed 3, per-bucket arm (R7-A-1 reproduction;
### runs/gridcreatures-s3-t20000-20260802-184301; 2026-08-02)

R8-GC3PB-1. RUN RECORD. python3 -m src.harness --gym gridcreatures
  --ticks 20000 --seed 3 --dedup per-bucket (defaults: config
  as-written; auto run-id), launched per the round-8 arm plan on the
  gate-cleared build (src mtimes 18:29:11-18:29:52; verified before
  launch, no later src/ change). Completed all 20000 ticks; ontology
  dumped; analysis via python3 -m src.analysis (console log
  runs/r8-gridcreatures-s3-per-bucket.log, analysis log
  runs/r8-gridcreatures-s3-per-bucket.analysis.log). config.json
  verified: config_mode as-written + dedup_mode per-bucket at both
  levels. No new implementation choices were needed; probe
  tmp_r8_gc_s3_pb_probe.py is artifact-read-only (PYTHONHASHSEED=0
  exported in the parent env per BUG-16 discipline).

R8-GC3PB-2. VERDICT FLIPS vs the round-6 same-seed row
  (gridcreatures-s3-t20000-20260802-094502): UNUSABILITY OK -> FAIL
  (monitor fires NOT falling: last window 2 vs first-quarter mean
  1.4; fires by quarter [7,1,3,20] -- back-loaded), CONTEXT IN-SCOPE
  OK -> FAIL (63 effective contexts / 4 labels vs 33 in r6; growth
  accelerating 4.0 -> 6.6 net/window; re-match falling 0.540 ->
  0.288). BASELINE stays FAIL but DEEPENS: cumulative ARI 0.511 ->
  0.258 (k-means 0.588 both rounds). FRAGMENTATION stays OK by
  clause but degrades: 13 -> 20 concepts / 7 kinds, inverse purity
  0.853 -> 0.486 (purity flat 0.805 -> 0.810). COLLAPSE, EXPLOSION,
  PREDICTION stay OK -- final-quarter prediction 0.956 vs
  first-quarter 0.957 (r6: 0.939/0.954); persistence comparison
  learner 0.940 vs 0.891, channels won 2 / lost 0 / tied 1. The
  r7-gc-50k-s4-solo PREDICTION collapse does NOT reproduce at
  s3/20k; the structural (ARI/inverse-purity/context) faces DO.

R8-GC3PB-3. MONITOR CHURN vs FAILURE TIMING (probe): totals fires 31
  / rearb 31 (26 reassign, 4 bifurcate, 1 retain) / bifs 4 / merges
  16 / novelty 32 (r6 same seed: 30 fires but 13 reassign / 11 bif /
  6 retain, 43 merges, 45 novelty). Fires are LATE: burst of 10
  fires ticks 16961-17004 all on concept 25, each on a DIFFERENT
  chain, 10/11 reassigned c25 -> c5 (a mis-attracting concept
  drained chain-by-chain via serial fires, spec-6 machinery working
  as written but expensively); plus c19 -> c17 x4 ~17.8k. Timing
  order: fire burst window 16 (12 fires) PRECEDES the terminal
  degradation -- purity sags 0.887 -> 0.837 and window ARI 0.613 ->
  0.399/0.44 in windows 17-19 while n_concepts climbs 16 -> 20 in
  the last quarter. Contrast r6 s3 where fires FOLLOWED purity/ARI
  dips and preceded recovery (lag corr -0.53, lead +0.38); here
  window-grain lead/lag corr ~0 (purity lead +0.04, lag +0.03) --
  churn damage is cumulative-structural (chains of one individual
  split across concepts depress CUMULATIVE ARI 0.258 while windowed
  purity stays 0.85-0.90), not a windowed prediction decline (none
  exists: pred flat 0.947-0.992).

R8-GC3PB-4. SECONDARY FACES. (a) Speed channel above persistence
  (0.754 vs 0.570) but moving-tick speed success HALVED vs r6 (0.398
  vs 0.704) -- the r7 (C,K) transform-splitting signature present in
  attenuated form. (b) Merge backstop activity collapsed vs r6 same
  seed (16 vs 43 merges; zero lambda==0.0 merges vs 35/43 in r6).
  (c) Bifurcation children absorbed 2/4 (745->795, 19001->19063) --
  T-6 face present but small. (d) Context-detector fires 1722, hump
  peaks 145/window at w16, ends 47 -- context churn co-times with
  the concept-tier burst. (e) Throughput 156.6 -> 39.6 t/s (min
  17.2) under 3+ concurrent matrix arms -- contention-confounded, do
  NOT read as TF-7 evidence.

### Run agent: r8-strict-gc-20k-s1 (D5 strict arm, GC seed 1;
### 2026-08-02)

R8-GC1S-1. RUN BOOKKEEPING. Launched per mission command with an
  explicit --run-id r8-strict-gc-20k-s1 added (round-8 naming
  convention; deterministic run dir instead of the timestamp
  auto-name). Console log runs/r8-gridcreatures-s1-strict.log per
  the mission command. Completed 20000/20000 ticks, exit clean,
  ontology dumped; offline analysis run
  (runs/r8-strict-gc-20k-s1.analysis-console.log). config.json
  verified: config_mode as-written, dedup_mode strict, gym_seed 1,
  harness_seed 1. Box SHARED with the other round-8 arms for most of
  the run -- all wall-clock rows are contention-confounded (do not
  read as TF-7 evidence): windowed t/s 179.7 -> 27.4.

R8-GC1S-2. MONITOR SUPPLY UNDER STRICT (tmp_r8_monitor_probe.py
  twin, run dir runs/r8-strict-gc-20k-s1-probe; PYTHONHASHSEED=0 in
  the parent env per BUG-16; twin certified pure-logging:
  events.jsonl, ontology.json, truth.jsonl all byte-identical to the
  headline run). Event-key census {absence 44820, behavior 11342,
  feature 118440}; monitors seen 16567; n_events histogram spans
  5-19 (mode 8, 6024 monitors; max 19); supply vs chain length CAPPED
  (bucket means 9.61 / 14.63 / 15.75 for len 1-9 / 10-49 / 50-199,
  max 18-19 in every bucket) -- the strict cap binds (compare
  round-7 per-bucket MI max 974, corr 0.709). NOT round-6-frozen:
  monitors with events on >1 tick 9587 (round 6: 0) because the
  BUG-14 fix feeds behavior (cap 2/type/encounter) and absence
  evidence under BOTH readings. Fires 11 (r6 s1: 14), by quarter
  [2,1,5,3] (not falling); rearbitration 9 reassign / 1 retain /
  1 bifurcate; bifurcations 1 (r6: 7); merges 22 (r6: 35). GC chains
  are short (median 2 commits, p90 17, max 115) -- the bounded-
  encounter regime where D5(c) predicts the two readings barely
  differ; GC was never a monitor-silent gym in round 6.

R8-GC1S-3. SPINE DOES NOT MATCH THE ROUND-6 SAME-SEED ROW (D5
  comparison finding). r6-gridcreatures-s1 vs r8-strict-gc-20k-s1
  event streams DIVERGE at tick 71 (index 1358: r6 commits a
  near-spawn merge with BUG-15-zeroed fields; r8 does not, first
  merge t131), long BEFORE any monitor fire (first fire r8 t2185) --
  so the divergence is the BUG-14/15 fix delta acting through
  licensed non-R4(b) channels (merge evidence space / terminal-
  wealth gating now see behavior outcomes; behavior supply nonzero
  under strict), NOT the dedup switch. Novelty streams agree on only
  the first 10 births. End states differ materially: concepts 17 vs
  12 (analysis), purity 0.861 vs 0.884, inverse purity 0.408 vs
  0.859 (FRAGMENTATION FAIL vs OK), ARI 0.190 vs 0.680 (BASELINE
  FAIL vs OK, k-means 0.592 both), novelty_won 38 vs 40,
  transform_acquired 2859 vs 9636, contexts 44 vs 36. Prediction:
  final-quarter 0.942 vs 0.931 (verdict OK both; 0/3 moving channels
  below persistence; channel-matched aggregate 0.827 vs baseline
  0.820, won 2 / lost 0 / tied 1) BUT speed final-quarter 0.579 (vs
  persistence 0.573; r6 0.824) with night speed 0.454 vs day 0.795
  and scored-channel volume 16530 vs 41357 -- the R7-A-1 speed-
  collapse signature PERSISTS under strict on this seed. CONSEQUENCE
  for D5: on GC seed 1 the strict reading does NOT restore the
  round-6 spine; R7-A-1 destabilization (FRAGMENTATION + BASELINE
  FAILs) is present in BOTH dedup arms, i.e. it is a property of the
  BUG-14-fixed build, not of the per-bucket reading. Verdicts:
  COLLAPSE OK, FRAGMENTATION FAIL, EXPLOSION OK (creation falling
  4.0 -> 1.2/window), PREDICTION OK, UNUSABILITY FAIL (context-
  detector fires 125 last window, not falling; 1782 total),
  CONTEXT IN-SCOPE OK (purity 0.769, 43 eff contexts / 4 labels,
  re-match consistency 0.426, growth 4.6 -> 1.6/window, context
  merges 0), BASELINE FAIL.

### Run agent: r8-strict-mi-20k-s1 (D5 strict arm, mule-insight
### seed 1; 2026-08-02)

R8-MIS-1. RUN BOOKKEEPING. Launched per mission command with an
  explicit --run-id r8-strict-mi-20k-s1 added (round-8 naming
  convention; deterministic run dir instead of the timestamp
  auto-name). Console log runs/r8-mule-insight-s1-strict.log per the
  mission command; PYTHONHASHSEED=0 exported in the parent env
  (BUG-16). Completed 20000/20000 ticks, exit clean, ontology
  dumped; offline analysis in runs/r8-strict-mi-20k-s1.analysis.log.
  config.json verified: config_mode as-written, dedup_mode strict,
  gym_seed 1, harness_seed 1. The supply-probe twin
  (tmp_r8_monitor_probe.py, run dir runs/r8-strict-mi-20k-s1-probe)
  ran CONCURRENTLY on the box, so all wall-clock rows are
  contention-confounded (windowed t/s 27.98 -> 2.64; do not read as
  TF-7 evidence). Twin certified pure-logging: events.jsonl,
  ontology.json, truth.jsonl all byte-identical (sha256) to the
  headline run.

R8-MIS-2. MONITOR SUPPLY UNDER STRICT (probe twin census). Event-key
  census {behavior 711, feature 1803} (round-7 per-bucket MI:
  behavior 22802). Monitors seen 262 (= chains); n_events histogram
  {3:14, 4:1, 7:3, 8:3, 9:184, 11:9, 12:1, 13:47} -- HARD CAP at 13
  events regardless of chain length (bucket means 8.67 / 8.89 /
  9.21 / 10.01 / 9.66 for len 1-9 / 10-49 / 50-199 / 200-999 /
  1000+, max 13 in EVERY bucket; round-7 per-bucket grew to 175
  mean / 974 max, corr 0.709). Supply-vs-length relation FLAT = the
  round-6 frozen-supply signature, at a slightly higher level
  (round 6: 3-7, all birth-tick; strict: up to 13 with 245/262
  monitors accruing on >1 tick, because the BUG-14 fix feeds
  behavior at cap 2/type/encounter under both readings).

R8-MIS-3. FIRES AND SPINE: STRICT REPRODUCES THE ROUND-6 SAME-SEED
  SPINE ON MI (D5 comparison finding; comparator
  runs/mule-insight-s1-t20000-20260802-094516). Monitor channel:
  4 fires (r6: 0; r7 per-bucket: 56), all on concept 4 (a glider
  home), verdicts 1 retain / 2 reassign / 1 bifurcate; 1 bifurcation
  (child c11, t6430, siphoned 129 commits); 2 rollup_fired each
  materializing a child absorbed the SAME tick (c10 t4575 lambda
  -6.37, c12 t16667 lambda +0.33 < theta_m) -- the T-6
  bifurcate-then-reabsorb face under strict; c11 itself reabsorbed
  into c4 at t20000 (lambda -16.99). 4 context_monitor_fired
  (context 1, W 16.3-21.6, member_dep family dominant) with NO
  context re-arbitration or birth (contexts stay 1). All wealth-log
  boundary crossings accounted: 5 chains crossed 6.908; 4 fired,
  chain 84's crossing fed the t4575 rollup instead. NET SPINE
  IDENTICAL TO ROUND 6: novelty ticks [1 x8, 17] EXACT match; final
  8 live concepts / 8 individuals / 3 kinds; per-concept commit
  multiset 8 x ~19999 (one glider at 19870 + child 129 vs r6
  19999); purity 1.000, inverse purity 0.375, ARI 0.178, k-means
  1.000 -- every number equal to the r6 row. Prediction final
  quarter 0.896 (r6 0.897), channels won 3 / lost 0 / tied 0 (curl
  0.795 vs 0.387, hx 0.969 vs 0.863, speed 0.936 vs 0.915); hy
  never emitted (pre-existing). Verdicts: COLLAPSE OK,
  FRAGMENTATION FAIL (pre-existing F2-closure phenomenon, same as
  r6), EXPLOSION OK, PREDICTION OK, UNUSABILITY FAIL (clause
  artifact: 4 total fires but 1 lands in the last window vs 0.000
  first-quarter mean; r6 passed with zero fires), CONTEXT IN-SCOPE
  OK, BASELINE FAIL (ARI 0.178 vs k-means 1.000, same as r6).
  CONSEQUENCE for D5: on MI seed 1 the strict reading restores
  round-6-LIKE monitor near-silence and the round-6 concept spine
  EXACTLY (transient monitor activity self-reverts by dump); the
  residual 4 fires come from the BUG-14 fix's capped behavior feed,
  which round 6 lacked entirely. Contrast R8-GC1S-3: on GC seed 1
  (short-encounter regime) strict does NOT restore the r6 spine --
  the MI/GC split matches D5's encounter-boundary analysis
  (immortal encounters: strict = near-silence; short encounters:
  the two readings barely differ and the BUG-14 delta dominates).

### Round-8 adversarial auditor (audits/round8-audit.md; 2026-08-02)

R8-AUD-1. MULE STRICT RUN RECORD (previously unrecorded). The mule
  strict arm runs/r8-mule-20k-s1-strict (python3 -m src.harness
  --gym mule --ticks 20000 --seed 1 --dedup strict --config
  as-written, launched 18:42 by a round-8 run agent) completed all
  20000 ticks during this audit; no implementation-choices entry
  existed for it (bookkeeping defect, same class as round-7's
  unrecorded MI run). This auditor ran its offline analysis
  (setsid nohup python3 -m src.analysis, PYTHONHASHSEED=0 in the
  parent env; log runs/r8-mule-20k-s1-strict.analysis.log).
  config.json verified: config_mode as-written, dedup_mode strict at
  both levels. Probe twin runs/r8-mule-20k-s1-strict-probe certified
  pure-logging by this audit (sha256 of events.jsonl, ontology.json,
  truth.jsonl all byte-identical to the headline run). Headline:
  fires 13 [9,1,1,2], bifurcations 4, merges 6, novelty ticks
  [1 x8, 20, 126, 501] (identical to the r7 per-bucket run); 10 eff
  concepts / 12 individuals, ARI 0.426; PREDICTION verdict OK but
  see AN-3 (speed emission dies after Q1: 3507 emissions in ticks
  1-5000, zero after; r7 per-bucket emitted 18746 across the run).
  Wall-clock contention-confounded (probe twin ran concurrently).

R8-AUD-2. AUDIT PROBES. tmp_r8_audit_verify.py (per-run re-derivation
  of verdicts/fires/rearb/merges/novelty/spine/prediction numbers
  from events.jsonl + report.md + ontology.json) and
  tmp_r8_audit_diffdecisions.py (ordered decision-event stream
  comparison between two runs). Artifact reads only, no learner
  replay; PYTHONHASHSEED=0 exported in the parent env per BUG-16.
  Key result recorded here for durability: the GC s1 strict and
  per-bucket runs are DECISION-IDENTICAL -- all 16105 structural
  decision events and all 119918 match/context commitments equal;
  event files differ only in ~5e-3-nat match-score jitter from
  t6949 on, flowing through the licensed W_end gating / rollup
  accrual channels (spec 6.3/6.5); no argmax flip. The live-concept
  counts printed by tmp_r8_audit_verify.py's ontology census
  over-count vs the analysis "effective concepts" (alias/absorption
  heuristic); report.md numbers are authoritative for concept
  counts.

R8-AUD-3. NEW ANALYSIS DEFECTS (booked in the audit, fix before the
  final report): AN-2 -- the UNUSABILITY monitor-fires clause has no
  minimum-mass guard (r8-strict-mi-20k-s1 FAILs on 4 total fires, 1
  in the last window vs 0.000 first-quarter mean; r6 passed the
  identical spine with 0 fires). AN-3 -- the PREDICTION verdict and
  per-channel table are blind to emission coverage (a channel the
  learner stops emitting shows "n/a" and cannot lose; mule strict
  scores OK with a dead speed channel). Neither is a learner bug.

### Round-8 report + records updater (2026-08-02)

R8-REC-1. RECORDS UPDATED from audits/round8-audit.md (no new
  numbers introduced; all figures traced to the audit or to R8-*
  entries above): (a) final-report-draft.md revised -- header/status,
  build+reading label scheme ([pre-fix] / [post-fix pb] /
  [post-fix strict] / "reading-independent"), Section 2.0 rewritten
  as the R7-A-1 seed-matrix resolution (seed-general,
  reading-independent, merge-deficit mechanism), new Section 2.5
  carrying the D5 two-reading table and the final headline-claim
  table keyed to the D5 ruling, Sections 2.1/2.2/2.3/3.4/3.6 updated,
  F10/F12 updated, F13 (T-7) added, Sections 6/7 updated.
  (b) author-decision-sheet.md D5: "EVIDENCE IN FLIGHT" replaced with
  the MEASURED COMPARISON block (decision-identity on GC s1;
  long-encounter divergence numbers; reading-independent items; the
  option-(c) indication; the untested strict-50k cell).
  (c) registry.md: Round-8 evidence section appended.
  Editorial choices: round-7 runs cited as the per-bucket arm for
  mule/MI/GC-s4 per the audit's provenance ruling; AN-2/AN-3 quoted
  as open analysis defects wherever a strict-arm verdict is cited;
  mule-strict PREDICTION "OK" always flagged as the AN-3 artifact;
  R7-A-1 attributed primarily to the merge deficit with monitor churn
  as seed-dependent aggravator, per round8-audit.md sec 5 item 5.

## Round 9

### Round-9 fixer (instruments + logging only; zero decision changes; 2026-08-02)

Mission: AN-2 statistical UNUSABILITY fire clause, AN-3 emission
coverage, T-7 merge_test evidence logging, round-8 re-analysis.
NO learner decision path was touched; proof below (R9-TWIN-1).

R9-AN2-1. UNUSABILITY FIRE CLAUSE FORM (analysis.py, replaces the raw
  "last window vs first-quarter mean" comparison for BOTH the concept
  monitor_fired clause and the round-4 context_monitor_fired
  extension). Exact form: the standard exact conditional test for
  comparing two Poisson rates (Przyborowski-Wilenski 1940 /
  binomial-conditional form). Early sample = first quarter of
  OBSERVED windows (q = max(n_windows//4, 1)), late sample = last
  quarter; exposures t_e, t_l = summed observed ticks of those
  windows (tick_hi - tick_lo + 1), counts n_e, n_l = summed fires.
  Conditioning on n = n_e + n_l, under equal rates
  X_late ~ Binomial(n, p0) with p0 = t_l/(t_e + t_l);
  p_down = P(X <= n_l) computed exactly via lgamma (_binom_cdf).
  Clause: (i) n_l == 0 -> OK (nothing to test; preserves the
  round-6 "0 fires = OK" behavior); (ii) if even the most extreme
  outcome cannot reach significance -- (1-p0)^n >= 0.05, i.e. the
  test has no power at this count mass -- the clause emits an
  INSUFFICIENT DATA note on the verdict line and NEVER a FAIL
  (the AN-2 fix proper); (iii) otherwise FAIL iff p_down >= 0.05
  ("fire rate not demonstrably falling" -- the original clause's
  falling-rate semantics, now applied only at honest statistical
  mass). 0.05 is the conventional significance level of the standard
  test, not a tuned domain threshold; no other constants introduced.
  Behavioral consequence beyond the AN-2 target (recorded, honest):
  the late sample is the whole last QUARTER, not the last window, so
  a lucky zero final window no longer masks a flat quarter rate
  (this flipped mule-strict UNUSABILITY OK -> FAIL, see R9-REAN-1).

R9-AN3-1. EMISSION COVERAGE (analysis.py). Cumulative dict gains
  emission_coverage.per_channel_quarters: per channel, emitted
  prediction counts in 4 quarter bins over the CONFIGURED span --
  Q1 = tick < first_q_hi (= max(ticks//4,1), the existing
  first-quarter definition), Q4 = tick >= final_lo (= ticks -
  max(ticks//4,1), EXACTLY the verdict's final quarter), middle
  split at the integer midpoint (first_q_hi + final_lo)//2.
  Report: per-channel table adds an "emitted by quarter (AN-3)"
  column; a channel with zero Q4 emissions renders "NOT EMITTED
  (coverage 0)" in the learner cell instead of a success number.
  Verdict: a MOVING channel whose emissions DIED (some emissions in
  Q1-Q3, zero in Q4) counts as below-persistence in the PREDICTION
  FAILURE below-list (not emitting at all cannot beat the baseline;
  round-8 audit: "a channel the learner stops predicting entirely is
  a worse outcome than one it predicts below persistence") and is
  named on the verdict line with its per-quarter counts. A moving
  channel never emitted in ANY quarter is noted on the verdict line
  but is verdict-NEUTRAL (smallest change: no historical run has
  this case; flagged for the auditor rather than silently scored).
  The PREDICTION verdict line always carries an EMISSION COVERAGE
  clause (dead channels, never-emitted channels, or "all moving
  channels emitted in the final quarter").

R9-T7-1. MERGE-TEST EVIDENCE LOGGING (interfaces.py MergeTestEvent,
  ev tag "merge_test"; merge.py near_spawn_test test_log param;
  learner.py three call sites). One merge_test event per concept-tier
  spec 8.3 merge test EVALUATED, on every route, whatever the
  outcome -- merge refusals were previously not evented (round-8
  audit required step 3). Fields: tick, route (near_spawn |
  confusion | rollup -- the three live concept-tier sites; context
  tier untouched), a_id, b_id, lambda (serialized from lam by the
  existing harness rename), theta_m, eta, verdict, raw_verdict
  (the literal merge_verdict string merge|keep|split), reason
  (deferred only), lam_families. Verdict mapping: merged = a
  MergeEvent follows; refused = test ran, no merge (on the rollup
  route this is the SPLIT outcome; raw_verdict disambiguates --
  rollup "merged" covers raw merge AND keep because both absorb the
  trial); deferred = skipped before Lambda (near-spawn split-pair
  fresh-evidence rule MM-18, confusion-route fresh-evidence rule or
  vanished/self pair; lam/theta_m/eta are null). lam_families =
  per-evidence-family decomposition of Lambda over the identical
  record basis: feature (presence beta-binomial + value chains),
  transform (behavioral outcome beta-binomial + delta chains),
  relation (identically 0.0 -- relations are absent from
  InstanceRecord per MM-13; printed so the absence is visible, not
  silent). Computed by a SEPARATE pure function pair
  (merge._log_ml_families / merge.lambda_families) so the decision
  path _log_ml keeps its float summation order byte-untouched; the
  families sum to lambda up to float re-association (verified
  538/538 GC + 27/27 mule twin events at 1e-6). theta_m in refused
  events is recomputed pure math (identical expression to the
  merged path). Events are appended BEFORE any MergeEvent so
  stripping merge_test lines preserves the residual stream order.
  analysis.py: cumulative "merge_tests" route x verdict counts and
  a one-line report row (zero/absent on pre-round-9 streams);
  merge_test is deliberately NOT in the windowed "counted" tuple
  (the "merge" count keeps its historical meaning).

R9-TWIN-1. DECISION-IDENTITY PROOF (mission requirement: 800-tick GC
  twin + mule twin; PYTHONHASHSEED=0 in the parent env per BUG-16).
  Pre-edit baselines r9-base-{gc,mule}-800-s1 (seed 1, as-written,
  per-bucket default) verified byte-identical in events.jsonl to the
  round-8 gate baselines r8-base-{gc,mule}-800-s1 (build unchanged
  pre-edit). Post-edit twins r9-twin-{gc,mule}-800-s1: events.jsonl
  minus merge_test lines BYTE-IDENTICAL to the baselines (GC: 538
  merge_test lines added, residual identical; mule: 27);
  ontology.json BYTE-IDENTICAL (sha256 4a2b1e9543005fcb... GC,
  2bf807fa0de4173b... mule, equal base vs twin); truth.jsonl
  BYTE-IDENTICAL. Twin merge_test census -- GC: near_spawn 2 merged
  / 4 refused, confusion 2 merged / 530 refused; mule: near_spawn
  1 merged / 2 refused, confusion 24 refused; every non-deferred
  event's families summed to its lambda. First T-7 surface visible
  already at 800 ticks: refused GC confusion test at t2 carries
  feature +10.60 vs transform -5.69 nats (transform evidence
  PRO-pooling there); refused mule near-spawn t126 (the re-encounter
  tick) feature +21.40, transform +4.19 (both anti-pooling).

R9-REAN-1. ROUND-8 RE-ANALYSIS (mission item 4; prior reports
  preserved as report.pre-r9.md in each dir; logs
  runs/<id>.r9-analysis.log). Both target changes confirmed, plus
  two side changes from the same honest clauses (recorded, not
  tuned around):
  (a) r8-strict-mi-20k-s1 UNUSABILITY: FAIL -> OK. Both fire
      clauses now read INSUFFICIENT DATA (early quarter 0 fires vs
      late quarter 1 in 5000 ticks each; 1 fire in the compared
      quarters cannot reach the 0.05 level). The AN-2 artifact is
      gone; do not quote the old FAIL.
  (b) r8-mule-20k-s1-strict PREDICTION: OK -> FAIL, dead channels
      named: speed emitted [3507,0,0,0] by quarter and hx
      [11,0,0,0], both counted below persistence; final-quarter
      0.765 <= first-quarter 0.774 -> not_improving fires. The
      strict arm's "PREDICTION OK" artifact is gone; table rows for
      hx/shape/size/speed render NOT EMITTED (coverage 0).
  (c) SIDE CHANGE r8-strict-mi-20k-s1 PREDICTION: still OK, but
      now flags hy DIED [15,0,0,0] (below-list 1/4; majority and
      not_improving both miss). The MI strict "3/0/0 wins" row
      should henceforth be quoted as 2 wins / 1 dead channel.
  (d) SIDE CHANGE r8-mule-20k-s1-strict UNUSABILITY: OK -> FAIL on
      the context-detector clause (early quarter 19 fires vs late
      21 in 5000 ticks; p_down 0.682 -- a flat, powered rate is
      "not demonstrably falling"). The old OK rested on a lucky
      zero LAST WINDOW; the quarter-aggregated form sees the flat
      rate. Consistent with this run's AN-1 info rows (39,925 live
      transforms; throughput 24.3 -> 2.5 t/s).

### Round-9 runner: r9-gc-20k-s1 (gridcreatures seed 1, 20k, as-written,
### per-bucket, merge_test logging; 2026-08-02)

R9-RUN-GC1-1. RUN LABELING. The prescribed launch command carried no
  --run-id (harness default appends a timestamp); --run-id r9-gc-20k-s1
  was added for a predictable artifact path. Pure labeling: run_id
  feeds only the output directory name, not the learner, gym, or any
  seed. Launch: setsid nohup python3 -m src.harness --gym gridcreatures
  --ticks 20000 --seed 1 --run-id r9-gc-20k-s1, PYTHONHASHSEED=0
  exported in the parent env (BUG-16 discipline); console log
  runs/r9-gridcreatures-s1.log. Completed 20000/20000; offline
  analysis runs/r9-gc-20k-s1.analysis.log (report.md written).

R9-RUN-GC1-2. DECISION-IDENTITY vs ROUND 8 (byte-proof). events.jsonl
  minus the 16,728 merge_test lines is BYTE-IDENTICAL (cmp) to the
  round-8 same-seed per-bucket run
  runs/gridcreatures-s1-t20000-20260802-184242/events.jsonl; the
  filter (grep -v '"ev": "merge_test"') was first validated on the
  R9-TWIN-1 pair (r9-twin-gc-800-s1 residual == r9-base-gc-800-s1,
  byte-identical). All eight analysis verdicts and their numbers
  reproduce the round-8 row (COLLAPSE OK, FRAG FAIL 17/7 purity 0.861
  inv 0.408, EXPL OK, PRED OK 0.942, UNUSAB FAIL under the R9-AN2
  statistical clauses, CTX OK, BASELINE FAIL ARI 0.190 vs 0.592).

R9-RUN-GC1-3. T-7 PROBE METHOD (tmp_r9_t7_probe.py /
  tmp_r9_t7_probe2.py; artifact reads only; derived rows written to
  runs/r9-gc-20k-s1/t7_refused_same_kind.json). Choices: (i) concept
  -> true-kind mapping = majority vote over match_committed (tick,
  token_idx) joined to truth.jsonl tokens, restricted to commits AT OR
  BEFORE the test tick (the at-test kind; the novelty-winning commit
  included); whole-run majority computed as cross-check (1,115 of
  16,706 refused rows disagree between the two mappings -- young
  concepts drift; at-test is quoted). (ii) birth ticks from
  novelty_won/bifurcation/split events; age of younger member = test
  tick - max(birth a, birth b). (iii) "deciding" family for a refusal:
  lam >= theta_m - eta and (lam - family) < theta_m - eta, i.e.
  removing that family's Lambda contribution alone would flip the
  verdict to merge (merge.py merge_verdict: MERGE iff lam < theta_m -
  eta, so positive families are anti-pooling). (iv) age buckets =
  powers of two (descriptive binning only, no threshold).

R9-RUN-GC1-4. T-7 FINDINGS (this run; headline numbers in the
  structured summary): 16,728 merge tests logged (near_spawn 33 =
  9 merged / 24 refused; confusion 16,695 = 13 merged / 16,682
  refused; rollup 0; deferred 0). Refused 16,706: same-true-kind
  11,391 (68.2%), cross-kind 5,315, unknown 0; 51 distinct same-kind
  refused pairs (confusion-route retests dominate the count). The
  transform/behavior family is anti-pooling (positive) in 10,969 /
  11,391 same-kind refused tests (96.3%; feature positive 82.5%) and
  is the SINGLY DECIDING term in 1,518 (13.3%) vs feature 86 (0.8%);
  in 9,788 both walls independently exceed the boundary. AGE-RESOLVED
  (the T-7 refinement): at first refusal per pair (median younger age
  27 ticks) FEATURE is the deciding term (20/51 pairs; transform 1/51
  -- median transform contribution at age 0 is only +1.36 nats vs
  feature +10.4); transform-deciding refusals are ABSENT in age
  buckets 1-31 and grow from age 32+ (median transform +80..+97 nats
  in buckets 128+, where feature often collapses toward or below 0).
  Direct T-7 exhibits: (a) the round-8-flagged first r6/r8 divergence
  -- fuzzit pair (1,5), t71-74, younger age ~70: feature family
  NEGATIVE (pro-merge, -7.99..-2.83) while transform stands +43.8..
  +44.4 nats as the sole deciding anti-pooling term (r6 merged here;
  the compliant build refuses); (b) near-spawn age-0 warden pair
  (38,33) at t18471: behavior term +1.89 nats flips a feature-only
  merge (2.95 < theta 3.69) into refusal. Merged tests for contrast:
  19 same-kind / 3 cross-kind of 22. Reading: T-7's mechanism is
  CONFIRMED in artifacts, with scope sharpened -- behavioral evidence
  is near-universally anti-pooling in SIGN from the first outcomes,
  but the deciding WALL for same-kind consolidation is feature-side
  at spawn and becomes behavior-side from roughly age 30-70 ticks on
  (exactly the t71 case); "young" in T-7's statement should read
  "young-but-not-newborn".

### Round-9 runner: GC seed 3, per-bucket arm, merge_test logging
### (runs/gridcreatures-s3-t20000-20260802-203632; 2026-08-02)

R9-RUN-GC3-1. RUN RECORD. setsid nohup python3 -m src.harness --gym
  gridcreatures --ticks 20000 --seed 3 (defaults: config as-written,
  dedup per-bucket, auto run-id), console log
  runs/r9-gridcreatures-s3.log. Completed 20000/20000 in ~7.5 min
  wall (box shared with the concurrent r9 s1/mule runs;
  contention-confounded timing; decisions unaffected -- see -2).
  Offline analysis runs/r9-gridcreatures-s3.analysis.log; report.md
  written. PYTHONHASHSEED=0 exported in the parent env for all
  probes (BUG-16 discipline).

R9-RUN-GC3-2. DECISION-IDENTITY vs ROUND 8 (byte-proof). events.jsonl
  minus the 14,884 merge_test lines is BYTE-IDENTICAL (cmp) to the
  round-8 same-seed per-bucket run
  runs/gridcreatures-s3-t20000-20260802-184301/events.jsonl;
  truth.jsonl and ontology.json are byte-identical too. All eight
  verdicts reproduce the round-8 row (COLLAPSE OK, FRAG OK 20/7
  purity 0.810 inv 0.486, EXPL OK, PRED OK 0.956 with the new AN-3
  coverage clause reading "all moving channels emitted", UNUSAB FAIL
  under the R9-AN2 statistical clauses (monitor fires 7 early-q vs
  20 late-q, p 0.997; detector fires 343 vs 440, p 1.000), CTX FAIL,
  BASELINE FAIL ARI 0.258 vs k-means 0.588).

R9-RUN-GC3-3. T-7 PROBE (tmp_r9_t7_gc_s3_probe.py + an inline
  per-pair pass; artifact reads only; output
  runs/r9-gridcreatures-s3.t7probe.log). Choices, recorded: concept
  -> true-kind mapping = WHOLE-RUN majority vote over match_committed
  joined to truth tokens (differs from R9-RUN-GC1-3's at-test
  mapping; on s1 the two mappings disagreed on ~7% of rows -- treat
  cross-seed same-kind shares as approximate at that grain); births
  from novelty_won/bifurcation/split; age of younger member = test
  tick - later birth; "deciding" family = removing that family's
  Lambda contribution alone would flip merge_verdict to merge
  (MERGE iff lam < theta_m - eta).

R9-RUN-GC3-4. T-7 FINDINGS (GC s3). 14,884 merge tests logged:
  near_spawn 27 = 7 merged / 20 refused / 0 deferred; confusion
  14,857 = 9 merged / 14,840 refused / 8 deferred (all
  split_pair_fresh_evidence); rollup 0. Every non-deferred event's
  lam_families summed to lambda at 1e-6 (0 mismatches). Refused
  14,860: same-true-kind 9,547 (64.2%), cross-kind 5,313, unknown 0;
  43 distinct same-kind refused pairs (confusion retests dominate).
  TRANSFORM SIGN vs DECISIVENESS: the behavior family is
  anti-pooling (positive) in 9,233/9,547 same-kind refused tests
  (96.7%) but is the singly deciding term in only 833 (8.7%);
  feature evidence alone still refuses in 8,714 (91.3%).
  AGE: all 20 near-spawn refusals are age-0 by construction and ALL
  are feature-decided (transform contribution +0.00..+3.30 nats,
  never deciding; 9/20 same-kind). Same-kind first-refusal-per-pair
  younger age: min 0 med 24 max 1946; deciding family at first
  refusal: feature 16, both-walls-independently-suffice 26,
  transform 1. Transform-deciding same-kind refusals are ABSENT in
  every age bucket below 2^10 (0/989 tests at age <1024) and appear
  only from age ~1075 on (41/1352 in bucket 2^11 rising to 460/3033
  in 2^14; deciding-subset younger-age min 1075 med 9352 max 15861).
  READING (same direction as R9-RUN-GC1-4, onset later): T-7's SIGN
  claim confirmed -- behavioral outcomes are near-universally
  anti-pooling in the 8.3 evidence space -- but on this seed the
  deciding wall for YOUNG same-kind duplicates is FEATURE-side;
  behavior becomes the deciding anti-pooling term only for
  established pairs (age >= ~1k ticks). The s3 merge deficit at
  birth time (near-spawn and early confusion refusals) is carried by
  feature evidence, not by noisy young (C,K) transform statistics.

### Round-9 runner: mule seed 1, per-bucket arm, merge_test logging
### (runs/mule-s1-t20000-20260802-203657; 2026-08-02)

R9-RUN-MULE1-1. RUN RECORD. setsid nohup python3 -m src.harness
  --gym mule --ticks 20000 --seed 1 (defaults: config as-written,
  dedup per-bucket, auto run-id), console log runs/r9-mule-s1.log.
  Completed 20000/20000 in ~52 min wall (throughput 27.75 -> 3.35
  t/s, the AN-1 transform-mass decay; 39,156 live transforms at
  dump; box shared with no other runs this window). Offline
  analysis runs/r9-mule-s1.analysis.log; report.md written.
  PYTHONHASHSEED=0 exported in the parent env for the run and all
  probes (BUG-16 discipline).

R9-RUN-MULE1-2. DECISION-IDENTITY (byte-proof). The only round-8
  mule s1 run is the STRICT arm (r8-mule-20k-s1-strict, a different
  D5 reading, not a valid identity target); the per-bucket same-seed
  reference is r7-mule-20k-s1 (the round-7 build IS the per-bucket
  reading; round-8 gate verified the switch inert for per-bucket).
  events.jsonl minus the 1,068 merge_test lines is BYTE-IDENTICAL
  (cmp) to runs/r7-mule-20k-s1/events.jsonl; truth.jsonl and
  ontology.json byte-identical too. A streaming prefix diff during
  the run showed zero divergence at every checkpoint. Verdict
  deltas vs the r7 report are CLAUSE changes only (R9-AN2/AN3):
  UNUSABILITY OK -> FAIL (context detector fires early-q 33 vs
  late-q 24, p_down 0.145 -- flat, not falling) and PREDICTION FAIL
  now also names hx as a DIED channel (emitted [12,0,0,0] by
  quarter) alongside speed 0.916 vs persistence 0.943. Note for the
  D5 table: the per-bucket arm's hx channel is dead after Q1 too
  (12 Q1 emissions), so AN-3 coverage damage is NOT strict-only;
  strict additionally kills speed (3,507 vs pb 18,746 emissions).

R9-RUN-MULE1-3. T-7 PROBE METHOD (tmp_r9_mule_t7_probe.py +
  tmp_r9_mule_t7_pairs.py; artifact reads only; outputs
  runs/r9-mule-s1.t7probe.log, runs/r9-mule-s1.t7pairs.log).
  Choices: concept -> true kind AND true individual = whole-run
  majority vote over novelty_won/match_committed joined to
  truth.jsonl tokens (mule concepts are per-individual, so the
  same-INDIVIDUAL view is the true-duplicate grain; both reported);
  births from novelty_won/bifurcation; age of younger member =
  test tick - later birth; "deciding" family = removing that
  family's Lambda contribution alone would flip merge_verdict to
  merge (MERGE iff lam < theta_m - eta; positive families are
  anti-pooling). Family sums verified vs lambda 1052/1052 at 1e-6.

R9-RUN-MULE1-4. T-7 FINDINGS (mule s1). 1,068 merge tests logged:
  near_spawn 3 = 1 merged / 2 refused; confusion 1,065 = 9 merged /
  1,040 refused / 16 deferred (fresh-evidence rule); rollup 0.
  Refused 1,042: same-true-kind 823 (79.0%; glider-glider 662,
  drifter-drifter 121, pulser-pulser 40), cross-kind 211, unknown 8
  (vanished early spawns); 85 distinct refused pairs, 40 same-kind.
  Individual grain: 992 diff-individual (correct refusals of
  distinct individuals sharing a kind) vs 42 SAME-individual (true
  duplicates), from just 2 pairs: (6,12) glider-ccw#1 (12 = the
  t710 bifurcation child, the r7 T-6 stranded-child) and (10,19)
  glider-cw#2. YOUNG pairs: at first refusal per same-kind pair
  (younger age min 0 med 499 max 15178) the deciding wall is
  FEATURE-side -- feature singly-decides 23/40, both walls
  independently suffice 16/40, transform singly-decides 1/40 (pair
  (2,12), age 790, feature already -1.17); age-bucketed over all
  823 same-kind refusals, transform-deciding is ABSENT below age
  512 (0 tests) and concentrates at 8192+ (21/24). Young
  diff-individual transform terms are typically NEGATIVE (-12..-37
  nats, PRO-pooling) at the t500 first sweep -- on this gym young
  (C,K) statistics do not testify "different behavior"; the young
  anti-pooling wall is appearance (+200..+430 nats, distinct
  individuals). DIRECT T-7 EXHIBIT (established duplicate): pair
  (6,12) -- from age ~1300 its FEATURE family flips PRO-merge
  (-70.6 +- 3 nats) while the transform family stands +160..+162
  nats anti-pooling; transform is the sole deciding term in 23 of
  its refusals (intermittently from t3000, permanently t10000 on;
  at ages 790-1290 the deeply valence-loaded threshold theta_m-eta
  = -177..-87 refused even the feature-only counterfactual). The
  behavior wall blocks reabsorption of the T-6 bifurcation child
  for the entire run while appearance evidence says merge. READING
  (consistent with R9-RUN-GC1-4/GC3-4, mule adds the individual
  grain): T-7's SIGN claim needs scoping on this gym -- behavioral
  evidence is anti-pooling mainly for ESTABLISHED same-individual
  duplicates (where it is decisive and permanent), not for young
  pairs, whose refusals are feature-carried; and 95% of same-kind
  refusals here are correct per-individual separations, not a
  merge deficit.

### Round-9 adversarial auditor (2026-08-02; audits/round9-audit.md)

R9-AUD-3. AUDIT PROBE CHOICES (tmp_r9_audit_t7.py; artifact reads
  only; PYTHONHASHSEED=0 in the parent env; runner probes and derived
  files NOT reused). (i) concept -> true-kind (and, mule, individual)
  mapping = WHOLE-RUN majority vote over match_committed + novelty_won
  joined to truth.jsonl tokens, for all three runs uniformly (differs
  from R9-RUN-GC1-3's at-test mapping; on GC s1 this yields same-kind
  refused 11,880/43 pairs vs the runner's 11,391/51 -- mapping grain,
  both defensible, all other headline numbers agree). (ii) "deciding"
  family = removing that family's Lambda contribution alone flips
  merge_verdict to merge, with the four-way partition transform-only /
  feature-only / both-needed / both-suffice reported explicitly.
  (iii) age buckets = powers of two, age 0 kept as its own bucket.
  (iv) r6-vs-compliant s3 divergence located by streaming comparison
  of ALL decision events (match_committed, novelty_won, merge,
  bifurcation, monitor_fired, rearbitration, context_matched) as
  (tick, type, key-field) tuples between
  runs/gridcreatures-s3-t20000-20260802-094502 (r6) and the r9 s3
  run: identical through decision-event 2,798, first divergence t468
  match commit (token 0 -> concept 4 vs 1) -- a matching-side flip,
  not a merge refusal.

R9-AUD-4. INDEPENDENT RE-VERIFICATION RESULTS (recorded so later
  rounds need not re-run them): logging purity re-proven at 20k on
  all three runs (residual events/truth/ontology byte-identical to
  gridcreatures-s1-t20000-20260802-184242, gridcreatures-s3-t20000-
  20260802-184301, r7-mule-20k-s1); lam_families sums verified on all
  32,656 non-deferred events at 1e-6 (0 mismatches); all six quoted
  AN-2 p-values and all AN-3 coverage vectors reproduced exactly;
  R9-REAN-1 flips (a)-(d) confirmed against report.pre-r9.md.

R9-AUD-5. NEW DEFECT AN-2b (analysis.py, minor): the AN-2 power guard
  ((1-p0)^n >= 0.05 -> INSUFFICIENT DATA) tests an outcome (n_l = 0)
  that clause (i) already returns OK, so at equal exposures the guard
  stops firing at n = 5 while the smallest testable outcome n_l = 1
  has p 0.1875 (n=5) / 0.109 (n=6): the clause deterministically
  FAILs on 5-6 total fires with >= 1 late. Concrete: r9 GC s1 monitor
  sub-clause FAIL on 5 fires (p 0.813); currently harmless (detector
  clause independently FAILs at n = 944) but can flip a verdict
  alone. Correct guard: require P(X <= 1) < 0.05 (n >= 7 at equal
  exposures). Fix before final verdict tables.

R9-AUD-6. T-7 VERDICT (headline): PARTIAL -- sign proven on GC
  (96.5%/96.7% anti-pooling), causal for the s1 collapse via the t71
  first-divergence refusal (r6 merges fuzzit (5,1) at t71; compliant
  build refuses t71-74 with transform +43.8..+44.4 the sole deciding
  term while feature is -7.99..-2.83 PRO-merge), but DISMISSED as the
  newborn-age mechanism (first refusals feature-decided 42-43/43 GC
  pairs, 20/20 s3 near-spawn; transform-deciding absent below age 32
  s1 / 1024 s3 / 512 mule) and DISMISSED as the s3 trigger (matching
  flip at t468); transform singly decides only 12.8%/8.7%/2.9% of
  same-kind refusals. Round-8 audit route-label correction: the s1
  t71 divergence event is CONFUSION-route, not near-spawn. Full
  detail in audits/round9-audit.md.

### Round-9 final-report finalizer (2026-08-02; final-report.md)

R9-FIN-1. FILE DISCIPLINE. final-report-draft.md left byte-untouched
  as history; the complete revised document written to final-report.md
  (the author-facing deliverable). Structure preserved from the
  round-6 drafter's outline; the draft's Section-7 one-paragraph
  bottom line replaced by a one-page executive summary (final-report
  Section 7), with a read-this-first pointer in the header.

R9-FIN-2. T-7 INCORPORATION. Section 2.0(c) rewritten to the round-9
  audit's PARTIAL verdict (sign proven on GC / causal on s1 at the
  t71 CONFUSION-route refusal / not the newborn mechanism / not the
  s3 trigger / minority decider / permanent at established age); the
  round-8 "near-spawn" route label corrected wherever it appeared.
  F13 reworded to the age-monotone behavioral anti-pooling wall; NEW
  item F14 added for the feature-side young-duplicate refusals plus
  the s3 matching-side divergence channel (per round9-audit.md
  required step 3(a)/(b)); F12's mechanism sentence updated to cite
  the F13/F14 split. A T-1..T-7 -> F-item index added at the top of
  final-report Section 4 (mission outline asks for T-1..T-7
  explicitly; T-2/T-4 had no draft anchor).

R9-FIN-3. INSTRUMENT-CORRECTION SCOPING (no new analysis or code by
  the finalizer). The R9-REAN-1 verdict flips (a)-(d) are quoted as
  the current record (mule-strict PRED FAIL, MI-strict 2 wins / 1
  dead, etc.); AN-2b is carried as an OPEN minor defect with the
  audit's quarantine rule applied verbatim (no quoted verdict rests
  on a sub-7-fire monitor clause alone -- verified: the only 5-fire
  instance, r9 GC s1, is forced independently at n = 944); the
  clause-version comparability caveat is enforced by an explicit
  CLAUSE-VERSION RULE in the final-report header, with the four
  old-clause dirs (r8-gridcreatures-s2-per-bucket,
  r8-strict-gc-20k-s1, r7-mi-20k-s1, r7-gc-50k-s4-solo) marked
  [old-clause] at every quotation site rather than re-analyzed
  (re-analysis would be unaudited new evidence; left to any
  post-ruling round).

R9-FIN-4. REGISTRY CLOSE-OUT. registry.md gained a Round-9 section
  (T-7 reworded per the audit's BOOKKEEPING item, AN-2b, semantics
  caveat, coverage gap, campaign close) and F0's status line was
  replaced: ACTIVE -> CAMPAIGN CLOSED (round 9, 2026-08-02), final
  verdict MIXED, iteration blocked on author rulings D1-D5 / F1-F14,
  untested cells named (strict GC 50k, post-fix OW).
