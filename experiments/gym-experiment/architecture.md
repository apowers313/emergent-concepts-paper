# Gym Experiment Software Architecture

2026-07-31. Disposable-but-faithful implementation plan for empirically testing
the clean-room matching/acquisition/prediction architecture
(tmp/matching-clean-room/architecture-spec.md, "the spec"). Read the mission
brief first. All choices the spec forces but does not resolve are recorded in
implementation-choices.md (IC-n references below), never decided silently.

Language: Python 3.10, numpy only. ASCII only. No packaging, no engineering
polish; fidelity and readability first. Determinism: every RNG is seeded from
the run config; the learner itself is deterministic given its input stream
(the only RNG in the system is the harness's token-shuffle and the gym).

--------------------------------------------------------------------------
## 1. Module decomposition (all under tmp/gym-experiment/src/)
--------------------------------------------------------------------------

Learner side (consumes ONLY the LearnerScene of Section 2; never imports
gym or harness modules):

- src/edges.py
  The conjugate math and nothing else. BetaCount (counts INCLUDE the innate
  Beta(1,1); crit = a/(a+b)); NGSummary (mu, kappa, alpha, beta) with the
  verbatim tex update PLUS the beta floor beta >= alpha*sigma^2 (spec 8.1);
  Student-t posterior predictive (df = 2*alpha, scale^2 =
  beta*(kappa+1)/(alpha*kappa)) with logpdf; the declared novelty value
  prior (mu0 uniform, kappa0=0, alpha0=1/2, beta0=sigma^2) and the birth
  row (x, 1, 1, sigma^2) as a constructor; invertible update records
  (pre-update tuple stored with each update, consumed by journal rollback);
  provenance-weight odds updates (spec 8.1); decay-to-the-acquisition-
  manifold (spec 8.2: kappa->1, presence->founding, alpha->1,
  beta->alpha*sigma^2, mu unchanged), applied lazily on touch with a
  per-structure last-touched event counter.
  Also: the per-edge scoring terms G_e(x) (present gain) and O_e (absent
  term, exact form spec 3.1) as pure functions of (edge state, q_f, P0_f).

- src/background.py
  The innate endowment and global statistics (spec E1, E2). Per feature
  type: presence background a_f with lazy differencing against the global
  bound-token counter T (b_f = T - a_f); value base measure G0_f =
  Uniform(R_f) with logdensity ~ -log(R_f), NEVER sculpted; sigma_f, R_f
  from the extractor registry. Per relation type and per delta type: the
  analogous background (delta base measure Uniform(2*R_f), noise floor
  2*sigma_f^2). Pair counters B_fg (sparse dict over type pairs) ->
  rho0+(f,g); the per-token correlation weights w_f(G) and the per-concept
  co-absence weights w_f_abs (spec 3.2). Confirmation ledgers (c_f, d_f)
  -> pi_f. The base duplication ladder q_j for count ladders (spec 4.3).
  Per-concept snapshot background q_C against a global snapshot counter.

- src/graph.py
  Node species and the ontology container. Concept (feature ValueEdges
  keyed by type, transform edges keyed by (context_id, transform_type),
  retained instance records, action-provenance tag, rollup wealth W_C,
  pair-wealth accumulators W_fg for reification, alias pointer for merged
  nodes); Context (member count ladders per concept, pooled relation
  ValueEdges keyed by (concept_a, concept_b, relation_type) with same-
  concept pooling, episodic successor edges with action labels and Beta
  counts, Significance ValueEdge); Transform (per delta channel an
  NGSummary over the delta, presence Beta on its (C,K) edge); the
  AttendanceLedger (n~, N1~, a~_C floored at 1, incrementally maintained
  Z, per-context sub-ledgers with hierarchical smoothing p_new|X =
  (N1~_X + 2*p_new)/(n~_X + 2)); p_new = (N1~+1)/(n~+2), scoped per
  structure kind (concepts and contexts have separate ledgers).

- src/matching.py
  Token-vs-concept scoring and the argmax (spec 3). The weight pass
  (w_f(G) computed once per token); LLR(C; g) = weighted present gains +
  weighted absent terms over active edges (w_e >= 1/2); the full
  interpretation weights (tempered prior log[(1-p_new)(a~_C+1)/Z], fast-
  path priming log(crit(K->C)/q_C), count-ladder delta, relation terms
  against anchored tokens, track-continuation w_id); the novelty weight
  log p_new + log(1+|v|/v0). Candidate enumeration: REFERENCE FULL SCAN
  over all non-alias concepts, fast-path candidates scored first (IC-5:
  the spec's index is provably decision-identical to the full scan; we
  implement the reference semantics and log candidates-scored as the
  matching-cost metric). Returns per-token ranked interpretations.

- src/scene.py
  The scene-assignment layer and the learner's own instance tracking
  (spec 2 steps 4 and 6; Section 4 below). Track objects (chain_id, the
  concept committed, last observation, last tick seen, asserted transform
  for w_id scoring); greedy insertion of tokens in arrival order at
  current dual prices with re-bid repair; snapshot close: exact Hungarian
  assignment of tokens x (live tracks union new-track) -- brute-force
  permutation search is acceptable at m_att <= 8 (IC-4); ICM + 2-swap
  repair sweeps capped at m_att sweeps; final per-token verdicts.

- src/contexts.py
  Context-level argmax (spec 4.1): membership count-ladder terms w_count,
  pooled relation LLRs, transition term from the previous context's
  smoothed successor distribution (single distribution with escape mass),
  per-context ledger priors, nu_K novelty weight; context acquisition
  one-shot per the birth table; the context identity monitor (same
  e-process species as monitors.py, evidence = member arrivals/departures
  and relation resolutions, per-tenure deduplicated, boundary alpha_s0
  spent per tenure).

- src/acquisition.py
  The birth table (spec 5.2, all six rows) as constructor functions, and
  the escape-locus ladder (spec 5.1) as the single dispatch point called
  at snapshot close: edge/relation-edge/count-rung one-shot on successful
  match with unexplained present evidence; transform one-shot on
  unexplained delta (plus b-debit of a mispredicting incumbent); concept
  when novelty wins the token argmax; context when nu_K wins. Emits the
  near-spawn merge-test trigger (spawn vs argmax runner-up) to merge.py.

- src/prediction.py
  Transform selection per matched (C, K) instance: group by transform
  type, argmax over smoothed criteriality, ties by larger a+b then
  recency (spec 7.1); the six-rung fallback ladder (spec 7.2), trigger =
  graph emptiness only: L1 exact (C,K) most-refined-first; L2 context-
  marginal ending in an argmax weighted by context-match likelihood; L3
  concept-marginal pool; L4 parent inheritance (present but inert until
  abstraction exists; returns empty in stage builds, IC-13); L5 sculpted
  type-level world prior; L6 the persistence transform (identity deltas).
  Outcome resolution (spec 7.3): one likelihood computation per channel
  feeding (a) the sculpt journal (confirm a+=1 / fail b+=1 per IC-2's
  confirm rule) and (b) monitor increments. Records rung used and the
  predictive scale with every emitted prediction.

- src/monitors.py
  Per-chain identity e-process (spec 6.1): null = C0 frozen at commit
  (committed state; ALL uncommitted journal overlays masked); challenger
  mixture = all other concepts at commit-time ledger masses (lazily
  materialized, retroactively scored on the stored record) + shadow
  (virtual concept grown prequentially from the chain's own record) +
  background, Z_mix = full commit-time population mass; per-encounter
  event deduplication (rule R4: first binding per feature type, first
  outcome per transform type plus one more on outcome change); wealth
  update per spec 6.1; firing boundary B(v) = max(0, log(1/alpha_s0) -
  log(1+|v|/v0)). Flip-time re-arbitration (spec 6.3): exact rescore of
  the full chain record against incumbent-frozen, materialized rivals,
  fresh retrieval (full scan here), and shadow; verdicts REASSIGN /
  BIFURCATE / RETAIN with journal cleanup; same-tick serial discipline
  (context monitor first, then chains by decreasing wealth). Terminal-
  wealth commit gating (W_end > 0 -> value sculpts instance-only on
  shadow-favored channels). Concept rollup W_C += log[(1-p_new) +
  p_new*e^{W_end}] and the retrospective split test hook into merge.py.

- src/merge.py
  Confusion-event detection (two structures both beat novelty on one
  token); Lambda = log ML_split - log ML_pooled by closed-form conjugate
  marginals over pooled retained records, spanning features AND transform
  outcomes, using birth-table priors; theta_m = log(1/p_new) -
  log(1+|v|/v0); self-measured hysteresis eta = running mean |Lambda|
  increment; MERGE iff Lambda < theta_m - eta, SPLIT (rollup reopening)
  iff Lambda > theta_m + eta; fresh-evidence rule for reversals via
  action-provenance tags; merge mechanics (survivor = larger mass, alias
  the absorbed node, ledger re-accounting: spawn reclassified non-novel,
  N1~ restored). Reification pair wealth check at episode commit
  (spec 8.4) -- staged late and optional (IC-14).

- src/journal.py
  Per (chain, structure) journal of all generality updates during an
  encounter: edge count deltas with observed values, NG pre/post tuples,
  absent-edge increments, transform and context-slot counts, ledger
  increments, created-structure tags, per-event shadow-vs-null signs.
  Episode commit under the final interpretation (with terminal-wealth
  gating); exact conjugate rollback for reassign/bifurcate; overlay
  visibility rule: prediction reads structure WITH overlays, monitors
  read committed state (masking implemented by keeping overlays in the
  journal until commit and giving monitors the pre-overlay accessor).

- src/learner.py
  The tick loop of spec Section 2, steps 1-9, in order: background
  sculpt on token arrival; weight pass; candidates (fast path from
  active context + track continuations, then full-scan slow path);
  scene insertion; prediction resolution (open predictions vs this
  tick's observations); snapshot close (track binding, repair, count
  bookkeeping, verdicts, context argmax, episodic edge); predict;
  monitor boundaries (serial discipline); episode commit at the episode
  boundary (IC-1: committed context switch). Public API:

      learner = Learner(extractor_registry, relation_registry, config)
      out = learner.tick(scene)   # LearnerScene -> TickOutput
      learner.dump_ontology()     # -> plain-dict JSON-able snapshot

  TickOutput: {assignments: [(token_idx, chain_id, concept_id)],
  context_id, predictions: [...], events: [event dicts, Section 3],
  action: str or None}. The learner emits events; it never writes files.

Harness side (may import learner; learner never imports these):

- src/interfaces.py -- the BINDING CONTRACT: pure dataclasses and typed
  signatures (no logic) for every public class and function any module
  below must expose, with spec-section citations. Imported by learner
  and harness modules alike; any public signature change starts here.
- src/gym_api.py   -- the interface contract of Section 2 implemented
  (dataclasses re-exported from interfaces.py; the strip_and_shuffle
  function GymScene -> LearnerScene; registry helpers) plus the I5
  contract statement: gyms define NO verification tolerances.
- src/gyms/<name>.py -- each gym implements the Gym protocol.
- src/harness.py   -- run driver: builds gym + learner, loops N ticks,
  writes events.jsonl and truth.jsonl, dumps ontology, writes config.
- src/analysis.py  -- offline: joins events with truth, computes windowed
  metrics (Section 3.4) including purity/ARI, writes metrics.jsonl and a
  plain-text summary.

--------------------------------------------------------------------------
## 2. The gym-learner interface contract (gym-agnostic)
--------------------------------------------------------------------------

### 2.1 Registries (given to both gym consumer and learner at build time)

  ExtractorSpec: {name: str, lo: float, hi: float, sigma_f: float,
                  quantization_step: float | None = None}
      R_f = hi - lo (calibrated range); sigma_f = noise floor. These are
      the spec's innate endowment: the learner receives ONLY this
      registry, never distributions or kinds.
  RelationSpec:  {name: str, lo: float, hi: float, sigma_f: float,
                  quantization_step: float | None = None}
      Same fields for pairwise relation measurements (e.g. distance).

Quantization (I5): gyms should satisfy Delta_f <= sigma_f (spec ledger);
in practice gyms emit float64 values with additive noise >= sigma_f-
scale. A channel that VIOLATES Delta_f <= sigma_f (e.g. lattice-quantized
displacement, critic G2) MUST declare its actual step in
quantization_step -- the machine-readable waiver; None means compliant.
analysis.py reports prediction success per channel so waived channels are
auditable and cannot silently dominate verdicts.

Verification (I5): gyms MUST NOT define verification tolerances or
prediction confirm rules of their own. The single confirm rule for the
whole experiment is IC-2; gym_api.py states this as contract text.

### 2.2 The Gym protocol (duck-typed; no gymnasium dependency)

  class Gym:
      def extractor_registry(self) -> list[ExtractorSpec]
      def relation_registry(self)  -> list[RelationSpec]
      def action_space(self)       -> list[str]        # may be []
      def reset(self, seed: int)   -> GymScene
      def step(self, action: str | None) -> GymScene

One gym step = one learner tick = one snapshot (IC-3). BINDING ON ALL
GYMS (I1): the spec Section 2 one-token-per-tick binding loop is
compressed under IC-3 -- all of a snapshot's tokens arrive in one gym
step, with within-snapshot arrival (saliency) order emulated by the
harness's seeded shuffle (IC-4). Gym proposals written against any other
cadence (ObjectWorld as proposed) must be conformed before
implementation. The gym performs attention itself: it returns at most
m_att = 8 attended objects per scene (the spec's attention bound is an
inherited dependency, not learner work).

### 2.3 GymScene (harness-visible; ground truth INCLUDED)

  GymScene:
    tick: int
    objects: [ ObjectObs ], len <= 8
    relations: [ {i: int, j: int, name: str, value: float} ]
        i, j index into objects; measured with relation noise
    context_label: str          # ground-truth situation type. HARNESS ONLY
    valence: float              # optional; 0.0 if the gym has no stakes
    events: [ {name: str, object_ids: [str]} ]      # HARNESS ONLY (I2)
        per-tick ground-truth world events (HATCH/CATCH/EAT/MELT/
        RESPAWN/...); empty list when nothing happened
    lineage: { old_object_id: new_object_id }       # HARNESS ONLY (I2)
        identity-change map for this tick's events (egg -> hatchling);
        empty when none
    true_state: { object_id: {feature_name: float} }  # HARNESS ONLY (I2)
        noiseless true values for ALL live objects (attended or not);
        the harness lags one tick against this to record next-tick true
        values for the prediction audit (Section 3.2)

  ObjectObs:
    object_id: str              # persistent identity. HARNESS ONLY
    kind: str                   # ground-truth kind label. HARNESS ONLY
    occlusion_level: float      # 0.0 fully visible .. 1.0 fully
                                # occluded this tick. HARNESS ONLY (I2)
    features: { name: (present: bool, value: float | None) }
        Only extracted features appear; a type absent from the dict and a
        (False, None) entry are equivalent (attended locus, type not
        found -- e.g. occlusion). Present presence-only types may carry
        value None; value-carrying types carry a noisy float in [lo, hi].

### 2.4 LearnerScene (what the learner actually consumes)

Produced by gym_api.strip_and_shuffle(gym_scene, rng):

  LearnerScene:
    tokens: [ {features: {name: (present, value)}} ]   # NO object_id,
                                                       # NO kind
    relations: [ {i, j, name, value} ]   # indices into SHUFFLED tokens
    valence: float

The harness SHUFFLES token order every tick with its own seeded RNG and
remaps relation indices, so positional order cannot leak identity across
ticks (spec-faithful: the learner must do its own instance tracking).
The harness records the shuffle (token_idx -> object_id, kind) into
truth.jsonl for scoring; the learner never sees it.

--------------------------------------------------------------------------
## 3. The metrics harness
--------------------------------------------------------------------------

### 3.1 Events the learner must emit (in TickOutput.events)

Every event is a flat JSON-able dict with at least {ev, tick}. Required:

  match_committed   {token_idx, chain_id, concept_id, score, score_novelty,
                     runner_up_id, runner_up_score, n_candidates_scored,
                     via_fast_path: bool}
  novelty_won       {token_idx, chain_id, new_concept_id, score_novelty,
                     best_existing_id, best_existing_score}
  edge_acquired     {concept_id, edge_kind: feature|relation|rung, type}
  transform_acquired{concept_id, context_id, transform_type}
  context_matched   {context_id, score, score_novelty, n_candidates_scored}
  context_acquired  {context_id, n_members}
  prediction_emitted{chain_id, concept_id, context_id, rung: L1..L6,
                     channels: [{type, predicted_delta, pred_scale}]}
  prediction_resolved{chain_id, channels: [{type, observed_delta,
                     status: confirmed|failed|expired,
                     llr_vs_background}]}
                     observed_delta and llr_vs_background are null when
                     status = expired (chain died with the prediction
                     open, IC-18); expired channels are excluded from
                     success/failure rates and reported separately
  monitor_fired     {chain_id, concept_id, W, boundary}
  rearbitration     {chain_id, verdict: reassign|bifurcate|retain,
                     from_concept, to_concept, s_incumbent, s_winner,
                     s_shadow}
  bifurcation       {chain_id, parent_concept, new_concept, certificate}
  merge             {survivor_id, absorbed_id, lambda, theta_m, eta}
  rollup_fired      {concept_id, W_C}
  split             {concept_id, new_concept_id, lambda}
  context_monitor_fired {context_id, W}
  tick_summary      {n_concepts, n_contexts, n_tracks, p_new, p_new_ctx,
                     total_candidates_scored}   -- once per tick, always

### 3.2 Run log layout

  tmp/gym-experiment/runs/<run-id>/
    config.json      gym name, gym seed, harness seed, learner constants
                     (alpha_s0, rho_ret, v0, m_att), tick target, code
                     stage tag
    events.jsonl     one line per learner event (Section 3.1)
    truth.jsonl      one line per tick, harness-side (I2 schema):
                     {tick,
                      tokens: [{idx, object_id, kind, occlusion_level,
                                true: {feature: noiseless value},
                                true_next: {feature: value} | null}],
                      context_label,
                      events: [{name, object_ids}],
                      lineage: {old_object_id: new_object_id}}
                     true_next = the object's noiseless values at
                     tick+1 (prediction audit); null when the object no
                     longer exists at tick+1 (see lineage and IC-18).
                     Written with a one-tick lag from GymScene.true_state
                     so the gym never peeks ahead.
    ontology.json    final dump: all concepts (edges with (a,b), NG
                     tuples, w_e), contexts (ladders, relations,
                     successors), transforms, ledgers, aliases
    metrics.jsonl    written OFFLINE by analysis.py, one line per
                     1000-tick window plus one cumulative line

### 3.3 Offline purity / ARI (analysis.py)

Join match_committed events with truth.jsonl on (tick, token_idx). For
each window and cumulatively:
- Build the contingency table N[concept_id][kind] over committed matches
  (aliases resolved to survivors first).
- PURITY: map each concept to its majority kind; purity = sum of majority
  counts / total. Also report the inverse (kind -> majority concept
  recall) to catch collapse: purity alone is 1.0 when every token has its
  own concept, so BOTH numbers plus concept count are reported.
- ARI: standard adjusted Rand index over the same table (numpy
  implementation, no sklearn).
Context matching rate: same treatment on context_matched vs context_label
(one pair per tick).
Prediction: success rate = confirmed fraction over NON-EXPIRED
prediction_resolved channels (expired per IC-18 reported separately),
split by rung AND by channel; the confirm rule is IC-2 (LLR vs
background > 0, i.e. threshold-free), with the secondary noise-floor
diagnostic |err| <= 2*sqrt(2)*sigma_f reported alongside (both defined
in IC-2).

Baseline comparators (I4; required artifacts of EVERY run):
- APPEARANCE-ONLY BASELINE: numpy k-means (k = true kind count, seeded
  from the run config) and nearest-centroid clustering over per-token
  noiseless static feature vectors from truth.jsonl; purity/ARI computed
  with the same treatment as the learner's. Between-kind channel
  separations in sigma_f units reported alongside (critic O3/C3).
- PERSISTENCE BASELINE: replay L6 (identity deltas) against truth.jsonl
  true/true_next values for every resolvable channel; success rate under
  the same IC-2 confirm rule, reported PER CHANNEL and per kind class
  (so quantized or static channels cannot silently dominate, critic G2).
Every headline matching metric is interpreted against the appearance
baseline; every headline prediction metric against the per-channel
persistence baseline.
Also per window: concept/context creation rates, monitor fire rate,
bifurcation/merge/split counts, mean and max n_candidates_scored
(matching cost), tracking metrics (Section 4.3).

### 3.4 Failure-mode detectors (mission brief)

analysis.py prints explicit verdict lines:
- COLLAPSE: top concept's share of committed matches > 0.8 while ground
  truth has >= 3 kinds, or inverse-purity << purity.
- EXPLOSION: concept_count > 5x true kind count AND creation rate in the
  last window >= creation rate in the first quarter.
- PREDICTION FAILURE: success rate in final quarter below the
  per-channel persistence baseline (Section 3.3) on the majority of
  moving channels, or not improving.
- UNUSABILITY: monitor fire rate not falling; mean candidates scored
  growing superlinearly; context re-match rate ~ 0 late in the run.
- BASELINE NOT BEATEN (I4): cumulative purity/ARI <= the appearance-only
  clustering baseline, or final-quarter prediction success <= the
  persistence baseline on channels where objects actually change. Either
  way the test FAILS even if the raw rates look respectable.

--------------------------------------------------------------------------
## 4. Instance tracking without object_id
--------------------------------------------------------------------------

DECISION: the learner tracks instances purely by its own matching-based
tracking, exactly as spec 3.1's track-continuation interpretation defines.
This is not a harness convenience: it is part of the architecture under
test (chains are what monitors attach to), so it must be learner-side.

### 4.1 Mechanism

- A Track (chain) = {chain_id, committed concept, last observation
  (features with values), last tick seen, open predictions, monitor
  state, journal handle, encounter start}.
- Per tick, each token's interpretation set includes, for every live
  track t, "continuation of t" with weight w(g, concept of t) + w_id(g,t)
  where w_id sums over value-carrying types shared by the token and t's
  last observation: log St(d; T_t) - log St(d; B_delta) -- observed
  per-type delta d scored under t's asserted transform predictive (the
  transform selected for t last tick; persistence if none) versus the
  delta background (IC-6: applied to all shared value channels, not a
  privileged position channel -- the learner has no notion of position).
- Track capacity 1; new-track w_id = 0. Snapshot close runs the exact
  assignment over tokens x (tracks union new-track) (spec 2.6a).
- A track not bound to any token for more than G = 1 consecutive
  snapshot dies; its encounter ends. Instance-end semantics are IC-18:
  open predictions expire (status = expired, excluded from success/
  failure rates), monitor terminal wealth W_end is the wealth after the
  last resolved evidence event (no synthetic evidence for the
  disappearance itself), the rollup accrues from that W_end, and the
  journal awaits episode commit (IC-1 defines encounter/episode).

### 4.2 What the harness never does

The harness never passes object_id to the learner, never corrects tracks,
and never aligns chains for the learner. Tracking quality is measured,
not assisted.

### 4.3 Scoring tracking correctness (harness-side, offline)

From match_committed events (chain_id per token per tick) joined with
truth.jsonl (object_id per token per tick):
- CONTINUITY ACCURACY: over all (tick, chain) pairs where the chain was
  also bound at the previous tick, the fraction whose object_id equals
  the previous tick's object_id for that chain.
- CHAIN PURITY: majority-object_id purity of each chain's lifetime
  bindings, instance-weighted.
- SWAP COUNT per window: continuity violations where both objects
  involved were present both ticks (a genuine swap, not an exit/entry).
These are diagnostics: per the spec's swap-corruption bound (4.3), swaps
among same-kind objects should degrade gracefully; swaps across kinds
feed the monitors and should be rare or self-correcting. A tracking
continuity accuracy so low that monitors fire constantly is an
UNUSABILITY signal, but attribution (tracking bug vs architecture)
follows the mission's bug-first discipline.

--------------------------------------------------------------------------
## 5. Staged build plan
--------------------------------------------------------------------------

Each stage ends with a runnable smoke test; later stages never break
earlier tests. Golden anchor tests come from the spec's own worked
numbers, which makes fidelity checkable without trusting the implementer.

STAGE 0 -- skeleton and contract (stub everything).
  gym_api.py, harness.py skeleton, one trivial gym (single kind, 2
  features, no dynamics), a StubLearner that matches everything to one
  concept. Smoke: 100 ticks produce well-formed events.jsonl +
  truth.jsonl; analysis.py joins them and emits metrics.jsonl.

STAGE 1 -- edges.py + background.py (the math, unit-tested).
  Golden anchors from spec 3.1/4.3, exact to ~2 decimals:
  (a) one-shot re-recognition: R_f=256, sigma_f=2, q_f=0.1, birth NG
      (5,1,1,4), re-observation 5.3 at w_e=1/2 -> +4.67 nats;
  (b) first occlusion: fresh (2,1) edge, q_f=0.1, w_e=1/2 -> O_e =
      -0.378; 5-feature case totals +10.77;
  (c) symmetric absence: 12-edge fresh concept, 3 visible, q_f=0.5 ->
      +3.70, each absent term -0.182;
  (d) marbles ladder: thetas (7/8,7/8,6/8), base (0.50,0.27,0.20) ->
      LLR(3)=+3.06, LLR(2)=+0.57, LLR(1)=-1.20;
  (e) beta floor: 13+ identical quantized readings keep predictive
      scale^2 > sigma_f^2;
  (f) decay: repeated decay of a sculpted edge converges to the birth
      row with mu unchanged; sculpt-then-rollback restores bytes.

STAGE 2 -- single-object matching + concept acquisition.
  matching.py (full scan, no fast path), acquisition.py rows 1-2/5,
  graph.py concepts + attendance ledger, journal.py in pass-through mode
  (commit immediately). Gym: one object per scene, K kinds, no dynamics,
  no contexts (learner runs with a single default context). Smoke: from
  empty ontology over 2000 ticks, concept count converges to ~K, p_new
  falls, purity/ARI high, no explosion. This is the first real
  architecture evidence.

STAGE 3 -- scene layer + tracking.
  scene.py (insertion, Hungarian, repair), multi-object gym with
  persistent moving objects. Smoke: tracking continuity accuracy high on
  slow dynamics; three-identical-objects scene commits all to one
  concept (types, unlimited copies); count bookkeeping fires.

STAGE 4 -- contexts, transforms, prediction.
  contexts.py (argmax, ladders, pooled relations, successor edges),
  prediction.py (selection + ladder L1/L2/L3/L5/L6 + resolution),
  acquisition rows 3-4/6, background delta machinery. Smoke: a gym with
  2-3 recurring situation types acquires ~that many contexts, re-matches
  them (ruling #10 behavior: contexts re-match as themselves), and
  prediction success beats the harness persistence baseline on moving
  channels.

STAGE 5 -- monitors, journal for real, merge, forgetting.
  monitors.py (e-process, shadow, re-arbitration, rollup), journal.py
  deferred commit + masking + gating, merge.py, decay wired into
  touches. Golden anchor: a scripted cat-among-dogs sequence reproduces
  the spec 6.4 ORDER of outcomes (bold commit -> fire after ~3 distinct
  behavioral surprises -> bifurcate; second cat -> reassign, no cat_2;
  third cat -> wins on sight), checking orderings, not exact wealths.
  Smoke: duplicate-spawn storm resolves by merge with ledger
  re-accounting (spawn rate falls; final count ~ true kinds).

STAGE 6 -- full experiment runs.
  Two gyms of genuinely different character (per mission protocol),
  20k-50k ticks, >= 3 seeds each; runs/<run-id>/ artifacts complete;
  analysis.py verdict lines for every failure-mode detector. Optional:
  reification + a real positive-set index IF matching cost becomes the
  binding constraint (IC-5, IC-14) -- added only with the full-scan
  reference kept as an assertion oracle on sampled ticks.

Integration order rationale: the math (stage 1) is testable against the
spec's own numbers before any behavior exists; concept-level dynamics
(stage 2) can prove/disprove collapse and explosion cheaply before the
scene and context layers multiply state; monitors and the journal come
last because everything upstream must be stable for monitor fire rates
to mean anything.

--------------------------------------------------------------------------
## 6. Fidelity guardrails
--------------------------------------------------------------------------

- No tuned thresholds anywhere: any new constant must be added to
  implementation-choices.md with its derivation or an explicit [F] tag
  mirroring the spec ledger's classification.
- The learner is a pure function of (registry, config, scene stream):
  asserted by replaying a run's truth.jsonl-recorded shuffles and
  comparing events.jsonl byte-for-byte.
- Spec worked anchors are permanent regression tests (stage 1 and 5).
- Ground-truth isolation is structural: gym_api.strip_and_shuffle is the
  ONLY constructor of LearnerScene, and learner modules import nothing
  from gyms/ or harness.py (checked by a grep test in the smoke suite).
