# Citation check, batch 3 of 4: what the visual system starts with

This file checks 50 research findings about which mechanisms of egocentric visual perception are present
before visual experience, which need early experience, which are learned and which are recalibrated for
life. The findings were collected by other researchers into the eight topic files in this directory
(10-newborn-vision.md through 80-segmentation-primitives.md). Each finding names a mechanism, makes a
claim, cites studies and carries a status label. For every finding this check asked five things:

1. Do the cited works exist with those authors, year and journal?
2. Does the abstract (or the full text where it is open) say what the finding says, with the same species,
   age, task and direction of effect?
3. Does the status label fit what was actually tested?
4. Are there failed replications or published disputes the finding left out?
5. Does the finding lean on a computational model or on a presumed innate object kind? (The project only
   accepts empirical studies of humans and animals, described at the level of features.)

How to read the table

- id: the finding's number in this batch, followed by its mechanism and the topic file it came from
  (10 = newborn vision, 20 = first-year depth, motion and objects, 30 = spatial frames and self-movement,
  40 = deprivation and controlled rearing, 50 = wiring before experience, 60 = self-motion versus world
  motion, 70 = orienting and attention, 80 = segmentation).
- real: every cited work was found in PubMed or Crossref with matching authors, year and journal.
- supported: yes, partly, no or could-not-check. "Partly" means the main claim holds but a number or a
  detail is wrong or could not be read.
- status right: "yes" when the label given is the best fit among the labels in use (before-experience,
  needs-early-experience, learned, continuously-calibrated, contested, unknown); "no" when another label
  fits the evidence better. "Before experience" is accepted for human newborns tested in the first days
  of life and for animals tested before eye opening; the caveat is stated where it matters.
- Evidence depth: A = abstract read, F = full text read, S = known only through another source.
  PMID = PubMed identifier.

Every cited work that is indexed in PubMed or Crossref was found with the stated authors, year and
journal; one monograph (Gregory and Wallace 1963) is not indexed and was not checked. No finding had to be
dropped. Six status labels do not fit the evidence (inhibition of return at birth, linking patches across
an occluder, guided reaching, posture-specific learning, release of gaze, and gaze capture). Fourteen
findings need a correction that changes how they should be used, and seven more need a small correction
of fact; all are listed first.

## Most important corrections

1. Linking two co-moving patches across an occluder (F19, labelled "learned"). A study the finding does
   not mention reports that newborns (mean age 72 hours) treat the two visible ends as connected when the
   motion is stroboscopic instead of smooth (Valenza, Leo, Gava and Simion 2006, Child Dev 77:1810,
   PMID 17107462). The main source (Johnson et al. 2008) discusses and disputes that result. The label
   should be "contested", not "learned".
2. Visually guided reaching (F23, labelled "needs-early-experience"). The monkeys were first shown a hand
   at 35 days and then improved within ten hours. That shows learning from sight of the limb at whatever
   age it first happens; no closing early period was shown. The label should be "learned", which is what
   the duplicate finding F87 already says for the same studies.
3. Inhibition of return at birth (F11, labelled "before-experience"). The newborn result comes from one
   laboratory, has no abstract in any index, and could only be seen as a search tool's summary of a
   repository abstract. It conflicts with onset between 3 and 6 months in three other studies. The label
   should be "contested", and it must agree with F159, which calls the same mechanism "unknown".
4. Posture-specific learning at an edge (F63, labelled "continuously-calibrated"). Every study tested
   infants of 9 to 18 months. They show learning that is tied to a posture and is repeated for the next
   posture; nothing was measured in older children or adults. The label should be "learned", with the
   stated dispute about transfer.
5. External frame for touch (F75). The label "needs-early-experience" stands, but the wording "built from
   visual experience in the first months" is contradicted. Fourteen children whose congenital cataracts
   were removed in the first 5 months show a normal crossed-arm cost, while a teenager treated at 7 years
   does not (Azanon et al. 2018, PMID 28452406), and a man treated after 2 years shows only partial
   recovery (Ley et al. 2013, PMID 23499851). The vision that matters comes after early infancy.
6. Release of gaze from a patch that stays visible (F155, labelled "unknown" because "no study tests
   whether visual experience is required"). One did: preterm infants disengaged faster than full-term
   infants of the same age from conception until about 16 weeks (Hunnius et al. 2008, PMID 18568902).
   The evidence is that extra visual experience advances it; the label should say experience contributes.
7. Onset of binocular function (F123). The claim that onset follows time since birth is contradicted by a
   study the neighbouring finding F7 cites: in 18 preterm and 79 full-term infants, eye alignment,
   convergence and fusion began at the same age from conception, not from birth (Weinacht et al. 1999,
   PMID 9950592). The two studies used different measures; the conflict should be stated.
8. Selective patches in higher visual cortex (F107). Two conflicts are missing. Monkeys reared without
   seeing the image class for 6 to 24 months preferred it on first exposure (Sugita 2008, PMID 18172214),
   against the source's statement that the looking preference is not innate. Congenitally blind humans
   have the selective region at the usual place when exploring by touch (Ratan Murty et al. 2020,
   PMID 32839334), against the reading that seeing the class is necessary.
9. Map of visual space (F103). "Without waves" is inaccurate. The knockout mice used still have retinal
   waves with an altered pattern (Sun et al. 2008, PMID 18757739; Stafford et al. 2009, PMID 19874788),
   and whether waves instruct or merely permit refinement is disputed (Chalupa 2009, PMID 19580684,
   against; Xu et al. 2011, PMID 21689598, for).
10. Adult limit on items held at once (F163). "4 items of 4 features each" has failed to replicate:
    features from the same dimension compete for capacity (Wheeler and Treisman 2002, PMID 11900102), and
    accuracy falls as features per item rise (Oberauer and Eichenberger 2013, PMID 23716004; Hardman and
    Cowan 2015, PMID 25089739). Also the tracking source says up to 5 of 10 items, not about 4.
11. Lifelong recalibration of position and viewpoint tolerance (F83). The monkey result is solid; the
    human extension is weak. A human brain-imaging test found no change in size tolerance after the same
    kind of training (Van Meel and Op de Beeck 2020, PMID 32353487) and only small, statistically weak
    effects for viewpoint (same authors 2018, PMID 29441006).
12. Matching a seen shape to a felt shape (F95). A published critique argues the failure may be a purely
    visual deficit, since newly sighted patients may not yet see three-dimensional shape well enough for
    any matching (Schwenkler 2012, PMID 23145281). The finding should carry that caveat.
13. Capture of gaze by contrast, pattern, onset and motion (F167, labelled "before-experience"). The label
    fits only pattern and contrast (infants under 5 days). Motion is first shown at 7 weeks, and onset and
    looming only in adults. Split the label by input.
14. Coherent motion before coherent form (F195). True in infancy, but the stated build order "form later
    and more slowly" does not hold afterwards: in 360 children of 4 to 11 years motion reached adult
    levels slightly later than form (Gunn et al. 2002, PMID 11997698, a source the finding cites).
15. Smaller corrections of fact: newborn smooth pursuit occurs up to 32 deg/s and keeps pace with the
    target only up to 19 deg/s (F27); the fall of the reflex gain to 25 percent was reached by three of the
    four subjects, not the one who wore prisms for 2 days (F15); the human colour study used only a colour
    arrangement test, not wavelength discrimination (F99); "awake" is not established for the youngest
    ferrets (F115); head-motion data came from 30 of the 45 infants (F175); the direction bias of
    6-day-old macaque cortical cells was weaker than in adults (F179); ferret cells show weak direction
    selectivity just before eye opening, and flash-reared cats lost orientation as well as direction
    selectivity (F111).

## Table

| id, mechanism, source file | real | supported | status label, right? | correction and evidence | dispute not mentioned | rule breach |
|---|---|---|---|---|---|---|
| F3 orientation discrimination in newborns (10) | yes | yes (A) | before-experience: yes | No correction. Slater 1988 PMID 3249667; Atkinson 1988 PMID 3249666; Braddick 1986 PMID 3702994. "Newborn" means the first days, not zero experience. | none found | none |
| F7 symmetric optokinetic following through one eye (10) | yes | yes (A) | needs-early-experience: yes | Numbers confirmed: 24 infants of 3 to 35 weeks, asymmetry to about 5 months (PMID 7090188); 140 infants, 3.2 falling to 0.7 octaves between 3 and 24 months (PMID 10820624). Dependence on experience rests on cataract patients (PMID 2486492, abstract gives no numbers). | none found | none |
| F11 inhibition of return (10) | yes | partly (Clohessy A; Valenza 1994 and Simion 1995 S) | before-experience: no, use contested | Newborn result seen only as a search summary; no abstract in PubMed, Crossref, Europe PMC or Semantic Scholar. Clohessy 1991 PMID 23967814 confirmed. Must agree with F159. | Already stated; add Harman 1994 PMID 8069287 and Johnson and Tucker 1996 PMID 8812042 on the 3-to-6-month side | none |
| F15 visual recalibration of vestibulo-ocular gain (10) | yes | partly (A) | continuously-calibrated: yes | The 25 percent plateau was reached by the subjects exposed 6, 7 and 27 days; the 2-day subject showed only a substantial reduction. In the 27-day subject gain took 2 to 3 weeks to recover. PMID 16992508. | none found | none (the paper infers a network account; not used) |
| F19 linking co-moving patches across an occluder (10) | yes | yes (F for Johnson 2008) | learned: no, use contested | 20 infants of 58 to 97 days confirmed; completion unrelated to motion discrimination and to age (r = -.26), related to targeted scans. PMID 18793055. | Valenza et al. 2006 PMID 17107462: newborns link the ends under stroboscopic motion | top-down flag correctly set |
| F23 visually guided reaching (10) | yes | yes (A) | needs-early-experience: no, use learned | Held and Bauer 1967 PMID 4959671; Hein and Held 1967 PMID 6061894; Clifton 1993 PMID 8404258 (12.3 versus 11.9 weeks confirmed). No closing period was shown. | none found | none |
| F27 optokinetic following and rudimentary pursuit (20) | yes | partly (A) | before-experience: yes | Pursuit velocity rose with target speed to 19 deg/s and pursuit was seen up to 32 deg/s; whole-field following was present to 40 deg/s but its speed rose only to 25 deg/s. PMID 487885. Thresholds: PMID 12705955, 8759464. | none found | none |
| F31 timing of the defensive blink (20) | yes | yes (A) | unknown: yes | No correction. PMID 17292779, 18023301. Of the six who switched, five switched from image angle and one from angular velocity. | none found | none |
| F35 static pictorial depth cues (20) | yes | yes (A) | contested: yes | No correction. PMID 635576, 6747545, 16617839, 19328557 (16 samples, 475 infants of 5 to 5.5 months), 21893347. | none found | none |
| F39 postural use of optic flow at the field edges (20) | yes | yes (F) | learned: yes | All numbers confirmed in the full text of Uchiyama 2008 PMID 18793056. The training study used 11 trained and 12 control infants recruited at 29 to 32 weeks. | none found | none |
| F43 completion of a partly hidden shape in chicks (20) | yes | yes (A) | before-experience: yes, with the stated caveat of two days of rearing | No correction. PMID 8532500. An independent laboratory tested the same question (Lea, Slater and Ryan 1996, doi:10.1016/s0163-6383(96)90010-7; record only, not read). | none found | The source speaks of recognising partly occluded objects; by the standard applied to F19 it should carry the top-down flag |
| F47 order and trainability of surface features (20) | yes | yes (A; numbers F) | learned: yes for the training results; the age order itself was not shown to depend on experience | No correction. 29.4 versus 14.5 s and two 60-second periods confirmed in the full text of PMID 17352554. | none found | top-down flag correctly set |
| F51 heading code from own rotation (30) | yes | yes (F) | before-experience: yes | No correction. PMID 25466682, 25660541, 29398220 (20 cm box, stable from day 13; no benefit at day 12), 26791205. | none found | none; drift attribution uses statistical decoding of recorded cells, not a model of the system |
| F55 place code (30) | yes | yes (F for Wills 2010) | before-experience: yes, meaning before exploration; pups had 1 to 2 days of open eyes | 42 rats and 567 hippocampal cells confirmed. PMID 20558720, 20558721, 26050036, 9465006. | none found | none |
| F59 optic flow coupled to stepping (30) | yes | yes (F; Jouen 2000 S) | before-experience: yes | Means 8.60, 5.52 and 5.92 confirmed in Table 1 of PMID 19236388; mean age was 93 hours. PMID 24604519, 34054670 confirmed. | none found | none |
| F63 posture-specific learning at an edge (30) | yes | yes (A) | continuously-calibrated: no, use learned | PMID 11273387, 9394468, 22906143 (16 crawlers, 17 new walkers), 33430562, 33037732. Only infants of 9 to 18 months were tested. | already stated | none |
| F67 surroundings-relative location after passive movement (30) | yes | yes (A) | learned: yes, weakly | PMID 20806293. The contrast is between experiments, not random assignment within one. | none found; no replication found | none |
| F71 path integration without vision (30) | yes | yes (A) | contested: yes | No correction. PMID 7268438, 7722435, 3774488, 8440978. | already stated | top-down flag correctly set |
| F75 external frame of reference for touch (30) | yes | yes (A) | needs-early-experience: yes, but not "the first months" | Infant result is for crossed feet. PMID 26485368, 18248134, 14738733, 22960256. | Azanon 2018 PMID 28452406; Ley 2013 PMID 23499851 | none |
| F79 direction selectivity without experience; retinal waves (40) | yes | yes (A) | before-experience: yes | No correction. PMID 21835340, 15797554, 34437090, 23060192. | none found | none |
| F83 lifelong recalibration of position tolerance (40) | yes | yes (A) | continuously-calibrated: yes for adult monkeys | PMID 18787171 (significant in single units after 1 hour), 16116453, 11287633. | Van Meel and Op de Beeck 2020 PMID 32353487 and 2018 PMID 29441006 | none |
| F87 visually guided limb placement and reach (40) | yes | partly (A; Held and Hein 1963 and Walk 1988 S) | learned: yes | "Less than half an hour" confirmed (PMID 27040777). Three hours a day confirmed through a secondary source; ten pairs not confirmed. | already stated | none |
| F91 one-exposure learning of the first thing seen (40) | yes | yes (A) | learned: yes | No correction. PMID 23918372, 24840718, 28593689 (125 ms), 32199170. Later studies from the same laboratory confirmed: PMID 27208825, 29537108. | none found | top-down flag correctly set |
| F95 matching a seen shape to a felt shape (40) | yes | partly (A; counts not in the abstract) | learned: yes | Abstract of PMID 21478887 confirms no immediate transfer and rapid development; "5 patients, 48 hours, 3 retested" not verified. Gregory and Wallace 1963 is not indexed. | Schwenkler 2012 PMID 23145281 | none |
| F99 colour constancy under changing illumination (40) | yes | partly (A) | needs-early-experience: yes, on one unreplicated study | The 12 cataract patients were given only a colour arrangement test (PMID 31839614); wavelength-based tests were on the monkeys. The two short deprivations were in different species, one a dichromat. | already stated | none |
| F103 map of visual space (50) | yes | yes (A) | before-experience: yes | "Without waves" should read "with waves of altered pattern". PMID 10774725, 14687549, 17167078, 18304481, 16337917. | Sun 2008 PMID 18757739; Stafford 2009 PMID 19874788; Chalupa 2009 PMID 19580684; Xu 2011 PMID 21689598 | none (model in Owens 2015 correctly excluded) |
| F107 selective patches in higher visual cortex (50) | yes | yes (A) | learned: yes, with "formation or maintenance" | PMID 28869581, 28361890, 25362472. | Sugita 2008 PMID 18172214; Ratan Murty 2020 PMID 32839334 | none |
| F111 direction selectivity in carnivore cortex (50) | yes | yes (A) | needs-early-experience: yes | Weak direction selectivity is present just before eye opening (PMID 23238731). Flash rearing reduced orientation as well as direction selectivity (PMID 4514306). PMID 16604068, 948048. | none found | none |
| F115 orientation map prefigured by spontaneous activity (50) | yes | yes (F) | before-experience: yes | Day 21, 10 days and 5 days before eye opening confirmed (PMID 30349107). Awake and lightly anaesthetised recordings were pooled, so "awake" is not established for the youngest. PMID 11698602. | none found | none (models correctly excluded) |
| F119 eye-dominance columns (50) | yes | yes (A; LeVay 1980 has no abstract) | before-experience: yes | No correction. PMID 8774447, 11082053, 10570491, 9438851, 17046688, 3746403. | already stated | none |
| F123 onset of binocular function (50) | yes | yes (A) | needs-early-experience: yes | 2.4 and 4.3 months are for infantile strabismus, 3.5 months for the pooled sample; for accommodative strabismus the period begins at 10.8 and peaks at 20 months. PMID 22711824, 15671277, 1188363. | Weinacht 1999 PMID 9950592 | none |
| F127 learned negative copy of self-generated input (60) | yes | yes (A) | continuously-calibrated: yes | No correction. "In slices" is not stated in the abstract of PMID 9153391. PMID 7291985. | none found | none (model paper correctly excluded) |
| F131 saccade command copy and receptive-field shift (60) | yes | yes (A) | unknown: yes | Each human result is one patient; "fail to reach" means the second eye movement misses. PMID 12029137, 17093408, 1553535, 20080657, 1422794, 24670771. | Neupane 2016 PMID 26832423 reports both kinds of shift in one area | none |
| F135 loss of sensitivity around saccades (60) | yes | yes (A; F for Idrees 2020) | contested: yes; the contest is about mechanism, developmental status is unknown | No correction. Isolated mouse and pig retina confirmed. PMID 7935763, 10777808, 11923539, 32332756, 16407425. | already stated | none (model correctly excluded) |
| F139 gaze-stabilising reflexes need early vision (60) | yes | yes (A) | needs-early-experience: yes | No correction. Strobe-reared cats had a maximum gain of 0.6. PMID 7274362, 7274363, 7173363, 11247982, 3487529, 3612205, 11495940, 301828. | none found | none |
| F143 self-produced movement as a requirement (60) | yes | partly (Held and Hein 1963 and Walk 1988 S) | contested: yes | Neither key paper has an abstract. Walk 1988 design confirmed only through an automatic summary. PMID 14050177, 313076; doi:10.3758/bf03337301. | already stated | none |
| F147 subtracting image-wide flow (60) | yes | yes (A) | unknown: yes | No correction. PMID 19699091, 22768345, 11343118; PMID 16051158 has no abstract. | none found | none |
| F151 head-direction signal before eye opening (60) | yes | yes (F) | before-experience: yes | No correction. Same recordings as F51. | none found | none |
| F155 release of gaze from a visible patch (70) | yes | yes (A) | unknown: no; experience contributes | PMID 1488267, 23967813, 10368908, 26625161, 3447364, 9664228. | Hunnius 2008 PMID 18568902; Butcher 2002 PMID 12083792 | none |
| F159 inhibition of return in cueing tasks (70) | yes | yes (A) | unknown: yes, but must agree with F11 | No correction. PMID 23967814, 8069287, 8812042, 10645747, 12906846. | none found | none |
| F163 adult limit on items tracked or held (70) | yes | partly (A) | contested: yes; the contest is about the nature of the limit, developmental status is unknown | Tracking source says up to 5 of 10. PMID 3153671, 17997642, 16102067, 20534781, 22055340, 9384378. | PMID 11900102, 23716004, 25089739 | none (indexing model correctly excluded) |
| F167 capture of gaze by contrast, pattern, onset, motion (70) | yes | yes (A) | before-experience: no for the bundle; yes for pattern and contrast only | PMID 17788054, 10882475, 16472320, 15621181, 10695763, 6238122, 14674628, 23863509. | Einhauser 2008 PMID 19146319: recalled items predict adult fixations better than low-level features | none |
| F171 retinal receptor density gradient (70) | yes | yes (A) | before-experience: yes for the prenatal specialisation | 7.5 micrometres is at 5 days. PMID 3750868, 6462623, 6178160, 22935600, 2324310, 2229476. | none found | none |
| F175 selection by the head (70) | yes | yes (F) | unknown: yes | 87 percent and 412 ms confirmed (10 toddlers; PMID 20585411). 66 ms confirmed; head speed 26.3 falling to 18.7; mean age 14.1 months; head motion from 30 of 45 (PMID 37665124). | none found | none |
| F179 segmentation by opposite directions of motion (80) | yes | partly (A) | unknown: yes | Macaque cells at 6 days to 8 weeks had lower direction sensitivity than adult cells (PMID 9804134). PMID 8759467, 8759468, 16137739, 16604068. | none found | none |
| F183 three-dimensional shape from motion (80) | yes | partly (A; Fine 2003 S) | unknown: yes | PMID 10909245, 2965746, 6678414. Fine 2003 (PMID 12937420) has no abstract; the cube result is confirmed only through a search summary. The same group later gives the ages as 3 and 46 (PMID 25740284). | none found | none |
| F187 illusory contours in infancy (80) | yes | yes (A) | contested: yes | No correction. Newborn motion was stroboscopic. PMID 17552938, 10664792, 14559206, 11949895. | none found | none |
| F191 segmenting a region by its texture (80) | yes | yes (A) | unknown: yes | No correction. PMID 1388796, 7993875, 1388795, 15829078, 17265040, 20884506. | none found | none |
| F195 coherent motion versus coherent form (80) | yes | yes (A) | contested: yes | PMID 20171101, 22580018, 11997698, 14527540, 22010893, 26441564. Order reverses slightly in childhood (see correction 14). | none found | none |
| F199 long-range surround circuits in young animals (80) | yes | yes (A) | needs-early-experience: yes, for the mouse result only | No correction. PMID 15824308, 25263755, 29431651, 23392691. | none found | none |

## Notes on individual findings

F11 and F159, inhibition of return. The two findings describe one mechanism and give it different labels.
What the indexed abstracts support: the bias away from a just-cued place develops between 3 and 6 months
(Clohessy 1991), is present at 3 months for targets at 10 degrees but not 30 degrees (Harman 1994), shows
speeding at 200 ms and slowing at 700 ms at 4 months (Johnson and Tucker 1996), grows from 14 to 26 weeks
(Richards 2000), and appears after attending without an eye movement in 25 six-month-olds (Hood 1993,
doi:10.1016/0163-6383(93)80020-9, automatic summary only). The newborn report (Valenza, Simion and Umilta
1994; Simion et al. 1995) exists in Crossref but has no abstract anywhere I could reach, and the
publisher and repository pages refused automated reading. A search tool's summary of the repository
abstract matches the claim: more frequent and faster eye movements to the uncued side, only when the
newborn had looked toward the cue. Treat the newborn result as unverified and from one laboratory.

F19, linking patches across an occluder. Johnson et al. 2008 was read in full. The 20 infants as a group
showed no completion (mean preference 48 percent); individual differences correlated with the proportion
of "targeted scans" (regression coefficient .55, p < .05) and not with motion-direction discrimination or
age. This is a correlation in one sample. The paper itself spends two paragraphs on the newborn result of
Valenza et al. 2006 and gives three reasons to doubt it, so the dispute is live and known to the source.
The 2-month result with a narrow occluder (Johnson and Aslin 1995; Johnson 2004) is confirmed.

F23 and F87, guided reaching and limb placement. These two findings use the same studies and give
different labels. The monkey evidence is: no sight of the body from birth, hand shown at 35 days, long
fixation of the hand, poor reaching, improvement over ten hours, little transfer to the other hand (Held
and Bauer 1967). A later paper adds that deprived monkeys reach less precisely without sight of the limb
and lose precision without practice (Bauer and Held 1975, PMID 811753). None of this shows a period after
which the mapping can no longer be learned, so "learned" is the label the evidence supports.

F27, newborn following and pursuit. The abstract says pursuit "occupied less than 15% of viewing time",
that its velocity "increased linearly to a target velocity of 19 degrees/sec and deteriorated rapidly at
faster speeds", and that "no smooth pursuit occurred above 32 degrees/sec". The abstract does not give
the infants' ages beyond "newborn".

F43, chicks. The label is acceptable only with its caveat: the chicks had two days of sight of one
complete shape and had never seen it partly hidden, so what was excluded is experience of occlusion, not
visual experience.

F55, place cells. "Before experience" here means before exploration outside the nest. The pups were
recorded from day 16, one to two days after the eyes open. The blind-rat study shows vision is not
needed; it does not show that no experience is needed.

F63, edges and posture. The dispute the finding states is real and unresolved: on a glass-covered drop
new walkers avoided the deep side more than crawlers (20 against 20), and in 102 infants crawling
experience predicted avoidance by walkers. So transfer across postures is itself contested, which is a
second reason not to label the finding "continuously-calibrated".

F75, external frame for touch. Putting the deprivation studies together: vision in the first 5 months is
not needed (Azanon 2018); absence of vision until 2 years leaves automatic remapping absent in one task
and partial in another (Ley 2013); absence until 7 years leaves it absent (Azanon 2018); absence for life
leaves it absent (Roder 2004). The infant studies show when the external code first appears (between 4
and 6 months for the feet), not when vision is needed.

F83, temporal contiguity. In monkeys the change in single units was specific, grew with exposure and was
significant after one hour. In humans the behavioural confusions are reported by two laboratories
(Cox 2005; Wallis and Bulthoff 2001). The imaging tests by Van Meel and Op de Beeck are the nearest
thing to an independent human replication and are weak or negative. "For life" is an extrapolation from
adults tested once.

F95, seen and felt shape. The abstract of Held et al. 2011 says only "a lack of immediate transfer, but
such cross-modal mappings developed rapidly". The numbers in the finding (tested within 48 hours, 3 of 5
retested) come from a later review and were not found in the open review I read (Sinha and Held 2012,
PMID 22991579). The single-child study is confirmed: recognition of a looked-at-and-held block at 32
hours, single-sense recognition and transfer from touch to sight the following day.

F103, retinal waves. The three steps of the claim are each supported by the abstract of the cited paper.
The correction concerns the tool: the mice lacking the beta2 receptor subunit were first thought to have
no waves and uncorrelated firing (McLaughlin 2003). Later recordings found robust waves carried by gap
junctions (Sun 2008) and correlated activity with altered spatial and temporal pattern (Stafford 2009).
A later experiment that changed the wave pattern without changing overall activity supports an
instructive role (Xu 2011). The safe statement is that the pattern of spontaneous activity in the first
week sets the precision of the map.

F107, selective cortical patches. The source reports its own result as "formation (or maintenance)". The
two conflicting studies should be read at the level of features: deprived monkeys looked longer at the
unseen class of image on first exposure, and blind humans show a region at the usual location that
responds selectively when the same class of shape is explored by hand. Neither contradicts the finding
that the patch did not form in deprived monkeys; both contradict the stronger reading that nothing about
it precedes visual experience.

F123, binocular onset. The preterm study measured the scalp potential to a pattern visible only with both
eyes and found onset at 4.07 months after birth in preterm and 3.78 months in full-term infants. Weinacht
et al. measured alignment, convergence and fusion by clinical tests every two weeks and found onset at
the same age from conception in both groups (fusion at 48 weeks in each), concluding that the extra
visual experience of preterm infants did not advance them. The finding should report both.

F155, disengagement. Butcher et al. 2002 is mixed: simple gaze shifts were faster in preterm infants
before 10 weeks, while fine-tuning of disengagement after 16 weeks was slower. Hunnius et al. 2008 is the
direct test and found faster disengagement in preterm infants until about 16 weeks.

F163, adult capacity. Pylyshyn and Storm report tracking "a subset of up to 5 objects in a field of 10".
The count of about 4 is the later consensus figure. The developmental status of these limits cannot be
read from adult data; the label "contested" refers to what the limit is, not to whether it is built in.

F167, gaze capture. The adult scene-viewing result is a correlation between where people look and local
contrast and edges. A study that asked observers to name what they saw found that the named items
predicted fixations better than low-level features (Einhauser, Spain and Perona 2008). A published
re-analysis disputes that with a saliency model and is excluded here as a model source.

F183, shape from motion. Fine et al. 2003 has no abstract in any index and the copy I fetched could not
be converted to text. A search summary of the paper says one static stimulus was uninterpretable to the
patient and that he immediately saw a cube when motion in depth was simulated, which matches the claim.
Mark that sentence as secondary.

F195, motion and form. Three age ranges give three pictures: at 4 to 5 months motion responses are more
common than form responses (25 against 13 of 26 infants); in macaques motion sensitivity is higher at
every age but both reach adult levels at 2 to 3 years; in children of 4 to 11 years motion reaches adult
levels slightly later than form. Only the first supports building motion grouping first.

## What could not be checked

- No abstract exists in any index for: Valenza, Simion and Umilta 1994; Simion et al. 1995; Jouen et al.
  2000; Walk, Shepherd and Miller 1988; Held and Hein 1963; Fine et al. 2003; Rushton and Warren 2005;
  Kellman and Spelke 1983; LeVay, Wiesel and Hubel 1980; Bell 1982; Atkinson 1979. All exist as
  bibliographic records. Publisher pages refused automated reading, and an attempt to download two of
  these papers from open repositories was refused by this session's permission check, so they were not
  read.
- Gregory and Wallace 1963 is a monograph that is not indexed in PubMed or Crossref; the finding says it
  was read in full, and that was not repeated.
- The number of kitten pairs (ten) in Held and Hein 1963 and the patient counts in Held et al. 2011 were
  not confirmed from the papers themselves.
- Searches for disputes were targeted, not exhaustive: one or two PubMed queries per finding where a
  conflict seemed likely. "None found" means none found by that search.
- Sources read in full text: Johnson et al. 2008, Uchiyama et al. 2008, Bassett et al. 2018, Wills et al.
  2010, Barbu-Roth et al. 2009, Smith et al. 2018, Idrees et al. 2020, Mendez et al. 2024, Bjerknes et
  al. 2015, Tan et al. 2015, and the relevant passages of Yoshida and Smith 2008 and Wilcox et al. 2007.
  Everything else was checked against the PubMed abstract.
