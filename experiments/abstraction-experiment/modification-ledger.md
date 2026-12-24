# Modification Ledger

Every intentional deviation from the four source documents (tex+rulings,
matching-clean-room spec, abstraction draft, shadow-monitor draft), and every
filling of a decision their registers leave open. Format per mission-brief.md.
The final report must include every entry with STATUS != rejected.

NUMBERING REPAIR (gate-R3 finding B-4, 2026-08-04): two implementer series
had collided on FILL-10/11/12. The KPI-implementer series is RENUMBERED into
the single global sequence; the sidecars/abstraction-core series keeps its
numbers. Mapping (old KPI-series name -> new name):
  FILL-10 (derived-clock crossing arithmetic)  -> FILL-25
  FILL-11 (analysis-side ground-truth conventions) -> FILL-26
  FILL-12 (B-APP baseline determinism)         -> FILL-27
All code citations updated (kpi.py cites FILL-25/26/27; sidecars.py,
hierarchy.py, merge.py, learner.py cite the first series). Four miscited
bare numbers found during the repair were also corrected in code:
acquisition.py/matching.py cited "FILL-10" for the MOD-1 apportionment
(now MOD-1); hierarchy.py/merge.py cited "FILL-10" for the record-tier
channel keys (now FILL-11); merge.py cited "FILL-11" for the w_e pooling
convention (now FILL-12). INT-FILL-3 is reclassified INT-MOD-3 (gate-R3
finding B-7; no code citations existed).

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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
  STATUS: implemented (gate-R3 B-5 status repair: verified load-bearing in the audited build)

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

--------------------------------------------------------------------------
Entries below appended by the ABSTRACTION CORE implementer (hierarchy.py,
graph.py, merge.py), R2 stage B.

MOD-1 attendance apportionment at hoist -- AMD DECISION 22 remedy (ii),
AMENDING FILL-7's clause "a hoist moves no attendance" and AMD 7.3
item 4 (task directive for the abstraction-core module)
  MOTIVATION: AMD 4.2's worked bootstrap trap -- with no apportionment
    a newborn parent sits at a~ ~ 1 against mature children near
    n_max, the tempered-prior gap (up to Delta_max ~ 3.9 nats) routes
    unfamiliar tokens INTO a mature child outright, and each misrouted
    commit feeds that child's attendance so the gap never closes.
  WHY IT SHOULD WORK: it is the draft's own pinned remedy sketch (4.2
    remedy (ii)): a CONSERVED transfer -- each historical attendance
    event counted exactly once, on exactly one node, never a
    duplicating sum. The split fraction is NOT a new tuned constant:
    under the DECISION-2 uniform structural placement prior (1/2, 1/2
    per channel placement) each historical event is equally
    attributable to the kind and to the child, so each child transfers
    HALF of its decayed attendance mass (expectation of the uniform
    per-event placement). Totals are exactly preserved (global n~,
    per-context n~_X, and all a~ sums -- asserted in the merge.py
    self-test), so p_new and every normalizer are untouched.
  HOW IT WORKS: AttendanceLedger.apportion_to_parent(parent, children)
    (graph.py): each child's decayed a~ mass and per-context a~_{C,X}
    masses halve, the halves accrue to the parent (att bookkeeping
    integer-halved; parent's N1~ removed at att >= 2 per the ordinary
    rule); called from merge.apply_hoist immediately after the single
    on_created, both tiers. FILL-7's other clauses (token argmax prior
    unchanged; arbitration likelihood-only) are untouched; the K6
    misroute detector still monitors the residual gap.
  STATUS: implemented

MOD-2 leave-one-out inherited null without interleaved decay replay --
AMD 4.4 / DECISION 6 computed by sufficient-statistic inversion
  MOTIVATION: DECISION 6's exact counterfactual requires replaying the
    ancestor edge's decay events INTERLEAVED with the surviving
    updates in journal order; the journal's move extension is owned by
    another module and per-edge decay events are not yet exposed to
    this one.
  WHY IT SHOULD WORK: hierarchy.leave_one_out_ng subtracts the tested
    child's (n, sum, SS) contributions from the ancestor NG by
    conjugate inversion -- EXACT whenever no decay event interleaves
    the removed updates (the dominant young-hierarchy case), and the
    same acceptance already granted to the carried _fresh_ng inversion
    (R4-F1-5: decayed counts read as effective evidence). The
    self-contamination bias DECISION 6 exists to remove is fully
    removed; only the decay interleaving is approximate.
  HOW IT WORKS: leave_one_out_ng(ancestor_ng, child_n, child_sum,
    child_ss, sigma_f) -> NGSummary or None (None when the child was
    the whole chain: no null remains); merge.apply_channel_hoist's
    override-founding replay uses the same leave-one-out discipline
    on the pooled posterior (others' records only).
  STATUS: implemented

FILL-11 record-tier channel keys -- "f:<type>" and "t:<type>" (no
context slot) for the three-way comparison, P_c, and D_i
  MOTIVATION: AMD 2.2's channel definition keys transform channels
    "under a given context key", and Section 21 fixes
    "t:<ctx>:<type>" for pair-monitor ledgers -- but InstanceRecord
    (the record basis every AMD marginal replays) stores
    transform_outcomes by bare type with no context, so the record
    tier cannot honor the context-keyed form without amending the
    carried record schema.
  WHY IT SHOULD WORK: smallest reasonable -- it reuses the carried
    record schema unchanged (the existing spec-8.3 merge test already
    scores transform outcomes by bare type over the same records), so
    record-tier comparisons and the carried Lambda machinery read one
    basis; the context-keyed grain remains fully live where its data
    exists (the Section 21 monitor ledgers).
  HOW IT WORKS: merge.ml_record_channel / record_channels use
    "f:<type>" and "t:<type>" at the concept tier; TenureRecord keys
    verbatim at the context tier ("agg:<ca>|<cb>|<rt>",
    "tx:<cid>:<type>", "rung:<cid>:<j>", "succ:<action>:<dest>").
  STATUS: implemented

FILL-12 hoist founding details the draft leaves open -- provenance
weight, decay stamps, and live-store transform pooling
  MOTIVATION: AMD 2.4 pins presence/value founding replays but is
    silent on the hoisted edge's provenance weight w_e and decay
    stamp, and the record store carries no per-context transform
    streams to replay for the shared-transform re-key.
  WHY IT SHOULD WORK: each choice is the carried codebase's existing
    pooling convention, not a new rule: w_e = max over the children's
    moved edges (the apply_merge / _pool_value_edge_into convention);
    pooled counters carry the members' LATEST lazy-decay stamp (the
    _pool_transforms round-2 convention -- AMD 7.3 item 7: retired
    copies must not keep decaying or counting); shared transforms
    re-key to the parent pooled per (context, semantic type) from the
    live summaries ("the summaries ARE the replay", spec 5.2 note --
    the same acceptance as the context-tier backstop).
  HOW IT WORKS: merge.apply_hoist / _move_transforms_of_type /
    _pool_transform_group.
  ADDED (gate-R3 DEV-4, same family): the OVERRIDE-BIRTH founding
    w_e -- AMD 4.4 pins the override's NG/presence founding replay
    but is silent on its provenance weight; learner._found_override
    founds the override edge with the inherited holder's CURRENT
    w_e, and apply_channel_hoist reuses the pooled w_e for the
    overrides it founds (the same max-pooling convention as above).
  STATUS: implemented

FILL-13 context-tier store-grain simplifications in founding moves
  MOTIVATION: two context-tier stores do not decompose to the
    per-channel grain the AMD 10.2 founding moves are written at:
    member count-ladders are per-concept LIST structures (moving one
    rung Beta out of the middle would corrupt rung indexing), and
    TenureRecord carries no successor stream (transition channels
    have no record-tier comparison basis).
  WHY IT SHOULD WORK: smallest reasonable readings that keep every
    store well-formed: (a) the first certified-shared rung channel of
    a member moves that member's WHOLE ladder to the kind, pooled
    rung-wise (rungs are conditional on the previous rung, so the
    ladder is the store's atomic unit); (b) succ:* channels enter the
    three-way comparison only through live-store pooling at execution
    (apply_hoist pools certified-shared successor Betas at the kind;
    destinations never re-pointed, AMD 10.7), and are absent from the
    record-tier marginals -- a declared narrowing, visible to the
    fidelity gate, not a silent omission.
  HOW IT WORKS: merge.apply_hoist context branches ("rung:"/"succ:");
    merge.ml_record_channel scores rung channels from count_rungs and
    has no succ form.
  STATUS: implemented

MOD-3 betting wealth mixture is ONE-SIDED (half-normal over lambda >= 0)
-- corrects the notes' closed form (shadow-monitor-notes-math 5.1(b))
  MOTIVATION: the notes' Robbins mixture integrates a MEAN-ZERO normal
    prior over lambda, i.e. includes negative-lambda components; a
    negative-lambda factor exp(lambda X - lambda^2 v/2) is not a
    supermartingale under the one-sided null E[X|past] <= 0 (take
    X = -c always: the factor's expectation exceeds 1), so the
    two-sided closed form is invalid for every one-sided wealth in
    SMD 2.4.
  WHY IT SHOULD WORK: each lambda >= 0 component IS a supermartingale
    under the FILL-3 sub-Gaussian null (E[exp(lambda X)] <=
    exp(lambda E[X] + lambda^2 v/2) <= exp(lambda^2 v/2)), and a fixed
    mixture of supermartingales is one; truncating the prior to the
    valid half-line is the smallest change that restores validity.
  HOW IT WORKS: shadow_monitors.BettingWealth: log W = S^2/(2(V+v0))
    - 0.5 log(1 + V/v0) + log(2 Phi(S/sqrt(V+v0))); the extra Phi term
    tends to +log 2 for large positive S (clocks move by < 2 events)
    and holds W below 1 for negative S.
  STATUS: implemented (self-tested: 3.1/3.2 clocks reproduced)

FILL-14 betting cold start -- when the first bet is placed (SMD 2.5 and
the notes leave the pre-variance-estimate regime unstated)
  MOTIVATION: the variance-adaptive bet needs a previsible empirical
    variance of past payoffs; none exists at the first events, and a
    2-sample estimate makes a ~14x within-scope scale underestimate a
    ~20 percent event per wealth -- measured in the self-test as
    equivalent channels spuriously certifying DIVERGENT in 3-4 events.
  WHY IT SHOULD WORK: bets of size zero are trivially valid, so
    deferring betting costs only clock; five past payoffs is the
    smallest count at which the fake-crossing-scale underestimate is a
    sub-1 percent event (chi-square(4) tail), and the quoted clocks
    absorb the ~5-event delay (measured trigger median 56 vs the ~27
    expected-growth figure, which also carries min-of-eight walker
    dispersion).
  HOW IT WORKS: BettingWealth.bet: the first five payoffs feed the
    Welford estimator only; v0 = the first estimate, floored at the
    float64-hygiene 2^-52; V accumulates the previsible running
    estimate thereafter.
  STATUS: implemented; AMENDED by W3R-FILL-2 (wave-3 cure round) under
    route flag "b" -- the length is now DERIVED from alpha_e instead
    of the fixed sub-1-percent tail. At alpha_e = 1e-3 the derivation
    lands on the SAME value (5), so route "b" is behavior-identity at
    the campaign alpha; the amendment replaces the constant's
    justification, not its value.

FILL-15 band-seed mixing form -- SM-2 says the seed "decays out on the
ordinary schedule" but not how it mixes with measured fluctuation
  MOTIVATION: BandAccumulator needs one rule joining the 0.798 x
    floor/scale seed and the accruing centered MAD.
  WHY IT SHOULD WORK: entering the seed as ONE pseudo-event whose
    weight decays by rho_ret per effective-evidence step is the
    smallest rule with the declared limiting behavior (band = seed
    when no events; band -> measured MAD as evidence accrues) and adds
    no constant (weight 1 = one event, the natural unit).
  HOW IT WORKS: delta() = (seed*w_seed + mad*n_eff)/(w_seed + n_eff);
    decay(steps) contracts w_seed and n_eff by rho_ret^steps.
  STATUS: implemented

FILL-16 monitor retirement grain -- SM-13 decay retirement "on the
inherited effective-evidence schedule" without a cap constant
  MOTIVATION: SMD 2.9 bounds live monitors by decay retirement but
    names no retirement condition.
  WHY IT SHOULD WORK: a monitor whose decayed effective evidence falls
    below ONE event has had its entire accumulation forgotten; one
    event is the attendance-floor unit the theory already uses (a~
    floored at 1), so no new constant enters.
  HOW IT WORKS: PairMonitor.n_eff += 1 per scored event, contracts by
    rho_ret^steps in PairMonitorPool.decay_all; monitors with events
    and n_eff < 1 close as RETIRED.
  STATUS: implemented

FILL-17 dissolution-monitor verdict basis -- SMD 3.3 vs the SM-5 mutual
quantifier for (child, parent-inherited) pairs
  MOTIVATION: the parent's inherited VIEW has no own-population stream
    at the child's grain, so the SM-5 both-streams quadruple can never
    fire and dissolution would be unreachable (the SM-22 starved cap
    would also bar it as destructive).
  WHY IT SHOULD WORK: SMD 3.3 states the dissolution verdict on the
    child's stream alone ("the child's own structure and the parent's
    inherited structure are predictively interchangeable ON THE
    CHILD'S STREAM, and both beat fallback"); the b-side is a VIEW of
    the same population, not a second structure, so the mutual
    quantifier degenerates by construction, not by relaxation.
  HOW IT WORKS: PairMonitor(b_is_inherited_view=True): consolidation =
    stream-a min-of-four crossing -> routes to apply_dissolution with
    the certificate (FILL-2 destructive gate); D_plus crossing on
    stream a (child materially better at home, with a certified
    DIVERGENT channel) closes as challenge death = override-birth
    pressure.
  STATUS: implemented

FILL-18 certificate band freeze -- which per-stream terminal band the
ConsolidationCertificate records (SMD 2.8 has one band per stream)
  MOTIVATION: FILL-4 band-share needs ONE frozen per-channel constant;
    the ledger holds two (band_a, band_b).
  WHY IT SHOULD WORK: the LARGER of the two is the conservative
    anti-oscillation choice (the challenger must clear the wider
    measured resolution), mirroring the SM-2 larger-scale tie-break
    idiom; channels outside the certificate's exercised support carry
    band 0 -- the betting form with no margin, the least protection
    consistent with never protecting unexercised structure.
  HOW IT WORKS: ChannelLedgerEntry.terminal_band() = max(band_a,
    band_b) at closure; monitors.IdentityMonitor(terminal_bands=...)
    reads .get(channel, 0.0).
  STATUS: implemented

FILL-19 reopen-screen accumulator -- the FILL-5 "running drift observed
back inside the band" made concrete
  MOTIVATION: FILL-5 names a previsible screen but no accumulator; a
    closed pair has no live monitor to measure drift with.
  WHY IT SHOULD WORK: the co-activation cross-score differential is
    free (matching computes both scores, SMD 2.9 COST), previsible,
    and exactly the quantity the certificate bounds; requiring every
    certified-DIVERGENT channel to show post-closure running mean
    inside its recorded terminal band, each with at least one
    observation, is the smallest complete reading of SM-26(a).
  HOW IT WORKS: PairMonitorPool.note_pair_drift feeds per-channel
    running means keyed to the DistinctnessCertificate; nominate()
    consults the screen, increments reopen_count, clears the screen on
    reopen.
  STATUS: implemented

FILL-20 challenge death requires a nonempty certified-DIVERGENT set --
completing SM-21's certificate content
  MOTIVATION: the pair-level D wealths pool heterogeneous channels;
    right after the FILL-14 cold start a first extreme differential on
    a not-yet-seen channel (the SM-3 contamination shape arising
    WITHIN the family) can cross both home D wealths and close a mixed
    pair with an all-OPEN ledger -- a DistinctnessCertificate with no
    divergent channels, which is vacuous (SM-21 defines the
    certificate BY its divergent channels) and would jam the FILL-5
    reopen screen.
  WHY IT SHOULD WORK: waiting for one per-channel DIVERGENT
    certificate (its own ~20-25-event clock on homogeneous per-channel
    evidence) makes the closure carry exactly the content SM-21
    promises, at no cost to the quoted distinctness clock (the
    per-channel and pair-level crossings coincide on single-channel
    divergence, the worked 3.2 case).
  HOW IT WORKS: PairMonitorPool.verdicts: challenge death (and the
    dissolution monitor's override-birth closure) additionally
    requires any(channel.state == DIVERGENT).
  STATUS: implemented (self-tested: mixed pair keeps its partition
    seed; 3.2 clock measured 30 events)

FILL-21 execution-selector completion -- SHARED+OPEN-only fires defer
(SM-11's hoist clause read as the certified-mixed-signature outcome)
  MOTIVATION: read literally, "hoist when SHARED nonempty with
    DIVERGENT or OPEN remainder" executes a hoist at the FIRST SHARED
    certificate of every multi-channel pair (some channel always
    certifies first), making the all-SHARED full merge unreachable and
    contradicting SMD 2.8/3.1's per-channel-clocked full merge
    (~27 events of EACH exercised channel) and 4.4's duplicate
    night-contexts completing a merge.
  WHY IT SHOULD WORK: deferral (stay ARMED, keep earning) is SM-11's
    own all-OPEN device extended to the not-yet-decided remainder;
    hoist still fires the moment a DIVERGENT certificate exists (the
    mixed signature the hoist exists for), and full merge fires when
    every exercised channel is certified SHARED (DEAD excluded both
    directions) with nothing outside exercised support. A channel
    riding OPEN forever (at-fallback, SMD 2.8) keeps the pair ARMED --
    conservative, closed later by decay retirement if traffic lapses.
    Not SM-23 keep-separate: nothing certified is vetoed.
  HOW IT WORKS: PairMonitorPool._consolidation_fire: starved -> hoist
    (SM-22 cap); any DIVERGENT -> hoist; all certified SHARED/DEAD ->
    full merge if no residue else hoist; otherwise ARM and defer.
  AMENDED (wave-1 REM-1, 2026-08-05): the "any DIVERGENT -> hoist"
    clause is STRUCK. Wave 1 measured it as the largest single failure
    driver (D-1): the FIRST divergent certificate -- including the
    phase- and maturity-confounded ones of D-1b -- converted every
    still-being-earned duplicate pair into a structure-ADDING hoist
    (0 certified full merges across all six scored runs against
    332-5884 nominated true-duplicate pairs each). The amended
    selector decides the shape ONLY at FULL certification: every
    exercised channel SHARED / DIVERGENT / DEAD. Any OPEN remainder
    (whatever mixture of certificates it already holds) ARMs and
    defers -- the pair keeps earning on the same frozen 27-event
    per-channel clock (no clock re-derivation). At full
    certification: full merge iff no DIVERGENT, at least one SHARED,
    and no residue outside exercised support; else hoist (the
    certified mixed signature SM-11's hoist exists for). GUARD
    (FILL-20-consistent, smallest addition): a fully-certified ledger
    with NO SHARED channel (all DEAD, or DIVERGENT+DEAD without a
    challenge-death crossing) defers to decay retirement -- there is
    no shared payload to lift and no certified identity to merge, so
    executing any shape on it would be a zero-evidence structural
    edit. Applies tier-symmetrically (REM-7): the context tier uses
    the same _consolidation_fire.
  STATUS: implemented (REM-1). Self-tested with the real selector and
    residue enumeration: an all-SHARED pair with matching committed
    structure defers, then FULL-MERGES; a member holding an
    uncompared transform type is residue -> hoist; mixed pair hoists
    only at full certification. CONFIRMATION RUNS AND A RECORDED
    DEVIATION (2026-08-05, runs/rem124-mule-t2000-s{1,2,3},
    runs/rem124-gridcreatures-t2000-s1, all 2000 ticks, PYTHONHASHSEED
    =0): the REM-1 selector operates as specified -- mule monitor
    consolidations became 9/7/11 deferrals + 5/11/1 dissolutions with
    ZERO premature hoists (wave-1 same-window baseline: 41 monitor
    hoists, all starved), GC monitor hoists fell 366 -> 1 -- but the
    work order's expected "certified FULL MERGES > 0 on mule
    true-duplicate pairs" did NOT materialize organically (0 on all
    three seeds). DRIVING QUANTITY IDENTIFIED from the run artifacts:
    early terminal DIVERGENT certificates on (newborn, veteran)
    pairs -- certified at n_a+n_b <= 12 events, ticks 9-44, in some
    cases with ONE STREAM EMPTY (e.g. mule-s1 pair (5,8) f:hy at
    n_a=0/n_b=7) -- a maturity/cold-start transient, NOT the REM-4
    regime-phase confound (mule has no regime schedule) and NOT the
    REM-1 fire policy (those certificates precede any fire and are
    terminal per SMD 2.8). This is wave-1 D-1's flagged "residual
    mechanism risk", now isolated with its driving quantity. UNTRIED
    IN-RULES ROUTES for the next evaluator round, surfaced not
    silently chosen: (a) realize SM-2's band-seed rule at nomination
    (amending INT-FILL-7's seed-0 shortcut, whose "costs clock, not
    validity" rationale these measurements contradict); (b) read AMD
    3.1's familiarity floor onto SM-8 monitor nomination so a
    newborn's un-matured window is not scored (author-decision
    reading); (c) FILL-14 cold-start length; (d) FILL-5 reopen supply
    at horizons > 2000 ticks (0 reopens measured at 2000). The
    full-merge species itself is proven reachable end-to-end in the
    module self-test (real pool, real selector, real residue scan).

FILL-22 effective-structure holder resolution -- INACTIVE own edges are
non-edges for the inheritance walk (AMD 4.1 leaves "holds" undefined
for inactive edges)
  MOTIVATION: AMD 4.1's resolution order ("own edges plus, for every
    channel it does not hold, the nearest ancestor's edge") does not
    say whether an own edge with w_e < 1/2 counts as held; matching
    cannot be coded without a reading.
  WHY IT SHOULD WORK: spec 3.1 already declares inactive edges are
    treated as non-edges in scoring; applying the same declared
    approximation to the walk is the zero-new-rule reading, and it
    fails soft (a deactivated override falls back to the inherited
    edge instead of silencing the channel).
  HOW IT WORKS: matching.effective_active_edges admits only
    w_e >= 1/2 edges as holders at every level; an inactive override
    reads through to the nearest ACTIVE ancestor holder.
  STATUS: implemented

FILL-23 descent bound staged fallback -- +inf (always descend) until
Hierarchy.descent_bound is consumed
  MOTIVATION: the AMD 9.1 item 5 bound-and-verify descent needs B_P;
    matching consumes IMPL-1's Hierarchy.descent_bound, but the scan
    must stay EXACT (winner AND runner-up grain -- co-activation reads
    the runner-up) whatever bound is supplied.
  WHY IT SHOULD WORK: +inf is trivially admissible (never prunes, so
    the scan is decision-identical to the reference full scan);
    sublinearity is explicitly not under test (carried IC-5), so the
    fallback costs nothing the campaign measures. The prune compares
    parent score + B_P against the SECOND-best scored weight, so a
    real bound can never drop the true runner-up either.
  HOW IT WORKS: matching.Matcher._descent_bound returns
    hierarchy.descent_bound(P) when a Hierarchy instance is wired,
    else +inf; descent skips a parent's children only when
    parent + bound < second-best.
  AMENDED (2026-08-05, wave-1 REM-5(a)): the staged fallback is
    RETIRED -- the real bound is now consumed. Wave-1 findings this
    amendment answers: (i) the Background was never attached to the
    learner's Hierarchy, so every wave-1 scan ran the +inf fallback
    (D-4: always-exact full scan); (ii) the staged bound itself had
    two SOUNDNESS gaps had it ever activated: it bounded only DIRECT
    children (pruning P's children prunes the whole subtree, so B_P
    must dominate every DESCENDANT -- exactly AMD 9.1 item 5's
    stated claim), and it capped only the present-term face of an
    override channel while a below-background override's ABSENT term
    can also be positive; (iii) the prune compared the parent's FULL
    interpretation weight + B_P against the second-best, but B_P
    bounds only the LLR component -- a descendant's prior / count /
    relation terms are not bounded by the parent's.
    THE IMPLEMENTED CONSTRUCTION: hierarchy.Hierarchy.descent_bound
    is the SUBTREE recursion B_P = max over children c of
    [gain_cap(P, c) + B_c], gain_cap summing per-override-channel
    max(0, present_cap, absent_cap) with present_cap =
    log(0.3989/sigma_f) - log P0 - log q_f (crit <= 1, w_e <= 1,
    w_f(G) <= 1, Student-t peak <= 0.3989/sigma_f by the beta
    floor) and absent_cap = -log(1 - q_f) (O_e at crit = 0, w_e =
    1), plus the parent-holder displacement -log(1 - w_p) when an
    effective holder exists above the child (present_gain and O_e
    are both >= log(1 - w_e)). DEVIATION FROM AMD 9.1 ITEM 5's
    CONSTANTS, recorded: the AMD builds q_f's bound from the
    retention-cap floor 1/(1 + n_max), but THIS BUILD's background
    is the undecayed lazy-differencing E1(i) form (q_f = (1 +
    n_f)/(2 + T), unbounded either way as T grows), so the bound
    reads q_f and w_p LIVE instead; staleness is excluded by cache
    scope, not by state-independence: the learner resets the bound
    cache at the top of every tick's scan phase
    (Hierarchy.reset_descent_cache), and all background sculpts /
    provenance updates run in tick phases outside the scan loop, so
    cached bounds are never consulted across a mutation.
    matching.interpretations prunes with p_llr(P) + B_P + HEADROOM
    < running second-best scored weight, where HEADROOM =
    max(prior_cap + count_ub + rel_ub, valence_term) caps every
    non-LLR component a descent-reached candidate (or a pruned
    parent's fresh-child rung) could carry: priming = 0 exactly
    (descent candidates are never via_fast), prior <= log(1 -
    p_new_scan) (both prior forms are log[(1 - p_new) * share] with
    share <= 1), count_ub = the active context's exact maximum
    ladder-rung delta (0 with no context), rel_ub = sum of
    max(0, log(St_peak/P0)) over this token's anchored-endpoint
    relations, valence_term = log(1 + |v|/v0) >= log p_new_P +
    valence face of any fresh-child rung. Runner-up fidelity holds
    because scored is keyed by resolved id: pruned candidates sit
    strictly below the second-best DISTINCT-id concept weight, which
    bounds everything any consumer reads below rank 1 (runner-up,
    co-activation, confusion pairs, best non-track binding option).
    Frontier processing moved from per-iteration list sort to a
    (-weight, id) heap -- deterministic order, pure cost; ties now
    break by id rather than list position (order affects only WHICH
    parents are pruned, never the surviving decision set).
    VERIFIED: decision-identity probe tmp/rem5_probe_decision_
    identity.py -- gridcreatures as-written 800 ticks seed 1,
    bounded prune vs +inf reference scan: events.jsonl decision-
    identical over 25354 lines (only the cost-metric fields
    n_candidates_scored / total_candidates_scored masked -- they are
    the quantity the prune reduces), truth.jsonl and ontology.json
    byte-identical; candidates scored 337896 vs 359940 (6.1%
    reduction; the bound is deliberately conservative and the
    wave-1-era hierarchy at 800 ticks is shallow). Probe runs
    retained: runs/rem5-probe-gc800-s1-bounded, runs/rem5-probe-
    gc800-s1-refscan. hierarchy.py self-test extended with
    admissibility checks (bound finite with background; dominates a
    child's actual LLR gain and a grandchild's total path gain).
  STATUS: implemented (was: implemented-as-fallback; REM-5(a))

FILL-24 co-activation novelty reference -- "both beat the reserved
novelty hypothesis" reads the FLAT reserved rung (not the max over
fresh-child rungs)
  MOTIVATION: with the AMD 5.1 ladder there are several reserved
    interpretations per token; AMD 3's trigger ("two concepts BOTH
    individually outscore the reserved novelty hypothesis") must bind
    to one of them before co-activation can be coded.
  WHY IT SHOULD WORK: the flat rung is ruling #12's original reserved
    hypothesis (the acquisition boundary the draft cites), and it is
    the same reference the carried confusion machinery already uses --
    the zero-delta reading; fresh-child rungs carry LLR(P; g) and
    would make the reference token-dependent in a way no document
    states.
  HOW IT WORKS: MatchCommitted.coactivation and
    matching.coactivation_pair compare winner and runner-up against
    the token's flat novelty weight (nov_w); nomination passes the
    top-two pair to PairMonitorPool, which owns ancestor-pair routing
    to the dissolution monitor (AMD 3.1). The same admissibility rule
    now also guards the carried confusion-route merge tests: ancestor
    pairs never enter _confusions (they are placement questions; their
    evidence bases overlap).
  STATUS: implemented

MOD-4 staged encounter-close arbitration realization (IMPL-4) -- the
AMD 5.2 comparison computed from the encounter record with four
declared narrowings
  MOTIVATION: the tick loop must run the AMD 5.2 encounter-close
    arbitration (fresh-child birth, record routing) at the FILL-1
    boundary; parts of the exact construction live in machinery owned
    elsewhere (journal moves, W_over accumulators with leave-one-out
    decay interleaving) or are not yet specified at birth grain.
  WHY IT SHOULD WORK: each narrowing is the smallest faithful stand-in
    and is either a documented alternative or fails toward the
    conservative outcome (commit at the kind): (a) the prequential
    shadow and override terms are computed over VALUE channels only --
    a newborn's presence structure IS the parent's, so presence terms
    cancel between hypotheses (ii) and (iii); (b) the inherited null
    is the COMMITTED (pre-overlay) state of P and its ancestors via
    FrozenConceptView -- AMD 4.4's freeze-at-test-start convention, a
    listed DECISION 6 alternative -- because the live posterior has
    already absorbed the encounter's own sculpts and escape-locus
    edges (self-contamination biases against birth); (c) the
    track-continuity term of comparison (i) is omitted (the track IS
    the encounter here; continuity among siblings has no observable
    yet); (d) the birth-grain 4.4 band is the record's own
    self-measured mean absolute increment (the same eta construction,
    measured on the only stream that exists at birth). On an
    existing-child win the records move to the child but the sculpt
    overlays are NOT re-keyed (journal channel-move machinery is
    IMPL-1's; staged gap, conservative because the overlays commit at
    the kind they journaled under). Near-spawn nomination partner =
    the arbitration runner-up (best sibling, else P; an ancestor
    partner becomes the dissolution monitor at the pool, SM-8).
  HOW IT WORKS: acquisition.prequential_shadow (record-grain AMD 4.4
    stream), acquisition.arbitrate_encounter_records (used only when
    hierarchy.arbitrate_encounter is absent; ties never write into a
    child), acquisition.acquire_fresh_child (birth row: (2,1)
    sculpting-exempt inheritance link, record fold-in, overrides by
    the pinned sequential floored replay),
    acquisition.route_records_to_child; learner._close_encounter
    drives it at both FILL-1 boundaries (track death, episode close)
    and prefers IMPL-1's arbitrate_encounter with the caller-computed
    shadow.
  STATUS: implemented (self-tested: divergent record births the child
    with the divergent channel as its only override; kind-consistent
    record retains P; live-hierarchy tick-loop run shows kind commits
    then birth then child commits)

FILL-25 (formerly KPI-series FILL-10; see NUMBERING REPAIR)
derived-clock crossing arithmetic -- SMD 2.5/2.6 quotes its
clocks approximately ("t* ~ 27", "~215 at rho 0.5", "~3-6 guard");
the charter (F-8) requires EXACT pre-registered clocks
  MOTIVATION: KPI T5 latency verdicts and the wave manifest need one
    exact crossing rule fixed before data exist; the draft gives the
    betting rate ((band - rho)^2 / 2 nats per deduplicated event,
    reading (i)) and names the Robbins normal-mixture cost but never
    pins the crossing formula.
  WHY IT SHOULD WORK: the standard Robbins normal-mixture wealth pays
    ~(1/2) ln n at n events, so "smallest n with n*rate - 0.5*ln(n)
    >= log(1/alpha_e)" is the draft's own arithmetic made exact; it
    reproduces every quoted clock (27 at rho=0; 217 vs "~215" at
    rho=0.5; 3 vs "~3-6" at standardized margin 2.5; 19 vs "~20-25"
    at rho=1.74, the residual gap being the draft's unpinned
    variance-estimation cost, declared here).
  HOW IT WORKS: src/kpi.py derived_clock_events(rate, boundary);
    derive_clock_register() freezes the register a wave manifest must
    carry; scoring re-derives and flags mismatches (F-8 violation).
  STATUS: implemented

FILL-26 (formerly KPI-series FILL-11; see NUMBERING REPAIR)
analysis-side ground-truth conventions -- D-FAM encounter
segmentation grain and the statistical seed (charter 2.2 requires
"seeded" without fixing the seed; Lens A D-FAM says "attended spans
separated by absence" without the gap grain)
  MOTIVATION: familiarity, re-encounter recall, G7 supply audits, and
    every permutation p-value need one reproducible convention.
  WHY IT SHOULD WORK: the segmentation reuses FILL-1's own boundary
    (track death at unbound > G = 1 snapshots), so ground-truth
    encounters align with the learner's encounter machinery instead
    of introducing a second grain; the seed derives from the run's
    harness_seed (carried determinism discipline), offset by the
    campaign date so kpi draws are independent of harness draws.
  HOW IT WORKS: an encounter closes when the object is absent for
    more than G = 1 consecutive ticks (or at run end); an individual
    is FAMILIAR after its first CLOSED encounter, a kind at >= 2
    familiar individuals (theory-owned, AMD 3.1). All permutation/
    bootstrap rngs: default_rng(harness_seed + 20260804), 10k draws.
  STATUS: implemented

FILL-27 (formerly KPI-series FILL-12; see NUMBERING REPAIR)
B-APP baseline determinism -- Lens C 0.3 defines B-APP
(online k-means, k = true kind count, running mean per-tick delta)
without init, scaling, or scoring detail
  MOTIVATION: the baseline must be exactly reproducible and
    channel-matched to the learner's confirm rule or K23/K25
    comparisons are not auditable.
  WHY IT SHOULD WORK: every choice reuses a carried convention: the
    sigma_f-unit scaling of the appearance k-means baseline (IC-31),
    tick-order online assignment (the stream the learner sees),
    first-k-tokens center init (deterministic, no rng), and the
    single IC-2/IC-29 confirm form applied to the residual
    (observed_delta - cluster mean delta) -- the same species of
    check the persistence baseline uses on the raw delta.
  HOW IT WORKS: src/kpi.py b_app_prediction(); per-(tick, object,
    channel) outcomes retained for paired sign tests against the
    learner and B-FLAT twin on identical row sets.
  DECLARED INPUT NARROWING (gate-R3 B-6): B-APP clusters and scores
    on truth.jsonl GENERATIVE channel values, not the noisy attended
    stream the learner sees. This favors the baseline (its centers
    and residuals are noise-free), i.e. it is CONSERVATIVE against
    the learner in every K23/K25 comparison; declared here rather
    than silent.
  STATUS: implemented

--------------------------------------------------------------------------
Entries below appended by the INTEGRATOR (learner tick-loop wiring), R2
integration, 2026-08-04. Numbered INT-FILL-n / INT-MOD-n because the two
implementer series above already collide on FILL-10..12.

INT-FILL-1 record-route evidence floor -- AMD 3.1 familiarity applied at
the pair grain
  MOTIVATION: the first integration smoke hoisted at tick 2 of a cold
    start (single-glimpse record sets; price ~ 0 because p_new ~ 1),
    violating the small-run gate "no hoist before evidence exists".
  WHY IT SHOULD WORK: AMD 3.1 already defines the theory's own
    evidence floor (a kind exists at >= 2 familiar individuals;
    familiarity = a closed encounter); requiring each member's record
    basis to span >= 2 encounters (>= 2 distinct chains in its subtree
    records) is that floor read at the pair grain, and singleton
    evidence has no adjudicable partition (the MM-12 convention).
  HOW IT WORKS: learner._pair_evidence_floor; unmet comparisons log
    MergeTestEvent verdict=deferred reason=pair_evidence_floor and
    leave no state.
  STATUS: implemented (first record hoist moved from tick 2 to tick 10
    on gridcreatures; pairs are re-tested when the floor is met)

INT-FILL-2 placement cadence + reversal licensing -- AMD 7.1 "event-
driven on channel evidence events" bound to the ENCOUNTER boundary
  MOTIVATION: per-tick P_c evaluation made the AMD 7.2 self-measured
    eta a per-tick increment (near zero), producing a measured
    devolve/re-hoist oscillator (11-16 flips per channel in 300
    ticks).
  WHY IT SHOULD WORK: AMD 7.2 defines eta as the mean absolute
    PER-ENCOUNTER increment, so the encounter boundary is the
    statistic's own grain; reversals additionally pay with fresh
    evidence (spec 8.3 / AMD 7.2 provenance): a move opposite to the
    last executed move for (parent, channel) is licensed only after
    >= 2 fresh records entered the basis (the familiarity unit again;
    no new constant).
  HOW IT WORKS: learner._placement_sweep at encounter close (both
    directions, at most one evaluation per (parent, channel) per
    tick); learner._placement_moves holds (direction, record count).
  STATUS: implemented

INT-MOD-1 kind-side re-acquisition guard -- AMD 8 exactly-once extended
DOWNWARD (child-held channels never re-enter the kind's escape locus)
  MOTIVATION: after apply_devolve the kind no longer holds the
    channel; tokens still commit at the kind (AMD 5.2 kinds win
    glimpses), the present feature is "unexplained" there, and the
    carried escape ladder re-acquires the edge at the kind -- an
    acquisition/devolve war (measured: 16 devolves of one channel in
    300 ticks) and double-counted evidence (record + fresh kind edge).
  WHY IT SHOULD WORK: AMD 8's exactly-once discipline: the channel is
    FAMILY-held (a live child holds it); the committed observation
    already reaches the child through encounter-close record routing
    (AMD 5.2), so a second home for the same evidence is exactly what
    AMD 8 forbids. The carried behavior is preserved for flat
    ontologies and under b-flat.
  HOW IT WORKS: learner._sculpt_match: a present channel with no own
    edge, no ancestor holder, and a live child holding it is neither
    sculpted nor escape-locus food (learner._child_holds).
  STATUS: implemented (devolve churn max 16 -> 3; concept count
    45 -> 15 on the 300-tick smoke; population effects to be judged
    at wave grain)

INT-MOD-3 (formerly INT-FILL-3; reclassified per gate-R3 B-7: the
birth-fire arbitration below selects the winner by LARGEST ACCRUED
COMPONENT WEALTH, where SMD 4.1 specifies a one-shot re-arbitration
over the full retained record -- incumbent frozen, rivals at ledger
masses, the shadow. That is a modification of the described
algorithm, not a filling of an open register item; flagged for the
author's adopt/reject decision.)
SM-15 virtual shadow realization at the context tier
  MOTIVATION: shadow_monitors.VirtualShadowState scores value channels
    (sigma_f/q_f keyed) and cannot score the context event species
    (member arrivals, relation resolutions) the tenure stream is made
    of.
  WHY IT SHOULD WORK: the carried prequential ShadowContext (contexts.
    py) IS "seeded empty at commit, grown prequentially from the
    incumbent's own deduplicated stream" (SMD 4.1) for exactly these
    event species, and it is the machinery the F1-A detector already
    gate-validated; the TenureBirthMonitor's mixture arithmetic is
    used verbatim (update(event_key, null_ll, alt_lls)).
  HOW IT WORKS: learner._feed_tenure_birth: null = the chain's frozen
    committed view (uncovered keys grow the shadow, score no wealth --
    the 6.1 species rule); alternatives = background (0), the
    ShadowContext score, rivals at the chain's frozen tempered masses.
    Fire -> learner._tenure_birth_fire: the direction with the largest
    accrued component wealth wins (shadow -> BIRTH by materialization,
    rival -> reassign, background -> as-written reopen).
  STATUS: implemented

INT-FILL-4 adoption/eviction executor conventions -- interfaces Section
19 signatures the IMPL-2 drop declared but did not implement
  MOTIVATION: the four-way argmax (AMD 5.3) returns "adopt" verdicts
    and M_i licenses evictions; without executors both were dead ends.
  WHY IT SHOULD WORK: every convention is reused: adoption moves I's
    pooling channels into P by the apply_hoist SHARED-channel pooling
    (pool where P holds, move where it does not), divergent channels
    stay as overrides; eviction refounds inherited channels from the
    child's own records by the pinned sequential floored replay (the
    apply_devolve receiving-child convention), destination root.
    Ledger: adoption registers I in P's localized sub-ledger
    (on_child_created, the fresh-child call); no global node change
    either way.
  HOW IT WORKS: merge.apply_adoption / merge.apply_eviction
    (StructureTransaction-journaled, checklist-marked).
  ADDED (gate-R3 DEV-1 remediation): apply_adoption now serves BOTH
    tiers (tier read from the ThreeWayResult). The context branch
    reuses the apply_hoist context-channel conventions verbatim with
    sources = [I], target = P: agg pooling with the FILL-28
    relationship alias, tx re-keying to (X, P), succ Beta pooling,
    whole-ladder rung moves per FILL-13.
  STATUS: implemented

INT-FILL-5 pair-pool cross-scoring feed conventions (SM-4/SM-6 made
concrete at the tick loop)
  MOTIVATION: the pool's score_event needs per-event committed and
    counterpart scores, buckets, and encounter keys no document fixes.
  WHY IT SHOULD WORK: each choice is the smallest reuse: scores are
    log-ratios vs background computed through EFFECTIVE structure
    (AMD 4.1/FILL-22) on both sides, so l_fallback = 0 (the spec 0.1
    zero-point); dedup bucket width = the IC-F1-4 bucket
    (max(Delta_f, sigma_f)); the FILL-1 encounter key is (chain id,
    encounter start tick); transform events score the SAME smoothed
    predictive re-arbitration uses (7.3(b) one-computation rule).
    Context tier: member events map to their rung:<cid>:1 channel,
    relation resolutions to their agg key, tenure = encounter (FILL-1),
    scored via LiveContextView on both sides.
  HOW IT WORKS: learner._feed_pool_features / _feed_pool_transform /
    _feed_pool_context; drift for the FILL-5 reopen screen is fed from
    the same differentials signed by pair order.
  STATUS: implemented

INT-FILL-6 certified full merge executes via the carried apply_merge --
apply_merge_certified realized as composition
  MOTIVATION: interfaces declares apply_merge_certified; no
    implementation was delivered.
  WHY IT SHOULD WORK: the certificate gate lives at the caller
    (FILL-2: only PairMonitorPool consolidation fires reach the
    executor); the transaction itself is the carried, gate-validated
    apply_merge / apply_context_merge with survivor = larger ledger
    mass; SM-14 completion is the queued on_structure_moved; the
    certificate is retained in the pool's registry (FILL-4 band-share
    reads it).
  HOW IT WORKS: learner._pair_executor shape "full_merge".
  STATUS: implemented

INT-FILL-7 nomination band seeds = 0 at the tick-loop call sites
  MOTIVATION: SM-2 band seeds (0.798 x floor/scale) are per-channel
    quantities; at nomination time the exercised channels are unknown.
  WHY IT SHOULD WORK: seed 0 = pure measured MAD from the first
    events, and the FILL-14 five-event cold start already withholds
    bets until a variance estimate exists, so the missing seed costs
    clock, not validity; channel seeds remain wired (channel_seeds)
    for any later call site that knows its channels.
  HOW IT WORKS: learner._nominate_pair and the context call sites pass
    no seeds (pool default 0.0).
  STATUS: implemented; AMENDED by W3R-FILL-1 (wave-3 cure round) under
    route flag "a" -- the "costs clock, not validity" rationale was
    contradicted by direct measurement in two consecutive rounds
    (rem124: early terminal DIVERGENT at 3-12 events; wave-2 mule-s1:
    1654 DIVERGENT certificates at n_a+n_b <= 12). Route "a" off
    reproduces this entry exactly.

INT-FILL-8 tenure-record retention rules (AMD DECISION 23 at the tick
loop)
  MOTIVATION: nothing wrote TenureRecords; the context-tier record
    basis (subtree_records) was empty.
  WHY IT SHOULD WORK: R4 grain as the TenureRecord docstring states
    it: first observation per channel per tenure (agg values,
    tx outcomes), count rungs at the tenure's maximum observed
    multiplicity, the successor channel stamped at tenure close;
    retention capped at the carried retained_cap (IC-7), FIFO.
  HOW IT WORKS: learner._tenure_accumulate per snapshot;
    learner._close_tenure materializes and appends the record, folds
    the SM-17 rollup, and re-arms the FILL-8 tenure nomination dedup.
  STATUS: implemented

INT-MOD-2 hoist-parent ledger accounting -- no singleton (N1~) hold for
hoist-born parents (completing AMD 7.3 item 4 / MOD-1)
  MOTIVATION: apply_hoist called on_created (full N1~ singleton mass)
    but a hoist parent takes NO founding attendance (MOD-1 moves only
    integer att halves, 0 for att-1 children), so every hoist added an
    unpaired N1~ unit; in attendance-sparse worlds N1~ outgrew n~,
    p_new = (N1~+1)/(n~+2) exceeded 1, and prior_weight crashed on
    log of a negative number (threetier seed 1, deterministic at tick
    1251).
  WHY IT SHOULD WORK: the novelty ledger's N1~ counts first-sight
    singleton spawns (spec E4); a parent founded FROM two established
    structures is definitionally not one -- the same reclassification
    merge_reaccount already applies to absorbed spawns. Removing the
    hold with the ledger's own exact inverse at the creation stamp
    restores the invariant N1~ <= n~ (every remaining N1~ unit is
    paired with a founding attendance) while keeping Z membership and
    the MOD-1 conserved apportionment untouched.
  HOW IT WORKS: merge.apply_hoist: on_created(pid) then
    _remove_n1_contribution(entry(pid)); both tiers.
  STATUS: implemented (crash reproduced, fixed, battery re-run)

--------------------------------------------------------------------------
Entries below appended by the GATE-R3 REPAIR pass (2026-08-04),
remediating audits/gate-r3-A.md and gate-r3-B.md. Numbering continues
the single global sequence (FILL-25..27 are the renumbered KPI series;
see NUMBERING REPAIR at the top).

INT-FILL-9 context-tier record-route call sites and cadence -- the
AMD 10.3 candidate stream bound to concrete tick-loop sites (gate-R3
DEV-1 remediation: the route existed and was self-tested in merge.py
but was never called; an unledgered algorithmic narrowing whose
measured consequence was ZERO context-tier hoists/adoptions/
dissolutions in all 12 int1 runs while contexts grew 414-444)
  MOTIVATION: AMD Section 10 binds Sections 2-8 verbatim one tier up
    and FILL-2 has reversible record verdicts execute at the concept
    tier; the context tier must run the same record route or the
    campaign tests context abstraction only through pool
    consolidation, which measurably never matures in 800-1500 ticks.
  WHY IT SHOULD WORK: every choice is the concept tier's own cadence
    one tier up, no new constant: (a) CO-ACTIVATION (AMD 10.3: argmax
    winner and runner-up both beat the reserved context-novelty
    hypothesis, the FILL-8 spec-4.1 reading) records the pair into
    the episode's confusion set; the record route runs at EPISODE
    COMMIT, deduplicated per episode -- exactly the concept tier's
    spec-8.3 confusion cadence, with per-pair persistent state
    (PairStateRegistry) so repeating pairs pay the increment (AMD
    10.3's persistent-runner-up discipline). (b) NEAR-SPAWN: after a
    context acquisition the newborn and the founding scene's argmax
    runner-up are tested once and nominated to the pool (SM-8 analog)
    -- AMD 10.3 verbatim; the INT-FILL-1 evidence floor defers
    recordless newborns, logged. (c) The INT-FILL-1 floor reads ">= 2
    encounters" at the context tier as >= 2 distinct closed tenures
    (the FILL-1 tenure = encounter identity). (d) Monitor-birth
    newborns are nominated (existing SM-8 wiring) but not record-
    tested at birth: they hold no tenure records, so the floor would
    defer them; their first co-activation tests them. (e) FILL-2
    routing unchanged: part -> apply_hoist, adopt -> apply_adoption
    (context branch, INT-FILL-4 addendum), pool -> logged pressure
    executed=False, ancestor pairs -> dissolution nomination.
  HOW IT WORKS: learner._record_route(tier=...) both tiers;
    learner._context_step populates _ctx_confusions in the as-written
    hierarchy build (b-flat: never); learner._commit_episode routes
    the set to _record_route(tier="context") (prototype keeps the
    carried two-way context_merge_test); the acquisition near-spawn
    branch in _context_step. MergeTestEvent gains an additive
    default-valued `tier` field. Measured (rep1-gridcreatures-800-s1):
    21 context hoists, 4 context adoptions, 538 context-tier record
    tests, 45 context parent links, contexts 414 -> 347.
  STATUS: implemented

FILL-28 relationship-node alias realization -- AMD 10.2's species pin
made concrete (gate-R3 DEV-2: previously the agg pooling branch
dropped the retired node outright and no relationship alias table
existed, so retained rel_id references would dangle)
  MOTIVATION: AMD 10.2 pins that on each shared relation channel the
    children's Relationship nodes pool into ONE node and "the retired
    nodes become aliases, so concept-side references follow the
    alias" (7.3 item 3 at the correct tier); the representation of
    the alias is left open.
  WHY IT SHOULD WORK: it is the ontology's existing alias idiom
    (Concept.alias_of / ContextNode.alias_of with a resolve chain)
    applied to the third node species -- no new mechanism; the node
    stays registered so every retained rel_id reference resolves
    through resolve_relationship instead of dangling, and the
    journal inverse (un-pool, un-alias) is exact.
  HOW IT WORKS: RelationshipNode.alias_of; Ontology.
    alias_relationship / resolve_relationship (graph.py); the
    abstraction executors' pooling branches (apply_hoist agg,
    apply_adoption agg, apply_dissolution and DECISION-10 devolve
    context folds) alias instead of drop, with journaled inverses at
    the reversible sites. The CARRIED context-merge machinery
    (context_merge_test / apply_context_merge) keeps its historical
    drop convention -- it predates the pin and changing it would
    break the B-FLAT byte-equivalence gate. Aliased nodes appear in
    ontology.json with alias_of set (additive field).
  STATUS: implemented (125 aliased relationship nodes exercised on
    rep1-gridcreatures-800-s1)

FILL-29 K11(i) lawful-state enumeration -- analysis-side: B4's holder
audit extended to the AMD-sanctioned zero-parent-holder
configurations, provenance-verified from events.jsonl (gate-R3 B-1 /
DEV-3 remediation; AMENDS the charter's B4 lawful-state list, so it
is flagged for the author)
  MOTIVATION: gate-R3 root-caused the 7 flagged multi-holder states
    on int1-gridcreatures-800-s1 to AMD-sanctioned mechanisms --
    devolve to the carriers (7.1) produces multi-holder siblings BY
    CONSTRUCTION, hoist founding leaves override-set channels on
    both children (2.4), fresh-child birth founds overrides (5.2) --
    with NO ancestor holder anywhere above the flagged tops and no
    evidence double-counting (independently confirmed by both
    auditors). B4's enumeration ("exactly one holder, or one holder
    plus descendant overrides") is narrower than the theory it
    audits; implementing it verbatim flags lawful states and would
    force waves to "fix" AMD-prescribed behavior.
  WHY IT SHOULD WORK: the amended rule keeps the KPI absolute about
    the discipline B4 exists to protect (each observation lives at
    exactly one node) while admitting exactly the states the AMD
    constructs: a multi-top lineage-channel is LAWFUL iff EVERY
    top's edge traces to a SANCTIONED JOURNALED ORIGIN -- devolve
    receiving_children, hoist override_channels at founding, the
    hoist parent's own shared-channel founding, fresh_child
    overrides_at_birth, channel_hoist overrides_founded,
    override_born, or the carried escape-ladder edge_acquired at a
    family-unheld channel (which itself respects effective
    structure, FILL-22) -- and ANY provenance-less top is an
    exactly-once violation. Provenance is recomputed from
    events.jsonl, never trusted from state; the single-counting
    probes B4 also names (retired copies receiving sculpting,
    double-counted observations) are unchanged.
  HOW IT WORKS: kpi.k11_exactly_once builds the sanctioned
    (holder, channel) set from the event stream and judges multi-top
    groups by it; the clause detail reports both counts (unlawful
    and provenance-lawful) so evaluators see the volume.
  STATUS: implemented (recheck on the int1 artifacts: gridcreatures
    s1 7/7 multi-top states provenance-lawful, threetier s1 27/27,
    mule/objectworld none; 0 unlawful anywhere -- every top traced
    to a journaled origin under the STRICT all-tops rule)

FILL-30 K25 clause realizations -- C6(iii)/(iv) made charter-faithful
(gate-R3 B-2 / B-3 remediation)
  MOTIVATION: the prior K25(iv) compared ALL post-first-tick
    predictions of transfer cases against ALL non-case objects with a
    bare g_l < g_t (no significance) and dead code -- not C6(iv)'s
    "veteran same-kind success at the same run phase minus transfer-
    case success at n = 1, significantly smaller than B-FLAT's same
    deficit"; K25(iii) capped n at 5 where the charter says "at no
    n" (an unledgered constant).
  WHY IT SHOULD WORK: every realization choice is data-owned, no new
    constant: (iii) iterates every n at which any case pairs both
    curves (the curves' own depth). (iv) n=1 success = the case's
    first resolved moving-channel prediction (the same row clause (i)
    uses); veterans = same-kind individuals first attended BEFORE the
    case's first attended tick; "same run phase" = outcomes inside
    the case's own first ground-truth encounter span (D-FAM/FILL-26
    segmentation -- the window the transfer case itself defines);
    "significantly smaller" = the charter family's paired one-sided
    sign test over per-case deficit differences (learner vs B-FLAT
    on identical cases).
  HOW IT WORKS: kpi.k25_transfer clauses (iii) and (iv); dead code
    removed.
  STATUS: implemented

FILL-31 K6 population and A5(d) realization -- analysis-side
(gate-R3 B-3 remediation)
  MOTIVATION: the K6 population admitted first-glimpse commits of
    ALREADY-FAMILIAR individuals as OTHER (outside A5's stated
    population "unfamiliar individuals of familiar kinds";
    conservative but wrong denominator), and clause (iv) substituted
    global fresh_child_born counts for A5(d)'s per-individual
    resolution fraction, omitting the individual-pure-own-node arm.
  WHY IT SHOULD WORK: the population now checks A5's two D-FAM
    conditions explicitly at the commit tick (individual unfamiliar:
    no closed first encounter yet; kind familiar: >= 2 familiar
    individuals) -- charter-verbatim, and the L-KIND/MISROUTE/
    WRONG-KIND counts are unchanged (those classes only arise from
    the unfamiliar branch). A5(d) per individual: resolved iff a
    fresh child was born from one of the individual's own chains
    (chain-attributed fresh_child_born, the A3 join) OR its
    end-of-run modal committed node is INDIVIDUAL-grain and majority-
    pure for it (the own-node arm, D-GRAIN); fraction compared first
    vs last quarter of first-glimpse ticks, decline forbidden by the
    one-sided exact test (the clause's stated form).
  HOW IT WORKS: kpi.k6_kind_landing population filter and clause
    (iv).
  STATUS: implemented

--------------------------------------------------------------------------
Entries below appended by the WAVE-1 REMEDIATION round (2026-08-05),
remediating audits/wave1-evaluation.md REM-1..REM-9. Numbering
continues the single global sequence.

FILL-32 threetier-hard prediction-power gym variant + variant-aware
hierarchy truth (REM-9 / wave-1 D-8; gym design within ground-truth
honesty, charter 1.4 power remedy)
  MOTIVATION: D-8 -- on base threetier both learner arms sit at a
    ~98.6% prediction-confirm ceiling, so K24(i)/K25(i) found 0-3
    untied pairs per run and the discriminative prediction clauses
    cannot bite; K25's richer supply (OW, GC) was cost-truncated.
    Charter 1.4 prescribes harder worlds / more cases, never relaxed
    clauses.
  WHY IT SHOULD WORK: adding i.i.d. per-tick GENERATIVE variation
    (world physics beyond declared sensor noise, the GC trait-jitter
    pattern FILL-10 already prices via its jitter terms) pulls confirm
    off the ceiling for any predictor that has not converged to the
    generative mean, while a kind-level mean-holder keeps confirming:
    expected non-confirm on a flickered channel rises 0.046 -> 0.371
    (converged mean-holder) vs 0.527 (persistence-style carry), so
    ~0.5 of paired case-channels become untied instead of ~0. Halving
    molt_period doubles the transfer/duplicate case supply. Ground
    truth is UNCHANGED IN STRUCTURE (same 3x2x2 hierarchy, same
    shared/divergent classification at every level -- all jitter-
    charged separations stay >= 1 noise unit; guard pair stays above
    the converged band at E[d]=4.90 vs band 2.50; kind-level foundings
    stay affordable at +4.1 net nats vs the 3-nat price), and the
    variation is i.i.d. around fixed means so the generative law stays
    stationary (K21 churn attribution unaffected -- categorically
    unlike the rejected spring-meander nonstationarity).
  HOW IT WORKS: src/gyms/threetier.py gains four zero-default world
    constants (flicker_hue, flicker_size, turn_jitter, stride_jitter;
    NO policy-RNG draw on the zero path, so base + wall variants are
    unchanged); src/gyms/threetier_hard.py registers gym name
    threetier-hard with HARD_OVERRIDES = flicker 2 x sigma_f on
    hue/size, turn_jitter 0.5 x sigma_f(curl), stride_jitter
    1 x sigma_f(speed), molt_period 750 -- every amplitude a small
    documented multiple of a declared world constant (no tuned
    thresholds); sidecars.py _hierarchy_threetier is parameterized by
    the variant overrides and _HIERARCHY_BUILDERS_FULL routes
    threetier-hard to jitter-charged FILL-10 separations (wall
    variants stay on the base builder: breeze_scale touches no
    template). Expected effect sizes are re-derived from the world
    constants in the threetier_hard self-test and recorded in
    proposals/gym-hierarchy.md Section 2b.
  STATUS: implemented (self-tests threetier / threetier_hard /
    sidecars all pass; confirmed at probe scale on
    runs/rem9-probe-threetier-hard-2000-s1 [+ -bflat twin and base
    probe, runs/rem9-probe-CONFIRMATION.md]: B-FLAT confirm 0.9501
    overall / 0.9615 hue / 0.9507 size vs base-world 0.9833/0.9991 --
    non-confirm supply up ~50x on flickered channels, arms off-ceiling
    and unequal (1127 vs 880 fails) so untied pairs exist; hierarchy
    still learnable: 6/6 concept-tier hoists same-kind; sidecar
    guard 3.13 / hue 4.472 / size 2.683, no class flips; pace within
    ~4% of base. Wall-model inputs: waves/wall-model-r5.md)

FILL-33 SM-22 starved-fire route -- starved pairs defer or retire,
never birth a parent (wave-1 REM-2; amends the SM-22 reading inside
the former FILL-21 selector)
  MOTIVATION: wave-1 D-1 -- under "starved -> hoist", starved fires
    (measured from tick 145 on in mule) materialized parents with NO
    lifted payload: 22-164 vacuous levels per run (K10(iii)), T1
    violations by construction, feeding K16 dissolution debt and the
    D-4 structure mass. A starved pair by definition lacks the
    two-stream evidence the hoist payload lift requires.
  WHY IT SHOULD WORK: deferral leaves the decision to the evidence
    schedule the design already owns -- an ARMED pair keeps earning
    (FILL-21's own deferral device), un-starves the moment the silent
    stream produces an event, and is retired by the FILL-16 decay
    clock if traffic never returns. No structural edit happens on
    one-sided evidence, so no vacuous parent can exist by
    construction. BOTH READINGS OF SM-22 SURFACED (per the REM-2
    text, an author item): (a) the implemented reading -- SM-22's
    "one-sided evidence buys only invertible structure" is a CAP
    (at most reversible structure), and the empty-payload hoist,
    being contentless, falls below the cap's floor: defer instead;
    (b) the alternative reading -- SM-22 REQUIRES the reversible
    hoist shape on a starved fire, in which case this entry is a
    tracked MOD for the author to adopt or reject. The wave-1
    measurements (vacuous levels are pure debt; nothing downstream
    consumed a starved parent productively) argue for (a).
  HOW IT WORKS: PairMonitorPool._consolidation_fire starved branch ->
    _arm_deferred(starved=True): state ARMED, ONE ConsolidationFired
    (shape="deferred", starved=True) records the SM-22 cap; no
    certificate, no executor call, no parent. FILL-16 decay
    retirement closes the pair if it never un-starves. Tier-symmetric
    (REM-7): same pool path for tier="context".
  STATUS: implemented (self-tested: starved fire defers with the cap
    recorded, stays ARMED, retires on the decay clock). CONFIRMED
    (2026-08-05, 2000-tick runs, PYTHONHASHSEED=0): starved hoists 0
    everywhere by construction vs the wave-1 same-window baseline of
    41 (mule-s1) / 341 (gc-s2) / 360 (gc-s1) starved hoists in the
    first 2000 ticks; vacuous-at-birth hoists (executed hoist events
    with EMPTY shared payload) collapsed 19 -> 0 on GC and 13 -> 0 on
    mule in the same window, with record-route hoists (which lift
    real payload) unimpeded (291 on GC). Starved deferrals recorded:
    mule 5/6/8 per seed, GC 226; GC decay retirements 2795 (the
    FILL-16 route absorbing what previously became empty parents).

FILL-34 regime-visibility conditioning of pair-monitor transform
scoring (wave-1 REM-4; the SM-16 / AMD DECISION-28 family applied to
the cross-scoring feed)
  MOTIVATION: wave-1 D-1b -- true duplicates whose two encounter
    streams sample different regime phases genuinely differ on
    regime-modulated channels when each member is scored through its
    CONTEXT-MARGINAL transform statistics (the carried MM-6
    strongest-across-contexts form): the phase difference, not the
    identity, earns the DIVERGENT certificate and blocks every full
    merge regardless of REM-1. The REM-4 probe (scratchpad
    rem4_probe.py, wave-1 artifacts only) measured: on GC-s2 the
    single largest SAME-OBJECT DIVERGENT channel is f:light, the one
    sidecar-listed regime-modulated channel (1442 of 5741, more than
    any other channel); on mule (no regime schedule) same-object
    DIVERGENT concentrates on the rotation-phase channels and on
    early newborn-vs-veteran comparisons.
  WHY IT SHOULD WORK: transforms are (context, transform_type)-keyed
    in the theory (AMD: "prediction looks up (child, context)"), so
    the CURRENT committed context IS the theory-owned conditioning
    variable -- no new mechanism. Scoring both members of a pair
    through the transform they hold UNDER THE CURRENT CONTEXT
    compares like with like: a duplicate pair phase-split across
    regimes scores d ~ 0 within every condition both members support,
    while a genuinely divergent pair (cw vs ccw curl) still shows
    systematic within-condition divergence. A member holding no
    transform of the type under the condition is NOT SCOREABLE for
    that event: the comparison is omitted and the channel's
    certificate defers to the regime-conditioned stream (the REM-4
    parenthetical), instead of manufacturing DIVERGENT out of a
    marginal-vs-background gap.
  HOW IT WORKS: learner._transform_ratio_in_ctx(concept, kid, ttype,
    delta): the monitors._transform_ratio scoring form with the MM-6
    strongest-transform marginal taken WITHIN the condition (keys
    (kid, ttype) after context alias resolution, plus the
    context-free (-1, ttype) slot); returns None when the member
    holds no transform of the type under the condition.
    learner._feed_pool_transform conditions on kid =
    resolve_context(active_context) (-1 when no committed context);
    learner._feed_pool_concept omits None-scoring counterparts from
    the score_event feed (PairMonitorPool already skips omitted
    counterparts). Channel identity stays the FILL-11 record key
    "t:<type>" -- the context is a CONDITION on the comparison, not a
    channel. NOTE (deviation from the fixer work order recorded):
    the scoring path lives in learner.py's feed, not
    shadow_monitors.py -- the pool receives scores, it cannot
    condition them; this is the smallest locus that implements the
    REM.
  AUTHOR-DECISION ITEMS (charter D2(b); surfaced, not silently
    chosen): (i) FEATURE channels remain UNCONDITIONED -- the theory
    keys no feature edge by context, so a regime-modulated FEATURE
    (GC f:light) still certifies DIVERGENT honestly across
    phase-split streams and such pairs resolve by hoist (parent +
    regime children), never full merge; conditioning features would
    need machinery the theory does not own (the DECISION-28 family's
    scene/feature face). (ii) The CONTEXT TIER is unconditioned --
    no conditioning tier exists above contexts in the theory; a
    context-tier pair's members ARE the regime hypotheses
    (tier-symmetry reading for REM-7). Both items limit which
    true-duplicate species can reach full merge; neither blocks
    hoist-consolidation.
  STATUS: implemented (module self-tests pass; probe summarized in
    MOTIVATION). CONFIRMATION (2026-08-05, 2000-tick runs): the
    conditioned transform comparison certifies like-for-like -- e.g.
    mule-s1 same-object pair (5,8) certifies t:hx SHARED while the
    unconditioned FEATURE channel f:hx certifies DIVERGENT (the
    rotation-phase signature landing exactly on the declared
    unconditioned face, author item (i)); SHARED certificates 73-99
    per mule seed. The remaining DIVERGENT concentration on
    (newborn, veteran) pairs is the maturity transient recorded under
    the FILL-21 AMENDED status -- not a regime-phase effect, so not
    REM-4's to fix.

FILL-35 no-residue enumeration on the FILL-11 channel-key conventions
(wave-1 REM-1 completion; implementation-bug fix recorded because it
changes which pairs can full-merge)
  MOTIVATION: SM-11's full merge requires "nothing outside exercised
    support". PairMonitorPool._channels_outside enumerated committed
    transforms as "t:<ctx>:<type>" and context relation aggregations
    as "agg:<python-tuple-repr>", while the cross-scoring feed
    exercises "t:<type>" and "agg:<ca>|<cb>|<rt>" (the FILL-11
    record-key conventions). The names could NEVER match, so every
    structure-holding pair carried phantom residue and the SM-11 full
    merge was unreachable BY CONSTRUCTION even for a perfect
    all-SHARED ledger -- a silent wave-1 D-1 contributor alongside
    the FILL-21 fire policy.
  WHY IT SHOULD WORK: enumerating residue in the same key vocabulary
    the feed uses makes "outside exercised support" mean what SM-11
    says: structure whose CHANNEL was never compared. Genuinely
    uncompared structure (a transform type, relation aggregation, or
    successor edge the monitor never saw) still blocks full merge.
  HOW IT WORKS: _channels_outside emits: concept transforms by
    SEMANTIC type "t:<transform_type>" (IG-4-discriminated dict keys
    resolve to their semantic type); context relation aggregations
    "agg:<ca>|<cb>|<rt>"; successors "succ:<action>:<dest>"
    (unchanged, honest residue -- the feed never compares them);
    context member ladders count rungs >= 2 as residue
    ("rung:<cid>:<j>") while rung 1 is excluded as multiplicity
    BOOKKEEPING -- membership is derived from the relation
    aggregation (ruling #11 / round-5 R1), which the agg channels
    already cover.
  STATUS: implemented (self-tested: matching-structure all-SHARED
    pair full-merges; member holding an uncompared transform type is
    residue -> hoist)

FILL-36 prediction-side inheritance realization (REM-3 / wave-1 D-2;
fidelity-restoring -- the wave-1 L4 stub was an UNLEDGERED omission the
gate missed, so this entry also closes that gate debt)
  MOTIVATION: D-2 -- src/prediction.py's L4 rung was a stub carried
    from the previous campaign ("structurally empty until reification,
    IC-13") while the abstraction draft REQUIRES transform inheritance
    at prediction time (line 33 "Child concepts inherit the features,
    transforms, and relationships"; line 441 "Transforms inherit
    identically: prediction looks up (child, context), then (parent,
    context), and so on, before the generic fallback"). Zero
    inherited-provenance emissions existed in any wave-1 run; K25(v)
    and K23(iii-inherited) were PRECONDITION-EMPTY campaign-wide, and
    the learner never wrote the W10 provenance field at all (kpi.py
    defaulted every emission to "own").
  WHY IT SHOULD WORK: with L4 wired, a first-encounter member of a
    familiar kind emits its parent's transforms instead of falling
    through to world-prior/persistence -- exactly the measured content
    of K25(i) -- and provenance tagging makes the T-H counterfactual
    (K25 v) scorable, so a decorative hierarchy cannot fake transfer.
  HOW IT WORKS: (a) L4 rung (prediction._select_full/_inherited_
    winners): walk the alias-resolved ancestor chain nearest-first
    (matching.ancestors_of); per ancestor consult the exact (A, K)
    per-type winners first (the draft's "(parent, context)" lookup,
    spec 7.1 argmax and tie-breaks), then the ancestor's concept-
    marginal per-type pool (REM-3 "pool per TransformType" -- the
    child's own L1->L3 consultation order applied at the ancestor);
    the NEAREST ancestor holding a semantic type wins it. Child
    overrides win automatically because L1-L3 fire first (draft 4.1).
    Transforms carry no provenance weight, so FILL-22's active-holder
    (w_e >= 1/2) test has no transform analog: any stored transform
    counts as held (the hierarchy.holds_own convention). Flat concepts
    (no parent_link) inherit nothing -- the carried and B-FLAT
    behavior. (b) W10 provenance: every PredictedChannel carries
    provenance own | inherited | fallback plus holder_id for inherited
    (additive interfaces fields; asdict serialization exports them to
    events.jsonl; defaults preserve old readers). Tags are stamped at
    selection time on every path so no stale tag can survive a
    transform being consulted through a different rung later.
    (c) resolution attribution (AMD 4.3/4.5, draft lines 633-640): an
    inherited channel's confirm/fail sculpt lands on the HOLDER's
    transform and is journaled under the holder (the update is thereby
    shared with every descendant); the resolved outcome of an
    inherited assertion is PLACEMENT evidence -- learner._dispatch_
    w_over_transform advances W_over(child, "t:"+type) against the
    leave-one-out inherited predictive (MOD-2 form, delta pricing
    sigma_d = sqrt(2)*sigma_f and the delta background) and feeds M_i
    via negated increments while inherited; it NEVER feeds the chain
    identity monitor and NEVER the escape locus (AMD 4.5 single-
    counting: inherited-channel surprise must not masquerade as
    identity evidence, and the child's own transform override is born
    by the 4.4 band, not by one-shot escape acquisition). Own and
    fallback channels feed identity and the escape locus exactly as
    before. (d) 4.4 band execution, transform tier: born -> the
    child's own override transform, founded by the pinned sequential
    floored replay over the child's recorded outcomes on the channel
    (delta prior row 4 via sigma_d), presence = record tally
    (1 + n outcomes, 1), keyed at the emission's committed context
    with the IG-4 rival discriminator (skipped if no context was
    committed -- the accumulator stays born and the next crossing
    cannot re-fire, a conservative no-op); retired -> exactly the
    keys the band founded are removed (fall back to the holder,
    FILL-22 soft failure) and the child->parent pair is nominated for
    dissolution (AMD 6), mirroring the feature-edge path.
  STATUS: implemented (prediction.py self-test: first-tick L4 emission
    for a fresh child of a familiar kind, inherited provenance +
    holder, holder-side sculpt, override-wins-at-L1; RE-OPENS the
    fidelity gate for a targeted re-audit per REM-3).
    CONFIRMATION RUN (runs/rem3-gridcreatures-t2000-s1 + -bflat twin,
    seed 1, 2000 ticks): 25341 inherited-provenance channel emissions
    (rung L4 primary on 3626 predictions); 349 of 576 objects first
    appearing after tick 200 -- respawned members of familiar kinds
    -- emit INHERITED-provenance predictions on their FIRST tick with
    ancestor holder ids (tmp/rem3-firstencounter-probe.py); K25(v) is
    no longer PRECONDITION-EMPTY (kpi-report.md: "(v) PASS: advantage
    without inherited emissions must NOT be significant"), and
    K23(iii-inherited) scores 3489 inherited-tier rows with the
    inherited tier beating B-APP (sign test +121/-71, p = 0.0002).
    RECORDED DEVIATION from the REM-3 confirmation wording ("a
    2000-tick threetier run"): under the merged REM-1/REM-2 selector
    (amended FILL-21 + FILL-33) threetier forms NO hierarchy within
    small-run horizons -- an 8000-tick threetier run
    (runs/rem3-threetier-t8000-s1) shows 58/58 consolidations
    deferred, 0 parents (full 7-channel certification is slower than
    the old first-certificate hoist) -- so no L4 supply exists there
    to demonstrate; the first-encounter demonstration moved to
    gridcreatures, whose fresh-child births under kind parents (230
    by tick 2000) supply the hierarchy organically. The threetier
    half of the confirmation (movement channels alive at run end,
    both configs) is FILL-37's and is met on the threetier twins.

FILL-37 fallback-ladder totality is PER CHANNEL (wave-1 D-6 root cause
and repair; fidelity-restoring reading of spec 7.2/7.3 --
BASE-THEORY-RELEVANT, flag for the final report)
  MOTIVATION: D-6 -- movement-channel emissions (curl/hx/hy/speed)
    DIED mid-run on threetier under BOTH configs. Root cause (this
    round's forensics on runs/wave1-threetier-t100000-s1-bflat,
    probes retained in tmp/d6-*.py): emit() consulted the ladder ONCE
    PER PREDICTION -- the first non-empty rung's winners defined the
    ENTIRE asserted channel set -- so any concept holding at least
    one transform (rung L1) silently stopped asserting every channel
    its transforms did not cover. Measured: curl died at tick 16625
    (the only curl-transform-holding concept c27 served waltzer#2,
    which left the world; successor waltzers landed on veterans c2/c6
    whose only transforms are hx/hy-typed); speed/shape/size died
    together at tick 54869 (the last tick any track was served by a
    transform-less concept at L6 -- persistence was the only rung
    that ever asserted them). Downstream, an uncovered channel could
    never FAIL, so spec 7.3(a)'s escape acquisition "when no
    transform covered the delta type" was unreachable: c2 served
    rotating waltzers for ~90k ticks and never acquired an hy
    transform. A base-learner defect, present in the carried
    gym-experiment learner (both configs).
  WHY IT SHOULD WORK: the spec's own dog-chase passage (matching-
    clean-room architecture-spec.md, Section 10 test case: "has L1-L3
    empty FOR THE RELATION CHANNEL: the ladder falls through
    inheritance (L4 ...) to persistence (L6)") states per-channel
    fallthrough explicitly; 7.2's "prediction is TOTAL" and 7.3(a)'s
    uncovered-type escape acquisition are only coherent under it. The
    per-prediction reading was the deviation, so this is a corrected
    reading, not a new mechanism.
  HOW IT WORKS: emit() builds the assertion list in ladder order --
    the primary rung's winners, then (below own rungs) the L4
    inherited winners, then the L5 world prior, then L6 persistence
    -- and every value-carrying channel is asserted by the FIRST
    transform that covers it (fallback rungs assert only channels the
    instance actually carries, IC-P5 unchanged). The event's rung
    stays the primary rung; per-channel provenance carries the
    source. Failed fallback channels feed the escape locus, restoring
    7.3(a); failed inherited channels route per FILL-36(c). BASE-
    THEORY NOTE for the final report: the per-prediction reading is a
    natural mis-reading of spec 7.2 -- the tex/spec may want
    per-channel totality stated explicitly. CHOSEN-READING FLAG
    (gate-r5 N-1, 2026-08-05): the per-channel ladder consults ONLY
    the primary own rung before falling to L4/L5/L6 -- a channel not
    covered at the primary rung skips the child's own L2/L3
    consultation for that channel. L2's single-argmax form makes a
    per-channel L2 genuinely ambiguous, so this is a chosen reading
    of spec 7.2's per-channel totality (the alternative -- per-channel
    consultation of L2/L3 before L4 -- exists and was not taken);
    surfaced here for the author rather than silently chosen.
  STATUS: implemented (self-tested in prediction.py; confirmed on
    2000-tick threetier twins runs/rem3-threetier-t2000-s1[-bflat]:
    all seven channels emit through end of run on BOTH configs,
    vs the wave-1 100k b-flat twin where curl died at 16625 and
    speed/shape/size at 54869)

MOD-5 base-learner cost repairs (wave-1 REM-5(b); DECISION-IDENTICAL
performance fixes, no mechanism change -- recorded so the author can
see exactly what moved the cost numbers)
  MOTIVATION: wave-1 D-4 measured a config-independent base-learner
    collapse: the OW B-FLAT twin fell 13.07 -> 4.22 -> ~0.9 t/s
    (registration bound 24.7) while concepts grew only 57 -> 267 --
    superlinear in structure, so not the theory-expected O(N) flat
    scan (IC-5). cProfile on a 2000-tick OW b-flat wave-1-config run
    (runs/rem5-profile-ow-bflat-t2000-s1, profile + pstats retained
    next to the run dir) attributes the wall time: (i) 56% in
    journal.committed_view -- a linear scan over ALL journal entries
    per call, called once per bound token per tick (monitor feeds)
    and once per LIVE CONCEPT at every context-chain start
    (FrozenContextView), quadratic within each episode as entries
    accumulate toward the 500-tick commit cap; (ii) 14% in
    ContextNode.derived_member_crit -- the noisy-OR walks ALL of the
    active context's relation edges per candidate scored, per token.
    Sidecar IO was NOT implicated (not in the top-60 functions).
  WHY IT SHOULD WORK: both are pure lookup-structure fixes that
    reproduce the same values by construction, so cost falls with
    zero decision surface: (i) an incremental index maintains exactly
    what committed_view derives (earliest pre-state per (structure,
    key) -- "first pre wins" via setdefault -- and the created set);
    (ii) the noisy-OR products for every member of the active context
    are computed once per tick in the same edge-iteration order (the
    per-concept factor sequence is the same subsequence, so products
    are bit-identical), and relation edges are only sculpted in tick
    phases after the scans.
  HOW IT WORKS: journal.Journal keeps _pre_index / _created_set,
    updated on record_edge/record_created; entry REMOVAL
    (_drop_chain, rollback_chain_keys) can promote a later entry to
    earliest, so removals mark the index dirty and the next
    committed_view rebuilds it from _entries in chronological order.
    matching.Matcher._set_active_context builds a per-tick
    concept -> derived-membership-crit map from the active context's
    relation edges; _priming reads it, falling back to the node
    method off the tick path. Verified: tmp/rem5_journal_index_check
    .py (4000-step randomized record/drop/rollback/commit
    interleaving vs the wave-1 linear-scan semantics reimplemented
    as reference: PASS) and the REM-5(a) decision-identity probe
    (which exercises both fixes end-to-end on gridcreatures
    as-written: events decision-identical, ontology/truth
    byte-identical between two builds sharing these fixes).
  CONFIRMATION (2000-tick, same tick counts as the wave-1
    trajectories): objectworld b-flat seed 1
    (runs/rem5-confirm-ow-bflat-t2000-s1): 64.97 t/s (window 1) and
    21.43 t/s (window 2) vs wave-1's 13.07 / 4.22 at the same
    windows (runs/wave1-objectworld-t20000-s1-bflat) -- 5.0-5.1x,
    with comparable structure mass (53/95 live concepts vs 57/95).
    gridcreatures as-written seed 1 (runs/rem5-confirm-gc-t2000-s1):
    12.08 / 7.21 t/s vs wave-1's 9.42-10.48 / 6.13-6.74
    (runs/wave1-gridcreatures-t20000-s1,s2) while carrying MUCH more
    structure than wave-1 did at the same ticks (190/315 live
    concepts vs 119-128/213-227; 13798/27489 relationship nodes vs
    9065-10389/19486-20465) because the post-REM-1/2/3/4 build is in
    this binary -- the as-written comparison is therefore
    conservative and confounded toward understatement. The journal
    fix's largest wins grow with episode length and population, i.e.
    at exactly the 15k+ tick horizons where wave-1 collapsed;
    re-measurement at scale belongs to the wave-2 registration
    (REM-8(b)).
  STATUS: implemented (validated on the runs above)

--------------------------------------------------------------------------
Entries below appended by the REM-8 KPI-HARNESS + FORENSICS fixer
(2026-08-05; wave-1 CV-2 / CV-3 / D-5, REM-8's non-author parts).
Namespaced REM8-FILL-n after the REM6-FILL-n precedent: three parallel
fixers claimed FILL-33..37 during this fixer's session, so plain-number
claims kept colliding.

REM8-FILL-1 alias-vocabulary completion for the DECISION-10
devolve-to-last-child -- analysis-side state-alias fallback (wave-1
D-5 forensics; AMENDS FILL-29's audit basis and touches the charter
2.4 C7-extended alias vocabulary, so it is flagged for the author)
  MOTIVATION: wave-1 D-5 -- K11 reported unlawful multi-holder states
    GROWING with run length (gc-s2: 9 of 619 audited at 18.8k; tt-s2:
    27 of 261 at 56k; zero at gate scale and on gc-s1/tt-s1).
    audits/d5-k11-forensics.py root-caused ALL 36 unsanctioned tops
    to two producers, neither a mechanism violation:
    (a) gc-s2's 9 (8 solely, 1 jointly): a dissolution cascade leaves
    a parent with one live child, AMD DECISION 10 fires, and
    merge._devolve_parent_to_last_child moves the parent's edges onto
    the last child and sets parent.alias_of = child in ONTOLOGY STATE
    ONLY -- no event of any species is emitted (state-only aliases
    counted from artifacts: gc-s2 480, gc-s1 461, tt-s1 20, tt-s2
    30). The event-built alias resolver (charter 2.4 C7-extended:
    merge absorbed -> survivor, dissolution child -> parent ONLY)
    cannot follow the transfer, so the successor child appears as a
    provenance-less holder of its lineage channels. Producing
    sequence (gc-s2 top 366): fresh_child_born t1500 with
    overrides_at_birth = [] -> ancestors 372/365 devolve f:light to
    it t1546-1684 -> 365 devolves-to-last-child into 366 (state-only
    alias 365 -> 366), handing it 8 lineage-channel edges with no
    journaled origin. (b) tt-s2's 27: the FILL-29 enumeration gap of
    the REM8 FILL-29 AMENDMENT below. "Growing with run length" is
    the dissolution-cascade and re-hoist supply growing. Gate OBS-2's
    prime suspect (the edge_acquired sanction gap) is REFUTED: no
    unlawful top rested on edge_acquired provenance and the
    INT-MOD-1 guard shows no regression; OBS-2 stays open as hygiene
    only.
  WHY IT SHOULD WORK: the transfer is the ontology's own alias idiom
    (the parent becomes an alias of the child; every reference
    resolves through it), so resolving through the state-recorded
    entry restores the single-identity reading the audit needs; the
    fallback is DISCLOSED (count on the resolver and in the K11
    clause detail), keeping charter 2.4 honest -- nothing silently
    trusted. Verified on the wave-1 artifacts: with this and the
    FILL-29 amendment, gc-s2 re-audits 0 unlawful / 619 and tt-s2
    0 / 261, while the clean runs are UNCHANGED (gc-s1 0/627 with
    127 lawful, tt-s1 0/273 with 189 lawful -- identical counts), so
    the fallback flips no previously-lawful verdict.
  HOW IT WORKS: analysis._alias_resolver_tiered(events, tier,
    ontology=None) merges ontology alias_of entries that have no
    producing event and counts them on resolve.state_only_aliases;
    kpi.RunBundle passes its loaded ontology.json for both tiers;
    kpi.k11_exactly_once discloses the count in clause (i). EMIT-SIDE
    GAP (owed to the re-gate build; NOT fixed here to keep the
    parallel fixer surfaces disjoint): merge.apply_dissolution's
    DECISION-10 branch emits no record of the fold -- it should log
    additive default-valued fields (devolved_parent_id /
    devolved_into_id / devolved_channels) on the dissolution event or
    a dedicated species, after which the fallback becomes a pure
    cross-check. AUTHOR ITEMS: (a) charter 2.4's C7-extended alias
    list needs the parent -> last-child species; (b) FILL-29's B4
    amendment inherits this entry's basis.
  STATUS: implemented (kpi --self-test 17/17; forensic evidence
    audits/d5-k11-forensics.py -> d5-k11-forensics-out.txt)
  AMENDED (wave-2 prep, gate-r5 R-2, 2026-08-05): the owed EMIT-SIDE
    GAP is CLOSED. merge.apply_dissolution's DECISION-10 branch now
    records the fold on the dissolution event itself via three
    ADDITIVE default-valued fields (interfaces.DissolutionEvent:
    devolved_parent_id / devolved_into_id / devolved_channels; None
    on non-devolve dissolutions and absent from pre-change
    artifacts), with devolved_channels enumerated from the parent's
    stores in the FILL-11 channel-key vocabulary (the FILL-35
    enumeration, merge._devolved_channel_list), captured BEFORE the
    devolve empties them. Pure logging proven by the byte-identity
    twin discipline: runs/r2-devolve-twin-{pre,post}-gc-t1000-s1
    (same build both sides except this edit; gridcreatures 1000
    ticks seed 1, PYTHONHASHSEED=0) -- truth.jsonl, ontology.json,
    truth_sidecar.jsonl, pair_oracle.json, duplicates.jsonl,
    hierarchy_truth.json, regime.jsonl, config.json byte-identical;
    events.jsonl 31751 = 31751 lines with exactly the 64 dissolution
    lines differing and ONLY by the additive fields (comparator
    runs/r2-devolve-twin-compare.py -> r2-devolve-twin-compare-
    out.txt, 0 failures). The fields are exercised (20 devolve-
    carrying dissolutions in the post run, matching the 20 state-
    only aliases counted in the pre-change gate-scale artifacts),
    and every recorded devolve cross-checks against an ontology
    state alias -- the analysis-side state-alias fallback is now a
    pure cross-check on post-change artifacts, exactly as this
    entry's HOW promised. Self-tests on the amended build: merge 0
    failures, kpi 17/17, hierarchy 0 failures, shadow_monitors
    30/30. AUTHOR ITEMS (a)/(b) above stand unchanged.

FILL-29 AMENDMENT (REM8, D-5 forensics): the sanctioned-origin
enumeration omitted a JOURNALED origin -- merge.apply_channel_hoist
FOUNDS the parent's own edge for the hoisted channel (AMD 7.1
re-hoist), logged by every channel_hoisted event (parent_id +
channel), but only the event's overrides_founded children were
sanctioned. All 27 tt-s2 "unlawful" states were exactly such parents
(one node, 512: born as a starved all-override hoist at t55680, then
7 channels channel-hoisted up to it at t56376 -- producing sequence
in audits/d5-k11-forensics-out.txt). kpi.k11_exactly_once now
sanctions (parent, channel) at every channel_hoisted event. D-5
disposition: IMPLEMENTATION BUG in the analysis-side audit (two
lawful origins unenumerated -- one un-journaled (REM8-FILL-1), one
journaled-but-unsanctioned (this amendment)), NOT an exactly-once
mechanism violation.

REM8-FILL-2 observed-span scoring -- CV-3 / REM-8(c): windowed,
quartered, and run-length-conditioned KPI statistics derive from the
OBSERVED span, never the configured length (KPI-harness correctness;
no derived clock touched -- the F-8 freeze is event-count arithmetic
and is intact)
  MOTIVATION: wave-1 CV-3 -- K23(iv) on tt-s1 reported "PASS: scored
    on the final quarter of a >= 100k run" on a run truncated at
    30429 of 100000 (the clause read configured ticks); worse,
    quarters() placed the "final quarter" of every truncated run
    entirely beyond the observed data (final_lo = 75000 on tt-s1),
    so final-quarter clauses scored an EMPTY window and quarter
    denominators charged unobserved exposure.
  WHY IT SHOULD WORK: span = min(configured, observed last tick)
    equals the configured length on complete runs (complete-run
    scoring unchanged) and on truncated runs makes every quarter/
    half/window statistic describe data that exists. The one clause
    whose CONTENT is the configured length (K23(iv) length
    robustness) cannot be span-scored honestly on a truncated run,
    so it reports UNOBSERVED -- realized as the charter-2.1 verdict
    UNDERPOWERED carrying an "UNOBSERVED:" detail marker, because
    2.1 fixes the five-verdict vocabulary and UNDERPOWERED already
    has the required never-PASS / never-FAIL semantics; admitting
    UNOBSERVED as a sixth verdict is left to the author (REM-8(e))
    -- the fixer work order's "mark UNOBSERVED" is thus implemented
    without a unilateral charter amendment (recorded deviation).
  HOW IT WORKS: kpi.RunBundle.span; quarters(), count_by_quarter(),
    K4(iii) late-arrival boundary, K5(i) halves, stationary_lo(),
    K19(iii) skip fraction, K20(i) T/2, K23 coverage quarters,
    K23(iv), K28 adequacy span and T/2 all read span. K23(iv):
    PASS only on span >= 100k; UNOBSERVED/UNDERPOWERED when
    configured >= 100k but observed below it; absent otherwise.
    K19(v) still reports configured-vs-observed coverage and FAILs
    truncation (unchanged, the OW precedent).
  STATUS: implemented (kpi --self-test 17/17; wave-1 tt-s1 re-score
    retained as
    runs/wave1-threetier-t100000-s1/kpi-report-rem8-fix.md)

REM8-FILL-3 K14(i) G7 starvation audit realization -- CV-2 /
REM-8(d): starvation exceptions on the duplicate-completion clause
are AUDITED against world-side supply, never asserted
  MOTIVATION: wave-1 CV-2 -- K14(i)'s detail said "starvation
    exceptions need the G7 audit at wave level" but no audit
    existed; per charter 2.5 an un-audited starvation excuse is a
    FAIL, so the clause could only FAIL on incomplete pairs and a
    genuinely starved world was indistinguishable from a broken
    consolidation face.
  WHY IT SHOULD WORK: the audit basis is WORLD-side and learner-
    independent, so a build that starves its own monitors cannot buy
    the excuse (the asserted-starvation trap charter F-7 exists to
    close): for a SAME-OBJECT pair the deduplicated per-channel
    event supply is upper-bounded by the shared object's
    ground-truth attended ticks after the nomination tick
    (FILL-10(c)'s world-side supply-proxy family, computed from
    truth.jsonl attendance); judging that upper bound against the
    frozen per-channel certification clock (FILL-25 register,
    per_channel_shared_events = 27) gives: supply < clock -- the
    world genuinely could not feed the monitor to certification, an
    AUDITED exception (F-7: UNDERPOWERED, never PASS); supply >=
    clock -- the excuse is void, FAIL.
  HOW IT WORKS: kpi.k14_consolidation clause (i): PASS iff all
    nominated true-duplicate pairs complete; FAIL if any incomplete
    pair has world supply >= clock (unexcused count and minimum
    unexcused supply reported); UNDERPOWERED only when every
    incomplete pair is audited-starved. Clauses (ii)-(iv) unchanged.
  STATUS: implemented (kpi --self-test 17/17; wave-1 tt-s1 re-score
    cited in REM8-FILL-2's STATUS)

MOD-6 in-harness wall cap (wave-1 REM-5(c) / CV-4; instrument only,
no learner surface touched)
  MOTIVATION: wave-1's pace cap was enforced by an EXTERNAL poller;
    it died, and three runs overran the 3 h cap to 5 h 16 m before
    the evaluator killed them by hand (CV-4). Enforcement must not
    have a single point of failure outside the run process.
  WHY IT SHOULD WORK: the run loop itself is the only component
    guaranteed alive while the run is alive; a per-tick elapsed
    check cannot outlive it, cannot miss it, and bounds overrun by
    one tick's duration.
  HOW IT WORKS: harness --max-wall-seconds <s> (default None = no
    cap): the loop checks wall time before each tick and truncates
    through the SIGTERM-clean dump path (ontology.json with
    harness_truncated_at_tick / harness_wall_cap_seconds /
    harness_wall_elapsed_seconds, sidecars, trace and timing
    flushed), writes TRUNCATION-NOTE.md into the run dir, and exits
    143 (= 128 + SIGTERM) so existing truncation tooling classifies
    the run correctly; the note and ontology fields distinguish
    self-cap from an external kill. External pollers remain
    optional belt, never the enforcement mechanism.
  DEMONSTRATED: runs/rem5-wallcap-demo-gc-s3 (cap 15 s: truncated
    at tick 363 of 20000, elapsed 15.1 s, note + ontology fields
    present) and runs/rem5-wallcap-demo-gc-s4 (cap 8 s: exit code
    143 verified, all dumps including sidecars present).
  STATUS: implemented (demonstrated on the runs above)

REM6-FILL-1 W8 pair oracle -- derivation conventions, band unit, and
the K12/K15/K16/K17 clause realizations (REM-6 / wave-1 CV-1;
charter Section 7 item W8. Named REM6-* rather than the next bare
FILL number: three remediation fixers appended concurrently this
round and the ledger has already had one NUMBERING REPAIR; the
prefix follows the INT-FILL precedent for series separation.)
  MOTIVATION: wave-1 CV-1 -- K12, K15, K16, K17 (and K22(a)) were
    targeted but uninstrumented: NOT-EXERCISED on every run,
    accumulating toward UNTESTED, which blocks the campaign VALID
    verdict (W-4) regardless of every other fix. The charter defines
    W8 (pair classification SAME-OBJECT / SAME-KIND-DISTINCT
    above-band / sub-band / UNRELATED, per-object divergent-channel
    existence, vacuousness flags) but no source fixes the derivation.
  WHY IT SHOULD WORK: every rule is derived from generative state the
    gyms already hold (charter Section 7 calls W8 "cheap derivations"),
    is uniform across all four worlds and their variants (no per-gym
    special cases beyond the id scheme), and is recomputable by an
    independent auditor from pair_oracle.json alone (charter 2.4):
    the pair verdict is a pure function of the emitted per-object
    laws, so no combinatorial pair enumeration is written.
  HOW IT WORKS (sidecars.py SidecarWriter + pure functions; kpi.py
    wiring):
    (a) PER-OBJECT LAWS: per registry channel, Welford mean /
      per-tick jitter sd / n over the object's NOISELESS true_state
      stream (the same authority truth.jsonl quotes); first_tick
      recorded (pair onset = max of first_ticks).
    (b) SAME-OBJECT = same id OR same kind-preserving lineage root
      (union over lineage successions -- exactly the FILL-10
      duplicate-respawn rule; ObjectWorld HATCH is kind-changing and
      never unions). lineage_pairs records each succession with its
      onset tick.
    (c) GROUP CHAIN = the W1 kind-lineage labels above the individual
      (sublabel / kind / super-kind). Pairs whose chains intersect are
      SAME-KIND-DISTINCT (sub-kind mates AND sibling kinds under a
      true super-kind -- the waltzer/twirler guard pair is above-band
      distinct, never UNRELATED); disjoint chains are UNRELATED.
    (d) BAND: above-band iff any common channel's FILL-10(d)
      separation >= 1.0 noise unit -- the per-observation unit itself,
      the same shared/divergent split the W2 templates already use
      (no tuned constant; the SM-2 seed coefficient 0.798 was
      considered and the 1.0 unit kept for consistency with the
      already-frozen W2 convention; boundary-sensitive pairs between
      0.798 and 1.0 do not exist in any current world's templates).
    (e) OVERRIDE GROUND TRUTH (K12): divergent_vs_kind = channels
      where the object separates >= band from its leave-one-out kind
      template (template mean = mean of the OTHER members' means;
      template jitter^2 = mean of their jitter^2 + variance of their
      means; lineage-equivalents excluded from "others" so duplicate
      generations cannot dilute the template toward the object).
      vacuous_vs_kind = empty set. Single-member kinds carry the
      empty set (no individual-vs-kind distinction exists).
    (f) K16 VACUOUSNESS (B10 "no resolvable divergent channel from
      the parent's pooled population"): child divergence = union of
      above-band separations against the OTHER objects the parent's
      family represents (parent's majority object + other children's;
      SAME-OBJECT members contribute nothing -- the D-1 duplicate
      stack is vacuous by construction); no attributable family
      member -> fall back to divergent_vs_kind; child without
      committed grain -> unattributable, excluded and disclosed.
      Zero vacuous children = clause (i) PASS with the real count
      (nothing accumulates) and clause (ii) NOT-EXERCISED (recall
      target empty) -- never a silent skip.
    (g) CLAUSE REALIZATIONS: K12(ii)/(iii) windowed recall/precision
      trends replayed cumulatively from the birth/retire event stream
      per window (MK forbid-declining; the event stream IS the dump
      grain). K17: FILL-21 "deferred" fires are B11(iv) NON-VERDICT
      states -- reported with counts per ground-truth class, never
      judged as wrong verdicts (same exclusion in K15(ii) modal
      closure and K18(i) false-consolidation counting); the
      SAME-OBJECT correct set includes consolidation_fired:dissolution
      (SMD 3.3 / FILL-17: dissolution IS the consolidation shape for
      ancestor pairs -- flagged here because it makes the frozen B11
      map concrete; critic review invited).
    (h) PURE LOGGING: the writer consumes no RNG and touches no
      learner state; pair_oracle.json is written on the close path
      (SIGTERM-clean dumps included).
    CONFIRMATION (2000-tick mule run, runs/rem6-mule-t2000-s1 and
    its fully-stamped twin runs/rem6-mule-t2000-s1-twin,
    PYTHONHASHSEED=0 seed 1): K15 (i) real numbers (0 destructive
    merges vs budget 0.047; 10 deferrals reported; (ii) UNDERPOWERED
    honestly -- no true closures among above-band pairs yet), K16
    PASS with real numbers (0 vacuous of 4 attributable children; 0
    false dissolutions; 0 zero-evidence dissolutions of 4 stamped),
    K17 real rows (SAME-OBJECT modal consolidation_fired:dissolution
    5/11, p=0.726 FAIL; 9 deferrals disclosed as non-verdict), K12
    scores (precision 0.286 vs permutation 95th pct 0.571, FAIL,
    7 live overrides / 8 GT channels) -- no W8-missing NOT-EXERCISED
    anywhere. Richer supply on runs/rem6-gridcreatures-t2000-s1
    (seed 1, fully stamped): K12(i) PASS (precision 0.142 vs perm
    0.108, recall 0.446, 492 live overrides / 157 GT channels), K15
    PASS (0 destructive of 612-closure above-band row; 463 deferrals
    reported), K16 real FAILs the instrument now surfaces (recall
    3/36 non-starved vacuous children dissolved; 57 false
    dissolutions vs budget 3.83; (iv) 0 zero-evidence of 154
    stamped), K17 four real rows (UNRELATED row PASS p=0.0000).
    RECORDED DEVIATION from the REM-6 confirmation wording ("K12
    scores on threetier"): under the merged REM-1/REM-2 selector
    threetier forms NO hierarchy at small-run horizons -- this
    round's runs/rem6-threetier-t2000-s1 (0 structural events),
    runs/rem6-threetier-t6000-s1 (0 fires, 149 nominations), and
    FILL-36's recorded 8000-tick run (58/58 deferred, 0 parents) --
    so no override births exist there to score; K12's demonstration
    moved to gridcreatures + mule (above), the same deviation route
    FILL-36 recorded for its threetier half. Self-tests: src.sidecars
    (threetier + mule oracle checks: guard pair above-band on
    curl+hue, molt pair SAME-OBJECT, cross-half curl separation 3.24
    ~ the notes-math 4.4 case), src.kpi --self-test, src.merge all
    pass.
  STATUS: implemented

REM6-FILL-2 W10 action provenance -- evidence_n stamps on
reversal-capable structural events and the K22(a) / K16(iv) audits
(REM-6 / wave-1 CV-1; charter C3(a) and B10's T1 pin)
  MOTIVATION: K22(a) (fresh-evidence-rule violations) and K16(iv)
    (zero-evidence dissolutions, T1) were NOT-EXERCISED for want of
    the W10 action-provenance tags: no structural event carried the
    evidence count its licensing rule consulted.
  WHY IT SHOULD WORK: C3(a) defines the violation as "a reversal
    fired with zero deduplicated evidence events on that boundary
    since its counterpart action ... implementation-visible from
    provenance tags"; stamping each reversal-capable event with its
    boundary's OWN evidence count at fire makes the audit an exact
    difference of two logged integers -- no reconstruction, no new
    statistics. Pure logging: the fields are assigned after the
    decision from read-only state; nothing reads them back (verified
    by grep: evidence_n has no consumer outside kpi.py), so decision
    paths are unchanged and the determinism-twin discipline is
    undisturbed.
  HOW IT WORKS: interfaces.py adds default-None evidence_n to
    DevolveEvent, ChannelHoisted, AdoptionEvent, EvictionEvent,
    OverrideBorn, OverrideRetired, DissolutionEvent; learner.py
    stamps: placement moves = the record-basis size n_now the
    INT-FILL-2 licensing itself consulted; override birth/retire =
    the W_over accumulator's observed increments (eta_acc.n);
    adoption/eviction = the child's subtree record-basis size;
    dissolution = the monitor's scored deduplicated events on the
    child's stream (the FILL-17 verdict basis), read for K16(iv).
    kpi.py K22(a) per-family violation semantics: placement /
    membership stamps are record-basis SIZES continuous across the
    same raw node id -- a same-raw-id reversal whose basis did not
    grow (delta <= 0) fired on zero fresh evidence; override stamps
    are per-accumulator observation COUNTS that reset when the
    accumulator is recreated -- the violation is a reversal fired
    from an accumulator that observed nothing (count <= 0), while a
    reset with observations is evidence arriving after the
    counterpart. Reversals whose boundary history is SEVERED by
    alias folding (different raw ids joined by resolution) are not
    clause-(a)-adjudicable and are DISCLOSED with a count; clauses
    (b)/(c) own their oscillation content. Zero violations required;
    unstamped reversals (pre-REM-6 artifacts) surface as
    NOT-EXERCISED; zero reversals is PASS by construction. K16(iv):
    zero dissolutions with evidence_n == 0 (T1), NOT-EXERCISED only
    when no dissolution fired or none is stamped. The FILL-36(d)
    transform-tier override birth/retire emissions are stamped
    identically (found unstamped in the first confirmation run).
    NOTE (defect found during confirmation): the first stamp read
    child.instances AFTER apply_dissolution had folded them into the
    parent's kind store, reading 0 for every fire; fixed to the
    monitor's scored-event count -- the mule confirmation then shows
    0 zero-evidence dissolutions of 4 stamped fires (the 4 "zero"
    readings were the instrument bug, not a T1 violation).
    PURE-LOGGING PROOF (cross-build byte identity): the pre-stamp
    and post-stamp builds produce byte-identical truth.jsonl /
    ontology.json / all sidecars on the same seed, and events.jsonl
    differs ONLY in evidence_n values on 9 lines (cmp + field diff,
    runs/rem6-mule-t2000-s1 vs runs/rem6-mule-t2000-s1-twin) --
    decisions provably unchanged; no consumer of evidence_n exists
    outside kpi.py (grep-verified).
    CONFIRMATION: runs/rem6-mule-t2000-s1-twin K22(a) PASS ("zero
    reversals; fresh-evidence rule unviolated by construction") and
    K16(iv) PASS (0 of 4). runs/rem6-gridcreatures-t2000-s1 (fully
    stamped, 2080/2080 events): K22(a) FAIL with real numbers -- 3
    zero-fresh-evidence reversals of 208 audited, 88 alias-severed
    histories disclosed, K16(iv) PASS (0 of 154). FINDING for the
    next evaluation round (implementation attribution, NOT an
    instrument defect): all 3 violations are membership-tier
    evict->adopt reversals on the SAME raw child (id 43) with
    IDENTICAL record bases ticks 281->287, 1256->1558, 1078->1234 --
    the record-route adoption path has no fresh-evidence guard
    against a prior eviction, though AMD 5.3 makes eviction
    fresh-evidence-ruled; the audit now sees exactly this.
  STATUS: implemented

--------------------------------------------------------------------------
Wave-3 cure round (2026-08-05): the five untried full-merge
reachability routes (wave-2 evaluation Section 5 / registry Q-1
remaining routes (a)-(c) + the two named author-reading routes). Each
is a SEPARATE ledger entry under its own LearnerConfig.routes letter
(harness --routes), independently ablatable; --routes "" reproduces
the wave-2 gated build. Entries chosen as READINGS of ambiguous text
are AUTHOR-FLAGGED: implemented for measurement, adoption is the
author's call (charter D2(b)).
--------------------------------------------------------------------------

W3R-FILL-1 (route "a") SM-2 band seeding realized at pair-monitor
nomination -- amends INT-FILL-7's seed-0 shortcut [W2R-1]
  MOTIVATION: wave-2 4.1 -- 1654 DIVERGENT certificates at n_a+n_b <=
    12 events on the mule Qa instrument; terminal, document-lawful,
    merge-blocking; INT-FILL-7's recorded rationale ("costs clock,
    not validity") contradicted by measurement in two consecutive
    rounds.
  WHY IT SHOULD WORK: SM-2's 0.798 x floor/scale seed exists exactly
    to price early fluctuation before a variance estimate stabilizes;
    FILL-15's pseudo-event mixing is already implemented and
    self-tested; with a seeded band a 3-12-event crossing is
    impossible by construction while the frozen 27-event clock is
    unchanged (the seed decays out on the ordinary schedule; F-8
    intact -- no clock re-derivation).
  HOW IT WORKS: learner._route_a_channel_seeds derives per-channel
    seeds at concept-tier nomination exactly as SM-2 states --
    band_seed(sigma_f, scale) with scale = the LARGER of the two
    members' committed predictive scales (sqrt of the feature edge's
    NG predictive_scale2); channels with no committed scale on either
    member, and ALL channels at the context/dissolution call sites
    (exercised channels unknown there), fall back to the
    founding-noise pair seed band_seed(floor, floor) = 0.798
    (learner._route_a_seed -- SM-2's own young-pair regime, scale =
    floor, no new constant). Wired through the existing pair_seed /
    channel_seeds parameters (INT-FILL-7 kept them plumbed).
  STATUS: implemented (wave-3 cure round; validated in the w3cure-*
    census)

W3R-FILL-2 (route "b") FILL-14 cold-start length DERIVED from alpha_e
-- amends FILL-14's fixed five [W2R-3]
  MOTIVATION: wave-2 4.1 -- the five-event Welford floor still admits
    the measured first-bet variance underestimates (FILL-14's own
    recorded risk realized at scale); its "sub-1-percent" tail level
    was itself an undeclared constant.
  WHY IT SHOULD WORK: FILL-14's chi-square arithmetic generalizes
    with no free constant: (1) c_star = the smallest variance-
    underestimate factor that lets ONE typical-scale payoff fake a
    first-bet boundary crossing, solved from the wealth's own closed
    form (c/4 - 0.5 log 2 + log(2 Phi(sqrt(c/2))) = log(1/alpha_e);
    c_star ~ 26.2 at alpha_e = 1e-3); (2) n_star = the smallest
    estimator count for which drawing that severe an underestimate is
    itself an alpha_e-consistent event (chi-square lower tail <=
    alpha_e). Both stages own their constants in alpha_e.
  HOW IT WORKS: shadow_monitors.cold_start_len(alpha_e) (bisection +
    regularized incomplete gamma, cached); BettingWealth.cold_start
    field; pool/monitor plumbing applies it at creation only.
    MEASURED RESULT: n_star = 5 at alpha_e = 1e-3 (chi2_5 tail at
    5/26.2 = 7.9e-4 <= 1e-3; chi2_4 = 2.8e-3 fails) -- the derived
    value EQUALS FILL-14's frozen five, so route "b" is
    behavior-identity at the campaign alpha and the wave-2 driving
    quantity is NOT attributable to the cold-start length. Kept as a
    route for ablation honesty and for any alpha_e change.
  STATUS: implemented (behavior-identity at alpha_e = 1e-3, derivation
    recorded)

W3R-FILL-3 (route "c") AMD 3.1 familiarity floor at certificate
terminalization [W2R-2 reading 1] -- AUTHOR-FLAGGED READING
  MOTIVATION: wave-2 4.1 -- 2690 one-sided DIVERGENT certificates on
    mule-s1 (one stream EMPTY; narrative exhibit: pair (5,9) f:hy
    DIVERGENT at n_a=0/n_b=7, tick 16); a stream never drawn cannot
    testify to distinctness or sameness, yet its certificate is
    terminal and merge-blocking.
  WHY IT SHOULD WORK: AMD 3.1 already defines the theory's own
    evidence floor (a kind exists at >= 2 familiar individuals;
    familiarity = a closed encounter), and INT-FILL-1/INT-FILL-2
    already read it as the pair-grain and reversal-licensing unit (no
    new constant). Read at the certificate grain: no per-channel
    certificate may terminalize while EITHER stream's event count on
    that channel is below 2. Kills the one-sided class entirely; a
    supply-adequate pair loses at most 2 events of clock.
  HOW IT WORKS: ChannelLedgerEntry.certify(alpha_e, floor);
    PairMonitorPool.familiarity_floor = 2 under route "c"; the floor
    exempts dissolution monitors (FILL-17: the b-side is a VIEW of
    the same population, not a second stream -- the both-streams
    reading would bar dissolution by construction).
  AUTHOR-DECISION: this is the queued registry author item 9 (AMD 3.1
    onto SM-8/SMD 2.8). The floor at CERTIFICATE TERMINALIZATION is
    the smallest reading that touches the measured driver; the
    alternative (floor at NOMINATION) would starve the near-spawn
    route wholesale. Numbers attached for the decision: wave-2
    one-sided count above; wave-3 census one-sided counts in the
    cure-round report.
  STATUS: implemented (route-flagged; adoption pending author)

W3R-FILL-4 (route "d") FILL-1 dedup grain at the monitor:
outcome-change re-arm [W2R-2 reading 4] -- AUTHOR-FLAGGED READING
  MOTIVATION: wave-2 4.1 -- INTERNAL starvation on rotation worlds:
    100 percent of base-threetier consolidation fires are starved
    deferrals while the K14 G7 audit shows world-side supply >= the
    27-event clock on 143-152 pairs per run; the monitor's
    once-per-(stream, channel, bucket)-per-encounter grain collapses
    the supply the world provides.
  WHY IT SHOULD WORK: SMD 2.7's dwell-honesty sentence prices a
    CONSTANT behavior at one increment; a bucket REVISITED after the
    channel's outcome has CHANGED is a fresh distinguishable
    agreement ("distinct outcome buckets" in world terms), not dwell.
    Under this reading an outcome change re-arms the (stream,
    channel) scored-bucket set within the encounter; unchanged
    outcomes still deduplicate, so agreement still cannot ratchet by
    sitting still.
  HOW IT WORKS: PairMonitor.dedup_rearm + last_bucket bookkeeping in
    observe(); pool-level switch under route "d". FILL-1's encounter
    re-arm is unchanged; the amendment only adds the within-encounter
    outcome-change re-arm.
  AUTHOR-DECISION: registry author item 8 (whether the deduplicated
    per-channel accrual is the intended reading of SMD 2.7/SM-9's
    conditional guarantee). This is the smallest reading that
    reconciles the G7 world-side count with the monitor's accrual;
    the alternative (keep the strict grain and declare rotation-world
    starvation lawful) leaves K14 unreachable on those worlds.
  STATUS: implemented (route-flagged; adoption pending author)

W3R-FILL-5 (route "e") FILL-34 scope extended to DECLARED
regime-modulated feature channels [W2R-2 reading 3] -- AUTHOR-FLAGGED
READING
  MOTIVATION: wave-2 4.1 / FILL-34's own queued scope limit (i): GC
    f:light (the one sidecar-listed regime-modulated channel) is the
    single largest SAME-OBJECT DIVERGENT channel (1442 of 5741 on
    gc-s2) and blocks every fuzzit-respawn full merge; the REM-4
    conditioning could not touch FEATURE channels.
  WHY IT SHOULD WORK: the same like-for-like principle FILL-34
    applies to transforms: a phase-split true-duplicate pair earns
    f:light DIVERGENT out of the regime difference, not the identity.
    The learner cannot know which features are regime-modulated, so
    the set is a GYM-DECLARED measurement characteristic
    (ExtractorSpec.regime_modulated -- exactly the channel set the W4
    sidecar publishes in channel_modulation_sigma; declared like
    sigma_f, not per-tick ground truth). For a marked channel the
    comparison is scoreable only between members holding membership
    evidence under the CURRENT committed context (ruling #11 derived
    membership -- theory-owned per-condition presence bookkeeping);
    an unscoreable counterpart is omitted (the FILL-34 deferral),
    never manufactured into DIVERGENT.
  HOW IT WORKS: learner._feed_pool_features under route "e":
    _holds_under_condition(cid, kid) reads member ladders + relation
    aggregations of the resolved committed context; marked channels
    with an unscoreable committed member are skipped, unscoreable
    counterparts return None (PairMonitorPool already omits them).
    Gyms mark: gridcreatures light; threetier speed, curl; mule and
    objectworld none (mirrors sidecars._regime exactly).
  AUTHOR-DECISION: registry author-queue item 2 (FILL-34 scope (i)).
    The declared-marker route needs no machinery the theory does not
    own AT SCORING TIME, but the marker itself is an endowment
    declaration -- whether the endowment may carry per-channel
    regime-modulation flags is the author's surface.
  STATUS: implemented (route-flagged; adoption pending author)

W3R-GYM-1 SupplyProven duplicate-certification mini-world [W2R-4
route (d)] -- gym + instrument work, no mechanism content
  MOTIVATION: wave-2 4.1(e) -- no existing world provably supplies 27
    deduplicated events per exercised channel per stream at the
    monitor's grain inside the wall; the 6.2 endgame needs a world
    where a zero census is a mechanism result, not a supply result.
  WHY IT SHOULD WORK: proposals/gym-supplyproven.md Section 2 -- the
    re-encounter schedule (48-tick cycle), the dedup floor (>= 1
    event per channel per encounter for static channels), and the
    sub-band offset lattice (max 1.0 sigma_f < 1.6 sigma_f) give
    supply >= clock BY CONSTRUCTION within 2000 ticks and true-
    duplicate pairs at the certificate grain by the SMD 2.3 identity.
  HOW IT WORKS: src/gyms/supplyproven.py (6 statics, 2 kinds, 3
    channels, interleaved 4-of-6 rotating attention); the module
    smoke asserts the schedule, the >= 32 dedup floor, and the
    sub-band lattice on every run.
  STATUS: implemented (validated: first organic certified full merges
    of the campaign, K15-clean -- wave-3 cure round census)

W3R-FIX-1 cross-tier monitor-feed contamination -- score_event tier
filter (implementation defect, NOT a reading; always on)
  MOTIVATION: replay probe on the first wave-3 supplyproven census
    (seed 2): pair (2,3) fully SHARED on all three real channels by
    tick 55 yet deferred at 4000 with ledger channels rung:1:1,
    rung:2:1, rung:3:1, rung:4:1 stuck OPEN -- context-tier channels
    inside a CONCEPT-tier monitor. PairMonitorPool.score_event
    matched monitors by numeric member id with NO tier filter, and
    concept and context ids collide numerically (the BUG-11 lesson
    the pair registries already learned); every id-colliding pair
    accumulated foreign-tier forever-OPEN channels, an
    unreachable-by-construction FILL-21 defer that silently blocked
    the SM-11 full merge. A live contributor to the wave-2 zero
    census on low-id pairs in ALL worlds.
  WHY IT SHOULD WORK: monitors consume their own tier's deduplicated
    stream by construction in the theory (SMD Section 5 tier
    symmetry: the context tier runs the SAME instrument on ITS
    stream); the numeric join was never a sanctioned identification.
  HOW IT WORKS: score_event(..., tier=) skips monitors of a different
    tier; learner._feed_pool_concept passes "concept",
    learner._feed_pool_context passes "context". Certificates,
    closures, and note_pair_drift were already tier-keyed.
  STATUS: implemented (wave-3 cure round; the headline census re-run
    on the fixed build)

--------------------------------------------------------------------------
Entries below appended in the post-R9 TINY round (author-ordered
runner-up consolidation test, 2026-08-05). Flag-controlled; the default
build (--consolidation pairwise) is byte-identical to the R8/R9 build
(twin-proven: runs/rucheck-pairwise-twin-sp2000-s1 vs
runs/w3fix-supplyproven-t2000-s1-roff -- events.jsonl and truth.jsonl
byte-identical, ontology.json equal).

RU-VAR-1 runner-up consolidation variant (AUTHOR-FLAGGED -- the
author's own proposal, implemented as ordered; --consolidation
runnerup, default pairwise)
  MOTIVATION: final-report 3.1 -- the honest pairwise certificate
    path starves on COMMIT-ROUTING (argmax loser never commits; its
    monitor stream stays empty; 58/58 fires starved deferrals on
    threetier 8k; 0 parents at 94.6k). The author's proposal: replace
    the pairwise equivalence monitor for concept-tier PEER
    consolidation with PARALLEL monitors of the EXISTING ruling-#13
    species -- one per serious runner-up of a match (co-activation
    gated), null = "this runner-up is an adequate predictor of this
    committed stream" -- so the missing evidence direction fills
    automatically from bid-defined placement; and render the verdict
    with the EXISTING three-way comparison over the monitors'
    accumulated prequential performance records at encounter closes.
    Fewer mechanisms: one monitor species, one comparison principle.
    Accepted trade-off (author): no anytime equivalence certificate;
    churn control via argmax + hysteresis/dead-zone semantics.
  WHY IT SHOULD WORK: the runner-up monitor consumes the WINNER's
    committed stream -- the stream commit-routing actually fills --
    so one-sided routing no longer starves the pair question; the
    species, its alpha discipline (alpha_e boundary), its R4 dedup,
    and the three-way's pricing/hysteresis are all EXISTING
    machinery; a fired monitor (winner's structure decisively beats
    the runner-up on this stream) is a divergence verdict for its
    channels.
  HOW IT WORKS: shadow_monitors.RunnerUpMonitor = a directional
    wrapper holding one monitors.IdentityMonitor (null = rival's ll,
    challenger = the winner at its frozen LC-8 ledger mass, alpha_s0
    = the pool's alpha_e) plus the prequential record perf[ch] = [n,
    sum rival ll, sum winner ll] -- exactly the two lls each scored
    wealth update consumed, logged, nothing else. PairMonitorPool
    owns nomination (peer concept-tier nominations open BOTH
    directions; ancestor pairs still route to the dissolution
    monitor; the context tier keeps the pairwise species -- see
    RU-FILL-1), the SM-7 alpha accounting (monitors_opened), FILL-16
    decay retirement, SM-14 alias moves, and the refutation sweep in
    verdicts() (fired -> ChallengeDied with the net-favored channels;
    pair blocked from re-nomination this run). VERDICT PATH:
    learner._runnerup_close_verdicts at both FILL-1 boundaries (track
    death, episode close) runs merge.three_way_prequential -- the
    verbatim AMD 2.3 pricing / FILL-6 placement marginal / eta
    dead-zone / DECISION-11 block of three_way_comparison -- over
    per-channel marginals ml_sep = own-stream forward lls, ml_pool =
    counterpart-on-stream forward lls, summed over directions holding
    records; sibling pairs restricted to the DECISION-17
    override-channel basis; verdict part -> hoist, pool -> full merge
    (hoist when the FILL-35 residue enumeration is nonempty, the
    SM-11 mirror), executed through the SAME _pair_executor as the
    certified path (FILL-2: destructive edits only from this verdict
    path under the flag). FILL-4 registry entries carry band 0 (the
    FILL-18 unexercised convention -- the prequential path froze no
    bands).
  STATUS: implemented (flag-controlled; adoption pending author).
    MEASURED CAVEAT surfaced, not silently patched (probe
    tmp/ru_probe_verdicts.py, supplyproven s1): the prequential pool
    hypothesis is structurally SEP-BIASED -- each concept's own
    predictive conditions on its own past (self-fit), the runner-up's
    cross predictive conditions only on ITS stream, so ml_pool
    under-credits pooling by a cold-start transient (~10-15 nats
    accrued in the first ~5 encounters, permanent in undecayed sums)
    plus a steady ~0.016-0.03 nat/event/channel drift, against a
    SUB-NAT price (log(1/p_new) ~ 0.2-0.7 on supplyproven); a
    root_root true-duplicate pair whose early window shows no
    cross-advantaged channel therefore never pools. Consolidation
    that DOES happen rides part -> hoist in the early window, then
    placement lift + sibling-basis pool / dissolution. UNTRIED
    IN-RULES ROUTES surfaced for the author: (i) decay the perf sums
    on the inherited effective-evidence schedule (kills the
    transient, bounds the drift; every other accumulator in the
    build decays); (ii) score ml_pool as a refit pooled predictive
    (leaves prequential logging); (iii) price at the record-route
    Bayes grain instead of p_new. CONFIRMATION RUNS (registry R10):
    runs/ruvar-threetier-t8000-s1 (waltzer kind parent forms at tick
    1500 and survives -- the final-report 3.1 deadlock breaks;
    comparator 0 parents, 58/58 starved), runs/ruvar-mule-t4000-
    s{1,2} (cw/ccw sub-kind merges ZERO both seeds; molt duplicates
    merge 2/seed; cross-kind REVERSIBLE hoists appear: final
    cross-kind spurious parents 2/3 vs comparator 0/2),
    runs/ruvar-supplyproven-t2000-s{1,2} (full merges 1/2 and 0/2 vs
    comparator 2/2 -- the sep-bias above is the binding constraint).

RU-FILL-1 readings the variant order left open (all smallest-
reasonable; one entry as ordered)
  MOTIVATION: the order pins species, gate, cadence, and comparison
    but not the following surfaces; each needed one reading before
    code could be written.
  WHY IT SHOULD WORK: every reading below reuses an existing device
    of this build verbatim; none introduces a constant.
  HOW IT WORKS: (a) TIER SCOPE: the variant replaces peer monitors at
    the CONCEPT tier only; the context tier and the dissolution
    route keep the pairwise species (the FILL-34 scope-limit
    precedent; every confirmation target is concept-tier).
    (b) DIRECTIONS: nomination opens BOTH directional monitors; a
    direction accrues only when its stream owner wins commits
    (bid-defined placement fills it); the verdict runs over the
    union of directions holding records, each CONTRIBUTING direction
    required to span >= 2 FILL-1 encounters (INT-FILL-1's AMD 3.1
    familiarity unit at this path's grain).
    (c) DEDUP: the species' own R4 event_key carries
    "<encounter>:<bucket>" so the grain equals the pair monitors'
    (stream, channel, bucket)-per-FILL-1-encounter rule.
    (d) REFUTATION: fired at the pool's alpha discipline
    (valence-flat boundary log(1/alpha_e)); divergent channels = the
    channels whose net record favors the winner (perf own > rival);
    the refuted pair is not re-nominated this run (the prequential
    path has no band basis for the FILL-5 drift screen -- declared
    narrowing, adequate at the 2k-8k confirmation grain).
    (e) RECORD RETENTION -- AMENDED (2026-08-05, R11 ruling; the
    judge's named fix, RU-VAR-1 corrective route (i)): perf sums and
    counts DECAY on the existing effective-evidence schedule -- the
    same RHO_RET factor on the same attendance-clock steps decay_all
    already applies to the monitor's n_eff (shadow_monitors.py
    decay_all, RU loop; no new constant, no new clock). Count and
    both log-loss sums contract together, so per-channel prequential
    MEANS are preserved while the runner-up's cold-start transient
    (~10-15 nats, the R11-measured cause of the sep-bias in
    runnerup-monitor-report.md 3.1) washes out instead of being a
    lifetime carry, and the steady self-fit drift is bounded. The
    original UNDECAYED reading (the literal "sums + counts") is
    superseded; it was the load-bearing defect behind the
    supplyproven 2/2 -> 1/2, 0/2 regression. Self-test coverage:
    shadow_monitors check (5c) (decay factor identical to n_eff's;
    means preserved). Confirmation bars for this micro-round:
    supplyproven 2k s1/s2 full merges 2/2 both seeds; threetier 8k
    s1 waltzer parent still forms and survives with no cross-kind
    spurious regression; mule 4k s1 cw/ccw guard still zero.
    (f) EXECUTION GUARDS mirrored from FILL-21/SM-11: a pool verdict
    with FILL-35 residue executes hoist; a hoist with no SHARED
    channel does not execute (no shared payload); ETA STATE lives in
    a SEPARATE PairStateRegistry (the BUG-1 lesson: prequential and
    record-route increments are different scales).
    (g) OBSERVABILITY: ConsolidationFired / ChallengeDied /
    PairNominated / PairMonitorClosed reused verbatim (two
    directional nominations per pair); ontology dumps carry
    ru_monitors_open / ru_refuted_pairs only under the flag so
    pairwise dumps stay byte-identical.
  STATUS: implemented (flag-scoped to --consolidation runnerup)

RU-FILL-2 refit pooled predictive for the prequential three-way
(AUTHOR-FLAGGED -- RU-VAR-1 corrective route (ii), the R12 named next
probe; LEAN closeout round, 2026-08-05; flag-scoped to --consolidation
runnerup, default pairwise build unreachable)
  MOTIVATION: R11/R12 measured the prequential verdict's pool
    hypothesis structurally sep-biased -- the forward-log-loss proxies
    compare the stream owner's SELF-FIT (own predictive conditioning
    on own past) against the counterpart's cross-fit (conditioning
    only on its own stream), a per-event asymmetry of 10-50x the
    ~0.2-0.7 nat pooling price that no retention schedule can close
    (route (i) decay measured INSUFFICIENT, registry R12). The tex
    (sec:matching) rules the scoring/argmax/founding forms and the
    build conforms; nothing in it licenses an asymmetric pooled
    hypothesis.
  WHY IT SHOULD WORK: the certified path's pooled hypothesis is a
    refit over the union of both concepts' records (AMD 2.2/2.3
    conjugate marginals, merge.ml_record_channel) and carries no
    self-fit asymmetry: every hypothesis leg conditions on its own
    past by the chain rule (exact conjugate marginal = the model's
    own prequential forward score over the same outcomes). Feeding
    the SAME three-way comparison those marginals removes the bias
    while keeping the runner-up species' nomination/gating/refutation
    and the verdict cadence.
  HOW IT WORKS: learner._ru_pair_verdict now builds its channel
    marginals by refit over recorded outcomes: recs_a/recs_b =
    subtree_records of the resolved pair; roster = record_channels
    (DECISION-17 sibling override basis unchanged); per channel
    ml_pool = ml_record_channel(recs_a + recs_b) (the certified
    path's pooled hypothesis EXACTLY), ml_sep = ml_record_channel(
    recs_a) + ml_record_channel(recs_b). merge.three_way_prequential
    is otherwise untouched (same price, placement marginal, etas,
    DECISION-11 tie-break; separate eta registry per RU-FILL-1(f) --
    its increments are now record-route scale, consistently).
    SURFACED READING (author-flagged): the order names only the POOL
    leg ("replacing the sum-of-self-fits"), but a marginal-vs-
    forward-ll comparison would be unit-incoherent (different event
    sets, different counts), so SEP is refit on the same recorded
    outcomes -- the runnerup-monitor-report route (ii) text
    ("recovers the certified path's pooled hypothesis exactly")
    already implies a common basis. The monitors' decayed prequential
    perf records are KEPT as the ripeness gate (contributing
    directions spanning >= 2 FILL-1 encounters) and the refutation
    basis (RU-FILL-1(d)-(e) unchanged); pairs with an empty record
    set on either side defer. No new statistics, no new constants.
  STATUS: implemented; self-tests all pass (shadow_monitors 32/32,
    merge 0, kpi 17/17, hierarchy 0, edges 29/29, matching PASS,
    acquisition PASS). CONFIRMATION RUNS (LEAN closeout bars):
    runs/rurefit-supplyproven-t2000-s{1,2} -- 2/2 full merges BOTH
    seeds, DIRECT pool verdicts at t3 (no hoist detour, zero starved,
    zero cross-kind, K15-clean; the certificate comparator's 2/2
    record matched for the first time on this path);
    runs/rurefit-mule-t4000-s1 -- cw/ccw guard bar;
    runs/rurefit-threetier-t8000-s1 -- waltzer-parent bar; censuses
    recomputed with tmp/judge-ru-census.py.
  AMENDED (R14 judge, 2026-08-05; results in registry.md R14 and
    runnerup-monitor-report.md Section 7): supplyproven bar CONFIRMED
    as claimed (2/2 both seeds, t3 direct, same concept pairs as the
    certificate comparator; the R11/R12 gate condition on the
    prequential verdict is MET). Mule guard bar MET on the covered
    span -- the run was INTERRUPTED by signal 15 at t3669/4000 (clean
    dump); zero cw/ccw merges; cost: 110 challenge deaths (comparator
    3) and one standing cross-kind absorber parent (38 children, 3
    kinds; record-route present-class). Threetier waltzer-parent bar
    MISSED AS WRITTEN (0 final parents at 8k) AND RULED ORACLE-
    INVALID: the R10 "waltzer kind parent" pair (concepts 2+13) is
    the SAME-OBJECT pair (waltzer#0, waltzer#2 = scheduled
    re-encounter, lineage_root waltzer#0); the refit full-merges it
    directly at t1500 (oracle-correct) -- 8/8 sanctioned merges, 0
    false, 0 starved vs comparator 58/58 starved. The species'
    "formation" evidence is withdrawn; genuine kind-parent formation
    remains commit-routing-owned (author queue 1/9).

TRK2-LOG-1 incumbent fields on the context-birth event (pure logging;
LEAN closeout round Track 2, 2026-08-05; the W2R-7 probe surface)
  MOTIVATION: final-report 3.2 / W2R-7 prescribe "score the incumbent
    at each birth tick"; the wave-2 artifacts journal no scores on
    context_acquired, so the probe's score half was unmeasurable from
    artifacts alone.
  HOW IT WORKS: contexts.argmax_context additionally returns the
    PREVIOUS context's full score and its EVIDENCE-ONLY sum (member +
    relation + scene terms; prior and transition excluded -- the
    same-evidence comparison whose flat-reference expectation is
    FILL-24's zero-delta reading); ContextAcquired gains additive
    fields score_novelty / incumbent_id / incumbent_score /
    incumbent_evidence / best_existing_id / best_existing_score
    (defaults None preserve old readers; the NoveltyWon convention one
    tier up). The argmax change is arithmetic-order-identical (the
    same additions in the same sequence, captured mid-sum); no
    decision surface reads the new outputs outside TRK2-FILL-1.
  EVIDENCE: default-build twin proof in the R-2 devolve-twin pattern:
    runs/track2-twin-sp2000-s1-default vs the pre-change artifact
    runs/w3fix-supplyproven-t2000-s1-roff -- 34114 event lines, 2000
    differing, ALL context_acquired additive-only; ontology.json and
    truth.jsonl byte-identical (runs/track2-twin-compare.py, output
    runs/track2-twin-compare-out.txt).
  STATUS: implemented (pure logging)

TRK2-FILL-1 context-tier incumbent evidence floor at the acquisition
boundary (AUTHOR-FLAGGED; LEAN closeout round Track 2, 2026-08-05;
flag-scoped to --context-floor, default off = the R8/R9 build,
twin-proven byte-identical modulo TRK2-LOG-1 fields)
  MOTIVATION: final-report 3.2 / registry Q-3: context births run
    ~12x the world's situation-instance rate, 80-92 pct mid-spell,
    non-decaying; the W2R-7 probe attributes the flood to the trigger
    (a cold fresh context repeatedly outbids the incumbent inside an
    unchanged situation). Track-2 part-A probe on the wave-2
    artifacts (runs/track2-incumbent-probe-artifact.py + -out.txt)
    confirms the COLD-START CHAIN: 83.8/86.3 pct of births (gc-s1/
    s2) displace an incumbent ITSELF born on the previous tick;
    median incumbent tenure at mid-spell births = 1 tick. The
    acquisition comparison at the context tier has no incumbent
    protection: nothing requires real evidence AGAINST the incumbent
    before nu_K's prior-mass win displaces it.
  WHY IT SHOULD WORK: the theory already owns both devices (the
    W2R-7 reading): INT-FILL-1 is the build's existing evidence-floor
    discipline (AMD 3.1 familiarity applied at the pair grain --
    unmet comparisons DEFER, log, leave no state, re-test when the
    floor is met), and FILL-24's flat reserved rung is the build's
    existing novelty reference (the zero-delta reading: the flat
    hypothesis expects background rates, so its evidence terms sum to
    ~0 on any snapshot). Read together at the context-acquisition
    boundary: nu_K's win is displacement-adjudicable only on REAL
    EVIDENCE against the incumbent -- if the active context's
    evidence-only terms cover the snapshot at least as well as the
    flat background hypothesis (>= 0 nats), a cold fresh hypothesis
    (whose win rests on prior mass: log p_new + valence + escape,
    inflated by the flood's own birth rate) may not displace it; the
    birth defers and the incumbent is re-elected for the snapshot.
    Genuine situation changes charge the incumbent negative evidence
    (absence terms, unexpected members/relations), so the floor opens
    exactly where world-driven acquisition should fire; K2(i)/K9 are
    the declared over-suppression detectors.
  HOW IT WORKS: learner._context_step, immediately after the spec 4.1
    argmax: if nu_K won AND --context-floor AND an active context
    exists AND its evidence-only terms (TRK2-LOG-1 outputs) >= 0.0,
    emit ContextBirthDeferred {incumbent_id, incumbent_score,
    incumbent_evidence, score_novelty} and re-elect the incumbent
    (ctx_id = resolved incumbent; the normal ContextMatched path).
    No state is left; the comparison re-runs on the next snapshot
    (INT-FILL-1 discipline verbatim). No new constants: the floor
    value 0 IS the flat reference (FILL-24), not a tuned threshold.
    Monitor-route births (spec 4.2 / SM-15) are untouched; b-flat
    unchanged (flag default off there too).
  AUTHOR SURFACE (why FLAGGED): the tex (sec:matching, authoritative)
    rules "a new Concept is acquired exactly when nu outscores every
    existing candidate" for the CONCEPT argmax; whether the context
    tier's acquisition comparison admits an incumbent-protection
    floor (or instead the flood is the ruled behavior and
    consolidation must be fast -- final-report 3.2 NEXT STEPS --
    THEORY names both readings) is an author decision. This entry
    implements the smallest floor reading, flag-scoped, for the
    author to adopt or reject.
  STATUS: implemented (flag-scoped); self-tests all pass (edges
    29/29, background 21/21, hierarchy 0, prediction PASS,
    shadow_monitors 32/32, merge 0, matching PASS, acquisition PASS,
    kpi 17/17). CONFIRMATION RUNS (Track-2 bars):
    runs/track2-gc-t6000-s1-nofloor vs runs/track2-gc-t6000-s1-floor
    (before/after: births per 2k window, mid-spell residue, K2(i) +
    K9 positive controls); probe outputs
    runs/track2-incumbent-probe-*-out.txt.
  AMENDED (R14 judge, 2026-08-05; results in registry.md R14): BOTH
    confirmation runs were truncated by signal 15 (nofloor t1802,
    floor t2024 of 6000; clean dumps); judged at the common horizon
    t<=1802. Births 1232 -> 540 (-56 pct); 479 deferrals, all at
    incumbent evidence >= 0 (births displacing an evidence-covered
    incumbent 43.9 -> 0.0 pct -- the floor binds exactly at the
    FILL-24 flat reference, no tuned threshold); K2(iii) birth-rate-
    falls FAIL -> PASS (P=0.0085); mid-spell SHARE unchanged (~90
    pct). POSITIVE-CONTROL BREACH: K9(i) own-context recall PASS
    (0.046, perm p=0.028) -> FAIL (0.016, p=0.858; between-arm
    Fisher p~0.017); K2(i) underpowered in both arms at this
    horizon. STATUS: GATED default-off; author queue item 12 (adopt
    a recall-sparing floor form / rule the flood lawful + fast
    consolidation / order the full-6k pair first).

TRK3-FIX-1 member_dead closures journaled at the literal tick 0 --
defect fix, event content only (track-3 closeout)
  MOTIVATION: track-3(a) forensics on the wave-2 artifacts: 100 pct
    of member_dead pair-monitor closures on every scored run carry
    tick==0 (gc-s1 2387/2387, mule-s1 404/404) -- the SM-14
    on_structure_moved path never received the boundary tick and
    passed a literal 0 into every closure event, destroying the
    K17/W2R-6 attrition timeline for the whole closure class.
  WHY IT SHOULD WORK: the caller (learner._pool_boundary) has the
    boundary tick in hand at the only call site; threading it through
    changes journaled event content only -- no decision surface reads
    a closure event's tick.
  HOW IT WORKS: PairMonitorPool.on_structure_moved(tier, old_id,
    new_id, tick=0); the four member_dead emission sites use the
    passed tick; learner passes t at the pool boundary.
  STATUS: implemented; twin-proven (runs/trk3-twin-gc-t4000-s1-rabcde
    vs runs/w3fix-gridcreatures-t4000-s1-rabcde: closure lines differ
    only by the real tick and the TRK3-LOG-1 additive fields).

TRK3-LOG-1 retirement-forensics fields on the pair-monitor closure
event (pure logging; additive)
  MOTIVATION: the wave-2 K17 modal closure is decay retirement, and
    the artifacts cannot distinguish lapsed-traffic retirement (the
    SM-13 designed bound: "a pair whose traffic lapses") from
    active-traffic retirement (decay outpacing live accrual, which
    would contradict the SMD reading) -- no closure records when the
    monitor last scored evidence or how much decayed evidence
    remained.
  WHY IT SHOULD WORK: additive fields on an existing event, stamped
    from state the monitor already holds; the REM8-FILL-1/TRK2-LOG-1
    additive-fields precedent. No decision surface reads them.
  HOW IT WORKS: PairMonitor.last_event_tick stamped in
    PairMonitorPool.score_event on every scored (non-deduped) event;
    PairMonitorClosed carries last_event_tick and n_eff (decayed
    effective evidence at closure) from every closure site.
  AMENDED (same round): PairMonitorClosed additionally carries the
    closure-time channel-ledger state histogram (n_open / n_shared /
    n_divergent / n_dead) -- the closed_ledgers content the journaled
    artifacts previously discarded; needed to attribute WHY a retired
    monitor never reached a verdict (open remainder vs certified
    dead-end vs crossings shortfall). Same additive discipline.
  STATUS: implemented; self-tests pass; twin-proven additive (see
    TRK3-FIX-1 twin).

TRK3-FILL-1 channel-grain challenge-death quorum completing FILL-21's
no-SHARED guard -- route "f" (AUTHOR-FLAGGED; --routes f, default off,
default build byte-identical modulo TRK3-FIX-1/TRK3-LOG-1 event
content)
  MOTIVATION: track-3(a) forensics (final-report 3.3 / registry Q-4):
    the wave-2 modal monitor closure is attrition for EVERY
    ground-truth class. Decomposition on gc-s1 concept tier (18414
    retired of 22380 closures): 54.8 pct one-sided (SM-22
    commit-routing starvation -- the known mechanism surface, author
    queue 1/9); of the two-sided remainder, 5301 monitors retired
    holding ONLY certified-DIVERGENT channels vs 46 challenge deaths
    all run.  The pair-level challenge-death quorum (stream-pooled
    D_plus AND D_minus crossings, FILL-20) is structurally
    uncrossable on a multi-channel partially-divergent pair: the
    pooled payoff sums divergent-channel terms against
    agreeing/dead-channel terms (negative in expectation), so the
    pooled wealth is a supermartingale exactly where the world puts
    most true SAME-KIND-DISTINCT pairs.  FILL-21's guard sends the
    fully-certified no-SHARED ledger to "defer to decay retirement"
    on the stated assumption the challenge-death route may still
    cross -- an assumption the pooling breaks; the earned
    distinctness is then discarded as attrition and no
    DistinctnessCertificate (FILL-5 gate) is ever stored.
    Lifecycle-events-not-feeding-the-pool is EXONERATED by the same
    forensics: zero base-route merge/context_merge events exist on
    any wave-2 run, so every id-killing edit went through the
    notifying executor path. [CORRECTED, R14 judge: the universal
    claim is false -- wave2-objectworld-t10000-s1 carries 16
    base-route matching-face merges (theta_m events). The
    exoneration itself STANDS: zero base-route merges on the three
    forensics runs (gc/tt/mule), and on ow zero pair-monitor events
    reference an absorbed id after its merge tick.]
  WHY IT SHOULD WORK: SMD 2.4/SM-21 defines the distinctness
    instruments "per stream, and per channel (2.8)"; the both-home-
    crossings bound argument (false distinctness requires BOTH
    crossings, P(both) <= P(either) <= alpha) applies verbatim at the
    per-channel grain.  Scoping the new quorum to FULLY-certified
    ledgers with NO SHARED channel means no hoist or merge payload
    exists, so no reversible or destructive formation shape is
    preempted -- the route converts only the class the selector
    already consigned to decay retirement.  FILL-20's certificate
    content is preserved (the qualifying channel is certified
    DIVERGENT, floor-respecting under W3R-FILL-3).
  HOW IT WORKS: PairMonitorPool.channel_grain_challenge (route "f",
    learner-wired from --routes): in verdicts(), challenge death also
    fires when NO channel is certified SHARED and some certified-
    DIVERGENT channel's OWN stream-a D_plus AND stream-b D_minus have
    both crossed at alpha_e; closure via the unchanged
    _close_challenge_dead (distinctness certificate stored, FILL-5
    gate live).  Pooled quorum unchanged and checked first.
    Dissolution monitors untouched (FILL-17 single-stream basis).
  AMENDED (same round, before any treated evidence was scored): the
    first cut additionally required ledger TOTALITY (no OPEN
    channel).  The 2k anatomy probe (runs/trk3-probe-gc-t2000-s1-
    rabcdef, TRK3-LOG-1 state histograms) measured that scope EMPTY:
    1117 of 1118 concept-tier retirements die with OPEN remainder --
    decay never allows totality, so the guard-completion reading
    converts nothing.  The totality condition is a FILL-21 SHAPE
    concept (merge/hoist payload selection); SMD 2.4's challenge
    death -- including the implemented POOLED quorum -- has never
    waited for totality (FILL-20 certificate content is the stated
    requirement, and it is present).  The no-SHARED condition is
    kept (a SHARED certificate marks genuine shared payload; the
    consolidation shapes keep priority there), which makes route f
    strictly more conservative than the pooled route's own scope.
    Tight-variant run preserved: runs/trk3-confirm-gc-t6000-s1-
    rabcdef-ftight (zero route-f fires, confirming the empty scope).
  AUTHOR SURFACE (why FLAGGED): whether SM-21's challenge-death
    clause ("D_plus crosses on stream_A AND D_minus crosses on
    stream_B") reads at the pooled pair grain, the per-channel grain,
    or their union is a theory reading; the SMD text carries both
    grains ("per stream, and per channel (2.8)").  This entry
    implements the smallest union reading, flag-scoped, for the
    author to adopt or reject.
  STATUS: implemented, GATED default-off; self-tests 36/36 (four 5f
    checks: pooled build leaves the dead-end unclosed; route f
    closes it with the certificate; a starved b-stream never
    challenge-dies; an OPEN remainder does not block the verdict).
    CONFIRMATION (runs/trk3-confirm-gc-t6000-s1-rabcde vs -rabcdef;
    -rabcdef-ftight = totality-scoped variant, byte-identical to
    control): SPLIT -- verdict-to-attrition 0.0663 -> 0.0948 (+43
    pct; challenge deaths 19 -> 297; structure byte-equal; K18(i)
    unchanged) so the ratio bar is MET, but K17(iii) destructive
    off-diagonal 43 vs 11.93 (SAME-OBJECT distinctness closures)
    and K18(iv) 1 -> 16 BREACH the no-new-false-verdicts guard --
    the per-channel home crossings fire above alpha on true
    same-law pairs (SM-2 band / W3R-FILL-3 floor under-protection
    at the channel grain). Route stays gated; author decision
    queued (registry author-queue item 10). Full numbers:
    track3-verdict-transfer-report.md Section 1.3.

SCR-MOD-1 pricing-consistent placement prior in the three-way
comparison (AUTHOR-FLAGGED -- amends the FILL-6 / AMD DECISION-2
uniform (1/2, 1/2) structural placement prior; SCREEN-1 PREP-1(a),
2026-08-07; landed BEFORE any SCREEN-1 arm/lever run as the ordered
safety prerequisite for the sufficiency levers)
  MOTIVATION: under the DECISION-2 uniform placement prior, H_part's
    per-channel contribution relative to H_sep is
    logsumexp(ml_pool - ml_sep, 0) - log 2: AGREEMENT is rewarded
    without bound (a truly shared channel's pooling gain grows ~
    (1/2) log n plus presence-pooling terms) while DISAGREEMENT is
    capped at a flat log 2 = 0.693 nats per channel however violent
    the divergence.  At maturity ONE genuinely shared channel
    therefore pays for arbitrarily many disagreeing channels and
    founds a parent over a mostly-disagreeing pair -- the
    final-report 3.5 fabrication engine's scoring face (cross-kind
    spurious parents 99 vs budget 38.4; depth 5-9 vs true 1+1).
    With the SCREEN-1 evidence levers about to multiply pair
    evidence (arm b runner-up feeds; lever "suff" ledger-grain
    fires), this asymmetry is the single cheapest fabrication
    route and had to be closed first.
  WHY IT SHOULD WORK: the correction is derived entirely from the
    comparison's own declared construction, no tuned constants.
    Choosing OVERRIDE for a channel is not a free coin flip: per
    AMD 2.4 the override placement RETAINS one child-unique law
    that the SHARED placement deduplicates (override channels keep
    both children's edges; shared channels live once at P).  One
    retained extra law is one unit of novel structure, and the
    theory's one structural currency already prices a unit of novel
    structure at exactly the node price this same comparison
    charges: price = log(1/p_new) - log(1 + |v|/v0).  So the
    placement prior odds become (override : shared) = e^-price : 1,
    normalized (w_shared = 1/(1 + e^-price), w_override =
    e^-price/(1 + e^-price)).  A disagreeing channel now costs
    ~price nats -- the price of the structural claim its escape
    makes -- and the cost SCALES with the number of disagreeing
    channels: founding over m divergent channels must fund ~(m+1)
    novelty purchases.  The form remains a proper Bayesian model
    average (FILL-6's stated virtue); DECISION 2's uniform prior is
    recovered EXACTLY at price = log 2.  S_sep and S_pool are
    untouched, so the true-duplicate merge corner and the
    divergence guard corner are unchanged by construction.
  HOW IT WORKS: merge._placement_log_weights(price) returns
    (log w_shared, log w_override); merge.three_way_comparison and
    merge.three_way_prequential (the RU-VAR-1 mirror, which declares
    the comparison verbatim) accumulate s_part_ml +=
    logsumexp(ml_pool + log w_shared, ml_sep + log w_override); the
    price/eta/DECISION-11 verdict block, the s_adopt = s_part_ml
    identity, and the AMD 2.4 partition read-off (SHARED iff
    ml_pool >= ml_sep) are unchanged.  The partition read-off is
    DELIBERATELY left evidence-only: prior-weighting it would push
    weakly-evidenced channels toward SHARED (the fabrication
    direction); flagged as part of the author surface.
    WORKED EXAMPLE (tmp/scr-mod1-worked-example.py + -out.txt; AMD
    2.3 worked constants, p_new = 0.05 so price = 2.996, neutral
    valence; pair sharing f:hue exactly (0.50 = 0.50) and
    disagreeing violently on f:size (1.0 vs 3.0, 20 sigma), f:hair
    (0.2 vs 0.8, 6 sigma), f:curl (0.1 vs 0.9, 14 sigma)):
      FOUNDING GRAIN (n = 1/side): BEFORE s_sep -17.28, s_pool
      -19.31, s_part -19.69 (verdict sep); AFTER s_part -23.26
      (verdict sep).  Neither form founds; pool/sep corners
      identical -- at founding grain the fix is inert.
      MATURITY (n = 100/side): shared-channel gain +9.74 nats and
      growing; BEFORE the three divergent channels cost a flat
      0.69 each, s_part 1137.23 vs s_sep 1133.26 -- H_part WINS
      (+3.97) and a parent is founded over a pair disagreeing on
      3 of 4 channels; AFTER each divergent escape costs ~3.04,
      s_part 1130.82 -- part - sep = -2.44, verdict sep, the
      fabrication refused.  Genuine-kind shapes keep founding: the
      merge self-test's SMD 3.2 guard case (2 shared channels, 1
      divergent behavior channel, n = 10/side) still returns part
      (s_part 49.9 > s_pool 47.3 > s_sep 44.4), and its per-shared-
      channel net gain rises from ~+1.8 (old log-2 tax) to ~+2.68
      (the ~0.05 priced-prior tax).
  AUTHOR SURFACE (why FLAGGED): DECISION 2 declared the uniform
    prior explicitly ("a constant DERIVED from the uniform
    structural prior, not tuned"); this entry replaces that uniform
    with the pricing-derived placement prior.  Whether the placement
    prior should read the live ledger price (implemented), stay
    uniform (DECISION 2 as written), or use a third derivation --
    and whether the partition read-off should also be prior-weighted
    -- are author decisions.
  STATUS: implemented (src/merge.py only); self-tests all pass
    (merge 0 failures incl. two new SCR-MOD-1 checks: the old prior
    provably founds the 1-shared/3-divergent n=100 parent, the
    priced prior refuses it; hierarchy 0; shadow_monitors 36/36;
    kpi 17/17; edges 29/29; matching/acquisition/prediction/
    background PASS).  Exercised by the self-tests and the worked-
    example probe; HONESTY NOTE: in the PREP-1 threetier 4k
    confirmation runs every record-route merge_test deferred at the
    pair-evidence floor (222/222 and 240/240), so the amended
    placement scoring was never reached live there -- a record-
    comparison-active world (GC/OW, where the 3.5 fabrication was
    measured) still owes the live before/after.

SCR-FILL-1 pair-monitor evidence admissibility matrix -- SCREEN-1 arms
(AUTHOR-FLAGGED -- final-report 3.1 NEXT STEPS item (b) made a ruled,
flag-scoped surface; PREP-1(b) 2026-08-07 confirms arm "b".  --arm
{a|b|c}; default "a" = the pairwise-commit build, byte-identical: with
mirror_mode "none" the added branch never executes and no state
changes)
  MOTIVATION: Q-2 commit-routing starvation (registry; final-report
    3.1): matching commits each token to the argmax winner, so a
    displaced or consistently-losing member of a nominated pair NEVER
    receives committed observations; its monitor stream stays empty
    since nomination and the SM-22 starved cap defers forever.  The
    theory computes BOTH scores on every co-activation (the
    cross-scoring feed exists); what was missing is a ruling that
    runner-up observation is admissible monitor evidence.  The SMD
    describes the pair monitor's streams by attribution, and the
    sources leave the admissibility of non-committed observations
    open -- a FILLING, flagged because it is exactly the reading
    final-report 3.1 queued for the author.
  WHY IT SHOULD WORK: the co-activation signal (winner and runner-up
    each outscoring the reserved novelty rung) is the theory's own
    definition of "this observation seriously implicates both
    structures"; on such an observation both members' likelihoods are
    already computed, so the runner-up's side of the pair ledger can
    be fed the SAME counterfactually-scored event with no new
    statistics and no new scans.  The starved direction then fills
    exactly when the world keeps presenting tokens both structures
    bid on -- which is the situation the pair monitor exists to
    adjudicate.
  HOW IT WORKS: three arms, pool-level switch (PairMonitorPool
    .mirror_mode), everything else untouched (per-channel
    certificates, guards, certified merge shapes, lifecycle, SM-7
    alpha accounting, FILL-1 dedup):
      arm a ("none", DEFAULT): committed-stream-only -- the R14
        build.
      arm b ("event", THIS CELL): learner tracks, per committing
        chain, the token's co-activation set (every scored candidate
        outscoring the reserved novelty rung -- MatchCommitted's
        n_above_novelty basis; cleared when the binding is not
        co-activated).  PairMonitorPool.score_event feeds the SAME
        deduplicated evidence event to the OTHER member's stream when
        that member is in the committing token's mirror set
        (learner._mirror_ids -> score_event(mirror_ids=...)); (d,
        m_a, m_b) are the canonical a-relative quantities -- only
        stream attribution changes.  Reading chosen (recorded): the
        mirror set is the full above-novelty co-activation set, not
        the top-two runner-up only; since SM-8 nomination stays
        top-two, this affects only already-open monitors.
      arm c ("state"): a pair that has co-activated on
        cold_start_len(alpha_e) DISTINCT FILL-1 encounters (the
        monitor's own first-bet clock; no new constant) holds a
        licensed evidence-sharing state; thereafter every event of
        either member feeds both streams.  Built, UNEXERCISED in
        PREP-1 (its confirmation belongs to its own cell).
        AMENDED (PREP-2, SCR2-FILL-1): the CLI value "c" is
        REASSIGNED to the PREP-2 runner-up-species arm; this
        sharing-state reading is preserved verbatim under
        --arm cstate (behavior-identity proven: pre-build --arm c
        vs post-build --arm cstate, threetier 400 s1, runs/prep2-armrename-
        {pre-armc,post-armcstate}-tt400 -- ontology
        byte-identical, all 10,862 event lines identical modulo the
        SCR2-LOG-1 additive instrumentation).  Completed screen1
        runs whose config records arm "c" mean THIS reading and
        replay only under --arm cstate on the PREP-2 build.
    Related SCREEN-1 entries: SCR-LOG-1 (the pure-logging
    co-activation-set fields), SCR-FILL-2 (lever "basis": N-ary
    nomination), SCR-FILL-3 (lever "suff": ledger-grain fire
    sufficiency).
  CONFIRMATION (ordered by the PREP-1 brief; runs/prep1-threetier-
    t4000-s1-rabcde-arm{a,b}, threetier 4k seed 1, routes abcde, the
    SCR-MOD-1 build; census runs/prep1-armb-census.py +
    tmp/prep1-census-out.txt, oracle-checked against truth.jsonl +
    pair_oracle.json):
      ARM A (before): 20/20 consolidation fires STARVED, every one
      with the displaced member's stream at ZERO events since
      nomination (SM-22's exact condition; fires log wA=0.00).  The
      exhibit pair that stalled at zero: (6,18) -- waltzer#1's
      displaced concept 6 vs its successor -- nominated t1376
      (near_spawn), starved fire t1386 (wA=0.00, wB=7.28), ZERO
      certificates, deferred to end of run.  Same shape on (2,13)
      (waltzer#0 lineage): nom t626, starved fire t633, wA=0.00, 0
      certificates.  0 merges, 0 hoists, 0 parents in 4000 ticks.
      ARM B (after): 0/45 fires starved.  The same-role exhibit pair
      (6,17) -- same nomination route and tick (near_spawn t1376) --
      fires NON-STARVED at t1386 (wA=7.45, wB=7.33) and certifies
      8/8 exercised channels SHARED with the previously-empty stream
      carrying nA=19..55 events per channel at certification, ALL of
      them runner-up (bid) events: concept 6 wins ZERO commits at
      t >= 1386.  Every SAME-KIND-DIFF-INDIVIDUAL pair now carries
      two-sided evidence (e.g. the waltzer pair (2,6): certificates
      6 SHARED / 1 DIVERGENT / 1 DEAD, per-channel stream counts up
      to a=132/b=126) -- the primary-bar precondition the starved
      build never reached.
      CONTAMINATION RISK (watched as ordered; REALIZED once at this
      grain): a lookalike bidding on the other member's tokens makes
      the two streams near-photocopies (pair (19,22): nA == nB on
      every certificate and at closure, 754/754 -- the pair ledger
      loses per-population information).  Measured cost: ONE
      cross-kind FULL MERGE at t2104 -- survivor 19 (a pre-existing
      mongrel: commits stump#1 1132, dome#1 893, dome#0 421,
      stump#0 792) absorbed 22 (dome#1, 102 commits).  stump/dome
      share the TRUE stander-family constants (shape, speed) and
      differ lawfully on hue (0.86 vs 0.96 = 5 sigma), but f:hue --
      the one discriminating channel -- certified DEAD (the
      absorber's smeared hue edge beats fallback for neither
      member), and DEAD is excluded from the all-SHARED merge
      condition in both directions, so the certified path merged a
      cross-kind pair.  The correct verdict (hoist with hue
      override) was available; DEAD-exclusion + stream photocopying
      + the pre-existing absorber composed into the false merge.
      Arm a control: 0 merges (and 0 of everything else).  The
      mule cw/ccw sub-kind guard is NOT exercised by this world;
      arm b must clear it in its own cell before any wave claim.
      Also formed (oracle-checked, reported without bar claims):
      two stander-family hoist parents survive to t4000 (parent 32
      over dome#1-concept 28 + parent 29 whose committed leaf is
      stump#0 concept 1) -- a superordinate-family shape over two
      kinds, but with f:hue wrongly hoisted as shared payload on
      parent 32, and NO genuine two-individual kind parent formed
      (the primary bar stays unmet at this grain).
  AUTHOR SURFACE (why FLAGGED): whether runner-up (bid) observation
    is admissible pair-monitor evidence is the single highest-
    leverage ruling of final-report 3.1; the mirror-set grain
    (above-novelty set vs top-two), the arm-c licensing clock, and
    the DEAD-exclusion interaction exhibited above are all parts of
    that surface.
  STATUS: implemented flag-scoped (src/learner.py, src/shadow_
    monitors.py, src/harness.py); default arm a byte-path-inert;
    self-tests all pass (shadow_monitors 36/36, merge 0, hierarchy 0,
    kpi 17/17, edges 29/29, matching/acquisition/prediction/
    background PASS); arm b CONFIRMED on the ordered exhibit;
    contamination cost recorded above for the arm's evaluator.

SCR-LOG-1 co-activation-set logging on MatchCommitted (pure logging)
  MOTIVATION: SCREEN-1 needs the co-activation participant basis
    visible in events for censusing and for the SCR-FILL-2 lever.
  WHY IT SHOULD WORK: reads quantities matching already computed
    (per-candidate weights vs the reserved novelty rung); no decision
    surface reads the new fields.
  HOW IT WORKS: MatchCommitted carries n_above_novelty (size of the
    above-novelty candidate set) alongside the existing coactivation
    flag; learner builds the set where the scores already exist.
  STATUS: implemented; exercised by the PREP-1 runs.

SCR-FILL-2 co-activation participant basis read N-ARY (lever "basis",
AUTHOR-FLAGGED; --levers basis, default off)
  MOTIVATION: SM-8's top-two nomination is the |set| == 2 special
    case of the co-activation event; the N-ary reading nominates
    every admissible pair inside the above-novelty set.
  WHY IT SHOULD WORK / HOW IT WORKS: same signal, wider pair basis;
    learner loops the co-activation set at the existing nomination
    call site.  UNEXERCISED in PREP-1; its cell owes the
    confirmation and the alpha-budget watch (SM-7 accounting scales
    with nominations).
  STATUS: implemented flag-scoped, default off (byte-path-inert).

SCR-FILL-3 consolidation-fire sufficiency at the per-channel ledger
grain (lever "suff", AUTHOR-FLAGGED; --levers suff, default off)
  MOTIVATION: the pooled SM-5 quorum sums heterogeneous channels, so
    a partially-divergent pair -- exactly the hoist's own signature
    -- can never cross it (the wave-2/R13 dead-end class).
  WHY IT SHOULD WORK / HOW IT WORKS: a non-starved monitor whose
    exercised ledger is FULLY certified (no OPEN channel) is ripe;
    FILL-21 (as amended) decides the shape from that ledger exactly
    as today; certification still requires both streams and starved
    pairs still defer, so no structure is bought from one-sided
    evidence.  SCR-MOD-1 was ordered landed first as this lever's
    safety prerequisite.  UNEXERCISED in PREP-1; its cell owes the
    confirmation.
  STATUS: implemented flag-scoped, default off (byte-path-inert).

SCR2-FILL-1 ARM C redefined: runner-up monitors as the single species,
per-channel expressive (AUTHOR-FLAGGED; --arm c; the SCREEN-1
sharing-state reading preserved as --arm cstate)
  MOTIVATION: PREP-2 order (final-report 3.1 lineage).  The R10-R14
    runner-up experiment split: the EVIDENCE species validated, the
    certificate path kept as merge decider, the prequential verdict
    gated until RU-FILL-2's refit passed the supplyproven 2/2 bar
    (R14: passed).  Separately, R13/TRK3-FILL-1 showed the monitor
    family's expressiveness problem at the PAIR grain: a fired
    monitor kills the whole pair even when only some channels are
    responsible.  Arm c composes the two closeout results: the
    runner-up species as the ONLY concept-peer monitor species, with
    refutation read at the per-channel grain.
  WHY IT SHOULD WORK: the runner-up species fills the missing
    evidence direction (bid-defined placement; R10/R11 validation);
    the RU-FILL-2 refit three-way is the same AMD 2.3 comparison the
    certificate path prices (sep-bias removed by construction; R14
    gate bar met); and the per-channel refutation keeps lawful
    within-pair divergence (an individual trait) from destroying the
    pair whose remaining channels may still certify a kind -- the
    exact expressiveness the TRK3-FILL-1 forensics showed the pooled
    grain lacks.  Nothing new is invented: species, verdict, and
    grain are each an already-built, separately-validated piece.
  HOW IT WORKS: --arm c sets PairMonitorPool.runnerup_mode (RU-VAR-1
    plumbing verbatim: concept-tier peer nominations open directional
    ruling-#13 monitors; dissolution route and context tier keep the
    pairwise species per RU-FILL-1) + ru_masses_fn +
    ru_channel_refutation.  On a monitor fire, _mark_runnerup_channels
    (instead of _refute_runnerup): responsible channels = those whose
    net prequential record favors the stream owner (p[2] > p[1] --
    the SAME attribution _refute_runnerup computes; chosen reading);
    they are added to the pair-grain ru_divergent ledger, dropped
    from BOTH directions' perf records, and stop feeding
    (score_event skip); the event is ChallengeDied with
    channel_mark=True (additive field) and ONLY the new marks as
    divergent_channels; the pair is NOT closed and ru_refuted is
    NOT written.  The FIRED direction's e-process is respent: a
    fresh IdentityMonitor at the same alpha and fresh frozen masses,
    monitors_opened += 1 (SM-7 linear accounting -- each opened bet
    is one budget draw).  The un-fired direction keeps its wealth (a
    valid e-process; chosen reading, AUTHOR SURFACE).  Verdicts stay
    RU-FILL-2: three_way_prequential over refit record marginals at
    encounter closes; marked channels are priced OUT of the pooled
    hypothesis (they stay with the children, the certified-DIVERGENT
    placement) and forbid the full-merge shape (FILL-21 mixed-ledger
    rule); certificate divergent list carries them.  ru_divergent
    follows aliases in on_structure_moved (SM-14 discipline; sets
    union on collision; dies when the pair collapses).
  CARRIED CAVEAT (ordered reported EVERY RUN): TRK3-FILL-1's
    per-channel grain BREACHED its K17(iii) distinctness budget (43
    SAME-OBJECT closures vs 11.93, R13 6k confirmation).  Under arm
    c every mark draws on the same budget: (i) dump_ontology
    publishes learner_state.pair_pool.ru_channel_refutation =
    {distinctness_budget = monitors_opened x alpha_e, channel_marks,
    pairs_marked, caveat text} (keys only under arm c); (ii) kpi K17
    appends a note counting channel_mark events against the (iii)
    budget (marks arrive as challenge_died events, so K17(iii)
    scores them without modification).
  AUTHOR SURFACE (why FLAGGED): (i) runner-up observation
    admissibility (the SCR-FILL-1 surface, unchanged); (ii) the
    per-channel refutation grain at the RU species (the SM-21 grain
    question of author queue 10, here on prequential records instead
    of D-wealth crossings -- the p[2] > p[1] net-record attribution
    is a chosen reading with NO alpha-controlled per-channel test
    behind it, exactly the under-protection the caveat records);
    (iii) the fired-direction-only reset and monitors_opened
    accounting.
  STATUS: implemented flag-scoped (src/shadow_monitors.py,
    src/learner.py, src/harness.py, src/kpi.py, src/interfaces.py);
    default byte-path-inert (twin proof under SCR2-LOG-1); self-tests
    pass (shadow_monitors 46/46 incl. five new arm-c checks: mark
    grain, pair survival, settlement + respend accounting, feed
    skip, budget report).  SMOKES (small runs first): supplyproven
    2k s1+s2 --arm c: 2/2 DIRECT full merges at t3 BOTH seeds, the
    same sanctioned duplicate pairs and tick as the R14 refit gate
    bar, 0 marks, budget block present in dump
    (tmp/prep2/smoke/smoke-armc-sp-s{1,2}).  mule 2k s1 --arm c
    (tmp/prep2/smoke/smoke-armc-mule-s1, judged by
    tmp/judge-ru-census.py): cw/ccw GLIDER guard holds (0
    glider-subkind merges; 5 same-individual merges) BUT one
    same-kind CROSS-INDIVIDUAL full merge (drifter#2 <- drifter#1,
    t752), 123 marks, 14 hoists incl. cross-kind, 88 dissolutions,
    one 20-child cross-kind absorber parent standing at 2k -- the
    R11-3.2 record-route/absorber class plus mark-volume churn,
    RECORDED FOR THE SCREEN'S EVALUATOR (guards K15/K16/K17 must
    judge the cell); threetier 500-tick smoke: 17 marks, no
    verdicts yet at that horizon (RU verdicts need encounter
    ripeness; the 8k grain belongs to the screen).

SCR2-FILL-2 concept-tier comparison basis widened to relational and
context participation (lever --lever-basis on|off, AUTHOR-FLAGGED,
default off; distinct from SCREEN-1's --levers basis = N-ary
nomination, which is preserved unchanged)
  MOTIVATION: PREP-2 order; FIDELITY REPAIR toward the tex ("the
    concept instances ... also contribute their known relationships
    and previous behaviors").  Concept-tier InstanceRecords carry
    only observed features and transform outcomes; relations are
    absent from the concept-tier comparison by a recorded choice
    (the campaign CLAUDE.md's known shortfall: lam_families
    ["relation"] == 0 by construction).  The context tier already
    compares relation presences/values and count rungs; this lever
    brings the concept tier to parity.
  WHY IT SHOULD WORK: same conjugate forms, wider channel roster --
    relational participation prices exactly as feature channels
    (presence beta-binomial + the exact prequential value chain at
    the relation type's declared scale, which Background already
    registers), context participation as a presence-only channel
    (the rung form).  Two same-kind individuals that share relational
    behavior and regime participation gain SHARED evidence the
    feature-only basis cannot see; distinct kinds gain divergent
    evidence.  No new statistics.
  HOW IT WORKS (readings chosen, all AUTHOR-FLAGGED):
    (i) CAPTURE at commit: under the lever, _sculpt_match stores on
    the new instance record the committed token's relation
    observations per type (dict type -> [values], this tick) and the
    RESOLVED active context id -- as capture-time ATTRIBUTES
    (_rel_values, _ctx_part), NOT dataclass fields, so ontology.json
    and every off-lever surface stay byte-identical (proven; the
    dump omits the capture -- recorded limitation).
    (ii) CHANNELS: record_channels enumerates "r:<type>" and
    "k:<ctxid>" from the attributes; ml_record_channel prices r: as
    presence + value chain (sigma_f/log_p0 of the relation type) and
    k: as presence beta-binomial; _background_ml_channel prices r:
    at the type's background rate and k: at the fam-None 0.5
    convention.  Records without the attributes (legacy,
    monitor-materialized, kind-store) count as ABSENT -- a
    conservative undercount, recorded.
    (iii) Context ids are capture-time resolved; later context
    merges can stale them (k: channels then under-pool) -- recorded
    limitation, smallest reading.
    (iv) EXECUTION: r:/k: are EVIDENCE-ONLY channels -- apply_hoist
    skips them in the shared-payload loop (no committed concept-tier
    structure exists to move; relation aggregation lives on the
    context tier); they participate in pricing, certificates, and
    override placement lists only.
    Scope: every concept-tier record comparison reads the widened
    basis (three_way_comparison via subtree_records, the RU-FILL-2
    refit verdict, near-spawn/confusion record routes); monitor
    STREAMS are untouched (the tex clause is about instances'
    contributions to the comparison, and the stream feed is
    SCR-FILL-1's separate surface).
  STATUS: implemented flag-scoped (src/learner.py, src/merge.py,
    src/interfaces.py doc, src/harness.py); default byte-path-inert
    (twin proof under SCR2-LOG-1; off-lever roster proven r:/k:-free
    in the merge self-test); self-tests pass (merge 0 failures incl.
    six new basis checks: roster off/on, r:/k: pricing forms,
    background law, hoist skip).  SMOKE: gridcreatures 300 s1
    --lever-basis on vs off control -- comparisons diverge (hoists
    48 -> 62; 49 hoist events carry r:/k: channels in their
    shared/override lists), no crashes
    (tmp/prep2/smoke/smoke-basis vs smoke-gc-default).

SCR2-FILL-3 consolidation shape decided on the certified subset when
the certified-shared channels pay the node price (lever --lever-suff
on|off, AUTHOR-FLAGGED, default off; distinct from SCREEN-1's
--levers suff = full-certification ledger-grain fire, preserved
unchanged)
  MOTIVATION: PREP-2 order.  REM-1's totality condition (any OPEN
    channel defers) plus SM-22 starvation is the formation deadlock's
    other half: on multi-channel pairs, decay retires monitors before
    every channel settles, so earned SHARED payload is discarded.
    SCREEN-1's suff reading still requires totality; this reading
    asks the theory's own pricing question instead: is the certified
    shared payload ALREADY worth a node?
  WHY IT SHOULD WORK: the price is the EXACT node price the
    three-way comparison charges (log(1/p_new) - log(1+|v|/v0), the
    tier ledger's own quantity; learner-wired node_price_fn, no new
    constant); the payment is the certified-SHARED channels' own
    certified evidence (sum over SHARED channels of the conservative
    min-stream min-of-four wealth -- each >= log(1/alpha_e) at
    certification; the instrument the pooled quorum already reads).
    Unsettled channels lose nothing: they stay with the children
    (the divergent placement) and the EXISTING AMD 7.1 re-hoisting
    path (apply_channel_hoist via the W_over placement machinery)
    moves them up if they later certify shared -- the K13 clause,
    finally reachable.  Starved monitors still defer (REM-2
    untouched) and certification still needs both streams, so no
    structure from one-sided evidence.
  HOW IT WORKS: PairMonitorPool.suff_fire + node_price_fn (wired
    only under the lever).  verdicts(): a non-starved, non-fired
    monitor with certified-SHARED channels fires when sum_{SHARED}
    min(stream_a.min_of_four, stream_b.min_of_four) >= node_price
    (suff_fires counted).  _consolidation_fire: OPEN remainder no
    longer defers when SHARED payload exists (suff builds only);
    shape = full_merge only if no DIVERGENT, no OPEN, and no residue
    (unchanged), else HOIST -- OPEN channels remain exercised
    support, land in the override set (exercised - shared), and stay
    with the children.  Applies pool-wide (both tiers' peer
    monitors); dissolution monitors keep their own verdict basis
    (FILL-17).
  AUTHOR SURFACE (why FLAGGED): (i) whether certified-wealth-sum vs
    node price is the intended sufficiency reading of SM-5/SM-11
    (the payment quantity is a chosen reading -- e-process wealth
    reused as evidence mass); (ii) partial-shape hoists create
    parents whose ledgers were never total -- the K18 oscillation
    and K16 budgets must watch the cells.
  STATUS: implemented flag-scoped (src/shadow_monitors.py,
    src/learner.py, src/harness.py, src/interfaces.py); default
    byte-path-inert (twin proof under SCR2-LOG-1); self-tests pass
    (shadow_monitors 46/46 incl. five new suff checks: off-defers,
    on-fires-and-decides-hoist, unsettled-as-override placement,
    price-unpaid defers, starved defers).  SMOKE: threetier 300 s1
    --lever-suff on: 23 non-starved hoist-shape fires vs control 0
    at the same horizon, no crashes (tmp/prep2/smoke/smoke-suff vs
    smoke-default).

SCR2-LOG-1 co-activation-set events + adoption third-member fields
(pure logging, every cell; author's instrumentation note -- record,
do not test)
  MOTIVATION: PREP-2 order: log co-activation SETS of size >= 3 (how
    often three or more concepts contend on one token) and whether
    any parent gains a third member by adoption.
  WHY IT SHOULD WORK: reads quantities already computed (the
    SCR-LOG-1 above-novelty set; the adoption executor's live-child
    list); no decision surface reads any of it.
  HOW IT WORKS: (i) new event CoactSetLogged (ev "coact_set":
    token_idx, committed_id, member_ids) emitted whenever the
    above-novelty co-activation set reaches size >= 3, every cell;
    (ii) AdoptionEvent gains additive fields parent_children_after
    (live-child count after the adoption; child_ids contract) and
    gained_third_member (count == 3); (iii) ChallengeDied gains the
    additive channel_mark field (SCR2-FILL-1's instrument
    discriminator, None on every pair-closing death).
  TWIN-PROVEN pure logging (runs/prep2-twin-{pre,post}-gc-t1000-s1
    + runs/prep2-twin-compare.py; gridcreatures 1000 s1
    routes abcde, default arms/levers, pre-change build vs PREP-2
    build; 0 failures): ontology.json and all five
    sidecars BYTE-IDENTICAL; all 29,304 pre event lines matched --
    the only differences are 4,730 new coact_set lines (sizes 3-25)
    and 42 lines with additive-default fields (21 challenge_died
    channel_mark=None; 21 adoption lines carrying the new counts,
    12 of them third-member adoptions); config.json adds only the
    default-off lever keys.
  STATUS: implemented; twin-proven; exercised on every PREP-2 smoke.

SCR2-CENSUS-1 SCREEN-2 attribution-matrix screening round: run
disposition, the arm-"c" naming-collision reading, and the
oracle-checked genuine-kind-parent census definition (analysis only --
NO src change; AUTHOR-FLAGGED where a reading is chosen)
  MOTIVATION: the ordered screening runner had to execute the
    attribution matrix (arms {b, c} x levers {none, basis, suff,
    basis+suff}, plus the current-default-build control) on the
    three-level world at seed 1 / 8000 ticks and census every cell
    against the PRIMARY BAR (a surviving parent over TWO DIFFERENT
    ground-truth INDIVIDUALS of the SAME ground-truth kind, kind
    constants hoisted and the individual size offset left as a child
    override) and the SECONDARY BAR (a superordinate parent over two
    kinds sharing exact constants).  Two things had to be settled
    before any number could be reported: (i) the CLI token "c" names
    two different readings across builds (SCR-FILL-1's sustained-
    co-activation sharing state, renamed to "cstate" by SCR2-FILL-1,
    vs SCR2-FILL-1's runner-up-species arm), and the retained
    runs/screen1-tt-* cells were produced on the PRE-PREP-1/PREP-2
    build (their config.json files predate the SCR-MOD-1 / SCR2-*
    edits to src/, so they are not comparable to a current-build
    control); (ii) "genuine kind parent" had to be given an
    artifact-computable definition that cannot be satisfied by a
    same-object re-encounter/molt lineage pair -- the exact error the
    R14 retraction convicted.
  WHY IT SHOULD WORK: (i) running BOTH readings of arm "c" on the
    current build removes the naming collision from the evidence
    rather than resolving it by fiat -- the matrix is reported with
    "c" (PREP-2 runner-up species) and "cstate" (the SCREEN-1
    sharing-state reading) as separate rows, so whichever reading the
    author intended is present and neither is asserted to be the
    other; (ii) the census reads ONLY artifacts (events.jsonl,
    truth.jsonl, ontology.json, pair_oracle.json,
    hierarchy_truth.json) per charter 2.4, and the lineage_root field
    of pair_oracle is exactly the discriminator the R14 retraction
    turned on.
  HOW IT WORKS:
    (a) RUN DISPOSITION.  13 detached cells, all on the current
      PREP-2 build, threetier / seed 1 / 8000 ticks,
      --max-wall-seconds 10800, routes and consolidation left at
      their build defaults (routes "", consolidation pairwise) and
      the PREP-2 levers --lever-basis/--lever-suff left OFF -- so the
      only things varying across the matrix are --arm and --levers:
        control  arm a  levers ""            (current default build)
        arm b    levers "", basis, suff, basis+suff
        arm c    levers "", basis, suff, basis+suff  (SCR2-FILL-1)
        arm cstate levers "", basis, suff, basis+suff (SCR-FILL-1)
      Run ids runs/scr2-tt-<arm>-<lever>-t8000-s1; launcher
      tmp/scr2/launch.sh; PYTHONHASHSEED=0.  The retained
      runs/screen1-tt-* cells are PRESERVED untouched as the
      pre-PREP-2-build generation and are NOT mixed into this matrix.
    (b) CENSUS DEFINITIONS (runs/scr2-attribution-census.py).
      Concept -> ground-truth attribution is the modal object over
      the (match_committed x truth.jsonl) join on (tick, token_idx),
      accumulated on ALIAS-RESOLVED concept ids so a merge survivor
      carries the absorbed side's commits.  A parent's MEMBERS are
      the live leaf descendants of its final child_ids closure.  With
      S = the set of distinct modal objects over the members:
        GENUINE-KIND         |S| >= 2, all one kind, >= 2 distinct
                             lineage_root values;
        DUPLICATE-LINEAGE    |S| >= 2 but a single lineage_root
                             (molt / scheduled re-encounter) -- dedup,
                             counted separately, NEVER a kind parent;
        SUPERORDINATE        kinds differ but share a group_chain
                             super-kind (orbiter / walker / stander);
        CROSS-KIND-SPURIOUS  kinds differ with no shared super-kind;
        SINGLE-INDIVIDUAL / UNATTRIBUTED otherwise.
      GKPAIR additionally counts surviving parents containing AT
      LEAST ONE genuine kind member pair, so a mixed parent that also
      spans kinds cannot hide a real pair inside a spurious
      classification.  The payload check compares the parent's hoist
      event shared_channels/override_channels against
      hierarchy_truth's shared/divergent channels for that level and
      reports CONSTANTS-MISSING, DIVERGENT-WRONGLY-HOISTED,
      DIVERGENT-AS-OVERRIDE, DIVERGENT-NEITHER.  Parents FORMED then
      LOST are hoist events whose parent_id is absent or childless in
      the final ontology, reported with the dissolution/eviction
      tick.  Depth is the maximum number of parent edges on any
      root-to-leaf chain of the final ontology (true depth on this
      world = 2).  A MERGE is sanctioned only over one individual's
      lineage; every other oracle class is counted as a FALSE MERGE.
      The co-activation histogram is the full distribution of
      match_committed.n_above_novelty (SCR-LOG-1), which supersets
      the SCR2-LOG-1 coact_set log (that log fires only at size >= 3).
  AUTHOR SURFACE (why FLAGGED): (i) the arm-"c" naming collision is
    reported, not resolved -- the author decides which reading the
    screening order meant; (ii) MEMBERS-as-leaf-descendants means a
    two-level parent is classified by the individuals at its leaves,
    not by its direct children, which is the reading that makes the
    primary and secondary bars distinguishable on a 3-level world;
    (iii) modal attribution gives every member exactly one
    ground-truth vote regardless of purity, so a mongrel concept can
    carry a parent into a class its minority commits contradict --
    purity and the top-3 attribution distribution are printed beside
    every member so the reader can see it.
  STATUS: implemented (runs/scr2-attribution-census.py,
    tmp/scr2/launch.sh); NO src/ file changed by this round --
    self-tests re-run on the unchanged build before launch and all
    pass (shadow_monitors 46/46, merge 0 failures, hierarchy 0
    failures, kpi 17/17, edges 29/29, matching/acquisition/
    prediction/background PASS).  Screening result reported to the
    ordering agent; no verdict rendered here (the round's charge was
    census, not judgment).
  SCREENING RESULT NOTE (facts only, recorded against the fillings
  this round exercised; no verdict rendered):
    - SCR-FILL-3 (lever "suff") is BYTE-INERT UNDER ARM c:
      runs/scr2-tt-c-none-t8000-s1/events.jsonl and
      runs/scr2-tt-c-suff-t8000-s1/events.jsonl are byte-identical, as
      are the c-basis / c-basis+suff pair (verified with cmp).  Arm c
      (SCR2-FILL-1) replaces the pooled SM-5 quorum verdict with the
      RU-FILL-2 refit three-way, so SCR-FILL-3's sufficiency surface
      is unreachable there.  Under arms b and cstate the lever is live
      (both pairs differ).  Arm c's matrix therefore has 2 distinct
      cells, not 4.
    - SCR-FILL-1 arm a (control, current default build) reproduces
      final-report 3.1 exactly at this grain: 58/58 consolidation
      fires STARVED, 0 hoists, 0 parents, depth 0.
    - SCR-FILL-1 arm b removes starvation entirely (0 starved fires in
      all four lever cells, 102-193 fed fires); arm cstate only
      partially (52-109 starved fires remain per cell).

CONF-CENSUS-1 CONFIRMATION round for the three SCREEN-2 cells that met
the PRIMARY BAR: run disposition, the guard-census definitions, and the
attribution/classification readings chosen (analysis only -- NO src
change; AUTHOR-FLAGGED where a reading is chosen)
  MOTIVATION: the ordering agent's confirmation charge.  The SCREEN-2
    matrix (SCR2-CENSUS-1) put PBAR > 0 in exactly three cells -- arm
    cstate x levers {none (PBAR 3), suff (PBAR 2), basis (PBAR 1)} --
    and each had to be re-run against four guards: seed robustness
    (three-level world, seed 2, 8000 ticks), the SUB-KIND guard (mule
    4000, seed 1; zero false clockwise/counter-clockwise merges), the
    PREDICTION guard (a flat-ontology B-FLAT twin of the best cell),
    and true-duplicate merge completion (supplyproven 2000).  Two
    measurement questions had to be settled before any guard number
    could be reported: (i) how a merge's two sides are attributed to
    ground truth (the whole-run modal used by SCR2-CENSUS-1 mixes in
    commits made AFTER the merge, when the absorbed side's tokens land
    on the survivor); (ii) what "prediction at or above the flat twin"
    is measured on.
  WHY IT SHOULD WORK: (i) attributing each merge side from the commits
    made strictly BEFORE the merge tick is the only reading under which
    the two sides are still separate objects of measurement -- it is
    what the merge decision actually saw; the whole-run modal is
    printed beside it on every merge line so the two readings can be
    compared and neither is hidden; (ii) the prediction guard reuses
    the campaign's own instrument -- kpi.py's bflat_pair /
    _paired_sign channel-matched pairing over resolved (tick, object,
    channel) keys -- rather than a new statistic, and reports BOTH
    directions of the sign test plus the continuous
    llr_vs_background comparison, so a loss cannot be reported as a
    tie; (iii) every classification reuses the frozen sidecar oracle
    (sidecars.oracle_pair_class with the run's own band_noise_units
    and sigma_f), so the sub-kind and cross-kind judgments are the
    W8 oracle's, not the censor's.
  HOW IT WORKS:
    (a) RUN DISPOSITION.  14 detached cells on the unchanged PREP-2
      build, --max-wall-seconds 10800, PYTHONHASHSEED=0, routes ""
      / consolidation pairwise / --lever-basis / --lever-suff at build
      defaults, only --arm and --levers varying (--config b-flat on
      the two twins, where the arms/levers block is unreachable):
        conf-tt-cstate-{none,basis,suff}-t8000-s2   (seed robustness)
        conf-mule-cstate-{none,basis,suff}-t4000-s1 (sub-kind guard)
        conf-sp-cstate-{none,basis,suff}-t2000-s{1,2} (merge
          completion)
        conf-bflat-tt-t8000-s{1,2}                  (prediction twin)
      Launcher tmp/conf/launch.sh; all 14 reached their full horizons
      (no wall-cap truncation, clean ontology dumps).  The three
      seed-1 cells themselves (runs/scr2-tt-cstate-*-t8000-s1) are
      re-censused unchanged under the same guards.
    (b) CENSUS (runs/conf-guard-census.py, importing the frozen
      runs/scr2-attribution-census.py for the parent classification so
      the formation numbers are comparable to SCREEN-2 line for line).
      Guards: G0 formation (GENUINE-KIND / SUPERORDINATE /
      DUPLICATE-LINEAGE / CROSS-KIND-SPURIOUS parents with the payload
      check); G1 merges classed at two grains -- the K15 sub-kind
      grain (group_chain[0], the cw/ccw discriminator) and the strict
      W8 oracle pair class -- plus certified full_merge fires,
      within-kind object pairs covered, and sub-kind-SPANNING
      surviving parents (one kind, >= 2 sub-kinds) with their hoisted
      / override channel split; G2 fabrication (cross-kind-spurious
      hoist formations vs the K10 budget n_pair_nominated * alpha_e =
      1e-3, surviving spurious parents, max depth vs the world's true
      depth: threetier 2, mule 1, supplyproven 0); G3 prediction
      (channel-matched paired sign test vs the B-FLAT twin, both
      directions, plus paired and mean llr_vs_background); G4 purity
      (lineage-collapsed INDIVIDUAL purity and KIND purity of the same
      committed leaves); G5 churn (structural events per window +
      Theil-Sen slope); G6 cost (wall, first/last window throughput).
  AUTHOR SURFACE (why FLAGGED): (i) PRE-MERGE attribution is a chosen
    reading -- it changes which merges are called what (on
    scr2-tt-cstate-none-t8000-s1 the t63 merge reads (dome#0, stump#0)
    pre-merge and (stump#1, stump#0) whole-run); both are printed;
    (ii) the payload check is UNAVAILABLE wherever hierarchy_truth
    carries no level for the kind (supplyproven has no levels at all;
    mule has only kind:glider), so a mule pulser kind parent cannot
    score PBAR by construction -- PBAR 0 there means "not checkable",
    not "checked and failed"; (iii) mule's kind:glider truth level
    marks curl DIVERGENT across the cw/ccw split, so a parent over two
    SAME-sub-kind gliders is scored DIVERGENT-WRONGLY-HOISTED for
    hoisting curl even though curl is genuinely shared by its two
    members -- the level-grain mismatch is reported, not resolved;
    (iv) "one generative law" for a merge is read as the oracle's
    SAME-OBJECT or SAME-KIND-DISTINCT-sub-band; on supplyproven the
    oracle puts four of the six within-kind pairs AT or ABOVE the
    1.0-sigma band, so some of the world's design-time duplicates are
    oracle-above-band and the strict count differs from the campaign's
    historical "2/2 within-kind duplicate pairs" reading -- both
    numbers are reported.
  STATUS: implemented (runs/conf-guard-census.py, tmp/conf/launch.sh,
    raw output tmp/conf/census-out.txt); NO src/ file changed by this
    round -- self-tests re-run on the unchanged build before launch
    and all pass (shadow_monitors 46/46, merge 0 failures, hierarchy 0
    failures, edges 29/29, background 21/21, kpi 17/17,
    matching/acquisition/prediction PASS).  Guard tables reported to
    the ordering agent; no verdict rendered here (the round's charge
    was census, not judgment).
  FACTS RECORDED AGAINST THE FILLINGS THIS ROUND EXERCISED (no
  verdict):
    - SCR-FILL-2/3 (levers basis / suff) are BYTE-INERT ON
      SUPPLYPROVEN: conf-sp-cstate-none/basis/suff events.jsonl are
      byte-identical at both seeds (cmp), so that world's six cells
      are two distinct runs.  On mule and on threetier seed 2 both
      levers are live (all pairs differ).
    - No merge event of any kind occurs on any mule cell (0 merges in
      all three), so the cw/ccw merge guard is satisfied with an empty
      numerator on this build.

ARMSBC-JUDGE-1 adversarial judgment of the SCREEN-2 + confirmation
rounds: independent recomputation and the guard readings chosen
(analysis only -- NO src change; AUTHOR-FLAGGED where a reading is
chosen; 2026-08-07; verdict in arms-bc-report.md)
  MOTIVATION: the ordering brief requires every headline recomputed
    from artifacts by the judge and an independent oracle re-check of
    every claimed genuine kind parent (the campaign was fooled once
    by a same-object lineage pair, R14).  The recomputation probe was
    written from scratch (scratchpad judge_probe.py; it does NOT
    import runs/scr2-attribution-census.py or conf-guard-census.py)
    and re-derived parent membership, commit attribution, lineage
    roots, payload vs hierarchy_truth, the channel-matched prediction
    pairing, merge attribution, depth, churn, and purity directly
    from events.jsonl/truth.jsonl/ontology.json/pair_oracle.json/
    hierarchy_truth.json.
  WHY IT SHOULD WORK: two independently written measurements agreeing
    line-for-line (formation counts, +/- sign-test counts within a
    few keys, fabrication counts, depth) is the strongest available
    check short of a third implementer; disagreements found were
    reading-level, not fact-level, and are recorded below.
  HOW IT WORKS (readings chosen, all AUTHOR-FLAGGED):
    (i) PREDICTION GUARD "at or above the flat twin" is read as: not
    decisively below on EITHER reported instrument (channel-matched
    confirm outcome; llr_vs_background).  All three PBAR cells lose
    the confirm instrument at p ~ 0, so all trip; cstate/none's llr
    win (+0.0036, p=4.6e-52) is recorded as mitigation, not a pass.
    (ii) FABRICATION BUDGET is additionally applied to SURVIVING
    cross-kind-spurious parents, not only hoist-time FORMATIONS
    (CONF-CENSUS-1's reading): a standing cross-kind absorber that
    grew by merges (mule basis/suff, 1 each) is fabrication in
    substance.  Under either reading cstate/none trips (4 formations
    vs 0.280, 3 survivors, depth 5 vs true 1).
    (iii) PURITY is reported in BOTH conventions: commit-weighted
    (census: 0.905/0.813/0.767) and leaf-averaged (judge:
    0.987/0.977/0.959); the substance is identical -- the impure
    leaves are exactly the false-merge survivors.
    (iv) FALSE-MERGE grain: kind-grain collapses (dome+stump) count
    as guard-relevant false merges even though the chartered K15
    guard names only the cw/ccw sub-kind grain; the vocabulary gap
    itself is queued for the author (arms-bc-report.md 3.5).
    (v) The judge's churn recount composition (hoist+dissolution+
    merge+devolve) differs from the census composition (adds
    eviction/adoption, drops devolve); both show rising churn on all
    three seed-1 PBAR cells.
  STATUS: implemented (judgment complete); self-tests re-run by the
    judge on the unchanged build, all pass (shadow_monitors 46/46,
    merge 0, hierarchy 0, kpi 17/17, edges 29/29, background 21/21,
    matching/acquisition/prediction PASS); verdict: primary bar NOT
    met (formation proven, guards trip, one seed); no src/ change.
