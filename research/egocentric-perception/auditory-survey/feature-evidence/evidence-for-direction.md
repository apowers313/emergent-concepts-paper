# Dossier: time difference, level difference and direction

For three candidate extractors of a two-microphone robot, this file sets out what the hearing systems of humans and animals do, whether the robot's computation corresponds to it, and what is present before any experience of sound.

How to read it. "us" means microseconds. ITD is the difference in arrival time of a sound at the two ears; ILD is the difference in level. Stations: NL = nucleus laminaris (birds, alligator); MSO and LSO = medial and lateral superior olive (mammals). NL, MSO and LSO are the second brain station and the first that compares the ears. MNTB = the inhibitory relay into LSO; IC = inferior colliculus (midbrain); ICx = its external nucleus in the owl; SC = superior colliculus (optic tectum in birds), the midbrain structure that turns eyes and head; A1 = primary auditory cortex. Grades as in the survey reports: ESTABLISHED, SUPPORTED, DISPUTED, UNTESTED. Numbers and IDs are taken from the checked survey reports unless marked: (abs) = abstract read for this dossier, (web) = known from a web summary only. Experience classes: (a) no experience of sound, (b) at hearing onset, newborn or newly hatched, (c) first shown at a stated age, (d) adult.

## 1. Time difference between the two microphones (key: timediff)

### 1.1 In humans and animals

Extracted: yes, at the second brain station. Cells that receive excitation locked to the sound wave from both ears fire most when the two inputs coincide: owl NL [21678], alligator NL [21699], gerbil MSO [21717], cat MSO [21621] (abs). ESTABLISHED. They behave as cross-correlators (owl NL) [22365].

Delays. Owl axons add 160 us across NL, laid out as a map [21678]; the chicken has a map along each frequency band, unclear below 400 Hz [21671] (abs); 39 cat MSO cells pooled across animals gave evidence for a map along the front-to-back axis [21621] (abs); gerbil MSO cells recorded and labeled one at a time showed no change of best delay along that axis [53212]. The source of the mammal delay, and whether mammals read a map or the balance of two broad channels: DISPUTED [21834] [22386].

Across frequency. Owl ICx cells pool bands so that only the delay common to all survives [21827] [21818] (abs). SUPPORTED.

Behavior. Owl head turns follow ITD [22299] (abs). Humans detect about 10 us [52932], but with pure tones not above about 1,400 Hz [21980], where only the ITD of the envelope is detected [22585]. Cell recordings in humans: UNTESTED.

### 1.2 Does the robot's computation match

The robot slides one microphone's signal against the other in each channel, adds the agreements over the unit's channels, and takes the best shift.

Corresponds:
- Comparison within one frequency channel: the two inputs of an NL or MSO cell are matched in frequency.
- Delayed copies: the owl and chicken scheme, a row of cells each with its own delay. Delays of the needed length (to 350 us) exist: 160 us per side in owl NL [21678]; 93% of cat MSO peaks lie between 0 and 400 us [21621] (abs).
- Adding over channels and keeping the common peak: owl ICx. Human lateralization of noise bands favors delays consistent across frequency (behavior, read through a model) [22531] (abs).
- Pooling only channels that started together: listeners leave a later-starting component out of a complex tone's lateralization [37300] (abs). SUPPORTED.

Differs:
- Input. Animals compare spike trains locked to the wave. For ITD that fails above about 1.4 kHz in humans (9 kHz in owls); above it mammals compare envelopes and onsets, in LSO [21625]. The robot's waveform comparison in high channels has a counterpart only in the owl.
- Read-out. "Take the peak" is the bird scheme. In gerbil MSO 43 to 82% of best delays lie outside the head's range [21717] [21647], so the slopes of broad curves may carry the value. DISPUTED.
- Grain. Owl ICx tuning is 51 us wide [21326]; nothing is spaced at 2 us.
- Order. Animals compare in every channel all the time, before any grouping.

### 1.3 Before experience

(a) No experience. Tuned cells exist under electrical stimulation through implants in adults: 48% of IC cells in congenitally deaf cats against 84 to 86%, more broadly tuned [21838]; 91% of IC sites in neonatally deafened rats [51391], whose deafening may have been incomplete [45893]. Five such rats reached about 55 us after training (hearing rats 41.5) [51391]; people whose deafness began before speech show weak or no ITD sensitivity (0 of 3 adults; the abstract does not say they were deaf at birth) [51841]. ESTABLISHED that tuning exists; DISPUTED how normal it is.

(b) Onset or newborn. The first days of hearing in an animal that starts hearing after birth: UNTESTED. Chick NL 3 to 7 days after hatching, over a week after hearing began in the egg: tuned units (Nishino 2008, PMID 18614685) (web). Human newborns, with months of hearing: cortical response to an ITD change (68 newborns) [23441].

(c) First shown. Kitten IC day 12; gerbil MSO at P15, three days after onset (95 of 106 cells tuned across P15 to 28; younger not tested) [21693]. Human behavior: 50 to 75 us at 16 to 28 weeks (one laboratory) [21987].

(d) Adult: about 10 us in humans.

Experience SHOWN to matter: gerbils kept in noise from all sides just after onset kept juvenile tuning and unpruned inhibition [7431] [22380], yet localized normally [22479]; an ear insert from about day 14 shifted the owl NL map on its own side [21624]. Correlated with age only: the narrowing coincidence window (chick) [21663], the drift of gerbil best delays, the infant thresholds.

### 1.4 Not covered

- ITD of envelopes and onsets at high frequency: LSO, IC; cat, gerbil, rat, rabbit; SUPPORTED [21300] [21625] [22585].
- Similarity of the two ears' signals: IC, owl optic tectum; cat, guinea pig, owl; ESTABLISHED for cells [21841] [9019].
- Rarity of an ITD value: owl optic tectum and forebrain gaze field; SUPPORTED [7730] [24151].
- Change of ITD over time (moving source): midbrain; guinea pig, cat, rabbit, owl; DISPUTED [21330].

### 1.5 Weakest points

- The robot follows the bird scheme; the mammal read-out is unsettled.
- All evidence without experience uses electrical stimulation in adults; the rat deafening is in doubt; people deaf from early life fail.
- The first days of hearing are untested; infant thresholds come from one laboratory; the chick study is known from a web summary.

## 2. Level difference between the two microphones (key: leveldiff)

### 2.1 In humans and animals

Extracted: yes, at the second brain station. LSO principal cells in cat, gerbil, bat and rat are excited by the ear on their own side and inhibited, through the MNTB, by the opposite ear at the same frequency [22699] [22634] [21328] [21310]; the rat evidence is 10 cells in a study that also recorded 96 chinchilla cells [21342] (abs). ESTABLISHED. The owl does the same in a nucleus of the lateral lemniscus [24144].

Later stations change the code. Ferret IC cells re-center on the recent mean: a 15 dB shift in mean ILD moved thresholds by close to 15 dB (144 units), and human midline judgments moved the same way [21329]. SUPPORTED.

Behavior. Humans detect 0.5 dB at best [52932]. Barn owls read ILD as elevation, though overall ILD explained only part of the variance in elevation [24103] (abs). Horses do not use ILD (5 animals) [21801] (abs). The mammal SC map rests on ILD and spectral cues (ferret, mouse) [21368] [21578].

Before any nerve cell. In lizards and frogs sound reaches both faces of each eardrum, so the eardrum itself is directional by up to 30 to 34 dB; 117 gecko nerve fibers copy it [28161] [285]. ESTABLISHED for the eardrum; lizard behavior UNTESTED.

### 2.2 Does the robot's computation match

The robot takes the power of the unit's cells at the right microphone over the same at the left, in dB. Its microphones are directional and aimed apart, so the value is the same in every channel.

Corresponds:
- Subtracting one ear's drive from the other's, matched in frequency, is close to a ratio in dB, since firing rate grows roughly with level in dB. This is an interpretation; no recording tests it.
- Human ILD thresholds do not change with overall level (stated in [21347] (abs)); nor does the robot's ratio.
- A difference made by the receivers and not by a head: the coupled eardrums of lizards and frogs.

Differs:
- Animals keep one value per frequency channel, not one per unit. With a head the ILD grows with frequency; the owl reads ILD at 5 to 8 kHz as elevation [7719].
- The cells are not level-invariant: curves shifted with overall level in 75% of LSO cells [21347] (abs); over 90% of 204 cat A1 cells depend jointly on ILD and overall level [2099].
- The value is not absolute: the midbrain measures ILD against the mean and spread of the last few hundred milliseconds [21329].
- Level and timing are mixed: a louder sound arrives earlier, so LSO cells also carry onset ITD; advancing the inhibition moved the ILD cutoff of bat LSO cells by 9 dB [21310] [21625].

### 2.3 Before experience

(a) No experience. The circuit is refined before sound: each rat LSO cell loses 55 to 75% of its MNTB inputs and the rest strengthen 12- to 14-fold [21867] [21889]. This needs the bursts the ear produces on its own: mice with shortened bursts keep 21 inputs per cell instead of 10 [46137]; in deaf mice the map of inputs stays unrefined [7129]. LSO responses in a never-hearing animal: UNTESTED. Behavior, with implants: neonatally deafened rats reached thresholds of a few dB after training [51843] (abs); all 11 implanted adults, including those whose deafness began before speech, were sensitive to ILD [51841]; 21 of 30 adolescents followed ILD within 2 months of a second implant [51773]. ESTABLISHED that ILD is usable without earlier hearing through both ears. None of these is a clean case of no experience of sound: the adolescents had heard for years through one implant, and the rat deafening may have been incomplete [45893].

(b) Onset or newborn. Gerbil LSO "at the onset of hearing" (exact days not in the abstract): ILD-sensitive, with smaller dynamic range and shallower slopes than adult [21328] (abs). Kitten IC: ILD curves from day 5 to 8 [1924]. Human newborns: cortical response to an ILD change (68) [23441].

(c) First shown. Kitten curves adult-like at day 8 in one study [1924], irregular until day 28 in another [21361]. Human looking time changes with ILD at 16 weeks, not at 8 [23525] (abs). Infant thresholds: UNTESTED.

(d) Adult: 0.5 dB in humans.

Experience SHOWN to matter: balance between the ears. Closing one ear canal from day 10 abolished the inhibition from the same-side ear in rat IC; closing both did not [61042]. Guinea pigs plugged in one ear from birth had poorer ILD thresholds in IC (2.6 against 3.9 to 4.9 dB); 4 plugged as adults were unaffected [22491]. Ferrets reared with a 45 dB plug shifted ILD tuning in A1 by 10 and 20 dB [23564].

### 2.4 Not covered

- Spectral notch made by the outer ear (elevation, front against back): nerve, dorsal cochlear nucleus, IC; cat; SUPPORTED [7089] [5952].
- ILD relative to the recent range: IC; ferret, human; SUPPORTED [21329].
- Pairs of ear levels: A1; cat; SUPPORTED [2099].
- Which ear drives a site: IC, A1; ferret, gerbil, cat; ESTABLISHED [2041] [22527].

### 2.5 Weakest points

- No LSO recording in a never-hearing animal; "at onset" rests on one gerbil study.
- Use without experience is shown only with implants, and in rats only after training.
- "Subtraction of rates equals a ratio in dB" is an interpretation; LSO cells shift with overall level.

## 3. Direction (key: direction)

### 3.1 In humans and animals

Extracted: yes, by combining cues in the midbrain. Barn owl: the subthreshold responses of ICx cells to pairs of ITD and ILD fit a product of the two inputs better than a sum (intracellular recordings, one laboratory; SUPPORTED) [53375] [21326]; the cells pool frequency bands and form a map that projects point to point to the optic tectum, where best ITD follows the visual field at 2.5 us per degree [23691]. The map is ESTABLISHED for the owl. Owl head turns follow ITD in azimuth and ILD in elevation [22299] [24103] (abs).

Mammals. The deep SC holds an azimuth map in anesthetized guinea pig, cat and ferret and in awake mice (ESTABLISHED); awake macaques show almost none (DISPUTED) [23832]. Holding ITD fixed changes nothing in ferret and mouse; the map rests on ILD and spectral cues [21368] [21578]. SUPPORTED. Cortex has no point-to-point map: fields span 116 to over 180 degrees [11777] [3047]. ESTABLISHED.

Behavior. With low frequencies present, human judgments follow ITD [53263] (abs). Cooling one SC abolishes a cat's orienting to the other side [24527]. Front against back comes from the outer ear's filtering (ESTABLISHED: human, cat, chinchilla); turning the head during the sound removes nearly all remaining confusions in humans [67718] [63129]. ESTABLISHED.

### 3.2 Does the robot's computation match

The robot takes the angle whose sine is the time difference times the speed of sound over the microphone spacing. Front and back give the same value; turning the head tells them apart; a shift shared by all sounds is read as own movement.

Corresponds:
- Azimuth from ITD alone: the owl [22299] (abs), and human listeners with low frequencies [53263].
- Direction held relative to the head: 72 of 91 ferret A1 units [11728].
- Head turns for front against back: human listeners [67718] [34754].

Differs:
- No fixed formula. The mapping is tuned by experience: owls reared with prisms shift ITD tuning by about 20 degrees if begun by 21 days [24119]; the chinchilla's largest ITD grows from 160 to 280 us in 6 weeks [23585]; adult ferrets and humans relearn after a plug or ear molds [24229] [21465]. The alternative in the candidate entry, to keep the two differences and learn what they mean, is what animals do.
- Mammal midbrain maps use ILD and spectral cues, not ITD.
- Animals settle front against back mainly by outer-ear filtering; small natural head movements add little [67725].
- Own movement. Listeners take head motion from the balance organs (fitted weight 0.85), the neck and the motor command, and set the change in ITD against it [24641]. That study did not test whether sounds alone signal a turn. Two results say sounds contribute: a rotating sound field often makes listeners in darkness feel that they turn (Lackner 1977, abstract) (web), and an earth-fixed sound source lowered the threshold for detecting one's own slow rotation, from 2.00 to 0.39 degrees per second at 0.1 Hz [25352] (abs). SUPPORTED.

### 3.3 Before experience

(a) No experience. The wiring is ordered before hearing: the owl's ICx-to-tectum projection at hatching, 4 days before the first brainstem response to sound [7942] [22294]; the ferret's input to SC at birth, 4 weeks before hearing [23859]. SUPPORTED. Spatial tuning or localization in an animal that never heard: UNTESTED. Stand-ins: guinea pigs in noise from birth form no map (PMID 12106287); owls in masking noise have broader tuning [22492]; noise-reared gerbils localize normally [22479].

(b) Onset or newborn. Rat pups turn the head to noise at P14, not at P11 (P12 and P13 not tested), and to a 16 kHz tone from P12, about the day hearing starts [23366] (abs). Human newborns, with months of hearing, turn slowly to the correct side [47134] [23450]. Two monkeys hours after birth, also with months of hearing: an ordered SC map, fields 203% of adult size [24473].

(c) First shown. Orderly SC map: guinea pig day 31 to 32, ferret P48 to 62 (P32 to 39 failed), rat P27 to 29 [23831] [21908] [23819]. Human smallest detectable angle: 12 to 19 degrees at 6 months, 4 at 18 months, adult-like near 5 years [52901] [52940]. A head turn for front against back: not tested before 8 years.

(d) Adult: about 1 degree in humans, 3 in owls, over 25 in gerbils and horses [22413].

Experience SHOWN to matter: sound that has a direction (noise rearing, above); sight (prism-reared owls [24119]; dark-reared guinea pigs form no map [23844]); balanced ears (owls adjust to a plug fitted before 8 weeks [23705]; ferrets plugged from onset localize with the plug in and out [11817]); practice in adults [24229]. Not needed: sight for telling two directions apart (blind humans, lid-sutured ferrets) [24563] [24038].

### 3.4 Not covered

- Elevation: owl ICx (ILD at 5 to 8 kHz), mammal SC, human cortex (spectral shape); ESTABLISHED [7719] [21504] [23947].
- Direction relative to the eyes: monkey IC and SC, cat SC; ESTABLISHED, partial [33643] [24512].
- Agreement of heard and seen direction: tectum, SC; owl, ferret; ESTABLISHED [23812] [23834].
- Direction relative to the room: a minority of ferret A1 cells; SUPPORTED [11728].
- Distance from the change of direction during own movement: human behavior; SUPPORTED [25254].

### 3.5 Weakest points

- Only in the owl is azimuth from ITD shown from cell to behavior, by one lineage of laboratories.
- Mammal SC maps come from anesthetized animals near threshold.
- No animal reared in silence has been tested; newborn results are not results before experience.
- The self-rotation illusion is known here from an abstract only.

## Sources not in the survey library

- Nishino E and others. Sound-intensity-dependent compensation for the small interaural time difference cue for sound source localization. 2008. J Neurosci 28:7153. PMID 18614685. Web summary of the open full text.
- Lackner JR. Induction of illusory self-rotation and nystagmus by a rotating sound-field. 1977. Aviat Space Environ Med 48(2):129-131. Abstract as returned by search. A secondary account of a review (Valjamae 2009, DOI 10.1016/j.brainresrev.2009.07.001) puts the share of participants who feel the illusion at about 25 to 75%; not verified.
- The maturation of the superior collicular map of auditory space in the guinea pig is disrupted by developmental auditory deprivation. 1990. PMID 12106287. As cited in the survey report on space maps.

## References

Numbers are this survey's library numbers.

- 285: Christensen-Dalsgaard J, Kuokkanen P, Matthews JE and others (2021). Strongly directional responses to tones and conspecific calls in the auditory nerve of the Tokay gecko, Gekko gecko. Journal of neurophysiology. https://doi.org/10.1152/jn.00576.2020
- 1924: Blatchley BJ, Brugge JF (1990). Sensitivity to binaural intensity and phase difference cues in kitten inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.1990.64.2.582
- 2041: McAlpine D, Martin RL, Mossop JE and others (1997). Response properties of neurons in the inferior colliculus of the monaurally deafened ferret to acoustic stimulation of the intact ear. Journal of neurophysiology. https://doi.org/10.1152/jn.1997.78.2.767
- 2099: Semple MN, Kitzes LM (1993). Binaural processing of sound pressure level in cat primary auditory cortex: evidence for a representation based on absolute levels rather than interaural level differences. Journal of neurophysiology. https://doi.org/10.1152/jn.1993.69.2.449
- 3047: Middlebrooks JC, Xu L, Eddins AC and others (1998). Codes for sound-source location in nontonotopic auditory cortex. Journal of neurophysiology. https://doi.org/10.1152/jn.1998.80.2.863
- 5952: Chase SM, Young ED (2005). Limited segregation of different types of sound localization information among classes of units in the inferior colliculus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0915-05.2005
- 7089: Reiss LA, Young ED (2005). Spectral edge sensitivity in neural circuits of the dorsal cochlear nucleus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.4963-04.2005
- 7129: Muller NIC, Sonntag M, Maraslioglu A and others (2019). Topographic map refinement and synaptic strengthening of a sound localization circuit require spontaneous peripheral activity. The Journal of physiology. https://doi.org/10.1113/jp277757
- 7431: Seidl AH, Grothe B (2005). Development of sound localization mechanisms in the mongolian gerbil is shaped by early acoustic experience. Journal of neurophysiology. https://doi.org/10.1152/jn.01143.2004
- 7719: Volman SF, Konishi M (1990). Comparative physiology of sound localization in four species of owls. Brain, behavior and evolution. https://doi.org/10.1159/000115307
- 7730: Reches A, Gutfreund Y (2008). Stimulus-specific adaptations in the gaze control system of the barn owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3785-07.2008
- 7942: Nieder B, Wagner H, Luksch H (2003). Development of output connections from the inferior colliculus to the optic tectum in barn owls. The Journal of comparative neurology. https://doi.org/10.1002/cne.10827
- 9019: Palmer AR, Jiang D, McAlpine D (1999). Desynchronizing responses to correlated noise: A mechanism for binaural masking level differences at the inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.81.2.722
- 11728: Town SM, Brimijoin WO, Bizley JK (2017). Egocentric and allocentric representations in auditory cortex. PLoS biology. https://doi.org/10.1371/journal.pbio.2001878
- 11777: Wood KC, Town SM, Bizley JK (2019). Neurons in primary auditory cortex represent sound source location in a cue-invariant manner. Nature communications. https://doi.org/10.1038/s41467-019-10868-9
- 11817: Keating P, Dahmen JC, King AJ (2013). Context-specific reweighting of auditory spatial cues following altered experience during development. Current biology : CB. https://doi.org/10.1016/j.cub.2013.05.045
- 21300: Joris PX, Yin TC (1995). Envelope coding in the lateral superior olive. I. Sensitivity to interaural time differences. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.73.3.1043
- 21310: Park TJ, Grothe B, Pollak GD and others (1996). Neural delays shape selectivity to interaural intensity differences in the lateral superior olive. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.16-20-06554.1996
- 21326: Pena JL, Konishi M (2002). From postsynaptic potentials to spikes in the genesis of auditory spatial receptive fields. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.22-13-05652.2002
- 21328: Sanes DH, Rubel EW (1988). The ontogeny of inhibition and excitation in the gerbil lateral superior olive. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.08-02-00682.1988
- 21329: Dahmen JC, Keating P, Nodal FR and others (2010). Adaptation to stimulus statistics in the perception and neural representation of auditory space. Neuron. https://doi.org/10.1016/j.neuron.2010.05.018
- 21330: Wagner H, Takahashi T (1992). Influence of temporal cues on acoustic motion-direction sensitivity of auditory neurons in the owl. Journal of neurophysiology. https://doi.org/10.1152/jn.1992.68.6.2063
- 21342: Finlayson PG, Caspary DM (1991). Low-frequency neurons in the lateral superior olive exhibit phase-sensitive binaural inhibition. Journal of neurophysiology. https://doi.org/10.1152/jn.1991.65.3.598
- 21347: Tsai JJ, Koka K, Tollin DJ (2010). Varying overall sound intensity to the two ears impacts interaural level difference discrimination thresholds by single neurons in the lateral superior olive. Journal of neurophysiology. https://doi.org/10.1152/jn.00911.2009
- 21361: Moore DR, Irvine DR (1981). Development of responses to acoustic interaural intensity differences in the car inferior colliculus. Experimental brain research. https://doi.org/10.1007/bf00238887
- 21368: Campbell RA, Doubell TP, Nodal FR and others (2006). Interaural timing cues do not contribute to the map of space in the ferret superior colliculus: a virtual acoustic space study. Journal of neurophysiology. https://doi.org/10.1152/jn.00827.2005
- 21465: Hofman PM, Van Riswick JG, Van Opstal AJ (1998). Relearning sound localization with new ears. Nature neuroscience. https://doi.org/10.1038/1633
- 21504: Parsons CH, Lanyon RG, Schnupp JW and others (1999). Effects of altering spectral cues in infancy on horizontal and vertical sound localization by adult ferrets. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.82.5.2294
- 21578: Ito S, Si Y, Feldheim DA and others (2020). Spectral cues are necessary to encode azimuthal auditory space in the mouse superior colliculus. Nature communications. https://doi.org/10.1038/s41467-020-14897-7
- 21621: Yin TC, Chan JC (1990). Interaural time sensitivity in medial superior olive of cat. Journal of neurophysiology. https://doi.org/10.1152/jn.1990.64.2.465
- 21624: Carr CE, Wang T, Kraemer I and others (2024). Experience-Dependent Plasticity in Nucleus Laminaris of the Barn Owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0940-23.2023
- 21625: Franken TP, Bondy BJ, Haimes DB and others (2021). Glycinergic axonal inhibition subserves acute spatial sensitivity to sudden increases in sound intensity. eLife. https://doi.org/10.7554/elife.62183
- 21647: Pecka M, Brand A, Behrend O and others (2008). Interaural time difference processing in the mammalian medial superior olive: the role of glycinergic inhibition. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1660-08.2008
- 21663: Kuba H, Koyano K, Ohmori H (2002). Development of membrane conductance improves coincidence detection in the nucleus laminaris of the chicken. The Journal of physiology. https://doi.org/10.1113/jphysiol.2001.013365
- 21671: Koppl C, Carr CE (2008). Maps of interaural time difference in the chicken's brainstem nucleus laminaris. Biological cybernetics. https://doi.org/10.1007/s00422-008-0220-6
- 21678: Carr CE, Konishi M (1990). A circuit for detection of interaural time differences in the brain stem of the barn owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.10-10-03227.1990
- 21693: Sierksma MC, Borst JGG (2024). Developmental fine-tuning of medial superior olive neurons mitigates their predisposition to contralateral sound sources. PLoS biology. https://doi.org/10.1371/journal.pbio.3002586
- 21699: Carr CE, Soares D, Smolders J and others (2009). Detection of interaural time differences in the alligator. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.6154-08.2009
- 21717: van der Heijden M, Lorteije JA, Plauska A and others (2013). Directional hearing by linear summation of binaural inputs at the medial superior olive. Neuron. https://doi.org/10.1016/j.neuron.2013.04.028
- 21801: Heffner RS, Heffner HE (1986). Localization of tones by horses: use of binaural cues and the role of the superior olivary complex. Behavioral neuroscience. https://doi.org/10.1037//0735-7044.100.1.93
- 21818: Mazer JA (1998). How the owl resolves auditory coding ambiguity. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.95.18.10932
- 21827: Takahashi T, Konishi M (1986). Selectivity for interaural time difference in the owl's midbrain. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.06-12-03413.1986
- 21834: McAlpine D, Jiang D, Palmer AR (2001). A neural code for low-frequency sound localization in mammals. Nature neuroscience. https://doi.org/10.1038/86049
- 21838: Hancock KE, Noel V, Ryugo DK and others (2010). Neural coding of interaural time differences with bilateral cochlear implants: effects of congenital deafness. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3213-10.2010
- 21841: Yin TC, Chan JC, Carney LH (1987). Effects of interaural time delays of noise stimuli on low-frequency cells in the cat's inferior colliculus. III. Evidence for cross-correlation. Journal of neurophysiology. https://doi.org/10.1152/jn.1987.58.3.562
- 21867: Kim G, Kandler K (2003). Elimination and strengthening of glycinergic/GABAergic connections during tonotopic map formation. Nature neuroscience. https://doi.org/10.1038/nn1015
- 21889: Kim G, Kandler K (2010). Synaptic changes underlying the strengthening of GABA/glycinergic connections in the developing lateral superior olive. Neuroscience. https://doi.org/10.1016/j.neuroscience.2010.09.054
- 21908: Campbell RA, King AJ, Nodal FR and others (2008). Virtual adult ears reveal the roles of acoustical factors and experience in auditory space map development. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0545-08.2008
- 21980: Hartmann WM, Dunai L, Qu T (2013). Interaural time difference thresholds as a function of frequency. Advances in experimental medicine and biology. https://doi.org/10.1007/978-1-4614-1590-9_27
- 21987: Ashmead DH, Davis DL, Whalen T and others (1991). Sound localization and sensitivity to interaural time differences in human infants. Child development. https://doi.org/10.2307/1130802
- 22294: Kraemer A, Baxter C, Hendrix A and others (2017). Development of auditory sensitivity in the barn owl. Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-017-1197-1
- 22299: Poganiatz I, Nelken I, Wagner H (2001). Sound-localization experiments with barn owls in virtual space: influence of interaural time difference on head-turning behavior. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s101620010039
- 22365: Fischer BJ, Christianson GB, Pena JL (2008). Cross-correlation in the auditory coincidence detectors of owls. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1969-08.2008
- 22380: Kapfer C, Seidl AH, Schweizer H and others (2002). Experience-dependent refinement of inhibitory inputs to auditory coincidence-detector neurons. Nature neuroscience. https://doi.org/10.1038/nn810
- 22386: Ilhan B, Kurt S, Ungan P (2023). Auditory cortical responses to abrupt lateralization shifts do not reflect the activity of hemifield-specific units involved in opponent coding of auditory space. Neuropsychologia. https://doi.org/10.1016/j.neuropsychologia.2023.108629
- 22413: Heffner RS (1997). Comparative study of sound localization and its anatomical correlates in mammals. Acta oto-laryngologica. Supplementum. https://doi.org/10.3109/00016489709126144
- 22479: Maier JK, Kindermann T, Grothe B and others (2008). Effects of omni-directional noise-exposure during hearing onset and age on auditory spatial resolution in the Mongolian gerbil (Meriones unguiculatus) -- a behavioral approach. Brain research. https://doi.org/10.1016/j.brainres.2008.01.083
- 22491: Anbuhl KL, Ferber AT, Brown AD and others (2025). Developmental auditory deprivation in one ear impairs brainstem binaural processing and reduces spatial hearing acuity. PLoS biology. https://doi.org/10.1371/journal.pbio.3003337
- 22492: Efrati A, Gutfreund Y (2011). Early life exposure to noise alters the representation of auditory localization cues in the auditory space map of the barn owl. Journal of neurophysiology. https://doi.org/10.1152/jn.00078.2011
- 22527: Tillein J, Hubka P, Kral A (2016). Monaural Congenital Deafness Affects Aural Dominance and Degrades Binaural Processing. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhv351
- 22531: Trahiotis C, Stern RM (1989). Lateralization of bands of noise: effects of bandwidth and differences of interaural time and phase. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.398743
- 22585: McFadden D, Pasanen EG (1976). Lateralization of high frequencies based on interaural time differences. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.380913
- 22634: Moore MJ, Caspary DM (1983). Strychnine blocks binaural inhibition in lateral superior olivary neurons. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.03-01-00237.1983
- 22699: Boudreau JC, Tsuchitani C (1968). Binaural interaction in the cat superior olive S segment. Journal of neurophysiology. https://doi.org/10.1152/jn.1968.31.3.442
- 23366: Kelly JB, Judge PW, Fraser IH (1987). Development of the auditory orientation response in the albino rat (Rattus norvegicus). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/0735-7036.101.1.60
- 23441: Nemeth R, Haden GP, Torok M and others (2015). Processing of Horizontal Sound Localization Cues in Newborn Infants. Ear and hearing. https://doi.org/10.1097/aud.0000000000000160
- 23450: Morrongiello BA, Fenwick KD, Hillier L and others (1994). Sound localization in newborn human infants. Developmental psychobiology. https://doi.org/10.1002/dev.420270805
- 23525: Bundy RS (1980). Discrimination of sound localization cues in young infants. Child development. https://doi.org/10.2307/1129627
- 23564: Keating P, Dahmen JC, King AJ (2015). Complementary adaptive processes contribute to the developmental plasticity of spatial hearing. Nature neuroscience. https://doi.org/10.1038/nn.3914
- 23585: Jones HG, Koka K, Thornton JL and others (2011). Concurrent development of the head and pinnae and the acoustical cues to sound location in a precocious species, the chinchilla (Chinchilla lanigera). Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-010-0242-3
- 23691: Hyde PS, Knudsen EI (2001). A topographic instructive signal guides the adjustment of the auditory space map in the optic tectum. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.21-21-08586.2001
- 23705: Knudsen EI, Esterly SD, Knudsen PF (1984). Monaural occlusion alters sound localization during a sensitive period in the barn owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.04-04-01001.1984
- 23812: Knudsen EI (1982). Auditory and visual maps of space in the optic tectum of the owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.02-09-01177.1982
- 23819: Vachon-Presseau E, Martin A, Lepore F and others (2009). Development of the representation of auditory space in the superior colliculus of the rat. The European journal of neuroscience. https://doi.org/10.1111/j.1460-9568.2009.06615.x
- 23831: Withington-Wray DJ, Binns KE, Keating MJ (1990). The developmental emergence of a map of auditory space in the superior colliculus of the guinea pig. Brain research. Developmental brain research. https://doi.org/10.1016/0165-3806(90)90279-8
- 23832: Lee J, Groh JM (2014). Different stimuli, different spatial codes: a visual map and an auditory rate code for oculomotor space in the primate superior colliculus. PloS one. https://doi.org/10.1371/journal.pone.0085017
- 23834: King AJ, Schnupp JW, Thompson ID (1998). Signals from the superficial layers of the superior colliculus enable the development of the auditory space map in the deeper layers. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.18-22-09394.1998
- 23844: Withington-Wray DJ, Binns KE, Keating MJ (1990). The Maturation of the Superior Collicular Map of Auditory Space in the Guinea Pig is Disrupted by Developmental Visual Deprivation. The European journal of neuroscience. https://doi.org/10.1111/j.1460-9568.1990.tb00458.x
- 23859: Nodal FR, Doubell TP, Jiang ZD and others (2005). Development of the projection from the nucleus of the brachium of the inferior colliculus to the superior colliculus in the ferret. The Journal of comparative neurology. https://doi.org/10.1002/cne.20478
- 23947: Trapeau R, Schonwiesner M (2018). The Encoding of Sound Source Elevation in the Human Auditory Cortex. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2530-17.2018
- 24038: King AJ, Parsons CH (1999). Improved auditory spatial acuity in visually deprived ferrets. The European journal of neuroscience. https://doi.org/10.1046/j.1460-9568.1999.00821.x
- 24103: Poganiatz I, Wagner H (2001). Sound-localization experiments with barn owls in virtual space: influence of broadband interaural level different on head-turning behavior. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/s003590100193
- 24119: Knudsen EI, Knudsen PF (1990). Sensitive and critical periods for visual calibration of sound localization by barn owls. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.10-01-00222.1990
- 24144: Takahashi TT, Keller CH (1992). Commissural connections mediate inhibition for the computation of interaural level difference in the barn owl. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/bf00196898
- 24151: Netser S, Zahar Y, Gutfreund Y (2011). Stimulus-specific adaptation: can it be a neural correlate of behavioral habituation?. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.4790-11.2011
- 24229: Kacelnik O, Nodal FR, Parsons CH and others (2006). Training-induced plasticity of auditory localization in adult mammals. PLoS biology. https://doi.org/10.1371/journal.pbio.0040071
- 24473: Wallace MT, Stein BE (2001). Sensory and multisensory responses in the newborn monkey superior colliculus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.21-22-08886.2001
- 24512: Lee J, Groh JM (2012). Auditory signals evolve from hybrid- to eye-centered coordinates in the primate superior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.00706.2011
- 24527: Lomber SG, Payne BR, Cornwell P (2001). Role of the superior colliculus in analyses of space: superficial and intermediate layer contributions to visual orienting, auditory orienting, and visuospatial discriminations during unilateral and bilateral deactivations. The Journal of comparative neurology. https://doi.org/10.1002/cne.1396
- 24563: Lessard N, Pare M, Lepore F and others (1998). Early-blind human subjects localize sound sources better than sighted subjects. Nature. https://doi.org/10.1038/26228
- 24641: Genzel D, Firzlaff U, Wiegrebe L and others (2016). Dependence of auditory spatial updating on vestibular, proprioceptive, and efference copy signals. Journal of neurophysiology. https://doi.org/10.1152/jn.00052.2016
- 25254: Genzel D, Schutte M, Brimijoin WO and others (2018). Psychophysical evidence for auditory motion parallax. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1712058115
- 25352: Shayman CS, Peterka RJ, Gallun FJ and others (2020). Frequency-dependent integration of auditory and vestibular cues for self-motion perception. Journal of neurophysiology. https://doi.org/10.1152/jn.00307.2019
- 28161: Christensen-Dalsgaard J, Manley GA (2005). Directionality of the lizard ear. The Journal of experimental biology. https://doi.org/10.1242/jeb.01511
- 33643: Groh JM, Trause AS, Underhill AM and others (2001). Eye position influences auditory responses in primate inferior colliculus. Neuron. https://doi.org/10.1016/s0896-6273(01)00222-7
- 34754: Brimijoin WO, Akeroyd MA (2012). The role of head movements and signal spectrum in an auditory front/back illusion. i-Perception. https://doi.org/10.1068/i7173sas
- 37300: Hill NI, Darwin CJ (1996). Lateralization of a perturbed harmonic: effects of onset asynchrony and mistuning. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.417945
- 45893: Kim Y, Sunwoo W (2025). Evaluation of Neonatal Deafening Protocols: Limitations in Achieving Complete Auditory Deprivation in Rats. The journal of international advanced otology. https://doi.org/10.5152/iao.2025.252091
- 46137: Clause A, Kim G, Sonntag M and others (2014). The precise temporal pattern of prehearing spontaneous activity is necessary for tonotopic map refinement. Neuron. https://doi.org/10.1016/j.neuron.2014.04.001
- 47134: Muir D, Field J (1979). Newborn infants orient to sounds. Child development. https://doi.org/10.2307/1129419
- 51391: Rosskothen-Kuhl N, Buck AN, Li K and others (2021). Microsecond interaural time difference discrimination restored by cochlear implants after neonatal deafness. eLife. https://doi.org/10.7554/elife.59300
- 51773: Gordon KA, Deighton MR, Abbasalipour P and others (2014). Perception of binaural cues develops in children who are deaf through bilateral cochlear implantation. PloS one. https://doi.org/10.1371/journal.pone.0114841
- 51841: Litovsky RY, Jones GL, Agrawal S and others (2010). Effect of age at onset of deafness on binaural sensitivity in electric hearing in humans. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.3257546
- 51843: Buchholz S, Schnupp JWH, Arndt S and others (2024). Interaural level difference sensitivity in neonatally deafened rats fitted with bilateral cochlear implants. Scientific reports. https://doi.org/10.1038/s41598-024-82978-4
- 52901: Barbara A. Morrongiello, Kimberley D. Fenwick, Graham W. Chance (1990). Sound localization acuity in very young infants: An observer-based testing procedure. Developmental Psychology. https://doi.org/10.1037/0012-1649.26.1.75
- 52932: Mills A (1958). On the Minimum Audible Angle. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1909553
- 52940: Morrongiello B (1988). Infants' localization of sounds along the horizontal axis: Estimates of minimum audible angle. Developmental Psychology. https://doi.org/10.1037/0012-1649.24.1.8
- 53212: Franken TP, Roberts MT, Wei L and others (2015). In vivo coincidence detection in mammalian sound localization generates phase delays. Nature neuroscience. https://doi.org/10.1038/nn.3948
- 53263: Wightman FL, Kistler DJ (1992). The dominant role of low-frequency interaural time differences in sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402445
- 53375: Pena JL, Konishi M (2001). Auditory spatial receptive fields created by multiplication. Science (New York, N.Y.). https://doi.org/10.1126/science.1059201
- 61042: Silverman M, Clopton B, Flammino F (1975). Development of single-cell binaural interaction in the inferior colliculus of the rat. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1995296
- 63129: Wallach H (1939). On Sound Localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1915985
- 67718: Wightman F, Kistler D, Andersen K (1994). Reassessment of the role of head movements in human sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.408750
- 67725: Toole F (1969). Front-Back Discrimination in Free-Field Sound Localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1973442

[285]: https://doi.org/10.1152/jn.00576.2020
[1924]: https://doi.org/10.1152/jn.1990.64.2.582
[2041]: https://doi.org/10.1152/jn.1997.78.2.767
[2099]: https://doi.org/10.1152/jn.1993.69.2.449
[3047]: https://doi.org/10.1152/jn.1998.80.2.863
[5952]: https://doi.org/10.1523/jneurosci.0915-05.2005
[7089]: https://doi.org/10.1523/jneurosci.4963-04.2005
[7129]: https://doi.org/10.1113/jp277757
[7431]: https://doi.org/10.1152/jn.01143.2004
[7719]: https://doi.org/10.1159/000115307
[7730]: https://doi.org/10.1523/jneurosci.3785-07.2008
[7942]: https://doi.org/10.1002/cne.10827
[9019]: https://doi.org/10.1152/jn.1999.81.2.722
[11728]: https://doi.org/10.1371/journal.pbio.2001878
[11777]: https://doi.org/10.1038/s41467-019-10868-9
[11817]: https://doi.org/10.1016/j.cub.2013.05.045
[21300]: https://doi.org/10.1152/jn.1995.73.3.1043
[21310]: https://doi.org/10.1523/jneurosci.16-20-06554.1996
[21326]: https://doi.org/10.1523/jneurosci.22-13-05652.2002
[21328]: https://doi.org/10.1523/jneurosci.08-02-00682.1988
[21329]: https://doi.org/10.1016/j.neuron.2010.05.018
[21330]: https://doi.org/10.1152/jn.1992.68.6.2063
[21342]: https://doi.org/10.1152/jn.1991.65.3.598
[21347]: https://doi.org/10.1152/jn.00911.2009
[21361]: https://doi.org/10.1007/bf00238887
[21368]: https://doi.org/10.1152/jn.00827.2005
[21465]: https://doi.org/10.1038/1633
[21504]: https://doi.org/10.1152/jn.1999.82.5.2294
[21578]: https://doi.org/10.1038/s41467-020-14897-7
[21621]: https://doi.org/10.1152/jn.1990.64.2.465
[21624]: https://doi.org/10.1523/jneurosci.0940-23.2023
[21625]: https://doi.org/10.7554/elife.62183
[21647]: https://doi.org/10.1523/jneurosci.1660-08.2008
[21663]: https://doi.org/10.1113/jphysiol.2001.013365
[21671]: https://doi.org/10.1007/s00422-008-0220-6
[21678]: https://doi.org/10.1523/jneurosci.10-10-03227.1990
[21693]: https://doi.org/10.1371/journal.pbio.3002586
[21699]: https://doi.org/10.1523/jneurosci.6154-08.2009
[21717]: https://doi.org/10.1016/j.neuron.2013.04.028
[21801]: https://doi.org/10.1037//0735-7044.100.1.93
[21818]: https://doi.org/10.1073/pnas.95.18.10932
[21827]: https://doi.org/10.1523/jneurosci.06-12-03413.1986
[21834]: https://doi.org/10.1038/86049
[21838]: https://doi.org/10.1523/jneurosci.3213-10.2010
[21841]: https://doi.org/10.1152/jn.1987.58.3.562
[21867]: https://doi.org/10.1038/nn1015
[21889]: https://doi.org/10.1016/j.neuroscience.2010.09.054
[21908]: https://doi.org/10.1523/jneurosci.0545-08.2008
[21980]: https://doi.org/10.1007/978-1-4614-1590-9_27
[21987]: https://doi.org/10.2307/1130802
[22294]: https://doi.org/10.1007/s00359-017-1197-1
[22299]: https://doi.org/10.1007/s101620010039
[22365]: https://doi.org/10.1523/jneurosci.1969-08.2008
[22380]: https://doi.org/10.1038/nn810
[22386]: https://doi.org/10.1016/j.neuropsychologia.2023.108629
[22413]: https://doi.org/10.3109/00016489709126144
[22479]: https://doi.org/10.1016/j.brainres.2008.01.083
[22491]: https://doi.org/10.1371/journal.pbio.3003337
[22492]: https://doi.org/10.1152/jn.00078.2011
[22527]: https://doi.org/10.1093/cercor/bhv351
[22531]: https://doi.org/10.1121/1.398743
[22585]: https://doi.org/10.1121/1.380913
[22634]: https://doi.org/10.1523/jneurosci.03-01-00237.1983
[22699]: https://doi.org/10.1152/jn.1968.31.3.442
[23366]: https://doi.org/10.1037/0735-7036.101.1.60
[23441]: https://doi.org/10.1097/aud.0000000000000160
[23450]: https://doi.org/10.1002/dev.420270805
[23525]: https://doi.org/10.2307/1129627
[23564]: https://doi.org/10.1038/nn.3914
[23585]: https://doi.org/10.1007/s10162-010-0242-3
[23691]: https://doi.org/10.1523/jneurosci.21-21-08586.2001
[23705]: https://doi.org/10.1523/jneurosci.04-04-01001.1984
[23812]: https://doi.org/10.1523/jneurosci.02-09-01177.1982
[23819]: https://doi.org/10.1111/j.1460-9568.2009.06615.x
[23831]: https://doi.org/10.1016/0165-3806(90)90279-8
[23832]: https://doi.org/10.1371/journal.pone.0085017
[23834]: https://doi.org/10.1523/jneurosci.18-22-09394.1998
[23844]: https://doi.org/10.1111/j.1460-9568.1990.tb00458.x
[23859]: https://doi.org/10.1002/cne.20478
[23947]: https://doi.org/10.1523/jneurosci.2530-17.2018
[24038]: https://doi.org/10.1046/j.1460-9568.1999.00821.x
[24103]: https://doi.org/10.1007/s003590100193
[24119]: https://doi.org/10.1523/jneurosci.10-01-00222.1990
[24144]: https://doi.org/10.1007/bf00196898
[24151]: https://doi.org/10.1523/jneurosci.4790-11.2011
[24229]: https://doi.org/10.1371/journal.pbio.0040071
[24473]: https://doi.org/10.1523/jneurosci.21-22-08886.2001
[24512]: https://doi.org/10.1152/jn.00706.2011
[24527]: https://doi.org/10.1002/cne.1396
[24563]: https://doi.org/10.1038/26228
[24641]: https://doi.org/10.1152/jn.00052.2016
[25254]: https://doi.org/10.1073/pnas.1712058115
[25352]: https://doi.org/10.1152/jn.00307.2019
[28161]: https://doi.org/10.1242/jeb.01511
[33643]: https://doi.org/10.1016/s0896-6273(01)00222-7
[34754]: https://doi.org/10.1068/i7173sas
[37300]: https://doi.org/10.1121/1.417945
[45893]: https://doi.org/10.5152/iao.2025.252091
[46137]: https://doi.org/10.1016/j.neuron.2014.04.001
[47134]: https://doi.org/10.2307/1129419
[51391]: https://doi.org/10.7554/elife.59300
[51773]: https://doi.org/10.1371/journal.pone.0114841
[51841]: https://doi.org/10.1121/1.3257546
[51843]: https://doi.org/10.1038/s41598-024-82978-4
[52901]: https://doi.org/10.1037/0012-1649.26.1.75
[52932]: https://doi.org/10.1121/1.1909553
[52940]: https://doi.org/10.1037/0012-1649.24.1.8
[53212]: https://doi.org/10.1038/nn.3948
[53263]: https://doi.org/10.1121/1.402445
[53375]: https://doi.org/10.1126/science.1059201
[61042]: https://doi.org/10.1121/1.1995296
[63129]: https://doi.org/10.1121/1.1915985
[67718]: https://doi.org/10.1121/1.408750
[67725]: https://doi.org/10.1121/1.1973442
