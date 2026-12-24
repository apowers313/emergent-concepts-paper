# Action Selection: Initial Research

Created 2026-08-06 by Claude at the author's request. This document captures
the first pass of thinking on action selection and decision making for the
emergent-concepts architecture: what the theory already commits to, what
information action selection needs (and which of it the ontology does not yet
provide), how success should be measured, and the open questions that must be
settled before candidate algorithms can be surveyed sensibly.

It deliberately stops short of proposing algorithms. The premise of this pass
is that the information requirements and the scoring criteria constrain the
algorithm space, so they should be settled first.

WORKING ASSUMPTIONS (given by the author): the ontology of
emergent-concepts.tex is in place; acquiring, merging, and sculpting concepts
and contexts works as designed; prediction works over long horizons and both
the identity monitors and the shadow (equivalence) monitors work as designed
for concepts and contexts; abstraction works to arbitrary depth with correct
inheritance and hoisting; and the remaining predictions of the tex, the
matching clean-room specification, the abstraction mechanism draft, and the
shadow-monitor draft hold. Actions may be a discrete set (keystrokes in a grid
world) or continuous inputs (muscle or motor control), depending on the agent
implementation.

--------------------------------------------------------------------------

## 1. What the theory already commits to

Four commitments in emergent-concepts.tex constrain action selection, and they
are unusual enough that most standard machinery is ruled out by them.

**1.1 Prediction is primary; reward is secondary.** The stated goal of the
system is accurate prediction supporting homeostasis, with simulation used to
resolve sensory valence problems as they arise. Valence tags and amplifies
structure; it is not a scalar to be maximized. (Sections: the position claims;
Sensory Valence.)

**1.2 Two modes, arbitrated by problem detection.** Default operation is
scripts of actions -- habits -- based on strongly associated conceptual
timelines, selected for general homeostasis. Only when there is a problem (a
predicted threat, negative valence such as hunger) does the agent seek
solutions through Option Generation and Simulation. This is a dual-process
architecture whose arbitration signal is PROBLEM DETECTION, not uncertainty
(as in the standard model-based/model-free arbitration literature) and not
value of computation (as in metareasoning). That is a genuine theoretical
distinctive. (Section: Action.)

**1.3 Actions are context-keyed, and that is what makes them transferable.**
Actions are recorded in relation to the current context, enabling transference
to future scenarios with the same or similar context. (Section: Action.)

**1.4 No long-term valence maximization.** The tex states explicitly that
actions are not selected on long-term sensory valence. Long-horizon objectives
-- a sequence of actions and predictions reaching some valence outcome -- must
therefore be produced by option generation plus simulation on demand, not by a
value function, a discounted return, or a policy trained against cumulative
reward. (Section: Action.)

Supporting machinery already named in the tex:

- **Action as an edge species**: source Context ~> Action ~> destination
  Context. This is an action model at the SITUATION grain -- "in this
  situation, this action leads to that situation" -- and it is what option
  generation and simulation would traverse. (Section: the node/edge
  inventory.)
- **Sensory valence**: continuous per channel (degree of hunger, of pain, of
  pleasure), negative for situations to be avoided; valence nodes attach to
  contexts with the continuous value as a weight, so contexts tagged with a
  signal can be recalled when that signal recurs; valence is available during
  recall to identify near-term objects or actions to steer toward or away
  from; it amplifies acquisition and multiplies the novelty threshold so
  high-stakes prediction failures spawn structure sooner. (Section: Sensory
  Valence; Figure: sensory valence tags on the episodic timeline.)
- **Simulation**: concepts and temporal traces enable simulation of known and
  novel situations by playing through temporal links, including MODIFIED
  simulation (playing through with modifications). (Section: Simulation.)
- **Option Generation**: indexed by concepts, timelines, and valence. The
  worked case is "I'm hungry": find solutions through association, using the
  valence associated with the anticipated problem to identify options, then
  simulation to select among options and paths. (Section: Option Generation.)
- **Introspection**: internal states available for observation include
  prediction and simulation confidence, recent memory, and recent perception
  -- the ability to inspect the recent episodic timeline. (Section:
  Introspection.)
- **Habit and prediction coupling**: successful prediction reinforces the
  concepts used; failure creates new temporal association; deviations from a
  script driven by prediction error are quickly recovered. (Sections:
  Prediction; Action.)

--------------------------------------------------------------------------

## 2. What information action selection needs

### 2.1 Available in the ontology today

- The current scene as matched concept instances at the correct abstraction
  level, with inherited structure resolved.
- The current context, re-matched as itself, with its relationship
  aggregations.
- Per-instance predictions from transforms keyed to (Concept, Context).
- CALIBRATED CONFIDENCE on every prediction. The edge posteriors yield
  predictive distributions with spread, not point estimates. This is more than
  most architectures have available at decision time and it is load-bearing
  for several proposals below.
- Valence nodes tagged to contexts, retrievable by the currently active
  valence signal -- the theory's own index from "I feel X" to "situations
  where X was present."
- The episodic timeline as an ordered sequence of re-matched contexts, with
  Action edges between them.
- Habit strength as association strength (edge counts and criteriality on the
  timeline links).
- Introspective access to prediction and simulation confidence.

### 2.2 The gaps, ranked

**GAP 1 -- Action-conditioned prediction exists at the context level but not
at the object level. (Highest consequence.)**

The Context ~> Action ~> Context edge gives an action model at the situation
grain. But transforms are keyed to (Concept, Context): they predict what will
happen, not what will happen IF I DO X. The tex asserts that "since the agent
can predict the currently present objects, it can predict how its own actions
will influence them," and that assertion does not follow from the machinery as
written. Without object-level action-conditioned prediction there is no basis
for comparing options at the grain where most manipulation happens.

Two routes, both with costs:

  (a) Key transforms to (Concept, Context, Action). Direct, but multiplies the
      conditioning space and therefore the data required per transform --
      exactly the sparsity that already causes trouble in the transform tier.

  (b) Represent the agent's own action as a PARTICIPANT in relationships, so
      the existing relationship-conditioned prediction covers action effects
      with no new keying. This requires a self/body concept that can stand in
      relationships to objects. More parsimonious; introduces a self-model
      commitment the tex has not made.

**GAP 2 -- What an action IS, structurally.**

The Action edge carries presence statistics only. It can name a discrete
action; it cannot parameterize one. Continuous control (muscle or motor
commands) has no home in the ontology as written.

The interesting candidate is ACTIONS AS CONCEPTS. An action concept would have
features (motor parameters, with the normal-gamma value law giving continuous
ranges and calibrated spread), transforms describing its effects, and contexts
of applicability. Three consequences follow for free, which is why the option
deserves serious consideration rather than dismissal:

  - Abstraction applies to actions, so action hierarchies emerge exactly as
    object hierarchies do (a "reach" parent over "reach-left" and "reach-far"
    children), with inheritance and override.
  - Habit scripts become sequences of abstract actions that inherit, so a
    script learned with one specific action transfers to any sibling.
  - Continuous action parameters get the same calibrated-uncertainty treatment
    as perceptual features, which the value-edge machinery already provides.

The cost is that "action" stops being a primitive edge label and becomes
another citizen of the concept graph, which is a real change to the ontology's
shape.

**GAP 3 -- Common currency across valence channels.**

Valence is continuous per channel. Nothing in the theory says how to trade
hunger against pain, or pleasure against threat. The action-selection
literature treats a common currency as a hard requirement for any central
selector (Redgrave, Prescott and Gurney 1999; Blumberg 1994 argues
specifically for CONTINUOUS currencies over boolean predicates -- close to the
tex's own position, made in 1994).

Options: a single homeostatic-deviation scalar; per-channel values with
urgency-based priority (the most-deviated channel dominates); or exchange
rates learned from experience. No option is free, and the choice has visible
behavioral consequences (compromise behavior, in Tyrrell's terms, requires
commensurable channels).

**GAP 4 -- Horizon composition without a discount factor.**

Multi-step plans must compare valence now against valence later. The theory
has no discounting, and should not acquire a tuned one.

A candidate the theory can afford: PREDICTIVE CONFIDENCE COMPOUNDING IS
ALREADY A DISCOUNT. Simulating three steps widens the predictive spread;
simulating ten collapses it toward the prior. Expected valence weighted by
prediction confidence yields horizon limiting from machinery that already
exists, with no new constant, and with a principled interpretation: do not
plan past where you can predict. This is the most promising unclaimed idea
identified in this pass and deserves examination on its own.

**GAP 5 -- Drive state representation.**

"Selected for general homeostasis" presupposes internal state with setpoints.
The cheapest answer consistent with everything else: interoceptive signals are
FEATURES like any other, so drive state enters the scene through the normal
feature path, and contexts therefore include interoceptive configuration. That
makes "I'm hungry" a context feature which automatically indexes
hunger-tagged memories -- exactly the retrieval the Option Generation section
describes. Nearly free; worth confirming as the intended reading.

**GAP 6 -- Persistence and interruption state.**

Avoiding dithering requires knowing that one is mid-script at step k, plus
hysteresis on switching away. The theory already uses self-measured hysteresis
idioms elsewhere (the merge dead zone, the monitor bands), so this is
reusable rather than new machinery -- but the executing-intention register
itself has to exist.

**GAP 7 -- Credit assignment for action failure, as distinct from prediction
failure.**

The identity and equivalence monitors handle "this concept mispredicted."
Nothing handles "the predictions were right and the chosen action was still
bad." That is the action-layer analog of a monitor, and the natural place for
the shadow-monitor construction to extend: a prequential comparison between
the action taken and the alternative that was runner-up, accumulating over
occasions rather than deciding on one outcome.

**GAP 8 -- Exploration / epistemic action.**

Nothing in the theory drives action toward informative states. Prediction
primacy suggests curiosity ought to be native, but "novelty spawns structure"
is passive: it reacts to surprise rather than seeking it. Whether epistemic
action is in scope is a theory question, not an implementation detail. The
active-inference literature's decomposition of expected free energy into
pragmatic and epistemic value is the natural lens for framing the choice, even
if its formalism is not adopted.

--------------------------------------------------------------------------

## 3. What "successful action selection" should mean

The strongest finding from the literature survey: most standard metrics assume
a scalar reward channel and cannot be used here -- but an entire reward-free
tradition exists, predating modern reinforcement learning, and it fits this
theory closely.

### 3.1 Transfers cleanly and is purpose-built

**Ethological requirements for action-selection mechanisms.** Tyrrell (1993)
derived fourteen requirements from ethology and built a benchmark environment
(ANIMALS: fifteen sub-problems, many internal and external stimuli, 35
low-level actions) in which competing mechanisms are scored comparatively. The
named requirements include persistence without dithering, opportunism,
interruptibility, action sequences, prioritizing urgent needs, using both
internal and external information, preferring consummatory over appetitive
actions, real-valued rather than boolean inputs, and compromise candidates --
"the need to be able to choose actions that, while not the best choice for any
one sub-problem alone, are best when all sub-problems are considered
simultaneously." This is the closest thing in the literature to a purpose-built
rubric for an agent like ours: reward-free, ethologically motivated, and its
criteria are exactly the behaviors that habit scripts plus valence should
produce.

**Basal-ganglia selection criteria.** Redgrave, Prescott and Gurney (1999)
give requirements that transfer essentially unchanged: salience must depend on
factors both extrinsic and intrinsic to the control system; selection depends
on RELATIVE salience in a non-stationary world; a selection terminates when
successful or when ineffective and may be INTERRUPTED by a competitor with
higher support. Their three desirable switching characteristics are directly
measurable from event logs with no reward channel:

  - CLEAN SWITCHING: a slight edge resolves rapidly and decisively.
  - ABSENCE OF DISTORTION: activated-but-unselected competitors must not
    interfere with the winner's expression.
  - AVOIDANCE OF DITHERING: no oscillation between closely matched
    competitors, resolved by persistence and hysteresis.

They also require salience expressible in a COMMON CURRENCY -- Gap 3 above,
arriving from the neuroscience side.

**Persistence versus opportunism, and time-sharing.** Blumberg (1994) names
the tradeoff precisely: "just the right amount of persistence," balancing too
little (dithering) against too much (missed opportunities), plus time-sharing
so low-priority activities still get expression, and a loose hierarchy in
which losing activities can issue recommendations to the winner (compromise
without full free-flow).

**Tunable tradeoff axes.** Maes (1989, 1993) frames four axes that make a
natural ablation design: goal-orientedness versus situation-orientedness,
inertia versus adaptivity, thoughtfulness versus speed, and sensitivity to
goal conflict. Sweep a parameter, plot the tradeoff curve.

### 3.2 Transfers with translation

- **Goal-conditioned success rate and path efficiency (SPL).** Reward-free;
  SPL rewards efficient paths, a natural readout for memory-based simulation.
- **Continual-learning measures**: backward transfer, forward transfer,
  forgetting, and intransigence. Reward-agnostic in form. Low forgetting and
  zero-shot forward transfer are where this architecture should dominate;
  intransigence is the guard against over-rigid scripts.
- **Anytime performance profiles** with the interruptible-versus-contract
  distinction (Dean and Boddy 1988; Zilberstein and Russell 1996). Requires
  only "quality of the current best plan" plus a clock. Memory-based
  simulation is naturally interruptible, and interruptibility is NOT a
  first-class axis in any modern benchmark suite -- so this is an opportunity
  to introduce a metric rather than borrow one.
- **Value of computation** (Russell and Wefald 1991): treat computations as
  actions and score deliberation by expected improvement in the object-level
  choice minus time cost. The cleanest available instrument for the
  simulate-or-run-the-script decision; a valence differential substitutes for
  expected utility. Keramati, Dezfouli and Piray (2011) give the same idea
  scaled by a rate term.
- **Subroutine quality without reward** (Solway et al. 2014): Bayesian model
  comparison over which subroutine set best explains observed solution
  behavior. The best available criterion for asking whether the discovered
  habit scripts are the RIGHT scripts.
- **Deliberation cost and switching frequency** from the options literature
  (Harb et al. 2018): habit scripts are precisely a mechanism for not
  re-deliberating, so mean script duration and switch rate are direct,
  reward-free readouts.
- **Reward-optional benchmarks**: Crafter (Hafner 2022) scores 22 achievements
  with a geometric mean so rare deep achievements dominate, and explicitly
  permits agents learning from intrinsic objectives. Animal-AI (Crosby et al.
  2020) uses 300 hidden one-shot tests across ten categories whose names --
  internal models, object permanence, causal reasoning, spatial reasoning --
  are exactly the competences a predictive-simulation architecture claims.

### 3.3 Does not transfer

Cumulative return, regret, sample-efficiency-to-threshold curves, and most
breadth suites presume a scalar reward channel. So does the two-step
model-based/model-free index -- and there is a further, sharper problem with
it: Feher da Silva and Hare (2020) show that a purely model-based agent
holding a DIFFERENT TASK MODEL than the experimenter assumes produces the
model-free behavioral signature. For an agent whose ontology is by
construction its own and not the experimenter's, that confound is close to
guaranteed.

### 3.4 The showcase test, and the falsifiable prediction

OUTCOME DEVALUATION (Dickinson 1985; Balleine and Dickinson 1998) is the
psychology literature's instrument for exactly this question. Train an
instrumental response; devalue the outcome (sensory-specific satiety, or a
taste aversion); test IN EXTINCTION so no feedback-driven relearning can
occur. A system that caches action values from experienced reward keeps
responding; a system that consults the value of the predicted outcome does
not.

This architecture makes a two-part prediction that the animal literature has
spent forty years documenting, and it follows from ONE mechanism rather than
two competing controllers:

  - When no problem is detected, the agent runs the habit script and shows
    habit-like insensitivity to devaluation.
  - When devaluation creates a detected valence problem, the agent switches to
    option generation and shows goal-directed sensitivity IMMEDIATELY, without
    relearning, because valence attaches to predicted outcome concepts rather
    than to cached action values.

Very few architectures predict both halves from a single mechanism. Two
cautions from the literature, both worth respecting:

  - Passing the test too easily demonstrates flexibility but not the
    efficiency/flexibility TRADEOFF, which is what the field actually cares
    about. Report devaluation sensitivity alongside deliberation cost saved by
    habits.
  - Devaluation insensitivity cannot by itself distinguish a strong habit from
    weak goal-direction (Watson and de Wit 2018), and several well-powered
    human studies have failed to induce habits at all (de Wit et al. 2018;
    Pool et al. 2022). Contingency degradation is the recommended second
    diagnostic, and response latency is more sensitive than choice.

A stronger design than the bare test: a PARAMETRIC PROPAGATION experiment --
vary how far valence updates reach into cached scripts (immediate, lazy on
retrieval, blocked) and show the devaluation curve moves as the theory
predicts.

--------------------------------------------------------------------------

## 4. Open issues for the author

Ranked by how much downstream design they constrain.

1. **Object-level action-conditioned prediction (Gap 1).** Extend transform
   keying to include the action, or represent the agent's action as a
   relationship participant plus a self-concept? Everything downstream depends
   on this.
2. **Actions as concepts (Gap 2).** Adopt it -- inheriting action abstraction,
   continuous parameters, and script inheritance for free -- or keep actions
   as bare edge labels and accept discrete-only action selection?
3. **Common currency (Gap 3).** What trades hunger against pain? Single
   scalar, urgency priority, or learned exchange?
4. **Confidence as discount (Gap 4).** Is bounding simulation depth by
   predictive confidence collapse the theory's answer to horizon composition?
5. **Interoception as features (Gap 5).** Confirm, or specify otherwise.
6. **Epistemic action (Gap 8).** In scope, or explicitly out?
7. **A framing question.** The no-long-term-valence commitment plus
   problem-triggered deliberation is a DISTINCTIVE, not merely a limitation --
   but it entails that the agent will underperform a planner on tasks
   requiring long premeditated chains with no interim valence signal. Is that
   a prediction the theory wants to own, or a gap to close?

Items 1, 2 and 4 should be settled first: they determine what an "option" even
is, which in turn determines which candidate algorithms are worth surveying.

--------------------------------------------------------------------------

## 5. Proposed scoring framework (for discussion)

Four tiers, each paired with a "do not fake it" counterpart, in the style that
worked for the earlier experiment campaigns.

**Tier 1 -- mechanism integrity (reward-free).** Dithering rate; switch
latency; interrupt latency; persistence duration; compromise-action incidence;
distortion (does a losing option corrupt the winner's execution?).
COUNTERPART: an agent that never switches passes the dithering test trivially,
so every stability measure is paired with an opportunism measure.

**Tier 2 -- competence.** Goal-conditioned success and path efficiency under
homeostatic drives; achievement breadth; state coverage. COUNTERPART: success
must not come from one degenerate strategy -- report per-drive and
per-achievement profiles rather than a single scalar.

**Tier 3 -- the theory's distinctive claims (where it should uniquely excel).**
Action transfer to a new context on first encounter, tested at n = 1 (the tex's
transference claim); the two-mode devaluation signature of section 3.4;
interruptible anytime profiles for simulation; deliberation cost saved by
habits, measured against an always-deliberate twin.

**Tier 4 -- stability over long runs (paramount).** The script inventory
converges; no action-selection oscillation; plan quality does not decay as the
ontology grows; deliberation cost stays bounded as structure accumulates.

**Baselines.** Random; greedy one-step valence; always-deliberate (no habits);
habit-only (never deliberate); and a scalar-reward reinforcement-learning agent
on the same task as an external reference point, with the asymmetry stated
honestly rather than hidden.

--------------------------------------------------------------------------

## 6. References

ALL ENTRIES ARE CANDIDATE REFERENCES -- unread by the author as of 2026-08-06.
Verification notes are included where the underlying text could not be checked
directly; those should be confirmed before any of them is cited in the paper.

### Most valuable to read first

1. Tyrrell, T. (1993). *Computational Mechanisms for Action Selection.* PhD
   thesis, University of Edinburgh. The fourteen ethological requirements plus
   the ANIMALS benchmark. VERIFICATION NOTE: only requirement 12 (compromise
   candidates) was confirmed verbatim, quoted in Crabbe (2007) from p. 174; the
   other thirteen are attested in secondary sources but their exact wording and
   numbering were not confirmed. Pull the thesis, or the companion article:
   Tyrrell, T. (1993). "The Use of Hierarchies for Action Selection."
   *Adaptive Behavior* 1(4).

2. Redgrave, P., Prescott, T. J., and Gurney, K. (1999). "The basal ganglia: a
   vertebrate solution to the selection problem?" *Neuroscience* 89(4),
   1009-1023. Selection requirements, the three switching characteristics
   (clean switching, absence of distortion, avoidance of dithering), and the
   common-currency constraint. Criteria confirmed verbatim from the White Rose
   preprint.

3. Dickinson, A. (1985). "Actions and habits: the development of behavioural
   autonomy." *Philosophical Transactions of the Royal Society B* 308(1135),
   67-78. The devaluation logic. See also Balleine, B. W., and Dickinson, A.
   (1998). "Goal-directed instrumental action: contingency and incentive
   learning and their cortical substrates." *Neuropharmacology* 37, 407-419.
   Modern protocol: Pierce-Messick et al. (2025), *Nature Protocols* 20,
   518-538.

4. Russell, S., and Wefald, E. (1991). "Principles of metareasoning."
   *Artificial Intelligence* 49(1-3), 361-395. Value of computation: the
   cleanest instrument for the simulate-or-act-on-habit decision. Book-length
   version: *Do the Right Thing* (MIT Press, 1991).

5. Blumberg, B. (1994). "Action-Selection in Hamsterdam: Lessons from
   Ethology." SAB 1994. Persistence versus opportunism, time-sharing, and the
   argument for continuous common currencies over boolean predicates.
   Confirmed verbatim.

### Action selection and behavior-based AI

6. Maes, P. (1989). "How to do the Right Thing." *Connection Science* 1(3),
   291-323. Four tunable tradeoff axes.
7. Maes, P. (1993). "Modeling Adaptive Autonomous Agents." *Artificial Life*
   1(1-2), 135-162.
8. Crabbe, F. (2007). "Compromise Strategies for Action Selection."
   *Philosophical Transactions of the Royal Society B*. Source of the verified
   Tyrrell quotation.
9. Bryson, J. (2000). "Hierarchy and Sequence vs. Full Parallelism in Action
   Selection." SAB 2000, 147-156. Re-runs Tyrrell's environment as a benchmark.
10. Prescott, T. J., et al. (2002). "Robot models of the basal ganglia."
    IBAGS 2002. Empirical traces of clean switching, persistence, and
    interrupt resistance.

### Habit versus goal-directed control, and arbitration

11. Watson, P., and de Wit, S. (2018). "Current limits of experimental
    research into habits and future directions." *Current Opinion in
    Behavioral Sciences* 20, 33-39. Why devaluation insensitivity alone cannot
    distinguish strong habit from weak goal-direction.
12. de Wit, S., et al. (2018). *Journal of Experimental Psychology: General*
    147(7), 1043-1065. Five failed human habit inductions.
13. Pool, E., et al. (2022). *Learning and Memory* 29(1), 16. Four-lab
    preregistered null on training amount.
14. Daw, N. D., Gershman, S. J., Seymour, B., Dayan, P., and Dolan, R. J.
    (2011). "Model-based influences on humans' choices and striatal prediction
    errors." *Neuron* 69(6), 1204-1215. The two-step task. USE WITH CAUTION --
    see next entry.
15. Feher da Silva, C., and Hare, T. A. (2020). "Humans primarily use
    model-based inference in the two-stage task." *Nature Human Behaviour* 4,
    1053-1066. A model-based agent with a different task model than the
    experimenter assumes produces the model-free signature. This is why the
    two-step index should not be used to score this architecture.
16. Daw, N. D., Niv, Y., and Dayan, P. (2005). "Uncertainty-based competition
    between prefrontal and dorsolateral striatal systems for behavioral
    control." *Nature Neuroscience* 8(12), 1704-1711.
17. Keramati, M., Dezfouli, A., and Piray, P. (2011). "Speed/accuracy
    trade-off between the habitual and the goal-directed processes." *PLoS
    Computational Biology* 7(5), e1002055. Deliberation benefit priced against
    time cost -- the most portable arbitration metric found.
18. Lee, S. W., Shimojo, S., and O'Doherty, J. P. (2014). "Neural computations
    underlying arbitration between model-based and model-free learning."
    *Neuron* 81(3), 687-699.

### Deliberation, planning, and bounded rationality

19. Dean, T., and Boddy, M. (1988). "An analysis of time-dependent planning."
    AAAI 1988. Anytime algorithms.
20. Zilberstein, S., and Russell, S. (1996). "Optimal composition of real-time
    systems." *Artificial Intelligence* 82, 181-213. See also Zilberstein
    (1996), "Using anytime algorithms in intelligent systems," *AI Magazine*
    17(3) -- performance profiles and the interruptible-versus-contract
    distinction.
21. Simon, H. A. (1955). "A behavioral model of rational choice." *Quarterly
    Journal of Economics* 69(1), 99-118. Satisficing and aspiration levels.
22. Lieder, F., and Griffiths, T. L. (2020). "Resource-rational analysis."
    *Behavioral and Brain Sciences* 43, e1. The framework for arguing that
    script reuse is rational rather than lazy -- but it requires declaring the
    resource cost model explicitly.
23. Russell, S., and Subramanian, D. (1995). "Provably bounded-optimal
    agents." *JAIR* 2, 575-609.
24. Niv, Y., Daw, N. D., Joel, D., and Dayan, P. (2007). "Tonic dopamine:
    opportunity costs and the control of response vigor."
    *Psychopharmacology* 191(3), 507-520. Response vigor and latency set by
    average rate -- relevant if valence rate replaces reward rate, which is a
    substantive theoretical choice rather than a translation.

### Hierarchy, options, and subroutine quality

25. Sutton, R. S., Precup, D., and Singh, S. (1999). "Between MDPs and
    semi-MDPs: A framework for temporal abstraction in reinforcement
    learning." *Artificial Intelligence* 112, 181-211.
26. Solway, A., Diuk, C., Cordova, N., Yee, D., Barto, A. G., Niv, Y., and
    Botvinick, M. M. (2014). "Optimal behavioral hierarchy." *PLoS
    Computational Biology* 10(8), e1003779. Reward-independent Bayesian
    criterion for which subroutine set best explains behavior -- the best fit
    found for scoring habit scripts.
27. Harb, J., Bacon, P.-L., Klissarov, M., and Precup, D. (2018). "When
    waiting is not an option: learning options with a deliberation cost." AAAI
    2018.
28. Nachum, O., et al. (2019). "Why does hierarchy (sometimes) work so well in
    reinforcement learning?" arXiv:1909.10618. Ablations attributing most
    hierarchy benefit to improved exploration rather than semantic structure --
    adopt the methodology: any claimed gain from scripts must be attributed,
    not merely observed.

### Active inference (for framing the epistemic-action question)

29. Friston, K., Rigoli, F., Ognibene, D., Mathys, C., Fitzgerald, T., and
    Pezzulo, G. (2015). "Active inference and epistemic value." *Cognitive
    Neuroscience* 6(4), 187-214. Pragmatic versus epistemic value.
30. Da Costa, L., et al. (2020). "Active inference on discrete state-spaces: a
    synthesis." *Journal of Mathematical Psychology* 99, 102447.
31. Millidge, B., Tschantz, A., and Buckley, C. L. (2021). "Whence the
    expected free energy?" *Neural Computation* 33(2), 447-482. Critical
    treatment.
32. Sajid, N., Ball, P. J., Parr, T., and Friston, K. J. (2021). "Active
    inference: demystified and compared." *Neural Computation* 33(3),
    674-712. Useful chiefly for its EXPERIMENTAL DESIGN: how a no-reward-channel
    agent is scored behaviorally.

### Evaluation methodology and benchmarks

33. Crosby, M., Beyret, B., Shanahan, M., Hernandez-Orallo, J., Cheke, L., and
    Halina, M. (2020). "The Animal-AI Testbed and Competition." PMLR 123
    (NeurIPS 2019 Competition Track). 300 hidden one-shot tests across ten
    categories. Best empirical fit found.
34. Hafner, D. (2022). "Benchmarking the Spectrum of Agent Capabilities." ICLR
    2022. Crafter: 22 achievements, geometric-mean scoring, explicitly
    reward-optional.
35. Anderson, J. R., and Lebiere, C. (2003). "The Newell Test for a theory of
    cognition." *Behavioral and Brain Sciences* 26(5), 587-601. Twelve criteria
    as a graded qualitative rubric; no reward channel presupposed.
    VERIFICATION NOTE: the underlying Newell (1990) constraint lists could not
    be retrieved verbatim -- do not quote a numbered list without checking
    *Unified Theories of Cognition* directly.
36. Langley, P., Laird, J. E., and Rogers, S. (2009). "Cognitive
    architectures: Research issues and challenges." *Cognitive Systems
    Research* 10(2), 141-160. VERIFICATION NOTE: exact criteria wording
    unverified; full text was inaccessible.
37. Kotseruba, I., and Tsotsos, J. K. (2020). "40 years of cognitive
    architectures: core cognitive abilities and practical applications." *AI
    Review* 53(1), 17-94. Compares 84 architectures with action selection as an
    explicit axis -- useful for positioning against Soar, ACT-R and CLARION.
38. Laird, J. E., Lebiere, C., and Rosenbloom, P. S. (2017). "A Standard Model
    of the Mind." *AI Magazine* 38(4), 13-26.
39. Agarwal, R., Schwarzer, M., Castro, P. S., Courville, A., and Bellemare,
    M. G. (2021). "Deep reinforcement learning at the edge of the statistical
    precipice." NeurIPS 2021. Score-agnostic statistical machinery
    (interquartile mean, stratified bootstrap confidence intervals,
    performance profiles) that can wrap any success-rate measure.
40. Lopez-Paz, D., and Ranzato, M. (2017). "Gradient episodic memory for
    continual learning." NeurIPS 2017. Backward and forward transfer
    definitions.
41. Chaudhry, A., Dokania, P. K., Ajanthan, T., and Torr, P. H. S. (2018).
    "Riemannian walk for incremental learning: understanding forgetting and
    intransigence." ECCV 2018.
42. New, A., Baker, M., Nguyen, E., and Vallabha, G. (2022). "Lifelong
    Learning Metrics." arXiv:2201.08278. DARPA L2M's deliberately
    measure-agnostic formalism.
43. Anderson, P., et al. (2018). "On evaluation of embodied navigation
    agents." arXiv:1807.06757. Success weighted by path length (SPL).
44. Hernandez-Orallo, J. (2017). *The Measure of All Minds.* Cambridge
    University Press. Ability profiles rather than scalar scores -- the right
    vocabulary for arguing that a capability profile is the correct evaluation
    object here.

### Note on what was deliberately excluded

Benchmarks requiring a scalar reward channel to run at all -- bsuite, MiniHack,
NetHack Learning Environment, BabyAI, Procgen, Melting Pot, Alchemy, XLand --
were surveyed and set aside. Their scoring cannot be applied to an agent
without a reward channel, although bsuite's radar-profile PRESENTATION is worth
borrowing even where its scoring is not.
