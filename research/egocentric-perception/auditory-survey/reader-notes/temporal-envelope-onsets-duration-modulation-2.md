# Onsets, offsets, duration, gaps, amplitude and frequency modulation -- reading list 2 (45 papers)

Source-read marks. [full text] = I read methods and results myself. [full text, extract] = the PubMed Central page was read through a fetch tool that returns an extract of methods and results; numbers come from that extract and the tail of each page was not covered. [abstract], [title only] as usual. Experience classes: (a) no sound experience, (b) newborn or fetus, (c) first shown at age X, (d) adult.

Nothing on this list tested class (a): no deafening, silence rearing or noise rearing. Every "works early" statement below is class (c) at best.

## 1. Findings by question

### Q1. Neurons that respond to the start or the end of a sound

- Offset firing is generated in the brainstem superior paraolivary nucleus (SPN, SPON) by rebound from inhibition, an intrinsic membrane mechanism.
  - Kopp-Scheinpflug 2011 [7275], mouse, age and n not in abstract, whole-cell in vitro: offset spikes are triggered by IPSPs, not EPSPs. Mechanism: very negative chloride reversal potential plus a large hyperpolarization-activated current (Ih), with a secondary T-type calcium current; Ih shortens the membrane time constant, so offset spikes are timed as precisely as onset spikes. [abstract; publisher download refused]
  - Felix 2011 [7248], mouse. Slices, C57BL/6 P5-P18, n = 55 SPON neurons: all showed rebound depolarization; 47/55 fired one or two spikes at 23 +/- 2.4 ms (range 5-60). The Ih blocker ZD7288 lengthened rebound latency; Ni2+ (n = 8) or mibefradil (n = 6) abolished rebound spikes: Ih sets timing, the T-type current lifts the rebound to threshold. In vivo, CBA/CaJ P20-P80, ketamine/xylazine, 7 units: offset spikes fell 53% with ZD7288, 78% with mibefradil, to under 2% with both; offset first-spike latency 7.9-10.3 ms. Inhibition is glycinergic from the MNTB (cited). Slice ages span mouse hearing onset (about P12, not from this paper); no before/after comparison reported. [full text, extract]
- In auditory cortex, off responses are NOT rebound; they arrive through their own synapses.
  - Scholl 2010 [15076], rat P18-35 (juvenile), ketamine/medetomidine, A1, 26 whole-cell and 52 cell-attached cells preselected for off responses. Onset-evoked inhibition lasted 85 +/- 64 ms whatever the tone duration (400-1600 ms; r = 0.08, n.s.); 27% of off responses (75/278) had no onset inhibition; off responses survived block of intrinsic conductances. Off responses were tuned 1-2 octaves above the on characteristic frequency (n = 18). Excitation/inhibition ratios of on and off responses to the same tone were uncorrelated (r = 0.04, 217 responses, 25 cells). An on response abolished an on response 100 ms later; an off response did not suppress a following on response (n = 33). [full text]
  - Li 2021 [15190], awake mouse 7-12 wk (d), A1. Of 191 noise-responsive cells: 73.8% On only, 9.4% Off only, 16.8% both; Off cells most common in layer 5; Off latency tracked duration with slope about 1. Whole-cell layer 5 (n = 62): all had onset input, 41.9% also offset input, none offset only. Offset evokes excitation then inhibition (lag 2.4 +/- 1.6 ms; 1.3 +/- 0.8 ms at onset); PV interneurons carry the inhibition (PV: 62% On only, 4% Off only, 34% both, n = 141; SOM cells, n = 27, fire too late). Off responses are weaker and rarer for tones than noise. [full text]
  - AGAINST Scholl on tuning: Li 2021 found on and off responses co-tuned, off tuning narrower and higher in threshold, with similar excitation/inhibition ratios. [full text]
  - Liu 2019 [15017], awake mouse, two-photon imaging, n not in abstract: most layer 2/3 excitatory neurons show either on or off responses; cortical areas differ in the mix; medial geniculate terminals are themselves on or off, so the split is already in the thalamic input. [abstract]
  - Harms and Melcher 2002 [36501], human adults, fMRI, n not in abstract: at 35 bursts/s cortex (Heschl's gyrus, superior temporal gyrus) gives phasic peaks at train onset and offset; at 1-2/s it is sustained. Inferior colliculus is sustained at all rates; medial geniculate in between. [abstract]
- Onset properties: rise time and level interact, through inhibition.
  - Suga 1971 [9783], bats (species not in abstract), inferior colliculus: lengthening rise time from 0.5 to 98 ms raised thresholds by very different amounts across neurons; some neurons had an upper threshold for fast rises that vanished with slow rises; excitatory and inhibitory areas changed independently; 26% kept constant latency across level and rise time. Proposed: inhibition and/or accommodation. [abstract]
  - Phillips 1988 [2095], cat (d), anesthetized, A1, n not in abstract: shorter rise times made rate-level functions more nonmonotonic; longer rise times flattened the high-level limb. Interpretation: onset spectral splatter recruits inhibitory side bands, so nonmonotonic level tuning reflects rate of onset as much as plateau level. [abstract]
- Preceding sound: Scholl 2010 above; Faure 2003 (Q2, Q4).

### Q2. Neurons tuned to sound duration

- Duration tuning is first found in the inferior colliculus and is made there by inhibition (bats).
  - Casseday 1994 [15298], big brown bat: GABA or glycine antagonists in the colliculus eliminated duration tuning; whole-cell currents show early sustained inhibition and delayed transient excitation. [abstract]
  - Casseday 2000 [15016], big brown bat: about 35% of collicular cells are tuned. Bicuculline eliminated tuning in 15/21 units, broadened 2, no change in 4; strychnine eliminated 4/10, broadened 1, no change in 5. Responses shifted from offset to onset. [abstract]
  - Faure 2003 [14577], big brown bat, 25 animals, awake under neuroleptic, 73 tuned units (35 short-pass, 38 band-pass; selected sample). Best durations 1-8 ms, 89% at or below 4 ms; 89% fired locked to offset; latency always exceeded best duration; 20/38 band-pass cells became short-pass at +20 dB. Paired tones (n = 37): inhibition led excitation in 32/34 cells, by 3.9 +/- 2.9 ms, outlasted the tone by 14.1 +/- 10.0 ms and decayed during it; lead time correlated with best duration (r = 0.632, n = 32). Offset facilitation, which the coincidence account needs, appeared in only 10/37 (27%). [full text]
  - Jen and Feng 1999 [15921], bat (species not in abstract), colliculus, n = 101: band-pass 20%, long-pass 17%, short-pass 32%, all-pass 31%; bicuculline changed tuning in 65. [abstract]
- Frogs: same station (midbrain torus), "anticoincidence" without rebound.
  - Leary 2008 [15310], anurans, in vivo whole-cell: short-pass cells have short-latency inhibition that lengthens with the tone plus delayed excitation; no rebound. Band-pass and long-pass cells add duration-dependent growth of excitation. Many long-pass cells also respond to short pulses at particular rates. [abstract]
  - Alluri 2016 [15303], northern leopard frog (d), immobilized, 58 duration-selective cells (26 short-pass). For 20 ms tones the excitatory conductance peaked a median 29.9 ms after the inhibitory peak; inhibition lengthened with tone duration (10-160 ms), excitation did not (0.74 nS at 20 ms, 0.69 nS at 160 ms, n = 12). GABA-A block reduced selectivity in every cell where it took effect (8 cells). Rebound was 0.48 +/- 0.36 mV against 9.1 mV of hyperpolarization (n = 6). [full text, extract]
- Cortex: broad duration sensitivity in a non-primary field.
  - He 1997 [10993], cat (d), dorsal zone, noise bursts, anesthesia not in abstract: of 150 neurons with latency above 30 ms, 132 were duration selective: 78 long-duration (30 with a minimum-duration threshold), 41 short-duration, 13 band-pass; 28 OFF neurons. Broader than bat colliculus. Proposed: integration over the latent period. [abstract]
  - AGAINST: Fuzessery 2006 [14751], pallid bat: duration tuning is rare in cortex though common in colliculus at the same frequencies. [abstract]
- The animal's use of duration depends on cortical on and off responses.
  - Li 2021 [15190], mouse (d), licking task, 50 vs 300 ms noise, 33 mice. Silencing A1 throughout cut responding to the 300 ms sound from 97 +/- 2% to 27 +/- 11%. Silencing only the phasic on window (0-60 ms) cut it by about half; silencing the phasic off window (0-60 ms after offset) impaired it; silencing the sustained or late post-offset windows did not (p = 0.085, 0.313; 5-8 mice per group). Tone durations took about 11 sessions to learn, noise 4, matching weaker tone off responses; boosting off responses optogenetically sped tone learning. Light patterns imitating a 300 ms sound in A1 transferred to the real sound (about 80% correct, n = 6). 50 vs 80 ms was learned poorly. [full text]
- Human: Creelman 1962 [52980] modeled duration discrimination as a count of random pulses limited by end-point uncertainty and memory; no thresholds in abstract. [abstract]

### Q3. Gap detection

- Thresholds of a few milliseconds.
  - Ison 1982 [16015], rat (d), startle inhibition by a gap in noise: threshold 3.5 ms; one process linear over 0-7 ms at 190 ms lead, a second (adaptation unmasked by silence) linear to 40 ms at 40 ms lead. [abstract]
  - Weible 2020 [6332], mouse 8-12 wk (d), same method, gaps 1-256 ms in 80 dB noise: control thresholds 2.9 and 6.4 ms in two cohorts. [full text, extract]
  - Miller and Taylor 1948 [52978], human adults: interruptions of noise (half on, half off) are detectable at rates well above 1000/s. [abstract]
- Auditory cortex is needed only for brief gaps, and only for the return of sound after the gap.
  - Weible 2020 [6332]: suppressing cortex (PV activation) during the 50 ms after the gap raised threshold from 2.9 to 9.3 ms (9 mice; gaps of 2-64 ms impaired, longer not). Suppression during the gap did nothing (4 mice). Bilateral lesions (over 85% removed; 10 vs 8 mice) raised threshold from 6.4 to 29.5 ms. When noise did not resume before the startle sound, lesioned and control thresholds matched (3.1 vs 3.0 ms). Noise-burst detection was unaffected. [full text, extract]
  - Stations, same paper: cortex, 534 neurons, 39% respond to gap termination, preferred gap 16 ms (median), 2.6-fold boost; dorsal inferior colliculus, 117 neurons, 57% respond, preferred gap 32 ms, 1.5-fold boost, 67% long-pass. Mechanism: for brief gaps the off response to the earlier sound and the on response to the later sound overlap (median lag 7 ms, n = 64) and add. Suppressing cortex moved the collicular preferred gap from 32 to 64 ms (P = 0.0002): cortex feeds the brief-gap signal to the midbrain. The route was not tested. [full text, extract]
  - Fits the cell-level fact that off responses do not suppress a following on response (Scholl 2010 [15076]).
- Kopp-Scheinpflug 2011 [7275] names SPN offset firing as a gap substrate; no behavioral test in abstract. [abstract]

### Q4. What is summed at threshold; temporal order; forward masking

- Classical: a leaky integrator of intensity. Plomp and Bouman 1959 [52977], human adults, n not in abstract: time constant about 375 ms at 250 Hz, about 150 ms at 8000 Hz; short-duration departures explained by a fixed integration bandwidth. [abstract]
- AGAINST long integration: Viemeister and Wakefield 1991 [58103], human adults: power is summed only for pulse separations below about 5 ms; beyond 5-10 ms pulses are processed independently. Two 1 kHz pulses 100 ms apart were detected better than one, yet noise level between them had no effect. Account: short samples ("looks") stored and combined. [abstract]
- Central neurons do integrate over tens of ms: cat dorsal-zone neurons with minimum-duration thresholds (He 1997 [10993]); frog midbrain neurons that need a threshold number of pulses (Alder and Rose 2000 [28067]). [abstract]
- Masking has central counterparts.
  - Faure 2003 [14577], bat colliculus: inhibition starts about 4 ms before excitation (backward-masking analog) and persists about 14 ms after the tone (forward-masking analog), less for louder probes. [full text]
  - Scholl 2010 [15076], rat A1: total suppression of a second on response at 100 ms, specific to the synapses used; attributed to synaptic depression (not tested there). [full text]
  - Gordon and O'Neill 1998 [5791], mustached bat midbrain, 8 bats, 33 units: tone-pair forward masking gives the timing of side-band inhibition (Q6). [abstract]
- Temporal order: no direct study here. Edwards 2002 [26251], anurans: midbrain neurons respond only after a run of correct inter-pulse intervals; one wrong interval resets the count. [abstract]. Green 1971 [52927], "Temporal auditory acuity". [title only]

### Q5. Amplitude modulation, nerve to cortex

- Periphery: no rate tuning. Rose and Capranica 1983 [28915], leopard frog: rate-selective neurons exist centrally, not peripherally. [abstract]
- SPON: a timing code built on rebound. Felix 2011 [7248], mouse: neurons fire in envelope troughs; in vitro resonance 8.2 +/- 0.8 Hz (n = 31); in vivo (13 young, 19 adult units) locking is best at 5-15 Hz; 38-42% lose locking above about 15 Hz, 58-62% lock broadly, most up to 200-400 Hz; blocking Ih and T-type current abolished locking. [full text, extract]
- Midbrain: band-pass tuning appears.
  - Rose 1985 [21040], gray treefrogs, torus: nonselective 34%, high-pass 7%, low-pass 6%, band-suppression 12%, tuned 40%; median best rate 25 Hz (Hyla versicolor) and 32.5 Hz (H. chrysoscelis), ordered like the species' trill rates; band-suppression shifts with temperature. [abstract]
  - Alder and Rose 2000 [28067], leopard frog torus: short-latency cells (median 31 ms) prefer rates below 40 Hz, set by recovery; long-latency cells (median 81 ms) prefer rates above 40-50 Hz, set by integration of a threshold number of pulses. [abstract]
  - Geis and Borst 2009 [14680], mouse (d), anesthetized, whole-cell colliculus: rate tuning band-pass 16%, band-reject 13%, high-pass 6%, low-pass 6%. Band-pass cells: fast-rising EPSPs and spike-threshold adaptation; band-reject cells: small synaptic potentials and a power-law spike relation; high-pass and some low-pass tuning inherited. [abstract]
  - AGAINST local inhibition: Burger and Pollak 1998 [7387], mustache bat colliculus: in over 90% of neurons the range of rates followed was unchanged by blocking GABA-A, glycine or GABA-B receptors; blocking NMDA receptors did not extend it. A real negative with a direct test. In the medial superior olive and dorsal lemniscal nucleus the low-pass limit is made by excitation and inhibition of slightly different latency (cited). [abstract]
- Cortex: a much lower limit. Schreiner 1997 [57641] (meeting abstract, cat and New World monkey): most collicular neurons are tuned between 10 and several hundred Hz, by synchrony or rate; A1 follows mostly below 20 Hz; the collicular map of best rate is weak or absent in cortex. [abstract]
- The scalp envelope-following response is midbrain. Kiren 1994 [11647], cat, n = 8: removing both auditory cortices (2 cats) left the 20-200 Hz response unchanged; collicular lesions (6 cats) changed it. [abstract]
- Perceptual channels: Regan and Tansley 1979 [16596], human adults: adapting to FM raises FM but not AM thresholds and the reverse. [abstract]

### Q6. Direction and speed of frequency change

- First reports: Suga 1965 [9811] (bat; scanned copy without text); Whitfield and Evans 1965 [16669] (cortex). [title only]
- Side-band inhibition and its timing (bats).
  - Suga 1968 [9792], bats, colliculus: five classes (symmetrical, asymmetrical, FM-insensitive, FM-sensitive, upper-threshold); inhibitory areas block sweeps toward the best frequency more than sweeps away. [abstract]
  - Gordon and O'Neill 1998 [5791]: rate preference matched the tone-pair delay of side-band inhibition; direction preference appeared only at certain rates. [abstract]
  - Fuzessery 2006 [14751], pallid bat: early broad low-frequency inhibition gives direction selectivity; delayed narrow high-frequency inhibition gives rate selectivity; duration tuning is a second rate mechanism in colliculus only. [abstract]
  - Razak and Fuzessery 2008 [5790]: tone-pair facilitation at sub-millisecond delays in 46/264 (17%) cortical neurons, a third mechanism. [abstract]
  - Razak and Fuzessery 2009 [5774]: blocking cortical GABA-A receptors reduced or removed selectivity in about 50% of neurons; cortex partly rebuilds it. [abstract]
  - Kuo and Wu 2012 [14723] (species not in abstract): direction-selective neurons first appear in the colliculus; their inputs are not selective; opposite sweeps reverse the order of excitation and inhibition because the two tonal fields are offset. [abstract; publisher download refused]
- AGAINST timing:
  - Gittelman 2009 [14789], Mexican free-tailed bat, awake, central colliculus, 24 whole-cell neurons: spike selectivity exceeded membrane-potential selectivity in 116/130 tests; excitatory conductance was 1.79 +/- 0.11 times larger for the preferred sweep (all 17 sets), inhibitory 1.07 +/- 0.08; swapping timing in a model did not reproduce selectivity. Inputs are already selective. [full text, extract]
  - Gittelman and Pollak 2011 [5788]: shifting inhibition changes EPSPs by under 1 mV per ms; it matters only near threshold. [abstract]
  - Aponte 2021 [14780], awake mouse (d), A1 layer 2/3: 8 mice, 1292 imaged cells, 205 sweep-responsive; whole-cell 9 and 7 cells. No timing difference between excitation and inhibition for preferred vs other direction (peak p = 0.817, onset p = 0.153); total synaptic charge differs. Silencing SOM interneurons reduced selectivity (p = 0.0006, 48 units); silencing PV did not (p = 0.667, 45 units). Preference depends on best frequency (R = -0.403) and reversed with the frequency range of one-octave sweeps: not a fixed property of a cell. The paper's network model is not evidence. [full text; results read, methods not]
- Both: Ye 2010 [14786], rat 7-10 wk (d), pentobarbital, A1, 57 cells: selectivity correlated with a latency gradient across the excitatory field (cc = 0.59, n = 38) and with the spectral offset between excitation and inhibition (cc = 0.43, n = 29); spiking sharpens it; the linear prediction failed at 90 octaves/s. [full text, extract]
- Development (class c; no rearing manipulation).
  - Razak and Fuzessery 2007 [15849], pallid bat cortex, pentobarbital. Hearing starts at about 1 week; youngest group 2-3 weeks (7 pups, 69 neurons); younger not tested. Rate selectivity adult-like at 2-3 weeks (76% vs 75%), before echolocation in flight (5-6 weeks). Direction index 0.24, 0.21, 0.20 at 2-3, 3-5, 5-8 weeks, 0.40 at 12 weeks, 0.62 adult. Cause: low-frequency inhibition arrives 2.1 ms late at 2-3 weeks, 0.4 ms early in adults, and its bandwidth doubles (7.2 to 14.6 kHz); high-frequency inhibition is adult-like throughout. [full text, extract]
  - Brown and Harrison 2010 [14798], chinchilla, anesthetized, P3, P28, adult: P3 neurons respond to sweeps; direction selectivity rises with age (p < 0.01); speed selectivity is early; responses largely predictable from tonal fields. Chinchillas hear before birth (not from this paper): class (b). [abstract]

### Q7. Psychophysics against neural data

- Gaps: about 3 ms behaviorally in rat and mouse [16015, 6332]; cortical neurons prefer 16 ms, collicular 32 ms [6332]; criteria differ.
- Duration: bat collicular best durations 1-8 ms [14577]; frog short-pass cells 10-20 ms [15303]; mice separate 50 from 150 or 300 ms, 50 from 80 ms poorly [15190].
- Modulation: humans detect interruption above 1000/s but discriminate rate poorly above 250/s [52978]; cortical following stops near 20 Hz, collicular near several hundred [57641], SPON 200-400 Hz [7248]; human cortex switches from sustained to on/off responses between 2/s and 35/s, where bursts fuse [36501].
- Integration: 150-375 ms time constants [52977] against a 5 ms window plus stored looks [58103].
- Rise time: no psychophysics on this list.

## 2. Conflicts

1. How sweep direction preference is made, and where. Timing of side-band inhibition, created in the colliculus (Suga 1968, Gordon and O'Neill 1998, Fuzessery 2006, Kuo and Wu 2012) against input magnitude, inherited or recurrent (Gittelman 2009, 2011; Aponte 2021); Ye 2010 finds both. Likely reasons: the "magnitude" papers are all awake preparations; sweep speeds differ by orders of magnitude; conductance samples are 10 cells or fewer. Not settled. A library paper not on this list reports direction selectivity in cochlear nucleus octopus cells (Lu, Smith, Joris [6874], title only), against "first in the colliculus".
2. Duration tuning by coincidence (Casseday 1994, 2000) against anticoincidence without rebound (Leary 2008, Alluri 2016). Species and cell class differ (bat band-pass, frog short-pass). In the bat only 27% of cells showed offset facilitation, yet 89% fired locked to offset (Faure 2003). No bat conductance study here settles it.
3. Cortical off tuning: 1-2 octaves above on tuning, unrelated balance (Scholl 2010: juvenile rat, ketamine, preselected cells) against co-tuned and balanced (Li 2021: adult mouse, awake). Li blames anesthesia. Both agree off responses are synaptic; Liu 2019 puts the split in thalamic terminals.
4. Is collicular modulation tuning made by local inhibition? No for the phase-locking limit (Burger and Pollak 1998); synaptic timing and spike threshold instead (Geis and Borst 2009). Library titles not on this list claim inhibition shapes modulation responses (Caspary 2002 [14673] colliculus, Backoff [14683] cochlear nucleus; title only). The measures differ.
5. Long integration against multiple looks (Q4). The between-pulse noise test favors looks; no neural test here.
6. Not a conflict: rebound makes offsets in SPON but not cortex; different stations.

## 3. Weak points

- No deprivation or rearing study; "no experience needed" for sweep rate selectivity (Razak and Fuzessery 2007) rests on age alone, 17 pups.
- Single labs: pallid bat sweeps (4 papers), frog temporal coding, big brown bat duration tuning.
- Small or selected whole-cell samples: Gittelman 2009 (10 cells), Aponte 2021 (7-9), Alluri 2016 (26); Scholl 2010 and Faure 2003 sampled only responsive or tuned cells.
- Anesthesia differs across the key studies and is the usual explanation for disagreements.
- Weible 2020 measures a reflex, not a report of hearing a gap; the cortex-to-colliculus route is inferred.
- Li 2021: coarse duration pairs (50 vs 300 ms); A1 silenced through PV activation.
- Kiren 1994: 2 cats with cortical lesions. Schreiner 1997: meeting abstract, no n. Old psychophysics abstracts give no n.
- Fuzessery 2006 [14751]: title names the inferior colliculus, the library abstract describes cortex; the record may carry the companion paper's abstract.

## 4. Not in the library

- Emergence and function of cortical offset responses in sound termination detection, 2021, PMID 34910627, DOI 10.7554/eLife.72240.
- Duration tuning across vertebrates, 2012, PMID 22553042, DOI 10.1523/JNEUROSCI.5624-11.2012.
- Detection of temporal gaps in noise as a measure of the decay of auditory sensation, 1977, PMID 845317, DOI 10.1121/1.381297.
- Theory of temporal auditory summation (Zwislocki), 1960, J Acoust Soc Am 32:1046; DOI believed to be 10.1121/1.1908276, not verified.

## 5. Left out

None judged irrelevant. Better fits elsewhere, noted above: 26251, 36501 (cutting sound into units), 52978 (periodicity), 16596 (perceptual channels). Titles only: 9811, 16669, 52927.
