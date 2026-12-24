# drafts2

Rewrite of the Matching, Acquisition, Prediction, and Abstraction material,
2026-08-08. Four files:

  matching-acquisition.tex -- supersedes drafts1/matching.tex and
                              drafts1/acquisition.tex
  context-matching-acquisition.tex
                           -- new 2026-08-10; the Context material split out
                              of matching-acquisition.tex and developed
  prediction.tex           -- supersedes drafts1/prediction.tex
  abstraction.tex          -- new; no drafts1 predecessor

drafts1/amendments-elsewhere.md is still current; drafts1/prediction.tex is
NOT -- it is superseded by this directory's prediction.tex, which carries the
same commitments plus the equivalence (shadow/pair) monitor material.

All three files were revised the same day after adversarial review:
matching-acquisition.tex against accuracy findings A1-A22 / readability
B1-B13 / mechanical C1-C7, prediction.tex against a separate round
(accuracy A1-A25, readability B1-B10, cross-file consistency C1-C10), and
abstraction.tex against two rounds (round 1: A1-A25 / B1-B7 / C1-C3;
round 2: verification of those fixes plus fresh findings F1-F24). In all
three files several claims that were stated flatly are now marked pending,
and source conflicts are surfaced rather than resolved -- see "Author
decisions these drafts surface" below.

Audience assumed: PhD-level, psychology or neuroscience background. The prose
explains, but does not teach statistics from scratch.

--------------------------------------------------------------------------
## Why one subsection, not two

drafts1 split them because the tex had two subsections at the time. That is
no longer a reason, and the argument runs the other way. Ruling #12 says
recognition and acquisition are two outcomes of a single argmax, and the
tex's own opening sentence says they are "two halves of the same process";
two headings structurally assert two mechanisms, against both. It also
matters for the minimal-mechanism principle in the introduction, since
section structure is one of the signals a reader uses to count mechanisms.
Merging also dissolves the cross-reference tangle -- no dangling
\ref{sec:acquisition}, no forward reference from the argmax to an estimator
defined elsewhere.

The single section is built around a hinge rather than a seam:

  everything up to and including "Contexts"  ->  how the decision is made
  everything after it                        ->  what each outcome costs
                                                 and writes

The hinge is marked with a comment block in the file, and it sits after the
"Contexts" paragraph, NOT at the argmax: candidate assembly and Context
matching are both still part of how the decision is made. (An earlier version
of this README and of the file header described the hinge as falling at the
argmax; that was wrong about the file's own structure.) The tex's current
"Picking up from where the Matching left off" sentence is that hinge, phrased
as an apology for a section break that no longer exists; it is dropped.

The heading carries both \label{sec:matching} and \label{sec:acquisition} so
existing cross-references keep working.

--------------------------------------------------------------------------
## context-matching-acquisition.tex: why it was split out, and what it owes

Created 2026-08-10 at the author's request: refactor the Context portion of
Concept Matching & Acquisition into its own subsection, describing "how
contexts are matched, when new feature groups are added, when new contexts
are created, etc."

WHAT MOVED. The four paragraphs of matching-acquisition.tex's "Contexts"
block -- the substitution list, the membership derivation, the Context-level
occlusion guarantee, and the two terms peculiar to that level. What remains
there is a four-sentence pointer under the same heading. Nothing was dropped
in the move; the round-1 reviewer diffed it commitment by commitment.

WHY A SEPARATE SUBSECTION IS RIGHT HERE, WHERE IT WAS WRONG FOR
MATCHING/ACQUISITION. The merge argument above was that ruling #12 makes
recognition and acquisition two outcomes of ONE argmax, so two headings
would structurally assert two mechanisms. That argument does not transfer.
Concept matching and Context matching are two DIFFERENT comparisons over two
different candidate populations, on two different tokens, and one consumes
the other's output: the scene the Context comparison scores is the set of
FeatureGroups the Concept comparison has already resolved. One heading over
both would assert one comparison, which is the error in the other direction.

WHAT STAYED BEHIND, ON PURPOSE. Three Context-flavored passages remain in
matching-acquisition.tex: the PRIMING BONUS (it is Concept candidate
assembly that happens to read a Context, and it is where q_C is introduced);
the LOCALIZATION paragraph and the first-contact wrinkle (their subject is
the reserved mass, which that section owns, and the localized rate governs
Concept acquisition too); and the ACQUISITION LADDER (it arbitrates across
all four structure sizes, only the top rung being a Context). The new file
cross-references all three rather than restating them. Whether Localization
should move is an editorial call left to the author.

HOW IT WAS BUILT. Writer, then two parallel adversarial reviewers (accuracy
and completeness against the source hierarchy; vocabulary, cross-file
consistency, readability and mechanics), then an editor, then a round-2
reviewer that verified every round-1 fix for regressions before reviewing
afresh, then a second editor. Two errors escaped a full reviewer-plus-editor
cycle and were caught later, both empirical and both in body text; both are
recorded in the file's own markers.

SHAPE. Opening substitution; the scene and the window; shared nodes and
situation-kinds; hoisting versus situation-kinds; the substitutions; where
membership went; what a Context is charged for; one new term and one term
read differently; candidates, the loop and its anchor, what the settling
settles, and the decision; then the hinge; when a Context gains a
participant; when a new Context is created; what a match writes and what an
acquisition writes; holding a situation over time; what prediction reads
from this; what is not settled.

SUPPLIES \label{sec:context-matching}. USES \ref{sec:matching},
\ref{sec:prediction}, \ref{sec:sculpting}, \ref{sec:abstraction}. It does
NOT use \ref{sec:forgetting}, so it adds no new outstanding label
dependency. ORDERING: it must FOLLOW Concept Matching & Acquisition, whose
score, derived zero, priors, reserved mass, decay rule and horizon H,
encounter, valence bonus and acquisition ladder it states its substitutions
against rather than restating.

TWO EDITS THIS MADE TO matching-acquisition.tex, both inside that draft and
neither touching the .tex:
- The unknown novelty likelihood in the "zero evidence" argument was renamed
  from $K$ to $L_\nu$. That file already used $K$ for a Context thirty lines
  later, and the new subsection makes $K$ the Context symbol throughout.
  Ruling #8 is the precedent (CRP concentration renamed to theta to clear
  the Normal-Gamma alpha).
- The "Contexts" pointer said "the same reserved novelty hypothesis", which
  the new subsection contradicts -- nu_K is a different hypothesis competing
  in a different comparison. It now reads "a reserved novelty hypothesis of
  the same construction".

--------------------------------------------------------------------------
## What changed from drafts1, and why

The drafts1 versions were correct but assembled from decisions rather than
composed as an argument: each mechanism appeared where the decision packet
put it, and the background quantities showed up as normalizers in an
equation the reader had no reason to expect. drafts2 keeps every commitment
and reorders them into one line of reasoning.

THE SPINE. Matching cannot use a similarity cutoff, because the cutoff would
be the parameter that decides how coarse the ontology is. Remove it by
making novelty a hypothesis that competes. A competing hypothesis needs two
things: what it expects to see, and how likely it was to apply. Those two
needs generate everything else --

  what novelty expects  ->  q_f and g_0,f  ->  which double as the yardstick
                                               for every other candidate,
                                               and which make novelty's own
                                               evidence cancel to zero

  how likely it applies ->  p_new          ->  which must be measured from
                                               the agent's own history, which
                                               is Good-Turing, which needs an
                                               encounter boundary and a decay

This is the change you asked for: q_f and g_0,f are introduced as the
SPECIFICATION OF THE COMPETITOR, not as normalization. Their role as the
denominator of every term is then a consequence the reader is ready for, and
the fact that novelty scores exactly zero is derived rather than announced.

p_new is introduced once, in the second half, where the ledger, the encounter
boundary, decay, and the bookkeeping rules can be developed together. The
current tex introduces it in three places.

NEW MATERIAL not in drafts1:
- confirmation versus information: why the q_f denominator is what converts
  a Concept's confidence into diagnosticity, with the worked contrast
  (0.04 nats for a ubiquitous feature, 4.5 for a rare one)
- why g_0,f must never be sculpted, stated as a consequence rather than a
  convention
- mass conservation: p_new appears in every Concept's prior too, so raising
  it lowers incumbents as it raises novelty
- the derivation of Good-Turing from the singleton argument, briefly
- the encounter as the life of a tracked FeatureGroup, which needs no new
  primitive and no new constant (author, 2026-08-08)
- the decay-derived floor under p_new
- the invariant that keeps p_new a probability: creation and attendance are
  one event
- the shared shape: the global Laplace form is the hierarchical smoother with
  no parent left to consult. Stated as a family resemblance, not a
  derivation -- the constants ledger classifies the hierarchical form as the
  Beta(1,1) convention stretched to a hierarchical role, so the derivation
  runs the other direction.
- a closing paragraph positioning WITH rational/Bayesian categorization
  models, which a psychology readership will otherwise raise unprompted
  (may belong in Positioning instead -- marked in the file). It states the
  convergence the state doc records ("a graph-native RMC") and confines the
  contrast to perceptual grounding, context-conditional prediction, and bold
  commitment. Every literature claim in it is marked as a candidate
  reference; none is cited, and no bib entries were added.

### Revision 2026-08-09, on the author's review of the file

Three passages the author flagged. Body words 4,693 -> 5,796.

- ZERO EVIDENCE. The paragraph asserted that a derived zero makes the
  comparison a model comparison rather than a heuristic, without showing why.
  It now shows it: novelty's likelihood slot is written as an unknown K, the
  decision is rearranged to expose K as a cutoff on the best candidate's
  advantage, and the distinction is stated as what would have to change for
  the number to move -- a constant someone edits, versus a claim about what a
  brand-new structure expects. Two consequences added: the shared reference
  is what gives every score its reading in nats, and it is the structural
  reason g_0 must not be sculpted. The paragraph also gained the observation
  that novelty is the third case of the scoring rule applied to every feature
  type at once -- the candidate with no edges -- so the zero is not a separate
  axiom.
  The closing sentence was WRONG as written and is corrected. It said the
  pathology follows if "the novelty hypothesis were exempt from absence
  charges while candidates paid them" -- but under the construction novelty's
  absence terms are already zero, so exempting it changes nothing and the
  counterfactual did not bite. What the asymmetric version actually does is
  remove the DENOMINATOR from the candidate's absence terms: the charge
  becomes the bare log(1 - a/(a+b)) instead of a ratio against (1 - q_f). The
  gap is log(1/(1-q_f)) per occluded type, which is exactly what spec 3.1's
  audited anchor shows -- -2.54 (duplicate spawned) against +3.70 (correct
  match), the whole 6.24-nat difference being nine occluded features times
  log 2. The numbers are now in the text with their operating point in the
  comment.
- THE PRIMING BONUS was never explained, though the bear-in-the-kitchen
  argument turned on its boundedness. It is now displayed as an equation, in
  the relation-derived form ruling #11 requires: log of the noisy-OR of the
  criterialities of the Context's relations involving C, over q_C. Floored
  and bounded above by log(1/q_C) are both derived, and the honest bound is
  stated in a comment. New decision item 21.
- CONTEXTS gained the substitution list (q_f -> q_C, value terms -> relation
  values, presence terms -> relation criterialities), the Context-level
  occlusion guarantee and the bear's cancellation at background, and the two
  terms peculiar to that level (the episodic transition prior, with escape
  mass so novelty pays it too, and the local reserve).

### Revision 2026-08-10, on the author's second review

The author asked whether the section describes the assignment of
FeatureGroups to Concepts or to Contexts. It described the first at length
and the second nowhere -- the Contexts paragraph took "the set of instances
the scene has just recognized" as a given input and never said what put a
FeatureGroup into that set. Fixed: the scene is now named as the
FeatureGroups saliency and attention bound within the current window, each
already resolved by the comparison above, and a new passage derives Context
membership from that assignment in two hops rather than asserting that
membership "never appears". The marbles are the test the derivation passes
and a stored membership edge fails. The 08-09 count-ladder item was reframed
accordingly -- see item 22, which is now the tex-internal conflict about
what a ContextRelationship's arguments are.

--------------------------------------------------------------------------
## prediction.tex: what it is, and the two decisions it needs

The file runs prediction proper (bold transform selection, the fallback
ladder, outcome resolution) and then the monitor family, because the
monitors are fed by resolved predictions and this is where that evidence is
generated. drafts1/prediction.tex had only the identity monitor; this draft
adds the equivalence (shadow/pair) monitor from
research/shadow-monitor-merging-draft.md.

PLACEMENT DECISION 1: how much of the second monitor belongs here. What the
equivalence monitor GATES -- full merge, hoist with overrides, dissolution
of a child into its parent -- is abstraction's subject matter, not
prediction's. The draft defines it here and points forward to
Section \ref{sec:abstraction}. The author may prefer to move two whole
\paragraph blocks -- "What the certificates buy" and "An open dependency",
eight prose paragraphs between them -- into the Abstraction subsection and
leave only the instrument here.

PLACEMENT DECISION 2: the homeless tex sentence. tex l.424, "Concepts are
the locus of predictability and transferability ...", loses its home when
matching-acquisition.tex replaces the subsection it sits in. The opening of
Prediction is the natural candidate and remains uncommitted in this draft.

WHAT PREDICTION ASKS OF MATCHING. Two dependencies, both now supplied by
matching-acquisition.tex rather than merely asserted here:

1. The winner AND the best-scoring runner-up, with its score, survive the
   matching decision. This is the nomination roster for pair monitors
   (SM-8, top two only). NOTE, and it is a stated algorithm change rather
   than a free by-product: spec 3.4 stops enumerating once no unexamined
   candidate could beat the BEST exact score found, which certifies the
   winner and nothing else -- an unexamined candidate may beat the
   runner-up while failing to beat the winner. matching-acquisition.tex
   therefore relaxes the stopping rule to SECOND-best, and says so. Even
   then prediction does NOT ask for a scored set of every candidate that
   cleared novelty: spec 6.1 distrusts runner-up orderings beyond the top
   two anyway.
2. A score for every CONSULTED CONTEXT, not just the winning one. The
   context-marginalization rung of the prediction ladder weights a
   Concept's other Contexts by how well each matches the current scene;
   those weights are the losing Contexts' scores. Added to the Contexts
   paragraph of matching-acquisition.tex, which keeps them for the
   duration of the scene. This does NOT fully discharge the rung's need:
   it supplies weights only for the Contexts this scene's comparison
   happened to consult, and the Contexts holding the Transforms the rung
   wants may never have been consulted, since the rung fires only when the
   current (C, K) pair is empty. Spec 7.2 accepts the narrowing by
   normalizing over the consulted set. Marked [OPEN] in prediction.tex and
   carried as author decision 8 below.

EMPIRICAL CAVEATS CARRIED IN THE BODY TEXT, deliberately and not as
hedges. The section's sharpest claim -- that abstraction executes a verdict
the monitors already reached, with no search over a corpus -- is the least
tested thing in the architecture:

- Under the honest selector, the purpose-built three-level world formed
  ZERO parents in ~95,000 ticks; 58 of 58 consolidation firings were
  starved deferrals. An earlier claimed kind parent was withdrawn on audit
  (R14) as two views of one individual.
- Genuine kind parents have formed exactly once (R15, arms-bc-report.md,
  2026-08-07, newer than the abstraction experiment's final report): SIX of
  them, under the permissive evidence-sharing arm (cstate), on one of two
  seeds, in cells disqualified on MULTIPLE INDEPENDENT mandatory guards --
  not on every guard, and the fabrication trip is measured on a different
  world from the three formation cells.
- That same permissive arm produced the campaign's FIRST FALSE MERGES
  OUTSIDE A SMOKE RUN -- dome and stump, two different kinds, collapsed in
  every threetier cell on both seeds -- and fabricated on the reversible
  side too, 4 cross-kind spurious hoists against a 0.280 budget. The
  narrower second attempt (R15 arm b, the event-grain runner-up feed) cures
  starvation completely, 0 starved fires in all four cells against 58/58,
  but converts almost none of it into structure: one payload-failing kind
  parent in four cells, plus the same false merge. The
  asymmetric-admissibility rule the draft proposes is therefore NOT
  vindicated by either result -- its destructive half is untested, its
  reversible half is CONTRA-INDICATED (counterfactual evidence licensing
  hoists is what manufactured the cross-kind parents).
- Per-channel certificate firing is the design, not the measured default,
  and two different wealth families are involved. On the CONSOLIDATION
  side, only the pooled pair-level quorum fires with defaults on and the
  certificate ledger is read at execution rather than at firing -- that
  quorum demonstrably does fire (full-merge reachability closed positive;
  the R15 false merges came through it). On the DISTINCTNESS side (SM-21)
  the pooled form is structurally uncrossable on the modal multi-channel
  partially-divergent pair, so earned distinctness closes by attrition:
  5,301 all-DIVERGENT retirements against 46 challenge deaths in one run.
- The prequential shadow's live contribution is verified at the context
  tier only; at the concept tier it has been exercised only at arbitration.

MARKER DISCIPLINE. SM-n numbers cite research/shadow-monitor-merging-draft.md
section 9's register, which is entirely unratified (SM-1..SM-26). Every SM
number in prediction.tex was checked against that register. Two were wrong in
the previous version and are fixed: the interval null is section 2.2 and
carries NO register number (its null-scope choice is SM-3), and per-channel
certificates are SM-10, not SM-6 (which is read-only counterparts).

--------------------------------------------------------------------------
## abstraction.tex: what it is, and the ~12 decisions it needs

WHAT IT REPLACES. The tex's "Concept Abstraction, Hoisting, Inheritance"
subsection (tex l.607-620) AND the "Iterative / Recursive Abstraction"
subsection that follows it (tex l.622-627), which it absorbs. The rationale
is the matching/acquisition one: the sources treat iterative abstraction as
the SAME trigger reaching one level up, so a second heading structurally
asserts a second mechanism. The iterative subsection carries no \label, so
nothing dangles. If the author prefers two headings, the file header names
the split point ("Kinds over kinds" through "What this mechanism does not
deliver"). NOT absorbed: Reification, which the tex names as a different
mechanism; the draft marks the one place a source proposes crossing that
line and does not cross it.

THE SPINE. The tex names abstraction's trigger (co-activation during
matching) and its three payoffs, and states no rule -- and the rule is the
whole mechanism: what counts as shared content, and when shared is enough to
be worth a node. Neither can be a similarity cutoff, for matching's reason:
the cutoff would be the parameter that decides how coarse the ontology is.
Remove it the same way matching does, by making the alternatives compete --

  three priced hypotheses  ->  H_sep / H_pool / H_part, scored on one body
  on one body of evidence      of evidence in nats, node existence priced
                               in the reserved novelty mass, argmax wins.
                               Abstraction just IS "H_part wins."

  candidates for free      ->  the pair is recognition's winner and
                               runner-up, so there is no scan and no
                               threshold; the cost scales with how often
                               the agent is confused, not with ontology size

  the verdict writes       ->  the partition read off the winning
                               hypothesis, and every later revision (hoist,
                               devolve, override birth/retirement, adopt,
                               evict, dissolve) guarded by a band measured
                               from the statistic's own fluctuation

The file's hinge is marked in the file: everything up to "What proposes the
pairs" is HOW THE DECISION IS MADE; everything from "What a hoist writes" is
WHAT THE VERDICT WRITES AND HOW IT STAYS REVISABLE.

WHAT CHANGED ACROSS THE THREE ROUNDS.
- Round 1 (A1-A25 / B1-B7 / C1-C3). The largest fix was PROVENANCE: the
  sameness comparison this section extends does not exist in the tex or the
  state doc, and an earlier version wrote as though it did ("the comparison
  the theory already contains"). Every such presupposition was swept and the
  whole-file DEPENDENCY WARNING added. Also: the three-legs paragraph stopped
  claiming a reconciliation no source makes; the measured results gained
  their charter counterparts; the SM-1 fork was stated once instead of twice.
- Round 2 (F1-F24) landed four kinds of change. (i) SOUNDNESS: the hoist
  writes the MAP placement, not "the winning hypothesis's posterior" (the
  score marginalizes over placements, the build maximizes), and only the
  LIKELIHOOD factorizes -- the attendance prior, the inner max over a
  Concept's FeatureGroups and w(C -> F) do not. (ii) EVIDENCE: the
  certified-merge sentence now carries all three counterparts the KPI
  charter's pairing table binds to it, one of which is a documented FAIL,
  and no longer quotes a superseded zero-false-merges record; there is ONE
  campaign, not two. (iii) COMPLETENESS: section 7.3's re-accounting
  discipline, the Cobweb positioning, ruling #2's mereotopological
  relations, and the novelty-mass partition were added. (iv) HONESTY: a
  closing paragraph now joins the measured record to the three payoffs the
  section opens with -- none demonstrated, two measured negative.
- Length: 8,134 -> 7,913 -> 8,310 body words, against 4,693 and 4,856 for
  the companions. Round 2 asked for ~7,000 and simultaneously required
  eleven fixes that add ~870 words; the two are not jointly reachable
  without deleting a commitment, a conflict, an author decision or a
  measured result. AUTHOR DECISION, listed as item 20 below.

DEPENDENCIES. abstraction.tex uses \ref{sec:matching}, \ref{sec:prediction}
and \ref{sec:sculpting}, and SUPPLIES \label{sec:abstraction}, which tex
l.427 already references ("See Section \ref{sec:abstraction} for more about
inheritance"). It does not use \ref{sec:forgetting}. Two prerequisites below
become load-bearing for it: item 3 (the birth-state sentence, since the
founding state is the same algebra as acquisition) and item 5 (the sculpting
variance floor beta >= alpha * sigma_f^2, which the founding replay enforces
at every step and which no typed source currently defines). Typing the draft
also removes tex l.617's \citep{mandler_perceptual_2000} and three figure
placeholders; both are carried as [DEPENDENCY] markers in the file rather
than silently dropped.

MARKER REGISTERS. abstraction.tex uses the same conventions as the other two
plus one new register:

  [PROPOSAL AB-n]  NEW, defined in abstraction.tex: item n of
                   research/abstraction-mechanism-draft.md section 11's
                   numbered AUTHOR DECISIONS list (items 1-31), whose own
                   header says "Nothing in this document is ruled until the
                   author says so". Every AB number in the file was checked
                   against that list. AB numbers cited: 1-20, 22, 23.

It also uses [PROPOSAL SM-n] (SM-1 the verdict fork, SM-2 the band anchor,
SM-4 live-committed cross-scoring), [PROPOSAL D2] (the birth table),
[RULED #n], bare [PROPOSAL], [CONFLICT], [OPEN], [FORK] (the same ruling-#14
fork matching-acquisition.tex marks), [DEPENDENCY], and
[CANDIDATE REFERENCE]. Nothing is cited and no bib entry was added: Rosch on
basic-level categories and the convergent criteria, the basic-level-first
developmental ordering, and Fisher's Cobweb / the incremental
concept-formation tradition are all marked as candidate references and are
absent from references.bib.

--------------------------------------------------------------------------
## Standing rulings the drafts obey

- #12, acquisition by reserved-mass competition: no thresholds anywhere.
- #10, Contexts are re-matchable; #11, context matching includes Relationship
  nodes, presence and value, and Context membership is DERIVED through
  Relationship nodes -- which is why the fast path's priming bonus is
  relation-derived and not a Context-to-Concept presence factor.
- #9, spreading activation is the mechanism and co-activation the resulting
  state. Marked in the slow-path paragraph, which was previously unmarked.
- #3/#6, valence amplifies acquisition.
- 2026-08-07 (ruling #14), CONCEPTS MUST NOT HAVE FEATURE EDGES. The draft
  never says "the Concept's edges." A candidate is a Concept together with
  one of its FeatureGroups, and the scored edges belong to the FeatureGroup.
  abstraction.tex meets the same standard through one mediation sentence at
  its channel definition, which additionally glosses "an ancestor's edge on a
  channel" as the edge that ancestor holds it through -- the phrase the
  inheritance and override machinery needs and cannot avoid.

The rulings abstraction.tex turns on, beyond the shared list: #5 (structural
inheritance, an individual is a maximally specific child, and a child earns
an overriding edge when its observations diverge), #2 (mereology is part of
the theory and the v9 pseudocode's PartEdge drop was an error -- the draft
states that part-whole hoists and is inherited as an ordinary relationship
channel, so the drop is not propagated by silence), #4/#7 (values are
continuous only and categorical machinery is dropped, which is what blocks
the tex's red/above/fast question), #15 (the encounter is the life of one
tracked FeatureGroup, which supplies the boundary the fresh-child
arbitration needs), and #13, whose LOCUS clause is a live problem for this
draft -- see decision 10 below.

The rulings prediction.tex turns on: #13, prediction monitors on matched
instances -- accumulation, and sufficient disconfirmation reopens identity.
The locus clause matters and the draft was wrong about it in an earlier
version: a scene commits ONE Context, so the two dogs of #13's example (near
bowl, chasing frisbee) are not in different Contexts. What the draft can no
longer claim is the repair an earlier version reached for. Under D7 option
(a), which this draft adopts, the Transforms on a (Concept, Context) pair are
the same set for both instances and the criteriality argmax is a function of
(C, K) alone, so the two receive the SAME transform; what differs is only
that each instance carries its own monitor and its own record. Ruling #13's
own example is therefore not deliverable under (a). That is a genuine
conflict, marked [CONFLICT] in prediction.tex and carried as author decision
7 below. Also #11 (Context membership derived through
Relationship nodes), #9 (spreading activation the mechanism, co-activation
the resulting state -- clearing the novelty hypothesis is the nomination
FILTER applied to a co-activated set, not what co-activation means), #8 (the
Normal-Gamma shape keeps the name alpha, so the monitor's rate is written
alpha_r), and the 2026-08-07 ruling (bifurcation is acquisition and writes
what acquisition writes; spec 5.2 adds that a bifurcated Concept is born
richer than a freshly acquired one, because the record it materializes from
already contains behavior). The two files state that once, in
matching-acquisition.tex, and prediction.tex points at it rather than
re-listing the parts -- an earlier version listed three there and four here.

--------------------------------------------------------------------------
## Open items marked in the files

[FORK] marks the primary unresolved question in matching-acquisition.tex,
from
tmp/concept-feature-edge-ruling.md section 5: whether a FeatureGroup is
re-matchable sculpted structure with per-encounter instances recorded
separately (which l.360 and l.362 appear to require, since criteriality and
the Normal-Gamma both presuppose repeated matching), or the per-encounter
instance itself (which l.196 states). Four passages depend on it and are
marked.

The draft is NOT fork-neutral, and does not pretend to be. The
multi-FeatureGroup capability ("distinct appearance modes of one kind"), the
Concept-to-FeatureGroup criteriality term w(C -> F), and the inner max in the
argmax are all Fork-A-only. They are written behind an explicit conditional
("If FeatureGroups are re-matchable sculpted structure...") and carried by a
[PROPOSAL] marker, so that under Fork B or under one FeatureGroup per Concept
the conditional simply does not fire and the display collapses to the
single-bundle form. The combination rule itself -- max over a Concept's
FeatureGroups -- and the normalization of w(C -> F) are the open SECONDARY
question of the ruling doc's section 5 and are marked as such.

[PROPOSAL Dn] marks decision-packet items still unruled. In
matching-acquisition.tex: D1 (Good-Turing reserved mass, tempered priors),
D2 (birth counts fold in Beta(1,1)), D3 (symmetric novelty hypothesis,
background statistics as graph state), D6 (additive log-likelihood-ratio
composition). In prediction.tex: D7 (transform conditioning -- bold
criteriality-argmax selection and the fallback ladder, and see author
decision 7 below, which is what makes D7 urgent rather than routine) and D8
(the monitor boundary's form and valence's effect on it).

Localization (per-context novelty ledgers) is NOT a D1 item and is no longer
marked as one. D1 covers the Good-Turing rate and the tempered priors; the
decision packet lists context-conditioned novelty rates among the items
deliberately EXCLUDED, as footnote-scale future work, while state doc
correction 12.22 requires contextual localization. See below.

[PROPOSAL AB-n] is abstraction.tex's own register and is defined there: item
n of research/abstraction-mechanism-draft.md section 11's numbered AUTHOR
DECISIONS list (1-31), all unratified by that document's own header. It is
not used in the other two files. See the abstraction.tex section above.

[PROPOSAL SM-n] in prediction.tex marks items from the shadow-monitor
register, all unratified: SM-1 (monitors trigger all structural revision),
SM-2 (the self-measured centered band and its two declared conventions),
SM-3 (betting form and null scope), SM-4 (live-committed cross-scoring, with
frozen-at-nomination rejected), SM-5 (mutual per-stream testing), SM-6
(read-only counterparts), SM-8 (nomination roster, top two only), SM-10
(per-channel certificates and their four states), SM-11 (execution selector,
including the all-open deferral), SM-21 (the distinctness instrument, cited
in the empirical paragraphs), SM-22 (starved-stream reversibility cap),
SM-23 (certificates bind arbitration). WITHIN THE SHADOW-MONITOR MATERIAL,
two items carry a bare [PROPOSAL] with no number because none exists in the
register: the interval null itself (section 2.2) and the both-beat-fallback
guard (section 2.4). Bare [PROPOSAL] markers elsewhere in prediction.tex are
ordinary Claude proposals against the spec or the tex and are not register
items at all.

--------------------------------------------------------------------------
## Author decisions these drafts surface

Thirty-one items. None is resolved in the drafts; each is marked in its file
with [CONFLICT], [OPEN], [FORK] or an explicit AUTHOR DECISION note. Items 1-4
and 21-22 are matching-acquisition.tex; items 5-8 are prediction.tex; items
9-20 are abstraction.tex; items 23-31 are context-matching-acquisition.tex.
Items 10, 11, 12, 15 and 16 are CROSS-FILE and cannot be ruled for one file
alone, as are 27 and 30. Items 21 and 22 were surfaced on 2026-08-09
while expanding the priming bonus and the Contexts paragraph at the author's
request; both are consequences of ruling #11 that the architecture spec, dated
after the ruling, never propagated. Items 23-31 were surfaced on 2026-08-10 by
splitting the Context material into its own subsection and developing it; most
are consequences of rulings #11 and #16 that no source has propagated either.

1. RATIONAL MODEL: CONVERGENCE OR CONTRAST? State doc l.39 records a
   convergence -- "we are, in effect, building a graph-native RMC" (also
   l.27, and the mapping table at l.472). Clean-room 00-summary section 3
   excludes the categorization tradition on the ground that it "assumes
   top-down category assignment". Under the source hierarchy the state doc
   wins and the 00-summary's claim is also factually wrong (RMC is
   unsupervised; its cluster count comes from a CRP), so the closing
   paragraph follows the state doc -- but the 00-summary should be corrected
   or the ruling recorded.

2. ONE RULE OR TWO PROCESSES? The introduction's PRIMARY 1 says acquisition
   and generalization are "separate processes at separate rates" and that
   "only a two-process system shows the separation"; state doc Section 9
   agrees. This section derives the same dissociation from one update rule
   applied once versus many times. Both can be true, but the paper has to
   say how, and this draft does not choose.

3. LOCALIZATION OF THE RESERVE: state doc 12.22 requires it; the decision
   packet excludes it as future work. The draft keeps it, marked pending.

4. FIRST CONTACT (canon-flagged, unformalized). State doc 12.22's open
   wrinkle: at true first contact the Context is barely recognized, so the
   reserve must compound context-match uncertainty with the matched
   Context's own history -- total novice equals unrecognized context equals
   near-maximal reserve. The draft states the gap in one short paragraph
   rather than delivering the global rate, which is what the previous
   version did. The author should decide whether the paper carries the open
   item or omits it.

5. THE MONITOR'S LOCUS. Ruling #13 attaches monitors to the INSTANCE, "not
   to the Concept as a type", and explicitly leaves open "whether a
   concept-level aggregate monitor also exists". The equivalence monitor is
   keyed to a PAIR OF STRUCTURES and its streams aggregate over all
   instances committed to each. That is not a contradiction -- a different
   instrument answering a different question, in the space #13 left open --
   but the shadow-monitor draft frames its amendment to #13 as a
   DIRECTIONAL generalization (difference to difference-plus-sameness) and
   never surfaces the locus shift. The author should rule on the locus.

6. THE ABSTRACTION TRIGGER: DOES THE CERTIFICATE PARTITION REPLACE THE
   STATE DOC'S? The tex's abstraction subsection does name a trigger
   ("co-activation during matching leads to abstraction"); what it lacks is
   a rule for deciding what is common and when it is enough. The state doc
   fills that slot already. l.202 specifies a conjunction of three legs --
   reify or abstract only when the shared node pays for itself: recurrent
   AND economical (category utility, F = complexity - accuracy) AND at a
   discontinuity (the tight-and-gapped co-activation set, the Rosch
   activation gap of ruling #9). l.204 already makes the no-ontology-search
   argument for that mechanism: "the co-activation set IS the candidate
   parent, already scoped to the competitors by the retrieval that
   recognition ran anyway." The certificate-read partition prediction.tex
   proposes would REPLACE the state doc's trigger, not fill a gap, and it
   re-argues a point the state doc already argues. The state doc is source
   #2 and the shadow-monitor draft is supporting material, which cannot
   supersede it. Marked [CONFLICT] in the file; not resolved there.

7. D7 VERSUS RULING #13, and this is the sharpest of the eight. Ruling #13
   requires that two instances of one Concept in ONE Context carry
   different predictions -- the dog near the bowl and the dog chasing the
   frisbee. Decision-packet D7 option (a), which these drafts adopt because
   it preserves the tex's edge inventory, keys Transforms to (Concept,
   Context) pairs; spec 7.1's selection is then an argmax over smoothed
   criteriality on those pairs, a function of (C, K) alone with no
   per-instance term. Two instances in one Context therefore receive the
   SAME transform, and relation conditioning enters only indirectly through
   the context-marginalized fallback rung. Ruling #13's own example is not
   deliverable under (a). D7 option (b) -- re-keying Transforms to
   relation-value predicates -- delivers it directly and is a change to the
   tex's stated edge inventory. Spec 10.6 sidesteps the question by putting
   the two dogs in different, MORE REFINED Contexts
   ("park-with-frisbee-aloft"), which "a scene commits one" forecloses. The
   author must rule on D7 with #13's example in front of them; the draft
   states only what (a) delivers and marks the conflict.

8. THE CONTEXT-MARGINALIZATION RUNG'S WEIGHTS (open design choice, not a
   source conflict). The rung wants weights for the Concept's OTHER
   Contexts -- the ones holding the Transforms it will use. Matching can
   only supply scores for the Contexts the current scene's comparison
   consulted, and those two populations do not coincide: the rung fires
   only when the current (C, K) pair is empty, so the transform-bearing
   Contexts it wants typically were not retrieved. Spec 7.2 accepts the
   narrowing by normalizing weights over the consulted set, which silently
   drops every transform-bearing Context the scene did not retrieve. The
   alternative -- scoring the Concept's other Contexts on demand -- is a
   retrieval cost the complexity paragraph of matching-acquisition.tex
   would have to acknowledge. Marked [OPEN] in prediction.tex.

9. THE MERGE DEPENDENCY, and it is PRIOR TO EVERY OTHER ITEM BELOW. The
   sameness comparison abstraction.tex extends -- the merge test, its dead
   zone, its self-measured hysteresis -- exists in NEITHER
   emergent-concepts.tex NOR the state doc. It is architecture-spec.md 8.3
   plus shadow-monitor-merging-draft.md, both supporting material. The draft
   is built as a "third answer" to a two-corner comparison; if the paper does
   not carry a merge mechanism, there is nothing for it to be a third answer
   TO, and the whole subsection must present the three-way comparison as new
   machinery. Six structural operations (merge, hoist, dissolve, adopt,
   evict, devolve) are described in the draft; only hoisting and inheritance
   are named in the tex at all, and none of the six is specified there.
   matching-acquisition.tex states the same fact from the other side: the
   third bookkeeping rule of its reserved-mass ledger "requires merge, which
   the tex does not currently have."

10. THE MONITOR'S LOCUS, CONTINUED FROM ITEM 5 -- rule them together.
    abstraction.tex introduces three further STRUCTURE-keyed accumulators
    over committed observations: W_over(child, channel), the membership
    advantage that drives eviction, and the pooled-versus-separate placement
    statistic over a whole sibling set. Ruling #13 attaches monitors to the
    INSTANCE, "not to the Concept as a type", and leaves the concept-level
    aggregate open. If the locus is ruled strictly instance-level all three
    need rehoming; if the aggregate exists, abstraction.tex is where it first
    appears and should say so.

11. THE THIRD DECLARED CONSTANT, and the band anchor beneath it. CROSS-FILE.
    matching-acquisition.tex tells the reader there are exactly TWO declared
    exceptions (the retention rate and the valence scale). abstraction.tex's
    one-fluctuation band multiplier is a third, and the draft says so in body
    prose; typed as they stand the two subsections give a reader two counts
    of what the architecture declares by hand. Either that list becomes three
    or abstraction.tex's sentence is wrong. Underneath it is a real source
    conflict: abstraction.tex's eta is the UNCENTERED running mean absolute
    increment, while SM-2 adopts the CENTERED MAD and REJECTS the uncentered
    form by name and with argument (it absorbs the drift under test and
    hollows the directional nulls). Only the 1.0 multiplier is common. SM-2
    also records that the multiplier does real work -- it fixes the Ville
    zone at rho >= 0.798 and, under SM-3's model-scoped reading, the
    ~27-event trigger clock. A fourth declared convention is the uniform
    prior over the two channel placements, which is what fixes the placement
    tax at exactly log 2.

12. THE BOUNDED-PRIOR GUARANTEE, HARMONIZED. CROSS-FILE.
    matching-acquisition.tex offers the bounded attendance prior as a safety
    guarantee -- "a frequently used Concept can never absorb a genuinely
    distinct newcomer on habit alone". abstraction.tex's worked
    counterexample is that same bound doing exactly that: ~3.9 nats of prior
    against ~3.0 nats of likelihood deficit, and it is self-reinforcing,
    because each misrouted commit feeds the child's attendance and never the
    parent's. Both sentences are individually true (the escape hatch is "any
    sufficient evidence differential", and this case has an insufficient
    one), but the paper cannot carry both rhetorics unqualified. The minimal
    repair is to end that sentence at "defeats popularity" and add "What
    counts as sufficient is not negligible, and Section \ref{sec:abstraction}
    works the case where it is not met."

13. THE ABSTRACTION TRIGGER VERSUS THE STATE DOC'S THREE LEGS. Same class of
    move as item 6, and the draft says so. State doc l.202 specifies a
    CONJUNCTION of three legs (recurrent AND economical AND at a
    discontinuity) and l.204 specifies the co-activation SET as the candidate
    parent. The three-way comparison delivers the economical leg only, treats
    recurrence as a magnitude, tests gappedness nowhere below the co-active
    set, and is PAIRWISE. Under the source hierarchy this REPLACES a source-#2
    trigger rather than filling a gap. The other side is on the record too
    and the draft carries it: ruling #9 itself identifies the activation gap
    with the Rosch discontinuity, and abstraction-mechanism-draft.md 3 claims
    the leg on that ground. The distinction the author is ruling on is
    whether consuming a gap's EXISTENCE (both structures clear novelty) is
    reading its SIZE.

14. WHICH INSTRUMENT RENDERS THE VERDICT (SM-1), and it is the single largest
    unresolved item in the abstraction material. The three-way argmax over
    RETAINED RECORDS and the per-channel certificates of prediction.tex are
    two answers to one question; the sources do not agree on which fires
    structure; the system actually measured is a hybrid. SM-1's options are
    (a) monitors trigger ALL structural revision -- WHICH THE REGISTER ITSELF
    RECOMMENDS, and under which the three-way argmax cannot fire anything;
    (b) monitors required only for DESTRUCTIVE edits; (c) record comparisons
    demoted to nomination heuristics. Ratifying (a) or (b) also adopts "no
    snapshot comparison ever fires a destructive revision" as a stated
    principle, which no draft currently carries. The two also DIFFER ON THE
    SAME DATA: the record rule sends ties and weak evidence UP to the parent,
    the certificate rule sends open and dead channels DOWN to the children,
    and the campaign's false merges ran through exactly that difference. A
    second, linked question (author, 2026-08-08, unanswered): whether
    abstraction should compare remembered OBSERVATIONS or accumulated EDGES.
    If the intent is edges, the instrument that implements it is the monitor
    (SM-4), which makes these one question rather than two.

15. THE FEATUREGROUP A HOIST NEEDS, and it has no description anywhere.
    Ruling #14 removes Concept-to-Feature edges. The tex's own bullet says a
    new level "hoists up the common contexts, FEATURE GROUPS, and transforms"
    -- whole FeatureGroups move. abstraction-mechanism-draft.md partitions
    per CHANNEL, so a hoist can take some feature channels and leave others,
    which no whole-FeatureGroup move can express. Both cannot hold. If the
    channel partition is right, the parent needs a FeatureGroup of its own,
    minted when? related to the children's how? If the tex's wording is
    right, feature channels are not independently placeable. This interacts
    with the [FORK] above: under the per-encounter reading there is nothing
    durable at the FeatureGroup level to hoist at all. It also blocks the
    factorization display, which quantifies over the parent's feature
    channels. CROSS-FILE and required before abstraction.tex can be typed.

16. WHAT THE HOIST DOES TO CONTEXTS, and whether reification may feed the
    trigger. Two separate tex conflicts. (a) tex l.610 says whole CONTEXTS
    hoist and l.611 says children INHERIT contexts, while
    abstraction-mechanism-draft.md 2.4 says children KEEP their context
    participations and its channel roster has no context channel at all;
    under ruling #11 the three reconcile only if "hoisting a context" means
    hoisting its relationship channels, and that reconciliation is Claude's,
    in no source. (b) research/reification-for-abstraction.md proposes
    reification as a SECOND TRIGGER feeding the same comparison, and is
    explicit that this requires amending the tex's sentence separating the
    two mechanisms. Its own verdict is PARTIAL: the reach argument survived
    five adversarial rounds, but nothing was run, it fixes none of the four
    measured problems, and its enumeration step ignores edge strength --
    which is what the tex and ruling #9 both say the reification grouping IS.
    The draft states the gap and does not cross the line.

17. WHETHER THE PAPER CARRIES THE RED/ABOVE/FAST ITEM AS OPEN, or drops the
    assertion. tex l.608 and l.623 assert that features, relationships and
    transforms are themselves abstracted out to become concepts; tex l.612
    asserts transform-to-concept abstraction; tex l.615's TODO asks the same
    question. Nothing in the draft answers it, and the supporting record
    concludes it is closed by rulings #4 and #7 -- there is no node for a
    region of a value law to be about -- so what is missing is a
    vocabulary-growth event that has not been designed. The paper should
    either carry the open item or drop the assertion.

18. THE NOVELTY-MASS PARTITION, required by an invariant and stated in no
    source. Once a hierarchy exists, each parent adds a "fresh child of P"
    rung with its own prior. matching-acquisition.tex makes mass conservation
    load-bearing (sum_C pi_C = 1 - p_new; p_new stays a probability only
    because N_1 never exceeds n). abstraction.tex therefore states that the
    per-parent sub-ledgers PARTITION the reserved mass rather than adding to
    it. AB-7 specifies per-parent localization without saying how the mass
    divides, and the per-context analogy the draft reaches for is the
    conditional-rate reading, which is the one that breaks the invariant.

19. BIFURCATION CHILDREN'S PARENT LINK (AB-12). abstraction.tex's dissolution
    pin presupposes that a bifurcation child HAS a parent. author-rulings.md
    still lists the opposite as the standing position: "Bifurcated variants
    currently carry NO parent link (the recorded families-are-discovered
    decision)", with the sibling reading noted only as something the author
    may prefer. Without a parent there is nothing for the pin to protect.

20. LENGTH AND PLACEMENT of abstraction.tex, and it is editorial rather than
    theoretical. 8,310 body words against 4,693 and 4,856; three compression
    passes are spent and what remains is mechanism, conflicts, decisions and
    measured results. The levers are structural: move "What has been
    measured" (1,140 words) to an empirical appendix, take the two-subsection
    split the file header offers, or accept the length. Two smaller
    placement items ride with it. (i) PLACEMENT DECISION 1's other half:
    prediction.tex's "What the certificates buy" duplicates the structural
    operations abstraction.tex describes and should be trimmed to the
    certificate STATES plus a pointer, and its "An open dependency" paragraph
    should move here or stay with a pointer -- the duplication is deliberate
    in the drafts and must not survive into the tex. (ii) ORDERING: this
    subsection sits at tex l.607 while Prediction sits at tex l.629, so every
    monitor-family term abstraction.tex borrows is introduced after it, and
    prediction.tex forward-references \ref{sec:abstraction} in the other
    direction. The draft glosses each borrowed term at first use rather than
    reordering anything, and the ordering question stays the author's.

21. WHICH TERM CARRIES THE MEASURED GEOMETRY? Ruling #11 replaced the
    Context-to-Concept presence factor with a relation-derived one. The
    replacement in tmp/matching-math-relation-based.md has three cases, and
    its top case -- partner already resolved, so the Context supplies the
    expected geometry as well as the expectation -- is p_r * St(d). That is
    evidence about the current observation, not a prior. Two consequences.
    (i) It is the same quantity spec 3.1's interpretation weight already
    scores separately as the relation term w_rel(g,h), so carrying it in the
    priming factor as well double-counts every relation whose partner is
    resolved. (ii) It is unbounded in the number of resolved partners, so it
    is not covered by the boundedness argument the bear-in-the-kitchen case
    rests on -- spec 3.3 and 00-summary 5.6 both call the priming factor
    "bounded" without saying bounded by what. The draft states the priming
    bonus as the expectation part only (the noisy-OR middle case), normalized
    by q_C, and flags the rest. The author has to say whether priming carries
    presence only and w_rel carries the geometry, or one term absorbs the
    other.
    Related and smaller, recorded in the same comment: log(1/q_C) is the
    honest upper bound on the noisy-OR form, which is finite but grows like
    log(number of scenes) for a rare Concept. The property the bear argument
    actually uses is that priming does not grow with the number of features
    observed, and that is what the draft claims.

22. RULED 2026-08-10, ruling #16: ContextRelationships are between
    FeatureGroups. Kept on the list as a pointer, since the item was open for
    two days and the drafts changed under it. It began on 2026-08-09 as "the
    count ladder contradicts ruling #11", became "what does a
    ContextRelationship relate?" when the author observed that Context
    membership is derivable from the matching assignment, and closed when the
    author ruled. The drafts were already written on the FeatureGroup reading
    and now cite #16 rather than flagging a conflict.
    What it settled and what it left: membership needs no storage, because a
    Context aggregates a ContextRelationship, the relation relates a
    FeatureGroup, and matching has already resolved that FeatureGroup to a
    Concept. Spec 4.3's count ladder therefore stops being a forbidden
    Concept-to-Context edge -- the count is read off the assignment, and a
    ladder would store only the Context's expectation over it. Two things
    stay open and are recorded in the ruling: what a FeatureGroup is
    (ruling #14's question, still live -- the author's 2026-08-10 objection
    is that a FeatureGroup tracks an instance's physical features while an
    instance is also a constituent of its relationships, so the two may not
    be co-extensive), and what makes a ContextRelationship the same stored
    relationship across two visits to one Context, which depends on it.

23. THE RELATION-PRESENCE DENOMINATOR: THE NODE EXISTS, THE WIRING DOES NOT.
    matching-acquisition.tex makes the symmetric absence denominator
    load-bearing in body text, with an audited anchor (-2.54 against +3.70,
    the gap being nine occluded features times log 2). That argument
    transfers one level up, so the Context-level absence term needs a
    background rate. Spec E1 posits background nodes "per relation type" and
    defines role (i) as the presence Beta "whose mean q_f is the denominator
    of every presence term in every score", and spec 4.1 calls the relation
    terms "relation LLRs" -- a ratio needing a denominator. But NO source
    says the presence side of that node is the denominator of the
    Context-level presence terms; spec 4.1 substitutes count-ladder terms
    against the duplication ladder q_j instead. The author must supply the
    wiring, adopt the ladder, or declare the level asymmetric and accept the
    consequence. (An earlier draft claimed no source supplied the rate at
    all, and proposed deriving it from the participants' own q_C. Both were
    wrong -- the derivation gives the rate at which a relation could be
    MEASURED, not the rate at which one HOLDS -- and both are recorded as
    rejected in the file so they do not recur.) This also makes the
    Context-level derived zero contingent: without the denominator, nu_K's
    zero is a vacuity rather than a cancellation.

24. IS A RELATION AN EDGE OR A NODE? Spec 5.1 orders structures "EDGE
    (feature edge, relation ValueEdge, count rung) < TRANSFORM < CONCEPT <
    CONTEXT" and its EDGE rung explicitly covers "new relation ValueEdges
    within an EXISTING context" -- a relation IS an edge, which is what puts
    a new relation on the cheapest rung. The tex makes it a NODE: the
    sculpted-edge list at l.351-352 carries TWO edges per relation, fig:context
    draws the Context aggregating relation nodes, and rulings #11 and #16 both
    speak of Relationship nodes. Both cannot be right about what an acquisition
    writes, and the difference is not cosmetic -- a count rung stores "expects
    a bear at all" while a ContextRelationship stores "expects a bear-to-counter
    distance of about d". The draft states the ladder placement and marks the
    ontology [CONFLICT].

25. HOW THE ATTENDANCE PRIOR AND THE TRANSITION TERM COMPOSE. Spec 4.1 ADDS
    both -- S(K) = log[(1 - p_new|prev) * (a~_K + 1)/Z_K] + log P_trans(...)
    + evidence -- so each divides mass between incumbents and novelty and
    adding their logs prices the novelty escape twice. Yet the same section's
    S(nu_K) carries NO transition term, which is the asymmetry its own prose
    says the single-distribution form exists to prevent. And
    matching-acquisition.tex's mass-conservation invariant (sum_C pi_C =
    1 - p_new), which that section makes load-bearing, has no stated
    Context-level counterpart. The draft states the sum the spec states and
    invents no repair.

26. THE CONTEXT LEDGER'S CREDIT RULE, and what it costs. Section
    matching-acquisition.tex derives three bounds -- the ~3.9-nat prior gap,
    the 1/(H+2) floor under the reserved mass, the log(H+2) cap on the price
    of acquiring -- from a mass credited at most once per clock event, which
    is what makes the fixed point H. A Context is credited once per SCENE
    while the clock ticks once per ENCOUNTER (ruling #15), and many scenes
    pass within one encounter, so a~_K's ceiling is not H and NONE of the
    three bounds is inherited at this level. No source supplies the Context
    ledger's credit rule; spec 4.1 says only "per-context attendance ledger
    entries a~_K with the same tempering and floor". Marked [OPEN].

27. HOW MANY ROUTES CREATE A CONTEXT -- and is exception-carving one of them?
    CROSS-FILE with prediction.tex. Spec 4.1's DECISION line is a disjunction:
    "Acquisition fires when nu_K wins, OR (tex rule) when a concept was matched
    by the slow path with no associated context". State doc 12.10 and 9B
    reconcile the second as cold start ("cold-start context formation IS this
    reserve winning"), but that reading covers the agent's first scene and not
    the case the rule literally names -- a Concept that has never participated
    in any Context in an agent holding many. Separately, state doc 5A and 5.3
    make a strong-prediction failure ACQUIRE "a new Context + transform for the
    same concept -- identity never changes", while spec 5.1's ladder routes an
    unexplained delta to a TRANSFORM and never to a Context. State doc 12.23's
    C+E loop is the record's account of how the two connect -- reserve set at
    predict time, spent at failure time -- but it supplies no SCORING account
    of what the failure changes such that nu_K then wins. The draft states all
    three routes and chooses none.

28. THE WINDOW'S CLOSE: SALIENCE OR CLOCK? The draft says windows close at a
    cadence dictated by salience, which is the architecture spec's
    ("a 'tick' is one salience-cadence step ... not on a clock"). The tex at
    l.217 illustrates the window as "seconds or milliseconds", which reads as
    a clock. Supporting material cannot outrank the tex, so one of the two
    should give.

29. WHAT A CONTEXT-LEVEL RESERVE IMPLIES, AND WHAT #12 ACTUALLY LEFT OPEN.
    Ruling #12 declines to say whether the same construction governs Context
    acquisition. That a Context-level reserve EXISTS is not in doubt -- state
    doc 9B places one at every stratum -- so what is unruled is narrower:
    whether the Good-Turing estimate, the ledger and the argmax are what
    implement it. The subsection assumes they are, following spec 4.1, and
    says so. Note also a vocabulary tension: ruling #10 predates #12 and says
    "a clear mismatch ACQUIREs a new Context", threshold idiom #12 abolishes
    at the Concept level. Compatible if read as "novelty won", but the paper
    should not carry both idioms. This must be ruled together with
    abstraction.tex's AB-15, which extends the pricing to the Context tier --
    the three drafts must not differ.

30. THE LOCALIZATION HORIZON CONTRADICTS THE COMPANION. CROSS-FILE, and
    flagged in BOTH files. matching-acquisition.tex's Localization paragraph
    says "returning home restores conservatism immediately rather than after a
    period of re-learning". The gym campaign's final report 3.3(e) records the
    opposite: per-Context prior masses "decay on the shared global attendance
    clock, so a Context inactive for ~100 events loses ALL its local mass --
    cross-tenure in-context recall is unprotected as written". Either the
    companion's sentence is qualified to within a horizon, or the Context
    ledger is exempted from the shared clock, which is a commitment no source
    makes. Neither file was silently changed.

31. VALENCE: THE NODE IS CONFINED, THE BONUS IS NOT. Ruling #6 confines
    valence NODES to Contexts while extending the AMPLIFICATION to "new
    concept/context structure", and tex l.504 agrees ("an amplification signal
    for concept and context acquisition"). So the multiplier is not confined
    to the Context level and the drafts do not confine it. If the author
    intends valence to reach acquisition only through the Context comparison
    -- the tidier reading of "valence reaches concepts only through the
    contexts it tags" -- that is a further ruling, and it changes what
    matching-acquisition.tex's Valence paragraph may say. Rides with
    prerequisite 6 below, which already owes tex l.505 an amendment.

Also surfaced by abstraction.tex, and not given numbers because each is
recorded at its point of use rather than needing a ruling of its own: the
Cobweb positioning (matching-acquisition.tex's "Relation to categorization
models" paragraph does not list Cobweb and should -- the state doc names
"Cobweb/category-utility" as a grounding and says "our F = complexity -
accuracy IS their cognitive economy" -- so the two paragraphs should be
written together or merged into Positioning); state doc 6A's three-channel
retrieval, which is theory record but is not computable from
matching-acquisition.tex's features-only slow path or from abstraction's
summed argmax score; the three figure placeholders and the mandler citation
that typing the draft removes; and three items the design record fixes that
the draft does not carry -- decay under inheritance (which belongs with the
Retention section), ledger registration at birth, and override founding at
hoist.

--------------------------------------------------------------------------
## Dependencies before these can be typed

Labels the drafts reference that the tex does not yet define:
  \label{sec:forgetting}  -- on Retention / Forgetting (tex l.599)
It is flagged inline at the point of use in matching-acquisition.tex.
\label{sec:prediction} is now SUPPLIED by drafts2/prediction.tex, which
carries it on its own heading; it belongs on the tex's Prediction subsection
(tex l.629) when that draft is typed in. \ref{sec:sculpting} already
resolves; \label{sec:abstraction} is carried by BOTH the tex's current
subsection heading and drafts2/abstraction.tex's, so it keeps resolving
whether or not that draft is typed in, and tex l.427 depends on it. sec:matching
and sec:acquisition are both carried on matching-acquisition.tex's heading --
which also repairs the currently dangling \ref{sec:acquisition} at tex l.372.
Every \ref in all three files therefore resolves against the tex plus these
drafts, with sec:forgetting the single outstanding target. abstraction.tex
does not reference sec:forgetting, though decision 20's decay item is the
place where it would want to.

prediction.tex also assumes the tex's fig:concept-structure (tex l.597-628)
stays where it is, in the Prediction subsection, unchanged.

Prerequisites elsewhere. Items 1-5 are unchanged from
drafts1/amendments-elsewhere.md; items 6 and 7, and the homeless-text note
after them, were carried by that file and were missing from this README.

1. Sensory Input, item 4: extractor calibrated ranges and noise floors
   (R_f and sigma_f). The base density g_0,f and the birth-state sigma_f
   both forward-reference this sentence.
2. Sensory Input, item 5: a DIFFERENT prerequisite -- Feature nodes carry a
   running Beta tally of their own background presence, whose mean is q_f.
   The draft depends on it for every denominator in the score. (This README
   previously described items 4 and 5 as one thing.)
3. Probabilistic Edges, item 1: the birth-state sentence folding the innate
   Beta(1,1) into stored counts. Without it the absent term is log 0 for a
   fresh edge.
4. Appendix A Edge pseudocode, item 2: the matching init values.
4b. Retention / Forgetting, tex l.599: THE DECAY RULE ITSELF. Added
   2026-08-10 on the author's observation that the formula is never
   articulated. The subsection currently says only that "the effective
   evidence kappa and the presence counts decay towards a plasticity floor"
   -- no functional form, no rate. matching-acquisition.tex derives three
   quantitative claims from both: the bounded prior gap
   log((a_max+1)/2) ~ 3.9 nats, the ceiling n_max = 1/(1-rho) on the
   encounter window, and the floor 1/(n_max+2) under p_new. None is
   checkable, and none can honestly be called "derived rather than chosen",
   until the Retention subsection states that decay is geometric by a factor
   rho per attendance event on a global clock, with the attended structure
   incremented by one, floored at the founding state. The draft now states
   the rule at its first use and marks it as owed to that subsection.
   Note that the constants ledger classifies rho_ret as "framework-level,
   from the tex's Retention section" -- inherited from a section that does
   not supply it. Note also the symbol collision the draft flags: the
   attended-use count a~_C sits next to the Beta presence count a on an
   edge, and the paper should choose a cleaner letter.
5. Sculpting update, Notes: the beta floor beta >= alpha * sigma_f^2.
   NOW ALSO LOAD-BEARING FOR abstraction.tex, which calls it the variance
   floor: the founding replay enforces it at every step, and it is what makes
   the closed-form marginal likelihoods an approximation rather than the
   definition wherever readings repeat at the sensor's quantization grain.
   Until the sentence is typed, abstraction.tex names an object the paper
   does not define. It is a DIFFERENT object from the extractor's noise floor
   sigma_f of item 1.
6. Sensory Valence, tex l.505: "Valence also acts as a multiplier on the
   novelty threshold" needs amending to a multiplier on novelty's prior odds
   (equivalently, an additive bonus on the log-scale score). As it stands,
   this section abolishes threshold vocabulary and then points the reader at
   a subsection that still uses it.
7. Probabilistic Edges, tex l.360: "an expected-but-absent relationship ...
   contributes 1 - a/(a+b)" is the raw likelihood factor; the draft's absent
   term is the background-normalized log ratio. Not a contradiction, but the
   author may want to harmonize the wording.

Homeless text: tex l.424, "Concepts are the locus of predictability and
transferability ...", sits inside the subsection this draft replaces and does
not survive into it. The claim lives on in the introduction's principles list,
but if the author wants the sentence kept it needs a new home -- the opening
of Prediction is the natural candidate.

Spec divergence to resolve when ruling on D3, flagged in
amendments-elsewhere.md and not previously carried here: the drafts update the
background tally q_f "on every bound FeatureGroup" (only attended, bound
features feed the statistics), while spec 1.2 / E1 says the presence
background is "a Beta sculpted on EVERY extraction event". (Corrected
2026-08-10: this previously cited E4, which is the attendance ledger and says
nothing about extraction. context-matching-acquisition.tex inherited the
miscitation verbatim and its copy is fixed too.)

Citations. prediction.tex cites two keys, both already in references.bib:
friston_free_2006 on the prediction-error resolution paragraph, and
Kahneman_Treisman_Gibbs_1992 on the object-file sentence in "Why bold
commitment needs a monitor". kalal_tracking-learning-detection_2012 is cited
in matching-acquisition.tex, on the encounter definition; drafts1 carried a
tracking preamble at the opening of Prediction and drafts2 drops it, since
matching-acquisition.tex now covers that ground. Ville 1939 remains a
CANDIDATE REFERENCE: the \hl{} placeholder in prediction.tex is deliberate,
the anytime-valid sequential testing / e-value literature behind it is not
yet read or vetted, and no bib entry was added.

abstraction.tex cites NOTHING and adds no bib entries. It does, however,
consume one existing citation and adds three candidate-reference blocks.
CONSUMES: typing it over tex l.607-627 deletes \citep{mandler_perceptual_2000}
at tex l.617, the subsection's only citation; the draft marks this as a
[DEPENDENCY] and asks the author whether it reattaches to the
developmental-ordering sentence or moves elsewhere, rather than placing it
unasked. It also deletes three figure placeholders (tex l.619, l.620, l.627)
and the iterative subsection's "Example: TODO" at l.626, likewise marked and
not silently dropped. ADDS AS CANDIDATE REFERENCES, none in references.bib
and none vetted: Rosch et al. on basic-level categories, cue validity and the
convergent criteria (the draft makes a NAMED attribution in prose, which a
submitted paper cannot carry uncited -- either the citation is vetted or the
sentence is rephrased without the name); the basic-level-first developmental
ordering; and Fisher 1987 on Cobweb and category utility, Gennari / Langley /
Fisher on incremental concept formation, and the continuous-attribute
variants, for the positioning paragraph.

Also still true from the drafts1 review notes: Good 1953 is a CANDIDATE
REFERENCE, not yet read and vetted; the \hl{} placeholder in the file is
deliberate and no bib entry was added. The closing categorization paragraph
adds a further block of candidate references (Anderson; Griffiths / Canini /
Sanborn; Ashby & Alfonso-Reese; Nosofsky; Love, Medin & Gureckis), all
uncited and all marked in the file -- references.bib currently has none of
them. If the paper wants to claim the retention rate is an empirically
measured quantity rather than a chosen one, that needs its own citation --
the Retention section's current four citations establish that forgetting is
real and adaptive, not that its rate is fitted. Rubin & Wenzel 1996, Wixted &
Ebbesen 1991, and Ebbinghaus 1885 are candidates.

One figure and one inline marker are affected by the 08-07 ruling and should
be settled before this section is typed around them: fig:edge-anatomy is drawn
and captioned as a "Concept -> Feature edge" (node label, edge label, and
caption all need FeatureGroup), and the \hl{TODO: Features are on
FeatureGroups, not Concepts} marker in the current text is resolved by the
ruling but its rewording waits on the [FORK].

### Tex edits implied by author rulings

Author rulings record the decision; the .tex edits they imply belong here
(author, 2026-08-10). Ruling #16 accordingly carries no propagation list of
its own. Rulings #11 and #14 still carry theirs, and should be moved here if
the author wants the rulings file uniform -- their lists are the two
paragraphs above and the l.384/l.385 items in #11.

From ruling #16, ContextRelationships are between FeatureGroups:

- Edge list l.351: "Concept ~> ContextRelationship" becomes
  "FeatureGroup ~> ContextRelationship". l.352, "ContextRelationship -->
  Context", is unchanged, as is the absence of any Concept-to-Context edge
  that ruling #11 already removed.
- l.217: the paragraph opens on the stream of feature groups and then says
  "The collection of relationships between these Concepts ... create
  Contexts". It should say feature groups throughout. This is the sentence
  that carried the conflict.
- No figure is wrong in substance, but the two that draw this structure
  disagree in vocabulary, and which word wins waits on ruling #14's open
  question. fig:context's caption (l.250) says a Context "captures the
  pairwise relationships ... between CONCEPT INSTANCES" and "each relation
  type relates the concept instances it connects"; fig:episodic-timeline's
  caption (l.339) says "Each Context relates the FEATURE GROUPS present at
  that point in time". Both assert what #16 ruled. Note also that
  fig:concept-instance's caption (l.212), "A concept instance binds together
  the features detected at a spatiotemporal locus", assigns the
  feature-binding role to the concept instance -- the same role l.196 assigns
  to the FeatureGroup. That is evidence bearing on the open question, and it
  is why the drafts cannot pick a word yet.
- Unrelated and free: fig:context's caption at l.250 is missing its closing
  parenthesis.
