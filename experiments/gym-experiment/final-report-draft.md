# Gym Experiment -- Final Report (DRAFT for the author)

2026-08-02. Draft revised after Round 7 (the first fully spec-compliant
build: the behavioral monitor-evidence channel wired, BUG-15 fixed, the
AN-1 instrument blind spot closed). This document is written for the
author, in the theory's own vocabulary; agent/code shorthand appears
only inside [refs] pointing at evidence files. Everything cited here was
independently re-derived by adversarial auditors from run artifacts, not
taken from run owners' summaries. All paths are relative to
tmp/gym-experiment/ unless stated.

STATUS OF THIS DRAFT: for the author to react to. No implementation bug
is known open. What IS open is larger: (a) one blocking author decision,
R7-G-1 -- a spec-6.1 reading on which ~98% of the monitor evidence
supply and every round-7 monitor conclusion hangs (Section 3.4); and
(b) the round-7 audit's finding R7-A-1 that every round-6 "PROVEN"
verdict was measured on a build that never fed behavioral evidence to
the identity monitors, and the first compliant run destabilizes the
previously cleanest seed -- so the concept-spine headline claims are
SUPERSEDED PENDING a post-fix seed-matrix rerun (Section 2.0). Claims
below are labeled with their build provenance.

--------------------------------------------------------------------------
## 1. What was tested, and how
--------------------------------------------------------------------------

### 1.1 The claim under test

That the matching / acquisition / prediction architecture -- as written
in emergent-concepts.tex, amended by research/author-rulings.md, and
operationalized in tmp/matching-clean-room/architecture-spec.md -- can,
starting from an EMPTY ontology, acquire Concepts (structures of Beta
presence edges, whose criteriality is a/(a+b), and Normal-Gamma value
edges over extractor features) and Contexts (structures aggregating
Relationship nodes over co-attended Concepts), keep that ontology stable
over tens of thousands of environment steps, and use it to predict next
observations. Four failure modes were declared in advance: collapse
(everything one Concept), explosion (creation rate never falls),
prediction failure, and structural unusability (the ontology stops
supporting prediction or matching cost explodes).

The core mechanisms exercised:
- MATCHING (ruling #12): one argmax per attended instance over existing
  candidate Concepts plus a reserved generative novelty hypothesis --
  exactly the structure one-shot acquisition would create. Symmetric
  scoring: present features earn log(criteriality / base-rate) plus a
  value-density ratio; expected-but-absent features pay
  log((1 - criteriality)/(1 - base-rate)); unknown-to-both cancel.
- ACQUISITION: the novelty hypothesis winning that argmax; the acquired
  structure IS the winning hypothesis's posterior. Smallest-structure-
  first (edge < transform < concept < context). Novelty's prior mass is
  a decayed Good-Turing estimate; incumbents get tempered, floored
  usage priors, localized per Context (spec 8.2(i)).
- CONTEXTS: matched by relationship presence AND value; contexts
  re-match as themselves (ruling #10); membership is derived through
  Relationship nodes (ruling #11), never a direct Concept-Context edge.
- PREDICTION: transforms keyed to (Concept, Context); bold argmax
  selection with a six-rung fallback ladder ending in persistence
  ("nothing changes").
- IDENTITY MONITORS (ruling #13): per-instance e-processes accumulating
  evidence that an instance's behavior does not conform to its matched
  Concept's predictions; crossing the boundary log(1/alpha) reopens
  identity (retain / reassign / bifurcate).

### 1.2 The gyms (ground truth known to the harness, never to the learner)

- GridCreatures (GC): discrete-grid creature ecology. 7 ground-truth
  kinds (incl. a rare late-arriving kind gated to 60% of the run), 4
  situation types built around a day/night phase cycle crossed with
  terrain, phase-dependent behavior (some kinds move at night, sleep by
  day; one patroller kind is phase-INDEPENDENT and serves as a control),
  occlusion, sensor noise, saliency-limited attention (8 attended
  objects per tick), no object identifiers ever exposed.
- ObjectWorld (OW): continuous 2D world, 13 kinds, 6 situation types
  with episode cuts (whole-scene changes), context-conditional dynamics,
  a mimic kind that is appearance-identical to another kind and differs
  only in behavior, spawning and death -- an individual-RESAMPLING
  world, where new individuals keep arriving forever.
- MuleYard (mule): the ruling-#13 certification instrument. 12 immortal
  individuals; the glider kind hides a 50/50 behavioral split (3
  clockwise vs 3 counter-clockwise orbiters) with IDENTICAL appearance
  distributions -- the "mule among horses": the only route to
  separating the halves is accumulated per-instance prediction
  evidence. Attention rotation makes each individual unseen for long
  stretches (~500 ticks), which also makes it the re-encounter-recall
  stress test.
- Mule-insight (MI): the same yard with population 8 = attention 8, so
  NO individual ever leaves the attended set; tracking chains run for
  hundreds-to-thousands of commits, isolating the monitor evidence
  channel from tracking and absence effects. (An earlier "zero
  confounds" description of MI was wrong and is retracted: in one seed
  the RNG lattice let hue alone separate the sub-kinds. Round 7 added
  an adversarial seed screen -- k-means purity in the chance band over
  50 restarts, no single channel linearly separating cw/ccw -- and
  certified seed 1 for the instrument run [R7-MI-1].)

### 1.3 Scoring and baselines

The harness scores the learner against ground truth the learner never
sees: majority-label purity of the instance->Concept clustering,
adjusted Rand index (ARI) vs true kinds, same treatment for Contexts vs
situation types, and per-channel prediction success at the next
observation (verification tolerance derived from extractor noise
floors, not tuned). Baselines: appearance-only k-means over raw feature
columns (does concept formation beat a trivial clusterer?), and
CHANNEL-MATCHED persistence (does prediction beat "nothing changes",
compared per channel so the mixes are fair?). By author directive 6,
the context tier's success criterion is context-conditioned PREDICTION
improvement (e.g. night-tick motion under split vs pooled contexts),
NOT agreement with observer-labeled situation types; the observer-label
numbers are reported as descriptive only.

### 1.4 Protocol, and which build each number comes from

Seven rounds, 2026-07-31 to 2026-08-02, under the author's directives:
(1) small runs (800-3000 ticks) before any large run; (2) a BLOCKING
adversarial tex-consistency gate before every launch -- an independent
agent compares the build against the tex + rulings, and every filling
of deliberately-open ground is recorded on an author-facing waiver
sheet; (3) fidelity failures (e.g. a dropped episodic timeline or
ruling-#11 Relationship structure) are remediated and prior experiments
re-run, not excused by good metrics; (4) kind acquisition (abstraction)
is out of experiment scope by author ruling; (5) NO INVENTION -- the
experiment proves or disproves the theory AS WRITTEN; mechanisms
invented mid-experiment (rounds 3-5) were reclassified as PROTOTYPE
EVIDENCE and disabled in headline runs; (6) the directive-6 context
criterion above. Every run is seeded and byte-reproducible (determinism
twins compared by hash); every result was audited adversarially from
the artifacts; implementation bugs were always distinguished from
architectural findings and fixed before judging the architecture.

Rounds 1-5 found and fixed 13 implementation bugs (double-counted
attendance ledgers, a disabled merge backstop, phantom context commits,
structureless re-arbitration scoring, and others -- the full ledger is
in registry.md), plus two fidelity remediations (first-class
Relationship nodes per ruling #11; the episodic timeline). Round 6 ran
the theory-as-written matrix of 10 runs (GC seeds 1-3 at 20k ticks,
seed 4 at 50k; OW seeds 1-3 at 20k; MI seeds 1-2 at 20k; mule seed 1
at 20k) with every invented mechanism disabled [audits/tex-gate-
round6-pass1.md: gate PASS, byte-identity proof that only as-written
branches are new]. The round-6 audit then found three more defects --
BUG-14 (substantive: the behavioral evidence channel to identity
monitors was never wired; Section 3.4), BUG-15 (logging-only: two merge
routes shipped zeroed diagnostics), BUG-16 (probe infrastructure: a
hash-seed export discipline) -- and one instrument blind spot (AN-1:
the unusability verdict could not see structure mass or wall cost).
Round 7 fixed all four (fixes verified in code and artifacts by the
round-7 audit; the AN-1 instrumentation proven pure-logging by a
byte-identical twin run) and re-ran the mule yards plus GC seed 4.

BUILD PROVENANCE RULE for this report (from the round-7 audit, R7-A-1):
the round-6 numbers were measured on a build that violated spec 6.1
R4(b) / 7.3(b) -- its identity monitors never received behavioral
evidence. The first compliant GC run (round 7, seed 4, 50k, solo box)
FAILS four verdict clauses that the same seed passed pre-fix (Section
2.0). Therefore: round-6 GC/OW numbers below are labeled [pre-fix] and
are evidence about a near-miss of the theory, superseded pending the
post-fix seed-matrix rerun; round-7 numbers are labeled [post-fix] and
are the compliant-build record (mule, MI, GC s4). Additionally, all
post-fix monitor numbers are conditional on the unratified R7-G-1
reading of spec 6.1 R4(b) (Section 3.4).

--------------------------------------------------------------------------
## 2. Per-mechanism evidence: what stood, and what round 7 reopened
--------------------------------------------------------------------------

### 2.0 The round-7 supersession (R7-A-1) -- read first

For six rounds the spec-6 identity-monitor machinery was starved by
BUG-14, so it barely acted; every "stable ontology" number was measured
in its near-absence. Round 7 wired the channel, and on the compliant
build the previously cleanest GC seed (s4, 50k, formally clean in round
6) now FAILS: FRAGMENTATION (16 Concepts for 7 kinds, inverse purity
0.406), PREDICTION (below channel-matched persistence on light AND
speed; speed final-quarter 0.545 vs 0.565; final quarter 0.907 below
first quarter 0.982), UNUSABILITY (monitor fires 2/window and
context-detector fires 112/window, neither falling), BASELINE (ARI
0.226 vs k-means 0.581 -- pre-fix this seed scored 0.684 vs 0.581).
Mechanism: behavior-fed monitor fires (42, with 8 bifurcations, 36
novelty wins, 28 merges) drive re-arbitration churn that fragments
Concepts and splits (Concept, Context) transform statistics, in a world
with ~13k transient individuals. Nothing in the round-7 delta is
unlicensed invention (gate-verified); this is the theory-as-written
spec-6 machinery, actually fed for the first time, in tension with
concept stability. The mule speed regression (2.3) has the same
signature. Whether this is regime-dependent (one seed, one world) or
structural is THE round-8 question; until GC seeds 1-3 (and OW when
affordable) are re-run post-fix, the [pre-fix] claims below are
evidence of what the architecture does with monitors near-silent, not
verified claims about the theory as written [audits/round7-audit.md
sec 5; R7-TF7-3].

### 2.1 Matching: proven [pre-fix] in persistent-individual worlds;
### reopened by R7-A-1

- [pre-fix] The ruling-#12 reserved-novelty argmax held 9-13 Concepts
  for 7 true kinds over 20k-50k ticks across all four GC seeds. No
  collapse (top Concept's share 0.71-0.76 of what a 7-kind world
  allows), no explosion (Concepts / distinct-individuals-attended
  0.001-0.002; creation falling 5.6 -> 1.0 per 1000 ticks), purity
  0.80-0.89, kind ARI 0.51-0.68 [audits/round6-audit-metrics.md sec
  1-2]. [post-fix] On the compliant build the same machinery plus live
  monitors fragments s4 to 16 Concepts / inverse purity 0.406 (2.0);
  seeds 1-3 not yet re-run.
- In the mule yards, matching individuates PERFECTLY in both builds:
  purity 1.000, every Concept kind-pure; [post-fix] MI chain purity
  1.000, tracking continuity intact [round7-audit.md sec 2c].
- [pre-fix] The learner beats appearance-only k-means on purity in OW
  (0.84-0.90 vs 0.32) and on ARI in OW (0.095-0.161 vs 0.043-0.070)
  and in 3 of 4 GC seeds. Caveat then: GC seed 3 LOSES on ARI (0.511
  vs 0.588). [post-fix] GC s4 now also loses (0.226 vs 0.581), so
  "beats a trivial clusterer" is currently unestablished on the
  compliant build.
- Late novelty stays acquirable: a planted late-arriving kind is
  acquired the tick it appears, in every seed, even after the novelty
  prior has decayed (round-2 spinner stress, confirmed in round 6 by
  the falling-but-alive creation channel).
- [post-fix] Re-encounter recall at 20k is now CLEAN: in the mule
  absence gym, ALL 155 re-encounters re-match with ZERO novelty wins
  (0.000 vs 0.045 pre-fix; the pre-fix seven-win burst at ticks
  12079-13876 does not occur), and creation in the last quarter is
  0.000 [R7-MU-2]. Attribution honesty: the matching argmax formula is
  UNCHANGED -- the cure runs through licensed downstream channels
  (outcome-aware merge evidence, terminal-wealth gating, early fires
  reshaping the glider Concepts before the burst epoch). The spec-4.3
  count-ladder swing term identified in round 6 (3.3(b)) is still in
  the formula; this world no longer presents the configuration that
  triggered it. Defused, not refuted.

### 2.2 Acquisition: proven at the concept tier where its premises
### hold; monitor-fed re-arbitration now live, with new faces

- Acquisition-by-comparison works exactly as ruled in both builds:
  every Concept is born by the novelty hypothesis winning the match
  argmax; creation rates FALL in every complete run; fold-in births
  plus the merge backstop keep duplicates transient in GC ([pre-fix]
  35-59 merges per run, concept count stable).  Individuals correctly
  never merge across kinds at the concept tier.
- [post-fix] The identity-monitor machinery is live END-TO-END for the
  first time: accumulation across ticks (MI: 249/265 monitors accrue
  events on more than one tick; pre-fix: 0), supply growing with chain
  length (MI mean events per monitor 10.1 -> 175.0 across
  commit-length buckets; corr(length, events) = 0.709), fires (MI 56,
  mule 36, falling over time in both), re-arbitrations with real
  structure scoring (MI 17 retain / 27 reassign / 12 bifurcate),
  bifurcations materializing shadow Concepts, merges re-absorbing
  children [round7-audit.md sec 1-2]. ALL of it conditional on R7-G-1
  (3.4).
- [post-fix] Duplicate residue in mule shrank and lost mass: 2.92 live
  Concepts per individual (pre-fix 3.08), with commit concentration
  way up (glider top-Concept share 0.883 vs 0.380) -- duplicates are
  now mostly low-mass residue, not co-equal attractors [R7-MU-3].
- [post-fix] New faces of the machinery, captured not fixed (directive
  5): bifurcate-then-reabsorb churn (T-6) and stranded zero-commit
  live Concepts -- see 3.4(iv) and F11.

### 2.3 Prediction: mechanism demonstrated; the headline "beats
### persistence everywhere" did not survive the compliant build

- [pre-fix] Final-quarter prediction success 0.90-0.94 (GC, all
  seeds), 0.968-0.975 (OW observed span), 0.897-0.909 (MI), 0.824
  (mule, whose curl channel is ambiguous BY DESIGN). Channel-matched
  persistence was beaten in EVERY run where it existed -- GC 4/4
  (learner 0.875-0.914 vs 0.652-0.789), mule 3 channels won / 0 lost,
  MI 3/0. One seed-level regression was on record (GC s2 tint below
  persistence, final quarter 0.897 below first 0.943).
- [post-fix] The aggregate learner still beats persistence in the mule
  yards (mule 0.743 vs 0.517, curl IMPROVED to 0.660 from 0.636; MI
  in range), but two regressions appeared: mule speed final-quarter
  0.916 vs persistence 0.943 (the only channel below; single seed),
  and GC s4 below persistence on light AND speed (2.0). Both carry
  the same suspected mechanism: monitor-driven churn splitting the
  per-(Concept, Context) transform statistics. Seed matrices required
  before any structural claim [R7-MU-6(a); round7-audit.md sec 3, 5].
- Bold prediction dominates as designed in every build: stored
  (Concept, Context)-keyed transforms carry 93-100% of resolved
  emissions late in training; the persistence fallback rung nearly
  disappears; the six-rung ladder degrades gracefully (OW, with its
  churn, leans on persistence more -- honestly reflecting a weaker
  ontology there).

### 2.4 Protocol result worth stating as a result

The theory's no-tuned-thresholds claim survived contact through all
seven rounds: no build contains a tuned constant introduced to make a
metric pass; the constants ledger of the spec plus recorded
smallest-fillings sufficed for everything above. Where behavior was
bad, it was captured (Section 3), not tuned away. (The one open
question of this kind is a READING, not a constant: R7-G-1, Section
3.4.)

--------------------------------------------------------------------------
## 3. DISPROVEN or gapped in the theory as written
--------------------------------------------------------------------------

Each item below is a measured failure of the theory AS WRITTEN, with
the evidence chain. Per directive 5 none was fixed by design in the
headline runs; where rounds 3-5 prototyped a cure, that prototype is
flagged in Section 4 as an experiment invention that demonstrated
sufficiency, not as theory.

### 3.1 The context-acquisition wall (A-2): a second Context cannot be
### born when situations share their spatial signature

Evidence chain: In round 1-2, GC locked at ONE effective Context for 4
situation types (context ARI 0.000) across all seeds. The driving
quantity was identified and measured: the incumbent Context's match
score grows O(members^2 x relation-types) per snapshot through the
pairwise relation-value sum (+172 to +280 nats measured), while the
reserved context-novelty hypothesis scores a constant log p_new (-5 to
-9 nats). Day and night share the same creatures at the same distances,
so the discriminating evidence (light, and phase-dependent motion)
never outweighs the wall of shared relational evidence; the context
monitor cannot cure it because, as written (spec 4.2), firing only
reopens the same argmax, which re-elects the same incumbent. Round 6
reproduced this deliberately as the headline baseline in all 7 GC/OW
runs: every heavy GC context is a day/night blob (e.g. one context
with 965 day / 154 night commits; another 936/296), context ARI vs
situation types 0.012-0.017 (GC) and 0.000-0.027 (OW), and context-
monitor fires stay flat-to-rising (GC s1 1212 fires over 20k, s4 3780
over 50k, each reopening and re-electing the blob) [round6-audit-
metrics.md sec 2(4); round6-audit-mechanism.md items 3-4]. [post-fix]
The wall persists on the compliant build: GC s4 solo grew 79 contexts
with detector fires 112/window not falling [R7-TF7-3].

Measured cost, on the author's own criterion (directive 6): the pooled
tier loses 0.17-0.31 absolute prediction success on night motion for
phase-dependent kinds -- GC speed, final quarter, night vs day: s1
0.582 vs 0.892; s2 0.693 vs 0.858; s3 0.676 vs 0.900; s4 0.595 vs
0.901. The worst kind (burrower, night-mover) sits AT OR BELOW the
persistence fallback (0.507 vs persistence 0.565 in s4): the pooled
tier prices the night-mover at "nothing changes". The phase-INDEPENDENT
patroller control loses NOTHING (night speed 0.965-1.000), and all
non-motion channels are phase-flat -- the loss is specific to exactly
the regime-dependent dynamics a Context exists to capture. Failed night
predictions cluster on a learnable mode (82-87% of failures lie nearer
the true night-mode median than the emitted prediction): a
phase-conditioned transform had a consistent target; the theory as
written cannot key one. The loss is stable to 50k ticks -- length does
not heal it. Same shape in OW: heading channels for phase-dependent
kinds collapse under the pooled tier (hatchery 0.263-0.292 vs pond
0.935-0.974) [round6-audit-metrics.md sec 4].

Verdict: the context tier as written is DISPROVEN on the directive-6
criterion at this scale (this verdict is build-robust: the wall exists
in both builds). The birth MECHANISM is not defective in general -- the
prototype (Section 4, item F1) proved the comparison machinery can
acquire day/night within ~300 ticks when shared evidence cancels -- but
the theory as written gives context birth no route around the
shared-evidence wall and no scene-level discriminating term.

### 3.2 Context consolidation absent: the other face of the same gap

The spec itself declares Contexts "currently have no merge machinery"
(spec Section 13 open item). Round 6 measured what that costs, and it
is TWO-FACED depending on world character:

- GC (returning member sets): contexts spawn indefinitely -- 33-44
  contexts for 4 situation types at 20k-50k [pre-fix]; 79 at 50k
  [post-fix]; birth windows do NOT fall; zero merges; re-match
  consistency falls to 0.176-0.56.
- OW (episodic scene cuts): SERIAL BLOB MONOPOLY -- only 1-3 contexts
  ever born (births exactly at episode cuts), each new one taking over
  ALL commits while its predecessor never matches again; purity ~0.2
  with all 6 situation types pooled into whichever blob currently
  reigns. The high re-match consistency there (0.93-1.00) is trivial
  under monopoly and must not be read as context recall working
  [round6-audit-mechanism.md item 4].

Both faces are the same as-written gap: no consolidation machinery and
no discriminating term, so the tier either accretes blobs or serially
re-locks. (For history: the round-3 OW context EXPLOSION -- 392-397
contexts -- was caused by the prototype birth route running without a
merge backstop; as-written OW does not explode, it serially re-locks.
The prototype episode is evidence that birth machinery without
consolidation machinery is unstable, i.e. the two must be ruled on
together.)

### 3.3 The reserved-mass / prior family

The construction that fills ruling #12's reserved comparison (decayed
Good-Turing novelty mass; tempered, floored, per-Context-localized
incumbent priors) produced a family of related pathologies:

(a) RE-ENCOUNTER RECALL (round-5 finding, D3; REVISED round 6;
    RESOLVED IN PRACTICE round 7). In the mule absence gym at 1500
    ticks, a returning, well-known individual LOST the match to
    novelty -- a fresh Concept per re-encounter -- which collides with
    the tex's forgetting commitment (decay reduces EFFECTIVE evidence,
    raw counts and learned means never decay -- savings on
    re-encounter is the point). The round-5 diagnosis blamed prior
    starvation under the localization floor. The round-6 instrumented
    replay OVERTURNED that diagnosis: incumbent priors were HEALTHY
    (-2.6 to -4.0 nats) at every failed re-encounter -- the dominant
    term was the count ladder, see (b). [post-fix] At 20k on the
    compliant build the churn is GONE outright (0/155 re-encounter
    novelty wins). The author decision D3 has been re-framed
    accordingly on the decision sheet: no longer "how should priors
    treat absence" but (1) rule on the spec-4.3 count-ladder term and
    (2) same-individual duplicate consolidation (a D1-family
    comparison question) [author-decision-sheet.md D3 revision block].

(b) THE MULTIPLICITY-LADDER CHARGE ON POOLED CONCEPTS (round-6
    decomposition; T-5). An instrumented replay of the [pre-fix] mule
    run, decision-identical to the headline, decomposed every one of
    its 7 re-encounter novelty wins. The incumbent's prior was HEALTHY
    in all 7. The dominant term is the spec 4.3 count-ladder: when a
    Concept serves all six gliders, its expected-multiplicity
    criteriality saturates (~0.996), and a LONE returning instance
    pays -4.9 to -6.3 nats for the absent co-instances -- while
    well-ordered group re-encounters earn +1.8 to +6.0 from the same
    term. A +/-6-nat swing keyed to anchoring order and attendance
    composition, plus per-tick ambiguity likelihood, plus loss of the
    tracking continuation, plus a transient novelty-prior ratchet.
    Proof the wins were assignment churn, not discovery: 4 of the 7
    newborns were merged BACK into the incumbent the SAME TICK they
    were born [round6-audit-mechanism.md item 5]. [post-fix] STATUS:
    DEFUSED, NOT REFUTED. The formula is unchanged; the post-fix
    ontology (gliders reshaped early by live monitors) simply no
    longer presents the triggering configuration. The term remains an
    author-ruling item (F4).

(c) ABSENCE CLOCKS (D2). Every expected-but-absent term and every base
    rate needs a denominator: out of how many opportunities? The
    theory prices absence against the GLOBAL experience clock, so a
    structure that loses a few matches has its base rates sag
    (numerator frozen, denominator ticking), inflating its absence
    penalties, losing it more matches. Measured: the night context's
    relation score fell +7 -> -22 nats over 800 ticks with NOTHING
    about the night changing [R5-R1-7 probe decomposition]. Note the
    tex already refuses to conflate absence-of-observation with
    observation-of-absence at the NUMERATOR (occlusion is not scored
    as absence); this is the same principle unaddressed at the
    DENOMINATOR.

(d) ABSORPTION (round 3, conditional). Localized priors are
    rich-get-richer: broad-edged attractor Concepts absorb starved
    views; wrong-kind commits climbed to ~29% late-run with purity
    falling 0.974 -> 0.849 in the affected OW runs, and contaminated
    stores then flip the merge test into cross-kind merges. Measured
    on the pre-remediation build; magnitude on later builds not
    re-measured (the round-6 OW runs truncated first) -- carried as
    conditional.

(e) LOCALIZATION HORIZON. Per-Context prior masses decay on the shared
    global attendance clock, so a Context inactive for ~100 events
    loses ALL its local mass -- cross-tenure in-context recall is
    unprotected as written. (In the single-context mule runs this
    never bites; it remains a real property of the construction for
    multi-context worlds.)

### 3.4 Ruling-#13 certification: STILL NOT CERTIFIED, STILL NOT
### REFUTED -- the channel is now live, but premise and signal never
### co-occur, and everything hangs on one unratified reading

THE BUG-14 STORY (what was miswired, what changed). Ruling #13 defines
the monitor's evidence as accumulated per-instance PREDICTION evidence;
spec 6.1 R4(b) and 7.3(b) route transform-outcome (behavioral) events
into the identity monitor. For six rounds the build never made that
connection: prediction resolution updated transform statistics but fed
the monitors ONLY feature and absence evidence, so the certification
instrument ran 40,000 combined MI ticks with ZERO fires while the gym
supplied ~0.5-1.6 nats/tick of sub-kind signal -- and the round-6
"monitor evidence channel starves" finding was measured on that
miswired build. Round 7 wired the channel exactly as written: at
prediction resolution, every resolved channel whose semantic type has a
transform on the COMMITTED concept view scores the observed outcome
against that committed transform (the same quantity re-arbitration
scores with); instance records now carry the same tick's resolved
outcomes, so re-arbitration, shadows, and bifurcation materialization
are outcome-aware; types with no committed transform are acquisition
evidence, not identity evidence (skip recorded R7-F-3). Dedup follows
spec R4(b): first resolution per type, plus outcome-change events keyed
by delta bucket; dwell on a constant outcome scores exactly once (the
spec's rolling-dog anchor) [R7-F-1..3; round7-audit.md sec 1].

WHAT THE LIVE CHANNEL SHOWS [post-fix, r7-mi-20k-s1 / r7-mule-20k-s1;
all numbers audit-re-derived from certified pure-logging probe twins]:
supply now GROWS with chain length (MI mean events per monitor 10.1 for
short chains -> 175.0 for 1000+-commit chains; pre-fix: frozen at 3-7
regardless of length); monitors accumulate across ticks (MI 249/265;
pre-fix 0); 39 of 117 MI glider chains crossed the unlowered boundary
6.908; 56 fires -> 56 re-arbitrations (17 retain / 27 reassign / 12
bifurcate), 11 merges, fires front-loaded and falling. The machinery
downstream of firing -- bifurcation shadows, reassignment, child
re-absorption -- ran live for the first time. BUG-14's first-order
consequence is cured.

WHY CERTIFICATION STILL FAILS TO BE REACHED -- four reasons, each
measured:

(i) THE PREMISE STILL NEVER FORMS IN THE INSTRUMENT GYM. MI
    individuates from tick 1 (8 novelty wins, one per individual; a
    9th merged back at t17); every live Concept at dump is
    sub-kind-pure with top-individual share 1.000. The one mixed
    Concept the run ever held did NOT come from pooled acquisition --
    it was a cw individual's home, drained by two bifurcations, then
    colonized by a ccw individual's chains through seven
    monitor-driven REASSIGNMENTS, and finally absorbed into the ccw
    Concept. End state: clean, per-individual. T-3 stands.

(ii) PREMISE AND SIGNAL NEVER CO-OCCUR (the sharpened form of T-3).
    Post-fix mule now PARTIALLY FORMS the pooled premise -- five live
    glider Concepts each span cw AND ccw individuals -- but mule's
    curl is per-tick ambiguous BY DESIGN, so no behavioral signal
    exists there to split them with. MI has the clean curl signal but
    individuates from tick 1, so nothing pooled exists to split. No
    available run supplies premise AND signal simultaneously; the
    certification scenario is structurally out of reach as written,
    without either abstraction-tier pooling (out of scope) or an
    author-ruled route by which simultaneous same-kind first
    encounters pool (F5).

(iii) EVERYTHING IS CONDITIONAL ON R7-G-1. Spec 6.1 R4(b)'s "at most
    one further increment per type when the outcome CHANGES to a
    delta bucket not already scored this encounter" admits two
    readings: a strict cap (max 2 increments per type per encounter)
    or one increment per distinct unscored bucket (the implemented
    reading, following a gate-passed context-tier precedent). The
    round-7 audit QUANTIFIED the stakes: ~98% of the entire post-fix
    monitor supply (MI 22,400 of 22,802 behavior events; mule 43,767
    of 44,640) flows through the per-bucket keys the strict reading
    would forbid. Under the strict reading the supply reverts to the
    starved regime and the fires almost certainly vanish. R7-G-1 is
    the load-bearing hypothesis of round 7 and joins D1-D4 as a
    BLOCKING author decision [tex-gate-round7.md; round7-audit.md
    sec 1].

(iv) WOULD A TRUE SUB-KIND CHILD SURVIVE? (T-6, new). 9 of 12 MI
    bifurcation children were merge-absorbed, most at the NEXT
    500-tick episode boundary -- two with Lambda IDENTICALLY 0.0
    (a child born mid-chain holds zero folded instance records, so
    the split-vs-pooled comparison cancels to 0 < theta_m and absorbs
    it mechanically), the rest at Lambda -2 to -83: the 6.3
    re-arbitration said SPLIT while the 8.3 merge test said
    INDISTINGUISHABLE about the same structures. In these runs every
    absorbed child was same-sub-kind as its parent, so absorption was
    arguably correct; but the absorbing mechanism is sub-kind-blind,
    so certification cannot assume a genuine cw/ccw child would fare
    better. UNTESTED. Every step follows the spec as written -- a
    theory followup, not a bug [round7-audit.md sec 2b(iv), 5].

HONESTY NOTE ON FIRE COUNTS: the fires are model-misfit alarms, not
identity errors. At alpha = 1e-3 per chain, 265 MI chains should
produce well under one lifetime fire if the committed model were an
adequate null; observed 56, ALL on correctly bound chains (chain purity
1.000). Spec 6.2 scopes its guarantee to "committed model adequate";
young transforms and curl multimodality are not adequate, so the
e-process correctly detects MODEL misfit. Fire counts must never be
read as identity-error counts; the retain/reassign verdicts are doing
real disposal work (44 of 56).

### 3.5 Unbounded structure growth: the consolidation gaps beyond
### contexts, now with the cost attributed

(a) TRANSFORM RIVAL ACCUMULATION (T-1). The spec acquires the observed
    transform alongside at every failed channel resolution, and
    nothing ever merges or retires transforms. On a wide-unimodal
    channel this runs forever: the mule runs accumulated ~39-40k
    transforms on ~11-13 live Concepts, acquiring ~2 per tick FLAT to
    the end in BOTH builds (post-fix: 39,156 entries, ~2070 per 1k
    forever); MI 29,454; GC rising. This is the transform-tier sibling
    of the context tier's missing consolidation machinery
    [round6-audit-mechanism.md T-1; R7-MU-6(b)].

(b) THE COST IS ARCHITECTURAL (TF-7 RESOLVED, round 7). Round 6 left
    the GC s4 wall-cost anomaly unresolved (quadratic wall growth with
    FLAT matching candidates, confounded by box contention). Round 7
    added per-window structure-mass and wall-cost instrumentation
    (proven pure-logging by a byte-identical twin run) and re-ran GC
    seed 4 at 50k SOLO on an idle box. Result: throughput 189.0 ->
    14.2 ticks/s, a 13.3x decay WITHOUT contention, per-window wall
    growing ~linearly (i.e. ~quadratic cumulative), while matching
    candidates stayed flat (14.8 -> 22.0 mean). The linear candidate
    scan is NOT the cost; the structure-proportional paths are. The
    structure-mass rows over the run: live transforms 89 -> 8,861;
    relationship nodes 645 -> 11,915; timeline entries 538 -> 33,282;
    live contexts 9 -> 79; live concepts 9 -> 16 (flat). VERDICT: the
    wall-cost decay is ARCHITECTURAL -- the as-written cost of
    unconsolidated cumulative structure -- with round-6 box contention
    explaining only the severity (floor 2.0 t/s contended vs 11.4
    solo). SCOPE LIMIT (audit): the attribution is FAMILY-LEVEL only.
    All cumulative masses are mutually collinear (wall also correlates
    0.838 with the bare window index), and the solo run decays 13.3x
    while ending at 8,861 transforms where round-6 s4 had 20,144 -- so
    "transform growth dominates" is NOT established; the honest claim
    is unconsolidated structure IN AGGREGATE (transforms + contexts +
    timeline + relationship ledger). Finer attribution needs per-phase
    timing [R7-TF7-1..3; round7-audit.md sec 4].

(c) MATCHING COST IN RESAMPLING WORLDS (A-6). In OW, where new
    individuals arrive forever and kind recovery belongs to the
    out-of-scope abstraction tier, nothing bounds the number of live
    Concepts: candidates scored per commit grew 41 -> 422 and 56 ->
    493 (linear in live Concepts, 414-496 at truncation), throughput
    fell below 1 tick/s, and NO OW run finished 20k ticks inside the
    3-hour cap [pre-fix] -- the mission's "matching cost explodes"
    failure face, scoped to this world class (GC candidates stay flat
    at 13-24 through 50k in both builds). Matching MECHANICS are not
    disproven here; matching-AT-SCALE is unproven because the theory
    as written gives it no sublinear path and no abstraction tier was
    in scope.

### 3.6 Smaller captured items

- Kind-level clustering is seed-fragile [pre-fix]: GC beat appearance
  k-means 3/4 seeds; NO GC seed passed all seven pre-registered
  verdict clauses -- each seed failed a DIFFERENT one. [post-fix] The
  round-6 fallback sentence "the full-mission single-run claim rests
  on GC s4 alone" is DEAD: s4 on the compliant build fails four
  clauses (2.0). The honest current headline: concept spine and
  prediction were robust in all seeds with monitors near-silent;
  the compliant build's stability is unverified pending the seed
  matrix; context tier failing in ALL seeds in both builds.
- Stranded structure faces (no-consolidation family): bifurcation can
  strand a live zero-commit Concept that nothing retires (MI c12,
  mule c21) [round7-audit.md sec 5].
- Implementation-defect ledger at close of round 7: BUG-14 FIXED
  (3.4; fix verified in code and artifacts); BUG-15 FIXED (merge
  events now carry the real decision diagnostics; verified -- the
  remaining Lambda-0.0 merges are the legitimate empty-record T-6
  face, not logging residue); BUG-16 CLOSED as probe discipline
  (replay probes refuse to run without the parent-environment hash
  seed; determinism twins byte-identical); AN-1 DISCHARGED (the
  unusability verdict now prints structure-mass and learner-cost
  rows -- reporting only, no verdict logic touched, pure-logging
  proven by twin hash). No implementation bug is known open.

--------------------------------------------------------------------------
## 4. Follow-up items for the theory (numbered, for rulings)
--------------------------------------------------------------------------

Items F1-F12. Where a prototype exists it is marked PROTOTYPE NOTE and
must be read as an EXPERIMENT INVENTION THAT DEMONSTRATED SUFFICIENCY
-- evidence that a mechanism of that shape can work, never as theory
already made. D1-D4 refer to author-decision-sheet.md (D3 as revised by
the round-6 evidence block on that sheet); R7-G-1 (F10) now sits beside
them as a blocking decision. The sheet plus F10 block further large
runs.

F1. HOW IS A CONTEXT BORN WHEN SITUATIONS SHARE THEIR SPATIAL
    SIGNATURE? (the A-2 wall, 3.1)
    Question: does context birth get (a) a cancellation-of-shared-
    evidence route (the comparison that creates a context should not
    have to outscore evidence both hypotheses explain equally), and
    (b) a scene-level discriminating term (some channel of the scene
    itself, e.g. ambient light, visible to context comparison)?
    Evidence: 3.1's chain -- the +172..+280-nat wall vs constant
    log p_new; the 0.17-0.31 night-motion cost; stability to 50k.
    PROTOTYPE NOTE: the round-3 F1-A mechanism (porting the concept
    tier's Section-6 monitor-bifurcation machinery to the context
    tier, so shared evidence cancels pointwise in the birth decision,
    plus scene-level channels as context-scoped value edges) acquired
    day/night within ~300 ticks in ALL GC seeds, with the incumbent's
    27-42-nat wall measurably absent from the monitor's accumulation.
    Three of four independent blind designers converged on this
    family. It is an invention: the tex has neither context-tier
    monitors-as-birth-route nor scene-level edges.

F2. WHAT CONSOLIDATES THE CONTEXT TIER? (3.2; author decision D1)
    Question: what merge/consolidation discipline do Contexts get, and
    -- D1's specific question -- when is it legitimate to merge two
    Contexts, given that summing sculpted-summary evidence over
    channels lets massive agreement outvote a single load-bearing
    disagreement (the same wall as F1, reappearing inside merge)?
    The D1 options on the sheet: (i) retained instances for contexts
    (the concept tier's working precedent, but it weakens the tex's
    lossy-reconstruction asymmetry), (ii) decorrelate the merge
    evidence (correlated channels share one vote -- reuses the
    theory's own correlation-weighting idea), (iii) honor the birth
    certificate (monitor-born contexts count their certified residual
    evidence against pooling).
    Evidence: GC indefinite spawning vs OW serial monopoly (3.2); and
    from the prototype side, the round-4/5 record that a naive
    evidence-ratio backstop OVER-merges (it re-absorbed the night
    context at its first deferred test, in 2 of 3 seeds).
    PROTOTYPE NOTE: the context-merge backstop + its fresh-evidence /
    dead-zone support rules (rounds 4-5) demonstrated that a backstop
    can halve OW's live contexts; its over-merge failure is exactly
    D1's subject matter.

F3. WHAT CLOCK IS ABSENCE PRICED AGAINST? (3.3(c); author decision D2)
    Question: what counts as an opportunity-to-have-been-observed in
    base-rate denominators and expected-but-absent terms? The sheet's
    options: (a) all experience (current -- measured starvation loop),
    (b) attended opportunities (a structure's denominator ticks only
    when it was genuinely testable -- the denominator-side twin of the
    tex's existing occlusion commitment; Claude's read), (c)
    within-tenure clocks (degenerates toward the rejected value-only
    scoring family).
    Evidence: the +7 -> -22-nat starvation decomposition (3.3(c)).

F4. WHAT DOES THE MULTIPLICITY LADDER CHARGE A LONE RETURNEE? (3.3(a),
    (b); author decision D3 AS REVISED on the sheet)
    Question, per the revised D3: (1) is the spec 4.3 count-ladder
    meant to charge a lone re-encountered instance -5 to -6 nats for
    the absence of its usual companions -- i.e. should multiplicity
    evidence be conditioned on attendance composition, or bounded like
    priors? (2) what consolidates same-individual duplicate Concepts
    (a D1-family comparison question)? The original prior-starvation
    framing is retained on the sheet for the record only: the round-6
    decomposition showed incumbent priors healthy at every failure,
    and the round-7 compliant build shows zero re-encounter churn at
    20k -- the ladder term is DEFUSED in that world but unchanged in
    the formula, so the ruling is still owed.
    Evidence: 3.3(a),(b); per-win decomposition table in
    audits/round6-audit-mechanism.md item 5; R7-MU-2.

F5. WHEN DO TWO STRUCTURES FOR ONE KIND POOL? (3.4(i),(ii))
    Question: simultaneous same-kind first encounters individuate
    (each wins novelty in the same snapshot), and the retained-record
    merge comparison then correctly refuses to pool resolvable
    individuals -- forever. Is per-individual granularity the INTENDED
    resting state of the concept tier (with pooling deferred entirely
    to abstraction), or does the theory want a pooling route at the
    concept tier? Round 7 sharpened the stakes: certification of
    ruling #13 requires a pooled premise to CO-OCCUR with a separable
    behavioral signal, and no as-written run can produce both at once
    (3.4(ii)). This interlocks with the F2-closure ruling and with
    A-6: if pooling is abstraction's job, then ruling-#13
    certification and resampling-world cost (F8) both WAIT on the
    abstraction tier.
    Evidence: MI 8 concepts = 8 individuals, zero cross-individual
    merges; post-fix mule pools partially but signal-free (3.4(ii)).

F6. WHAT MAY A MONITOR ACCUMULATE WITHIN ONE ENCOUNTER? (3.4(iii);
    NEW BLOCKING DECISION R7-G-1 = F10's subject; see also F10)
    Question: ruling #13 says monitors ACCUMULATE across observations.
    Round 6 showed the per-encounter dedup freezes accumulation when
    the encounter never ends; round 7 fixed the missing behavioral
    feed and implemented R4(b)'s outcome-change clause per delta
    bucket, which unfreezes supply -- but ~98% of the resulting
    evidence flows through that per-bucket reading, which the spec's
    sentence only ambiguously licenses. What defines an encounter for
    an always-in-view instance, and does repeated CONSISTENT
    misprediction re-arm evidence within an encounter?
    Evidence: 3.4 -- pre-fix 3-7 events per chain regardless of
    length; post-fix supply growing with chain length; the 98%
    conditionality split (MI 402 vs 22,400; mule 873 vs 43,767).

F7. WHAT CONSOLIDATES TRANSFORMS? (3.5(a),(b))
    Question: does the transform tier get merge/retirement machinery
    (it is the same missing-mechanism family as F2), or a
    representation for wide/ambiguous channels that does not mint a
    rival per failed resolution?
    Evidence: ~39-40k transforms / ~2 per tick flat in both builds;
    the TF-7 attribution that unconsolidated cumulative structure (as
    a family) is what makes wall cost ~quadratic on an idle box
    (3.5(b)). No prototype exists; captured only.

F8. WHAT BOUNDS MATCHING COST IN RESAMPLING WORLDS? (3.5(c), A-6)
    Question: the tex says individual-explosion is "recovered by
    abstraction/hoisting"; that mechanism is not operationalized
    anywhere, and was ruled out of experiment scope. Either the
    abstraction tier supplies the bound (then F5/F8 are one work
    item), or the theory needs an explicit statement of scope for
    resampling worlds.
    Evidence: 41 -> 422/493 candidate growth; all OW runs truncated.

F9. RATIFY, REDIRECT, OR REJECT THE RECORDED FILLINGS (author decision
    D4). The build had to fill deliberately-open ground to run at all;
    every filling is recorded and the tex should adopt each one
    consciously or replace it. The full census is the 11-row table in
    audits/tex-gate-round6-pass1.md section 4, extended by the round-7
    gate's waiver rows (audits/tex-gate-round7.md section 5); the
    three that matter most: (a) the reserved-mass prior construction
    (Good-Turing novelty mass + tempered floored usage priors +
    per-context localization) -- F3/F4 would amend it; (b) the merge
    apparatus (evidence-ratio tests, per-pair hysteresis dead zones
    derived from the novelty prior, near-spawn absorption) -- absent
    from the tex entirely, F2 would shape it; (c) the monitor fillings
    (accumulation form, boundary alpha, challenger mixture, dedup
    keys) -- F6/F10 would amend them. Minors: count ladders as
    multiplicity-only evidence, successor-transition smoothing
    reading, prediction fallback rungs, retained-instance
    representation (FIFO-64 records), the raw-vs-normalized
    challenger-mixture-mass reading, the behavior skip rule (R7-G-2),
    and relationship-type bindings feeding the context monitor rather
    than identity monitors (R7-G-4). Scene-level context channels sit
    in F1 (prototype-only).

F10. RULE THE R4(b) DEDUP READING (R7-G-1) -- BLOCKING. Spec 6.1's
    "at most one further increment per type when the outcome CHANGES
    to a delta bucket not already scored this encounter": strict cap
    (max 2 increments per type per encounter) or one increment per
    distinct unscored bucket? The build implements the per-bucket
    reading (a gate-passed context-tier precedent); ~98% of the
    post-fix monitor evidence supply, all 56+36 fires, all
    bifurcations, and every round-7 monitor conclusion flow through
    it. Under the strict reading the supply reverts to starvation and
    the round-6 frozen-channel verdict returns. This is a reading of
    the spec's own sentence, not a tuned constant -- but it is the
    single highest-leverage undecided item in the experiment.
    Evidence: 3.4(iii); tex-gate-round7.md row R7-G-1;
    round7-audit.md sec 1.

F11. BIFURCATE-THEN-REABSORB: THE 6.3-vs-8.3 DISAGREEMENT (T-6, NEW).
    Re-arbitration certifies a split on record evidence that the merge
    test then cannot see: 9 of 12 MI bifurcation children were
    absorbed back, most at the next 500-tick merge sweep, two at
    Lambda identically 0.0 because a child born mid-chain holds zero
    folded records (records fold at chain end) and the split-vs-pooled
    comparison over an empty record set cancels to 0 < theta_m. Every
    step follows the spec as written. Questions: should a
    monitor-certified newborn carry its firing evidence into the merge
    test (the concept-tier twin of D1 option (iii))? Should merge
    defer until a child holds folded records? Sub-face: bifurcation
    can strand a live zero-commit Concept that nothing retires.
    Evidence: 3.4(iv); round7-audit.md sec 2b(iv), 5.

F12. IS THE SPEC-6 MACHINERY, FULLY FED, COMPATIBLE WITH CONCEPT
    STABILITY? (R7-A-1, NEW -- the largest open empirical question.)
    The first spec-compliant GC run destabilizes the previously
    cleanest seed: behavior-fed fires drive re-arbitration churn that
    fragments the concept spine and splits (Concept, Context)
    transform statistics (2.0); the mule speed regression rhymes with
    it. Note the interaction with F10: under the strict R4(b) reading
    the fires (and possibly this instability) shrink. Whether this is
    regime-dependent or structural is prior to every headline claim;
    the GC seed matrix (and OW when affordable) must be re-run on the
    compliant build before the Section-2 claims can be asserted.
    Evidence: 2.0; R7-TF7-3; round7-audit.md sec 5, 7.

--------------------------------------------------------------------------
## 5. What the experiment deliberately did not test, and why
--------------------------------------------------------------------------

- SUBLINEAR RETRIEVAL. The build matches by scoring every candidate
  (linear scan) because the spec's retrieval story was not the object
  under test; the candidate-count findings (3.5(c)) are therefore
  about the as-written scan, and any future sublinear index would
  change those cost results -- though NOT the TF-7 result, which shows
  the dominant cost at GC scale is structure mass, not the scan.
- ABSTRACTION / KINDS. Author scope ruling 2026-08-01: kind acquisition
  is part of abstraction -- in scope for the THEORY, out of scope for
  this experiment. Consequence: OW fragmentation-vs-kinds and the
  resampling cost wall are REPORTED PHENOMENA, not verdicts on
  machinery that was never built. (For the theory record: all four
  independent designers in the stopped kind-tier design effort
  converged on kind birth as a third verdict of the merge arbitration
  -- full pool vs separate vs partial pool = parent with shared
  structure; retained as material only, proposals/f2-*.md.)
- VALENCE EFFECTS. The gyms carry valence only as -1.0 on catch ticks;
  the valence-dependent mechanisms (boundary shifts per rulings #3/#6)
  exist in the build but were never load-bearing in any measured
  outcome. No claim either way.
- MEREOLOGY / REIFICATION (ruling #2). No gym presents part-whole
  structure; the machinery is unexercised (recorded as waiver row 10).
- INTENTION / ACTION SELECTION. All gyms use a passive or trivially
  acting observer; the experiment covers prediction, matching, and
  acquisition only (directive 4).

--------------------------------------------------------------------------
## 6. Where everything lives
--------------------------------------------------------------------------

All under tmp/gym-experiment/ (disposable tier) except the theory
sources.

- Theory sources (read-only to the experiment): emergent-concepts.tex;
  research/author-rulings.md; tmp/matching-clean-room/
  architecture-spec.md (+ 00-summary.md).
- Protocol and status: mission-brief.md (goal, directives, metrics);
  registry.md (approach families, per-round evidence, defect ledger --
  the running status document); implementation-choices.md (EVERY
  recorded filling and run-owner choice, R1-* through R7-*);
  integration-log.md.
- Author decision material: author-decision-sheet.md (D1-D4 in theory
  vocabulary, D3 carrying its round-6 revision block; v1-terse variant
  alongside). R7-G-1 / F10 (the R4(b) dedup reading) joins D1-D4 as a
  blocking decision item; its full statement is waiver row R7-G-1 in
  audits/tex-gate-round7.md.
- Audits (adversarial, per round): audits/ -- round 1 (audit-
  mechanism/-metrics/-validity.md, tex-fidelity-audit.md), round 2-3
  (round{2,3}-audit-*.md + round3-addendum), tex gates
  (tex-gate-round5-pass1/2.md, tex-gate-round6-pass1.md -- contains
  the active-fillings waiver table -- and tex-gate-round7.md), round 6
  (round6-audit-mechanism.md, round6-audit-metrics.md), round 7
  (round7-audit.md -- the audit this revision leans on most).
- Runs: runs/<run-id>/ with events.jsonl, metrics.jsonl, truth.jsonl,
  timing.jsonl, ontology.json, config.json, report.md. Round-7
  compliant-build runs: r7-mi-20k-s1 (+ certified probe twin
  r7-mi-20k-s1-probe), r7-mule-20k-s1 (+ twin r7-mule-20k-s1-probe),
  r7-gc-50k-s4-solo (+ tmp_r7_tf7_probe.py output
  r7-gc-50k-s4-solo.tf7probe.json), pure-logging proof twin
  r7-gc-800-s1-tf7twin, and the MI seed screen log
  r7-mi-seedcheck.log. Round-6 pre-fix matrix:
  r6-gridcreatures-s{1,2,4}, gridcreatures-s3-t20000-20260802-094502,
  r6-objectworld-s{1,2,3} (all three truncated at the 3-hour cap --
  itself a finding), mule-insight-s1-t20000-20260802-094516,
  r6-mi-20k-s2 (+ traced twin), r6-mule-20k-s1. Instrumented replays:
  runs/r6-mi-wealth-replay-s1 (per-event monitor wealth),
  runs/r6a-mule-decomp-replay (per-candidate match decomposition;
  decomp-analysis.out is the archived table behind F4). Earlier-round
  runs remain for history; every reserved-mass-derived number from
  before the round-5 ledger remediation is quarantined as biased
  evidence.
- Human-readable traces for the author: runs/trace-gridcreatures-s1,
  trace-gridcreatures-s7, trace-objectworld-s5, trace-mule-insight-s1
  (each trace.txt + TRACE-README.txt: ground truth marked [TRUTH --
  hidden from learner], the learner's view, every match/prediction/
  birth event, and an ontology snapshot every 50 ticks).
- Probes: tmp_*.py in the experiment root (read-only extraction and
  audit probes; file names cited in the audits; replay probes require
  PYTHONHASHSEED=0 exported in the parent environment, BUG-16).
- Gyms and learner: src/ (gyms/gridcreatures.py, objectworld.py,
  mule.py, mule_insight.py; learner and mechanism modules; analysis
  and harness -- harness carries the round-7 per-window structure-mass
  timing rows, analysis the AN-1 reporting rows). Gym design docs and
  the blind-design proposals: proposals/ (gym-*.md, f1-*.md +
  f1-evaluation.md, f2-*.md retained as theory-side material).

--------------------------------------------------------------------------
## 7. One-paragraph bottom line
--------------------------------------------------------------------------

With the identity monitors near-silent (the pre-fix builds), the
concept spine of the theory worked as written: from an empty ontology,
comparison-born Concepts stabilized at near-kind granularity in
persistent-individual worlds, novelty stayed acquirable, duplicates
merged away, and (Concept, Context)-keyed bold prediction beat
persistence everywhere measured, over 20k-50k ticks, with no tuned
thresholds -- and on the compliant build the mule world's re-encounter
churn vanishes outright. But the first fully spec-compliant build --
behavioral evidence finally feeding the ruling-#13 monitors -- REOPENS
the headline: the previously cleanest world now fragments under
monitor-driven re-arbitration churn (F12), so the concept-spine claims
await a post-fix seed matrix, and ~98% of the new monitor evidence
hangs on one unratified spec reading the author must rule (F10). The
theory as written still fails in one deep place and thins out in
adjacent ones: the CONTEXT tier cannot be born past shared evidence,
cannot consolidate, and measurably costs 0.17-0.31 night-motion
prediction success on its own success criterion (build-robust); NOTHING
CONSOLIDATES transforms, contexts, timeline, or resampling-world
concepts, and round 7 proved on an idle box that this unconsolidated
mass -- not the candidate scan -- is what makes wall cost quadratic
(TF-7); and the ruling-#13 certification remains neither achieved nor
refuted, now for sharper reasons: the pooled premise and the separable
behavioral signal never co-occur in any as-written world (F5), and
bifurcation children may not survive the next merge sweep (F11).
Twelve numbered follow-up items (Section 4) carry these to rulings; the
prototype mechanisms from rounds 3-5 stand as sufficiency evidence for
F1/F2, not as theory.
