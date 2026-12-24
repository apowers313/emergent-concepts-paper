# Dossier: sound unit

How to read. One candidate, `unit`. Grades are those of the survey reports. A citation with no mark is taken from the checked survey reports. [abs] = abstract read for this dossier. [ft] = open full text read for this dossier through a page-reading tool, in part. "Component" = one frequency part of a sound. A1 = primary auditory cortex.

## unit: Sound unit (what starts together)

### 1. In humans and animals

The cue is used; no one station is shown to build the unit.

Starting together is the strongest binding cue in adult humans (ESTABLISHED): noise bursts fuse fully at 0 ms, partly at 10-20 ms, not at 20-40 ms (Turgeon 2002 [37448] [abs]); a lead of about 40 ms removes a harmonic from vowel quality, while pitch needs longer: the contribution falls from 80-160 ms and is gone by about 300 ms (earlier work as summarized in Hukin and Darwin 1995 [17568] [abs]; Darwin and Ciocca 1992 [17520] [abs]: 160 ms or more, none beyond 300 ms). The survey report's reading of Hukin and Darwin's own data gives 80 ms for vowel quality and 160-320 ms for pitch. Mouse mothers (30 ms window; Geissler 2002 [36366]), budgerigars (Neilans 2015 [36214]) and wild-caught female Cope's gray treefrogs (Gupta 2020 [36960] [ft]: two call components pulsing in step against interleaved by half a pulse period, so pulse-by-pulse timing, not the first onset alone) use it too (SUPPORTED).

- Cochlear nucleus octopus cells (mouse, cat, gerbil; ESTABLISHED as a cell response, never tied to behavior): each spans a third of the frequency axis and fires only when many weak nerve inputs arrive within about 1 ms (mouse slices, nerve shocks: Golding 1995 [6880]; Oertel 2000 [6906]; both [abs]). In vivo they fire to clicks with sub-millisecond precision in cat [6906] and gerbil (Lu 2018 [55323] [abs]). The 1 ms figure is a membrane and synaptic measurement in slices, not a measured window for sound components. A preprint reports inhibitory inputs on their dendrites (Kreeger 2024 [6903] [abs]).
- Secondary auditory cortex, layer 2/3 (awake mouse; SUPPORTED, the only causal test): 25.8% of cells prefer coincident halves of a tone stack (A1: 11.5%); silencing the field widened the behavioral window from 19.4 to 28.2 ms, n = 10; silencing A1 did not (Kline 2021 [11136] [ft]).
- A1 is DISPUTED: macaque flankers that start with a distracter suppress its response (Fishman 2012 [36445]); ferret A1 shows no coincidence cells (Elhilali 2009 [11833]).
- Human superior temporal gyrus marks the fastest loudness rise, separately for rises from silence and inside ongoing sound (Oganian 2019 [11253]; SUPPORTED, responses only).
- Continuing under a louder sound: behavior in humans, macaques, gerbils and starlings (ESTABLISHED), not in three frog species; 35% of macaque A1 cells (Petkov 2007 [38299]).

### 2. Does the robot's computation match

Corresponds in part: the test for a shared start across many channels resembles what octopus cells do (they fire when many nerve inputs coincide), but no recording ties them to binding, and no separate per-channel rise detector is recorded ahead of them (their input is the nerve fibers themselves); "continues underneath" matches continuity. No delays or ear comparisons are involved.

Differs:
- Window. About 1 ms in octopus cells (the cochlea's travel delay, 1.6 ms in mouse, is offset on the dendrite; that step is modeled, not recorded; McGinley 2012 [6887] [abs]); about 20 ms in mouse cortex and trained behavior [11136] and about 30 ms in mouse mothers [36366]; in humans a graded 10-40 ms for fusing noise bursts and for vowel quality, but 80-300 ms for pitch. A hard 10 ms cut falls in the human partial-fusion range, and a component can be out for vowel quality yet in for pitch.
- Rise. A nerve fiber's first spike comes when sound pressure summed over time reaches that fiber's criterion, not at a fixed pressure or energy threshold (cat nerve fibers, one laboratory; Heil 2001 [221] [abs]); the cortical response scales with steepness relative to speech rate. Nothing found uses a fixed step like 6 dB in 40 ms.
- Shared cells. The robot gives a mixed cell to the new unit; humans subtract the old sound from it: in alternating loud and soft bursts heard as a continuous sound plus an intermittent one, the intermittent part was matched well below the loud bursts' physical level, between what subtracting pressure and subtracting power predict (McAdams 1998 [38207] [abs]; one study, SUPPORTED). Continuation needs the newer sound to be loud enough to mask the older, and fails after 50 ms of silence (Warren 1972 [70467]).
- Other inputs. Harmonic fit, recurrence and context enter the same decision. Why a leading component drops out is DISPUTED: grouping, or adaptation and wideband inhibition (Roberts 2006 [37423]; Bleeck 2008 [6075] [abs]).
- End. Offset asynchrony is detected ten times worse than onset asynchrony (Zera and Green 1993 [16797] [abs]). Onsets under 150-170 ms apart are one event for human cortex (Yabe 1997 [37455]); the robot makes two.

### 3. Before experience

(a) No experience of sound: binding by common onset is UNTESTED. Never-hearing jerker mice (day 18-70) have the normal pattern of nerve endings in the octopus cell area and miniature synaptic currents of normal shape, but the cochlear nucleus is smaller, spontaneous currents are more frequent, and synaptic depression is stronger (8th response in a 100 Hz train about 10% of the first against 50% in hearing mice) (Cao 2008 [6896] [ft]). Adult congenitally deaf white cats give a short-latency cortical response (minimum about 8 ms) to electrical pulses on the nerve (Hartmann 1997 [50728] [abs]); this is a response to electrical stimulation, not to a sound's start, and says nothing about coincidence across channels.

(b) Hearing onset, newborn: in gerbil ventral cochlear nucleus about 15% of cells respond to sound at day 12, the first day any do; 40% of those units already have a clear onset peak, rising to 100% by day 18, but the classic onset-only pattern is not seen at day 12-14 (Woolf 1985 [3889] [abs]). Sleeping human newborns, after months of hearing in the womb: brain potentials to tone-train onset and offset (Haden 2015 [41794] [abs]); in 41 newborns of 1-6 days the response to a delayed mistuned partial is attributed by its authors to the physical difference (Bendixen 2015 [17485] [ft]). Neighboring cue, not onset binding: 33 sleeping newborns of 0-4 days gave a different brain potential when a set of tones kept recurring together in a tone cloud; no adults were tested and the response differs from the adult one in polarity and scalp distribution (Polver et al. 2026, "Evidence for temporal-coherence-based segregation of complex auditory scenes in the newborn human brain", DOI 10.3389/fnhum.2026.1719515 [ft]).

(c) First shown: 7 months, gain from 100-200 ms asynchrony not different from adults' (24 infants, 24 adults; age by asynchrony interaction p = 0.529). 3 months mixed: 21 of 22 and 20 of 23 infants reached criterion with 100 and 200 ms asynchrony against 14 of 22 with synchronous onset (Oster 2018 [36552] [ft]), but a preliminary group showed no gain from combined onset and envelope cues (Oster 2020 [36727] [abs]). Younger ages and asynchronies under 100 ms not tested. Continuity: 8 months (Mugitani 2024 [38269]).

Experience shown to matter: none for onset binding. Nearby: gerbils with 30 dB conductive loss from day 10 lose the comodulated-flanker benefit (Ihlefeld 2016 [37069]); deprived mice have incompletely matured octopus cells (Webster 1979 [6888] [abs]). Restored hearing: five postlingually deaf implant users gained 2-11 points from a 200 ms onset delay, nothing from 5 ms (Carlyon 2007, DOI 10.1007/s10162-006-0068-1 [ft]); nobody deaf from birth was tested.

### 4. Not covered

- Splitting by harmonic fit: colliculus, A1; chinchilla, macaque, human; SUPPORTED (Sinex 2002 [17425]; Fishman 2010 [17511]).
- Components recurring together over time: behavior in macaque, ferret, human ESTABLISHED; station differs by study: A1 and nonprimary cortex in macaque (Schneider 2021 [37533]), intraparietal and superior temporal sulcus with no significant A1 activation in human imaging (Teki 2011 [37081]).
- Streams of successive sounds, by frequency separation and tempo: cochlear nucleus to A1; guinea pig, macaque, starling, human; ESTABLISHED in cortex (Fishman 2001 [14602]; Pressnitzer 2008 [36508]).
- Comodulated background: nerve to A1; human, starling, dolphin, gerbil; behavior ESTABLISHED, station DISPUTED (Klump 1995 [29018]; Las 2005 [53413]).
- Pulse counting, one unit from several onsets: frog midbrain (leopard frog, Cope's gray treefrog); SUPPORTED, as graded in the survey report; the cell recordings come from one laboratory (Alluri 2024 [28912]).

### 5. Weakest points

- No recording ties octopus cells to grouping; the one causal test is a single mouse study with 15 ms steps and one sound type.
- Human windows come from abstracts and from tasks that disagree tenfold.
- Onset binding is untested without experience, at hearing onset, and behaviorally under 3 months; deaf animals show wiring and onset responses, not coincidence across channels.
- The subtraction evidence is one abstract, humans only; Darwin and Sutherland 1984 (DOI 10.1080/14640748408402155), source of the lead-time effect, was not read.

## References

Numbers are this survey's library numbers.

- 221: Heil P, Neubauer H (2001). Temporal integration of sound pressure determines thresholds of auditory-nerve fibers. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.21-18-07404.2001
- 3889: Woolf NK, Ryan AF (1985). Ontogeny of neural discharge patterns in the ventral cochlear nucleus of the mongolian gerbil. Brain research. https://doi.org/10.1016/0165-3806(85)90138-5
- 6075: Bleeck S, Ingham NJ, Verhey JL and others (2008). Rebound depolarization in single units of the ventral cochlear nucleus: a contribution to grouping by common onset?. Neuroscience. https://doi.org/10.1016/j.neuroscience.2008.03.020
- 6880: Golding NL, Robertson D, Oertel D (1995). Recordings from slices indicate that octopus cells of the cochlear nucleus detect coincident firing of auditory nerve fibers with temporal precision. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.15-04-03138.1995
- 6887: McGinley MJ, Liberman MC, Bal R and others (2012). Generating synchrony from the asynchronous: compensation for cochlear traveling wave delays by the dendrites of individual brainstem neurons. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0272-12.2012
- 6888: Webster DB, Webster M (1979). Effects of neonatal conductive hearing loss on brain stem auditory nuclei. The Annals of otology, rhinology, and laryngology. https://doi.org/10.1177/000348947908800515
- 6896: Cao XJ, McGinley MJ, Oertel D (2008). Connections and synaptic function in the posteroventral cochlear nucleus of deaf jerker mice. The Journal of comparative neurology. https://doi.org/10.1002/cne.21788
- 6903: Kreeger LJ, Honnuraiah S, Maeker S and others (2024). An Anatomical and Physiological Basis for Flexible Coincidence Detection in the Auditory System. bioRxiv : the preprint server for biology. https://doi.org/10.1101/2024.02.29.582808
- 6906: Oertel D, Bal R, Gardner SM and others (2000). Detection of synchrony in the activity of auditory nerve fibers by octopus cells of the mammalian cochlear nucleus. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.97.22.11773
- 11136: Kline AM, Aponte DA, Tsukano H and others (2021). Inhibitory gating of coincidence-dependent sensory binding in secondary auditory cortex. Nature communications. https://doi.org/10.1038/s41467-021-24758-6
- 11253: Oganian Y, Chang EF (2019). A speech envelope landmark for syllable encoding in human superior temporal gyrus. Science advances. https://doi.org/10.1126/sciadv.aay6279
- 11833: Elhilali M, Ma L, Micheyl C and others (2009). Temporal coherence in the perceptual organization and cortical representation of auditory scenes. Neuron. https://doi.org/10.1016/j.neuron.2008.12.005
- 14602: Fishman YI, Reser DH, Arezzo JC and others (2001). Neural correlates of auditory stream segregation in primary auditory cortex of the awake monkey. Hearing research. https://doi.org/10.1016/s0378-5955(00)00224-0
- 16797: Zera J, Green DM (1993). Detecting temporal onset and offset asynchrony in multicomponent complexes. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.405552
- 17425: Sinex DG, Sabes JH, Li H (2002). Responses of inferior colliculus neurons to harmonic and mistuned complex tones. Hearing research. https://doi.org/10.1016/s0378-5955(02)00366-0
- 17485: Bendixen A, Haden GP, Nemeth R and others (2015). Newborn infants detect cues of concurrent sound segregation. Developmental neuroscience. https://doi.org/10.1159/000370237
- 17511: Fishman YI, Steinschneider M (2010). Neural correlates of auditory scene analysis based on inharmonicity in monkey primary auditory cortex. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1780-10.2010
- 17520: Darwin CJ, Ciocca V (1992). Grouping in pitch perception: effects of onset asynchrony and ear of presentation of a mistuned component. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402828
- 17568: Hukin RW, Darwin CJ (1995). Comparison of the effect of onset asynchrony on auditory grouping in pitch matching and vowel identification. Perception & psychophysics. https://doi.org/10.3758/bf03206505
- 28912: Alluri RK, Rose GJ, McDowell J and others (2024). How auditory neurons count temporal intervals and decode information. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2404157121
- 29018: Klump GM, Langemann U (1995). Comodulation masking release in a songbird. Hearing research. https://doi.org/10.1016/0378-5955(95)00087-k
- 36214: Neilans EG, Dent ML (2015). Temporal coherence for pure tones in budgerigars (Melopsittacus undulatus) and humans (Homo sapiens). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/a0038368
- 36366: Geissler DB, Ehret G (2002). Time-critical integration of formants for perception of communication calls in mice. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.122606499
- 36445: Fishman YI, Micheyl C, Steinschneider M (2012). Neural mechanisms of rhythmic masking release in monkey primary auditory cortex: implications for models of auditory scene analysis. Journal of neurophysiology. https://doi.org/10.1152/jn.01010.2011
- 36508: Pressnitzer D, Sayles M, Micheyl C and others (2008). Perceptual organization of sound begins in the auditory periphery. Current biology : CB. https://doi.org/10.1016/j.cub.2008.06.053
- 36552: Oster MM, Werner LA (2018). Infants use onset asynchrony cues in auditory scene analysis. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.5058397
- 36727: Oster MM, Werner LA (2020). Infants' use of isolated and combined temporal cues in speech sound segregation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/10.0001582
- 36960: Gupta S, Bee MA (2020). Treefrogs exploit temporal coherence to form perceptual objects of communication signals. Biology letters. https://doi.org/10.1098/rsbl.2020.0573
- 37069: Ihlefeld A, Chen YW, Sanes DH (2016). Developmental Conductive Hearing Loss Reduces Modulation Masking Release. Trends in hearing. https://doi.org/10.1177/2331216516676255
- 37081: Teki S, Chait M, Kumar S and others (2011). Brain bases for auditory stimulus-driven figure-ground segregation. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3788-10.2011
- 37423: Roberts B, Holmes SD (2006). Asynchrony and the grouping of vowel components: captor tones revisited. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2190164
- 37448: Turgeon M, Bregman AS, Ahad PA (2002). Rhythmic masking release: contribution of cues for perceptual organization to the cross-spectral fusion of concurrent narrow-band noises. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1453450
- 37455: Yabe H, Tervaniemi M, Reinikainen K and others (1997). Temporal window of integration revealed by MMN to sound omission. Neuroreport. https://doi.org/10.1097/00001756-199705260-00035
- 37533: Schneider F, Balezeau F, Distler C and others (2021). Neuronal figure-ground responses in primate primary auditory cortex. Cell reports. https://doi.org/10.1016/j.celrep.2021.109242
- 38207: McAdams S, Botte MC, Drake C (1998). Auditory continuity and loudness computation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.421293
- 38269: Mugitani R, Kashino M (2024). Eight-Month-Old Infants Are Susceptible to the Auditory Continuity Illusion. Developmental psychobiology. https://doi.org/10.1002/dev.22551
- 38299: Petkov CI, O'Connor KN, Sutter ML (2007). Encoding of illusory continuity in primary auditory cortex. Neuron. https://doi.org/10.1016/j.neuron.2007.02.031
- 41794: Haden GP, Honing H, Torok M and others (2015). Detecting the temporal structure of sound sequences in newborn infants. International journal of psychophysiology : official journal of the International Organization of Psychophysiology. https://doi.org/10.1016/j.ijpsycho.2015.02.024
- 50728: Hartmann R, Shepherd RK, Heid S and others (1997). Response of the primary auditory cortex to electrical stimulation of the auditory nerve in the congenitally deaf white cat. Hearing research. https://doi.org/10.1016/s0378-5955(97)00114-7
- 53413: Las L, Stern EA, Nelken I (2005). Representation of tone in fluctuating maskers in the ascending auditory system. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.4007-04.2005
- 55323: Lu H, Smith P, Joris P (2018). Submillisecond Monaural Coincidence Detection by Octopus Cells. Acta Acustica united with Acustica. https://doi.org/10.3813/aaa.919238
- 70467: Warren R, Obusek C (1972). Auditory Induction: Illusory Continuity of the Fainter of Two Alternating Sounds. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1981315

[221]: https://doi.org/10.1523/jneurosci.21-18-07404.2001
[3889]: https://doi.org/10.1016/0165-3806(85)90138-5
[6075]: https://doi.org/10.1016/j.neuroscience.2008.03.020
[6880]: https://doi.org/10.1523/jneurosci.15-04-03138.1995
[6887]: https://doi.org/10.1523/jneurosci.0272-12.2012
[6888]: https://doi.org/10.1177/000348947908800515
[6896]: https://doi.org/10.1002/cne.21788
[6903]: https://doi.org/10.1101/2024.02.29.582808
[6906]: https://doi.org/10.1073/pnas.97.22.11773
[11136]: https://doi.org/10.1038/s41467-021-24758-6
[11253]: https://doi.org/10.1126/sciadv.aay6279
[11833]: https://doi.org/10.1016/j.neuron.2008.12.005
[14602]: https://doi.org/10.1016/s0378-5955(00)00224-0
[16797]: https://doi.org/10.1121/1.405552
[17425]: https://doi.org/10.1016/s0378-5955(02)00366-0
[17485]: https://doi.org/10.1159/000370237
[17511]: https://doi.org/10.1523/jneurosci.1780-10.2010
[17520]: https://doi.org/10.1121/1.402828
[17568]: https://doi.org/10.3758/bf03206505
[28912]: https://doi.org/10.1073/pnas.2404157121
[29018]: https://doi.org/10.1016/0378-5955(95)00087-k
[36214]: https://doi.org/10.1037/a0038368
[36366]: https://doi.org/10.1073/pnas.122606499
[36445]: https://doi.org/10.1152/jn.01010.2011
[36508]: https://doi.org/10.1016/j.cub.2008.06.053
[36552]: https://doi.org/10.1121/1.5058397
[36727]: https://doi.org/10.1121/10.0001582
[36960]: https://doi.org/10.1098/rsbl.2020.0573
[37069]: https://doi.org/10.1177/2331216516676255
[37081]: https://doi.org/10.1523/jneurosci.3788-10.2011
[37423]: https://doi.org/10.1121/1.2190164
[37448]: https://doi.org/10.1121/1.1453450
[37455]: https://doi.org/10.1097/00001756-199705260-00035
[37533]: https://doi.org/10.1016/j.celrep.2021.109242
[38207]: https://doi.org/10.1121/1.421293
[38269]: https://doi.org/10.1002/dev.22551
[38299]: https://doi.org/10.1016/j.neuron.2007.02.031
[41794]: https://doi.org/10.1016/j.ijpsycho.2015.02.024
[50728]: https://doi.org/10.1016/s0378-5955(97)00114-7
[53413]: https://doi.org/10.1523/jneurosci.4007-04.2005
[55323]: https://doi.org/10.3813/aaa.919238
[70467]: https://doi.org/10.1121/1.1981315
