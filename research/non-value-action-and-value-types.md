# Non-value decision frameworks, action without a chooser, why act at all,
# and the taxonomy of value

Date: 2026-08-30. Four verified-citation sweeps answering: (1) decision
frameworks that are not value-based; (2) theories of action that do not
presuppose a decision maker (the homunculus worry); (3) why act at all if
homeostasis favors inactivity; (4) near-term value functions, types of value,
and how action value is known. All DOIs below were checked against the
Crossref API for title + first author + journal + year match. Companion to
non-valence-action-research.md, valence-tagging-and-info-seeking-evidence.md,
near-term-action-selection.md.

CITATION AUDIT NOTE. On 2026-08-30 all 150 DOIs previously cited in this
conversation were re-checked against Crossref: 150/150 resolved to the correct
paper, including Rangel, Camerer & Montague 2008 = 10.1038/nrn2357. A further
99 DOIs used in this document were verified the same way. Errors found and
corrected during this work: Le Heron et al. 2020 is J Neurosci (not Nat Hum
Behav); no "Guitart-Masip et al. 2016" vigor paper exists (real one is 2011,
J Cogn Neurosci); Louie, Grattan & Glimcher 2011 is 10.1523/JNEUROSCI.1237-11
.2011 (a circulating variant ...0895-11.2011 is Ballard et al.); Rangel &
Clithero 2012 is 10.1016/j.conb.2012.07.011 (...07.009 is Adams et al.);
Schoenbaum et al. 2009 Nat Rev Neurosci is nrn2753 (nrn2682 is Kaye et al.).
Litwin & Milkowski 2020 title is "Unification by Fiat", not "by fiction".
Baranes, Oudeyer & Gottlieb 2014 is Front Neurosci, not Vision Res.

===========================================================================

## PART 1: DECISION FRAMEWORKS THAT ARE NOT VALUE-BASED

### 1.1 Bounded rationality and fast-and-frugal heuristics

Simon replaced "maximize over the choice set" with sequential search plus an
aspiration level: options are encountered one at a time and the first that
clears a satisfactory threshold is taken, so no option is ever scored against
a competitor. Simon 1955, QJE, 10.2307/1884852; Simon 1956, Psychol Rev,
10.1037/h0042769. Take-the-best orders cues by validity, looks them up one at
a time, stops at the first that discriminates: attributes are never weighted
and summed, so a cue that loses on the first discriminating dimension cannot
be compensated. Gigerenzer & Goldstein 1996, Psychol Rev,
10.1037/0033-295X.103.4.650. Recognition heuristic: Goldstein & Gigerenzer
2002, 10.1037/0033-295X.109.1.75.
CONTESTED. Broder found take-the-best adopted only under specific
information-cost regimes (10.1037/0278-7393.26.5.1332). Newell & Shanks found
most participants violated the stopping rule and searched compensatorily
(10.1037/0278-7393.29.1.53). Dougherty et al. argue cue validities come from
an unmodeled memory system, so the integration is smuggled in
(10.1037/0033-295X.115.1.199). Hilbig & Richter: only a minority fit the
recognition heuristic (10.1111/j.1756-8765.2010.01123.x).

### 1.2 Lexicographic rules, elimination by aspects, priority heuristic

Elimination by aspects: options are feature sets; at each stage an aspect is
drawn with probability proportional to its weight and every option lacking it
is deleted. No option-level utility is formed, which is how it produces
similarity effects and regularity violations. Tversky 1972, Psychol Rev,
10.1037/h0032955. Note aspects DO carry scale values -- value is present,
merely never aggregated to the option. Priority heuristic: compare minimum
outcomes, then probability of the minimum, then maximum, with a fixed 1/10
aspiration threshold; never multiplies probability by outcome. Brandstatter,
Gigerenzer & Hertwig 2006, 10.1037/0033-295X.113.2.409.
CONTESTED. Birnbaum built gambles where it fails systematically
(10.1037/0033-295X.115.1.253); Glockner & Betsch's decision times contradict
serial search (10.1037/0278-7393.34.5.1055).

### 1.3 Matching law and melioration

Relative response rate matches relative reinforcement rate (Herrnstein 1961,
JEAB, 10.1901/jeab.1961.4-267). Melioration is the process account: shift
allocation toward whichever alternative currently yields the higher LOCAL
return; matching is the fixed point. The strong evidence that no global value
is maximized is that melioration reliably lands on non-optimal allocations
(Vaughan 1981, JEAB, 10.1901/jeab.1981.36-141). Loewenstein & Seung showed
matching emerges generically from covariance-based synaptic plasticity with
NO value representation anywhere in the circuit (PNAS 2006,
10.1073/pnas.0505220103).
IMPORTANT CORRECTION. Sugrue, Corrado & Newsome 2004 is explicitly
VALUE-BASED, not value-free: "Matching Behavior and the Representation of
Value in the Parietal Cortex", LIP tracks fractional-income value
(10.1126/science.1094765). The neuroscience of matching largely re-imported
value.

### 1.4 Decision by sampling and query theory (borderline)

Decision by sampling denies an absolute utility scale: a magnitude's value is
its RANK within a sample drawn from memory and environment, computed by binary
ordinal comparisons. Stewart, Chater & Brown 2006, Cogn Psychol,
10.1016/j.cogpsych.2005.10.003. Query theory makes valuation a sequence of
memory queries whose order is set by the frame; output interference makes the
first query dominant, producing the endowment effect, which reverses when
query order is manipulated. Johnson, Haubl & Keinan 2007,
10.1037/0278-7393.33.3.461.
HONEST READING: neither is value-free. Query theory's own subtitle is "a query
theory of value construction". They reject STORED ABSOLUTE value, not value.
See Vlaev et al. 2011 TiCS "Does the brain calculate value?",
10.1016/j.tics.2011.09.008.

### 1.5 Parallel constraint satisfaction

Options, cues and goals are nodes in a recurrent network; activation spreads
until the network settles into a maximally coherent state. Glockner & Betsch
2008, Judgm Decis Mak, 10.1017/S1930297500002424. Distinctive prediction:
evidence strength CHANGES during deliberation to cohere with the emerging
choice (coherence shifts), which fixed-utility comparison cannot generate.
Holyoak & Simon 1999, JEP:General, 10.1037/0096-3445.128.1.3.
CONTESTED. Settling is gradient descent on an energy function and the winning
node's activation is a scalar that gets compared -- arguably value comparison
by another algorithm. Also hard to falsify (10.1016/j.cognition.2014.08.017).

### 1.6 Control-theoretic and cybernetic frameworks

Perceptual control theory: behavior controls perception, not the reverse. Each
loop compares a perceptual signal to a reference and acts to null the error;
output is whatever varies to keep perception at reference. There are no
options to score. Powers 1973, Science, 10.1126/science.179.4071.351; Powers
1978, Psychol Rev, 10.1037/0033-295X.85.5.417; Marken & Mansell 2013,
10.1037/a0032933. Ashby's ultrastability is starker: when essential variables
leave viable bounds a step-mechanism RANDOMLY re-parameterizes until stability
returns -- adaptation with no evaluation of alternatives. Ashby 1947, J Gen
Psychol, 10.1080/00221309.1947.9918144; Design for a Brain, 10.1037/11592-000.
CONTESTED. Error is a scalar distance from a scalar setpoint, and nulling
squared error IS minimizing a cost -- one step from optimal control, where the
cost functional is a utility (Todorov 2004, 10.1038/nn1309). PCT also
under-specifies where reference signals come from, which is where preference
would live.

### 1.7 Active inference

Policies are scored by expected free energy = pragmatic term (divergence
between predicted and preferred observations) + epistemic term (expected
information gain), with no separate reward function; "value" is absorbed into
priors over observations. Friston et al. 2015, Cogn Neurosci,
10.1080/17588928.2015.1020053; Friston, Daunizeau, Kilner & Kiebel 2010, Biol
Cybern, 10.1007/s00422-010-0364-z.
CONTESTED, STRONGLY. EFE is a scalar per policy chosen by softmax --
structurally a value comparison. Millidge, Tschantz & Buckley show EFE is NOT
simply "free energy in the future" and construct an equally natural extension
(FEEF) that DISCOURAGES exploration, so the epistemic bonus is a modelling
choice, not a consequence of the FEP (Neural Comput 2021,
10.1162/neco_a_01354). Da Costa et al. state precisely when active inference
produces Bellman-optimal reward-maximizing actions (Neural Comput 2023,
10.1162/neco_a_01574). Dark-room objection: Sun & Firestone 2020,
10.1016/j.tics.2020.02.006.

### 1.8 Ecological and dynamical-systems accounts

Affordances are action possibilities specified directly in the optic array, so
behavior is selection-FOR rather than selection-OF. Warren models the
agent-environment system as coupled dynamics: stable behaviors are attractors
and behavioral change is a BIFURCATION when a control parameter crosses
critical value, with body-scaled ratios rather than utilities determining what
is afforded. Warren 2006, Psychol Rev, 10.1037/0033-295X.113.2.358. Kelso's
bimanual antiphase-to-in-phase switch at critical frequency is a phase
transition, not a decision (10.1152/ajpregu.1984.246.6.R1000).
CONTESTED. These models use potential functions, and an attractor landscape is
formally a value landscape. Cisek's affordance competition is the explicit
hybrid -- affordances compete but are BIASED by value signals
(10.1098/rstb.2007.2054).

### 1.9 Other candidates

- Evidence accumulation / SDT: the free parameter is a decision bound, not a
  utility (Bogacz et al. 2006, 10.1037/0033-295X.113.4.700). But the same
  architecture serves value-based choice by feeding value differences into the
  drift rate -- value-AGNOSTIC, not value-free.
- Value-free habits: direct strengthening of recently taken actions with no
  outcome encoding, reproducing devaluation insensitivity (Miller, Shenhav &
  Ludvig 2019, Psychol Rev, 10.1037/rev0000120). Removes OUTCOME value but
  retains a scalar habit strength per action.
- Actor-only policy gradient: REINFORCE never represents a value function
  (Williams 1992, Mach Learn, 10.1007/BF00992696) -- but the gradient
  estimator multiplies by a scalar return and baselines are literally value
  functions.
- Bewley's Knightian decision theory: preferences are INCOMPLETE and an
  inertia assumption keeps the status quo unless an alternative dominates
  under every admissible prior, so no complete ordering and hence no utility
  representation exists by construction. 10.1007/s102030200006.
- Field-internal skepticism about value itself: Hayden & Niv 2021, "The case
  against economic values in the orbitofrontal cortex (or anywhere else in the
  brain)", Behav Neurosci, 10.1037/bne0000448; Juechems & Summerfield 2019,
  10.1016/j.tics.2019.07.012.

### Part 1 verdict

GENUINELY VALUE-FREE (no scalar attached to alternatives at all): perceptual
control theory and Ashby's ultrastability (no alternatives to score);
Kelso-style phase transitions; Bewley's incomplete preferences (absence of a
complete ordering rules out utility representation as a THEOREM);
covariance-based plasticity accounts of matching.
MERELY HIDING A VALUE FUNCTION: active inference (scalar EFE + softmax);
parallel constraint satisfaction (energy function + scalar activation);
decision by sampling and query theory (explicitly construct a value);
resource-rational analysis (expected utility minus compute cost); policy
gradient (scalar return); melioration (local return rate is a value).
GENUINELY INTERMEDIATE: satisficing, take-the-best, elimination by aspects,
priority heuristic, value-free habits. These eliminate the COMMON CURRENCY --
attributes are never traded off into one option-level score -- while retaining
scalars at a lower level (aspiration thresholds, cue validities, aspect
weights, habit strengths). A break from INTEGRATION, not from MAGNITUDE. The
weakest link is empirical: the case that people use non-compensatory rules by
default is contested (Broder; Newell & Shanks; Hilbig & Richter).

===========================================================================

## PART 2: ACTION WITHOUT A CHOOSER (the homunculus problem)

### 2.1 The problem stated, and the accepted test

Ryle's regress: if acting intelligently requires an inner act of considering a
rule, that inner act must itself be done intelligently, ad infinitum -- his
"intellectualist legend" is exactly the move "decision making" makes. Ryle,
The Concept of Mind, 10.4324/9780203875858. Dennett's Cartesian theater is the
spatial version. His positive move (homuncular functionalism): homunculi are a
DEBT, NOT A FRAUD -- legitimate only if each is replaceable by a committee of
progressively stupider homunculi terminating in parts so dumb a machine can be
one. Dennett, Brainstorms, 10.7551/mitpress/1664.001.0001; "Artificial
Intelligence as Philosophy and as Psychology", 10.7551/mitpress/11146.003.0013;
Dennett 2001, 10.1016/S0010-0277(00)00130-X; Lycan 1981, 10.2307/2025395.
THE ACCEPTED RESOLUTION IS A TEST, NOT A PROHIBITION: does the theory
decompose its chooser, or is the chooser primitive?
Attneave 1961 "In defense of homunculi" (in Rosenblith ed., Sensory
Communication, MIT Press) is UNVERIFIED -- not separately indexed in Crossref,
OpenAlex, or Semantic Scholar.

### 2.2 Ideomotor theory and the Theory of Event Coding

James's principle: the idea of a movement's sensory consequences is sufficient
to produce it, absent inhibition. Mechanism: bidirectional action-effect
associations, so activating the EFFECT code activates the motor code that
produced it. There is no selector reading a goal and emitting a command,
because in common coding the goal representation and the action representation
are the same distal event code. Hommel, Musseler, Aschersleben & Prinz 2001,
BBS, 10.1017/S0140525X01000103; Hommel 2019 "TEC V2.0",
10.3758/s13414-019-01779-4; Shin, Proctor & Capaldi 2010, Psychol Bull,
10.1037/a0020541. Evidence: after action-effect training, presenting the
effect tone biases the associated keypress (Elsner & Hommel 2001,
10.1037/0096-1523.27.1.229).
CRITIQUE: TEC must explain WHICH of many anticipated effects becomes active,
and answers with "intentional weighting" of feature dimensions by task set --
a selector under another name, acknowledged as the open control problem.

### 2.3 Perceptual control theory and cybernetics

Output varies to hold a PERCEPTUAL signal near a reference, so behavior is a
side effect of controlling perception under disturbance. Nothing computes an
action -- output is whatever loop gain and disturbance jointly force.
Hierarchy is the key anti-homuncular device: a higher loop acts ONLY by
setting the reference signals of lower loops, never by commanding effectors.
Powers 1973/1978 as above; Marken 1986, 10.1037/0096-1523.12.3.267.
CRITIQUE: top-level reference signals are exogenous, so the homunculus is
pushed to the apex rather than eliminated.

### 2.4 Ecological psychology and behavioral dynamics

State variables span agent AND environment; behavior is an attractor of the
coupled system; a "decision" is a bifurcation. Fajen & Warren model steering
as a damped oscillator with goals as attractors and obstacles as repellers --
route selection falls out of summed forces and is never computed
(10.1037/0096-1523.29.2.343). HKB is the cleanest demonstration: bimanual
antiphase destabilizes as frequency rises and spontaneously switches to
in-phase, with critical fluctuations and hysteresis predicted quantitatively
-- a switch with no switcher. Haken, Kelso & Bunz 1985, Biol Cybern,
10.1007/BF00336922; Kelso 1984, 10.1152/ajpregu.1984.246.6.R1000; Schoner &
Kelso 1988, 10.1126/science.3281253; Thelen & Smith 1994,
10.7551/mitpress/2524.001.0001.
CRITIQUE: order parameters must be identified per task; scaling beyond
rhythmic or locomotor tasks is unproven.

### 2.5 Behavior-based robotics

Subsumption decomposes by ACTIVITY rather than function: parallel layers each
wire sensors to actuators, and higher layers subsume lower ones by suppressing
message streams on fixed wires. No central arbiter, no world model, no plan --
"the world is its own best model". Brooks 1991, Artif Intell,
10.1016/0004-3702(91)90053-M; Brooks 1986, IEEE J Robot Autom,
10.1109/JRA.1986.1087032. Arkin's motor schemas take the fusion route: each
schema emits a vector and outputs sum (10.1177/027836498900800406).
CRITIQUE: Kirsh argues concept-free behavior will not scale
(10.1016/0004-3702(91)90054-N); and arbitration is not eliminated, it is
hard-wired at design time -- the engineer is the homunculus.

### 2.6 Enactivism and autopoiesis

An autopoietic system continuously produces the network that produces it; it
is STRUCTURALLY DETERMINED, so the environment perturbs but never instructs.
Action is the ongoing conservation of a precarious organization, not selection
among options. Di Paolo adds adaptivity to generate normativity -- the system
must sense and regulate its distance from viability boundaries for anything to
count as good FOR IT. Di Paolo 2005, 10.1007/s11097-005-9002-y; Barandiaran,
Di Paolo & Rohde 2009, 10.1177/1059712309343819; Di Paolo, Buhrmann &
Barandiaran 2017, 10.1093/acprof:oso/9780198786849.001.0001; Varela, Thompson
& Rosch 1991, 10.7551/mitpress/6730.001.0001.
CRITIQUE: rich on constitutive conditions, thin on mechanism -- viability and
normativity do the explanatory work a selector otherwise would.

### 2.7 Central pattern generators and motor primitives

Isolated circuits (lamprey locomotor network, crustacean stomatogastric
ganglion) produce patterned rhythmic output with no sensory input and no
descending signal specifying the pattern. Descending drive is TONIC: it sets
speed, direction, gait, while neuromodulators reconfigure one anatomical
circuit into many functional ones. Marder & Bucher 2001, Curr Biol,
10.1016/S0960-9822(01)00581-4; Grillner 2003, Nat Rev Neurosci, 10.1038/nrn1137
. Frog spinal microstimulation yields a small set of force fields that combine
by VECTOR SUMMATION, so complex movements are parameterizations of existing
dynamics. Bizzi, Mussa-Ivaldi & Giszter 1991, Science, 10.1126/science.1857964;
Mussa-Ivaldi, Giszter & Bizzi 1994, PNAS, 10.1073/pnas.91.16.7534; d'Avella,
Saltiel & Bizzi 2003, Nat Neurosci, 10.1038/nn1010.
THE STRONGEST LITERAL CASE that selection reduces to parameter setting on an
already-running process.
CRITIQUE: synergies may be an artifact of dimensionality reduction and task
constraints (Tresch & Jarc 2009, 10.1016/j.conb.2009.09.002); the
parameter-setter upstream remains unexplained.

### 2.8 Active inference: predictions, not commands

The specific claim: descending motor signals are PROPRIOCEPTIVE PREDICTIONS,
and classical spinal reflex arcs are the comparators that cancel the resulting
proprioceptive prediction error by moving the limb. This eliminates both the
inverse model and the efference copy -- no controller computes torques, only a
prediction the periphery makes true. Cost functions are replaced by priors
over trajectories. Adams, Shipp & Friston 2013, Brain Struct Funct,
10.1007/s00429-012-0475-5; Friston 2011, Neuron, 10.1016/j.neuron.2011.10.018;
Brown et al. 2013, 10.1007/s10339-013-0571-3.
CRITIQUES: (a) movement requires proprioceptive precision to be ATTENUATED,
and precision-setting is itself an unexplained control act -- the chooser
reappears as "which priors are precise"; (b) accommodates any result (Litwin &
Milkowski 2020 "Unification by Fiat", Cogn Sci, 10.1111/cogs.12867);
(c) ecological-enactive critics say the generative model smuggles
representation back in (Bruineberg, Kiverstein & Rietveld 2018,
10.1007/s11229-016-1239-1); (d) the model's structure must be supplied
exogenously (Buckley et al. 2017, 10.1016/j.jmp.2017.09.004).

### 2.9 Other emission-not-selection frameworks

- Selectionism: Skinner's operants are EMITTED, not elicited, and shaped by
  consequences. Dennett's point: selection by consequences is the only known
  process producing apparent design without a designer. Skinner 1981, Science,
  10.1126/science.7244649; Dennett 1975, 10.1111/j.1468-5914.1975.tb00350.x.
- Output-first behavior: Drosophila spontaneous turning has nonlinear
  non-Poisson temporal structure generated endogenously. Maye et al. 2007,
  10.1371/journal.pone.0000443; Brembs 2011, 10.1098/rspb.2010.2325.
- Selection-for-action: Allport recasts attention as a CONSTRAINT imposed by
  the need to keep effectors coherent -- selection is a property of the motor
  system, not a stage. (Chapter in Heuer & Sanders eds., Perspectives on
  Perception and Action, Erlbaum 1987; NO USABLE DOI -- the Crossref-indexed
  Routledge chapter DOI 10.4324/978131562799-25 does not resolve.)
- The optimal-control rival: Todorov & Jordan 2002, 10.1038/nn963.

### Part 2 verdict

GENUINELY DISSOLVE THE CHOOSER: CPGs and motor primitives (decomposition is
literal circuitry; descending "selection" is demonstrably a scalar on ongoing
dynamics); behavioral dynamics and HKB (a bifurcation is a choice-shaped event
with a fully specified non-intelligent cause); subsumption (at run time);
selectionism (the paradigm case by Dennett's own criterion).
RELOCATE IT: ideomotor/TEC (into "intentional weighting"/task set); PCT (to
top-level reference signals, which arrive from nowhere); active inference (into
precision-weighting and the origin of priors -- the most sophisticated
relocation, since it looks like a derivation but the free parameters carry the
choice); enactivism (into normativity and viability, motivated but not
mechanized); affordance competition (an honest hybrid -- the competition is
distributed into the circuits that specify the movement, but the biasing
signal remains a black box).
THE DIAGNOSTIC: by Dennett's test relocation is not automatically failure -- it
fails only if the relocated agent is never itself decomposed. So rank
frameworks by how many levels the buck is passed before hitting dumb
machinery. Signature: every framework that genuinely dissolves the chooser
makes action CONTINUOUS AND ALWAYS ONGOING, with a parameter varying on that
ongoing process, rather than discrete and episodic. Discreteness is where
homunculi hide -- the moment a theory posits a bounded event called "a
decision", it has created a slot only an agent can fill.

===========================================================================

## PART 3: WHY ACT AT ALL?

### 3.1 The case that doing nothing is often optimal

SIT-AND-WAIT FORAGING. Huey & Pianka established the dichotomy across desert
lizard faunas on three continents: widely foraging species eat sedentary or
clumped prey, sit-and-wait species eat active prey, and a sit-and-wait snake
eats predominantly widely foraging lizards. Huey & Pianka 1981, Ecology,
10.2307/1936998. Scharf et al. found the active predator's advantage
disappears as prey movement becomes directional (10.1086/506921).
TWO SERIOUS LIMITS: (a) Perry expanded the lizard database and found NO
BIMODAL DISTRIBUTION -- foraging behavior is a continuum strongly predicted by
phylogeny, and apparent bimodality was a sampling artifact (Perry 1999, Am Nat,
10.1086/303145). (b) Direct energetics CONTRADICT "ambush is cheap therefore
wins": Nagy, Huey & Bennett measured Kalahari lacertids with doubly labeled
water -- the widely forager was abroad only 2.75 h/d vs 10.25 h/d for the
sit-and-wait species, yet had HIGHER field metabolic rate (800 vs 544 J/d),
higher intake (1165 vs 739) and nearly double the production (365 vs 195).
Doing more cost more and returned more. 1984, Ecology, 10.2307/1941421.

HYPOMETABOLIC PHYSIOLOGY. Across 214 species, torpor metabolic rate falls to
~35% of BMR in daily heterotherms but only ~6% in hibernators, with mean
torpor bouts >25-fold longer; two genuinely distinct strategies. Ruf & Geiser
2015, Biol Rev, 10.1111/brv.12137; Geiser 2004,
10.1146/annurev.physiol.66.032102.115105. Ambush pythons downregulate gut and
metabolism between meals then upregulate massively on feeding -- an explicitly
economic argument for why regulation exists (Secor & Diamond 1998, Nature,
10.1038/27131). Three-toed sloths have the lowest field metabolic rate of any
mammal (162 kJ/day/kg^0.734) via heterothermy and reduced movement -- but
Pauli et al. frame this frugality as a CONSTRAINT explaining why arboreal
folivores never radiated, not as a winning strategy (2016, Am Nat,
10.1086/687032).

REST AS THE MAJORITY STATE. Herbers showed with a Markov model that a
non-optimizing "thermostat" rule (forage when hungry, stop when satiated)
predicts, for many combinations of activity level and resource spectrum, that
time NOT foraging exceeds time foraging -- laziness falls out of satisficing
with no optimality argument. 1981, Oecologia, 10.1007/BF00349198. Caveats:
captive records overstate rest (wild sloths sleep 9-10 h/day, Voirin et al.
2014, 10.5665/sleep.3584), and sleep is a risky state actively traded against
predation (Lima et al. 2005, 10.1016/j.anbehav.2005.01.008).

CONSTRAINED TOTAL ENERGY EXPENDITURE. Pontzer et al. measured TEE by doubly
labeled water against accelerometry in 332 adults across five populations: TEE
rose with activity at low levels but PLATEAUED at high levels, contradicting
the additive model (2016, Curr Biol, 10.1016/j.cub.2015.12.046). Careau et al.
(n=1754) quantified compensation at ~28%, meaning ~72% of extra activity
calories still appear in daily expenditure (2021, 10.1016/j.cub.2021.08.016).
Pontzer's 2026 synthesis: human aerobic exercise yields ~30% of the additive
expectation, animal experiments ~100% compensation
(10.1016/j.cub.2026.01.025). So the marginal energy argument against acting is
weaker than assumed -- but activity is not free, it is PAID FOR by
downregulating something else, and we do not know which processes are cut
(Halsey 2021, 10.1086/716467).

BRAIN ENERGETICS. Grey-matter signaling budget: action potentials 47%,
postsynaptic glutamate 34%, resting potentials 13%, glutamate recycling 3%
(Attwell & Laughlin 2001, JCBFM, 10.1097/00004647-200110000-00001). Just under
half of total brain energy is non-signalling housekeeping (Engl & Attwell 2015,
10.1113/jphysiol.2014.282517). Ongoing intrinsic activity dominates and
task-evoked activity "adds surprisingly little" (Raichle & Mintun 2006,
10.1146/annurev.neuro.29.051605.112819; Raichle 2006,
10.1126/science.1134405).
READ CAREFULLY THIS CUTS BOTH WAYS: marginal cost of one more decision is
small against a large fixed baseline, but energy use scales steeply with spike
rate (one extra AP/neuron/s costs 145 mL O2/100 g/h), which is why sparse
codes with <=15% active are favored. Computation is cheap at the margin and
expensive in aggregate.

### 3.2 Forces that require action with no current error

REGULATION LAGS. Sterling: error-correction by feedback is inherently
inefficient; efficient regulation anticipates need and prepares before the
error arises (2012, Physiol Behav, 10.1016/j.physbeh.2011.06.004). Moore-Ede
gives the control-theoretic version: predictive circadian responses exist
because effector mechanisms involve delays of SEVERAL HOURS, so they must be
triggered in advance -- and he documents the cost, that predictions
conflicting with reality can compromise reactive homeostasis enough to risk
survival (1986, Am J Physiol, 10.1152/ajpregu.1986.250.5.R737). Empirically:
blocking the cephalic-phase insulin response produces poor glucose control and
smaller meals; ghrelin rises BEFORE expected meal times (Power & Schulkin
2008, Appetite, 10.1016/j.appet.2007.10.006; Schulkin & Sterling 2019,
10.1016/j.tins.2019.07.010).
Sterling & Eyer's original 1988 allostasis chapter has NO verifiable Crossref
DOI -- cite Sterling 2012 instead.

OPPORTUNITY COST OF TIME. Niv et al.: the agent chooses which action AND with
what latency; the long-run average reward rate enters as the opportunity cost
of time, so the RICHNESS OF THE ENVIRONMENT -- not internal error -- sets
optimal vigor (2007, Psychopharmacology, 10.1007/s00213-006-0502-4). Charnov's
MVT generalized (1976, 10.1016/0040-5809(76)90040-X).

NONSTATIONARITY REQUIRES SAMPLING. Whittle: when arms change state whether or
not you pull them ("restless"), Gittins-index optimality breaks down -- a
policy that never samples cannot track a changing world (1988, J Appl Probab,
10.2307/3214163). Humans estimate volatility near-optimally and raise learning
rates when volatility is high (Behrens et al. 2007, 10.1038/nn1954). Value of
information: Dall et al. 2005, 10.1016/j.tree.2005.01.010; Stephens 1989,
10.1086/284969. Cleanest behavioral evidence is contrafreeloading: animals work
for food when identical free food is available, explained by information
primacy -- sampling a currently suboptimal source keeps the estimate current
because it may unpredictably become best (Inglis et al. 1997, Anim Behav,
10.1006/anbe.1996.0320).

LEARNING REQUIRES ACTING. Held & Hein yoked dark-reared kittens so a
self-locomoting kitten and a passively carried one received matched visual
input; only the ACTIVE kitten developed normal visually guided behavior (1963,
J Comp Physiol Psychol, 10.1037/h0040546). Von Holst & Mittelstaedt supply the
principle: distinguishing self-produced from external stimulation requires
efference copy, which requires acting (1950, Naturwissenschaften,
10.1007/BF00622503). Myoclonic twitches during sleep drive sensory feedback
that appears to self-organize sensorimotor maps (Blumberg et al. 2013,
10.1016/j.cub.2013.04.075).
CRITIQUE: Walk et al., reviewed in Bermejo et al. 2020, reinterpreted Held &
Hein as an ATTENTION effect -- passive kittens allowed to watch engaging
stimuli with free head movement DID learn depth discrimination, so the
necessary ingredient may be engagement rather than locomotion
(10.3389/fpsyg.2020.00844).

INACTIVITY IS ITSELF DAMAGING. 14 ISS crew on 4-6 month missions: hip aBMD
lost at 1.4-1.5%/month, trabecular hip vBMD at 2.2-2.7%/month (Lang et al.
2004, J Bone Miner Res, 10.1359/JBMR.040307). Prolonged bed rest decreases
skeletal muscle and whole-body protein synthesis (Ferrando et al. 1996,
10.1152/ajpendo.1996.270.4.E627). Booth, Roberts & Laye argue physical
inactivity is a primary cause across 35 chronic conditions (2012, Compr
Physiol, 10.1002/cphy.c110025); Hamilton et al. argue sedentary physiology is
mechanistically distinct from merely not exercising (2007, Diabetes,
10.2337/db07-0882).
CRITIQUE: human evidence is largely observational with reverse-causation risk;
bed rest and microgravity remove MECHANICAL LOAD specifically, which is not
the same as an agent choosing not to act.

FITNESS IS RELATIVE. Red Queen: species must keep evolving merely to maintain
fitness, which on average stays constant, with biotic conflict as the primary
driver (Brockhurst et al. 2014, Proc R Soc B, 10.1098/rspb.2014.1382). The
behavioral corollary: an animal whose internal variables are perfectly
regulated still loses territory, mates and rank if conspecifics are acting.
CRITIQUE: an evolutionary-timescale argument applied to within-lifetime
idleness by analogy; relative fitness does not exclude equilibria
(producer-scrounger, ESS mixtures) in which resting is a best response.

THERMODYNAMICS. Schrodinger framed organisms as maintaining low internal
entropy by exporting entropy, requiring continual work (What is Life?,
Cambridge UP 1944, no DOI). England gives a modern statistical-mechanical
bound linking persistence and self-replication to dissipation (2013, J Chem
Phys, 10.1063/1.4818538). Dark-room objection and answer: Friston, Thornton &
Clark 2012, 10.3389/fpsyg.2012.00130.
CRITIQUE: many read the dark-room answer as question-begging since the
explanatory work moves into the priors; and the thermodynamic argument
licenses METABOLISM, not behavior -- a hibernating bear dissipates fine.

SPONTANEOUS ACTIVITY AS DEFAULT. Tethered Drosophila in featureless conditions
produce flight turns with Levy-flight-like fractal temporal structure rather
than Gaussian noise, generated endogenously (Maye et al. 2007,
10.1371/journal.pone.0000443). Brembs argues this variability is adaptive
twice: unpredictability against predators, and exploration a deterministic
automaton would never perform (2011, 10.1098/rspb.2010.2325).
CRITIQUE: Levy-like statistics have many possible generators; the adaptive
story is inference rather than demonstration.

### Part 3 verdict

INACTIVITY WINS when four conditions hold together: the environment is
stationary enough that the agent's model does not decay; the background reward
rate is low so the opportunity cost of waiting is small (Charnov and Niv both
explicitly endorse long latencies in poor habitats); resources or prey come to
the agent, especially with directional movement (Scharf); and energy supply is
the binding constraint over a prolonged predictable shortfall (torpor,
aestivation, folivory). Under those conditions doing nothing is the optimum,
and Herbers showed you do not even need an optimality argument -- a satisficing
thermostat rule produces majority-inactivity by itself.

WHAT FORCES ACTION with no current homeostatic error is, notably, ALMOST NEVER
ENERGY. The energetic case for idleness is the WEAKEST of the classic
arguments once Pontzer and Raichle are taken seriously. The forces that
actually compel action are informational and structural:
(1) DEAD TIME -- effectors with latencies of minutes to hours must be
    triggered before the error exists (Moore-Ede, Sterling, cephalic-phase);
(2) INFORMATION DECAY -- in a restless world the model degrades whether or not
    you act, and the only way to repurchase accuracy is to sample (Whittle,
    Behrens, contrafreeloading);
(3) THE PRICE OF TIME -- opportunity cost is set by the environment's average
    reward rate, an external quantity no internal error signal reports (Niv,
    Charnov);
(4) SELF-MODEL CONSTRUCTION -- forward models and sensorimotor maps cannot be
    built without self-generated movement (Held & Hein, von Holst, Blumberg);
(5) USE-DEPENDENT MAINTENANCE -- capacity decays without load (Lang, Ferrando,
    Booth);
(6) RELATIVE FITNESS -- the standard is what competitors are doing
    (Brockhurst).
The synthesis these support is neither "act only on error" nor "always act",
but a CHEAP ENDOGENOUS BASELINE: low-amplitude self-generated activity
(twitches, spontaneous turns, patrol, periodic sampling of known-suboptimal
options) that keeps models and tissues current at low marginal cost,
escalating to expensive action only when predicted error or opportunity rate
justifies it. Maye/Brembs is the empirical existence proof that biology
implements exactly this.

===========================================================================

## PART 4: NEAR-TERM VALUE -- FORMS, PREDICTION, TYPES, ACTION VALUE

### 4.1 Forms of the value function

V, Q, ADVANTAGE. V(s) is expected return from a state under a policy; Q(s,a)
is return from taking a first; the advantage A(s,a) = Q(s,a) - V(s) strips out
everything the actions share. That subtraction is what makes advantage the
NEAR-TERM quantity: the common future cancels and what remains is the local
consequence of this choice. Baird introduced advantage updating because in
fine-grained time the Q-values of different actions converge toward each other
-- the choice-relevant difference shrinks with the time step while the shared
bulk does not, so signal is swamped by approximation error; advantage updating
stores V and a rescaled A separately. Baird 1994, ICNN'94,
10.1109/ICNN.1994.374604; Doya 2000, Neural Comput, 10.1162/089976600300015961.
Dueling networks make the split architectural (Wang et al. 2016, ICML,
arXiv:1511.06581 -- NO Crossref DOI, conference paper).
CRITIQUE: advantage is only well-defined relative to a policy, and the V/A
decomposition is unidentifiable without a constraint (max or mean of A = 0).

AVERAGE-REWARD (DIFFERENTIAL) VALUE -- the formal home of "near-term value".
In the undiscounted continuing setting there is NO HORIZON; one learns a gain
rho (long-run reward rate) and a differential value measuring how much better
or worse a state is than the steady-state average. Schwartz 1993 R-learning,
10.1016/B978-1-55860-307-3.50045-9; Mahadevan 1996, Mach Learn,
10.1007/BF00114727 (foundations plus an empirical critique of R-learning's
sensitivity to exploration and initialization). Naik et al. argue discounted
RL "is fundamentally incompatible with function approximation for control in
continuing tasks" (arXiv:1910.02140, NeurIPS workshop -- NO Crossref DOI).
Differential value is inherently local and reference-relative: it says "this is
better than my current baseline", not "this is worth 47 utils forever".

SUCCESSOR REPRESENTATION. Factors value into a cached predictive occupancy
matrix M times a separately learned reward vector: V = M R. Dayan 1993, Neural
Comput, 10.1162/neco.1993.5.4.613. Successor features generalize to feature
space (Barreto et al. 2017, NIPS, arXiv:1606.05312 -- NO Crossref DOI). Humans
show the signature: fast adaptation to REWARD revaluation, slow to TRANSITION
revaluation (Momennejad et al. 2017, Nat Hum Behav, 10.1038/s41562-017-0180-8);
hippocampal place fields behave like SR basis functions (Stachenfeld, Botvinick
& Gershman 2017, Nat Neurosci, 10.1038/nn.4650).
CRITIQUE: the SR is NOT horizon-free -- gamma is baked into M at learning
time, so changing the horizon requires relearning M. It buys
reward-flexibility, not horizon-flexibility.

MYOPIC VALUE AND THE NEAR/FAR KNOB. A one-step evaluator fails on any task
with delayed payoff or an absorbing trap; the remedy is n-step returns and
eligibility traces, where lambda interpolates between one-step TD and Monte
Carlo. Sutton 1988, Mach Learn, 10.1007/BF00115009; Singh & Sutton 1996,
10.1007/BF00114726. Lambda and gamma are independent dials: gamma sets what
the target MEANS, lambda sets how far credit propagates per update.

HOMEOSTATIC VALUE. Reward as DRIVE REDUCTION -- the shrinking distance between
an internal state and a setpoint -- makes value automatically state-dependent
and self-limiting (Keramati & Gutkin 2014, eLife, 10.7554/eLife.04811).
Value-as-distance-to-goal generalizes it (Juechems & Summerfield 2019,
10.1016/j.tics.2019.07.012). This gives near-term value with no horizon
parameter: the quantity is a GRADIENT ON AN INTERNAL STATE, not a discounted
sum.

### 4.2 How value is predicted

TD learning: predict, observe, correct by reward prediction error. Midbrain
dopamine behaves like that error term -- shifting from reward to earliest
predictor, dipping on omission (Schultz, Dayan & Montague 1997,
10.1126/science.275.5306.1593). Model-free caching and model-based computation
coexist and are arbitrated, plausibly by relative uncertainty (Daw, Niv &
Dayan 2005, 10.1038/nn1560); Pavlovian prediction is itself partly
model-based (Dayan & Berridge 2014, 10.3758/s13415-014-0277-8). Value can be
COMPUTED AT RETRIEVAL by replay: hippocampal replay is well predicted by
prioritizing experiences whose recomputation most improves the policy, a
gain x need product where "need" is literally the successor representation
(Mattar & Daw 2018, Nat Neurosci, 10.1038/s41593-018-0232-z). Learning rates
adapt to volatility (Behrens et al. 2007, 10.1038/nn1954).
WHERE: subjective value localizes to vmPFC/medial OFC and ventral striatum
(Bartra, McGuire & Kable 2013, NeuroImage, 10.1016/j.neuroimage.2013.02.063);
goal values track OFC, prediction errors track striatum (Hare et al. 2008,
10.1523/JNEUROSCI.1309-08.2008).
CRITIQUE: OFC-as-value-map is challenged -- OFC may represent the TASK STATE
SPACE including unobservable states (Schoenbaum et al. 2009, 10.1038/nrn2753;
Wilson, Takahashi, Schoenbaum & Niv 2014, 10.1016/j.neuron.2013.11.005).

### 4.3 Types of value

ECONOMIC TAXONOMY. OFC neurons encode OFFER VALUE (value of a specific good on
offer), CHOSEN VALUE, and taste/chosen juice -- but NOT action -- supporting
goods-based rather than action-based valuation. Padoa-Schioppa & Assad 2006,
Nature, 10.1038/nature04676; Padoa-Schioppa 2011, Annu Rev Neurosci,
10.1146/annurev-neuro-061010-113648; Padoa-Schioppa & Conen 2017,
10.1016/j.neuron.2017.09.031. Process taxonomy (representation, valuation,
action selection, outcome evaluation, learning) plus Pavlovian/habitual/
goal-directed systems: Rangel, Camerer & Montague 2008, 10.1038/nrn2357.

LIKING / WANTING / LEARNING. Hedonic impact ("liking"), incentive salience
("wanting", dopamine-dependent), and predictive learning dissociate; dopamine
manipulations move wanting without liking. Berridge & Robinson 1998, Brain Res
Rev, 10.1016/S0165-0173(98)00019-8; Berridge, Robinson & Aldridge 2009,
10.1016/j.coph.2008.12.014. Sharpest evidence that "value" is not one quantity.

PAVLOVIAN VS INSTRUMENTAL; GENERAL VS SPECIFIC PIT. A Pavlovian cue can
invigorate instrumental responding non-specifically (general PIT) or
selectively for the response sharing its outcome (specific PIT); anatomically
dissociable, nucleus accumbens core vs shell. Corbit & Balleine 2011, J
Neurosci, 10.1523/JNEUROSCI.2711-11.2011.

DECISION VS EXPERIENCED VS REMEMBERED VALUE. Kahneman, Wakker & Sarin
formalize decision utility (what choice reveals) against experienced utility
(moment-by-moment hedonics) and remembered utility, and show they
systematically diverge. 1997, QJE, 10.1162/003355397555235.

DISCOUNTED SUBJECTIVE VALUE, SEPARABLE MECHANISMS. Delay-discounted subjective
value tracks vmPFC/ventral striatum/posterior cingulate (Kable & Glimcher
2007, Nat Neurosci, 10.1038/nn2007). Prevost et al. found delay and effort
discount BEHAVIORALLY in strikingly similar fashion, fit by a single economic
model, yet "the human brain uses distinct valuation subsystems for different
types of costs" (2010, J Neurosci, 10.1523/JNEUROSCI.2752-10.2010). Similar
functional form does not imply shared mechanism.

VALUE IS RELATIVE, NOT ABSOLUTE. LIP value coding is divisively normalized by
the values of the other available options (Louie, Grattan & Glimcher 2011,
10.1523/JNEUROSCI.1237-11.2011); OFC value neurons adapt gain to the current
RANGE of offered values (Padoa-Schioppa 2009, 10.1523/JNEUROSCI.3751-09.2009);
review Rangel & Clithero 2012, 10.1016/j.conb.2012.07.011.
CONSEQUENCE: a cached ABSOLUTE value is not what the brain appears to store;
range adaptation also predicts choice inconsistencies across contexts.

### 4.4 How an agent knows the value of a specific action

ALGORITHMIC OPTIONS. Q-learning learns action values directly and reads out
argmax (Watkins & Dayan 1992, Mach Learn, 10.1007/BF00992698). Actor-critic
learns a policy and a state-value critic, so action values are NEVER
explicitly represented -- the critic's TD error simply reinforces the actor
(Barto, Sutton & Anderson 1983, IEEE Trans SMC, 10.1109/TSMC.1983.6313077);
policy gradient does the same with an unbiased gradient estimator (Williams
1992, 10.1007/BF00992696). fMRI favors an actor-critic-like division: ventral
striatum shows prediction errors in both Pavlovian and instrumental tasks
(critic), dorsal striatum only when action was required (actor). O'Doherty et
al. 2004, Science, 10.1126/science.1094285.

DIRECT NEURAL EVIDENCE. "More than one-third of striatal projection neurons
was selective to the values of one of the two actions", with fewer tuned to
relative value or choice (Samejima, Ueda, Doya & Kimura 2005, Science,
10.1126/science.1115270). Extended by Ito & Doya 2009,
10.1523/JNEUROSCI.6157-08.2009; Roesch et al. 2009,
10.1523/JNEUROSCI.2572-09.2009.

THE MAJOR CRITIQUE. Elber-Dorozko & Loewenstein argue these findings rest on
confounds: "even weak temporal correlations in the neuronal data may result in
an erroneous identification of action-value representations", and standard
dissociation analyses cannot separate action value from other decision
variables; applying a confound-free test to previously identified action-value
neurons they "fail to detect action-value representations" (2018, eLife,
10.7554/eLife.34248). Mechanism of the artifact: both action value and slow
neural drift are strongly autocorrelated over trials, so spurious regression
fit is expected.
REPLY. Shin et al. applied permutation and surrogate-data tests to striatum,
frontal cortex and hippocampus and concluded action-value signals "cannot be
entirely accounted for by concurrent serial correlations", while conceding the
signals are intermixed with other decision variables and broadly distributed
rather than striatum-specific (2021, eLife, 10.7554/eLife.53045).
NET: the existence of action-value signal survives; its localization and
purity do not.

ALTERNATIVES TO CACHING ACTION VALUE.
(i) GOAL-DIRECTED: store the action-outcome contingency plus the outcome's
    CURRENT incentive value and compute action value on demand -- which is why
    outcome devaluation immediately changes behavior with no new
    action-outcome experience (Balleine & Dickinson 1998, Neuropharmacology,
    10.1016/S0028-3908(98)00033-1).
(ii) AFFORDANCE-BASED: candidate actions are specified in parallel in
    sensorimotor cortex and biased by value, so "action value" is a BIAS
    SIGNAL on an already-specified motor plan rather than a stored scalar
    (Cisek 2007, 10.1098/rstb.2007.2054; Cisek & Kalaska 2010,
    10.1146/annurev.neuro.051508.135409).
(iii) FORWARD-MODEL EVALUATION: use efference copy to predict the action's
    sensory consequences and evaluate the PREDICTED STATE with V, storing no
    action value at all (Wolpert, Ghahramani & Jordan 1995, Science,
    10.1126/science.7569931; Pezzulo et al. 2014, TiCS,
    10.1016/j.tics.2014.06.011).

### 4.5 Comparison of value-function options

```
OPTION                  HORIZON              MUST STORE              MUST LEARN            MAIN FAILURE MODE
---------------------------------------------------------------------------------------------------------------------
V(s) + model            gamma-set            |S| values + model      V, transition model   needs a model to act;
                                                                                           model error compounds
Q(s,a)                  gamma-set            |S|x|A| values          Q directly            |A|-fold storage; no
                                                                                           generalization across
                                                                                           actions; max-bias
Advantage A(s,a)        near-term by         V plus A (A pinned      V and A jointly       unidentifiable without the
  = Q - V               construction         by max/mean=0)                                normalization constraint;
                        (shared future                                                     still policy-relative
                        cancels)
Average-reward /        NONE (undiscounted   scalar gain rho +       rho and the           rho estimate is fragile;
 differential value     continuing)          differential values     differential value    sensitive to exploration
                                                                                           and init (Mahadevan 1996)
Successor rep. /        gamma baked into M   occupancy matrix M      M (slow) and R        horizon frozen in M;
 successor features     at learn time        (or SF psi) + reward w  (fast)                transition revaluation is
                                                                                           slow (Momennejad 2017)
One-step / myopic       exactly 1 step       immediate reward model  r(s,a) only           blind to delayed payoff and
                                                                                           to absorbing traps
n-step / TD(lambda)     tunable by lambda    values + eligibility    values; lambda is a   variance grows with n;
                        and gamma            traces                  hyperparameter        lambda must be tuned
Homeostatic /           implicit, set by     internal state +        the drive function    requires a well-specified
 drive reduction        drive dynamics       setpoints               and dynamics          setpoint; ill-posed for
                                                                                           non-physiological goals
Actor-critic policy     gamma-set (critic)   policy params + V       policy and V          no action values available
                                                                                           for introspection or
                                                                                           re-planning; on-policy
Forward-model rollout   depth of rollout     forward model + V       model and V           compute cost at decision
 (efference copy)       (explicitly chosen)                                                time; model error compounds
                                                                                           with depth
```
