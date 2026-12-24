# Citation check, batch 4 of 4: what the visual system starts with (50 findings)

## What this file is

The notes in this folder (10-newborn-vision.md to 80-segmentation-primitives.md) report what the
human and animal visual system has before visual experience, what needs early experience, and what
is learned. This file re-checks 50 of their findings against the cited papers. For each finding it
asks four things: does each cited paper exist as cited; does its abstract (or full text, where
open) say what the finding says, with the right species, age, task and direction of effect; does
the status label fit what was tested; and is there a published dispute or failed replication the
finding left out. It also flags any finding that leans on a computational model or on a presumed
inborn object kind, because the author's research rules exclude both.

The ids (F4, F8, F12 ...) are the numbering used when the findings were handed over for checking;
they do not appear in the notes. Each row therefore also gives the mechanism name and the number
of the note it comes from (10 = newborn vision, 20 = first-year depth, motion and objects, 30 =
spatial frames and self-movement, 40 = deprivation and controlled rearing, 50 = wiring before
experience, 60 = self-motion versus world motion, 70 = orienting, attention and natural view, 80 =
segmentation).

How to read the columns:

- real: the cited works were found in PubMed or Crossref with the stated authors, year and journal.
- supported: yes, partly, no or could-not-check. "Partly" means the main claim holds but a detail
  is wrong, is unsupported by the citations given, or could not be read.
- status right: "yes" when the label is the best fit among the labels in use (before-experience,
  needs-early-experience, learned, continuously-calibrated, contested, unknown); "no" when another
  label fits what was tested better. "Before experience" is accepted for human newborns tested in
  the first days of life and for animals tested before eye opening or kept from light.
- PMID is the PubMed identifier. "Full text" means the open full text was read; otherwise the
  abstract was read.

Result in one line: all 187 cited works exist as cited (186 in PubMed or Crossref; the 1963
monograph was read from the author's archive site). 26 findings stand as written, 24 need a
correction, none should be dropped. Eleven status labels do not fit what was tested, and one
finding could not be checked at all because its only source has no retrievable abstract. No
finding rests on a computational model.

## The corrections that matter most

1. A newborn test of shape from motion alone does exist (F32, which says "no newborn test exists"
   and labels the mechanism "unknown"). Valenza and Bulf 2007 (PMID 17552938) habituated newborns
   to a moving shape that carried the same random texture as its background, so that only motion
   defined it, and the newborns then looked longer at a new luminance-defined shape. Newborns also
   preferred an illusory contour only when it was in motion. The motion was stepwise (stroboscopic),
   and the result comes from one laboratory. The label should be "contested: reported at birth by
   one laboratory", and the design statement that a motion boundary is the earliest usable region
   boundary gains support from it.
2. Inhibition of return does have developmental evidence, and it conflicts (F160, labelled
   "unknown" because "adult, patient and animal data do not date the mechanism"). One laboratory
   reports the effect in newborns (Valenza, Simion and Umilta 1994, doi:10.1016/0163-6383(94)90009-4;
   Simion and others 1995, doi:10.1016/0163-6383(95)90048-9; both confirmed by title only, no
   abstract in any index). Two other studies place its onset between 3 and 6 months (Clohessy and
   others 1991, PMID 23967814) and find it at 3 months for targets 10 degrees out but not 30
   degrees out (Harman and others 1994, PMID 8069287). The label should be "contested".
3. "Direction tuning is cheap to learn" is a ferret result and overstates even that (F112,
   labelled "learned"). The training numbers are right (full text of PMID 18946471). But ferret
   direction selectivity needs vision in an early window and does not recover when vision comes
   later (Li, Fitzpatrick and White 2006, PMID 16604068); lighting up the cortex directly, with no
   visual motion at all, also raises motion selectivity (Roy and others 2016, PMID 26631152); and
   only the most immature animals take on unusual motion patterns (PMID 31896763). In mice nearly
   all orientation-selective cells are direction selective at eye opening and dark rearing changes
   nothing (Rochefort and others 2011, PMID 21835340). Macaque cortex cells are direction biased at
   6 days (PMID 9804134). The label should be "needs-early-experience: a seeded bias that activity
   matures", and the conclusion should be limited to the ferret.
4. Four "before experience" labels cover animals or people who had already been seeing.
   - F80, macaque disparity-tuned cells: recorded at postnatal day 6 after 6 days of normal
     two-eye vision; no monkey without visual experience was tested (PMID 8987756). Say "present
     by day 6". The supporting kitten remark is itself disputed: 3- and 4-week-old kittens were
     adult-like and 2-week-olds had fewer such cells but had them (Freeman and Ohzawa 1992,
     PMID 1464764).
   - F92, chicks: the chicks lived with the display for days before testing, and separation from
     the background appeared only when the shape had moved during rearing (PMID 33749292). What is
     shown is that one moving shape on one background is enough, not that no experience is needed.
   - F184, newly sighted people: tested 2 weeks to 3 months after treatment, one with lifelong
     blurred vision, as the finding's own note says. The label should be "early in visual
     experience", and the later use of static cues after 10 to 18 months is "learned".
   - F76, the retinotopic map in monkeys: the cited monkeys were 10 and 18 days old with normal
     vision, and the map was read from correlated spontaneous activity (full text of
     PMID 28671063). They were not kept from light. The same paper is misdescribed as "newborn" in
     F20. The orientation-column and eye-column evidence in F76 does come from light-deprived
     animals and stands.
5. The same double-step saccade study is labelled "learned" in F20 and "unknown" in F64. "Unknown"
   is right: experience was not manipulated, and the authors suggest experience in one abstract
   (PMID 9455172) and maturation of cortical circuits in the other
   (doi:10.1111/j.1467-9280.1997.tb00416.x).
6. Onset of depth from two eyes (F16, labelled "needs-early-experience"). The only cited studies
   that test what sets the onset disagree with each other (PMID 22711824 versus PMID 9950592), so
   for onset the label is "contested". The onset age also depends on method: weekly forced-choice
   preferential looking found a preference for crossed disparity at 8 weeks, not 16 (Kavsek 2013,
   PMID 23558013).
7. Felt shape to seen shape (F24). A positive newborn result is missing: 12-hour-old newborns
   matched a seen shape to one felt in the mouth (Kaye and Bower 1994,
   doi:10.1111/j.1467-9280.1994.tb00627.x). And the finding's fallback, "sensitivity to
   simultaneity is the part present early", rests on a result that held only when the seen face
   was upright; with the same video inverted the newborns showed no preference for synchrony (full
   text of PMID 24268410). It is not evidence for a general simultaneity detector.
8. Flow and stepping in newborns (F8 and F148). The paper both findings rely on for head movement
   (Jouen and others 2000) has no abstract in any index and its publisher page could not be read,
   so that part is unverified; F148 rests on it alone. Separately, F8 concludes that "distinct
   signals for kinds of flow do not exist" at the start, but its own first citation shows 3-day-olds
   stepping more to translating than to rotating flow (PMID 19236388). What is absent, at 4 to 6
   months, is a distinct scalp evoked response to expansion (PMID 18093371).
9. Three disputes were left out of animal findings.
   - F88, mouse visual cortex and coupled running: similar responses arise when a drifting grating
     that is not coupled to running simply stops (Muzzu and Saleem 2021, PMID 34610298); the
     original group replied that coupling still greatly enhances the response in an
     experience-dependent way (PMID 36821437). The dependence on coupled rearing stands; the
     reading as "prediction" is disputed.
   - F84, zebrafish: a later quantitative study found no significant rotational vestibular eye
     reflex in larval fish until they were much larger (Beck and others 2004, PMID 15269231). The
     rabbit and cat evidence is unaffected.
   - F72, rat pups: with spaced and warmed trials, 19- and 20-day-olds learned both the
     distant-cue and near-cue tasks and 18-day-olds neither (Brown and Whishaw 2000,
     PMID 11084605), against the reported 3-day gap.
10. Three more labels claim more than was tested. F60 ("continuously-calibrated"): every infant
    was 5 to about 16 months old and nothing was measured later in life; "learned, tuned with each
    new posture" is what the age comparison supports. F144 ("contested"): the dispute is about
    which signal adults use, not about origin; origin was not tested, so "unknown". F192
    ("learned"): the evidence is late development, a practice effect, and damage from abnormal
    early input, which fits "needs normal early input and develops late"; learning is an inference.
11. Two statements have no source among the citations given. F120 gives a macaque sensitive
    period ("birth to about 6 weeks, mild at 10 weeks") with no macaque paper cited; the closest
    study found the strongest effect at 1 week and none at 12 weeks (PMID 9133391). F120 also says
    "only in a bounded window", but adult mice still shift, more slowly (PMID 12818182, 18842887).
12. Acuity (F172) joins two methods in one sentence: 0.7 cycles per degree is a behavioural figure
    and 20 an evoked-potential figure. By evoked potentials acuity is already 4.5 in the first
    month (PMID 4090273), so the rise within one method is about 4.5-fold, not 30-fold.

## Table

| id | mechanism (note) | real | supported | status right | correction and evidence | dispute the finding did not mention | rule breach | verdict |
|---|---|---|---|---|---|---|---|---|
| F4 | storage of a feature conjunction and novelty preference (10) | yes | yes | yes | Confirmed from abstracts: after familiarisation newborns prefer a recombination of colour and orientation (PMID 1945730); novelty preference for a colour and for a shape survives a switch of eye (PMID 6676710). "Before experience" holds in the newborn sense only: the infants had seen for hours to days. Bulf and others 2011 (PMID 21745660) concerns regularities in a sequence of shapes, not conjunctions, and reports that newborns learned only the simpler of two sequence structures. The angle result in the note is confirmed (PMID 2072083). | none found; PubMed holds neither a replication nor a failed replication of the conjunction result | none | keep |
| F8 | coupling of translating flow to stepping and head movement (10) | yes | partly | yes | Stepping numbers confirmed (n=48, PMID 19236388; n=22, PMID 24604519; in the second study the pattern moving away gave an intermediate step count). Jouen and others 2000 could not be read (no abstract in any index, publisher page refused), so the sentence on backward head movement scaled to flow speed is unconfirmed. The conclusion that distinct signals for kinds of flow do not exist is contradicted by the first citation: at 3 days stepping already differs between translating and rotating flow. PMID 18093371 shows something narrower: at 4 to 6 months scalp evoked responses do not separate expansion from translation or rotation. | none found | none | keep-with-correction |
| F12 | release of gaze, and number of items held (10) | yes | yes | yes | Confirmed (PMID 1488267, 23967813, 14669897). Atkinson and others compared only 1- and 3-month-olds and found 3-month-olds far less disrupted, so release is largely in place by 3 months and easy by 4. The ages missing from the Ross-Sheehy abstract are in a later open paper by the same group: 4- and 6-month-olds succeed with one item only, 8- to 10-month-olds and older with several (full text of PMID 24106485). Same result as F48 and F164. | With one brief exposure instead of a repeating stream, 6-month-olds fail with two different-coloured items and 8-month-olds pass (PMID 24106485), so the stream task may overstate what is held. | none | keep |
| F16 | depth from the two eyes (10) | yes | yes | no | All numbers confirmed from abstracts (PMID 6933571, 7432532, 8113005, 22711824, 9950592). The two preterm studies that test what sets the onset disagree, so for onset the label is "contested". That normal two-eye input is needed to keep the function is true but rests on work not cited here, for example people who squinted in childhood, with ages 1 to 3 years most sensitive (PMID 1188363). | Onset age depends on method: forced-choice preferential looking found a preference for crossed disparity at 8 weeks, against 12 to 15 weeks by looking time (PMID 23558013), and 13 weeks for uncrossed disparity (PMID 27454245). | none | keep-with-correction |
| F20 | body-centred versus retinal coding of saccade targets (10) | yes | yes | no | Results confirmed (doi:10.1111/j.1467-9280.1997.tb00416.x for 4 to 6 months; PMID 9455172 for 3 and 7 months); both abstracts are graded ("tended to", "more often"), not all-or-none. Label should be "unknown", as F64 gives for the same study: experience was not manipulated, and the authors suggest experience in one abstract and maturation of cortical circuits in the other. The supporting remark on monkeys is wrong on age: the monkeys in PMID 28671063 were 10 and 18 days old with normal vision (full text). | none beyond the tension already stated; the only later use of the task found is in toddlers with developmental disorders (PMID 12667539) | none | keep-with-correction |
| F24 | matching a felt shape to a seen shape (10) | yes (PubMed lists Streri alone for the 2003 paper; Crossref lists Streri and Gentaz) | partly | yes | Confirmed: right hand yes, left hand no (PMID 15193944); held-then-seen yes, seen-then-held no, texture both ways (PMID 17444979); n=48, 16 and 32 (PMID 10546333); newly sighted (PMID 21478887). Corrections: (1) a positive result is missing: 12-hour-old newborns matched a seen shape to one felt in the mouth (Kaye and Bower 1994, doi:10.1111/j.1467-9280.1994.tb00627.x); (2) only the third Maurer experiment was an exact replication, and the first found an effect on the first test trial in one group that the second did not repeat; (3) in PMID 24268410 newborns (mean age 45 to 50 hours) preferred synchronous touch only when the seen face was upright, and showed no preference with the same video inverted (full text), so it does not show a general sensitivity to simultaneity. | Schwenkler 2012 (PMID 23145281) argues the newly sighted may have failed for a purely visual reason (not yet able to see solid shape), not for lack of a link between touch and vision. | The simultaneity point rests on a result that holds only for an upright face-like stimulus, which its authors read as body perception; that part needs the top-down flag. | keep-with-correction |
| F28 | cortical direction selectivity, human onset (20) | yes | yes | yes | All numbers confirmed (PMID 2017889, 16137739, 3702994, 18007197, 8759468; 7 weeks in PMID 26418729). The design sentence needs a limit: what is absent early is the cortical evoked response and looking-time discrimination. A direction-following eye reflex is present from birth (stated in PMID 12705955; see F84 and F152). | Infant macaques at 10 days orient selectively to the direction of moving dots (PMID 15733340) and macaque cortex cells are direction biased at 6 days (PMID 9804134). | none | keep-with-correction |
| F32 | region boundaries and solid shape from motion alone (20) | yes | partly | no | Ages confirmed: 2 months, 24 per experiment (PMID 14717241); 3 months (PMID 3956314); 8 weeks (PMID 10909245); 16 and 24 weeks (PMID 2965746); 5 and 7 months (PMID 6488967). "No newborn test exists" is wrong: newborns habituated to a shape defined only by motion against a same-textured background then preferred a new luminance-defined shape, and preferred an illusory contour only when it moved (Valenza and Bulf 2007, PMID 17552938; stepwise motion; one laboratory). Label should be "contested: reported at birth by one laboratory". | as in the correction | none | keep-with-correction |
| F36 | size and shape constancy (20) | yes | yes | yes | Confirmed (PMID 2332727, 4088795, 17154780). "Before experience" in the newborn sense. | Earlier work with fixation time found no evidence of size constancy at 6 to 20 weeks (PMID 17741984) and placed it later in the first year (McKenzie, Tootell and Day 1980, doi:10.1037/0012-1649.16.3.163, title only). PubMed holds no later replication of the newborn result; the size study cites a 1987 conference report by Granrud as agreeing. | none | keep |
| F40 | separating self-produced from thing-produced image motion (20) | yes | yes | yes | Confirmed from the abstract (PMID 2965750). | none found; single study | top-down flag correct | keep |
| F44 | predictive gaze across a period of occlusion (20) | yes | yes | yes | Numbers confirmed in full text (PMC193601): 20.11, 36.46 and 31.97 percent, 16 infants per group, training of four 30-second trials; trained 6-month-olds scored 26.69 percent, that is no gain. Others confirmed from abstracts (PMID 14711489, 17683347, 17026976, 33430535, 17328710, 9775511). | The 4-month gain is gone after a 30-minute delay unless a brief reminder is shown, and a brief exposure alone is not enough (PMID 18448114). So it is acquired in minutes but not kept at 4 months, whereas at 6 months a new path is kept for 24 hours. | Several sources frame the result as object concepts or a principle of inertia; the finding restates gaze data only, but the flag should be true. | keep-with-correction |
| F48 | number of separately held things (20) | yes | yes | yes | Confirmed (PMID 16984295, 16226561, 11933999, 16260263, 16911437; doi:10.1111/1467-7687.00313). Monkeys chose the larger of 1 v 2, 2 v 3, 3 v 4 and 3 v 5 and failed 4 v 5, 4 v 6, 4 v 8 and 3 v 8 (PMID 10819154), which fits "up to 4". Duplicates part of F12 and F164. | 14-month-olds pass the limit of three when the array can be split into groups (PMID 18626025), so the limit counts groups, not single things. | top-down flag correct | keep |
| F52 | anchoring the heading code to a visual landmark (30) | yes | yes | yes | Full text of PMID 25660541: earliest cue-rotation ensembles at day 15; on the day of eye opening only some ensembles followed the cue, from the next day control was significant; thalamic proportion 22 percent the day before eye opening and 48 percent on the day. Blind-mouse results confirmed (PMID 36123333). | An independent group also found the heading code before eye opening, with vision serving to anchor it (PMID 25466682). The blind-mouse paper reads its strain difference as a lasting effect of vision around eye opening, which is some evidence for an early period. | none | keep |
| F56 | metric position lattice, grid cells (30) | yes | yes | yes | Full text of PMID 37782787: 2 of 31, 0 of 21 and 1 of 32 on days 1 to 3, 6 of 28 (21.4 percent) on day 7; rats reared 2 to 3 months. Stable grid cells at days 20 to 21 (full text of PMID 20558720); day 19 in PMID 22557949. | The same-issue study from the other laboratory reported rudimentary grid cells when pups first left the nest at about 2.5 weeks, refining slowly (PMID 20558721), so the onset age differs between the two groups. | none | keep |
| F60 | visual control of posture (30) | yes | yes | no | Confirmed from abstracts (PMID 9425672, 866081); Lee and Aronson 1974 has no abstract. The label does not fit: all infants were 5 to about 16 months, the comparison is across ages, and nothing was measured in older children or adults. Best label "learned (tuned with each new posture), inferred from age comparisons". "Should exist from the start" is not shown here either: the youngest group was 5 months. | none found | none | keep-with-correction |
| F64 | eye-centred to body-centred location code (30) | yes | yes | yes | Confirmed (PMID 9455172). Same study as F20; the two should carry the same label. | The companion paper suggests maturation of cortical circuits instead of experience (doi:10.1111/j.1467-9280.1997.tb00416.x). | none | keep |
| F68 | compensating for own rotation without landmarks (30) | yes | yes | yes | Confirmed: 4 to 8 months (PMID 2262764); six turns, ages 7, 11, 14 and 19 months, direction at 11 to 19 and position at 19 (doi:10.1111/j.2044-835X.1989.tb00806.x); rotating room (PMID 21884319). The toddler sentence comes from Newcombe and others 1998, which has no indexed abstract and was seen only as a search tool's summary. Bremner and others 1994 (PMID 8027705) tested 1.5 to 4 years and found few errors by 3 years. | none found | none | keep |
| F72 | place coding from distant landmarks alone (30) | yes | yes | yes | Confirmed (PMID 23037305, 3828056). | The rat dissociation is disputed: with spaced trials and warming between trials, 19- and 20-day-olds learned both tasks and 18-day-olds neither (PMID 11084605). A later study again found near-cue use at day 17 to 18 and distant-cue use at day 20 (PMID 17680604). | none | keep-with-correction |
| F76 | retinotopic map, eye-specific columns and orientation tuning (40) | yes | partly | yes | Confirmed: eye columns in monkeys delivered into darkness (PMID 8774447); orientation-selective cells in dark-reared kittens from day 8 (PMID 671298); cat maps the same to nearly 3 weeks with eyes open or closed (PMID 9438851); mouse orientation selectivity forms with cortical activity silenced (PMID 26523644). Corrections: (1) the retinotopy citation does not concern light-deprived animals: the monkeys were 10 and 18 days old with normal vision and the map was read from correlated spontaneous activity (full text of PMID 28671063); (2) mice have orientation-selective cells but no orientation maps; (3) no ferret study is cited in this finding (see F116). Wiesel and Hubel 1974 has no abstract; a one-line index summary confirms monkeys with eyes closed near birth. | Eye-specific columns do need spontaneous retinal activity even though they do not need vision (PMID 17046688). | none | keep-with-correction |
| F80 | binocular disparity tuning (40) | yes | yes | no | Confirmed (PMID 8987756); a later study found the same in two visual areas at 2 weeks (PMID 18753321). The label does not fit: the monkeys had 6 days of normal two-eye vision and no monkey without visual experience was tested. Say "present by day 6". | The kitten note is itself disputed: with gratings shown separately to each eye, 3- and 4-week-old kittens were adult-like and 2-week-olds had fewer such cells but had them (PMID 1464764), against PMID 4595665. | none | keep-with-correction |
| F84 | optokinetic and vestibulo-ocular gaze stabilisation (40) | yes | yes | yes | Rabbit and cat numbers confirmed (PMID 301828, 7274362, 7173363); children (PMID 2486492). For zebrafish the abstract reports only the vestibular reflex in dark-reared fish (PMID 9413674). | A later quantitative study found robust optokinetic following shortly after hatching but no significant rotational vestibular eye reflex until the fish were much larger (PMID 15269231); canal size was shown to be the limit in frog larvae (PMID 18685033). Drop the zebrafish vestibular clause. | none | keep-with-correction |
| F88 | prediction of visual flow from own movement (40) | yes | yes | yes | Confirmed (PMID 28602353). | Similar responses arise when a drifting grating not coupled to running stops, and running enhances them (PMID 34610298); the original group replied that coupling still greatly enhances the response in an experience-dependent way (PMID 36821437; rejoinder PMID 36821444). The dependence on coupled rearing stands. | "Prediction" is the reading of a predictive-processing account; the measured fact is a response to flow halts that depends on coupled rearing. Model excluded as stated. | keep-with-correction |
| F92 | separating a moving region from its background, chicks (40) | yes | yes | no | Confirmed from abstracts (PMID 33749292, 8532500). Neither study tests before visual experience: the chicks lived with the display for days before the test, and separation from the background appeared only when the shape had moved during rearing. What is shown is that one moving shape on one background is enough. | none found | top-down flag correct | keep-with-correction |
| F96 | geometric size illusions (40) | yes | yes | yes | Full text of PMID 25942545: nine children aged 8 to 16, tested within 48 hours of first-eye surgery, 6 of 9 and 9 of 9 individually significant; before surgery they could see hand movements near the face. Text of the 1963 monograph: sight lost at about 10 months, grafts at 52, verticals in the Hering and Zollner figures reported parallel, Poggendorff "all one line", no depth in the outline cube. Abstracts: PMID 25740284, 28743012. Fine and others 2003 has no abstract. | as stated in the finding | none | keep |
| F100 | alignment of vision with another sense (40) | yes | yes | yes | Confirmed (PMID 15509745, 4048948, 34534443, 17873871). Supporting and not cited: dark-reared cats acquired the combining response as adults after repeated paired exposure, even under anaesthesia (PMID 20371810). | as stated | Senna and others score patients against a statistically optimal (ideal-observer) benchmark; the finding uses only the comparison with sighted controls, which is acceptable. Mark "model excluded". | keep |
| F104 | registration of two maps by shared activity (50) | yes | yes | yes | Full text of PMID 19804762: cortical axons arrive at day 6 and refine by day 12, before eye opening at day 14 to 15; the split fails when cholinergic retinal waves are disrupted. | none found | none | keep |
| F108 | retinal wave direction (50) | yes | yes | yes | Full text of PMID 34437090 confirms the ages, the direction (temporal to nasal on the retina, forward to backward in the visual field), and reduced collicular direction selectivity with orientation selectivity spared at days 14 to 16. The counter-observations in the note are confirmed (PMID 20720127, 35021080). | as stated | none | keep |
| F112 | acquisition of direction selectivity from moving stimuli (50) | yes | yes | no | Numbers confirmed in full text (PMID 18946471; the animals were anaesthetised during training). Ferret direction selectivity needs vision in an early window and does not recover if vision comes later (PMID 16604068); activating the cortex with light alone, with no visual motion, raises motion selectivity (PMID 26631152); only the most immature animals take on unusual patterns (PMID 31896763). Label should be "needs-early-experience: a seeded bias that activity matures". | Species differ: in mice nearly all orientation-selective cells are direction selective at eye opening and dark rearing changes nothing (PMID 21835340); macaque cells are direction biased at 6 days (PMID 9804134). "Cheap to learn" is a ferret result. | none | keep-with-correction |
| F116 | maintenance and sharpening of orientation tuning (50) | yes | yes | yes | Confirmed (PMID 9438851, 11429605, 8254372, 8160387). | none found | none | keep |
| F120 | windows of heightened plasticity (50) | yes | partly | yes | Confirmed: kitten (PMID 5498493), mouse (PMID 8627365), inhibition (PMID 9822384, 10724170), homeoprotein (PMID 18692473), matrix nets in adult rats (PMID 12424383); the dark-rearing delay was read directly for cats (PMID 2029762) and mice (PMID 20152130). The macaque dates have no source among the citations; the closest study found the strongest effect of closing an eye at 1 week, declining after, and none at 12 weeks (PMID 9133391). | "Only in a bounded window" is too strong for mice: closing an eye in adults still shifts responses, more slowly and by strengthening the open eye (PMID 12818182, 18842887). | none | keep-with-correction |
| F124 | vision needed only to maintain the retina-to-thalamus connection (50) | yes | yes | yes | Confirmed (PMID 17046691, 18448657). With deprivation from day 25 synapses still weakened but no extra inputs were recruited. | none found | none | keep |
| F128 | cancellation of vestibular input caused by own head movement (60) | yes | yes | yes | Full text of PMID 26237366: two monkeys; 41 fastigial neurons recorded, of which the 21 that respond to head motion alone were analysed; 20 vestibular-nucleus neurons; time constants 24 trials (neurons) and 34 trials (behaviour). Abstracts: PMID 11245697, 14999061. | none found | "Expected versus actual feedback" is the forward-model reading; the measured fact is a response that reappears when command and movement are decoupled and fades over about 24 trials. | keep-with-correction |
| F132 | scaling of retinal responses by eye, head and body position (60) | yes | yes | yes | Confirmed (PMID 4048942, 7746323, 9732870, 23259954). | as stated | none | keep |
| F136 | visible scene as first reference, command copy as fallback (60) | yes | yes | yes | Confirmed (PMID 8736258, 7063881); the 1975 and 1976 papers have no abstract. | none found | The mechanism name is the authors' interpretive account; the measured facts stand. Model excluded as stated. | keep |
| F140 | adult recalibration of the vestibulo-ocular reflex (60) | yes | yes | yes | Confirmed (PMID 16992507, 16992508, 1086347, 15536010). The reversal of timing was seen in one subject, the one who wore the prisms for 27 days. Miles and Eighmy 1980 has no abstract. | none found | none | keep-with-correction |
| F144 | heading from image flow (60) | yes | yes | no | All numbers confirmed (PMID 1875243, 10195110, 10368396, 2299447, 7975351, 11090678, 10196591). The dispute concerns which signal adults use to discount rotation, not developmental origin; origin was not tested, so the label should be "unknown". | none beyond the stated one; a PubMed search found no recordings from these neurons in infant or deprived animals | none | keep-with-correction |
| F148 | posture response to image flow in newborns (60) | yes | could-not-check | could-not-check | Jouen and others 2000 exists (Infant Behav Dev 23:271-284) but has no abstract in PubMed, Crossref, OpenAlex or Semantic Scholar, and the publisher page refused the request. Same paper as in F8. Treat as unverified until the paper is read. | none found | none | keep-with-correction |
| F152 | reflexive orienting to a peripheral or moving patch (70) | yes | yes | yes | Confirmed: 40 newborns, median age 9 minutes (PMID 1165958); gap effect in the first 3 days at 20 and 30 degrees (doi:10.1111/1467-7687.00066); pursuit under 15 percent of the time and none above 32 deg/s (PMID 487885). Eye-head coupling in PMID 1388805 was measured from 2 weeks, not in the first days. | The comparison of feature arrangements failed in a third laboratory: 1- to 3-day-olds turned farther to patterned than to blank stimuli but no farther to the face-like arrangement than to the scrambled one (PMID 10504887). This supports keeping only the orienting turn. | top-down flag correct | keep |
| F156 | learned suppression of the reflexive turn (70) | yes | yes | yes | Confirmed (PMID 7672460, 23967813, 9541777). The author reads the 4-month result as maturation of frontal eye-movement control; what is shown to be learned is the suppression within a session. | none found | none | keep |
| F160 | inhibition of return and the midbrain pathway (70) | yes | yes | no | Adult, patient and animal results confirmed (PMID 2531204, 16448982, 12495530, 23552072, 12806122; doi:10.1111/1467-9280.00166). "No developmental dating" is wrong; see the next column. Label should be "contested" and should match the other findings on this mechanism. | One laboratory reports the effect in newborns (doi:10.1016/0163-6383(94)90009-4 and doi:10.1016/0163-6383(95)90048-9, titles only). Others place its onset between 3 and 6 months (PMID 23967814) and find it at 3 months for targets 10 degrees out but not 30 (PMID 8069287). | none | keep-with-correction |
| F164 | infant limit on items held at once (70) | yes | yes | yes | Confirmed (PMID 14669897, 16984295, 24106485, 16226561, 22095976, 23770623). Repeats F12 and F48. | none beyond those stated | none | keep |
| F168 | early scanning: one feature at a time (70) | yes | yes | yes | Confirmed (PMID 2303772, 7982349, 1269319, 33430528, 6534000). In the first study a flickering stimulus made older infants revert to the early pattern. | none found | none | keep |
| F172 | development of acuity and of the usable visual field (70) | yes | partly | yes | Numbers confirmed (PMID 3740187, 4090273, 10506555, 8258506, 9775323, 8759434). The first sentence joins two methods: 0.7 is a behavioural figure and 20 an evoked-potential figure. By evoked potentials acuity is already 4.5 cycles per degree in the first month, so the rise within one method is about 4.5-fold, not 30-fold. | none found | none | keep-with-correction |
| F176 | clutter and skewed frequency of what is in view (70) | yes | yes | yes | Full text of PMC5124080: 5,775 scenes, 745 kinds, median 8 per image, four coders asked for five labels each, 7 kinds in over 1,000 images making 33 percent of instances, over 75 percent of kinds in 25 images or fewer. The adult search study used frames from one-year-olds' toy play, not mealtimes (PMID 35988453). | none | Saliency-model analysis excluded as stated. | keep |
| F180 | joining separated regions by common motion (80) | yes | yes | yes | Confirmed (PMID 3948595, 10476606, 15482449, 17107462, 21676099); 20 infants aged 58 to 97 days (full text of PMID 18793055). Kellman and Spelke 1983 has no abstract. The narrow-occluder result at 2 months comes from Johnson and Aslin 1995 (doi:10.1037/0012-1649.31.5.739), which is missing from the citation list. Valenza and Bulf 2011 report joining by newborns with an ordinary display as well (their fourth experiment). | as stated | top-down flag correct | keep |
| F184 | uniform-region segmentation plus joining by motion after congenital blindness (80) | yes | yes | no | The abstract confirms three people, failure of static grouping cues, success with motion, and use of static cues after 10 to 18 months (PMID 19891751); it gives no ages or intervals, which the check file 90-verify.md in this folder records from the full text. Not before experience: testing began 2 weeks to 3 months after treatment and one person had lifelong blurred vision. Label should be "early in visual experience", with later use of static cues "learned". | A larger group operated late recovered colour, size and simple shape differences quickly but showed little recovery within a year for illusory contours, shading and occlusion (PMID 26299519), against "parsing skills can be acquired even late in life". | model excluded as stated | keep-with-correction |
| F188 | grouping by lightness similarity (80) | yes | yes | yes | Confirmed (PMID 10889944; doi:10.3233/DEV-2008-2402; PMID 17002533). The age of the infants in Quinn and Bhatt 2006 is not in the abstract and was not checked. Related: 3- to 4-month-olds group by lightness but not by form (doi:10.1111/1467-9280.00459). Quinn, Burke and Rush 1993 has no abstract. | none found | none | keep |
| F192 | linking a contour from separated fragments (80) | yes | yes | no | Confirmed (PMID 15474571, 18093632, 10518600, 20149911, 14977335, 14977336). The cited evidence shows late development, a practice effect, and damage from abnormal early input. That fits "needs normal early input and develops late"; "learned" is an inference, as the finding's own note concedes. | The support claimed from newly sighted patients is mixed: a group operated late showed little recovery within a year for illusory contours and occlusion (PMID 26299519). | none | keep-with-correction |
| F196 | cells signalling which side of a contour is the figure (80) | yes | yes | yes | Confirmed (PMID 10964965, 15996555, 21543756, 19285475, 28058269, 27807174, 19144846). A PubMed search for these cells in infant, dark-reared or deprived animals returned only computational models, so "no developmental evidence" stands. | as stated | none | keep |
| F200 | texture-independent segmentation by opposed motion across species (80) | yes | yes | yes | Full text of PMID 36790170: 12 mice, 4 tree shrews, 4 mouse lemurs, 2 macaques; mice did as well with the motion removed; macaques dropped only where the figure was not visible in a still frame. | none | model excluded as stated | keep |

## What could not be checked

- Jouen, Lepecq, Gapenne and Bertenthal 2000 (newborn head response to flow): the paper exists, but
  no index holds its abstract and the publisher page could not be read. F148 rests on it alone and
  one sentence of F8 rests on it.
- These cited papers exist in PubMed or Crossref but have no retrievable abstract, so their content
  was not read here: Lee and Aronson 1974; Kellman and Spelke 1983; Quinn, Burke and Rush 1993;
  Fine and others 2003; Bridgeman, Hendry and Stark 1975; Stevens and others 1976; Miles and Eighmy
  1980; Wiesel and Hubel 1974 (a one-line index summary confirms the visually naive monkeys).
- Newcombe and others 1998 (toddlers searching after moving with surroundings hidden): seen only as
  a search tool's summary of the abstract, which agrees with the finding.
- The two newborn inhibition-of-return papers (Valenza, Simion and Umilta 1994; Simion and others
  1995): confirmed by title, journal and year only.
- Details that are not in the abstracts and were not read in full text: the age of the infants in
  Quinn and Bhatt 2006 (F188); whether optokinetic following was tested in the dark-reared
  zebrafish (F84); the exact ages of the newborns in the Slater studies (F4, F36); the size of the
  Muller-Lyer effect in the 1963 case (F96; the other illusion results were read).
- The macaque sensitive-period dates in F120 could not be traced to any cited paper.

## Findings that repeat or pull against each other

- F12, F48 and F164 all report the same change-detection result (one item at 4 to 6 months, several
  from 8 to 10 months). It is one result, not three.
- F20 and F64 report the same double-step saccade study with different labels ("learned" and
  "unknown"). "Unknown" is the one the evidence supports.
- F8 and F148 rest on the same unread paper for newborn head responses to flow.
- F28 (human, "unknown") and F112 (ferret, "learned"): after correction they agree. In the ferret a
  seeded direction bias needs early activity to mature; in the mouse it is present without vision;
  in the macaque it is present in the first week; for humans the origin is unknown.
- F16 and F80 do not conflict: cells tuned to disparity are present in the macaque by day 6, weeks
  before the behaviour appears, and human behaviour appears at 2 to 4 months. Neither shows what the
  system has before any two-eye vision.
- F40 and F20 remain in tension, as F20 says: at 16 weeks infants who are moved discount their own
  displacement in a looking-time task, while 3- to 4-month-olds do not correct a saccade target for
  their own previous eye movement.
