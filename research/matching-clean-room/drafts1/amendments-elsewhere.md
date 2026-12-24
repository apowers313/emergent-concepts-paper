# Dependent Edits Outside the Three Rewritten Subsections

Companion to drafts/matching.tex, acquisition.tex, prediction.tex. Each entry
gives the current tex line number (emergent-concepts.tex as of commit dd489b7),
the current text, a proposed replacement or insertion, and the decision it
embodies. Everything here is PROPOSED; the author applies edits in Overleaf.
Decisions D1-D8 refer to tmp/matching-clean-room/decision-packet.md. Only
rulings #12 and #13 are settled; every item below is pending, and two items
(3 and 6) would contradict standing rulings if adopted -- flagged inline.

--------------------------------------------------------------------------
## 1. Probabilistic Edges: birth-state sentence [D2]

LINE: 360 (the PresenceEdges paragraph).

CURRENT TEXT (first two sentences):
"PresenceEdges carry a Beta count of how often the target of the edge was
present versus absent when the structure was matched. When an expected edge
is present $a$ updates $a' = a+1$, and when an expected edge is absent $b$
is updated $b' = b+1$."

PROPOSED: keep both sentences, then INSERT after them:
"Edges are born with the innate $\mathrm{Beta}(1,1)$ endowment folded into
their stored counts: a founding observation writes $(a,b) = (2,1)$, so
criteriality is never exactly $0$ or $1$ and an expected-but-absent feature
never contributes $\log 0$. All formulas below apply to these folded counts
unchanged."

EMBODIES: D2(a), the fold-in convention. Every displayed formula in the tex
(a/(a+b), 1 - a/(a+b), the +=1 updates) survives verbatim; only the birth
state changes. Without this, the matching equation in drafts/matching.tex is
wrong at the boundary (first occlusion of a fresh edge scores minus
infinity). The fig:edge-anatomy caption (l.452) needs no change under the
fold-in convention -- that is the point of choosing D2(a) over D2(b).

--------------------------------------------------------------------------
## 2. Appendix A Edge pseudocode: init values [D2]

LINES: 700-709 (fields of class Edge, Section \ref{pseudocode:edges}).

CURRENT TEXT:
```
    # Beta counts (present, absent)
    # presence_prob = a/(a+b) = criteriality
    a: int
    b: int

    # Normal-Gamma edge probability for continuous feature values (e.g. color)
    mu: float
    kappa: float
    alpha: float
    beta: float
```

PROPOSED REPLACEMENT:
```
    # Beta counts (present, absent); stored counts fold in the innate Beta(1,1)
    # presence_prob = a/(a+b) = criteriality
    # founding state: a, b = 2, 1  (innate Beta(1,1) + the founding sighting)
    a: int = 2
    b: int = 1

    # Normal-Gamma edge probability for continuous feature values (e.g. color)
    # founding state after the founding observation x:
    #   mu, kappa, alpha, beta = x, 1, 1, sigma_f**2
    # (sigma_f = the extractor's noise floor; see Sensory Input)
    mu: float
    kappa: float
    alpha: float
    beta: float
```

EMBODIES: D2 (presence fold-in) plus the spec 5.2 birth table for the
Normal-Gamma row (the NG founding state is the exact one-observation
posterior of the declared novelty value prior -- the identity that
drafts/acquisition.tex displays). The NG portion goes beyond D2 proper and
is pending the same birth-table ruling flagged in acquisition.tex.

--------------------------------------------------------------------------
## 3. Appendix A Edge pseudocode: un-TODO the Dirichlet block [D4]
## -- CONTRADICTS STANDING RULINGS #4/#7; NOT YET RULED

LINES: 711-714.

CURRENT TEXT:
```
    # Dirichlet edge probability for categorical feature values (e.g. up / down / left / right)
    # TODO: currently not used
    dir_counts: dict[any, int]  # count of features, any is the range of the feature the edge points to
    n: int
```

PROPOSED REPLACEMENT (only if D4(a) is ruled):
```
    # Dirichlet edge probability for categorical feature values
    # (e.g. up / down / left / right) -- the categorical parallel to the
    # Normal-Gamma value law; likelihood of value v is dir_counts[v] / n
    dir_counts: dict[any, int]  # counts over the feature's value inventory
    n: int                      # sum of dir_counts values
```
plus one sentence in Probabilistic Edges (after l.362) introducing the
Dirichlet value law as the categorical parallel to Normal-Gamma.

EMBODIES: D4(a). WARNING: this embodies RESCINDING rulings #4 (Dirichlet
categorical edges dropped; values continuous-only) and #7 (categorical
dropped altogether, not recast) -- the author has NOT ruled this. The
clean-room design found categorical machinery load-bearing (transform
successor distributions; genuinely categorical features), which is why the
packet recommends the narrow revision, but until ruled the standing
position is D4(b): keep continuous-only and either delete the block or
relabel the TODO as declared future work. Do not apply this edit without a
recorded ruling amending #4/#7.

--------------------------------------------------------------------------
## 4. Sensory Input: extractor calibrated ranges and noise floors [D3]

LINE: 194 (the feature-extractor paragraph), after "It is sufficient to say
that there are a large number of them and the more that are available, the
better the agent will be at creating differentiated concepts."

CURRENT TEXT (sentence preceding the insertion point ends): "...the better
the agent will be at creating differentiated concepts."

PROPOSED INSERTION:
"Each extractor also carries a calibrated output range and a noise floor
--- the smallest difference in its output that it can honestly resolve.
These ranges and floors are the operational content of the minimal innate
endowment: before any experience, they are all the agent knows about what a
feature's value could be, and they seed the value priors of newly acquired
structure (Section \ref{sec:acquisition})."

EMBODIES: D3 (the never-sculpted uniform base measure g_{0,f} is uniform
over the calibrated range, smoothed by the noise floor sigma_f) and
tex-feedback item 1 (sigma_f and R_f as the innate endowment). Both
matching.tex (base density g_{0,f}) and acquisition.tex (sigma_f in the
birth state) forward-reference this sentence.

--------------------------------------------------------------------------
## 5. Sensory Input: Feature nodes carry background presence tallies
## [D3-modified: counters on existing Feature nodes, no new structure]

LINE: 194, the sentence "Each of these becomes a standalone feature -- an
atomic node that will be used to create concepts."

PROPOSED REPLACEMENT:
"Each of these becomes a standalone feature -- an atomic node that will be
used to create concepts. Each Feature node also carries a running tally of
its own background presence: a Beta counter, updated on every bound
FeatureGroup, whose mean $q_f$ is the rate at which the feature appears in
anything at all. These tallies calibrate matching (Section
\ref{sec:matching}): they are what makes a rare feature count for more than
a common one."

EMBODIES: D3, in the modified hosting the drafts assume: the background
presence statistics live as counters on the EXISTING Feature nodes rather
than as a new node type ("background nodes" in the spec's language). No new
structure is added to the ontology's node inventory; the spec's separate
B_f background-node framing (spec 1.2/E1) is realized as per-Feature state.
Pending the D3 ruling.

--------------------------------------------------------------------------
## 6. Probabilistic Edges: edge-type list -- count value on the Context
## aggregation [D5] -- hosting unconfirmed; #11-compatibility note

LINES: 346-358 (the sculpted-relationship list), specifically l.352:

CURRENT TEXT:
"    \item ContextRelationship $\dashrightarrow$ Context"

PROPOSED REPLACEMENT (only if D5(a) is ruled):
"    \item ContextRelationship $\dashrightarrow$ Context (the aggregation
additionally carries a count value: Dirichlet counts over the number of
same-Concept participants, so a Context can record ``three marbles, as
usual'')"

EMBODIES: D5(a), multiplicity as count evidence on the Context aggregation.
Two flags, both required by standing rulings:
- #11 COMPATIBILITY: ruling #11 removed direct Concept-Context membership
  edges; membership PRESENCE remains derived through Relationship nodes and
  is untouched by this item. Counts are NOT membership edges -- they record
  how many same-Concept participants the aggregated relations involve,
  which pairwise relations cannot express ("exactly three" is not
  pairwise-expressible). This is the packet's argument that D5(a) preserves
  #11's rationale; the author has not yet accepted it.
- HOSTING UNCONFIRMED: ruling #11's placement note (presence/criteriality
  on the Context-to-Relationship aggregation) was Claude-proposed, author
  to confirm; hosting the count value on that same aggregation edge
  inherits that unconfirmed placement.
Additionally, a DIRICHLET count value depends on item 3 above (D4
reinstating Dirichlet machinery, which contradicts rulings #4/#7 as they
stand). If D4 is upheld as ruled, the fallback is the spec 4.3 form:
multiplicity as a ladder of ordinary Beta presence edges ("a j-th marble is
present given j-1 are"), which needs no Dirichlet machinery. Either way
this item waits on both D4 and D5.

--------------------------------------------------------------------------
## Notes

- The three subsection drafts also introduce labels the tex does not yet
  have: \label{sec:matching} on Matching and \label{sec:prediction} on
  Prediction (Acquisition already has \label{sec:acquisition}). The drafts
  cross-reference sec:matching from Prediction and Acquisition.
- The old Prediction subsection's trailing "The Normal-Gamma conjugate
  prior has its typical form:" (l.595) is a dangling lead-in with no
  formula following; drafts/prediction.tex drops it. The
  fig:concept-structure figure (l.597-628) is retained -- it illustrates
  the concept-centric refactoring that the new fallback-ladder paragraph
  references.
- No edit is proposed for the fig:edge-anatomy caption or its printed
  likelihood (l.447-452): under the D2 fold-in convention they remain
  correct as written.
- q_f update trigger: matching.tex and item 5 above both say the background
  tally updates "on every bound FeatureGroup"; the spec (1.2/E1) says "on
  every extraction". The drafts standardize on bound-FeatureGroup (only
  attended, bound features feed the statistics); the divergence from the
  spec is flagged here for the author to resolve when ruling on D3.
- Sculpting update, l.392: spec 8.1 adds a BETA FLOOR to the displayed
  Normal-Gamma update -- after every update, beta is raised to at least
  alpha * sigma_f^2. Without it, repeated identical quantized readings
  drive an edge's predictive scale below the sensor's noise floor and a
  single hyper-precise edge comes to dominate every matching score. The
  floor is a statement about sensors (no extractor can certify precision
  beyond its own noise floor), not a score clamp. Proposed one-clause
  amendment to the Sculpting subsection, marked
  [PROPOSAL (spec 8.1): beta floor beta >= alpha * sigma_f^2; pending
  ruling].

--------------------------------------------------------------------------
## Notes for the author (review findings, no edit proposed)

- CITATIONS (finding 12): the current tex cites Wolfe_2021 and
  Kahneman_Treisman_Gibbs_1992 (and Barsalou_1999, Hafri_Firestone_2021),
  and the drafts reuse the first two. In the repo's references.bib these
  keys live only in an indented, one-line-per-entry leading block (l.2-16)
  that is formatted differently from the main entries -- likely still
  parseable by BibTeX, but worth verifying against the Overleaf copy
  (pre-existing state, not introduced by the drafts). Separately, the
  drafts add two \hl{citation} placeholders
  for works the author has not read: Good 1953 (Good-Turing missing-mass
  estimation) and Ville 1939 / the anytime-valid sequential testing
  literature -- both are CANDIDATE REFERENCES to vet before adding.
- THESIS SENTENCE (finding 14): the old Acquisition subsection's l.385
  sentence "Concepts are the locus of predictability and transferability
  ..." does not survive into drafts/acquisition.tex. The claim itself
  lives on in the introduction's principles list and in the new Prediction
  draft implicitly, but if the author wants the sentence kept verbatim it
  needs a new home (candidate: the opening of the Prediction subsection).
- TERMINOLOGY CAUTIONS (finding 16):
  - Valence "multiplies the novelty boundary" (tex l.466) is additive in
    log units in the drafts' formulation -- a multiplier on odds, an
    additive bonus on the log-scale score. Worth saying once, cleanly,
    wherever the functional form lands, so the two phrasings do not read
    as a contradiction.
  - Near any "falls out of a single update rule" phrasing (acquisition.tex
    uses one), prefer "one rule, two timescales" framing so nothing reads
    as undercutting PRIMARY 1's two-process falsifiability claim.
  - Tex l.360 says an expected-but-absent relationship "contributes
    1 - a/(a+b)"; the drafts' absent term is the ratio form
    log[(1 - a/(a+b))/(1 - q_f)]. These live at different levels (raw
    likelihood factor vs background-normalized log ratio), not a
    contradiction, but the author may want to harmonize the wording when
    applying D3.
