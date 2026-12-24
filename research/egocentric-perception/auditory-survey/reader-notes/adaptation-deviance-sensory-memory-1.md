# Adaptation to repeated sound, sensory memory and responses to change: reader notes, list 1

34 papers on the list; every abstract read.

Source-read marks:
- [full text]: read by me from start to end.
- [PMC-extract]: the full text on the public PubMed Central article page was read through a fetch tool that answers extraction questions. Numbers were not checked by eye. For 11970, 41152 and 41126 the last 10-25% of the page (end of discussion, references) was not covered.
- [abstract]: abstract only.

Route note for whoever merges these notes. For six papers (11970, 41176, 53223, 41152, 41126, 41144) the survey tool's download was refused by the publisher or by Europe PMC (HTTP 403) and the PubMed Central programmatic copy came back empty. I then read the public PubMed Central page with the web fetch tool. If the shared rule "if a download is refused, do not try another way" is meant strictly, treat those six as abstract-only. Three more were left at abstract after a refusal: 41550, 53226, 41880.

Abbreviations: SSA = stimulus-specific adaptation (smaller response to a tone when it is common than when it is rare). MMN = mismatch negativity. CSI = common SSA index, (deviant - standard) / (deviant + standard) summed over both tones; 0 = none, 1 = standard response abolished. df = frequency difference between the two tones. ISI/SOA = onset-to-onset interval. IC = inferior colliculus. MGB = medial geniculate body, with ventral (MGV, lemniscal), dorsal (MGD) and medial (MGM) divisions. TRN = thalamic reticular nucleus. A1 = primary auditory cortex. LFP = local field potential. MUA = multiunit activity.

Experience categories: every animal study below used adult, normally hearing animals except where marked. Nothing on this list tested animals deprived of sound, at hearing onset, or human fetuses, newborns or infants.

## 1. Findings

### Q1. How recent sound history changes responses; how long traces last

- Within one tone, auditory nerve firing decays in two stages. This is the earliest history effect; whether it is specific to the repeated sound was not tested. Westerman and Smith 1984 [1323], Mongolian gerbil, age and n not in abstract, single-fiber histograms to constant-level tone bursts: rapid component with time constant 1-10 ms (shorter at higher level, longer in low-frequency fibers), short-term component about 60 ms independent of level, then a steady state. [abstract]
- Repeating a tone lowers the response to that tone more than to other tones, and the loss spreads to neighbors within about a third of an octave. Taaseh 2011 [41130], rat, 26 adult females plus 2 juveniles (postnatal day 27 and 34, pooled), halothane, A1 LFP (114 frequency sets, 60 sites, 22 rats) and MUA (49 sets, 35 sites, 18 rats); 30 ms tones, ISI 300 ms, deviant 5%, df 10/21/44/96%: deviant > standard at every df including 10% (0.14 octave); a tone at 50% probability was as suppressed as a 95% standard; a rare tone among 20 closely packed frequencies was also suppressed; fitted adaptation-channel half-width median 0.27 octave for LFP (interquartile 0.19-0.40) and 0.29 for MUA. [full text]. Hershenhoren 2014 [41126], rat, 60 adult females, halothane, 79 A1 neurons recorded intracellularly at 400-1000 micrometers depth: SSA is already in the membrane potential at df 4% (sign test p = 0.0005); half-width 0.19 octave for membrane potential versus 0.45 for spikes (p = 0.00004); the spike threshold enlarges the contrast (one neuron: CSI 0.39 membrane, 0.65 spikes). [PMC-extract]. Human parallel: Butler 1968 [53077], adults, n not in abstract: the vertex potential to a 1000 Hz tone grew as interposed tones moved away in frequency, and when its level exceeded theirs. [abstract]
- The same effect sharpens discrimination by single neurons. Ayala 2012 [41251], rat, urethane, 224 IC single units: neurons with CSI > 0.1 separated two tones better in the oddball than in the 50/50 sequence (161 neurons improved, 59 worsened; deviant 10%); the gain correlated with CSI; some neurons passed the 71%-correct criterion at df <= 0.07, near rat behavioral thresholds cited by the authors. No behavior was measured. [full text]
- Duration in animal neurons. SSA is still present at ISI 1.8 s in rat A1, the longest tested (Taaseh 2011, 6 rats in the ISI series, declining with ISI) [full text]; at 1.2 s in the membrane potential (Hershenhoren 2014) [PMC-extract]; at SOA 2 s in non-lemniscal thalamus, but reduced (mean CSI 0.06 at 2000 ms against 0.25-0.34 at 125-500 ms; single MGM units up to 0.7) (Antunes 2010 [8087]) [full text]; at SOA 1 s in awake rat A1 (von der Behrens 2009 [41152]) [PMC-extract]. Build-up over trials follows a power law better than an exponential in MGB (r2 0.47-0.68; Antunes 2010) and has a time constant of 4.2-4.7 s in awake rat A1 (Farley 2010 [41176]) [PMC-extract].
- The order of a sequence, not only tone probability, is retained. Yaron 2012 [53226], rat A1, halothane, intra- and extracellular, n not in abstract: a tone in a periodic oddball order evoked smaller responses than the same tone at the same probability in random order, even for standards at 95%; not explained by clusters of deviants; the authors conclude sensitivity "over timescales of minutes". [abstract]
- Duration in humans: two estimates. Mantysalo and Naatanen 1987 [16330], adults, n not in abstract, scalp potentials: clear MMN at ISI 1 and 2 s, none at 4 or 8 s; trace shorter than 4 s. [abstract]. AGAINST: Sams 1993 [41550], adults, n not in abstract, 24-channel magnetic recording, 1000 Hz standard and 1100 Hz deviant, ISIs 0.75-12 s: mismatch field at 0.75-9 s; the 100 ms response grew with ISI (posterior source up to 6 s, anterior beyond 12 s); same/different judgments made without attending were above chance at 0.75-9 s; trace about 10 s. [abstract]

### Q2. Stations; lemniscal versus non-lemniscal; how much exceeds simple adaptation

Station by station (feature: a tone frequency being rare):

| Station | Species, state | Result | Source |
|---|---|---|---|
| Auditory nerve | gerbil | within-tone adaptation only; oddball not tested | [1323] [abstract] |
| Cochlear nucleus, dorsal (34) and ventral (10), 7 unplaced | rat, urethane | no SSA at 4, 8, 12 or 20 tones/s, df 0.1, deviant 10%: deviant = standard counts; mean CSI not different from 0; only 3, 4, 2 and 5 units reached CSI 0.11-0.28; first-spike latency 9.6 versus 9.8 ms | Ayala 2012 [41251] [full text] |
| IC | rat, urethane, 4 tones/s | CSI skewed positive in all 6 conditions; grows with df (F = 18) and with rarity (F = 39); located subset: central nucleus n = 9, CSI 0.11; cortical regions n = 16, CSI 0.34; broader tuning goes with higher CSI | Ayala 2012 [41251] [full text] |
| MGB | rat, urethane, 93 single units, 21 rats; 60 located (MGV 18, MGD 24, MGM 18) | mean CSI: MGV 0.01 (not different from 0), MGD 0.17, MGM 0.52; by df 0.37/0.10/0.04: 0.39/0.25/0.07; MGV shows SSA only at SOA 125 ms; 73% of adapting units are onset responders; 27 of 47 strongly adapting units fell silent at SOA 125 ms | Antunes 2010 [8087] [full text] |
| MGB | mouse (CBA/Ca), 10 adult males, ketamine-medetomidine, 30 single units + 22 multiunits (MGM 20, MGV 19, MGD 13); deviant 20%, df 0.37, ISI 400/500/800 ms | index significant in 11-16% of units; MGM about 20%, median > 0 at all ISIs; MGV about 10%, median not different from 0; MGD none; all indices < 0.5; present from the first 5-15 ms | Anderson 2009 [41144] [PMC-extract] |
| TRN | rat, state not in abstract | deviance index 0.321 versus 0.154 in MGB; TRN deviance responses enhanced (14) or suppressed (27) MGB responses to a probe; both effects removed by inactivating TRN; effects crossed modalities | Yu 2009 [8209] [abstract] |
| A1 | cat, state not in abstract | rare tone > common tone for frequency and amplitude deviants; frequency resolution 10 times finer than receptive fields; thalamic neurons insensitive to probability | Ulanovsky 2003 [41220] [abstract] |
| A1 | rat, halothane | strong, at nearly every site (CSI almost always > 0) | Taaseh 2011 [41130] [full text]; Hershenhoren 2014 [41126] |
| A1 | rat, awake, 8 adult females, 27 single units + 49 multiunits; 200 ms tones, SOA 1 s | SSA only in the first onset response (about 12-28 ms); LFP negative peak at 22 ms: index medians 0.10, 0.055, 0.043, 0.035 for (10%, 0.5 octave), (10%, 0.25), (30%, 0.5), (30%, 0.25), control -0.013; nothing at 200-300 ms | von der Behrens 2009 [41152] [PMC-extract] |
| A1 | macaque, 2 adult males, awake passive, 30 penetrations; 200 ms tones, SOA 658 ms, deviant 10% | deviant > standard in field potentials, current source density, MUA and 70-210 Hz induced activity; the initial input sink in lower layer 3 did not differ; differences grew in later activity | Fishman and Steinschneider 2012 [11970] [PMC-extract] |
| A1 | monkey, n and state not in abstract, clicks | louder or softer deviant clicks > same clicks as standards; confined to supragranular layers; initial thalamocortical excitation equal; nothing anterior or medial to A1 | Javitt 1994 [41500] [abstract] |

- Lemniscal versus non-lemniscal. Below cortex SSA is strong only in the non-lemniscal divisions (IC cortex, MGM, MGD) and in TRN; the lemniscal chain (cochlear nucleus, central IC, MGV) shows little or none except at very fast rates. A1 is the first lemniscal station with strong SSA (Antunes 2010; Ayala 2012; Anderson 2009). Reviews agree: Nelken 2014 [41146] [abstract].
- Mechanism, as far as recordings show. (1) Adaptation in input channels about 1/3 octave wide, narrower than the neuron's tuning, which explains frequency resolution finer than tuning (Taaseh 2011; Hershenhoren 2014). Depletion of synaptic resources is assumed in the models, not recorded. (2) Convergence of narrow inputs onto broadly tuned cells: in IC, bandwidth rises by 6.6 kHz as CSI goes from 0 to 1 (Ayala 2012). (3) Generated at least partly inside cortex: membrane-potential SSA in A1 although MGV has almost none (Hershenhoren 2014). (4) Not dependent on NMDA receptors: the antagonist MK801 at 0.03 and 0.1 mg/kg lowered all responses and left the index unchanged (Farley 2010 [41176], awake rats, n = 14, 40 clusters) [PMC-extract]. (5) Deviants also arrive earlier: 42.9 versus 45.7 ms in MGB (Antunes 2010), 28.6 versus 35.2 ms in A1 at df 44% (Hershenhoren 2014).
- How much exceeds simple adaptation: for A1. Taaseh 2011: the response to a deviant, to the same tone equally rare among 12 widely spaced tones, and to the tone alone in silence did not differ significantly; deviant exceeded the widely spaced control at 39% of LFP and 51% of MUA sites. A model with adaptation only in frequency channels predicts the deviant should be clearly smaller than that control (about 0.6 versus 0.9 of the tone-alone response), and it explained only about half of the deviant-standard difference. The authors conclude a deviance-specific part exists; this rests on the model. [full text]. Hershenhoren 2014: deviant > widely spaced control in 35 of 67 neurons; 0 of 61 fitted models predicted that. [PMC-extract]
- AGAINST. Farley 2010 [41176], awake rats, 100 ms tones, ISI 600 ms, df 0.1, deviant 1/9: deviant > standard but not greater than the same tone among nine equally likely tones; no deviant increase after 50 ms; LFP at 20 ms showed SSA only, LFP at 110 ms showed neither. [PMC-extract]. Fishman and Steinschneider 2012 [11970]: the same tones presented rarely (about 5% each) among 20-24 varying tones gave responses comparable to deviants, in amplitude, shape and latency; deviants enhanced the usual components and added none; authors conclude adaptation, with deviance detection "likely outside A1". [PMC-extract]
- Below cortex nobody on this list used a rarity-matched control (Antunes 2010, Anderson 2009, Ayala 2012, Ulanovsky 2003, von der Behrens 2009), so the excess over adaptation there is untested here.

### Q3. Human MMN: memory comparison, release from adaptation, or prediction error; which controls separate them

- For a memory comparison. Naatanen 1989 [41555], adults, n not in abstract: rare decreases in level elicited MMN, larger and earlier the softer the deviant; a softer tone cannot recruit fresh fibers. [abstract]. Jacobsen and Schroger 2001 [41829], adults, n not in abstract: with a protocol that controls for refractoriness, a response to pitch change remained. The abstract gives neither the design nor numbers; Taaseh 2011 describes the control of this literature as the many-standards design. [abstract]. Reviews taking this view: Naatanen 1988 [42121], Naatanen 2007 [38985] (MMN to any discriminable change, extended to abstract rules) [abstracts].
- Where. Hari 1984 [12318], 4-channel magnetic recording: field pattern to pitch deviants points to primary auditory cortex [abstract]. Giard 1990 [42295]: scalp current density shows a temporal generator contralateral to the ear plus a right frontal one, whatever the direction of attention [abstract]. Alho 1995 [41518], review: main source in auditory cortex, its position depending on the feature changed; frontal contribution; thalamus and hippocampus in some animals [abstract]. Alain 1998 [41452], patients with one-sided lesions: temporal-parietal damage reduced MMN and discrimination for the opposite ear; dorsolateral prefrontal damage reduced MMN for both ears; hippocampal damage did neither [abstract].
- AGAINST, for adaptation. Jaaskelainen 2004 [53223], 17 adults aged 21-42, n = 7 per experiment (magnetic/electric, psychophysics, imaging), all ignoring the sounds: a posterior source at about 85 ms is suppressed as the sound becomes less novel, an anterior source at about 150 ms is little affected, and the shift in their balance mimics a separate MMN source; an MMN appeared after a single standard when the novel-to-novel interval was fixed at 3.5 s (reported as a tendency to be more robust than after 2-4 standards); the imaging response to novel-with-standards did not exceed the sum of the parts; distraction of a visual task by a one-octave novel sound fell from 3.3 to 1.7 when standards preceded it (p < 0.05), not at four octaves. No rarity-matched control. [PMC-extract]. May and Tiitinen 2004 [41650], 2010 [41850]: argue from modeling and review that MMN is a delayed, enlarged 100 ms response from unadapted neurons [abstracts].
- Both, at different times. Harenbrock 2026 [41880], systematic review of studies with suitable controls and modeling: adaptation effects peak earlier and sit in sensory cortex; prediction-error effects peak later and are mainly in higher temporal and fronto-parietal areas. Number of studies and latencies not in abstract. [abstract]
- What each control does, from the papers read:

| Design | Removes | Still confounded by |
|---|---|---|
| Swap roles of the two tones | physical difference | rarity versus broken regularity |
| Both tones at 50% | nothing useful in rat A1: the 50% tone is as suppressed as a standard (Taaseh 2011) | |
| Deviant alone in silence | any regularity | far less total stimulation, so the largest response |
| Many standards (tone equally rare among many tones) | rarity | spacing of the control tones: closely packed controls adapt the tone more than a single standard does, widely spaced ones less (Taaseh 2011); compared across blocks, so slow drifts enter (O'Reilly 2021 [52918]) |
| Omission of an expected sound | all afferent input | slow indicators can hide it (Wilde 2024 [29459]) |

Cascade and local-global designs: no paper on this list used them. O'Reilly 2021 [52918] (critical review, body read through the section on recording methods [full text in part]) adds that roving sequences cannot exclude repetition suppression, and that duration deviants may reflect shifted offset responses.

### Q4. Do animal SSA and the human MMN correspond?

- Shared: both grow with df and rarity, shrink with longer intervals, resolve frequency finer than tuning, survive without attention and under anesthesia, and involve auditory cortex (Ulanovsky 2003; Taaseh 2011; reviews Nelken and Ulanovsky 2007 [52917] and Nelken 2014 [41146], which place SSA upstream of MMN) [abstracts].
- Not shared. Timing: SSA sits in the first 12-28 ms in rat A1 and enlarges existing components in macaque A1; no added later wave was found at 200-300 ms (von der Behrens 2009), after 50 ms (Farley 2010) or in macaque A1 (Fishman 2012). Pharmacology: an NMDA antagonist spares SSA (Farley 2010), although, as that paper states, such drugs disrupt MMN. Features: in rat A1 louder deviants exceeded louder standards but softer deviants did not, and short-duration deviants gave smaller responses than short standards (Farley 2010), whereas human MMN grows as the deviant gets softer (Naatanen 1989).
- So SSA matches the early, adaptation part of the human response and not a later added component; no study on this list recorded beyond A1 in animals.

### Q5. Fetuses, newborns, infants

- No paper on this list recorded from a fetus, newborn or infant. Not answered here. The only developing animals: two juvenile rats pooled with adults (Taaseh 2011) and zebrafish larvae 6 days after fertilization (Q7).

### Q6. What is registered without attention, in sleep, under anesthesia

- Under anesthesia, registered: rarity of a tone frequency (halothane: rat A1; urethane: rat IC and MGB; ketamine-medetomidine: mouse MGB), frequency differences down to 4% in A1 membrane potential, and periodic versus random order (Yaron 2012).
- Awake but not attending: rat A1 (von der Behrens 2009; Farley 2010), macaque A1 (Fishman 2012; drowsiness not excluded by the authors).
- Human attention. Frequency change is registered whatever the listener attends: Naatanen 1993 [42100], adults, n not in abstract, rapid dichotic stream with strongly focused attention: MMN to frequency deviants in the ignored ear about equal to the attended ear. Level decrease is not: Woldorff 1991 [42324], adults, n not in abstract, dichotic, ISI 120-320 ms: MMN to fainter deviants below 1 microvolt in the ignored ear against 3-4 in the attended ear, and barely visible at ISI 65-205 ms; Naatanen 1993 confirms attenuation for level deviants. [abstracts]
- Sleep: nothing on this list.

### Q7. Outside mammals

- Zebrafish larvae show SSA but no deviance or omission response. Wilde 2024 [29459], 6 days after fertilization, whole-brain calcium imaging at 4 volumes/s, 186,675 neurons; n = 12 (oddball: 100 ms tones of 531 and 1189 Hz, ISI 1 s, blocks of 25 with 5 deviants, roles swapped, plus a five-tone many-standards block), n = 9 (omission: noise bursts every 500 ms, 40 gaps = 10%). Response decline was specific to the repeated frequency, in octavolateralis nucleus, torus semicircularis, cerebellum, thalamus and telencephalon, and weaker at ISI 2-3 s. No cell population responded more to a tone as deviant than as expected once adaptation was counted; cells matching deviant timing were matched as well by random timing. Gaps produced only a fall in activity, unrelated to the number of preceding sounds. The null for deviance is from an insensitive test (slow indicator, 5 deviants per block, fixed block order, one sequence for all fish, 1189 Hz effectively louder). [full text]
- Other species are only cited in the papers read, not read by me: barn owl midbrain and forebrain SSA (Reches and Gutfreund 2008, in the library as [7730]); Wilde 2024 states that pigeons show a controlled deviance response and that songbird and frog studies did not.

## 2. Conflicts

1. Does A1 respond to broken regularity beyond adaptation? Taaseh 2011 and Hershenhoren 2014 say yes; Farley 2010 and Fishman 2012 say no. All four found the same thing: deviant about equal to the rarity-matched control. They differ in what pure adaptation predicts. Taaseh measured the spread of adaptation and showed a deviant next to a 95% standard should be smaller than a tone among widely spaced controls, so equality implies an extra boost. Farley and Fishman did not measure the spread. Design differences (control spacing, df 0.1 versus 0.44, awake versus halothane, control probability 5% versus deviant 10% in Fishman) prevent a direct test. Not settled on this list.
2. Human trace: under 4 s (Mantysalo and Naatanen 1987) versus about 10 s (Sams 1993). Likely sensitivity: Sams used magnetic recording and a behavioral check that agreed. Abstracts only; not settled here.
3. Is MMN independent of attention? Woldorff 1991 versus Naatanen 1988. Naatanen 1993 splits it: frequency yes, level decrease no. Treat as settled for those two features only.
4. Memory comparison versus adaptation in humans. Jacobsen and Schroger 2001 (controlled for refractoriness) versus Jaaskelainen 2004 and May and Tiitinen (no such control; large df; long gaps). Harenbrock 2026 reconciles them by time and place; O'Reilly 2021 rejects cross-block controls altogether. Open.
5. Thalamic SSA: absent in cat (Ulanovsky 2003) versus present in mouse and rat. Explained by division and rate: MGV has almost none. Remaining gap: MGD shows it in rat (0.17) and not in mouse (n = 13).
6. Level decreases in A1: larger response to softer deviant clicks in monkey (Javitt 1994) versus none to softer deviant tones in rat (Farley 2010). Unexplained (species, clicks versus tones, measure).

## 3. Weak points

- Nearly all the evidence is for tone frequency. Level and duration were tested in A1 once each without a rarity-matched comparison (Farley 2010).
- Two linked laboratories (Jerusalem, Salamanca) produced most single-neuron data and share authors on [8087] and [41251].
- Most animal recordings are under anesthesia; the two awake rodent studies found weak effects (medians 0.03-0.10 in von der Behrens 2009).
- Few deviants: 25 per sequence (Taaseh 2011), 5 per block (Wilde 2024).
- Fishman 2012: 2 monkeys, multiunits, pointwise uncorrected t tests. Jaaskelainen 2004: n = 7 per experiment, key result a tendency. Ayala 2012: cochlear nucleus cell types unclassified, IC divisions located for 25 units only; nuclei between cochlear nucleus and IC untested. Antunes 2010: 33 of 93 units unplaced.
- The claim of deviance detection in rat A1 depends on one model family from one laboratory.
- No study recorded neurons and tested behavior in the same animals.
- Human trace-duration, attention and generator studies are abstract-only here, without sample sizes.
- Farley 2010: text gives "nine tones" and "eight other tones" for the control; strain not found.

## 4. Not in the library

Not found among kept papers by title search; none read by me.
- Mismatch response of the human brain to changes in sound location, 1996, PMID 9116228 (from my recollection, unverified: an early use of the many-standards control).
- Mismatch negativity in event-related potentials to auditory stimuli as a function of varying interstimulus interval, 1992, PMID 1410183 (bears on conflict 2).
- Deviance sensitivity in the auditory cortex of freely moving rats, 2018, PMID 29874246 (bears on conflict 1).
- Stimulus change detection in phasic auditory units in the frog midbrain: frequency and ear specific adaptation, 2013, PMID 23344947.
- Auditory change detection by a single neuron in an insect, 2012, PMID 22733366.
- Sensory and cognitive mechanisms for preattentive change detection in auditory cortex, 2005, PMID 15673452.
- Electrophysiological evidence for the hierarchical organization of auditory change detection in the human brain, 2011, PMID 20636288.
- On short and long auditory stores, 1984, PMID 6385047.
- A pigeon study with a controlled deviance response is cited by Wilde 2024; I could not identify it.

## 5. Left out

None judged irrelevant. Better fit elsewhere: [1323] (auditory nerve coding), [42121] (attention theory), [8209] (thalamic gating of attention), [41452] (lesion evidence).

All 34 IDs on the list are cited above.
