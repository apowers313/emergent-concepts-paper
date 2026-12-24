# Dossier: start and stop, duration, flutter, glide

Four candidate extractors for a robot with two microphones, each checked against what the hearing systems of humans and animals are shown to do.

How to read it. Grades are those of the survey reports: ESTABLISHED (two or more independent groups or species, sensitive method, no unexplained failure), SUPPORTED (one group, or indirect), DISPUTED, UNTESTED. Numbers come from the survey reports or from abstracts unless marked (ft) = full text read for this dossier, or (search) = web search summary only. Stations in order: auditory nerve, cochlear nucleus (CN), superior olive (includes the superior paraolivary nucleus, SPN), inferior colliculus (IC, midbrain), thalamus, auditory cortex (A1 = primary field). Experience classes: (a) no experience of sound, (b) fetus, newborn or days after hearing onset, (c) first shown at a stated age, (d) adult. Mouse, rat and gerbil start to hear at about postnatal day 12 (P12).

---

## 1. Start and stop (key: startstop)

### In humans and animals

Extracted at every station, by different mechanisms for start and stop.

- Start, nerve (cat): the timing of the first spike is fitted by sound pressure summed over time up to a criterion (a rule fitted to recorded latencies, not a recorded mechanism); it fits latencies beyond 100 ms, and fixed thresholds of pressure, intensity or energy do not (Heil 2001 [221]). In cat A1, not nerve, first-spike latency follows the rate of change or acceleration of peak pressure, not rise time or level as such (Heil 1997 [14434]). SUPPORTED (one laboratory).
- Start, CN octopus cells (mouse slices, cat, gerbil): 60 or more weak inputs from a wide frequency range; one spike only when depolarization rises faster than 5 to 15 mV per ms, that is when many fibers fire within about 1 ms (Ferragamo 2002 [6915]; Lu 2022 [6874] ft); again after a 1 ms gap [6870]. One timed spike at onset is ESTABLISHED as a cell property (three laboratories, three species). The 1 ms window comes from mouse slices; gerbil recordings in vivo point to the order of the inputs, not strict coincidence [6874].
- Steepness: in bat IC, rise times from 0.5 to 98 ms change thresholds and excitatory areas (Suga 1971 [9783]); in cat A1 fast rises recruit inhibition (Phillips 1988 [2095]). SUPPORTED.
- Stop, brainstem (mouse, gerbil): SPN cells are inhibited during the sound and fire by rebound at its end; blocking two membrane currents cut offset spikes by 53% and 78% (Felix 2011 [7248]; [7275] [7181]). ESTABLISHED.
- Stop, cortex (rat, mouse): through its own synapses, not rebound (Scholl 2010 [15076]; Li 2021 [15190]). ESTABLISHED. Only from cortex activity does a decoder identify well which sound ended (39.6% against 11 to 13% correct in one awake mouse dataset; Lamothe 2026 [15059] ft); whether the mouse uses this was not tested. SUPPORTED.
- Behavior. People: the startle blink weakens as rise time grows from 2.5 to 25 ms (Blumenthal 1988 [74021]); rise times of 10 to 50 ms are discriminated (Smurzynski 1989 [50819]); asynchrony thresholds are 0.2 ms at onset and about ten times larger at offset (Zera 1993 [16797]). Mice: reducing cortical offset responses lowered detection of sound endings (2021, DOI 10.7554/eLife.72240, search). A sound that simply stops is detected without cortex in reflex tests [14305] [6332]. No behavior is tied to octopus or SPN cells.

### Does the robot's computation match

Corresponds: start and stop are separate markers set off by change, not by level; steepness of the rise changes responses.

Differs:
- Criterion. The robot asks for 6 dB within 40 ms in one channel. The nerve has no decibel step and no window: pressure is summed until a criterion is met, so a slow rise still gives a start, later. No study singles out 6 dB or 40 ms.
- Pooling and time scale. Octopus cells pool many channels and need agreement within about 1 ms; the robot detects per channel and joins edges within 10 ms.
- Resolution. Steps of 5 ms cannot mark the 1 to 3 ms events that onset cells mark.
- Symmetry. The robot's stop mirrors its start. In animals the stop is made by another mechanism, is timed about ten times less finely in perception, and in cortex also carries which sound ended.
- Attack. No cell is shown to read out rise time as a number; it appears as spike latency and as which cells respond.

### Before experience

- (a) Congenitally deaf cats (adult, anesthetized) give a cortical response to electrical stimulation of the nerve, shortest latency about 8 ms as in hearing cats (Hartmann 1997 [50728]). SUPPORTED. SPN cells in slices from P5 to P18 rebound and fire alike before and after P12 (cell property only; [7248]). Stops with sound: not tested.
- (b) Gerbil CN at P12 has no classic onset pattern and 15% of cells respond (Woolf 1985 [3889]). Human fetuses at 31 to 40 weeks respond to onsets (n = 55; Draganova 2018 [46067]). Newborns react to onset, not reliably to offset (Collyer 1974 [57433]); slow rises were followed by eye opening, fast rises by eye closing (48 newborns; Kearsley 1973 [47213]). Infants of 39 to 66 weeks from conception have off responses as large as on responses (n = 17; Wakai 2007 [15242]).
- (c) Nothing further on first appearance.
- Experience SHOWN to matter: none. No study reared animals in silence or noise and then measured onset or offset responses.

### Not covered

- Silent gaps of 2 to 3 ms: CN onset cells to cortex; human, rat, mouse; ESTABLISHED ([2450] [14474] [14490]).
- Suppression by an earlier sound: CN onset cells, IC; guinea pig, marmoset; ESTABLISHED ([5983] [2086]).
- Which of two sounds came first (15 to 20 ms): human; station UNTESTED ([52979]).
- Level summed over time to about 200 ms: nerve, cortex; cat, ferret, human; DISPUTED ([221] [58103]).

### Weakest points

- The nerve rule is one laboratory, one species.
- Class (a) is electrical stimulation in adult deaf cats; nothing for stops.
- The newborn rise-time result is one 1973 study; the mouse ending-detection result was not read.
- The mismatch with 6 dB in 40 ms is an absence of tests, not a contrary finding.

---

## 2. Duration (key: duration)

### In humans and animals

- Cells tuned to sound length are found in the IC of bats, frogs, mouse, rat and guinea pig, and in cat cortex. ESTABLISHED as cell responses. Shares: 35 to 36% in big brown bat [15016] [1965], 55% in mouse [15290], 54% in rat [7879].
- Preferred lengths: under 1 to 10 ms, a few to 20 ms or more, in big brown bat (Ehrlich 1997 [1965]); peaks at 3 and 17 ms in mustached bat (Macias 2011 [14755]). Elsewhere mostly "longer than X": in rat 76% long-pass, 13% band-pass at 15 to 120 ms (Perez-Gonzalez 2006 [7879]).
- Mechanism: inhibition that starts early and lasts as long as the sound, plus delayed excitation (Casseday 1994 [15298]); inhibition led by 3.9 ms in 32 of 34 cells [14577]; in frogs inhibition lengthens with the tone, without rebound (Leary 2008 [15310]). Blocking inhibition removed tuning in 15 of 21 bat cells [15016] but not in 8 of 15 pallid bat cells (Williams 2012 [5703] ft): made in the midbrain or inherited is DISPUTED.
- Tuned cells answer after the sound: latency always exceeded the best length ([1965] [14755]).
- Stability: tuning changed with level in most mouse cells [15290] and in 78% of cells of one bat [15311], but held in 82% in big brown bat [15023].
- Behavior. Use of the tuned cells: UNTESTED. In mouse, in a task of telling 300 ms from 50 ms noise, silencing A1 cut correct responses to the 300 ms sound from 97% to 27%; silencing only the 60 ms after onset or after offset impaired it, silencing the sustained part did not (Li 2021 [15190]). SUPPORTED. Against: rats with large cortical lesions lost little at 200 to 500 ms (Pai 2011 [2377]). Judgments are coarse: mouse needs about a doubling at a strict criterion and about half that at a lax one, which its authors say fits spikes summed over the sound, not a start-to-stop reading (Klink 2004 [15458]); rat 24% [2377]; in people the detectable change grows with the square root of the length from 0.16 to 960 ms (2 observers; Abel 1972 [15417]).

### Does the robot's computation match

Corresponds, on one study: the mouse result suggests length is read from the start and stop bursts, as the robot counts from leading to trailing edge. The rat lesion result and the spike-summing reading of mouse thresholds point the other way. Tuned cells are locked to the start and answer only after the end, as the robot reports once at the stop.

Differs:
- No counter has been recorded. The animal has many cells, each answering to a range of lengths; the value would be read from which cells fire.
- Long-pass cells fire during a sound once it exceeds their limit, so "longer than X" is known while the sound goes on. The robot knows nothing until the stop.
- Range. The best studied cells prefer 1 to 20 ms. The robot's step is 5 ms and its example 250 ms, where the evidence is long-pass cells and the mouse cortical bursts.
- Precision. The robot's count is exact to 5 ms at any length; animal judgments err in proportion to length.
- Tuning shifts with level in several species; the count does not.

### Before experience

- (a) Tuned cells: never tested. Nearest cases: congenitally deaf children implanted before age 4 show no mismatch response to vowel length when the implant is switched on, show it after 2 months and match hearing children after 4 (Vavatzanidis 2015 [39592]); a missing scalp response is weak evidence of absence. Ten patients deaf before age 4, implanted at 5 to 23 years, had duration limens like later-deafened users (Busby 1992 [53052]).
- (b) Human newborns (months of hearing in the womb): mismatch response to a change of length in all 10 tested (Cheour 2002 [41340]) and in 78% of 55, partly an effect of length on the ordinary evoked response (Ceponiene 2002 [15477]). Mouse cortex at P15 to P20: adult tuning classes and best lengths; younger not tested (Carrasco 2013 [14783]).
- (c) Human: changes of 20 ms detected at 6 months, 15 ms at 5.5 years, 10 ms by adults (Morrongiello 1987 [49451]).
- Experience SHOWN to matter: rats ear-plugged in quiet to day 60 (sound reduced, not absent) learned a length discrimination more slowly and an intensity discrimination normally (40 against 20 rats; Tees 1967 [15507]). No rearing study recorded tuned cells.

### Not covered

- Length of a silence between sounds: cortical gap-end responses, mouse; judged as well as sound length by infants [49451]; ESTABLISHED for gap detection ([12120] [6332]).
- Lengths under 5 ms: bat IC; ESTABLISHED (cells) ([14577]).
- Number and rate of pulses in a train: frog midbrain; SUPPORTED ([15310]).
- Sweep speed built from length tuning: pallid bat IC; SUPPORTED ([5703] ft).

### Weakest points

- No behavior is tied to tuned cells, and the best understood cells work below the robot's range.
- "Read from start and stop bursts" is one mouse study; rat lesions argue cortex is not essential.
- No class (a) test; the implant finding is a missing scalp response.
- The deprivation study reduced sound and showed slower learning, not inability.

---

## 3. Flutter (key: flutter)

### In humans and animals

Regular swelling of loudness (amplitude modulation, AM) is carried by spikes in step with each swell (timing) or by a spike count that depends on the rate.

- Nerve (cat, gerbil, frog, owl): timing only, up to 1 to 3 kHz, no preferred rate (Joris 1992 [220]). ESTABLISHED.
- CN (rat, gerbil, cat, chinchilla, owl, macaque): timing becomes band-pass, peaks at 50 to 500 Hz, flattened by blocking inhibition (Backoff 1999 [14683]). ESTABLISHED; mechanism DISPUTED.
- IC (rodents, cat, frogs, macaque): spike count tuned to rate; in cat 23% of sites prefer 10 to 30 Hz, 51% 30 to 100 Hz (Langner 1988 [14668]). ESTABLISHED. Not stable: best rate moved by more than 66% across level in half of 49 gerbil neurons (Krishna 2000 [5676]). In awake macaque, CN and IC cells alike are tuned by count and by timing (Mackey 2024 [10281]): first made in the midbrain is DISPUTED.
- Cortex (cat, marmoset, gerbil, human): in step only up to about 20 to 50 Hz (Wang 2008 [6223]), faster rates by count; fields rostral to A1 carry slow rates by count alone (Bendor 2007 [11946]). ESTABLISHED.
- Behavior. Rats with auditory cortex removed did not relearn 5 Hz AM against a steady tone within six months but learned 50 and 500 Hz (27 rats; Grigor'eva 1981 [4764]; one study, SUPPORTED). Monkeys compare two flutter rates as well as A1 spike counts allow (Lemus 2009 [17410]); mice detect AM to 512 Hz [10265]. People detect AM of noise to about 800 Hz (Viemeister 1979 [15685]), at a depth near 0.06 for 2 to 10 Hz (search), better the longer it lasts (Sheft 1990 [15739]); masking shows broad rate channels about as wide as their center rate (Ewert 2000 [15696]). Detection of AM by people: ESTABLISHED.

### Does the robot's computation match

Corresponds:
- IC cells with different best rates, and the rate channels of human masking, do what "split into its rates" does. Steps of 5 ms over half a second allow about 2 to 100 Hz, the range of most IC best rates.
- Half a second of history: human detection improves over hundreds of ms, and the cortical response to 40 Hz AM builds over about 200 ms (Ross 2002 [15989]).
- Deep slow swells cut into one unit each: below about 20 to 50 Hz cortex gives each swell its own burst, heard as separate events [11946].
- Measuring on the unit: listeners often cannot say which of two carriers was modulated, and interference between carriers falls when they start at different times (Hall 1991 [17143]).

Differs:
- Animals follow the envelope in every frequency channel from the first swell, with no half-second wait.
- Tuning is broad and moves with level; the robot resolves 2 Hz and reports one sharp number.
- The animal carries several rates at once; the robot reports the largest.
- Depth floor: 0.1 is about 5 dB above adult human threshold (search) and below the 0.18 of trained adult gerbils [49215].
- Listeners detect to 800 Hz, by a count code above about 50 Hz; the robot stops near 100 Hz.

### Before experience

- (a) IC and cortex cells of never-hearing cats follow trains of electrical pulses; after more than 2.5 years the IC limit is lower and stimulation restores it; in cortex after 7 to 13 months the top rate is reduced (Snyder 1995 [7877]; Vollmer 2005 [7797]; Fallon 2014 [15020]). ESTABLISHED, for electrical input only.
- (b) Mouse CN cells follow modulation at P12 [141]. Rat A1 just after hearing onset follows poorly in layer 4 (Cai 2018 [19136]). Human fetus at 30 to 39 weeks: response at 27 Hz, not 42 Hz (pilot; Niepel 2020 [41786]).
- (c) Cat A1 best rate about 4 Hz under 30 days, 10 Hz in adults (Eggermont 1993 [14692]). Human 3 months: fastest rate like adults (82 against 88 Hz), depth 10 dB poorer; younger not tested (Walker 2019 [15693]).
- Experience SHOWN to matter: rats reared in steady noise follow 11.4 against 15.6 per second, normal after two months of quiet (Chang 2005 [50563]); gerbil earplugs at P11 to P23, not later, raise AM thresholds (Caras 2015 [49215]); eight people deaf before language and implanted late detect AM less well, none at 150 to 200 Hz (De Ruiter 2015 [15709]).

### Not covered

- Fast swells, 50 to 800 Hz, by spike count: IC, cortex; many species; ESTABLISHED ([14668] [6223]).
- Swells shared across frequency bands, used to hear a sound in noise: human; SUPPORTED ([17143]; Hall 1990 [37125], title only).
- Regular wobble of frequency: human; detected partly through the AM route; SUPPORTED ([57602] [1402]).
- Insect wing beats in echoes: IC cells following AM across calls; bats; SUPPORTED ([14864] [25674]).

### Weakest points

- A single stable rate value has no clean neural counterpart: tuning shifts with level and a rate map failed in gerbil [12028].
- Class (a) is electrical pulse trains, not swells of a sound.
- The human depth figure is a search summary; the fetal study is a pilot.
- The per-unit correspondence rests on one human masking abstract.

---

## 4. Glide (key: glide)

### In humans and animals

- Cells selective for direction or speed of frequency change: IC and cortex of bats, rat, mouse, cat, chinchilla and monkeys. ESTABLISHED. Also CN octopus cells, 31 of 32 in gerbil (Lu 2022 [6874] ft; cat [6870]). SUPPORTED.
- Mechanism: DISPUTED. (1) Octopus cells: order of excitatory inputs within about 1 ms [6874]. (2) Timed inhibition from neighboring frequencies: in pallid bat early low-frequency inhibition sets direction and delayed high-frequency inhibition sets speed, with cutoff speed = width of that inhibition divided by its arrival time (Fuzessery 2006 [14751]; Williams 2012 [5703] ft); blocking inhibition reduced direction selectivity in up to 86% of IC cells, speed selectivity in under 38% (Williams 2011 [5734]). Rat A1: inhibition tuned like excitation but delayed (Zhang 2003 [5742]). (3) Facilitation: a higher tone followed by a lower one at a set delay drives pallid bat IC cells, and the best delay grows with frequency separation (Williams 2010 [14908]). (4) Strength, not timing: in awake mouse A1, tested at 2.5 to 80 octaves per s, inhibition did not lag excitation (it led by 3.5 +/- 2.0 ms, not significant) and total input differed between directions (Aponte 2021 [14780] ft); likewise awake bat IC [14789].
- Layout: low-frequency cells prefer upward, high-frequency cells downward (rat [5742]; chick, Heil 1992 [5802]); best speeds span nearly three orders of magnitude in chick.
- Behavior. Auditory cortex lesions impair telling up from down in gerbil and rat (Ohl 1999 [10777]; Rybalko 2006 [10784]): ESTABLISHED. Impaired, not abolished: rats lesioned before training still learned the task, worse than controls and mainly by the pitch at the start of the sound; lesions in trained rats dropped performance to chance, with recovery after left but little after right lesions [10784]. Rats tell direction up to 96 octaves per s (Gaese 2006 [14764] ft). People: adapting to upward sweeps raised thresholds 2 to 3 times for upward sweeps only (2 subjects; Gardner 1979 [16649]); a repeat found a factor of 1.7 and attributed it to the listener's choice of reference, not to a channel (Wakefield 1984 [16652]), and the rise shrank to near zero over repeated sessions (Moody 1984 [15908]). DISPUTED.

### Does the robot's computation match

The whole-picture method compares each cell with its neighbor channels 35 ms earlier. In outline this is mechanism (3), which its authors call spectral delay lines, and "the delay sets the speed" is the pallid bat formula.

Differs:
- Delay length. In pallid bat IC (anesthetized) 21 of 58 cells that respond to sweeps but not tones showed the two-tone facilitation, with best delays of about 0.25 to 1.25 ms in the examples shown ([14908], full text read for this check); 0.3 to 300 kHz per ms is the range of sweeps tested in [5703], not a property of the delays. The delay line is the authors' reading of these responses, not a recorded circuit. Octopus cells work within 1 ms. No animal is reported to hold one channel for 35 ms and compare it with its neighbor.
- At the robot's speed (one channel, about 0.15 octave, per 35 ms, about 4 octaves per s) the only direct evidence is awake mouse cortex, where selectivity at 2.5 to 10 octaves per s comes from unequal input strength, not a delay.
- Animals mostly veto with inhibition from one side; the robot correlates.
- One delay answers one speed. Animals hold cells with many best speeds, and direction preference reverses along the frequency axis.
- The unit method (a line fitted to Center) has no recorded counterpart; the nearest is human slow FM detection following shifts in place of excitation (Whiteford 2020 [1402]; one laboratory). A sound whose pitch glides under a fixed spectral shape keeps its Center, yet infants and adults hear that contour: it comes from repetition rate, the input of the Pitch candidate.

### Before experience

- (a) Not tested in any species.
- (b) Pallid bat at 2 to 3 weeks (hearing begins near 1 week): speed selectivity like adults (76% of 69 cells against 75%), direction index 0.24 against 0.62 (Razak 2007 [15849]). Chinchilla at P3 (hears before birth): speed selectivity present, direction selectivity rises to adulthood (Brown 2010 [14798]). Mouse cortex at P15 to P20: present, not adult until after P30 [14783]. Human newborns' brainstem response tracks rising voice pitch better than falling (Jeng 2016 [11555]).
- (c) Human infants of 2 to 3 months discriminate rising from falling pitch in 400 ms syllables (Karzon 1989 [17474]).
- Experience SHOWN to matter: bat pups muted at P11 to P13 and isolated had a direction index of 0.14 at P90 against 0.50 (no difference at P30: 0.38 against 0.37) and fewer speed-selective cells at both ages; pups isolated with an intact voice were normal (Razak 2008 [5803]). One week of sweeps changed rat cortical preference only at P24 to P39 [14760] and mouse response timing only at P31 to P38 [14770]. In chinchilla four weeks of one sweep left direction selectivity alone and reduced speed selectivity (Brown 2011 [14802]). Direction: DISPUTED across species.

### Not covered

- Very fast sweeps, 1 to 20 kHz per ms: CN octopus cells, bat IC; SUPPORTED ([6874] [5703]).
- Patterns drifting in frequency and time together: A1; ferret, cat; SUPPORTED ([11746] [8075]).
- Call and echo at a set delay: IC; bats; ESTABLISHED ([8105]).
- Direction of a step between two steady tones: right Heschl's gyrus; human; SUPPORTED ([58362]).

### Weakest points

- The delay comparison sets fast bat sweeps under anesthesia against one awake mouse study with few cells; no millisecond values for the bat inhibition were read in full text.
- No class (a) evidence; the muted bats could hear, and the two age groups were muted by different methods.
- The human channel evidence is 2 subjects and is contested by two later studies; the infant evidence concerns voice pitch, not spectral glides.
- That nothing matches the unit method or a 35 ms delay is an absence of reports, not a test.

## References

Numbers are this survey's library numbers.

- 141: Muller MK, Jovanovic S, Keine C and others (2019). Functional Development of Principal Neurons in the Anteroventral Cochlear Nucleus Extends Beyond Hearing Onset. Frontiers in cellular neuroscience. https://doi.org/10.3389/fncel.2019.00119
- 220: Joris PX, Yin TC (1992). Responses to amplitude-modulated tones in the auditory nerve of the cat. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402757
- 221: Heil P, Neubauer H (2001). Temporal integration of sound pressure determines thresholds of auditory-nerve fibers. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.21-18-07404.2001
- 1402: Whiteford KL, Kreft HA, Oxenham AJ (2020). The role of cochlear place coding in the perception of frequency modulation. eLife. https://doi.org/10.7554/elife.58468
- 1965: Ehrlich D, Casseday JH, Covey E (1997). Neural tuning to sound duration in the inferior colliculus of the big brown bat, Eptesicus fuscus. Journal of neurophysiology. https://doi.org/10.1152/jn.1997.77.5.2360
- 2086: Nelson PC, Smith ZM, Young ED (2009). Wide-dynamic-range forward suppression in marmoset inferior colliculus neurons is generated centrally and accounts for perceptual masking. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5359-08.2009
- 2095: Phillips DP (1988). Effect of tone-pulse rise time on rate-level functions of cat auditory cortex neurons: excitatory and inhibitory processes shaping responses to tone onset. Journal of neurophysiology. https://doi.org/10.1152/jn.1988.59.5.1524
- 2377: Pai S, Erlich JC, Kopec C and others (2011). Minimal impairment in a rat model of duration discrimination following excitotoxic lesions of primary auditory and prefrontal cortices. Frontiers in systems neuroscience. https://doi.org/10.3389/fnsys.2011.00074
- 2450: Shailer MJ, Moore BC (1983). Gap detection as a function of frequency, bandwidth, and level. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.389812
- 3889: Woolf NK, Ryan AF (1985). Ontogeny of neural discharge patterns in the ventral cochlear nucleus of the mongolian gerbil. Brain research. https://doi.org/10.1016/0165-3806(85)90138-5
- 4764: Grigor'eva TI, Vasil'ev AG (1981). [Role of the auditory cortex in the formation of complex reflexes to amplitude-modulated stimuli in rats]. [Rol' slukhovoi kory v formirovanii uslovnykh refleksov amplitudno-modulirovannye stimuly u krys.]. Zhurnal vysshei nervnoi deiatelnosti imeni I P Pavlova. https://pubmed.ncbi.nlm.nih.gov/7269777/
- 5676: Krishna BS, Semple MN (2000). Auditory temporal processing: responses to sinusoidally amplitude-modulated tones in the inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.84.1.255
- 5703: Williams AJ, Fuzessery ZM (2012). Multiple mechanisms shape FM sweep rate selectivity: complementary or redundant?. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2012.00054
- 5734: Williams AJ, Fuzessery ZM (2011). Differential roles of GABAergic and glycinergic input on FM selectivity in the inferior colliculus of the pallid bat. Journal of neurophysiology. https://doi.org/10.1152/jn.00569.2011
- 5742: Zhang LI, Tan AY, Schreiner CE and others (2003). Topography and synaptic shaping of direction selectivity in primary auditory cortex. Nature. https://doi.org/10.1038/nature01796
- 5802: Heil P, Langner G, Scheich H (1992). Processing of frequency-modulated stimuli in the chick auditory cortex analogue: evidence for topographic representations and possible mechanisms of rate and directional sensitivity. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/bf00194107
- 5803: Razak KA, Richardson MD, Fuzessery ZM (2008). Experience is required for the maintenance and refinement of FM sweep selectivity in the developing auditory cortex. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0709504105
- 5983: Ingham NJ, Itatani N, Bleeck S and others (2016). Enhancement of forward suppression begins in the ventral cochlear nucleus. Brain research. https://doi.org/10.1016/j.brainres.2016.02.043
- 6223: Wang X, Lu T, Bendor D and others (2008). Neural coding of temporal information in auditory thalamus and cortex. Neuroscience. https://doi.org/10.1016/j.neuroscience.2008.07.050
- 6332: Weible AP, Yavorska I, Wehr M (2020). A Cortico-Collicular Amplification Mechanism for Gap Detection. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhz328
- 6870: Recio-Spinoso A, Rhode WS (2020). Information Processing by Onset Neurons in the Cat Auditory Brainstem. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-020-00757-0
- 6874: Lu HW, Smith PH, Joris PX (2022). Mammalian octopus cells are direction selective to frequency sweeps by excitatory synaptic sequence detection. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2203748119
- 6915: Ferragamo MJ, Oertel D (2002). Octopus cells of the mammalian ventral cochlear nucleus sense the rate of depolarization. Journal of neurophysiology. https://doi.org/10.1152/jn.00587.2001
- 7181: Franken TP, Joris PX, Smith PH (2025). Distinct cell classes in the superior paraolivary nucleus (SPN) region in the gerbil auditory brainstem revealed by in vivo physiological and anatomical characterization. Hearing research. https://doi.org/10.1016/j.heares.2025.109202
- 7248: Felix RA, Fridberger A, Leijon S and others (2011). Sound rhythms are encoded by postinhibitory rebound spiking in the superior paraolivary nucleus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2450-11.2011
- 7275: Kopp-Scheinpflug C, Tozer AJ, Robinson SW and others (2011). The sound of silence: ionic mechanisms encoding sound termination. Neuron. https://doi.org/10.1016/j.neuron.2011.06.028
- 7797: Vollmer M, Leake PA, Beitel RE and others (2005). Degradation of temporal resolution in the auditory midbrain after prolonged deafness is reversed by electrical stimulation of the cochlea. Journal of neurophysiology. https://doi.org/10.1152/jn.00900.2004
- 7877: Snyder R, Leake P, Rebscher S and others (1995). Temporal resolution of neurons in cat inferior colliculus to intracochlear electrical stimulation: effects of neonatal deafening and chronic stimulation. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.73.2.449
- 7879: Perez-Gonzalez D, Malmierca MS, Moore JM and others (2006). Duration selective neurons in the inferior colliculus of the rat: topographic distribution and relation of duration sensitivity to other response properties. Journal of neurophysiology. https://doi.org/10.1152/jn.00741.2005
- 8075: Miller LM, Escabi MA, Read HL and others (2002). Spectrotemporal receptive fields in the lemniscal auditory thalamus and cortex. Journal of neurophysiology. https://doi.org/10.1152/jn.00395.2001
- 8105: Portfors CV, Wenstrup JJ (1999). Delay-tuned neurons in the inferior colliculus of the mustached bat: implications for analyses of target distance. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.82.3.1326
- 9783: Suga N (1971). Responses of inferior collicular neurones of bats to tone bursts with different rise times. The Journal of physiology. https://doi.org/10.1113/jphysiol.1971.sp009564
- 10265: van den Berg MM, Busscher E, Borst JGG and others (2023). Neuronal responses in mouse inferior colliculus correlate with behavioral detection of amplitude-modulated sound. Journal of neurophysiology. https://doi.org/10.1152/jn.00048.2023
- 10281: Mackey CA, Hauser S, Schoenhaut AM and others (2024). Hierarchical differences in the encoding of amplitude modulation in the subcortical auditory system of awake nonhuman primates. Journal of neurophysiology. https://doi.org/10.1152/jn.00329.2024
- 10777: Ohl FW, Wetzel W, Wagner T and others (1999). Bilateral ablation of auditory cortex in Mongolian gerbil affects discrimination of frequency modulated tones but not of pure tones. Learning & memory (Cold Spring Harbor, N.Y.). https://doi.org/10.1101/lm.6.4.347
- 10784: Rybalko N, Suta D, Nwabueze-Ogbo F and others (2006). Effect of auditory cortex lesions on the discrimination of frequency-modulated tones in rats. The European journal of neuroscience. https://doi.org/10.1111/j.1460-9568.2006.04688.x
- 11555: Jeng FC, Lin CD, Wang TC (2016). Subcortical neural representation to Mandarin pitch contours in American and Chinese newborns. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4953998
- 11746: Kowalski N, Depireux DA, Shamma SA (1996). Analysis of dynamic spectra in ferret primary auditory cortex. I. Characteristics of single-unit responses to moving ripple spectra. Journal of neurophysiology. https://doi.org/10.1152/jn.1996.76.5.3503
- 11946: Bendor D, Wang X (2007). Differential neural coding of acoustic flutter within primate auditory cortex. Nature neuroscience. https://doi.org/10.1038/nn1888
- 12028: Schnupp JW, Garcia-Lazaro JA, Lesica NA (2015). Periodotopy in the gerbil inferior colliculus: local clustering rather than a gradient map. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2015.00037
- 12120: Weible AP, Moore AK, Liu C and others (2014). Perceptual gap detection is mediated by gap termination responses in auditory cortex. Current biology : CB. https://doi.org/10.1016/j.cub.2014.05.031
- 14305: Ison JR, O'Connor K, Bowen GP and others (1991). Temporal resolution of gaps in noise by the rat is lost with functional decortication. Behavioral neuroscience. https://doi.org/10.1037//0735-7044.105.1.33
- 14434: Heil P (1997). Auditory cortical onset responses revisited. I. First-spike timing. Journal of neurophysiology. https://doi.org/10.1152/jn.1997.77.5.2616
- 14474: Syka J, Rybalko N, Mazelova J and others (2002). Gap detection threshold in the rat before and after auditory cortex ablation. Hearing research. https://doi.org/10.1016/s0378-5955(02)00578-6
- 14490: Walton JP, Frisina RD, Ison JR and others (1997). Neural correlates of behavioral gap detection in the inferior colliculus of the young CBA mouse. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/s003590050103
- 14577: Faure PA, Fremouw T, Casseday JH and others (2003). Temporal masking reveals properties of sound-evoked inhibition in duration-tuned neurons of the inferior colliculus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.23-07-03052.2003
- 14668: Langner G, Schreiner CE (1988). Periodicity coding in the inferior colliculus of the cat. I. Neuronal mechanisms. Journal of neurophysiology. https://doi.org/10.1152/jn.1988.60.6.1799
- 14683: Backoff PM, Shadduck Palombi P, Caspary DM (1999). Gamma-aminobutyric acidergic and glycinergic inputs shape coding of amplitude modulation in the chinchilla cochlear nucleus. Hearing research. https://doi.org/10.1016/s0378-5955(99)00071-4
- 14692: Eggermont JJ (1993). Differential effects of age on click-rate and amplitude modulation-frequency coding in primary auditory cortex of the cat. Hearing research. https://doi.org/10.1016/0378-5955(93)90212-j
- 14751: Fuzessery ZM, Richardson MD, Coburn MS (2006). Neural mechanisms underlying selectivity for the rate and direction of frequency-modulated sweeps in the inferior colliculus of the pallid bat. Journal of neurophysiology. https://doi.org/10.1152/jn.00021.2006
- 14755: Macias S, Mora EC, Hechavarria JC and others (2011). Duration tuning in the inferior colliculus of the mustached bat. Journal of neurophysiology. https://doi.org/10.1152/jn.00294.2011
- 14760: Insanally MN, Kover H, Kim H and others (2009). Feature-dependent sensitive periods in the development of complex sound representation. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5311-08.2009
- 14764: Gaese BH, King I, Felsheim C and others (2006). Discrimination of direction in fast frequency-modulated tones by rats. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-005-0022-7
- 14770: Bhumika S, Nakamura M, Valerio P and others (2020). A Late Critical Period for Frequency Modulated Sweeps in the Mouse Auditory System. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhz262
- 14780: Aponte DA, Handy G, Kline AM and others (2021). Recurrent network dynamics shape direction selectivity in primary auditory cortex. Nature communications. https://doi.org/10.1038/s41467-020-20590-6
- 14783: Carrasco MM, Trujillo M, Razak K (2013). Development of response selectivity in the mouse auditory cortex. Hearing research. https://doi.org/10.1016/j.heares.2012.11.020
- 14789: Gittelman JX, Li N, Pollak GD (2009). Mechanisms underlying directional selectivity for frequency-modulated sweeps in the inferior colliculus revealed by in vivo whole-cell recordings. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2477-09.2009
- 14798: Brown TA, Harrison RV (2010). Postnatal development of neuronal responses to frequency-modulated tones in chinchilla auditory cortex. Brain research. https://doi.org/10.1016/j.brainres.2009.10.053
- 14802: Brown TA, Harrison RV (2011). Neuronal responses in chinchilla auditory cortex after postnatal exposure to frequency-modulated tones. Hearing research. https://doi.org/10.1016/j.heares.2010.11.008
- 14864: Condon CJ, White KR, Feng AS (1994). Processing of amplitude-modulated signals that mimic echoes from fluttering targets in the inferior colliculus of the little brown bat, Myotis lucifugus. Journal of neurophysiology. https://doi.org/10.1152/jn.1994.71.2.768
- 14908: Williams AJ, Fuzessery ZM (2010). Facilitatory mechanisms shape selectivity for the rate and direction of FM sweeps in the inferior colliculus of the pallid bat. Journal of neurophysiology. https://doi.org/10.1152/jn.00598.2009
- 15016: Casseday JH, Ehrlich D, Covey E (2000). Neural measurement of sound duration: control by excitatory-inhibitory interactions in the inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.84.3.1475
- 15020: Fallon JB, Shepherd RK, Nayagam DA and others (2014). Effects of deafness and cochlear implant use on temporal response characteristics in cat primary auditory cortex. Hearing research. https://doi.org/10.1016/j.heares.2014.06.001
- 15023: Fremouw T, Faure PA, Casseday JH and others (2005). Duration selectivity of neurons in the inferior colliculus of the big brown bat: tolerance to changes in sound level. Journal of neurophysiology. https://doi.org/10.1152/jn.00253.2005
- 15059: Lamothe C, Bagur S, Gosselin E and others (2026). Sound offset responses become highly informative in the auditory cortex. The Journal of physiology. https://doi.org/10.1113/jp288416
- 15076: Scholl B, Gao X, Wehr M (2010). Nonoverlapping sets of synapses drive on responses and off responses in auditory cortex. Neuron. https://doi.org/10.1016/j.neuron.2010.01.020
- 15190: Li H, Wang J, Liu G and others (2021). Phasic Off responses of auditory cortex underlie perception of sound duration. Cell reports. https://doi.org/10.1016/j.celrep.2021.109003
- 15242: Wakai RT, Lutter WJ, Chen M and others (2007). On and Off magnetic auditory evoked responses in early infancy: a possible marker of brain immaturity. Clinical neurophysiology : official journal of the International Federation of Clinical Neurophysiology. https://doi.org/10.1016/j.clinph.2007.04.003
- 15290: Brand A, Urban R, Grothe B (2000). Duration tuning in the mouse auditory midbrain. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.84.4.1790
- 15298: Casseday JH, Ehrlich D, Covey E (1994). Neural tuning for sound duration: role of inhibitory mechanisms in the inferior colliculus. Science (New York, N.Y.). https://doi.org/10.1126/science.8171341
- 15310: Leary CJ, Edwards CJ, Rose GJ (2008). Midbrain auditory neurons integrate excitation and inhibition to generate duration selectivity: an in vivo whole-cell patch study in anurans. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5041-07.2008
- 15311: Mora EC, Kossl M (2004). Ambiguities in sound-duration selectivity by neurons in the inferior colliculus of the bat Molossus molossus from Cuba. Journal of neurophysiology. https://doi.org/10.1152/jn.01127.2003
- 15417: Abel SM (1972). Duration discrimination of noise and tone bursts. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1912963
- 15458: Klink KB, Klump GM (2004). Duration discrimination in the mouse (Mus musculus). Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-004-0561-0
- 15477: Ceponiene R, Kushnerenko E, Fellman V and others (2002). Event-related potential features indexing central auditory discrimination by newborns. Brain research. Cognitive brain research. https://doi.org/10.1016/s0926-6410(01)00093-3
- 15507: Tees RC (1967). Duration discrimination in the rat after early auditory restriction. Perceptual and motor skills. https://doi.org/10.2466/pms.1967.25.1.249
- 15685: Viemeister NF (1979). Temporal modulation transfer functions based upon modulation thresholds. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.383531
- 15693: Walker BA, Gerhards CM, Werner LA and others (2019). Amplitude modulation detection and temporal modulation cutoff frequency in normal hearing infants. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.5111757
- 15696: Ewert SD, Dau T (2000). Characterizing frequency selectivity for envelope fluctuations. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1288665
- 15709: De Ruiter AM, Debruyne JA, Chenault MN and others (2015). Amplitude Modulation Detection and Speech Recognition in Late-Implanted Prelingually and Postlingually Deafened Cochlear Implant Users. Ear and hearing. https://doi.org/10.1097/aud.0000000000000162
- 15739: Sheft S, Yost WA (1990). Temporal integration in amplitude modulation detection. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.399729
- 15849: Razak KA, Fuzessery ZM (2007). Development of inhibitory mechanisms underlying selectivity for the rate and direction of frequency-modulated sweeps in the auditory cortex. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3851-06.2007
- 15908: Moody DB, Cole D, Davidson LM and others (1984). Evidence for a reappraisal of the psychophysical selective adaptation paradigm. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.391399
- 15989: Ross B, Picton TW, Pantev C (2002). Temporal integration in the human auditory cortex as represented by the development of the steady-state magnetic field. Hearing research. https://doi.org/10.1016/s0378-5955(02)00285-x
- 16649: Gardner RB, Wilson JP (1979). Evidence for direction-specific channels in the processing of frequency modulation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.383220
- 16652: Wakefield GH, Viemeister NF (1984). Selective adaptation to linear frequency-modulated sweeps: evidence for direction-specific FM channels?. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.390808
- 16797: Zera J, Green DM (1993). Detecting temporal onset and offset asynchrony in multicomponent complexes. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.405552
- 17143: Hall JW, Grose JH (1991). Some effects of auditory grouping factors on modulation detection interference (MDI). The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.401777
- 17410: Lemus L, Hernandez A, Romo R (2009). Neural codes for perceptual discrimination of acoustic flutter in the primate auditory cortex. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0904066106
- 17474: Karzon RG, Nicholas JG (1989). Syllabic pitch perception in 2- to 3-month-old infants. Perception & psychophysics. https://doi.org/10.3758/bf03208026
- 19136: Cai D, Han R, Liu M and others (2018). A Critical Role of Inhibition in Temporal Processing Maturation in the Primary Auditory Cortex. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhx057
- 25674: Schnitzler HU, Denzinger A (2011). Auditory fovea and Doppler shift compensation: adaptations for flutter detection in echolocating bats using CF-FM signals. Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-010-0569-6
- 37125: Hall JW, Grose JH (1990). Comodulation masking release and auditory grouping. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.399957
- 39592: Vavatzanidis NK, Murbe D, Friederici A and others (2015). The Basis for Language Acquisition: Congenitally Deaf Infants Discriminate Vowel Length in the First Months after Cochlear Implantation. Journal of cognitive neuroscience. https://doi.org/10.1162/jocn_a_00868
- 41340: Cheour M, Kushnerenko E, Ceponiene R and others (2002). Electric brain responses obtained from newborn infants to changes in duration in complex harmonic tones. Developmental neuropsychology. https://doi.org/10.1207/s15326942dn2202_3
- 41786: Niepel D, Krishna B, Siegel ER and others (2020). A pilot study: Auditory steady-state responses (ASSR) can be measured in human fetuses using fetal magnetoencephalography (fMEG). PloS one. https://doi.org/10.1371/journal.pone.0235310
- 46067: Draganova R, Schollbach A, Schleger F and others (2018). Fetal auditory evoked responses to onset of amplitude modulated sounds. A fetal magnetoencephalography (fMEG) study. Hearing research. https://doi.org/10.1016/j.heares.2018.03.005
- 47213: Kearsley RB (1973). The newborn's response to auditory stimulation: a demonstration of orienting and defensive behavior. Child development. https://doi.org/10.2307/1128016
- 49215: Caras ML, Sanes DH (2015). Sustained Perceptual Deficits from Transient Sensory Deprivation. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0837-15.2015
- 49451: Morrongiello BA, Trehub SE (1987). Age-related changes in auditory temporal perception. Journal of experimental child psychology. https://doi.org/10.1016/0022-0965(87)90043-9
- 50563: Chang EF, Bao S, Imaizumi K and others (2005). Development of spectral and temporal response selectivity in the auditory cortex. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0508239102
- 50728: Hartmann R, Shepherd RK, Heid S and others (1997). Response of the primary auditory cortex to electrical stimulation of the auditory nerve in the congenitally deaf white cat. Hearing research. https://doi.org/10.1016/s0378-5955(97)00114-7
- 50819: Smurzynski J, Houtsma AJ (1989). Auditory discrimination of tone-pulse onsets. Perception & psychophysics. https://doi.org/10.3758/bf03208025
- 52979: Ira J. Hirsh (1959). Auditory perception of temporal order. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1907782
- 53052: Peter A. Busby, Y. C. Tong, Graeme M. Clark (1992). Psychophysical studies using a multiple-electrode cochlear implant in patients who were deafened early in life. International Journal of Audiology. https://doi.org/10.3109/00206099209072905
- 57433: Collyer Y, Bench J, Wilson I (1974). Newborns' Responses to Auditory Stimuli Judged in Relation to Stimulus Onset and Offset. British Journal of Audiology. https://doi.org/10.3109/03005367409086945
- 57602: Edwards B, Viemeister N (1994). Frequency modulation versus amplitude modulation discrimination: Evidence for a second frequency modulation encoding mechanism. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.411440
- 58103: Viemeister N, Wakefield G (1991). Temporal integration and multiple looks. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.401953
- 58362: Johnsrude I, Penhune V, Zatorre R (2000). Functional specificity in the right human auditory cortex for perceiving pitch direction. Brain. https://doi.org/10.1093/brain/123.1.155
- 74021: Blumenthal T (1988). The Startle Response to Acoustic Stimuli Near Startle Threshold: Effects of Stimulus Rise and Fall Time, Duration, and Intensity. Psychophysiology. https://doi.org/10.1111/j.1469-8986.1988.tb01897.x

[141]: https://doi.org/10.3389/fncel.2019.00119
[220]: https://doi.org/10.1121/1.402757
[221]: https://doi.org/10.1523/jneurosci.21-18-07404.2001
[1402]: https://doi.org/10.7554/elife.58468
[1965]: https://doi.org/10.1152/jn.1997.77.5.2360
[2086]: https://doi.org/10.1523/jneurosci.5359-08.2009
[2095]: https://doi.org/10.1152/jn.1988.59.5.1524
[2377]: https://doi.org/10.3389/fnsys.2011.00074
[2450]: https://doi.org/10.1121/1.389812
[3889]: https://doi.org/10.1016/0165-3806(85)90138-5
[4764]: https://pubmed.ncbi.nlm.nih.gov/7269777/
[5676]: https://doi.org/10.1152/jn.2000.84.1.255
[5703]: https://doi.org/10.3389/fncir.2012.00054
[5734]: https://doi.org/10.1152/jn.00569.2011
[5742]: https://doi.org/10.1038/nature01796
[5802]: https://doi.org/10.1007/bf00194107
[5803]: https://doi.org/10.1073/pnas.0709504105
[5983]: https://doi.org/10.1016/j.brainres.2016.02.043
[6223]: https://doi.org/10.1016/j.neuroscience.2008.07.050
[6332]: https://doi.org/10.1093/cercor/bhz328
[6870]: https://doi.org/10.1007/s10162-020-00757-0
[6874]: https://doi.org/10.1073/pnas.2203748119
[6915]: https://doi.org/10.1152/jn.00587.2001
[7181]: https://doi.org/10.1016/j.heares.2025.109202
[7248]: https://doi.org/10.1523/jneurosci.2450-11.2011
[7275]: https://doi.org/10.1016/j.neuron.2011.06.028
[7797]: https://doi.org/10.1152/jn.00900.2004
[7877]: https://doi.org/10.1152/jn.1995.73.2.449
[7879]: https://doi.org/10.1152/jn.00741.2005
[8075]: https://doi.org/10.1152/jn.00395.2001
[8105]: https://doi.org/10.1152/jn.1999.82.3.1326
[9783]: https://doi.org/10.1113/jphysiol.1971.sp009564
[10265]: https://doi.org/10.1152/jn.00048.2023
[10281]: https://doi.org/10.1152/jn.00329.2024
[10777]: https://doi.org/10.1101/lm.6.4.347
[10784]: https://doi.org/10.1111/j.1460-9568.2006.04688.x
[11555]: https://doi.org/10.1121/1.4953998
[11746]: https://doi.org/10.1152/jn.1996.76.5.3503
[11946]: https://doi.org/10.1038/nn1888
[12028]: https://doi.org/10.3389/fncir.2015.00037
[12120]: https://doi.org/10.1016/j.cub.2014.05.031
[14305]: https://doi.org/10.1037//0735-7044.105.1.33
[14434]: https://doi.org/10.1152/jn.1997.77.5.2616
[14474]: https://doi.org/10.1016/s0378-5955(02)00578-6
[14490]: https://doi.org/10.1007/s003590050103
[14577]: https://doi.org/10.1523/jneurosci.23-07-03052.2003
[14668]: https://doi.org/10.1152/jn.1988.60.6.1799
[14683]: https://doi.org/10.1016/s0378-5955(99)00071-4
[14692]: https://doi.org/10.1016/0378-5955(93)90212-j
[14751]: https://doi.org/10.1152/jn.00021.2006
[14755]: https://doi.org/10.1152/jn.00294.2011
[14760]: https://doi.org/10.1523/jneurosci.5311-08.2009
[14764]: https://doi.org/10.1007/s10162-005-0022-7
[14770]: https://doi.org/10.1093/cercor/bhz262
[14780]: https://doi.org/10.1038/s41467-020-20590-6
[14783]: https://doi.org/10.1016/j.heares.2012.11.020
[14789]: https://doi.org/10.1523/jneurosci.2477-09.2009
[14798]: https://doi.org/10.1016/j.brainres.2009.10.053
[14802]: https://doi.org/10.1016/j.heares.2010.11.008
[14864]: https://doi.org/10.1152/jn.1994.71.2.768
[14908]: https://doi.org/10.1152/jn.00598.2009
[15016]: https://doi.org/10.1152/jn.2000.84.3.1475
[15020]: https://doi.org/10.1016/j.heares.2014.06.001
[15023]: https://doi.org/10.1152/jn.00253.2005
[15059]: https://doi.org/10.1113/jp288416
[15076]: https://doi.org/10.1016/j.neuron.2010.01.020
[15190]: https://doi.org/10.1016/j.celrep.2021.109003
[15242]: https://doi.org/10.1016/j.clinph.2007.04.003
[15290]: https://doi.org/10.1152/jn.2000.84.4.1790
[15298]: https://doi.org/10.1126/science.8171341
[15310]: https://doi.org/10.1523/jneurosci.5041-07.2008
[15311]: https://doi.org/10.1152/jn.01127.2003
[15417]: https://doi.org/10.1121/1.1912963
[15458]: https://doi.org/10.1007/s00359-004-0561-0
[15477]: https://doi.org/10.1016/s0926-6410(01)00093-3
[15507]: https://doi.org/10.2466/pms.1967.25.1.249
[15685]: https://doi.org/10.1121/1.383531
[15693]: https://doi.org/10.1121/1.5111757
[15696]: https://doi.org/10.1121/1.1288665
[15709]: https://doi.org/10.1097/aud.0000000000000162
[15739]: https://doi.org/10.1121/1.399729
[15849]: https://doi.org/10.1523/jneurosci.3851-06.2007
[15908]: https://doi.org/10.1121/1.391399
[15989]: https://doi.org/10.1016/s0378-5955(02)00285-x
[16649]: https://doi.org/10.1121/1.383220
[16652]: https://doi.org/10.1121/1.390808
[16797]: https://doi.org/10.1121/1.405552
[17143]: https://doi.org/10.1121/1.401777
[17410]: https://doi.org/10.1073/pnas.0904066106
[17474]: https://doi.org/10.3758/bf03208026
[19136]: https://doi.org/10.1093/cercor/bhx057
[25674]: https://doi.org/10.1007/s00359-010-0569-6
[37125]: https://doi.org/10.1121/1.399957
[39592]: https://doi.org/10.1162/jocn_a_00868
[41340]: https://doi.org/10.1207/s15326942dn2202_3
[41786]: https://doi.org/10.1371/journal.pone.0235310
[46067]: https://doi.org/10.1016/j.heares.2018.03.005
[47213]: https://doi.org/10.2307/1128016
[49215]: https://doi.org/10.1523/jneurosci.0837-15.2015
[49451]: https://doi.org/10.1016/0022-0965(87)90043-9
[50563]: https://doi.org/10.1073/pnas.0508239102
[50728]: https://doi.org/10.1016/s0378-5955(97)00114-7
[50819]: https://doi.org/10.3758/bf03208025
[52979]: https://doi.org/10.1121/1.1907782
[53052]: https://doi.org/10.3109/00206099209072905
[57433]: https://doi.org/10.3109/03005367409086945
[57602]: https://doi.org/10.1121/1.411440
[58103]: https://doi.org/10.1121/1.401953
[58362]: https://doi.org/10.1093/brain/123.1.155
[74021]: https://doi.org/10.1111/j.1469-8986.1988.tb01897.x
