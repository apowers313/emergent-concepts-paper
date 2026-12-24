# Citation check, batch 1 of 4: what the visual system starts with (51 findings)

## What this file is

The notes in this folder (10-newborn-vision.md to 80-segmentation-primitives.md) report what the
human and animal visual system has before visual experience, what needs early experience, and what
is learned. This file re-checks 51 of their findings against the cited papers. For each finding
it asks four things: does each cited paper exist as cited; does its abstract (or full text, where
open) say what the finding says, with the right species, age, task and direction of effect; does
the status label fit what was tested; and is there a published dispute or failed replication the
finding left out. It also flags any finding that rests on a computational model or on a presumed
inborn object kind, because the author's research rules exclude both.

The ids (F1, F5, F9 ...) are the numbering used when the findings were handed over for checking;
they do not appear in the notes. Each row therefore also gives the mechanism name and the number
of the note it comes from (10 = newborn vision, 20 = first year, 30 = spatial frames, 40 =
deprivation and controlled rearing, 50 = wiring before experience, 60 = self-motion versus world
motion, 70 = orienting and natural view, 80 = segmentation).

Result in one line: every cited paper exists (229 citation entries checked in PubMed or Crossref,
none invented). 30 findings stand as written, 21 need a correction, none should be dropped. The
corrections cluster in two places: status labels that say "before experience" or "learned" where
the animals or infants had already seen for days to months or where experience was never
manipulated, and disputes that were left out.

## The corrections that matter most

1. Ferret direction selectivity is brought out by early experience but not taught by it (F29, and
   F5 which leans on it). Cells of visually naive ferrets already carry weak direction biases, and
   these arise in dark-reared animals too (Van Hooser et al. 2012, PMID 22623671). The direction a
   cell ends up preferring is predicted by that initial bias. Unpatterned optogenetic activation of
   the cortex, with no visual motion at all, is enough to produce the increase in direction
   selectivity (Roy et al. 2016, PMID 26631152; review Roy et al. 2018, PMID 30001203). Only in the
   most immature animals do unusual motion patterns reshape tuning (Roy et al. 2020, PMID 31896763).
   So the ferret does not show that signed direction "can be built from exposure to moving
   patterns"; it shows a seeded signal that needs activity to mature.
2. For humans, "direction discrimination needs early visual experience" (F5) is not shown. The
   human data are an absence at 1 month and an onset at 6 to 8 weeks with experience never
   manipulated. Three results point the other way: preterm infants with extra weeks of vision do
   not show the direction response earlier (Birtles et al. 2007, PMID 18007197); macaque primary
   cortex cells recorded from 6 days are direction biased (Hatta et al. 1998, PMID 9804134); and
   kittens with no visual experience have direction-selective cells (Pettigrew 1974, PMID 4595665).
   The correct status for humans is unknown.
3. Whether newborns join two co-moving pieces across an occluder is more contested than stated
   (F41, F177). Valenza and Bulf 2011 (PMID 21676099) report joining by newborns not only with a
   sparse display but also with a real rod-and-box display "akin to those used in previous infants'
   studies" (their Experiment 4). That directly contradicts the Slater result, on which F177 rests
   its design conclusion "no built-in joining of regions across a gap". F177's named mechanism
   (segmentation into regions of uniform lightness or colour) was not tested by any cited study.
4. Enhancement of the whole interior of a figure region in primary visual cortex (F197) failed in
   an independent laboratory: in 98 of 102 cells the response to a large texture-defined figure did
   not differ from the response to background, and enhancement appeared only when the boundary lay
   near the receptive field, even when the monkey was rewarded for detecting the figure (Rossi,
   Desimone and Ungerleider 2001, PMID 11222659). The original recordings were from monkeys trained
   to make eye movements to the figures (Lamme 1995, PMID 7869121).
5. Four "before experience" labels cover animals or people who had already been seeing:
   - F93, newly sighted people: first tested 2 weeks after first glasses (a 29-year-old with
     lifelong uncorrected vision) and 1 and 3 months after cataract surgery (two children, one with
     light perception before). "At once" is not supported (full text of PMID 19891751).
   - F85, chicks and an expanding overhead disc: hatched in darkness but then housed in light with
     a hanging imprinting object and tested on day 4. They were naive to overhead motion, not to
     vision (full text of PMID 31659039).
   - F201, chicks and partly covered shapes: 2 to 3 days of exposure to the rearing display.
   - F105, macaque map of visual space: scanned at 10 and 18 days of age.
6. "Learned" for body-centred coding of saccade targets (F157) should be unknown: the change falls
   between about 3 to 4 and 6 to 7 months, experience was not manipulated, and the two reports
   suggest experience in one abstract and cortical maturation in the other.
7. "Continuously calibrated" for the grid firing pattern (F57) does not fit: the studies show that
   the pattern depends from moment to moment on self-movement signals (rats) or on vision (mice) in
   adults. They do not measure calibration or learning. Rats and mice also differ: rat grid
   patterns persist in darkness (Hafting et al. 2005, PMID 15965463), mouse patterns degrade.
8. The macaque evidence used to support matching of seen facial gestures (F25) has been challenged:
   a preregistered re-analysis of all macaque data found no matching above chance (Redshaw 2019,
   PMID 31337292).
9. The following of a moving face-like arrangement at birth (F21) was replicated in two hospitals
   within the first hour of life (Johnson, Dziurawiec, Ellis and Morton 1991, PMID 1786670). The
   finding cites only the failed replication.
10. F73 breaks the no-model rule in one clause: "under conflict they follow one source or the other
    from trial to trial" is the paper's alternation model, fitted to the data, not a measurement.
    Only the variability result (children no less variable with two sources than with one) is
    model-free.

## Table

Columns: "real" = each cited work exists with those authors, year and venue. "supported" = the
work reports the finding as phrased. "status right" = the label (before experience, needs early
experience, learned, continuously calibrated, contested, unknown) fits what was tested. PMIDs are
PubMed ids.

| id | mechanism (note) | real | supported | status right | correction and evidence | dispute the finding did not mention | rule breach | verdict |
|---|---|---|---|---|---|---|---|---|
| F1 | coarse luminance-contrast spatial vision (10) | yes | yes | yes | Adams et al. 1994 (PMID 7941376) describe a "broadband red" patch of 10.5 x 17.5 deg against an achromatic background at every relative luminance, not a saturated red against white; 14% of newborns passed with blue, 36% with green, 25% with yellow. The abstract names no task ("a new time-efficient method"), so "habituation and preference tasks" is unconfirmed. Preterm acuity matched age from conception but ran slightly ahead, which the authors read as a slight speeding by early vision (PMID 3750874). Other numbers confirmed: 0.69 c/deg at 39 to 40 weeks (PMID 3740187); n=119, contrast threshold 0.497 (PMID 25564453); cones 7.5 to 2 microns (PMID 3750868). | none; the evoked-potential figure is confirmed (4.5 c/deg in month 1, PMID 4090273) | none | keep-with-correction |
| F5 | discrimination of motion direction (10) | yes | yes | no | Status for humans should be unknown. Human data: no discrimination at 1 month over 1 to 43 deg/s (PMID 8759467), first at 6 to 8 weeks for one region against its neighbour and not for whole-field direction (PMID 8759468), evoked response at a median of 74 days (PMID 2017889). Experience was never manipulated. The ferret result (PMID 16604068) is the only support for "needs experience". | Preterm infants with extra weeks of vision did not show the response earlier (PMID 18007197). Macaque cortex is direction biased from 6 days (PMID 9804134). Kittens with no visual experience have direction-selective cells (PMID 4595665). The ferret effect is permissive, not instructive (see F29). | none | keep-with-correction |
| F9 | response to a looming patch (10) | yes | yes | yes | Orioli et al. 2018 full text confirms 20 newborns of 14 to 95 hours (mean 46.5), 18 blinks in 480 colliding presentations, collision versus miss t(19)=5.139. For collision versus receding the table prints t=3.602 with p=.006; the finding's 3.06 is the value that matches p=.006, so the paper is internally inconsistent. Only that comparison used side-by-side looking; collision versus miss compared looking across two successive trials. Ball and Tronick 1971: 24 infants of 2 to 11 weeks (PMID 5541165). Yonas et al. 1977 has no retrievable abstract; its result is confirmed only through Orioli's description. | Yonas, Pettersen and Lockman 1979 (PMID 546493, no abstract) is described in later reviews as finding more blinking to expansion at about 1 month; not verified here. | top-down flag correct: the newborn paper reads the preference as a representation of the space around the body | keep-with-correction |
| F13 | predictive tracking and anticipation (10) | yes | yes | yes | "Learned" fits the anticipation results: 2-month-olds within 2 minutes (Canfield and Haith 1991, abstract read), and 4-month-olds given 2 minutes of an unoccluded path against untrained 4-month-olds (PMID 12939406). It does not cover the pursuit lead at 5 months (PMID 9274766), which is an age change with no manipulation. Gains 0.50, 0.25, 0.11 at 3, 6, 12 deg/s confirmed (PMID 2392836). | none found | top-down flag correct | keep |
| F17 | size and shape constancy (10) | yes | yes | yes | Both newborn abstracts match (PMID 2332727, PMID 4088795). The abstracts give no ages in hours or days. The size study says it confirms a 1987 report by Granrud that could not be found in any index. | none found; still one journal study per result from one laboratory | none | keep |
| F21 | bias toward top-heavy, face-like blob arrangements (10) | yes | yes | yes | Add the successful replication: following of the face-like arrangement farther than scrambled versions, replicated in two hospitals in the first hour of life (PMID 1786670). All eight cited abstracts match: 40 newborns at a median of 9 minutes (PMID 1165958); upper-half element count (PMID 12428700, PMID 15147490); dark-on-light only (PMID 16284255); temporal half-field only with one eye (PMID 9778830); 35 newborns of 1 to 3 days did not follow the face-like pattern farther than the scrambled one (PMID 10504887). | Johnson et al. 1991 as above. Chick result (PMID 20590721), fetal report (PMID 28602654) and its critique (Scheel et al. 2018, Curr Biol 28:R594) all exist as described. | top-down flag correct | keep-with-correction |
| F25 | imitation of seen facial gestures (10) | yes | yes | yes | All six abstracts match (0.7 to 71 hours; n=83; 4-week light display; 106 infants, eleven models, four ages; 11 flaws; 336 effect sizes, d=0.68). | The supporting macaque result (Ferrari et al. 2006) was challenged by a preregistered re-analysis finding no matching above chance (PMID 31337292). The authors of the 106-infant study replied to the re-analysis of their data (PMID 30123972). | top-down flag correct | keep-with-correction |
| F29 | experience-dependent formation of cortical direction selectivity (20) | yes | partly | yes | "No direction selectivity at eye opening" should be "only weak biases": single cells of naive ferrets have weak direction biases (PMID 18946471), present in dark-reared animals too (PMID 22623671). Strobe-reared cats still tell opposite directions apart at high contrast; they need about 10 times threshold contrast to do so (PMID 3701416), so the loss is of sensitivity. | Unpatterned optogenetic activation of cortex without visual motion is enough to raise direction selectivity (PMID 26631152; PMID 30001203), and the acquired preference is predicted by the initial bias; instruction by the pattern seen occurs only in the most immature animals (PMID 31896763). This undercuts the design reading "learned from moving patterns". Kittens: direction selectivity present without visual experience (PMID 4595665). | none | keep-with-correction |
| F33 | depth from motion parallax (20) | yes | yes | yes | N=11, 8 to 29 weeks, one eye, "may be sensitive ... by 16 weeks" (PMID 19304609). The second abstract says pursuit and parallax sensitivity each rise with age (PMID 24353309); it does not report that one predicts the other beyond age. The need for an eye-movement signal is taken from adult and monkey work. | none found | none | keep |
| F37 | coupling of whole-field flow to stepping (20) | yes | yes | yes | Full text confirms 48 infants, mean age 93.14 hours, 8.60 steps with translating flow, 5.52 static, 5.92 rotating (PMID 19236388). | A later study of 22 three-day-olds: flow toward the infant gave more steps than static, flow away was intermediate (PMID 24604519), so the coupling is not clearly specific to the direction of travel. The 2021 null result on a treadmill is confirmed (PMID 34054670). | none | keep |
| F41 | grouping by common motion across an occluder (20) | yes | partly | yes | "Newborns with standard displays treat the pieces as two" holds for one laboratory only: Valenza and Bulf 2011 report joining with a real rod-and-box display like the standard one as well as with the sparse one (PMID 21676099). The narrow-occluder result at 2 months comes from Johnson and Aslin 1995 (Dev Psychol 31:739), which is not in the citation list. Confirmed in full text: 20 infants of 58 to 97 days, standardised weight .56 for targeted eye movements, motion discrimination not a predictor (PMID 18793055). Kellman and Spelke 1983 has no abstract. | as in the correction | top-down flag correct; model exclusion stated | keep-with-correction |
| F45 | smooth pursuit that predicts regular motion (20) | yes | yes | yes | Lag 170 to 70 ms between 1 and 3 months was measured with a wide oscillating pattern (PMID 8746245); the small-target results are from the 1997 study (PMID 9274766). | none found | none | keep |
| F49 | coupling between seeing the arm and moving it (20) | yes | yes | could-not-check | The abstract says only "newborn babies" and gives no ages (PMID 7839147); the full text could not be obtained. Unless the infants are shown to have been in their first days, "before experience" is not established, and the finding's own design note ("forming from the first weeks") describes early learning, not a starting capacity. Safer label: present in the first weeks, origin unknown. Same-laboratory extensions exist (PMID 8931396, PMID 10728203); no independent replication found. The 1982 newborn reaching abstract was read and matches. | none found | none | keep-with-correction |
| F53 | learning which landmarks are stable (30) | yes | yes | yes | Matches the abstract (PMID 7891125). This is learning in adult rats; "learned" would be an equally good label. | none found | none | keep |
| F57 | dependence of the position lattice on own movement commands (30) | yes | yes | no | Both results are as stated (PMID 26387719, PMID 27498565), but neither measures calibration or learning; they show moment-to-moment dependence in adults, origin unknown. The mouse study is about loss of vision, not movement commands. Passive transport removes limb feedback as well as the command, so a copy of the command is not isolated. | Rat grid patterns persist in darkness (PMID 15965463); mouse patterns degrade (also PMID 27449281). | none | keep-with-correction |
| F61 | side-of-field optic flow as a self-movement signal (30) | yes | yes | yes | Full text confirms every number: 0.47 against 0.25; random assignment at 29 to 32 weeks, 10 minutes on 15 days, 0.39 to 0.52 against 0.39 to 0.33; infants controlled the cart 9% to 26% of the time (PMID 18793056). | none found | none | keep |
| F65 | body-relative response after own displacement (30) | yes | yes | yes | Abstracts read for Rieser 1979, Bremner 1978, McKenzie et al. 1984 and Keating et al. 1986 (PMID 3948589) match. Acredolo 1978 and Bremner and Bryant 1977 exist but have no retrievable abstract. | none beyond those given | none | keep |
| F69 | self-produced locomotion and search after own displacement (30) | yes | partly | yes | The 72 and 25 percent figures are not in the abstract and could not be checked (PMID 1551326). That abstract also says watching the correct container was related to search success but not to locomotor status, which cuts against the design note that moving oneself helps by keeping attention on the location. In the infant search studies locomotor experience was not randomly assigned (walker use was the parents' choice), so "learned" is weaker here than for the moving-room result. Other abstracts match. | none beyond those given | none | keep-with-correction |
| F73 | combining landmark and self-movement estimates (30) | yes | yes | yes | Adults, but not children of 4 to 5 or 7 to 8 years, were less variable with both sources (PMID 18450447). | none found | "Follow one source or the other from trial to trial" is the paper's alternation model fitted to the conflict data, not a measurement | keep-with-correction |
| F77 | maintenance and sharpening of orientation tuning (40) | yes | partly | yes | Pettigrew 1974 does not report loss: selectivity for line against spot and for disparity was absent in normal and deprived kittens before week 4 and then failed to develop in the deprived ones (of 150 cells, 62 unresponsive, 2 selective) (PMID 4595665). "Present, then lost" comes from Crair, Gillespie and Stryker 1998: maps identical with or without vision until nearly 3 weeks, then deteriorating under continued deprivation (PMID 9438851). Ferret and rat statements confirmed. | none beyond those given | none | keep-with-correction |
| F81 | binocular correspondence and stereo depth (40) | yes | yes | yes | All numbers confirmed (3 to 4 days in weeks 4 to 5; 22% against 81%). A cited paper not used in the claim shows the loss is not total in humans: 7 of 30 children treated for congenital cataract, those with the shortest deprivation, showed coarse stereo depth when tested with large stimuli (PMID 8473116). | none found | none | keep |
| F85 | escape from an expanding patch (40) | yes | yes | no | Chicks were hatched in darkness, then housed singly in light with a hanging imprinting object, habituated to the arena and tested on day 4 (218 chicks, groups of 27 to 33). They lacked experience of overhead motion, not of vision. Label should read: no prior experience of the triggering motion. Mice: "very first exposure" confirmed, ordinary rearing (PMID 24120636). | none beyond the mouse dark-rearing result given | none | keep-with-correction |
| F89 | unlearned approach to jointed, speed-changing or self-started motion (40) | yes | yes | yes | Full text confirms eggs incubated and hatched in total darkness, 765 chicks, 13-point displays, test as first visual exposure, 6-minute observation (PMID 15934787). | none beyond the one given | top-down flag correct | keep |
| F93 | grouping by common motion in newly sighted people (40) | yes | partly | no | Tests were 2 weeks after first glasses for a 29-year-old with congenital absence of the lens and lifelong uncorrected vision, and 1 and 3 months after surgery for two children, one of whom had light perception before. "At once" and "before experience" should read: within 2 weeks to 3 months of treatment, at a time when static cues still failed (full text of PMID 19891751). | none found | none | keep-with-correction |
| F97 | shading, occlusion order and illusory contours (40) | yes | yes | yes | All abstracts match. The chick shading paper has no abstract. | none beyond those given | none | keep |
| F101 | spontaneous retinal waves (50) | yes | yes | yes | All five match; imaging in live mice at P3 to P9 confirmed in full text (PMID 23060192). | none | none | keep |
| F105 | map of visual space across visual cortex near birth, macaque (50) | yes | yes | no | Full text confirms two monkeys at 10 and 18 days, later maps at over 1.5 years, mean deviation 2.2 deg (PMID 28671063). The label should be "present by 10 to 18 days of vision", as the finding's own note concedes. | none found | none | keep-with-correction |
| F109 | direction selectivity in the retina (50) | yes | yes | yes | All match. The later paper says "we hypothesize" that the earlier claim of a need for vision was due to under-sampling (PMID 35021080); "attributed" is slightly strong. | none beyond those given | none | keep |
| F113 | direction selectivity in primate and human cortex (50) | yes | yes | yes | All match. The macaque abstract reports lower direction sensitivity in the first 4 weeks for cells recorded from 6 days to 8 weeks; it does not single out day 6. | none found | none | keep |
| F117 | biasing of orientation preference by restricted experience (50) | yes | yes | yes | All match. Shown only in kittens and juvenile mice, so "learned" here means shaped by experience in an early period, not adult learning. | none beyond the one given | none | keep |
| F121 | matching of the two eyes' orientation preferences (50) | yes | yes | yes | Full texts confirm medians of 27.5 and 11.0 deg in mice (PMID 20152130) and means of 27.91 and 11.04 deg in ferrets at P27 to P31 against P36 to P42 (PMID 32428433). | none beyond the kitten result given | none | keep |
| F125 | internally timed switch of cortical light responses before term (50) | yes | yes | yes | Full text confirms 8 of 9 infants between gestational weeks 27 and 34, switch at weeks 34 to 36, rats at P11 to P12 (PMID 20696384). | none | none | keep |
| F129 | motor-to-sensory prediction in mouse cortex (60) | yes | yes | yes | All seven abstracts match. | none beyond the exchange given | none; predictive-coding readings excluded as stated | keep |
| F133 | eye-centred coordinates as the native format in adults (60) | yes | yes | yes | Both abstracts match. | Whether world-fixed coding exists in human visual cortex is disputed: reported for a motion area (PMID 17195842), denied in a direct test (Gardner et al. 2008, J Neurosci 28:3988), and reported to build up over hundreds of milliseconds (PMID 23473558). | none | keep |
| F137 | recalibration of the eye-movement command (60) | yes | yes | yes | Rate constants 163 to 1,178 saccades confirmed (PMID 9065856); children of 10 to 41 months adapt as much as adults (PMID 27252640). | none | none | keep |
| F141 | recalibration of reaching and throwing under displaced vision (60) | yes | yes | yes | All six abstracts match. | none beyond those given | none | keep |
| F145 | infant sensitivity to heading from image flow (60) | yes | yes | yes | All three abstracts match. The design note "expansion should be learned, not built in" goes beyond these data and sits against the newborn looking preference for expansion on a collision course (F9) and stepping to ground flow (F37). | none found | none | keep |
| F149 | tuning of flow-to-posture coupling (60) | yes | yes | yes | All match. | none | none | keep |
| F153 | subcortical orienting pathway (70) | yes | yes | yes | Dubowitz et al. 1986 confirmed (PMID 2871388): premature infants up to about 48 weeks after the last menstrual period with gross destruction of occipital cortex, and one infant with no visual cortex. The two infants with one hemisphere removed were operated in the first year and were not newborns (PMID 1448169). | none beyond those given | none | keep |
| F157 | body-centred coding of saccade targets (70) | yes | yes | no | Status should be unknown. The change falls between 3 to 4 and 6 to 7 months; experience was not manipulated; one abstract says "probably through experience" (PMID 9455172), the other "may index maturation in cortical circuitry" (Psychol Sci 8:224). | none found; no independent replication found | none | keep-with-correction |
| F161 | anticipatory eye movements to a regular sequence (70) | yes | yes | yes | In Haith et al. 1988 the first 3 to 5 pictures were the baseline against which later reaction times were faster; infants did not "speed up within" them (PMID 3359865). | The longitudinal monograph found the percentage of anticipations "showed little lawful change" from 2 to 12 months (PMID 9353949), against the doubling at 4 months reported elsewhere (PMID 23967813). | none; model in the monograph excluded as stated | keep-with-correction |
| F165 | ceiling of three on separately tracked hidden items (70) | yes | yes | yes | All seven abstracts match. | Seven-month-olds tell 1 from 4 in looking tasks when the ratio is fourfold (PMID 19899916), so the failure is specific to keeping track of hidden items. Caution from the public record, not re-verified here: the first author of the monkey study was later found by the US Office of Research Integrity (2012) to have committed research misconduct in other studies; this paper is not among them and is not retracted. A brief PubMed search turned up no independent replication. | top-down flag correct | keep |
| F169 | content-driven gaze and agreement between viewers (70) | yes | yes | yes | Full text confirms .220 at 6 months, .386 at 12 months, .656 in adults; the 9-month value is .183, so the rise is not steady in that study (PMID 27134573). | none beyond those given | saliency-model analyses excluded as stated | keep |
| F173 | composition of the infant's own view (70) | yes | yes | yes | Confirmed: 15 falling to 5 minutes per waking hour (PMID 26016988); most faces within 2 feet for the youngest; only floor on 25.7% of crawlers' steps (PMID 24341362); 10 infants of 3 to 13 weeks in the edge study (PMID 38728400). | none | borderline: the edge study measures edges with an edge-detecting algorithm, the same kind of tool for which another study was set aside | keep |
| F177 | segmentation into regions of uniform lightness or colour (80) | yes | partly | no | The looking result is as stated (Slater et al. 1994). It shows that the complete rod was treated as new; it does not test segmentation by lightness or colour, and no cited study does. What is shown at birth is an absence of joining, and that is contested. | Newborns did join the pieces with stepwise motion (PMID 17107462) and with both sparse and real displays (PMID 21676099). | none | keep-with-correction |
| F181 | separating surface motion from own-movement displacement (80) | yes | yes | yes | Both abstracts match. The infants were moved passively in a chair, so the discounting cannot rest on a copy of their own motor command; it must use vestibular or whole-field visual signals. The design note about the action copy should be read with that in mind. | none found | top-down flag correct | keep-with-correction |
| F185 | static grouping cues acquired after sight onset (80) | yes | yes | yes | Retests at 18, 12 and 10 months confirmed in full text. The slit-viewing abstract says "many", not "most", failed at 6 months (PMID 34043950). | none | none | keep |
| F189 | grouping by shape similarity and splitting touching regions (80) | yes | yes | yes | All eight abstracts match. | none beyond those given | top-down flag correct | keep |
| F193 | training-dependent contour and figure signals in V1 (80) | yes | yes | yes | All five abstracts match. | Cells in primary visual cortex of anaesthetised, untrained cats are facilitated by collinear flanking elements (PMID 9468134), so a local linking signal exists without training; the training dependence concerns extended contours in clutter. | none | keep |
| F197 | enhanced response inside a figure region (80) | yes | partly | yes | The monkeys in the original study were trained to make eye movements to the figures (PMID 7869121), so the enhancement was measured in trained animals. | Failed replication: 98 of 102 cells showed no difference between a large figure and background, with enhancement only near boundaries, even when the figure was rewarded (PMID 11222659). | model in one cited paper excluded as stated | keep-with-correction |
| F201 | completion and form-background separation in chicks (80) | yes | yes | no | Chicks had 2 to 3 days with the rearing display, and separation from the background needed motion during rearing. Label should be "after minimal experience", as the finding's own note says. | Pigeons do complete moving shapes in some conditions (PMID 18546663) and after experience with the images (PMID 17727113), so "pigeons do not complete" is itself qualified. | top-down flag correct | keep-with-correction |

## What could not be checked

- Yonas et al. 1977 (infant blinking and head movement to expansion): the paper exists, but no
  index holds its abstract and the publisher page could not be read. Its result is confirmed only
  through the description in Orioli et al. 2018.
- The ages of the infants in van der Meer, van der Weel and Lee 1995 (F49): not in the abstract.
- The 72 and 25 percent search-success figures attributed to Bai and Bertenthal 1992 (F69): from a
  review, not in the abstract.
- These cited papers exist in Crossref or PubMed but have no retrievable abstract, so their
  content rests on other papers' descriptions: Kellman and Spelke 1983; Slater et al. 1990; Slater
  et al. 1996; Acredolo 1978; Bremner and Bryant 1977; Jouen et al. 2000; Bertenthal and Bai 1989;
  Lee and Aronson 1974; Hershberger 1970.

## Two places where findings pull against each other

- Direction of motion: F5 says it needs early experience, F113 says the question is open for
  primates, F109 says a direction signal is built into the mouse retina. After correction the three
  agree: a built-in direction signal exists at the sensor in mice, is seeded in ferret cortex and
  needs activity to mature, and for humans the origin is unknown.
- Expansion: F145 concludes that expansion as a signal should be learned; F9 and F37 report that
  newborns look longer at expansion on a collision course and step more to ground flow. The data
  agree on one point only: a link from expansion to an avoiding action is not present at birth.
