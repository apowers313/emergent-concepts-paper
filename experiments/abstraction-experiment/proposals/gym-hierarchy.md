# Gym Ground-Truth Hierarchy (charter W2) -- design record

2026-08-04, IMPL-5 (gym ground truth). Covers W2(a) -- emitting the
existing gyms' 2-level structure as an explicit sidecar -- and W2(b) --
the ONE new world with a true 3-level hierarchy. Companion code:
src/sidecars.py (derivations + writers), src/gyms/threetier.py (the new
world), src/gyms/threetier_wallhalf.py / threetier_walldouble.py (the
W4 wall-size variants). Sidecar schemas are interfaces.py Section 23;
derivation conventions are ledgered as FILL-10.

AMENDED 2026-08-05 (wave-1 remediation REM-9): Section 2b adds the
threetier-hard prediction-power variant (src/gyms/threetier_hard.py,
ledger FILL-32).

--------------------------------------------------------------------------
## 1. What the existing gyms truly generate (W2a)
--------------------------------------------------------------------------

Verified inventory (charter Section 7): two-level generative structure
exists only as id prefixes.

- GRIDCREATURES: fuzzit-light / fuzzit-dark are morphs of ONE kind
  (fuzzit). Template (derived from _TRAITS/_CHANNELS): shared size /
  elong / texture / limbs (identical means); divergent hue at 6.4
  noise units. All other kinds are flat under root.
- MULEYARD (and mule-insight): glider-cw / glider-ccw under glider.
  Shared: hue, size, shape, speed, hx, hy (ONE appearance population;
  the offset lattice is RNG-permuted so it carries zero sub-kind
  information). Divergent: curl at ~3.49 noise units -- the mule IS
  the shadow-monitor draft's flagship clockwise/counter-clockwise
  guard pair (notes-math 4.4: modes +-0.14, effective sd ~0.08).
- OBJECTWORLD: honestly FLAT (13 kinds, no true intermediate level).
  Its hierarchy sidecar carries an empty levels list; [H]-tagged KPIs
  read PRECONDITION-EMPTY from it rather than invented structure.

Sidecar conventions (FILL-10): one HierarchyLevelTemplate per parent
group, level_name "<level>:<parent>" ("kind:fuzzit",
"super_kind:orbiter", "root"); separation in noise units =
|mean_a - mean_b| / sqrt(sigma_f^2 + jitter_a^2/2 + jitter_b^2/2),
i.e. per-observation discriminability of the members' generative laws
under declared sensor noise (jitter = the member's generative per-tick
sd on the channel, 0 for exact constants). kind_of records the
child -> parent label edges; individual ids map to kinds by their
generative id prefix "<kind-or-sublabel>#<n>" (all four worlds).

--------------------------------------------------------------------------
## 2. ThreeTier -- the true 3-level world (W2b)
--------------------------------------------------------------------------

Twelve immortal-identity individuals, 3 super-kinds x 2 kinds x 2
individuals. The super-kinds are DYNAMICS FAMILIES (genuinely shared
behavior), the kinds are appearance+behavior populations, individuals
are trait offsets -- so each level owns real shared structure:

  level            shared (exact constants)      divergent below
  ---------------  ----------------------------  ----------------------
  super-kind       shape (15 sigma apart between hue between sibling
                   families), speed (dynamics    kinds (5-10 sigma);
                   family: orbiter ~0.0084,      orbiter curl sign
                   walker 0.030, stander 0)      (the 3.5-sigma guard)
  kind             hue (exact per kind), curl    size offsets +-0.06
                   (+-0.14 exact, orbiter        (6 sigma); walker
                   kinds), inherited shape/speed circulation sign
                                                 (curl +-0.30, 7.5 s)
  individual       everything above              --

Worked-number anchoring (each re-derived in the module __main__
self-tests, from the world constants, never hard-coded results):

1. GUARD PAIR (shadow-monitor notes-math 4.4): waltzer/twirler curl
   +-0.14 at sigma_f(curl) = 0.08 -> E[d] = +6.125 nats/event,
   sd[d] = 3.5 nats; drift far above the converged band, so the
   consolidation quadruple must never fire on this kind pair (K15),
   while m_B ~ -4.3 nats/event kills the wrong-direction guard.
2. EQUIVALENCE CLOCK (SMD 2.6): t* solving 0.318 t - 0.5 ln t = 6.91
   is ~27 events/stream. Supply: the rotation window (8 of 12,
   period 125) gives each individual ~107 completed encounters per
   20k ticks; with >= 4 exercised channels the ~30-events-per-stream
   pooled trigger and the ~27-per-channel certificates are reachable
   for every molt pair well inside one run.
3. FOUNDING GRAIN (abstraction draft 2.3): each shared close-valued
   channel saves log[(0.25/sigma_f)/(1/R_f)] - log 2 at founding;
   shape +1.83, speed +1.61 -> the super-kind's two shared channels
   clear the illustrative 3-nat node price (p_new = 0.05), so hoists
   are affordable at founding grain by the draft's own arithmetic.

DETERMINISM AND K21 HONESTY: all dynamics are exact circles with no
policy noise (walkers are loop pacers whose circulation sign is an
individual trait; an earlier spring-meander design produced persistent
unlogged circulation flips -- world nonstationarity churn attribution
could not audit -- and was rejected). After init, the only
stochasticity is sensor noise; every generative change is a logged
WorldEvent or the breeze schedule.

REGIME (W4): calm 300 / breeze 100 periodic. Breeze lengthens every
walker's stride by breeze_wind * breeze_scale (base 0.008 = 4 sigma_f
on the speed channel; curl magnitude shifts ~1 sigma_f as derived
geometry). Orbiters and standers are phase-independent controls.
In-theory-visible per FILL-9: carried by object motion channels
(transform evidence) and relations, no scene channel. Wall-size
variants (K26(iii)): threetier-wallhalf (2 sigma), threetier (4
sigma), threetier-walldouble (8 sigma) -- world-constant overrides
only, mule-insight pattern.

DUPLICATE PRESSURE (W3), both tiers: MOLT every 1500 ticks replaces
one individual (round-robin) with a NEW id carrying IDENTICAL traits
and continuous state (lineage recorded; logged kind_of_event
"lineage-succession", noveltyclass "duplicate-respawn" -- the GC
catch-respawn pattern generalized to every kind); rotation absences
supply scheduled re-encounters; recurring breeze/calm spells supply
tier-2 recurrence (situation instances "<type>#<spell>").

CONSTANTS OWNERSHIP: every constant above is a WORLD parameter
(carried campaign convention: world physics, never learner knobs),
declared in _DEFAULTS/_CHANNELS/_KINDS and readable by auditors from
config.json (registries) and this record. None enters the learner.

--------------------------------------------------------------------------
## 2b. ThreeTier-HARD -- the prediction-power variant (REM-9, 2026-08-05)
--------------------------------------------------------------------------

MOTIVATION (audits/wave1-evaluation.md D-8 / REM-9): base threetier is
too easy at the prediction grain -- both the as-written learner and its
B-FLAT twin sit at a ~98.6% confirm ceiling, so K24(i)/K25(i) found
0-3 untied pairs per run. Charter 1.4's remedy is harder worlds / more
cases, never relaxed clauses. threetier-hard is registered as ITS OWN
GYM NAME (--gym threetier-hard) with GROUND TRUTH UNCHANGED IN
STRUCTURE: same 12 individuals, same 3x2x2 hierarchy, same
shared/divergent channel CLASSIFICATION at every level, same
molt/rotation/breeze schedules and regime visibility. Only within-law
variation is added -- i.i.d. per-tick, means fixed, so the generative
LAW stays stationary and K21 churn attribution is untouched (unlike
the rejected spring-meander design's persistent unlogged flips).

World-constant overrides (src/gyms/threetier_hard.py HARD_OVERRIDES;
each amplitude a small documented multiple of a declared constant,
never a learner knob):

  flicker_hue  = 2 x sigma_f(hue)  = 0.04   appearance noise floor
  flicker_size = 2 x sigma_f(size) = 0.04   (GC trait-jitter pattern)
  turn_jitter  = 0.5 x sigma_f(curl) = 0.04 rad/tick, orbiters
  stride_jitter = 1 x sigma_f(speed) = 0.002, walkers
  molt_period  = 750 (base 1500): doubled duplicate/transfer supply

EXPECTED EFFECT SIZES from the constants (re-derived in the module
self-test; shape deliberately untouched as the super-kind anchor):

  effective per-observation sd (sigma_f units): hue/size 2.24,
    curl(orb) 1.12, curl(walker) 1.03, speed(walker) 1.41,
    speed(orb) 1.56, shape 1.00.
  ceiling pull (illustrative 2-sigma confirm rule, flickered channel):
    converged mean-holder non-confirm 0.371 vs 0.046 base (~8x);
    persistence-style carry 0.527; expected untied fraction per paired
    case-channel ~0.51 (vs ~0 measured at the wave-1 ceiling). Cold
    nodes converge their bands against 2.24 sigma_f real variation, so
    the early-n window where inherited structure can win is widened --
    exactly where K25 scores.
  template separations (FILL-10, jitter-charged; sidecars.py derives
    them variant-aware): size individual 6.0 -> 2.68; hue sibling
    kinds 10 -> 4.47 (standers 5 -> 2.24); orbiter curl guard
    3.5 -> 3.13; walker individual curl 7.5 -> 7.27; root shape 15
    unchanged; root speed min 4.18 -> ~3.2. Every divergent channel
    stays >= 1 noise unit: no classification flips.
  guard pair at effective curl scale 0.0894: E[d] = +4.90 nats/event,
    sd[d] = 3.13, converged band 2.50 -- still must-not-merge (K15).
  founding grain (draft 2.3 at effective scales): kind-level foundings
    keep >= +4.1 net nats vs the 3-nat illustrative node price
    (same-kind hoists stay affordable); super-kind foundings tighten
    to +3.00 (orbiter), +3.10 (walker), +3.44 (stander) -- at or above
    the price, orbiter marginal by design.
  regime wall: base 4 sigma_f boost = 2.83 EFFECTIVE units on walker
    speed -- visible but no longer saturating (a 100-tick breeze spell
    still pools to ~28 sd of the mean).
  supply: 2 molts / 2000 ticks, ~26 per 20k; each individual still
    collects ~48 completed encounters per 9000-tick molt cycle vs the
    ~27-30-event certificate clocks (equivalence-clock supply intact).

--------------------------------------------------------------------------
## 3. CLI and artifacts
--------------------------------------------------------------------------

  python3 -m src.harness --gym threetier            # base wall (4 sigma)
  python3 -m src.harness --gym threetier-wallhalf   # 2 sigma
  python3 -m src.harness --gym threetier-walldouble # 8 sigma
  python3 -m src.harness --gym threetier-hard       # REM-9 power variant
  python3 -m src.harness --gym <any> --config b-flat  # W9 ablation twin

Every run dir gains hierarchy_truth.json (W2), truth_sidecar.jsonl
(W1), regime.jsonl (W4), duplicates.jsonl (W3) -- harness-side pure
logging, byte-identity twin proven (integration-log.md).
