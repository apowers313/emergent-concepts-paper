# Author Rulings

Running record of theory rulings made by the author in working sessions.
These amend the state doc and all downstream artifacts until the author
folds them into emergent-concepts.tex or a future state-doc revision.
Claude: read this before any theory work; record new rulings here with a
date; never treat a downstream artifact as overriding a ruling.

## 2026-07-15

1. Source of truth is emergent-concepts.tex plus
   research/emergent-concepts-state-v3.8.md, not the .py pseudocode. The
   .py files are illustrative pseudocode, not a reference implementation.
   Design-session changes count only where the author explicitly decided
   them (e.g. D-1 online-only consolidation, D-3 unified spawn rule,
   abandoning significance-driven retention); unilateral changes in
   downstream artifacts do not.
2. Mereology (part-whole structure) is part of the theory. The v9
   pseudocode dropped it (PartEdge removed); that was an error, not a
   decision. Do not propagate the drop. In current pseudocode, part-whole
   lives in Context.relations (part of, connected to, separate from).
3. Significance does not drive retention; that idea was abandoned.
   Significance is a retrieval index plus a stakes multiplier on the
   novelty/spawn boundary only. The .tex Sensory Valence and Retention
   sections (3.8/3.10) still carry the old wording and await the author's
   update.
4. Dirichlet categorical edges are dropped: values are continuous only
   (one probability law, Normal-Gamma); categorical attributes are
   presence-only features.

## 2026-07-16

5. Concepts form an is-a hierarchy with STRUCTURAL inheritance: children
   inherit all structure (features, transforms, contexts) from their
   parents and override it with their own edges. Recognition matches the
   most specific node the evidence supports. An individual is a maximally
   specific child; a kind is any concept with children -- no type
   distinction, no special-casing. (Supersedes the 2026-07-15
   individuals-as-leaf-concepts instruction and its `latest` token
   field.) Updates land on the most specific existing edge; a child earns
   its own overriding edge only when its observations diverge from the
   inherited distribution.
   Scope note: correction 12.2 / state doc 4.5 ("composition, not
   inheritance") is about seeding a NEW node's priors (red-car: novel
   combinations inherit no one's typicality); it does not forbid
   inheriting structure down genuine is-a links. The corrections log
   should record this refinement in the next state-doc revision.

## 2026-07-18

6. Sensory Valence and Retention/Forgetting sections rewritten by the
   author (drafts reviewed this date). Rulings embodied in that rewrite:
   - The term "significance" is intentionally removed from the Sensory
     Valence section. Valence is the primary object; where the aggregate
     value is needed by name elsewhere (intro, Option Generation), that is
     a separate wording question, not a signal to reintroduce it here.
   - Valence nodes tag CONTEXTS only (not concepts, not episodic traces).
     This is intentional and supersedes the prior "tag on concepts or
     section of an episodic trace" wording. Valence reaches concepts
     only through the contexts it tags.
   - Valence amplifies ACQUISITION, not recall. High-valence scenarios are
     more readily acquired as new concept/context structure; valence does
     NOT raise the recall priority of existing structure, and does NOT
     scale the Bayesian sculpting of existing edges. This keeps valence
     within ruling #3's scope (a stakes multiplier on the novelty/spawn
     boundary): acquisition IS crossing that boundary. The reward-gated
     plasticity option (correction 12.13, state doc Section 13) remains
     NOT adopted.
   - Retention/Forgetting: forgetting is decay of effective evidence
     (kappa) and presence counts toward a plasticity floor; edges are
     never removed; raw counts and learned means never decay (savings on
     re-encounter). Forgetting is framed as essential to plasticity
     (tracking a changing world, e.g. an object that moved), consistent
     with state doc 9A. This matches the captured engram-accessibility
     evidence (Ryan & Frankland 2022; O'Leary et al. 2024).

7. Clarification of ruling #4 (categorical drop). Categorical features and
   Dirichlet value edges are dropped ALTOGETHER -- not recast in another
   form. In particular, the Beta presence count (a/b) is NOT the replacement
   for categorical edges. Presence is the universal present/absent dimension
   of every edge (it yields criteriality and occlusion robustness), not a
   categorical-value representation. Every edge carries presence (Beta); a
   continuous feature additionally carries a value distribution
   (Normal-Gamma); there is no categorical value law. The wording in ruling
   #4 -- "categorical attributes are presence-only features" -- must NOT be
   read as "categorical lives on as Beta-only edges"; do not describe
   categorical features or a categorical mechanism in the paper at all.

## 2026-07-20

8. CRP concentration uses theta. The Chinese Restaurant Process
   concentration / plasticity parameter is written theta, NOT alpha, to
   avoid the collision with the Normal-Gamma shape parameter alpha carried
   by value edges. This matches the state doc, which already renamed the CRP
   concentration alpha -> theta (v3.8 changelog / Section 9B, and the
   Section 14A symbol table). Where the Normal-Gamma shape needs
   disambiguation in prose it may be written alpha_NG, but the default is:
   theta = CRP concentration, alpha = Normal-Gamma shape.

9. Terminology: spreading activation vs co-activation (two senses, keep
   separate). [Cleanup pending -- worklist in
   research/coactivation-vs-spreading-activation.md.]
   - SPREADING ACTIVATION = the mechanism: a shared node (feature, transform,
     context) sends activation to every concept with an edge to it, weighted
     by edge precision. Part of recognition (MATCH), not a separate mechanism.
   - CO-ACTIVATION = the resulting state: two or more concepts active at once.
     Two settings -- GATHER (spread from one already-shared node to collect
     its sharers; used by reification) and COMPETITION (spread from an input
     so several concepts light up and compete to explain it; the multi-match
     during recognition that abstraction reads, with the activation gap = the
     Rosch discontinuity).
   The state doc uses "co-activation" for the mechanism in several places
   (4.3A and others) and for the result in others (6A); they need aligning.
   Consequence for reification vs abstraction: reification = spreading
   activation used as a GATHER from a known shared node; abstraction = the
   COMPETITION among multiple matches during recognition. Both ride spreading
   activation -- it is not a mechanism difference between them.

## 2026-07-24

10. Context recurrence -- resolves open question D3 (snapshot vs recurring
    situation type). A Context is a re-matchable node, exactly like a
    Concept: the current scene's participants and relations MATCH against
    stored Contexts; a successful match re-activates the SAME Context
    node and sculpts it; a clear mismatch ACQUIREs a new Context. Walking
    into an unchanged kitchen twice in one day re-matches the same
    Context both times -- the same way Concepts are re-matched from the
    episodic timeline. The Episodic Timeline references the (re)matched
    Contexts with before/after edges, adding entries at the
    salience-dictated cadence when relationships change (.tex l.243); the
    episodic record is that ordering plus the transforms, while Contexts
    themselves are shared, sculpted structure -- which is why
    reconstructing a specific past moment is lossy (.tex l.205).
    Situation-kinds ("kitchen" in general) form above specific Contexts
    by ordinary reification/abstraction, per the ruling #5 individual/
    kind pattern; recognition returns the most specific Context node the
    evidence supports.
    Rejected interpretation (Claude's, recorded so it does not recur):
    timeline Contexts as immutable, never-re-matched snapshot records,
    with sculpting confined to a separate reified layer. The author
    ruled that Contexts re-match as themselves.

11. No direct Concept-Context PresenceEdge (author correction). Concepts
    relate to a Context only THROUGH Relationship nodes (the .tex's
    ContextRelationship: distance, change in distance, orientation,
    etc., plus the ruling #2 mereotopological relations); the Context
    aggregates the Relationship nodes (the fig:context structure, which
    already draws it this way), and each Relationship node references
    its argument Concepts. Placement (proposed by Claude, author to
    confirm): presence/criteriality (Beta) lives on the
    Context-to-Relationship aggregation; the Normal-Gamma value law
    lives with the Relationship. Membership is DERIVED: a Concept
    participates in a Context iff the Context aggregates a relation
    involving it; a missing participant is priced through its relations'
    absence terms (1 - p_r), not a membership edge. Context matching
    MUST include Relationship nodes -- presence AND value -- because
    identical participant sets with different geometry (cat near dog vs
    cat far away from dog) are different situations with different
    predictions.
    Consequences to propagate (author applies .tex edits in Overleaf):
    - .tex edge list: remove "Concept -dashrightarrow-> Context"
      (l.384); reshape l.385 so the Context aggregates
      ContextRelationship nodes.
    - The drafted Matching factor pi_{k|c} = a_ck/(a_ck+b_ck) is
      obsolete; replace with the relation-derived context factor and
      the pure-relation-product L_c
      (tmp/matching-math-relation-based.md).
    - State doc Section 3 "Context ... Bayesian edges to the concepts
      present" is superseded on the membership-edge point.
    - v9.py match_context reads ctx.members presence edges directly --
      now a known deviation.

## 2026-07-31

12. Acquisition by reserved-mass competition (principle-level ruling).
    A new Concept is acquired by COMPARISON, not by threshold: matching
    always includes a reserved novelty hypothesis -- a reserved share of
    probability mass representing "this is a concept the ontology does
    not yet contain" -- scored in the same comparison, on the same
    evidence, as the existing candidate Concepts. A new Concept is
    acquired exactly when the reserved hypothesis outperforms every
    existing candidate; a match is declared exactly when some existing
    candidate outperforms it. This rules out acquisition by
    score-vs-cutoff tests, typicality/outlier thresholds, or any novelty
    decision made outside the comparison that decides matching.
    Deliberately left open (author to rule after drafting the tex
    sections): how the reserved mass is set (fixed, learned, or
    estimated from the agent's own experience); what predictive
    distribution the reserved hypothesis uses, including whether it pays
    absence terms symmetrically; and whether the same construction
    governs Context and Transform acquisition.

13. Prediction monitors on matched instances (principle-level ruling).
    Every matched instance carries a prediction monitor: an ongoing
    record, maintained for as long as the instance is tracked, of how
    well the instance's observed behavior conforms to the predictions
    its matched Concept dictates. Monitors ACCUMULATE across
    observations -- a single missed prediction moves a monitor but does
    not by itself unseat a match -- and a monitor that accumulates
    sufficient disconfirming evidence puts the instance's identity back
    in question, which is the trigger for re-matching and, ultimately,
    concept bifurcation (the "a cat is not a dog" path).
    The monitor attaches to the INSTANCE (the matched FeatureGroup /
    tracked chain), not to the Concept as a type -- consistent with the
    author's observation that two instances of one Concept in one
    Context (dog near bowl, dog chasing frisbee) carry different
    predictions; each instance is monitored against the predictions
    selected for it. (Author confirmed instance-level 2026-07-31.)
    Deliberately left open: the monitor's accumulation mechanism and
    firing boundary; what exactly happens on firing (re-match,
    arbitration, bifurcation); valence's effect on the boundary;
    whether a concept-level aggregate monitor (population-level rollup)
    also exists.

## 2026-08-07

14. Concepts do not carry Feature edges.
    Features attach to FeatureGroups; Concepts relate to FeatureGroups,
    as the .tex's list of sculpted relationship types already has it.
    There is no Concept-to-Feature edge. Matching therefore scores an
    incoming FeatureGroup against the edges of the FeatureGroups a
    Concept holds, never against edges on the Concept itself.
    Consequences to propagate (author applies .tex edits in Overleaf):
    - fig:edge-anatomy is drawn and captioned as a "Concept -> Feature
      edge"; the endpoint needs correcting to FeatureGroup. The two
      conjugate summaries, the displayed formulas, and the
      expected-but-absent clause are unaffected.
    - The Concept Matching & Acquisition prose attributes feature
      expectations to the Concept in several places, and each must route
      through the FeatureGroup instead.
    - Acquiring a Concept mints a Concept node, a FeatureGroup carrying
      the founding edges, and the PresenceEdge relating them.
    - Both experiment campaigns implement the excluded structure
      (Concept.feature_edges is the matched object in each src/graph.py,
      and neither tree has a FeatureGroup class). Where a Concept holds
      exactly one FeatureGroup the code is isomorphic to the theory and
      its results stand; what was never exercised is the multi-
      FeatureGroup capability below.
    Deliberately left open: whether a FeatureGroup is re-matchable
    sculpted structure with per-encounter instances recorded separately,
    or the per-encounter instance itself. The Probabilistic Edges
    subsection appears to require the first, since criteriality is
    defined as a tally over matches and the Normal-Gamma is sculpted
    through use, and both presuppose that whatever holds the edge
    recurs; the Sensory Input subsection states the second, calling the
    FeatureGroup the physical instance of a Concept. Both cannot hold.
    Under the first reading a Concept may hold several FeatureGroups as
    distinct appearance modes -- the near and far side of an object, an
    artifact open and closed -- which would retire the mature-occlusion
    stress case, and the rule for combining them into one Concept-level
    score is then a further open question.

## 2026-08-08

15. An encounter is the life of one tracked FeatureGroup.
    The Episodic Timeline already links FeatureGroups across successive
    Contexts and links each tracked one back to a Concept. An encounter
    begins when a FeatureGroup is bound and linked to a structure, and
    ends when tracking no longer identifies it as the same FeatureGroup.
    This is the sampling unit for the novelty ledger: one attendance
    event per encounter, never per perceptual tick, so watching one
    object across many ticks is one draw from the population rather than
    many. It introduces no new primitive and no new constant, because
    the boundary is set by the tracking mechanism the .tex already
    treats as given rather than by a timer or a tick count.
    Consequence to carry: tracking errors bias the novelty rate
    downward. A track that breaks and re-forms on the same object counts
    one engagement as two draws, and the second draw removes that
    structure from the singleton mass prematurely.
    Note on scope: if ruling #14's open question resolves toward
    re-matchable FeatureGroups, the encounter attaches to whichever node
    is the per-encounter tracked instance. The principle is unaffected;
    only the name changes.

## 2026-08-10

16. ContextRelationships are between FeatureGroups.
    A ContextRelationship relates FeatureGroups, not Concepts. This
    settles a conflict inside the .tex itself. The sculpted-edge list at
    l.351 has "Concept ~> ContextRelationship", while l.217 defines a
    Context as the pairwise relationships among the stream of FEATURE
    GROUPS within a window of time, the fig:episodic caption at l.339
    reads "Each Context relates the Feature Groups present at that point
    in time", and l.217 itself slides from feature groups to "these
    Concepts" inside a single paragraph.
    The theory forces the reading the prose and the figures already had.
    l.198 introduces FeatureGroups precisely because "a single concept
    may be present multiple times at the same time" -- three marbles are
    three FeatureGroups and one Concept, so relationships holding
    between Concepts cannot represent them. And a Concept is a type with
    no location, so it cannot stand in a measured distance or
    orientation relationship at all; only something bound at a
    spatiotemporal locus can.
    Effect on ruling #11. Its wording, "each Relationship node
    references its argument Concepts", is amended: a ContextRelationship
    has edges to the FeatureGroups it relates. ("Argument" imports
    function vocabulary into a graph and should not be used for this.)
    Nothing else in #11 changes -- there is still no direct
    Concept-to-Context edge, and Context membership is still derived --
    but this ruling supplies how the derivation runs. A Concept
    participates in a Context when the Context aggregates a
    ContextRelationship that relates a FeatureGroup which matching has
    resolved to that Concept. Membership needs no storage of its own,
    and multiplicity survives the derivation, which is the test a stored
    membership edge fails: an edge asserting "Marble is present" cannot
    distinguish three marbles from one.
    Deliberately left open, and both live:
    - Whether a FeatureGroup and a ConceptInstance are the same node.
      Ruling #14 left this open and it is not settled here. The author's
      objection of 2026-08-10 stands on the record: a FeatureGroup
      tracks the physical features of a concept instance, but a concept
      instance is also a constituent of its relationships, so the two
      may not be co-extensive.
    - What makes a ContextRelationship the same stored relationship
      across two visits to one Context, so that it is sculpted rather
      than re-acquired. If it relates the FeatureGroups bound on this
      visit, nothing persists to sculpt; if it relates persistent ones,
      the three marbles collapse again. The answer bears on the question
      above and cannot be settled before it.

## Open questions flagged, not yet ruled

- (RESOLVED 2026-07-24, ruling #10) Context: point-in-time snapshot vs
  recurring situation type (D3 in research/appendix-pseudocode-draft.md)
  -- resolved: a Context is a re-matchable configuration node that
  recurs whenever its configuration recurs; kinds form above it by
  abstraction.
- Bifurcated variants currently carry NO parent link (the recorded
  families-are-discovered decision). Under structural inheritance the
  author may prefer variants born as siblings under a common parent.
- (RESOLVED 2026-07-18, ruling #6) Sensory Valence bullet 4 ambiguity:
  the author ruled valence amplifies acquisition, not recall and not
  edge sculpting -- within ruling #3's stakes-on-spawn scope.
