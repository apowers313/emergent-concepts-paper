# Concept acquisition & matching: options grounded in psychology/neuroscience

**Status:** REFERENCE + OPEN DESIGN EXPLORATION (author deciding whether to
replace the CRP/reserved-mass mechanism). Supporting material, not authority.
Created by Claude, 2026-07-25, at the author's request to rethink acquisition/
matching from psychology and neuroscience (NOT machine learning), reusing the
Beta/Normal-Gamma edge machinery, disregarding prior CRP-anchored documents.

Built from six parallel adversarial literature surveys (prototype/exemplar/
SUSTAIN; hippocampal CLS + novelty neuroscience; predictive coding/active
inference; grounded cognition + theory-theory; schema/discrimination-nets/ART;
unsupervised construction + Anderson critique). All papers below are CANDIDATE
REFERENCES the author should read before citing, except Anderson, Barsalou,
Tenenbaum (author already reading). Verification tags: [V]=verified via web
search this session; [R]=recalled, confidence noted.

===========================================================================
## The two findings that frame everything

**Finding 1 -- the author's instinct is well-founded: a CRP with reserved
novelty mass IS Anderson's Rational Model of Categorization** (proved by
Sanborn, Griffiths & Navarro 2010 [V]; Griffiths, Canini, Sanborn & Navarro
2007 [V]). It mismatches our stance on five axes:
- hard PARTITION prior (each obs in exactly one cluster) vs our OVERLAPPING,
  graded concepts -- a partition prior structurally cannot represent graded
  multi-membership. Decisive.
- granularity by PRIOR FIAT (the concentration parameter) vs our emergent
  granularity.
- clusters = similarity densities, NOT predictive/causal roles (Murphy &
  Medin 1985 [V]: similarity is insufficient for concepts) vs our identity =
  predictive profile.
- AMODAL clusters (Anderson) vs GROUNDED perceptual concepts (Barsalou 1999).
- crude, order-dependent online approximation (local MAP = 1-particle filter).
So dropping the CRP is defensible on our own commitments, not just taste.

**Finding 2 -- the honest catch: most alternatives RELOCATE the granularity
knob, they do not eliminate it.** SUSTAIN swaps the concentration parameter
for a recruitment threshold tau; ART for vigilance rho; change-point models
for a hazard rate; active-inference "structure learning" for a pre-set pool
of reserve states (Smith et al. 2020 [V] explicitly concede this -- their
"open slots" ARE reserved mass by another name; van Erp et al. 2024 [V] grow
the model open-endedly only by RE-IMPORTING a Dirichlet process). The ONLY
two families that deliver emergent, basic-level granularity with NO such knob
are CATEGORY UTILITY and SIMPLICITY/MDL (below). This is the single most
useful discriminator across the whole survey.

===========================================================================
## The acquire-trigger options (deduplicated across traditions)

### OPTION 1 -- Recruit-on-surprise (predictive-error threshold)  [convergent process answer]
Acquire when the best existing concept's predictive fit is too poor / the
prediction is violated. Appeared in FOUR of six surveys under different names:
- SUSTAIN cluster recruitment: unsupervised = winner activation < tau;
  supervised = winner mispredicts (Love, Medin & Gureckis 2004 [V]; hippocampal
  fMRI support Davis, Love & Preston 2012 [V], Mack, Love & Preston 2016 [V]).
- ART resonance-vs-reset: match < vigilance -> reset -> recruit (Grossberg
  1976 [V]; Carpenter & Grossberg 1987 [V]; Fuzzy ART 1991 [V]).
- Hippocampal comparator / CA1 match-mismatch: mismatch MAGNITUDE, graded
  (Vinogradova 2001 [V]; Kumaran & Maguire 2007 [V]; Duncan et al. 2012 [V]).
- Associative surprise: Rescorla-Wagner error = lambda - sum V [R-high];
  Mackintosh 1975 [V] latent inhibition (novelty gates representation);
  Pearce-Hall 1980 [R]. Cortical MMN prediction error (Garrido et al. 2009 [V]).
- Change-point: large prediction error -> new latent regime (Nassar et al.
  2010 [V]).
EDGE REUSE: the trigger IS the pooled edge surprise -- Student-t -log
predictive density on ValueEdges + the expected-but-absent 1-a/(a+b) term on
PresenceEdges (a literal Rescorla-Wagner error). GRANULARITY KNOB: yes (tau/
vigilance), BUT can be self-calibrated per concept (see cross-cutting #1).
FIT: one-shot YES, online YES, bounded YES, prediction-driven YES, graded YES
in the Bayesian-ART/SUSTAIN form. Best PROCESS fit to our desiderata.

### OPTION 2 -- Category utility / feature-predictability gain  [knob-free granularity]
Acquire when a new concept improves prediction of its members' features, net
of a per-category cost. Gluck & Corter 1985 [V]; Corter & Gluck 1992 [V]
(shows CU locates Rosch's basic level where cue validity fails). Incremental
operationalization (algorithmic cousins, flag as such): COBWEB (Fisher 1987
[V]), CLASSIT (Gennari, Langley & Fisher 1989 [V]).
EDGE REUSE (clean): CU = (1/K) sum_k P(C_k) sum_feat [P(feat|C_k)^2 -
P(feat)^2]. PresenceEdge criteriality a/(a+b) IS P(feat|C_k); the continuous
(CLASSIT) form uses 1/sigma_pred, i.e. our Student-t predictive spread -- a
concept "earns" CU by SHARPENING a feature's predictive distribution. Our
Normal-Gamma PRIOR supplies the acuity floor CLASSIT hacks in, so one-shot
works. GRANULARITY KNOB: NONE -- the 1/K normalization self-regulates count;
this is WHY CU reproduces the basic level. FIT: online YES (incremental),
one-shot YES-ish, bounded YES. WEAKNESS: defined over a PARTITION (use as an
acquisition/retention SCORE, not as COBWEB's partition semantics, to keep
overlap); greedy order-dependence; needs running base-rate (root) edges.

### OPTION 3 -- Simplicity / compression / MDL gain  [knob-free, near-dual of CU]
Acquire when adding the concept shortens the total codelength of experience
(model cost repaid by cheaper encoding of members). Pothos & Chater 2002 [V]
(people prefer the grouping that most simplifies the set, WITHOUT being told
the number of categories); Feldman 2000 [V] (concept difficulty proportional
to Boolean incompressibility).
EDGE REUSE: encoding a feature costs -log P(feat|concept) bits = our edge
predictive terms; Beta-Bernoulli and Normal-Gamma MARGINAL likelihoods are
closed-form stochastic complexity, so codelength(data|concepts) vs
codelength(data|concepts + new) is computable online from the edges.
GRANULARITY KNOB: NONE (model-cost vs data-cost). FIT: principle is often
BATCH (conflict with online/bounded); a greedy-local version is cheap but
reintroduces order-dependence. CU and MDL are two views of one predict-vs-cost
tradeoff.

### OPTION 4 -- Predictive-profile divergence (individuate by role, not features)  [the north star]
A new concept is warranted when a recurring situation supports a coherent,
reusable pattern of predicted TRANSFORMS/CONTEXTS/AFFORDANCES that no existing
concept predicts -- allowing perceptual FEATURE overlap; and DO NOT acquire
for feature-novel instances whose predictive profile matches an existing
concept. The sharpest inversion of the CRP (novelty in predictive ROLE, not
feature-space density). Theory-theory: Murphy & Medin 1985 [V], Murphy 2002
[V]. Barsalou simulators/situated conceptualization 1999 [V], 2009 [V]; ad hoc
categories 1983 [V]. Affordances: Gibson 1979 [V], Glenberg 1997 [V].
Essentialism-as-latent-cause: Keil 1989 [V], Gelman 2003 [V]. Existence proof
that predictive-divergence individuation yields sensible emergent granularity:
Rogers & McClelland 2004 [V] (semantic differentiation waves).
EDGE REUSE: identity = the concept's outgoing edges read as a posterior-
predictive distribution (presence + value + predicted transforms/contexts);
individuation = a DIVERGENCE (e.g. KL / low predictive agreement) between two
concepts' predictive distributions, measured on transform/context edges FIRST,
feature edges second. GRANULARITY: emergent from predictive structure. FIT:
matches our stance point-for-point; one-shot partial; WEAKNESS: these
traditions give a CRITERION, not an online algorithm -- and it needs the
TRANSFORM/CONTEXT edges, which the paper currently defers to the Prediction
section. So this is the guiding principle, not the whole feature-time trigger.
NOTE: CU/MDL (Options 2-3) computed over the FULL predictive profile (not
features alone) = predictive-profile individuation MADE COMPUTABLE.

### OPTION 5 -- Pattern separation vs completion, neuromodulator-gated  [neural substrate + adaptive threshold]
MATCH = pattern-complete onto an existing attractor (CA3); ACQUIRE = pattern-
separate into a new sparse code (DG). The separate-vs-complete decision is a
GRADED comparator signal, gain-modulated by dopamine/noradrenaline -- i.e. the
threshold is neuromodulatory, NOT hand-set. Marr 1971 [R]; Treves & Rolls 1994
[V]; O'Reilly & McClelland 1994 [V]; Leutgeb et al. 2007 [V] (graded rate
remapping); Yassa & Stark 2011 [V]; Bakker et al. 2008 [V]. Novelty gating:
Lisman & Grace 2005 [V] (HPC-VTA dopamine loop); Bunzeck & Duzel 2006 [V]
(absolute novelty); Sara 2009 [V], Takeuchi et al. 2016 [V] (LC-noradrenaline).
One-shot neural existence proof: Bittner et al. 2017 [V] (BTSP -- one plateau
potential makes a place field). Schema-gated fast learning: Tse et al. 2007
[V]. Overarching frame: CLS (McClelland, McNaughton & O'Reilly 1995 [V];
Kumaran, Hassabis & McClelland 2016 [V]).
EDGE REUSE: pooled edge surprise = the comparator magnitude; the Beta/Normal-
Gamma POSTERIOR VARIANCE sets basin width (a broad young posterior tolerates
more deviation before separating = self-scaling vigilance). GRANULARITY KNOB:
adaptive (neuromodulatory gain + posterior variance), not a fixed constant.
FIT: one-shot YES, prediction-driven YES. WEAKNESS: hippocampal traces are
DISCRETE/decorrelated -- graded/overlapping concepts live on the CORTICAL/
familiarity side (Norman & O'Reilly 2003 [V]; Aggleton & Brown 1999 [V]).
Resolution: pattern-separated instance = the discrete one-shot SEED; graded
concept emerges via slow cortical consolidation. Maps directly onto our
fast-acquire (HPC) / slow-sculpt (cortex) split.

### OPTION 6 -- Bayesian model expansion / Occam (reserve-state)  [honest CRP-mirror; useful reframe]
Acquire when a Bayesian model comparison favors adding a state -- a fresh node
at uninformative priors "wins" for a sufficiently surprising datum; consolidate
by Bayesian model reduction. Active inference: Smith, Schwartenbeck, Parr &
Friston 2020 [V]; Friston, Parr & Zeidman 2018 (BMR) [V]; Friston et al. 2024
supervised structure learning [V]; Occam via evidence: MacKay 1992 [R-high].
EDGE REUSE: a "reserve concept" = a node sitting at Beta(1,1) + broad Normal-
Gamma; acquire iff the datum's Student-t surprise under every existing concept
exceeds the flat node's (or the Occam-adjusted evidence gain). USEFUL REFRAME:
the granularity knob becomes the BREADTH OF THE EDGE PRIORS on a fresh node
(broad prior = expensive concept = coarse grain; tight = cheap = fine) -- a
LOCAL, interpretable quantity already in the model, replacing a global
concentration parameter. HONEST WEAKNESS: this is the reserved-mass/CRP by
another name (Smith et al. concede the open-slot pool is pre-set); the field's
only open-ended online version re-imports a DP. Keep as: the formal statement
that acquisition = model expansion, and the edge-prior-breadth reframe of the
knob -- NOT as an escape from the knob.

### CONTRAST / DO-NOT-ADOPT
- Exemplar / instance theory (Nosofsky GCM [V]; Logan 1988 [V]): store every
  instance -> unbounded memory, violates bounded real-time. Useful only as the
  null "do you need abstraction?" and for the attention-weight = criteriality
  parallel.
- Classic ART vigilance + EPAM/CHREST discrimination nets (Feigenbaum & Simon
  1984 [V]; Gobet & Simon 1996-2001 [V]): PARTITION / winner-take-all -> discrete
  categories, conflict with overlap; order-dependent. CHREST templates (broad-
  variance slots) and Bayesian ART are the moves toward graded membership.

===========================================================================
## Cross-cutting design decisions (apply under any option above)

1. SELF-CALIBRATING THRESHOLD FROM THE EDGES. Replace a global vigilance/tau
   with a per-concept predictive-surprise test using the concept's OWN
   Student-t: young/uncertain concepts (low kappa, wide predictive) tolerate
   deviation (assimilate); confident concepts (high kappa, narrow) are picky
   (acquire on violation). The edge confidence (kappa, a+b) IS the vigilance.
   Biologically licensed: ACh-modulated vigilance (Grossberg SMART, "The
   complementary brain" 2000 [V]); dopamine/NE novelty gain (Option 5). This
   is uncertainty-aware and better-founded than a constant -- but it RELOCATES
   the knob to the edge PRIORS, it does not abolish it.

2. SPAWN FAST ON SURPRISE, RETAIN SLOW ON UTILITY (two-timescale split). The
   two knob-free criteria (CU, MDL) are heavier/greedy; the surprise trigger is
   cheap and one-shot. Natural division: SPAWN on prediction-error surprise
   (fast, one-shot, cheap-to-be-wrong -- Option 1/5), RETAIN/consolidate a
   spawned concept only if it earns its keep by category-utility / compression
   gain (slow, knob-free -- Option 2/3), else let forgetting reclaim it. This
   separates the two knobs cleanly: an interpretable, self-calibrated spawn
   threshold + a knob-FREE retention criterion. Maps onto CLS fast-acquire/
   slow-consolidate and onto our existing two-timescale + forgetting machinery.

3. INDIVIDUATE BY PREDICTIVE PROFILE, NOT FEATURE NOVELTY (the stance fix).
   Whatever the trigger's FORM, what it READS should be the predictive profile
   (features + transforms + contexts), not feature-space density alone. This is
   where our overlapping/grounded/predictive concepts truly leave Anderson. In
   the feature-only matching section this is partial (features only); it
   completes when transforms/contexts come online in the Prediction section.

4. TAKE THE GRADED-MEMBERSHIP VARIANT. Partitioning mechanisms (CRP, classic
   ART, discrimination nets) conflict with overlap. Graded options: Bayesian
   ART (Vigdor & Lerner 2007 [V], probabilistic multi-membership), SUSTAIN
   (graded activation), category-density (Fried & Holyoak 1984 [V]), cortical
   familiarity (Norman & O'Reilly 2003 [V]). Score an observation as partial
   membership in several concepts, do not force one winner.

5. FEATURE CREATION ESCAPE HATCH. When two concepts must be distinguished but
   no current feature sees the difference, mint a FEATURE, not a spurious
   feature-space split (Schyns, Goldstone & Thibaut 1998 [V]). Keeps us out of
   Anderson's fixed-amodal-feature trap; needs the same divergence discipline.

6. PSYCHOLOGICAL LINEAGE VOCABULARY. Rumelhart & Norman 1978 [V] accretion /
   tuning / restructuring maps one-to-one onto our edge-count update / edge-
   parameter sculpt / node spawn. Clean lineage to claim; frames acquisition
   as restructuring-when-tuning-fails.

===========================================================================
## Recommendation (a synthesis, not a single pick)

Replace "CRP with reserved novelty mass" with a SURPRISE-DRIVEN RECRUITMENT
mechanism (Option 1), because it is the convergent cross-tradition answer,
is one-shot/online/bounded/prediction-driven/graded, and is neurally grounded
(Option 5). Make its threshold SELF-CALIBRATING from each concept's own edge
confidence (cross-cutting #1), not a hand-set vigilance. Then resolve the
"knob is only relocated" problem with the two-timescale split (cross-cutting
#2): SPAWN fast on self-calibrated predictive surprise, RETAIN slow only if
the concept earns a knob-free CATEGORY-UTILITY / COMPRESSION gain (Options
2-3), else forget it. Read the trigger over the PREDICTIVE PROFILE, not
feature density (cross-cutting #3, completing when transforms/contexts arrive
in the Prediction section -- Option 4 is the north star). Keep graded
membership (cross-cutting #4). This reuses the Beta/Normal-Gamma edges
verbatim (they supply the surprise, the criteriality, the predictive spread,
the marginal-likelihood codelength, and the acuity floor), is anchored in
psychology/neuroscience throughout, and is a genuinely different architecture
from Anderson's rational model -- matching mechanism to our stated stance.

Two-axis summary of the decision space:
- AXIS 1 (trigger FORM): predictive-surprise threshold [1/5] | category-
  utility [2] | compression/MDL [3] | model-evidence/Occam [6].
- AXIS 2 (what it READS): feature space only (Anderson's error; where the
  feature-time matching section lives) | full predictive profile incl.
  transforms/contexts (Barsalou/theory-theory fix; Prediction section).
Recommendation sits at: surprise-form spawn + utility-form retain, reading
the predictive profile as far as available.

## If the author picks a direction, record a ruling in author-rulings.md.
## Full per-survey detail (all 6 reports) available in this session transcript.

===========================================================================
## FIT TO THE COMMITTED emergent-concepts.tex (reviewed 2026-07-25)

Reviewed the committed paper (not the in-flight Overleaf drafts). Key facts:

- The CRP / reserved-novelty-mass mechanism is NOT in the committed .tex.
  It existed only in the in-flight Matching drafts. So switching away from it
  is low-cost at the paper level; nothing published depends on it.
- The committed paper already leans SURPRISE/prediction-error:
  - Sensory Valence (l.398): "Valence also acts as a multiplier on the
    novelty threshold: high-stakes prediction failures spawn new structure
    sooner than low-stakes ones." -> a spawn THRESHOLD already exists AND is
    already neuromodulated by valence (= cross-cutting #1, self-calibrated
    threshold, already committed).
  - Prediction (l.528): "Failure in prediction leads to a new temporal
    association with the concepts."
  - BUT Acquisition (l.386) still says novelty = "not similar to others"
    (feature-dissimilarity framing) -- an UNRECONCILED second trigger.
- Paper explicitly grounds in Barsalou (l.142) and "approximates Friston's
  FEP" (l.142; l.334 TODO "rewrite using FEP/bayes"). So Option 4
  (Barsalou/predictive-role) and Option 6 (FEP model expansion) have explicit
  homes; Option 3 (MDL) equals the FEP complexity term F=complexity-accuracy.
- The paper already has TWO concept-formation mechanisms, in separate
  sections: ACQUISITION (first-encounter, one-shot, bottom-up) and
  ABSTRACTION (l.503, accumulation-triggered parent-minting by co-occurrence
  + "economic savings" = a category-utility/MDL economy argument).

THE KILLER TEST -- "A cat is not a dog" (sufficiency test, l.673). The cat is
FEATURE-similar to dogs; it spawns a new concept only because its PREDICTIONS
fail (it flees, hisses, claws). The paper calls this "bifurcation of concepts
based on different predictions." Consequences:
- A feature-space CRP/similarity trigger CANNOT pass this test (features match
  dog -> assigned to dog -> never spawns). Independent confirmation the CRP is
  wrong for THIS paper.
- The current Acquisition text ("novelty = not similar to others") ALSO fails
  it (cat is similar). Must be rewritten to a prediction-error trigger.
- It REQUIRES Option 1 on TRANSFORM edges = Option 4. The other sufficiency
  test, "bear in my kitchen" (l.677), exercises FEATURE-edge recognition/
  novelty. So the two flagship tests exercise the two edge types, both handled
  by ONE mechanism: surprise-driven spawn read over (a) feature edges = novel
  appearance, (b) transform edges = predictive divergence. Options 1 and 4
  MERGE into one surprise mechanism applied to two edge types.

CLEAN TWO-MECHANISM MAPPING (the options split across the paper's existing
sections, they are not competitors):
- ACQUISITION (one-shot, first encounter) = surprise-driven spawn (Options
  1/4/5): feature-edge Student-t surprise (novel object) OR transform-edge
  surprise (predictive bifurcation). Reuses the matching computation verbatim
  (matching low-fit = the spawn signal) -> maximally minimal-mechanism.
- ABSTRACTION (accumulation, parent-minting) = category-utility / MDL /
  economy (Options 2/3/6). This is ALREADY the paper's abstraction argument.
  Knob-free granularity belongs HERE, not at acquisition.
This is cross-cutting #2 (spawn-fast-on-surprise, retain/abstract-on-utility)
mapped onto the paper's own Acquisition-vs-Abstraction split. The CRP felt
wrong partly because it tried to do BOTH jobs with one global parameter.

AROUND-THE-CORNER ISSUES per option (against the committed .tex):
- Opt 1 (surprise): at FIRST encounter there is no prior prediction to fail,
  so the spawn signal must be MATCH-TIME feature-edge surprise, not only
  transform-failure. Construe "prediction error" broadly (includes the
  recognition-time fit). Narrow (transform-only) construal leaves first-
  encounter novelty with no trigger -- a real gap.
- Opt 2 (category utility): PARTITION measure (1/K over exclusive classes)
  conflicts with overlapping/stratified concepts -> use as a SCORE for
  abstraction/retention, not a partitioning objective. Needs global feature
  base rates (new bookkeeping; minor "minimal mechanisms" cost).
- Opt 3 (MDL): compression needs REPETITION to pay off -> as an ACQUISITION
  trigger it is anti-one-shot (one hissing event does not pay a new concept's
  code cost) and would FAIL the cat test; belongs on the abstraction side. It
  IS the FEP complexity term, so it aligns theoretically. Conflict: greedy
  online MDL wants to PRUNE, but ruling #6 says edges are never removed -> the
  code-cost savings are never fully realized; model size only grows.
- Opt 4 (predictive divergence): needs transform/context edges, so it fires
  only AFTER a prediction (second-encounter-or-later), gated by the loop --
  which is exactly the cat test's temporal structure. Reopens the flagged-open
  ruling on whether a bifurcated variant is a child of the matched concept, a
  sibling under a new parent, or a fresh concept (seeding differs; trigger is
  the same surprise).
- Opt 5 (pattern sep/completion + neuromod): the paper is algorithmic, not a
  neural model -> value is GROUNDING/citation, not mechanism. Strong latent
  CLS alignment: episodic timeline = separated specific-instance traces;
  concepts = graded/overlapping semantic store (the paper's "remember
  specific instances independent of generalities", l.150). Neuromod gain =
  valence multiplying the threshold (already in paper).
- Opt 6 (FEP model expansion): most explicit home (paper approximates FEP),
  BUT the literal Smith-et-al version re-imports reserve slots (= CRP). Take
  the EXPANSION half (fresh node at broad edge priors; knob = edge-prior
  breadth, a local emergent quantity fitting the paper's path-specific stance)
  and NOT the Bayesian-model-reduction half (offline/batch + needs pruning,
  conflicts with online + never-remove).

CROSS-CUTTING TENSIONS surfaced by the .tex (independent of option):
- NEVER-REMOVE vs MODEL-SIZE CONTROL. Ruling #6: edges never removed,
  forgetting = decay to a floor, node persists. So concept count grows
  monotonically; granularity control MUST act on the SPAWN side (be
  conservative to spawn) or rely on decay-to-irrelevance. Any prune/merge-
  based control (MDL, BMR) is blocked. State this honestly.
- BOLD PROJECTION IS STRUCTURAL (l.151: "enabled by graph structure, not
  probability"). A probabilistic surprise SPAWN is compatible, but keep the
  boldness claim about PREDICTION (structural: no alternative concept exists)
  separate from the acquisition trigger (probabilistic). Do not let a
  probabilistic trigger undercut the structural-boldness claim.
- MINIMAL MECHANISMS (l.158) favors Opt 1/4: acquisition reuses the matching
  computation (one Student-t fit, read as "spawn when fit is low"); no new
  mechanism. CRP added a global parameter + reserved-mass arithmetic.

.TEX TEXT THAT MUST CHANGE if Opt 1+4 adopted (author applies in Overleaf):
- Acquisition (l.386): replace "novelty ... not similar to others" with the
  prediction-error/surprise trigger (feature-edge surprise at match time;
  transform-edge surprise over time = bifurcation).
- Prediction (l.330): the "most features in common" spreading-activation
  matcher -> the edge-likelihood matcher (Student-t + criteriality).
- Two redundant Prediction subsections (l.329, l.524) -> consolidate.
- Edge pseudocode Dirichlet field (l.585) -> stale per ruling #4.
- Keep: Valence "novelty threshold" (l.398) -- it IS the self-calibrated
  spawn threshold; it survives the switch unchanged.
