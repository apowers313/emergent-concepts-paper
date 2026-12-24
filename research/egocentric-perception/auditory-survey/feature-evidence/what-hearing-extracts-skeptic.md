# Skeptic's inventory: what the hearing system extracts, and how the candidate feature extractors compare

This file lists the features of sound that the 22 survey reports say the hearing system extracts, after a strict filter, and sets them against the candidate feature extractors for a robot with two microphones.

The filter removes five kinds of evidence: results from one laboratory, results read only as abstracts, results only from anesthetized animals, cell responses never tested against behavior, and model proposals. KEEP = something survives all five. PART = the behavior survives and the cell account does not, or the reverse. DROP = nothing survives. Each grade says what the row rests on. Papers are cited by library ID; authors and years are in the reports.

"Before experience?" separates "No sound" (no experience of sound at all), "Onset" or "Newborn" (a human newborn has heard for months in the womb) and "First at" (youngest age shown). No row has a behavioral test of an animal that never heard acoustic sound: every "No sound" entry is anatomy, or deaf animals and people driven through implants.

## 1. Features the hearing system extracts

| Feature | Station and cell type | Mechanism as far as recordings show | Species | Used in behavior? | Before experience? | Grade and what it rests on | IDs |
|---|---|---|---|---|---|---|---|
| Frequency in bands | Cochlea, nerve; map at every station | Traveling wave plus hair-cell boost | Rodents, cat; human | Yes: masking; ferret filters match its nerve | No sound: coarse ordered map (deaf mice, cats). Onset: sharp within a week | KEEP: many labs; cochlear data anesthetized | [3112] [15] [6896] [2436] |
| Level | Nerve fibers, three sensitivity classes | Rate over 20-50 dB per fiber | Cat, gerbil; human, macaque | Yes: 0.2-0.6 dB steps (human), 1.5-2 dB (macaque) | No sound: normal in early-deaf implant users (abstract) | KEEP behavior; range shift to prevailing level DROP (cells only) | [18442] [2793] [2750] [1336] |
| Wave-by-wave timing | Nerve; bushy cells | Spikes locked to the wave, fading by 3.5-7 kHz | Cat, guinea pig, owl; human | Yes between ears, to 1.4 kHz; within one ear disputed | No sound: untested. Newborn brainstem follows voice pitch | KEEP for two-ear use; cells anesthetized | [1169] [1449] [14342] [21980] [17951] |
| Start of a sound, and its steepness | Onset (octopus) cells; startle path through reticular giant cells | Burst at onset; giant cells sensitive to rise time | Rat, mouse, cat; human | Yes: startle (lesions); co-starting components bind; direction taken from onsets; attack time shapes timbre | No sound: onset response normal in deaf cats. Onset: rat startle day 10-12 | KEEP: lesions, several labs; octopus cells untested | [43279] [17568] [24813] [10953] [53260] |
| End of a sound | Superior paraolivary nucleus; cortex | Rebound from inhibition; separate excitation in cortex | Mouse, gerbil, rat | One mouse study; a source that stops goes unnoticed in larger scenes | Newborn: brain response, no reliable reaction | PART: cells three labs; behavioral use one lab | [7248] [15076] [15190] [36172] |
| Duration | Midbrain duration-tuned cells; cortical start and end bursts | Early sustained inhibition plus delayed excitation | Bats, frogs, rodents | Coarse: rat 24% change, mouse about 100%; tuned cells never tested | No sound: brain response absent at implant switch-on, present after 2 months | PART: behavior; tuned cells DROP (cells only) | [14577] [15290] [15190] [2377] [39592] |
| Silent gap | Onset cells; cortex | Fresh onset response when sound resumes | Human, rat, mouse | Yes: 2-3 ms; silencing cortex removes the brief-gap reflex effect | Noise-reared rats stay juvenile, reversibly. First at: cortex 4 ms at 6-7 months | KEEP: several labs, causal | [14490] [14474] [6332] [14532] [15648] |
| Slow swelling of loudness: rate and depth | Nerve, midbrain, cortex (locks below 20-50 Hz) | Envelope followed in time, then by firing rate | Cat, rodents, macaque; human | Yes: human masking is tuned to rate | No sound: never-hearing cats follow pulse trains (implants). First at: 3 months | KEEP; midbrain rate map DROP (disputed) | [220] [10281] [6223] [15696] [15020] |
| Roughness (30-150 Hz beating) | Within one cochlear filter | Two components in one filter beat | Human | Yes: predicts judged saliency at equal level; disliked in every human group tested | Untested | KEEP: human behavior, three groups; no animal or cell test | [17584] [17599] [17810] [18269] |
| Direction of a frequency glide | Octopus cells, olive, midbrain, cortex | Disputed among four accounts | Bat, rat, mouse, gerbil | Yes: lost without cortex | No sound: untested. Weak at 2-3 weeks, changed by rearing | KEEP direction; glide rate DROP (cells only, one group) | [6874] [14780] [10777] [10784] [59791] |
| Repetition rate of a complex sound (pitch) | Nerve spike intervals; cortex needed | Commonest interval equals the period, to 1,300 Hz | Cat nerve; six trained species; human | Yes: missing-fundamental pitch; lost after cortical damage | No sound: untested. First at: 3 months | PART: behavior; interval account anesthetized, cells only | [17386] [1537] [52969] [66] [1407] |
| Fit to one harmonic series | Cortex, thalamus | Related components sum more than additively | Human; ferret, gerbil | Yes in humans: 1-3% mistuning heard out; ferrets weak | Newborn marginal; present from 4 months | PART: human behavior; each cell result one lab | [37466] [17518] [11922] [11180] [17485] |
| Position of spectral peaks; bandwidth | Nerve, midbrain | Rate across place at low level, timing at high | Human, chinchilla, dog, ferret | Yes: centroid; formants across talkers; newborns react to noise, hardly to tones | First at: 3 months | KEEP peaks; bandwidth PART (cells one lab) | [53260] [21063] [21230] [17464] [48059] [11875] |
| Long-run statistics of noise-like sound | Midbrain; cortex disputed | Rates and between-site correlations over 70-590 ms | Human; rabbit | Yes: averages over 1 to several s | Untested | PART: one lab line plus one outside abstract | [20452] [20434] [77169] [19143] |
| Arrival-time difference between ears | Nucleus laminaris; medial superior olive | Coincidence of wave-locked inputs; delay map only in birds | Owl, chicken, cat, gerbil; human | Yes: human 10 us, rat 50 us | No sound: tuned cells present but fewer (deaf cats); born-deaf people weak or none | KEEP; cells anesthetized; mammal layout disputed | [21678] [21717] [53212] [52932] [21838] |
| Level difference between ears | Lateral superior olive | Near-ear excitation minus far-ear inhibition | Cat, gerbil, bat, rat; human | Yes: 0.5 dB | No sound: circuit pruned before hearing; used at once by born-deaf implant users | KEEP | [22699] [21310] [52932] [46137] [51773] |
| Similarity of the two ears' signals | Midbrain | Time-difference tuning flattens as similarity falls | Cat, guinea pig, rabbit, owl; human | Yes: drop of 0.004-0.04 detected; 8-20 dB unmasking; owls mislocalize | First at: 6-8 months | KEEP; awake rabbit cells match behavior | [21841] [9019] [21444] [22077] [22134] |
| Outer-ear coloring of the spectrum | Dorsal cochlear nucleus | Cells fire to a rising spectral edge | Human, cat, chinchilla | Yes: elevation, front/back; relearned in weeks | First at: 6 months | KEEP behavior; notch cells cat only | [21486] [21505] [21482] [7089] [21465] |
| Change of time difference during a head turn | Unknown | No recording | Human | Yes: removes front-back errors | Untested before 8 years | KEEP: behavior, several labs | [63129] [67718] [34667] [34754] |
| First arrival over later copies | Every station; midbrain | Lead evokes inhibition that outlasts it; firing weighted to rising envelopes | Human, cat, owl, monkey | Yes: lead dominates from 1 to 10+ ms | Newborns fail; 4-5 months; kitten cells at 8 days | KEEP; awake cat cells match its behavior | [25965] [10280] [10272] [24813] [12691] |
| Cues combined into a place; turning to it | Owl midbrain map; mammal superior colliculus; no cortical map | Mammals use level and spectral cues | Owl, cat, ferret, mouse | Yes: colliculus cooling or lesion abolishes orienting | Map appears weeks after onset; pairing readjusted by experience | KEEP orienting and readjustment; mammal map mostly anesthetized | [21578] [24527] [23902] [24119] [24229] |
| Distance; rising level | None shown | Rabbit midbrain, one study | Human; mouse | Level signals only a change; reverberant share gives coarse distance; depth from own movement (one study); rising tones overrated, noise not | Newborn cortex favors rising level (one group) | PART: human behavior | [52933] [25151] [25254] [62390] [25602] |
| Repeated against rare sound | Midbrain upward | Adaptation in third-octave channels, lasting seconds | Rat, mouse, cat, macaque | Not tied to behavior; rarity alone does not distract | Fetus from 28 weeks | PART: cells many labs, awake too; no behavioral link | [41220] [41251] [41130] [41903] [44704] |
| Bands whose levels move together | Many stations, disputed | Tone adds firing in the background's dips | Human, starling, dolphin, gerbil, macaque | Yes: 12-20 dB release; recurring components detected | Lost after early conductive loss (gerbil, n=5) | KEEP behavior | [37125] [29018] [37069] [37421] [37533] |
| Continuing through an interruption | Cortex | Cells respond as to an unbroken tone | Human, macaque, gerbil, starling | Yes; not in frogs; 50 ms of silence prevents it | First at: 8 months | KEEP behavior; cells one awake study | [3196] [38319] [38299] [70467] |
| Successive sounds linked into one line | Cortex, bird field L | Frequency tuning plus suppression by the previous sound | Human, starling, budgerigar, macaque | Yes; the cell signal follows the stimulus, not the choice | Newborn brain response at 2-3 octaves (n=8) | KEEP behavior; cell account DROP | [53063] [36312] [36271] [36422] [36738] |
| Time between starts; even spacing; pulse count | Frog midbrain counting cells | One wrong interval resets the count | Frogs, rat, mouse; human | Yes: frog females (two groups); rats carry even-versus-uneven to new tempos | Preterm and newborn brain responses | KEEP | [28912] [28114] [29146] [39902] [40198] |
| Sound during own movement | Midbrain, thalamus, cortex | Untrained gain cut at all frequencies; learned cut at one frequency after days | Mouse | Yes: tones detected worse while running | Motor signal reaches cortex of deaf pups; cancelling at first hearing untested | KEEP broad cut; learned cut PART (one lab line) | [32119] [31208] [31492] [31364] [32114] |
| Delay from own call to echo | Bat midbrain and cortex | Delayed call response meets echo response | Four bat species | Yes: 1-3 cm | Cells present in week 1 (one group) | KEEP in bats | [9787] [8105] [14716] [14791] |
| Kept, but tied to one body or to learning | - | - | - | Voicing delay over 20 ms; how reliably one sound follows another; own voice level and pitch error; insect bat-detector cell; lizard and frog directional eardrums | - | KEEP in those species | [20723] [39381] [34519] [28284] [28161] |
| Dropped | - | - | - | A detector of source movement (four labs explain it by adaptation); call-selective and combination cells; cortical integration windows; omission responses; eye-position signals in midbrain; midbrain periodicity maps | - | DROP: cells only, single labs or disputed | [9005] [11859] [11752] [41956] [33643] [12028] |

## 2. Not on the candidate list

Ranked by strength of support first and by what a two-microphone robot walking through rooms and streets would gain second. The names describe what animals extract; none is a term of the paper.

1. Similarity of the two microphones' signals: how well the two sides agree at the best time shift. Midbrain cells in cat, guinea pig and owl lose their time-difference tuning as the two ears' signals become less alike; listeners detect a drop of 0.004 to 0.04 from identical signals and gain 8 to 20 dB detecting a tone whose between-ear phase differs from the noise's; owls mislocalize at low similarity [21841] [9019] [22077] [22134] [21444]. The candidate Time difference already computes this agreement and keeps only where it peaks; emitting the peak's height costs nothing. It separates sound arriving from one direction from reverberation arriving from all around (the reports' indoor distance cue) and says how far to trust Direction.

2. Channels whose levels keep rising and falling together. A background whose bands fluctuate together masks 12 to 20 dB less in humans, starlings, dolphins and gerbils; humans, macaques and ferrets detect components that keep recurring together among random tones [37125] [29018] [37071] [37069] [37421] [37533]. Wind, traffic and crowds fluctuate this way; the Sound unit joins channels only at one shared start. Needs a running correlation of channel levels over roughly 100 to 400 ms, so that co-varying channels count as one background and a sound in its dips is kept.

3. Time between successive starts, and whether it is even. Frog midbrain cells count correctly spaced pulses and females respond far less after one wrong interval; rats and mice tell even from uneven spacing; preterm and newborn brains register a tone that comes early [28912] [28114] [29146] [39902] [40104] [40198]. Footsteps, machines and alarms are runs of separate Sound units; Flutter measures swelling only inside one unit. Needs the time since the previous start in the same channels, kept across ticks, and a comparison of successive intervals.

4. Linking successive sounds into one line by closeness. Humans, starlings, budgerigars and zebra finches hear alternating sounds as one line or two depending on frequency separation (from about 1 semitone) and the gap between like sounds; level (about 3 dB), timbre and direction (about 8 deg) also split them; the split builds over about 10 s and resets after silence [53063] [36312] [36271] [36275] [23987] [18648]. No candidate links one unit to the next; the page leaves that to matching. The reports give the rule matching would need: nearer in Center, Level, Spectral shape and Direction, and sooner after the last like unit, means the same line.

5. Roughness: loudness fluttering 30 to 150 times a second, as when two components beat inside one channel. At equal level it is the best predictor of which sounds adults judge salient, and it is disliked or heard as unstable in every human group tested [17584] [17599] [17810] [18269]; there is no infant, animal or cell test, and mice prefer rough sounds [17776]. Needs Flutter's analysis extended to 150 per second and routed to saliency; 5 ms steps reach only 100.

6. Direction-dependent coloring of the spectrum by an outer ear. Humans, cats and chinchillas use the peaks and notches the outer ear adds for up-down and front-back, lose them when it is removed or the spectrum is flattened, and relearn within weeks when the ear's shape changes [21486] [21505] [21482] [21597] [21465]. It would settle front/back for sounds too brief for a head turn. Needs hardware the robot lacks: an asymmetric shell around each microphone, channels above the present 6.5 kHz top (the cat's notch lies at 5-18 kHz), and learning of the pairing.

7. Long-run statistics of steady noise-like sound (rain, wind, a crowd). Listeners keep averages over one to several seconds of each band's level distribution, between-band correlations and modulation power, and lose the moment-to-moment detail [20452] [20429] [20434]; this is one laboratory line plus one outside replication read as an abstract [77169]. A steady background becomes one slowly changing set of values instead of a run of units. Needs running averages over seconds, per channel and between channels.

8. Distance from the change in a sound's Direction as the listener moves. Blindfolded adults judged depth to about 20 cm after moving 23 cm sideways themselves, worse when moved passively ([25254], one full-text study of 12; [25215], abstract). The candidate Approach says two microphones give no reading of distance; a walking robot gets one from the Direction Delta per step. Needs Direction and its own displacement from Action.

9. Delay between an own sound and its echo. Bats of four species have cells tuned to call-echo delay and resolve 1 to 3 cm; blind people using mouth clicks detect 3 cm at 50 cm [9787] [8105] [14716] [26162]. Gives obstacle range in the dark. Needs a brief emitted sound of known timing (a click, or its own footfall) and a listening window of about 6 ms per meter.

## 3. On the candidate list but weakly grounded

Each entry names the candidate, then what the reports support instead.

1. Spectral shape (Spread and Slope). No report shows any listener extracting a spectral slope; its one mention is as a yardstick for a phase effect [18289]. Bandwidth rests on newborns reacting to noise and hardly to tones [48059] and one laboratory's monkey cells [11875]. Listeners and trained animals use where the peaks sit (the centroid, which is the candidate Center, and formant positions) and narrow notches and edges [53260] [21230] [7089].

2. Pitch and Harmonicity by comparing each channel with a delayed copy of itself. The support is cat nerve recordings under anesthesia, never tested in behavior: the commonest spike interval matches human pitch but fails above about 1,300 Hz (the candidate goes to 4,000) and does not favor the low harmonics that dominate human pitch [17386] [1537]. Timing delivered to the wrong cochlear place gave no pitch in 3 of 4 listeners, and pitch survives with every harmonic above 6 kHz [17472] [1407]; ferrets and chinchillas do lean on envelope repetition [66] [110]. Harmonicity as one number has no evidence; what is supported is that a low component mistuned by 1 to 3% is heard out [37466].

3. Direction as an angle from a formula. No station computes an angle from ear spacing. The pairing of cue values with places is set by experience and readjusts within weeks in young owls, adult ferrets and adult humans [24119] [24229] [21465]; mammal midbrain maps use level and spectral cues, not time difference [21578]; cortex has no map of space [11777]. This favors the alternative the candidate names: pass Time difference and Level difference on unconverted.

4. Own sounds with no feature extractor and no turning-down. The best-supported operation is the one the candidate sets aside: during any movement, responses to all sounds fall (36% in mouse midbrain) with no training, and tones are detected worse while running [32119] [31208] [31492]. The learned cancelling of one expected sound, which the candidate relies on, comes from one laboratory line and takes days of pairing [31492] [31364]; a second laboratory confirms only cells that fire when a movement-tied tone is silenced [31584]. No animal was tested at first hearing.

5. Rarity as saliency from tiring channels. The cell effect is solid from the midbrain upward: third-octave channels adapt, still at 2 s and no longer at 4 s [41130] [41251] [41903]. The link to attention is missing: no study ties it to behavior in a mammal, predictable or uninformative rare sounds do not distract [42761] [44704], about half of the human change response exceeds what rarity explains [17397], and at equal level roughness predicts saliency [17584].

6. Duration as a precise number. Judgments are coarse (a 24% change for rats, about 100% for mice [2377] [15458]) and duration-tuned cells were never tested against behavior [15290]. One mouse study supports measuring from start to stop: silencing cortex just after onset or offset, not in between, impaired the judgment [15190].

7. Glide rate. Direction of a glide is well supported [10777] [10784] [59791]; cells selective for rate come from one group [5703], and the candidate's delay-and-compare is one of four disputed mechanisms. Shared gliding does not bind components [15882], so Glide should not become a joining rule.

Two candidates are sound in principle but not in their numbers. Sound unit: components fuse when they start within 20 to 40 ms, not 10 [37448] [11136] [36366]; an older sound continuing under a newer one matches the continuity finding, which needs the newer sound to be able to mask the older and no 50 ms silence between [70467]. Echoes: the first arrival dominates from about 1 ms to 10 ms or more and again at every rising envelope, the later arrival is weakened, not erased, and human newborns do not show it [25965] [24129] [12691].

## References

Numbers are this survey's library numbers.

- 15: Sumner CJ, Wells TT, Bergevin C and others (2018). Mammalian behavior and physiology converge to confirm sharper cochlear tuning in humans. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1810766115
- 66: Walker KM, Gonzalez R, Kang JZ and others (2019). Across-species differences in pitch perception are consistent with differences in cochlear filtering. eLife. https://doi.org/10.7554/elife.41626
- 110: Shofner WP, Chaney M (2013). Processing pitch in a nonhuman mammal (Chinchilla laniger). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/a0029734
- 220: Joris PX, Yin TC (1992). Responses to amplitude-modulated tones in the auditory nerve of the cat. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402757
- 1169: Palmer AR, Russell IJ (1986). Phase-locking in the cochlear nerve of the guinea-pig and its relation to the receptor potential of inner hair-cells. Hearing research. https://doi.org/10.1016/0378-5955(86)90002-x
- 1336: Wen B, Wang GI, Dean I and others (2009). Dynamic range adaptation to sound level statistics in the auditory nerve. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.5610-08.2009
- 1407: Oxenham AJ, Micheyl C, Keebler MV and others (2011). Pitch perception beyond the traditional existence region of pitch. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1015291108
- 1449: Verschooten E, Desloovere C, Joris PX (2018). High-resolution frequency tuning but not temporal coding in the human cochlea. PLoS biology. https://doi.org/10.1371/journal.pbio.2005164
- 1537: Cedolin L, Delgutte B (2005). Pitch of complex tones: rate-place and interspike interval representations in the auditory nerve. Journal of neurophysiology. https://doi.org/10.1152/jn.01114.2004
- 2377: Pai S, Erlich JC, Kopec C and others (2011). Minimal impairment in a rat model of duration discrimination following excitotoxic lesions of primary auditory and prefrontal cortices. Frontiers in systems neuroscience. https://doi.org/10.3389/fnsys.2011.00074
- 2436: Schneider BA, Morrongiello BA, Trehub SE (1990). Size of critical band in infants, children, and adults. Journal of experimental psychology. Human perception and performance. https://doi.org/10.1037//0096-1523.16.3.642
- 2750: Sinnott JM, Petersen MR, Hopp SL (1985). Frequency and intensity discrimination in humans and monkeys. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.392654
- 2793: Viemeister NF (1983). Auditory intensity discrimination at high frequencies in the presence of noise. Science (New York, N.Y.). https://doi.org/10.1126/science.6612337
- 3112: Ruggero MA, Rich NC, Recio A and others (1997). Basilar-membrane responses to tones at the base of the chinchilla cochlea. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.418265
- 3196: Petkov CI, O'Connor KN, Sutter ML (2003). Illusory sound perception in macaque monkeys. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.23-27-09155.2003
- 5703: Williams AJ, Fuzessery ZM (2012). Multiple mechanisms shape FM sweep rate selectivity: complementary or redundant?. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2012.00054
- 6223: Wang X, Lu T, Bendor D and others (2008). Neural coding of temporal information in auditory thalamus and cortex. Neuroscience. https://doi.org/10.1016/j.neuroscience.2008.07.050
- 6332: Weible AP, Yavorska I, Wehr M (2020). A Cortico-Collicular Amplification Mechanism for Gap Detection. Cerebral cortex (New York, N.Y. : 1991). https://doi.org/10.1093/cercor/bhz328
- 6874: Lu HW, Smith PH, Joris PX (2022). Mammalian octopus cells are direction selective to frequency sweeps by excitatory synaptic sequence detection. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2203748119
- 6896: Cao XJ, McGinley MJ, Oertel D (2008). Connections and synaptic function in the posteroventral cochlear nucleus of deaf jerker mice. The Journal of comparative neurology. https://doi.org/10.1002/cne.21788
- 7089: Reiss LA, Young ED (2005). Spectral edge sensitivity in neural circuits of the dorsal cochlear nucleus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.4963-04.2005
- 7248: Felix RA, Fridberger A, Leijon S and others (2011). Sound rhythms are encoded by postinhibitory rebound spiking in the superior paraolivary nucleus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2450-11.2011
- 8105: Portfors CV, Wenstrup JJ (1999). Delay-tuned neurons in the inferior colliculus of the mustached bat: implications for analyses of target distance. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.82.3.1326
- 9005: McAlpine D, Jiang D, Shackleton TM and others (2000). Responses of neurons in the inferior colliculus to dynamic interaural phase cues: evidence for a mechanism of binaural adaptation. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.83.3.1356
- 9019: Palmer AR, Jiang D, McAlpine D (1999). Desynchronizing responses to correlated noise: A mechanism for binaural masking level differences at the inferior colliculus. Journal of neurophysiology. https://doi.org/10.1152/jn.1999.81.2.722
- 9787: Suga N, O'Neill WE, Manabe T (1978). Cortical neurons sensitive to combinations of information-bearing elements of biosonar signals in the mustache bat. Science (New York, N.Y.). https://doi.org/10.1126/science.644320
- 10272: Dent ML, Tollin DJ, Yin TC (2009). Influence of sound source location on the behavior and physiology of the precedence effect in cats. Journal of neurophysiology. https://doi.org/10.1152/jn.00129.2009
- 10280: Tollin DJ, Populin LC, Yin TC (2004). Neural correlates of the precedence effect in the inferior colliculus of behaving cats. Journal of neurophysiology. https://doi.org/10.1152/jn.00606.2004
- 10281: Mackey CA, Hauser S, Schoenhaut AM and others (2024). Hierarchical differences in the encoding of amplitude modulation in the subcortical auditory system of awake nonhuman primates. Journal of neurophysiology. https://doi.org/10.1152/jn.00329.2024
- 10777: Ohl FW, Wetzel W, Wagner T and others (1999). Bilateral ablation of auditory cortex in Mongolian gerbil affects discrimination of frequency modulated tones but not of pure tones. Learning & memory (Cold Spring Harbor, N.Y.). https://doi.org/10.1101/lm.6.4.347
- 10784: Rybalko N, Suta D, Nwabueze-Ogbo F and others (2006). Effect of auditory cortex lesions on the discrimination of frequency-modulated tones in rats. The European journal of neuroscience. https://doi.org/10.1111/j.1460-9568.2006.04688.x
- 10953: Yusuf PA, Hubka P, Tillein J and others (2017). Induced cortical responses require developmental sensory experience. Brain : a journal of neurology. https://doi.org/10.1093/brain/awx286
- 11136: Kline AM, Aponte DA, Tsukano H and others (2021). Inhibitory gating of coincidence-dependent sensory binding in secondary auditory cortex. Nature communications. https://doi.org/10.1038/s41467-021-24758-6
- 11180: Kalluri S, Depireux DA, Shamma SA (2008). Perception and cortical neural coding of harmonic fusion in ferrets. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2902178
- 11752: Sabat M, Gouyette H, Gaucher Q and others (2025). Neurons in auditory cortex integrate information within a constrained and context-invariant temporal window. Current biology : CB. https://doi.org/10.1016/j.cub.2025.11.011
- 11777: Wood KC, Town SM, Bizley JK (2019). Neurons in primary auditory cortex represent sound source location in a cue-invariant manner. Nature communications. https://doi.org/10.1038/s41467-019-10868-9
- 11859: Tian B, Reser D, Durham A and others (2001). Functional specialization in rhesus monkey auditory cortex. Science (New York, N.Y.). https://doi.org/10.1126/science.1058911
- 11875: Rauschecker JP, Tian B, Hauser M (1995). Processing of complex sounds in the macaque nonprimary auditory cortex. Science (New York, N.Y.). https://doi.org/10.1126/science.7701330
- 11922: Feng L, Wang X (2017). Harmonic template neurons in primate auditory cortex underlying complex sound processing. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1607519114
- 12028: Schnupp JW, Garcia-Lazaro JA, Lesica NA (2015). Periodotopy in the gerbil inferior colliculus: local clustering rather than a gradient map. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2015.00037
- 12691: Clifton RK, Morrongiello BA, Kulig JW and others (1981). Newborns' orientation toward sound: possible implications for cortical development. Child development. https://doi.org/10.2307/1129084
- 14342: Zeng FG, Kong YY, Michalewski HJ and others (2005). Perceptual consequences of disrupted auditory nerve activity. Journal of neurophysiology. https://doi.org/10.1152/jn.00985.2004
- 14474: Syka J, Rybalko N, Mazelova J and others (2002). Gap detection threshold in the rat before and after auditory cortex ablation. Hearing research. https://doi.org/10.1016/s0378-5955(02)00578-6
- 14490: Walton JP, Frisina RD, Ison JR and others (1997). Neural correlates of behavioral gap detection in the inferior colliculus of the young CBA mouse. Journal of comparative physiology. A, Sensory, neural, and behavioral physiology. https://doi.org/10.1007/s003590050103
- 14532: Sun W, Tang L, Allman BL (2011). Environmental noise affects auditory temporal processing development and NMDA-2B receptor expression in auditory cortex. Behavioural brain research. https://doi.org/10.1016/j.bbr.2010.11.028
- 14577: Faure PA, Fremouw T, Casseday JH and others (2003). Temporal masking reveals properties of sound-evoked inhibition in duration-tuned neurons of the inferior colliculus. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.23-07-03052.2003
- 14716: Riquimaroux H, Gaioni SJ, Suga N (1991). Cortical computational maps control auditory perception. Science (New York, N.Y.). https://doi.org/10.1126/science.1990432
- 14780: Aponte DA, Handy G, Kline AM and others (2021). Recurrent network dynamics shape direction selectivity in primary auditory cortex. Nature communications. https://doi.org/10.1038/s41467-020-20590-6
- 14791: Kossl M, Voss C, Mora EC and others (2012). Auditory cortex of newborn bats is prewired for echolocation. Nature communications. https://doi.org/10.1038/ncomms1782
- 15020: Fallon JB, Shepherd RK, Nayagam DA and others (2014). Effects of deafness and cochlear implant use on temporal response characteristics in cat primary auditory cortex. Hearing research. https://doi.org/10.1016/j.heares.2014.06.001
- 15076: Scholl B, Gao X, Wehr M (2010). Nonoverlapping sets of synapses drive on responses and off responses in auditory cortex. Neuron. https://doi.org/10.1016/j.neuron.2010.01.020
- 15190: Li H, Wang J, Liu G and others (2021). Phasic Off responses of auditory cortex underlie perception of sound duration. Cell reports. https://doi.org/10.1016/j.celrep.2021.109003
- 15290: Brand A, Urban R, Grothe B (2000). Duration tuning in the mouse auditory midbrain. Journal of neurophysiology. https://doi.org/10.1152/jn.2000.84.4.1790
- 15458: Klink KB, Klump GM (2004). Duration discrimination in the mouse (Mus musculus). Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-004-0561-0
- 15648: Trainor LJ, Samuel SS, Desjardins RN and others (2001). Measuring temporal resolution in infants using mismatch negativity. Neuroreport. https://doi.org/10.1097/00001756-200108080-00031
- 15696: Ewert SD, Dau T (2000). Characterizing frequency selectivity for envelope fluctuations. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1288665
- 15882: Carlyon RP (1991). Discriminating between coherent and incoherent frequency modulation of complex tones. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.400468
- 17386: Cariani PA, Delgutte B (1996). Neural correlates of the pitch of complex tones. I. Pitch and pitch salience. Journal of neurophysiology. https://doi.org/10.1152/jn.1996.76.3.1698
- 17397: Maess B, Jacobsen T, Schroger E and others (2007). Localizing pre-attentive auditory memory-based comparison: magnetic mismatch negativity to pitch change. NeuroImage. https://doi.org/10.1016/j.neuroimage.2007.05.040
- 17464: Lau BK, Oxenham AJ, Werner LA (2021). Infant Pitch and Timbre Discrimination in the Presence of Variation in the Other Dimension. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-021-00807-1
- 17472: Oxenham AJ, Bernstein JG, Penagos H (2004). Correct tonotopic representation is necessary for complex pitch perception. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0306958101
- 17485: Bendixen A, Haden GP, Nemeth R and others (2015). Newborn infants detect cues of concurrent sound segregation. Developmental neuroscience. https://doi.org/10.1159/000370237
- 17518: Darwin CJ, Ciocca V, Sandell GJ (1994). Effects of frequency and amplitude modulation on the pitch of a complex tone with a mistuned harmonic. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.409832
- 17568: Hukin RW, Darwin CJ (1995). Comparison of the effect of onset asynchrony on auditory grouping in pitch matching and vowel identification. Perception & psychophysics. https://doi.org/10.3758/bf03206505
- 17584: Zhao S, Yum NW, Benjamin L and others (2019). Rapid Ocular Responses Are Modulated by Bottom-up-Driven Auditory Salience. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0776-19.2019
- 17599: Arnal LH, Flinker A, Kleinschmidt A and others (2015). Human screams occupy a privileged niche in the communication soundscape. Current biology : CB. https://doi.org/10.1016/j.cub.2015.06.043
- 17776: Postal O, Dupont T, Bakay W and others (2020). Spontaneous Mouse Behavior in Presence of Dissonance and Acoustic Roughness. Frontiers in behavioral neuroscience. https://doi.org/10.3389/fnbeh.2020.588834
- 17810: Bouvier B, Susini P, Marquis-Favre C and others (2023). Revealing the stimulus-driven component of attention through modulations of auditory salience by timbre attributes. Scientific reports. https://doi.org/10.1038/s41598-023-33496-2
- 17951: Arenillas-Alcon S, Costa-Faidella J, Ribas-Prats T and others (2021). Neural encoding of voice pitch and formant structure at birth as revealed by frequency-following responses. Scientific reports. https://doi.org/10.1038/s41598-021-85799-x
- 18269: McPherson MJ, Dolan SE, Durango A and others (2020). Perceptual fusion of musical notes by native Amazonians suggests universal representations of musical intervals. Nature communications. https://doi.org/10.1038/s41467-020-16448-6
- 18289: Plomp R, Steeneken HJ (1969). Effect of phase on the timbre of complex tones. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1911705
- 18442: Liberman MC (1978). Auditory-nerve response from cats raised in a low-noise chamber. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.381736
- 18648: van Noorden LP (1977). Minimun differences of level and frequency for perceptual fission of tone sequences ABAB. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.381388
- 19143: Zhai X, Khatami F, Sadeghi M and others (2020). Distinct neural ensemble response statistics are associated with recognition and discrimination of natural sound textures. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2005644117
- 20429: McDermott JH, Schemitsch M, Simoncelli EP (2013). Summary statistics in auditory perception. Nature neuroscience. https://doi.org/10.1038/nn.3347
- 20434: McWalter R, McDermott JH (2018). Adaptive and Selective Time Averaging of Auditory Scenes. Current biology : CB. https://doi.org/10.1016/j.cub.2018.03.049
- 20452: McDermott JH, Simoncelli EP (2011). Sound texture perception via statistics of the auditory periphery: evidence from sound synthesis. Neuron. https://doi.org/10.1016/j.neuron.2011.06.032
- 20723: Kuhl PK, Miller JD (1975). Speech perception by the chinchilla: voiced-voiceless distinction in alveolar plosive consonants. Science (New York, N.Y.). https://doi.org/10.1126/science.1166301
- 21063: Burdick CK, Miller JD (1975). Speech perception by the chinchilla: discrimination of sustained /a/ and /i/. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.380686
- 21230: Town SM, Atilgan H, Wood KC and others (2015). The role of spectral cues in timbre discrimination by ferrets and humans. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4916690
- 21310: Park TJ, Grothe B, Pollak GD and others (1996). Neural delays shape selectivity to interaural intensity differences in the lateral superior olive. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.16-20-06554.1996
- 21444: Fan L, Henry KS, Carney LH (2022). Responses to dichotic tone-in-noise stimuli in the inferior colliculus. Frontiers in neuroscience. https://doi.org/10.3389/fnins.2022.997656
- 21465: Hofman PM, Van Riswick JG, Van Opstal AJ (1998). Relearning sound localization with new ears. Nature neuroscience. https://doi.org/10.1038/1633
- 21482: Heffner RS, Koay G, Heffner HE (1996). Sound localization in chinchillas, III: Effect of pinna removal. Hearing research. https://doi.org/10.1016/s0378-5955(96)00074-3
- 21486: Middlebrooks JC (1992). Narrow-band sound localization related to external ear acoustics. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.404400
- 21505: Huang AY, May BJ (1996). Sound orientation behavior in cats. II. Mid-frequency spectral cues for sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.416293
- 21578: Ito S, Si Y, Feldheim DA and others (2020). Spectral cues are necessary to encode azimuthal auditory space in the mouse superior colliculus. Nature communications. https://doi.org/10.1038/s41467-020-14897-7
- 21597: Langendijk EH, Bronkhorst AW (2002). Contribution of spectral cues to human sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1501901
- 21678: Carr CE, Konishi M (1990). A circuit for detection of interaural time differences in the brain stem of the barn owl. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.10-10-03227.1990
- 21717: van der Heijden M, Lorteije JA, Plauska A and others (2013). Directional hearing by linear summation of binaural inputs at the medial superior olive. Neuron. https://doi.org/10.1016/j.neuron.2013.04.028
- 21838: Hancock KE, Noel V, Ryugo DK and others (2010). Neural coding of interaural time differences with bilateral cochlear implants: effects of congenital deafness. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.3213-10.2010
- 21841: Yin TC, Chan JC, Carney LH (1987). Effects of interaural time delays of noise stimuli on low-frequency cells in the cat's inferior colliculus. III. Evidence for cross-correlation. Journal of neurophysiology. https://doi.org/10.1152/jn.1987.58.3.562
- 21980: Hartmann WM, Dunai L, Qu T (2013). Interaural time difference thresholds as a function of frequency. Advances in experimental medicine and biology. https://doi.org/10.1007/978-1-4614-1590-9_27
- 22077: Gabriel KJ, Colburn HS (1981). Interaural correlation discrimination: i. bandwidth and level dependence. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.385821
- 22134: Grantham DW, Wightman FL (1979). Detectability of a pulsed tone in the presence of a masker with time-varying interaural correlation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.382915
- 22699: Boudreau JC, Tsuchitani C (1968). Binaural interaction in the cat superior olive S segment. Journal of neurophysiology. https://doi.org/10.1152/jn.1968.31.3.442
- 23902: Knudsen EI, Knudsen PF (1996). Contribution of the forebrain archistriatal gaze fields to auditory orienting behavior in the barn owl. Experimental brain research. https://doi.org/10.1007/bf00242901
- 23987: Middlebrooks JC, Onsan ZA (2012). Stream segregation with high spatial acuity. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4764879
- 24119: Knudsen EI, Knudsen PF (1990). Sensitive and critical periods for visual calibration of sound localization by barn owls. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.10-01-00222.1990
- 24129: Nelson BS, Takahashi TT (2008). Independence of echo-threshold and echo-delay in the barn owl. PloS one. https://doi.org/10.1371/journal.pone.0003598
- 24229: Kacelnik O, Nodal FR, Parsons CH and others (2006). Training-induced plasticity of auditory localization in adult mammals. PLoS biology. https://doi.org/10.1371/journal.pbio.0040071
- 24527: Lomber SG, Payne BR, Cornwell P (2001). Role of the superior colliculus in analyses of space: superficial and intermediate layer contributions to visual orienting, auditory orienting, and visuospatial discriminations during unilateral and bilateral deactivations. The Journal of comparative neurology. https://doi.org/10.1002/cne.1396
- 24813: Devore S, Ihlefeld A, Hancock K and others (2009). Accurate sound localization in reverberant environments is mediated by robust encoding of spatial cues in the auditory midbrain. Neuron. https://doi.org/10.1016/j.neuron.2009.02.018
- 25151: Zahorik P (2002). Direct-to-reverberant energy ratio sensitivity. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1506692
- 25215: Ashmead DH, Davis DL, Northington A (1995). Contribution of listeners' approaching motion to auditory distance perception. Journal of experimental psychology. Human perception and performance. https://doi.org/10.1037//0096-1523.21.2.239
- 25254: Genzel D, Schutte M, Brimijoin WO and others (2018). Psychophysical evidence for auditory motion parallax. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1712058115
- 25602: Olsen KN, Stevens CJ (2010). Perceptual overestimation of rising intensity: is stimulus continuity necessary?. Perception. https://doi.org/10.1068/p6592
- 25965: Litovsky RY, Shinn-Cunningham BG (2001). Investigation of the relationship among three common measures of precedence: fusion, localization dominance, and discrimination suppression. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1328792
- 26162: Thaler L, De Vos HPJC, Kish D and others (2019). Human Click-Based Echolocation of Distance: Superfine Acuity and Dynamic Clicking Behaviour. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-019-00728-0
- 28114: Kamath VG, Mukhopadhyay A, Alluri RK and others (2026). Evidence that interval-counting neurons play a critical role in call recognition by Cope's gray treefrogs. Journal of comparative physiology. A, Neuroethology, sensory, neural, and behavioral physiology. https://doi.org/10.1007/s00359-025-01783-0
- 28161: Christensen-Dalsgaard J, Manley GA (2005). Directionality of the lizard ear. The Journal of experimental biology. https://doi.org/10.1242/jeb.01511
- 28284: Nolen TG, Hoy RR (1987). Postsynaptic inhibition mediates high-frequency selectivity in the cricket Teleogryllus oceanicus: implications for flight phonotaxis behavior. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.07-07-02081.1987
- 28912: Alluri RK, Rose GJ, McDowell J and others (2024). How auditory neurons count temporal intervals and decode information. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2404157121
- 29018: Klump GM, Langemann U (1995). Comodulation masking release in a songbird. Hearing research. https://doi.org/10.1016/0378-5955(95)00087-k
- 29146: Schwartz JJ, Huth K, Hunce R and others (2010). Effect of anomalous pulse timing on call discrimination by females of the gray treefrog (Hyla versicolor): behavioral correlates of neurobiology. The Journal of experimental biology. https://doi.org/10.1242/jeb.043372
- 31208: Schneider DM, Nelson A, Mooney R (2014). A synaptic and circuit basis for corollary discharge in the auditory cortex. Nature. https://doi.org/10.1038/nature13724
- 31364: Audette NJ, Zhou W, La Chioma A and others (2022). Precise movement-based predictions in the mouse auditory cortex. Current biology : CB. https://doi.org/10.1016/j.cub.2022.09.064
- 31492: Schneider DM, Sundararajan J, Mooney R (2018). A cortical filter that learns to suppress the acoustic consequences of movement. Nature. https://doi.org/10.1038/s41586-018-0520-5
- 31584: Solyga M, Keller GB (2025). Multimodal mismatch responses in mouse auditory cortex. eLife. https://doi.org/10.7554/elife.95398
- 32114: Mukherjee D, Chen CT, Kanold PO (2026). Self-vocalizations activate the developing auditory cortex via an intracortical pathway. Science advances. https://doi.org/10.1126/sciadv.aea2814
- 32119: Yang Y, Lee J, Kim G (2020). Integration of locomotion and auditory signals in the mouse inferior colliculus. eLife. https://doi.org/10.7554/elife.52228
- 33643: Groh JM, Trause AS, Underhill AM and others (2001). Eye position influences auditory responses in primate inferior colliculus. Neuron. https://doi.org/10.1016/s0896-6273(01)00222-7
- 34519: Nonaka S, Takahashi R, Enomoto K and others (1997). Lombard reflex during PAG-induced vocalization in decerebrate cats. Neuroscience research. https://doi.org/10.1016/s0168-0102(97)00097-7
- 34667: Wightman FL, Kistler DJ (1999). Resolution of front-back ambiguity in spatial hearing by listener and source movement. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.426899
- 34754: Brimijoin WO, Akeroyd MA (2012). The role of head movements and signal spectrum in an auditory front/back illusion. i-Perception. https://doi.org/10.1068/i7173sas
- 36172: Eramudugolla R, Irvine DR, McAnally KI and others (2005). Directed attention eliminates 'change deafness' in complex auditory scenes. Current biology : CB. https://doi.org/10.1016/j.cub.2005.05.051
- 36271: Itatani N, Klump GM (2014). Neural correlates of auditory streaming in an objective behavioral task. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1321487111
- 36275: Cai H, Screven LA, Dent ML (2018). Behavioral measurements of auditory streaming and build-up by budgerigars (Melopsittacus undulatus). The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.5054297
- 36312: Bregman AS, Ahad PA, Crum PA and others (2000). Effects of time intervals and tone durations on auditory stream segregation. Perception & psychophysics. https://doi.org/10.3758/bf03212114
- 36366: Geissler DB, Ehret G (2002). Time-critical integration of formants for perception of communication calls in mice. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.122606499
- 36422: Banno T, Shirley H, Fishman YI and others (2023). Changes in neural readout of response magnitude during auditory streaming do not correlate with behavioral choice in the auditory cortex. Cell reports. https://doi.org/10.1016/j.celrep.2023.113493
- 36738: Winkler I, Kushnerenko E, Horvath J and others (2003). Newborn infants can organize the auditory world. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.2031891100
- 37069: Ihlefeld A, Chen YW, Sanes DH (2016). Developmental Conductive Hearing Loss Reduces Modulation Masking Release. Trends in hearing. https://doi.org/10.1177/2331216516676255
- 37071: Branstetter BK, Finneran JJ (2008). Comodulation masking release in bottlenose dolphins (Tursiops truncatus). The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2918545
- 37125: Hall JW, Grose JH (1990). Comodulation masking release and auditory grouping. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.399957
- 37421: Teki S, Chait M, Kumar S and others (2013). Segregation of complex acoustic scenes based on temporal coherence. eLife. https://doi.org/10.7554/elife.00699
- 37448: Turgeon M, Bregman AS, Ahad PA (2002). Rhythmic masking release: contribution of cues for perceptual organization to the cross-spectral fusion of concurrent narrow-band noises. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1453450
- 37466: Moore BC, Glasberg BR, Peters RW (1986). Thresholds for hearing mistuned partials as separate tones in harmonic complexes. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.394043
- 37533: Schneider F, Balezeau F, Distler C and others (2021). Neuronal figure-ground responses in primate primary auditory cortex. Cell reports. https://doi.org/10.1016/j.celrep.2021.109242
- 38299: Petkov CI, O'Connor KN, Sutter ML (2007). Encoding of illusory continuity in primary auditory cortex. Neuron. https://doi.org/10.1016/j.neuron.2007.02.031
- 38319: Kobayasi KI, Usami A, Riquimaroux H (2012). Behavioral evidence for auditory induction in a species of rodent: Mongolian gerbil (Meriones unguiculatus). The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4763546
- 39381: Saffran JR, Aslin RN, Newport EL (1996). Statistical learning by 8-month-old infants. Science (New York, N.Y.). https://doi.org/10.1126/science.274.5294.1926
- 39592: Vavatzanidis NK, Murbe D, Friederici A and others (2015). The Basis for Language Acquisition: Congenitally Deaf Infants Discriminate Vowel Length in the First Months after Cochlear Implantation. Journal of cognitive neuroscience. https://doi.org/10.1162/jocn_a_00868
- 39902: Celma-Miralles A, Toro JM (2020). Discrimination of temporal regularity in rats (Rattus norvegicus) and humans (Homo sapiens). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/com0000202
- 40104: Perrodin C, Verzat C, Bendor D (2023). Courtship behaviour reveals temporal regularity is a critical social cue in mouse communication. eLife. https://doi.org/10.7554/elife.86464
- 40198: Edalati M, Mahmoudzadeh M, Ghostine G and others (2022). Preterm neonates distinguish rhythm violation through a hierarchy of cortical processing. Developmental cognitive neuroscience. https://doi.org/10.1016/j.dcn.2022.101168
- 41130: Taaseh N, Yaron A, Nelken I (2011). Stimulus-specific adaptation and deviance detection in the rat auditory cortex. PloS one. https://doi.org/10.1371/journal.pone.0023369
- 41220: Ulanovsky N, Las L, Nelken I (2003). Processing of low-probability sounds by cortical neurons. Nature neuroscience. https://doi.org/10.1038/nn1032
- 41251: Ayala YA, Perez-Gonzalez D, Duque D and others (2012). Frequency discrimination and stimulus deviance in the inferior colliculus and cochlear nucleus. Frontiers in neural circuits. https://doi.org/10.3389/fncir.2012.00119
- 41903: Jamali S, Bagur S, Bremont E and others (2024). Parallel mechanisms signal a hierarchy of sequence structure violations in the auditory cortex. eLife. https://doi.org/10.7554/elife.102702
- 41956: Lao-Rodriguez AB, Przewrocki K, Perez-Gonzalez D and others (2023). Neuronal responses to omitted tones in the auditory brain: A neuronal correlate for predictive coding. Science advances. https://doi.org/10.1126/sciadv.abq8657
- 42761: Sussman E, Winkler I, Schroger E (2003). Top-down control over involuntary attention switching in the auditory modality. Psychonomic bulletin & review. https://doi.org/10.3758/bf03196525
- 43279: Lee Y, Lopez DE, Meloni EG and others (1996). A primary acoustic startle pathway: obligatory role of cochlear root neurons and the nucleus reticularis pontis caudalis. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.16-11-03775.1996
- 44704: Parmentier FB, Elsley JV, Ljungberg JK (2010). Behavioral distraction by auditory novelty is not only about novelty: the role of the distracter's informational value. Cognition. https://doi.org/10.1016/j.cognition.2010.03.002
- 46137: Clause A, Kim G, Sonntag M and others (2014). The precise temporal pattern of prehearing spontaneous activity is necessary for tonotopic map refinement. Neuron. https://doi.org/10.1016/j.neuron.2014.04.001
- 48059: Turkewitz G, Birch HG, Cooper KK (1972). Responsiveness to simple and complex auditory stimuli in the human newborn. Developmental psychobiology. https://doi.org/10.1002/dev.420050103
- 51773: Gordon KA, Deighton MR, Abbasalipour P and others (2014). Perception of binaural cues develops in children who are deaf through bilateral cochlear implantation. PloS one. https://doi.org/10.1371/journal.pone.0114841
- 52932: Mills A (1958). On the Minimum Audible Angle. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1909553
- 52933: Mershon D, King L (1975). Intensity and reverberation as factors in the auditory perception of egocentric distance. Perception &amp; Psychophysics. https://doi.org/10.3758/bf03204113
- 52969: David Y. Chung, Francis B. Colavita (1976). Periodicity pitch perception and its upper frequency limit in cats. Perception & Psychophysics. https://doi.org/10.3758/bf03208278
- 53063: Leon P. A. S. van Noorden (1975). Temporal coherence in the perception of tone sequences (doctoral thesis, Eindhoven). TU/e Repository. https://doi.org/10.6100/ir152538
- 53212: Franken TP, Roberts MT, Wei L and others (2015). In vivo coincidence detection in mammalian sound localization generates phase delays. Nature neuroscience. https://doi.org/10.1038/nn.3948
- 53260: Grey JM (1977). Multidimensional perceptual scaling of musical timbres. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.381428
- 59791: Ceballo Charpentier S (2019). Causal manipulations of auditory perception and learning strategies in the mouse auditory cortex. theses.fr (ABES). https://doi.org/10.70675/b3f6b8eaz17f6z4444z9b49zfa8ae5da3466
- 62390: Neuhoff J (2001). An Adaptive Bias in the Perception of Looming Auditory Motion. Ecological Psychology. https://doi.org/10.1207/s15326969eco1302_2
- 63129: Wallach H (1939). On Sound Localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1915985
- 67718: Wightman F, Kistler D, Andersen K (1994). Reassessment of the role of head movements in human sound localization. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.408750
- 70467: Warren R, Obusek C (1972). Auditory Induction: Illusory Continuity of the Fainter of Two Alternating Sounds. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1981315
- 77169: Berto M, Ricciardi E, Pietrini P and others (2021). Interactions Between Auditory Statistics Processing and Visual Experience Emerge Only in Late Development. iScience. https://doi.org/10.2139/ssrn.3874167

[15]: https://doi.org/10.1073/pnas.1810766115
[66]: https://doi.org/10.7554/elife.41626
[110]: https://doi.org/10.1037/a0029734
[220]: https://doi.org/10.1121/1.402757
[1169]: https://doi.org/10.1016/0378-5955(86)90002-x
[1336]: https://doi.org/10.1523/jneurosci.5610-08.2009
[1407]: https://doi.org/10.1073/pnas.1015291108
[1449]: https://doi.org/10.1371/journal.pbio.2005164
[1537]: https://doi.org/10.1152/jn.01114.2004
[2377]: https://doi.org/10.3389/fnsys.2011.00074
[2436]: https://doi.org/10.1037//0096-1523.16.3.642
[2750]: https://doi.org/10.1121/1.392654
[2793]: https://doi.org/10.1126/science.6612337
[3112]: https://doi.org/10.1121/1.418265
[3196]: https://doi.org/10.1523/jneurosci.23-27-09155.2003
[5703]: https://doi.org/10.3389/fncir.2012.00054
[6223]: https://doi.org/10.1016/j.neuroscience.2008.07.050
[6332]: https://doi.org/10.1093/cercor/bhz328
[6874]: https://doi.org/10.1073/pnas.2203748119
[6896]: https://doi.org/10.1002/cne.21788
[7089]: https://doi.org/10.1523/jneurosci.4963-04.2005
[7248]: https://doi.org/10.1523/jneurosci.2450-11.2011
[8105]: https://doi.org/10.1152/jn.1999.82.3.1326
[9005]: https://doi.org/10.1152/jn.2000.83.3.1356
[9019]: https://doi.org/10.1152/jn.1999.81.2.722
[9787]: https://doi.org/10.1126/science.644320
[10272]: https://doi.org/10.1152/jn.00129.2009
[10280]: https://doi.org/10.1152/jn.00606.2004
[10281]: https://doi.org/10.1152/jn.00329.2024
[10777]: https://doi.org/10.1101/lm.6.4.347
[10784]: https://doi.org/10.1111/j.1460-9568.2006.04688.x
[10953]: https://doi.org/10.1093/brain/awx286
[11136]: https://doi.org/10.1038/s41467-021-24758-6
[11180]: https://doi.org/10.1121/1.2902178
[11752]: https://doi.org/10.1016/j.cub.2025.11.011
[11777]: https://doi.org/10.1038/s41467-019-10868-9
[11859]: https://doi.org/10.1126/science.1058911
[11875]: https://doi.org/10.1126/science.7701330
[11922]: https://doi.org/10.1073/pnas.1607519114
[12028]: https://doi.org/10.3389/fncir.2015.00037
[12691]: https://doi.org/10.2307/1129084
[14342]: https://doi.org/10.1152/jn.00985.2004
[14474]: https://doi.org/10.1016/s0378-5955(02)00578-6
[14490]: https://doi.org/10.1007/s003590050103
[14532]: https://doi.org/10.1016/j.bbr.2010.11.028
[14577]: https://doi.org/10.1523/jneurosci.23-07-03052.2003
[14716]: https://doi.org/10.1126/science.1990432
[14780]: https://doi.org/10.1038/s41467-020-20590-6
[14791]: https://doi.org/10.1038/ncomms1782
[15020]: https://doi.org/10.1016/j.heares.2014.06.001
[15076]: https://doi.org/10.1016/j.neuron.2010.01.020
[15190]: https://doi.org/10.1016/j.celrep.2021.109003
[15290]: https://doi.org/10.1152/jn.2000.84.4.1790
[15458]: https://doi.org/10.1007/s00359-004-0561-0
[15648]: https://doi.org/10.1097/00001756-200108080-00031
[15696]: https://doi.org/10.1121/1.1288665
[15882]: https://doi.org/10.1121/1.400468
[17386]: https://doi.org/10.1152/jn.1996.76.3.1698
[17397]: https://doi.org/10.1016/j.neuroimage.2007.05.040
[17464]: https://doi.org/10.1007/s10162-021-00807-1
[17472]: https://doi.org/10.1073/pnas.0306958101
[17485]: https://doi.org/10.1159/000370237
[17518]: https://doi.org/10.1121/1.409832
[17568]: https://doi.org/10.3758/bf03206505
[17584]: https://doi.org/10.1523/jneurosci.0776-19.2019
[17599]: https://doi.org/10.1016/j.cub.2015.06.043
[17776]: https://doi.org/10.3389/fnbeh.2020.588834
[17810]: https://doi.org/10.1038/s41598-023-33496-2
[17951]: https://doi.org/10.1038/s41598-021-85799-x
[18269]: https://doi.org/10.1038/s41467-020-16448-6
[18289]: https://doi.org/10.1121/1.1911705
[18442]: https://doi.org/10.1121/1.381736
[18648]: https://doi.org/10.1121/1.381388
[19143]: https://doi.org/10.1073/pnas.2005644117
[20429]: https://doi.org/10.1038/nn.3347
[20434]: https://doi.org/10.1016/j.cub.2018.03.049
[20452]: https://doi.org/10.1016/j.neuron.2011.06.032
[20723]: https://doi.org/10.1126/science.1166301
[21063]: https://doi.org/10.1121/1.380686
[21230]: https://doi.org/10.1121/1.4916690
[21310]: https://doi.org/10.1523/jneurosci.16-20-06554.1996
[21444]: https://doi.org/10.3389/fnins.2022.997656
[21465]: https://doi.org/10.1038/1633
[21482]: https://doi.org/10.1016/s0378-5955(96)00074-3
[21486]: https://doi.org/10.1121/1.404400
[21505]: https://doi.org/10.1121/1.416293
[21578]: https://doi.org/10.1038/s41467-020-14897-7
[21597]: https://doi.org/10.1121/1.1501901
[21678]: https://doi.org/10.1523/jneurosci.10-10-03227.1990
[21717]: https://doi.org/10.1016/j.neuron.2013.04.028
[21838]: https://doi.org/10.1523/jneurosci.3213-10.2010
[21841]: https://doi.org/10.1152/jn.1987.58.3.562
[21980]: https://doi.org/10.1007/978-1-4614-1590-9_27
[22077]: https://doi.org/10.1121/1.385821
[22134]: https://doi.org/10.1121/1.382915
[22699]: https://doi.org/10.1152/jn.1968.31.3.442
[23902]: https://doi.org/10.1007/bf00242901
[23987]: https://doi.org/10.1121/1.4764879
[24119]: https://doi.org/10.1523/jneurosci.10-01-00222.1990
[24129]: https://doi.org/10.1371/journal.pone.0003598
[24229]: https://doi.org/10.1371/journal.pbio.0040071
[24527]: https://doi.org/10.1002/cne.1396
[24813]: https://doi.org/10.1016/j.neuron.2009.02.018
[25151]: https://doi.org/10.1121/1.1506692
[25215]: https://doi.org/10.1037//0096-1523.21.2.239
[25254]: https://doi.org/10.1073/pnas.1712058115
[25602]: https://doi.org/10.1068/p6592
[25965]: https://doi.org/10.1121/1.1328792
[26162]: https://doi.org/10.1007/s10162-019-00728-0
[28114]: https://doi.org/10.1007/s00359-025-01783-0
[28161]: https://doi.org/10.1242/jeb.01511
[28284]: https://doi.org/10.1523/jneurosci.07-07-02081.1987
[28912]: https://doi.org/10.1073/pnas.2404157121
[29018]: https://doi.org/10.1016/0378-5955(95)00087-k
[29146]: https://doi.org/10.1242/jeb.043372
[31208]: https://doi.org/10.1038/nature13724
[31364]: https://doi.org/10.1016/j.cub.2022.09.064
[31492]: https://doi.org/10.1038/s41586-018-0520-5
[31584]: https://doi.org/10.7554/elife.95398
[32114]: https://doi.org/10.1126/sciadv.aea2814
[32119]: https://doi.org/10.7554/elife.52228
[33643]: https://doi.org/10.1016/s0896-6273(01)00222-7
[34519]: https://doi.org/10.1016/s0168-0102(97)00097-7
[34667]: https://doi.org/10.1121/1.426899
[34754]: https://doi.org/10.1068/i7173sas
[36172]: https://doi.org/10.1016/j.cub.2005.05.051
[36271]: https://doi.org/10.1073/pnas.1321487111
[36275]: https://doi.org/10.1121/1.5054297
[36312]: https://doi.org/10.3758/bf03212114
[36366]: https://doi.org/10.1073/pnas.122606499
[36422]: https://doi.org/10.1016/j.celrep.2023.113493
[36738]: https://doi.org/10.1073/pnas.2031891100
[37069]: https://doi.org/10.1177/2331216516676255
[37071]: https://doi.org/10.1121/1.2918545
[37125]: https://doi.org/10.1121/1.399957
[37421]: https://doi.org/10.7554/elife.00699
[37448]: https://doi.org/10.1121/1.1453450
[37466]: https://doi.org/10.1121/1.394043
[37533]: https://doi.org/10.1016/j.celrep.2021.109242
[38299]: https://doi.org/10.1016/j.neuron.2007.02.031
[38319]: https://doi.org/10.1121/1.4763546
[39381]: https://doi.org/10.1126/science.274.5294.1926
[39592]: https://doi.org/10.1162/jocn_a_00868
[39902]: https://doi.org/10.1037/com0000202
[40104]: https://doi.org/10.7554/elife.86464
[40198]: https://doi.org/10.1016/j.dcn.2022.101168
[41130]: https://doi.org/10.1371/journal.pone.0023369
[41220]: https://doi.org/10.1038/nn1032
[41251]: https://doi.org/10.3389/fncir.2012.00119
[41903]: https://doi.org/10.7554/elife.102702
[41956]: https://doi.org/10.1126/sciadv.abq8657
[42761]: https://doi.org/10.3758/bf03196525
[43279]: https://doi.org/10.1523/jneurosci.16-11-03775.1996
[44704]: https://doi.org/10.1016/j.cognition.2010.03.002
[46137]: https://doi.org/10.1016/j.neuron.2014.04.001
[48059]: https://doi.org/10.1002/dev.420050103
[51773]: https://doi.org/10.1371/journal.pone.0114841
[52932]: https://doi.org/10.1121/1.1909553
[52933]: https://doi.org/10.3758/bf03204113
[52969]: https://doi.org/10.3758/bf03208278
[53063]: https://doi.org/10.6100/ir152538
[53212]: https://doi.org/10.1038/nn.3948
[53260]: https://doi.org/10.1121/1.381428
[59791]: https://doi.org/10.70675/b3f6b8eaz17f6z4444z9b49zfa8ae5da3466
[62390]: https://doi.org/10.1207/s15326969eco1302_2
[63129]: https://doi.org/10.1121/1.1915985
[67718]: https://doi.org/10.1121/1.408750
[70467]: https://doi.org/10.1121/1.1981315
[77169]: https://doi.org/10.2139/ssrn.3874167
