# Abstraction + Shadow-Monitor Experiment -- Software Architecture

2026-08-04, ARCHITECT. Binding for R2 implementation. Companion to
src/interfaces.py (the typed contract; cite keys AMD / SMD / KPI /
FILL-n are defined there). The gym-experiment architecture.md carries
over for everything not amended here (module roles, event/run-log
conventions, ground-truth isolation, tracking).

BASELINE EVIDENCE: src/ is a byte-faithful copy of
experiments/gym-experiment/src/ (pycache dropped). Pre-implementation
smoke run runs/baseline-smoke-gc800-s1 (gridcreatures, 800 ticks,
seed 1, PYTHONHASHSEED=0) produced events.jsonl, truth.jsonl and
ontology.json BYTE-IDENTICAL to the same command run from the original
gym-experiment tree (reference copy retained in the session scratchpad;
identity verified by cmp). analysis.py runs end-to-end in the new
location (report.md present in the run dir). interfaces.py was extended
AFTER that verification; sections 1-17 are unchanged contract except
the explicitly cited additive fields. Post-extension re-verification:
a repeat smoke differs from the baseline ONLY by the new default-valued
serialized fields (provenance/holder_id on prediction channels;
committed_parent_id/coactivation on match_committed) -- stripping those
keys, all 15,265 event lines are identical, and truth.jsonl and
ontology.json are byte-identical. Twin proofs from Stage A onward
compare against the post-extension schema.

--------------------------------------------------------------------------
## 1. Module decomposition and FILE OWNERSHIP (five implementers)
--------------------------------------------------------------------------

Rule: NO TWO IMPLEMENTERS SHARE A FILE. interfaces.py is owned by the
ARCHITECT and frozen; a needed signature change is requested from the
architect, never edited in place. Cross-implementer calls go through
interfaces.py signatures only.

IMPL-1  HIERARCHY & STRUCTURE        files: graph.py, hierarchy.py (NEW),
                                            journal.py, background.py
  - Concept/ContextNode hierarchy fields (parent_link, child_ids,
    kind_records / kind_tenures, TenureRecord retention at R4 grain
    per AMD DECISION 23).
  - hierarchy.py: Hierarchy (effective_edge / effective_transform /
    ancestors / sculpt_target / descent_bound), OverrideAccumulator
    (W_over, leave-one-out null per AMD DECISION 6), MembershipAdvantage
    (M_i), PlacementStat (P_c), EtaAccumulator, arbitrate_encounter
    (AMD 5.2), override birth/retire application, eviction-precedence
    rule (AMD 5.3).
  - journal.py: journaled invertible MOVES (channel up/down, re-key,
    alias) extending the existing overlay journal; rollback must be
    exercised (AMD 7.3 item 5).
  - background.py + AttendanceLedger (in graph.py): LocalizedNovelty
    p_new_under(parent) sub-ledgers; fold-on-dissolution (AMD 7.3
    item 4).
  - The AMD 7.3 / 10.7 re-accounting checklist (items 1-13) is
    implemented HERE as one atomic transaction helper that Sections
    19/21 executors call; plus the flat-recompute invariant probe
    (AMD DECISION 13) used by KPI K11.

IMPL-2  SAMENESS & FOUNDING          files: merge.py, founding.py (NEW),
                                            edges.py
  - edges.py: unchanged math + logsumexp helper + any marginal-replay
    primitives.
  - merge.py: three_way_comparison (AMD 2; placement marginal per
    FILL-6), four-way root-parent argmax with S_adopt (AMD 5.3), pair
    admissibility (AMD 3.1), PairComparisonState, dead zones +
    third-place-incumbent convention (AMD 2.3), dissolution statistic
    D_i as ARBITRATION input only, FILL-2 routing (record verdicts
    execute reversible edits; destructive verdicts are logged
    pressure, executed=False). Existing two-way merge_verdict retained
    for the B-FLAT twin build only.
  - founding.py: sequential_floored_replay; apply_hoist,
    apply_adoption, apply_eviction, apply_devolve (reversible);
    apply_dissolution, apply_merge_certified (destructive,
    certificate-gated); SM-23 certificate binding at monitor-fired
    executions; all through IMPL-1's atomic re-accounting helper.

IMPL-3  SHADOW MONITORS              files: monitors.py,
                                            pair_monitors.py (NEW),
                                            contexts.py
  - pair_monitors.py: BandAccumulator, BettingWealth (Robbins mixture,
    FILL-3 model-scoped null), StreamWealths, ChannelLedgerEntry,
    PairMonitor, PairMonitorPool (nomination SM-8 top-two-only;
    verdicts; SM-11/SM-23 execution selector calling founding.py;
    SM-22 starved-stream reversible cap; SM-14 alias following; SM-13
    lifecycle incl. decay retirement; FILL-5 certificate-gated
    re-nomination), dissolution monitors (b_is_inherited_view).
  - monitors.py: identity monitors unchanged EXCEPT (a) the monitor
    attribution rule under inheritance (AMD 4.5 / DECISION 14:
    inherited-prediction disconfirmation feeds W_over via an IMPL-1
    callback; override disconfirmation feeds the identity monitor) and
    (b) FILL-4 band-share: challenges against consolidation-born
    structures run the banded D_plus betting form in place of the
    pure-LR challenger wealth (certificate lookup).
  - contexts.py: context argmax unchanged (FILL-8 cadence: spec 4.1
    at-snapshot-close, as the copied code already does);
    TenureBirthMonitor (SM-15 birth branch + VirtualShadowState +
    SM-17 rollup); tenure runner-up nomination feed; tenure boundary
    per FILL-1.

IMPL-4  MATCHING / ACQUISITION /     files: matching.py, scene.py,
        PREDICTION / TICK LOOP              acquisition.py,
                                            prediction.py, learner.py
  - matching.py: hierarchy-aware candidate scan (bound-and-verify
    descent via Hierarchy.descent_bound; LLR factorization through
    effective structure); fresh_child interpretations (AMD 5.1);
    co-activation detection (both-beat-novelty) feeding
    MatchCommitted.coactivation and nomination.
  - scene.py: unchanged binding; encounter boundary (FILL-1) surfaced
    to the tick loop.
  - acquisition.py: ESCAPE_LADDER extension (fresh-child rungs both
    tiers, AMD DECISION 8/26); fresh-child founding via
    arbitrate_encounter outcome; bifurcation newborns born as siblings
    with record fold-in at birth (AMD 6 pin / DECISION 12).
  - prediction.py: rung L4 becomes the real inheritance walk
    (effective_transform); provenance/holder_id on PredictedChannel
    (KPI K25(v)).
  - learner.py: the tick-loop deltas of Section 2; LearnerConfig gains
    mode "b-flat" (KPI W9 ablation twin: abstraction + pair monitors +
    birth branch disabled = the carried gym-experiment learner).
  - Prediction-resolution attribution split (AMD 4.5) is computed here
    and dispatched to IMPL-1 (W_over) / IMPL-3 (identity monitor).

IMPL-5  GYMS / HARNESS / ANALYSIS    files: harness.py, gym_api.py,
        (the KPI Section 7 work list)       gyms/* (incl. new worlds),
                                            analysis.py, trace.py,
                                            sidecars.py (NEW),
                                            oracle.py (NEW)
  - sidecars.py: TruthSidecarRecord (W1), HierarchySidecar (W2a),
    DuplicateEventRecord (W3), RegimeSidecarRecord (W4),
    PairOracleRecord (W8 via oracle.py); harness-side only, pure
    logging, byte-identity-twin proven (KPI W10 discipline).
  - gyms/: emit degraded-channel lists (W7); situation instances (W5);
    late-shared channel plant world (W6); ONE true 3-level world
    (W2b); wall-size regime variants (W4); novelty log with class
    (W1/F-3).
  - harness.py: sidecar wiring; --config b-flat twin support (W9);
    run-dir layout unchanged plus truth_sidecar.jsonl, regime.jsonl,
    duplicates.jsonl, hierarchy_truth.json, pair_oracle.json.
  - analysis.py: (tier, id) alias maps from structural events
    (Section 22 note); proj_kind / D-LINEAGE projections; KPI metric
    computations and baselines (B-APP, B-PERS carried).

--------------------------------------------------------------------------
## 2. Learner tick-loop deltas (spec Section 2 steps, amended)
--------------------------------------------------------------------------

Carried 9-step loop with these insertions (numbering = spec 2):

  step 3 (candidates): candidate set = roots + parents, DESCENDING
    into a parent's children only when parent score + descent_bound
    could beat the current best (AMD 9.1 item 5). Per surviving parent
    add the fresh_child interpretation (AMD 5.1). LLRs read effective
    structure (one parent evaluation shared by siblings).
  step 5 (prediction resolution): each resolved channel is attributed
    (AMD 4.5): inherited holder -> W_over(child, channel) increment
    (leave-one-out null); own override/edge -> identity monitor as
    today. Pair monitors cross-score the SAME deduplicated event
    read-only (SM-4/SM-6); dedup keys re-arm per FILL-1 encounters.
  step 6 (snapshot close): token-grain commits obey AMD 5.2: kinds
    win glimpses; ties never write into a child. After the commit
    argmax, co-activation events (winner + runner-up both beat
    novelty) nominate at most ONE pair (SM-8); near-spawn nominates
    after any acquisition; sculpts land per Hierarchy.sculpt_target
    (exactly-once, AMD 8).
  step 7 (predict): transform selection walks (C,K) -> ancestors ->
    fallback ladder; emissions carry provenance.
  step 8 (monitor boundaries): context tenure monitor first
    (TenureBirthMonitor; fire -> re-arbitration incl. BIRTH branch,
    SM-15), then chains by decreasing wealth (carried discipline);
    then PairMonitorPool.verdicts -- consolidation fires execute per
    SM-11/SM-23 through founding.py; challenge deaths close with
    certificates.
  step 9 (episode/encounter close, FILL-1): per closing encounter --
    fresh-child arbitration (AMD 5.2) and journal commit under the
    winner; M_i evaluation (eviction precedence over dissolution,
    AMD 5.3); W_over band checks -> override birth/retire; override
    retirement triggers the child's dissolution-monitor evaluation.
    Per closing tenure: tier analogs one level up (AMD 10.5), SM-17
    rollup fold, tenure-record retention (R4 grain).
  event-driven (no scans anywhere): P_c hoist/devolve checks on
    channel evidence events; dissolution-monitor evaluation on
    ancestor-pair co-activation and override retirement; all
    reversals under the fresh-evidence rule via provenance tags.
  every structural edit: ONE atomic transaction through IMPL-1's
    re-accounting helper (AMD 7.3 items 1-13 + SM-14), journaled with
    exercised inverse; the invariant probe may run in debug builds.

--------------------------------------------------------------------------
## 3. Integration order (small runs first, mission rule 3)
--------------------------------------------------------------------------

  Stage A (IMPL-1 + IMPL-5 in parallel):
    A1. Hierarchy scaffolding with NO triggers wired: empty-hierarchy
        build must be byte-identical to the baseline smoke (twin
        proof).
    A2. Sidecars W1/W2a/W3/W7/W8 + b-flat twin plumbing (W9); pure-
        logging byte-identity proof.
  Stage B (IMPL-2): three-way/four-way comparison + founding
    transactions, fired from the EXISTING co-activation/near-spawn
    call sites (reversible edits only, FILL-2). Debug on gridcreatures
    800-2k ticks: first lawful hoists/adoptions, K11 invariant probe
    clean.
  Stage C (IMPL-4): fresh-child ladder, effective-structure matching +
    prediction, encounter arbitration. Debug: K6 kind-landing and K25
    transfer signatures on small runs.
  Stage D (IMPL-3): pair monitors, dissolution monitors, band-share,
    birth direction + rollup. Destructive edits become reachable ONLY
    here. Debug: K14 true-duplicate completion and K26 night birth on
    small worlds.
  Stage E: integration freeze -> fidelity gate (mission rule 4) ->
    W2b/W4/W5/W6 dedicated worlds -> waves.

  Merge discipline: stages land in order; each stage ends with (i) the
  800-tick smoke, (ii) its twin/regression proof, (iii) a ledger sync
  (any new filling recorded BEFORE the next stage starts, KPI 2.6).

--------------------------------------------------------------------------
## 4. IMPL-5 addendum: KPI scoring and the wave manifest (src/kpi.py)
--------------------------------------------------------------------------

2026-08-04, IMPL-5. src/kpi.py implements the kpi-charter.md register
(K1-K28), the Section-4 pairing table, the Section-5 per-wave rule,
the F-4/AN-2b power guards, and kpi-report.md rendering. analysis.py
was extended additively: `_alias_resolver_tiered` (charter 2.4
C7-extended alias discipline, keyed by (tier, id): merge and
dissolution alias; adoption/eviction preserve identity; hoist mints a
new id) and the Section-22 abstraction event species in the windowed
count rows. Old-run outputs gain zero-valued keys only.

CLI:  python3 -m src.kpi <run_dir> [--b-flat <twin_dir>]   (single run)
      python3 -m src.kpi --manifest <wave.json>            (wave mode)
      python3 -m src.kpi --self-test                       (worked numbers)

### 4.1 Wave manifest format (registration BEFORE launch, charter W-1)

One JSON file per wave, retained with the wave's evidence. Fields:

  wave_id          string; report is written next to the manifest as
                   kpi-report-<wave_id>.md.
  registered       ISO date of registration (before any run launches).
  exercises        list drawn from {"base","context","regime","plant",
                   "occlusion"}: which dedicated-wave machineries this
                   wave's worlds exercise. Drives the W-1 completeness
                   check: every Tier-1 KPI whose condition is in this
                   set (or unconditional) MUST appear in target_kpis.
  target_kpis      the registered target set. kpi.py refuses silent
                   omissions (W-1) and missing Section-4 counterparts.
  ledger_fillings  object naming the frozen FILL-n choices the clocks
                   derive from (charter 2.6); informational copy.
  alpha_e          the declared monitor error rate (ledger; 1e-3).
  derived_clocks   the pre-registered clock register. MUST equal
                   src.kpi.derive_clock_register(alpha_e) -- kpi.py
                   re-derives at scoring time and reports any mismatch
                   as an F-8 charter violation on the wave.
  runs             list of {run_dir, b_flat_dir?, world, seed, ticks,
                   resampling?, long_horizon?}; paths relative to the
                   manifest's directory. b_flat_dir names the W9
                   ablation twin (same seed/world).

Example:

    {"wave_id": "w1-small", "registered": "2026-08-05",
     "exercises": ["base"],
     "target_kpis": ["K1","K2","K3","K4","K5","K6","K7","K10","K11",
                      "K14","K15","K16","K17","K18","K19","K20","K21",
                      "K22","K23","K24","K25","K28"],
     "ledger_fillings": {"FILL-3": "model-scoped", "FILL-4":
       "band-share", "FILL-10": "crossing-arithmetic"},
     "alpha_e": 0.001,
     "derived_clocks": {"pair_trigger_events_per_stream": 27,
       "per_channel_shared_events": 27,
       "distinctness_events_at_rho_1p74": 19,
       "guard_events_at_margin_2p5": 3},
     "runs": [{"run_dir": "../runs/w1-gc20k-s1",
               "b_flat_dir": "../runs/w1-gc20k-s1-bflat",
               "world": "gridcreatures", "seed": 1, "ticks": 20000}]}

### 4.2 Verdict semantics in the module

Clause grain carries the charter verdicts (2.1). KPI-level aggregate:
FAIL dominates; else UNDERPOWERED; else PRECONDITION-EMPTY; else PASS
iff at least one clause judged PASS; else NOT-EXERCISED. Clauses a run
cannot score (missing sidecar/artifact) report NOT-EXERCISED with the
missing item NAMED -- the adversarial evaluator reads them from the
report; W-4 accumulation at wave grain flags Tier-1 KPIs unpowered on
every run as UNTESTED (blocks VALID, never converts to FAIL).

Sidecar-location conventions this module reads (gym implementers emit
them here): W6 plants at hierarchy_truth.json key "late_shared_plants"
= [{channel, onset_tick, founder}]; W5 shared template at key
"situation_type_template" = [channel, ...]; W7 degraded channels as a
"degraded_channels" list on each truth.jsonl token. Statistical rng
seed = harness_seed + 20260804 (FILL-11).
