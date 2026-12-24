# Dossier: Pitch (repetition rate) and Harmonicity

How to read this. Numbers and grades come from the checked survey reports (pitch-periodicity-harmonicity, simultaneous-grouping-and-mixtures, ear-cochlea-nerve-frequency-level and the four development reports) unless a citation carries a mark: (abs) = abstract read for this dossier; (sum) = known from a web search summary only. Grades: ESTABLISHED, SUPPORTED, DISPUTED, UNTESTED, as in the reports. F0 = repetition rate of a periodic sound; its components at whole multiples of F0 are harmonics. A missing-fundamental sound has harmonics but no energy at F0. Resolved harmonics are low-numbered ones that each excite their own place in the cochlea. A1 = primary auditory cortex.

## Pitch (repetition rate)

### 1. In humans and animals

Extracted, and used in behavior: ESTABLISHED. People discriminate the pitch of a missing-fundamental sound to under 1% with resolved harmonics and 2 to 10% with unresolved ones; trained cats, macaques, marmosets, chinchillas, ferrets and starlings respond to it [52969] [17021] [17137] [3132] [66] [17047].

- Auditory nerve (cat, anesthetized): the commonest interval between spikes, pooled over 30 to 85 fibers, matched human pitch within 1% [17386]; it fails above F0 of about 1,300 Hz [1537]. Period in intervals: ESTABLISHED (cat, goldfish, bullfrog); match to pitch: SUPPORTED. Cell responses only.
- Ventral cochlear nucleus (guinea pig, anesthetized, 105 cells): a chopper cell's own firing rhythm enhances one period, 1.4 to 13 ms across chopper types and 0.5 to 4.6 ms in primary-like cells [6065] (abs). SUPPORTED; cell responses only.
- Inferior colliculus (midbrain): firing-rate tuning to modulation rate, 10 to 1,000 Hz in cat [14668], 160 to 1,500 Hz in 32% of 145 awake rabbit cells [14875]. ESTABLISHED as tuning to envelope rate, not to pitch.
- Cortex: cells tuned alike to a pure tone and a missing-fundamental sound: 53 in 3 awake marmosets, at the low-frequency border of A1 [11935]; 31 of 1,266 in anesthetized ferrets, scattered [11727]; none in the alert macaque auditory cortex that was surveyed [5681]. SUPPORTED (existence), DISPUTED (one region). Midbrain and thalamus were never tested with this criterion, so "first seen in cortex" is an absence of tests, not a negative result. Cortical lesions abolish it in 2 cats [18283] and impair it in people after right temporal removals that include Heschl's gyrus [16948]; the cells were never silenced.

Ferrets and chinchillas lean on envelope timing, people on resolved harmonics, marmosets on both [66] [110] [17326]. The lower limit is near 30 Hz in macaques and people [17320] (abs).

### 2. Does the robot's computation match

It matches what the nerve carries, not a mechanism found in any cell: as analyzed by the experimenters, pooled intervals of cat nerve resembled the autocorrelation of the waveform (low components) or of the envelope (high ones) [17386] (abs), and pooling over fibers corresponds to adding over channels.

Delays. No cell that compares a channel with a copy of itself delayed by 0.25 to 16.7 ms appears in the library. The delay lines found serve other comparisons: barn owl axons span the interaural time differences, a fraction of a millisecond [21638] (abs); mustached bat cells get delays over 4 ms from inhibition in the inferior colliculus and compare the outgoing call with its echo [26262] [26256] (abs). Periodicity recordings show the choppers' own rhythm and midbrain rate tuning instead. One laboratory does propose the comparison: a theory in which midbrain cells detect the coincidence of two differently delayed inputs [11345] (abs), resting on cat midbrain onset latencies that go with the period of the best modulation rate [14668]. That is a proposal fitted to recordings; no delay or coincidence was recorded directly.

Differences:
- People weight resolved harmonics by place: timing at the wrong cochlear place gave 3 of 4 listeners no F0 threshold [17472], and pitch survives with all harmonics above 6 kHz [1407]. The robot treats every channel alike, as ferrets and chinchillas mostly do.
- For unresolved harmonics people use only intervals between successive peaks: a pulse train alternating 4 and 6 ms was matched to 5.7 ms, never to its 10 ms period [17254] (abs) [40137] (abs). The robot would report 10 ms.
- A harmonic mistuned by 8% is left out of the pitch [17518]; the robot uses all the unit's channels.
- The range of 60 to 4,000 Hz starts above the 30 Hz lower limit and runs past the 1,300 Hz reach of nerve intervals in cat.

### 3. Before experience

(a) No experience of sound: pitch UNTESTED. Nearest, for pulse rate only: in neonatally deafened cats that never showed hearing, midbrain cells follow electrical pulse trains [7877] (abs, truncated); after 3 to 7 years of deafness the cutoff was 54 pulses per second, against 83 after passive stimulation [14942]. Ten patients deaf before age 4 had pulse-rate limens like later-deafened implant users [53052] (abs).

(b) At hearing onset or birth: kitten nerve fibers lock to the waveform only below about 600 Hz at days 7 to 10 and to about 4 kHz by week 3 [1485]. Human newborns, after months of hearing in the womb, follow voice F0 in the brainstem: in 34 newborns against 18 adults, tracking error and pitch strength did not differ, but the response at F0 was smaller (p = 0.003) and later [17951] (full text); Chinese adults exceeded Chinese neonates in pitch strength (p = 0.024) [11482] (abs); and in 13 infants followed from days 1 to 3 to 3 months, error fell and strength rose [11434] (abs). SUPPORTED that newborns follow F0; DISPUTED that they match adults. That is periodicity following, not shown to be heard pitch.

(c) First shown: missing-fundamental pitch at 3 months by behavior (90% of 21) [16942], with no scalp response in 29 three-month-olds [16939]: DISPUTED. Younger infants were not tested.

(d) Adults: about 1%.

Experience shown to matter: none for pitch (no deprivation or rearing study exists); for midbrain pulse following, deafness lowers it and stimulation restores it. Correlated only: early musical training with absolute pitch [18134]; the musician effect on brainstem following failed a preregistered replication [11548].

### 4. Not covered

- One pitch across different sounds: cortex; marmoset, ferret, human; SUPPORTED [11935] [11727].
- Single low harmonics by place: nerve (cat), midbrain (rabbit), A1 (macaque); SUPPORTED [1537] [17184] [18150].
- Pitch made by combining the two ears: above the first binaural stations; human; SUPPORTED [7513] [8996].
- Octave relation: people and rats; absent in marmosets; DISPUTED [17984] [17473] [18261].

### 5. Weakest points

- "No delayed-copy cell" is an absence in a library search, not a negative experiment; a modeling paper is titled "The case of the missing delay lines" (2006, DOI 10.1121/1.2195291) (sum; not evidence).
- The nerve-to-pitch match and the marmoset cells each rest on one laboratory.
- Category (a) holds only electrical pulse following; "deaf before 4" is not "never heard".

## Harmonicity

### 1. In humans and animals

The name covers two things: how strongly a sound repeats (pitch strength), and whether its components fit one harmonic series. Both are used in behavior.

- Behavior: people hear a harmonic mistuned by 1 to 3% as a separate tone, and use fit to one series to bind simultaneous components: ESTABLISHED [37466]. Ranking it second to a shared start is the grouping report's summary, not a graded finding. Ferrets detect 0.8 Hz of mistuning [17492]; gerbils 0.01 to 0.5%, probably from beats [37251]; zebra finches and budgerigars have lower thresholds than people, and the finches rely on phase [17191] (abs). Judged pitch strength of rippled noise rose with the height of the first autocorrelation peak [58341] (abs).
- Auditory nerve (cat): the share of pooled intervals at the period went with pitch strength, qualitatively [17386] [17441] (abs). Cell responses only.
- Inferior colliculus: a mistuned component gives a beat-like firing pattern across cells (chinchilla) [17425]; in awake rabbit, rate peaks at single harmonics are the same for inharmonic sounds [17184].
- Cortex: marmoset core cells respond more to harmonic combinations than to the sum of the parts [11922] (abs); in mouse secondary cortex silencing impaired a harmonic task, though cells responded alike to jittered stacks [11136]; macaque A1 responds more at the place of a mistuned component [17511]; ferret, 13 of 86 cells [11180]. Human non-primary cortex tracks pitch strength at equal temporal regularity; cochlear nucleus, midbrain and A1 do not [17448] (abs).

Cell findings: SUPPORTED.

### 2. Does the robot's computation match

For pitch strength the computation matches the nerve and behavior: peak height tracked judged pitch strength [58341] and the nerve's interval share [17441]. No cell computing it is known (see Pitch, on delays).

For fit to a harmonic series the animal evidence points to different inputs:
- Cortical cells respond to which frequency channels are active together at whole-number ratios and to how regular the spacing is, a place pattern [11922] (abs); the abstract reports no test that set place against timing, so "not timing" is this dossier's reading. Mouse secondary cortex was driven as strongly by frequency-jittered stacks as by harmonic ones (ratio 1.79 against 1.94, p = 0.278) [11136] (full text). In people the sense depends on resolved harmonics: it differs at equal temporal regularity [17448] and is lost in amusia while envelope pitch and beat detection are spared [2517] [17130]. An agreement peak is as high for unresolved harmonics as for resolved ones.
- The hearing system reports which component does not fit: at 3% a mistuned harmonic is heard alone, at 8% it leaves the pitch [17518]; fusion follows local harmonic ratio or equal spacing, not the pitch heard [17165]. One peak height per unit cannot say which channel is off.

The planned splitting of two hums by each channel's repetition rate corresponds to cell responses: in anesthetized cat cochlear nucleus each chopper locks to the F0 of the vowel dominating its channel [6080] (abs), as in guinea pig nerve [17436] (abs). In listeners one semitone of F0 difference adds 22% to identifying two vowels [37521], but below a semitone the gain comes mainly from beating [15653] (abs).

### 3. Before experience

(a) No experience of sound: UNTESTED. No deaf-born, silence-reared or noise-reared subject was tested for mistuning, fusion or pitch strength.

(b) Newborn: 41 human newborns aged 1 to 6 days, after months of hearing in the womb, gave a brain-potential difference to 8% mistuning that was significant with both conditions pooled (p < .01) and with an added onset delay (p = 0.033), and a trend for mistuning alone (p = 0.060) [17485] (full text). Newly hatched chicks, which hear in the egg, preferred consonance in one study [18050].

(c) First shown: no brain response at 2 months, a positive wave from 4 [17198]; looking behavior at 4 months [17197]; head turning at 6 months for 4%, not 2% [17536]. DISPUTED at birth, SUPPORTED from 4 months.

(d) Adults: 1 to 3%.

Experience shown to matter: none for detecting harmonicity. By rearing: rats given chords for about 3 weeks inside the critical period, not after, had a biased chord preference later [77667] (meeting abstract; preference, not detection). Correlated only: consonance preference follows exposure to Western harmony [17589], while fusion of consonant intervals is alike in Tsimane' and Boston listeners [18269]. Mouse harmonic-preferring networks existed before experimental exposure, but in normally reared adults [11136]. Nerve recordings did not bear out the proposal that harmonic templates form from any broadband sound [2551].

### 4. Not covered

- Which component is mistuned: inferior colliculus (chinchilla), A1 (macaque); SUPPORTED [17425] [17511].
- Roughness, the beating of two components in one cochlear filter: cortex locks to the beat rate; macaque, human; ESTABLISHED (Western adults) [17840] [18269].
- Consonance preference: human; follows exposure; ESTABLISHED, correlational [17589].
- Combination cells for particular call harmonics: bat midbrain and thalamus; SUPPORTED [26273] [8129].
- Harmonics 1 to 6 of each of two simultaneous vowels: macaque A1; SUPPORTED [18150].

### 5. Weakest points

- The peak-height reading rests on one cat laboratory (qualitative) and one rippled-noise study read as an abstract.
- Harmonic template cells come from one marmoset laboratory with no causal test; the mouse cells register synchrony as much as harmonicity.
- The newborn result is one study at p = 0.03 to 0.06, against a null at 2 months elsewhere; no deprivation study exists.

## References

Numbers are this survey's library numbers.

- 66: Walker KM, Gonzalez R, Kang JZ and others (2019). Across-species differences in pitch perception are consistent with differences in cochlear filtering. eLife. https://doi.org/10.7554/elife.41626
- 110: Shofner WP, Chaney M (2013). Processing pitch in a nonhuman mammal (Chinchilla laniger). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/a0029734
- 1407: Oxenham AJ, Micheyl C, Keebler MV and others (2011). Pitch perception beyond the traditional existence region of pitch. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1015291108
- 1485: Kettner RE, Feng JZ, Brugge JF (1985). Postnatal development of the phase-locked response to low frequency tones of auditory nerve fibers in the cat. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.05-02-00275.1985
- 1537: Cedolin L, Delgutte B (2005). Pitch of complex tones: rate-place and interspike interval representations in the auditory nerve. Journal of neurophysiology. https://doi.org/10.1152/jn.01114.2004
- 2517: Cousineau M, Oxenham AJ, Peretz I (2015). Congenital amusia: a cognitive disorder limited to resolved harmonics and with no peripheral basis. Neuropsychologia. https://doi.org/10.1016/j.neuropsychologia.2014.11.031
- 2551: Li YH, Joris PX (2023). Case reopened: A temporal basis for harmonic pitch templates in the early auditory system?a). The Journal of the Acoustical Society of America. https://doi.org/10.1121/10.0023969
- 3132: Shofner WP (2011). Perception of the missing fundamental by chinchillas in the presence of low-pass masking noise. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-010-0237-0
- 5681: Schwarz DW, Tomlinson RW (1990). Spectral response patterns of auditory cortex neurons to harmonic complex tones in alert monkey (Macaca mulatta). Journal of neurophysiology. https://doi.org/10.1152/jn.1990.64.1.282
- 6065: Winter IM, Wiegrebe L, Patterson RD (2001). The temporal representation of the delay of iterated rippled noise in the ventral cochlear nucleus of the guinea-pig. The Journal of physiology. https://doi.org/10.1111/j.1469-7793.2001.00553.x
- 6080: Keilson SE, Richards VM, Wyman BT and others (1997). The representation of concurrent vowels in the cat anesthetized ventral cochlear nucleus: evidence for a periodicity-tagged spectral representation. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.419859
- 7513: Gockel HE, Carlyon RP, Plack CJ (2011). Combination of spectral and binaurally created harmonics in a common central pitch processor. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-010-0250-3
- 7877: Snyder R, Leake P, Rebscher S and others (1995). Temporal resolution of neurons in cat inferior colliculus to intracochlear electrical stimulation: effects of neonatal deafening and chronic stimulation. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.73.2.449
- 8129: Olsen JF, Suga N (1991). Combination-sensitive neurons in the medial geniculate body of the mustached bat: encoding of relative velocity information. Journal of neurophysiology. https://doi.org/10.1152/jn.1991.65.6.1254
- 8996: Shackleton TM, Liu LF, Palmer AR (2009). Responses to diotic, dichotic, and alternating phase harmonic stimuli in the inferior colliculus of guinea pigs. Journal of the Association for Research in Otolaryngology : JARO. https://doi.org/10.1007/s10162-008-0149-4
- 11136: Kline AM, Aponte DA, Tsukano H and others (2021). Inhibitory gating of coincidence-dependent sensory binding in secondary auditory cortex. Nature communications. https://doi.org/10.1038/s41467-021-24758-6
- 11180: Kalluri S, Depireux DA, Shamma SA (2008). Perception and cortical neural coding of harmonic fusion in ferrets. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2902178
- 11345: Langner G (1997). Neural processing and representation of periodicity pitch. Acta oto-laryngologica. Supplementum. https://doi.org/10.3109/00016489709126147
- 11434: Jeng FC, Lin CD, Chou MS and others (2016). Development of Subcortical Pitch Representation in Three-Month-Old Chinese Infants. Perceptual and motor skills. https://doi.org/10.1177/0031512516631054
- 11482: Jeng FC, Hu J, Dickman B and others (2011). Cross-linguistic comparison of frequency-following responses to voice pitch in American and Chinese neonates and adults. Ear and hearing. https://doi.org/10.1097/aud.0b013e31821cc0df
- 11548: Whiteford KL, Baltzell LS, Chiu M and others (2025). Large-scale multi-site study shows no association between musical training and early auditory neural sound encoding. Nature communications. https://doi.org/10.1038/s41467-025-62155-5
- 11727: Tarka VM, Gaucher Q, Walker KMM (2026). Pitch selectivity in ferret auditory cortex. Current biology : CB. https://doi.org/10.1016/j.cub.2026.06.010
- 11922: Feng L, Wang X (2017). Harmonic template neurons in primate auditory cortex underlying complex sound processing. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1607519114
- 11935: Bendor D, Wang X (2005). The neuronal representation of pitch in primate auditory cortex. Nature. https://doi.org/10.1038/nature03867
- 14668: Langner G, Schreiner CE (1988). Periodicity coding in the inferior colliculus of the cat. I. Neuronal mechanisms. Journal of neurophysiology. https://doi.org/10.1152/jn.1988.60.6.1799
- 14875: Su Y, Delgutte B (2018). Pitch of Harmonic Complex Tones: Rate Coding of Envelope Repetition Rate in the Auditory Midbrain. Acta acustica united with acustica : the journal of the European Acoustics Association (EEIG). https://doi.org/10.3813/aaa.919239
- 14942: Vollmer M, Beitel RE, Schreiner CE and others (2017). Passive stimulation and behavioral training differentially transform temporal processing in the inferior colliculus and primary auditory cortex. Journal of neurophysiology. https://doi.org/10.1152/jn.00392.2016
- 15653: Culling JF, Darwin CJ (1994). Perceptual and computational separation of simultaneous vowels: cues arising from low-frequency beating. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.408543
- 16939: He C, Trainor LJ (2009). Finding the pitch of the missing fundamental in infants. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0157-09.2009
- 16942: Lau BK, Werner LA (2012). Perception of missing fundamental pitch by 3- and 4-month-old human infants. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4763991
- 16948: Zatorre RJ (1988). Pitch perception of complex tones and human temporal-lobe function. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.396834
- 17021: Tomlinson RW, Schwarz DW (1988). Perception of the missing fundamental in nonhuman primates. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.396833
- 17047: Cynx J, Shapiro M (1986). Perception of missing fundamental by a species of songbird (Sturnus vulgaris). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/0735-7036.100.4.356
- 17130: Cousineau M, McDermott JH, Peretz I (2012). The basis of musical consonance as revealed by congenital amusia. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1207989109
- 17137: Song X, Osmanski MS, Guo Y and others (2016). Complex pitch perception mechanisms are shared by humans and a New World monkey. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.1516120113
- 17165: Roberts B, Brunstrom JM (2003). Spectral pattern, harmonic relations, and the perceptual grouping of low-numbered components. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1605411
- 17184: Su Y, Delgutte B (2020). Robust Rate-Place Coding of Resolved Components in Harmonic and Inharmonic Complex Tones in Auditory Midbrain. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.2337-19.2020
- 17191: Lohr B, Dooling RJ (1998). Detection of changes in timbre and harmonicity in complex sounds by zebra finches (Taeniopygia guttata) and budgerigars (Melopsittacus undulatus). Journal of comparative psychology (Washington, D.C. : 1983). https://doi.org/10.1037/0735-7036.112.1.36
- 17197: Smith NA, Folland NA, Martinez DM and others (2017). Multisensory object perception in infancy: 4-month-olds perceive a mistuned harmonic as a separate auditory and visual object. Cognition. https://doi.org/10.1016/j.cognition.2017.01.016
- 17198: Folland NA, Butler BE, Payne JE and others (2015). Cortical representations sensitive to the number of perceived auditory objects emerge between 2 and 4 months of age: electrophysiological evidence. Journal of cognitive neuroscience. https://doi.org/10.1162/jocn_a_00764
- 17254: Carlyon RP, van Wieringen A, Long CJ and others (2002). Temporal pitch mechanisms in acoustic and electric hearing. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.1488660
- 17320: Joly O, Baumann S, Poirier C and others (2014). A perceptual pitch boundary in a non-human primate. Frontiers in psychology. https://doi.org/10.3389/fpsyg.2014.00998
- 17326: Osmanski MS, Song X, Wang X (2013). The role of harmonic resolvability in pitch perception in a vocal nonhuman primate, the common marmoset (Callithrix jacchus). The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0066-13.2013
- 17386: Cariani PA, Delgutte B (1996). Neural correlates of the pitch of complex tones. I. Pitch and pitch salience. Journal of neurophysiology. https://doi.org/10.1152/jn.1996.76.3.1698
- 17425: Sinex DG, Sabes JH, Li H (2002). Responses of inferior colliculus neurons to harmonic and mistuned complex tones. Hearing research. https://doi.org/10.1016/s0378-5955(02)00366-0
- 17436: Palmer AR (1990). The representation of the spectra and fundamental frequencies of steady-state single- and double-vowel sounds in the temporal discharge patterns of guinea pig cochlear-nerve fibers. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.400329
- 17441: Cariani PA, Delgutte B (1996). Neural correlates of the pitch of complex tones. II. Pitch shift, pitch ambiguity, phase invariance, pitch circularity, rate pitch, and the dominance region for pitch. Journal of neurophysiology. https://doi.org/10.1152/jn.1996.76.3.1717
- 17448: Penagos H, Melcher JR, Oxenham AJ (2004). A neural representation of pitch salience in nonprimary human auditory cortex revealed with functional magnetic resonance imaging. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.0383-04.2004
- 17472: Oxenham AJ, Bernstein JG, Penagos H (2004). Correct tonotopic representation is necessary for complex pitch perception. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.0306958101
- 17473: Wagner B, Toro JM, Mayayo F and others (2024). Do rats (Rattus norvegicus) perceive octave equivalence, a critical human cross-cultural aspect of pitch perception?. Royal Society open science. https://doi.org/10.1098/rsos.221181
- 17485: Bendixen A, Haden GP, Nemeth R and others (2015). Newborn infants detect cues of concurrent sound segregation. Developmental neuroscience. https://doi.org/10.1159/000370237
- 17492: Homma NY, Bajo VM, Happel MF and others (2016). Mistuning detection performance of ferrets in a go/no-go task. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.4954378
- 17511: Fishman YI, Steinschneider M (2010). Neural correlates of auditory scene analysis based on inharmonicity in monkey primary auditory cortex. The Journal of neuroscience : the official journal of the Society for Neuroscience. https://doi.org/10.1523/jneurosci.1780-10.2010
- 17518: Darwin CJ, Ciocca V, Sandell GJ (1994). Effects of frequency and amplitude modulation on the pitch of a complex tone with a mistuned harmonic. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.409832
- 17536: Folland NA, Butler BE, Smith NA and others (2012). Processing simultaneous auditory objects: infants' ability to detect mistuning in harmonic complexes. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.3651254
- 17589: McDermott JH, Schultz AF, Undurraga EA and others (2016). Indifference to dissonance in native Amazonians reveals cultural variation in music perception. Nature. https://doi.org/10.1038/nature18635
- 17840: Fishman YI, Reser DH, Arezzo JC and others (2000). Complex tone processing in primary auditory cortex of the awake monkey. I. Neural ensemble correlates of roughness. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.429460
- 17951: Arenillas-Alcon S, Costa-Faidella J, Ribas-Prats T and others (2021). Neural encoding of voice pitch and formant structure at birth as revealed by frequency-following responses. Scientific reports. https://doi.org/10.1038/s41598-021-85799-x
- 17984: Demany L, Armand F (1984). The perceptual reality of tone chroma in early infancy. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.391006
- 18050: Chiandetti C, Vallortigara G (2011). Chicks like consonant music. Psychological science. https://doi.org/10.1177/0956797611418244
- 18134: Deutsch D, Henthorn T, Marvin E and others (2006). Absolute pitch among American and Chinese conservatory students: prevalence differences, and evidence for a speech-related critical period. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.2151799
- 18150: Fishman YI, Micheyl C, Steinschneider M (2016). Neural Representation of Concurrent Vowels in Macaque Primary Auditory Cortex. eNeuro. https://doi.org/10.1523/eneuro.0071-16.2016
- 18261: Wagner B, Slipogor V, Oh J and others (2023). A comparison between common marmosets (Callithrix jacchus) and human infants sheds light on traits proposed to be at the root of human octave equivalence. Developmental science. https://doi.org/10.1111/desc.13395
- 18269: McPherson MJ, Dolan SE, Durango A and others (2020). Perceptual fusion of musical notes by native Amazonians suggests universal representations of musical intervals. Nature communications. https://doi.org/10.1038/s41467-020-16448-6
- 18283: Whitfield IC (1980). Auditory cortex and the pitch of complex tones. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.383889
- 21638: Carr CE, Konishi M (1988). Axonal delay lines for time measurement in the owl's brainstem. Proceedings of the National Academy of Sciences of the United States of America. https://doi.org/10.1073/pnas.85.21.8311
- 26256: Berkowitz A, Suga N (1989). Neural mechanisms of ranging are different in two species of bats. Hearing research. https://doi.org/10.1016/0378-5955(89)90017-8
- 26262: Saitoh I, Suga N (1995). Long delay lines for ranging are created by inhibition in the inferior colliculus of the mustached bat. Journal of neurophysiology. https://doi.org/10.1152/jn.1995.74.1.1
- 26273: Mittmann DH, Wenstrup JJ (1995). Combination-sensitive neurons in the inferior colliculus. Hearing research. https://doi.org/10.1016/0378-5955(95)00164-x
- 37251: Klinge A, Klump G (2010). Mistuning detection and onset asynchrony in harmonic complexes in Mongolian gerbils. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.3436552
- 37466: Moore BC, Glasberg BR, Peters RW (1986). Thresholds for hearing mistuned partials as separate tones in harmonic complexes. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.394043
- 37521: Shackleton TM, Meddis R (1992). The role of interaural time difference and fundamental frequency difference in the identification of concurrent vowel pairs. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.402811
- 40137: Kaernbach C, Demany L (1998). Psychophysical evidence against the autocorrelation theory of auditory temporal processing. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.423742
- 52969: David Y. Chung, Francis B. Colavita (1976). Periodicity pitch perception and its upper frequency limit in cats. Perception & Psychophysics. https://doi.org/10.3758/bf03208278
- 53052: Peter A. Busby, Y. C. Tong, Graeme M. Clark (1992). Psychophysical studies using a multiple-electrode cochlear implant in patients who were deafened early in life. International Journal of Audiology. https://doi.org/10.3109/00206099209072905
- 58341: Yost W (1996). Pitch strength of iterated rippled noise. The Journal of the Acoustical Society of America. https://doi.org/10.1121/1.416973
- 77667: Shiramatsu T, Takahashi H (2025). Critical period for neural representation of musical chords in the auditory cortex of rats. The Journal of the Acoustical Society of America. https://doi.org/10.1121/10.0040769

[66]: https://doi.org/10.7554/elife.41626
[110]: https://doi.org/10.1037/a0029734
[1407]: https://doi.org/10.1073/pnas.1015291108
[1485]: https://doi.org/10.1523/jneurosci.05-02-00275.1985
[1537]: https://doi.org/10.1152/jn.01114.2004
[2517]: https://doi.org/10.1016/j.neuropsychologia.2014.11.031
[2551]: https://doi.org/10.1121/10.0023969
[3132]: https://doi.org/10.1007/s10162-010-0237-0
[5681]: https://doi.org/10.1152/jn.1990.64.1.282
[6065]: https://doi.org/10.1111/j.1469-7793.2001.00553.x
[6080]: https://doi.org/10.1121/1.419859
[7513]: https://doi.org/10.1007/s10162-010-0250-3
[7877]: https://doi.org/10.1152/jn.1995.73.2.449
[8129]: https://doi.org/10.1152/jn.1991.65.6.1254
[8996]: https://doi.org/10.1007/s10162-008-0149-4
[11136]: https://doi.org/10.1038/s41467-021-24758-6
[11180]: https://doi.org/10.1121/1.2902178
[11345]: https://doi.org/10.3109/00016489709126147
[11434]: https://doi.org/10.1177/0031512516631054
[11482]: https://doi.org/10.1097/aud.0b013e31821cc0df
[11548]: https://doi.org/10.1038/s41467-025-62155-5
[11727]: https://doi.org/10.1016/j.cub.2026.06.010
[11922]: https://doi.org/10.1073/pnas.1607519114
[11935]: https://doi.org/10.1038/nature03867
[14668]: https://doi.org/10.1152/jn.1988.60.6.1799
[14875]: https://doi.org/10.3813/aaa.919239
[14942]: https://doi.org/10.1152/jn.00392.2016
[15653]: https://doi.org/10.1121/1.408543
[16939]: https://doi.org/10.1523/jneurosci.0157-09.2009
[16942]: https://doi.org/10.1121/1.4763991
[16948]: https://doi.org/10.1121/1.396834
[17021]: https://doi.org/10.1121/1.396833
[17047]: https://doi.org/10.1037/0735-7036.100.4.356
[17130]: https://doi.org/10.1073/pnas.1207989109
[17137]: https://doi.org/10.1073/pnas.1516120113
[17165]: https://doi.org/10.1121/1.1605411
[17184]: https://doi.org/10.1523/jneurosci.2337-19.2020
[17191]: https://doi.org/10.1037/0735-7036.112.1.36
[17197]: https://doi.org/10.1016/j.cognition.2017.01.016
[17198]: https://doi.org/10.1162/jocn_a_00764
[17254]: https://doi.org/10.1121/1.1488660
[17320]: https://doi.org/10.3389/fpsyg.2014.00998
[17326]: https://doi.org/10.1523/jneurosci.0066-13.2013
[17386]: https://doi.org/10.1152/jn.1996.76.3.1698
[17425]: https://doi.org/10.1016/s0378-5955(02)00366-0
[17436]: https://doi.org/10.1121/1.400329
[17441]: https://doi.org/10.1152/jn.1996.76.3.1717
[17448]: https://doi.org/10.1523/jneurosci.0383-04.2004
[17472]: https://doi.org/10.1073/pnas.0306958101
[17473]: https://doi.org/10.1098/rsos.221181
[17485]: https://doi.org/10.1159/000370237
[17492]: https://doi.org/10.1121/1.4954378
[17511]: https://doi.org/10.1523/jneurosci.1780-10.2010
[17518]: https://doi.org/10.1121/1.409832
[17536]: https://doi.org/10.1121/1.3651254
[17589]: https://doi.org/10.1038/nature18635
[17840]: https://doi.org/10.1121/1.429460
[17951]: https://doi.org/10.1038/s41598-021-85799-x
[17984]: https://doi.org/10.1121/1.391006
[18050]: https://doi.org/10.1177/0956797611418244
[18134]: https://doi.org/10.1121/1.2151799
[18150]: https://doi.org/10.1523/eneuro.0071-16.2016
[18261]: https://doi.org/10.1111/desc.13395
[18269]: https://doi.org/10.1038/s41467-020-16448-6
[18283]: https://doi.org/10.1121/1.383889
[21638]: https://doi.org/10.1073/pnas.85.21.8311
[26256]: https://doi.org/10.1016/0378-5955(89)90017-8
[26262]: https://doi.org/10.1152/jn.1995.74.1.1
[26273]: https://doi.org/10.1016/0378-5955(95)00164-x
[37251]: https://doi.org/10.1121/1.3436552
[37466]: https://doi.org/10.1121/1.394043
[37521]: https://doi.org/10.1121/1.402811
[40137]: https://doi.org/10.1121/1.423742
[52969]: https://doi.org/10.3758/bf03208278
[53052]: https://doi.org/10.3109/00206099209072905
[58341]: https://doi.org/10.1121/1.416973
[77667]: https://doi.org/10.1121/10.0040769
