# Mechanisms of non-valence-driven action -- full research notes

Date: 2026-08-30. Question: the .tex Action section has two triggers (valence-driven
problem solving; habit replay). Humans and animals perform most activity with no
current valence problem (games, socializing, work, chores, hobbies, exercise). What
bottom-up, mechanistic accounts exist? Five parallel literature sweeps, one per
mechanism family. Each family below is the (lightly cleaned) report of one sweep.
A condensed summary is in the chat transcript of the same date.

Verification caveats flagged by the sweeps: Williams & Williams 1969 (negative
automaintenance) and Dayan, Niv, Seymour & Daw 2006 ("The misbehavior of value")
were cited from memory, not retrieved; the 2021 Behaviour stereotypy review
(doi:10.1163/1568539X-bja10084) authorship was not confirmed.

---------------------------------------------------------------------------

## FAMILY 1: REWARD LEARNING, DOPAMINE, HABIT, EFFORT

### 1.1 Incentive salience: cues acquire motivational pull independent of liking

- Mechanism. Mesolimbic dopamine (VTA/SNc -> nucleus accumbens, ventral pallidum)
  does not carry pleasure or the learned association; it transforms a learned
  Pavlovian cue representation into a "motivational magnet" that is approached
  and worked for. Zhang et al. 2009: V_sal = f(kappa, V_hat), V_hat the cached
  TD value, kappa a gain set by current physiological/neural state (hunger,
  sodium appetite, drug state, sensitization). Multiplicative form scales pull;
  additive form (V_hat + log kappa) can reverse valence. kappa can be high for
  reasons unrelated to any deficit, so an organism can "want" what it does not
  need and does not expect to like. Wanting is phasic and cue-bound: spikes at
  cue onset, decays when the cue leaves, so behavior is driven by the stimulus
  stream rather than an internal deficit clock.
- Evidence. Dopamine depletion abolishes pursuit but leaves orofacial "liking"
  intact; hyperdopaminergic mice show elevated wanting not liking (Pecina et
  al. 2003). Sodium-appetite reversal: rats instantly approach a cue previously
  paired with disgusting salt, before ever tasting salt as pleasant; ventral
  pallidal neurons recode the cue on first re-encounter with no relearning
  (Robinson & Berridge 2013). Accumbens amphetamine amplifies cue-triggered
  wanting without changing liking.
- Refs. Berridge & Robinson 1998, Brain Res Rev 28:309-369,
  doi:10.1016/S0165-0173(98)00019-8. Zhang, Berridge, Tindell, Smith & Aldridge
  2009, PLoS Comput Biol 5:e1000437. Robinson & Berridge 2013, Curr Biol
  23:282-289, doi:10.1016/j.cub.2013.01.016.
- Limits. kappa is descriptive, not derived; Nissen et al. 2021 (CABN,
  doi:10.3758/s13415-021-00953-2) argue a multi-attribute model is more
  parsimonious. "Liking" is measured by orofacial reflexes.

### 1.2 Sign-tracking and Pavlovian approach: the cue becomes the goal

- Mechanism. In autoshaping, some individuals (sign-trackers) approach and
  manipulate the lever-CS rather than the food cup. Sign-trackers show a phasic
  accumbens-core dopamine signal that transfers from US to CS; goal-trackers
  learn the association without the transfer. Dopamine is a
  motivation-attribution signal, not a universal teaching signal. Action
  directed at a stimulus that yields nothing.
- Evidence. Flagel et al. 2011, Nature 469:53-57, doi:10.1038/nature09588
  (flupenthixol in NAc core blocks sign- but not goal-tracking). Negative
  automaintenance (Williams & Williams 1969, JEAB 12:511-520): pigeons keep
  pecking a key even when pecking cancels food. Breland & Breland 1961, "The
  misbehavior of organisms", Am Psychol 16:681-684: raccoons rub coins, pigs
  root tokens.
- Framing. Dayan, Niv, Seymour & Daw 2006, Neural Networks 19:1153-1160:
  Pavlovian responses as a hard-wired controller competing with instrumental
  control.

### 1.3 Pavlovian-instrumental transfer: cues energize unrelated work

- Mechanism. A Pavlovian CS presented during instrumental responding raises
  response rate even in extinction and for a sated outcome. General PIT
  (nonspecific arousal; NAc core, CeA, dopamine-dependent) energizes any
  action; specific PIT (NAc shell, BLA) biases toward the action sharing the
  CS's outcome. Canonical mechanism by which ambient cues (an office, a
  notification) produce vigorous work with no need state.
- Ref. Cartoni, Balleine & Baldassarre 2016, Neurosci Biobehav Rev 71:829-848,
  doi:10.1016/j.neubiorev.2016.09.020.
- Limit. General PIT is modest and procedure-sensitive; human effect sizes vary.

### 1.4 Conditioned reinforcement and TD value propagation

- Mechanism. Phasic dopamine encodes delta = r + gamma*V(s') - V(s). Prediction
  error backs up along chains, so a distant predictor of reward elicits the
  burst itself, and a stimulus that elicits a burst reinforces new actions.
  Value propagates backward: paycheck -> commute -> alarm clock. Nothing in the
  update requires a current deficit; cached V(s) persists and drives approach.
- Evidence. Schultz, Dayan & Montague 1997, Science 275:1593-1599. Conditioned
  reinforcement: animals acquire a new response for a CS alone; NAc amphetamine
  potentiates it; BLA -> NAc core carries the association (Everitt & Robbins
  2005, Nat Neurosci 8:1481-1489, doi:10.1038/nn1579).
- Token reinforcement. Tokens become generalized conditioned reinforcers via
  exchange contingencies, bridge long delays, and sustain extended chains with
  no primary reward. Hackenberg 2009, "Token reinforcement: a review and
  analysis", JEAB 91:257-286. Tokens are reliably weaker than primary
  reinforcers; effects depend on production/exchange/consumption schedules.
- Critique. Pure TD/RPE cannot produce the instant revaluation in 1.1 without
  relearning (Berridge 2007, Psychopharmacology 191:391-431).

### 1.5 Tonic dopamine, vigor, and the opportunity cost of time

- Mechanism. Niv, Daw, Joel & Dayan model free-operant behavior as an
  average-reward semi-MDP choosing action and latency. Benefit of speed is
  avoiding the opportunity cost of time = long-run average reward rate rho;
  optimal latency scales with 1/sqrt(rho). The richer the environment, the more
  vigorously you act on everything. Tonic dopamine proposed to report rho.
  General activity level is a property of environmental reward rate, not a
  specific need.
- Evidence. Niv et al. 2007, Psychopharmacology 191:507-520. Beierholm et al.
  2013, Neuropsychopharmacology 38:1495-1503 (L-DOPA strengthens coupling of
  reward rate and response speed). Hamid et al. 2016, Nat Neurosci 19:117-126
  (NAc dopamine covaries with reward rate and vigor; ramps). Salamone & Correa
  2024, Annu Rev Psychol (NAc DA depletion shifts to low-effort options
  without abolishing preference).
- Critique. Guitart-Masip et al. 2016, J Neurosci: dopamine affects vigor
  independently of measured opportunity cost.

### 1.6 Effort: costly, but also acquiring value

- Opportunity-cost model of effort (Kurzban, Duckworth, Kable & Myers 2013, BBS
  36:661-679). Effort phenomenology is the felt output of a cost/benefit
  computation: executive machinery serves few tasks at once, so occupation
  carries an opportunity cost; the aversive signal is the readout that an
  alternative is becoming more valuable. Dynamic version: Agrawal, Mattar,
  Cohen & Daw 2022, Psychol Rev 129:564-585 -- fatigue and boredom are
  opportunity-cost trackers; boredom is a signal to do something else.
  Allocation: Shenhav, Botvinick & Cohen 2013, Neuron 79:217-240 (expected
  value of control in dACC).
- Learned industriousness (Eisenberger 1992, Psychol Rev 99:248-267). The
  sensation of high effort is a stimulus; if reliably paired with
  reinforcement, secondary reward value conditions to it, lowering its
  aversiveness and generalizing across tasks. Rats reinforced for high-force
  pressing persist longer on unrelated tasks; children rewarded for demanding
  tasks exert more effort broadly. A bottom-up route from "work is a cost" to
  "work is pursued".
- Effort paradox (Inzlicht, Shenhav & Olivola 2018, TiCS 22:337-349).
  Catalogues routes by which effort adds value: effort justification (IKEA
  effect; striatal responses amplified after effortful performance),
  state-dependent contrast (shown in rats, pigeons, starlings, locusts),
  learned industriousness, martyrdom effect, flow. Standard models still treat
  effort as purely costly and need revision.
- Contrafreeloading. Animals work for food identical to freely available food.
  Jensen 1963: nearly all of 200 rats resumed bar-pressing with free pellets
  present. Replicated in gerbils, birds, fish, monkeys, chimpanzees; not in
  domestic dogs (Rothkoff et al. 2024, Sci Rep 14, doi:10.1038/s41598-024-
  51663-x) or cats. Mechanism: Inglis, Forkman & Lazarus 1997, Anim Behav
  53:1171-1191, information-primacy model -- sampling has information value in
  a nonstationary world. Fragile across species and rearing history.

### 1.7 Habits: action with no current need or value lookup

- Mechanism. Goal-directed (model-based) controller uses action-outcome model
  and current outcome value; habitual (model-free) controller caches S-R
  strength from past prediction errors and does not consult current value, so
  habits execute when the outcome is worthless or the need absent. Arbitration
  by relative uncertainty (Daw, Niv & Dayan 2005, Nat Neurosci 8:1704-1711).
  Anatomy: posterior dorsolateral striatum for habits, prelimbic/dorsomedial
  for goal-directed (Balleine & Dickinson 1998, Neuropharmacology 37:407-419;
  Tricomi, Balleine & O'Doherty 2009, Eur J Neurosci 29:2225-2232).
- Chunking. Graybiel's striatal task-bracketing: as a routine automatizes,
  sensorimotor striatal ensembles compress the sequence into a unit marked by
  onset/offset bursts with quiescence between; the interior is not open to
  evaluation. Graybiel 2008, Annu Rev Neurosci 31:359-387; Smith & Graybiel
  2013, Neuron 79:361-374 (striatal bracketing forms early, devaluation-
  insensitive; infralimbic bracketing forms late and gates expression).
  Dezfouli & Balleine 2012, Eur J Neurosci 35:1036-1051: habits are
  macro-actions; a goal-directed controller selects a chunk that then runs
  open-loop. Good primitive for chores: a chunk is invoked by context and
  completes without per-step need checks.
- Value-free habits. Miller, Shenhav & Ludvig 2019, "Habits without values",
  Psychol Rev 126:292-311: habit strength is direct repetition-based
  strengthening of recently taken actions with no outcome value encoded;
  reproduces devaluation and contingency-degradation insensitivity and
  interval-vs-ratio effects better than model-free RL.
- Limits. Human habit induction is unreliable: de Wit et al. 2018, JEP:Gen
  147:1043-1065, five failures. Solid in rodents, contested in humans.

### 1.8 Hedonic hotspots: liking alone does not select actions

- Mechanism. "Liking" is generated by small opioid/endocannabinoid/orexin
  hotspots (~1 mm^3) in NAc medial shell, posterior ventral pallidum,
  parabrachial nucleus (Castro & Berridge 2014, J Neurosci 34:4239-4250).
  Hotspot stimulation enhances liking over a small region; wanting is
  enhanced across the whole shell.
- Key constraint. Dopamine-deficient (TH-knockout) mice retain sucrose
  preference, learn reward locations and CPP, yet are aphagic and hypoactive
  and die without L-DOPA: they like, learn, and still do not act (Cannon &
  Palmiter 2003, J Neurosci 23:10827-10831; Palmiter 2008, Ann NY Acad Sci
  1129:35-46). Dopamine can produce pursuit without liking. A valence-only
  channel cannot produce action; a separate motivational-gain channel over
  cues is required. Review: Berridge & Kringelbach 2015, Neuron 86:646-664.

### 1.9 Other in this family

- Novelty/shaping bonuses. Kakade & Dayan 2002, Neural Networks 15:549-559:
  dopamine responses to novel non-predictive stimuli as exploration bonus
  (optimistic initialization) plus shaping bonus, inside the same RPE
  machinery.
- Information as primary reward. Bromberg-Martin & Hikosaka 2009, Neuron
  63:119-126: the same dopamine neurons code water value and the value of
  advance information; monkeys pay for information they cannot act on.
- Sensory reinforcement. Kish 1966 (in Honig, Operant Behavior):
  response-contingent moderate stimulus change (light onset) is a primary
  reinforcer "not related to some organic need"; rats lever-press for it.
  Habituates (McSweeney & Murphy 2013, Front Integr Neurosci 7:107).
- Action discovery. Redgrave & Gurney 2006, Nat Rev Neurosci 7:967-975: the
  short-latency dopamine burst is too fast to be a value signal; it reinforces
  whatever the agent just did before an unexpected salient event -- acquiring
  an agency repertoire with no reward, producing repetitive play-like
  self-generated action.
- Drive reinterpreted. Berridge 2004, Physiol Behav 81:179-209: dismantles
  hydraulic drive-reduction; Bindra/Toates incentive motivation -- state
  modulates the incentive value of cues rather than pushing from inside.
  Deficits gate, cues drive.
- Intrinsic-motivation taxonomy. Baldassarre 2019, arXiv:1912.13263; Oudeyer,
  Gottlieb & Lopes 2016, Prog Brain Res 229:257-284.

### Family 1 synthesis

Four architecturally distinct routes to action without a current need:
(1) value backup (TD) onto remote predictors; (2) motivational gain over cues
(incentive salience), phasic and cue-bound, settable for reasons unrelated to
need; (3) policy caching (habit/chunking), possibly literally value-free;
(4) vigor/opportunity cost, a global rate signal plus its inverse, boredom.
Plus two "cost becomes reward" effects (learned industriousness,
contrafreeloading) and one architectural constraint: hedonics alone cannot
select actions.

---------------------------------------------------------------------------

## FAMILY 2: CURIOSITY, INTRINSIC MOTIVATION, INFORMATION, AROUSAL, BOREDOM

### 2.1 Learning-progress (prediction-improvement) reward

- Mechanism. The agent runs a forward model; intrinsic reward is not prediction
  error but its first derivative -- the decrease in error (or gain in
  compression) over recent experience in a region of state/skill space. An RL
  learner selects activities with highest recent progress. Progress is zero on
  both fully learned and unlearnable (noisy) domains, so this yields
  self-organized curricula and explains quitting once plateaued. Explains
  hobbies, games, puzzles, skill practice.
- Evidence. IAC "Playground" robot experiments produce developmental stages.
  Ten, Kaushik, Oudeyer & Gottlieb 2021, Nat Commun 12:5972: humans freely
  allocating time preferred high-learning-progress activities; LP beat
  competence and novelty models. Poli, Serino, Mars & Hunnius 2020, Sci Adv
  6:eabb5053: infants keep looking while ideal-learner information gain is
  high. LP is immune to the "noisy TV" trap.
- Refs. Oudeyer & Kaplan 2007, Front Neurorobot 1:6. Schmidhuber 2010, IEEE
  TAMD 2(3):230-247. Gottlieb & Oudeyer 2018, Nat Rev Neurosci 19:758-770.
- Limits. Needs region partitioning and memory of past errors; neural
  correlate not established.

### 2.2 Novelty and information as dopamine-coded reward

- Mechanism. (i) Novelty bonus: TD reward augmented by a term high on first
  exposure, decaying with familiarity; dopamine phasic responses to novel
  neutral stimuli read as this bonus, which propagates so that actions
  reaching novel states become valuable. (ii) Information value: dopamine
  neurons respond to cues predicting advance information even when it cannot
  change reward. (iii) Circuit: hippocampus detects mismatch; novelty signal
  subiculum -> NAc -> ventral pallidum -> VTA disinhibits dopamine cells,
  which project back to CA1 to gate LTP (Lisman & Grace 2005). Explains
  sightseeing, news-checking, trivia, gossip.
- Evidence. Bromberg-Martin & Hikosaka 2009. Gruber, Gelman & Ranganath 2014,
  Neuron 84:486-496 (midbrain/NAc activity during curiosity predicts memory).
  Kobayashi & Hsu 2019, PNAS 116:13061 (value of information shares neural
  code with reward). Lau et al. 2020, Nat Hum Behav 4:531-543 (people accept
  shock gambles for trivia; ventral striatum common to curiosity and hunger).
  Ogasawara et al. 2022, Nat Neurosci 25:50-60 (novelty seeking in monkeys
  depends on temporal cortex -> zona incerta, separable from reward seeking).
  Bromberg-Martin & Monosov 2024, Nat Rev Neurosci 25:195-208.
- Refs. Kakade & Dayan 2002. Lisman & Grace 2005, Neuron 46:703-713. Kidd &
  Hayden 2015, Neuron 88:449-460.
- Limits. Kidd & Hayden: intrinsic vs extrinsic cannot be told apart by an
  observer; curiosity may not be unitary across species.

### 2.3 Empowerment and epistemic value (active inference)

- Empowerment: channel capacity between the agent's n-step action sequence and
  its subsequent sensor state. Maximizing it moves the agent to states with
  the most controllable future options, without reward. Produces "stay
  mobile, keep tools handy" behaviors; explains tidying, acquiring resources,
  central positions in games. Klyubin, Polani & Nehaniv 2005, IEEE CEC
  128-135; Salge, Glackin & Polani 2014, arXiv:1310.1863.
- Active inference: policies scored by expected free energy = extrinsic value
  (log prior preference) + epistemic value (expected information gain).
  Epistemic value dominates until uncertainty is exhausted. Friston et al.
  2015, Cogn Neurosci 6:187-214; Schwartenbeck et al. 2013, Front Psychol
  4:710.
- Limits. Empowerment intractable in large spaces, little neural evidence.
  Active inference's dark-room answer depends on stipulated priors (critics
  call it circular). Neither predicts which hobbies are chosen.

### 2.4 Optimal arousal and LC-NE explore/exploit switching

- Mechanism. Hebb 1955: reticular arousal sets a level; performance is an
  inverted U, so organisms raise arousal when under-stimulated and lower it
  when over-stimulated. Berlyne 1960: collative properties (novelty,
  complexity, uncertainty) set arousal potential; intermediate is rewarding.
  Modern grounding: locus coeruleus phasic mode (task-locked bursts,
  exploitation) vs tonic mode (elevated baseline, distractibility,
  switching). OFC/ACC compute task utility and drive LC to tonic mode when
  utility declines, releasing exploration (Aston-Jones & Cohen 2005, Annu Rev
  Neurosci 28:403-450). Bouret & Sara: phasic LC as "network reset".
- Evidence. Jepma & Nieuwenhuis 2011, J Cogn Neurosci 23:1587-1596 (pupil
  rises before exploratory choices). Directed vs random exploration
  dissociable; right frontopolar TMS abolishes only directed exploration
  (Wilson et al. 2014, JEP:Gen 143:2074; Zajkowski, Kossut & Wilson 2017,
  eLife 6:e27430).
- Limits. Arousal is a single scalar; boredom relates to both hypo- and
  hyper-arousal (2025 meta-analysis, Commun Psychol s44271-025-00358-8).

### 2.5 Boredom and cognitive fatigue as opportunity-cost signals

- Mechanism (Agrawal, Mattar, Cohen & Daw 2022). Control is an intertemporal
  allocation among (1) the current task, (2) offline computation (replay,
  valued by gain x need discounted by replay time), (3) exploration of
  alternatives (value of information). Fatigue = estimated value of offline
  computation; boredom = estimated value of exploring alternatives. Both are
  highest when the current task yields little learning or reward -- too easy
  or too hard -- computed from reward rate and recent learning, not resource
  depletion. Danckert's group: boredom as error signal from a set point of
  optimal engagement (Trudel et al. 2025, Commun Psychol). Explains chores
  done to escape boredom, hobby switching, leaving flat jobs, rest breaks.
- Evidence. Rest breaks restore vigilance; Blain et al. 2016 (hard n-back
  raises impulsivity); Geana et al. 2016 (people switch to a less-rewarding,
  more informative task); Danckert & Merrifield 2018, Exp Brain Res 236:2507.
- Refs. Agrawal et al. 2022, Psychol Rev 129:564-585. Kurzban et al. 2013.
  Bench & Lench 2013, Behav Sci 3:459-472. Wolff & Martarelli 2020, Perspect
  Psychol Sci 15:1272. Trudel et al. 2025, doi:10.1038/s44271-025-00209-6.
- Limits. Exact EVB/VOI computationally infeasible as process model; no
  direct causal test that fatigue tracks replay value.

### 2.6 Just-right difficulty (85% rule, Goldilocks)

- Mechanism. For a gradient-descent-like learner on a binary task, learning
  rate as a function of training error peaks at ~15.87% error (85% accuracy).
  If engagement is tied to learning rate (2.1), the organism seeks tasks near
  this difficulty. Kidd et al.'s infants show U-shaped look-away probability
  vs ideal-observer surprisal; Dubey & Griffiths show whether curiosity
  peaks at high vs intermediate uncertainty depends on environment causal
  structure. Explains difficulty curves in games, handicaps in sport.
- Refs. Wilson, Shenhav, Straccia & Cohen 2019, Nat Commun 10:4646. Kidd,
  Piantadosi & Aslin 2012, PLoS ONE 7:e36399. Dubey & Griffiths 2020, Psychol
  Rev 127:455-476.
- Limits. Assumes binary classification and Gaussian noise; describes where
  learning is fastest, not a motivational signal per se.

### 2.7 Other

- Exploration bonuses in RL: count-based (Bellemare et al. 2016,
  arXiv:1606.01868), prediction-error curiosity (Pathak et al. 2017, ICML),
  random network distillation (Burda et al. 2019, arXiv:1810.12894), VIME
  (Houthooft et al. 2016, arXiv:1605.09674); Singh, Barto & Chentanez 2004.
  Prediction-error bonuses fixate on noise (noisy TV); LP and info-gain
  variants fix this.
- Information foraging: Pirolli & Card 1999, Psychol Rev 106:643-675 --
  marginal value theorem applied to information patches; same math as
  boredom-as-opportunity-cost.
- Information-gap curiosity: Loewenstein 1994, Psychol Bull 116:75-98; Litman
  2005 maps interest vs deprivation curiosity onto liking vs wanting; Marvin
  & Shohamy 2016, JEP:Gen 145:266 (information prediction error predicts
  memory).
- Cross-cutting critique: no single signal covers all data; no demonstrated
  neural computation of learning progress; cannot explain individual
  differences in activity choice.

---------------------------------------------------------------------------

## FAMILY 3: PLAY, ETHOLOGY, SPONTANEOUS ACTIVITY, MOTOR/MAINTENANCE DRIVES

### 3.1 Animal play as low-cost exploration under surplus resources

- Mechanism. Burghardt's surplus resource theory: play is emitted when energy,
  time, and safety are in surplus and the animal is in a relaxed field. Under
  those conditions existing motor programs (chase, pounce, wrestle) are
  released in modified, exaggerated, reordered, repeated form. Five criteria:
  incompletely functional in context; spontaneous/voluntary/pleasurable;
  structurally modified; repeated but not stereotyped; occurs only when fed,
  healthy, unstressed. Play is a default-state output: when homeostatic drives
  are quiet, motor programs run in "sandbox" mode. Spinka/Newberry/Bekoff add
  the payoff: play induces loss of control (self-handicapping, falling, being
  pinned) to train recovery from the unexpected.
- Evidence. Cross-taxon surveys (mammals, birds, reptiles, fish, octopus);
  play tracks parental care, energy surplus, low predation stress; play-
  deprived juveniles show later deficits.
- Refs. Burghardt 2005, The Genesis of Animal Play, MIT Press (open access at
  direct.mit.edu). Spinka, Newberry & Bekoff 2001, Q Rev Biol 76:141-168.
  Pellis & Pellis 2007, Curr Dir Psychol Sci 16:95-98.
- Limits. Surplus resource theory is a permissive condition, not a generator.

### 3.2 Neurochemistry and circuitry of the PLAY system

- Mechanism. Panksepp's PLAY system is subcortical, somatosensory-driven.
  Neonatal decortication leaves play motivation essentially intact; lesions of
  parafascicular/intralaminar thalamus abolish play without harming foraging
  -- the generator is thalamic-striatal, cortex modulates. Play is rewarding
  via mu-opioids in NAc (liking), NAc dopamine D1/D2 (incentive/effort), and
  endocannabinoids in BLA/NAc. Play emits 50 kHz USVs; tickling drives trunk
  somatosensory cortex neurons whose microstimulation evokes play-jumps and
  whose firing is suppressed by anxiety -- a circuit gate for Burghardt's
  criterion 5.
- Evidence. Rats lever-press and run mazes for play access; social-play CPP;
  P21-42 play deprivation yields adult mPFC abnormalities and reduced
  flexibility; play upregulates BDNF and IGF-1.
- Refs. Vanderschuren, Achterberg & Trezza 2016, Neurosci Biobehav Rev
  70:86-105. Panksepp, Normansell, Cox & Siviy 1994, Physiol Behav 56:429-443.
  Siviy & Panksepp 2011, Neurosci Biobehav Rev 35:1821-1830. Ishiyama & Brecht
  2016, Science 354:757-760. Achterberg et al. 2016, Neuropsychopharmacology
  41:2113. Bijlsma et al. 2022, J Neurosci 42:8716.
- Limits. Nearly all data are juvenile rat.

### 3.3 Spontaneous activity: nervous systems as output-first generators

- Mechanism. Brembs: brains are not input-output devices; they generate action
  variability endogenously, then learn from consequences (operant "output
  first"). Near-critical circuits amplify small fluctuations into macroscopic
  action choices; variability is an evolved trait. Action initiation is the
  default state; drives bias, they do not create, output.
- Evidence. Tethered Drosophila in featureless environments produce turning
  with Levy-like temporal structure not modelable as noise; silencing specific
  ellipsoid-body neurons destroys the power-law structure; isolated leech
  ganglia "choose" swim vs crawl to identical stimulation; Berman/Bialek/
  Shaevitz: fly behavior hierarchically organized over long timescales.
- Refs. Maye, Hsieh, Sugihara & Brembs 2007, PLoS ONE 2:e443. Brembs 2011,
  Proc R Soc B 278:930-939. Berman, Bialek & Shaevitz 2016, PNAS 113:11943.
- Limits. Shows variability is structured and endogenous, not which behaviors
  are selected; invertebrate data.

### 3.4 Locomotion as intrinsically rewarding (wheel running)

- Mechanism. Running is self-reinforcing via endocannabinoid and opioid
  release and mesolimbic plasticity. Fuss et al.: running raises anandamide;
  running-induced anxiolysis and analgesia blocked by CB1 antagonism, not
  naloxone. Long-term running raises VTA TH mRNA, NAc deltaFosB; produces CPP
  after 6 weeks. Rats lever-press for wheel access when non-deprived (Iversen
  1993; Belke 1997).
- Evidence. Meijer & Robbers placed wheels in the wild: free-living mice (and
  rats, shrews, frogs) ran bouts comparable to lab mice; running increased
  when food bait was removed.
- Refs. Meijer & Robbers 2014, Proc R Soc B 281:20140210. Fuss et al. 2015,
  PNAS 112:13105. Greenwood et al. 2011, Behav Brain Res 217:354.
- Limits. Mason & Wurbel 2016, Proc R Soc B 283:20150738: wild running does not
  prove lab running is normal; may become perseveration. Exercise reward may
  be partly relief (anxiolysis).

### 3.5 Classical ethology: action-specific energy, vacuum/displacement
activities, behavioral needs

- Mechanism. Lorenz's psychohydraulic model: each fixed action pattern has a
  reservoir filling with time since last performance; sign stimuli open the
  valve; without a stimulus the threshold falls until the pattern discharges
  in vacuo or spills into an unrelated pattern (displacement). Welfare science
  operationalizes "behavioural needs": causation mainly internal; tendency
  accumulates during non-performance; performance itself reinforcing.
  Reinterpretation: time-dependent rise in excitability of a pattern generator
  plus performance-contingent reset -- a homeostat for motor output, not for a
  body variable.
- Evidence. Dustbathing in hens: deprivation produces rebound; sham dustbathing
  on wire; Vestergaard et al. 1999: dustbathing rises with time since last
  bout even in featherless chicks (cleaning function absent), implying a
  timer, not peripheral need. Hens repeat nest-building though the nest is
  intact (Hughes & Duncan). Sows nest-build even given a ready nest; Topilko
  et al. 2022 localize onset to progesterone-sensitive Edinger-Westphal
  peptidergic neurons. Dawkins' consumer-demand method: inelastic demand marks
  a need.
- Refs. Hughes & Duncan 1988, Anim Behav 36:1696-1707. Jensen & Toates 1993,
  Appl Anim Behav Sci 37:161-181. Vestergaard, Damm, Abbott & Bildsoe 1999,
  Anim Behav 58:1017-1025. Dawkins 1990, BBS 13:1-61. Topilko et al. 2022,
  Neuron 110:1385.
- Limits. Jensen & Toates reject the internal/external dichotomy; most "needs"
  are cued by substrate and modulated by learning; Lorenz's model has no
  learning term. Stereotypies correlate with perseveration but no basal-
  ganglia hypothesis is fully supported (Behaviour 2021,
  doi:10.1163/1568539X-bja10084).

### 3.6 Maintenance behaviors as striatal motor programs; disgust as cleaning
motive

- Mechanism. Rodent grooming is a hard-wired syntactic chain (four phases, ~25
  movements). Serial order is implemented by anterior dorsolateral striatum:
  1 mm lesions break syntax while leaving movements intact; neocortex or
  cerebellum removal does not; 41% of DL striatal neurons code sequence
  position, 14% kinematics. Grooming is emitted as post-stress "dearousal"
  (ACTH/CRF-inducible) and as displacement. Cortico-striatal gain controls
  dosage: SAPAP3 knockout causes compulsive grooming, rescued by striatal
  re-expression or lateral-OFC-to-striatum optogenetic stimulation. Disgust
  supplies the valence side of cleaning: an insula/basal-ganglia/vlPFC system
  that triggers hygiene from internal state and history, not only present
  contaminants (Curtis).
- Evidence. Cromwell & Berridge 1996; Aldridge & Berridge 1998; Welch et al.
  2007; Burguiere et al. 2013.
- Refs. Kalueff et al. 2016, Nat Rev Neurosci 17:45-59. Aldridge & Berridge
  1998, J Neurosci 18:2777. Welch et al. 2007, Nature 448:894. Spruijt, van
  Hooff & Gispen 1992, Physiol Rev 72:825. Curtis, de Barra & Aunger 2011,
  Phil Trans R Soc B 366:389.
- Reduction of chores (inference, no primary paper). Laundry/yardwork =
  disgust-gated cleaning drives (contamination cues) + Lorenzian buildup of
  maintenance programs (nest/territory upkeep) + task-completion reward from
  striatal chunk termination.

### 3.7 Clocks and tonic dopamine: activity independent of need

- Mechanism. SCN drives a daily locomotor rhythm via DMH-orexin-locus coeruleus
  relay; independently a dopaminergic ultradian oscillator (~4 h) persists
  after SCN ablation; striatal dopamine fluctuates in phase with activity
  bouts and DA tone sets the period. Niv et al. formalize tonic DA as the
  opportunity cost of time, setting vigor.
- Refs. Blum et al. 2014, eLife 3:e05105. Niv, Daw, Joel & Dayan 2007.

### 3.8 Other

- Sensorimotor babbling. Blumberg: sleep-related myoclonic twitches are
  subcortically self-generated, occur under atonia so reafference is clean,
  drive spindle bursts in S1/M1, hippocampus, cerebellum -- self-generated
  activity builds body maps before any goal exists (Blumberg et al. 2015, Curr
  Sleep Med Rep). Motor babbling learns forward/inverse models.
- Affordance competition. Cisek 2007, Phil Trans R Soc B 362:1585: fronto-
  parietal cortex continuously specifies candidate actions from the visible
  scene; basal ganglia/PFC bias the competition. A visible ball or wheel is
  already a partially specified action; low bias suffices to release it.

---------------------------------------------------------------------------

## FAMILY 4: SOCIAL MOTIVATION AND SOCIALLY TRANSMITTED ACTION

Three mechanism types recur: (i) social stimuli wired into the same reward-
prediction machinery as food; (ii) a homeostat treating social contact as a
regulated variable; (iii) associative/perceptual couplings (imitation,
contagion, facilitation) producing action with no valuation step.

### 4.1 Social contact as a primary reinforcer

- Mechanism. Social interaction drives phasic dopamine in VTA -> NAc, gated by
  oxytocin. Gunaydin et al.: VTA->NAc dopamine terminal activity rises at
  social (not object) interaction and predicts duration; optogenetic drive
  increases social behavior via NAc D1. Hung et al.: PVN oxytocin neurons fire
  during contact, their VTA terminals increase drive onto reward-coding DA
  neurons; silencing abolishes social CPP, leaving cocaine CPP intact. Dolen
  et al.: oxytocin in NAc acts with dorsal-raphe 5-HT input to produce
  5-HT1B-dependent presynaptic LTD on MSNs; deleting OT receptors on the raphe
  input abolishes social CPP. A neuromodulator-gated synaptic rule that stamps
  in whatever action preceded social contact.
- Refs. Dolen, Darvishzadeh, Huang, Malenka 2013, Nature 501:179-184. Hung et
  al. 2017, Science 357:1406-1411. Gunaydin et al. 2014, Cell 157:1535-1551.
- Limits. Mostly male mice, short timescales; human intranasal oxytocin
  literature is contested (Leng & Ludwig 2016, Biol Psychiatry 79:243-250).

### 4.2 Social homeostasis: isolation as a manufactured need state

- Mechanism. Matthews & Tye: a detector sensing quantity/quality of contact, a
  control center comparing to a set point, effector systems (hypervigilance,
  social motivation, passive coping). Candidate negative-drive effector: DRN
  dopamine neurons show isolation-induced synaptic strengthening, activate at
  contact after isolation, their stimulation produces social approach plus
  real-time place avoidance (an aversive drive), inhibition abolishes
  isolation-induced rebound. Same architecture as AgRP hunger neurons: an
  aversive internal signal whose reduction is the reinforcer. Manufactures a
  "need" for something with no metabolic currency; set point is plastic.
- Evidence. Matthews et al. 2016 (rodent, rank-dependent). Tomova et al. 2020:
  10 h isolation vs 10 h fasting produced selective SN/VTA responses to social
  vs food cues, correlated with craving. Lee et al. 2025: DRN-DAT projections
  dissociate -- ->CeA social approach, ->BNST vigilance, ->pBLA avoidance.
- Refs. Matthews et al. 2016, Cell 164:617-631. Tomova et al. 2020, Nat
  Neurosci 23:1597-1605. Matthews & Tye 2019, Ann NY Acad Sci 1457:5-25. Lee
  et al. 2025, eLife 14:RP105955.
- Limits. Detector and control-center identities are conjecture; set-point
  plasticity proposed, not measured.

### 4.3 Brain opioid theory of social attachment

- Mechanism. Mu-opioid signaling supplies the hedonic tag on affiliative
  contact and relief from separation distress. Loseth, Ellingsen & Leknes's
  state-dependent model: in distress, MOR activation relieves and reduces
  comfort-seeking; in appetitive state, MOR activation increases approach and
  play. Dunbar: rhythmic exertion (grooming, laughter, singing, dance,
  synchrony) raises endorphin tone, giving a low-cost trigger for collective
  activities.
- Evidence. Low-dose morphine suppresses isolation distress calls in puppies;
  naltrexone blocks socially mediated reduction (Panksepp et al. 1978). Pain-
  threshold studies of laughter, dance, singing. Loseth, Trostheim & Leknes
  2024 meta-analysis: naltrexone reduces felt connectedness, g = -0.20.
- Refs. Panksepp et al. 1978, Biol Psychiatry 13:607-618. Machin & Dunbar 2011,
  Behaviour 148:985-1025. Loseth, Ellingsen, Leknes 2014, Front Behav Neurosci
  8:430. Loseth, Trostheim, Leknes 2024, Transl Psychiatry.
- Limits. Human effect small; pain threshold is an indirect proxy.

### 4.4 Approval and conformity as RL signals

- Mechanism. Klucharev et al.: conflict with group opinion produced rostral
  cingulate + ventral striatum signal with RPE signature; amplitude predicted
  later rating shift. Izuma et al.: good reputation activated caudate/NAc like
  monetary reward. Behrens et al.: social information tracked by prediction
  errors in dmPFC/STS-TPJ and integrated with reward value. Striatal RPE
  machinery driven by other people's reactions.
- Refs. Klucharev et al. 2009, Neuron 61:140-151. Izuma, Saito, Sadato 2008,
  Neuron 58:284-294. Behrens, Hunt, Woolrich, Rushworth 2008, Nature
  456:245-249. Campbell-Meiklejohn et al. 2010, Curr Biol 20:1165-1170.
  Reviews: Olsson, Knapska, Lindstrom 2020, Nat Rev Neurosci 21:197-212;
  Lockwood & Klein-Flugge 2021, SCAN 16:761-771.
- Limits. Levorsen et al. 2021, Hum Brain Mapp: univariate overlap replicates
  but MVPA patterns are distinct.

### 4.5 Imitation, contagion, facilitation: action without valuation

- Mechanism (ASL). Heyes's associative sequence learning: matching sensorimotor
  associations are built by correlated experience of seeing and doing (mirrors,
  being imitated, synchronous group action). Observing an action then partially
  activates its motor code; imitation is a learned associative reflex with no
  reward evaluation. Incompatible sensorimotor training abolishes or reverses
  automatic imitation; modeled by Rescorla-Wagner.
- Related. Chameleon effect (Chartrand & Bargh 1999, JPSP 76:893-910);
  contagious yawning as motor resonance (Brown et al. 2017, Curr Biol
  27:2713-2717); social facilitation (Zajonc 1965, Science 149:269-274:
  conspecific presence raises arousal, amplifying dominant responses);
  socially transmitted food preference in rats via carbon disulfide + food
  odor detected by GC-D olfactory neurons (Galef & Wigmore 1983, Anim Behav
  31:748-758; Munger et al. 2010, Curr Biol 20:1438-1444).
- Refs. Heyes 2010, Neurosci Biobehav Rev 34:575-583; Catmur, Walsh, Heyes
  2005, Curr Biol 15:1857-1862; Cook, Bird, Catmur, Press, Heyes 2014, BBS
  37:177-192; Heyes 2018, Cognitive Gadgets, Harvard UP.
- Limits. Bond & Titus 1983, Psych Bull 94:265-292: social facilitation
  explains ~0.3-3% of variance. Automatic-mimicry effects have replication
  problems; ASL sensorimotor-training evidence is sturdier.

### 4.6 Dominance and status as reward

- Mechanism. Rank is a valued commodity computed by mPFC synaptic strength.
  Wang et al.: dorsal mPFC layer-V synaptic efficacy scales with rank;
  manipulating it moves rank. Zhou et al.: winning remodels MD-thalamus -> mPFC
  ("winner effect"). Padilla-Coreano et al.: mPFC ensembles -> lateral
  hypothalamus control competitive effort. Deaner, Khera & Platt: macaques pay
  juice to view high-status faces. Zink et al.: viewing a superior engages
  ventral striatum. Morgan et al.: becoming dominant raises D2 availability and
  makes cocaine non-reinforcing.
- Refs. Wang et al. 2011, Science 334:693-697. Zhou et al. 2017, Science
  357:162-168. Padilla-Coreano et al. 2022, Nature 603:667-671. Deaner, Khera,
  Platt 2005, Curr Biol 15:543-548. Zink et al. 2008, Neuron 58:273-283. Morgan
  et al. 2002, Nat Neurosci 5:169-174.

### 4.7 Socially learned routines and over-imitation

- Mechanism. Horner & Whiten: when a demonstrated sequence is causally opaque,
  children copy the whole sequence including irrelevant steps; chimpanzees
  emulate when the box is transparent. Lyons, Young & Keil: watching an
  intentional agent manipulate a novel object causes automatic causal encoding
  of every observed action as necessary. Unnecessary steps are executed
  because believed causally required. Cleanest mechanism for how arbitrary
  routines get installed and run with no need signal: causal-model corruption
  plus ordinary instrumental execution, maintained by approval RPEs (4.4) and
  conditioned reinforcement (1.4).
- Refs. Horner & Whiten 2005, Anim Cogn 8:164-181. Lyons, Young, Keil 2007,
  PNAS 104:19751-19756. Whiten et al. 2016, Adv Study Behav.
- Limits. Competes with affiliative/normative accounts (children over-imitate
  more when watched).

### 4.8 Social buffering; parental care

- Social buffering. Hegoburu et al. 2024, Nat Commun: PVN oxytocin -> central
  amygdala inhibits CeL-On fear neurons and excites CeL-Off buffer neurons,
  which acquire a sustained CS response encoding safety; fear stays reduced
  24 h later. Proximity to a conspecific becomes a negative reinforcer.
  Kiyokawa & Hennessy 2018, Neurosci Biobehav Rev 86:131-141.
- Parental care. Kohl et al. 2018, Nature 556:326-331: MPOA galanin neurons
  are a projection-defined effector bank; MPOA-Gal->PAG controls parenting
  motor output, MPOA-Gal->VTA controls motivation to interact with pups. A
  hard-wired drive circuit generating sustained costly effort with no deficit
  in the actor.

### Family 4 cross-cutting caveats

The three mechanism types are complementary: a weekly game night plausibly
recruits primary social reward, drive reduction after isolation, endorphin
release from synchrony, approval RPEs, and imitation-installed routine
structure. Rodent circuit work is causal but narrow; human work correlational.
Negative results worth citing: Levorsen et al. 2021; Bond & Titus 1983.

---------------------------------------------------------------------------

## FAMILY 5: PREDICTIVE REGULATION, ACTION AS DEFAULT, PREDICTION-BASED PLEASURE

### 5.1 Allostasis: regulation is feed-forward, so action precedes the need

- Mechanism. Sterling: regulation is predictive, not error-correcting. The
  brain uses prior experience plus context to forecast which resources will be
  demanded and pre-emptively resets setpoints and initiates behavior before
  any deviation exists. Trigger is a learned regularity ("Monday morning",
  "cupboard getting empty"), not an interoceptive error. A well-run allostatic
  system rarely lets a need signal appear, so most behavior in a healthy
  organism is by construction not need-driven. Motivation via "stick"
  (anticipatory anxiety) and "carrot" attached to predicted states.
- Evidence. Pre-prandial insulin, pre-exercise cardiovascular ramping,
  conditioned thermoregulatory and tolerance responses.
- Ref. Sterling 2012, Physiol Behav 106:5-15, doi:10.1016/j.physbeh.2011.06.004.
- Limits. Conceptual; no learning rule or explicit generative model.

### 5.2 Interoceptive predictive coding / body budgeting

- Mechanism. EPIC model: agranular visceromotor cortices (ACC, anterior insula,
  vmPFC) issue interoceptive predictions down to effectors; ascending afferents
  serve as prediction error. Budgeting for a predicted expenditure is the act
  of initiating the behavior. Affect ("body budget") is the currency and can be
  non-zero with no current homeostatic error.
- Ref. Barrett & Simmons 2015, Nat Rev Neurosci 16:419-429.
- Limits. Anatomical-gradient inference is indirect; "body budget" has no
  update rule.

### 5.3 Active inference: homeostatic priors as drives; habits as self-fulfilling
priors

- Mechanism. Pezzulo, Rigoli & Friston cast setpoints as prior expectations in
  a generative model. Since action makes predictions true, a prior "I expect to
  be warm/fed/at work" is a drive. Priors can be counterfactual and temporally
  deep, so an allostatic prior over a future state generates action now with
  zero present error. In Friston et al. 2016 habits emerge autodidactically:
  Dirichlet concentration parameters over policies accumulate counts of what
  the agent has done, so a frequently executed policy dominates. A literal
  mechanism for "I am the kind of agent who goes to work". Expected free
  energy = pragmatic + epistemic value.
- Refs. Pezzulo, Rigoli & Friston 2015, Prog Neurobiol 134:17-35. Friston et
  al. 2016, Neurosci Biobehav Rev 68:862-879. Friston et al. 2017, Neural
  Comput 29:1-49.
- Critique -- dark room. Friston, Thornton & Clark 2012, Front Psychol 3:130
  answer that surprise is model-relative; critics reply the priors are
  stipulated to whatever behavior requires, so the framework describes rather
  than predicts.

### 5.4 Homeostatic reinforcement learning: reward is drive reduction

- Mechanism. Keramati & Gutkin: N-dimensional homeostatic space with setpoint
  H*, drive D(H_t) = (sum_i |h*_i - h_i,t|^n)^(1/m), n > m > 1, reward
  r = D(H_t) - D(H_t + K_t). Under discounting, maximizing cumulative reward is
  equivalent to minimizing accumulated deviation. Because RL is predictive,
  the agent learns to act before deviations occur (anticipatory/tolerance
  responses) and can be reinforced by cues that estimate post-ingestive
  effects. With a drive-independent palatability term, over-consumption.
- Evidence. Reproduces conditioned anti-hypothermic responding, drug self-
  administration dose sensitivity, inverted-U utility, instrumental
  anticipatory behavior.
- Refs. Keramati & Gutkin 2014, eLife 3:e04811. Juechems & Summerfield 2019,
  TiCS 23:836-850 (value = reduction of distance to a desired internal state
  across multiple dimensions, covering social/cognitive/economic goods). Hulme,
  Morville & Gutkin 2019, Phys Life Rev 31:214-232.
- Limits (authors' own). "Our framework only applies to rewards that have a
  corresponding regulatory system... social rewards, novelty-induced reward,
  etc. remains a key challenge." Explains anticipatory work and chores, not
  play, unless additional regulated variables are posited.

### 5.5 Action as default: affordance competition

- Mechanism. Cisek: the dorsal visual stream continuously specifies, in
  parallel, the set of currently available actions as a desirability density
  over movement parameters in fronto-parietal cortex. Selection is biased
  competition within that representation, biased by PFC (rules, context) and
  basal ganglia (value). The system never idles: there is always a populated
  affordance landscape and some peak winning; "doing nothing" must itself
  win. Needs and goals only bias an ongoing competition. Pezzulo & Cisek:
  hierarchical affordance competition -- an action is selected also for the
  new affordances it makes available, which mechanically generates
  instrumental non-need-driven behavior (skills, tools, money, social ties).
- Evidence. PMd populations simultaneously encode potential reach targets;
  parietal multi-option tuning; reach trajectory curvature; mid-movement
  changes of mind.
- Refs. Cisek 2007, Phil Trans R Soc B 362:1585-1599. Cisek & Kalaska 2010,
  Annu Rev Neurosci 33:269-298. Pezzulo & Cisek 2016, TiCS 20:414-424. Cisek
  2019, Atten Percept Psychophys 81:2265-2287.
- Precursor. Ashby, Design for a Brain, 1952: ultrastable homeostat; activity
  is the default and undirected reorganization is the adaptation mechanism.
- Limits. Explains why some action is always occurring, not which activity is
  chosen absent value biases.

### 5.6 Prediction-based pleasure: music, art, humor, games

- Dopaminergic. Salimpoor et al. 2011: music releases striatal dopamine, with
  anticipation (caudate) and peak (NAc) anatomically separate -- the reward
  system is engaged by the temporal structure of expectation itself. Salimpoor
  et al. 2013: NAc-auditory-cortex connectivity predicts bids for unheard
  music; value computed by matching sound against stored predictive templates.
- Information-theoretic. Cheung et al. 2019: IDyOM per-chord entropy and
  surprisal; pleasure is a nonlinear interaction -- high when low-uncertainty
  expectations are violated and when high-uncertainty contexts resolve
  unsurprisingly. Gold et al. 2019 (J Neurosci): preference for intermediate
  predictive complexity, "a reward for learning". Gold et al. 2019 (PNAS):
  musical RPEs engage NAc and motivate learning.
- Generalized. Van de Cruys: valence is the first derivative of prediction
  error, not its level. Positive affect = positive rate of error reduction;
  second-order expectations mean a faster-than-expected drop is intensely
  pleasurable. Predicts art/music build-violate-resolve; humor as steep error
  build-up then sudden restructuring (Hurley, Dennett & Adams); games at
  medium complexity; dark room aversive because zero error-reduction rate
  violates the meta-prediction.
- Related. Processing fluency (Reber, Schwarz & Winkielman 2004). Schmidhuber
  compression progress.
- Refs. Salimpoor et al. 2011, Nat Neurosci 14:257-262. Salimpoor et al. 2013,
  Science 340:216-219. Cheung et al. 2019, Curr Biol 29:4084-4092. Gold et al.
  2019, J Neurosci 39:9397-9409. Gold et al. 2019, PNAS 116:3310-3315. Van de
  Cruys & Wagemans 2011, i-Perception 2:1035-1062. Van de Cruys 2017,
  "Affective value in the predictive mind", Philosophy and Predictive
  Processing, MIND Group. Reber, Schwarz & Winkielman 2004, PSPR 8:364-382.
  Schmidhuber 2010. Hurley, Dennett & Adams 2011, Inside Jokes, MIT Press.
- Critiques. de Fleurian et al. 2019, PNAS 116:20813-20814 (musical RPE
  confounded with acoustic features). Van de Cruys concedes neural evidence
  is preliminary and the account does not explain why homeostatic predictions
  are prioritized over other predictions. Fluency fails on avant-garde art.

### 5.7 Serotonin, patience, and sustaining long action chains

- Mechanism. Miyazaki et al.: optogenetic DRN serotonin stimulation timed to
  the waiting period prolongs waiting for delayed reward. Not itself
  reinforcing (Fonseca, Murakami & Mainen). OFC terminal stimulation
  reproduces the effect; mPFC only when timing uncertain; NAc nothing.
  Bayesian model: 5-HT raises subjective confidence the reward will arrive.
  A persistence gain orthogonal to value -- the missing piece for chains whose
  intermediate steps carry no valence.
- Refs. Miyazaki et al. 2014, Curr Biol 24:2033-2040. Fonseca, Murakami &
  Mainen 2015, Curr Biol 25:306-315. Miyazaki et al. 2020, Sci Adv 6:eabc7246.
  Miyazaki et al. 2018, Nat Commun 9:2048.
- Limits. Rodent, seconds-to-minutes; "sustains a career" is extrapolation.

### 5.8 Related

- Kiverstein, Miller & Rietveld 2019, "The feeling of grip", Synthese
  196:2847-2869: affect tracks the rate at which internal and external
  dynamics converge; a mechanistically stated version of flow. Miller,
  Kiverstein & Rietveld 2022, Emotion Review 14:15-30.

### Family 5 synthesis

(1) Temporal displacement (allostasis, interoceptive PC, HRL, active
inference): the behavior is need-driven but the need is predicted, so no error
is observable when acting. (2) Architectural default (affordance competition,
Ashby): no "off" state; the puzzle is why activity ever stops. (3) Instrumental
affordance expansion (Pezzulo & Cisek): actions valued for the affordances
they create. (4) Prediction dynamics as its own reward channel (Van de Cruys,
Schmidhuber, Cheung, Gold, Salimpoor): the only one that explains play as such
rather than disguised need satisfaction. Sharpest hole: Keramati & Gutkin say
HRL does not cover rewards without a regulatory system; Van de Cruys says his
framework cannot say why homeostatic predictions outrank others. Mirror-image
admissions marking the seam where the two halves fail to join.
