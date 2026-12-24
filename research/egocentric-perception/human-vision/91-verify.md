# Citation check of the human-vision findings, batch 2 of 4

This file checks 50 findings about what the human (and animal) visual system starts with, taken from the
research notes in this folder (files 10 to 80). Each finding has an id such as F2. For every finding the cited
papers were looked up in PubMed, Crossref and OpenAlex, the abstract was read, and where a free full text
existed on PubMed Central the quoted numbers were checked against it. Checked on 2026-12-15.

How to read the table:

- real: the cited papers exist with those authors, year and journal.
- supported: the papers report what the finding says (species, age, task, direction of effect).
- status right: the label the finding carries (present before visual experience, needs early experience,
  learned, continuously calibrated, unknown, contested) fits what was actually tested.
- dispute: failed replications or disagreements the finding did not mention.
- rule breach: the finding leans on a computational model or on a presumed inborn object kind, both of which
  the author has ruled out as evidence.
- verdict: keep, keep-with-correction, or drop. Nothing in this batch had to be dropped.

All 50 findings cite real papers. No fabricated citation was found. One DOI points to the wrong paper.
Verdicts: 29 keep, 21 keep-with-correction, 0 drop.

## Most important corrections

1. F34, two-eye depth (stereopsis). The finding says the comparison of preterm and full-term infants has not
   been repeated. An earlier independent study did the same comparison with behavioural tests and found the
   opposite: Weinacht et al. 1999 (PMID 9950592; 18 preterm, 79 full-term, testers blind to gestational age)
   found that eye alignment, convergence and two-eye fusion begin at the same age counted from conception, and
   concluded that extra visual exposure does not advance binocular vision. Whether exposure sets the onset is
   therefore contested, not established. That misaligned eyes destroy stereopsis in an early period is not
   in dispute.
2. F138, gaze-stabilising reflexes. The zebrafish part is disputed and the dispute is not mentioned. Beck et
   al. 2004 (PMID 15269231) found that the rotation-driven eye reflex is essentially absent in larval
   zebrafish and appears only in much larger fish; Bianco et al. 2012 (PMID 22704987) state that larval
   zebrafish lack working rotation sensors and stabilise gaze from tilt sensors only. What Easter
   and Nicola 1997 measured at 74 to 81 hours is therefore unlikely to be a rotation-sensor reflex, although
   their dark-rearing result still shows a vestibular eye reflex forming without vision. Also, the
   dark-reared rabbits show the reflexes at one third and two thirds of normal strength with only partial
   recovery, so vision is needed for normal strength.
3. F54, F126, F130: the label "before experience" is not supported by what was tested. F54: the rat pups had
   1 to 3 days of open eyes; nothing was recorded before eye opening or after dark rearing. F126: adult fish
   and newts failed to relearn after eye rotation; that shows a fixed sign, not when the sign is set. F130:
   the rats were 8 to 10 days old (full text), before eye opening but after more than a week of their own
   movement; whether the gating depends on that movement was not tested.
4. F26, motion without direction at birth. This holds only for looking-time tasks with sideways or rotary
   motion. Direction is registered at birth by other measures: reflex following goes in the direction of the
   moving field from birth (Kremenitzer 1979; Mason 2003), and newborns look longer at an expanding than a
   contracting patch (Orioli 2018, finding F30 in this same batch). A newborn study on exactly this question
   that the finding does not cite exists and should be read: Laplante et al. 1996, "Discrimination of
   stimulus rotation by newborns" (doi:10.1016/s0163-6383(96)90028-4; no abstract could be obtained).
5. F174, toddler head-camera views. The home figure is misattributed. In the home study (Suanda et al. 2019,
   full text) the jump from about 2 percent to about 5 percent of the view is for a thing when a parent
   NAMES it versus when not named. For holding, the figures are 8.4 percent for a toddler-held thing against
   1.05 percent for other things, and 5.7 percent for a parent-held thing. The label "learned" is not tested:
   these are observations at 17 to 24 months.
6. F170, natural gaze. The adult figure of 32 percent is not from the cited infant study. Franchak et al.
   2011 quote it from a different study with different obstacles (Franchak and Adolph 2010, PMID 20932993),
   which also gives 59 percent for 4- to 8-year-olds. The figures are for fixating an obstacle before
   stepping on or over it. The "8 deg" is a standard deviation of gaze position (7.83 deg infants, 11.75 deg
   mothers).
7. F86, visual drop-off in animals. The DOI given for the dark-reared rat paper (Walk, Gibson and Tighe 1957),
   10.1126/science.126.3263.80-a, resolves to an unrelated paper on fossil bone; PubMed itself carries this
   error. The correct DOI is 10.1126/science.126.3263.80-b. Kaufman 1976 adds a limit the finding omits: the
   chicks' loss of avoidance "appeared to be specific to the rearing and testing apparatus".
8. F14, vestibulo-ocular reflex. The newborn paper (Weissman 1989) reports a present but immature reflex and
   gives no gain in its abstract; it attributes the later change to visual pathways that calibrate the
   reflex. The gain of 1.03 is from 1- to 4-month-olds. "Full gain with no learning" at birth is not shown.
9. F198, shared contour responses. No cited paper covers the fourth visual area (V4); the one on temporal
   cortex (Sary 1993) does not. The V4 statement is supported by an uncited paper: Mysore et al. 2006
   (PMID 16267116).
10. F42 and F94, static grouping cues. The label "learned" rests on three sight-restored patients; in infants
    only the order of appearance is shown. Both findings omit the opposing patient result that F186 reports
    (McKyton 2015, PMID 26299519: little recovery within a year). In F42 the result on finding a boundary
    after a prior view belongs to Needham and Baillargeon 1998 (doi:10.1016/s0163-6383(98)90052-2), not to
    the 2001 paper cited.
11. F194, pooling of local motion. The opposing reading in F98 (Orlov, Ben-Zion and Zohary 2026: pooling
    intact, selection impaired) is not mentioned and directly disputes this finding's interpretation.
12. F162, anticipation across an occluder. The cited papers are framed as "object representation" and
    "object concepts"; the finding describes them correctly at feature level but its top-down flag is false
    and should be true.
13. F10, point-light walkers. Add an inconsistent result: Craighero et al. 2020 (PMID 31731117) found no
    spontaneous preference in 2-day-olds between speeding-up-then-slowing dot motion and constant-speed
    motion. In Di Giorgio 2021 the preference appeared in one of four experiments.

## Table

| id and mechanism | real | supported | status right | correction and evidence | dispute not mentioned | rule breach | verdict |
|---|---|---|---|---|---|---|---|
| F2 newborn gaze drawn by contrast, motion, onsets | yes | yes | yes | All five papers confirmed by abstract (PMID 17788054, 3989461, 1604859; doi:10.1111/j.2044-835x.1985.tb00974.x; doi:10.1111/1467-7687.00066). Add: in Farroni 1999 the faster start after the central light went off was absent when the target was an inverted schematic face, so it is conditional. "Before experience" here means hours to days after birth. | none found; Braddick 1992 (PMID 1448169) confirmed: two infants, one hemisphere removed in the first year | mild: "contrast energy near peak sensitivity" is the language of the preference model tested in Slater 1985; "enough to explain" gaze goes beyond the experiments | keep |
| F6 newborn reflex following and brief pursuit | yes | yes | yes | Kremenitzer 1979 (PMID 487885) numbers exact; add that slow-phase speed followed the field only up to 25 deg/s. Lengyel 1998 (PMID 9646089) numbers exact (7.93 deg/s, 3.16 s); infrared recording, 97 infants from 1 day to 16 weeks. Mason 2003 (PMID 12705955) tested 6 to 27 weeks. | none; the listed disputes were confirmed (PMID 1448169; doi:10.1097/00001756-199909090-00006; PMID 2392836; PMID 9425516) | none | keep |
| F10 newborn preference for point-light walkers | yes | yes | yes | All six confirmed by abstract (PMID 18174333, 22213905, 24099548, 23668800, 33436701, 15934787). Add: Bidet-Ildei experiment 1 did find a preference for a non-translating walker over random dots; Di Giorgio found a preference in 1 of 4 experiments; the chicks' preference extended to another vertebrate's motion (a cat). | Craighero 2020 (PMID 31731117): no spontaneous preference for speeding-then-slowing over constant speed at 2 days. No failed replication of the basic bias found. | top-down framing ("predisposition to attend to animals") correctly flagged | keep-with-correction |
| F14 vestibulo-ocular reflex | yes | partly | yes for presence at birth | Weissman 1989 (PMID 2927678): 20 newborns, reflex present, immature dynamics, no gain in abstract; authors attribute maturation to vision calibrating the reflex. Gain 1.03 is from 1 to 4 months (PMID 1767493); adult 0.59 was in darkness with control of mental set and rises to 1.0 with a visual target. Drop "at full gain, with no learning" for the newborn. | dark-reared rabbits have the reflex at one third strength (PMID 301828), so vision calibrates gain | none | keep-with-correction |
| F18 two co-moving patches behind an occluder, newborns | yes | partly | yes (contested) | Slater 1990 and 1996 exist (Crossref) but have no abstract in any index; not read. Valenza 2006 (PMID 17107462) confirms mean age 72 h and jumping motion; the 500 ms interval is not in the abstract. Valenza and Bulf 2011 (PMID 21676099) fits. Regolin 1995 (PMID 8532500): chicks tested on day 3 after rearing with the stimulus, so not experience-free. | none; Johnson et al. 2008 exists (doi:10.1037/a0013215) | top-down framing correctly flagged | keep |
| F22 newborn arm movements biased by a seen patch | yes | yes | yes, ages to confirm | Ennouri and Bloch 1996 and van der Meer 1995 (PMID 7839147) match exactly. von Hofsten 1982 abstract was obtained: 14 and 13 newborns; movements made while fixating were aimed closer and slowed near the thing; the number of forward extensions did not rise when the thing was present. No abstract gives ages in days; van der Meer's infants may have been 10 to 24 days old (recollection, not confirmed), which is days of seeing the arm. | none | none | keep-with-correction |
| F26 motion detection without direction | yes | partly | yes for motion sensitivity at birth | See correction 4. Wattam-Bell (PMID 8759467, 8759468): moving versus static only at 10 deg/s or above, coherent versus incoherent only at 21 deg/s or below; at 6 to 8 weeks opposite directions in adjacent regions are told apart but uniform left versus right still is not. | reflex following is directional from birth; newborn expansion preference (F30); Laplante 1996 unread | none | keep-with-correction |
| F30 newborn preference for expansion on a collision course | yes | yes | yes | Full text (PMC5836937) confirms 20 newborns of 14 to 95 h, 17.3 versus 12.8 s, 18 blinks in 480; collision versus miss path 18.2 versus 14.9 s. Ball and Tronick 1971 (PMID 5541165) confirmed. Yonas 1977 exists; not readable. | one study of 20 infants; no independent replication located | none | keep |
| F34 binocular disparity as a depth channel | yes | yes | yes, but onset timing contested | All nine confirmed (PMID 6933571, 7350666, 7268443, 6669459, 8113005, 22711824, 15671277, 8987756, 2939190); 15 preterm and 15 full-term confirmed in full text. See correction 1. | Weinacht 1999 (PMID 9950592) found the opposite for onset of two-eye fusion | none | keep-with-correction |
| F38 heading from optic flow | yes | yes | yes | All five confirmed (PMID 14979765, 18093371, 18484844, 26418729; doi:10.1207/s15327078in0402_02). | none | none | keep |
| F42 grouping by static similarity, alignment, form | yes | partly | no | See correction 10. For infants the status is unknown (order of emergence only). Spelke 1993, Craton 1996, Ostrovsky 2009, Farroni 2000, von Hofsten and Spelke 1985 match their abstracts. | Spelke's null result at 3 months conflicts with 3- to 4-month-olds using static cues in flat patterns (F190) and, reportedly, with Johnson and Aslin 1996 (doi:10.1016/s0885-2014(96)90001-5; exists, abstract not obtained); McKyton 2015 | top-down framing correctly flagged | keep-with-correction |
| F46 linking across occlusion by path before surface features | yes | yes | yes | Confirmed (doi:10.1111/j.2044-835x.1995.tb00669.x; PMID 33158355, 22095976, 8635312). Wilcox and Baillargeon 1998 (PMID 9878104) confirmed: features used at 7.5 months in a simpler task. | none | top-down framing correctly flagged | keep |
| F50 mapping from seen location to limb movement | yes | yes | yes | Held and Bauer 1967 and Clifton 1993 match exactly (PMID 4959671, 8404258). Strengthen with Bauer and Held 1975 (doi:10.1037/0097-7403.1.4.298), a controlled repeat, and Hein and Held 1967 (PMID 6061894): kittens reared without sight of limbs extend the paw toward a surface but cannot guide it. | Walk and Bond 1971 (doi:10.3758/bf03336034) tested the same question; no abstract obtainable; should be read | none | keep |
| F54 boundary code in rat pups | yes | yes | no | See correction 3. Correct label: present at first exploration of open space at postnatal day 16 to 18, after 1 to 3 days of open eyes; dependence on vision untested (PMID 24613417, 38302455). | none | none | keep-with-correction |
| F58 body-centred coding of boundaries and items | yes | yes | yes | All seven confirmed. Minor: the lateral entorhinal cells code the bearing of items (PMID 30467169); postrhinal cells code bearing and distance to the centre and walls of the enclosure (PMID 31296737). | none | none (models excluded by the finding) | keep |
| F62 response to a visual drop-off in infants | yes | yes | yes | Dahl 2013 full text: plus 3.107 beats per minute in 12 trained infants, minus 2.101 in 11 controls, 15 days of training; the mean age of about 29 weeks was not found in the retrieved text. Other five confirmed (PMID 5456616, 7363749, 6453931, 25267874; doi:10.1111/j.1467-9280.1992.tb00259.x). | none | none | keep |
| F66 use of landmarks by infants | yes | partly | yes | Lew 2000 (PMID 11108090) confirmed exactly. The two Acredolo papers exist but no abstract is available in any index; the 11-month versus 6-month statement is unchecked. Rieser 1979 exists (PMID 535431). | none | none | keep |
| F70 active versus passive movement in kittens | yes | partly | yes (contested) | Held and Hein 1963 abstract (via OpenAlex) confirms 10 pairs and the outcome; "3 hours a day" and "12 of 12" are not in the abstract. Walk 1988 exists; publisher page blocked, so 47 kittens and 9.2 versus 7.1 are unchecked. | none | none | keep |
| F74 recalibration of walking against its visual result | yes | yes | yes | Rieser 1995 (PMID 7790829) confirmed: ten experiments, adults. | none | none | keep |
| F78 direction selectivity in cat and ferret cortex | yes | yes | yes | All seven plus Van Hooser 2012 confirmed by abstract (PMID 941025, 4085599, 9862901, 948048, 16604068, 18946471, 31896763, 22623671). | none | none | keep |
| F82 temporal continuity teaches position and viewpoint tolerance | yes | partly | yes; an early window was not tested | Rat study full text confirms dark housing and 4 h daily from day 14 to day 60. "Stay at chance" overstates the chick results: fast rotation gave viewpoint-specific recognition (PMID 27097925), jumpy motion "severely impaired" (PMID 27208825), and with unnatural sequences the majority failed after more than 100 h (PMID 27079969). | none found | papers are framed by temporal-learning models; only the rearing results are used | keep-with-correction |
| F86 avoidance of a visible drop-off in animals | yes, one DOI wrong | could-not-check for the 1961 monograph and the 1957 paper (no abstracts); Kaufman confirmed | yes with caveat | See correction 7. Kaufman 1976 (PMID 1254101): 120 chicks, 22 to 118 h. "First day" animals had hours of light, not none. Related uncited work exists but has no abstract: Shinkman 1963 (PMID 13977332), Nealey and Riley 1963 (PMID 13937831). | none | none | keep-with-correction |
| F90 preference for a face-like arrangement | yes | yes | yes (contested) | Confirmed (PMID 20590721, 18172214, 28869581); full text confirms face-deprived monkeys looked more at hands and that viewing tests began after 90 days. The chicks were "naive for the arrangement of inner facial features", not for vision. | none | top-down framing correctly flagged | keep |
| F94 static grouping after late sight restoration | yes | yes | yes for these patients | Both confirmed (PMID 19891751, 17201779). See correction 10. | McKyton 2015 (PMID 26299519); Putzar 2007 (PMID 17697691) | none | keep-with-correction |
| F98 common direction of many moving dots after cataract | yes | yes | yes | All four confirmed. Orlov, Ben-Zion and Zohary is real: PubMed 43025420, Current Biology, published online without volume yet; 34 children. | none | the "selection, not pooling" reading is argued partly from a model fit; the behavioural dissociation stands without it | keep |
| F102 separation of the two eyes' inputs before birth | yes | yes | yes | All confirmed (PMID 3175636, 9516112, 22179110, 15843603, 10888368, 12738869, 30392793). | none | none | keep |
| F106 map-like organisation without vision | yes | yes | yes | Confirmed (PMID 26354906, 25869851, 34228960). These are correlations at rest, not stimulus-driven maps, as the finding says. | none | none | keep |
| F110 direction selectivity in mouse cortex | yes | yes | yes | Confirmed (PMID 21835340, 25716837, 28530661). Note the 2017 paper reports both retina-dependent and retina-independent direction computation in cortex. | none | none | keep |
| F114 orientation selectivity and map | yes | yes | yes | Confirmed: 90 of 98 units (PMID 1249604); macaques 3 and 4 weeks old (PMID 4215829); dark-reared ferrets had maps but never mature tuning (PMID 11429605); mouse (PMID 26523644). | none | none | keep |
| F118 preferential connection of similarly tuned cells | yes | yes | yes, wording | Confirmed (PMID 23552948, 25031418). It is absent at eye opening and emerges over weeks; say "develops without vision", not "present before experience". | none | model in the 2013 paper excluded by the finding | keep-with-correction |
| F122 cells sensitive to two-eye offset in macaque | yes | yes | yes with caveat | Confirmed (PMID 8987756, 4215829). Animals had 2 and 6 days of vision; no recording without any. | none | none | keep |
| F126 fixed sign of coupling between turning and image motion | yes | partly | no | Sperry 1950 abstract (via OpenAlex) matches the wording. Sperry 1943 and von Holst and Mittelstaedt 1950 exist but have no abstract; species unchecked. See correction 3. | none | none | keep-with-correction |
| F130 gating of feedback from own movement in rats | yes | yes | no | Full texts give age: 8 to 10 days (PMID 25131675, 27487470). See correction 3. | none | none | keep-with-correction |
| F134 compensating a saccade for the previous one | yes | yes | yes | Confirmed: 3 versus 7 months (PMID 9455172) and 4 versus 6 months (doi:10.1111/j.1467-9280.1997.tb00416.x); PMID 17138288. | none | none | keep |
| F138 gaze-stabilising reflexes before vision | yes | partly | yes for presence | See correction 2. Human and rabbit numbers confirmed (PMID 2927678, 1767493, 487885, 301828, 7090188, 10958522). | Beck 2004 (PMID 15269231), Bianco 2012 (PMID 22704987), Lambert 2008 (PMID 18685033) | none | keep-with-correction |
| F142 adaptation to inverted or reversed vision | yes | yes | yes | Confirmed (PMID 10664787, 11014192, 8606770). Linden's subjects wore the optics for 6 to 10 days and showed no change in early visual cortex maps; the macaque cortex change was reported after months, so the two are not a like-for-like test. | none | none | keep |
| F146 combining visual and non-visual self-motion signals | yes | yes | yes | All six confirmed. Add: in Petrini 2016 the adults did not gain from having both signals while the 10- to 11-year-olds did. | none | optimal-combination models excluded by the finding | keep |
| F150 separating own displacement from surface motion at 16 weeks | yes | yes | yes | Confirmed (PMID 2965750). Single study from 1987. | none | top-down framing correctly flagged | keep |
| F154 midbrain map with motion preference | yes | yes | yes with caveat | Confirmed (PMID 9356422, 6778974, 3585453). "Fastest saccades" means the shortest-latency ones; the 1980 paper also reports lasting loss of saccade speed after colliculus removal. Age in hours or days of the newborn monkeys is not in the abstract. | none | none | keep-with-correction |
| F158 inhibition of return at birth | yes | could-not-check | yes (contested) | Both papers exist (Crossref) but no abstract could be read (repository refused, no index copy). Clohessy 1991 (PMID 23967814) confirmed: develops between 3 and 6 months. Treat as unverified. | Butcher et al. 1999 (doi:10.1016/s0163-6383(99)00013-2), a longitudinal study of the same effect; no abstract obtainable | none | keep-with-correction |
| F162 predictive pursuit and anticipation across an occluder | yes | yes | yes | Confirmed (PMID 8746245, 9274766, 14711489, 17683347, 12939406, 17026976); 16 per condition confirmed in full text; trained 4-month-olds anticipated on 36 percent of trials versus 20 percent untrained and 32 percent for untrained 6-month-olds. See correction 12. | none | top-down flag should be true | keep-with-correction |
| F166 growth of tracking and retention limits | yes | partly | yes | O'Hearn 2005 full text: with moving items 5 of 12 four-year-olds versus 12 of 12 five-year-olds met criterion for 3 targets, 3 versus 8 of 12 for 4 targets. Trick 2005 has no abstract; only "8-year-olds track up to 2" is confirmed through Blankenship 2020. Riggs, Simmering, Dye confirmed. | none | none | keep |
| F170 task-set gaze centred in the head frame | yes | partly | yes, loosely | See correction 6. Land 1999: 0.56 s lead (PMID 10755142). Foulsham 2011 confirmed. | none | reinforcement-learning and saliency-map framings excluded by the finding | keep-with-correction |
| F174 holding brings one thing close | yes | partly | no | See correction 5. Confirmed in full text: 4.95 things on the table and 1.39 in view; 30 percent of child frames with one dominating thing; in the child's hands 54 percent and the parent's 23 percent. Not found: 15 versus 5 percent, 8 percent, "over 60 percent of head turns". | none | none | keep-with-correction |
| F178 segmentation by motion relative to the surround | yes | yes | yes, one laboratory for the newborn result | Confirmed (PMID 17552938, 8759468, 14717241, 3956314). | none beyond the one noted | none | keep |
| F182 which side of an edge is nearer | yes | yes | yes | Confirmed (PMID 6488967, 3208564, 6747545, 8706533; doi:10.1111/1467-7687.00179). | none | none | keep |
| F186 static cues after early blindness | yes | partly | yes (contested) | McKyton, Putzar, Hadad confirmed. Fine 2003 has no abstract; "no response to illusory figures" is unchecked. | none | none | keep |
| F190 grouping by proximity, continuation, connectedness, common region | yes | yes | yes | All five confirmed, including the opposing result for proximity. | none | none | keep |
| F194 pooling local motions or orientations | yes | yes | yes, interpretation contested | All six confirmed (PMID 11809471, 11934447, 22709397, 29175496, 19285405, 15858419). See correction 11. | Orlov, Ben-Zion and Zohary 2026 (PMID 43025420) | none | keep-with-correction |
| F198 contour responses shared across cues | yes | partly | yes | Counts confirmed: 45 of 103 versus 1 of 60; 13 of 113 versus 4 of 107. See correction 9. | none | summation models excluded by the finding | keep-with-correction |

## What could not be checked

- No abstract exists in PubMed, Crossref, OpenAlex or Semantic Scholar for: Slater et al. 1990 and 1996 (F18),
  Yonas et al. 1977 (F30), Acredolo 1978 and Acredolo and Evans 1980 (F66), Walk et al. 1988 (F70), Walk and
  Gibson 1961 and Walk, Gibson and Tighe 1957 (F86), Sperry 1943 and von Holst and Mittelstaedt 1950 (F126),
  Valenza et al. 1994 and Simion et al. 1995 (F158), Trick et al. 2005 (F166), Fine et al. 2003 (F186),
  Stratton 1897 and Kohler 1962 (F142), Aslin and Salapatek 1975 (F134). These are confirmed to exist only.
  Springer article pages and the Padova repository refused automated access.
- Four papers that bear on a finding but that no finding cites could be confirmed to exist without an
  abstract; what they report is not asserted here: Laplante et al. 1996 (F26), Johnson and Aslin 1996 (F42),
  Walk and Bond 1971 (F50), Butcher et al. 1999 (F158).
- Ages in days are missing from the abstracts for the newborn studies in F22 and F154.
