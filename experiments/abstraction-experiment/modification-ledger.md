# Modification Ledger

Every intentional deviation from the four source documents (tex+rulings,
matching-clean-room spec, abstraction draft, shadow-monitor draft), and every
filling of a decision their registers leave open. Format per mission-brief.md.
The final report must include every entry with STATUS != rejected.

Seeded by the ARCHITECT at scaffold time (R2 start). All entries below are
FILLINGS of open register items -- smallest reasonable choices -- not
modifications. Charter rule 2.6: these are frozen before the first wave;
derived clocks are computed from them at wave registration.

--------------------------------------------------------------------------

FILL-1 encounter boundary -- what ends an encounter/tenure (SMD 2.7/SM-9
declares the consolidation guarantee CONDITIONAL on encounters ending;
AMD 9.2 item 2, DECISION 27; the F6/F10 open family)
  MOTIVATION: every dedup rule, monitor re-arm, and the AMD 5.2
    encounter-close arbitration presuppose a boundary the theory has
    not ruled; under immortal encounters the consolidation verdict is
    unreachable even for identical pairs.
  WHY IT SHOULD WORK: it reuses the two boundaries the copied codebase
    already has (track death per IC-18, episode close at committed-
    context change per IC-1), so no new machinery or constant is
    introduced and both grammatical dedup readings nearly coincide
    (the measured ~30x divergence arises only under never-ending
    encounters, which this filling excludes).
  HOW IT WORKS: CONCEPT TIER -- an encounter is the life of one track;
    it ends at track death (unbound > G = 1 snapshots) or episode
    close, whichever first; all dedup sets re-arm and encounter-close
    machinery (arbitration, M_i, W_over bands, journal commit) runs
    there. CONTEXT TIER -- a tenure ends exactly when the committed
    context changes; a monitor fire that re-elects the same incumbent
    does NOT close the tenure (the smaller reading of AMD DECISION 27).
  STATUS: proposed

FILL-2 verdict routing -- SM-1 scope = option (b) REVERSIBILITY
ASYMMETRY
  MOTIVATION: SM-1 must be filled before any executor is written; the
    recommended (a) makes ALL structural revision monitor-gated, but
    its first-sight abstraction depends on the PENDING early-hoist
    path (SM-11), which the draft itself forbids until adversarial
    review.
  WHY IT SHOULD WORK: (b) is the draft's own named conservative
    alternative: destructive edits (merge, dissolution) fire ONLY on
    monitor certification (closing the measured churn/wall classes),
    while reversible edits (hoist, devolve, adoption, eviction,
    override birth/retirement) may also fire from the AMD record
    comparisons -- keeping the abstraction draft's first-sight hoist
    without adopting the unproven early-hoist wealth bridge. A wrong
    reversible edit is cheaply invertible at ordinary prices.
  HOW IT WORKS: merge.py record verdicts execute reversible edits;
    destructive record verdicts are logged as pressure
    (executed=False). founding.py's destructive transactions accept
    only Section-21 certificates (SM-23 binding on certified support).
  STATUS: proposed

FILL-3 betting null scope -- SM-3 = reading (i) MODEL-SCOPED NULL
  MOTIVATION: the wealth construction must pick a null scope before
    any clock can be derived (charter F-8 freezes derived clocks from
    ledger fillings).
  WHY IT SHOULD WORK: reading (i) is the draft's recommendation, keeps
    every quoted clock (~27-event trigger, ~20-25-event distinctness,
    ~3-6-event guards) as written so no clock race needs re-derivation,
    and matches the model scope the identity monitors already declare.
    The narrowing (rare-extreme differentials outside the guarantee)
    is declared in every certificate.
  HOW IT WORKS: BettingWealth uses the variance-adaptive Robbins
    normal-mixture form; certificates record the sub-Gaussian scope
    declaration; the birth direction (pure LR) is untouched.
  STATUS: proposed

FILL-4 split/merge null coherence -- SM-24 = option (a) BAND-SHARE
  MOTIVATION: without a choice, a stationary sub-band real difference
    drives a perpetual split/consolidate oscillator (worked at
    rho = 0.5 in SMD 2.9) and KPI K22 (no oscillation) could fail on a
    correct build.
  WHY IT SHOULD WORK: band-share is the only closure that survived the
    draft's own review; it excludes the stationary oscillator by
    construction (re-split drift ~0.11 nats/event vs terminal band
    ~0.8 nats) at the declared price (split-side challenges against
    consolidation-born structures acquire the betting form and FILL-3's
    scope).
  HOW IT WORKS: ConsolidationCertificate freezes per-channel terminal
    bands; monitors.py runs the banded D_plus betting e-process in
    place of the pure-LR challenger wealth for challenges against
    certificate-carrying structures (never a margin subtracted inside
    a pure LR).
  STATUS: proposed

FILL-5 re-nomination damping -- SM-26 = option (a) CERTIFICATE-GATED
  MOTIVATION: permanent runner-up pairs (day/night after the hoist)
    re-satisfy nomination at every closure; without damping the
    lifetime false-merge budget grows linearly (order-one expected
    false destructive merges over ~1000 reopenings) and KPI K15/K18
    budgets become unpayable on long runs.
  WHY IT SHOULD WORK: (a) is a previsible screen, not a test -- no new
    constant (option (b)'s geometric ratio is a new declared constant,
    a larger footprint); reopenings become world-driven and finite in
    a stationary world while a genuinely changed world still reopens
    promptly.
  HOW IT WORKS: after CHALLENGE_DEAD, PairMonitorPool.nominate accepts
    the pair again only when the DistinctnessCertificate's certified-
    DIVERGENT channels show running drift back inside their recorded
    bands; reopen_count is retained provenance.
  STATUS: proposed

FILL-6 H_part scoring form -- AMD DECISION 2 = the PLACEMENT MARGINAL
  MOTIVATION: the three-way comparison cannot be coded without picking
    the marginal or the per-channel argmax.
  WHY IT SHOULD WORK: the marginal (logsumexp(ml_pool, ml_sep) - log 2
    per channel) is the draft's primary construction -- a proper
    Bayesian model average whose log 2 cost is derived from the uniform
    structural prior, not tuned; the argmax is listed only as the
    simpler alternative.
  HOW IT WORKS: merge.three_way_comparison computes log ML_part as the
    placement-marginal sum; the founding partition reads SHARED iff
    ml_pool >= ml_sep (AMD 2.4).
  STATUS: proposed

FILL-7 attendance priors in arbitration -- AMD DECISION 22 = option (i)
ACCEPT THE CONDITIONED CLAIM, as written
  MOTIVATION: matching and the encounter arbitration cannot be coded
    without deciding whether/where the tempered attendance prior
    enters.
  WHY IT SHOULD WORK: (i) is the zero-delta filling -- the token argmax
    keeps spec 3.1 verbatim (no apportionment amendment to AMD 7.3
    item 4, no scoping change), and the encounter-close arbitration
    runs on likelihood + override terms exactly as AMD 5.2 states it.
    The known attendance-gap trap (bootstrap misrouting below
    Delta_max ~ 3.9 nats) is accepted and MEASURED: KPI K6's misroute
    detector targets exactly this signature, so the wave record will
    show the author whether remedy (ii)/(iii) is needed.
  HOW IT WORKS: matching.py priors unchanged; hierarchy.
    arbitrate_encounter scores children/parent/fresh-child on
    likelihood + override terms + track continuity only; a hoist moves
    no attendance.
  STATUS: proposed

FILL-8 context co-activation cadence -- AMD DECISION 25 = spec 4.1
reading (argmax at every snapshot close)
  MOTIVATION: the context-tier nomination trigger must bind to one of
    the two spec readings (runner-up scores every scene vs only at
    monitor fires); the supply rates differ by orders of magnitude and
    derived clocks depend on the choice.
  WHY IT SHOULD WORK: the copied codebase already runs the context
    argmax at every snapshot close (spec 4.1 as implemented and
    gate-validated last campaign), so this reading is the zero-delta
    filling and gives the richer, better-measured event supply;
    per-pair persistent state (SMD 5) keeps the cost at the increment.
  HOW IT WORKS: contexts.py leaves the argmax cadence unchanged;
    tenure runner-up nomination reads winner/runner-up from every
    snapshot's argmax, deduplicated per tenure by pair.
  STATUS: proposed

FILL-9 scene-level channels -- AMD DECISION 28 / SM-16 = NOT ADMITTED
(theory as written)
  MOTIVATION: the context channel roster must be fixed before the
    context-tier marginals and the regime gyms are built.
  WHY IT SHOULD WORK: no context-scoped scene-value edge species
    exists in the tex or rulings -- admitting one is a tex amendment
    only the author can make (both registers say so). The measured
    regime signature (phase-dependent motion) is relational/transform
    evidence, so the flank attack and the birth route remain testable
    as derived; blindness to scene-only regimes is declared, and the
    W4 regime sidecar's visibility_class field scopes K18(iii)/K26 to
    in-theory-visible regimes so the blindness cannot masquerade as a
    mechanism failure.
  HOW IT WORKS: context channels are exactly AMD 10.1(a)-(e) minus
    scene-value edges; gyms record visibility_class per regime;
    scene-only-regime worlds are reported UNTESTABLE-by-design, never
    FAIL.
  STATUS: proposed

FILL-10 gym ground-truth derivation conventions -- W1/W2/W3/W4 sidecar
fields the charter requires but no source document defines a rule for
(charter Section 7; F-3 novelty classes; G7 supply audits)
  MOTIVATION: the sidecar schemas (interfaces Section 23) name fields
    -- novelty class, situation instance id, encounter/tenure boundary
    marks, template separations -- whose derivation from generative
    state the four sources never specify; the writers cannot be coded
    without fixing one rule per field.
  WHY IT SHOULD WORK: every rule below is computed from generative
    state already in GymScene (no new constants, no learner state), is
    the smallest reading of the charter text that names the field, and
    is auditable by replaying the gym alone.
  HOW IT WORKS: (a) NOVELTY CLASS of a newly live id: duplicate-respawn
    iff it arrives via a kind-preserving lineage entry (GC
    catch-respawn, ThreeTier molt); else new-kind iff its kind was
    never live this run; else new-individual-of-known-kind (GC grass).
    (b) SITUATION INSTANCE = "<type>#<spell>", spell = completed prior
    spells of that generative type; a spell starts when the per-tick
    type changes (which tick is also the TENURE BOUNDARY mark).
    (c) ENCOUNTER-END proxies = ids leaving the attended set or
    ceasing to exist that tick (world-side supply proxies for the G7
    audit; the learner-side FILL-1 boundary remains the theory's own).
    (d) TEMPLATE SEPARATIONS in noise units = |mean_a - mean_b| /
    sqrt(sigma_f^2 + jitter_a^2/2 + jitter_b^2/2) from the generative
    trait specs (jitter = generative per-tick sd, 0 for constants).
    (e) SCHEDULED-RE-ENCOUNTER records only in rotation-scheduled
    worlds (mule*, threetier*): re-entry to the attended set after an
    absence >= 2 ticks (rotation absences span hundreds of ticks; the
    guard skips same-tick artifacts only). (f) ThreeTier MOLT events
    log as kind_of_event "lineage-succession" (the schema vocabulary)
    with novelty class duplicate-respawn; ObjectWorld HATCH is a
    kind-changing lineage-succession and never duplicate-respawn.
    Implemented in src/sidecars.py; pure logging, twin-proven.
  STATUS: implemented
