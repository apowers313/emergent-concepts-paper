# Tex-Fidelity Audit: gym-experiment implementation vs emergent-concepts.tex

Date: 2026-08-01. Read-only audit; no source files modified.
Sources: emergent-concepts.tex (l.186-378 knitting/matching/acquisition,
l.343-369 probabilistic edges, l.590-633 prediction); research/author-rulings.md
(esp. #2, #5, #9, #10, #11, #12, #13); tmp/gym-experiment/src/ (all files at
mtimes 2026-08-01 09:05-09:10, i.e. the round-4 state; nothing looked
half-edited -- graph/contexts/learner/merge are mutually consistent on the
round-4 BUG-11 fix and context-merge backstop); tmp/matching-clean-room/
architecture-spec.md sections 1 and 4; registry.md; implementation-choices.md.
Run artifacts: r3-gc-20k-s3, r3-gc-50k-s4, r3-ow-20k-s2/s3 (newest COMPLETE
round-3 runs with ontology.json), plus r4-gc-3k-s1 and r4-ow-3k-s9 (3k-tick
round-4 smoke runs with the context-merge backstop; used as directional
evidence only).

Terminology note: "spec" below = tmp/matching-clean-room/architecture-spec.md,
which the implementation follows; the spec itself flags its extensions as
AUTHOR-RULING-REQUIRED (spec 1.2). The tex + author rulings remain the source
of truth (CLAUDE.md hierarchy).

--------------------------------------------------------------------------
## Q-A. Primitive mapping table
--------------------------------------------------------------------------

| Tex primitive | Implementation | Status | Where |
|---|---|---|---|
| Feature (atomic node, tex l.194) | FeatureMap entry (type -> (present, value)); per-TYPE Background node B_f (q_f Beta + Uniform base measure) | RESTRUCTURED | graph.py:7-9; background.py:1-60 |
| FeatureGroup = concept instance (tex l.196-198) | LearnerToken (arrival) -> Track (live tracked chain) -> InstanceRecord (retained, FIFO cap 64) | RESTRUCTURED (behavior preserved) | interfaces.py (LearnerToken, Track); graph.py:58-70 |
| Concept (tex l.385, l.593) | Concept dataclass: feature_edges (ValueEdges by type), transforms keyed (context_id, transform_type), instances, plus extras (W_C, pair_wealth, provenance, alias_of) | SAME + extras | graph.py:86-108 |
| Context (tex l.216-252, fig:context) | ContextNode: member_ladders (per-concept BetaCount ladders), relation_edges (pooled ValueEdges keyed (cid_a, cid_b, rtype)), successors, significance, scene_edges/scene_delta_edges, provenance, alias_of | RESTRUCTURED + extras | graph.py:111-145 |
| ContextRelationship / Relationship node (tex l.351-352, ruling #11) | NO first-class node; flattened into ContextNode.relation_edges dict entries + member_ladders | FLATTENED (see below) | graph.py:136-137; contexts.py:10-17 |
| Transform, keyed (Concept, Context) (tex l.259, l.350) | Transform dataclass: presence Beta + per-channel NGSummary, stored in Concept.transforms[(context_id, ttype)] | SAME keying; per-instance FG->Transform->FG edges collapsed to type level | graph.py:73-84; prediction.py |
| Episodic Timeline (tex l.254-341) | ContextNode.successors: dict[(action_label, successor_ctx_id) -> BetaCount] | RESTRUCTURED/AGGREGATED (see below) | graph.py:121-122, 138; learner.py:817-825 |
| PresenceEdge Beta, criteriality a/(a+b), 1-p occlusion (tex l.358-360) | BetaCount; counts include innate Beta(1,1); crit and absent term 1-crit used exactly as tex | SAME | edges.py (BetaCount); matching.py:81-108 |
| ValueEdge Normal-Gamma (mu,kappa,alpha,beta), tex update (l.362-369, l.390-392) | NGSummary with the verbatim tex update PLUS beta floor (beta >= alpha*sigma_f^2) and Student-t predictive; ValueEdge also carries provenance weight w_e | SAME math + 2 extensions (floor, w_e) | edges.py header |
| Valence (tex l.461-466; rulings #3, #6) | scene.valence -> ContextNode.significance (sculpted ValueEdge; contexts only) + log(1+|v|/v0) boost on novelty weight and monitor boundaries (acquisition-side only) | SAME semantics | learner.py:1077-1099; matching.py:236-241; contexts.py:341-343 |
| Matching (tex l.371-378) | matching.py Matcher (token argmax) + contexts.py ContextMatcher (context argmax) | SAME intent; full scan replaces spreading-activation retrieval (declared, IC-5) | matching.py:26-31, 204-209 |
| Acquisition (tex l.381-385; ruling #12) | Reserved novelty hypothesis in every argmax (Good-Turing p_new); escape-locus smallest-structure-first ladder; birth = winning hypothesis's posterior | SAME principle (ruling #12); the "how mass is set" open point filled by E4 Good-Turing | matching.py:236-241; acquisition.py header; graph.py:162-448 |
| Prediction (tex l.590-633) | Predictor: bold argmax over (C,K)-keyed transforms + six-rung fallback ending in persistence; resolution feeds monitors + escape locus | SAME core; fallback ladder is an extension | prediction.py header |

### FeatureGroups as concept instances

Yes, with a representation change. A FeatureGroup arrives as a LearnerToken
(features bound at one locus), is bound to a Track (the tracked chain -- the
tex's "same feature group across successive Contexts", l.257), and is retained
on the Concept as an InstanceRecord (tick, chain_id, features,
transform_outcomes) -- graph.py:58-70. Multiplicity works as the tex's marbles
note (l.198) requires: several simultaneous tokens can bind to the same
Concept via distinct tracks, and context count ladders (E5) score the
multiplicity. Deviations: (a) instances are capped FIFO at 64 per concept
(IC-7) -- the tex has no cap; (b) the tex's Concept -dashrightarrow->
FeatureGroup PresenceEdge (l.348) and FeatureGroup ~> Feature ValueEdges
(l.349) are not stored as edges; the record stores the raw FeatureMap, and the
concept-level ValueEdges carry the distributional content. Prediction-relevant
behavior (instance-level monitors, instance-record seeding of bifurcations,
per-instance transform outcomes) matches the tex role.

### Ruling #11 (Relationship nodes): FLATTENED -- exact accounting

Ruling #11: no direct Concept-Context membership edge; the Context aggregates
first-class Relationship nodes (Beta presence on the aggregation, NG value law
on the Relationship, arguments referenced); membership DERIVED (a concept
participates iff some aggregated relation involves it); a missing participant
priced through its relations' absence terms (1 - p_r).

What the implementation has:
- relation_edges: dict[(concept_a, concept_b, relation_type) -> ValueEdge]
  directly on ContextNode (graph.py:137). Each entry carries exactly the
  ruling's Relationship content -- NG value law + presence Beta -- and its key
  references the argument Concepts. But it is a pooled per-concept-PAIR edge
  (spec E6), not a node, and same-concept instance pairs pool into one edge.
- member_ladders: dict[concept_id -> list[BetaCount]] directly on ContextNode
  (graph.py:136) -- spec E5 count ladders. Spec 4.3 states plainly "A 1-rung
  ladder is exactly the tex's current membership edge". This IS a direct
  per-concept membership structure on the Context.

Preserved from ruling #11:
- Context matching includes relation presence AND value (contexts.py:139-183:
  Student-t value ratio for measured relations; exact absent term when both
  endpoint concepts are present but the relation is unmeasured).
- The relation value law is Normal-Gamma and lives with the relation state.
- Expected-but-absent never disqualifies (bounded absent terms everywhere).
- No membership edge in the OLD tex l.384 sense (a single Concept ->
  Context Beta independent of relations) -- the ladder is at least framed as
  the criteriality on the aggregation (contexts.py:10-17).

Lost / changed vs ruling #11 (the honest list):
1. Membership is NOT derived from relations. It is primary state (the
   ladders), sculpted directly per snapshot (learner.py:956-989), and the
   dominant membership evidence in the argmax is the ladder term w_count
   (contexts.py:114-132), not relation terms.
2. A missing participant is priced through the LADDER's absence term
   (1 - theta_1, contexts.py:129-131) -- membership pricing -- not through its
   relations' (1 - p_r). Relation edges with a missing endpoint are declared
   "unscorable" and skipped entirely (contexts.py:181-183 scores the absent
   term only when BOTH endpoints are present). This is the direct inversion of
   the ruling's derived-membership pricing.
3. There is no shared, addressable Relationship NODE: relation state is
   context-local dict entries; nothing else in the graph can reference "the
   cat-near-dog relation" as a node (relevant later for relation reification,
   tex l.576).
4. The docstrings (graph.py:16-19, contexts.py:10-17) present this as
   ruling-#11-compliant. That claim is only partially true; the flattening
   itself and item 1-2 are author-facing deviations, not settled compliance.

### Episodic timeline: aggregated, not a record

The tex (l.254-341) draws an ongoing before/after chain of Context
activations with Transforms between FeatureGroups. Ruling #10 confirms the
episodic record is "that ordering plus the transforms" over re-matched shared
Contexts. The implementation keeps only AGGREGATED transition statistics:
successors[(action, next_ctx)] Beta counts (learner.py:817-825) plus
(C,K)-keyed transforms. There is no stored ordered episodic trace inside the
learner (events.jsonl is harness instrumentation, not graph state). So
one-step transition structure and transform content exist, but reconstruction
of "what happened" as a sequence -- which the tex says the timeline is FOR
(l.255: "a recording of what has happened"; simulation "play through temporal
links", l.644-647) -- is not represented. Consistent with the prediction
mission; a gap against the tex's episodic-memory/simulation commitments.

### Extra structures not in the tex, classified

(i) = spec-sanctioned extension awaiting author ruling (spec 1.2 marks each
AUTHOR-RULING-REQUIRED; several also in the f1-evaluation.md asks);
(ii) = experiment-only instrumentation; (iii) = unsanctioned drift.

- Background nodes B_f (presence Beta q_f + never-sculpted Uniform base
  measure), scene-level backgrounds q_sf/q_sdf, per-concept snapshot
  background q_C, base duplication ladder q_j: (i) -- spec E1. background.py.
- Background pair counters B_fg + correlation weights w_f(G): (i) -- spec E2.
- Provenance weight w_e per edge + confirmation ledgers pi_f, active
  threshold w_e >= 1/2: (i) -- spec E3. edges.py.
- AttendanceLedger (Good-Turing p_new, tempered floored priors, per-context
  sub-ledgers with hierarchical smoothing, decay clock): (i) -- spec E4. This
  is the implementation's filling of ruling #12's deliberately-open "how the
  reserved mass is set"; the localized-prior FORM (graph.py:351-375) is
  additionally flagged AUTHOR-FACING in registry.md (absorption complex,
  localization horizon). graph.py:162-558.
- Count ladders (member_ladders): (i) -- spec E5/4.3, explicitly
  AUTHOR-RULING-REQUIRED ("multiset membership is beyond the tex's Beta
  machinery and needs a ruling").
- Pooled per-pair relation edges: (i) -- spec E6/4.3, same flag.
- Journal (deferred generality commit, invertible sculpts, commit gating):
  (i) -- spec E7; the spec itself notes it deviates from the tex's "sculpt on
  every successful match" in retraction bookkeeping and needs a ruling.
- Identity monitors (e-process wealth, frozen null, prequential shadow,
  challenger mixture) + rearbitration + ConceptRollup W_C: (i) -- ruling #13
  sanctions instance-attached accumulating monitors in principle and leaves
  the mechanism open; the e-process/shadow/mixture and the rollup (a
  concept-level aggregate, explicitly an open question in #13) fill the open
  parts. monitors.py.
- Context-tier detector (ContextMonitor: frozen null, shadow context,
  successor rivals): (i) -- F1-A round 3; f1-evaluation.md author asks
  (ii)/(iii)/(iv). contexts.py:756-920.
- scene_edges / scene_delta_edges on ContextNode (per-feature-TYPE pooled
  scene reading + delta ValueEdges): (i) -- f1-evaluation ask (i), recorded
  IC-F1-2. NOTE for the author: this is a genuinely NEW edge species
  (Context ~> scene-feature-type) absent from the tex l.346-356 inventory; it
  is keyed by type, never by concept, so it does not reintroduce the
  membership edge ruling #11 removed -- but it lets Contexts carry direct
  perceptual evidence not mediated by Relationships, which the fig:context
  structure does not license. Round-2/3 evidence says relation-only context
  scoring could NOT separate day/night regimes; this is empirical feedback ON
  the tex's context inventory, and needs an explicit ruling either way.
- Merge machinery (Lambda split-vs-pooled tests, PairHysteresis eta,
  near-spawn tests, alias_of, provenance tags, fresh-evidence rule) and the
  round-4 context-merge backstop: (i) -- spec 8.3 / E8; IC-F1-20(v). The tex
  has no merge mechanism at all.
- Attendance ledgers' per-context sub-ledgers and localized priors (BUG-6):
  (i), with the specific FORM flagged author-facing (registry round-3).
- Full-scan candidate retrieval (IC-5), harness/gym/truth/events/analysis
  files, TickSummary, n_candidates_scored, dump(): (ii) -- instrumentation /
  declared reference stand-ins; sublinearity out of scope.
- Episode commit cap (500-tick safety valve), m_att attention bound, FIFO
  instance cap 64, G=1 track gap: (ii)/(i) -- constants recorded in IC ledger.
- (iii) candidates -- nothing wholly unsanctioned was found, but two items sit
  closest to drift and should be surfaced rather than assumed covered:
  (a) the ruling-#11 flattening items 1-2 above (membership primary, missing
  participants priced via ladders not relations), which the docstrings
  over-claim as compliant; (b) prediction fallback rungs L1-L6 including a
  sculpted WORLD_PRIOR transform type and a persistence transform -- useful
  scaffolding with no tex basis (prediction.py header), though threshold-free
  and evidence-gated as the spec requires.

### Mereology (ruling #2)

ABSENT everywhere. Ruling #2 places part-whole in Context.relations ("part
of, connected to, separate from"); the tex l.217 lists mereotopological
relation types. The gyms' relation registries emit only geometric relations
-- GridCreatures: dist, head_x, head_y, ddist (gridcreatures.py:600); ObjectWorld
similar -- so no part-of/connected-to relation ever enters the graph, and no
PartEdge or part-concept exists. Additive reification (tex l.456-458), which
would create part-whole from co-transforming bundles, is NOT implemented:
Concept.pair_wealth accumulators exist (graph.py:107) but nothing accrues
them (only merge.py:387-388 transfers them); prediction.py L4 is declared
"structurally empty until reification exists" (IC-13). So mereology is
doubly absent: no input relations, no reification mechanism.

### Is-a hierarchy / structural inheritance (ruling #5)

ABSENT, by author scope ruling (registry F2, 2026-08-01: kind acquisition is
part of abstraction, out of experiment scope). What exists: bifurcated/split
concepts carry provenance_counterpart tags but NO parent link (matching the
recorded open question in author-rulings.md); merge produces alias_of
pointers, which are identity-collapse bookkeeping, not is-a; no inheritance
lookup exists anywhere in matching or prediction (prediction L4 empty).
Registry A-6 records the consequence: in individual-resampling worlds,
concept count grows with individuals since nothing abstracts them.

--------------------------------------------------------------------------
## Q-B. Bottom-up recognition (tex l.371-378, ruling #9)
--------------------------------------------------------------------------

VERDICT: CONSISTENT (scoring and priority structure), with one declared
substitution and one caveat.

Traced path (learner.py:192-265 -> matching.py:112-244):
1. Candidate generation: fast-path candidates = active context's expected
   members + episodic successors' members (learner.py:426-450), scored FIRST
   but explicitly "proposed, never filtering" (matching.py:203-206); then the
   reference FULL SCAN over all live concepts ALWAYS runs (matching.py:207-209
   "the slow path ALWAYS runs; exactness admits no exception"). The full scan
   is the declared stand-in (IC-5) for the tex's bottom-up spreading
   activation / the spec 3.4 feature-driven positive-set index, which is
   proven decision-identical ("changes WHO is examined, never WHAT wins").
   So retrieval is not literally spreading activation, but the DECISION is
   the one feature-driven activation would produce.
2. Scoring: the dominant likelihood term is the feature-driven symmetric LLR
   (matching.py:81-108) -- present features score G_e against per-type
   background rates, expected-but-absent features score bounded occlusion
   terms 1 - a/(a+b), exactly tex l.360 and fig:edge-anatomy. Context
   contributes only bounded ADDITIVE terms: priming log(crit(K->C)/q_C)
   (matching.py:248-258, zero if no ladder), count-ladder delta, and relation
   terms against anchored tokens. None is a gate; a concept outside the
   active context's ladders simply receives zero context terms and competes
   on features + prior alone. Context therefore primes and never vetoes.
3. The bottom-up path is always available: every live concept is scored every
   token, and the reserved novelty hypothesis (ruling #12) is always in the
   same comparison (matching.py:236-241).

Caveat (author-facing, registry round-3): with an active context the
ASSIGNMENT PRIOR is context-localized (BUG-6 fix; matching.py:142-160,
graph.py:351-375). This is priming through the prior rather than the
likelihood, is smoothed so out-of-context concepts fall back to their global
share (never -inf), and empirically cured the OW churn treadmill -- but the
round-3 "absorption complex" shows the localized prior can be strong enough
to outweigh moderate feature deficits (wrong-kind commits rising to ~29%
late in OW). That is priming that sometimes overpowers feature evidence in
degraded-view conditions -- not a veto, but stronger context influence than
the tex's "context narrows the search" language suggests. Worth an explicit
ruling on how strong context priming may be.

--------------------------------------------------------------------------
## Q-C. Context cardinality (the author's key question)
--------------------------------------------------------------------------

What a context IS operationally in each gym:

- GridCreatures: ONE persistent world (same individuals all run) cycling
  day/night phases over a meadow/rockfield map; truth labels = 4 phase x zone
  types (day-meadow, night-meadow, night-rockfield, day-rockfield). Because
  the world persists, the recurring TRUE CONFIGURATIONS essentially coincide
  with the 4 labels (the same "kitchen" revisited) -- GC's type-based scoring
  is therefore approximately in-scope under ruling #10.
- ObjectWorld: episodic; SCENE_CUT every ~100 ticks resamples a situation
  TYPE (6 types: rock-garden, meadow, pond, hatchery, storm-field,
  night-glade) with FRESH individuals each episode. Under ruling #10 each
  episode is a genuinely new specific configuration; the 6 types are
  situation-KINDS, which form by the out-of-scope abstraction tier. OW's
  type-based context scoring is therefore MIS-SCOPED, exactly as kind-ARI was
  for concepts (registry F2 closure already re-scoped the concept-side
  verdicts this way; the context side needs the same re-scope).

Numbers (probe method: ontology.json live contexts; events.jsonl
context_acquired/context_matched per half; near-duplicate = live context
pairs with member-set Jaccard >= 0.5 AND scene-light mu within 0.15;
re-match consistency = per-tick committed context vs truth label):

GridCreatures:
- r3-gc-20k-s3: 5 contexts for 4 recurring configurations; 4 acquired in the
  first half, 1 in the second (bounded growth); commit mass concentrated
  (top-5 = 100%, 4 contexts >= 1% share); day/night separated (day-meadow
  75% on ctx 2; night labels 59-61% on ctx 3 + 38% on ctx 1); modal-label
  purity 0.773; 2 near-dup pairs.
- r3-gc-50k-s4: 15 contexts, ALL acquired in the first 25k ticks, ZERO in
  the second 25k -- the growth-stops-when-configurations-stop-being-novel
  signature; commit top-5 = 95%, only 6 contexts >= 1% share; day/night
  separated (day 79% on ctx 5; night 49-67% on ctx 14 + ctx 10); purity
  0.861. Fringe: 6/15 live contexts never re-matched after birth (dead
  spawns; no merge machinery in round 3) and 4 near-dup pairs (8 contexts).
  Note: r3 events contain BUG-11 phantom context ids (5 committed ids are
  not real context nodes), consistent with the registry's bug attribution.
- r4-gc-3k-s1 (context-merge backstop active, 3k smoke): 13 born, 11 merged
  away, 2 live -- the backstop reclaims duplicates -- BUT one context (id 4)
  now takes 83-98% of ALL FOUR labels and purity falls to 0.704: at smoke
  scale the backstop has over-merged the day/night split back into one
  context. Directional warning, not a verdict (3k ticks, one seed).
- GC split: ~4 legitimately distinct regimes vs ~1-11 near-duplicate/dead
  contexts depending on run; the near-duplicates carry ~0-5% of commit mass.

ObjectWorld:
- r3-ow-20k-s3: 392 contexts; 182 SCENE_CUT episodes -> 2.15 contexts per
  episode. Acquisition does NOT slow (207 first half / 185 second) -- but
  under ruling #10 that is partly EXPECTED: every episode delivers a new
  specific configuration of new individuals, so ~1 context/episode of
  sustained growth is theory-consistent. The churn share is the excess:
  ~210 contexts beyond 1/episode, 335/392 involved in at least one near-dup
  pair, 73/392 never re-matched, per-label contexts_used 51-112 vs ~30
  episodes/label, commit mass diffuse (top-10 = 19.5%). Honest rough split:
  ~180 legitimate distinct configurations vs ~210 near-duplicate /
  detector-churn contexts (~45-55%), with r3 having NO context merge
  machinery to reclaim them. Within-tenure re-match is fine (modal purity
  0.908 -- once committed, a context stays label-consistent).
- r3-ow-20k-s2: same shape (362 contexts / 184 episodes; 296/362 in near-dup
  pairs; purity comparable).
- r4-ow-3k-s9 (backstop, 3k smoke): 41 born, 23 merged, 18 live over 28
  episodes = 0.64 live contexts/episode; commit top-10 = 92%. The backstop
  reclaims the duplicate share at smoke scale.

VERDICT: In GridCreatures the observed pattern IS the theory-expected "few
specific configurations, re-matched" pattern: bounded growth, heavy re-match
concentration, day/night regimes separated (the F1-A detector working), with
a small dead/near-dup fringe that the round-4 merge backstop removes (though
the 3k smoke shows it can currently over-merge the regime split -- needs the
full round-4 matrix). In ObjectWorld the raw count (362-392) is NOT a
re-match failure against the right denominator: measured against specific
configurations (~182 episodes) it is ~2x, i.e. roughly half legitimate
episode-configurations and half genuine near-duplicate churn from detector
births with no absorber; the round-4 backstop is the designed fix and its
smoke run brings the ratio under 1 context/episode.

SCORING MIS-SCOPE: confirmed. The ground-truth context criterion (context
ARI / counts vs situation TYPES) compares contexts to situation-KINDS. Under
ruling #10 kinds form ABOVE specific contexts by abstraction, which the
author has ruled out of experiment scope (F2 closure) -- so the OW context-
count and context-ARI verdicts are mis-scoped exactly the way kind-ARI was
for concepts. (GC escapes this only because its persistent world makes type
and specific configuration coincide.) The in-scope context success criterion
SHOULD be:
1. Re-match consistency: the same true configuration re-activates the same
   Context (GC: label-modal purity / one dominant context per recurring
   regime; OW: within-episode tenure stability, and a re-VISITED
   configuration -- if the gym ever offers one -- re-matching its context).
2. Discrimination: distinct configurations (different relation-value or
   scene regimes, e.g. day vs night over the same participants) get distinct
   Contexts -- the thing round-2 failed and F1-A fixed.
3. Bounded growth: context acquisition tracks the arrival of genuinely novel
   configurations (GC: goes to zero; OW: ~1 per episode) rather than
   exceeding it, with near-duplicates reclaimed by merge.
By that criterion the current state is: GC pass (r3, modulo fringe), OW
roughly half-churn in r3 with the designed fix landing in round 4.

--------------------------------------------------------------------------
## Q-D. Results consistency with the tex story
--------------------------------------------------------------------------

The round-3 evidence is consistent with the tex's bottom-up, feature-driven
story at every layer where the tex makes a commitment: features drive concept
identification (kind-ARI 0.620-0.653 beating appearance k-means for the first
time once the assignment prior was localized -- and note that improvement came
from fixing PRIORS, not from weakening feature evidence); relationships plus
regime evidence drive contexts (day/night contexts born by the detector
within ~300 ticks in all GC seeds; incumbent-wall cancellation confirmed);
transforms keyed to (Concept, Context) drive prediction (channel-matched
prediction beats persistence in all six r3 runs; OW bold share 75-81% at 0.97
success); and monitors reopen identity (OW 160-165 identity fires with first
rollup/splits; context detector fires at W 8.6-10.2 over a 6.91 boundary).
No round-3 result CONTRADICTS a tex commitment outright. Three results
press ON the tex rather than against it: (1) the round-2 context lock showed
that the tex's context inventory (memberships + pairwise relations only,
fig:context) is insufficient to separate same-participant regimes like day
vs night -- the cure required scene-level Context ValueEdges, an edge species
the tex does not have (author ask (i)); (2) OW concept growth tracking
individuals (A-6) confirms the tex's abstraction tier is load-bearing, i.e.
the tex cannot claim bounded concept counts without it; (3) ruling #11's
"membership derived via relations" was not implemented as stated -- the
working system needed explicit membership ladders with membership-side
absence pricing, which is empirical feedback on that ruling's placement
proposal.

--------------------------------------------------------------------------
## Top deviations for the author (before writing the tex sections)
--------------------------------------------------------------------------

1. Ruling #11 is flattened: no first-class Relationship node; membership is
   primary (count ladders), not derived from relations; missing participants
   are priced through ladder absence (1-theta), not relations' (1-p_r).
   Relation presence+value in context matching IS preserved. Decide: ratify
   the flattening (ladder = the aggregation Beta) or require derived
   membership.
2. Contexts carry scene_edges/scene_delta_edges -- a new Context ~>
   scene-feature edge species the tex inventory lacks; empirically REQUIRED
   to separate same-participant regimes (day/night). Needs a tex decision.
3. The episodic timeline is aggregated to successor Beta counts +
   (C,K) transforms; no ordered episodic record exists, so the tex's
   reconstruction/simulation role of the timeline has no implementation
   counterpart.
4. Mereology (ruling #2) and reification are absent (no part-whole relations
   in any gym, pair_wealth accumulators unused); is-a/inheritance absent by
   scope ruling; A-6 shows the missing abstraction tier is what unbounded OW
   concept growth is measuring.
5. Context ground-truth scoring against situation TYPES is mis-scoped under
   ruling #10 (kinds are out-of-scope abstraction); the in-scope criterion is
   re-match consistency + discrimination + bounded growth, under which GC
   passes and OW is ~half legitimate configurations, ~half near-dup churn
   pending the round-4 merge backstop -- whose 3k GC smoke over-merges the
   day/night split (watch item for the round-4 matrix).
6. (Also worth knowing) The whole extension stack the results rest on --
   backgrounds q_f, provenance w_e, attendance ledger p_new (the filled-in
   part of ruling #12), count ladders, pooled relations, journal, e-process
   monitors (the filled-in part of ruling #13), merge machinery -- is graph
   state beyond the tex's current inventory, each flagged in spec 1.2 /
   implementation-choices.md as awaiting an author ruling.
