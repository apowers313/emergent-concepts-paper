# Dossier: time since the previous start, and agreement between the two microphones

For two added candidate extractors of a two-microphone robot, this file sets out what the hearing systems of humans and animals do, whether the robot's computation corresponds to it, and what is present before any experience of sound.

How to read it. Stations: IC = inferior colliculus (the midbrain station; called the torus in frogs and fish); A1 = primary auditory cortex; NL = nucleus laminaris (birds) and MSO = medial superior olive (mammals), the second brain station, where the timing of the two ears is first compared; ICx = the external nucleus of the owl's IC. ITD = the difference in arrival time at the two ears; ILD = the difference in level. "Correlation" = how alike the two ears' signals are, from 1 (identical) through 0 (unrelated) to -1 (inverted). Grades as in the survey reports: ESTABLISHED, SUPPORTED, DISPUTED, UNTESTED. Numbers and IDs come from the checked survey reports unless marked: (abs) = library abstract read for this dossier; (web) = read on the web for this dossier. Experience classes: (a) no experience of sound; (b) at hearing onset, newborn or newly hatched; (c) first shown at a stated age; (d) adult.

## 1. Time since the previous start (key: interval)

### 1.1 In humans and animals

Cells tuned to one spacing of pulses exist in frog and fish midbrain and in the cricket brain. In what was read, no cell in a hearing station reports the spacing of sounds tenths of a second apart. Outside the hearing stations, cells in macaque medial premotor cortex are tuned to the interval between the monkey's own taps ("Interval tuning in the primate medial premotor cortex as a general timing mechanism", 2013, PMID 23699519; web search summary only, interval values not confirmed).

- Frog IC "interval-counting" cells fire only after 2 to 14 pulses (median 5) at their own spacing (wild-caught leopard frogs, 63 cells, pulse rates mostly 30 to 90 per second, that is spacings of 11 to 33 ms) [28912]; in the most selective cells one spacing slightly too long or too short restarts the count [26251] (abs). Mechanism: inhibition plus excitation that grows over correct spacings [28911]. Cells ESTABLISHED (two species); mechanism SUPPORTED (one laboratory).
- Behavior: 20 female Cope's gray treefrogs approached a regular call in 100% of trials, 65% with the middle spacing doubled (50% tripled), 35% and 5% with every other one doubled or tripled (Kamath 2026 [28114]); a second group found the same preference in another species, the gray treefrog [29146] (abs). ESTABLISHED.
- Also tuned: a third of midbrain cells in a mormyrid fish, to click spacings of 5 to 40 ms [3000] (abs); a five-cell cricket circuit in which each pulse, delayed 43 ms, meets the next [28231]. SUPPORTED.
- Mammal A1 cells fire in step with clicks more than 21 ms apart (awake marmoset [6223]) or 40 ms (anesthetized cat [14948]); awake cat, 116 cells: 31 to 174 ms, best near 71 to 81 ms ("Neural mechanisms of interstimulus interval-dependent responses in the primary auditory cortex of awake cats", 2009, PMC2679037, web). ESTABLISHED. An omitted sound draws a response only when starts are under 150 ms apart [37455] [41956].
- Listeners detect a 6% change in one spacing, 3% over a run of six and 1.5% at best [40050] (abs); practice at 100 ms did not carry to 50, 200 or 500 ms [50384] (abs). Rats trained on even against uneven spacing carried it to new tempos [39902] (abs), and female mice approached intact over irregular song [40104] (abs): one study per species, SUPPORTED. Two macaques gave a larger scalp mismatch response with regular than with jittered timing; no behavior was tested [39804]. Starlings used absolute rate [39759].

### 1.2 Does the robot's computation match

Corresponds:
- Start to start: in frog IC cells that prefer slow rates, the spacing of starts governs, not the silent gap [14451] (abs). SUPPORTED.
- A kept copy of the previous start: the cricket's delayed pulse.

Differs:
- Code: animals have many cells, each answering one spacing, and frog cells answer only after several correct ones. The robot gives one number from one pair of starts.
- Range: tuned cells in frogs, fish and crickets cover about 5 to 45 ms; awake cat cortex cells lock to clicks up to a mean upper limit of 174 ms (SD 112 ms). For footfalls (0.3 to 1 s) there is behavior, scalp responses, motor-region activity [39745] and the premotor cells named in 1.1; a hearing-station cell is UNTESTED.
- Absolute or relative: frog cells and starlings use absolute spacing; listeners and rats recognize even spacing at new tempos [39902].
- "Same kind": treefrog approach fell with interleaved same-frequency pulses and recovered with a remote-frequency captor [29134]; listeners detect uneven spacing worse when clicks alternate between the ears [40122] (abs). The robot leaves this open.

### 1.3 Before experience

(a) No experience of sound: UNTESTED for spacing. Nearest: in cats deafened as newborns (neomycin from the day after birth for 16 to 25 days; the paper counts them as having no auditory experience [14936]), cortex cells fire to each implant pulse up to 4 to 7 per second [15020] [14936] (ESTABLISHED). Deafness lowers the rate they follow: best rate median 6 against 12 pulses per second after more than 3 years [14936]; a smaller, significant drop in the fastest rate followed after 7 to 13 months [15020] (abs). Firing at each pulse is not a report of the spacing. Calls withheld, other sound present: muted mallard embryos select the maternal 4 notes per second [45785]; frogs kept their call preferences, pulse rate not measured ("Female preferences are not altered by early acoustic experience in the neotropical frog Physalaemus pustulosus", 2012, DOI 10.1670/11-196); song-naive fruit flies answered 35 and 75 ms equally [28470]. Frog counting cells: wild-caught adults only.

(b) Newborn or hearing onset: sleeping human newborns (months of hearing in the womb) respond to a change of rate [41794]; preterm infants at 30 to 34 weeks to a tone 250 ms early [40198]. SUPPORTED. Mouse cochlear nucleus recovers in 408 ms at day 12, 99 ms at day 30 [141]. Chicks of 3 days show no preference for even spacing [40571].

(c) First shown at: 2 and 4 months, a 15% faster tempo discriminated at 600 ms spacing, not at 100, 300 or 1,500 ms, and no slower tempo [76927] (web, numbers secondhand from a later paper; the abstract itself gives none); 5 to 7 months, 2:1 and 3:2 ratios, not 7:4 [39807].

(d) Adult: 1.5 to 6%.

SHOWN to matter: continuous-noise rearing keeps rat cortex slow at following repeated sounds, reversibly [50563] [14532] (ESTABLISHED); ducklings keep the narrow rate preference only after hearing calls at 4 notes per second [30913] (SUPPORTED); own-species song gave fruit flies their selectivity [28470], contradicted by the same laboratory's preprint [75253].

### 1.4 Weakest points

- No cell stating the time between two starts at 0.2 to 2 s has been recorded; at the robot's scale the evidence is behavior and scalp responses.
- Tuned cells: frogs, one fish, one cricket species, one laboratory per mechanism, and several spacings needed.
- Nothing was tested without experience of sound.
- Start-to-start against gap: one frog study; DISPUTED in human stream segregation [36312] [36419].
- The value depends on which earlier sound is "the previous one", a separate grouping process.
- The numbers for [76927] are secondhand from a later paper; the awake-cat study gives no animal count.

## 2. Agreement between the two microphones (key: agreement)

### 2.1 In humans and animals

How alike the two ears' signals are is carried by the cells that carry ITD, as the depth of their tuning. No dedicated cell class is known [21429].

- Source: owl NL cells behave as cross-correlators (6 cells and a fitted model) [22365]; firing of NL output fibers follows correlation, and the ITD curve is flat at 0 and inverted at -1 [7713] (abs). SUPPORTED. Mammal MSO: not recorded with varied correlation in what was read; inferred from cat input fibers [21436] (abs).
- Midbrain: of 144 cat IC cells 85% are ITD-sensitive, none with unrelated noises at the two ears [21841]; guinea pig IC curves at partial correlation lie in between (48 cells) [9019]; in unanesthetized rabbits, cells below the IC, in the IC and in cortex change rate with correlation, most steeply near 1 [21442] (abs). ESTABLISHED.
- Human cortex: activity grows with correlation in lateral Heschl's gyrus [11356] (abs).
- Behavior: owls localize until correlation is very low, then fail [21453]; their ITD threshold rises exponentially as correlation falls [7806] (abs). Listeners detect a drop from 1 of 0.004 to 0.04 and need 0.35 to 0.7 from 0 [22077] [60584]; a tone that lowers correlation is 8 to 20 dB easier to detect [22134]; in rooms ITD discrimination falls with coherence and ILD gains weight [22060] (abs). ESTABLISHED. Heard width grows as correlation falls [22138] (secondhand); cells UNTESTED.
- Whether correlation is the quantity used: DISPUTED. ITD jitter raised thresholds, ILD jitter of equal effect on correlation did not [22048]; rabbit IC rates did follow correlation (r = 0.61 to 0.83) [21444].
- Use as a sign of several sources, wind or reflections: UNTESTED.

### 2.2 Does the robot's computation match

Corresponds:
- It is the same comparison as the time difference; the value is the height of its peak.
- Per channel, then pooled: owl ICx pools bands, and peaks misaligned across frequency explain much of the decline [21453].
- Wave below 1,200 Hz, loudness outline above: people lose waveform ITD above 1,400 Hz and discriminate envelope correlation at 4 kHz [22049] (abs).
- Normalizing: detection data fit a normalized correlation after half-wave rectification [22095] (abs; a fit to behavior).

Differs:
- No cell reports similarity alone: at a fixed delay a cell's rate changes in a graded way with correlation, from -1 to +1 (owl [7713], guinea pig [8990], rabbit [21442]; all abs), but the same rate also changes with delay, so similarity shows as the depth of modulation across cells with different best delays. The best guinea pig IC cells need a change of 0.1, three times listeners' thresholds [8990] (abs).
- Scale: listeners are 10 to 100 times more sensitive near 1 than near 0.
- Weighting: a mid-frequency band counts most [22060]; the robot weights by power.
- Time: cat IC cells follow correlation changes ten times faster than listeners detect [21440].

### 2.3 Before experience

(a) No experience of sound: correlation sensitivity UNTESTED. Its substrate exists: ITD-tuned IC cells in congenitally deaf cats driven through implants, 48% against 84 to 86%, more broadly tuned [21838]; also fewer in rabbits deafened as newborns [21814] (abs); but as many as in hearing rats in rats deafened as newborns (84.8% against 82.5% of sites) [21821] (abs); a smaller share of inhibitory endings on MSO cell bodies in deaf cats [21710] (abs). ESTABLISHED present, DISPUTED how normal. People born deaf show weak or no ITD sensitivity with two implants [51841].

(b) Hearing onset or newborn: not tested. Proxies: gerbil MSO cells ITD-tuned 3 days after onset [21693]; chick coincidence window 3.9 ms in embryos, 1.4 ms at 2 to 7 days [21663].

(c) First shown at: binaural unmasking for a 500 Hz tone at 6 to 8 months, reported as comparing favorably with adults [60907] (abs, a meeting abstract); at 7 to 10 months, smaller than in older children and adults [22196] (abs); for a speech sound, smaller in infants than in adults [21068] (abs). Younger not tested. Not mature at 6.7 years [23482].

(d) Adult: 0.004 to 0.04. With implants, 11 children with early deafness and mixed histories had 6.3 dB of unmasking against 9.9 dB in hearing children, unrelated to ITD sensitivity ("Binaural release from masking with single- and multi-electrode stimulation in children with cochlear implants", 2016, PMC5392083, web); 11 adults deafened after learning language needed a correlation change of about 0.5 ("Sensitivity to interaural envelope correlation changes in bilateral cochlear-implant users", 2015, PMC4304956, web).

SHOWN to matter: of 31 children tested at 6.7 years, the quarter with the most middle-ear fluid (more than about half of their first 5 years) had about 6 dB (40%) less unmasking than the rest [23482]; in a different group of 26 with at least 5 recorded ear infections before age 5, unmasking was reduced at 6 to 12 years and normal at 12 to 18 [22266] (abs) (graded ESTABLISHED in the survey report; against it, 82 children showed no difference [22161]). Ferrets plugged as adults lose and regain unmasking [22495], and noise-reared gerbils kept juvenile ITD tuning [7431] (both SUPPORTED).

### 2.4 Weakest points

- Direct cell evidence is owl NL (6 cells and a model); the mammal source is inferred.
- Whether the brain uses correlation is DISPUTED [22048].
- Cell data: anesthetized adults, noise over earphones. Two real sources, wind and reflections untested; IC studies of reverberation disagree [21383] [22356].
- Section 2.3 rests on proxies (ITD tuning, unmasking).
- Single cells are three times worse than listeners in guinea pig [8990] but match them in rabbit [21442].
- Implant data: electric, envelope-only hearing.

## References

Numbers are this survey's library numbers.

- 141: Muller MK, Jovanovic S, Keine C and others (2019). Functional Development of Principal Neurons in the Anteroventral Cochlear Nucleus Extends Beyond Hearing Onset. Frontiers in cellular neuroscience. https://doi.org/10.3389/fncel.2019.00119
- 3000: Crawford JD (1997). Feature-detecting auditory neurons in the brain of a sound-producing fish. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/s003590050061
- 6223: Wang X, Lu T, Bendor D and others (2008). Neural coding of temporal information in auditory thalamus and cortex. Neuroscience. https://doi.org/10.1016/j.neuroscience.2008.07.050
- 7431: Seidl AH, Grothe B (2005). Development of sound localization mechanisms in the mongolian gerbil is shaped by early acoustic experience. Journal of neurophysiology. https://doi.org/10.1152/jn.01143.2004
- 7713: Albeck Y, Konishi M (1995). Responses of neurons in the auditory pathway of the barn owl to partially correlated binaural signals. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.74.4.1689
- 7806: Fischer BJ, Shadron K, Keller CH and others (2025). Neural Responses Underlying Interaural Time Difference Discrimination as a Function of Sensory Reliability in the Barn Owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1145-25.2025
- 8990: Shackleton TM, Arnott RH, Palmer AR (2005). Sensitivity to interaural correlation of single neurons in the inferior colliculus of guinea pigs. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-005-0005-8
- 9019: Palmer AR, Jiang D, McAlpine D (1999). Desynchronizing responses to correlated noise: A mechanism for binaural masking level differences at the inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.81.2.722
- 11356: Budd TW, Hall DA, Goncalves MS and others (2003). Binaural specialisation in human auditory cortex: an fMRI investigation of interaural correlation sensitivity. NeuroImage. https://doi.org/10.1016/j.neuroimage.2003.07.026
- 14451: Edwards CJ, Alder TB, Rose GJ (2005). Pulse rise time but not duty cycle affects the temporal selectivity of neurons in the anuran midbrain that prefer slow AM rates. Journal of neurophysiology. https://doi.org/10.1152/jn.00797.2004
- 14532: Sun W, Tang L, Allman BL (2011). Environmental noise affects auditory temporal processing development and NMDA-2B receptor expression in auditory cortex. Behavioural brain research. https://doi.org/10.1016/j.bbr.2010.11.028
- 14936: Vollmer M, Beitel RE (2011). Behavioral training restores temporal processing in auditory cortex of long-deaf cats. Journal of neurophysiology. https://doi.org/10.1152/jn.00565.2011
- 14948: Lu T, Wang X (2000). Temporal discharge patterns evoked by rapid sequences of wide- and narrowband clicks in the primary auditory cortex of cat. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.84.1.236
- 15020: Fallon JB, Shepherd RK, Nayagam DA and others (2014). Effects of deafness and cochlear implant use on temporal response characteristics in cat primary auditory cortex. Hearing research. https://doi.org/10.1016/j.heares.2014.06.001
- 21068: Nozza RJ, Wagner EF, Crandell MA (1988). Binaural release from masking for a speech sound in infants, preschoolers, and adults. Journal of speech and hearing research. https://doi.org/10.1044/jshr.3102.212
- 21383: Devore S, Delgutte B (2010). Effects of reverberation on the directional sensitivity of auditory neurons across the tonotopic axis: influences of interaural time and level differences. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5517-09.2010
- 21429: Caird D, Pillmann F, Klinke R (1989). Responses of single cells in the cat inferior colliculus to binaural masking level difference signals. Hearing research. https://doi.org/10.1016/0378-5955(89)90055-5
- 21436: Franken TP, Bremen P, Joris PX (2014). Coincidence detection in the medial superior olive: mechanistic implications of an analysis of input spiking patterns. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2014.00042
- 21440: Joris PX, van de Sande B, Recio-Spinoso A and others (2006). Auditory midbrain and nerve responses to sinusoidal variations in interaural correlation. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2285-05.2006
- 21442: Coffey CS, Ebert CS, Marshall AF and others (2006). Detection of interaural correlation by neurons in the superior olivary complex, inferior colliculus and auditory cortex of the unanesthetized rabbit. Hearing research. https://doi.org/10.1016/j.heares.2006.06.005
- 21444: Fan L, Henry KS, Carney LH (2022). Responses to dichotic tone-in-noise stimuli in the inferior colliculus. Frontiers in neuroscience. https://doi.org/10.3389/fnins.2022.997656
- 21453: Saberi K, Takahashi Y, Konishi M and others (1998). Effects of interaural decorrelation on neural and behavioral detection of spatial cues. Neuron. https://doi.org/10.1016/s0896-6273(00)80595-4
- 21663: Kuba H, Koyano K, Ohmori H (2002). Development of membrane conductance improves coincidence detection in the nucleus laminaris of the chicken. The Journal of physiology. https://doi.org/10.1113/jphysiol.2001.013365
- 21693: Sierksma MC, Borst JGG (2024). Developmental fine-tuning of medial superior olive neurons mitigates their predisposition to contralateral sound sources. PLoS biology. https://doi.org/10.1371/journal.pbio.3002586
- 21710: Tirko NN, Ryugo DK (2012). Synaptic plasticity in the medial superior olive of hearing, deaf, and cochlear-implanted cats. The Journal of comparative neurology. https://doi.org/10.1002/cne.23038
- 21814: Chung Y, Buechel BD, Sunwoo W and others (2019). Neural ITD Sensitivity and Temporal Coding with Cochlear Implants in an Animal Model of Early-Onset Deafness. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-018-00708-w
- 21821: Buck AN, Rosskothen-Kuhl N, Schnupp JW (2021). Sensitivity to interaural time differences in the inferior colliculus of cochlear implanted rats with or without hearing experience. Hearing research. https://doi.org/10.1016/j.heares.2021.108305
- 21838: Hancock KE, Noel V, Ryugo DK and others (2010). Neural coding of interaural time differences with bilateral cochlear implants: effects of congenital deafness. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3213-10.2010
- 21841: Yin TC, Chan JC, Carney LH (1987). Effects of interaural time delays of noise stimuli on low-frequency cells in the cat's inferior colliculus. III. Evidence for cross-correlation. Journal of neurophysiology. https://doi.org/10.1152/jn.1987.58.3.562
- 22048: van der Heijden M, Joris PX (2010). Interaural correlation fails to account for detection in a classic binaural task: dynamic ITDs dominate N0Spi detection. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-009-0185-8
- 22049: Bernstein LR, Trahiotis C (1992). Discrimination of interaural envelope correlation and its relation to binaural unmasking at high frequencies. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402773
- 22060: Rakerd B, Hartmann WM (2010). Localization of sound in rooms. V. Binaural coherence and human sensitivity to interaural time differences in noise. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.3493447
- 22077: Gabriel KJ, Colburn HS (1981). Interaural correlation discrimination: i. bandwidth and level dependence. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.385821
- 22095: Bernstein LR, Trahiotis C (1996). The normalized correlation: accounting for binaural detection across center frequency. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.417237
- 22134: Grantham DW, Wightman FL (1979). Detectability of a pulsed tone in the presence of a masker with time-varying interaural correlation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.382915
- 22138: Blauert J, Lindemann W (1986). Spatial mapping of intracranial auditory events for various degrees of interaural coherence. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.393471
- 22161: Graydon K, Rance G, Dowell R and others (2017). Consequences of Early Conductive Hearing Loss on Long-Term Binaural Processing. Ear and hearing. https://doi.org/10.1097/aud.0000000000000431
- 22196: Hutchings ME, Meyer SE, Moore DR (1992). Binaural masking level differences in infants with and without otitis media with effusion. Hearing research. https://doi.org/10.1016/0378-5955(92)90075-x
- 22266: Hogan SC, Meyer SE, Moore DR (1996). Binaural unmasking returns to normal in teenagers who had otitis media in infancy. Audiology & neuro-otology. https://doi.org/10.1159/000259189
- 22356: Kuwada S, Bishop B, Kim DO (2014). Azimuth and envelope coding in the inferior colliculus of the unanesthetized rabbit: effect of reverberation and distance. Journal of neurophysiology. https://doi.org/10.1152/jn.00826.2013
- 22365: Fischer BJ, Christianson GB, Pena JL (2008). Cross-correlation in the auditory coincidence detectors of owls. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1969-08.2008
- 22495: Moore DR, Hine JE, Jiang ZD and others (1999). Conductive hearing loss produces a reversible binaural hearing impairment. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.19-19-08704.1999
- 23482: Hogan SC, Moore DR (2003). Impaired binaural hearing in children produced by a threshold level of middle ear disease. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-002-3007-9
- 26251: Edwards CJ, Alder TB, Rose GJ (2002). Auditory midbrain neurons that count. Nature neuroscience. https://doi.org/10.1038/nn916
- 28114: Kamath VG, Mukhopadhyay A, Alluri RK and others (2026). Evidence that interval-counting neurons play a critical role in call recognition by Cope's gray treefrogs. Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-025-01783-0
- 28231: Schoneich S, Kostarakos K, Hedwig B (2015). An auditory feature detection circuit for sound pattern recognition. Science advances. https://doi.org/10.1126/sciadv.1500325
- 28470: Li X, Ishimoto H, Kamikouchi A (2018). Auditory experience controls the maturation of song discrimination and sexual response in Drosophila. eLife. https://doi.org/10.7554/elife.34348
- 28911: Edwards CJ, Leary CJ, Rose GJ (2007). Counting on inhibition and rate-dependent excitation in the auditory system. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2816-07.2007
- 28912: Alluri RK, Rose GJ, McDowell J and others (2024). How auditory neurons count temporal intervals and decode information. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2404157121
- 29134: Kalra L, Bee M (2025). Auditory streaming and rhythmic masking release in Cope's gray treefrog. The Journal of the Acoustical Society of America. https://doi.org/10.1121/10.0036251
- 29146: Schwartz JJ, Huth K, Hunce R and others (2010). Effect of anomalous pulse timing on call discrimination by females of the gray treefrog (Hyla versicolor): behavioral correlates of neurobiology. The Journal of experimental biology. https://doi.org/10.1242/jeb.043372
- 30913: Gottlieb G (1978). Development of species identification in ducklings: IV. Change in species-specific perception caused by auditory deprivation. Journal of comparative and physiological psychology. https://doi.org/10.1037/h0077473
- 36312: Bregman AS, Ahad PA, Crum PA and others (2000). Effects of time intervals and tone durations on auditory stream segregation. Perception & psychophysics. https://doi.org/10.3758/bf03212114
- 36419: Dannenbring GL, Bregman AS (1976). Effect of silence between tones on auditory stream segregation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.380925
- 37455: Yabe H, Tervaniemi M, Reinikainen K and others (1997). Temporal window of integration revealed by MMN to sound omission. Neuroreport. https://doi.org/10.1097/00001756-199705260-00035
- 39745: Gordon CL, Cobb PR, Balasubramaniam R (2018). Recruitment of the motor system during music listening: An ALE meta-analysis of fMRI data. PloS one. https://doi.org/10.1371/journal.pone.0207213
- 39759: Samuels B, Grahn J, Henry MJ and others (2021). European starlings (sturnus vulgaris) discriminate rhythms by rate, not temporal patterns. The Journal of the Acoustical Society of America. https://doi.org/10.1121/10.0004215
- 39804: Honing H, Bouwer FL, Prado L and others (2018). Rhesus Monkeys (Macaca mulatta) Sense Isochrony in Rhythm, but Not the Beat: Additional Support for the Gradual Audiomotor Evolution Hypothesis. Frontiers in neuroscience. https://doi.org/10.3389/fnins.2018.00475
- 39807: Hannon EE, Soley G, Levine RS (2011). Constraints on infants' musical rhythm perception: effects of interval ratio complexity and enculturation. Developmental science. https://doi.org/10.1111/j.1467-7687.2011.01036.x
- 39902: Celma-Miralles A, Toro JM (2020). Discrimination of temporal regularity in rats (Rattus norvegicus) and humans (Homo sapiens). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/com0000202
- 40050: Drake C, Botte MC (1993). Tempo sensitivity in auditory sequences: evidence for a multiple-look model. Perception & psychophysics. https://doi.org/10.3758/bf03205262
- 40104: Perrodin C, Verzat C, Bendor D (2023). Courtship behaviour reveals temporal regularity is a critical social cue in mouse communication. eLife. https://doi.org/10.7554/elife.86464
- 40122: ten Hoopen G, Boelaarts L, Gruisen A and others (1994). The detection of anisochrony in monaural and interaural sound sequences. Perception & psychophysics. https://doi.org/10.3758/bf03211694
- 40198: Edalati M, Mahmoudzadeh M, Ghostine G and others (2022). Preterm neonates distinguish rhythm violation through a hierarchy of cortical processing. Developmental cognitive neuroscience. https://doi.org/10.1016/j.dcn.2022.101168
- 40571: De Tommaso M, Kaplan G, Chiandetti C and others (2019). Naive 3-day-old domestic chicks (Gallus gallus) are attracted to discrete acoustic patterns characterizing natural vocalizations. Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/com0000132
- 41794: Haden GP, Honing H, Torok M and others (2015). Detecting the temporal structure of sound sequences in newborn infants. International journal of psychophysiology : official journal of the International Organization of Psychophysiology. https://doi.org/10.1016/j.ijpsycho.2015.02.024
- 41956: Lao-Rodriguez AB, Przewrocki K, Perez-Gonzalez D and others (2023). Neuronal responses to omitted tones in the auditory brain: A neuronal correlate for predictive coding. Science advances. https://doi.org/10.1126/sciadv.abq8657
- 45785: Gottlieb G (1980). Development of species identification in ducklings: VI. Specific embryonic experience required to maintain species-typical perception in ducklings. Journal of comparative and physiological psychology. https://doi.org/10.1037/h0077691
- 50384: Wright BA, Buonomano DV, Mahncke HW and others (1997). Learning and generalization of auditory temporal-interval discrimination in humans. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.17-10-03956.1997
- 50563: Chang EF, Bao S, Imaizumi K and others (2005). Development of spectral and temporal response selectivity in the auditory cortex. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0508239102
- 51841: Litovsky RY, Jones GL, Agrawal S and others (2010). Effect of age at onset of deafness on binaural sensitivity in electric hearing in humans. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.3257546
- 60584: Pollack I, Trittipoe W (1959). Binaural Listening and Interaural Noise Cross Correlation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1907852
- 60907: Nozza R (1985). Masking level difference in infants. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2022681
- 75253: Li X, Kruszelnicki J, Chiba Y and others (2020). Auditory experience prevents loss of the innate song preference as a selective cue in Drosophila. bioRxiv (Cold Spring Harbor Laboratory). https://doi.org/10.1101/2020.07.16.205443
- 76927: Baruch C, Drake C (1997). Tempo discrimination in infants. Infant Behavior and Development. https://doi.org/10.1016/s0163-6383(97)90049-7

[141]: https://doi.org/10.3389/fncel.2019.00119
[3000]: https://doi.org/10.1007/s003590050061
[6223]: https://doi.org/10.1016/j.neuroscience.2008.07.050
[7431]: https://doi.org/10.1152/jn.01143.2004
[7713]: https://doi.org/10.1152/jn.1995.74.4.1689
[7806]: https://doi.org/10.1523/jneurosci.1145-25.2025
[8990]: https://doi.org/10.1007/s10162-005-0005-8
[9019]: https://doi.org/10.1152/jn.1999.81.2.722
[11356]: https://doi.org/10.1016/j.neuroimage.2003.07.026
[14451]: https://doi.org/10.1152/jn.00797.2004
[14532]: https://doi.org/10.1016/j.bbr.2010.11.028
[14936]: https://doi.org/10.1152/jn.00565.2011
[14948]: https://doi.org/10.1152/jn.2000.84.1.236
[15020]: https://doi.org/10.1016/j.heares.2014.06.001
[21068]: https://doi.org/10.1044/jshr.3102.212
[21383]: https://doi.org/10.1523/jneurosci.5517-09.2010
[21429]: https://doi.org/10.1016/0378-5955(89)90055-5
[21436]: https://doi.org/10.3389/fncir.2014.00042
[21440]: https://doi.org/10.1523/jneurosci.2285-05.2006
[21442]: https://doi.org/10.1016/j.heares.2006.06.005
[21444]: https://doi.org/10.3389/fnins.2022.997656
[21453]: https://doi.org/10.1016/s0896-6273(00)80595-4
[21663]: https://doi.org/10.1113/jphysiol.2001.013365
[21693]: https://doi.org/10.1371/journal.pbio.3002586
[21710]: https://doi.org/10.1002/cne.23038
[21814]: https://doi.org/10.1007/s10162-018-00708-w
[21821]: https://doi.org/10.1016/j.heares.2021.108305
[21838]: https://doi.org/10.1523/jneurosci.3213-10.2010
[21841]: https://doi.org/10.1152/jn.1987.58.3.562
[22048]: https://doi.org/10.1007/s10162-009-0185-8
[22049]: https://doi.org/10.1121/1.402773
[22060]: https://doi.org/10.1121/1.3493447
[22077]: https://doi.org/10.1121/1.385821
[22095]: https://doi.org/10.1121/1.417237
[22134]: https://doi.org/10.1121/1.382915
[22138]: https://doi.org/10.1121/1.393471
[22161]: https://doi.org/10.1097/aud.0000000000000431
[22196]: https://doi.org/10.1016/0378-5955(92)90075-x
[22266]: https://doi.org/10.1159/000259189
[22356]: https://doi.org/10.1152/jn.00826.2013
[22365]: https://doi.org/10.1523/jneurosci.1969-08.2008
[22495]: https://doi.org/10.1523/jneurosci.19-19-08704.1999
[23482]: https://doi.org/10.1007/s10162-002-3007-9
[26251]: https://doi.org/10.1038/nn916
[28114]: https://doi.org/10.1007/s00359-025-01783-0
[28231]: https://doi.org/10.1126/sciadv.1500325
[28470]: https://doi.org/10.7554/elife.34348
[28911]: https://doi.org/10.1523/jneurosci.2816-07.2007
[28912]: https://doi.org/10.1073/pnas.2404157121
[29134]: https://doi.org/10.1121/10.0036251
[29146]: https://doi.org/10.1242/jeb.043372
[30913]: https://doi.org/10.1037/h0077473
[36312]: https://doi.org/10.3758/bf03212114
[36419]: https://doi.org/10.1121/1.380925
[37455]: https://doi.org/10.1097/00001756-199705260-00035
[39745]: https://doi.org/10.1371/journal.pone.0207213
[39759]: https://doi.org/10.1121/10.0004215
[39804]: https://doi.org/10.3389/fnins.2018.00475
[39807]: https://doi.org/10.1111/j.1467-7687.2011.01036.x
[39902]: https://doi.org/10.1037/com0000202
[40050]: https://doi.org/10.3758/bf03205262
[40104]: https://doi.org/10.7554/elife.86464
[40122]: https://doi.org/10.3758/bf03211694
[40198]: https://doi.org/10.1016/j.dcn.2022.101168
[40571]: https://doi.org/10.1037/com0000132
[41794]: https://doi.org/10.1016/j.ijpsycho.2015.02.024
[41956]: https://doi.org/10.1126/sciadv.abq8657
[45785]: https://doi.org/10.1037/h0077691
[50384]: https://doi.org/10.1523/jneurosci.17-10-03956.1997
[50563]: https://doi.org/10.1073/pnas.0508239102
[51841]: https://doi.org/10.1121/1.3257546
[60584]: https://doi.org/10.1121/1.1907852
[60907]: https://doi.org/10.1121/1.2022681
[75253]: https://doi.org/10.1101/2020.07.16.205443
[76927]: https://doi.org/10.1016/s0163-6383(97)90049-7
