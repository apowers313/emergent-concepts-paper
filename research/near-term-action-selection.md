# Near-term motivation: what action do I take right now?

Date: 2026-08-30. Question: is motivation research aimed at the immediate next
action or at long-horizon goals, and if the former, what are the mechanisms?
Four verified-citation literature sweeps: (1) basal ganglia / affordance
competition / accumulators; (2) ethology and neuroethology of behavioral
sequencing; (3) foraging and opportunity cost (stay-or-switch); (4) a survey of
how the field itself divides by timescale. Every reference marked VERIFIED was
retrieved (Europe PMC, Crossref, PMC, publisher, arXiv) by the sweep. Companion
to non-valence-action-research.md and
valence-tagging-and-info-seeking-evidence.md.

Corrections the sweeps made to my prompts, worth carrying forward:
- Le Heron et al. 2020 (foraging/dopamine) is J Neurosci, not Nat Hum Behav.
- No "Guitart-Masip et al. 2016" vigor/opportunity-cost paper exists; the
  verifiable critique is Guitart-Masip et al. 2011, J Cogn Neurosci.
- Burnett et al. 2016 (hunger-driven motivational state competition) is Neuron,
  not Nature.
- Markowitz et al. 2018 title is "The Striatum Organizes 3D Behavior via
  Moment-to-Moment Action Selection".
- Baranes, Oudeyer & Gottlieb 2014 is Front Neurosci, not Vision Res.
- Could not verify: superior colliculus approach/avoid selection paper;
  Ludlow 1980 book chapter; Mesce/Esch leech review; "Lin et al." fly
  state-dependent action selection; any bibliometric count of experiment
  durations in motivation research.

===========================================================================

## PART A: THE SELECTION PROBLEM (basal ganglia, affordances, accumulators)

### A1. The selection problem framing

Mechanism. Redgrave, Prescott & Gurney define selection as arising "whenever
two or more competing systems seek simultaneous access to a restricted
resource" -- the body can do one thing with its effectors at a time.
Distributed mutual inhibition scales as N^2, so vertebrates evolved a
centralized switch. Each command system sends a common-currency salience /
urgency signal (from perceptual, motivational, contextual inputs) to its
striatal channel; BG output nuclei (GPi/SNr) hold all systems under tonic
inhibition and selectively REMOVE inhibition from the winner. Off-center /
on-surround: the most salient channel is disinhibited, competitors stay
clamped. No planner ranks options. Gurney et al. split BG anatomy into a
selection pathway (striatum D1 -> GPi/SNr) and a control pathway (striatum D2
-> GPe -> STN) regulating the diffuse excitatory STN surround, with dopamine
setting selection "ease".
- Redgrave, Prescott & Gurney 1999, Neuroscience 89:1009-1023. VERIFIED
  https://doi.org/10.1016/s0306-4522(98)00319-4 (PMID 10362291)
- Prescott, Redgrave & Gurney 1999, Adaptive Behavior 7:99-127. VERIFIED
  https://doi.org/10.1177/105971239900700105
- Gurney, Prescott & Redgrave 2001, Biol Cybern 84:401-410 (I) VERIFIED
  https://doi.org/10.1007/pl00007984 ; 84:411-423 (II) VERIFIED
  https://doi.org/10.1007/pl00007985
Limits. Salience is an unexplained INPUT -- the model selects but does not say
how urgency is computed. Concurrent compatible actions and hierarchy are
handled only by positing multiple loops.

### A2. Dynamic gating: how the winner is released

Mechanism. Chevalier & Deniau: SNr/GPi fire tonically, holding targets
(superior colliculus, motor thalamus) inhibited; a phasic striatal burst
pauses that firing, opening a gate -- selection by RELEASE, not drive. Mink
adds focused selection: direct-pathway disinhibition of the desired program
paired with STN-mediated broad inhibition of competitors. Hikosaka et al.
worked this out for saccades (caudate -> SNr -> superior colliculus, with
reward-modulated caudate activity biasing which saccade is released). Frank's
OpAL makes the gate learnable: D1 "Go" and D2 "NoGo" striatal populations
store separate positive and negative action values; dopamine shifts the
balance, controlling which action wins and how liberally actions are gated.
- Chevalier & Deniau 1990, Trends Neurosci 13:277-280. VERIFIED
  https://doi.org/10.1016/0166-2236(90)90109-n
- Mink 1996, Prog Neurobiol 50:381-425. VERIFIED
  https://doi.org/10.1016/s0301-0082(96)00042-1
- Hikosaka, Takikawa & Kawagoe 2000, Physiol Rev 80:953-978. VERIFIED
  https://doi.org/10.1152/physrev.2000.80.3.953
- Collins & Frank 2014 (OpAL), Psychol Rev 121:337-366. VERIFIED
  https://doi.org/10.1037/a0037015
CRITIQUE -- vigor, not selection. Dudman & Krakauer argue the BG "indirectly
controls the vigor of goal-directed movements" rather than selecting them: BG
lesions often leave action choice intact but slow or weaken movement. On this
view cortex selects and BG scales.
- Dudman & Krakauer 2016, Curr Opin Neurobiol 37:158-166. VERIFIED
  https://doi.org/10.1016/j.conb.2016.02.005

### A3. Affordance competition and urgency-gated commitment

Mechanism. Dorsal-stream sensorimotor maps continuously specify several
currently available actions IN PARALLEL as partially prepared motor plans,
while prefrontal / basal-ganglia biases feed a competition among them.
Deciding IS the biased competition. Thura & Cisek's urgency-gating model
supplies the deadline: neural activity ~= (current evidence) x (a growing
urgency signal). Urgency rises with elapsed time (scaled by context / reward
rate), multiplicatively amplifying small evidence differences, forcing an
unresolved competition to commitment -- exactly "must act this tick, act on
the best current estimate". In PMd/M1 recordings activity tracked (did not
integrate) evidence plus urgency; commitment appeared as a stereotyped PMd
peak ~280 ms before movement with suppression of the loser. Thura & Cisek
2017: pallidal output does not deliberate -- GPi/GPe carry the time-varying
urgency / speed-accuracy signal and confirm and invigorate commitment,
reconciling the selection and vigor views (cortex selects, BG says "commit
now, this hard").
- Cisek 2007, Phil Trans R Soc B 362:1585-1599. VERIFIED
  https://doi.org/10.1098/rstb.2007.2054
- Cisek & Kalaska 2010, Annu Rev Neurosci 33:269-298. VERIFIED
  https://doi.org/10.1146/annurev.neuro.051508.135409
- Thura & Cisek 2014, Neuron 81:1401-1416. VERIFIED
  https://doi.org/10.1016/j.neuron.2014.01.031
- Thura, Cos, Trung & Cisek 2014, J Neurosci 34:16442-16454. VERIFIED
  https://doi.org/10.1523/jneurosci.0162-14.2014
- Thura & Cisek 2017, Neuron 95:1160-1170.e5. VERIFIED
  https://doi.org/10.1016/j.neuron.2017.07.039
Limits. Developed for reaching/saccades with concrete visible targets;
abstract choices without spatial affordances less clearly covered.

### A4. Accumulator / drift-diffusion / race models

Mechanism. Noisy momentary evidence for each option accumulates; the first
accumulator to reach a bound commits to its action; bound height sets the
speed-accuracy trade-off. Gold & Shadlen ground this in LIP/FEF/SC ramping.
Bogacz et al. prove DDM implements the optimal (SPRT) two-choice test and show
mutual-inhibition networks reduce to it. Usher & McClelland's leaky competing
accumulator adds leak and lateral inhibition; extended to multi-alternative
and value-based choice by Bogacz, Usher, Zhang & McClelland. Collapsing bounds
/ urgency (Cisek et al. 2009; Drugowitsch et al. 2012, who DERIVE collapsing
bounds as optimal when deliberation time carries a cost) guarantee
termination -- the mechanism converting "still uncertain" into "act now".
- Gold & Shadlen 2007, Annu Rev Neurosci 30:535-574. VERIFIED
  https://doi.org/10.1146/annurev.neuro.29.051605.113038
- Bogacz, Brown, Moehlis, Holmes & Cohen 2006, Psychol Rev 113:700-765.
  VERIFIED https://doi.org/10.1037/0033-295x.113.4.700
- Usher & McClelland 2001, Psychol Rev 108:550-592. VERIFIED
  https://doi.org/10.1037/0033-295x.108.3.550
- Bogacz, Usher, Zhang & McClelland 2007, Phil Trans R Soc B 362:1655-1670.
  VERIFIED https://doi.org/10.1098/rstb.2007.2059
- Cisek, Puskas & El-Murr 2009, J Neurosci 29:11560-11571. VERIFIED
  https://doi.org/10.1523/jneurosci.1844-09.2009
- Drugowitsch et al. 2012, J Neurosci 32:3612-3628. VERIFIED
  https://doi.org/10.1523/jneurosci.4010-11.2012
CRITIQUE. Hawkins et al. found evidence overall FAVORING fixed bounds over
collapsing bounds/urgency across human and monkey datasets, with urgency
supported mainly in a narrow range of monkey paradigms.
- Hawkins, Forstmann, Wagenmakers, Ratcliff & Brown 2015, J Neurosci
  35:2476-2484. VERIFIED https://doi.org/10.1523/jneurosci.2410-14.2015

### A5. Free-operant choice: which act, and when

Niv, Daw, Joel & Dayan model free-operant behavior (no trials, no presented
choice set) as jointly choosing WHICH action and WHAT latency. Acting slowly
incurs an opportunity cost = long-run average reward rate; tonic dopamine
proposed to report it. Shadmehr et al.: movement vigor tracks the subjective
economic utility of the goal. Near-term motivation has two coupled outputs
each moment: the selected act and its urgency/latency.
- Niv, Daw, Joel & Dayan 2007, Psychopharmacology 191:507-520. VERIFIED
  https://doi.org/10.1007/s00213-006-0502-4
- Shadmehr, Reppert, Summerside, Yoon & Ahmed 2019, Trends Neurosci
  42:323-336. VERIFIED https://doi.org/10.1016/j.tins.2019.02.003

### A6. Interrupt and override

STN provides a fast broad brake: cortical conflict transiently raises the
STN-mediated decision threshold (Frank 2006); STN activates during human
stop-signal inhibition (Aron & Poldrack 2006); cancellation is literally a
race -- STN sends a fast Stop to SNr, cancelling only if it beats the striatal
Go signal (Schmidt et al. 2013). Action discovery: the short-latency dopamine
burst arrives too early to encode value and instead reinforces "whatever I
just did" (Redgrave & Gurney 2006).
- Frank 2006, Neural Netw 19:1120-1136. VERIFIED
  https://doi.org/10.1016/j.neunet.2006.03.006
- Aron & Poldrack 2006, J Neurosci 26:2424-2433. VERIFIED
  https://doi.org/10.1523/jneurosci.4682-05.2006
- Schmidt, Leventhal, Mallet, Chen & Berke 2013, Nat Neurosci 16:1118-1124.
  VERIFIED https://doi.org/10.1038/nn.3456
- Redgrave & Gurney 2006, Nat Rev Neurosci 7:967-975. VERIFIED
  https://doi.org/10.1038/nrn2022

### A7. Explicit horizon statements

Redgrave et al. 1999 define selection as resolving SIMULTANEOUS conflicting
demands for shared motor resources -- per-moment arbitration, not plan
construction. Cisek & Kalaska 2010 contrast continuous parallel affordances
with serial deliberate planning. Thura & Cisek 2014 locate commitment at a
specific moment ~280 ms pre-movement. Redgrave & Gurney 2006 tie learning to
the temporally adjacent preceding action. None model multi-step lookahead;
plans, where mentioned, are BIASES feeding the ongoing competition.

### Part A summary

Near-term motivation is a continuously running competition among concretely
specified candidate actions, each tagged with a scalar common-currency
salience derived from current perception, motivation and learned value. A
centralized gate (BG output) holds every candidate under tonic inhibition and
releases exactly one by disinhibition, with an STN surround suppressing (or on
conflict delaying) the rest. Evidence-accumulation dynamics amplified by rising
urgency guarantee a winner by a deadline even when evidence never becomes
decisive. The same dopaminergic machinery sets vigor. Live disputes: whether
BG selects or merely energizes/commits (Dudman & Krakauer; Thura & Cisek
2017), and whether urgency beats fixed bounds (Hawkins et al. 2015).

===========================================================================

## PART B: ETHOLOGY AND NEUROETHOLOGY OF SEQUENCING AND COMPETITION

### B1. Classical motivational-competition models

Mechanism. McFarland and Sibly formalized action selection as competition in a
"causal-factor space": every candidate activity has a strength from internal
state and external cues; isoclines join points of equal competitiveness; only
the strongest candidate reaches the "behavioural final common path". Their
axioms: the repertoire partitions into mutually exclusive classes, incompatible
actions are uniquely determined by particular causal factors, and competition
"is an inevitable consequence of the fact that animals cannot do more than one
thing at a time." Sibly & McFarland showed sequencing can be treated as
trajectories through this space evaluated by a cost function, so the
moment-to-moment winner is locally optimal. Ludlow implemented the competition
concretely: motivational nodes with reciprocal lateral inhibition and positive
feedback, yielding winner-take-all switching, thresholds, and HYSTERESIS (a
winning activity persists past a naive switch point), preventing dithering
between near-equal drives. McFarland's time-sharing: a dominant motivation can
permit brief bouts of a subdominant activity by disinhibition. Houston &
McNamara recast all of it as stochastic dynamic programming: the optimal policy
is a mapping from current state to current best action, computed by backward
induction over fitness -- i.e. the long horizon is COMPILED into state
valuations, and the runtime computation is local.
- McFarland & Sibly 1975, Phil Trans R Soc B 270:265-293. VERIFIED
  https://doi.org/10.1098/rstb.1975.0009 (PMID 239416)
- Sibly & McFarland 1976, Am Nat 110:601-617. VERIFIED
  https://doi.org/10.1086/283093
- Ludlow 1976, Behaviour 58:131-172. VERIFIED
  https://doi.org/10.1163/156853976X00271
- Ludlow 1982, Anim Behav 30:253-267. VERIFIED
  https://doi.org/10.1016/S0003-3472(82)80262-5
- McFarland 1974, Adv Study Behav 5:201-225. VERIFIED
  https://doi.org/10.1016/S0065-3454(08)60023-6
- McNamara & Houston 1986, Am Nat 127:358-378. VERIFIED
  https://doi.org/10.1086/284489
- Houston & McNamara 1999, Models of Adaptive Behaviour, CUP (verified via
  Crossref record of O'Connor's review, The Auk 118:1118-1120,
  https://doi.org/10.2307/4089875)
- McFarland 1983, Anim Behav 31:307-308 (reply to Houston's challenge to
  time-sharing). VERIFIED https://doi.org/10.1016/S0003-3472(83)80203-6
Limits. Time-sharing was disputed (Houston 1982); isoclines are descriptive
unless the cost function is independently measured; dynamic programming assumes
evolution precomputed the policy and says nothing about the online algorithm.

### B2. The common-currency problem IS near-term selection

Because only one action fits through the final common path per moment,
incommensurable drives must be projected onto one comparable scale AT DECISION
TIME. Cabanac: "the behaving organism must rank his priorities and needs a
common currency to achieve the ranking," proposing pleasure/displeasure as that
currency, measured by choice under conflict. McNamara & Houston: the currency
is the marginal contribution of each action to expected fitness given current
state -- energy, risk and time are convertible because all move the same state
vector. Either way "what should I do right now" is each candidate's
instantaneous gradient, not runtime multi-step planning.
- Cabanac 1992, J Theor Biol 155:173-200. VERIFIED
  https://doi.org/10.1016/S0022-5193(05)80594-6
Limits. Pleasure-as-currency is circular without an independent measure;
fitness-as-currency is ultimate-level. Mammalian circuits (B4) suggest there
may be NO single scalar currency -- instead pairwise cross-suppression.

### B3. Behavioral-state switching with circuit mechanisms

C. elegans: serotonin (NSM neurons, MOD-1 receptor) initiates and extends
dwelling; neuropeptide PDF promotes and extends roaming; the two mutually
oppose and each lengthens its own state -- a bistable flip-flop with dwell
times, not a blend. Ji et al.: the choice is held by persistent activity in a
recurrent circuit whose stability is context-gated. Cermak et al.: dopamine
couples motor programs (egg laying) to the roaming state -- global state gates
which micro-actions co-occur. Drosophila: starvation raises NPF/sNPF
signalling, presynaptically facilitating a class of olfactory receptor neurons
so the same odor drives food search only when hungry (Root et al.); dopamine
raises sucrose acceptance in starved flies via gustatory gain (Marella et al.)
-- drive competition as input-gain modulation rather than a central arbiter.
Leech: swim-vs-crawl choice is predicted earliest by population covariance,
not any single command neuron; biasing cell 208 biases the choice --
selection as a population-level dynamical bifurcation.
- Flavell et al. 2013, Cell 154:1023-1035. VERIFIED
  https://doi.org/10.1016/j.cell.2013.08.001
- Ji et al. 2021, eLife 10:e62889. VERIFIED https://doi.org/10.7554/eLife.62889
- Cermak et al. 2020, eLife 9:e57093. VERIFIED
  https://doi.org/10.7554/eLife.57093
- Root et al. 2011, Cell 145:133-144. VERIFIED
  https://doi.org/10.1016/j.cell.2011.02.008
- Marella, Mann & Scott 2012, Neuron 73:941-950. VERIFIED
  https://doi.org/10.1016/j.neuron.2011.12.032
- Briggman, Abarbanel & Kristan 2005, Science 307:896-901. VERIFIED
  https://doi.org/10.1126/science.1103736
Limits. Two- or few-alternative systems; scaling to large repertoires unshown.
Sensory-gain modulation is not literally competition.

### B4. Hypothalamic drive competition in mammals

Dedicated populations encode specific needs and settle conflicts by
CROSS-SUPPRESSION rather than a shared currency neuron. AgRP neurons carry
hunger as an aversive teaching signal animals act to shut off -- eating is
reinforced by relief of the AgRP signal (Betley et al.). Thirst-associated
median-preoptic neurons are likewise aversive (Allen et al.). Burnett et al.:
activating hunger "significantly increases its capacity to suppress competing
motivational systems, such as thirst, anxiety-related behavior, innate fear,
and social interactions, often only when food is accessible" -- prioritization
CONDITIONAL ON OPPORTUNITY, computed moment to moment. Swanson supplies the
anatomy (hypothalamic behavior control column).
- Burnett et al. 2016, Neuron 92:187-201. VERIFIED
  https://doi.org/10.1016/j.neuron.2016.08.032
- Betley et al. 2015, Nature 521:180-185. VERIFIED
  https://doi.org/10.1038/nature14416
- Allen et al. 2017, Science 357:1149-1155. VERIFIED
  https://doi.org/10.1126/science.aan6747
- Sternson 2013, Neuron 77:810-824. VERIFIED
  https://doi.org/10.1016/j.neuron.2013.02.018
- Swanson 2000, Brain Res 886:113-164. VERIFIED
  https://doi.org/10.1016/S0006-8993(00)02905-X
Limits. Built from artificial saturating stimulation of one population at a
time; behavior under naturalistic graded co-activation less characterized.

### B5. What the "next action" unit actually is

Berman et al.: fly postural dynamics embed into a 2D map with ~100 discrete
stereotyped behaviors the animal revisits, with pauses between. Wiltschko et
al.: mouse 3D pose breaks at sub-second boundaries into ~300 ms "syllables" --
reused modules with "defined transition probabilities", an approximately
Markovian grammar over short units. Markowitz et al.: dorsolateral striatum
encodes syllable identity and sequencing; DLS lesions degrade sequencing --
BG implement moment-to-moment selection over exactly these units.
- Berman, Choi, Bialek & Shaevitz 2014, J R Soc Interface 11:20140672.
  VERIFIED https://doi.org/10.1098/rsif.2014.0672
- Wiltschko et al. 2015, Neuron 88:1121-1135. VERIFIED
  https://doi.org/10.1016/j.neuron.2015.11.031
- Markowitz et al. 2018, Cell 174:44-58. VERIFIED
  https://doi.org/10.1016/j.cell.2018.04.019
Limits. Syllable timescale is partly a modeling choice (changepoint prior);
Markov structure is only approximate (see B6).

### B6. Fixed action patterns, hierarchy, and modern rehabilitation

Tinbergen's hierarchical model (superimposed centres, innate releasing
mechanisms, fixed action patterns; selection as top-down disinhibition with
competition only among same-level centres) was abandoned mid-century but is
substantially rehabilitated in quantitative form. Berman, Bialek & Shaevitz:
fly behavior is NOT a flat Markov chain -- long-timescale predictability
requires nested hierarchical states (they cite Tinbergen explicitly). Seeds et
al.: fly grooming sequences arise from a suppression hierarchy among
parallel-activated motor programs plus declining sensory drive -- WTA
competition with fixed priorities generates serial order with no sequence
generator. Kaplan et al.: in C. elegans "a behavioral hierarchy spanning three
timescales is implemented by nested neuronal dynamics".
- Tinbergen, The Study of Instinct, Clarendon Press. VERIFIED (1969 reprint,
  https://archive.org/details/studyofinstinct0000tinb)
- Berman, Bialek & Shaevitz 2016, PNAS 113:11943-11948. VERIFIED
  https://doi.org/10.1073/pnas.1607601113
- Seeds et al. 2014, eLife 3:e02951. VERIFIED
  https://doi.org/10.7554/eLife.02951
- Kaplan et al. 2020, Neuron 105:562-576. VERIFIED
  https://doi.org/10.1016/j.neuron.2019.10.037

### B7. Explicit horizon statements

McFarland & Sibly 1975: competition among current candidates for the final
common path is "an inevitable consequence of the fact that animals cannot do
more than one thing at a time" -- selection defined per moment. The dynamic-
programming school: the optimal policy is a state-to-action mapping consulted
at each decision epoch; long-horizon consequences are folded into state
valuation, so runtime computation is local. Wiltschko's "defined transition
probabilities" and Markowitz's "moment-to-moment action selection" assert the
same locality. DISCONFIRMING: Berman et al. 2016 show transitions are NOT
memoryless, so the local selector must be conditioned by slower hierarchical
state, as Kaplan et al. found neuronally.

### Part B summary

A per-moment winner-take-all competition among a small set of currently active,
mutually exclusive candidates, forced by the motor bottleneck. Candidate
strength = internal need level x current opportunity/cue strength; comparison
across incommensurable needs resolved either by a common currency (marginal
fitness or hedonic value) or by direct cross-suppression among dedicated drive
populations, with lateral inhibition and hysteresis stabilizing the winner
against dithering. The unit selected is short (hundreds of ms to seconds) with
roughly Markovian transitions implemented by dorsolateral striatum. Long-
horizon adequacy comes from two compilation tricks, not runtime planning:
evolution/learning bakes future consequences into state-dependent valuations,
and slower nested states bias which candidates are eligible.

===========================================================================

## PART C: FORAGING / OPPORTUNITY COST (the stay-or-switch decision)

### C1. Marginal value theorem as a local rule

Charnov: for an agent harvesting a depleting patch in an environment of many
patches separated by travel time, the rate-maximizing policy reduces to a
purely local comparison -- leave when the INSTANTANEOUS (marginal) intake rate
in the current patch drops to the LONG-RUN AVERAGE intake rate of the whole
environment. Nothing about the future is simulated: the environment average is
the opportunity cost of one more moment of staying. Rich environment raises the
threshold (leave early); poor lowers it (squeeze patches).
- Charnov 1976, Theor Popul Biol 9:129-136. VERIFIED
  https://doi.org/10.1016/0040-5809(76)90040-x (PMID 1273796)
- Stephens & Krebs 1986/1987, Foraging Theory, Princeton UP. VERIFIED
  https://press.princeton.edu/books/paperback/9780691084428/foraging-theory
Limits. Robust deviation: OVERHARVESTING (staying past optimal), across
species and repeatedly in humans. MVT strictly holds for deterministic,
smoothly depleting gain.

### C2. Neural implementation, and the dACC dispute

Hayden et al.: monkeys in a virtual patch task showed dACC neurons whose firing
rose with time in patch; leaving occurred when this decision variable reached a
threshold, and rise rate/threshold shifted with travel time as MVT requires --
an integrator climbing as patch yield decays relative to background, with a
threshold crossing triggering the switch. Kolling et al. 2012: dACC encodes the
value of searching/switching against engaging with the current option.
DISPUTE: Shenhav et al. 2014 deconfounded foraging value from choice difficulty
and found dACC tracked DIFFICULTY, not foraging value; Kolling et al. 2016
replied that difficulty cannot explain the full pattern; Shenhav et al. 2016
answered in the same issue. Fair summary: dACC is robustly engaged at
stay/switch junctures and the animal ramp-to-threshold correlate is well
replicated, but the human BOLD interpretation remains contested.
- Hayden, Pearson & Platt 2011, Nat Neurosci. VERIFIED
  https://doi.org/10.1038/nn.2856 (PMID 21642973)
- Kolling, Behrens, Mars & Rushworth 2012, Science. VERIFIED
  https://doi.org/10.1126/science.1216930 (PMID 22491854)
- Shenhav, Straccia, Cohen & Botvinick 2014, Nat Neurosci. VERIFIED
  https://doi.org/10.1038/nn.3771 (PMID 25064851)
- Kolling et al. 2016, Nat Neurosci. VERIFIED https://doi.org/10.1038/nn.4382
- Shenhav, Cohen & Botvinick 2016, Nat Neurosci. VERIFIED
  https://doi.org/10.1038/nn.4384

### C3. Human MVT behavior and dopamine

Constantino & Daw: humans adjusted leaving times lawfully with depletion rate
and travel time, and an "MVT learner" -- maintaining ONLY a running average of
experienced reward rate and leaving when instantaneous return falls below it --
fit behavior better than a TD model learning action values over states. The
controlling variable is a single incrementally updated scalar. Humans still
overharvested. Le Heron et al.: boosting dopamine shifted patch-leaving earlier
(as if the environment's average rate were higher), reducing overharvesting --
causally tying the opportunity-cost variable to dopaminergic state. Blunted
sensitivity to background reward rate is linked to apathy.
- Constantino & Daw 2015, Cogn Affect Behav Neurosci. VERIFIED
  https://doi.org/10.3758/s13415-015-0350-y (PMID 25917000)
- Le Heron et al. 2020, J Neurosci. VERIFIED
  https://doi.org/10.1523/jneurosci.2586-19.2020 (PMID 32457071)
- Quang, Le Heron, Balleine et al. 2023, Neuroscience. VERIFIED
  https://doi.org/10.1016/j.neuroscience.2023.07.026

### C4. Average reward rate and tonic dopamine

Niv et al.: the average reward rate is the opportunity cost of every second;
optimal latency/vigor falls as that rate rises; tonic dopamine proposed to
report it. Hamid et al.: mesolimbic dopamine tracks reward rate over minutes
and covaries with latency and vigor. Beierholm et al.: L-DOPA strengthens
coupling of average rate to human vigor.
CRITIQUES. Guitart-Masip et al. 2011: human vigor tracked reward-rate
fluctuations only weakly, leaving large variance unexplained. Mohebi et al.:
NAc dopamine RELEASE tracks motivational state and reward availability while
VTA dopamine cell FIRING does not -- the opportunity-cost signal lives in local
release dynamics, not a global tonic firing level. Berke 2018 for the broader
critique.
- Niv, Daw, Joel & Dayan 2007, Psychopharmacology. VERIFIED
  https://doi.org/10.1007/s00213-006-0502-4
- Hamid et al. 2016, Nat Neurosci. VERIFIED https://doi.org/10.1038/nn.4173
- Mohebi et al. 2019, Nature. VERIFIED
  https://doi.org/10.1038/s41586-019-1235-y
- Beierholm et al. 2013, Neuropsychopharmacology. VERIFIED
  https://doi.org/10.1038/npp.2013.48
- Guitart-Masip et al. 2011, J Cogn Neurosci. VERIFIED
  https://doi.org/10.1162/jocn_a_00090
- Berke 2018, Nat Neurosci. VERIFIED https://doi.org/10.1038/s41593-018-0152-y

### C5. Serotonin and the give-up side

DRN serotonin biases the threshold toward persistence. Miyazaki et al. 2014:
optogenetic DRN 5-HT activation lengthens waiting for delayed rewards, but
only when reward likelihood is high; 2018: the effect depends on reward
probability and timing uncertainty. Lottem et al.: 5-HT activation promotes
active persistence (more attempts before giving up) without suppressing
movement. Functionally a knob on the same comparator, complementing dopamine.
- Miyazaki et al. 2014, Curr Biol. VERIFIED
  https://doi.org/10.1016/j.cub.2014.07.041
- Miyazaki et al. 2018, Nat Commun. VERIFIED
  https://doi.org/10.1038/s41467-018-04496-y
- Lottem et al. 2018, Nat Commun. VERIFIED
  https://doi.org/10.1038/s41467-018-03438-y

### C6. Boredom and fatigue as computed opportunity costs

Kurzban et al.: effort phenomenology is the felt output of a cost-benefit
computation -- the opportunity cost of keeping shared computational resources
on the current task. Agrawal, Mattar, Cohen & Daw: a normative average-reward
account where fatigue and boredom are dynamically updated opportunity-cost
estimates; boredom is the rising cost of continued low-value engagement,
mechanically playing the role of the MVT background rate for cognitive tasks.
- Kurzban, Duckworth, Kable & Myers 2013, BBS. VERIFIED
  https://doi.org/10.1017/s0140525x12003196
- Agrawal, Mattar, Cohen & Daw 2022, Psychol Rev. VERIFIED
  https://doi.org/10.1037/rev0000309

### C7. Information foraging

Pirolli & Card transplanted the patch model to information: exploit an
information patch while "information scent" indicates the current rate of
useful-information gain; abandon when that rate falls below the expected rate
elsewhere -- Charnov's threshold applied to bits. Hills et al.: priming a
clumpy vs diffuse spatial foraging environment shifted subsequent MEMORY
search, evidence for a shared stay/switch process across external and internal
search.
- Pirolli & Card 1999, Psychol Rev 106:643-675. VERIFIED (Crossref)
  https://doi.org/10.1037/0033-295X.106.4.643
- Hills, Todd & Goldstone 2008, Psychol Sci. VERIFIED
  https://doi.org/10.1111/j.1467-9280.2008.02160.x
- Hills, Todd, Lazer, Redish & Couzin 2015, Trends Cogn Sci. VERIFIED
  https://doi.org/10.1016/j.tics.2014.10.004

### Part C summary

The stay-or-switch decision IS a running threshold comparison, not a plan: the
agent estimates the instantaneous yield of its current activity and compares it
against a single learned scalar, the environment's average reward rate, which
is the opportunity cost of the current moment. Switching triggers when local
yield falls below background -- neurally a dACC-linked decision variable
ramping to threshold. The background-rate term is carried by slow
neuromodulation: dopamine scales it upward (earlier leaving, more vigor),
DRN serotonin biases toward persistence. Boredom and fatigue are the felt form
of the same signal for cognitive work. Caveats: systematic overharvesting,
loose vigor coupling, and the unresolved dACC difficulty-vs-value debate --
deviations in parameters and attribution, not challenges to the local,
plan-free character of the mechanism.

===========================================================================

## PART D: WHICH HORIZON IS THE FIELD ACTUALLY STUDYING?

### D1. Answer: overwhelmingly near-term

The mainstream of motivation/decision neuroscience studies what the organism
does in the next seconds, within an experimenter-defined trial. Evidence from
the field's own reviews:
- Berridge 2004 organizes motivational neuroscience around appetitive vs
  consummatory behavior and "liking"/"wanting" -- processes energizing the
  current bout. VERIFIED https://doi.org/10.1016/j.physbeh.2004.02.004
- Simpson & Balsam 2016 define motivation through vigor/cost-benefit
  constructs whose measures (breakpoints, response rates, latencies) are all
  within-session. VERIFIED https://doi.org/10.1007/7854_2015_402
- Salamone & Correa 2012 frame mesolimbic dopamine's role as "behavioral
  activation, exertion of effort, approach behavior, sustained task
  engagement". VERIFIED https://doi.org/10.1016/j.neuron.2012.10.021
- Chong, Bonnelle & Husain 2016 and Pessiglione et al. 2018 operationalize
  motivation as "a series of cost-benefit valuations" trading immediate effort
  against reward on each trial. VERIFIED
  https://doi.org/10.1016/bs.pbr.2016.05.002 ;
  https://doi.org/10.1093/brain/awx278
- Rangel, Camerer & Montague 2008 -- the agenda-setting framework --
  decomposes decision making into representation, valuation, action selection,
  outcome evaluation, learning: the stages of a SINGLE choice episode. Long-term
  goals appear only as compressed into a value signal for the current option
  set. VERIFIED https://doi.org/10.1038/nrn2357

Internal critics say the same. Krakauer et al. 2017 attack the reductionist
bias and impoverished tasks (VERIFIED
https://doi.org/10.1016/j.neuron.2016.12.041). Gomez-Marin & Ghazanfar 2019
attack treating animals as "passive stimulus-response machines" (VERIFIED
https://doi.org/10.1016/j.neuron.2019.09.017). Mobbs et al. 2018 is most
direct: decision neuroscience relies on "carefully controlled and structured
environments that rigorously specify the costs and benefits of behaviours,"
leaving "substantial gaps in our understanding of the ways that decisions are
made in the real world" and risking "leaving decision-theoretic accounts
ungrounded" relative to extended foraging (VERIFIED
https://doi.org/10.1038/s41583-018-0010-7, full text PMC6786488).
Juechems & Summerfield 2019 argue RL-based decision neuroscience has no account
of where the reward function comes from and propose tracking distance to
desired internal states instead -- an explicit admission that the standard
paradigm imports the goal from the experimenter (VERIFIED
https://doi.org/10.1016/j.tics.2019.07.012).

HONEST CAVEAT. These critiques attack task impoverishment and
experimenter-defined reward, which correlates with but is not identical to
short timescale. No review found states a quantitative figure such as "X% of
studies last under a minute."

### D2. The long-horizon side and its mechanistic status

- Hierarchical RL / options: MECHANISM. Sutton, Precup & Singh 1999 (formal
  options over semi-MDPs) VERIFIED https://doi.org/10.1016/S0004-3702(99)00052-1
  ; Botvinick, Niv & Barto 2009 map onto frontostriatal circuits VERIFIED
  https://doi.org/10.1016/j.cognition.2008.08.011 ; Ribas-Fernandes et al. 2011
  find neural prediction errors at subgoal attainment VERIFIED
  https://doi.org/10.1016/j.neuron.2011.05.042. Tested on tasks minutes long
  with 1-2 levels of hierarchy.
- Model-based planning: MECHANISM. Daw et al. 2011 VERIFIED
  https://doi.org/10.1016/j.neuron.2011.02.027 ; Keramati, Dezfouli & Piray
  2011 (speed/accuracy arbitration) VERIFIED
  https://doi.org/10.1371/journal.pcbi.1002055 ; Mattar & Daw 2018 (prioritized
  replay as planning) VERIFIED https://doi.org/10.1038/s41593-018-0232-z.
  NOTE: the canonical "model-based" task is a TWO-step decision -- planning
  depth of one extra step, seconds per trial.
- Prospection: PARTIAL MECHANISM. Peters & Buchel 2010 (episodic future
  thinking reduces discounting via prefrontal-mediotemporal coupling) VERIFIED
  https://doi.org/10.1016/j.neuron.2010.03.026 ; Benoit, Gilbert & Burgess 2011
  VERIFIED https://doi.org/10.1523/JNEUROSCI.6559-10.2011. The long horizon
  exists only in the OFFERED OUTCOMES, not in the behavior measured.
- Future self-continuity: DESCRIPTIVE. Hershfield 2011 VERIFIED
  https://doi.org/10.1111/j.1749-6632.2011.06201.x
- Goal-setting theory: LAWLIKE DESCRIPTION, no computational or neural
  mechanism. Locke & Latham 2002 VERIFIED
  https://doi.org/10.1037//0003-066X.57.9.705
- Delay of gratification: MECHANISM SKETCH, weakened claims. Mischel, Shoda &
  Rodriguez 1989 VERIFIED https://doi.org/10.1126/science.2658056 ; Watts,
  Duncan & Quan 2018 found the correlation halved and reduced by two thirds
  after controls, with most signal from waiting just 20 seconds. VERIFIED
  https://doi.org/10.1177/0956797618761661
- Construal level theory: DESCRIPTIVE. Trope & Liberman 2010 VERIFIED
  https://doi.org/10.1037/a0018963

Summary: the computational long-horizon side is mechanistic but tested at
seconds-to-minutes with hierarchy depth ~2; the genuinely long-horizon side is
mostly descriptive.

### D3. Bridging accounts (distal goal -> immediate act)

- Miller & Cohen 2001: "active maintenance of patterns of activity in the
  prefrontal cortex that represent goals" provides bias signals routing
  processing toward goal-consistent responses. The canonical bridge -- but the
  "goals" modeled are task sets over seconds. VERIFIED
  https://doi.org/10.1146/annurev.neuro.24.1.167
- HRL subgoal decomposition (Sutton 1999; Botvinick 2009; Ribas-Fernandes
  2011): a distal goal decomposed into options whose policies emit primitive
  next actions. The most explicit computational bridge.
- Pezzulo & Cisek 2016: hierarchical affordance competition -- parallel
  competition among currently available opportunities at multiple levels of
  abstraction, with agents acting now to "create new affordances" serving
  distal goals. The most direct attempt to connect distal intentions to the
  next movement. VERIFIED https://doi.org/10.1016/j.tics.2016.03.013
- Shenhav, Botvinick & Cohen 2013: dACC computes expected value of control,
  linking goal value to immediate control allocation. VERIFIED
  https://doi.org/10.1016/j.neuron.2013.07.007
- Goal-directed vs habitual arbitration by uncertainty: Daw, Niv & Dayan 2005
  VERIFIED https://doi.org/10.1038/nn1560 ; Keramati et al. 2011.
- Juechems & Summerfield 2019: value-as-distance-to-goal, an agenda, not yet a
  validated mechanism.
