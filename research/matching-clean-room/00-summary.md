# Matching, Acquisition, and Prediction: Design-Effort Summary

Author-facing summary of the matching clean-room design effort. The full
architecture lives in architecture-spec.md in this directory (14 sections;
section numbers cited below refer to it). The design-search history --
what was tried and what each attempt contributed -- is in
design-search-registry.md. Everything here is proposal: nothing overrides
the tex or your rulings, and every extension beyond current tex machinery
is flagged in the spec's Section 12 and summarized in Section 8 below.

Plain ASCII throughout. "log" means natural log; the unit of a log-scale
score is a "nat" (like a bit, but base e). Greek letters are spelled out.

--------------------------------------------------------------------------
## 1. TLDR
--------------------------------------------------------------------------

The answer to "how does matching decide between recognize and acquire
without a magic similarity threshold?" is: make "this is something new" a
real, fully specified hypothesis and let it compete in the same contest as
every existing concept. The novelty hypothesis says: each feature shows up
at the rate the world shows it on average, and its value could be anything
the extractor can output. Every concept is scored by how much better its
sculpted edges predict the observed FeatureGroup than that background
story does; the novelty hypothesis, by construction, scores exactly zero
on the evidence and carries only its prior (how often genuinely new things
have been showing up lately) plus a valence boost. Whoever scores highest
wins -- a pure argmax, no thresholds anywhere. When novelty wins, the
structure written into the graph is literally what Bayes says the novelty
hypothesis becomes after one observation -- so one-shot acquisition is not
a special mechanism, it falls out. Bold prediction is preserved by a
second pattern: once matched, a concept is held TRUE and used as fact,
while an always-on statistical monitor -- an honest running bet against
the current identity -- accumulates evidence that the commitment is wrong,
and can only ever reopen the decision, never quietly rewrite it. When it
fires, a one-shot re-arbitration over the entity's full recorded history
decides among the incumbent, every rival, and a "shadow" concept grown
from the entity's own record -- which is how a cat bifurcates from dog,
how the second cat reinforces cat instead of spawning cat_2, and how the
third cat wins on sight. Everything else -- contexts, transforms, plans,
merges, splits -- is the same argmax-plus-monitor pattern applied at a
different place in the graph.

--------------------------------------------------------------------------
## 2. The criteria
--------------------------------------------------------------------------

From your brief, the winning design had to be:

- PREDICTION-FIRST. Matching exists to serve prediction; concepts are
  individuated by what they predict, not by how they look. A design where
  recognition is an end in itself fails the framework.
- ONE-SHOT COMPATIBLE. New structure must be usable immediately on first
  encounter, with confidence sculpted later -- the tex's two-timescale
  claim. Any design requiring a warm-up sample per concept fails.
- PRINCIPLED, NO MAGIC NUMBERS. Every constant must be derived, measured
  from the agent's own hardware or history, or declared as an
  interpretable operating characteristic. Similarity thresholds are
  banned.
- SUBLINEAR MATCHING. Recognition cannot scan every concept; it must be
  plausible in near real time on commodity hardware at large ontology
  sizes.
- FEATURES AND RELATIONSHIPS. Matching must use both the features inside
  a FeatureGroup and the relationships to other concepts (the tex's fast
  path via Context), not features alone.
- FRAMEWORK-FAITHFUL. It must reproduce the tex's commitments verbatim
  where they exist: criteriality semantics, occlusion tolerance
  (expected-but-absent degrades, never disqualifies), bold prediction as
  a structural property, emergent stratification, minimal innate
  endowment, minimal mechanism count -- and it must pass the tex's
  sufficiency tests as stated.

--------------------------------------------------------------------------
## 3. Prior art considered -- and what was deliberately excluded
--------------------------------------------------------------------------

The design search drew on several bodies of technical prior art, each
mined for machinery rather than adopted wholesale: Bayesian sequential
decision theory and conjugate-prior updating (the tex already commits to
Beta and Normal-Gamma edges, so this is the native algebra); the
minimum-description-length and universal-prediction literature (Good-
Turing missing-mass estimation, escape probabilities, prediction-by-
partial-matching backoff); anytime-valid sequential testing (test
martingales, e-values, Ville's inequality -- the modern successor to
Wald's SPRT); online learning with expert advice (multiplicative
weights); assignment and auction algorithms from combinatorial
optimization (Hungarian method, dual prices, complementary slackness);
information-retrieval index engineering (inverted indexes with
admissible-bound pruning, WAND-style early termination); vector-symbolic
architectures; conformal prediction; and causal-invariance ideas from the
out-of-distribution-generalization literature.

One large literature was considered and DELIBERATELY EXCLUDED as a source
of designs: the psychology-of-categorization tradition -- Anderson's
rational model of categorization, Tenenbaum-style Bayesian concept
learning, and prototype/exemplar models. These are the fields whose
titles sound closest to "matching a new instance to a concept," and the
exclusion was a decision, not an oversight. They share none of the
framework's load-bearing principles: they assume top-down category
assignment (a supervisor or task defines what counts as a category, where
this framework's concepts must emerge bottom-up from prediction failure);
they operate on amodal, pre-engineered feature spaces handed to the model
(where this framework's features come from perceptual extractors and the
representation itself is the thing being learned); they have no notion of
context-conditional prediction (a category is the same everywhere,
whereas here the whole point is that predictions attach to
concept-in-context pairs); and they have no one-shot bold structure --
they produce graded posterior degrees of membership, where this framework
commits to an identity, uses it as fact, and lets a monitor challenge it.
Borrowing their machinery would have imported top-down category semantics
into the one place the framework most needs bottom-up emergence, so the
search was run clean-room against the tex's own principles instead.

--------------------------------------------------------------------------
## 4. The option space: seventeen approach families
--------------------------------------------------------------------------

The search deliberately cast a wide net before converging. Each family
below is summarized as: the idea, what it contributed to the final
composition, and why it did or did not become the spine.

1. SEQUENTIAL BAYES. Treat every arriving FeatureGroup as evidence and
   run Bayesian model comparison between "instance of concept C" and "new
   concept," with conjugate updates as sculpting. Contributed the core
   realization that the tex's Beta/NG edges already ARE the likelihood
   machinery, and the rule-of-succession smoothing of presence counts.
   Became part of the spine: the argmax-vs-novelty contest is Bayesian
   model choice.

2. MDL / PREQUENTIAL COMPRESSION. Recognition = the concept that
   compresses the observation best; acquisition = when no existing code
   beats the escape code. Formally near-identical to Bayes (codelength =
   negative log probability) but contributed distinct pieces that
   survived: Good-Turing escape probabilities as the novelty rate, and
   the PPM-style backoff ladder that became the prediction fallback
   ladder. Not the spine because its acquisition story ("pay model cost
   later via codelength") is less direct than the posterior-birth story.

3. FACTOR-GRAPH MESSAGE PASSING. Score whole scenes jointly by passing
   consistency messages between candidate interpretations. Contributed
   the insistence that scene interpretation is a JOINT problem (you
   cannot match tokens one at a time when concepts mutually exclude), and
   its lateral-consistency intuition survives as a deterministic cleanup
   sweep at snapshot close. Rejected as decision machinery: loopy message
   passing has no convergence or correctness guarantee, which is fatal
   when a wrong fixed point silently becomes a spurious acquisition.

4. RETRIEVAL + VERIFICATION. Split matching into a cheap candidate-
   retrieval stage (inverted index) and an exact verification stage.
   Contributed the index discipline that became Section 3.4 -- retrieval
   may narrow WHO gets examined but must provably never change WHAT wins.
   Not a spine by itself (it answers "how to find candidates," not "how
   to decide"), but its architecture is used verbatim.

5. PREDICTION-FIRST BACKWARD DERIVATION. Start from "the objective of
   matching is minimum expected prediction loss" and derive the matcher
   backward from the prediction task. Contributed the framing that keeps
   the whole design honest to the framework's prediction primacy, and the
   insight that behavioral evidence (transforms) must enter identity
   decisions on equal footing with features. Folded into the spine's
   scoring semantics rather than standing alone.

6. ONLINE EXPERTS / REGRET. Treat each (concept, context) transform set
   as an expert; sculpting = multiplicative weight updates; matching =
   following the best expert. Contributed the explicit persistence
   transform ("predict no change") as the universal fallback expert --
   now the terminal rung of the prediction ladder. Not the spine: regret
   guarantees are about average loss, not about the identity decisions
   the framework needs to certify.

7. TRANSFORM ALGEBRA / BEHAVIORAL EQUIVALENCE. Individuate concepts
   purely by their dynamics: two things are the same concept iff they
   respond to shared contexts with the same transforms. Contributed the
   principle that bifurcation is detected behavioral non-equivalence and
   merge is detected equivalence -- which is exactly how the cat/dog
   split and the merge test now work. Not the spine because features
   matter only indirectly in it, categorical dimensions were unsolved,
   and recognition-on-sight (before any behavior is observed) needs
   feature evidence.

8. INCREMENTAL GRAPH MATCHING. Treat matching as subgraph isomorphism
   grown incrementally as saliency delivers nodes. Contributed structural
   vocabulary for the fast path (context variants as one-concept-added
   neighborhoods). Not the spine: pure structure matching has no
   principled account of noisy values, occlusion, or novelty.

9. SELF-REFERENTIAL NONPARAMETRIC GROWTH. Require every decision
   quantity -- novelty rates, priors, thresholds -- to be read off the
   graph's own recorded history ("genesis edges"), so the system's
   hyperparameters are its own statistics. This principle survived
   everywhere: the attendance ledger, the sculpted confirmation rates,
   the self-measured hysteresis width. Not a complete design by itself.

10. SPRT / RACE. Run Wald sequential probability-ratio tests between
    candidate identities and let the first to cross a boundary win.
    Contributed the sequential-testing framing of identity tracking.
    Superseded by the e-process family (same mathematics, but valid
    under the optional stopping that saliency forces, and with the
    null/alternative asymmetry the framework's boldness needs).

11. CONSTRAINTS-FIRST (ADVERSARIAL). Instead of proposing a mechanism,
    derive NECESSARY conditions any mechanism must satisfy (e.g. "if
    absence is free for the novelty hypothesis but priced for concepts,
    occluded views of familiar things must eventually spawn duplicates").
    Contributed several of the non-negotiable design constraints -- most
    importantly the symmetric treatment of absences -- and much of the
    paper-ready argumentation. By design not a spine.

12. NUMERIC PROBE. Commit to concrete numbers early and compute what the
    equations actually do. Contributed decisive empirical findings that
    shaped the composition: a once-seen concept genuinely loses to
    novelty out of context under honest priors (now ruling question 21);
    behaviorally silent kinds merge until prediction failure splits them
    (accepted as correct early-ontology coarseness); runner-up rankings
    at match time are unreliable, so bifurcation must never be seeded
    from them (hence the shadow); and value precision needs an extractor
    noise floor (now the innate endowment sigma_f).

13. CONFORMAL CALIBRATION. Give each concept a calibrated acceptance
    band from its own past instances, with no cross-concept comparison
    at all. Attractive for scale (static per-concept thresholds index
    beautifully) and contributed the observation that one-shot boldness
    can be formalized as small-sample vacuousness of a test. Failed on
    fundamentals: no control of false accepts, calibration windows are
    selection-biased, and sculpting breaks the exchangeability the
    guarantees rest on.

14. E-VALUE / TEST MARTINGALES. The strongest late arrival and the
    second pillar of the spine. A test martingale is an honest running
    bet against a hypothesis: wealth starts at 1, each observation
    multiplies it by how much better a challenger predicted that
    observation than the held hypothesis did, and a classical result
    (Ville's inequality) guarantees that if the held hypothesis is true,
    the bet rarely gets rich -- no matter when you look, which matters
    because saliency looks at arbitrary, data-dependent times. This
    gives exactly the framework's asymmetry: the held structure is
    assumed true; evidence can only accumulate AGAINST it; the boundary
    is an interpretable error rate, not a similarity threshold; and the
    wealth at firing is a certificate of realized predictive gain.

15. VECTOR-SYMBOLIC SUBSTRATE. Encode edges as high-dimensional codes so
    matching becomes dot products. Rejected as a representation: its
    retrieval is only probabilistically complete (a silent miss becomes
    a spurious acquisition -- a churn engine), it cannot represent the
    heavy-tailed Student-t predictives, and sculpting forces constant
    re-coding. But its one load-bearing algebraic idea -- a concept's
    score = one prepaid per-concept absence scalar plus a sum of
    independent per-edge gains -- is kept as the exact scoring
    factorization that makes the inverted index work.

16. CAUSAL INVARIANCE. Split concepts only when doing so buys predictive
    entropy reduction exceeding estimation and routing costs, all in
    closed form. Contributed a derived preference ordering -- sculpt
    before context-extend before bifurcate -- that the acquisition
    ladder honors, and invariance-weighted transfer as a fallback
    flavor. Not the spine: like transform algebra it underweights
    feature evidence, and pieces of its accounting did not survive
    scrutiny.

17. ASSIGNMENT DUALITY. Treat the whole scene as a max-weight assignment
    of tokens to interpretations, built incrementally, with dual prices
    (opportunity costs) and acquisition as the zero-profit condition:
    when no existing interpretation yields positive profit over the
    novelty pool's price, a fresh node is bought. This became the third
    pillar: it is the only family that natively handles repeated
    concepts (three marbles), mutual exclusion, and joint correction of
    early mistakes, and its "the assignment localizes blame" principle
    became the escape-locus rule of the acquisition ladder. Its known
    weakness -- relations make the problem formally NP-hard -- is
    handled by anchor linearization plus bounded repair sweeps, honestly
    declared as local rather than global optimality.

WHY THE CHOSEN COMPOSITION WON. Three independent facts decided it.
First, most differently-seeded designs converged on the same core -- the
generative novelty hypothesis and the match-vs-acquire argmax -- which is
evidence the core is forced by the framework's constraints rather than a
stylistic choice: if you require no thresholds, one-shot acquisition, and
tex occlusion semantics, you are pushed to "novelty is a fully specified
competitor and acquisition writes its posterior." Second, the two
non-convergent survivors (e-values, assignment duality) solved precisely
the two problems the core could not solve alone: WHEN to reopen a bold
commitment without betraying boldness (e-process monitors), and how to
interpret a whole scene jointly without per-token greed (the auction).
Third, every alternative spine failed a hard criterion on its own terms:
conformal lacked error control, VSA lacked completeness, factor graphs
lacked guarantees, transform algebra and causal invariance lacked a
feature story, SPRT lacked stopping-time validity. The final architecture
is the convergent core plus the two survivors, with the remaining
families contributing named components.

--------------------------------------------------------------------------
## 5. The chosen architecture, end to end
--------------------------------------------------------------------------

A note on language for the statistics used below. A LIKELIHOOD is just
the probability a hypothesis assigns to what was actually observed --
"if this token really were a dog, how probable is this exact fur color?"
Scores work with LOG likelihoods because logs turn multiplication of many
per-feature probabilities into addition of per-feature terms, so evidence
becomes a sum you can accumulate one feature at a time. A LOG-LIKELIHOOD
RATIO (LLR) compares two explanations by subtracting their logs: positive
means the concept explains the observation better than the background
does, negative means worse, zero means indistinguishable, and the
magnitude (in nats) says how decisively. All of this runs on machinery
the tex already has: the Beta presence counts (a, b) on every edge and
the Normal-Gamma value summaries (mu, kappa, alpha, beta) are exactly the
numbers the formulas below read and write.

### 5.1 The spine (spec Section 0)

One decision pattern, applied at every locus:

  Every identity decision is an argmax over {existing structures} union
  {a fully generative novelty hypothesis}; every standing commitment is
  guarded by a monitor that can only reopen it.

Committed structure is held TRUE and used for prediction as fact -- point
values, no averaging over rivals. Probability appears only as the
ordering key inside each argmax and as the sculpted precision that prices
prediction errors afterwards. This operationalizes the tex's "bold
prediction enabled by graph structure, not probability."

### 5.2 The two-role background and the birth table (spec 1.2/E1, 5.2)

The novelty hypothesis needs to know what "unremarkable" looks like, and
this is split into two deliberately different objects per feature type:

- A PRESENCE BACKGROUND q_f: a Beta counter, sculpted on every single
  bound FeatureGroup, tracking how often feature type f appears in
  anything at all. This is the denominator of every presence term.
- A VALUE BASE MEASURE G0_f: uniform over the extractor's calibrated
  output range R_f, smoothed by the extractor's noise floor sigma_f, and
  NEVER sculpted. It prices what a brand-new concept's value could be.
  Sculpting it would smuggle the existing ontology into the novelty
  hypothesis, which provably inverts decisions for mid-range values.

sigma_f (the smallest difference the sensor can honestly resolve) and
R_f are measured by calibration; they are the tex's "minimal innate
endowment" given operational form.

THE BIRTH TABLE (spec 5.2) is the one-shot story made exact. When
novelty wins for a token with feature value x, the new concept's edges
are written as the conjugate posterior of the novelty hypothesis after
that one observation: presence counts (2,1) -- the innate uniform
Beta(1,1) plus one sighting -- giving criteriality 2/3, and Normal-Gamma
(mu = x, kappa = 1, alpha = 1, beta = sigma_f^2), which is what one
verbatim application of the tex's own sculpting update produces from the
declared novelty value prior. The resulting predictive distribution is a
Student-t (a bell curve with heavy tails, which is what the NG summary
already implies in the tex) whose one-shot spread is exactly the spread
of a second reading of the same underlying value. Two consequences worth
naming: because b >= 1 always, an expected-but-absent feature can never
contribute log(0) -- occlusion is never infinitely disqualifying, which
fixes a latent defect in the tex's raw a/(a+b) (Section 8 below); and a
BETA FLOOR (beta >= alpha * sigma_f^2 after every sculpt) encodes that
no sensor can certify precision beyond its own noise floor, which keeps
any single hyper-precise edge from dominating every score.

### 5.3 The scoring equation in plain language (spec 3.1, 3.2)

For a token g and a concept C, every active edge e of C contributes one
term:

- PRESENT: G_e(x) = log of (how strongly C expected this feature, times
  how well the observed value x fits C's sculpted Student-t, relative to
  the background rate q_f and the uniform base measure) -- hedged by the
  edge's provenance weight w_e, a per-edge probability that the edge is a
  genuine attribute rather than scene clutter it once co-occurred with.
  The hedge bounds every present term below: a present feature with a
  badly wrong value is bounded negative evidence, never a veto.
- ABSENT: O_e = log[(1 - p_eff)/(1 - q_f)]: C is charged for expecting a
  feature that is not there, relative to how surprising the absence is
  under background. Finite always, small for weakly criterial edges --
  the tex's occlusion semantics with the background normalization that
  makes it consistent.

Crucially the novelty hypothesis is charged for absences by the same
rule -- and since its expectations ARE the background rates, all its
terms cancel to exactly zero. That symmetry is not cosmetic: without it,
occluded views of familiar objects out-score their own concept and spawn
duplicates. Feature types that C has no edge for cancel exactly between
C and novelty -- unexplained extras are free, the open-world semantics
that lets a bear stand in a kitchen without the kitchen forbidding it.

CORRELATION WEIGHTS. Extractor outputs are correlated (a dozen edge
detectors fire on one contour; fur and four legs travel together), and
adding their terms independently counts one world event several times.
Global pair counters track background co-occurrence, and each present
term is multiplied by w_f(G) = 1/(1 + sum of positive background
correlations between f and the other present types) -- so a bundle of k
perfectly correlated features pays roughly one feature's worth of
evidence, not k. A mirrored weight w_f^abs does the same over co-absent
types, so a co-occluded bundle (the whole rear of an object) costs about
one member's absence penalty. The correction is computed once per token,
applies identically to every candidate, leaves novelty untouched, and is
exact for equicorrelated bundles (its declared scope; see Section 7).

The full interpretation weight adds a prior: log[(1 - p_new) x
(a~_C + 1) / Z], where a~_C is C's decayed attendance mass -- how often
C has actually been encountered, with a floor of 1 -- and Z the sum over
all concepts. This is habit strength as a bounded prior: because decay
caps effective attendance, the maximum prior advantage any concept can
have over any other is a derived constant (a few nats), so a popular
concept can never absorb a distinct rival on popularity alone. The
novelty interpretation's weight is log p_new + log(1 + |v|/v0): its
likelihood is identically zero, so only its prior and a valence term
appear -- high stakes make novelty easier to win, the tex's "valence
multiplies the novelty threshold" in derived form.

### 5.4 The novelty prior: Good-Turing (spec E4)

p_new = (N1~ + 1)/(n~ + 2), a smoothed Good-Turing estimate: the chance
the next attended thing is a new kind is estimated by the (decayed) mass
of kinds acquired recently and never seen a second time, over total
attendance. The intuition is Good's classic one -- how often you have
been surprised lately predicts how often you will be surprised next.
Events are counted once per tracked instance per encounter (never per
tick), the masses decay so the rate tracks the recent world, merges
re-credit the ledger (a duplicate spawn that gets absorbed is
reclassified as non-novel, turning the feedback loop negative), and
re-recognizing a long-unseen known thing is counted as evidence AGAINST
novelty. Contexts keep their own ledgers with hierarchical smoothing, so
a familiar kitchen is conservative while a brand-new street is open.

### 5.5 Scene interpretation: the auction (spec 2, 4.3)

Tokens cannot be matched greedily one at a time: three marbles must all
match Marble (concepts are types -- unlimited copies), but two tokens
must not claim the same tracked instance, and an early mistake must be
correctable when later evidence arrives. The scene layer treats the
snapshot as an assignment problem solved incrementally, auction-style:
each interpretation slot carries a dual price (its opportunity cost --
what the best alternative use of that slot would earn), each arriving
token takes its most profitable interpretation at current prices, and an
insertion may reroute earlier tokens whose profit would go negative.
Acquisition is the zero-profit condition: the novelty pool is unlimited
at price zero, so a token buys a fresh concept exactly when no existing
interpretation is worth more -- the same argmax as 5.3, now embedded in
a jointly consistent scene. At snapshot close, an exact assignment pass
binds tokens to tracks and bounded local repair sweeps fix residual
pairwise mistakes. Repeated instances are handled by COUNT LADDERS
(membership as a chain of ordinary Beta presence edges -- "a j-th marble
is present given j-1 are"), and relations among same-concept instances
are POOLED into one exchangeable population, which makes concept- and
context-level statistics provably indifferent to which marble is which.

### 5.6 Fast path, slow path, and the exact index (spec 3.3, 3.4)

The FAST PATH is the tex's top-down route: the active context and its
episodic successors propose their expected members as candidates, each
carrying a bounded priming bonus log(crit/q_C). It is a candidate
GENERATOR, never a filter -- it can add interpretations, never exclude
one. Priming is a bounded prior while likelihood grows linearly in
observed features, which is why the bear beats the kitchen's
expectations.

The SLOW PATH is an exact inverted index over the graph's own edges.
Each concept's score factorizes as L = B_C + sum of net per-edge gains,
where B_C prepays all the absence penalties as one cached scalar and
each edge posts the value interval on which its net gain is positive.
A token stabs the index with its (type, value) pairs; candidates are
verified exactly in decreasing order of an admissible upper bound;
enumeration stops when the next bound cannot beat the best verified
score. The guarantee is the design's backbone: the index changes WHO
gets examined, provably never WHAT wins -- because a silently missed
candidate would become a spurious acquisition, i.e. churn. The slow path
always runs; fast-path scores seed the pruning bound so that in familiar
scenes the enumeration verifies essentially nothing extra. That is the
honest realization of the tex's "narrowing": narrowed verification,
never narrowed candidacy. Acquisition requires the slow path -- novelty
must win the global argmax -- which single-handedly derives
bear-in-kitchen. Sublinearity is a property of the ONTOLOGY, not the
algorithm: shared features shared by thousands of concepts degrade the
index toward a linear scan until abstraction hoists them to a parent
stratum -- which is why the design hands abstraction a hard requirement
(Section 8).

### 5.7 Identity monitors and bifurcation (spec 6)

The framework says a matched concept is assumed true until experience
proves otherwise. The design makes "proves otherwise" precise with an
e-process -- an honest running bet against the current identity. When an
entity is boldly committed to concept C0, a bet starts with wealth
W = 0 (in log units). Each deduplicated evidence event (first binding of
each feature type per encounter; first outcome of each transform type,
plus one more if the outcome changes), a challenger mixture -- all other
concepts weighted by their frozen ledger masses, a background component,
and a SHADOW hypothesis grown prequentially from this entity's own
record, which turns self-consistency (the second flee, the second hiss)
into wealth -- predicts the event, and W increases by how much better
the mixture did than C0. The null is C0 FROZEN at commit time: overlays
acquired during the episode are masked for monitor scoring (though
prediction uses them freely), so the incumbent cannot absorb the anomaly
by live-editing itself -- the "cat stays a weird dog forever" failure
is structurally excluded. The construction is valid at any
saliency-driven stopping time (Ville's inequality), and the boundary
log(1/alpha) is an interpretable lifetime false-reopen rate, lowered by
valence, not a similarity threshold.

Firing only REOPENS. A one-shot re-arbitration rescores the entity's
full journaled record, exactly and from scratch, against the incumbent,
every rival fresh retrieval finds (by features AND behavior), and the
shadow. Three outcomes: REASSIGN to an existing rival (the second cat
feeds cat instead of spawning cat_2 -- the journal makes every sculpt
invertible, so dog is restored exactly); BIFURCATE (the shadow
materializes as a new concept, carrying a certificate: it out-predicted
the frozen incumbent by at least the boundary on real data before it
existed as structure); or RETAIN (with the shadow's better-predicted
events kept instance-only, so absorption cannot creep in). Two
extensions carry the pattern across encounters: each chain's terminal
wealth rolls into a per-concept accumulator (so sub-boundary kinds --
mules among horses -- accumulate across encounters and eventually
trigger a retrospective split test), and chains ending wealth-positive
have their value sculpts gated instance-only (so repeated misfits cannot
slowly widen the incumbent's predictives).

### 5.8 The acquisition ladder (spec 5)

Structures are ordered EDGE < TRANSFORM < CONCEPT < CONTEXT, and the
ESCAPE-LOCUS RULE names what to acquire: the smallest structure whose
acquisition turns the failing term positive. An unexplained present
feature on a successful match acquires an edge (liberal and safe --
provenance weights bound its influence). An unexplained change acquires
a transform on (C, K). A token that beats every concept acquires a
concept. Unexplained co-occurrence acquires a context. Cross-time
identity failure goes through the monitor, and plan failure through the
intention machinery -- never a world-model change, because perception
was never wrong. The cost of acquisition is exactly the novelty prior it
overcame, log(1/p_new); bifurcations additionally carry the predictive-
gain certificate.

### 5.9 Prediction and the fallback ladder (spec 7.1-7.3)

For each matched (concept, context) instance, prediction selects one
transform per type by argmax over smoothed criteriality and asserts its
deltas as point values -- bold, no averaging -- with the sculpted spread
carried along only to price the error afterwards. When the exact (C, K)
rung is empty the ladder falls, triggered by graph emptiness, never a
numeric threshold: (L1) transforms for exactly this context, most
refined first; (L2) C's transforms in other contexts, weighted by how
well those contexts match the current scene -- the same context-match
likelihood, no new similarity machinery -- ending in an argmax; (L3)
C's concept-marginal pool, the tex's concept-centric refactor; (L4)
inherited transforms from parents, with child overrides winning
automatically because lower rungs fire first; (L5) the sculpted
type-level world prior; and (L6) THE PERSISTENCE TRANSFORM -- predict no
change -- the terminal zero-knowledge symbol that makes prediction
total. Weak rungs are automatically cheap: their wide predictives price
errors gently. Each resolution feeds one likelihood computation to two
ledgers: sculpting (journaled Beta/NG updates on the used transform) and
the monitors.

### 5.10 Habits, intentions, recovery (spec 7.4)

Habit is transition structure the tex already has: context-action-
context edges with sculpted counts. The missing piece was recovery from
habit capture without new primitives. An INTENTION is an anticipated
episodic branch: Option Generation finds a valence-relieving terminal
context, Simulation materializes the waypoints as ordinary anticipated
instances, and an INTENTION token competes for attention on an
introspective saliency channel subject to inhibition of return -- which
is exactly why the mistake happens: unattended at the divergence tick,
the mixture is unlicensed and bold habit wins. Recovery comes from a
monitor on the intention's OWN predictions (the world model is never
blamed -- perception was correct): an on-plan/off-plan changepoint
argmax whose per-tick on-plan deficit is bounded away from zero, so
derailment is detected in finitely many ticks, replanning fires from the
current correctly-matched context, the abandoned branch's borrowed
sculpts roll back, and the frustration valence licenses one-shot
acquisition of a vigilance context that primes attention at the
divergence point next time.

### 5.11 Sculpting, forgetting, merge, reification (spec 8)

Sculpting is the tex's updates, journaled per encounter and committed at
episode close so misassignments retract exactly. Forgetting decays every
structure TOWARD THE STATE IT WOULD HAVE IF FRESHLY ACQUIRED from its
retained instances (kappa to 1, presence to founding, NG to the birth
row, mu kept) -- which makes recall beat respawn by construction,
independent of the decay rate, mechanizing "hard to reach but not gone."
MERGE is event-driven: when two structures both beat novelty on the same
instance, a closed-form same-source-vs-different-sources test (Lambda)
runs over their pooled instance records -- features AND behavior, so the
merge test cannot re-absorb the behaviorally split cat -- against the
structural cost one novelty purchase paid, log(1/p_new), with
self-measured hysteresis; absorbed nodes become aliases, and the ledger
re-accounting turns duplicate churn into negative feedback. REIFICATION
is given its missing derivation: concepts accumulate pair wealth for
persistently co-occurring feature bundles, and a bundle hoists into a
part-concept when its wealth exceeds the same novelty cost -- which
simultaneously decorrelates scoring (the bundle becomes one term) and
stratifies the index (the shared feature posts once at the parent).
Five stability rules (decay target, tempered priors, deduplicated
ledger, merge test, monitor-gated splits) each close a named churn
engine.

--------------------------------------------------------------------------
## 6. How the sufficiency tests come out
--------------------------------------------------------------------------

CAT IS NOT A DOG (spec 6.4, 10.1). First cat: matches dog on sight
(correct -- one odd feature must not split); flee, hiss, claw are three
distinct behavioral surprises, the monitor's wealth crosses the boundary
at the third; re-arbitration finds the shadow out-predicts frozen dog;
cat materializes from the entity's own record; dog is byte-identical to
its pre-encounter state. Second cat: still matches dog on sight (honest
Bayes under a 50:1 base rate), but the monitor fires on the second
behavioral event and re-arbitration REASSIGNS to cat -- no cat_2, cat's
mass grows. Third cat: wins on sight. A dog rolling in the grass for
five ticks moves the monitor once, not five times -- sustained benign
oddity never splits.

BEAR IN MY KITCHEN (spec 10.2). Kitchen matches from the episodic prior;
its priming is a bounded prior term while the bear's features accumulate
linear likelihood through the always-running slow path; Bear wins by
tens of nats. The kitchen context survives -- it has no bear edge, so
the bear cancels at background (contexts fail to predict, they do not
forbid). One provenance-weighted kitchen-bear membership rung is
journaled; prediction falls down the ladder to concept-marginal bear
behavior. Bottom-up recognition under incongruent context, with no
spurious acquisition.

MARBLES (spec 10.3). All three tokens match Marble with positive profit
(types have unlimited copies); the count ladder scores three-of-three as
positive evidence and two-of-three as mild degradation; pooled relations
make the statistics invariant to which marble is which, so tracking
swaps corrupt nothing but the per-instance episodic detail -- and a
margin theorem bounds even that to mild over-confirmation. Recall
replays criterial structure (colors, relative sizes, rough positions)
and loses instance detail whose evidence decayed -- the tex's lossy
recall, and the drapes test (10.5) by the same mechanism.

DRIVING TO WORK BY MISTAKE (spec 10.4). At the divergence context the
work route carries +5.12 nats of habit advantage; if the intention is
not attended that tick, bold habit wins -- designed behavior. When
attended, the sculpted follow-through mixture gives the errand turn the
edge without touching any stored habit edge. When missed, the plan
monitor detects divergence within about two landmarks, replans from the
current context, rolls back the abandoned branch's borrowed sculpts (the
store still exists), and acquires a vigilance context that supplies
several nats of priming at the divergence point next weekend.

Also worked in the spec: dog-and-frisbee (10.6) -- interception
prediction as sculpted relation-transform structure, no reward
machinery, with the never-seen-a-chase case falling through inheritance
to persistence and acquiring the chase transform one-shot on first
surprise.

--------------------------------------------------------------------------
## 7. What remains open
--------------------------------------------------------------------------

Honest gaps, detailed in spec Section 13:

- NO CONTEXT MERGE EXISTS. Concept-level churn is closed by the merge
  machinery, but routine rearrangements can spawn contexts indefinitely;
  the machinery extends structurally but needs its own design pass (and
  a ruling that context merging is wanted). Context ledgers are at least
  scoped so this cannot inflate concept-level novelty.
- CONVERGENCE IS PARTIAL. The stability rules yield per-pair drift
  arguments under stationary statistics; the fully coupled system
  (assignment, evolving structure set, ledger feedback), nonstationary
  environments, and a system-level proof remain open. PRIMARY 2 gets a
  mechanism story and measurable invariants, not a theorem.
- THE ENCOUNTER/EPISODE BOUNDARY IS UNDERSPECIFIED, and it is
  load-bearing: evidence deduplication, the journal commit horizon, and
  the rollup's stopping times all consume it.
- RARE, WEAKLY SEPARATED SUB-KINDS STAY BLOCKED. The rollup gives
  sub-boundary kinds a cross-encounter channel, but its fixation
  condition leaves kinds that are both rare among the host's encounters
  and weakly separated per encounter absorbed indefinitely (mules at
  1-in-50 with 3 nats a sighting). The commit gating at least prevents
  an absorption spiral: blocked means "not yet split," not
  "progressively harder to split."
- MONITOR ERROR RATES ARE APPROXIMATE UPPER BOUNDS. Saliency selects
  extreme values (value-correlated selection is outside the optional-
  stopping guarantee), young badly-sculpted nulls fire above the nominal
  rate (with retain as the self-limiting answer), and per-channel
  correlation weights inside increments are not proven conservative.
- THE CORRELATION CORRECTION IS EXACT ONLY FOR EQUICORRELATED BLOCKS --
  measured mildly conservative on chains, with no general error bound.

Smaller declared residuals (spec 13): categorical features still ride on
NG machinery pending the Dirichlet design; mature concepts seen almost
fully occluded can still lose to novelty in a stress regime (the
near-spawn merge is the backstop); very large ontologies have a recall
churn floor for feature-poor forgotten structures; several worked
margins are knife-edge illustrations of exemplar constants; and the
mechanism count (~16 named mechanisms under one spine) confronts the
tex's minimality principle by argument, not proof.

--------------------------------------------------------------------------
## 8. Tex feedback and author rulings needed
--------------------------------------------------------------------------

Spec Section 12 consolidates 24 items; grouped and summarized here.

PROPOSED AMENDMENTS to existing tex formulas/semantics:
- SMOOTHED CRITERIALITY (item 13): with raw a/(a+b), a never-absent
  feature is infinitely disqualifying on its first absence. Fix: counts
  include an innate Beta(1,1), so the tex's formula and updates survive
  verbatim and occlusion is never minus infinity. The edge-anatomy
  figure's printed likelihood needs the matching amendment.
- SYMMETRIC NOVELTY HYPOTHESIS (item 14): expected-but-absent
  contributes log[(1-crit)/(1-q_f)], and the novelty hypothesis is
  charged for absences too -- otherwise occluded familiar objects spawn
  duplicates.
- THE NOVELTY VALUE PRIOR AND BETA FLOOR (item 15): the declared prior
  makes the one-shot birth state literally the conjugate posterior under
  the verbatim tex update; the floor caps certified precision at the
  extractor's noise floor.
- PERSISTENCE TRANSFORM AS TERMINAL FALLBACK (item 17): "predict no
  change" as a named structural primitive that makes prediction total.
- EXTRACTOR NOISE FLOORS AND RANGES AS THE INNATE ENDOWMENT (item 1):
  sigma_f and R_f as the operational content of "minimal innate
  endowment."
- Also in this group: precise fast-path semantics (generator, never
  filter; item 18), the valence functional form log(1 + |v|/v0)
  (item 20), and the reification obligations below.

REQUIRED EXTENSIONS (new state or machinery the tex does not yet have):
- COUNT-TYPED CONTEXT MEMBERSHIP (items 5-6): count ladders and pooled
  same-concept relations for repeated instances (the marbles machinery).
- DIRICHLET/CATEGORICAL MACHINERY (item 16): the tex's TODO is needed
  for real -- categorical features, successor-context distributions, and
  a categorical birth table.
- THE SCENE-ASSIGNMENT LAYER (item 11): joint token-interpretation
  assignment with dual prices, track binding, and repair goes well
  beyond the tex's "match a single Concept to an incoming FeatureGroup"
  and needs an explicit ruling.
- ENCOUNTER/EPISODE BOUNDARY DEFINITION (items 6-7): the journal,
  deduplication rule, and rollup all consume a boundary no document
  defines.
- INTENTION MATERIALIZATION (item 10): the habit-recovery package --
  anticipated instances, the introspective saliency channel, the
  transition mixture, plan monitors, rollback.
- Also: background nodes and pair counters (items 1-2), provenance
  weights (3), the attendance ledger (4), monitor state and protocol
  (7), behavior postings (8), merge as an operation (9), and the
  rollup/commit gating (12).

REQUIREMENTS HANDED TO OTHER SECTIONS of the paper:
- ABSTRACTION MUST DECORRELATE AND STRATIFY (item 19): matching's
  correctness and its sublinearity both depend on reification firing on
  measured pair wealth (against the reused novelty cost) and on hoisting
  producing balanced strata -- the achieved fan-out and overlap are
  reported conditions of every complexity claim. This is a hard
  obligation on the abstraction/reification section, not an internal
  detail of matching.

PHENOMENOLOGICAL QUESTIONS (items 21-24): is weak out-of-context
recognition of once-seen things acceptable? how do compound features get
noise floors? is context merging wanted at all? and how is
post-subitizing numerosity ("many") represented?

For any item, the spec section cited carries the full mechanism,
alternatives considered, and the reasoning; this summary is the map.
