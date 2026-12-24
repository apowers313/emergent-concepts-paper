# The first year of human vision: when depth, motion and the splitting of a scene into separate things each become usable

## Why this note exists

The learner described in emergent-concepts.tex has so far been tested only in grid worlds seen from
above. The next step is egocentric vision: a camera view that moves with the agent, with a depth
sensor and a ring lidar. Before that perception stage is designed, this note lays out the
developmental timetable of the human infant over the first year for three things: depth, motion,
and the division of a scene into separate things that are then followed over time. For each
mechanism it says at what age and in what task it was first shown, and whether the evidence says it
is in place before visual experience, needs ordinary visual experience in an early period, is
learned, or is unknown. The paper's two relevant principles are "perceptual grounding with a
minimal innate endowment" and "the system is built out of a minimal number of mechanisms", so
evidence that something is NOT present at the start is as useful here as evidence that something is.

## Constraints honoured

1. Evidence is restricted to empirical studies of humans (newborns, infants, children, adults,
   patients, sight-restored people) and of animal nervous systems and animal behaviour.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is used. Where a paper contains both an experiment and a model, only the experiment is
   reported and the entry says "model excluded".
3. Accounts are bottom-up. Several of the authors below argue that infants are born knowing what an
   object is ("core knowledge", "object files", "sortal concepts"). Only their experimental results
   are used, they are restated at the level of features (a patch moves, two surfaces move together,
   a contour is hidden), and the entry is marked TOP-DOWN FRAMING FLAGGED.

## Verification method

Every paper was looked up in PubMed (NCBI E-utilities, abstract retrieval), with Europe PMC,
Crossref and OpenAlex as fallbacks for journals PubMed does not index. Nine open papers were read
in full in PubMed Central through an automated page reader. Each reference carries one label:

- [fulltext]   the open full text in PubMed Central was read for the facts reported here
- [abstract]   the published abstract was read (PubMed, Europe PMC, Crossref or OpenAlex record)
- [secondary]  no abstract could be obtained; the content was confirmed only through another
               paper's description, which is named
- [unverified] the bibliographic record was confirmed but no description of the content was read

Numbers are quoted only from text that was read. Publisher pages (Springer, Elsevier, APA) did not
serve abstracts to automated requests, and an attempt to download five 1974-1988 papers from
Perception and Psychophysics as PDF files was stopped by this session's permission check, so those
papers stay at [secondary] or [unverified].

## How to read the status labels

- before-experience: shown in newborns in the first days, or in animals reared without the
  relevant experience. A baby tested at 1 to 4 days has still had hours of patterned light, so this
  is an upper bound on what is in place before experience, not proof.
- needs-early-experience: an experiment or a clinical condition shows the mechanism does not form,
  or forms late, without ordinary visual input in an early period.
- learned: an experiment changed the infant's or animal's experience and the ability changed.
- contested: replications disagree or the interpretation is disputed; the dispute is given.
- unknown: the age of first appearance is known, but no study separated experience from
  maturation. This label is used often below, on purpose: "first shown at 16 weeks" says the
  mechanism is not needed at the start, but does not say how it gets built.

## Tasks named below

- Habituation looking time: one display is shown until looking declines; two test displays follow.
  Longer looking at one of them means the infant treats it as the more different from what was
  habituated.
- Preferential looking: two displays side by side; a reliable preference shows discrimination.
- Preferential reaching: two surfaces are offered; infants reach more for the one that appears
  nearer, so reach direction reports perceived depth order.
- Visual evoked potential (VEP): a scalp-recorded brain response. A "direction-reversal" VEP can
  only come from neurons that respond differently to opposite directions of motion; a
  "correlogram" VEP can only come from neurons that combine the two eyes.
- Optokinetic nystagmus (OKN): the eyes follow a drifting field, then flick back.

## The answer in six sentences

1. In the first days of life the human system already has a motion-centred, reflex-level start:
   a moving patch holds gaze longer than a still one, a patch that expands on a collision course is
   looked at longer than one that recedes or will miss (14 to 95 hours old), a drifting whole field
   drives following eye movements, a field that drifts as it would in forward travel raises
   stepping (3 days old), smooth pursuit exists in brief low-gain segments, and seeing the arm
   changes how the arm is moved.
2. What is not measurable at the start arrives in a consistent order: cortical responses selective
   for direction of motion at about 6 to 13 weeks (slow speeds and relative motion first), edges
   and three-dimensional shape carried by motion alone by 2 to 3 months, depth from motion parallax
   at about 16 weeks, binocular disparity abruptly between about 10 and 19 weeks (mean 16), and
   static pictorial cues last, between 5 and 7 months.
3. The one human study that separates age from exposure shows that binocular cortical function
   starts a fixed time after birth, not after conception (preterm infants 4.07 months and full-term
   infants 3.78 months after birth), so it needs ordinary visual input; controlled rearing shows
   the same for cortical direction selectivity in ferrets and cats, though not in mice.
4. Splitting the scene into separate things starts from motion: two visible pieces that move
   together behind an occluder are treated as one piece at 2 to 4 months (whether this holds at
   birth is contested), whereas static alignment, similar colour and good form do not do this until
   about 6.5 months and are still weak at 9 months, and in sight-restored patients motion works
   first and static cues only after 10 to 18 months of seeing.
5. Following a thing over time is built by experience: gaze begins to anticipate reappearance from
   behind an occluder at about 12 to 20 weeks, two minutes of watching the unoccluded path lifts
   4-month-olds to the 6-month level, path and position decide "one thing or two" from 4 months
   while shape and size count from 4.5 months, pattern from 7.5 and colour only at 11.5 months
   (earlier when colour has been made to predict something), and the number of separately held
   things grows from about 1 at 4 to 6 months to 3 or 4 at 10 to 13 months.
6. Using optic flow for the infant's own movement is coarse and tuned by self-produced travel:
   3- to 6-month-olds tell two headings apart only when they differ by more than about 22 degrees,
   and postural use of flow at the edges of the field appears only after self-produced locomotion,
   including in infants randomly assigned to 15 days of driving a powered cart.

---

# Part A. Motion and its direction

## 1. At birth: motion versus no motion is detected, direction is not

What was done. Human newborns, visual preference and infant-controlled habituation, five
experiments (Slater et al. 1985). Human infants aged 3 to 5 weeks and 6 to 8 weeks, preferential
looking and habituation with random-dot patterns in which regions moved in opposite directions
(Wattam-Bell 1996, two papers).

What was found. Newborns consistently looked longer at a moving pattern (rotating or translating)
than at the same pattern stationary, but after habituation to one direction of rotation showed no
novelty response to the opposite direction. One-month-olds told moving from static dots (at 10
deg/s or faster) and coherent from incoherent motion (at 21 deg/s or slower), but gave no evidence
of telling opposite directions apart at any speed from 1 to 43 deg/s. At 6 to 8 weeks infants told
a field split into opposite-moving regions from a uniform field, but still did not tell uniform
leftward from uniform rightward motion.

Status. before-experience for "something changed here versus nothing changed". Direction is a
later addition (sections 3 and 4).

Dispute. None about the newborn result. The 1-month null could reflect failure to use direction to
split the field rather than blindness to direction; the uniform-field control argues the limit is
real for looking behaviour.

Bears on. The motion or change extractor: the human start is an unsigned "this region changed"
signal; a signed change such as Location +2 versus Location -2 for a local region is not available
to looking behaviour until about 6 to 8 weeks.

References.
- Slater A, Morison V, Town C, Rose D (1985). Movement perception and identity constancy in the
  new-born baby. British Journal of Developmental Psychology 3:211-220.
  DOI 10.1111/j.2044-835x.1985.tb00974.x [abstract]
- Wattam-Bell J (1996). Visual motion processing in one-month-old infants: preferential looking
  experiments. Vision Research 36(11):1671-1677. DOI 10.1016/0042-6989(95)00236-7. PMID 8759467
  [abstract]
- Wattam-Bell J (1996). Visual motion processing in one-month-old infants: habituation
  experiments. Vision Research 36(11):1679-1685. DOI 10.1016/0042-6989(95)00237-5. PMID 8759468
  [abstract]

## 2. At birth: the eyes follow a drifting whole field, and pursue a single target in short segments

What was done. Human newborns, eye movements recorded by electro-oculography to a single moving
target and to a moving striped field (Kremenitzer et al. 1979). Infants 6 to 27 weeks, coherence
thresholds for OKN and for preferential looking with matched random-dot displays (Mason et al.
2003). Infants 6, 12 and 18 weeks, OKN to uniform dot motion (Banton and Bertenthal 1996). 24
infants aged 3 to 35 weeks, OKN with one eye covered (Naegele and Held 1982).

What was found. Every alert newborn showed smooth pursuit of a single target, but for less than 15
percent of viewing time; pursuit velocity rose with target speed up to 19 deg/s and vanished above
32 deg/s. OKN to the whole field was present at all field speeds up to 40 deg/s. OKN direction
thresholds (20 to 25 percent coherent dots) did not improve between 6 and 27 weeks, while
preferential-looking thresholds started higher and improved with age, which the authors take as two
separate direction mechanisms. With one eye covered, OKN is stronger for motion toward the nose
until about 5 months.

Status. before-experience (whole-field following and rudimentary pursuit are present in the first
days).

Dispute. Whether newborn OKN is purely subcortical is debated: two infants who had one cerebral
hemisphere removed in the first year showed markedly asymmetric binocular OKN (Braddick et al.
1992).

Bears on. An egocentric view needs something that holds the image still while the agent moves.
The human start includes a direction-signed whole-field following reflex that is separate from,
and earlier than, direction-signed motion of local regions.

References.
- Kremenitzer JP, Vaughan HG, Kurtzberg D, Dowling K (1979). Smooth-pursuit eye movements in the
  newborn infant. Child Development 50(2):442-448. PMID 487885 [abstract]
- Mason AJS, Braddick OJ, Wattam-Bell J (2003). Motion coherence thresholds in infants: different
  tasks identify at least two distinct motion systems. Vision Research 43(10):1149-1157.
  DOI 10.1016/s0042-6989(03)00077-4. PMID 12705955 [abstract]
- Banton T, Bertenthal BI (1996). Infants' sensitivity to uniform motion. Vision Research
  36(11):1633-1640. DOI 10.1016/0042-6989(95)00216-2. PMID 8759464 [abstract]
- Naegele JR, Held R (1982). The postnatal development of monocular optokinetic nystagmus in
  infants. Vision Research 22(3):341-346. DOI 10.1016/0042-6989(82)90149-3. PMID 7090188 [abstract]
- Braddick O, Atkinson J, Hood B, Harkness W, Jackson G, Vargha-Khadem F (1992). Possible
  blindsight in infants lacking one cerebral hemisphere. Nature 360:461-463.
  DOI 10.1038/360461a0. PMID 1448169 [abstract]

## 3. Cortical direction selectivity in human infants appears between about 6 and 13 weeks

What was done. Human infants followed longitudinally, direction-reversal VEP at 5 and 20 deg/s
(Wattam-Bell 1991). Infants 4 to 18 weeks, orientation-reversal and direction-reversal VEPs in the
same infants with dots and gratings (Braddick et al. 2005). 17 healthy infants born before 32
weeks of gestation and 26 term infants, same two VEPs at 2 to 4 months corrected age (Birtles et
al. 2007).

What was found. Direction-specific responses first appeared at a median of 74 days for 5 deg/s and
90 days for 20 deg/s. Fewer than 25 percent of infants under 7 weeks showed them, rising to 80
percent or more at 11 to 13 weeks, for dots and gratings alike. Orientation-specific responses
were present throughout 4 to 18 weeks and emerge at about 6 weeks (Braddick et al. 1986), so
direction selectivity is a separate and later development. Between 10 and 13 weeks the range of
speeds over which direction is discriminated widens at both ends. In preterm infants tested at the
same age from conception, orientation responses matched term infants but direction responses were
smaller.

Status. unknown. The onset age is well replicated, but no human study separates exposure from
maturation. The preterm result shows extra weeks of exposure did not bring direction responses
forward, but prematurity may itself damage the pathway, so it is not decisive.

Dispute. None about the timetable. Whether the 1-month absence is absence of the mechanism or of a
measurable signal is open: at 7 weeks brain imaging already shows cortical areas that respond more
to coherent flow than to random motion (section 14).

Bears on. The motion extractor: a per-region signed direction signal is not part of the human
starting state; it appears after the orientation signal and first for slow speeds.

References.
- Wattam-Bell J (1991). Development of motion-specific cortical responses in infancy. Vision
  Research 31(2):287-297. DOI 10.1016/0042-6989(91)90119-p. PMID 2017889 [abstract]
- Braddick O, Birtles D, Wattam-Bell J, Atkinson J (2005). Motion- and orientation-specific
  cortical responses in infancy. Vision Research 45(25-26):3169-3179.
  DOI 10.1016/j.visres.2005.07.021. PMID 16137739 [abstract]
- Braddick OJ, Wattam-Bell J, Atkinson J (1986). Orientation-specific cortical responses develop
  in early infancy. Nature 320:617-619. DOI 10.1038/320617a0. PMID 3702994 [abstract]
- Birtles DB, Braddick OJ, Wattam-Bell J, Wilkinson AR, Atkinson J (2007). Orientation and
  motion-specific visual cortex responses in infants born preterm. Neuroreport 18(18):1975-1979.
  DOI 10.1097/WNR.0b013e3282f228c8. PMID 18007197 [abstract]

## 4. In ferrets and cats, cortical direction selectivity forms only with early experience of moving patterns; in mice it does not need it

What was done. Ferrets: optical imaging and single-unit recording at and after eye opening, in
normally reared and dark-reared animals (Li et al. 2006); visually naive ferrets shown a pattern
moving along one axis, or flashed, while cortex was imaged (Li et al. 2008). Cats reared in
stroboscopic light, which gives form but no visible motion: single-unit recording (Cynader and
Chernenko 1976) and behavioural thresholds (Pasternak and Leinen 1986). Mice: two-photon imaging
of single neurons just after eye opening, in normal and dark-reared animals (Rochefort et al.
2011). Macaques: single units in primary visual cortex from 6 days to 8 weeks (Hatta et al. 1998);
behavioural direction discrimination from 10 days to 3 years (Kiorpes and Movshon 2004). Humans:
patients deprived of pattern vision by a cataract in one or both eyes, from birth or from a later
age (Ellemberg et al. 2002).

What was found. In ferrets, orientation selectivity and ocular dominance were present at eye
opening but direction selectivity was not; it emerged over the following days and reached adult
level in about 2 weeks. Dark-reared ferrets had none, and later experience did not restore it. In
visually naive ferrets, training with a pattern moving along one axis rapidly produced direction
columns; training with a flashed pattern did not. Strobe-reared cats kept normal orientation
selectivity but lost nearly all direction selectivity, permanently; behaviourally they needed about
10 times threshold contrast to tell direction. In mice, by contrast, nearly all
orientation-selective neurons were direction selective just after eye opening, and dark rearing did
not prevent it. Macaque cortical neurons recorded between 6 days and 8 weeks were direction tuned,
with lower overall direction sensitivity during the first 4 weeks than in adults, and the youngest
monkeys tested behaviourally (from 10 days) oriented selectively to direction. Patients deprived
from early in life were impaired at discriminating the direction of global dot motion, more so
after deprivation of both eyes than of one; the sensitive period was very short.

Status. needs-early-experience in ferret and cat. before-experience in mouse. Macaque: present
within the first week of seeing.

Dispute. Species disagree, so the human case cannot be read off the animal data. The human
timetable (section 3) and the cataract result are compatible with the ferret pattern but do not
prove it.

Bears on. The motion extractor: there is direct evidence in two species that signed direction can
be built from exposure to moving patterns on top of an orientation signal that is already there.
That is a candidate for "learned from a simpler innate start" rather than "built in".

References.
- Li Y, Fitzpatrick D, White LE (2006). The development of direction selectivity in ferret visual
  cortex requires early visual experience. Nature Neuroscience 9(5):676-681. DOI 10.1038/nn1684.
  PMID 16604068 [abstract]
- Li Y, Van Hooser SD, Mazurek M, White LE, Fitzpatrick D (2008). Experience with moving visual
  stimuli drives the early development of cortical direction selectivity. Nature 456:952-956.
  DOI 10.1038/nature07417. PMID 18946471 [abstract]
- Cynader M, Chernenko G (1976). Abolition of direction selectivity in the visual cortex of the
  cat. Science 193:504-505. DOI 10.1126/science.941025. PMID 941025 [abstract]
- Pasternak T, Leinen LJ (1986). Pattern and motion vision in cats with selective loss of cortical
  directional selectivity. Journal of Neuroscience 6(4):938-945.
  DOI 10.1523/JNEUROSCI.06-04-00938.1986. PMID 3701416 [abstract]
- Rochefort NL, Narushima M, Grienberger C, Marandi N, Hill DN, Konnerth A (2011). Development of
  direction selectivity in mouse cortical neurons. Neuron 71(3):425-432.
  DOI 10.1016/j.neuron.2011.06.013. PMID 21835340 [abstract]
- Hatta S, Kumagami T, Qian J, Thornton M, Smith EL, Chino YM (1998). Nasotemporal directional bias
  of V1 neurons in young infant monkeys. Investigative Ophthalmology and Visual Science
  39(12):2259-2267. PMID 9804134 [abstract]
- Kiorpes L, Movshon JA (2004). Development of sensitivity to visual motion in macaque monkeys.
  Visual Neuroscience 21(6):851-859. DOI 10.1017/S0952523804216054. PMID 15733340 [abstract]
- Ellemberg D, Lewis TL, Maurer D, Brar S, Brent HP (2002). Better perception of global motion
  after monocular than after binocular deprivation. Vision Research 42(2):169-179.
  DOI 10.1016/s0042-6989(01)00278-4. PMID 11809471 [abstract]

## 5. Smooth pursuit gains strength over months 1 to 5 and becomes predictive for regular motion

What was done. Human infants at 1, 2 and 3 months tracking an oscillating wide pattern, eye and
head movement recorded (von Hofsten and Rosander 1996). Infants at 2, 3 and 5 months tracking a
small target moving sinusoidally or at constant speed with abrupt reversals (von Hofsten and
Rosander 1997). Infants 1 to 4 months, small spot at 4 to 32 deg/s (Phillips et al. 1997). Infants
7 to 14 weeks, targets from 2.5 to 35 degrees wide (Rosander and von Hofsten 2002).

What was found. Between 1 and 3 months the lag of gaze behind the pattern fell from 170 to 70 ms
and the delay to start tracking from 860 to 560 ms. Pursuit gain rose with age, most steeply up to
3 months. At 2 to 3 months lag was small for sinusoidal motion but large for motion with abrupt
reversals; at 5 months pursuit was ahead of the sinusoidal target. One-month-olds followed with a
mix of pursuit and catch-up saccades; by 4 months gain and the proportion of smooth tracking had
risen but were not adult. Smooth-tracking gain did not depend on target size.

Status. unknown for the cause of the improvement (no study manipulated exposure). The zero lag for
regular motion at 2 to 3 months shows that tracking is already driven by expected, not only
current, target position.

Dispute. None found.

Bears on. Tracking: the eye is kept on a moving patch by predicting its next position from its
recent motion, from about 2 months, and only for smooth motion. This is the earliest form of
next-tick prediction of a Location change in the human record.

References.
- von Hofsten C, Rosander K (1996). The development of gaze control and predictive tracking in
  young infants. Vision Research 36(1):81-96. DOI 10.1016/0042-6989(95)00054-4. PMID 8746245
  [abstract]
- von Hofsten C, Rosander K (1997). Development of smooth pursuit tracking in young infants.
  Vision Research 37(13):1799-1810. DOI 10.1016/s0042-6989(96)00332-x. PMID 9274766 [abstract]
- Phillips JO, Finocchio DV, Ong L, Fuchs AF (1997). Smooth pursuit in 1- to 4-month-old human
  infants. Vision Research 37(21):3009-3020. DOI 10.1016/s0042-6989(97)00107-7. PMID 9425516
  [abstract]
- Rosander K, von Hofsten C (2002). Development of gaze tracking of small and large objects.
  Experimental Brain Research 146(2):257-264. DOI 10.1007/s00221-002-1161-2. PMID 12195528
  [abstract]

---

# Part B. Depth

## 6. Optical expansion of a patch on a collision course draws looking at birth; avoidance responses are disputed

What was done. 20 human newborns aged 14 to 95 hours (mean 46.5), looking time to a striped disc
whose image expanded as on a collision course, expanded as on a path that would miss, or contracted
(Orioli et al. 2018). 24 infants aged 2 to 11 weeks shown expanding and contracting shadows, and 7
shown a real approaching thing (Ball and Tronick 1971). Infants 1 to 9 months, blink and posture to
expansion (Yonas et al. 1977).

What was found. Newborns looked longer at the collision-course expansion than at contraction (mean
17.3 s versus 12.8 s; t(19) = 3.06, p = .006) and longer than at expansion on a miss path
(t(19) = 5.14, p < .001). Defensive blinks were rare: 18 of 480 collision presentations. Ball and
Tronick reported an avoidance response and upset to symmetrical expansion, but not to asymmetrical
expansion or to contraction, at every age from 2 to 11 weeks. Yonas and colleagues, as described
by Orioli et al., argued that the postural changes of the youngest infants should not be counted
as defensive, and that defensive responses build up gradually over the first year.

Status. before-experience for a looking preference for symmetrical expansion. contested for any
built-in avoidance response.

Dispute. Ball and Tronick (and Bower) versus Yonas, as above; the newborn looking-time result does
not depend on that dispute because it does not use defensive behaviour as the measure.

Bears on. Saliency: symmetrical expansion of a region is a candidate built-in salience signal. The
human record does not support a built-in "this will hit me" computation.

References.
- Orioli G, Filippetti ML, Gerbino W, Dragovic D, Farroni T (2018). Trajectory discrimination and
  peripersonal space perception in newborns. Infancy 23(2):252-267. DOI 10.1111/infa.12207.
  PMID 29541001. PMCID PMC5836937 [fulltext]
- Ball W, Tronick E (1971). Infant responses to impending collision: optical and real. Science
  171:818-820. DOI 10.1126/science.171.3973.818. PMID 5541165 [abstract]
- Yonas A, Bechtold AG, Frankel D, Gordon FR, McRoberts G, Norcia A, Sternfels S (1977).
  Development of sensitivity to information for impending collision. Perception and Psychophysics
  21:97-104. DOI 10.3758/bf03198713 [secondary: described in Orioli et al. 2018 full text]

## 7. The timing of the blink to expansion shifts from an image-size rule to a time-to-contact rule at 22 to 30 weeks

What was done. 11 full-term infants tested at 22, 26 and 30 weeks with an expanding image that
approached at several constant speeds and constant accelerations; the moment of the blink was
compared with rules based on image angle, rate of angular growth, or time remaining (Kayed and van
der Meer 2007). 8 preterm infants at 26 weeks corrected age (Kayed et al. 2008).

What was found. Five infants already timed the blink by time remaining at 22 weeks; five switched
from an image-angle threshold to time remaining, and one from angular velocity to time remaining,
between 22 and 30 weeks. Infants using the angle rule blinked late on accelerating approaches. Of
the preterm infants, three used the angle rule, four the time rule, and one still used angular
velocity at 30 weeks.

Status. unknown (it changes after birth, between 5 and 7 months, but experience was not
manipulated).

Dispute. None found.

Bears on. Learned transforms on a distance channel: the first rule is a threshold on one image
quantity (size); the rule that works for all approaches (time until Distance reaches zero) comes
later.

References.
- Kayed NS, van der Meer A (2007). Infants' timing strategies to optical collisions: a
  longitudinal study. Infant Behavior and Development 30(1):50-59.
  DOI 10.1016/j.infbeh.2006.11.001. PMID 17292779 [abstract]
- Kayed NS, Farstad H, van der Meer AL (2008). Preterm infants' timing strategies to optical
  collisions. Early Human Development 84(6):381-388. DOI 10.1016/j.earlhumdev.2007.10.006.
  PMID 18023301 [abstract]

## 8. Edges and three-dimensional shape carried by motion alone are usable by 2 to 3 months; depth order at an edge by 5 months

What was done. Human infants. 2-month-olds (24 per experiment), habituation to a shape defined in
sparse random dots only by texture appearing and disappearing at its border and by relative motion
(Johnson and Mason 2002). 3-month-olds, forms invisible when stationary and visible only when
moving against identical texture (Kaufmann-Hayoz et al. 1986). 8-week-olds, moving random-dot
displays that specify a solid with or without an interior corner (Arterberry and Yonas 2000).
16-week-olds, a solid seen while it rotates or while the infant is moved around it, and stationary
views (Kellman and Short 1987). 4-month-olds, habituation to a shape from motion then test with a
stationary stereogram (Yonas et al. 1987). 5- and 7-month-olds, reaching to random-dot displays in
which texture appearing and disappearing was the only cue to which surface was in front (Granrud
et al. 1984).

What was found. Two-month-olds recognised the motion-defined shape when it was later shown in
luminance, and did so when only border appearance and disappearance of texture, or only relative
motion, was available. Three-month-olds discriminated motion-only forms and matched them to
stationary forms. Eight-week-olds looked longer at the solid with the novel corner structure, and a
partial-view control ruled out a local motion difference. At 16 weeks, continuous change of view
gave the solid's form whether the solid or the infant moved; several stationary binocular views
did not, even at 24 weeks. Only infants who already responded to binocular disparity transferred
from the motion-defined to the stereo-defined shape. At 5 and 7 months infants reached for the
region the dot motion placed in front.

Status. unknown (first shown at 2 months; there is no newborn test, and exposure was not
manipulated).

Dispute. None found for these results.

Bears on. Feature extraction: the earliest usable region boundary in human vision is where two
neighbouring patches move differently, or where texture is covered and uncovered, not where colour
or luminance changes at a static edge.

References.
- Johnson SP, Mason U (2002). Perception of kinetic illusory contours by two-month-old infants.
  Child Development 73(1):22-34. DOI 10.1111/1467-8624.00389. PMID 14717241 [abstract]
- Kaufmann-Hayoz R, Kaufmann F, Stucki M (1986). Kinetic contours in infants' visual perception.
  Child Development 57(2):292-299. DOI 10.1111/j.1467-8624.1986.tb00028.x. PMID 3956314 [abstract]
- Arterberry ME, Yonas A (2000). Perception of three-dimensional shape specified by optic flow by
  8-week-old infants. Perception and Psychophysics 62(3):550-556. DOI 10.3758/bf03212106.
  PMID 10909245 [abstract]
- Kellman PJ, Short KR (1987). Development of three-dimensional form perception. Journal of
  Experimental Psychology: Human Perception and Performance 13(4):545-557.
  DOI 10.1037//0096-1523.13.4.545. PMID 2965746 [abstract]
- Yonas A, Arterberry ME, Granrud CE (1987). Four-month-old infants' sensitivity to binocular and
  kinetic information for three-dimensional-object shape. Child Development 58(4):910-917.
  PMID 3608662 [abstract]
- Granrud CE, Yonas A, Smith IM, Arterberry ME, Glicksman ML, Sorknes AC (1984). Infants'
  sensitivity to accretion and deletion of texture as information for depth at an edge. Child
  Development 55(4):1630-1636. PMID 6488967 [abstract]

## 9. Depth from motion parallax is first shown at about 16 weeks and goes with the growth of smooth pursuit

What was done. 11 human infants followed from 8 to 29 weeks, one eye covered, habituation to a
translating random-dot pattern that adults see as a corrugated surface, then tests with the depth
reversed or flat (Nawrot et al. 2009). Infants 8 to 20 weeks given the parallax task, a pursuit
task and a following-response task in one session (Nawrot and Nawrot 2013). 99 infants at about 2,
4 and 5 months, eye tracking of vergence to radially expanding and contracting dot flow (Nawrot
and Nawrot 2019).

What was found. Looking recovered to the depth-reversed pattern by 16 weeks. Sensitivity to
parallax and pursuit quality both rose with age, and the authors tie the first to the second,
because in adults and monkeys a pursuit signal is what tells near from far in parallax. Contracting
flow produced the eyes turning outward in about 70 percent of infants from 2 months; expanding
flow produced inward turning in about 57 percent, a weaker effect.

Status. unknown (first shown at 16 weeks; depends on another developing system).

Dispute. The 2009 authors word the result cautiously ("may be sensitive ... by 16 weeks").

Bears on. Depth from the agent's own sideways movement is not a starting capacity in humans and
needs a signal about the eye's own movement. A robot's depth sensor supplies from the first tick
what the infant lacks for about 4 months.

References.
- Nawrot E, Mayo SL, Nawrot M (2009). The development of depth perception from motion parallax in
  infancy. Attention, Perception and Psychophysics 71(1):194-199. DOI 10.3758/APP.71.1.194.
  PMID 19304609 [abstract]
- Nawrot E, Nawrot M (2013). The role of eye movements in depth from motion parallax during
  infancy. Journal of Vision 13(14):15. DOI 10.1167/13.14.15. PMID 24353309 [abstract]
- Nawrot E, Nawrot M (2019). Convergence and divergence to radial optic flow in infancy. Journal
  of Vision 19(13):6. DOI 10.1167/19.13.6. PMCID PMC6996593 [fulltext]

## 10. Binocular disparity becomes usable abruptly at about 16 weeks (range about 10 to 19 weeks)

What was done. Human infants. Two-choice preferential looking between a stereogram with disparity
and one without, tested repeatedly (Held et al. 1980; Birch et al. 1982, 1983, 1985). A moving
contour defined only by disparity in a dynamic random-dot stereogram (Fox et al. 1980). VEPs to
dynamic random-dot stereograms and correlograms (Petrig et al. 1981; Braddick and Atkinson 1983).
Preference between gratings that match in the two eyes and gratings at right angles in the two eyes
(Shimojo et al. 1986). Eye alignment, convergence and fusion preference from 2 to 21 weeks (Thorn
et al. 1994).

What was found. Stereopsis was first demonstrable at a mean of 16 weeks, and by 21 weeks infants
resolved 1 minute of arc or better: far faster than the growth of acuity. The other methods agree:
3.5 to 6 months (moving stereo contour), 10 to 19 weeks (VEP), median 13 weeks for the first
binocular VEP, 4.1 months in 44 infants followed longitudinally. Few infants under 4 months
discriminated; about 82 percent did at 4 months and nearly all at 5 to 6 months. Crossed
disparities (nearer than fixation) come in before uncrossed. Before about 3.5 months infants
preferred the display with different orientations in the two eyes, then switched within a few weeks
to preferring the matching one, as if the two eyes' images were simply summed before that age.
Keeping the display within range despite poor convergence did not change the onset age, and fusion
(12.8 +/- 3.3 weeks) and full convergence (13.7 +/- 3.2 weeks) come in together, so the limit is
in the cortex, not in pointing the eyes.

Status. needs-early-experience (see section 11 for the evidence on exposure).

Dispute. None about the timetable. Shimojo et al. also propose a neuronal account of the switch:
model excluded.

Bears on. Location relative to the agent: a metric distance signal from two eyes is absent for the
first 3 to 4 months of human life and then switches on within weeks.

References.
- Held R, Birch E, Gwiazda J (1980). Stereoacuity of human infants. Proceedings of the National
  Academy of Sciences USA 77(9):5572-5574. DOI 10.1073/pnas.77.9.5572. PMID 6933571 [abstract]
- Fox R, Aslin RN, Shea SL, Dumais ST (1980). Stereopsis in human infants. Science 207:323-324.
  DOI 10.1126/science.7350666. PMID 7350666 [abstract]
- Petrig B, Julesz B, Kropfl W, Baumgartner G, Anliker M (1981). Development of stereopsis and
  cortical binocularity in human infants: electrophysiological evidence. Science 213:1402-1405.
  DOI 10.1126/science.7268443. PMID 7268443 [abstract]
- Braddick OJ, Atkinson J (1983). Some recent findings on the development of human binocularity:
  a review. Behavioural Brain Research 10(1):141-150. DOI 10.1016/0166-4328(83)90160-2.
  PMID 6357224 [abstract]
- Birch EE, Gwiazda J, Held R (1982). Stereoacuity development for crossed and uncrossed
  disparities in human infants. Vision Research 22(5):507-513. DOI 10.1016/0042-6989(82)90108-0.
  PMID 6981241 [abstract]
- Birch EE, Gwiazda J, Held R (1983). The development of vergence does not account for the onset
  of stereopsis. Perception 12(3):331-336. DOI 10.1068/p120331. PMID 6669459 [abstract]
- Birch EE, Shimojo S, Held R (1985). Preferential-looking assessment of fusion and stereopsis in
  infants aged 1-6 months. Investigative Ophthalmology and Visual Science 26(3):366-370.
  PMID 3972517 [abstract]
- Shimojo S, Bauer J, O'Connell KM, Held R (1986). Pre-stereoptic binocular vision in infants.
  Vision Research 26(3):501-510. DOI 10.1016/0042-6989(86)90193-8. PMID 3727415 [abstract]
- Thorn F, Gwiazda J, Cruz AA, Bauer JA, Held R (1994). The development of eye alignment,
  convergence, and sensory binocularity in young infants. Investigative Ophthalmology and Visual
  Science 35(2):544-553. PMID 8113005 [abstract]

## 11. The onset of binocular function is set by weeks of visual exposure, not by age from conception

What was done. 15 preterm human infants (born at 27 to 34 weeks, mean 31.3) and 15 full-term
infants (mean 39.1 weeks), tested repeatedly with the correlogram VEP that requires binocular
neurons, and with an ordinary pattern-reversal VEP as a marker of pathway maturation (Jando et al.
2012). 152 children whose eyes became misaligned before age 5, stereoacuity related to age of onset
(Fawcett et al. 2005). 24 adults who had had convergent misalignment at different ages, transfer
of a tilt aftereffect between the eyes (Banks et al. 1975). Infant macaques: single units in
primary visual cortex with different images in the two eyes, from postnatal day 6 (Chino et al.
1997); preferential looking to random-dot stereograms in 11 infant monkeys (O'Dell and Boothe
1997).

What was found. Counted from birth, binocular responses began at 4.07 months in preterm and 3.78
months in full-term infants (no difference, p = .57). Counted from conception, preterm infants were
about 1.5 months early (1.99 versus 3.50 months adjusted age, p < .001). The pattern-reversal
latency, by contrast, followed age from conception and was not advanced by the extra exposure. In
children, the period in which misalignment destroys stereopsis begins soon after birth, peaks at
3.5 months and lasts to at least 4.6 years; an earlier study placed the most vulnerable period at
1 to 3 years. In macaques an adult-like proportion of cortical neurons was already sensitive to
disparity on day 6, weeks before monkeys respond to stereograms (all 11 by 8 weeks), but those
neurons were weakly responsive and tuned to coarse patterns.

Status. needs-early-experience (human preterm comparison, plus the clinical sensitive period).
The macaque neurons show that the two-eye wiring itself is before-experience or nearly so; what
exposure sets is the point at which it becomes usable.

Dispute. The preterm study has 15 infants per group and has not, as far as this search found, been
repeated by another laboratory.

Bears on. A two-sensor distance signal: the raw combination is wired early, but it becomes a
usable depth channel only after weeks of correlated input from both eyes.

References.
- Jando G, Miko-Barath E, Marko K, Hollody K, Torok B, Kovacs I (2012). Early-onset binocularity
  in preterm infants reveals experience-dependent visual development in humans. Proceedings of the
  National Academy of Sciences USA 109(27):11049-11052. DOI 10.1073/pnas.1203096109. PMID 22711824.
  PMCID PMC3390849 [fulltext]
- Fawcett SL, Wang YZ, Birch EE (2005). The critical period for susceptibility of human
  stereopsis. Investigative Ophthalmology and Visual Science 46(2):521-525.
  DOI 10.1167/iovs.04-0175. PMID 15671277 [abstract]
- Banks MS, Aslin RN, Letson RD (1975). Sensitive period for the development of human binocular
  vision. Science 190:675-677. DOI 10.1126/science.1188363. PMID 1188363 [abstract]
- Chino YM, Smith EL, Hatta S, Cheng H (1997). Postnatal development of binocular disparity
  sensitivity in neurons of the primate visual cortex. Journal of Neuroscience 17(1):296-307.
  DOI 10.1523/jneurosci.17-01-00296.1997. PMID 8987756 [abstract]
- O'Dell C, Boothe RG (1997). The development of stereoacuity in infant rhesus monkeys. Vision
  Research 37(19):2675-2684. DOI 10.1016/s0042-6989(97)00080-1. PMID 9373667 [abstract]

## 12. Static pictorial depth cues (interposition, cast shadow, perspective, shading, line junctions) come last, at 5 to 7 months

What was done. Human infants, preferential reaching with one eye covered so that binocular cues
cannot be used. A photograph of a slanted window frame (Yonas et al. 1978). A flat display drawn as
three overlapping surfaces (Granrud and Yonas 1984). Two things with cast shadows placing them at
different distances (Yonas and Granrud 2006). Pooled analysis of 16 samples, 475 infants aged 5 to
5.5 months (Kavsek et al. 2009). Habituation with transfer from shading to line junctions (Tsuruhara
et al. 2010). 3-month-olds, looking at arrays of small patterns that adults see as shaded blocks
(Bhatt and Waters 1998). A review of looking-time studies (Kavsek et al. 2012).

What was found. Infants of 26 to 30 weeks reached to the pictorially nearer side of the window
photograph; infants of 20 to 22 weeks did not, although they reached correctly to a really slanted
window. Seven-month-olds, not 5-month-olds, reached to the pictorially nearer surface with
interposition and with cast shadows. Pooled over 475 five-month-olds there is a reliable effect
(more consistent reaching to the pictorially nearer side with one eye than with two, p < .001),
although most single studies found nothing. Six- to 7-month-olds, not 4- to 5-month-olds, transferred a shape between
shading and line-junction cues. Three-month-olds do respond to changes in shading-like patterns.

Status. contested (onset age).

Dispute. Looking-time studies report responses at 3 to 5 months; reaching studies and
cue-transfer studies put the ability at 6 to 7 months. The 2012 review by authors from the
reaching tradition concludes that the early looking results may be responses to flat image
differences rather than to depth. No study manipulated exposure.

Bears on. Depth from a single static image is the last depth source to appear and comes after
months of depth from motion and from two eyes; nothing suggests it needs to be built in.

References.
- Yonas A, Cleaves WT, Pettersen L (1978). Development of sensitivity to pictorial depth. Science
  200:77-79. DOI 10.1126/science.635576. PMID 635576 [abstract]
- Granrud CE, Yonas A (1984). Infants' perception of pictorially specified interposition. Journal
  of Experimental Child Psychology 37(3):500-511. DOI 10.1016/0022-0965(84)90073-0. PMID 6747545
  [abstract]
- Yonas A, Granrud CE (2006). Infants' perception of depth from cast shadows. Perception and
  Psychophysics 68(1):154-160. DOI 10.3758/bf03193665. PMID 16617839 [abstract]
- Kavsek M, Granrud CE, Yonas A (2009). Infants' responsiveness to pictorial depth cues in
  preferential-reaching studies: a meta-analysis. Infant Behavior and Development 32(3):245-253.
  DOI 10.1016/j.infbeh.2009.02.001. PMID 19328557 [abstract]
- Kavsek M, Yonas A, Granrud CE (2012). Infants' sensitivity to pictorial depth cues: a review
  and meta-analysis of looking studies. Infant Behavior and Development 35(1):109-128.
  DOI 10.1016/j.infbeh.2011.08.003. PMID 21893347 [abstract]
- Tsuruhara A, Sawada T, Kanazawa S, Yamaguchi MK, Corrow S, Yonas A (2010). The development of
  the ability of infants to utilize static cues to create and access representations of object
  shape. Journal of Vision 10(12):2. DOI 10.1167/10.12.2. PMID 21047734 [abstract]
- Bhatt RS, Waters SE (1998). Perception of three-dimensional cues in early infancy. Journal of
  Experimental Child Psychology 70(3):207-224. DOI 10.1006/jecp.1998.2458. PMID 9742180 [abstract]

## 13. Newborns respond to real size and real shape across changes of distance and slant

What was done. Human newborns, familiarisation to one solid shown at several distances (so its
image size varied), then a choice between that solid and one of a different real size (Slater et
al. 1990). Newborns familiarised to one flat shape at several slants, then tested with a different
shape (Slater and Morison 1985). 4-month-olds, habituation to a disc at one distance and test with
two discs at a new distance, one matching in real size and one in image size (Granrud 2006).

What was found. With no familiarisation, newborn looking followed image size alone. After
familiarisation across distances, newborns strongly preferred the solid of a different real size;
after familiarisation across slants they preferred the different real shape. Four-month-olds
looked longer at the disc of novel real size than at the disc of novel image size.

Status. before-experience (newborn result, two studies from one laboratory, plus an earlier report
the 1990 abstract cites as Granrud 1987).

Dispute. None found, but the result is in tension with section 10: it requires some distance
signal in the first days, long before binocular disparity. The studies do not identify which signal
(eye convergence, focus, or motion of the image as the infant or the display moves are the
candidates).

Bears on. Feature extraction with a location relative to the agent: a coarse distance signal good
enough to rescale image size seems to be available at the start, even though fine depth is not.

References.
- Slater A, Mattock A, Brown E (1990). Size constancy at birth: newborn infants' responses to
  retinal and real size. Journal of Experimental Child Psychology 49(2):314-322.
  DOI 10.1016/0022-0965(90)90061-c. PMID 2332727 [abstract]
- Slater A, Morison V (1985). Shape constancy and slant perception at birth. Perception
  14(3):337-344. DOI 10.1068/p140337. PMID 4088795 [abstract]
- Granrud CE (2006). Size constancy in infants: 4-month-olds' responses to physical versus retinal
  image size. Journal of Experimental Psychology: Human Perception and Performance 32(6):1398-1404.
  DOI 10.1037/0096-1523.32.6.1398. PMID 17154780 [abstract]

---

# Part C. Optic flow and the infant's own movement

## 14. At 3 days, a field that flows as in forward travel raises stepping; at 7 weeks, several cortical areas prefer coherent flow

What was done. 48 human newborns (mean age 93 hours) held in the air above a surface onto which a
pattern was projected: moving toward them at 23 deg/s as the ground would in forward travel,
rotating, or static; steps counted over 1 minute (Barbu-Roth et al. 2009). 16 infants scanned
awake (mean age 7.7 weeks, 12 with full data), coherent dot flow versus random dot motion with the
same local speeds (Biagi et al. 2015). Earlier work on newborn posture and flow past the sides of
the face (Jouen et al. 2000).

What was found. Newborns made more air steps with the forward-travel flow (mean 8.6) than with the
static pattern (5.5; d = 0.45) or the rotating pattern (5.9; d = 0.35); rotation did not differ
from static. At 7 weeks, areas along the motion pathway (the middle temporal complex, a medial
parieto-occipital area, a posterior insular area that in adults also takes vestibular input, and
neighbours) responded more to coherent flow than to random motion; primary visual cortex did not
distinguish them. Barbu-Roth and colleagues describe the Jouen study as showing that newborns
respond to flow moving past each side of the face.

Status. before-experience for a coupling between whole-field flow and the stepping pattern.
unknown for the 7-week cortical result (seven weeks of seeing had already occurred, and the authors
say a few weeks of experience may be sufficient).

Dispute. None found. A later attempt by the same group to enhance treadmill stepping with projected
flow found no effect (Barbu-Roth et al. 2021, Frontiers in Psychology 12:665306, read as abstract).

Bears on. The link between the agent's own action and the image change it produces: a crude
association between "ground flows backward" and the locomotor pattern exists before any travel.

References.
- Barbu-Roth M, Anderson DI, Despres A, Provasi J, Cabrol D, Campos JJ (2009). Neonatal stepping
  in relation to terrestrial optic flow. Child Development 80(1):8-14.
  DOI 10.1111/j.1467-8624.2008.01241.x. PMID 19236388. PMCID PMC2709813 [fulltext]
- Biagi L, Crespi SA, Tosetti M, Morrone MC (2015). BOLD response selective to flow-motion in very
  young infants. PLoS Biology 13(9):e1002260. DOI 10.1371/journal.pbio.1002260. PMID 26418729.
  PMCID PMC4587790 [fulltext]
- Jouen F, Lepecq JC, Gapenne O, Bertenthal BI (2000). Optic flow sensitivity in neonates. Infant
  Behavior and Development 23:271-284. DOI 10.1016/s0163-6383(01)00044-3 [secondary: described in
  Barbu-Roth et al. 2009 full text]

## 15. Before locomotion, heading is discriminated only coarsely, and sensitivity to radial flow improves from 2 to 8 months

What was done. Human infants. 3- to 6-month-olds, discrimination between dot-flow patterns that
simulate travel in different directions (Gilmore et al. 2004); 4-month-olds, the same in two
procedures (Gilmore and Rettke 2003). 4- to 6-month-olds and adults, VEPs to direction-reversing
translation, rotation and radial flow (Gilmore et al. 2007). Infants at 2, 4, 6, 8 and 10 months
(11 per age) and 7 followed longitudinally, preferential looking with radial flow of varying
coherence (Brosseau-Lachaine et al. 2008). 3- and 4-month-olds, VEPs to expansion and contraction
(Shirai et al. 2009). 26 infants of 4 to 5 months, high-density responses to global motion and
global form (Wattam-Bell et al. 2010).

What was found. Most infants told two simulated headings apart only when they differed by more
than about 22 degrees (more than 32 degrees in the 4-month study), with little improvement from 3
to 6 months. Infants' evoked response waveforms did not differ between flow types and were largest
and most reliable for uniform translation; adults' responses singled out radial flow. Coherence thresholds for expanding flow
improved steadily over the first 8 months, and expansion was detected better than contraction. An
adult-like difference between cortical responses to expansion and contraction appeared at 4 months
but not at 3. At 4 to 5 months 25 of 26 infants gave a response to global motion and 13 of 26 to
global form.

Status. unknown (the authors of the heading studies suggest it may depend on locomotor
experience, which section 16 tests for posture, not for heading).

Dispute. None found.

Bears on. Self-motion from the image: uniform drift is handled first; reading the direction of
travel from the pattern of flow is poor for at least the first 6 months.

References.
- Gilmore RO, Baker TJ, Grobman KH (2004). Stability in young infants' discrimination of optic
  flow. Developmental Psychology 40(2):259-270. DOI 10.1037/0012-1649.40.2.259. PMID 14979765
  [abstract]
- Gilmore RO, Rettke HJ (2003). Four-month-olds' discrimination of optic flow patterns depicting
  different directions of observer motion. Infancy 4:177-200. DOI 10.1207/s15327078in0402_02
  [abstract]
- Gilmore RO, Hou C, Pettet MW, Norcia AM (2007). Development of cortical responses to optic flow.
  Visual Neuroscience 24(6):845-856. DOI 10.1017/S0952523807070769. PMID 18093371 [abstract]
- Brosseau-Lachaine O, Casanova C, Faubert J (2008). Infant sensitivity to radial optic flow
  fields during the first months of life. Journal of Vision 8(4):5. DOI 10.1167/8.4.5.
  PMID 18484844 [abstract]
- Shirai N, Birtles D, Wattam-Bell J, Yamaguchi MK, Kanazawa S, Atkinson J, Braddick O (2009).
  Asymmetrical cortical processing of radial expansion/contraction in infants and adults.
  Developmental Science 12(6):946-955. DOI 10.1111/j.1467-7687.2009.00839.x. PMID 19840050
  [abstract]
- Wattam-Bell J, Birtles D, Nystrom P, von Hofsten C, Rosander K, Anker S, Atkinson J, Braddick O
  (2010). Reorganization of global form and motion processing during human visual development.
  Current Biology 20(5):411-415. DOI 10.1016/j.cub.2009.12.020. PMID 20171101 [abstract]

## 16. Postural use of flow at the edges of the field is produced by self-produced locomotion

What was done. Human infants seated in a room whose walls move while the floor stays still;
postural sway measured. Four ages, 5, 7, 9 and 13 months, walls oscillating (Bertenthal et al.
1997). 8.5-month-olds who were not yet moving, who were not yet crawling but used a wheeled walker,
or who crawled; whole room or side walls only moved (Higgins et al. 1996; Uchiyama et al. 2008,
study 1). Infants of 29 to 32 weeks who could not yet move themselves, randomly assigned to 15 days
of 10-minute sessions driving a powered cart by joystick (11 infants) or to no training (12)
(Uchiyama et al. 2008, study 2). Crawling experience and avoidance of a visible drop (Campos et
al. 1992). 9-month-olds at the edge of a gap while sitting or crawling (Adolph 2000).

What was found. Sway was scaled to the frequency and amplitude of wall motion even before infants
could sit alone, and the scaling sharpened while they learned to sit. Movement of the whole room
moved all infants (sway-to-wall correlations about .50 to .61 in every group). Movement of the
side walls alone moved crawlers (.47) more than infants who were not yet moving (.25). After cart
training the side-wall correlation rose from .39 to .52, while in untrained infants it went from
.39 to .33 (interaction p < .03). Wariness of a visible drop tracked the duration of locomotor
experience, not age, and appeared in infants given walkers. Nine-month-olds who avoided a risky gap
when sitting went over the same gap when crawling, a posture they had less practice in.

Status. learned (random assignment of experience changed the response).

Dispute. The cart study's emotion coding had modest agreement between coders (kappa .61) and the
authors note maturation may also contribute; the posture result does not depend on the emotion
coding.

Bears on. Learned transforms conditioned on the agent's own action: which part of the flow field
means "I am moving" is acquired by moving, and what is learned in one posture does not carry over
to another.

References.
- Uchiyama I, Anderson DI, Campos JJ, Witherington D, Frankel CB, Lejeune L, Barbu-Roth M (2008).
  Locomotor experience affects self and emotion. Developmental Psychology 44(5):1225-1231.
  DOI 10.1037/a0013224. PMID 18793056. PMCID PMC4067245 [fulltext]
- Higgins CI, Campos JJ, Kermoian R (1996). Effect of self-produced locomotion on infant postural
  compensation to optic flow. Developmental Psychology 32:836-841.
  DOI 10.1037/0012-1649.32.5.836 [abstract]
- Bertenthal BI, Rose JL, Bai DL (1997). Perception-action coupling in the development of visual
  control of posture. Journal of Experimental Psychology: Human Perception and Performance
  23(6):1631-1643. DOI 10.1037//0096-1523.23.6.1631. PMID 9425672 [abstract]
- Campos JJ, Bertenthal BI, Kermoian R (1992). Early experience and emotional development: the
  emergence of wariness of heights. Psychological Science 3:61-64.
  DOI 10.1111/j.1467-9280.1992.tb00259.x [abstract]
- Adolph KE (2000). Specificity of learning: why infants fall over a veritable cliff.
  Psychological Science 11(4):290-295. DOI 10.1111/1467-9280.00258. PMID 11273387 [abstract]

## 17. At 16 weeks, image displacement caused by the infant's own movement is told apart from displacement caused by a moving thing

TOP-DOWN FRAMING FLAGGED (the authors interpret the result as perception of objects; only the
looking-time result is used).

What was done. Human 16-week-olds, habituation looking time. Either the infant was moved around a
stationary display, or the display moved in front of a stationary infant, or the display was moved
so as to keep a constant position relative to the moving infant. The display was two visible
pieces above and below an occluder (Kellman et al. 1987).

What was found. Displacement of the image produced only by moving the infant gave looking levels
like those to a stationary display. A display that really moved, even when it produced no
displacement relative to the infant, gave looking levels like those to moving displays. The two
visible pieces were treated as one connected piece only when they really moved together, not when
the same image displacement came from the infant's movement.

Status. unknown (present at 16 weeks in infants who cannot yet move themselves about; not tested
earlier; exposure not manipulated).

Dispute. None found; a single study.

Bears on. The motion extractor in a moving view: by 16 weeks the human system has already
subtracted image motion due to its own displacement before using motion to group surfaces. The
infants were moved by the experimenters and did not move themselves, so a copy of a self-generated
motor command cannot be the only source of that correction.

References.
- Kellman PJ, Gleitman H, Spelke ES (1987). Object and observer motion in the perception of
  objects by infants. Journal of Experimental Psychology: Human Perception and Performance
  13(4):586-593. DOI 10.1037//0096-1523.13.4.586. PMID 2965750 [abstract]

---

# Part D. Splitting the scene into separate things

## 18. Two visible pieces that move together behind an occluder are treated as one piece at 2 to 4 months

TOP-DOWN FRAMING FLAGGED (Kellman and Spelke take this as evidence for an innate conception of
objects; only the looking-time results are used).

What was done. Human infants, habituation to two pieces visible above and below an occluding
block, then looking at one connected piece versus two pieces with a gap. 4-month-olds with pieces
moving sideways together (Kellman and Spelke 1983); 4-month-olds with pieces moving in depth or
vertically (Kellman et al. 1986); 2-month-olds (Johnson and Aslin 1995; Johnson 2004).

What was found. Four-month-olds habituated to pieces that moved together later looked longer at
the two-piece display, that is, they had taken the moving pieces to be one. Movement toward and
away from the infant and vertical movement worked as well as sideways movement, so any shared rigid
translation is enough. Two months is the youngest age at which this has been found, and only under
easier conditions (a narrow occluder with aligned pieces). Two-month-olds discriminated the
direction of the pieces' motion in every condition, including those where they did not treat the
pieces as one, so detecting the motion is not sufficient for joining them; 4-month-olds were
markedly better at joining.

Status. unknown for the 2-to-4-month improvement (see section 19 for birth and section 20 for
what drives it).

Dispute. See sections 19 and 20.

Bears on. Tracking and grouping: the earliest grouping rule in the human record is "regions with
the same Location change at the same time are one group", across a gap.

References.
- Kellman PJ, Spelke ES (1983). Perception of partly occluded objects in infancy. Cognitive
  Psychology 15(4):483-524. DOI 10.1016/0010-0285(83)90017-8. PMID 6641127 [secondary: no abstract
  exists; described in the abstracts of Kellman et al. 1986 and Kellman et al. 1987]
- Kellman PJ, Spelke ES, Short KR (1986). Infant perception of object unity from translatory
  motion in depth and vertical translation. Child Development 57(1):72-86. PMID 3948595 [abstract]
- Johnson SP, Aslin RN (1995). Perception of object unity in 2-month-old infants. Developmental
  Psychology 31:739-745. DOI 10.1037/0012-1649.31.5.739 [secondary: described in Johnson et al.
  2008 full text]
- Johnson SP (2004). Development of perceptual completion in infancy. Psychological Science
  15(11):769-775. DOI 10.1111/j.0956-7976.2004.00754.x. PMID 15482449 [abstract]

## 19. Whether common motion joins pieces at birth is contested

What was done. Human newborns, the same habituation task. Standard displays with continuous motion
(Slater et al. 1990). Displays with stroboscopic (stepwise) motion, newborns of mean age 72 hours
(Valenza et al. 2006). Sparse displays in which the occluder itself was an illusory rectangle, and
standard displays (Valenza and Bulf 2011). Infants of about 3 weeks, a grating whose middle was
covered by a horizontal band, four groups of 8 (Kawabata et al. 1999).

What was found. Newborns in the 1990 study looked longer at the connected piece after habituation,
the opposite of 4-month-olds: they had taken the two visible pieces as two. With stroboscopic
motion, and again with sparse and standard displays in the 2011 study, newborns looked longer at
the two-piece display, as older infants do. Three-week-olds treated a covered grating as continuing
behind the band when the grating was coarse and the band narrow, and as two gratings when the
grating was fine and the band broad.

Status. contested.

Dispute. Slater's group: newborns see only the visible surfaces. Valenza's group: joining is
"operative from birth, given the right conditions", and earlier failures were failures to register
the motion. Johnson and colleagues reply that the stroboscopic result does not show joining,
because newborns may have treated the pieces and the occluder as a single thing.

Bears on. Whether "same motion means same group" needs to be given at the start or can be left to
form in the first two months. The human evidence does not settle it.

References.
- Slater A, Morison V, Somers M, Mattock A, Brown E, Taylor D (1990). Newborn and older infants'
  perception of partly occluded objects. Infant Behavior and Development 13:33-49.
  DOI 10.1016/0163-6383(90)90004-r [secondary: described in Johnson et al. 2008 full text and in
  the abstract of Valenza et al. 2006]
- Valenza E, Leo I, Gava L, Simion F (2006). Perceptual completion in newborn human infants. Child
  Development 77(6):1810-1821. DOI 10.1111/j.1467-8624.2006.00975.x. PMID 17107462 [abstract]
- Valenza E, Bulf H (2011). Early development of object unity: evidence for perceptual completion
  in newborns. Developmental Science 14(4):799-808. DOI 10.1111/j.1467-7687.2010.01026.x.
  PMID 21676099 [abstract]
- Kawabata H, Gyoba J, Inoue H, Ohtsubo H (1999). Visual completion of partly occluded grating in
  infants under 1 month of age. Vision Research 39(21):3586-3591.
  DOI 10.1016/s0042-6989(99)00060-7. PMID 10746128 [abstract]

## 20. Joining the pieces goes with where the infant looks, not with how well the infant detects motion

What was done. 20 human infants aged 58 to 97 days. Each did the two-pieces-behind-an-occluder
habituation task, a free-viewing task on the same display with eye tracking, a motion-direction
discrimination task and a pursuit task (Johnson et al. 2008). 22 three-month-olds given the
habituation task and a visual search task the same day (Amso and Johnson 2006).

What was found. As a group the 2- to 3-month-olds showed no preference (48 percent of looking to
the two-piece test). Individual scores were predicted by the share of eye movements aimed at the
moving pieces (regression weight .56, p < .05) and not by motion-direction discrimination (-.09) or
by overall amount of scanning. Three-month-olds who joined the pieces were also the ones who found
single odd targets in the search task.

Status. contested. The authors conclude that joining is assembled from the infant's own targeted
looking and is "neither abstract nor innate"; the evidence is correlational, so it is also
compatible with a third factor driving both.

Dispute. As stated. The authors' developmental account is a verbal model: model excluded, only the
experiment is reported.

Bears on. Saliency and selection: in the human infant, grouping across a gap depends on the
selection mechanism bringing both pieces into the tracked set, not on motion detection alone.

References.
- Johnson SP, Davidow J, Hall-Haro C, Frank MC (2008). Development of perceptual completion
  originates in information acquisition. Developmental Psychology 44(5):1214-1224.
  DOI 10.1037/a0013215. PMID 18793055. PMCID PMC2562345 [fulltext]
- Amso D, Johnson SP (2006). Learning by selection: visual search and object perception in young
  infants. Developmental Psychology 42(6):1236-1245. DOI 10.1037/0012-1649.42.6.1236.
  PMID 17087555 [abstract]

## 21. Static alignment, similar colour and texture, and good form join or separate surfaces late

TOP-DOWN FRAMING FLAGGED for Spelke et al. 1993 and von Hofsten and Spelke 1985.

What was done. Human infants. 3-, 5- and 9-month-olds and adults, displays in which colour and
texture similarity, smooth continuation of edges and simple overall form all agreed that there was
one thing or two; preferential looking (Spelke et al. 1993). Infants shown a stationary tall
rectangle whose middle was hidden by a narrow screen that then moved away to reveal a connected
rectangle or one with a gap (Craton 1996). 5-month-olds, reaching for two surfaces and a
background arranged in depth, with separation and motion varied (von Hofsten and Spelke 1985).
Newborns, flat patterns of separate elements, ten experiments (Farroni et al. 2000).

What was found. The static relations strongly determined adults' judgements, had no effect at 3
months and only weak effects at 5 and 9 months. A stationary partly hidden rectangle was treated as
connected by 6.5 months; the shape of its hidden part was not filled in until 8 months. Five-month-
olds reached for sets of surfaces that were connected and moved together as one unit, and treated
two surfaces as separate units when they were separated in depth or one moved relative to the
other; they did not simply reach for whatever was nearest, smallest or moving. Newborns do group
the separate elements of a flat pattern into a whole configuration.

Status. unknown from these studies alone; sections 22 and 23 show it is learned.

Dispute. The newborn flat-pattern grouping shows that similarity is registered at birth; the
later-developing step is using similarity and alignment to decide which surfaces belong to one
thing.

Bears on. Feature extraction: "connected regions of equal feature value" is, in the human record,
a later basis for carving the scene than common motion and separation in depth.

References.
- Spelke ES, Breinlinger K, Jacobson K, Phillips A (1993). Gestalt relations and object
  perception: a developmental study. Perception 22(12):1483-1501. DOI 10.1068/p221483.
  PMID 8090623 [abstract]
- Craton LG (1996). The development of perceptual completion abilities: infants' perception of
  stationary, partially occluded objects. Child Development 67(3):890-904. PMID 8706533 [abstract]
- von Hofsten C, Spelke ES (1985). Object perception and object-directed reaching in infancy.
  Journal of Experimental Psychology: General 114(2):198-212. DOI 10.1037//0096-3445.114.2.198.
  PMID 3159829 [abstract]
- Farroni T, Valenza E, Simion F, Umilta C (2000). Configural processing at birth: evidence for
  perceptual organisation. Perception 29(3):355-372. DOI 10.1068/p2858. PMID 10889944 [abstract]

## 22. A static boundary between two touching surfaces is found after brief prior exposure to one of them

What was done. Human 4.5-month-olds. A display of two touching solids that infants of this age do
not clearly treat as one unit or two. Before the test, infants saw one of the solids alone, or
solids similar to it; then a hand pulled one solid and the other either moved with it or stayed
behind, and looking time was compared (Needham 2001, six experiments; Needham et al. 2005, five
experiments, 100 infants; both build on Needham and Baillargeon 1998).

What was found. Having seen one solid alone beforehand, infants looked longer when the two then
moved together, that is, they had placed a boundary between them. The effect survived a change in
the solid's orientation but not a change in its surface features. Prior exposure to three
different solids that resembled the test solid also worked; two were not enough, three identical
ones were not enough, and three dissimilar ones were not enough.

Status. learned (exposure manipulated within minutes).

Dispute. None found.

Bears on. Acquisition on first encounter: a feature group seen once on its own is afterwards
recognised as a separate group inside a larger static region. That is segmentation by stored
feature groups, not by a built-in static rule.

References.
- Needham A (2001). Object recognition and object segregation in 4.5-month-old infants. Journal of
  Experimental Child Psychology 78(1):3-22. DOI 10.1006/jecp.2000.2598. PMID 11161419 [abstract]
- Needham A, Dueker G, Lockhead G (2005). Infants' formation and use of categories to segregate
  objects. Cognition 94(3):215-240. DOI 10.1016/j.cognition.2004.02.002. PMID 15617672 [abstract]
- Needham A, Baillargeon R (1998). Effects of prior experience on 4.5-month-old infants' object
  segregation. Infant Behavior and Development 21:1-24 [secondary: described in the abstract of
  Needham 2001; page numbers not checked]

## 23. People given sight late cannot at first use static grouping cues; motion works from the outset

What was done. Three people in India who had been blind from birth were given treatment and tested
in the early stages of seeing and again after 10 to 18 months, on dividing static images into
separate things and on displays where parts moved (Ostrovsky et al. 2009). The abstract does not
give their ages; it describes the skills as acquired "late in life".

What was found. Early on, static cues such as smooth continuation of an edge and the structure of
junctions were largely ineffective for dividing an image. Motion was effective: it allowed the
parts of one thing to be joined, and a thing first seen moving could later be recognised in a
static image. After 10 to 18 months of seeing, the same people used the previously ineffective
static cues correctly in many scenes.

Status. learned (static grouping cues acquired with visual experience; common motion effective at
the outset).

Dispute. Three participants, and these visual systems were deprived, not newborn, so the result
shows the order in which cues become usable, not a normal timetable.

Bears on. The same as sections 18 and 21, from an independent kind of evidence: common motion can
serve as the starting rule for grouping, and static rules can be left to form.

References.
- Ostrovsky Y, Meyers E, Ganesh S, Mathur U, Sinha P (2009). Visual parsing after recovery from
  blindness. Psychological Science 20(12):1484-1491. DOI 10.1111/j.1467-9280.2009.02471.x.
  PMID 19891751 [abstract]

## 24. A bird that walks from hatching treats a partly hidden shape as whole by day 3

What was done. Domestic chicks reared singly from hatching with one cardboard shape, to which they
attach socially (imprinting). On day 3 they chose between the shape partly hidden by a bar and the
same shape with the middle cut out, or between complete and cut-out versions after being reared
with a partly hidden one (Regolin and Vallortigara 1995).

What was found. Chicks reared with the complete triangle approached the partly hidden triangle in
preference to separated fragments of it. Chicks reared with a partly hidden triangle chose a
complete triangle over a fragmented one; chicks reared with fragments chose fragments.

Status. before-experience in this species, with the caution that the chicks had two days of
seeing the one shape.

Dispute. None about the result. The chick is mobile and visually competent at hatching, unlike the
human newborn, so it shows what a nervous system can have at the start, not what the human one has.

Bears on. Sets an upper bound: completion across a static occluder can be present with almost no
experience in a species that must move on day one.

References.
- Regolin L, Vallortigara G (1995). Perception of partly occluded objects by young chicks.
  Perception and Psychophysics 57(7):971-976. DOI 10.3758/bf03205456. PMID 8532500 [abstract]

---

# Part E. Following a thing across a gap in visibility, and how many can be followed

## 25. Gaze begins to anticipate reappearance from behind an occluder at about 12 to 20 weeks

What was done. Human infants, eye and head movements recorded while a target oscillated and passed
behind an occluder. 7- to 21-week-olds, hidden for 0.3 s at the centre or 0.7 s at a turning point
(Rosander and von Hofsten 2004). 16- to 20-week-olds, occluder width, speed and amplitude varied to
give hidden periods of 0.20 to 1.66 s (von Hofsten et al. 2007). 20 infants followed from 6 to 12
months, a target on a circular path hidden for 0.5 to 4 s (Gredeback and von Hofsten 2004). 5-, 7-
and 9-month-olds, a target that vanished gradually behind an edge, vanished instantly, or shrank
away (Bertenthal et al. 2007). 6-month-olds, linear paths and paths with a sudden turn, head
tracking and reaching (von Hofsten et al. 1998).

What was found. The youngest infants (7 weeks) took almost no account of the occlusion; from about
12 weeks gaze began to cross before the target reappeared; at about 5 months the crossing took the
target's changing speed into account. Performance improved strongly within a 20-second trial but did not carry over to the next
trial. At 16 to 20 weeks gaze reached the far side before the target on 49 percent of passes, and
the moment of crossing was scaled to when the target would reappear, not to time since
disappearance or occluder width alone. From 6 months gaze went to where and when the target would
reappear on a circular path. Anticipation was most likely when the target had disappeared by being
progressively covered at an edge, less after instant disappearance or shrinking. Six-month-olds
extrapolated straight-line motion with head and hand, and kept doing so after repeated experience
of a target that turned.

Status. learned (see section 26 for the manipulation of experience); the age of onset alone would
be "unknown".

Dispute. None about the timetable.

Bears on. Tracking that links a feature group across ticks when it is not visible: absent at 7
weeks, emerging at 12 weeks, speed-scaled at 16 to 20 weeks, and tied to the particular way the
group went out of view (gradual covering at an edge).

References.
- Rosander K, von Hofsten C (2004). Infants' emerging ability to represent occluded object motion.
  Cognition 91(1):1-22. DOI 10.1016/s0010-0277(03)00166-5. PMID 14711489 [abstract]
- von Hofsten C, Kochukhova O, Rosander K (2007). Predictive tracking over occlusions by
  4-month-old infants. Developmental Science 10(5):625-640.
  DOI 10.1111/j.1467-7687.2007.00604.x. PMID 17683347 [abstract]
- Gredeback G, von Hofsten C (2004). Infants' evolving representations of object motion during
  occlusion: a longitudinal study of 6- to 12-month-old infants. Infancy 6:165-184.
  DOI 10.1207/s15327078in0602_2. PMID 33430535 [abstract]
- Bertenthal BI, Longo MR, Kenny S (2007). Phenomenal permanence and the development of predictive
  tracking in infancy. Child Development 78(1):350-363. DOI 10.1111/j.1467-8624.2007.01002.x.
  PMID 17328710 [abstract]
- von Hofsten C, Vishton P, Spelke ES, Feng Q, Rosander K (1998). Predictive action in infancy:
  tracking and reaching for moving objects. Cognition 67(3):255-285.
  DOI 10.1016/s0010-0277(98)00029-8. PMID 9775511 [abstract]

## 26. Anticipation across the occluder is acquired within minutes of the right experience

What was done. Human 4-month-olds (mean 122 days) and 6-month-olds (mean 185 days), 16 per
condition, eye tracking of a disc moving back and forth behind a central occluder. Baseline groups
saw only the occluded path. Training groups first saw the same path with no occluder for four
30-second trials (about 2 minutes). A further 4-month group saw an unoccluded vertical path and
was tested on the occluded horizontal path. A control group saw unpredictable reappearances
(Johnson et al. 2003). 6-month-olds shown a target that emerged from behind the occluder on a new
path (Kochukhova and Gredeback 2007).

What was found. Share of passes on which gaze arrived ahead of the target: 4-month baseline 20
percent, no higher than the unpredictable control (22 percent); 6-month baseline 32 percent;
4-month-olds after training 36 percent; 4-month-olds trained on the vertical path 37 percent.
Six-month-olds gained nothing from training (27 percent). Six-month-olds extrapolated a
straight path correctly about two thirds of the time from the first pass; on a new, non-straight
path all failed at first, reached the same level after two passes, and still showed the learning
24 hours later.

Status. learned.

Dispute. The 2003 authors argue against accounts in which this depends on inborn knowledge; they
did not test such knowledge directly, and the study is one laboratory's.

Bears on. Learned transforms and acquisition on first encounter: two minutes of seeing a path
whole, or two passes of a new path, are enough for prediction across a gap in visibility. The
straight-line default at 6 months is the one prediction that resists counter-evidence (section 25).

References.
- Johnson SP, Amso D, Slemmer JA (2003). Development of object concepts in infancy: evidence for
  early learning in an eye-tracking paradigm. Proceedings of the National Academy of Sciences USA
  100(18):10568-10573. DOI 10.1073/pnas.1630655100. PMID 12939406. PMCID PMC193601 [fulltext]
- Kochukhova O, Gredeback G (2007). Learning about occlusion: initial assumptions and rapid
  adjustments. Cognition 105(1):26-46. DOI 10.1016/j.cognition.2006.08.005. PMID 17026976
  [abstract]

## 27. Path and position decide "one thing or two" before surface features do

TOP-DOWN FRAMING FLAGGED (Spelke; Xu and Carey; Kibbe and Leslie frame these results as innate
object principles, "sortal" concepts and "object files"; only the looking-time results are used).

What was done. Human infants, looking time. 4-month-olds saw something move behind two separated
screens, either appearing in the gap between them or not, and were then shown one thing or two
(Spelke et al. 1995). 144 four-month-olds and 48 six- and eight-month-olds saw a target pass
behind an occluder on horizontal, vertical or 45-degree paths (Bremner et al. 2017). 10- and
12-month-olds, five habituation studies in which the evidence that two things were present was
either where and when they appeared, or only that they differed in surface features and kind (Xu
and Carey 1996).
6-month-olds saw a disc and a triangle hidden one at a time behind separate screens; the first
screen then revealed the expected shape, the other shape, or nothing (Kibbe and Leslie 2011).

What was found. Four-month-olds took a path with a break in it (nothing seen in the gap) to mean
two things; a mismatch between visible speed and time spent hidden had no such effect. Four-month-
olds treated horizontal and vertical paths as continuous across the occluder but not 45-degree
paths; by 6 months oblique paths were handled too, which the authors link to immature eye-movement
control. Ten-month-olds used where and when things appeared to set up two separate things, but did
not use a difference in surface features and kind to do so; 12-month-olds did. Six-month-olds did not react when
the hidden shape had changed but did react when nothing was there.

Status. unknown for origin (continuity of path is usable from the earliest age tested, 4 months).

Dispute. The 10-month failure with surface features is disputed; see section 28.

Bears on. Tracking: the link from one tick to the next is made first on location and continuity of
movement; the evidence channels of the group (shape, colour) are not consulted, and can be lost
while the location is kept.

References.
- Spelke ES, Kestenbaum R, Simons DJ, Wein D (1995). Spatiotemporal continuity, smoothness of
  motion and object identity in infancy. British Journal of Developmental Psychology 13:113-142.
  DOI 10.1111/j.2044-835x.1995.tb00669.x [abstract]
- Bremner JG, Slater AM, Mason UC, Spring J, Johnson SP (2017). Limits of object persistence:
  young infants perceive continuity of vertical and horizontal trajectories, but not 45-degree
  oblique trajectories. Infancy 22(3):303-322. DOI 10.1111/infa.12170. PMID 33158355 [abstract]
- Xu F, Carey S (1996). Infants' metaphysics: the case of numerical identity. Cognitive Psychology
  30(2):111-153. DOI 10.1006/cogp.1996.0005. PMID 8635312 [abstract]
- Kibbe MM, Leslie AM (2011). What do infants remember when they forget? Location and identity in
  6-month-olds' memory for objects. Psychological Science 22(12):1500-1505.
  DOI 10.1177/0956797611420165. PMID 22095976 [abstract]

## 28. Surface features come into use in a consistent order: shape and size at 4.5 months, pattern at 7.5, colour at 11.5

TOP-DOWN FRAMING FLAGGED (described by the authors as infants "reasoning about occlusion events").

What was done. Human infants 4.5 to 11.5 months, looking time. One thing went behind a screen and
a thing differing in one feature came out the other side; the screen was either wide enough to hide
both or too narrow to. Longer looking at the narrow-screen event means the feature difference was
taken as two things (Wilcox 1999; Wilcox and Baillargeon 1998). 12-month-olds, two things emerging
one at a time from one screen, differing in colour, size, colour plus size plus pattern, or shape
(Xu et al. 2004). Adult free-ranging rhesus monkeys, reaching into a box after seeing food items
go in (Santos et al. 2002).

What was found. With the narrow-screen task, a difference in shape or in size was used at 4.5
months, a difference in surface pattern not until 7.5 months, and a difference in colour not until
11.5 months. With the two-things-from-one-screen task, 12-month-olds still did not use colour,
size, or colour plus size plus pattern, and used shape only when the shape difference was large.
Adult monkeys used colour, not shape, to tell food items apart.

Status. contested for the ages; the order (shape before pattern before colour) is not disputed.

Dispute. Xu and Carey: surface features are not used until about 12 months. Wilcox and
Baillargeon: they are used from 4.5 months when the infant only has to monitor one continuous
event, and the later age reflects the extra step of comparing two separate events. The two tasks
have not been reconciled in one study.

Bears on. Evidence channels in tracking and matching: the channels are not equal at the start.
Extent and outline are consulted months before surface colour, even though infants can see colour
differences throughout.

References.
- Wilcox T (1999). Object individuation: infants' use of shape, size, pattern, and color.
  Cognition 72:125-166. DOI 10.1016/s0010-0277(99)00035-9. PMID 10553669 [abstract]
- Wilcox T, Baillargeon R (1998). Object individuation in infancy: the use of featural information
  in reasoning about occlusion events. Cognitive Psychology 37(2):97-155.
  DOI 10.1006/cogp.1998.0690. PMID 9878104 [abstract]
- Xu F, Carey S, Quint N (2004). The emergence of kind-based object individuation in infancy.
  Cognitive Psychology 49(2):155-190. DOI 10.1016/j.cogpsych.2004.01.001. PMID 15304370 [abstract]
- Santos LR, Sulkowski GM, Spaepen GM, Hauser MD (2002). Object individuation using property/kind
  information in rhesus macaques (Macaca mulatta). Cognition 83(3):241-264.
  DOI 10.1016/s0010-0277(02)00006-9. PMID 11934403 [abstract]

## 29. Which feature is used to tell two things apart can be changed by experience in minutes

What was done. Human infants. 4.5- to 9.5-month-olds first watched events in which a thing's
colour (or pattern) predicted what it did (one colour pounded, the other poured), then did the
narrow-screen task of section 28 (Wilcox and Chapa 2004). 10.5-month-olds (16 per experiment)
handled and looked at a green ball and a red ball for two 60-second periods, or only looked, before
the narrow-screen task; 9.5-month-olds did the same (Wilcox et al. 2007).

What was found. After the colour-predicts-action events, 9.5- and 7.5-month-olds used colour, and
5.5- and 4.5-month-olds used pattern, months earlier than without them. After handling and looking,
10.5-month-olds used colour (29.4 s looking at the narrow-screen event versus 14.5 s at the wide
one); after looking only, they did not (20.9 versus 21.3 s); 9.5-month-olds did not benefit from
handling.

Status. learned.

Dispute. None found; all from one laboratory.

Bears on. Learned use of evidence channels: a channel starts to count for identity once it has
predicted something, or once it has been tied to another sense. This is the developmental
counterpart of a channel acquiring weight from what it predicts.

References.
- Wilcox T, Chapa C (2004). Priming infants to attend to color and pattern information in an
  individuation task. Cognition 90:265-302. DOI 10.1016/s0010-0277(03)00147-1. PMID 14667698
  [abstract]
- Wilcox T, Woods R, Chapa C, McCurry S (2007). Multisensory exploration and object individuation
  in infancy. Developmental Psychology 43(2):479-495. DOI 10.1037/0012-1649.43.2.479.
  PMID 17352554. PMCID PMC3708597 [fulltext]

## 30. The number of things held at once grows from about 1 at 4 to 6 months to 3 or 4 at 10 to 13 months

TOP-DOWN FRAMING FLAGGED (Feigenson, Carey and colleagues interpret the limit as a fixed number of
"object files"; only the behavioural limits are used).

What was done. Human infants 4 to 13 months, two streams of 1 to 6 coloured squares that blinked
off and on; in one stream one square changed colour each time; preference for the changing stream
shows the colours were held (Ross-Sheehy et al. 2003). 6.5- to 12.5-month-olds (144 infants), the
same with colour-location pairings (Oakes et al. 2006). 10- and 12-month-olds watched crackers go
one at a time into two opaque containers and crawled to one (Feigenson et al. 2002). 12- to
14-month-olds watched things go into a box and searched for them (Feigenson and Carey 2003, 2005).
6.5-month-olds, two shapes hidden one after the other behind two screens (Kaldy and Leslie 2005).
10-month-olds, an interrupting event with few or many items (Cheries et al. 2006). More than 200
free-ranging adult rhesus monkeys, the two-container choice with no training (Hauser et al. 2000).

What was found. The youngest infants detected the changing stream only with one square per
stream; older infants with up to four. (The abstract gives the range, 4 to 13 months, and not the
dividing age; from memory of the paper the one-square groups were 4 and 6.5 months and the
four-square groups 10 and 13 months, and the 2006 abstract confirms a rapid rise in capacity around
6.5 to 7.5 months.) At 6.5 months a colour could not be held in its location across a 300 ms gap;
at 7.5 months it could, as well as at 12.5 months. Ten- and 12-month-olds chose the larger hidden
quantity for 1 versus 2 and 2 versus 3, and failed for 3 versus 4, 2 versus 4 and 3 versus 6.
Twelve- to 14-month-olds searched correctly for exactly 1, 2 or 3 hidden things and failed with 4,
failing even to treat 4 as more than 2 (2003) or as more than 1 (2005). At 6.5 months the
shape of only the last-hidden of two things was held. An interrupting event with more items
disrupted what 10-month-olds were holding. Untrained adult monkeys succeeded at 1 versus 2, 2
versus 3, 3 versus 4 and 3 versus 5, and failed at 4 versus 5, 4 versus 6, 4 versus 8 and 3
versus 8.

Status. unknown for cause (the limit rises over the first year; no study manipulated experience).

Dispute. Whether the limit is a count of items or of total feature load is debated: when the
hidden crackers differed in size, infants chose by total amount, not number.

Bears on. Capacity limits: the human starting value is about 1 held group, with location and
feature not yet bound; 3 is the limit at 12 months and 4 in adult monkeys. A limit of 4 new
bindings per tick and 8 tracked groups is above the infant values throughout the first year.

References.
- Ross-Sheehy S, Oakes LM, Luck SJ (2003). The development of visual short-term memory capacity in
  infants. Child Development 74:1807-1822. DOI 10.1046/j.1467-8624.2003.00639.x [abstract]
- Oakes LM, Ross-Sheehy S, Luck SJ (2006). Rapid development of feature binding in visual
  short-term memory. Psychological Science 17(9):781-787.
  DOI 10.1111/j.1467-9280.2006.01782.x. PMID 16984295 [abstract]
- Feigenson L, Carey S, Hauser M (2002). The representations underlying infants' choice of more:
  object files versus analog magnitudes. Psychological Science 13(2):150-156.
  DOI 10.1111/1467-9280.00427. PMID 11933999 [abstract]
- Feigenson L, Carey S (2003). Tracking individuals via object-files: evidence from infants'
  manual search. Developmental Science 6:568-584. DOI 10.1111/1467-7687.00313 [abstract]
- Feigenson L, Carey S (2005). On the limits of infants' quantification of small object arrays.
  Cognition 97(3):295-313. DOI 10.1016/j.cognition.2004.09.010. PMID 16260263 [abstract]
- Kaldy Z, Leslie AM (2005). A memory span of one? Object identification in 6.5-month-old infants.
  Cognition 97(2):153-177. DOI 10.1016/j.cognition.2004.09.009. PMID 16226561 [abstract]
- Cheries EW, Wynn K, Scholl BJ (2006). Interrupting infants' persisting object representations:
  an object-based limit? Developmental Science 9(5):F50-F58.
  DOI 10.1111/j.1467-7687.2006.00521.x. PMID 16911437 [abstract]
- Hauser MD, Carey S, Hauser LB (2000). Spontaneous number representation in semi-free-ranging
  rhesus monkeys. Proceedings of the Royal Society B 267:829-833. DOI 10.1098/rspb.2000.1078.
  PMID 10819154 [abstract]

---

# Part F. Reaching and the visual information that first guides it

## 31. In the first weeks, seeing the arm already changes how the arm is moved

What was done. Human newborns lying with the head turned to one side while small weights pulled
their wrists toward the feet; they could see the arm they faced, see the other arm on a video
monitor, or see neither (van der Meer et al. 1995). Newborns shown a slowly moving thing, arm
movements filmed (von Hofsten 1982).

What was found. Newborns held up and kept moving, against the pull, whichever arm they could see,
directly or on the monitor, and let the unseen arm drop. Reviews describe the 1982 study as showing
that newborns extend the arm more, and aim it closer, when they are fixating the thing.

Status. before-experience (first weeks).

Dispute. None found for the 1995 result.

Bears on. The copy of the action just taken: a link between a motor act and its seen consequence
is being formed from the first weeks, before any successful reach.

References.
- van der Meer AL, van der Weel FR, Lee DN (1995). The functional significance of arm movements in
  neonates. Science 267:693-695. DOI 10.1126/science.7839147. PMID 7839147 [abstract]
- von Hofsten C (1982). Eye-hand coordination in the newborn. Developmental Psychology
  18:450-461. DOI 10.1037/0012-1649.18.3.450 [secondary: described in later reviews found by web
  search; the original was not read]

## 32. First successful reaches, at about 12 weeks, are guided by the seen target and the felt arm, not by sight of the hand

What was done. 7 human infants tested repeatedly from 6 to 25 weeks, reaching for things in the
light and for glowing or sounding things in complete darkness, where the hand cannot be seen
(Clifton et al. 1993). Infants reaching for horizontal or vertical rods with sight of the hand
removed, or sight of the rod removed late in the reach or before it began (McCarty et al. 2001).
15 infants followed from 18 to 34 weeks, hand orientation measured over the last half second of
reaches to horizontal and vertical rods (von Hofsten and Fazel-Zandy 1984).

What was found. First contact came at 12.3 weeks in the light and 11.9 weeks in the dark; first
grasp at 16.0 and 14.7 weeks: no difference. Hand orientation was matched to the rod just as well
without sight of the hand, and when the rod's light went out before or during the reach.
Adjustment of the hand to the rod's orientation was detectable but incomplete at 18 weeks and
improved quickly over the following months.

Status. unknown for the origin of the mapping from seen location to arm posture (section 33
addresses it in monkeys).

Dispute. The 1993 paper is titled as a challenge to the older view that early reaching is steered
by watching the hand close on the target (White et al. 1964, not read).

Bears on. Using a seen location to act: at onset the reach is launched from the target's seen
position plus the felt state of the limb, and corrected little by vision during the movement.

References.
- Clifton RK, Muir DW, Ashmead DH, Clarkson MG (1993). Is visually guided reaching in early
  infancy a myth? Child Development 64(4):1099-1110. PMID 8404258 [abstract]
- McCarty ME, Clifton RK, Ashmead DH, Lee P, Goubet N (2001). How infants use vision for grasping
  objects. Child Development 72(4):973-987. DOI 10.1111/1467-8624.00329. PMID 11480949 [abstract]
- von Hofsten C, Fazel-Zandy S (1984). Development of visually guided hand orientation in
  reaching. Journal of Experimental Child Psychology 38(2):208-219.
  DOI 10.1016/0022-0965(84)90122-x. PMID 6491596 [abstract]

## 33. In infant monkeys the mapping from seen position to arm movement has to be built by seeing the limb

What was done. Infant macaques reared from birth in an apparatus that prevented sight of their own
body. At 35 days one hand was exposed to view (Held and Bauer 1967).

What was found. The monkeys stared at the newly visible hand insistently and for long periods.
Reaching for seen targets with it was poor at first and improved over ten hours of exposure; the
other, still unseen, hand improved little.

Status. learned (calibrated by exposure, separately for each limb).

Dispute. None found. This does not conflict with section 32: sight of the hand is not needed
during a reach, but earlier sight of the hand is needed to set up the mapping.

Bears on. Relation channels between the agent's own effector and a seen location, and the action
copy: the correspondence is learned from watching one's own movements, per effector.

References.
- Held R, Bauer JA (1967). Visually guided reaching in infant monkeys after restricted rearing.
  Science 155:718-720. DOI 10.1126/science.155.3763.718. PMID 4959671 [abstract]

## 34. From 4 to 7 months two-eyed information dominates reaching for the nearer thing, and moving targets are intercepted ahead of where they are

What was done. Human infants. 5- and 7-month-olds offered two things, the nearer one smaller so
that both gave the same image size, with one eye or two (Granrud et al. 1984). 4- and 5-month-olds
sorted by whether they yet responded to binocular disparity (Granrud 1986). Infants reaching for
fast-moving things, 144 reaches analysed in three dimensions (von Hofsten 1983).

What was found. With two eyes, 89 percent of 5-month-olds' reaches and 96 percent of 7-month-olds'
went to the nearer thing; with one eye, 65 and 58 percent. Among 4-month-olds, those who already
responded to disparity reached more consistently for the nearer thing with two eyes than those who
did not; with one eye the groups did not differ, and only the disparity-sensitive infants
responded to real size across a change in distance. Reaches for moving things were aimed at the
meeting point, with timing precise to about a twentieth of a second.

Status. unknown for cause; it follows the onset of binocular disparity (sections 10 and 11).

Dispute. None found.

Bears on. Once a metric distance channel exists it takes over the guidance of action within
weeks; and reaching uses the predicted, not the current, location of a moving group.

References.
- Granrud CE, Yonas A, Pettersen L (1984). A comparison of monocular and binocular depth
  perception in 5- and 7-month-old infants. Journal of Experimental Child Psychology 38(1):19-32.
  DOI 10.1016/0022-0965(84)90016-x. PMID 6470618 [abstract]
- Granrud CE (1986). Binocular vision and spatial perception in 4- and 5-month-old infants.
  Journal of Experimental Psychology: Human Perception and Performance 12(1):36-49.
  DOI 10.1037//0096-1523.12.1.36. PMID 2939190 [abstract]
- von Hofsten C (1983). Catching skills in infancy. Journal of Experimental Psychology: Human
  Perception and Performance 9(1):75-85. DOI 10.1037//0096-1523.9.1.75. PMID 6220125 [abstract]

---

# Developmental order

Ages are those at which the ability was first shown in the named task; "not at" gives the nearest
younger age at which the same task found nothing. Section numbers in brackets.

- Birth to 4 days. Moving pattern looked at longer than a still one; no response to a change of
  direction [1]. Eyes follow a drifting whole field; smooth pursuit of one target for under 15
  percent of the time, up to about 19 deg/s [2]. Longer looking at a patch expanding on a
  collision course than at one receding or missing; defensive blinks rare [6]. More stepping when
  the ground pattern flows as in forward travel [14]. Real size and real shape responded to across
  changes of distance and slant [13]. The seen arm is held up against a pull [31]. Two pieces
  moving behind an occluder: taken as two with standard displays, as one with stepwise motion or
  sparse displays (contested) [19].
- 3 to 5 weeks. Moving versus static and coherent versus incoherent motion told apart; opposite
  directions not told apart at any speed [1]. A coarse grating taken to continue behind a narrow
  band [19]. Gaze lags a moving pattern by 170 ms [5].
- 6 weeks. Orientation-specific cortical response appears [3]. No accurate convergence of the eyes
  before this [10].
- 6 to 8 weeks. Opposite directions told apart when they are side by side; uniform leftward versus
  rightward still not [1]. At 7 weeks several cortical areas respond more to coherent flow than to
  random motion [14].
- 8 weeks (2 months). Shape defined only by texture covered and uncovered at its border, or only
  by relative motion [8]. Three-dimensional shape from moving dots [8]. Two pieces moving together
  behind a narrow occluder taken as one; motion direction detected even when they are not [18].
  Eyes turn outward to contracting flow [9].
- 7 to 13 weeks. Direction-specific cortical response: median 74 days at 5 deg/s, 90 days at 20
  deg/s; in 80 percent or more of infants by 11 to 13 weeks [3].
- About 12 weeks. First contact reaches, in light and in darkness alike [32]. Gaze begins to cross
  an occluder ahead of the target [25]. Pursuit gain has made most of its rise; lag for smooth
  regular motion is small [5]. Onset of preference for matched images in the two eyes at 12.8
  weeks; first binocular cortical response at a median of 13 weeks [10].
- 3 months. Forms visible only through motion discriminated and matched to static forms [8].
  Static colour similarity, alignment and good form have no effect on what counts as one thing
  [21].
- 10 to 19 weeks, mean 16 weeks. Binocular disparity; 1 minute of arc by 21 weeks [10]. Onset
  follows weeks since birth, not since conception [11].
- 16 weeks (4 months). Depth from motion parallax, one eye [9]. Three-dimensional form from
  continuous change of view, whether the thing or the infant moves; not from static views [8].
  Image motion caused by the infant's own displacement not used for grouping [17]. Two pieces with
  any shared rigid translation taken as one [18]. Gaze ahead of the target on about half of passes
  behind an occluder, timed to its speed [25]; 20 percent at baseline in a harder task, 36 percent
  after two minutes of seeing the path whole [26]. Horizontal and vertical paths, not oblique,
  taken as continuous; a break in the path means two things [27]. One coloured square held, not
  more [30]. Two headings told apart only if more than 32 degrees apart [15]. First grasps [32].
- 4.5 months. A difference in shape or size taken as two things [28]. A boundary found between two
  touching static solids after seeing one alone [22].
- 18 weeks. Hand begins to be oriented to the target's orientation [32].
- 5 months. Monocular following of a drifting field becomes symmetric [2]. Reach goes to the
  surface that moving texture places in front [8]. Pursuit runs ahead of a smoothly moving target
  [5]. Sway scaled to the flow of a moving room before sitting alone [16]. Reach goes to sets of
  surfaces that move together or are separated in depth [21]. Pictorial cues: no effect in most
  single studies, small pooled effect [12].
- 22 to 30 weeks. Blink timing shifts from image size to time remaining [7]. Reach goes to the
  pictorially nearer side of a photographed slanted frame at 26 to 30 weeks, not at 20 to 22 [12].
- 6 months. New post-occluder path learned in two passes and kept for 24 hours; straight-line
  extrapolation resists counter-evidence [25, 26]. Oblique paths taken as continuous [27]. That
  something is hidden at a place is held, its shape is not [27]. Shape of only the last-hidden of
  two things held [30].
- 6.5 months. A stationary partly hidden rectangle taken as connected [21]. Colour not yet held in
  its location; held at 7.5 months [30].
- 7 months. Reach goes to the pictorially nearer surface with interposition and with cast shadows
  [12]. Shape carried across shading and line-junction cues at 6 to 7 months [12]. Surface pattern
  taken as two things at 7.5 months [28].
- 8 months. Hidden part of a stationary shape filled in [21]. With crawling, walker or powered-cart
  experience, posture responds to flow at the sides of the field; wariness of a visible drop
  follows weeks of locomotion, not age [16].
- 9 months. A risky gap avoided when sitting is not avoided when crawling [16]. Static similarity
  and alignment still only weakly effective [21].
- 10 to 13 months. Up to four coloured squares held [30]. Exactly 1, 2 or 3 hidden things held,
  not 4 [30]. At 10 months where and when things appear settles whether there are two, a
  difference in surface features does not (disputed) [27, 28]. Colour taken as two things at 11.5 months, earlier after colour
  has predicted an action or after handling [28, 29].

# Unverified or dropped

Could not be read beyond the bibliographic record; any content given above comes from the named
secondary source:

- Yonas et al. (1977), Perception and Psychophysics 21:97-104. Described in Orioli et al. (2018)
  full text. The often-repeated detail that the early backward head movement is the head following
  a rising contour could not be confirmed and is left out of section 6.
- Ross-Sheehy et al. (2003): the abstract was read, but it does not say which ages held one square
  and which held four; the ages given in section 30 for that split are from memory and are marked
  there. The "one at about 6 months, three at 10 to 14 months" summary rests on the abstracts of
  Kaldy and Leslie (2005) and Feigenson and Carey (2003, 2005), not on that memory.
- Kellman and Spelke (1983), Cognitive Psychology 15:483-524. No abstract exists in any index
  searched. The moving-pieces result is confirmed in the abstracts of Kellman et al. (1986, 1987).
  The claim that stationary aligned pieces of the same colour did NOT give the result at 4 months
  is from memory and is not relied on; sections 21 and 23 carry that point with verified sources.
- Slater et al. (1990), Infant Behavior and Development 13:33-49. Described in Johnson et al.
  (2008) full text and Valenza et al. (2006) abstract.
- Johnson and Aslin (1995), Developmental Psychology 31:739-745. Described in Johnson et al. (2008)
  full text, which attributes the narrow-occluder detail to Johnson (2004).
- von Hofsten (1982), Developmental Psychology 18:450-461. Described only in web-search summaries
  of later reviews.
- Jouen et al. (2000), Infant Behavior and Development 23:271-284. One-line description in
  Barbu-Roth et al. (2009) full text.
- Needham and Baillargeon (1998), Infant Behavior and Development. Described in Needham (2001)
  abstract; volume and pages not checked.

Looked for and not used, because nothing describing the content could be read:

- Pettersen, Yonas and Fisch (1980), blinking to expansion in preterm, full-term and post-term
  infants, Infant Behavior and Development 3:155-165. This would bear directly on maturation
  versus exposure for the blink response; its result is not reported here because it could not be
  verified.
- Nanez (1988), Infant Behavior and Development 11:447-463 (3- to 6-week-olds and expansion).
- Lee and Aronson (1974), Perception and Psychophysics 15:529-532 (standing infants in a moving
  room).
- Granrud, Yonas and Opland (1985), shading, Perception and Psychophysics 37:415-419; Yonas,
  Granrud and Pettersen (1985), relative size, Developmental Psychology 21:161-167; Yonas, Elieff
  and Arterberry (2002), Infant Behavior and Development 25:495-514; Arterberry and Yonas (1988),
  Perception and Psychophysics 44:1-6; Kellman (1984), Perception and Psychophysics 36:353-358.
- von Hofsten (1980), Journal of Experimental Child Psychology 30:369-382 (reaching for moving
  things at 18 weeks); White, Castle and Held (1964), Child Development 35:349-364.
- Held and Hein (1963), kittens moved passively versus actively; Walk, Gibson and Tighe (1957),
  dark-reared rats at a visible drop. Both are classic controlled-rearing studies relevant to
  section 16; PubMed holds no abstract for either.
- Lea, Slater and Ryan (1996), chicks and two pieces behind an occluder, Infant Behavior and
  Development 19:501-504; Needham (1998), same journal 21:47-76.
- Aslin (1981), book chapter on the development of smooth pursuit: not located.
- A study of susceptibility to size illusions immediately after sight restoration (Gandhi and
  colleagues, 2015): not located by the searches run; not used.

Excluded as computational models or modelling sections:

- Mareschal and Johnson (2002), a connectionist account of learning to join partly hidden pieces.
- Gumbsch, Adam, Elsner and Butz (2021), an event-predictive inference model of anticipatory gaze.
- The neuronal-development account in Shimojo et al. (1986) and the verbal developmental model in
  Johnson et al. (2008): experiments reported, models excluded.

Blocked action: an attempt to download five Perception and Psychophysics papers (1974 to 1988) as
PDF files from the publisher's site was refused by this session's permission check as unauthorised
access. It was not retried by other means. Those five papers are listed above as not read.
