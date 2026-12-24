# Human newborn vision: what the visual system does in the first two weeks of life, and what it cannot yet do

## Why this note exists

The learner described in emergent-concepts.tex has so far been tested only in grid worlds seen from
above. The next step is egocentric vision: a camera view that moves with the agent. Before that
perception stage is designed, this note asks what the human visual system starts with. The human
newborn (first hours to first two weeks) is the closest human evidence there is to "before visual
experience". The paper's two relevant principles are "perceptual grounding with a minimal innate
endowment" and "the system is built out of a minimal number of mechanisms", so evidence that
something is NOT present at birth is as useful here as evidence that something is.

## Constraints honoured

1. Evidence is restricted to empirical studies of humans (newborns, infants, children, adults,
   patients, sight-restored people) and of animal nervous systems and animal behaviour.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is used. Where a paper contains both an experiment and a model, only the experiment is
   reported and the entry says "model excluded".
3. Accounts are bottom-up. Where a study was framed in terms of innate object kinds, "core
   knowledge", face templates, animacy detectors or a body schema, only its experimental result is
   used, it is restated at the level of features (a patch moves, two patches move together, a
   contour is hidden), and the entry is marked TOP-DOWN FRAMING FLAGGED.

## Verification method

Every paper was looked up by title, first author and year in PubMed (NCBI E-utilities), with
Crossref and OpenAlex as fallbacks for journals PubMed does not index. Each reference carries one
of four labels:

- [fulltext]   the open full text in PubMed Central was read for the facts reported here
- [abstract]   the published abstract was read (PubMed, Crossref or OpenAlex record)
- [secondary]  no abstract could be obtained; the content was confirmed only through another
               paper's description or a catalogue record, which is named
- [unverified] the bibliographic record was confirmed but the content given here is from memory

Publisher pages (Elsevier, Springer, APA) refused automated access, so most papers from Infant
Behavior and Development, Developmental Psychology and the Journal of Experimental Child
Psychology before about 1985 could not be read beyond their bibliographic records. Numbers are
only quoted from text that was actually read.

## A caution about "newborn" as a stand-in for "no visual experience"

A baby tested at 1 to 5 days has had hours of patterned light, and learning in those hours is
measurably fast (sections 6, 7 and 30). The womb admits some diffuse light but no patterned image.
So "shown in newborns" is an upper bound on what is in place before experience, not proof of it.
Only three kinds of evidence get closer: testing in the first minutes (section 29, median age 9
minutes), comparing preterm with full-term infants at the same age from conception (sections 1, 3,
9, 22), and animals reared without the relevant experience (sections 8, 12, 26, 29, 31).

## The answer in six sentences

1. The newborn starts with a small set of reflex-like mechanisms that work at very coarse
   resolution: detection of large, high-contrast luminance edges (acuity near 0.7 cycles per
   degree, contrast threshold near 50 percent), longer looking at patterned, moving and
   high-contrast regions, saccades toward peripheral onsets with inhibition of return after an
   overt gaze shift, following of whole-field motion with the eyes (optokinetic nystagmus), and a
   vestibulo-ocular reflex with gain near 1 that needs no vision at all.
2. Several abilities that look like "higher" perception are also measurable in the first days, each
   resting on a few studies from one or two laboratories: orientation discrimination, a stored
   trace of a feature conjunction (colour plus orientation) after minutes of exposure, a looking
   preference for a new real size or real shape after exposure across distances or slants, more
   stepping and head movement in response to translating optic flow, and longer looking at an
   expanding patch on a collision course.
3. Clearly absent at birth (the age in brackets is when each first appears) are: discrimination of
   motion direction in looking tasks and evoked potentials (6 to 10 weeks), sustained smooth
   pursuit of a small target (about 2 months) and pursuit that leads the target (about 5 months),
   symmetric optokinetic following through one eye (about 5 months, and still not complete at 2
   years), stereopsis and accurate convergence (3 to 4 months), short-wavelength (blue)
   discrimination (1 to 2 months), easy release of gaze from a fixated pattern (3 to 4 months),
   treating two co-moving patches separated by an occluder as one piece under ordinary smooth
   motion (2 to 4 months), pictorial depth (5 to 7 months), and coding of saccade targets in
   body-centred rather than retinal coordinates (after 4 months).
4. The well-known "social" preferences at birth reduce to feature-level looking biases whose
   explanation is disputed: more high-contrast dark blobs in the upper half of a bounded region,
   and point-light displays that translate or change speed abruptly; animals reared without faces
   disagree on whether any face-specific template exists.
5. The three strongest claims of a rich innate endowment (defensive reactions to looming, visually
   guided reaching, and imitation of facial gestures) all have failed or disputed replications, and
   the safest reading is that looming changes where newborns look but does not reliably trigger
   defence before about 4 months, that sight of a patch increases and roughly aims arm movements
   while accurate reaching is learned and does not need sight of the hand, and that imitation is
   unproven beyond tongue protrusion that also occurs to other arousing stimuli.
6. For a minimal egocentric perception stage this argues for starting with coarse contrast-edge and
   change extraction, a gaze-stabilising reflex driven by a non-visual self-motion signal,
   whole-field-motion following, onset-driven selection with inhibition of return, and fast storage
   of feature conjunctions, and for treating direction-specific motion, depth from two views,
   occlusion completion, constancy calibration, trajectory prediction and body-centred location as
   things learned or calibrated from the agent's own experience.

## How to read each section

Each numbered section gives: what was done (species, age, task, sample where the text read gave
it), what was found, the status, any dispute, what it bears on in the architecture, and the
references. Status uses four categories, plus two honest fallbacks:

- BEFORE-EXPERIENCE: present at birth, or shown without the relevant visual experience
- NEEDS-EARLY-EXPERIENCE: absent at birth and shown to depend on ordinary early visual input
- LEARNED: acquired from experience (often within minutes or hours)
- CONTINUOUSLY-CALIBRATED: adjusted throughout life
- CONTESTED: replications failed or the interpretation is disputed
- UNKNOWN: emerges after birth, and the evidence read cannot separate maturation from experience

---

# Part A. Spatial resolution, contrast and colour

## 1. Grating acuity at birth is about 0.7 cycles per degree

What was done. Human newborns and preterm newborns; binocular grating acuity cards (the tester
judges which side of a card the baby looks at); 174 tests, 154 successful (Brown and Yamamoto
1986). Human infants 1 to 53 weeks, 197 infants, sweep visual evoked potential (Norcia and Tyler
1985). Human retinas from 22 weeks of gestation to adulthood, anatomy (Yuodelis and Hendrickson
1986). Full-term versus preterm infants, forced-choice preferential looking (van Hof-van Duin and
Mohn 1986, 91 full-term and 36 preterm; Weinacht et al. 1999, 79 full-term and 18 preterm).

What was found. At 39 to 40 weeks of gestational age behavioural acuity was 0.69 cycles per degree
(Snellen equivalent 20/866), improving by 0.46 octaves per month between 34 and 44 weeks. Evoked
potential estimates are higher: 4.5 cycles per degree in the first month, about 20 by 8 to 13
months. The anatomical limit is at the retina: at 5 days after birth foveal cones are 7.5 microns
wide (2 microns at 45 months), packed at 18 cones per 100 microns (42 in the adult), with short
outer segments. Acuity development tracks age from conception rather than age from birth: preterm
infants lag when age is counted from birth and match when age is corrected, with at most a slight
advantage from their extra weeks of light (van Hof-van Duin and Mohn); Weinacht et al. found no
advantage at all.

Status. BEFORE-EXPERIENCE for coarse spatial resolution. Its improvement over the first months is
mostly maturational (tracks age from conception).

Dispute. Behavioural and evoked-potential estimates differ by a factor of three to five at one
month; the behavioural figure is the conservative one.

Bears on. The spatial grain of per-tick feature extraction. The evoked-potential study found adult
levels (about 20 cycles per degree in that apparatus) only at 8 months, so the behavioural start is
well over ten times coarser than the mature system: fine detail is not part of the starting
endowment.

References.
- Brown AM, Yamamoto M (1986). Visual acuity in newborn and preterm infants measured with grating
  acuity cards. Am J Ophthalmol 102(2):245-253. PMID 3740187. doi:10.1016/0002-9394(86)90153-4
  [abstract]
- Norcia AM, Tyler CW (1985). Spatial frequency sweep VEP: visual acuity during the first year of
  life. Vision Res 25(10):1399-1408. PMID 4090273. doi:10.1016/0042-6989(85)90217-2 [abstract]
- Yuodelis C, Hendrickson A (1986). A qualitative and quantitative analysis of the human fovea
  during development. Vision Res 26(6):847-855. PMID 3750868. doi:10.1016/0042-6989(86)90143-4
  [abstract]
- van Hof-van Duin J, Mohn G (1986). The development of visual acuity in normal fullterm and
  preterm infants. Vision Res 26(6):909-916. PMID 3750874. doi:10.1016/0042-6989(86)90149-5
  [abstract]
- Weinacht S, Kind C, Monting JS, Gottlob I (1999). Visual development in preterm and full-term
  infants: a prospective masked study. Invest Ophthalmol Vis Sci 40(2):346-353. PMID 9950592
  [abstract]
- Courage ML, Adams RJ (1990). Visual acuity assessment from birth to three years using the acuity
  card procedure. Optom Vis Sci 67(9):713-718. PMID 2234832 [abstract; no newborn figure in it]

## 2. Contrast sensitivity at birth: a grating needs about 50 percent contrast to be seen

What was done. 119 healthy human newborns, fixation-and-following card procedure with square-wave
gratings of 0.06 and 0.10 cycles per degree (Brown et al. 2015); a second newborn sample measured
at 0.083 and 0.301 cycles per degree (Brown et al. 2018). Human infants of 1, 2 and 3 months,
preferential looking (Banks and Salapatek 1978). Human newborns, habituation to a white square and
test with a luminance step (Adams, Maurer and Cashin 1990).

What was found. Newborn contrast threshold was 0.497 (contrast sensitivity 2.0) for vertical
gratings and 0.575 for horizontal ones. The newborn contrast sensitivity function is band-pass with
its peak near 0.22 cycles per degree. By 1, 2 and 3 months the high-frequency cut-off is 2.4, 2.8
and 4.0 cycles per degree and overall sensitivity rises; a low-frequency fall-off is evident at 2
and 3 months. Newborns did not react to a successive luminance change of 0.37 log units and did
react to 0.53 log units.

Status. BEFORE-EXPERIENCE, at a very low level (a grating must be at about half of full contrast
to be detected at all). Luminance contrast sensitivity in the first months tracks age from
conception (Bosworth and Dobkins 2009, section 3), so its early growth is maturational.

Bears on. The noise floor of each evidence channel, and what counts as a detectable change between
ticks: only large steps register at the start.

References.
- Brown AM, Lindsey DT, Cammenga JG, Giannone PJ, Stenger MR (2015). The contrast sensitivity of
  the newborn human infant. Invest Ophthalmol Vis Sci 56(1):625-632. PMID 25564453.
  doi:10.1167/iovs.14-14757 [abstract]
- Brown AM, Opoku FO, Stenger MR (2018). Neonatal contrast sensitivity and visual acuity: basic
  psychophysics. Transl Vis Sci Technol 7(3):18. PMID 29946492. doi:10.1167/tvst.7.3.18 [abstract]
- Banks MS, Salapatek P (1978). Acuity and contrast sensitivity in 1-, 2-, and 3-month-old human
  infants. Invest Ophthalmol Vis Sci 17(4):361-365. PMID 640783 [abstract]
- Adams RJ, Maurer D, Cashin HA (1990). The influence of stimulus size on newborns' discrimination
  of chromatic from achromatic stimuli. Vision Res 30(12):2023-2030. PMID 2288103.
  doi:10.1016/0042-6989(90)90018-g [abstract]

## 3. Colour at birth: large saturated red is told from white; blue is not

What was done. Human newborns; looking preference for a chromatic-and-grey checkerboard over grey
across many grey luminances, and habituation to white squares of varied luminance followed by a
chromatic test (Adams, Maurer and Davis 1986; Adams, Maurer and Cashin 1990); 36 newborns and 34
one-month-olds tested individually with systematic luminance variation (Adams, Courage and Mercer
1994); 180 newborns, 16 degree fields varying in purity (Adams and Courage 1998). Human infants of
1 and 2 months, forced-choice preferential looking for a short-wavelength (tritan) pair (Varner et
al. 1985). 13 human infants followed with evoked potentials to red-green patterns of equal
luminance (Morrone, Burr and Fiorentini 1993). 25 preterm and 77 full-term infants, 1 to 6 months
(Bosworth and Dobkins 2009).

What was found. 74 percent of newborns told a broadband red patch of 10.5 by 17.5 degrees from
white at every relative luminance; only 14 percent did so for blue, 36 percent for green and 25
percent for yellow. Red needed an 8 degree field, green and yellow 16 degrees, and a 32 degree blue
field was still not told from white. Newborns needed 41 to 65 percent excitation purity (adults
under 1 percent). Most of the youngest one-month-olds failed the short-wavelength discrimination;
most two-month-olds passed. No evoked response to purely chromatic red-green patterns was found
before 7 to 8 weeks. In preterm infants, red-green contrast sensitivity was ahead of what age from
conception predicts (6.6 extra weeks since birth gave about 3.7 weeks of gain) while luminance
contrast sensitivity was not.

Status. BEFORE-EXPERIENCE for a weak long-wavelength-versus-white signal in large saturated fields;
the short-wavelength signal and red-green sensitivity at ordinary sizes are absent at birth, and
red-green sensitivity is partly NEEDS-EARLY-EXPERIENCE (it is speeded by time since birth).

Dispute. Whether the newborn limits reflect one general insensitivity or specifically immature
short-wavelength cones is unresolved in the papers read.

Bears on. Which evidence channels exist at the start. Colour is a weak, late-sharpening channel in
the human start; luminance contrast carries nearly everything.

References.
- Adams RJ, Maurer D, Davis M (1986). Newborns' discrimination of chromatic from achromatic
  stimuli. J Exp Child Psychol 41(2):267-281. PMID 3701251. doi:10.1016/0022-0965(86)90040-8
  [abstract]
- Adams RJ, Courage ML, Mercer ME (1994). Systematic measurement of human neonatal color vision.
  Vision Res 34(13):1691-1701. PMID 7941376. doi:10.1016/0042-6989(94)90127-9 [abstract]
- Adams RJ, Courage ML (1998). Human newborn color vision: measurement with chromatic stimuli
  varying in excitation purity. J Exp Child Psychol 68(1):22-34. PMID 9473313.
  doi:10.1006/jecp.1997.2407 [abstract]
- Varner D, Cook JE, Schneck ME, McDonald MA, Teller DY (1985). Tritan discriminations by 1- and
  2-month-old human infants. Vision Res 25(6):821-831. PMID 4024480.
  doi:10.1016/0042-6989(85)90190-7 [abstract]
- Morrone MC, Burr DC, Fiorentini A (1993). Development of infant contrast sensitivity to chromatic
  stimuli. Vision Res 33(17):2535-2552. PMID 8249333. doi:10.1016/0042-6989(93)90133-h [abstract]
- Bosworth RG, Dobkins KR (2009). Chromatic and luminance contrast sensitivity in fullterm and
  preterm infants. J Vis 9(13):15. PMID 20055548. doi:10.1167/9.13.15 [abstract]
- Adams, Maurer and Cashin (1990), full reference in section 2, for the field sizes. [abstract]
- Hamer RD, Alexander KR, Teller DY (1982). Rayleigh discriminations in young human infants.
  Vision Res 22(5):575-587. PMID 7112957. doi:10.1016/0042-6989(82)90116-x [abstract]. With 3 by 3
  degree fields, just under half of one-month-olds, about three quarters of two-month-olds and all
  three-month-olds told red or green from yellow.

## 4. Looking preference for patterned over plain, and what drives it

What was done. Human infants under 5 days; paired or single presentation, looking time (Fantz
1963). Human newborns; pairs differing in curvature of the outer contour with amount of contour
controlled (Fantz and Miranda 1975). Term and preterm infants followed over six months with
patterns varying independently in element size and element number (Fantz and Fagan 1975). Human
newborns; pairs equated for contour density but differing in spatial-frequency content, and
habituation (Slater, Earle, Morison and Rose 1985). Ten experiments with newborns on element
discrimination and grouping (Farroni et al. 2000).

What was found. Newborns looked more at black-and-white patterns than at plain coloured surfaces;
more at curved than straight outer contours; more at patterns with larger elements (the size
preference weakens with age while a preference for more numerous elements strengthens, and the
change follows age from conception). The preferred member of a pair was the one with
high-amplitude spatial-frequency components near the newborn's peak contrast sensitivity, and this
preference could not be changed by habituation, whereas between two equally preferred patterns
habituation produced a strong novelty preference. Horizontal gratings were preferred to vertical.

Status. BEFORE-EXPERIENCE. The feature-level description is: gaze goes to and stays on the region
with the most contrast energy that the coarse newborn eye can register.

Competing explanations. (a) Visibility: the preference is just what survives the newborn contrast
sensitivity function. Slater et al. 1985 tested this as a prediction of the Banks and Salapatek
1981 linear-systems model (model excluded; the experimental result is as stated). (b) Specific
form sensitivity: Fantz and Miranda argued for a curvature preference with quantity controlled.
(c) Fantz and Fagan showed that total contour length does not explain the size and number effects.

Bears on. Saliency. The human starting point for saliency is local contrast energy at coarse scale,
plus motion (section 9); nothing more specific is needed to explain these data.

References.
- Fantz RL (1963). Pattern vision in newborn infants. Science 140(3564):296-297. PMID 17788054.
  doi:10.1126/science.140.3564.296 [abstract]
- Fantz RL, Miranda SB (1975). Newborn infant attention to form of contour. Child Dev
  46(1):224-228. PMID 1132272 [abstract]
- Fantz RL, Fagan JF (1975). Visual attention to size and number of pattern details by term and
  preterm infants during the first six months. Child Dev 46(1):3-18. PMID 1169139 [abstract]
- Slater A, Earle DC, Morison V, Rose D (1985). Pattern preferences at birth and their interaction
  with habituation-induced novelty preferences. J Exp Child Psychol 39(1):37-54. PMID 3989461.
  doi:10.1016/0022-0965(85)90028-1 [abstract; model excluded]
- Farroni T, Valenza E, Simion F, Umilta C (2000). Configural processing at birth: evidence for
  perceptual organisation. Perception 29(3):355-372. PMID 10889944. doi:10.1068/p2858 [abstract]

# Part B. Orientation, form and stored traces

## 5. Orientation is discriminated at birth in looking tasks, but not in evoked potentials

What was done. Human newborns habituated to a square-wave grating tilted 45 degrees, then shown it
beside its mirror image (Slater, Morison and Somers 1988). Human newborns and older infants,
infant-controlled habituation with static and with rapidly changing patterns (Atkinson et al.
1988). Human newborns and infants tested repeatedly with an evoked-potential method that isolates
the response to a change of orientation (Braddick, Wattam-Bell and Atkinson 1986; Braddick et al.
2005, ages 4 to 18 weeks).

What was found. After habituation newborns looked longer at the mirror-image orientation. With
static patterns newborns showed the discrimination only when the old and new orientations were
shown side by side, not one after the other. With rapidly alternating patterns the first positive
evidence, behavioural and electrical, came at about 6 weeks. No orientation-specific evoked
response was found in newborns; it was present throughout 4 to 18 weeks.

Status. BEFORE-EXPERIENCE for coarse orientation discrimination of static high-contrast gratings;
CONTESTED as to whether the cortical orientation signal is functional at birth, because the two
methods disagree.

Dispute. The authors of the behavioural studies read them as proof of working orientation-tuned
detectors at birth; the evoked-potential group read the missing response as cortical immaturity
with rapid change in the first two months. Both results stand; they may differ in the temporal
rate the stimulus demands.

Animal comparison. In ferrets, orientation selectivity was already detectable in visual cortex at
eye opening, unlike direction selectivity (Li, Fitzpatrick and White 2006; full reference in
section 8). The classic single-unit reports of orientation-selective cells in visually
inexperienced kittens (Hubel and Wiesel 1963) and of ordered orientation columns in monkeys lacking
visual experience (Wiesel and Hubel 1974) say the same, but PubMed holds no abstract for either, so
they are cited here from their titles and from memory only.

Bears on. Whether orientation is an evidence channel available at the first tick. The evidence
says yes, coarsely and slowly.

References.
- Slater A, Morison V, Somers M (1988). Orientation discrimination and cortical function in the
  human newborn. Perception 17(5):597-602. PMID 3249667. doi:10.1068/p170597 [abstract]
- Atkinson J, Hood B, Wattam-Bell J, Anker S, Tricklebank J (1988). Development of orientation
  discrimination in infancy. Perception 17(5):587-595. PMID 3249666. doi:10.1068/p170587 [abstract]
- Braddick OJ, Wattam-Bell J, Atkinson J (1986). Orientation-specific cortical responses develop in
  early infancy. Nature 320(6063):617-619. PMID 3702994. doi:10.1038/320617a0 [abstract]
- Braddick O, Birtles D, Wattam-Bell J, Atkinson J (2005). Motion- and orientation-specific
  cortical responses in infancy. Vision Res 45(25-26):3169-3179. PMID 16137739.
  doi:10.1016/j.visres.2005.07.021 [abstract]
- Hubel DH, Wiesel TN (1963). Receptive fields of cells in striate cortex of very young, visually
  inexperienced kittens. J Neurophysiol 26:994-1002. PMID 14084171. doi:10.1152/jn.1963.26.6.994
  [unverified: record confirmed, no abstract available]
- Wiesel TN, Hubel DH (1974). Ordered arrangement of orientation columns in monkeys lacking visual
  experience. J Comp Neurol 158(3):307-318. PMID 4215829. doi:10.1002/cne.901580306
  [unverified: record confirmed, no abstract available]

## 6. Simple shapes are discriminated at birth; line orientation dominates; a colour-plus-orientation conjunction is stored

What was done. Human newborns, infant-controlled habituation followed by paired novel and familiar
shapes (Slater, Morison and Rose 1983). Human newborns habituated to a two-line angle, then tested
with a change of orientation or of angle; in further experiments the angle was shown in varying
orientations during familiarisation (Slater, Mattock, Brown and Bremner 1991). Human newborns
familiarised with two alternating stimuli differing in colour and orientation, then tested with a
recombination (Slater, Mattock, Brown, Burnham and Young 1991).

What was found. Newborns discriminated a triangle, square, cross and circle, on shape rather than
contour density. After habituation to one angle they recovered to a change of orientation but not
to a change of angle; when orientation had varied during familiarisation they then preferred a new
angle. After seeing two stimuli, each a particular colour at a particular orientation, they looked
longer at a stimulus that paired one stimulus's colour with the other's orientation.

Status. BEFORE-EXPERIENCE for discrimination of coarse shape and for storing which feature values
occurred together in one region. The relation between two lines (angle independent of orientation)
is extracted only after exposure to variation: LEARNED within minutes.

Dispute. The conjunction result is a single experiment; it contradicted the earlier view that
conjunctions are not processed before about 3 months.

Bears on. Feature groups with several evidence channels bound to one location, and acquisition on
first encounter. The newborn data favour binding co-located feature values from the start, and
abstracting away from an irrelevant channel only after that channel has been seen to vary.

References.
- Slater A, Morison V, Rose D (1983). Perception of shape by the new-born baby. Br J Dev Psychol
  1(2):135-142. doi:10.1111/j.2044-835x.1983.tb00551.x [abstract]
- Slater A, Mattock A, Brown E, Bremner JG (1991). Form perception at birth: Cohen and Younger
  (1984) revisited. J Exp Child Psychol 51(3):395-406. PMID 2072083.
  doi:10.1016/0022-0965(91)90084-6 [abstract]
- Slater A, Mattock A, Brown E, Burnham D, Young A (1991). Visual processing of stimulus compounds
  in newborn infants. Perception 20(1):29-33. PMID 1945730. doi:10.1068/p200029 [abstract]

## 7. A stored trace after minutes: habituation and novelty preference at birth, transferring between the eyes

What was done. Human newborns habituated through one eye and tested for novelty preference through
the other (Slater, Morison and Rose 1983). Human newborns exposed to streams of shapes whose order
followed fixed transition probabilities, then tested by habituation (Bulf, Johnson and Valenza
2011).

What was found. Novelty preferences for a new colour and for a new shape survived the switch of
eye, which rules out retinal adaptation and shows a central stored trace plus some interaction
between the two eyes' inputs. Newborns detected sequential regularity in visual streams, within
limits: the abstract reports that the newborn's limited resources narrowed the range of what could
be learned (the specific conditions that failed are not given in the abstract).

Status. BEFORE-EXPERIENCE for the capacity to store a trace of a seen pattern and to respond less
to it later (this is a learning capacity, not learned content). The content is LEARNED in minutes.

Bears on. One-exposure acquisition and the use of prediction error (novelty) to steer selection.
The human starting system already looks away from what matches a stored trace.

References.
- Slater A, Morison V, Rose D (1983). Locus of habituation in the human newborn. Perception
  12(5):593-598. PMID 6676710. doi:10.1068/p120593 [abstract]
- Bulf H, Johnson SP, Valenza E (2011). Visual statistical learning in the newborn infant.
  Cognition 121(1):127-132. PMID 21745660. doi:10.1016/j.cognition.2011.06.010 [abstract]

# Part C. Motion

## 8. Moving is preferred to static at birth; the direction of motion is not discriminated until 6 to 10 weeks

What was done. Human newborns; looking preference between a moving and an identical stationary
shape, and infant-controlled habituation to one direction of rotation (Slater, Morison, Town and
Rose 1985). Human infants of 1 month, 3 to 5 weeks and 6 to 8 weeks; forced-choice preferential
looking and habituation with random-dot patterns in which regions moved in opposite directions,
or dots moved versus stood still, or moved together versus at random (Wattam-Bell 1996a, 1996b).
Infants followed longitudinally with an evoked-potential method that isolates the response to a
reversal of direction (Wattam-Bell 1991; Braddick et al. 2005). 12 awake infants with usable data
(mean age 7.7 weeks, range 6.6 to 10.4), functional MRI, coherent flow versus random motion (Biagi
et al. 2015). Ferrets, optical imaging
and single-unit recording at eye opening and after dark rearing (Li, Fitzpatrick and White 2006).

What was found. A moving shape, rotating or translating, was consistently preferred to the same
shape stationary; after habituation to one direction of rotation there was no novelty response to
the opposite direction. One-month-olds gave no evidence of discriminating direction at any speed
from 1 to 43 degrees per second, yet they told moving from static dots at 10 degrees per second
and above, and coherent from incoherent motion at 21 degrees per second and below. Direction was
first discriminated at 6 to 8 weeks, and only as a difference between neighbouring regions
(relative motion); a whole pattern moving left was still not told from one moving right. The
direction-reversal evoked response first appeared at a median of 74 days for 5 degrees per second
and 90 days for 20 degrees per second; under 7 weeks fewer than 25 percent of infants showed it,
at 11 to 13 weeks 80 percent or more. Motion-selective cortical areas responded to coherent flow
by 7 weeks. In ferrets, direction selectivity was absent at eye opening (orientation selectivity
was present), emerged over the following days, and never developed in dark-reared animals even
after later visual experience.

Status. BEFORE-EXPERIENCE for detecting that something changed position (moving versus static,
coherent versus incoherent). NEEDS-EARLY-EXPERIENCE for direction of motion, on the animal
evidence; the human data alone show only that it is absent at birth and appears at 6 to 10 weeks.

Dispute. Laplante et al. (1996) reported that newborns habituated to a rotating cross recovered
looking when the direction of rotation reversed, which conflicts with Slater et al. 1985 and with
the one-month results. Only a partial catalogue abstract of that paper could be read. A second
tension: the eyes follow whole-field motion in the correct direction from birth (section 9), so a
direction signal exists in the reflex pathway before it is available for looking choices.

Bears on. The motion or change extractor. The human start has "this region changed" but not "this
region moved by +2 rather than -2" as a perceptual channel; signed displacement of a region is
something the system comes to have after visual experience, and the first form it takes is one
region's motion relative to its neighbour.

References.
- Slater A, Morison V, Town C, Rose D (1985). Movement perception and identity constancy in the
  new-born baby. Br J Dev Psychol 3(3):211-220. doi:10.1111/j.2044-835x.1985.tb00974.x [abstract]
- Wattam-Bell J (1996a). Visual motion processing in one-month-old infants: preferential looking
  experiments. Vision Res 36(11):1671-1677. PMID 8759467. doi:10.1016/0042-6989(95)00236-7
  [abstract]
- Wattam-Bell J (1996b). Visual motion processing in one-month-old infants: habituation
  experiments. Vision Res 36(11):1679-1685. PMID 8759468. doi:10.1016/0042-6989(95)00237-5
  [abstract]
- Wattam-Bell J (1991). Development of motion-specific cortical responses in infancy. Vision Res
  31(2):287-297. PMID 2017889. doi:10.1016/0042-6989(91)90119-p [abstract]
- Braddick O, Birtles D, Wattam-Bell J, Atkinson J (2005). Full reference in section 5. [abstract]
- Biagi L, Crespi SA, Tosetti M, Morrone MC (2015). BOLD response selective to flow-motion in very
  young infants. PLoS Biol 13(9):e1002260. PMID 26418729. doi:10.1371/journal.pbio.1002260
  [fulltext for the sample size; abstract for the result]
- Li Y, Fitzpatrick D, White LE (2006). The development of direction selectivity in ferret visual
  cortex requires early visual experience. Nat Neurosci 9(5):676-681. PMID 16604068.
  doi:10.1038/nn1684 [abstract]
- Laplante DP, Orr RR, Neville K, Vorkapich L, Sasso D (1996). Discrimination of stimulus rotation
  by newborns. Infant Behav Dev 19(3):271-279. doi:10.1016/s0163-6383(96)90028-4 [secondary:
  partial abstract in a library catalogue record]

## 9. The eyes follow whole-field motion from birth; through one eye they follow mainly motion toward the nose

What was done. Human newborns, direct-current electro-oculography, a moving striped field
(Kremenitzer et al. 1979). 24 human infants of 3 to 35 weeks viewing with one eye, vertical
gratings at 25 degrees per second (Naegele and Held 1982). 140 infants of 3 to 24 months, finest
grating that drives following in each direction (Lewis et al. 2000). Infants of 6 to 27 weeks,
proportion of coherently moving dots needed for following versus for preferential looking (Mason,
Braddick and Wattam-Bell 2003). Two infants with one cerebral hemisphere removed (Braddick et al.
1992) and two with extensive one-sided cortical damage followed over time (Morrone et al. 1999).
Children treated for cataract present from early infancy (Lewis, Maurer and Brent 1989).

What was found. Optokinetic nystagmus (slow following of the field with fast resets) was present
in newborns at all field speeds up to 40 degrees per second, the slow-phase speed rising linearly
up to 25 degrees per second; unlike in adults the eyes drifted in the direction of field motion.
Viewing with one eye, following is strong for motion from the temple toward the nose and weak for
the opposite direction until about 5 months; measured as grating acuity the asymmetry is 3.2
octaves at 3 months and still 0.7 octaves at 24 months. The coherence needed for following was 20
to 25 percent and did not improve between 6 and 27 weeks, whereas the coherence needed for a
looking choice was higher and improved with age: two motion systems, an early one for the reflex
and a later one for looking choices. In infants lacking one hemisphere following was markedly
asymmetric; in two infants with one-sided damage following occurred in both directions before 10
months and was later lost toward the damaged side. Early deprivation by cataract alters the
development of symmetric following.

Status. BEFORE-EXPERIENCE for binocular following of whole-field motion and for one-eyed following
of nose-ward motion. NEEDS-EARLY-EXPERIENCE for symmetric one-eyed following (it depends on normal
early binocular input). The timetable of the reflex itself follows age from conception: in
Weinacht et al. 1999 (section 1) preterm and full-term infants reached each direction at the same
age from conception.

Dispute. Whether the newborn reflex is run entirely below the cortex. The asymmetric following in
infants with no cortex on one side argues that cortex already contributes; the later loss of an
initially present response argues that a direct brainstem route works first and is then replaced.
Separately, Weinacht et al. dated the onset of following at a mean of 6 weeks after birth for
temple-to-nose motion and 9 weeks for nose-to-temple motion in full-term infants, later than the
newborn recordings; their abstract does not give the stimulus or criterion that would explain the
difference.

Bears on. Egocentric stabilisation. When the agent turns, everything in view moves together; the
human start handles that with a reflex that follows the whole field, not with a learned model.
This is the nearest biological counterpart to "the map holds still when the agent moves": a
whole-field motion signal that is separated from local change by a reflex, before any learning.

References.
- Kremenitzer JP, Vaughan HG, Kurtzberg D, Dowling K (1979). Smooth-pursuit eye movements in the
  newborn infant. Child Dev 50(2):442-448. PMID 487885 [abstract]
- Naegele JR, Held R (1982). The postnatal development of monocular optokinetic nystagmus in
  infants. Vision Res 22(3):341-346. PMID 7090188. doi:10.1016/0042-6989(82)90149-3 [abstract]
- Lewis TL, Maurer D, Chung JY, Holmes-Shannon R, Van Schaik CS (2000). The development of
  symmetrical OKN in infants: quantification based on OKN acuity for nasalward versus temporalward
  motion. Vision Res 40(4):445-453. PMID 10820624. doi:10.1016/s0042-6989(99)00190-x [abstract]
- Mason AJ, Braddick OJ, Wattam-Bell J (2003). Motion coherence thresholds in infants: different
  tasks identify at least two distinct motion systems. Vision Res 43(10):1149-1157. PMID 12705955.
  doi:10.1016/s0042-6989(03)00077-4 [abstract]
- Braddick O, Atkinson J, Hood B, Harkness W, Jackson G, Vargha-Khadem F (1992). Possible
  blindsight in infants lacking one cerebral hemisphere. Nature 360(6403):461-463. PMID 1448169.
  doi:10.1038/360461a0 [abstract]
- Morrone MC, Atkinson J, Cioni G, Braddick OJ, Fiorentini A (1999). Developmental changes in
  optokinetic mechanisms in the absence of unilateral cortical control. Neuroreport
  10(13):2723-2729. PMID 10511430. doi:10.1097/00001756-199909090-00006 [abstract]
- Lewis TL, Maurer D, Brent HP (1989). Optokinetic nystagmus in normal and visually deprived
  children: implications for cortical development. Can J Psychol 43(2):121-140. PMID 2486492.
  doi:10.1037/h0084225 [abstract]
- Braddick O, Atkinson J, Wattam-Bell J (2003). Normal and anomalous development of visual motion
  processing: motion coherence and "dorsal-stream vulnerability". Neuropsychologia
  41(13):1769-1784. PMID 14527540. doi:10.1016/s0028-3932(03)00178-7 [abstract; review]
- Atkinson J (1979). Development of optokinetic nystagmus in the human infant and monkey infant:
  an analogue to development in kittens. In Freeman RD (ed), Developmental Neurobiology of Vision,
  pp 277-287. doi:10.1007/978-1-4684-3605-1_24 [secondary: publisher's chapter summary; the first
  report of the one-eyed asymmetry, with a similar asymmetry in infant monkeys for two to three
  weeks]

## 10. Translating optic flow changes newborn stepping and head movement

What was done. 48 human newborns aged 3 days, held above a horizontal surface onto which moving
patterns were projected; air steps counted (Barbu-Roth et al. 2009). 22 three-day-olds; pattern
moving toward, away, or static, compared with stepping on a table (Barbu-Roth et al. 2014).
Three-day-olds shown patterns streaming backward on both sides while head movement was measured
(Jouen et al. 2000). Infants of 4 to 6 months, evoked potentials to expanding,
translating and rotating dot fields (Gilmore et al. 2007). Infants of 2 to 5 months, eye tracking
during expanding and contracting radial flow (Nawrot and Nawrot 2019).

What was found. Flow specifying forward translation over ground produced significantly more air
steps than a rotating pattern or a static one. Flow toward the baby produced more steps than a
static pattern and more knee activity than flow away. Backward-streaming flow at the sides produced
backward head movements whose speed followed the speed of the flow. At 4 to 6 months the cortical evoked response
did not yet distinguish expansion from translation or rotation (adults' did) and was largest for
uniform translation. From 2 months the eyes converged to expansion and diverged to contraction.

Status. BEFORE-EXPERIENCE for a coupling between translating whole-field flow and posture or leg
movement, shown at 3 days and before any self-produced locomotion. Flow-pattern-specific cortical
responses (expansion versus rotation) are later and UNKNOWN as to cause.

Dispute. None found, but the stepping and head-movement results each come from one group.

Bears on. Telling the agent's own motion from motion of things. The newborn has a coarse
flow-to-motor coupling for uniform translation; it does not yet have distinct signals for the
kinds of flow (expansion, rotation) that a moving camera produces.

References.
- Barbu-Roth M, Anderson DI, Despres A, Provasi J, Cabrol D, Campos JJ (2009). Neonatal stepping
  in relation to terrestrial optic flow. Child Dev 80(1):8-14. PMID 19236388.
  doi:10.1111/j.1467-8624.2008.01241.x [abstract]
- Barbu-Roth M, Anderson DI, Despres A, Streeter RJ, Cabrol D, Trujillo M, Campos JJ, Provasi J
  (2014). Air stepping in response to optic flows that move toward and away from the neonate. Dev
  Psychobiol 56(5):1142-1149. PMID 24604519. doi:10.1002/dev.21174 [abstract]
- Jouen F, Lepecq JC, Gapenne O, Bertenthal BI (2000). Optic flow sensitivity in neonates. Infant
  Behav Dev 23(3-4):271-284. doi:10.1016/s0163-6383(01)00044-3 [secondary: described in the full
  text of Orioli et al. 2018, section 11]
- Gilmore RO, Hou C, Pettet MW, Norcia AM (2007). Development of cortical responses to optic flow.
  Vis Neurosci 24(6):845-856. PMID 18093371. doi:10.1017/S0952523807070769 [abstract]
- Nawrot E, Nawrot M (2019). Convergence and divergence to radial optic flow in infancy. J Vis
  19(13):6. PMID 31722006. doi:10.1167/19.13.6 [abstract]

## 11. An expanding patch on a collision course: looked at longer from birth, defended against only later

What was done. 24 human infants of 2 to 11 weeks shown shadows that expanded symmetrically,
expanded asymmetrically or contracted, and 7 infants shown a real approaching object (Ball and
Tronick 1971). Infants in the first weeks shown approaching objects (Bower, Broughton and Moore
1971). Infants of 1 to 9 months in three experiments scoring head movement and blinking, with the
top edge of the expanding pattern held at eye level in one condition (Yonas et al. 1977). Infants
of 34 to 70 days, expansion in two dimensions versus one (Ball, Ballot and Dibble 1983). Infants of
3 to 6 weeks, expansion versus contraction (Nanez 1988). 20 newborns of 14 to 95 hours, paired
videos of a striped ball approaching on a collision course, receding, or approaching on a miss
course; looking time and blinks (Orioli et al. 2018). Infant and adult rhesus monkeys (Schiff,
Caviness and Gibson 1962); mice (Yilmaz and Meister 2013).

What was found. Ball and Tronick reported an "integrated avoidance response and upset" to
symmetric expansion at every age from 2 weeks, and not to asymmetric expansion or contraction.
Yonas et al. found that 1- to 2-month-olds responded alike to collision and non-collision
patterns once the top contour was held still, concluded that the backward head movement was the
infant tracking a rising contour, and found blinking to approach reliable only from about 4
months. Ball et al. 1983 found more head withdrawal to two-dimensional than one-dimensional
expansion at 5 to 10 weeks. Orioli et al. found that newborns looked longer at the colliding
approach than at the receding ball (t(19) = 3.06, p = .006) and than at the approach on a miss
course (t(19) = 5.14), while blinking to only 18 of 480 colliding presentations (4 percent).
Monkeys, infant and adult, showed persistent avoidance to expansion and not to contraction; mice
shown a display simulating an approaching object either fled within a second or froze.

Status. CONTESTED for a defensive reaction at birth. BEFORE-EXPERIENCE (one study) for a looking
preference toward a patch whose expansion is centred on the viewer. Timed defensive blinking is
later (4 to 6 months) and its cause is UNKNOWN from the papers read.

Dispute. Bower et al. and Ball and Tronick (defence from the first weeks) against Yonas et al.
(tracking, not defence; Bower published a reply in 1977). Nanez 1988 and Ball et al. 1983 later
reported responses specific to expansion at 3 to 10 weeks, so the dispute was never closed in
either direction. Orioli et al. reframe it: the expansion is registered at birth, but nothing ties
it to withdrawal yet. TOP-DOWN FRAMING FLAGGED for Orioli et al., who interpret the result as a
representation of the space around the body; the result itself is a looking preference between
two expansion patterns.

Bears on. Whether "a patch expands symmetrically, so contact is coming" must be built in. For the
human start the evidence supports at most a saliency bias toward centred expansion; the link from
expansion to an avoiding action appears months later, so it can be a learned transform
(Distance decreasing while Size increases, followed by contact).

References.
- Ball W, Tronick E (1971). Infant responses to impending collision: optical and real. Science
  171(3973):818-820. PMID 5541165. doi:10.1126/science.171.3973.818 [abstract]
- Bower TGR, Broughton JM, Moore MK (1971). Infant responses to approaching objects: an indicator
  of response to distal variables. Percept Psychophys 9(2):193-196. doi:10.3758/bf03212627
  [secondary: described in the full text of Orioli et al. 2018]
- Yonas A, Bechtold AG, Frankel D, Gordon FR, McRoberts G, Norcia A, Sternfels S (1977).
  Development of sensitivity to information for impending collision. Percept Psychophys
  21(2):97-104. doi:10.3758/bf03198713 [secondary: abstract excerpts relayed by a search tool, and
  the description in Orioli et al. 2018]
- Bower TGR (1977). Comment on Yonas et al., "Development of sensitivity to information for
  impending collision". Percept Psychophys 21(3):281-282. doi:10.3758/bf03214241 [unverified:
  record only]
- Ball WA, Ballot R, Dibble A (1983). Stimulus dimensionality and infants' perceived movement in
  depth. J Genet Psychol 143:193-200. PMID 6663293. doi:10.1080/00221325.1983.10533552 [abstract]
- Nanez JE (1988). Perception of impending collision in 3- to 6-week-old human infants. Infant
  Behav Dev 11(4):447-463. doi:10.1016/0163-6383(88)90005-7 [secondary: later reviews]
- Orioli G, Filippetti ML, Gerbino W, Dragovic D, Farroni T (2018). Trajectory discrimination and
  peripersonal space perception in newborns. Infancy 23(2):252-267. PMID 29541001.
  doi:10.1111/infa.12207 [fulltext]
- Schiff W, Caviness JA, Gibson JJ (1962). Persistent fear responses in rhesus monkeys to the
  optical stimulus of "looming". Science 136(3520):982-983. doi:10.1126/science.136.3520.982
  [abstract]
- Yilmaz M, Meister M (2013). Rapid innate defensive responses of mice to looming visual stimuli.
  Curr Biol 23(20):2011-2015. PMID 24120636. doi:10.1016/j.cub.2013.08.015 [abstract]. Note: these
  were ordinary laboratory mice, not animals reared without vision.

## 12. Point-light "walking" displays are looked at longer at birth; what feature drives this is disputed

What was done. Human newborns of 2 days; looking preference between a point-light animation of a
walking hen and non-biological dot motion, and between upright and inverted versions (Simion,
Regolin and Bulf 2008). Two-day-olds; walking-hen dots versus a rotating rigid dot object, and
versus a spatially scrambled version (Bardi, Regolin and Simion 2011); dots of the feet alone with
trajectories upright or locally inverted (Bardi et al. 2014). Three-day-olds; point-light human
walker versus random dots, each with or without translation across the screen (Bidet-Ildei et al.
2014). Newborns; one patch that starts to move from rest versus one already moving, and patches
that change speed (Di Giorgio et al. 2017, 2021). Chicks hatched and kept in darkness, first
exposure (Vallortigara, Regolin and Marconato 2005).

What was found. Newborns looked longer at the walking-hen display than at a non-biological dot
display (Simion et al.) or a rotating rigid dot object (Bardi et al. 2011), and longer at upright
than inverted. They could tell the walking display from its
spatially scrambled version after habituation but showed no spontaneous preference between them,
so the overall arrangement is not what attracts looking. The preference for upright held for the
foot dots alone and vanished when those dots were embedded in a fuller figure. A walker on the
spot was preferred to random motion, but not when both translated across the screen, and a
translating display was preferred to a non-translating one whether it was a walker or random
dots. Onset of motion from rest was the cue that produced a looking preference between two moving
patches (the abstract does not state the direction; it is remembered as favouring the patch that
started by itself); a patch that sped up and then slowed down was preferred to one at constant
speed, while a single speed change produced no preference. Dark-hatched chicks at first exposure
preferred to approach point-light walking displays, whether of a hen or of a cat.

Status. BEFORE-EXPERIENCE as a looking bias; explanation CONTESTED. TOP-DOWN FRAMING FLAGGED: the
source papers describe an inborn detector for animals or "animacy".

Competing explanations at the feature level. (a) A preference for the local trajectories of dots
that accelerate as gravity-bound limbs do (the foot-dot result). (b) A preference for translation
of a dot group across the field (Bidet-Ildei et al.). (c) A preference for onsets and changes of
speed, that is, for change in motion and not only change in position (Di Giorgio et al.). None
requires an animal category; all three are second-order change.

Bears on. Saliency inputs. If one extra saliency term is wanted beyond contrast and motion, the
newborn evidence points to "the motion itself changed" (onset, acceleration then deceleration).

References.
- Simion F, Regolin L, Bulf H (2008). A predisposition for biological motion in the newborn baby.
  Proc Natl Acad Sci USA 105(2):809-813. PMID 18174333. doi:10.1073/pnas.0707021105 [abstract]
- Bardi L, Regolin L, Simion F (2011). Biological motion preference in humans at birth: role of
  dynamic and configural properties. Dev Sci 14(2):353-359. PMID 22213905.
  doi:10.1111/j.1467-7687.2010.00985.x [abstract]
- Bardi L, Regolin L, Simion F (2014). The first time ever I saw your feet: inversion effect in
  newborns' sensitivity to biological motion. Dev Psychol 50(4):986-993. PMID 24099548.
  doi:10.1037/a0034678 [abstract]
- Bidet-Ildei C, Kitromilides E, Orliaguet JP, Pavlova M, Gentaz E (2014). Preference for
  point-light human biological motion in newborns: contribution of translational displacement.
  Dev Psychol 50(1):113-120. PMID 23668800. doi:10.1037/a0032956 [abstract]
- Di Giorgio E, Lunghi M, Simion F, Vallortigara G (2017). Visual cues of motion that trigger
  animacy perception at birth: the case of self-propulsion. Dev Sci 20(4):e12394. PMID 26898995.
  doi:10.1111/desc.12394 [abstract]
- Di Giorgio E, Lunghi M, Vallortigara G, Simion F (2021). Newborns' sensitivity to speed changes
  as a building block for animacy perception. Sci Rep 11:542. PMID 33436701.
  doi:10.1038/s41598-020-79451-3 [abstract]
- Vallortigara G, Regolin L, Marconato F (2005). Visually inexperienced chicks exhibit spontaneous
  preference for biological motion patterns. PLoS Biol 3(7):e208. PMID 15934787.
  doi:10.1371/journal.pbio.0030208 [abstract]

# Part D. Eye movements and attention

## 13. Saccades toward a peripheral onset are present at birth: slow, short, and within a narrow field

What was done. Human infants from birth to 6 months and adults; a 3 or 6 degree flashing light at
15 to 120 degrees to either side of one eye; a location counted as seen if the eyes went toward it
more often than on blank trials (Lewis and Maurer 1992). Human infants within the first 3 days;
time to start a saccade to a peripheral target when the central stimulus went off 500 ms earlier
or stayed on (Farroni et al. 1999). Human infants through the first year, eye and head recorded
(Roucoux, Culee and Roucoux 1983). Infants of 14 to 151 days, infrared eye tracking during free
scanning (Hainline et al. 1984). Two infants with one hemisphere removed (Braddick et al. 1992).
Infants of 1 and 2 months, single peripheral targets (Aslin and Salapatek 1975).

What was found. The field within which a light draws the eyes expands from the centre outward over
the first six months, the nasal side lagging the temporal side. Newborns started the saccade
sooner when the central stimulus had already gone off. A target was reached by a head turn plus a
series of small saccades, more of them for farther targets and fewer with age; one- and
two-month-olds are reported to use several equal-sized saccades that each fall short. Peak
velocity for a given saccade size was adult-like when the infant scanned textured patterns.
Infants lacking the cortex of one hemisphere still turned their eyes to single conspicuous targets
in the affected half-field.

Status. BEFORE-EXPERIENCE for turning gaze toward a peripheral onset. The accuracy of a single
saccade is not present at birth; that it improves with age is established, but the papers read do
not separate maturation from calibration by experience (UNKNOWN).

Bears on. Winner-take-all selection of where to look. The human start has "go toward the strongest
peripheral onset" with a small effective field and a coarse, multi-step approach, and a fixated
stimulus competes with the periphery from the first days.

References.
- Lewis TL, Maurer D (1992). The development of the temporal and nasal visual fields during
  infancy. Vision Res 32(5):903-911. PMID 1604859. doi:10.1016/0042-6989(92)90033-f [abstract]
- Farroni T, Simion F, Umilta C, Dalla Barba B (1999). The gap effect in newborns. Dev Sci
  2(2):174-186. doi:10.1111/1467-7687.00066 [abstract]
- Roucoux A, Culee C, Roucoux M (1983). Development of fixation and pursuit eye movements in human
  infants. Behav Brain Res 10(1):133-139. PMID 6639721. doi:10.1016/0166-4328(83)90159-6
  [abstract]
- Hainline L, Turkel J, Abramov I, Lemerise E, Harris CM (1984). Characteristics of saccades in
  human infants. Vision Res 24(12):1771-1780. PMID 6534000. doi:10.1016/0042-6989(84)90008-7
  [abstract]
- Braddick et al. (1992). Full reference in section 9. [abstract]
- Aslin RN, Salapatek P (1975). Saccadic localization of visual targets by the very young human
  infant. Percept Psychophys 17(3):293-302. doi:10.3758/bf03203214 [secondary: descriptions in
  later papers]

## 14. Inhibition of return is present at birth after an overt gaze shift

What was done. Human newborns; a peripheral cue on one side, then targets on both sides; direction
and latency of the next eye movement (Valenza, Simion and Umilta 1994). Human infants of 3, 4, 6,
12 and 18 months and adults, similar logic (Clohessy et al. 1991).

What was found. Newborns moved their eyes more often and faster to the side that had not been
cued, but only on trials where they had actually looked toward the cue. Clohessy et al. found the
effect developing rapidly between 3 and 6 months "in conjunction with the ability to program eye
movements to specific locations".

Status. BEFORE-EXPERIENCE when the cue produced an eye movement (one laboratory; a follow-up,
Simion et al. 1995, reports that it is stronger in the temporal half-field). CONTESTED as to age,
unless the two results are reconciled as follows.

Dispute and reconciliation. The newborn effect requires an executed gaze shift; the older-infant
studies used cues that young infants often did not or could not saccade to accurately. Read
together: the bias against returning is tied to having made the eye movement, and is there from
the start; a bias after merely attending without moving the eyes appears later (Hood 1993 reports
it at 6 months).

Bears on. Saliency with inhibition of return. This is direct support for treating inhibition of
return as part of the starting endowment, keyed to locations the selector has actually visited.

References.
- Valenza E, Simion F, Umilta C (1994). Inhibition of return in newborn infants. Infant Behav Dev
  17(3):293-302. doi:10.1016/0163-6383(94)90009-4 [secondary: abstract in the authors'
  institutional repository record, relayed by a search tool]
- Simion F, Valenza E, Umilta C, Dalla Barba B (1995). Inhibition of return in newborns is
  temporo-nasal asymmetrical. Infant Behav Dev 18(2):189-194. doi:10.1016/0163-6383(95)90048-9
  [unverified: record only]
- Clohessy AB, Posner MI, Rothbart MK, Vecera SP (1991). The development of inhibition of return in
  early infancy. J Cogn Neurosci 3(4):345-350. PMID 23967814. doi:10.1162/jocn.1991.3.4.345
  [abstract]
- Hood BM (1993). Inhibition of return produced by covert shifts of visual attention in
  6-month-old infants. Infant Behav Dev 16(2):245-254. doi:10.1016/0163-6383(93)80020-9
  [unverified: record only]

## 15. Releasing gaze from a fixated pattern is hard until 3 to 4 months; the number of items held grows from 1 to about 4 over the first year

What was done. Human infants of 2, 3 and 4 months; a central pattern stays on while a target
appears to one side (Johnson, Posner and Rothbart 1991). Infants of 1 and 3 months; one or two
peripheral targets, with or without a persisting central pattern (Atkinson et al. 1992). Infants
of 4 to 13 months; two side-by-side streams of 1 to 6 coloured squares, one stream changing a
colour at each reappearance (Ross-Sheehy, Oakes and Luck 2003).

What was found. Only 4-month-olds easily left the central pattern to look at the new target. One-
month-olds made more wrong-direction eye movements and were slowed when two targets competed,
where 3-month-olds were speeded; a persisting central pattern disrupted both ages and the
1-month-olds significantly more. The youngest
infants in the memory study preferred the changing stream only when it held one square; the oldest
did so with up to 4.

Status. Absent at birth and UNKNOWN as to cause for gaze release (the authors favour cortical
maturation). The capacity of about 4 is not a starting value in humans; it is reached late in the
first year (UNKNOWN as to cause).

Bears on. The capacity limits (about 4 new bindings per tick, about 8 tracked groups). In the
human start the selector holds one item and is captured by it; the adult-like capacity is a
developmental end point, not an initial setting.

References.
- Johnson MH, Posner MI, Rothbart MK (1991). Components of visual orienting in early infancy:
  contingency learning, anticipatory looking, and disengaging. J Cogn Neurosci 3(4):335-344. PMID
  23967813. doi:10.1162/jocn.1991.3.4.335 [abstract]
- Atkinson J, Hood B, Wattam-Bell J, Braddick O (1992). Changes in infants' ability to switch
  visual attention in the first three months of life. Perception 21(5):643-653. PMID 1488267.
  doi:10.1068/p210643 [abstract]
- Ross-Sheehy S, Oakes LM, Luck SJ (2003). The development of visual short-term memory capacity in
  infants. Child Dev 74(6):1807-1822. PMID 14669897. doi:10.1046/j.1467-8624.2003.00639.x
  [abstract]

## 16. Smooth pursuit at birth is brief and slow; steady pursuit comes at about 2 months and pursuit that leads the target at about 5 months

What was done. Human newborns, direct-current electro-oculography, a single moving target
(Kremenitzer et al. 1979). 97 infants from 1 day to 16 weeks, infrared recording, a 9.4 degree
striped square moving at 7.5 degrees per second (Lengyel et al. 1998). 10 infants of 7 to 11
weeks, a 2 degree target at 3, 6 or 12 degrees per second (Shea and Aslin 1990). Infants of 1 to 4
months, small spots at 4 to 32 degrees per second (Phillips et al. 1997). Infants at 2, 3 and 5
months tracking a target oscillating at 0.2 or 0.4 Hz with a smooth or an abruptly reversing
trajectory (von Hofsten and Rosander 1997).

What was found. Every alert newborn produced some smooth pursuit, for less than 15 percent of
viewing time; its speed rose with target speed up to 19 degrees per second and none occurred above
32. With a large striped target, smooth segments in the first two weeks reached 7.9 degrees per
second and lasted up to 3.2 seconds, and segment speed and duration did not then increase over 16
weeks, only the share of time spent tracking (39 to 61.5 percent). With small targets pursuit is
mostly saccadic until the end of the second month; at 7 to 11 weeks gain was 0.50 at 3 degrees per
second and 0.11 at 12, so eye speed was about the same whatever the target speed ("slow and
uncalibrated to the velocity of the target"). Gain rises until about 3 months. At 2 to 3 months
the eye lagged a smoothly oscillating target slightly and an abruptly reversing one a lot; at 5
months it led the smooth one.

Status. BEFORE-EXPERIENCE for short, slow smooth following of a large target. Matching eye speed
to target speed is absent at birth and develops by 3 to 4 months (UNKNOWN whether by maturation or
calibration). Leading a regular trajectory is LEARNED in the sense that it reflects the trajectory
just seen: it works for the regular motion and fails for the abrupt reversal.

Dispute. How early small-target pursuit is usable. Shea and Aslin describe it as almost entirely
saccadic until the end of the second month; Phillips et al. found a mixture of smooth pursuit and
saccades already at 1 month for spots moving at 8 to 32 degrees per second.

Bears on. Tracking that links a feature group across ticks, and prediction of the next-tick
change. The human start can hold a slow large patch on the fovea reactively; predicting where it
will be next is not there until months of tracking experience have accumulated.

References.
- Kremenitzer et al. (1979). Full reference in section 9. [abstract]
- Lengyel D, Weinacht S, Charlier J, Gottlob I (1998). The development of visual pursuit during
  the first months of life. Graefes Arch Clin Exp Ophthalmol 236(6):440-444. PMID 9646089.
  doi:10.1007/s004170050103 [abstract]
- Shea SL, Aslin RN (1990). Oculomotor responses to step-ramp targets by young human infants.
  Vision Res 30(7):1077-1092. PMID 2392836. doi:10.1016/0042-6989(90)90116-3 [abstract]
- Phillips JO, Finocchio DV, Ong L, Fuchs AF (1997). Smooth pursuit in 1- to 4-month-old human
  infants. Vision Res 37(21):3009-3020. PMID 9425516. doi:10.1016/s0042-6989(97)00107-7 [abstract]
- von Hofsten C, Rosander K (1997). Development of smooth pursuit tracking in young infants.
  Vision Res 37(13):1799-1810. PMID 9274766. doi:10.1016/s0042-6989(96)00332-x [abstract]
- von Hofsten C, Rosander K (1996). The development of gaze control and predictive tracking in
  young infants. Vision Res 36(1):81-96. PMID 8746245. doi:10.1016/0042-6989(95)00054-4 [abstract]

## 17. The vestibulo-ocular reflex works at birth with a gain near 1 and without vision; vision later modulates it and recalibrates it for life

What was done. 20 healthy human newborns rotated sinusoidally and with velocity steps (Weissman,
DiScenna and Leigh 1989). Infants of 1 to 4 months and adults rotated in total darkness, or
viewing a stationary spot or a full striped field (Finocchio, Preston and Fuchs 1991). Infants of
2 and 3 months and an adult (Goodkin 1980). Infants followed from 3 to 18 weeks, seated inside a
striped drum, with chair and drum oscillated separately or together (Rosander and von Hofsten
2000). 276 infants tested from birth to 24 months with rotation and caloric stimulation (Eviatar
and Eviatar 1979). Four adult humans wearing left-right reversing prisms for 2 to 27 days (Gonshor
and Melvill Jones 1976).

What was found. Newborns produced compensatory eye movements to rotation, with few fast resetting
phases and a large phase lead at low frequencies; the nystagmus evoked by a velocity step lasted 10
seconds at birth and 15 at 2 months. In darkness the gain (eye speed over head speed) was 1.03 in
1- to 4-month-olds and 0.59 in adults, and did not change over the first four months; visual
targets raised the adult gain to 1.0 and had no effect on the infants'. Visual enhancement and
visual suppression of the reflex were present at 3 months and absent at 2 months in one study; a
second found substantial suppression already at 3 weeks. Vestibular control of smooth gaze
adjustment worked earlier than visual control, which improved sharply at 2 months. In adults, one
week of reversed vision cut the gain measured in darkness to about 25 percent of normal, and it
recovered after the prisms were removed.

Status. BEFORE-EXPERIENCE for the reflex itself (it runs in darkness, driven by the inner ear).
CONTINUOUSLY-CALIBRATED for its gain, by the visual slip that remains when the reflex is wrong.

Dispute. When visual modulation of the reflex begins: 3 weeks (Rosander and von Hofsten) versus
between 2 and 3 months (Goodkin; Finocchio et al. found no visual effect up to 4 months).

Bears on. The copy of the action just taken. The nearest human counterpart to an innate use of a
self-motion signal is this reflex: a non-visual measurement of head rotation directly cancels the
image shift it would cause, at full gain from birth, and vision's role is to trim the gain. It is
a measured signal of the movement, not a copy of the motor command.

References.
- Weissman BM, DiScenna AO, Leigh RJ (1989). Maturation of the vestibulo-ocular reflex in normal
  infants during the first 2 months of life. Neurology 39(4):534-538. PMID 2927678.
  doi:10.1212/wnl.39.4.534 [abstract]
- Finocchio DV, Preston KL, Fuchs AF (1991). Infant eye movements: quantification of the
  vestibulo-ocular reflex and visual-vestibular interactions. Vision Res 31(10):1717-1730. PMID
  1767493. doi:10.1016/0042-6989(91)90022-w [abstract]
- Goodkin F (1980). The development of mature patterns of head-eye coordination in the human
  infant. Early Hum Dev 4(4):373-386. PMID 7460802. doi:10.1016/0378-3782(80)90042-0 [abstract]
- Rosander K, von Hofsten C (2000). Visual-vestibular interaction in early infancy. Exp Brain Res
  133(3):321-333. PMID 10958522. doi:10.1007/s002210000413 [abstract]
- Eviatar L, Eviatar A (1979). The normal nystagmic response of infants to caloric and perrotatory
  stimulation. Laryngoscope 89(7 Pt 1):1036-1045. PMID 449546 [abstract]
- Gonshor A, Melvill Jones G (1976). Extreme vestibulo-ocular adaptation induced by prolonged
  optical reversal of vision. J Physiol 256(2):381-414. PMID 16992508.
  doi:10.1113/jphysiol.1976.sp011330 [abstract]

## 18. The two eyes are roughly aligned at birth; accurate convergence and focusing come at 6 weeks to 4 months

What was done. Human newborns, corneal-reflection photography with targets at different distances
(Slater and Findlay 1975). 631 infants of 17 to 120 days, photographic measurement of vergence to
targets at 25 to 200 cm (Hainline and Riddell 1995). Infants of 2 to 21 weeks: alignment by
corneal light reflex, convergence to an approaching lit toy, and preference for fusible over
rivalrous gratings (Thorn et al. 1994). Infants from birth to 4 months, dynamic retinoscopy
(Haynes, White and Held 1965; Banks 1980).

What was found. Newborns are reported to fixate with both eyes at more than one distance, some
without converging. Most infants were aligned in the first month, the rest slightly diverged; none
converged accurately before 6 weeks; full convergence came at 13.7 weeks (SD 3.2), closely tied in
individual infants to the onset of binocular fusion at 12.8 weeks (SD 3.3). In the large sample
many of the youngest already aligned well, with the greatest variability at the youngest ages.
The alert newborn was reported to focus only at one distance (median 19 cm), reaching adult-like
focusing by the fourth month; a later study found better focusing at 1 to 3 months than that.

Status. BEFORE-EXPERIENCE for rough alignment. Accurate convergence and focusing are absent at
birth and emerge at 6 weeks to 4 months (UNKNOWN as to cause; convergence is tightly coupled to the
onset of binocular fusion, section 22).

Dispute. Haynes et al. (fixed focus at birth) versus Banks (better than that at 1 month).

Bears on. Depth from two views and from focus: neither is a usable distance channel at the start.

References.
- Slater AM, Findlay JM (1975). Binocular fixation in the newborn baby. J Exp Child Psychol
  20(2):248-273. PMID 1194845. doi:10.1016/0022-0965(75)90102-2 [secondary: abstract of the first
  author's 1974 doctoral thesis, which contains the study, and later reviews]
- Hainline L, Riddell PM (1995). Binocular alignment and vergence in early infancy. Vision Res
  35(23-24):3229-3236. PMID 8560794. doi:10.1016/0042-6989(95)00074-o [abstract]
- Thorn F, Gwiazda J, Cruz AA, Bauer JA, Held R (1994). The development of eye alignment,
  convergence, and sensory binocularity in young infants. Invest Ophthalmol Vis Sci 35(2):544-553.
  PMID 8113005 [abstract]
- Haynes H, White BL, Held R (1965). Visual accommodation in human infants. Science
  148(3669):528-530. PMID 14263778. doi:10.1126/science.148.3669.528 [abstract]
- Banks MS (1980). The development of visual accommodation during early infancy. Child Dev
  51(3):646-666. PMID 7418504 [abstract]

## 19. Saccade targets are coded on the retina first; body-centred coding appears between 4 and 7 months

What was done. Human infants of 4 to 6 months (Gilmore and Johnson 1997a) and of 3 and 7 months
(1997b); the double-step saccade task, in which two targets flash in sequence so that the retinal
position of the second target is wrong once the first eye movement has been made.

What was found. Seven-month-olds, like adults, aimed the second saccade at the target's true
position, taking their own first eye movement into account. Three- and four-month-olds tended to
aim at the second target's retinal position, ignoring the displacement their own first saccade
had caused. The authors conclude that body-centred representations "are not present from birth
but emerge, probably through experience, over the first few months of life".

Status. LEARNED (or at least absent before 4 months): combining "where it was on the sensor" with
"how I have just moved the sensor" is not a starting capability.

Dispute. None found; two studies from one group.

Bears on. The "location relative to the agent" of every feature group, and the action copy. In the
human start location is relative to the current direction of gaze, and the correction for the
agent's own last movement is acquired. An egocentric stage that updates stored locations by the
action just taken is implementing something infants take months to acquire.

References.
- Gilmore RO, Johnson MH (1997a). Egocentric action in early infancy: spatial frames of reference
  for saccades. Psychol Sci 8(3):224-230. doi:10.1111/j.1467-9280.1997.tb00416.x [abstract]
- Gilmore RO, Johnson MH (1997b). Body-centered representations for visually-guided action emerge
  during early infancy. Cognition 65(1):B1-B9. PMID 9455172. doi:10.1016/s0010-0277(97)00038-3
  [abstract]

## 20. Looking ahead to where the next event will be: not shown before 2 months, and trainable in 2 minutes at 4 months

What was done. Human infants of 2 and 3 months watching pictures that alternated left and right or
followed an asymmetric sequence (Canfield and Haith 1991); 3.5-month-olds watching alternating versus
irregular sequences (Haith, Hazan and Goodman 1988). Infants of 4 and 6 months, eye tracking of a
ball passing behind an occluder, with or without 2 minutes of prior exposure to the unoccluded
path (Johnson, Amso and Slemmer 2003).

What was found. Two-month-olds formed an expectation for simple left-right alternation within 2
minutes (faster reactions and anticipatory fixations); asymmetric sequences were anticipated only
at 3 months. Four-month-olds who had first watched the unoccluded path for 2 minutes made reliably more
anticipatory eye movements to where the ball would reappear than those who had not, and the gain
carried over to a path of another orientation; 6-month-olds needed no training.

Status. LEARNED, quickly, from the regularities just seen. No study read shows it in newborns.

Bears on. Prediction of the next-tick change, and learned transforms. The human evidence is of
rapid acquisition from a handful of repetitions, not of a built-in expectation that a moving patch
continues behind a cover.

References.
- Canfield RL, Haith MM (1991). Young infants' visual expectations for symmetric and asymmetric
  stimulus sequences. Dev Psychol 27(2):198-208. doi:10.1037/0012-1649.27.2.198 [abstract]
- Haith MM, Hazan C, Goodman GS (1988). Expectation and anticipation of dynamic visual events by
  3.5-month-old babies. Child Dev 59(2):467-479. PMID 3359865 [abstract]
- Johnson SP, Amso D, Slemmer JA (2003). Development of object concepts in infancy: evidence for
  early learning in an eye-tracking paradigm. Proc Natl Acad Sci USA 100(18):10568-10573.
  doi:10.1073/pnas.1630655100 [abstract]. TOP-DOWN FRAMING FLAGGED (the paper speaks of object
  concepts; the result is anticipatory eye movements along a seen path).

## 21. Newborn scanning is sparse and favours the outer contour; fixation of a face-sized pattern rises sharply between 5 and 7 weeks

What was done. Human infants of 3 to 5, 7 and 9 to 11 weeks, corneal-reflection recording while
looking at an adult's face that was still, moving or talking (Haith, Bergman and Moore 1977).
Human newborns, recognition of one face-pattern from its inner or outer parts (Turati et al.
2006). Earlier newborn recordings with triangles and single edges (Salapatek and Kessen 1966;
Kessen, Salapatek and Haith 1972) and a habituation study of inner versus outer elements at 1 and
4 months (Milewski 1976).

What was found. Fixations on the face rose dramatically between 5 and 7 weeks in every condition,
and talking intensified scanning of the eye region in the two older groups. Newborns could
recognise a pattern from either its inner or its outer part, with an advantage for the outer part.
The earlier studies are remembered (not re-read) as showing newborn fixations clustered on a
single vertex or edge, and one-month-olds failing to notice a change to an inner element
surrounded by a frame.

Status. BEFORE-EXPERIENCE for fixation drawn to a strong contour. Systematic sampling of several
parts of a pattern develops after the first month (UNKNOWN as to cause).

Bears on. How many feature groups one fixation's worth of extraction yields at the start: few,
and biased to the outer boundary of a region.

References.
- Haith MM, Bergman T, Moore MJ (1977). Eye contact and face scanning in early infancy. Science
  198(4319):853-855. PMID 918670. doi:10.1126/science.918670 [abstract]
- Turati C, Macchi Cassia V, Simion F, Leo I (2006). Newborns' face recognition: role of inner and
  outer facial features. Child Dev 77(2):297-311. PMID 16611173.
  doi:10.1111/j.1467-8624.2006.00871.x [abstract]
- Salapatek P, Kessen W (1966). Visual scanning of triangles by the human newborn. J Exp Child
  Psychol 3(2):155-167. PMID 5939107. doi:10.1016/0022-0965(66)90090-7 [unverified: record only]
- Kessen W, Salapatek P, Haith M (1972). The visual response of the human newborn to linear
  contour. J Exp Child Psychol 13(1):9-20. PMID 5059962. doi:10.1016/0022-0965(72)90003-3
  [unverified: record only]
- Milewski AE (1976). Infants' discrimination of internal and external pattern elements. J Exp
  Child Psychol 22(2):229-246. PMID 993710. doi:10.1016/0022-0965(76)90004-7 [unverified: record
  only]

# Part E. Depth, constancies and occlusion

## 22. Depth from the difference between the two eyes' images is absent at birth and appears at 3 to 4 months

What was done. Human infants shown stereograms in a two-choice preference procedure (Held, Birch
and Gwiazda 1980); a contour visible only by combining the two eyes, moved left or right to draw
looking (Fox et al. 1980); evoked potentials to the onset of matching between the two eyes' random
dots (Braddick et al. 1980; Petrig et al. 1981); 149 full-term infants tested by both looking and
evoked potentials (Birch and Petrig 1996). Preterm versus full-term infants: evoked potentials to
binocular matching (Jando et al. 2012); biweekly behavioural tests of alignment, convergence and
fusion (Weinacht et al. 1999). Newborns habituated through one eye and tested through the other
(Slater, Morison and Rose 1983, section 7).

What was found. Stereopsis was first demonstrable at a mean of 16 weeks and reached 1 minute of arc
by 21 weeks; with the moving-contour method it emerged between 3.5 and 6 months; the evoked
response to binocular matching was present in general by 3 months, in some infants earlier, and
stereoscopic evoked responses began at 10 to 19 weeks. Few infants showed fusion or stereopsis at
2 to 3 months and most did by 5 months. Newborns do show some interaction between the eyes, since
habituation transfers from one eye to the other. In Jando et al. the binocular response began at
about the same time after birth in preterm (4.07 months) and full-term (3.78 months) infants, so
the preterm infants were younger from conception: the onset is set by weeks of visual experience,
while the speed of the basic visual pathway (latency of the response to a reversing pattern)
followed age from conception. In Weinacht et al. alignment, convergence and behavioural fusion
began at the same age from conception in both groups (fusion at 48 weeks in each), which says the
opposite.

Status. Absent at birth. NEEDS-EARLY-EXPERIENCE on the evoked-potential evidence; CONTESTED,
because the behavioural preterm study found a purely maturational timetable.

Bears on. Distance as a channel. The human start has no distance signal from two views; it appears
after weeks of binocular input. A robot's depth sensor supplies from the first tick something the
human system has to build.

References.
- Held R, Birch E, Gwiazda J (1980). Stereoacuity of human infants. Proc Natl Acad Sci USA
  77(9):5572-5574. PMID 6933571. doi:10.1073/pnas.77.9.5572 [abstract]
- Fox R, Aslin RN, Shea SL, Dumais ST (1980). Stereopsis in human infants. Science
  207(4428):323-324. PMID 7350666. doi:10.1126/science.7350666 [abstract]
- Braddick O, Atkinson J, Julesz B, Kropfl W, Bodis-Wollner I, Raab E (1980). Cortical binocularity
  in infants. Nature 288(5789):363-365. PMID 7432532. doi:10.1038/288363a0 [abstract]
- Petrig B, Julesz B, Kropfl W, Baumgartner G, Anliker M (1981). Development of stereopsis and
  cortical binocularity in human infants: electrophysiological evidence. Science
  213(4514):1402-1405. doi:10.1126/science.7268443 [abstract]
- Birch E, Petrig B (1996). FPL and VEP measures of fusion, stereopsis and stereoacuity in normal
  infants. Vision Res 36(9):1321-1327. PMID 8711910. doi:10.1016/0042-6989(95)00183-2 [abstract]
- Jando G, Miko-Barath E, Marko K, Hollody K, Torok B, Kovacs I (2012). Early-onset binocularity in
  preterm infants reveals experience-dependent visual development in humans. Proc Natl Acad Sci
  USA 109(27):11049-11052. PMID 22711824. doi:10.1073/pnas.1203096109 [abstract]
- Weinacht et al. (1999). Full reference in section 1. [abstract]

## 23. After seeing one object at several distances, newborns look longer at an object of a different real size

What was done. Human newborns. Experiment 1: looking preference between pairs of objects differing
in real size and viewing distance. Experiment 2: familiarisation with one object shown at several
distances (so its retinal size varied), then a choice between that object and one of a different
real size (Slater, Mattock and Brown 1990). Human 4-month-olds habituated to a 6 cm disc at 18 cm
or a 10 cm disc at 50 cm, then shown both discs side by side at 30 cm (Granrud 2006).

What was found. Spontaneous preference followed retinal size alone. After familiarisation across
distances, newborns "strongly preferred" the object of different real size. At 4 months infants
looked longer at the disc whose physical size was new even though its retinal size was familiar.

Status. BEFORE-EXPERIENCE, on thin evidence: one journal article plus one conference abstract
(Granrud 1987) that the article says it confirms. No later independent newborn replication was
found in this search, and no published failure to replicate was found either.

Caution (this note's own, not a published dispute). The result needs a distance signal, yet
accurate convergence, flexible focusing and stereopsis are all absent in the first weeks (sections
18 and 22). The abstract does not say which information the newborns used. Until that is known,
the feature-level statement is only: exposure to one object at varied distances makes a
different-sized object look new.

Bears on. Whether the size channel of a feature group should be corrected by distance from the
start. The human evidence is too thin to require it; it is compatible with size-by-distance
regularities being picked up within one session of varied exposure.

References.
- Slater A, Mattock A, Brown E (1990). Size constancy at birth: newborn infants' responses to
  retinal and real size. J Exp Child Psychol 49(2):314-322. PMID 2332727.
  doi:10.1016/0022-0965(90)90061-c [abstract]
- Granrud CE (2006). Size constancy in infants: 4-month-olds' responses to physical versus retinal
  image size. J Exp Psychol Hum Percept Perform 32(6):1398-1404. PMID 17154780.
  doi:10.1037/0096-1523.32.6.1398 [abstract]
- Granrud CE (1987). Size constancy in newborn human infants. Invest Ophthalmol Vis Sci 28
  (supplement):5. [unverified: conference abstract, no record retrieved; cited in Slater et al.]

## 24. After seeing one shape at several slants, newborns look longer at a different shape

What was done. Human newborns. Experiment 1: preference between a square and trapezia as slant
changed. Experiment 2: familiarisation with one shape at several slants, then a choice between
that shape at a new slant and a different shape (Slater and Morison 1985). Twelve-week-olds
habituated to a shape at varying slants (Caron, Caron and Carlson 1979).

What was found. Changes of slant altered spontaneous looking, so they were detected. After
familiarisation across slants newborns "strongly preferred" the different shape over the familiar
shape at a new slant. At 12 weeks recovery was far greater to a different shape than to the same
shape at a new slant.

Status. BEFORE-EXPERIENCE on a single newborn study; the same caution as in section 23 applies
(slant must be registered somehow, and the information used is not identified in the abstract).

Bears on. Whether a region's outline must be normalised for viewing angle at the start. Note that
in both constancy experiments the invariance appeared only after the irrelevant dimension had
been varied during familiarisation, the same pattern as for angle in section 6.

References.
- Slater A, Morison V (1985). Shape constancy and slant perception at birth. Perception
  14(3):337-344. PMID 4088795. doi:10.1068/p140337 [abstract]
- Caron AJ, Caron RF, Carlson VR (1979). Infant perception of the invariant shape of objects
  varying in slant. Child Dev 50(3):716-721. PMID 498848 [abstract]

## 25. Other depth information arrives in sequence: motion parallax by 4 months, pictorial depth by 5 to 7 months, wariness of a drop only after self-locomotion

What was done. 11 human infants followed from 8 to 29 weeks, viewing with one eye a translating
random-dot display whose internal motion specifies a corrugated surface (Nawrot, Mayo and Nawrot
2009). Infants of 20 to 30 weeks reaching toward a photograph of a slanted window (Yonas, Cleaves
and Pettersen 1978); a review and meta-analysis of looking studies (Kavsek, Yonas and Granrud
2012). Infants younger than crawling age placed on the deep or shallow side of a glass-covered
drop, heart rate recorded (Campos, Langer and Krowitz 1970); four studies relating crawling
experience to avoidance of the drop (Campos, Bertenthal and Kermoian 1992).

What was found. Sensitivity to depth from motion parallax by 16 weeks. Reaching to the pictorially
nearer side at 26 to 30 weeks but not at 20 to 22 weeks; looking studies at 3 to 5 months may
reflect two-dimensional differences, with clear pictorial depth from about 6 months. Infants not
yet crawling showed heart-rate slowing on the deep side (they discriminated it) with less distress
than on the shallow side; wariness of the drop followed the duration of locomotor experience, not
age, and could be produced by experience in a walker.

Status. Absent at birth. Parallax and pictorial depth: UNKNOWN as to cause. Wariness of a drop:
LEARNED through self-produced locomotion.

Animal note. The original visual-cliff reports that newly mobile chicks, kids and lambs avoid the
deep side are well known but could not be read here (no abstract available), so they are not used.

Bears on. Relation channels that involve distance, and the role of the agent's own movement: the
value attached to a visible drop is acquired from moving oneself, not given.

References.
- Nawrot E, Mayo SL, Nawrot M (2009). The development of depth perception from motion parallax in
  infancy. Atten Percept Psychophys 71(1):194-199. PMID 19304609. doi:10.3758/APP.71.1.194
  [abstract]
- Yonas A, Cleaves WT, Pettersen L (1978). Development of sensitivity to pictorial depth. Science
  200(4337):77-79. PMID 635576. doi:10.1126/science.635576 [abstract]
- Kavsek M, Yonas A, Granrud CE (2012). Infants' sensitivity to pictorial depth cues: a review and
  meta-analysis of looking studies. Infant Behav Dev 35(1):109-128. PMID 21893347.
  doi:10.1016/j.infbeh.2011.08.003 [abstract]
- Campos JJ, Langer A, Krowitz A (1970). Cardiac responses on the visual cliff in prelocomotor
  human infants. Science 170(3954):196-197. PMID 5456616. doi:10.1126/science.170.3954.196
  [abstract]
- Campos JJ, Bertenthal BI, Kermoian R (1992). Early experience and emotional development: the
  emergence of wariness of heights. Psychol Sci 3(1):61-64.
  doi:10.1111/j.1467-9280.1992.tb00259.x [abstract]

## 26. Two co-moving patches on either side of an occluder: newborns treat them as two pieces under smooth motion; as one piece only under special display conditions

TOP-DOWN FRAMING FLAGGED: this literature is usually written as "perception of object unity" and
was introduced as evidence for innate knowledge of objects. Only the looking results are used.

What was done. The standard display is a rod whose centre is hidden by a box; the two visible ends
move together sideways. After habituation the box is removed and the infant sees either one
complete rod or two rod pieces with a gap; longer looking is taken as "this is new". Human
4-month-olds (Kellman and Spelke 1983). Human newborns with the same logic (Slater et al. 1990),
and with displays enriched by several further cues to completeness, including more visible rod and
three-dimensional depth information (Slater et al. 1994, 1996). Human 2-month-olds with a narrower
box or gaps in it (Johnson and Aslin 1995). Human newborns, mean age 72 hours, with the rod ends
jumping between two positions every 500 ms on a black untextured background instead of moving
smoothly (Valenza et al. 2006). Human newborns with
an occluder defined only by illusory contours, a control without it, and a standard real occluder
(Valenza and Bulf 2011). 20 infants of 58 to 97 days tested on completion, scanning, pursuit and
direction discrimination (Johnson et al. 2008); 22 three-month-olds on completion and visual
search (Amso and Johnson 2006); 3-month-olds with eye tracking during the completion task
(Johnson, Slemmer and Amso 2004). Domestic chicks reared with a red triangle and tested on day 3
with complete, partly occluded and fragmented versions (Regolin and Vallortigara 1995).

What was found. Four-month-olds looked longer at the two pieces (the complete rod was "familiar").
Newborns consistently looked longer at the complete rod, the opposite pattern, including with the
enriched displays: they had registered two separate visible pieces. Two-month-olds showed no
preference with the standard display and the 4-month pattern when more of the rod was visible.
With jumping instead of smooth displacement, newborns looked longer at the two pieces, and Valenza
and Bulf report the same for their illusory and real occluder displays but not when the occluder
was absent. At about 2.5 months, which infants showed the 4-month pattern was strongly related to
their scanning patterns and not to how well they discriminated motion direction, nor to age. At 3
months the infants who showed it scanned more around the visible rod ends and across the range of
the rod's motion, and searched more efficiently for a target among distractors. Chicks chose the
complete or partly occluded triangle over separated fragments, and chicks reared with a partly
occluded triangle chose a complete one over a fragmented one.

Status. CONTESTED at birth. Under ordinary smooth motion: absent at birth, emerging between 2 and
4 months in step with scanning behaviour, which points to LEARNED from the infant's own looking.

Dispute. Valenza and colleagues conclude that completion "is operative from birth, given the right
conditions", the earlier failures being a failure to register smooth motion. Johnson and
colleagues reply that newborns do detect smooth motion, that there is no evidence newborns see
jumping displacement as one thing moving, and that completion in older infants depends on a
textured background, which the jumping displays lacked. The chick result shows completion without
experience of that particular shape being occluded, in a species that walks on day 1.

Bears on. Tracking, and when two feature groups should share one track. The conservative reading
of the human data is that the start is "what is visible is what there is": two regions, two
tracks, even when they move in step. Linking co-moving regions across a gap is acquired, and the
acquisition depends on the learner's own sampling of both regions and the path between them.

References.
- Kellman PJ, Spelke ES (1983). Perception of partly occluded objects in infancy. Cogn Psychol
  15(4):483-524. PMID 6641127. doi:10.1016/0010-0285(83)90017-8 [secondary: described in the full
  texts of Johnson et al. 2008 and Johnson 2010]
- Slater A, Morison V, Somers M, Mattock A, Brown E, Taylor D (1990). Newborn and older infants'
  perception of partly occluded objects. Infant Behav Dev 13(1):33-49.
  doi:10.1016/0163-6383(90)90004-r [secondary: same two full texts]
- Slater A, Johnson SP, Brown E, Badenoch M (1996). Newborn infant's perception of partly occluded
  objects. Infant Behav Dev 19(1):145-148. doi:10.1016/s0163-6383(96)90052-1 [secondary: same two
  full texts and the paper's summary relayed by a search tool]
- Slater A, Johnson SP, Kellman PJ, Spelke ES (1994). The role of three-dimensional depth cues in
  infants' perception of partly occluded objects. Early Dev Parent 3:187-191. [unverified: citation
  from memory; its summary, relayed by a search tool, says newborns failed to fill in the hidden
  part despite adequate three-dimensional depth information]
- Johnson SP, Aslin RN (1995). Perception of object unity in 2-month-old infants. Dev Psychol
  31(5):739-745. doi:10.1037/0012-1649.31.5.739 [secondary: Johnson 2010 full text]
- Valenza E, Leo I, Gava L, Simion F (2006). Perceptual completion in newborn human infants. Child
  Dev 77(6):1810-1821. PMID 17107462. doi:10.1111/j.1467-8624.2006.00975.x [abstract; display
  details from the Johnson et al. 2008 full text]
- Valenza E, Bulf H (2011). Early development of object unity: evidence for perceptual completion
  in newborns. Dev Sci 14(4):799-808. PMID 21676099. doi:10.1111/j.1467-7687.2010.01026.x
  [abstract]
- Johnson SP, Davidow J, Hall-Haro C, Frank MC (2008). Development of perceptual completion
  originates in information acquisition. Dev Psychol 44(5):1214-1224. PMID 18793055.
  doi:10.1037/a0013215 [fulltext]
- Johnson SP (2010). How infants learn about the visual world. Cogn Sci 34(7):1158-1184. PMID
  21116440. doi:10.1111/j.1551-6709.2010.01127.x [fulltext; review, used only for its descriptions
  of the experiments above]
- Amso D, Johnson SP (2006). Learning by selection: visual search and object perception in young
  infants. Dev Psychol 42(6):1236-1245. PMID 17087555. doi:10.1037/0012-1649.42.6.1236 [abstract]
- Johnson SP, Slemmer JA, Amso D (2004). Where infants look determines how they see: eye movements
  and object perception performance in 3-month-olds. Infancy 6(2):185-201. PMID 33430533.
  doi:10.1207/s15327078in0602_3 [abstract]
- Regolin L, Vallortigara G (1995). Perception of partly occluded objects by young chicks. Percept
  Psychophys 57(7):971-976. PMID 8532500. doi:10.3758/bf03205456 [abstract]

## 27. A region defined only by its motion is segmented at birth; a region defined by static illusory contours is not

What was done. Human newborns; preference for a figure bounded by illusory contours when the
inducing elements were static or displaced in jumps; and habituation to a shape that had the same
random texture as its background and was visible only through its displacement, followed by a
test with luminance-defined shapes (Valenza and Bulf 2007). Human newborns in ten experiments on
element discrimination and grouping (Farroni et al. 2000). Human newborns habituated to a shape
while it moved or stood still and tested in the other state (Slater et al. 1985, section 8).

What was found. Newborns preferred the illusory figure only in the moving condition. After
habituation to the motion-defined shape they showed a novelty preference between the familiar and
a new shape now drawn by luminance. Newborns distinguished the elements of a pattern and grouped
them into a whole. A shape learned while translating was recognised when stationary and the
reverse; this did not hold between rotating and stationary.

Status. BEFORE-EXPERIENCE (one laboratory each) for carving out a region by common displacement and
for recognising its outline when later defined by luminance.

Bears on. Per-tick extraction of connected regions. The human start can form a region from
"these points changed together" as well as from "these points share a value", and treats the two
as the same region.

References.
- Valenza E, Bulf H (2007). The role of kinetic information in newborns' perception of illusory
  contours. Dev Sci 10(4):492-501. PMID 17552938. doi:10.1111/j.1467-7687.2007.00602.x [abstract]
- Farroni et al. (2000). Full reference in section 4. [abstract]
- Slater et al. (1985). Full reference in section 8. [abstract]

## 28. By 16 weeks, image displacement caused by the infant's own movement is treated differently from displacement caused by the thing moving

TOP-DOWN FRAMING FLAGGED (the paper is about object perception; the result is about looking).

What was done. Human 16-week-olds who were either kept still or moved around the display, viewing
displays that were stationary, moving, or moving so as to stay fixed relative to the moving
infant; looking time and the rod-and-box completion test (Kellman, Gleitman and Spelke 1987).

What was found. When only the infant moved, attention was as low as for a stationary infant
viewing a stationary display. When the display really moved but kept a constant position relative
to the moving infant (no displacement in the image), attention was high, as for moving displays.
Completion across the occluder followed real motion of the rod, not image displacement as such.

Status. Present at 16 weeks; not tested at birth, so UNKNOWN before then. The newborn pieces that
could support it are the vestibular signal (section 17) and the flow-to-posture coupling
(section 10).

Bears on. Separating change caused by the agent's own action from change in the world, which is
the central new problem of an egocentric view. Human infants have this by 4 months; nothing read
shows it at birth.

References.
- Kellman PJ, Gleitman H, Spelke ES (1987). Object and observer motion in the perception of
  objects by infants. J Exp Psychol Hum Percept Perform 13(4):586-593. PMID 2965750.
  doi:10.1037//0096-1523.13.4.586 [abstract]

# Part F. Face-like configurations

## 29. Newborns look more at, and follow farther, a bounded region with more dark blobs in its upper half

TOP-DOWN FRAMING FLAGGED: the original account (Morton and Johnson 1991) posits inborn information
about the structure of faces. Only the looking and following results are used.

What was done. 40 human newborns, median age 9 minutes; moving patterns were presented and the
turning of eyes and head to follow each was measured, for a schematic face, two scrambled versions
and a blank (Goren, Sarty and Wu 1975); replications in the first hour and tracking over
five months (Johnson et al. 1991); 35 newborns of 1 to 3 days with the same following measure and
with habituation (Easterbrook et al. 1999). Newborn looking preferences between pairs of patterns
that separate "more elements in the upper half" from "arranged as eyes and mouth" (Valenza et al.
1996; Simion et al. 2002; Turati et al. 2002; Macchi Cassia, Turati and Simion 2004 with
photographs; Macchi Cassia et al. 2008), that reverse contrast polarity (Farroni et al. 2005),
that are shown to one eye in the temporal or nasal half-field (Simion et al. 1998), or that follow
a standardised card procedure at birth, 6 and 12 weeks (Mondloch et al. 1999). Newborns of 1 to 4
days, EEG to patterns flickering in and out at 0.8 Hz (Buiatti et al. 2019). 39 human fetuses in
the third trimester, head turns toward three light dots projected through the uterine wall in an
upright or inverted triangle (Reid et al. 2017). Monkeys reared for 6 to 24 months without seeing
any face (Sugita 2008); monkeys raised without exposure to faces, with gaze tracking and brain
imaging (Arcaro et al. 2017). Chicks of 2 days that had never seen a face (Rosa-Salva, Regolin and
Vallortigara 2010).

What was found. At 9 minutes newborns followed the face-like arrangement farther than scrambled
versions or a blank, and this was replicated in the first hour; preferential following declined
during the second month. Easterbrook et al. did not replicate it: newborns followed any patterned
card farther than a blank but the face-like arrangement no farther than the scrambled one, though
they could tell the two apart after habituation. In looking-preference tests newborns preferred
whichever pattern had more elements in its upper half, whether or not it was face-like; preferred
a non-face pattern placed high over a face-like pattern placed low; showed no preference for a
face-like pattern over a non-face pattern matched for upper-half elements; and with photographs
preferred the top-heavy version even when it was scrambled. A second property, "congruency"
(remembered as agreement between the shape of the outline and the placement of the inner
elements; the abstract does not define it), produced a preference as strong as face-likeness, and
the two added. The preference appeared only with dark elements on a lighter
ground. With one eye, it appeared only for the temporal half-field. Upright three-blob patterns
gave a larger EEG response than inverted ones at 1 to 4 days. Fetuses were reported to turn more
toward the upright triangle of dots; a published critique identified three substantial problems
with the method and analysis. Face-deprived monkeys in one study preferred faces in photographs
before ever seeing one; in the other they did not look preferentially at faces and did not develop
face-selective cortical regions, while their retinotopic maps were normal. Face-naive chicks
preferred face-like patterns even when top-heaviness was controlled or opposed, and showed no
top-heavy bias.

Status. BEFORE-EXPERIENCE for a looking and following bias present minutes after birth. What it is
tuned to is CONTESTED.

Competing explanations, all at the feature level. (a) Top-heaviness: more contrast elements in the
upper half of a bounded region, possibly because the upper visual field is favoured (Simion,
Turati, Macchi Cassia and colleagues). (b) Agreement between outline shape and inner arrangement.
(c) Dark-blob-on-light polarity, as produced by lighting from above. (d) Contrast energy at the
spatial frequencies the newborn eye passes (Valenza et al. 1996 found both this and arrangement
mattered). (e) A specific three-blob template served by a subcortical pathway (Morton and Johnson;
supported by the temporal-field result and by chicks; challenged by the top-heavy studies and by
Arcaro et al.).

Bears on. Saliency. Nothing here requires a category. The most the data support is a spatial
weighting inside a bounded region (upper part, dark blobs) on top of contrast and motion; the two
monkey studies disagree about whether even that survives rearing without the relevant input.

References.
- Goren CC, Sarty M, Wu PY (1975). Visual following and pattern discrimination of face-like
  stimuli by newborn infants. Pediatrics 56(4):544-549. PMID 1165958 [abstract]
- Johnson MH, Dziurawiec S, Ellis H, Morton J (1991). Newborns' preferential tracking of face-like
  stimuli and its subsequent decline. Cognition 40(1-2):1-19. PMID 1786670.
  doi:10.1016/0010-0277(91)90045-6 [abstract]
- Easterbrook MA, Kisilevsky BS, Muir DW, Laplante DP (1999). Newborns discriminate schematic faces
  from scrambled faces. Can J Exp Psychol 53(3):231-241. PMID 10504887. doi:10.1037/h0087312
  [abstract]
- Valenza E, Simion F, Macchi Cassia V, Umilta C (1996). Face preference at birth. J Exp Psychol
  Hum Percept Perform 22(4):892-903. PMID 8756957. doi:10.1037//0096-1523.22.4.892 [abstract]
- Simion F, Valenza E, Macchi Cassia V, Turati C, Umilta C (2002). Newborns' preference for up-down
  asymmetrical configurations. Dev Sci 5(4):427-434. doi:10.1111/1467-7687.00237 [abstract]
- Turati C, Simion F, Milani I, Umilta C (2002). Newborns' preference for faces: what is crucial?
  Dev Psychol 38(6):875-882. PMID 12428700 [abstract]
- Macchi Cassia V, Turati C, Simion F (2004). Can a nonspecific bias toward top-heavy patterns
  explain newborns' face preference? Psychol Sci 15(6):379-383.
  doi:10.1111/j.0956-7976.2004.00688.x [abstract]
- Macchi Cassia V, Valenza E, Simion F, Leo I (2008). Congruency as a nonspecific perceptual
  property contributing to newborns' face preference. Child Dev 79(4):807-820.
  doi:10.1111/j.1467-8624.2008.01160.x [abstract]
- Farroni T, Johnson MH, Menon E, Zulian L, Faraguna D, Csibra G (2005). Newborns' preference for
  face-relevant stimuli: effects of contrast polarity. Proc Natl Acad Sci USA
  102(47):17245-17250. PMID 16284255. doi:10.1073/pnas.0502205102 [abstract]
- Simion F, Valenza E, Umilta C, Dalla Barba B (1998). Preferential orienting to faces in newborns:
  a temporal-nasal asymmetry. J Exp Psychol Hum Percept Perform 24(5):1399-1405. PMID 9778830.
  doi:10.1037//0096-1523.24.5.1399 [abstract]
- Mondloch CJ, Lewis TL, Budreau DR, Maurer D, Dannemiller JL, Stephens BR, Kleiner-Gathercoal KA
  (1999). Face perception during early infancy. Psychol Sci 10(5):419-422.
  doi:10.1111/1467-9280.00179 [abstract]
- Buiatti M, Di Giorgio E, Piazza M, Polloni C, Menna G, Taddei F, Baldo E, Vallortigara G (2019).
  Cortical route for facelike pattern processing in human newborns. Proc Natl Acad Sci USA
  116(10):4625-4630. PMID 30755519. doi:10.1073/pnas.1812419116 [abstract]
- Reid VM, Dunn K, Young RJ, Amu J, Donovan T, Reissland N (2017). The human fetus preferentially
  engages with face-like visual stimuli. Curr Biol 27(12):1825-1828. PMID 28602654.
  doi:10.1016/j.cub.2017.05.044 [abstract]
- Scheel AM, Ritchie SJ, Brown NJL, Jacques SL (2018). Methodological problems in a study of fetal
  visual perception. Curr Biol 28(10):R594-R596. doi:10.1016/j.cub.2018.03.047 [abstract of the
  authors' preprint of the same critique, doi:10.31234/osf.io/2vgcw]
- Sugita Y (2008). Face perception in monkeys reared with no exposure to faces. Proc Natl Acad Sci
  USA 105(1):394-398. PMID 18172214. doi:10.1073/pnas.0706079105 [abstract]
- Arcaro MJ, Schade PF, Vincent JL, Ponce CR, Livingstone MS (2017). Seeing faces is necessary for
  face-domain formation. Nat Neurosci 20(10):1404-1412. PMID 28869581. doi:10.1038/nn.4635
  [abstract]
- Arcaro MJ, Livingstone MS (2017). A hierarchical, retinotopic proto-organization of the primate
  visual system at birth. eLife 6:e26196. PMID 28671063. doi:10.7554/eLife.26196 [abstract]. In
  newborn monkeys the map of visual space across cortical areas was already present before any
  category-selective regions: BEFORE-EXPERIENCE for retinal-position coding of every region.
- Rosa-Salva O, Regolin L, Vallortigara G (2010). Faces are special for newly hatched chicks:
  evidence for inborn domain-specific mechanisms underlying spontaneous preferences for face-like
  stimuli. Dev Sci 13(4):565-577. PMID 20590721. doi:10.1111/j.1467-7687.2009.00914.x [abstract]
- Morton J, Johnson MH (1991). CONSPEC and CONLERN: a two-process theory of infant face
  recognition. Psychol Rev 98(2):164-181. PMID 2047512. doi:10.1037/0033-295x.98.2.164 [abstract;
  theory paper, cited only as the source of the top-down account]

## 30. One particular face-pattern is learned within hours to days, mainly from its outer contour

What was done. Human neonates given a choice between the mother's live face and a stranger's, with
smell controlled, and with visual cues masked (Bushnell, Sai and Mullin 1989). Human newborns
tested for recognition of a habituated face photograph from inner or outer parts (Turati et al.
2006, section 21). 15 newborns of 24 to 120 hours, near-infrared recording over temporal cortex
while watching a moving face video or a moving arm (Farroni et al. 2013).

What was found. Neonates looked longer at the mother, with smell controlled; the preference
vanished when visual cues were masked; adults could not tell mother from stranger by behaviour.
Recognition worked from either the inner or the outer part, with an advantage for the outer.
Cortical activation to the moving face, but not to the arm, increased with the baby's age in
hours (significant in one channel, p = .037).

Status. LEARNED, within the first hours to days.

Bears on. Acquisition on first encounter and the sculpting that follows. Human newborns store a
specific pattern from very little exposure, and what is stored first is the coarse outer contour.

References.
- Bushnell IWR, Sai F, Mullin JT (1989). Neonatal recognition of the mother's face. Br J Dev
  Psychol 7(1):3-15. doi:10.1111/j.2044-835x.1989.tb00784.x [abstract]
- Turati et al. (2006). Full reference in section 21. [abstract]
- Farroni T, Chiarelli AM, Lloyd-Fox S, Massaccesi S, Merla A, Di Gangi V, Mattarello T, Faraguna
  D, Johnson MH (2013). Infant cortex responds to other humans from shortly after birth. Sci Rep
  3:2851. PMID 24092239. doi:10.1038/srep02851 [fulltext]

# Part G. Action and the other senses

## 31. Sight of a nearby patch increases and roughly aims newborn arm movements; accurate reaching is acquired and does not need sight of the hand

What was done. 10 human newborns seated and free to move, a small ball at 25 degrees left or right
for 40 seconds, three video cameras, frame-by-frame coding of eye and hand (Ennouri and Bloch
1996); the earlier study this followed (von Hofsten 1982). About 60 infants of 7 to 23 days shown
a graspable solid or its flat picture (Dodwell, Muir and DiFranco 1976), testing a claim by Bower,
Broughton and Moore (1970). Newborns lying with small weights pulling on the wrists, able to see
one arm, the other arm on a monitor, or neither (van der Meer, van der Weel and Lee 1995), and in
the dark with a narrow light beam that made the hand visible only at one place (van der Meer
1997). 7 infants followed from 6 to 25 weeks, reaching for objects in the light and for glowing or
sounding objects in complete darkness (Clifton et al. 1993). Infant macaques reared from birth
without sight of their own body parts (Held and Bauer 1967). Kittens reared without sight of their
limbs (Hein and Held 1967).

What was found. In newborns contacts with the ball were rare and hand movements were "slow,
complex and erratic in direction", but directional adjustments toward the ball occurred only while
the ball was fixated, with a correction at the start of each fixation; later papers describe von
Hofsten's result as more arm extensions when a patch is present and fixated. Infants of 1 to 3
weeks did not respond differently to a solid and to its picture, contrary to Bower's report.
Newborns resisted the weights so as to keep an arm up only when they could see that arm, directly
or on the monitor, and in the dark held and slowed the hand so as to keep it in the beam. First
contact came at 12.3 weeks in the light and 11.9 in the dark, first grasp at 16.0 and 14.7 weeks:
sight of the hand was not needed. Monkeys shown a hand for the first time at 35 days stared at it
for long periods, reached poorly, and improved over ten hours of exposure, with little carry-over
to the other hand. Kittens reared without sight of their limbs extended the forelimbs when lowered
toward a surface, but could not guide the paws to the solid parts of an interrupted surface.

Status. BEFORE-EXPERIENCE for a coarse elicited coupling: a seen patch raises arm activity and
biases its direction, and newborns act to keep their own hand in view. NEEDS-EARLY-EXPERIENCE or
LEARNED for the accurate, guided reach, which in monkeys and kittens requires having seen the limb
and in human infants is assembled over 3 to 4 months. CONTESTED for Bower's claim of intentional
reaching for solid objects in the first weeks.

Bears on. The action copy and the learned transforms that relate an action to a visual change.
The animal split between "elicited" and "guided" is the cleanest evidence in this note for a
minimal start: a crude trigger is given, the mapping from where something is seen to how to move
onto it is learned from watching one's own effector.

References.
- Ennouri K, Bloch H (1996). Visual control of hand approach movements in new-borns. Br J Dev
  Psychol 14(3):327-338. doi:10.1111/j.2044-835x.1996.tb00709.x [abstract]
- von Hofsten C (1982). Eye-hand coordination in the newborn. Dev Psychol 18(3):450-461.
  doi:10.1037/0012-1649.18.3.450 [secondary: descriptions in later papers]
- Dodwell PC, Muir D, DiFranco D (1976). Responses of infants to visually presented objects.
  Science 194(4261):209-211. PMID 959851. doi:10.1126/science.959851 [abstract]
- Bower TGR, Broughton JM, Moore MK (1970). Demonstration of intention in the reaching behaviour of
  neonate humans. Nature 228(5272):679-681. PMID 5474945. doi:10.1038/228679a0 [unverified: record
  only]
- van der Meer AL, van der Weel FR, Lee DN (1995). The functional significance of arm movements in
  neonates. Science 267(5198):693-695. PMID 7839147. doi:10.1126/science.7839147 [abstract]
- van der Meer AL (1997). Keeping the arm in the limelight: advanced visual control of arm
  movements in neonates. Eur J Paediatr Neurol 1(4):103-108. PMID 10728203.
  doi:10.1016/s1090-3798(97)80040-2 [abstract]
- Clifton RK, Muir DW, Ashmead DH, Clarkson MG (1993). Is visually guided reaching in early infancy
  a myth? Child Dev 64(4):1099-1110. PMID 8404258 [abstract]
- Held R, Bauer JA (1967). Visually guided reaching in infant monkeys after restricted rearing.
  Science 155(3763):718-720. PMID 4959671. doi:10.1126/science.155.3763.718 [abstract]
- Hein A, Held R (1967). Dissociation of the visual placing response into elicited and guided
  components. Science 158(3799):390-392. PMID 6061894. doi:10.1126/science.158.3799.390 [abstract]

## 32. Matching what is seen with what is felt: weak and one-directional at birth, absent immediately after sight restoration, quick to form

What was done. Human one-month-olds given a smooth or nubbed pacifier to suck unseen, then shown
both shapes (Meltzoff and Borton 1979); the same procedure with controls for side bias and
stimulus preference, 48, 16 and 32 infants in three experiments including an exact replication
(Maurer, Stager and Mondloch 1999). Human newborns holding a shape unseen in one hand, then shown
that shape and another (Streri and Gentaz 2003, 2004); both directions and both shape and
texture (Sann and Streri 2007). People born blind and treated surgically, asked to pick by sight
the object they had just felt (Held et al. 2011). Newborns watching a video of a face being
stroked, in or out of time with stroking of their own cheek (Filippetti et al. 2013).

What was found. The one-month result did not replicate: looking times were not influenced by the
shape sucked. Newborns looked differently at the shape they had held in the right hand; the effect
was absent for the left hand, and a shape that had been seen was not then recognised by touch,
while texture transferred both ways. The newly sighted showed no immediate transfer from touch to
sight, "but such cross-modal mappings developed rapidly". Newborns looked longer at the face
stroked in time with their own cheek, only when the face was upright.

Status. CONTESTED at birth for shape. LEARNED, rapidly, on the sight-restoration evidence.
BEFORE-EXPERIENCE (one study) for detecting that a seen event and a felt event happen at the same
moments. TOP-DOWN FRAMING FLAGGED for Filippetti et al., who interpret the result as body
perception.

Bears on. Combining camera, depth sensor and lidar. The human evidence does not support a built-in
dictionary between the senses for shape; it supports a built-in sensitivity to simultaneity, from
which correspondences are learned quickly.

References.
- Meltzoff AN, Borton RW (1979). Intermodal matching by human neonates. Nature 282(5737):403-404.
  PMID 503219. doi:10.1038/282403a0 [unverified: record only; design as described by Maurer et al.]
- Maurer D, Stager CL, Mondloch CJ (1999). Cross-modal transfer of shape is difficult to
  demonstrate in one-month-olds. Child Dev 70(5):1047-1057. PMID 10546333.
  doi:10.1111/1467-8624.00077 [abstract]
- Streri A, Gentaz E (2003). Cross-modal recognition of shape from hand to eyes in human newborns.
  Somatosens Mot Res 20(1):13-18. PMID 12745440. doi:10.1080/0899022031000083799 [abstract].
  The publisher's record lists both authors; PubMed lists only the first.
- Streri A, Gentaz E (2004). Cross-modal recognition of shape from hand to eyes and handedness in
  human newborns. Neuropsychologia 42(10):1365-1369. PMID 15193944.
  doi:10.1016/j.neuropsychologia.2004.02.012 [abstract]
- Sann C, Streri A (2007). Perception of object shape and texture in human newborns: evidence from
  cross-modal transfer tasks. Dev Sci 10(3):399-410. doi:10.1111/j.1467-7687.2007.00593.x
  [abstract]
- Held R, Ostrovsky Y, de Gelder B, Gandhi T, Ganesh S, Mathur U, Sinha P (2011). The newly sighted
  fail to match seen with felt. Nat Neurosci 14(5):551-553. PMID 21478887. doi:10.1038/nn.2795
  [abstract]
- Filippetti ML, Johnson MH, Lloyd-Fox S, Dragovic D, Farroni T (2013). Body perception in
  newborns. Curr Biol 23(23):2413-2416. PMID 24268410. doi:10.1016/j.cub.2013.10.017 [abstract]

## 33. Newborn imitation of facial gestures: unproven after forty years

TOP-DOWN FRAMING FLAGGED: the original account posits an inborn mapping between a seen movement of
another body and the infant's own unseen movement.

What was done. Human infants of 12 to 21 days (Meltzoff and Moore 1977) and newborns of 0.7 to 71
hours (Meltzoff and Moore 1983) shown an adult protruding the tongue or opening the mouth. 32
infants tested at 2 to 3 days, 3 weeks and 3 months (Heimann, Nelson and Schaller 1989). 83
newborns with tongue, mouth and passive-face conditions (Anisfeld et al. 2001). Four-week-olds
shown a non-social light display or the two gestures (Jones 1996). 106 infants shown nine social
and two non-social models at 1, 3, 6 and 9 weeks (Oostenbroek et al. 2016), with a reanalysis of
the same data by other authors (Meltzoff et al. 2018) and a follow-up of 71 of the infants to 18
months (Redshaw et al. 2020). A meta-analysis of 336 effect sizes from 33 samples in 26 articles
(Davis et al. 2021). Infant rhesus macaques shown human facial gestures in the first days (Ferrari
et al. 2006).

What was found. The original studies reported matching of both gestures. Heimann et al. found
tongue protrusion matched at 2 to 3 days and 3 weeks but not 3 months, mouth opening never, and
the result dependent on how responses were coded. Anisfeld et al. found more tongue protrusions
after the tongue model and no effect for the mouth model. Four-week-olds protruded the tongue more
to an interesting light display, and looked longer at the tongue model than the mouth model, so
tongue protrusion may be a general response to something interesting. In the largest longitudinal
study infants were as likely to produce each gesture after control models as after the matching
model at every age. The reanalysis claimed significant tongue-protrusion matching at all four
ages and listed 11 design flaws. Scores for neonatal "imitation" did not predict any later social
behaviour (mean correlation .027). The meta-analysis found a positive pooled effect (d = 0.68)
with large heterogeneity that was explained by none of 13 methodological moderators but was
associated with which research group ran the study; the authors leave open whether the effect is
real or an artefact of analytic flexibility. Macaques matched lip smacking and tongue protrusion
on day 3, within a narrow time window.

Status. CONTESTED. At most one gesture (tongue protrusion) is matched, and that gesture is also
produced to non-social arousing stimuli.

Bears on. Whether a mapping from another agent's seen movement to the learner's own action needs
to be given. The evidence does not justify building one in.

References.
- Meltzoff AN, Moore MK (1977). Imitation of facial and manual gestures by human neonates. Science
  198(4312):75-78. PMID 17741897. doi:10.1126/science.198.4312.75 [abstract]
- Meltzoff AN, Moore MK (1983). Newborn infants imitate adult facial gestures. Child Dev
  54(3):702-709. PMID 6851717 [abstract]
- Heimann M, Nelson KE, Schaller J (1989). Neonatal imitation of tongue protrusion and mouth
  opening: methodological aspects and evidence of early individual differences. Scand J Psychol
  30(2):90-101. PMID 2772571. doi:10.1111/j.1467-9450.1989.tb01072.x [abstract]
- Anisfeld M, Turkewitz G, Rose SA, Rosenberg FR, Sheiber FJ, Couturier-Fagan DA, Ger JS, Sommer I
  (2001). No compelling evidence that newborns imitate oral gestures. Infancy 2(1):111-122. PMID
  33451226. doi:10.1207/S15327078IN0201_7 [abstract]
- Jones SS (1996). Imitation or exploration? Young infants' matching of adults' oral gestures.
  Child Dev 67(5):1952-1969. PMID 9022224 [abstract]
- Oostenbroek J, Suddendorf T, Nielsen M, Redshaw J, Kennedy-Costantini S, Davis J, Clark S,
  Slaughter V (2016). Comprehensive longitudinal study challenges the existence of neonatal
  imitation in humans. Curr Biol 26(10):1334-1338. PMID 27161497. doi:10.1016/j.cub.2016.03.047
  [abstract]
- Meltzoff AN, Murray L, Simpson E, Heimann M, Nagy E, Nadel J, Pedersen EJ, Brooks R, Messinger
  DS, Pascalis L, Subiaul F, Paukner A, Ferrari PF (2018). Re-examination of Oostenbroek et al.
  (2016): evidence for neonatal imitation of tongue protrusion. Dev Sci 21(4):e12609. PMID
  28952202. doi:10.1111/desc.12609 [abstract]
- Redshaw J, Nielsen M, Slaughter V, Kennedy-Costantini S, Oostenbroek J, Crimston J, Suddendorf T
  (2020). Individual differences in neonatal "imitation" fail to predict early social cognitive
  behaviour. Dev Sci 23(2):e12892. PMID 31368638. doi:10.1111/desc.12892 [abstract]
- Davis J, Redshaw J, Suddendorf T, Nielsen M, Kennedy-Costantini S, Oostenbroek J, Slaughter V
  (2021). Does neonatal imitation exist? Insights from a meta-analysis of 336 effect sizes.
  Perspect Psychol Sci 16(6):1373-1397. PMID 33577426. doi:10.1177/1745691620959834 [abstract]
- Ferrari PF, Visalberghi E, Paukner A, Fogassi L, Ruggiero A, Suomi SJ (2006). Neonatal imitation
  in rhesus macaques. PLoS Biol 4(9):e302. PMID 16953662. doi:10.1371/journal.pbio.0040302
  [abstract]

## 34. Eyes turn toward a sound at birth; an arbitrary sound-sight pairing is learned only when the sound is contingent on the baby's own looking

What was done. One human neonate tested before it was 10 minutes old with a sound to one side or
the other (Wertheimer 1961); two further newborn experiments (Butterworth and Castillo 1976). Human
2-day-olds familiarised with two visual patterns, each with its own sound, the sound either
playing throughout or only while the baby looked at the pattern (Slater et al. 1999).

What was found. The eyes turned in the direction of the sound. After familiarisation, looking
recovered to a new sound-pattern combination only in the condition where the sound had been
contingent on looking.

Status. BEFORE-EXPERIENCE for a coarse coupling of sound direction to eye direction. LEARNED for
the specific pairing, and only under temporal contingency with the baby's own action.

Bears on. The context that a concept is conditioned on. The newborn binds two signals when they
start and stop together and when that timing is tied to its own act of looking; co-occurrence
without that gating was not enough.

References.
- Wertheimer M (1961). Psychomotor coordination of auditory and visual space at birth. Science
  134(3491):1692. PMID 14006251. doi:10.1126/science.134.3491.1692 [abstract]
- Butterworth G, Castillo M (1976). Coordination of auditory and visual space in newborn human
  infants. Perception 5(2):155-160. PMID 951164. doi:10.1068/p050155 [abstract]
- Slater A, Quinn PC, Brown E, Hayes R (1999). Intermodal perception at birth: intersensory
  redundancy guides newborn infants' learning of arbitrary auditory-visual pairings. Dev Sci
  2(3):333-338. doi:10.1111/1467-7687.00079 [abstract]

---

# What is absent at birth, in one list

Each line gives the earliest age at which the papers read show the ability, and the section.

- Fine spatial detail: acuity is about 0.7 cycles per degree at term; evoked-potential acuity is
  adult-like only at about 8 months; foveal cones are still immature at 45 months (section 1).
- Low-contrast vision: threshold is about 50 percent contrast at birth (section 2).
- Short-wavelength (blue) and small-field colour discrimination: 1 to 2 months; no evoked response
  to pure red-green patterns before 7 to 8 weeks (section 3).
- An orientation-specific evoked response to rapidly changing patterns: about 6 weeks (section 5).
- Extraction of the relation between two lines independent of their orientation without first
  seeing the orientation vary (section 6).
- Discrimination of motion direction in looking tasks: 6 to 8 weeks for one region against its
  neighbour, later for a whole field moving left versus right; direction-specific evoked response
  at 10 to 13 weeks (section 8).
- Following of temple-ward motion through one eye: improves to about 5 months, residual asymmetry
  at 24 months (section 9).
- Cortical responses that distinguish expansion from translation or rotation of the whole field:
  not yet at 4 to 6 months (section 10).
- A reliable defensive blink to an approaching surface: 4 to 6 months (section 11).
- Accurate single saccades to a target, and a wide effective field: improve through the first
  year (section 13).
- Inhibition of return after attending without moving the eyes: 3 to 6 months (section 14).
- Easy release of gaze from a fixated pattern: 3 to 4 months. Holding more than one item: about
  one item at 4 months, up to four later in the first year (section 15).
- Eye speed matched to target speed in pursuit: 3 to 4 months. Pursuit that leads a regular
  target: 5 months (section 16).
- Visual trimming of the vestibulo-ocular reflex: 3 weeks to 3 months depending on the study
  (section 17).
- Accurate convergence: from 6 weeks, complete at about 14 weeks. Flexible focusing: by the fourth
  month (section 18).
- Coding of a target's position in body-centred rather than retinal coordinates: between 4 and 7
  months (section 19).
- Looking ahead to where the next event will occur: 2 months for simple alternation (section 20).
- Systematic scanning beyond one outer contour: after 5 weeks (section 21).
- Depth from two eyes: 3 to 4 months (section 22). Depth from motion parallax: 16 weeks. Depth
  from pictorial information: 5 to 7 months. Wariness of a visible drop: after weeks of
  self-produced locomotion (section 25).
- Treating two co-moving patches on either side of an occluder as one piece, under smooth motion:
  2 months with a narrow occluder, 4 months with the standard display (section 26).
- Perceiving a figure from static illusory contours: about 7 months according to the literature
  summarised in Valenza and Bulf 2007 (section 27).
- Distinguishing image change caused by one's own movement from change caused by the thing moving:
  shown at 16 weeks, untested earlier (section 28).
- Accurate reaching and grasping: contact at about 12 weeks, grasp at 15 to 16 weeks (section 31).
- Immediate matching of a felt shape to a seen shape: not present straight after sight
  restoration, and at best one-directional and one-handed in newborns (section 32).
- Reliable imitation of a seen gesture (section 33).

# Reading across the sections: a minimal starting set

This is an inference from the evidence above, offered for the design discussion, not a finding of
any single paper.

Supported as present before visual experience (several studies, or the earliest possible test):
1. Coarse luminance-contrast edges at a few orientations, at low spatial resolution (sections 1,
   2, 5).
2. A signal that a region changed, without its direction (section 8), and regions formed from
   points that changed together (section 27).
3. A retinal map: every region has a position on the sensor (section 29, Arcaro and Livingstone).
4. A whole-field motion reflex and a non-visual rotation reflex that together hold the image
   still (sections 9 and 17).
5. Selection by contrast, motion and onset, with a turn of gaze toward the winner and inhibition
   of return to a location just visited (sections 4, 13, 14).
6. Storage of a conjunction of co-located feature values after brief exposure, and less looking
   at what matches the stored trace (sections 6 and 7).
7. Detection that two signals start and stop together, especially when tied to the learner's own
   act (sections 32 and 34).

Supported as acquired or calibrated after birth:
1. Signed motion direction per region (section 8) and prediction of where a moving region will be
   next (sections 16 and 20).
2. Distance from two views, from parallax and from pictorial information (sections 22 and 25).
3. Linking co-moving regions across a gap into one tracked thing (section 26).
4. Correcting stored positions for the learner's own movement (sections 19 and 28).
5. The mapping from a seen position to an accurate movement of an effector (section 31).
6. Correspondence between different senses for shape (section 32).
7. The gain of the gaze-stabilising reflex, for life (section 17).
8. A capacity above one item (section 15).

Open, because the evidence conflicts or is a single study: invariance of size and shape across
distance and slant (sections 23 and 24), any special weighting for top-heavy blob arrangements
(section 29) or for particular local motion patterns (section 12), a looking bias to centred
expansion (section 11), and completion across an occluder at birth (section 26).

# (a) Developmental order

Human unless another species is named. Ages are those of the samples in the papers read.

- Third trimester of gestation: reported head turns toward an upright rather than inverted
  triangle of three projected light dots; disputed on method (section 29).
- First 10 minutes after birth: eyes turn toward the side of a sound (section 34). Median age 9
  minutes: a moving face-like arrangement is followed farther than scrambled versions (section
  29); not replicated at 1 to 3 days by one group.
- 0.7 to 71 hours: tongue protrusion and mouth opening reported after an adult model (section
  33); disputed.
- First 3 days: saccade to a peripheral target starts sooner if the central stimulus has gone off
  (section 13); inhibition of return after an overt gaze shift (section 14).
- 14 to 95 hours: longer looking at an approaching patch on a collision course than at a receding
  one or one on a miss course; almost no blinking (section 11).
- First days (several abstracts say only "newborn"; Fantz 1963 says under 5 days): acuity about
  0.7 cycles per degree; contrast threshold about 50 percent; large red field told from white,
  blue not; patterned preferred to plain, moving to static; orientation, simple shapes and a
  colour-plus-orientation conjunction discriminated after habituation, with transfer between the
  eyes; sequence regularity detected within limits; more dark blobs in the upper half preferred;
  one face-pattern learned from its outer contour; a held shape recognised by sight (right hand
  only); seen-and-felt simultaneity detected; a different real size or shape preferred after
  familiarisation across distances or slants (sections 1 to 7, 23, 24, 29, 30, 32).
- 2 days: point-light walking display preferred to non-biological dot motion (section 12); a
  sound-sight pairing learned only if the sound depends on looking (section 34).
- 3 days: more air stepping, and head movement, to translating optic flow (section 10). Mean 72
  hours: two rod ends that jump together behind an occluder treated as one piece, while with smooth
  motion newborns treat them as two (section 26).
- Newborn period generally: binocular optokinetic following up to 40 degrees per second;
  vestibulo-ocular reflex with gain near 1 in darkness; brief slow smooth pursuit for under 15
  percent of the time; rough alignment of the two eyes; arm movements corrected toward a patch
  only while it is fixated; the newborn acts to keep its own arm in view (sections 9, 16, 17, 18,
  31).
- 7 to 23 days: no different response to a solid than to its picture (section 31).
- 2 to 11 weeks: head withdrawal and upset to symmetric expansion reported; disputed as tracking
  of a rising contour (section 11).
- 3 weeks: visual suppression of the vestibulo-ocular reflex reported by one study (section 17).
- 1 month: no discrimination of motion direction at any speed; moving told from static and
  coherent from incoherent motion; gaze held by a central pattern; grating cut-off 2.4 cycles per
  degree; the youngest fail the short-wavelength colour test (sections 2, 3, 8, 15).
- 5 to 7 weeks: sharp rise in fixation of a face (section 21). 6 weeks: first accurate
  convergence (section 18); orientation-specific evoked response to changing patterns (section
  5). 6 to 8 weeks: direction of one region relative to its neighbour discriminated (section 8).
  About 7 weeks: motion-selective cortical areas respond to coherent flow (section 8). 7 to 8
  weeks: first evoked response to pure red-green patterns (section 3). Second month: preferential
  following of face-like patterns declines (section 29).
- 2 months: steady but slow pursuit of a small target, eye speed not matched to target speed
  (section 16); simple left-right alternation anticipated (section 20); short-wavelength
  discrimination (section 3); the two rod ends treated as one piece if the occluder is narrow
  (section 26); eyes converge to expanding and diverge to contracting radial flow (section 10).
- 10 to 13 weeks: direction-reversal evoked response in most infants (section 8).
- 3 months: binocular correlation response present in most infants (section 22); visual
  enhancement and suppression of the vestibulo-ocular reflex in the study that found none at 2
  months (section 17); asymmetric sequences anticipated (section 20); shape recognised across
  slants at 12 weeks (section 24); first contact with a reached-for object at about 12 weeks, in
  light or dark (section 31); saccade targets still coded on the retina (section 19).
- 13 to 14 weeks: binocular fusion (12.8 weeks) and full convergence (13.7 weeks) (section 18).
- 4 months (16 weeks): stereopsis (mean 16 weeks); depth from motion parallax; own-movement
  displacement distinguished from real motion; two rod ends treated as one piece in the standard
  display; physical rather than retinal size governs novelty; gaze released easily and a central
  cue used to anticipate a target; first grasp at 15 to 16 weeks; one item held in visual
  short-term memory; two minutes of exposure to a path produces anticipation across an occluder
  (sections 15, 20, 22, 23, 25, 26, 28, 31).
- 3 to 6 months: inhibition of return after a cue that is attended without an eye movement
  (section 14). 4 to 6 months: blinking to an approaching surface becomes reliable (section 11).
- 5 months: pursuit leads a smoothly oscillating target (section 16); one-eyed optokinetic
  following is roughly symmetric in slow-phase measures (section 9); most infants show fusion and
  stereopsis (section 22).
- 6 to 7 months: stereoacuity near adult; pictorial depth guides reaching (26 to 30 weeks);
  saccade targets coded in body-centred coordinates; anticipation across an occluder without
  training (sections 19, 20, 22, 25).
- 8 to 13 months: evoked-potential acuity about 20 cycles per degree, not different from adults in
  the same apparatus (section 1). Older infants in a sample of 4 to 13 months: up to four items
  held (section 15).
- After the onset of crawling, in proportion to weeks of crawling: wariness of a visible drop
  (section 25).
- 24 months: one-eyed optokinetic acuity still 0.7 octaves better for nose-ward motion (section 9).
- 45 months: foveal cone width adult-like; outer-segment length and packing density still half
  adult (section 1).
- Adult: one week of left-right reversed vision cuts the vestibulo-ocular gain measured in darkness
  to about a quarter; it recovers after the prisms come off (section 17).
- Ferret: orientation selectivity present at eye opening; direction selectivity absent at eye
  opening, develops over two weeks of vision, never in the dark (section 8).
- Chick, hatched in darkness or naive to faces, day 1 to 3: approaches point-light walking
  displays; prefers face-like patterns; treats a partly occluded triangle as the whole one
  (sections 12, 26, 29).
- Macaque: retinal maps across visual cortex present in newborns; face preference without ever
  seeing a face in one study and not in another; first sight of own hand at 35 days gives poor
  reaching that improves within ten hours (sections 29, 31).
- Kitten reared without sight of its limbs: limb extension toward a surface present, guided
  placing absent (section 31).

# (b) Unverified or dropped

## Cited above with a label weaker than "abstract"

Secondary (content confirmed only through another source, named in the reference): Laplante et
al. 1996; Jouen et al. 2000; Bower, Broughton and Moore 1971; Yonas et al. 1977; Nanez 1988;
Aslin and Salapatek 1975; Valenza, Simion and Umilta 1994; Slater and Findlay 1975; Atkinson 1979;
Kellman and Spelke 1983; Slater et al. 1990; Slater et al. 1996; Johnson and Aslin 1995; von
Hofsten 1982.

Unverified (bibliographic record confirmed, content from memory): Hubel and Wiesel 1963; Wiesel
and Hubel 1974; Bower 1977; Simion et al. 1995; Hood 1993; Salapatek and Kessen 1966; Kessen,
Salapatek and Haith 1972; Milewski 1976; Granrud 1987 (not even a record); Slater, Johnson,
Kellman and Spelke 1994 (not even a record); Bower, Broughton and Moore 1970; Meltzoff and Borton
1979.

## Looked up, relevant, but not used because no abstract or description could be read

Fantz, Ordy and Udelf 1962 (maturation of pattern vision); Miranda 1970; Dobson and Teller 1978
(acuity review); Atkinson, Braddick and Moar 1977 (two papers on infant contrast sensitivity);
Slater and Sykes 1977 (newborn responses to gratings); Maurer and Adams 1987 (blue from grey at
one month); Teller, Peeples and Sekel 1978; Volkmann and Dobson 1976; Friedman 1972 and Slater,
Morison and Rose 1984 (newborn habituation); Dayton et al. 1964 (newborn fixation and optokinetic
acuity by electro-oculography); Harris and MacFarlane 1974, Macfarlane, Harris and Barnes 1976 and
Tronick 1972 (effective visual field); Aslin 1977 and Aslin 1981 (binocular fixation; smooth
pursuit chapter); Braddick et al. 1979 (photorefraction); Hood and Atkinson 1993 (disengaging
attention); Butcher, Kalverboer and Geuze 1999 (inhibition of return, longitudinal); Yonas,
Pettersen and Lockman 1979, Pettersen, Yonas and Fisch 1980, Nanez and Yonas 1994, Kayed and van
der Meer 2000 (looming and blinking); Schiff 1965 (looming in several species, including animals
reared in darkness, as remembered); Day and McKenzie 1981 (size across approach at 18 weeks);
Gibson and Walk 1960 and Walk and Gibson 1961 (visual cliff in animals); Lea, Slater and Ryan 1996
(chicks and the rod display); Macchi Cassia et al. 2002 (global over local at birth); Kleiner 1987
(amplitude and phase spectra); Pascalis et al. 1995 and Walton, Bower and Bower 1992 (learned
faces); Ruff and Halton 1978 and von Hofsten 1984 (newborn reaching); White, Castle and Held 1964
(development of reaching); Held and Hein 1963 (kittens moved actively or passively); Held and
Bauer 1974; Anisfeld 1996 and Jones 2006 (imitation); Roy, Lachapelle and Lepore 1989 (optokinetic
speed in preterm infants); Bertenthal and Bai 1989 (posture and optic flow at 5 to 9 months).

## Read (abstract) but left out of the sections to keep them short

Peeples and Teller 1975 (two-month-olds tell red from white at every intensity); Courage and Adams
1990 is listed but carries no newborn figure; Turati, Simion and Zanon 2003 (newborns treat closed
and open forms as two groups); Farroni et al. 2002 (2- to 5-day-olds look longer at a face whose
eyes are directed at them); Bloch and Carchon 1992 (eye and head turn in the same direction by 2
weeks); Rosander and von Hofsten 2002 (no separate systems for small and large targets at 7 to 14
weeks); Wattam-Bell 1994 and Wattam-Bell et al. 2010 (motion coherence at 3 to 5 months); Ornitz
et al. 1985 (vestibulo-ocular time constant from 2 months to adulthood); Yilmaz and Meister 2013
is used with the caveat that the mice were not visually deprived.

## Excluded under the no-model rule

- Banks MS, Salapatek P (1981). Infant pattern vision: a new approach based on the contrast
  sensitivity function. J Exp Child Psychol 31:1-45. A linear-systems model of preference. Not
  used. Slater et al. 1985, which tested it, is reported for its experiment only.
- Banks MS, Bennett PJ (1988). Optical and photoreceptor immaturities limit the spatial and
  chromatic vision of human neonates. J Opt Soc Am A 5:2059-2079. An ideal-observer analysis. Not
  used; the anatomical measurements of Yuodelis and Hendrickson 1986 are cited instead.
- Banks 1980 contains a calculation predicting focusing from depth of focus; only its measurements
  are reported (model excluded).
- Buiatti et al. 2019 includes a source reconstruction of the EEG; only the measured response
  difference is reported.
- Johnson et al. 2008 proposes a developmental account it calls a model; only the correlations it
  measured are reported.
- Morton and Johnson 1991 is a theory paper and is cited only as the origin of the top-down
  account in section 29. Ray and Heyes 2011 (a review contrasting two theoretical models of
  imitation) and Keven and Akins 2017 (a theoretical account of tongue protrusion as part of
  feeding development) were read and not used.

## Looked for and not found

A 1990 chapter on preterm versus full-term visual experience remembered under the name Van
Sluyters, a 2023 paper on cortical maturation of motion areas remembered under the name Biagi, and
a 1988 paper on critical velocity for motion detection remembered under the name Dannemiller
could not be found in PubMed, Crossref or OpenAlex under those titles and are not relied on.

