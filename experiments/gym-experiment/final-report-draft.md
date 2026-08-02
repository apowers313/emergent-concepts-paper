# Gym Experiment -- Final Report (DRAFT for the author)

2026-08-02. Draft prepared after Round 6 (the theory-as-written headline
round). This document is written for the author, in the theory's own
vocabulary; agent/code shorthand appears only inside [refs] pointing at
evidence files. Everything cited here was independently re-derived by
adversarial auditors from run artifacts, not taken from run owners'
summaries. All paths are relative to tmp/gym-experiment/ unless stated.

STATUS OF THIS DRAFT: for the author to react to. Two known
implementation gaps remain open (BUG-14, the behavioral-evidence feed to
identity monitors; and the AN-1 analysis blind spot); conclusions that
those gaps could touch are marked below and are NOT asserted as final.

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
  hundreds-to-thousands of commits with zero confounds. Isolates the
  monitor evidence channel from every tracking/absence effect.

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

### 1.4 Protocol

Six rounds, 2026-07-31 to 2026-08-02, under the author's directives:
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
the artifacts (two independent lenses per round: mechanism and
metrics); implementation bugs were always distinguished from
architectural findings and fixed before judging the architecture.

Rounds 1-5 found and fixed 13 implementation bugs (double-counted
attendance ledgers, a disabled merge backstop, phantom context commits,
structureless re-arbitration scoring, and others -- the full ledger is
in registry.md), plus two fidelity remediations (first-class
Relationship nodes per ruling #11; the episodic timeline). Because one
of these bugs (the ledger double-accounting) biased the reserved
novelty mass in every earlier run, ALL headline numbers in this report
come from the final, gate-passed, fidelity-remediated build: the Round
6 matrix of 10 runs (GC seeds 1-3 at 20k ticks, seed 4 at 50k; OW
seeds 1-3 at 20k; MI seeds 1-2 at 20k; mule seed 1 at 20k), run with
every invented mechanism disabled [audits/tex-gate-round6-pass1.md:
gate PASS, byte-identity proof that only as-written branches are new].
Earlier rounds appear only as history or as prototype evidence.

--------------------------------------------------------------------------
## 2. PROVEN, per mechanism (theory as written, at this scale)
--------------------------------------------------------------------------

### 2.1 Matching: PROVEN in persistent-individual worlds

- The ruling-#12 reserved-novelty argmax holds 9-13 Concepts for 7 true
  kinds over 20k-50k ticks across all four GC seeds. No collapse (top
  Concept's share 0.71-0.76 of what a 7-kind world allows), no
  explosion (Concepts / distinct-individuals-attended 0.001-0.002;
  creation falling 5.6 -> 1.0 per 1000 ticks), purity 0.80-0.89, kind
  ARI 0.51-0.68 [audits/round6-audit-metrics.md sec 1-2].
- In the mule yards, matching individuates PERFECTLY: purity 1.000,
  every Concept kind-pure; MI chains 94/94 sub-kind pure with tracking
  continuity 0.9996 [R6-MI-4 in implementation-choices.md].
- The learner beats appearance-only k-means on purity in OW (0.84-0.90
  vs 0.32) and on ARI in OW (0.095-0.161 vs 0.043-0.070) and in 3 of 4
  GC seeds (e.g. s1 0.680 vs 0.592; s4 0.684 vs 0.581). Caveat: GC
  seed 3 LOSES on ARI (0.511 vs 0.588), so "beats a trivial clusterer"
  is a majority result, not a matrix-wide one.
- Late novelty stays acquirable: a planted late-arriving kind is
  acquired the tick it appears, in every seed, even after the novelty
  prior has decayed (round-2 spinner stress, confirmed in round 6 by
  the falling-but-alive creation channel).
- Re-encounter recall at the 20k horizon MOSTLY works: in the mule
  absence gym, 148 of 155 re-encounters re-match with zero novelty
  wins (novelty rate 0.045), and creation in the last quarter is 0.000
  [R6-MU-3]. (The 7 exceptions are a real finding -- see 3.4.)

### 2.2 Acquisition: PROVEN at the concept tier where its premises hold

- Acquisition-by-comparison works exactly as ruled: every Concept is
  born by the novelty hypothesis winning the match argmax; creation
  rates FALL in every complete run; fold-in births plus the merge
  backstop keep duplicates transient in GC (35-59 merges per run,
  concept count stable). Individuals correctly never merge across
  kinds at the concept tier.
- The identity-monitor machinery itself is sharp where fed: monitors
  fire and re-arbitrate with real structure scoring (GC 14-43 fires per
  run, 7-13 bifurcations; OW 292-706 fires, 100% re-arbitrated). A
  single wrong-sign observation on the mule's ambiguous channel moves a
  monitor's evidence total by ~8 nats -- the accumulation species is
  demonstrably sensitive [round6-audit-mechanism.md item 2(c)].

### 2.3 Prediction: PROVEN as a mechanism at this scale

- Final-quarter prediction success 0.90-0.94 (GC, all seeds), 0.968-
  0.975 (OW observed span), 0.897-0.909 (MI), 0.824 (mule, whose curl
  channel is ambiguous BY DESIGN).
- The decisive comparison: channel-matched persistence is beaten in
  EVERY run where it exists -- GC 4/4 (learner 0.875-0.914 vs
  0.652-0.789), mule 3 channels won / 0 lost (0.792 vs 0.593), MI 3/0
  (0.888 vs 0.657). The speed channel -- the one that requires actually
  modeling dynamics -- beats persistence in every seed (e.g. GC s4
  0.823 vs 0.565).
- Bold prediction dominates as designed: stored (Concept, Context)-
  keyed transforms carry 93-100% of resolved emissions late in
  training at 0.93+ success; the persistence fallback rung nearly
  disappears. The six-rung ladder degrades gracefully (OW, with its
  churn, leans on persistence more -- honestly reflecting a weaker
  ontology there).
- One seed-level regression is on the record: GC s2's tint channel
  finishes below persistence and its final quarter (0.897) is below
  its first (0.943) -- the only such seed [round6-audit-metrics.md].

### 2.4 Protocol result worth stating as a result

The theory's no-tuned-thresholds claim survived contact: the headline
build contains no tuned constant introduced to make a metric pass; the
constants ledger of the spec plus recorded smallest-fillings sufficed
to produce all of the above. Where behavior was bad, it was captured
(Section 3), not tuned away.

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
metrics.md sec 2(4); round6-audit-mechanism.md items 3-4].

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
criterion at this scale. The birth MECHANISM is not defective in
general -- the prototype (Section 4, item F1) proved the comparison
machinery can acquire day/night within ~300 ticks when shared evidence
cancels -- but the theory as written gives context birth no route
around the shared-evidence wall and no scene-level discriminating term.

### 3.2 Context consolidation absent: the other face of the same gap

The spec itself declares Contexts "currently have no merge machinery"
(spec Section 13 open item). Round 6 measured what that costs, and it
is TWO-FACED depending on world character:

- GC (returning member sets): contexts spawn indefinitely -- 33-44
  contexts for 4 situation types at 20k-50k; birth windows do NOT fall
  (s4 per-5k births [11,3,1,5,0,6,1,0,4,2] out to 50k); zero merges;
  re-match consistency falls to 0.176-0.56.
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
merge backstop; it is prototype-side evidence that birth machinery
without consolidation machinery is unstable, i.e. the two must be
ruled on together.)

### 3.3 The reserved-mass / prior family

The construction that fills ruling #12's reserved comparison (decayed
Good-Turing novelty mass; tempered, floored, per-Context-localized
incumbent priors) produced a family of related pathologies:

(a) RE-ENCOUNTER RECALL (round-5 finding, D3; round-6 revision below).
    In the mule absence gym at 1500 ticks, a returning, well-known
    individual LOST the match to novelty -- a fresh Concept per
    re-encounter -- because after ~100 attendance events of absence the
    floored prior sat below the novelty bid. This collides with the
    tex's forgetting commitment (decay reduces EFFECTIVE evidence, raw
    counts and learned means never decay -- savings on re-encounter is
    the point). The 20k run softened the picture: the catastrophic
    regime did NOT reproduce (novelty on only 7/155 re-encounters, all
    in one 1.8k-tick burst), and the round-6 decomposition shows the
    surviving failure has a DIFFERENT dominant term -- see (b). The
    original prior-starvation framing of author decision D3 should be
    revisited with the round-6 numbers.

(b) THE MULTIPLICITY-LADDER CHARGE ON POOLED CONCEPTS (round-6
    decomposition; T-5). An instrumented replay of the mule run,
    decision-identical to the headline, decomposed every one of the 7
    re-encounter novelty wins. The incumbent's prior was HEALTHY in
    all 7 (-2.6 to -4.0 nats; no localization horizon in this run).
    The dominant term is the spec 4.3 count-ladder: when a Concept
    serves all six gliders, its expected-multiplicity criteriality
    saturates (~0.996), and a LONE returning instance pays -4.9 to
    -6.3 nats for the absent co-instances -- while well-ordered group
    re-encounters earn +1.8 to +6.0 from the same term. A +/-6-nat
    swing keyed to anchoring order and attendance composition, plus
    per-tick ambiguity likelihood, plus loss of the tracking
    continuation, plus a transient novelty-prior ratchet (p_new rising
    2e-4 -> 0.01 as the first wins mint structures and halve the next
    win's bar). Proof the wins are assignment churn, not discovery:
    4 of the 7 newborns were merged BACK into the incumbent by the
    near-spawn merge test THE SAME TICK they were born, with evidence
    ratios far below the merge dead zone -- the argmax and the merge
    test disagree about the same structures at the same tick, and the
    disagreement lives entirely in the prior/ladder terms
    [round6-audit-mechanism.md item 5].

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
    on the pre-remediation build; magnitude on the final build not
    re-measured (the round-6 OW runs truncated first) -- carried as
    conditional.

(e) LOCALIZATION HORIZON. Per-Context prior masses decay on the shared
    global attendance clock, so a Context inactive for ~100 events
    loses ALL its local mass -- cross-tenure in-context recall is
    unprotected as written. (Round 6 note: in the single-context mule
    run this never bites; it remains a real property of the
    construction for multi-context worlds.)

### 3.4 Ruling-#13 certification: NOT CERTIFIED and NOT REFUTED --
### the behavior-only bifurcation path is structurally unreachable as
### written

The certification scenario (a stable pooled Concept whose hidden
behavioral split only the identity monitors can find) could not be
tested, for two independent structural reasons, both measured:

(i) THE PREMISE NEVER FORMS. As-written acquisition individuates
    simultaneous same-kind first encounters (MI: 8 novelty wins at
    tick 1, one per individual; concepts map 1:1 onto individuals with
    ~20k commits each), and the record-based merge comparison then
    REFUSES pooling forever (zero cross-individual merges in 40k
    combined ticks; the 2.5-5 sigma per-individual appearance offsets
    are resolvable by the retained instance records). In the absence
    variant the same holds via 3-4 duplicate Concepts per individual.
    With the abstraction tier out of scope (author ruling), NOTHING
    above the individual exists to pool into. So no pooled parent, so
    nothing for behavioral bifurcation to split [R6-MI-4(a),(b);
    round6-audit-mechanism.md item 2(a)].

(ii) THE MONITOR EVIDENCE CHANNEL STARVES UNDER PERSISTENT TRACKING.
    Monitors accumulate 3-7 deduplicated events per chain REGARDLESS
    of chain length (median 739-commit chains carry the same 7 events
    as 3-commit chains; 0.0065 events/commit), because the
    per-encounter dedup keys are spent at the chain's first tick and
    the encounter never ends in an always-in-view world. Max evidence
    ever reached on a split-kind chain: +4.5 nats vs the 6.91
    boundary (one +7.8 intra-tick transient was pulled back by
    same-tick appearance evidence before the end-of-tick boundary
    check). ZERO monitor fires / re-arbitrations / bifurcations in
    40,000 combined MI ticks while the gym supplies ~0.5-1.6 nats per
    tick of sub-kind signal. The spec ITSELF flags the encounter
    boundary as an open item; immortal in-view tracking is exactly
    where that open item bites [R6-MI-4(c),(d)].

IMPORTANT CAVEAT (honesty item): the audit found that the
implementation never wired BEHAVIORAL (transform-outcome) evidence
into the identity monitors at all -- only feature/absence evidence
flows (BUG-14, an implementation gap violating spec 6.1 R4(b) and
7.3(b) and ruling #13's own evidence definition). The non-pooling
finding (i) stands independently, and the dedup-freeze mechanism of
(ii) would also cap behavioral events; but no "the monitor channel
fails" verdict is final until BUG-14 is fixed and the mule gyms
re-run. Also noted: all MI bindings were CORRECT, so zero fires is
simultaneously the benign outcome; the structural finding is that the
channel CANNOT accumulate, independent of binding correctness.

### 3.5 Unbounded structure growth: the two consolidation gaps beyond
### contexts

(a) TRANSFORM RIVAL ACCUMULATION (T-1, new in round 6). The spec
    acquires the observed transform alongside at every failed channel
    resolution, and nothing ever merges or retires transforms. On a
    wide-unimodal channel this runs forever: the mule run accumulated
    39,704 transforms on ~11 live Concepts (12,545 on one Concept),
    acquiring ~2 per tick FLAT to the end; MI 29,454; GC s1 8,642 with
    the rate RISING. Cost is superlinear in run length: uncontended
    throughput fell 32.7 -> 9.3 ticks/s by tick 8k (learner-internal,
    measured on an idle box), and every transform-scanning path pays
    it. This is the transform-tier sibling of the context tier's
    missing consolidation machinery [round6-audit-mechanism.md T-1,
    AN-1].

(b) MATCHING COST IN RESAMPLING WORLDS (A-6). In OW, where new
    individuals arrive forever and kind recovery belongs to the
    out-of-scope abstraction tier, nothing bounds the number of live
    Concepts: candidates scored per commit grew 41 -> 422 and 56 ->
    493 (linear in live Concepts, 414-496 at truncation), throughput
    fell below 1 tick/s, and NO OW run finished 20k ticks inside the
    3-hour cap -- the mission's "matching cost explodes" failure face,
    scoped to this world class (GC candidates stay flat at 13-18
    through 50k). Matching MECHANICS are not disproven here;
    matching-AT-SCALE is unproven because the theory as written gives
    it no sublinear path and no abstraction tier was in scope.

### 3.6 Smaller captured items

- Kind-level clustering is seed-fragile: GC beats appearance k-means
  3/4 seeds (3.1); and NO GC seed passes all seven pre-registered
  verdict clauses -- each seed fails a DIFFERENT one (s1 the
  context-fire clause, s2 prediction regression + context growth, s3
  the k-means baseline, s4 none formally but carries rising context
  fires and a wall-cost anomaly). The honest headline is: concept
  spine and prediction robust in ALL seeds; context tier failing in
  ALL seeds; kind-level baseline marginal.
- GC s4 wall-clock cost grew ~quadratically (194 -> 2 ticks/s over 50k)
  with FLAT matching candidates -- correlated with cumulative
  structure (timeline, relationship nodes, per-context sub-ledgers,
  20k transforms) but confounded by box contention; attribution
  implementation-vs-architecture is UNRESOLVED and must not be quoted
  as an architecture defect without a clean-box rerun [TF-7].
- Open implementation items at close of round 6 (fix-first rule):
  BUG-14 (above); BUG-15 (merge events from two routes log zeroed
  diagnostics -- logging only); BUG-16 (a replay-probe hash-seed
  nuance; caused last-ulp float noise in one instrument, zero
  decisions affected); AN-1 (the unusability verdict clause reads
  candidate counts and fire rates but no structure-mass or wall-cost
  term, so it passed runs whose transform registries were exploding --
  an instrument blind spot, not a learner defect).

--------------------------------------------------------------------------
## 4. Follow-up items for the theory (numbered, for rulings)
--------------------------------------------------------------------------

Items F1-F9. Where a prototype exists it is marked PROTOTYPE NOTE and
must be read as an EXPERIMENT INVENTION THAT DEMONSTRATED SUFFICIENCY
-- evidence that a mechanism of that shape can work, never as theory
already made. D1-D4 refer to author-decision-sheet.md, which remains
the blocking sheet for further large runs.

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

F4. WHAT DOES LONG ABSENCE DO TO RECALLABILITY, AND WHAT DOES
    MULTIPLICITY CHARGE A LONE RETURNEE? (3.3(a),(b); author decision
    D3, WITH REVISION)
    Question, two parts now: (a) D3 as posed -- should the incumbent
    prior be floored in undecayed raw evidence, and/or should the
    bounded-prior-advantage invariant (likelihood dominates priors) be
    restored over localization? (b) NEW from round 6: is the spec 4.3
    count-ladder meant to charge a lone re-encountered instance -5 to
    -6 nats for the absence of its usual companions -- i.e. should
    multiplicity evidence be conditioned on attendance composition, or
    bounded like priors? The round-6 decomposition shows (b), not (a),
    is the dominant term in the surviving re-encounter churn, with a
    +/-6-nat swing by anchoring order; the same-tick birth-then-merge-
    back pairs prove the churn is assignment error, not discovery.
    Evidence: 3.3(a),(b) chains; per-win decomposition table in
    audits/round6-audit-mechanism.md item 5.

F5. WHEN DO TWO STRUCTURES FOR ONE KIND POOL? (3.4(i))
    Question: simultaneous same-kind first encounters individuate
    (each wins novelty in the same snapshot), and the retained-record
    merge comparison then correctly refuses to pool resolvable
    individuals -- forever. Is per-individual granularity the INTENDED
    resting state of the concept tier (with pooling deferred entirely
    to abstraction), or does the theory want a pooling route at the
    concept tier? This interlocks with the F2-closure ruling (kind
    acquisition = abstraction, out of experiment scope) and with A-6:
    if pooling is abstraction's job, then ruling-#13 certification and
    resampling-world cost (F8) both WAIT on the abstraction tier.
    Evidence: MI 8 concepts = 8 individuals, zero cross-individual
    merges in 40k ticks; mule 3.08 live concepts per individual.

F6. WHAT IS AN ENCOUNTER BOUNDARY, AND WHAT MAY A MONITOR ACCUMULATE?
    (3.4(ii))
    Question: ruling #13 says monitors ACCUMULATE across observations;
    the spec's per-encounter dedup (one event per evidence type per
    encounter) makes accumulation structurally impossible when the
    encounter never ends. The spec flags the encounter boundary as
    open -- that open item is load-bearing. What defines an encounter
    for an always-in-view instance, and does repeated CONSISTENT
    misprediction of one channel re-arm evidence within an encounter
    (e.g. on outcome change, on time, on independence criteria)?
    Evidence: 3.4(ii) -- 7 events per chain regardless of length; the
    +7.8-nat single-event transient proving the species is sharp
    while the supply is starved. NOTE: gated on the BUG-14 fix +
    re-run; the behavioral-evidence feed must exist before this is
    judged.

F7. WHAT CONSOLIDATES TRANSFORMS? (3.5(a))
    Question: does the transform tier get merge/retirement machinery
    (it is the same missing-mechanism family as F2), or a
    representation for wide/ambiguous channels that does not mint a
    rival per failed resolution?
    Evidence: 39,704 transforms / ~2 per tick flat / superlinear cost
    (3.5(a)). No prototype exists; captured only.

F8. WHAT BOUNDS MATCHING COST IN RESAMPLING WORLDS? (3.5(b), A-6)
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
    audits/tex-gate-round6-pass1.md section 4; the three that matter
    most: (a) the reserved-mass prior construction (Good-Turing
    novelty mass + tempered floored usage priors + per-context
    localization) -- F3/F4 would amend it; (b) the merge apparatus
    (evidence-ratio tests, per-pair hysteresis dead zones derived from
    the novelty prior, near-spawn absorption) -- absent from the tex
    entirely, F2 would shape it; (c) the monitor fillings
    (accumulation form, boundary alpha, challenger mixture, dedup
    keys) -- F6 would amend them. Minors: count ladders as
    multiplicity-only evidence, successor-transition smoothing
    reading, prediction fallback rungs (world-prior, persistence),
    retained-instance representation (FIFO-64 records), and the
    raw-vs-normalized challenger-mixture-mass spec reading flagged in
    round 3. Scene-level context channels sit in F1 (prototype-only
    this round).

--------------------------------------------------------------------------
## 5. What the experiment deliberately did not test, and why
--------------------------------------------------------------------------

- SUBLINEAR RETRIEVAL. The build matches by scoring every candidate
  (linear scan) because the spec's retrieval story was not the object
  under test; all cost findings (3.5(b)) are therefore about the
  as-written scan, and any future sublinear index would change the
  cost -- not the correctness -- results.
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
  recorded filling and run-owner choice, R1-* through R6-*, ~5150
  lines); integration-log.md.
- Author decision material: author-decision-sheet.md (D1-D4, in theory
  vocabulary; v1-terse variant alongside). Round 6 requires one
  revision to D3 (Section 4, F4).
- Audits (adversarial, per round): audits/ -- round 1 (audit-
  mechanism/-metrics/-validity.md, tex-fidelity-audit.md), round 2-3
  (round{2,3}-audit-*.md + round3-addendum), tex gates
  (tex-gate-round5-pass1/2.md, tex-gate-round6-pass1.md -- the
  round-6 gate contains the active-fillings waiver table), round 6
  (round6-audit-mechanism.md, round6-audit-metrics.md -- the two
  documents this report leans on most).
- Runs: runs/<run-id>/ with events.jsonl, metrics.jsonl, truth.jsonl,
  timing.jsonl, ontology.json, config.json, report.md. Round-6
  headline runs: r6-gridcreatures-s{1,2,4}, gridcreatures-s3-t20000-
  20260802-094502, r6-objectworld-s{1,2,3} (all three truncated at the
  3-hour cap -- itself a finding), mule-insight-s1-t20000-20260802-
  094516, r6-mi-20k-s2 (+ traced twin r6-mi-20k-s2-trace),
  r6-mule-20k-s1. Instrumented replays: runs/r6-mi-wealth-replay-s1
  (per-event monitor wealth), runs/r6a-mule-decomp-replay (per-
  candidate match decomposition; decomp-analysis.out is the archived
  table behind F4). Earlier-round runs remain for history; note that
  every reserved-mass-derived number from before the round-5 ledger
  remediation is quarantined as biased evidence.
- Human-readable traces for the author: runs/trace-gridcreatures-s1,
  trace-gridcreatures-s7, trace-objectworld-s5, trace-mule-insight-s1
  (each trace.txt + TRACE-README.txt: ground truth marked [TRUTH --
  hidden from learner], the learner's view, every match/prediction/
  birth event, and an ontology snapshot every 50 ticks).
- Probes: tmp_*.py in the experiment root (read-only extraction and
  audit probes; file names cited in the audits).
- Gyms and learner: src/ (gyms/gridcreatures.py, objectworld.py,
  mule.py, mule_insight.py; learner and mechanism modules; analysis
  and harness). Gym design docs and the blind-design proposals:
  proposals/ (gym-*.md, f1-*.md + f1-evaluation.md, f2-*.md retained
  as theory-side material).

--------------------------------------------------------------------------
## 7. One-paragraph bottom line
--------------------------------------------------------------------------

The concept spine of the theory works as written: from an empty
ontology, comparison-born Concepts stabilize at near-kind granularity
in persistent-individual worlds, novelty stays acquirable, duplicates
merge away, and (Concept, Context)-keyed bold prediction beats
persistence everywhere measured, over 20k-50k ticks, with no tuned
thresholds. The theory as written fails in one deep place and thins
out in two adjacent ones: the CONTEXT tier cannot be born past shared
evidence, cannot consolidate, and measurably costs 0.17-0.31 night-
motion prediction success (its own success criterion); the RESERVED-
MASS/prior/absence family misprices structures that are not currently
being looked at (with the round-6 revision that the multiplicity
ladder, not prior decay, drives the surviving re-encounter churn); and
NOTHING CONSOLIDATES unbounded growth in transforms, contexts, or
resampling-world concepts -- the missing-consolidation family. The
ruling-#13 certification of behavior-only bifurcation was neither
achieved nor refuted: its premise (a pooled kind) never forms as
written, and its evidence channel cannot accumulate under persistent
tracking -- with one implementation gap (BUG-14) still to fix before
the monitor-channel half of that sentence is final. Nine numbered
follow-up items (Section 4) carry these to rulings; the prototype
mechanisms from rounds 3-5 stand as sufficiency evidence for F1/F2,
not as theory.
