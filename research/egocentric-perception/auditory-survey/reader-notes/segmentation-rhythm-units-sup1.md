# Notes: dividing continuous sound into units, rhythm and beat (supplementary reading list 1, 4 papers)

Source-read marks: [full text]; [part] = some sections read; [abstract]; [title only]; [search snippet] = web search summary only.

Experience classes: all four listed papers tested adults or experienced animals (class d). None tested animals with no sound experience, newborns or infants, so nothing here says what is present before experience or how an ability arrives.

The download of preprint [71851] was refused; the journal version of the same study, [40420], is in the library and was read in full.

## 1. Findings by question

### Q1. How sound is cut into units and which cues mark the boundaries

- Human cortex responds to each acoustic edge (the moment the amplitude envelope rises fastest), not to the envelope peak. Kojima et al. 2021 [71851] [abstract]; same study as Oganian et al. 2023 [40420] [full text]: adults, n = 12 (6 female, 22-44 years), magnetoencephalography (MEG), 20 sensors with the largest speech-onset response over temporal cortex, two radio stories heard for 6.5 min at normal rate and 19.5 min slowed to one third, 2106 edges per condition. The evoked field was larger when aligned to the edge than to the envelope peak (t(11) = 5.9, p < 0.001) and began 50 ms after the edge but 12.5 ms before the peak. Edges recurred at 5.7 Hz (SD 2.9) at normal rate and 1.9 Hz (SD 1.0) slowed. Station: auditory temporal cortex as seen from outside the head; MEG cannot name the field or cell type. Mechanism as far as recorded: a transient response about 350 ms long whose size grows with the steepness of the edge.
- Edge steepness is coded relative to the current speech rate. [40420] [full text]: phase alignment at 4-8 Hz rose across five edge-steepness bins (chi-square = 55.0, p = 1e-13) with no interaction with rate, although edges in slowed speech were one third as steep; evoked peak size behaved the same way.
- In the frog midbrain one overlong silent interval ends a unit and restarts the count. Alluri et al. 2024 [28912] [full text]: northern leopard frog (Rana pipiens), wild-caught adults of both sexes, number of animals not given, 63 interval-counting neurons in the inferior colliculus (49 whole-cell, 14 extracellular), awake and immobilized. These cells fire only after a threshold number of sound pulses (2 to 14, median 5) has arrived at the rate the cell prefers (30-90 pulses per second in this species). In a 25-pulse train at 70 pulses per second, lengthening one interval from about 14 ms to 50 ms brought inhibition back to its onset level; the 12 pulses before and the 13 after then each gave 1 spike in 9 presentations (measured in 3 cells).
- Whether the animal uses this: Schwartz et al. 2010 [29146] [abstract], gray treefrog females prefer calls with normal intervals over calls with one interval too long or too short, and a silence of 125-175 ms is where it starts to count as a gap between calls (n not in abstract). Kamath et al. 2026 [28114] [abstract], Cope's gray treefrog: females need about 6-7 pulses at 40-60 pulses per second and approach far less when one interval is doubled; firing of interval-counting neurons falls in parallel.

### Q2. Time windows over which sound is integrated into one unit

- Each neuron in ferret auditory cortex has a fixed window, 15 to 150 ms wide, outside which sound has almost no effect on its response. Sabat et al. 2025 [11826] [full text] (preprint; journal version [11752] [abstract]): 8 ferrets (3 adult females, 1-3 years, chronic arrays, multi-units; 5 males, 6-9 months, laminar probes, single units), awake, head-fixed, passive listening, 693 sound-responsive units. Method: segments of speech, ferret calls and music (16 to 500 ms) were played in two orders; the window is the segment length at which the response stops depending on the neighboring segments. Virtually every unit reached that point.
- The window lengthens from primary to non-primary cortex: primary median 31.3 ms (SD 14.7), non-primary (posterior ectosylvian gyrus) median 54 ms (SD 11.3), 0.35 octaves per mm of distance from primary cortex (F(1,343) = 84.8, p < 0.001, 345 units); repeated in a second lab with different animals and electrodes (0.88 octaves, 231 units). Cortical layer mattered little (deep layers 4.7 ms shorter at the median).
- The window is set in absolute time and does not follow the rate of the sound. Same paper, 117 non-primary units: stretching and compressing speech and ferret calls twofold moved the window by +0.16 and +0.11 octaves where 1 octave was expected if it followed rate (effect of rate p = 0.08); unit-by-unit rate following was not repeatable across halves of the data (rho = 0.09, p = 0.52) while window width was (rho = 0.72). Same result when the neighbors were the segment's natural surroundings. Mechanism: not identified; no behavior measured.
- Human counterpart: Norman-Haignere et al. 2022 [20377] [abstract], intracranial electrodes in patients, same method, windows about 50 to 400 ms, lengthening along the cortical hierarchy.
- Frog midbrain: the count runs over 2 to 14 pulses, tens of ms to about 190 ms in the cells shown [28912] [full text]; Alder and Rose 1998 [28069] [abstract] put integration in these cells at about 45-150 ms and showed it follows pulse number, not sound energy.

### Q3. Entrained oscillation or a series of evoked responses

- For natural speech, the evidence read favors evoked responses to edges. [71851] [abstract], [40420] [full text], adults n = 12, MEG. Two fitted accounts were compared: a self-sustaining oscillator at the speech rate reset by each edge, and a fixed evoked response added at each edge. At normal rate both fit equally (correlation with data 0.86 versus 0.81, p = 0.06), because the edge rate and the frequency content of the evoked response coincide near 5.7 Hz. Slowing to one third separates them.
  - Frequency test: slowed speech gave phase alignment in both 1-3 Hz (t(11) = 5.2) and 4-8 Hz (t(11) = 8.5); an oscillator at the 1.9 Hz speech rate predicts only the first. Fit 0.70 for evoked responses versus 0.46 for the oscillator (t(11) = 3.8, p = 0.002).
  - Persistence test: after 114 edges followed by at least 1040 ms without another edge, alignment at 1-3 Hz stayed above baseline for one cycle and then returned to baseline; an oscillator predicts it carries on. Fit 0.59 versus -0.18 (t(11) = 3.11, p = 0.009); the oscillator explained nothing beyond the evoked account (t(11) = -0.8).
  - The shift of tracking to a lower frequency in slow speech is therefore expected from the spacing of evoked responses alone.
- Supporting, by inference only: ferret cortical neurons do not stretch their window when sound is slowed [11826], which a segmenting window tied to the syllable rate would need. Different species, spikes not field phase, passive listening.
- AGAINST, rhythmic stimuli: Nozaradan et al. 2011 [72078] [abstract], human EEG, an imagined meter adds a response at a frequency with no acoustic edges (n not in abstract). Henry et al. 2025 [32559] [abstract], adults n = 149, tone detection fluctuates at the rhythm's rate after a rhythmic sound ends. Neither used natural speech.

### Q4. Grouping a run of sounds into pairs or longer groups

- No listed paper tested grouping by duration or intensity. The frog cells [28912] group pulses into one call by a regular short interval and separate calls by a longer one (Q1).

### Q5. What is detected in the timing pattern of a sequence

- European starlings did not tell rhythms with a beat from rhythms without one, and sorted rhythms by rate. Samuels et al. 2021 [39759] [abstract]: starlings (n, age and rearing not in abstract), two-choice operant task with tone patterns. With extensive feedback they failed to learn beat versus no beat. Birds trained on isochronous versus triplet sequences did learn, and unrewarded probes showed they sorted by absolute tempo ("fast" versus "slow") and ignored the pattern. A real failure under long training in a procedure that supported other learning; whether the same birds did both tasks is not in the abstract. Behavior only.
- AGAINST: Rouse et al. 2021 [39763] [part: introduction and results]: male zebra finches, 62-106 days old at start; 7 of 10 learned isochronous versus irregular sequences of zebra finch song elements at 120 and 180 ms intervals (about 84% correct) and carried it to an untrained 144 ms interval (20 of 21 probe tests above chance); trained on every interval from 75 to 275 ms they stayed above chance from 95 to 235 ms.
- Same direction as the starling result: zebra finches lose an isochronous-versus-irregular discrimination after a tempo change while humans keep it (van der Aa et al. 2015 [29044] [abstract]); so do zebra finches and budgerigars (ten Cate et al. 2016 [39806] [abstract]).
- Frog midbrain cells detect a run of regular intervals, but only at one absolute rate per cell [28912] [full text]. Station: inferior colliculus. Mechanism from whole-cell recording (conductances estimated in 27 cells): each pulse brings inhibition; the inhibition at train onset weakens over successive pulses at the right rate, a second inhibition arrives at train end, and excitation grows more than linearly with each pulse; the cell fires when excitation falls between the two inhibitions. The threshold count followed the pulse number at which the two inhibitions separated (r2 = 0.65, n = 13) and the pulse number where excitation grew fastest (r2 = 0.63, n = 26). Causal tests: halving excitation with NBQX raised thresholds by about 91% (n = 3; one cell from 4 to 8 pulses); reducing inhibition lowered them (gabazine n = 7, bicuculline n = 2, intracellular fluoride n = 5; p < 0.001), in several cells to a single pulse. About 31% of analyzed cells showed no visible inhibition, yet fluoride still lowered thresholds, read as inhibition that shunts excitation.
- Across the three animal studies timing is handled in absolute time: frog cells count at a fixed rate, ferret windows are fixed in ms, starlings sort by tempo.

### Q6. Moving in time with sound; motor regions

- Nothing on this list. [39759] tests the idea that beat perception goes with vocal learning and finds a vocal-learning songbird without it.

### Q7. Segmentation from statistical regularities in newborns and animals

- Nothing on this list.

## 2. Conflicts

- Oscillation versus evoked responses. [40420] rejects an entrained oscillator for natural speech; [72078] and [32559] show effects with rhythmic sounds that edge-evoked responses alone do not predict. Best explanation: natural speech is not regular enough to recruit whatever produces after-effects of strict rhythms; the authors of [40420] limit their claim this way. Not settled: no study read applied the persistence test to rhythmic material.
- Do songbirds perceive a timing pattern independent of tempo? Starlings no [39759]; zebra finches no [29044], [39806]; zebra finches yes [39763]; starlings yes in 1984 (Hulse et al., not in the library). Best explanation: training. [39763] used conspecific sounds, several sound types and two or more tempos, which makes tempo useless as a cue; the negative studies used one tempo per category. [39759] also asked for beat versus no beat, harder than regular versus irregular. Not settled; starlings have not been retested with multi-tempo training.
- Fixed windows [11826] versus rate-adjusted edge responses [40420]: not a real conflict. One is the length of the window, the other the gain of the response.
- Window range, ferret 15-150 ms versus human 50-400 ms [20377]: species or electrode size (single units versus thousands of neurons); the authors cannot say which.
- Frog mechanism: Edwards et al. 2007 [28911] [abstract] proposed steady inhibition overcome by growing excitation; [28912] finds inhibition is phasic with onset and offset parts. Same lab; the newer conductance data supersede the older account.

## 3. Weak points

- [40420]/[71851]: n = 12; the verdict rests on two fitted accounts, with one undamped fixed-frequency oscillator standing for all oscillator accounts and the evoked response shape fitted separately per rate. No rise in 1-8 Hz power followed edges (p > 0.05), a classic sign of reset without an added response; explained only by simulation. Whether preprint and journal numbers match was not checked.
- [11826]: stretch test only in non-primary cortex, twofold only, passive animals; slow effects that differ between repeats count as noise.
- [28912]: one lab, one species, number of frogs not reported, drug tests on 3 to 14 cells, conductances are model-based estimates. The inhibitory input cells the account requires have not been recorded.
- [39759]: abstract only; n unknown; single lab; the null may reflect training design.

## 4. Not in the library

- Hulse SH, Humpal J, Cynx J. Discrimination and generalization of rhythmic and arrhythmic sound patterns by European starlings (Sturnus vulgaris). Music Perception 1984. DOI 10.2307/40285272. Contrary to [39759].
- Breska A, Deouell LY. Neural mechanisms of rhythm-based temporal prediction: delta phase-locking reflects temporal predictability but not rhythmic entrainment. PLoS Biology 2017. DOI 10.1371/journal.pbio.2001665 (from memory, unchecked).
- van Bree S, Sohoglu E, Davis MH, Zoefel B. Sustained neural rhythms reveal endogenous oscillations supporting speech perception. PLoS Biology 2021. DOI 10.1371/journal.pbio.3001142 (from memory, unchecked). Contrary to [40420].
- Samuels B. Master's thesis, Western University, 2018, repository item etd/5772: earlier version of [39759], said to include humans who learned the beat task [search snippet]. Download refused.

## 5. Left out

- None judged irrelevant. [28912] also fits the midbrain and the gap-and-duration topics; [11826] the auditory cortex topic. [71851] duplicates [40420], already in this topic's first notes.
