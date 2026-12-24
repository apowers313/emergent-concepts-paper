# Neural codes for elapsed time, from about 100 ms to minutes

Conventions: "PMID n" resolves to https://pubmed.ncbi.nlm.nih.gov/n/. [full] = open full text from PubMed Central retrieved and its results passages read; [abs] = abstract only. Each bullet ends with its grade. A paper cited once in full is later cited by author and year.

## 1. Cells that fire one after another across a delay ("time cells")

### Takeaway
Sequences of cells, each firing at its own moment after a start event, are recorded in hippocampus, medial entorhinal cortex, striatum, prefrontal and retrosplenial cortex of rats, mice, monkeys, bats and humans, over about 1 s to 40 s. They are tied to an event and a task, and they re-time or stretch when the interval changes. Whether they last beyond the first seconds, need a memory demand, or are needed for behavior is disputed.

### Cited Findings
- Rat hippocampal area CA1 (the hippocampal output layer), wheel running in the 10 s or 20 s delay of a memory task (3 rats, about 500 cells): each moment had its own active cell group; no such sequences in a wheel task without memory. Pastalkova 2008 Science PMID 18772431 [full]. ESTABLISHED (existence).
- Rat CA1, 10 s empty delay (4 rats): 175 neurons (53% of those recorded) fired at specific moments; time added information beyond location in about 75% of them. MacDonald 2011 Neuron PMID 21867888 [full]. Also in head-fixed, immobile rats. MacDonald 2013 J Neurosci PMID 24005311 [abs]. ESTABLISHED.
- Rat CA1 on a treadmill (6 rats, 927 cells): 70% of active cells carried both elapsed time and distance run. Kraus 2013 Neuron PMID 23707613 [full]. Time coding dominated when run time was fixed, distance coding when distance was fixed. Abramson 2023 eLife PMID 37842914 [abs]. SUPPORTED.
- Other sites: CA3 (Salz 2016 J Neurosci PMID 27413157 [abs]); mouse CA1 by calcium imaging (optical recording of cell activity), 10 s, 1,111 of 10,315 cells, 12.5% keeping their field over 4 days (Mau 2018 Curr Biol PMID 29706516 [full]); mouse medial entorhinal cortex, 6 s immobile wait, 7 mice (Heys 2018 Nat Neurosci PMID 30349104 [full]); rat dorsomedial striatum, 10 s, 84 of 105 neurons (Akhlaghpour 2016 eLife PMID 27636864 [full]); monkey prefrontal cortex and striatum (Jin 2009 PNAS PMID 19850874 [abs]); rat medial prefrontal cortex (Tiganj 2017 Cereb Cortex PMID 29145670 [abs]); monkey lateral prefrontal cortex, 1.6 s, 500 units (Tiganj 2018 J Cogn Neurosci PMID 29698121 [full]); monkey hippocampus (Cruzado 2020 Hippocampus PMID 33174670 [abs]); rat retrosplenial cortex (Subramanian 2024 Hippocampus PMID 39206817 [abs]); bat CA1, one population tied to location and one not (Omer 2023 Nat Neurosci PMID 36585486 [abs]). ESTABLISHED.
- Humans (27 patients): 79 of 509 hippocampal and entorhinal neurons were time cells across 30 s to 40 s word lists. Umbach 2020 PNAS PMID 33109718 [full]. Also across 10 s waiting gaps. Reddy 2021 J Neurosci PMID 34183446 [abs]. ESTABLISHED.
- Longest span: rat hippocampal and striatal cells with peaks or gradual rate changes over minutes (hundreds of s), developing with learning. Shikano 2021 Curr Biol PMID 33545048 [abs]. SUPPORTED.
- Opposing: over 10 s and 30 s delays (5 rats, 377 cells) reliable sequential cells covered only the first few seconds, then a steadily active group took over; neither predicted memory. Yuan 2025 Nat Commun PMID 40796558 [full]. DISPUTED (span beyond about 5 s).
- Interval change: doubling a 10 s delay made most cells (51 of 80) change or lose their field after a variable number of trials; 29 kept their timing in seconds and 5 stretched in proportion. MacDonald 2011 [full]. Rat CA1 (454 of 2,041 cells): doubling both judged intervals (5 s and 10 s to 10 s and 20 s) stretched fields 1.81 +/- 0.71 times; halving, 0.61 +/- 0.25. Shimbo 2021 Sci Adv PMID 33536211 [full]. Mouse CA1, delay raised from 5 s to 10 s: many time cells remapped from the first trial while odor-driven cells stayed. Taxidis 2020 Neuron PMID 32949502 [full]. Entorhinal cortex: longer waits added 2 new cells of 796; the same sequence ran slower (rank correlation -0.57 between sequence speed and wait). Heys 2018 [full]. ESTABLISHED (most fields are not fixed in seconds); DISPUTED (proportional stretch against re-timing).
- Learning and demand: present without a memory demand (Salz 2016 [abs]) and in naive mice passively exposed, but their number grew only with training (Taxidis 2020 [full]); sequences emerged over training in rats (Gill 2011 Hippocampus PMID 20665593 [abs]), in mouse eyeblink conditioning across a 250 ms gap (Modi 2014 eLife PMID 24668171 [full]) and in entorhinal cortex (Bigus 2024 Nat Neurosci PMID 38877306 [full]); absent in Pastalkova's non-memory control. DISPUTED (need for a memory demand); ESTABLISHED (training reshapes them).

### Inferences
- The code reads "time since this event in this task", not a shared clock.
- Stretching means many cells mark a fraction of the expected interval, not a count of seconds.

### Gaps
- No single-cell numbers were readable for spans above 40 s.

## 2. Ramping activity and population activity that runs faster or slower

### Takeaway
Firing that rises or falls steadily across an interval, with a slope set by the interval, is found in parietal, premotor and prefrontal cortex, thalamus, striatum, cerebellar nuclei, hippocampus, entorhinal cortex and dopamine cells. Whole population patterns stretch to fit the interval. Ramps also occur with no timing task.

### Cited Findings
- Monkey parietal area LIP: activity tracked elapsed time against a 316 ms or 800 ms standard (Leon 2003 Neuron PMID 12718864 [abs]) and the changing odds of a go signal over seconds (Janssen 2005 Nat Neurosci PMID 15657597 [abs]); when reproducing 529 ms to 1,059 ms, the ramp was shallower for longer intervals in 40 of 58 neurons (Jazayeri 2015 Curr Biol PMID 26455307 [full]). SUPPORTED (one group: all three papers are from one laboratory).
- Monkey medial frontal cortex producing 800 ms or 1,500 ms: firing profiles kept their shape, stretched in time; the two largest population components (about 40% of variance) had stretch-fit scores of 0.91 and 0.97. Wang 2018 Nat Neurosci PMID 29203897 [full]. Monkey medial premotor areas: seconds-range ramps (Mita 2009 Nat Neurosci PMID 19252498 [abs]); separate cells for time elapsed and time remaining (Merchant 2011 PNAS PMID 22106292 [abs]); cells tuned to intervals of hundreds of ms (Merchant 2013 J Neurosci PMID 23699519 [abs]). ESTABLISHED.
- Rats: secondary motor cortex ramps to a fixed level at a rate tied to waiting time (Murakami 2014 Nat Neurosci PMID 25262496 [abs]); thalamic ramps peaking before reward (Komura 2001 Nature PMID 11484055 [abs]); medial prefrontal profiles stretched in proportion to the instructed interval (Xu 2014 PNAS PMID 24367075 [abs]); prefrontal and striatal ramps that scale across intervals (Emmons 2017 J Neurosci PMID 28821670 [abs]). ESTABLISHED.
- Rat striatum: cells fired at delays across tens of seconds and rescaled when the interval changed (Mello 2015 Curr Biol PMID 25913405 [abs]); judging 0.6 s to 2.4 s (3 rats, 37 sessions), the population state ran faster on trials judged long (Gouvea 2015 eLife PMID 26641377 [full]). Mouse premotor cortex and striatum, 3 s and 6 s: time decoded equally well; striatum more sequence-like (Zhou 2020 Neuron PMID 32946745 [full]). ESTABLISHED.
- Monkey caudate ramped from the cue with interval-dependent slope; cerebellar dentate cells joined only in about the last 500 ms. Kunimatsu 2018 eLife PMID 29963985 [full]; Ohmae 2017 J Neurosci PMID 28242799 [abs]. SUPPORTED.
- Hippocampus: monkey cells with rates rising or falling across a delay (Sakon 2014 PNAS PMID 25489071 [abs]; Naya 2011 Science PMID 21817056 [abs]); human ramping cells, 25 of 51 entorhinal and 158 of 458 hippocampal neurons (Umbach 2020 [full]). ESTABLISHED.
- Mouse dopamine cell signals ramped over seconds before a self-timed lick; steeper ramps preceded earlier licks (12 mice). Hamilos 2021 eLife PMID 34939925 [full]. SUPPORTED.
- Without a timing demand: naive mice given stimuli at random 0.5 s to 2.5 s gaps showed ramps in visual and parietal cortex that carried decodable elapsed time and did not depend on predictability (Huang 2026 Sci Adv PMID 42627925 [full]); rat striatum carried elapsed time when duration was irrelevant, and decoded time did not follow the rat's judged duration (Toso 2021 Neuron PMID 34508666 [abs]). DISPUTED (that ramps are the animal's timer).

### Inferences
- A growing value exists, but its growth rate is set per learned interval; it is not one fixed rate per second.

### Gaps
- Ramps longer than tens of seconds rest on one abstract-only report (Shikano 2021).

## 3. Slow drift of population activity over minutes to hours

### Takeaway
Population activity in lateral entorhinal cortex, CA1, CA2 and prefrontal cortex changes gradually, so two population states grow less alike the longer the time between them. The rate of change depends on what the animal does in between.

### Cited Findings
- Rat lateral entorhinal cortex, free foraging: time decodable from seconds to hours from population state; weaker in medial entorhinal cortex and CA3 to CA1. In a repetitive task, coding of time across trials fell and coding of time within a trial improved. Tsao 2018 Nature PMID 30158699 [abs]. SUPPORTED.
- Monkey entorhinal cortex (349 neurons): 109 cells responded within about 1 s of image onset and decayed at different rates, so time since onset was decodable across 5 s. Bright 2020 PNAS PMID 32747574 [full]. SUPPORTED.
- Rat CA1 patterns for a repeated event grew more different over hours to days; CA3 stayed stable (Mankin 2012 PNAS PMID 23132944 [abs]). CA2 (62 cells, 5 rats): similarity fell steadily up to 64,800 s (18 h), then leveled near a correlation of 0.35; change over 21,600 s (6 h) exceeded the change between two enclosures (Mankin 2015 Neuron PMID 25569350 [full]). SUPPORTED (one group).
- Mouse CA1: overlap of active cells fell from about 60% at 5 days to about 40% at 30 days (Ziv 2013 Nat Neurosci PMID 23396101 [full]); recording day was decodable and nearby days shared cells across environments (Rubin 2015 eLife PMID 26682652 [full]); cell groups for two environments visited 18,000 s (5 h) apart overlapped above chance, 7 days apart at chance, and fear spread between them only at 5 h (Cai 2016 Nature PMID 27251287 [full]). ESTABLISHED.
- Gradual change within a session: rat CA1 across an odor list, predicting order memory (Manns 2007 Neuron PMID 17988635 [abs]); mouse CA1 over minutes (Liu 2022 Hippocampus PMID 35225408 [full]); rat medial prefrontal cortex (Hyman 2012 PNAS PMID 22421138 [abs]); human medial temporal neurons over minutes, reinstated at recall (Folkerts 2018 J Neurosci PMID 29615486 [abs]). ESTABLISHED.
- Human imaging: anterolateral entorhinal activity went with precise recall of when a frame occurred in a 1,680 s video (mean error 156 s). Montchal 2019 Nat Neurosci PMID 30643291 [full]. SUPPORTED.
- Mouse medial entorhinal cortex with no task or reward: 5,691 of 6,231 cells joined repeating sequences with periods of tens of seconds to minutes. Gonzalo Cogno 2024 Nature PMID 38123682 [full]. SUPPORTED.
- Time or activity: within a day, CA1 drift followed time spent actively running the track, not time elapsed (Khatib 2023 Neuron PMID 37315557 [abs]); over weeks, elapsed time changed firing rates and experience changed tuning (Geva 2023 Neuron PMID 37315556 [abs]); wheel exercise sped drift (de Snoo 2023 Curr Biol PMID 36750030 [abs]). DISPUTED (drift as a pure measure of elapsed time).

### Inferences
- Drift gives "how long ago" only as a distance between two states, and that distance mixes elapsed time with the amount of intervening experience.

### Gaps
- No study found showing an animal reading drift to judge elapsed time; Cai 2016 is the closest.

## 4. Causal evidence

### Takeaway
No manipulation abolishes all timing. Striatal and frontal disruption degrade seconds-range timing; hippocampal damage shifts timed responses earlier and matters most for durations of hundreds of seconds; medial entorhinal cortex matters for learning intervals; dopamine shifts timing in directions that disagree across studies.

### Cited Findings
- Hippocampus, seconds: fiber-tract (fimbria-fornix) lesions in rats left duration sensitivity intact but moved the response peak earlier than the 20 s target and erased time kept across a 5 s gap (Meck 1984 Behav Neurosci PMID 6696797 [abs]; Olton 1987 Brain Res PMID 3567565 [abs]); dorsal hippocampal lesions made mice respond proportionally early at 15 s and 45 s (Yin 2014 Philos Trans R Soc B PMID 24446500 [abs]) and rats early and less precise (Tam 2015 Hippocampus PMID 25331034 [abs]). ESTABLISHED.
- Hippocampus, minutes: silencing with muscimol (a drug that switches cells off) impaired rats' discrimination of close durations at minutes but not seconds (Jacobs 2013 J Neurosci PMID 23966708 [abs]); amnesic patients were impaired above 240 s but not at or below 90 s (Palombo 2016 Hippocampus PMID 26343544 [abs]); patients with one-sided medial temporal lobe lesions were impaired at estimating or producing intervals of minutes, with nothing said about shorter intervals (Noulhiane 2007 Neuroreport PMID 17558291 [abs]). ESTABLISHED.
- Medial entorhinal cortex: light-driven silencing during seconds 2 to 4 of a delay degraded CA1 time fields, spared place and object coding, and impaired memory (9 rats; Robinson 2017 Neuron PMID 28434800 [full]). Opposing: after permanent lesions (7 rats) time cells persisted though memory was impaired (Sabariego 2019 Neuron PMID 31056352 [full]). DISPUTED.
- Entorhinal behavior: lesions impaired 20 s but not 10 s trials (Vo 2021 Neurobiol Learn Mem PMID 34474155 [abs]); drug-gated silencing impaired interval reproduction, "an overestimation of elapsed time" (Dias 2021 J Neurosci PMID 34670849 [abs]); silencing during training held waits at 2.76 s against 3.04 s in controls, with no effect after learning (Heys 2020 Cell Rep PMID 32966784 [full]); silenced mice stayed at 57% to 59% correct on a duration-matching task (Bigus 2024 [full]). ESTABLISHED (entorhinal cortex affects timing); DISPUTED (learning only: Vo 2021 and Dias 2021 found deficits in already trained rats).
- Silencing CA2 input to CA1 degraded time cells and impaired choice. MacDonald 2021 PNAS PMID 33431691 [abs]. SUPPORTED.
- Striatum: lesions removed rats' temporal control at 10 s to 60 s (Meck 2006 Brain Res PMID 16890210 [abs]); muscimol flattened duration judgments (Gouvea 2015 [full]; Mello 2015 [abs]); cooling stretched and warming compressed both striatal activity and judgments, not movement (Monteiro 2023 Nat Neurosci PMID 37443279 [abs]); brief striatal inhibition set the ramp back, while frontal silencing paused it (median lick 0.79 s later) (Yang 2026 Nature PMID 41261137 [full]); monkey caudate muscimol, across 6 experiments, delayed self-timed saccades toward the opposite side only at 2,200 ms and made same-side saccades earlier at 400 ms, 1,000 ms and 2,200 ms (Kunimatsu 2018 [full]). ESTABLISHED.
- Opposing in humans: two people with bilateral basal ganglia lesions estimated and reproduced intervals normally but could not keep a steady tapping rhythm (Coslett 2010 PLoS One PMID 20428244 [full]); Parkinson patients off medication reproduced 8 s too long and 21 s too short (Malapani 1998 J Cogn Neurosci PMID 9869707 [abs]) yet performed normally on most perceptual timing tasks (Wearden 2008 Brain Cogn PMID 18329150 [abs]). DISPUTED.
- Frontal and premotor: prefrontal muscimol impaired discrimination of 3.0 s to 4.8 s (Kim 2009 Front Behav Neurosci PMID 19915730 [full]); cooling delayed responses (Xu 2014 [abs]); muscimol lowered precision without moving the peak at 10 s to 40 s (Buhusi 2018 Front Integr Neurosci PMID 29988576 [full]); monkey medial frontal muscimol raised error at 800 ms and 1,500 ms (Wang 2018 [full]); cooling songbird premotor nucleus HVC slowed song by up to 45% (Long 2008 Nature PMID 19005546 [abs]). ESTABLISHED.
- Primary visual cortex: light perturbation after the cue shifted the timing of visually cued licks only. Namboodiri 2015 Neuron PMID 25819611 [full]. SUPPORTED.
- Dopamine cells: activation slowed and inhibition sped time judgments (Soares 2016 Science PMID 27940870 [abs]); activation gave later and inhibition earlier responses, fitted as a moved threshold, not a changed rate (Erdagi 2026 J Neurosci PMID 41330634 [abs]); the opposite sign for self-timed licks (Hamilos 2021 [full]). Methamphetamine shifted rats' timing earlier, by about 10% (Maricq 1981 J Exp Psychol Anim Behav Process PMID 7229573 [abs]); amphetamines did the reverse in mice (Balci 2008 Psychopharmacology PMID 18648777 [abs]). DISPUTED.

### Inferences
- Timing behavior as a whole survives the loss of any one structure; each loss changes accuracy, precision or learning in a limited range (within its range, caudate-putamen lesions did remove temporal control: Meck 2006).

### Gaps
- No lateral entorhinal lesion study of interval timing was found.

## 5. Cerebellum and intervals under a second

### Takeaway
The cerebellar cortex is needed for the learned timing of a conditioned blink, and single Purkinje cells (the output cells of cerebellar cortex) learn a pause timed to the trained interval. Its role in judging durations is disputed.

### Cited Findings
- Rabbits blink just before the expected air puff; after anterior-lobe cortex lesions the blink remains but at a fixed very short latency (Perrett 1993 J Neurosci PMID 8463846 [abs]; Garcia 1999 J Neurosci PMID 10594075 [abs]); reversible silencing does the same (Kalmbach 2010 J Neurophysiol PMID 20130039 [abs]); mice lacking a form of Purkinje cell synaptic weakening lose the timing (Koekkoek 2003 Science PMID 14500987 [abs]). ESTABLISHED (cortex needed for blink timing); DISPUTED (synaptic weakening as the mechanism: rats learned blink timing normally with it blocked by a drug, Welsh 2005 PNAS PMID 16278298 [abs], and three mouse lines lacking it showed normal blink conditioning, Schonewille 2011 Neuron PMID 21482355 [abs]).
- Single cells: ferret Purkinje cells tracked up to 57,600 s (16 h) acquired a pause whose latency followed the trained interval and peaked just before the unconditioned stimulus (electrical stimulation, in decerebrate animals), with extinction and savings (Jirenhed 2007 J Neurosci PMID 17344387 [abs]), and two pauses for two intervals (Jirenhed 2017 PNAS PMID 28533379 [abs]); rabbit, 184 cells, pause timing matched blink timing (Halverson 2015 J Neurosci PMID 25995469 [abs]; Green 2005 Learn Mem PMID 15897252 [abs], 250 ms and 750 ms); mouse, 28 trained cells, firing drop predicted the blink trial by trial (ten Brinke 2015 Cell Rep PMID 26655909 [full]). ESTABLISHED.
- Timing inside the cell: a pause timed over hundreds of ms was learned with direct stimulation of the cell's input fibers and inhibitory cells blocked (Johansson 2014 PNAS PMID 25267641 [abs]). No independent replication found. Timed input does exist: two thirds of mouse granule cells (the input cells) acquired a response timed to the blink (Giovannucci 2017 Nat Neurosci PMID 28319608 [abs]). SUPPORTED (one group).
- People with cerebellar damage: fewer and earlier conditioned blinks with anterior-lobe damage, 43 patients (Gerwig 2005 J Neurosci PMID 15829644 [abs]; Topka 1993 Brain PMID 8353718 [abs]); more variable tapping and worse duration discrimination (Ivry 1989 J Cogn Neurosci PMID 23968462 [abs]); impaired at 100 ms to 600 ms and 8 s to 32 s (Nichelli 1996 Neuropsychologia PMID 8822733 [abs]) and at 400 ms and 4 s (Mangels 1998 Cogn Brain Res PMID 9714713 [abs]). Opposing: 21 stroke patients perceived durations normally (Harrington 2004 Brain PMID 14711883 [abs]). ESTABLISHED (blink timing); DISPUTED (duration judgment).
- Range: magnetic stimulation of human cerebellum impaired reproduction of 400 ms to 600 ms but not 1,600 ms to 2,400 ms; prefrontal stimulation the reverse (Koch 2007 Exp Brain Res PMID 17146647 [abs]). Monkey dentate silencing delayed self-timed saccades at 400 ms across 6 experiments (at 1,000 ms in 3 of the 6), not at 2,200 ms (Kunimatsu 2018 [full]), though stimulation advanced them from 400 ms to 2,400 ms (Ohmae 2017 [abs]). SUPPORTED.

### Inferences
- A single cell or local circuit can store one learned interval and emit one timed response, with no population sequence required.

### Gaps
- Johansson 2014 and Jirenhed 2007 could not be read in full.

## 6. Is there one dedicated clock region?

### Takeaway
No. Lesions dissociate by range and by task, timing can be changed within one patch of visual field or one sensory cortex, and isolated cortical tissue learns intervals. Some areas are engaged across many timing tasks.

### Cited Findings
- Shared machinery: rats transferred a learned duration from sound to light (Meck 1984 [abs]); attention to time raised activity in pre-supplementary motor area and striatum (Coull 2004 Science PMID 15001776 [abs]); human supplementary motor area holds an ordered map of preferred durations from 0.2 s to 1 s (Protopapa 2019 PLoS Biol PMID 30897088 [full]); parietal adaptation was duration-specific at 400 ms and 600 ms (Hayashi 2015 PLoS Biol PMID 26378440 [full]); disrupting auditory cortex impaired both auditory and visual timing (Kanai 2011 Exp Brain Res PMID 21318347 [abs]). SUPPORTED.
- Range dissociations: Koch 2007; Kunimatsu 2018; Jacobs 2013; Palombo 2016; Vo 2021; different activation at 0.6 s and 3 s (Lewis 2003 Neuropsychologia PMID 12887983 [abs]). ESTABLISHED.
- By sense and place: disrupting visual cortex impaired only visual timing (Kanai 2011 [abs]); adapting one patch of the visual field to flicker changed apparent duration only there (Johnston 2006 Curr Biol PMID 16527741 [abs]); practice at 100 ms carried to another tone frequency but not to 50 ms, 200 ms or 500 ms (Wright 1997 J Neurosci PMID 9133413 [abs]). SUPPORTED.
- Local circuits: rat visual cortex cells came to predict reward time (Shuler 2006 Science PMID 16543459 [abs]); salamander and mouse retinal cells fired at a break in a periodic sequence (Schwartz 2007 Nat Neurosci PMID 17450138 [abs]); cortical slices paired for 14,400 s (4 h) at 100 ms, 250 ms or 500 ms shifted their evoked activity toward that interval (median latencies 98 ms, 203 ms and 279 ms; Goel 2016 Neuron PMID 27346530 [full]). ESTABLISHED.

### Inferences
- Timing is a property of many circuits, each over its own range and input.

### Gaps
- No study recorded all the candidate areas at once during one timing task.

## 7. Is the neural scale of time even or compressed?

### Takeaway
Compressed. More cells mark early moments, and field width grows about in proportion to the time of the field, so the spacing is close to even on a logarithmic axis.

### Cited Findings
- Rat CA1: field peaks fell in successive fifths of the run in 38%, 17%, 13%, 13% and 19% of cells; width correlated with peak time at 0.50 (256 cells). Kraus 2013 [full]. ESTABLISHED.
- Rat CA1, 8 s delay (159 time cells of 625): median peak at 1.22 s; with trial-to-trial jitter removed, width grew linearly with peak time; density of peaks fell as a power of time with exponent 0.92 (95% interval 0.73 to 1.11), where 0 is even in seconds and 1 is even in log time. Cao 2022 eLife PMID 36250631 [full]. SUPPORTED.
- Monkey prefrontal cortex: width grew 0.15 s per second of peak time (correlation 0.48), with fewer cells late. Tiganj 2018 [full]. Same direction in rat CA1 and CA3 (Salz 2016 [abs]) and rat prefrontal cortex (Tiganj 2017 [abs]). ESTABLISHED.
- Rat prefrontal ramps slowed with time and fit a log better than a line. Kim 2013 J Neurosci PMID 23966703 [abs]. SUPPORTED.
- Stretching (section 1) means the compression is relative to the interval, not fixed in seconds.

### Inferences
- Steps are fine near an event and coarse far from it.

### Gaps
- No readable test of compression beyond about 20 s.

## 8. Development and experience

### Takeaway
Timed signals appear early and without timing training, but precision and number of cells grow with age and training.

### Cited Findings
- Mouse CA1 in the fourth postnatal week: self-generated sequences emerged mid-week, after cue-driven ones, first coding elapsed time and later distance. Leprince 2026 Curr Biol PMID 42167244 [abs]. SUPPORTED.
- Rat pups aged 12 to 15 days (n = 30) showed different freezing and breathing time courses for 20 s and 30 s odor-to-shock intervals, before the striatum was engaged. Boulanger Bertolus 2014 Front Behav Neurosci PMID 24860457 [full]. SUPPORTED.
- Rat pups aged 24 to 26 and 32 to 34 days both learned blinks at 200 ms and 500 ms; timing precision rose with age. Freeman 2003 Behav Neurosci PMID 12708525 [abs]. SUPPORTED.
- Human infants: at 5 months, adult-level conditioning at 650 ms but "minimal ability" to time blinks at 1,250 ms (Herbert 2003 Behav Neurosci PMID 14674840 [abs]); at 10 months, a brain response when a 1,500 ms gap was replaced by 500 ms, scaled by the ratio of the gaps (Brannon 2004 Cogn Brain Res PMID 15464354 [abs]; Brannon 2008 J Cogn Neurosci PMID 18275328 [abs]). SUPPORTED.
- Without timing training: Taxidis 2020, Huang 2026, Tsao 2018, Gonzalo Cogno 2024, Toso 2021, Goel 2016 (above). ESTABLISHED.
- With training: time cells (Taxidis 2020), entorhinal time cells' selectivity (Bigus 2024) and striatal ramping (Bruce 2021 Eur J Neurosci PMID 34097793 [abs]) all increased; but less-trained rats had a larger share of hippocampal time cells than heavily trained rats, 38% to 55% against 15% to 20% (Yuan 2025 [full]). ESTABLISHED (training changes them); DISPUTED (direction for hippocampal time cells).

### Inferences
- Circuits produce time-varying activity unprompted; learning selects, sharpens and re-times it.

### Gaps
- No recording of time cells or ramps before about postnatal day 21, and no rearing or deprivation study of any time code, was found. UNTESTED.

## Searches run (PubMed E-utilities; query and records)
- hippocampal time cells delay period (230); time cells entorhinal cortex (926); time cells human hippocampus single neuron (330); time cells bat hippocampus (13); time cells prefrontal cortex delay sequential (21); time cells striatum sequential firing interval (4); time cells learning emergence hippocampus calcium imaging (10); time cells logarithmic compression hippocampus (2); time cells medial entorhinal inactivation hippocampus (6); hippocampal time cells development juvenile (38); time cells hippocampus absence of memory demand (3); minute encoding neurons hippocampus striatum (5).
- striatum ramping OR sequential interval timing optogenetic inhibition mice D1 D2 medium spiny (67); dopamine clock speed interval timing optogenetic OR photometry replication opposite direction (22); hippocampal lesions temporal bisection OR "peak procedure" rats no effect timing (25); lateral entorhinal cortex temporal memory lesion rats time (5); Purkinje cell conditioned pause response intrinsic timing (5); Purkinje cell intrinsic timing mechanism parallel fiber stimulation conditioned pause replication (0); interval timing infant rats OR pups development duration discrimination (14); development time perception duration infants neural (9); representational drift hippocampus elapsed time versus active experience (0).
- Also: 144 author-plus-keyword lookups (0 to 15 records each) to find and verify the cited papers; 16 further topic queries (0 to 499 records); 14 broad queries that returned more than 1,000 records each and were not used.

## Looked for and not found, or not readable
- Not readable in full (PubMed Central withholds the text from its download service and its article pages refuse automated clients; no workaround attempted): Tsao 2018, Mello 2015, Jacobs 2013, Salz 2016, Tiganj 2017, Johansson 2014, Jirenhed 2007, Perrett 1993, Soares 2016, Monteiro 2023, Shikano 2021, Leprince 2026 and every other item marked [abs].
- Not found: an independent replication of cell-intrinsic Purkinje timing; any failed replication of the existence of time cells; time-cell or ramp recordings in animals younger than about 21 days; rearing or deprivation studies of time codes; lateral entorhinal lesions tested on interval timing; human single-cell recordings during an explicit interval-timing task; cerebellar manipulation in a rodent seconds-range timing task (checker: one exists -- silencing the rat lateral cerebellar nucleus gave no strong effect on seconds-range timing, Heslin 2022 Behav Neurosci PMID 36222639 [abs]).

## Eight claims that most deserve an independent check
1. Cao 2022: exponent 0.92 and linear growth of width (one dataset, model-based estimate).
2. Yuan 2025: reliable time cells end after the first few seconds, against Pastalkova 2008, MacDonald 2011 and Mau 2018.
3. Robinson 2017 against Sabariego 2019 on whether CA1 time cells need medial entorhinal input.
4. Shimbo 2021: stretch factors 1.81 and 0.61 for doubled and halved intervals.
5. Tsao 2018: range "seconds to hours" and the task effect (abstract only).
6. Dopamine direction: Soares 2016 and Erdagi 2026 against Hamilos 2021; Maricq 1981 against Balci 2008 (mostly abstracts).
7. Johansson 2014: timing intrinsic to one Purkinje cell (abstract only, one group).
8. Jacobs 2013 and Palombo 2016: hippocampus needed at minutes but not seconds (abstracts only; exact durations in rats not seen).
