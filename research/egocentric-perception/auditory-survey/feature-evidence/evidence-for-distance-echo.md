# Dossier: approach and distance; echoes

Two candidate extractors for the two-microphone robot, set against what the survey found in humans and animals.

Marks. Findings come from the survey's checked reports and keep their read depth: no mark = abstract only; [full text] = methods and results read; [summary] = read through an automated summarizing fetch. Grades (ESTABLISHED, SUPPORTED, DISPUTED, UNTESTED) are the reports'. Stations, from the ear upward: nerve, cochlear nucleus, superior olive, lemniscal nuclei, inferior colliculus (midbrain), medial geniculate (thalamus), cortex.

## 1. Approach and distance (candidate "approach")

### In humans and animals

Distance. Adult humans use four cues, none accurate; reports are compressed (ESTABLISHED). Level signals only a change: differences of up to 20 dB did not alter first reports of an unfamiliar noise, n=80 per experiment (Mershon and King 1975 [52933] [full text]). The share of reflected sound gives distance on first hearing, coarsely: the smallest noticeable change is 5-6 dB, more than a doubling of distance, n=6 (Zahorik 2002 [25151]). No station is recorded for level read as distance. Rabbit inferior colliculus firing follows distance only for amplitude-modulated noise in a reverberant room, because reflections flatten the modulation (Kim 2015 [14900]; SUPPORTED; level was held constant across distance and the sound went to one ear; rabbit cells only, though human listeners in the same study told distance under the same two conditions only). Use of reverberation by an animal is not in the library; outside it, Carolina wrens ("Auditory distance assessment of singing conspecifics in Carolina wrens: the role of reverberation and frequency-dependent attenuation", 1995, DOI 10.1016/0003-3472(95)80045-X; search summary only).

Rising level. A larger response to rising than to falling level is ESTABLISHED in adult humans (Neuhoff 2001 [62390]) and SUPPORTED in macaques (orienting and lateral belt cortex, for tones, not noise: Ghazanfar 2002 [25617]; Maier and Ghazanfar 2007 [11853]) and mice: 27 of 32 naive adults froze, then fled, to noise rising from 20 to 70 dB in 0.4 s, not to its reverse; silencing auditory cortex removed freezing, n=7; sustained-firing layer-5 cells drive striatum (freezing) and superior colliculus (flight) (Li 2021 [8847] [full text]). Those cells follow falling ramps too. A larger response to rising than to falling level is recorded in macaque lateral belt cortex [11853] and estimated at the human primary auditory region in adults and newborns [20322]; which station first shows it, and by what mechanism, is UNTESTED. Whether the bias concerns approach or only how loudness follows level is DISPUTED: it reverses at 50-70 dB, n=30 (Olsen and Stevens 2010 [25602]), and a loudness model predicts it (Kolarik 2026 [25540]).

### Does the robot's computation match

Corresponds. "No direct reading of distance" fits first reports ignoring level [52933]; a run of Level Deltas fits level as a cue to change only. Carrying movement as successive Direction values fits the midbrain, where preference for a direction of movement is explained by adaptation, not by a motion detector (McAlpine 2000 [9005]); DISPUTED for cortex. "The share that arrives by reflection" is the direct-to-reverberant cue.

Differs.
- No recorded cell compares level with its own value seconds earlier. The nearest recorded comparison with the recent past is adaptation: nerve and midbrain rate-level curves slide toward the prevailing level over an estimated 100-400 ms (Wen 2009 [1336] [full text]; Dean 2005 [53214]).
- The animal response is not a neutral signed difference: it favors rising over falling and tones over noise (monkeys, humans; one human study found no tone advantage, Kolarik 2026 [25540]), and depends on level range. In mice it was tested with a ramp far steeper than a walking approach gives: 125 dB per second [8847]. The infant ramps of 3-6 dB per second (Freiberg 2001 [62391]) are not steeper: a source walking at 1.4 m per second gives that at 2-4 m (arithmetic from 6 dB per halving of distance, not a measured value).
- "With nothing else changing" leaves out the outer ear's spectral change, which adults use (Baumgartner 2017 [20252]).
- The rabbit midbrain reads the reflected share from one ear's loss of modulation depth, which the candidate "flutter" measures, not from an energy ratio [14900].

### Before experience

- No experience of sound: UNTESTED. No animal reared in silence or noise, or deaf from before hearing onset, has been tested on distance or rising level.
- Newborn: sleeping human newborns of 0-4 days (months of hearing in the womb), n=71: larger cortical response to a 5-dB step up than to a step down (p=0.006, d=0.75), none found for a spectral cue (Ignatiadis 2024 [20322] [full text]). The spectral test had limited sensitivity: the newborns' ear filters were scaled from two head and ear measurements, not measured, and the authors write that the cue "cannot be entirely refuted". 104 newborns were recruited and 33 dropped for too few usable trials; all were in quiet sleep. The change took 10 ms: a step, not a gradual approach. Newborns hours old match visual size change to level change (Orioli 2018 [25613]).
- First shown at: 4-6 months, leaning back to rising, not falling, level, n=32 [62391]; 6 months, more reaching for a near sound in the dark even when level misleads, n=32 (Litovsky and Clifton 1992 [25165]). Younger ages not tested in either.
- Adults: compressed estimates. Naive adult mice respond on first exposure (with louder ramps of 90-100 dB: escape in 9 of 9 on the first trial, 4 of 9 on the second) [8847]. Naive means new to the stimulus; the mice had normal hearing experience.
- Experience shown to matter: none by deprivation of sound. The spectral cue was not found at birth (a test of limited sensitivity) and is present in adults; learning and maturation are not separated. Socially isolated rats told rising from falling less well (Wu 2021 [25580]), which is not deprivation of sound.

### Not covered

- Level difference between the ears within 1 m: human behavior; macaque ventral premotor cells; SUPPORTED (Brungart 1999 [25202]; Graziano 1999 [25172]).
- Distance from change of direction during own movement: human, behavior only, n=12; SUPPORTED (Genzel 2018 [25254] [full text]).
- Loss of high frequencies with distance: human, by comparison only; ESTABLISHED; no station (Coleman 1968 [25238]).
- Speed of movement: cat medial geniculate, 39% of neurons; SUPPORTED, one group (Altman 1981 [9987]).
- Echo delay as distance in bats: delay-tuned cells in midbrain, thalamus, cortex; ESTABLISHED (Suga 1978 [9787]). Doppler shift as approach: horseshoe bats, behavior (Yoshida 2024 [25611]).

### Weakest points

- The bias rests on one study each in newborns and mice and one laboratory in macaques; n is unknown for [62390], [11853], [14900].
- Recordings show a larger cortical response to rising level in macaques and humans, but not where or how it first arises: on mechanism, the comparison with the robot is with an absence.
- "Newborn" includes months of fetal hearing, and the stimulus was a step.
- Reverberation as distance in animals: one rabbit cell study; the wren work was not read.

## 2. Echoes: the first arrival decides (candidate "echo")

### In humans and animals

Extracted: yes; ESTABLISHED in adult humans. For clicks, a sound (lead) and its delayed copy (lag) fuse at delays of about 1-5 ms and the lead dominates direction from about 1 ms to 10 ms or more, n=6 (Litovsky and Shinn-Cunningham 2001 [25965]). An onset is required: 100-ms onsets still help, a 5-s onset gives nothing (Rakerd and Hartmann 1986 [25763]). Lead dominance in behavior is reported in six mammal species, four birds, a frog and three insects; not spontaneously in two bat species, n=7 (Schuchmann 2006 [25921]).

Station: no single site. Half recovery of the response to the lag lengthens upward: about 2 ms in nerve, cochlear nucleus and superior olive, 7 ms in inferior colliculus, 20 ms in cortex (Fitzpatrick 1999 [24905]; nerve and cochlear nucleus in cats, the higher stations in rabbits, according to a secondary review; the paper's methods were not read). Mechanism: the lead evokes inhibition that outlasts it. Gerbil dorsal lemniscal nucleus cells (inhibitory) are themselves inhibited for tens of ms after a sound (17.4 ms in the summary read, not confirmed against the paper; Pecka 2007 [7412] [summary]). That this shapes the colliculus response to the lag is that paper's model, not a recording. In rats, blocking excitation of that nucleus reduced inhibition in the opposite colliculus that otherwise lasted up to 20 ms (Kidd and Kelly 1996 [7503]; the abstract gives 20 ms, not 30). The midbrain correlate is ESTABLISHED; in awake cats its recovery matches the animals' echo threshold of 10-15 ms (Dent 2009 [10272] [summary]). Cats need cortex to use the lead at 7-16 ms (Cranford and Oberholtzer 1976 [10822]; SUPPORTED). Separately, onsets are weighted (ESTABLISHED): cat colliculus cells tuned to time differences carry direction best in the first 50 ms in reverberation (Devore 2009 [24813] [full text]); the rising part of each modulation cycle dominates in 78% of gerbil olive and 69% of guinea pig colliculus neurons (Dietz 2013 [2639]).

### Does the robot's computation match

Corresponds. Taking direction at the leading edge is the onset weighting that recordings show, and the robot's edge rule (6 dB within 40 ms) lies inside the range where onsets work.

Differs.
- Not a gate that shuts once: each later rise of the envelope, or a gap, reopens it [2639] (Stecker and Hafter 2002 [25772]).
- Not all-or-none: the lag response is reduced, never silenced (Fitzpatrick 1995 [1886]); below about 0.8 ms the heard place lies between the two; owls locate a lag that outlasts the lead (Nelson and Takahashi 2008 [24129] [full text]). Past the echo threshold the lag is a second sound with its own place.
- No single window length: 1-5 ms for fusion, 10 ms or more for dominance; in cats 7 ms for widely separated sources, 13-20 ms for close ones [10272]; about 25 ms at 6 months against 12 ms in adults (Morrongiello 1984 [24595]). It rises when the same pair repeats and collapses when the pair changes (Clifton and Freyman 1989 [25871] [full text]).
- Made by inhibition lasting up to about 20 ms (rat colliculus [7503]) and, on a model comparison rather than a recording, by adaptation before the two ears are compared [2639]; not by a timer started at an edge.
- Works across frequency: a low-frequency lead suppresses a high-frequency lag, n=3 (Shinn-Cunningham 1995 [25836]).

### Before experience

- No experience of sound: UNTESTED with acoustic sound. Rats deafened from day 8 to 20 and implanted as adults weight the first electrical pulse weakly (2.2 per ms against 8.2 in 4 hearing rats), but so do 4 rats deafened as adults (2.0), so early deafness is not isolated (Buck 2026 [25986] [full text]). The authors read the weak weighting in both groups as a sign that experience of echoes in the same mode of hearing is needed; the design cannot separate that from an effect of electrical stimulation itself. Congenitally deaf cats: cortical responses thought to relate to precedence were rare (Tillein 2010 [24259]).
- Near hearing onset: kitten colliculus cells suppress the lag at 8 days with adult delays, when kittens hear only very loud sound; behavior not tested (Litovsky 1998 [24965]).
- Newborn: human newborns (months of hearing in the womb) turn to a single source, not to a lead of 7 ms (Clifton 1981 [12691]): a real failure.
- First shown at: head turn to the lead at 4-5 months, in a cross-sectional study of 104 infants from 3 days to 7 months with a 5-ms lead (Muir 1989 [34678]). At 6 months infants turned to a 7-ms lead and at 2 months they did not, a weak test because 2-month-olds turned little even to single sources (Clifton 1984 [23407]). Thresholds at 7-10 months follow age from conception (Burnham 1993 [62420]).
- Adults: 5-12 ms for clicks; 9-31 h of practice did not remove it, n=8 (Litovsky 2000 [21960]).
- Experience shown to matter: none; the preterm comparison points to maturation. That the window length is an innate setting is UNTESTED, and a fixed length is contradicted by age and repetition.

### Not covered

- Build-up and breakdown with repetition: human, ferret, budgerigar; ESTABLISHED in behavior; station UNTESTED (Freyman 1991 [25780]).
- Adjustment to the room: ferret primary cortex (Ivanov 2022 [11725]) against no removal in rabbit colliculus (Barzelay 2023 [22358] [full text]); DISPUTED.
- The reverberant tail as separate from the source: human cortex, source decodable from 57 ms, room from 138 ms; SUPPORTED (Teng 2017 [39360]).
- One-ear echo suppression: mouse cochlear nucleus slices (Wickesberg and Oertel 1990 [7025]).
- Echo delay kept and used by bats and dolphins (section 1).

### Weakest points

- Infant behavior is one research lineage, head turning only.
- The kitten result is one laboratory, cells only.
- For clicks, interaction inside one cochlear filter may explain part of the midbrain suppression (Trahiotis and Hartung 2002 [24866]); for overlapping noise, owl cells treat a lag like any unrelated noise (Nelson and Takahashi 2010 [24125] [full text]). A dedicated echo mechanism is itself DISPUTED.
- No rearing study exists; the only deprivation data use electrical hearing.

## References

Numbers are this survey's library numbers.

- 1336: Wen B, Wang GI, Dean I and others (2009). Dynamic range adaptation to sound level statistics in the auditory nerve. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5610-08.2009
- 1886: Fitzpatrick DC, Kuwada S, Batra R and others (1995). Neural responses to simple simulated echoes in the auditory brain stem of the unanesthetized rabbit. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.74.6.2469
- 2639: Dietz M, Marquardt T, Salminen NH and others (2013). Emphasis of spatial cues in the temporal fine structure during the rising segments of amplitude-modulated sounds. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1309712110
- 7025: Wickesberg RE, Oertel D (1990). Delayed, frequency-specific inhibition in the cochlear nuclei of mice: a mechanism for monaural echo suppression. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.10-06-01762.1990
- 7412: Pecka M, Zahn TP, Saunier-Rebori B and others (2007). Inhibiting the inhibition: a neuronal network for sound localization in reverberant environments. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5335-06.2007
- 7503: Kidd SA, Kelly JB (1996). Contribution of the dorsal nucleus of the lateral lemniscus to binaural responses in the inferior colliculus of the rat: interaural time delays. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.16-22-07390.1996
- 8847: Li Z, Wei JX, Zhang GW and others (2021). Corticostriatal control of defense behavior in mice induced by auditory looming cues. Nature communications. https://doi.org/10.1038/s41467-021-21248-7
- 9005: McAlpine D, Jiang D, Shackleton TM and others (2000). Responses of neurons in the inferior colliculus to dynamic interaural phase cues: evidence for a mechanism of binaural adaptation. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.83.3.1356
- 9787: Suga N, O'Neill WE, Manabe T (1978). Cortical neurons sensitive to combinations of information-bearing elements of biosonar signals in the mustache bat. Science (New York, N.Y.). https://doi.org/10.1126/science.644320
- 9987: Al'tman IaA, Bekhterev NN, Kotelenko LM and others (1981). [Response of medial geniculate body responses to the velocity of simulated sound source movement in the cat]. [Reaktsii neironov vnutrennego kolenchatogo tela koshki na skorost' imitiruemogo dvizheniia istochnika zvuka.]. Fiziologicheskii zhurnal SSSR imeni I. M. Sechenova. https://pubmed.ncbi.nlm.nih.gov/7286301/
- 10272: Dent ML, Tollin DJ, Yin TC (2009). Influence of sound source location on the behavior and physiology of the precedence effect in cats. Journal of neurophysiology. https://doi.org/10.1152/jn.00129.2009
- 10822: Cranford JL, Oberholtzer M (1976). Role of neocortex in binaural hearing in the cat. II. The 'precedence effect' in sound localization. Brain research. https://doi.org/10.1016/0006-8993(76)90768-x
- 11725: Ivanov AZ, King AJ, Willmore BDB and others (2022). Cortical adaptation to sound reverberation. eLife. https://doi.org/10.7554/elife.75090
- 11853: Maier JX, Ghazanfar AA (2007). Looming biases in monkey auditory cortex. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0330-07.2007
- 12691: Clifton RK, Morrongiello BA, Kulig JW and others (1981). Newborns' orientation toward sound: possible implications for cortical development. Child development. https://doi.org/10.2307/1129084
- 14900: Kim DO, Zahorik P, Carney LH and others (2015). Auditory distance coding in rabbit midbrain neurons and human perception: monaural amplitude modulation depth as a cue. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3798-14.2015
- 20252: Baumgartner R, Reed DK, Toth B and others (2017). Asymmetries in behavioral and neural responses to spectral cues demonstrate the generality of auditory looming bias. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1703247114
- 20322: Ignatiadis K, Baier D, Barumerli R and others (2024). Cortical signatures of auditory looming bias show cue-specific adaptation between newborns and young adults. Communications psychology. https://doi.org/10.1038/s44271-024-00105-5
- 21960: Litovsky RY, Hawley ML, Fligor BJ and others (2000). Failure to unlearn the precedence effect. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1312361
- 22358: Barzelay O, David S, Delgutte B (2023). Effect of Reverberation on Neural Responses to Natural Speech in Rabbit Auditory Midbrain: No Evidence for a Neural Dereverberation Mechanism. eNeuro. https://doi.org/10.1523/eneuro.0447-22.2023
- 23407: Clifton RK, Morrongiello BA, Dowd JM (1984). A developmental look at an auditory illusion: the precedence effect. Developmental psychobiology. https://doi.org/10.1002/dev.420170509
- 24125: Nelson BS, Takahashi TT (2010). Spatial hearing in echoic environments: the role of the envelope in owls. Neuron. https://doi.org/10.1016/j.neuron.2010.07.014
- 24129: Nelson BS, Takahashi TT (2008). Independence of echo-threshold and echo-delay in the barn owl. PloS one. https://doi.org/10.1371/journal.pone.0003598
- 24259: Tillein J, Hubka P, Syed E and others (2010). Cortical representation of interaural time difference in congenital deafness. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhp222
- 24595: Morrongiello BA, Kulig JW, Clifton RK (1984). Developmental changes in auditory temporal perception. Child development. https://doi.org/10.2307/1129957
- 24813: Devore S, Ihlefeld A, Hancock K and others (2009). Accurate sound localization in reverberant environments is mediated by robust encoding of spatial cues in the auditory midbrain. Neuron. https://doi.org/10.1016/j.neuron.2009.02.018
- 24866: Trahiotis C, Hartung K (2002). Peripheral auditory processing, the precedence effect and responses of single units in the inferior colliculus. Hearing research. https://doi.org/10.1016/s0378-5955(02)00357-x
- 24905: Fitzpatrick DC, Kuwada S, Kim DO and others (1999). Responses of neurons to click-pairs as simulated echoes: auditory nerve to auditory cortex. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.428199
- 24965: Litovsky RY (1998). Physiological studies of the precedence effect in the inferior colliculus of the kitten. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.423072
- 25151: Zahorik P (2002). Direct-to-reverberant energy ratio sensitivity. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1506692
- 25165: Litovsky RY, Clifton RK (1992). Use of sound-pressure level in auditory distance discrimination by 6-month-old infants and adults. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.403949
- 25172: Graziano MS, Reiss LA, Gross CG (1999). A neuronal representation of the location of nearby sounds. Nature. https://doi.org/10.1038/17115
- 25202: Brungart DS, Durlach NI, Rabinowitz WM (1999). Auditory localization of nearby sources. II. Localization of a broadband source. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.427943
- 25238: Coleman PD (1968). Dual role of frequency spectrum in determination of auditory distance. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1911132
- 25254: Genzel D, Schutte M, Brimijoin WO and others (2018). Psychophysical evidence for auditory motion parallax. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1712058115
- 25540: Kolarik AJ, Koblitz A, Moore BCJ and others (2026). Asymmetries in human judgements of distance for approaching and receding sounds are predicted by a loudness model for time-varying sounds. Proceedings. Biological sciences. https://doi.org/10.1098/rspb.2026.0157
- 25580: Wu Z, Bao X, Liu L and others (2021). Looming Effects on Attentional Modulation of Prepulse Inhibition Paradigm. Frontiers in psychology. https://doi.org/10.3389/fpsyg.2021.740363
- 25602: Olsen KN, Stevens CJ (2010). Perceptual overestimation of rising intensity: is stimulus continuity necessary?. Perception. https://doi.org/10.1068/p6592
- 25611: Yoshida S, Hase K, Heim O and others (2024). Doppler detection triggers instantaneous escape behavior in scanning bats. iScience. https://doi.org/10.1016/j.isci.2024.109222
- 25613: Orioli G, Bremner AJ, Farroni T (2018). Multisensory perception of looming and receding objects in human newborns. Current biology : CB. https://doi.org/10.1016/j.cub.2018.10.004
- 25617: Ghazanfar AA, Neuhoff JG, Logothetis NK (2002). Auditory looming perception in rhesus monkeys. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.242469699
- 25763: Rakerd B, Hartmann WM (1986). Localization of sound in rooms, III: Onset and duration effects. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.394282
- 25772: Stecker GC, Hafter ER (2002). Temporal weighting in sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1497366
- 25780: Freyman RL, Clifton RK, Litovsky RY (1991). Dynamic processes in the precedence effect. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.401955
- 25836: Shinn-Cunningham BG, Zurek PM, Durlach NI and others (1995). Cross-frequency interactions in the precedence effect. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.413752
- 25871: Clifton RK, Freyman RL (1989). Effect of click rate and delay on breakdown of the precedence effect. Perception & psychophysics. https://doi.org/10.3758/bf03204973
- 25921: Schuchmann M, Hubner M, Wiegrebe L (2006). The absence of spatial echo suppression in the echolocating bats Megaderma lyra and Phyllostomus discolor. The Journal of experimental biology. https://doi.org/10.1242/jeb.01975
- 25965: Litovsky RY, Shinn-Cunningham BG (2001). Investigation of the relationship among three common measures of precedence: fusion, localization dominance, and discrimination suppression. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1328792
- 25986: Buck AN, Fleiner T, Rosskothen-Kuhl N and others (2026). When the First Pulse Fades: 75% Reduction in Precedence Effect in Cochlear Implanted Rats. Trends in hearing. https://doi.org/10.1177/23312165261441709
- 34678: Muir DW, Clifton RK, Clarkson MG (1989). The development of a human auditory localization response: a U-shaped function. Canadian journal of psychology. https://doi.org/10.1037/h0084220
- 39360: Teng S, Sommer VR, Pantazis D and others (2017). Hearing Scenes: A Neuromagnetic Signature of Auditory Source and Reverberant Space Separation. eNeuro. https://doi.org/10.1523/eneuro.0007-17.2017
- 52933: Mershon D, King L (1975). Intensity and reverberation as factors in the auditory perception of egocentric distance. Perception &amp; Psychophysics. https://doi.org/10.3758/bf03204113
- 53214: Dean I, Harper NS, McAlpine D (2005). Neural population coding of sound level adapts to stimulus statistics. Nature neuroscience. https://doi.org/10.1038/nn1541
- 62390: Neuhoff J (2001). An Adaptive Bias in the Perception of Looming Auditory Motion. Ecological Psychology. https://doi.org/10.1207/s15326969eco1302_2
- 62391: Freiberg K, Tually K, Crassini B (2001). Use of an auditory looming task to test infants' sensitivity to sound pressure level as an auditory distance cue. British Journal of Developmental Psychology. https://doi.org/10.1348/026151001165903
- 62420: Burnham D, Taplin J, Henderson-Smart D and others (1993). Maturation of precedence-effect thresholds: Full-term and preterm infants. Infant Behavior and Development. https://doi.org/10.1016/0163-6383(93)80018-4

[1336]: https://doi.org/10.1523/jneurosci.5610-08.2009
[1886]: https://doi.org/10.1152/jn.1995.74.6.2469
[2639]: https://doi.org/10.1073/pnas.1309712110
[7025]: https://doi.org/10.1523/jneurosci.10-06-01762.1990
[7412]: https://doi.org/10.1523/jneurosci.5335-06.2007
[7503]: https://doi.org/10.1523/jneurosci.16-22-07390.1996
[8847]: https://doi.org/10.1038/s41467-021-21248-7
[9005]: https://doi.org/10.1152/jn.2000.83.3.1356
[9787]: https://doi.org/10.1126/science.644320
[9987]: https://pubmed.ncbi.nlm.nih.gov/7286301/
[10272]: https://doi.org/10.1152/jn.00129.2009
[10822]: https://doi.org/10.1016/0006-8993(76)90768-x
[11725]: https://doi.org/10.7554/elife.75090
[11853]: https://doi.org/10.1523/jneurosci.0330-07.2007
[12691]: https://doi.org/10.2307/1129084
[14900]: https://doi.org/10.1523/jneurosci.3798-14.2015
[20252]: https://doi.org/10.1073/pnas.1703247114
[20322]: https://doi.org/10.1038/s44271-024-00105-5
[21960]: https://doi.org/10.1121/1.1312361
[22358]: https://doi.org/10.1523/eneuro.0447-22.2023
[23407]: https://doi.org/10.1002/dev.420170509
[24125]: https://doi.org/10.1016/j.neuron.2010.07.014
[24129]: https://doi.org/10.1371/journal.pone.0003598
[24259]: https://doi.org/10.1093/cercor/bhp222
[24595]: https://doi.org/10.2307/1129957
[24813]: https://doi.org/10.1016/j.neuron.2009.02.018
[24866]: https://doi.org/10.1016/s0378-5955(02)00357-x
[24905]: https://doi.org/10.1121/1.428199
[24965]: https://doi.org/10.1121/1.423072
[25151]: https://doi.org/10.1121/1.1506692
[25165]: https://doi.org/10.1121/1.403949
[25172]: https://doi.org/10.1038/17115
[25202]: https://doi.org/10.1121/1.427943
[25238]: https://doi.org/10.1121/1.1911132
[25254]: https://doi.org/10.1073/pnas.1712058115
[25540]: https://doi.org/10.1098/rspb.2026.0157
[25580]: https://doi.org/10.3389/fpsyg.2021.740363
[25602]: https://doi.org/10.1068/p6592
[25611]: https://doi.org/10.1016/j.isci.2024.109222
[25613]: https://doi.org/10.1016/j.cub.2018.10.004
[25617]: https://doi.org/10.1073/pnas.242469699
[25763]: https://doi.org/10.1121/1.394282
[25772]: https://doi.org/10.1121/1.1497366
[25780]: https://doi.org/10.1121/1.401955
[25836]: https://doi.org/10.1121/1.413752
[25871]: https://doi.org/10.3758/bf03204973
[25921]: https://doi.org/10.1242/jeb.01975
[25965]: https://doi.org/10.1121/1.1328792
[25986]: https://doi.org/10.1177/23312165261441709
[34678]: https://doi.org/10.1037/h0084220
[39360]: https://doi.org/10.1523/eneuro.0007-17.2017
[52933]: https://doi.org/10.3758/bf03204113
[53214]: https://doi.org/10.1038/nn1541
[62390]: https://doi.org/10.1207/s15326969eco1302_2
[62391]: https://doi.org/10.1348/026151001165903
[62420]: https://doi.org/10.1016/0163-6383(93)80018-4
