# Gym Ground-Truth Hierarchy (charter W2) -- design record

2026-08-04, IMPL-5 (gym ground truth). Covers W2(a) -- emitting the
existing gyms' 2-level structure as an explicit sidecar -- and W2(b) --
the ONE new world with a true 3-level hierarchy. Companion code:
src/sidecars.py (derivations + writers), src/gyms/threetier.py (the new
world), src/gyms/threetier_wallhalf.py / threetier_walldouble.py (the
W4 wall-size variants). Sidecar schemas are interfaces.py Section 23;
derivation conventions are ledgered as FILL-10.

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
## 3. CLI and artifacts
--------------------------------------------------------------------------

  python3 -m src.harness --gym threetier            # base wall (4 sigma)
  python3 -m src.harness --gym threetier-wallhalf   # 2 sigma
  python3 -m src.harness --gym threetier-walldouble # 8 sigma
  python3 -m src.harness --gym <any> --config b-flat  # W9 ablation twin

Every run dir gains hierarchy_truth.json (W2), truth_sidecar.jsonl
(W1), regime.jsonl (W4), duplicates.jsonl (W3) -- harness-side pure
logging, byte-identity twin proven (integration-log.md).
