# What vision has before it has seen anything: evidence from deprivation, controlled rearing and late sight onset

Date of this survey: 2026-12-15.

## Why this note exists

A learner is being designed that builds concepts from perceptual features with as little built in as
possible. Its perception is about to change from a fixed overhead map to a view that moves with the
agent (a camera, a depth sensor and a ring lidar on a small walking robot). Before that perception
stage is designed, this note asks one question of the biological record: which parts of egocentric
vision are in place before any visual experience, which need ordinary visual experience during an
early period, and which are learned or recalibrated for life?

This note covers the most direct kind of evidence: experiments that remove or control visual
experience. Animals are reared in darkness, with one eye closed, with stripes of one orientation,
under strobe light, or in a chamber that contains a single thing. Animals that can walk at birth are
tested on their first exposure to light. People born blind are tested in the first hours and days
after their sight is restored, and people who were treated for dense cataracts in infancy are tested
years later.

## Constraint honoured

1. Only empirical studies of humans (newborns, infants, children, adults, patients, people whose
   sight was restored or who were visually deprived) and of animal nervous systems and animal
   behaviour are used.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is used. Where a paper contains both an experiment and a model, only the experiment is
   reported and the entry says "model excluded".
3. Accounts are bottom-up. Several of the chick and infant literatures are written in terms of
   innate object kinds ("animacy detector", "face template", "core knowledge of objects", "object
   permanence"). Those interpretations are not adopted here. Only the experimental result is
   reported, at the level of features (a patch moves, two regions move together, a contour is
   occluded), and the entry is marked "Top-down framing in the source: yes".

## Verification method

Every paper below was looked up on 2026-12-15 through the PubMed E-utilities API (search, then
record fetch), with Europe PMC, Crossref and PMC full text as fallbacks. Each reference carries one
of four labels:

- [fulltext]: the full text was read (PMC open-access text, or a downloaded PDF).
- [abstract]: the authors' abstract was read in the PubMed or Crossref record.
- [secondary]: the paper has no abstract in any index and its full text could not be fetched; its
  existence and bibliographic details were confirmed, and its result is confirmed only through the
  abstract or full text of another paper that describes it (named in the entry).
- [unverified]: the paper exists in the index but the result stated here rests on memory or on a
  search snippet. These appear only in the last section, or are flagged in place.

Statuses used: "before experience" (present at birth or before any visual experience), "needs early
experience" (ordinary visual experience during an early period is required for it to form or to be
kept), "learned" (acquired from experience, at any age), "continuously calibrated" (adjusted
throughout life), "contested" (replications failed or the interpretation is disputed).

## Six-sentence answer for this angle

1. Before any visual experience the visual system already has an orderly map of the retina with
   eye-specific and orientation-tuned units (macaque, cat, ferret, mouse), two-eye units that
   respond to disparity (macaque, day 6), reflexes that stabilise gaze against whole-field motion,
   escape from a symmetrically expanding patch, avoidance of a visible drop-off in animals that
   walk on their first day, and an approach bias toward patches that start to move by themselves or
   change speed (dark-hatched chicks).
2. That starting state is built before the eyes open, in part by internally generated activity, and
   it is then kept and sharpened only if ordinary vision arrives in an early window: orientation
   tuning decays without patterned vision, direction selectivity in cats and ferrets never forms
   without seen motion, the two eyes stay mismatched without concordant input, and fine spatial
   resolution does not develop without patterned input.
3. Clearly not innate are: grouping static image regions into separate things (newly sighted people
   take 10 to 18 months), matching a seen shape to a felt shape (days), reading shading, occlusion
   and illusory contours as depth (still absent a year after sight onset), category-specific tuning
   such as for faces (absent in monkeys that never saw a face), and visually guided limb placement,
   which is learned by watching the visual result of one's own movement.
4. Motion is the common bootstrap: in newly hatched chicks and in newly sighted people, regions
   that move together are separated from the background from the first exposure, and a newly
   hatched chick learns the first moving thing it sees within days, but only if its image changes
   slowly and smoothly.
5. Several mappings stay adjustable for life: the calibration between seen position and limb
   movement, tolerance to position and viewpoint (changed within one hour in adult monkeys), and
   the alignment between senses.
6. The live disputes are whether a seen orientation instructs tuning or only maintains it, whether
   direction selectivity needs experience (yes in cat and ferret, no in mouse and zebrafish),
   whether geometric size illusions need experience (present within 48 hours of sight onset in
   nine children, weak or absent in two adults who gained sight after decades), whether a
   preference for face-like patterns exists without face experience (yes in chicks and in one
   monkey study, no in another), and whether self-produced movement is strictly required for
   depth-guided behaviour in kittens.

---

# Findings

Each section gives what was done, what was found, the status, any dispute, what it bears on in an
egocentric perception stage, and the references.

## A. Maps and early feature tuning (single-unit and imaging studies in deprived animals)

### 1. Retinotopic layout, eye-specific columns and orientation columns exist before visual experience

- What was done. Macaque monkeys. (a) Single-unit recording in primary visual cortex of two
  monkeys aged 3 and 4 weeks whose eyelids had been closed at or within a day of birth (one
  delivered by Caesarean section and sutured immediately), plus a normal 2-day-old. (b) Three
  fetuses delivered by Caesarean section 8 days before term and kept in total darkness; eye
  injection of a tracer and anatomy at the equivalent of term. (c) Functional imaging of newborn
  macaques.
- What was found. (a) Ordered sequences of orientation preference across the cortex that were "in
  no obvious way different from those seen in the adult"; in the 2-day-old the ocular dominance
  distribution and response properties were normal by adult standards. (b) Well segregated
  ocular dominance columns, the cytochrome-oxidase patch pattern and the stripe pattern of the
  second visual area were all formed without any light exposure. (c) A hierarchical, topographic
  (retinotopic) organisation was present at birth across the whole visual system, including
  inferior temporal cortex, before any category selectivity appeared.
- Status: before experience.
- Dispute: none on the existence of the maps. The same recordings show that binocular units are
  then lost if the eyes stay closed (section 8).
- Bears on: the per-tick feature extractor may start with a fixed spatial layout and a fixed set of
  local contour-orientation channels, and each feature's location relative to the agent can be a
  given of the sensor layout.
- References.
  - Wiesel TN, Hubel DH (1974). Ordered arrangement of orientation columns in monkeys lacking
    visual experience. J Comp Neurol 158:307-18. PMID 4215829. doi:10.1002/cne.901580306 [abstract]
  - Horton JC, Hocking DR (1996). An adult-like pattern of ocular dominance columns in striate
    cortex of newborn monkeys prior to visual experience. J Neurosci 16:1791-807. PMID 8774447.
    doi:10.1523/JNEUROSCI.16-05-01791.1996 [abstract]
  - Arcaro MJ, Livingstone MS (2017). A hierarchical, retinotopic proto-organization of the
    primate visual system at birth. eLife 6:e26196. PMID 28671063. doi:10.7554/eLife.26196
    [abstract]

### 2. Orientation-selective units exist at or before eye opening, without patterned vision

- What was done. Single-unit recording and optical imaging in kittens (8 to 50 days old, normal
  or dark-reared or with both lids sutured), ferrets (from postnatal day 23) and mice (at eye
  opening, about postnatal day 12 to 14), including mice whose cortical activity was genetically
  silenced from before orientation selectivity forms.
- What was found. In kittens, units with adult-like orientation specificity are present at the
  earliest ages tested, "independently of visual experience" (12 normal and 15 dark-reared
  kittens, 535 units, pooled with 582 earlier units); they are few, mostly driven by one eye, and
  at first favour horizontal and vertical. Orientation and ocular dominance maps are present in
  cats by 2 weeks and develop identically until nearly 3 weeks whether or not the eyes are open.
  Dark-reared ferrets have orientation maps. Mouse cortical neurons are already selective for
  orientation, direction and spatial frequency at eye opening, and orientation selectivity formed
  and matured normally even when both spontaneous and visually driven cortical activity were
  strongly suppressed throughout development.
- Status: before experience.
- Dispute. How much is present at the very start was argued in the 1970s (the original 1963
  report described adult-like selectivity in 8-day-old kittens; later laboratories found mostly
  non-selective units with a selective minority). The modern consensus from imaging is that the
  basic structure is innate and weak. See section 3 for what experience then adds.
- Bears on: oriented-contour channels can be part of the innate endowment; they do not have to be
  learned from images.
- References.
  - Hubel DH, Wiesel TN (1963). Receptive fields of cells in striate cortex of very young,
    visually inexperienced kittens. J Neurophysiol 26:994-1002. PMID 14084171.
    doi:10.1152/jn.1963.26.6.994 [secondary: described in Wiesel and Hubel 1974, Fregnac and
    Imbert 1978, and Espinosa and Stryker 2012 (PMC3612584)]
  - Fregnac Y, Imbert M (1978). Early development of visual cortical cells in normal and
    dark-reared kittens: relationship between orientation selectivity and ocular dominance.
    J Physiol 278:27-44. PMID 671298. doi:10.1113/jphysiol.1978.sp012290 [abstract]
  - Blakemore C, Van Sluyters RC (1975). Innate and environmental factors in the development of
    the kitten's visual cortex. J Physiol 248:663-716. PMID 1151843.
    doi:10.1113/jphysiol.1975.sp010995 [abstract]
  - Crair MC, Gillespie DC, Stryker MP (1998). The role of visual experience in the development
    of columns in cat visual cortex. Science 279:566-70. PMID 9438851.
    doi:10.1126/science.279.5350.566 [abstract]
  - White LE, Coppola DM, Fitzpatrick D (2001). The contribution of sensory experience to the
    maturation of orientation selectivity in ferret visual cortex. Nature 411:1049-52.
    PMID 11429605. doi:10.1038/35082568 [abstract]
  - Hagihara KM, Murakami T, Yoshida T, Tagawa Y, Ohki K (2015). Neuronal activity is not
    required for the initial formation and maturation of visual selectivity. Nat Neurosci
    18:1780-8. PMID 26523644. doi:10.1038/nn.4155 [abstract]
  - Hoy JL, Niell CM (2015). Layer-specific refinement of visual cortex function after eye
    opening in the awake mouse. J Neurosci 35:3370-83. PMID 25716837.
    doi:10.1523/JNEUROSCI.3174-14.2015 [abstract]
  - Ko H, Cossell L, Baragli C, Antolik J, Clopath C, Hofer SB, Mrsic-Flogel TD (2013). The
    emergence of functional microcircuits in visual cortex. Nature 496:96-100. PMID 23552948.
    doi:10.1038/nature12015 [abstract; model excluded]

### 3. Orientation tuning must be kept and sharpened by patterned vision in an early window

- What was done. The same preparations as section 2, followed for longer: kittens binocularly
  deprived for 1 to 6 weeks (284 neurons, 25 normal and 15 deprived kittens); ferrets dark-reared
  or lid-sutured; rats dark-reared from birth to postnatal day 60.
- What was found. In kittens, selective units are maintained only if visual experience arrives
  after the third postnatal week; with continued deprivation the responses to both eyes
  deteriorate on the time course of the classical critical period, and most units become
  non-selective or unresponsive. In ferrets, about 25 percent of units are orientation selective
  up to postnatal week 5 and about 75 percent by week 7; silencing cortical activity blocks this
  maturation completely, lid suture impairs it, and dark-reared ferrets have maps but never
  reach mature tuning. In rats, all cortical properties are immature at postnatal days 17 to 19
  (receptive fields 5 to 6 times adult size, acuity half of adult) and adult-like by day 45; rats
  dark-reared to day 60 resemble normal rats of day 19 to 21.
- Status: needs early experience.
- Dispute: see section 4 for whether experience only maintains or also instructs.
- Bears on: an innate channel set is a starting point that experience tunes; receptive-field
  size and acuity are experience-dependent parameters, not fixed constants.
- References.
  - Pettigrew JD (1974). The effect of visual experience on the development of stimulus
    specificity by kitten cortical neurones. J Physiol 237:49-74. PMID 4595665.
    doi:10.1113/jphysiol.1974.sp010469 [abstract]
  - Chapman B, Stryker MP (1993). Development of orientation selectivity in ferret visual cortex
    and effects of deprivation. J Neurosci 13:5251-62. PMID 8254372.
    doi:10.1523/JNEUROSCI.13-12-05251.1993 [abstract]
  - Fagiolini M, Pizzorusso T, Berardi N, Domenici L, Maffei L (1994). Functional postnatal
    development of the rat primary visual cortex and the role of visual experience: dark rearing
    and monocular deprivation. Vision Res 34:709-20. PMID 8160387.
    doi:10.1016/0042-6989(94)90210-0 [abstract]
  - Crair et al. 1998; Fregnac and Imbert 1978; White et al. 2001 (section 2).

### 4. Rearing with stripes of one orientation: does the seen orientation instruct tuning?

- What was done. Kittens whose early visual environment was limited to stripes of one
  orientation (a striped enclosure in the 1970 Nature study, as it is usually described; goggles
  showing one orientation to each eye, or the same orientation to both, in the others); later
  single-unit recording or optical imaging. Mice reared for 3 weeks with cylinder-lens goggles.
- What was found. The 1970 reports: units preferred only the orientation seen, and with goggles
  each eye drove only units of the orientation that eye had seen. A 1975 re-examination with
  systematic sampling and a blind procedure in 7 kittens found no bias after drum rearing. A 1978
  study in 9 goggle-reared cats confirmed the goggle result but found that most units had become
  non-selective, and concluded that experience mainly maintains innate selectivity. Optical
  imaging in 1999 showed that stripe-reared kitten cortex still responds to all orientations but
  gives up to twice as much area to the experienced one, with some units shifting preference.
  Continuous goggle exposure from postnatal week 3 produces a marked over-representation within
  1 to 2 weeks. In mice, the shift in lower layer 2/3 is a genuine change of preferred
  orientation of individual neurons.
- Status: contested, now largely resolved as "an innate map that experience can shift by a
  limited amount". Orientations never seen keep a large share of cortex.
- Bears on: the statistics of the input can re-weight innate channels but do not create them.
- References.
  - Blakemore C, Cooper GF (1970). Development of the brain depends on the visual environment.
    Nature 228:477-8. PMID 5482506. doi:10.1038/228477a0 [secondary: it is one of the "recent
    reports" that the abstract of Stryker and Sherk 1975 re-examines; rearing details not
    confirmed]
  - Hirsch HV, Spinelli DN (1970). Visual experience modifies distribution of horizontally and
    vertically oriented receptive fields in cats. Science 168:869-71. PMID 5444065.
    doi:10.1126/science.168.3933.869 [abstract]
  - Stryker MP, Sherk H (1975). Modification of cortical orientation selectivity in the cat by
    restricted visual experience: a reexamination. Science 190:904-6. PMID 1188372.
    doi:10.1126/science.1188372 [abstract]
  - Stryker MP, Sherk H, Leventhal AG, Hirsch HV (1978). Physiological consequences for the
    cat's visual cortex of effectively restricting early visual experience with oriented
    contours. J Neurophysiol 41:896-909. PMID 681993. doi:10.1152/jn.1978.41.4.896 [abstract]
  - Sengpiel F, Stawinski P, Bonhoeffer T (1999). Influence of experience on orientation maps in
    cat visual cortex. Nat Neurosci 2:727-32. PMID 10412062. doi:10.1038/11192 [abstract]
  - Tanaka S, Ribot J, Imamura K, Tani T (2006). Orientation-restricted continuous visual
    exposure induces marked reorganization of orientation maps in early life. Neuroimage
    30:462-77. PMID 16275019. doi:10.1016/j.neuroimage.2005.09.056 [abstract]
  - Kreile AK, Bonhoeffer T, Hubener M (2011). Altered visual experience induces instructive
    changes of orientation preference in mouse visual cortex. J Neurosci 31:13911-20.
    PMID 21957253. doi:10.1523/JNEUROSCI.2143-11.2011 [abstract]

### 5. Direction selectivity in cat and ferret cortex needs early experience of moving contours

- What was done. Cats reared from birth under stroboscopic light (brief flashes at 0.5 to 8 per
  second), which gives sharp images but no continuous motion; kittens reared in darkness except
  for daily exposure to stripes drifting in one direction; ferrets dark-reared or tested at eye
  opening and then shown a drifting or a flashed grating for some hours. Single-unit recording,
  optical imaging, two-photon imaging, and a behavioural contrast-threshold task.
- What was found. After strobe rearing, orientation selectivity is normal but direction
  selectivity is almost abolished (about 10 percent of simple cells against 80 percent in normal
  cats) and it does not recover with later normal vision (tested up to 12 years later). The cats
  detect a drifting grating at normal contrast but need about 10 times that contrast to report
  its direction. Rearing with one direction of drift biases the population toward that direction,
  with a sensitive period that peaks before week 4 to 5. In ferrets, direction selectivity is
  not detectable at eye opening, appears a few days later, reaches adult level in about 2 weeks,
  is absent in dark-reared animals and is not rescued by later experience. A few hours of
  viewing a moving grating (but not a flashed one) make direction columns appear in a visually
  naive ferret.
- Status: needs early experience.
- Dispute: whether experience instructs or only permits. Weak direction biases and a clustering
  of neighbours exist in dark-reared ferrets before any experience, the direction a neuron will
  come to prefer can be predicted from those biases, and rearing speed does not change speed
  tuning, which argues for a permissive role; in the most immature ferrets, however, unusual
  patterns were learned, which argues for a brief instructive phase. For the species difference
  see section 6.
- Bears on: a motion or change extractor that reports direction need not be fully built in; in
  these species it is formed from the temporal order of local changes that the animal sees in the
  first weeks, on top of small innate biases.
- References.
  - Cynader M, Berman N, Hein A (1973). Cats reared in stroboscopic illumination: effects on
    receptive fields in visual cortex. Proc Natl Acad Sci U S A 70:1353-4. PMID 4514306.
    doi:10.1073/pnas.70.5.1353 [abstract]
  - Cynader M, Chernenko G (1976). Abolition of direction selectivity in the visual cortex of the
    cat. Science 193:504-5. PMID 941025. doi:10.1126/science.941025 [abstract]
  - Kennedy H, Orban GA (1983). Response properties of visual cortical neurons in cats reared in
    stroboscopic illumination. J Neurophysiol 49:686-704. PMID 6834094.
    doi:10.1152/jn.1983.49.3.686 [abstract]
  - Pasternak T, Schumer RA, Gizzi MS, Movshon JA (1985). Abolition of visual cortical direction
    selectivity affects visual behavior in cats. Exp Brain Res 61:214-7. PMID 4085599.
    doi:10.1007/BF00235638 [abstract]
  - Humphrey AL, Saul AB (1998). Strobe rearing reduces direction selectivity in area 17 by
    altering spatiotemporal receptive-field structure. J Neurophysiol 80:2991-3004. PMID 9862901.
    doi:10.1152/jn.1998.80.6.2991 [abstract]
  - Daw NW, Wyatt HJ (1976). Kittens reared in a unidirectional environment: evidence for a
    critical period. J Physiol 257:155-70. PMID 948048. doi:10.1113/jphysiol.1976.sp011361
    [abstract]
  - Li Y, Fitzpatrick D, White LE (2006). The development of direction selectivity in ferret
    visual cortex requires early visual experience. Nat Neurosci 9:676-81. PMID 16604068.
    doi:10.1038/nn1684 [abstract]
  - Li Y, Van Hooser SD, Mazurek M, White LE, Fitzpatrick D (2008). Experience with moving
    visual stimuli drives the early development of cortical direction selectivity. Nature
    456:952-6. PMID 18946471. doi:10.1038/nature07417 [abstract]
  - Van Hooser SD, Li Y, Christensson M, Smith GB, White LE, Fitzpatrick D (2012). Initial
    neighborhood biases and the quality of motion stimulation jointly influence the rapid
    emergence of direction preference in visual cortex. J Neurosci 32:7258-66. PMID 22623671.
    doi:10.1523/JNEUROSCI.0230-12.2012 [abstract]
  - Roy A, Christie IK, Escobar GM, et al., Van Hooser SD (2018). Does experience provide a
    permissive or instructive influence on the development of direction selectivity in visual
    cortex? Neural Dev 13:16. PMID 30001203. doi:10.1186/s13064-018-0113-x [abstract; a review
    of experiments]
  - Roy A, Wang S, Meschede-Krasa B, Breffle J, Van Hooser SD (2020). An early phase of
    instructive plasticity before the typical onset of sensory experience. Nat Commun 11:11.
    PMID 31896763. doi:10.1038/s41467-019-13872-1 [abstract]

### 6. In mouse cortex and zebrafish tectum, direction selectivity is present without visual experience; spontaneous retinal waves resemble forward optic flow

- What was done. Two-photon calcium imaging of cortical neurons in mice just after eye opening
  and in dark-reared mice; imaging of tectal neurons in larval zebrafish with and without
  patterned visual experience; imaging of spontaneous retinal activity ("retinal waves") in
  newborn mice before eye opening, with chronic disruption of wave direction.
- What was found. In mice, nearly all orientation-selective neurons are also direction selective
  just after eye opening, and direction selectivity develops normally in dark-reared mice. In
  zebrafish, receptive-field size, map position, and direction and size selectivity are in place
  soon after synapses form and do not need patterned vision. Before eye opening, waves of
  spontaneous retinal activity travel through the whole visual system; during a transient window
  their direction of travel resembles the optic flow produced by forward self-motion, and
  disrupting that directionality alters the later direction selectivity of superior colliculus
  neurons.
- Status: before experience (in these species). The mechanism is internally generated,
  structured activity that stands in for experience.
- Dispute: this is a real species difference with section 5 (the mouse paper states that its
  result is "distinctly different from that in ferrets"), not a failed replication. The authors
  note close similarities with the development of direction selectivity in the mouse retina.
- Bears on: a system can be given direction-of-change channels without visual experience if it
  is given a pre-experience training signal; the biological one resembles the flow field of
  forward locomotion, which is exactly the dominant signal an egocentric walker will see.
- References.
  - Rochefort NL, Narushima M, Grienberger C, Marandi N, Hill DN, Konnerth A (2011). Development
    of direction selectivity in mouse cortical neurons. Neuron 71:425-32. PMID 21835340.
    doi:10.1016/j.neuron.2011.06.013 [abstract]
  - Niell CM, Smith SJ (2005). Functional imaging reveals rapid development of visual response
    properties in the zebrafish tectum. Neuron 45:941-51. PMID 15797554.
    doi:10.1016/j.neuron.2005.01.047 [abstract]
  - Ackman JB, Burbridge TJ, Crair MC (2012). Retinal waves coordinate patterned activity
    throughout the developing visual system. Nature 490:219-25. PMID 23060192.
    doi:10.1038/nature11529 [abstract]
  - Ge X, Zhang K, Gribizis A, Hamodi AS, Sabino AM, Crair MC (2021). Retinal waves prime visual
    motion detection by simulating future optic flow. Science 373:eabd0830. PMID 34437090.
    doi:10.1126/science.abd0830 [abstract]

### 7. Two-eye units that respond to disparity are present within days of birth

- What was done. Macaque monkeys; single-unit recording in primary visual cortex of anaesthetised
  infants from postnatal day 6, with gratings shown to the two eyes at varying relative phase.
- What was found. An adult-like proportion of units was sensitive to interocular disparity at
  day 6, several weeks before behavioural stereopsis appears in monkeys, and ocular dominance was
  indistinguishable from adults. What was immature was spatial-frequency tuning and overall
  responsiveness, which improved over the first 4 weeks.
- Status: before experience (6 days of vision at most).
- Dispute: none found. In kittens the picture is weaker: before week 4 cortical units lack
  disparity specificity (Pettigrew 1974, section 3).
- Bears on: a depth-from-two-views channel can be wired in; its precision is what experience
  adds. On a robot the depth sensor delivers this channel directly.
- Reference.
  - Chino YM, Smith EL, Hatta S, Cheng H (1997). Postnatal development of binocular disparity
    sensitivity in neurons of the primate visual cortex. J Neurosci 17:296-307. PMID 8987756.
    doi:10.1523/JNEUROSCI.17-01-00296.1997 [abstract]

### 8. Two-eye correspondence is kept, and matched, only by concordant input to both eyes in an early window

- What was done. Kittens with one eyelid sutured for various periods at various ages; kittens
  with a surgically induced squint; infant monkeys reared wearing prisms; mice and ferrets
  imaged across the critical period, with and without dark rearing; cats dark-reared to about
  4 months and then tested behaviourally on a jumping stand for depth thresholds with one and
  with two eyes; children treated for congenital cataract tested for stereopsis.
- What was found. Closing one eye for as little as 3 to 4 days in the fourth or fifth week
  sharply reduces the units driven by that eye; susceptibility starts near the fourth week,
  stays high to weeks 6 to 8, is gone by about 3 months, and is absent in adults. Monkeys
  deprived from birth lose binocular units that were present at 2 days. Prism-reared monkeys
  have 22 percent binocular units against 81 percent normally, are blind to random-dot depth,
  and do not recover in 3 years. In mice, a unit's preferred orientation is at first different
  through the two eyes and becomes matched during the critical period; deprivation in that
  period blocks the matching irreversibly, although a substantial part of the correspondence
  survives dark rearing. In ferrets, three initially misaligned orientation maps (left eye,
  right eye, both) are brought into register by experience. Dark-reared cats recover acuity but
  never do better with two eyes than with one. Of 30 children treated for congenital cataract
  who had no clinical stereopsis, 7 showed coarse stereopsis on a special test, those with the
  shortest deprivation.
- Status: needs early experience.
- Dispute: none on the main result. Normal kittens show a rapid improvement of binocular depth
  thresholds in weeks 5 to 6 (Timney 1981).
- Bears on: alignment between two views of the same region is an experience-dependent
  correspondence, not a constant; the same should be expected for aligning camera, depth and
  lidar.
- References.
  - Hubel DH, Wiesel TN (1970). The period of susceptibility to the physiological effects of
    unilateral eye closure in kittens. J Physiol 206:419-36. PMID 5498493.
    doi:10.1113/jphysiol.1970.sp009022 [abstract]
  - Wiesel TN, Hubel DH (1963). Single-cell responses in striate cortex of kittens deprived of
    vision in one eye. J Neurophysiol 26:1003-17. PMID 14084161. doi:10.1152/jn.1963.26.6.1003
    [secondary: summarised in the 1970 abstract above]
  - Hubel DH, Wiesel TN (1965). Binocular interaction in striate cortex of kittens reared with
    artificial squint. J Neurophysiol 28:1041-59. PMID 5883731. doi:10.1152/jn.1965.28.6.1041
    [unverified: no abstract; result (loss of binocular units after squint) stated from memory]
  - Crawford ML, Smith EL, Harwerth RS, von Noorden GK (1984). Stereoblind monkeys have few
    binocular neurons. Invest Ophthalmol Vis Sci 25:779-81. PMID 6735641 [abstract]
  - Wang BS, Sarnaik R, Cang J (2010). Critical period plasticity matches binocular orientation
    preference in the visual cortex. Neuron 65:246-56. PMID 20152130.
    doi:10.1016/j.neuron.2010.01.002 [abstract]
  - Sarnaik R, Wang BS, Cang J (2014). Experience-dependent and independent binocular
    correspondence of receptive field subregions in mouse visual cortex. Cereb Cortex
    24:1658-70. PMID 23389996. doi:10.1093/cercor/bht027 [abstract]
  - Chang JT, Whitney D, Fitzpatrick D (2020). Experience-dependent reorganization drives
    development of a binocularly unified cortical representation of orientation. Neuron
    107:338-350. PMID 32428433. doi:10.1016/j.neuron.2020.04.022 [abstract]
  - Kaye M, Mitchell DE, Cynader M (1981). Depth perception, eye alignment and cortical ocular
    dominance of dark-reared cats. Brain Res 254:37-53. PMID 7272771.
    doi:10.1016/0165-3806(81)90057-2 [abstract]
  - Timney B (1981). Development of binocular depth perception in kittens. Invest Ophthalmol
    Vis Sci 21:493-6. PMID 7275536 [abstract]
  - Tytla ME, Lewis TL, Maurer D, Brent HP (1993). Stereopsis after congenital cataract. Invest
    Ophthalmol Vis Sci 34:1767-73. PMID 8473116 [abstract]

### 9. Darkness postpones the early window; a few hours of light start it

- What was done. Cats reared in total darkness for 1.5 to 10 months, then tested behaviourally
  for acuity on a jumping stand, or given 6 hours of light during dark rearing and tested later
  for cortical plasticity.
- What was found. On first exposure to light the dark-reared cats appear blind; signs of vision
  appear after days (short deprivation) to 1 to 2 months (6 months or more of deprivation), and
  acuity then climbs to near-normal values (6.9 cycles per degree after 4 months of darkness
  and 4 months of light). Dark rearing extends the period in which cortex can be modified, and a
  single 6-hour pulse of light ends that extension: "once triggered, that process runs to
  completion in the absence of further input".
- Status: needs early experience; the clock of the window is itself started by experience.
- Bears on: a staged schedule in which plasticity of the lowest features is high until enough
  input has arrived, then falls, is what the biology does; the schedule is driven by input, not
  by age.
- References.
  - Timney B, Mitchell DE, Giffin F (1978). The development of vision in cats after extended
    periods of dark-rearing. Exp Brain Res 31:547-60. PMID 658180. doi:10.1007/BF00239811
    [abstract]
  - Mower GD, Christen WG, Caplan CJ (1983). Very brief visual experience eliminates plasticity
    in the cat visual cortex. Science 221:178-80. PMID 6857278. doi:10.1126/science.6857278
    [abstract]

### 10. Tolerance to small shifts (complex cells) needs input that is continuous in time

- What was done. 18 rats housed in light-proof cabinets from birth; from eye opening (postnatal
  day 14) to day 60 they spent 4 hours a day in an immersive display showing either natural
  movies or the same movies with the frame order scrambled (each frame shown for about 67 ms, so
  the image content was the same but the correlation between successive frames was near zero).
  Single-unit recording in primary visual cortex from day 60.
- What was found. Rats reared with scrambled frame order had a sizable reduction in the number
  of complex cells (units that respond to an oriented contour regardless of its exact position)
  and impaired properties in those that remained; simple cells (position-specific orientation
  tuning) developed normally.
- Status: needs early experience (of temporally continuous input).
- Dispute: none found; single study.
- Bears on: linking what a feature looked like at one tick to what it looks like at the next is
  what builds tolerance to small displacements; shape tuning itself does not need that
  continuity. This supports learning position tolerance from tick-to-tick tracking instead of
  building it in.
- Reference.
  - Matteucci G, Zoccolan D (2020). Unsupervised experience with temporal continuity of the
    visual environment is causally involved in the development of V1 complex cells. Sci Adv
    6:eaba3742. PMID 32523998. doi:10.1126/sciadv.aba3742 [fulltext for methods, abstract for
    result; the paper's discussion of computational models is excluded]

### 11. Tolerance to position and viewpoint keeps being rewritten in adults by what follows what

- What was done. Adult macaques: single units in inferior temporal cortex were recorded while
  the animal's ordinary viewing was altered so that one shape was swapped for another whenever
  the eye moved it to a particular retinal position. Adult humans: one shape was swapped for
  another during eye movements, or views of different faces were shown in a smooth rotation
  sequence.
- What was found. In monkeys, the units' position tolerance changed in the predicted direction,
  significantly within 1 hour, and more with more exposure. Human adults came to confuse the
  swapped shapes across retinal positions, and treated views of different faces as one face if
  they had been seen in a smooth temporal sequence but not if the views were jumbled.
- Status: continuously calibrated.
- Dispute: none found.
- Bears on: "same thing" across ticks is decided by temporal contiguity throughout life, so the
  tracker's link between successive appearances is itself the teaching signal for learned
  transforms.
- References.
  - Li N, DiCarlo JJ (2008). Unsupervised natural experience rapidly alters invariant object
    representation in visual cortex. Science 321:1502-7. PMID 18787171.
    doi:10.1126/science.1160028 [abstract]
  - Cox DD, Meier P, Oertelt N, DiCarlo JJ (2005). 'Breaking' position-invariant object
    recognition. Nat Neurosci 8:1145-7. PMID 16116453. doi:10.1038/nn1519 [abstract]
  - Wallis G, Bulthoff HH (2001). Effects of temporal association on recognition memory. Proc
    Natl Acad Sci U S A 98:4800-4. PMID 11287633. doi:10.1073/pnas.071028598 [abstract]

## B. Reflexes, self-motion and action

### 12. Gaze-stabilising reflexes work at the first exposure to light

- What was done. Rabbits reared in complete darkness for 7 months, eye movements recorded with
  implanted coils on first exposure to a rotating striped drum (0.06 to 60 degrees per second)
  and during head oscillation. Cats dark-reared to adulthood. Zebrafish larvae reared in
  darkness.
- What was found. In rabbits an optokinetic response (the eyes follow whole-field motion, then
  flick back) "could be immediately elicited" at first light and was normal in most respects,
  with slow-phase speed about two thirds of normal; the vestibulo-ocular reflex was present with
  about one third of normal amplitude. Dark-reared cats also show both reflexes at reduced gain.
  In zebrafish the vestibulo-ocular reflex is qualitatively normal in dark-reared larvae.
- Status: before experience (the reflex), with section 13 for its calibration.
- Bears on: a response to whole-field motion that cancels the agent's own rotation is one of the
  few things that is fully built in; on a robot this corresponds to compensating image motion
  with the known rotation before features are compared across ticks.
- References.
  - Collewijn H (1977). Optokinetic and vestibulo-ocular reflexes in dark-reared rabbits. Exp
    Brain Res 27:287-300. PMID 301828. doi:10.1007/BF00235504 [abstract]
  - Harris LR, Cynader M (1981). The eye movements of the dark-reared cat. Exp Brain Res
    44:41-56. PMID 7274362. doi:10.1007/BF00238748 [abstract]
  - Easter SS, Nicola GN (1997). The development of eye movements in the zebrafish (Danio
    rerio). Dev Psychobiol 31:267-76. PMID 9413674 [abstract]

### 13. The gain and symmetry of those reflexes are set by visual motion experience

- What was done. The same animals followed after light exposure; cats reared under strobe
  light; mice dark-reared from birth; children treated for congenital cataract tested for
  optokinetic following with each eye.
- What was found. Dark-reared cats do not recover reflex gain within 5 months of light; in
  rabbits about half of the deficit recovers, mostly in the first week, and the rest is
  permanent. Strobe-reared cats have a vestibulo-ocular gain of 0.6, full-gain optokinetic
  following only near 7 degrees per second (against up to 30 normally), no interaction between
  the two reflexes, and no recovery after 5 months. Dark-reared mice have reduced gains of both reflexes with normal saccade
  speed. In children deprived early by cataract, optokinetic following with one eye stays
  asymmetric (weak for motion toward the temple), and the sensitive period for this damage is
  long.
- Status: needs early experience.
- Bears on: the mapping from sensed self-rotation to expected image motion is calibrated by
  experience of real image slip, not fixed.
- References.
  - Harris and Cynader 1981; Collewijn 1977 (section 12).
  - Kennedy H, Courjon JH, Flandrin JM (1982). Vestibulo-ocular reflex and optokinetic nystagmus
    in adult cats reared in stroboscopic illumination. Exp Brain Res 48:279-87. PMID 7173363.
    doi:10.1007/BF00237224 [abstract]
  - McMullen CA, Andrade FH, Stahl JS (2004). Functional and genomic changes in the mouse ocular
    motor system in response to light deprivation from birth. J Neurosci 24:161-9.
    PMID 14715949. doi:10.1523/JNEUROSCI.3234-03.2004 [abstract]
  - Lewis TL, Maurer D, Brent HP (1989). Optokinetic nystagmus in normal and visually deprived
    children: implications for cortical development. Can J Psychol 43:121-40. PMID 2486492.
    doi:10.1037/h0084225 [abstract]
  - Lewis TL, Maurer D (2005). Multiple sensitive periods in human visual development: evidence
    from visually deprived children. Dev Psychobiol 46:163-83. PMID 15772974.
    doi:10.1002/dev.20055 [abstract; a review of the authors' experiments]

### 14. A symmetrically expanding dark patch triggers escape without prior experience of motion

- What was done. Domestic chicks hatched in darkness and housed singly with a hanging
  stationary thing at eye level, so that they had never seen anything move overhead; tested once
  with an overhead display (about 30 chicks per group). Laboratory mice tested on their first
  exposure to an overhead expanding disc. Infant and adult rhesus monkeys shown an expanding or a
  contracting silhouette. Mice dark-reared for one week from postnatal day 21.
- What was found. Chicks ran faster (escape) to a rapidly expanding disc and slowed down to a
  small disc sweeping overhead; the escape was driven by fast expansion, not by size or dimming
  alone (expanding versus receding, and expanding versus dimming controls). Mice escape within a
  second or freeze "on the animal's very first exposure to the stimulus". Monkeys of all ages
  avoided expansion and not contraction. In mice the probability of escape rises during the
  third postnatal week, one week of dark rearing suppresses that rise, and a single later
  exposure to the expanding disc reverses the suppression.
- Status: before experience, with experience-dependent tuning of how often it is expressed.
- Dispute: the monkey and first mouse studies used normally reared animals, so they show a
  response without prior exposure to that display, not without visual experience; only the chick
  study controls experience of motion. A 1965 monograph is usually cited for the same result in
  dark-reared chicks but could not be checked (see last section).
- Bears on: saliency. Rate of symmetric expansion of a region (time to contact) is a candidate
  for an innate priority signal that bypasses learned concepts.
- References.
  - Hebert M, Versace E, Vallortigara G (2019). Inexperienced preys know when to flee or to
    freeze in front of a threat. Proc Natl Acad Sci U S A 116:22918-22920. PMID 31659039.
    doi:10.1073/pnas.1915504116 [fulltext]
  - Yilmaz M, Meister M (2013). Rapid innate defensive responses of mice to looming visual
    stimuli. Curr Biol 23:2011-5. PMID 24120636. doi:10.1016/j.cub.2013.08.015 [fulltext]
  - Schiff W, Caviness JA, Gibson JJ (1962). Persistent fear responses in rhesus monkeys to the
    optical stimulus of "looming". Science 136:982-3. PMID 14498362.
    doi:10.1126/science.136.3520.982 [abstract]
  - Narushima M, Agetsuma M, Nabekura J (2022). Development and experience-dependent modulation
    of the defensive behaviors of mice to visual threats. J Physiol Sci 72:5. PMID 35255805.
    doi:10.1186/s12576-022-00831-7 [abstract]

### 15. Animals that walk on their first day avoid a visible drop-off at their first test

- What was done. The "visual cliff": a sheet of glass over a patterned surface that is directly
  under the glass on one side and far below it on the other. Chicks, kids and lambs were tested
  in their first day of life; rats were reared in darkness and tested on first exposure to
  light; kittens were reared in darkness and tested in the light.
- What was found. As secondary descriptions report it, chicks, kids and lambs do not step onto
  the deep side, and lambs and kids placed on the glass over the deep side "freeze in defensive
  postures with front legs rigid". Dark-reared kittens, in contrast, "walked repeatedly onto the
  deep side of the visual cliff in the light"; they are said to avoid it after about a week of
  light (that last detail is from a web summary only). A separate study found that
  rearing chicks for 22 to 118 hours over a visible depth progressively abolished their
  avoidance (120 chicks), so the starting bias can be unlearned.
- Status: before experience in animals that are mobile at birth; needs early experience in
  kittens (see section 16).
- Dispute and caution. The original monograph has no abstract in any index and its full text
  was not obtained, so the result is confirmed only through reviews that describe it. The often
  repeated statement that dark-reared rats avoided the deep side on first exposure as well as
  light-reared rats could not be confirmed here; web summaries of that 1957 paper contradict one
  another, and later work reports that long dark rearing produces a deficit that recovers in the
  light. The cue is thought to be motion parallax, which was not checked here.
- Bears on: a relation between the agent and a surface discontinuity (distance to the ground
  ahead) can be responded to without learning in some species, but the cat result says it need
  not be built in for a system that will have early experience.
- References.
  - Walk RD, Gibson EJ (1961). A comparative and analytical study of visual depth perception.
    Psychol Monogr 75(15):1-44. doi:10.1037/h0093827 [secondary: described in LoBue and Adolph
    2019 (PMC6716607) and in Adolph and Schmuckler 2024 (PMC11212672); species list confirmed in
    Rodkey 2015]
  - Walk RD, Gibson EJ, Tighe TJ (1957). Behavior of light- and dark-reared rats on a visual
    cliff. Science 126:80-1. PMID 13442652. doi:10.1126/science.126.3263.80-a [unverified
    result: existence and subject confirmed, no abstract]
  - Kaufman LW (1976). Duration of early visual experience and visual cliff behavior of chicks.
    Dev Psychobiol 9:1-4. PMID 1254101. doi:10.1002/dev.420090102 [abstract]
  - Rodkey EN (2015). The visual cliff's forgotten menagerie: rats, goats, babies, and
    myth-making in the history of psychology. J Hist Behav Sci 51:113-40. PMID 25728287.
    doi:10.1002/jhbs.21712 [abstract; a history of the experiments]

### 16. In kittens, visually guided placing and drop-off avoidance appear only after vision combined with self-produced movement

- What was done. Ten pairs of kittens, reared in darkness except for 3 hours a day in a
  striped cylinder. One kitten of each pair walked in a harness; the other rode in a gondola
  that the first kitten's movements drove, so both received the same visual motion but only one
  produced it. Neither could see its own limbs. Tests: extending the paws toward an approaching
  surface, the visual cliff, and blinking to an approaching hand.
- What was found. As described in secondary summaries of the paper: every active kitten
  developed visually guided paw placement within at most 63 hours of exposure (most by about 33
  hours) and avoided the deep side on every trial; no passive kitten had developed paw placement
  after the same exposure, and passive kittens chose the deep and shallow sides about equally.
  Pupil reflex, following a moving hand with the eyes, and placing on touch were normal in all.
  The summary adds that passive kittens tested again after 2 further days in the light
  performed normally.
- Status: needs early experience, of a specific kind (visual change that is contingent on the
  animal's own movement). Contested.
- Dispute. A 1988 replication and extension reported that kittens moved passively did
  discriminate depth if the display held their attention, and attributed the original deficit
  to inattention; later commentators treat the strong claim (self-produced movement is
  necessary) as challenged. The 1988 paper has no abstract and was confirmed only through three
  papers that cite it.
- Bears on: the copy of the action just taken. The result says that visual change is only
  useful for building guidance when it arrives together with the command that caused it.
- References.
  - Held R, Hein A (1963). Movement-produced stimulation in the development of visually guided
    behavior. J Comp Physiol Psychol 56:872-6. PMID 14050177. doi:10.1037/h0040546 [secondary:
    a teaching summary that reproduces the paper's table, plus Bermejo, Hug and Di Paolo 2020
    (PMC7248214)]
  - Walk RD, Shepherd JD, Miller DR (1988). Attention and the depth perception of kittens. Bull
    Psychon Soc 26:248-51. doi:10.3758/bf03337301 [secondary: PMC7198821 and PMC9632294]

### 17. Guiding a limb to a seen place is learned from seeing that limb move

- What was done. Kittens reared without sight of their limbs; infant macaques reared from
  birth in an apparatus that hid their bodies, with one hand exposed at 35 days; a stump-tailed
  macaque study with open-loop reaching tests; newly hatched chicks reared wearing prisms that
  shift the image 8.5 degrees sideways; one congenitally blind child filmed from the moment
  sight was restored.
- What was found. Kittens that had never seen their limbs still extended them when carried
  toward a surface, but could not guide a paw to the solid parts of an interrupted surface.
  Monkeys watched the newly visible hand for long periods; reaching was poor at first and
  improved over 10 hours of viewing, with little transfer to the unseen hand; deprived monkeys
  could learn a reach to one target but generalised poorly to new directions. Chicks adapted
  their pecking to the prisms by day 8 and overshot the other way when the prisms were removed.
  The child's reaching and grasping became accurate after "less than a half hour of spatially
  informative experience".
- Status: learned, and continuously calibrated (prism adaptation with an after-effect).
- Dispute: an older report that chicks never adapt to prisms was not verified (last section).
  The extension response to an approaching surface belongs with section 14, not here.
- Bears on: the transform from a seen location to a motor command is a learned transform
  conditioned on the action copy; it is quick to learn (tens of minutes to hours) once the
  effector is visible.
- References.
  - Hein A, Held R (1967). Dissociation of the visual placing response into elicited and guided
    components. Science 158:390-2. PMID 6061894. doi:10.1126/science.158.3799.390 [abstract]
  - Held R, Bauer JA (1967). Visually guided reaching in infant monkeys after restricted
    rearing. Science 155:718-20. PMID 4959671. doi:10.1126/science.155.3763.718 [abstract]
  - Bauer J, Held R (1975). Comparison of visually guided reaching in normal and deprived infant
    monkeys. J Exp Psychol Anim Behav Process 1:298-308. PMID 811753.
    doi:10.1037//0097-7403.1.4.298 [abstract]
  - Rossi PJ (1968). Adaptation and negative aftereffect to lateral optical displacement in
    newly hatched chicks. Science 160:430-2. PMID 5644046. doi:10.1126/science.160.3826.430
    [abstract]
  - Chen J, Wu ED, Chen X, Zhu LH, Li X, Thorn F, Ostrovsky Y, Qu J (2016). Rapid integration of
    tactile and visual information by a newly sighted child. Curr Biol 26:1069-74.
    PMID 27040777. doi:10.1016/j.cub.2016.02.065 [abstract]

### 18. Visual cortex signals a mismatch between own movement and visual flow only after reared with the two coupled

- What was done. Mice were reared so that their only visual experience was in a virtual
  corridor, either with visual flow coupled to their own running or with flow unrelated to
  their running. Activity of identified layer 2/3 neurons in primary visual cortex was then
  recorded during brief halts of the flow while the mouse kept running.
- What was found. Responses to the mismatch in excitatory neurons "were strongly experience
  dependent": they developed with coupled experience and not with uncoupled experience.
- Status: learned (needs experience of the coupling; the study used early rearing).
- Dispute: none found. The authors' circuit interpretation is theirs; only the rearing result
  is used here.
- Bears on: predicting the next-tick visual change from the action copy is learned from coupled
  experience, even at the first cortical stage; it is not something the animal starts with.
- Reference.
  - Attinger A, Wang B, Keller GB (2017). Visuomotor coupling shapes the functional development
    of mouse visual cortex. Cell 169:1291-1302. PMID 28602353. doi:10.1016/j.cell.2017.05.023
    [abstract; model excluded]

## C. Newly hatched chicks and other animals reared in controlled visual worlds

### 19. Dark-hatched chicks approach dots that move with jointed, speed-changing or self-started motion

- Top-down framing in the source: yes (described there as detection of "animacy" or
  "biological motion"). Reported here as features of motion.
- What was done. Domestic chicks incubated and hatched in complete darkness (765 chicks in the
  main study) were given, as their first visual exposure, a 6-minute choice between two displays
  of 13 light points, one on a screen at each end of an 80 cm runway: points moving as the joints of a walking
  animal move, the same points rotating as one rigid body, the same points moving at random, or
  the walking pattern with the points' starting positions scrambled. Later studies used one
  moving red patch that kept constant speed or sped up and slowed down, or a patch that started
  to move by itself against one set in motion by a collision.
- What was found. Chicks approached the jointed-motion display over rigid rotation and over
  random motion. The scrambled version was approached as much as the intact one, and the pattern
  taken from a walking cat as much as that from a hen, so the preference is for the local motion
  of the points (pendular, semi-rigid, with speed changes), not for any whole shape. Chicks also
  approached a patch that visibly changed speed over one at constant speed, and a patch that
  started moving by itself over one that was pushed. An upright display was preferred to the
  same display upside down.
- Status: before experience, contested in detail.
- Dispute. A Japanese group found that untrained chicks and chicks shown only a stationary
  pattern showed no significant preference, and that the preference appeared after prior
  exposure to any moving display, "not learned, but induced by motion stimuli". An older finding
  is in line with that: dark-reared chicks develop their preference for one of two test objects
  only some hours after non-specific stimulation (running in a wheel). So the bias may need a
  non-specific trigger before it shows.
- Bears on: saliency. A small set of motion features (onset of motion without contact, change
  of speed, jointed relative motion of parts) attract approach before anything has been
  learned; these can be read off the motion extractor without any stored concept.
- References.
  - Vallortigara G, Regolin L, Marconato F (2005). Visually inexperienced chicks exhibit
    spontaneous preference for biological motion patterns. PLoS Biol 3:e208. PMID 15934787.
    doi:10.1371/journal.pbio.0030208 [fulltext]
  - Vallortigara G, Regolin L (2006). Gravity bias in the interpretation of biological motion by
    inexperienced chicks. Curr Biol 16:R279-80. PMID 16631570. doi:10.1016/j.cub.2006.03.052
    [secondary: described in three later open-access papers, for example PMC10864568]
  - Rosa-Salva O, Grassi M, Lorenzi E, Regolin L, Vallortigara G (2016). Spontaneous preference
    for visual cues of animacy in naive domestic chicks: the case of speed changes. Cognition
    157:49-60. PMID 27592411. doi:10.1016/j.cognition.2016.08.014 [abstract]
  - Mascalzoni E, Regolin L, Vallortigara G (2010). Innate sensitivity for self-propelled causal
    agency in newly hatched chicks. Proc Natl Acad Sci U S A 107:4483-5. PMID 20160095.
    doi:10.1073/pnas.0908792107 [abstract]
  - Miura M, Matsushima T (2012). Preference for biological motion in domestic chicks:
    sex-dependent effect of early visual experience. Anim Cogn 15:871-9. PMID 22622813.
    doi:10.1007/s10071-012-0514-x [abstract]
  - Bolhuis JJ, Johnson MH, Horn G (1985). Effects of early experience on the development of
    filial preferences in the domestic chick. Dev Psychobiol 18:299-308. PMID 4043547.
    doi:10.1002/dev.420180403 [abstract]

### 20. A preference for a face-like arrangement of blobs without having seen a face: yes in chicks, disputed in monkeys

- Top-down framing in the source: yes ("face template", "face prototype").
- What was done. Chicks, 2 days old, that had never seen the arrangement of features of a face,
  chose between schematic patterns. Monkeys were reared by humans who wore masks so that the
  infants never saw a face: in one study for 6 to 24 months, tested by looking time at
  photographs before their first sight of a face; in another, 3 monkeys reared by staff in
  welders' masks with 4 controls, tested by gaze tracking from 90 days and by functional imaging
  to one year.
- What was found. Chicks approached the pattern with two blobs above one, and the preference
  survived controls for "more elements in the upper half". In the first monkey study the
  face-deprived monkeys looked longer at faces than at other things and discriminated both human
  and monkey faces, then narrowed to the species they were first shown for a month. In the
  second, the deprived monkeys "did not look preferentially at faces, and instead looked more
  often at regions containing hands"; they developed no face-selective cortical regions but did
  develop regions for hands, bodies and scenes and had normal retinotopy. All monkeys, deprived
  or not, looked at small dark high-contrast regions and edges.
- Status: contested.
- Dispute. The two monkey studies disagree on whether looking at faces needs face experience;
  the second group concludes that face looking is learned and that an innate retinotopic layout
  plus what the animal looks at is enough to place category regions, and the same paper reports a
  critic's reading that the data fit an innate bias that needs face experience to be
  maintained.
- Bears on: whether any category-specific detector must be built in. The cleanest controlled
  primate result says no: category regions follow from an innate map plus experience, and the
  only unlearned looking bias common to all animals was toward small, dark, high-contrast
  regions and edges.
- References.
  - Rosa-Salva O, Regolin L, Vallortigara G (2010). Faces are special for newly hatched chicks:
    evidence for inborn domain-specific mechanisms underlying spontaneous preferences for
    face-like stimuli. Dev Sci 13:565-77. PMID 20590721. doi:10.1111/j.1467-7687.2009.00914.x
    [abstract]
  - Sugita Y (2008). Face perception in monkeys reared with no exposure to faces. Proc Natl Acad
    Sci U S A 105:394-8. PMID 18172214. doi:10.1073/pnas.0706079105 [abstract]
  - Arcaro MJ, Schade PF, Vincent JL, Ponce CR, Livingstone MS (2017). Seeing faces is necessary
    for face-domain formation. Nat Neurosci 20:1404-1412. PMID 28869581. doi:10.1038/nn.4635
    [fulltext]

### 21. A chick learns the first moving thing it sees, well enough to recognise it from new viewpoints

- Top-down framing in the source: yes ("invariant object recognition machinery is an inherent
  feature of the newborn brain"). Reported here as a learning result.
- What was done. Newly hatched chicks were raised for 2 weeks in chambers whose only visual
  content was one virtual shape on a screen. In week 1 the shape rotated through a 60 degree
  range of viewpoints (or was shown from a single view); in week 2 the chick chose between that
  shape and another, shown from familiar and new viewpoints, with automated tracking.
- What was found. Chicks recognised the reared shape across large new changes of viewpoint,
  told apart two things that differed only in which colour went with which shape, did so from
  images shown for 125 ms each, and could do it after rearing with a single view. Sensitivity to
  the particular view was learned alongside, with more views giving better recognition of
  familiar views.
- Status: learned, from the first exposure and within days.
- Dispute: none on the data; the claim that tolerance to viewpoint is innate is contradicted by
  the same laboratory's later rearing manipulations (section 22).
- Bears on: acquiring a concept on first encounter is biologically realistic, and the binding
  of several feature channels (colour with shape) into one concept is available at once.
- References.
  - Wood JN (2013). Newborn chickens generate invariant object representations at the onset of
    visual object experience. Proc Natl Acad Sci U S A 110:14000-5. PMID 23918372.
    doi:10.1073/pnas.1308246110 [abstract]
  - Wood JN (2014). Newly hatched chicks solve the visual binding problem. Psychol Sci
    25:1475-81. PMID 24840718. doi:10.1177/0956797614528955 [abstract]
  - Wood JN, Wood SMW (2017). Measuring the speed of newborn object recognition in controlled
    visual worlds. Dev Sci 20. PMID 28593689. doi:10.1111/desc.12470 [abstract]
  - Wood JN, Wood SMW (2020). One-shot learning of view-invariant object representations in
    newborn chicks. Cognition 199:104192. PMID 32199170. doi:10.1016/j.cognition.2020.104192
    [abstract]

### 22. That learning succeeds only when the image changes slowly and smoothly, and the thing has surface

- What was done. The same chambers, with the reared shape made to rotate quickly or slowly, to
  move smoothly or in jumps, to be followed in time by views of itself or by views of other
  things, to be a shaded solid or a line drawing, or to pass behind a screen.
- What was found. With slow, smooth change the chicks recognised the shape from new viewpoints
  and bound colour with shape. With fast rotation their recognition became tied to the views
  seen, and the amount of viewpoint tolerance fell in step with rotation speed. With non-smooth
  change, or with image sequences that mixed different things, recognition was "severely
  impaired", in most chicks at chance after more than 100 hours of exposure. Chicks reared with
  a line drawing also stayed at chance. Within the first few days chicks also behaved as
  if a thing that had passed out of view still existed ("object permanence" in the source),
  even when reared without ever seeing an occlusion, but not when the reared thing had moved on
  a discontinuous path. Given equal exposure to a
  slowly and a quickly rotating shape, most chicks came to prefer the slow one.
- Status: needs early experience (of slow, smooth change). "Not a hardwired property of vision,
  but learned rapidly" is the authors' own conclusion.
- Dispute: none found; several studies from one laboratory with automated scoring. The rat
  result in section 10 agrees at the level of single units.
- Bears on: tracking. Linking a feature group across ticks requires that its feature values
  change by small steps; the same continuity is what lets tolerance to viewpoint and continuation
  behind an occluder be learned instead of built in.
- References.
  - Wood JN (2016). A smoothness constraint on the development of object recognition. Cognition
    153:140-5. PMID 27208825. doi:10.1016/j.cognition.2016.04.013 [abstract]
  - Wood JN, Wood SM (2016). The development of newborn object recognition in fast and slow
    visual worlds. Proc Biol Sci 283:20160166. PMID 27097925. doi:10.1098/rspb.2016.0166
    [abstract]
  - Wood JN, Wood SMW (2018). The development of invariant object recognition requires visual
    experience with temporally smooth objects. Cogn Sci 42:1391-1406. PMID 29537108.
    doi:10.1111/cogs.12595 [abstract; the computational models the paper refers to are excluded]
  - Wood JN, Prasad A, Goldman JG, Wood SM (2016). Enhanced learning of natural visual sequences
    in newborn chicks. Anim Cogn 19:835-45. PMID 27079969. doi:10.1007/s10071-016-0982-5
    [abstract]
  - Prasad A, Wood SMW, Wood JN (2019). Using automated controlled rearing to explore the
    origins of object permanence. Dev Sci 22:e12796. PMID 30589167. doi:10.1111/desc.12796
    [abstract; top-down framing in the source]
  - Wood JN, Wood SMW (2024). The development of object recognition requires experience with the
    surface features of objects. Animals (Basel) 14:284. PMID 38254453. doi:10.3390/ani14020284
    [abstract]
  - Wood JN (2017). Spontaneous preference for slowly moving objects in visually naive animals.
    Open Mind 1:111-122. doi:10.1162/opmi_a_00012 [abstract]

### 23. A moving region is separated from its background the first time one is seen, and motion is required

- Top-down framing in the source: yes ("object-based inductive bias", "amodal completion").
- What was done. Chicks reared with one virtual shape on one background were tested with the
  shape on familiar and new backgrounds. In an older imprinting study chicks reared for 2 days
  with a red cardboard triangle chose on day 3 between the triangle partly hidden behind a bar
  and the triangle cut into separate fragments.
- What was found. Chicks recognised the reared shape "equally well across familiar and novel
  backgrounds", but only when the reared shape had moved; "the development of object parsing
  requires motion cues". Chicks reared with a whole triangle approached the partly hidden
  triangle over the fragments, and chicks reared with a partly hidden triangle approached a
  whole one.
- Status: before experience for separation by motion (it works on the first thing seen);
  the treatment of two visible pieces either side of an occluder as one region was shown at
  day 3 after 2 days of rearing, so it is early but not shown to precede experience.
- Dispute: none found.
- Bears on: per-tick segmentation. A region that changes together against its surround can be
  split off without any stored concept, and that is the only segmentation shown to work at the
  start.
- References.
  - Wood SMW, Wood JN (2021). One-shot object parsing in newborn chicks. J Exp Psychol Gen
    150:2408-2420. PMID 33749292. doi:10.1037/xge0001043 [abstract]
  - Regolin L, Vallortigara G (1995). Perception of partly occluded objects by young chicks.
    Percept Psychophys 57:971-6. PMID 8532500. doi:10.3758/bf03205456 [abstract]

### 24. Shading is read as relief with light assumed from above, even after rearing with light from below

- What was done. Chicks reared in an environment lit from below were tested on whether they
  treat a shaded disc as a bump or a dent.
- What was found. As described by later papers, the chicks still read the shading as if light
  came from above, and the author concluded that the assumption is rigid and probably innate.
- Status: before experience, on one old study that could not be read directly.
- Dispute. Human evidence points the other way: newly sighted children cannot use shading
  (section 30).
- Bears on: whether a lighting assumption must be built in for shape from shading. With a depth
  sensor the question largely disappears, since relief is measured.
- Reference.
  - Hershberger W (1970). Attached-shadow orientation perceived as depth by chickens reared in
    an environment illuminated from below. J Comp Physiol Psychol 73:407-11. PMID 5514675.
    doi:10.1037/h0030223 [secondary: described in two later animal studies, PMC12748125 and
    PMC12547090]

### 25. Colour: telling wavelengths apart survives deprivation; keeping a colour constant under changing light needs early broadband experience

- What was done. Infant macaques reared for nearly a year in a room lit only by monochromatic
  lights, then trained and tested on colour matching, similarity judgement and constancy. One
  macaque reared for its first 3 months under far-red light; one squirrel monkey reared for 4
  months in a dim colourless environment. Twelve people treated for dense congenital cataract
  tested with a colour-arrangement test.
- What was found. The monochromatically reared macaques could match colours after extensive
  training, but judged colour similarity abnormally and had "severe deficits in color
  constancy": their choices followed wavelength and did not compensate for a change in the
  illuminant. The two shorter deprivations left spectral sensitivity, chromatic induction and
  colour discrimination normal. The human group arranged colours normally.
- Status: before experience for wavelength discrimination; needs early experience for constancy
  under changing illumination.
- Dispute. The studies differ in duration (3 to 4 months against nearly a year) and in what was
  tested, so "striking absence of long-lasting effects" and "indispensable" are both in the
  literature. No replication of the one-year study was found.
- Bears on: a colour channel such as Red can be innate as a raw measurement, but treating a
  surface as the same colour across lighting is a learned normalisation.
- References.
  - Sugita Y (2004). Experience in early infancy is indispensable for color perception. Curr
    Biol 14:1267-71. PMID 15268857. doi:10.1016/j.cub.2004.07.020 [abstract]
  - Brenner E, Cornelissen F, Nuboer W (1990). Striking absence of long-lasting effects of early
    color deprivation on monkey vision. Dev Psychobiol 23:441-8. PMID 2253820.
    doi:10.1002/dev.420230506 [abstract]
  - Di S, Neitz J, Jacobs GH (1987). Early color deprivation and subsequent color vision in a
    dichromatic monkey. Vision Res 27:2009-13. PMID 3447353. doi:10.1016/0042-6989(87)90064-2
    [abstract]
  - Pitchaimuthu K, Sourav S, Bottari D, Banerjee S, Shareef I, Kekunnaya R, Roder B (2019).
    Color vision in sight recovery individuals. Restor Neurol Neurosci 37:583-590.
    PMID 31839614. doi:10.3233/RNN-190928 [abstract]

## D. People who gain sight late, and people deprived in infancy

Two populations are used. "Newly sighted" means children and adults born with dense cataracts in
both eyes (or blinded in infancy) and operated on years later, tested from the first hours;
most of the data come from programmes in India and Ethiopia. Their pre-operative vision is
usually limited to light and to hand movements close to the face, so "no visual experience" is
an approximation. "Infant cataract" means people born with dense cataracts that were removed in
the first weeks or months, tested years later.

### 26. On the first days, a seen shape is not matched to a felt shape; the match appears within days

- What was done. Congenitally blind children and adolescents were tested within 48 hours of
  surgery: they felt a block and then had to choose it by sight from two. One young congenitally
  blind child was filmed from the first moment of sight. A man who lost sight at about
  10 months and received corneal grafts at 52 was first examined 48 days after his first
  operation.
- What was found. There was "a lack of immediate transfer, but such cross-modal mappings
  developed rapidly"; three of five participants retested days to weeks later had improved
  substantially. The young child recognised by sight a thing she had looked at while holding it
  32 hours after first sight, and transferred from touch alone to sight the next day. The older
  man could at once read a wall clock and upper-case letters that he had learned by touch, and
  could not read lower-case letters, which he had never felt.
- Status: learned, quickly (days), once simultaneous seeing and touching is available.
- Dispute. The older single case suggests direct transfer, but he had 10 months of normal
  vision in infancy and his test came weeks after surgery. The child and the group agree with
  each other.
- Bears on: correspondences between sensors (camera with lidar or depth) should be learned from
  co-occurrence; the biological system does not start with them but acquires them in days.
- References.
  - Held R, Ostrovsky Y, de Gelder B, Gandhi T, Ganesh S, Mathur U, Sinha P (2011). The newly
    sighted fail to match seen with felt. Nat Neurosci 14:551-3. PMID 21478887.
    doi:10.1038/nn.2795 [abstract; the count of five participants is from PMC9674209]
  - Chen et al. 2016 (section 17) [abstract]
  - Gregory RL, Wallace JG (1963). Recovery from early blindness: a case study. Experimental
    Psychology Society Monograph No. 2. Cambridge: Heffer.
    http://www.richardgregory.org/papers/recovery_blind/recovery-from-early-blindness.pdf
    [fulltext]

### 27. Right after sight onset, regions that move together are grouped into one thing; static grouping cues do not work

- What was done. Three congenitally blind individuals in India were tested soon after
  treatment with overlapping outline shapes, shapes made of regions of different
  colour, and the same displays with parts in motion; one person blind until age 12 was tested
  20 years after surgery.
- What was found. Early on, "prominent figural cues of grouping, such as good continuation and
  junction structure, were largely ineffective for image parsing". (The full paper describes
  over-segmentation, with each closed region of overlapping outlines counted as a separate
  thing; that detail is from memory of the paper, not re-read for this note.) Common motion "enabled intraobject integration": regions
  moving together were reported as one thing at once, and things first seen in motion were
  later recognised when static.
- Status: before experience (grouping by common motion is available at sight onset).
- Dispute: none found; three participants. The same priority of motion holds in the chick
  (section 23).
- Bears on: connected regions of equal feature value over-segment a real scene, exactly as the
  newly sighted do; the first grouping across such regions that works without learning is
  common motion from the change extractor.
- References.
  - Ostrovsky Y, Meyers E, Ganesh S, Mathur U, Sinha P (2009). Visual parsing after recovery
    from blindness. Psychol Sci 20:1484-91. PMID 19891751.
    doi:10.1111/j.1467-9280.2009.02471.x [abstract]
  - Ostrovsky Y, Andalman A, Sinha P (2006). Vision following extended congenital blindness.
    Psychol Sci 17:1009-14. PMID 17201779. doi:10.1111/j.1467-9280.2006.01827.x [abstract]

### 28. Grouping static regions by continuation and junctions is learned over 10 to 18 months

- What was done. The same three individuals were retested after 10 to 18 months of ordinary
  visual experience with no training.
- What was found. They "were able to use the previously ineffective static figural cues to
  correctly parse many static scenes". The person tested 20 years after surgery at age 12 was
  proficient on mid-level and high-level tasks despite poor acuity.
- Status: learned.
- Dispute: none found.
- Bears on: static grouping rules (collinear contours continue behind an occluder, a T-shaped
  junction marks one surface in front of another) can be left to learning, with motion-defined
  groups as the teacher.
- References: Ostrovsky et al. 2009; Ostrovsky et al. 2006 (section 27).

### 29. Geometric size illusions within 48 hours of sight onset: present in nine children, weak or absent in two adults

- What was done. Nine children aged 8 to 16 with dense congenital cataracts in both eyes (vision
  limited to hand movements near the face) were tested within 48 hours of surgery on one eye
  with the Ponzo figure (two equal bars between converging lines) and the Muller-Lyer figure
  (equal lines with inward or outward fins). Two adults were tested after decades of blindness:
  one blind from 10 months to 52 years, first tested 48 days after surgery; one blind from 3.5
  to 46 years. Twenty-three Ethiopian children were tested on judging real size at two distances.
- What was found. The children chose as sighted controls do: individually significant in 6 of 9
  for the Ponzo figure and 9 of 9 for the Muller-Lyer figure. The first adult showed little or
  no distortion in three line illusions (Hering, Zollner, Poggendorff), saw no depth and no reversal in an outline cube, and
  set a Muller-Lyer difference that was "unusually small"; a perspective drawing did not look
  deep to him. The second adult had normal colour and motion perception soon after surgery and
  only modest deficits for simple form, but was impaired on three-dimensional form, things and
  faces, and was still impaired more than ten years later. Most of the Ethiopian children judged
  real size well regardless of distance, and the authors attribute this to their residual
  close-range vision before surgery, not to an innate mechanism.
- Status: contested.
- Dispute. The children's result is taken by its authors to show that these illusions do not
  depend on learned perspective. The adult cases and the size-constancy study point the other
  way, and the groups differ in duration of blindness (8 to 16 years against 40 to 50), in age
  at test, and in residual vision. The children's result could also arise from low-level
  contour interactions that have nothing to do with depth, as its authors note.
- Bears on: whether a rule that scales apparent size by distance has to be built in. The
  evidence does not force it; with a depth sensor, size at a distance can be a learned relation
  between an angular extent channel and a distance channel.
- References.
  - Gandhi T, Kalia A, Ganesh S, Sinha P (2015). Immediate susceptibility to visual illusions
    after sight onset. Curr Biol 25:R358-9. PMID 25942545. doi:10.1016/j.cub.2015.03.005
    [fulltext]
  - Gregory and Wallace 1963 (section 26) [fulltext]
  - Fine I, Wade AR, Brewer AA, May MG, Goodman DF, Boynton GM, Wandell BA, MacLeod DI (2003).
    Long-term deprivation affects visual perception and cortex. Nat Neurosci 6:915-6.
    PMID 12937420. doi:10.1038/nn1102 [secondary: described in Huber et al. 2015 and Sikl et
    al. 2013, both read in full]
  - Huber E, Webster JM, Brewer AA, MacLeod DI, Wandell BA, Boynton GM, Wade AR, Fine I (2015).
    A lack of experience-dependent plasticity after more than a decade of recovered sight.
    Psychol Sci 26:393-401. PMID 25740284. doi:10.1177/0956797614563957 [fulltext]
  - Sikl R, Simecek M, Porubanova-Norquist M, Bezdicek O, Kremlacek J, Stodulka P, Fine I,
    Ostrovsky Y (2013). Vision after 53 years of blindness. Iperception 4:498-507.
    PMID 25165507. doi:10.1068/i0611 [fulltext]
  - Andres E, McKyton A, Ben-Zion I, Zohary E (2017). Size constancy following long-term visual
    deprivation. Curr Biol 27:R696-R697. PMID 28743012. doi:10.1016/j.cub.2017.05.071 [abstract]

### 30. Shading, occlusion and illusory contours are not usable as cues to shape after late sight onset, and barely improve in a year

- What was done. Ethiopian children with early dense cataracts in both eyes, operated years
  later, searched for the odd item in an array. The odd item differed in colour, size or outline
  shape, or was defined by an illusory contour, by shading, or by which surface occluded which.
  Patients treated for congenital cataracts in infancy searched for an illusory square (one
  laboratory) or judged the curvature of illusory against real contours (another). Twenty-three
  Ethiopian children identified shapes moving behind a narrow slit.
- What was found. The newly sighted "rapidly acquire the ability to recognize an odd element
  within an array, on the basis of color, size, or shape differences" but are "generally unable
  to find the odd shape on the basis of illusory contours, shading, or occlusion
  relationships", with "little recovery" within one year. Patients whose cataracts were removed
  after 5 to 6 months of age were slower and missed more illusory figures, permanently. Shape
  seen through a slit failed at 6 months after surgery although the direction of motion was
  reported correctly, and was achieved by almost all when retested later.
- Status: needs early experience for the pictorial depth cues; learned (late, over months to
  years) for integrating contour fragments over time.
- Dispute. The curvature study found no deficit in illusory-contour interpolation after
  deprivation of both eyes (only after deprivation of one eye), so the illusory-contour result does not
  replicate cleanly across laboratories and tasks. The chick shading result (section 24) points
  to an innate lighting assumption in that species.
- Bears on: inferring relief and ordering in depth from a single image is the part of vision
  least available without early experience; a design with a depth sensor should take depth
  order from the sensor and let image cues be learned against it.
- References.
  - McKyton A, Ben-Zion I, Doron R, Zohary E (2015). The limits of shape recognition following
    late emergence from blindness. Curr Biol 25:2373-8. PMID 26299519.
    doi:10.1016/j.cub.2015.06.040 [abstract]
  - Putzar L, Hotting K, Rosler F, Roder B (2007). The development of visual feature binding
    processes after visual deprivation in early infancy. Vision Res 47:2616-26. PMID 17697691.
    doi:10.1016/j.visres.2007.07.002 [abstract]
  - Hadad BS, Maurer D, Lewis TL (2017). The role of early visual input in the development of
    contour interpolation: the case of subjective contours. Dev Sci 20. PMID 26743221.
    doi:10.1111/desc.12379 [abstract]
  - Orlov T, Raveh M, McKyton A, Ben-Zion I, Zohary E (2021). Learning to perceive shape from
    temporal integration following late emergence from blindness. Curr Biol 31:3162-3167.
    PMID 34043950. doi:10.1016/j.cub.2021.04.059 [abstract]

### 31. Spatial resolution and contrast sensitivity start at newborn level whenever sight begins, and improve only with patterned input

- What was done. 28 infants with dense cataracts in one or both eyes were tested for grating
  acuity immediately after first focused input (treated at 1 week to 9 months) and again after
  1 hour and 1 month. Children in India who had been blind from before 1 year for 8 to 17 years
  were followed for contrast sensitivity; 53 such children were followed for acuity. Thirteen
  children treated in infancy were tested years later.
- What was found. Immediately after treatment acuity was "no better than that of normal
  newborns" whatever the infant's age; it improved measurably after 1 hour of input and
  substantially in a month. After 8 to 17 years of blindness, contrast sensitivity and acuity
  still improved over months (48 of 53 children), at rates that could exceed normal infants,
  and independent of age at surgery. Years after infant deprivation, sensitivity to low and
  medium spatial frequencies was normal while high spatial frequencies and grating acuity were
  reduced. Sensitivity to flicker was much less affected, and in the Indian children it was
  normal.
- Status: needs early experience (driven by patterned input; the window stays partly open).
  Temporal (flicker) sensitivity: before experience, or at least robust to deprivation.
- Dispute: whether the window ever closes in humans; the Indian data show more late recovery
  than animal work predicted.
- Bears on: the change extractor (temporal sensitivity) is the robust part; fine spatial
  detail is the experience-dependent part. A coarse-first schedule is what an infant gets.
- References.
  - Maurer D, Lewis TL, Brent HP, Levin AV (1999). Rapid improvement in the acuity of infants
    after visual input. Science 286:108-10. PMID 10506555. doi:10.1126/science.286.5437.108
    [abstract]
  - Kalia A, Lesmes LA, Dorr M, Gandhi T, Chatterjee G, Ganesh S, Bex PJ, Sinha P (2014).
    Development of pattern vision following early and extended blindness. Proc Natl Acad Sci
    U S A 111:2035-9. PMID 24449865. doi:10.1073/pnas.1311041111 [abstract]
  - Ganesh S, Arora P, Sethi S, Gandhi TK, Kalia A, Chatterjee G, Sinha P (2014). Results of
    late surgical intervention in children with early-onset bilateral cataracts. Br J
    Ophthalmol 98:1424-8. PMID 24879807. doi:10.1136/bjophthalmol-2013-304475 [abstract]
  - Ellemberg D, Lewis TL, Maurer D, Lui CH, Brent HP (1999). Spatial and temporal vision in
    patients treated for bilateral congenital cataracts. Vision Res 39:3480-9. PMID 10615511.
    doi:10.1016/s0042-6989(99)00078-4 [abstract]
  - Ye J, Gupta P, Shah P, Tiwari K, Gandhi T, Ganesh S, Phillips F, Levi D, et al. (2021).
    Resilience of temporal processing to early and extended visual deprivation. Vision Res
    186:80-86. PMID 34062374. doi:10.1016/j.visres.2021.05.004 [abstract; the paper's
    computational analysis of video is excluded]

### 32. Judging the common direction of many moving dots is impaired after early deprivation of both eyes; what exactly is impaired is disputed

- What was done. People treated for dense congenital cataracts in both eyes, as infants or
  years later, judged the direction of a field of dots of which only a fraction moved together
  (motion coherence threshold). A 2026 study of 34 Ethiopian children added a task that
  required averaging across several directions.
- What was found. Coherence thresholds are markedly raised after early deprivation of both
  eyes, more than after deprivation of one eye, and the sensitive period is very short (the
  first months). The deficit persists after correcting for acuity and in people operated late.
  In the 2026 study the same children were "no different than their typically developing peers
  when the task required integration across motion directions" and were poorer only when a
  dominant direction had to be picked out from noise, and on other attention-demanding tasks.
- Status: needs early experience; mechanism contested.
- Dispute. The classical reading is that pooling of local motion over space fails to develop.
  The 2026 reading is that pooling is intact and that selecting the relevant signal is what
  early deprivation disrupts.
- Bears on: pooling local changes into one whole-field motion estimate (needed to separate
  self-motion from the motion of things) appears robust; selecting one motion signal among
  competing ones, which is the job of saliency and winner-take-all selection, is the part that
  depends on early experience.
- References.
  - Ellemberg D, Lewis TL, Maurer D, Brar S, Brent HP (2002). Better perception of global motion
    after monocular than after binocular deprivation. Vision Res 42:169-79. PMID 11809471.
    doi:10.1016/s0042-6989(01)00278-4 [abstract]
  - Hadad BS, Maurer D, Lewis TL (2012). Sparing of sensitivity to biological motion but not of
    global motion after early visual deprivation. Dev Sci 15:474-81. PMID 22709397.
    doi:10.1111/j.1467-7687.2012.01145.x [abstract]
  - Bottari D, Kekunnaya R, Hense M, Troje NF, Sourav S, Roder B (2018). Motion processing after
    sight restoration: no competition between visual recovery and auditory compensation.
    Neuroimage 167:284-296. PMID 29175496. doi:10.1016/j.neuroimage.2017.11.050 [abstract]
  - Rajendran SS, Bottari D, Shareef I, Pitchaimuthu K, Sourav S, Troje NF, Kekunnaya R, Roder B
    (2020). Biological action identification does not require early visual input for
    development. eNeuro 7:ENEURO.0534-19.2020. PMID 33060179. doi:10.1523/ENEURO.0534-19.2020
    [abstract]
  - Orlov T, Ben-Zion I, Zohary E (2026). Global motion deficits following early visual
    deprivation reflect impaired attention allocation rather than poor information integration.
    Curr Biol (in press at the time of this survey). PMID 43025420.
    doi:10.1016/j.cub.2026.10.054 [abstract; model excluded]

### 33. The jointed motion of a walking human shown as moving dots is recognised without early vision, and in two cases within minutes of first sight

- Top-down framing in the source: yes ("biological motion" as a category).
- What was done. The same infant-cataract and late-operated groups judged whether a set of
  moving dots was a walking figure hidden in noise, or named actions of a stick figure; event
  related potentials were recorded in 12 of them. Two congenitally blind patients aged 7 and 20
  were shown dot displays of a walking human, pigeon and cat before surgery and again minutes
  after the eye patch was removed.
- What was found. Thresholds for detecting the walking figure were normal, and action naming
  was about 85 percent correct and equal to controls with matched blur, in the same people
  whose coherent-motion thresholds were raised. The two patients spontaneously identified the
  human dot figure, upright or inverted, immediately after patch removal, and did not identify
  the animal figures.
- Status: before experience, or at least not dependent on early visual experience.
- Dispute. Both patients had limited prior vision and knew human bodies by touch and by their
  own movement, so "without experience" is not established; the authors say only that it "may
  not critically depend on visual experience". Chick data are in section 19.
- Bears on: relative motion among the parts of one moving group is a feature the system can
  use from the start; it comes from the change extractor plus grouping by common motion and
  does not need a stored body template.
- References.
  - Hadad et al. 2012; Rajendran et al. 2020 (section 32).
  - Bottari D, Troje NF, Ley P, Hense M, Kekunnaya R, Roder B (2015). The neural development of
    the biological motion processing system does not rely on early visual input. Cortex
    71:359-67. PMID 26301874. doi:10.1016/j.cortex.2015.07.029 [abstract]
  - Ben-Ami S, Gupta P, Yadav M, Shah P, Talwar G, Paswan S, Ganesh S, Troje NF, Sinha P (2022).
    Human (but not animal) motion can be recognized at first sight - after treatment for
    congenital blindness. Neuropsychologia 174:108307. PMID 35752267.
    doi:10.1016/j.neuropsychologia.2022.108307 [fulltext]

### 34. Telling a face from a non-face is learned after sight onset; fine face processing never fully develops after early deprivation

- What was done. Five early-blind children in India categorised photographs as face or not,
  from just after surgery and over the following months. People treated in infancy for
  congenital cataracts in both eyes (for example 17 patients aged 10 to 38 whose deprivation
  lasted the first 7 weeks or more) matched faces across changes of view, judged spacing between
  features against shape of features, and did the composite-face task. Eleven people operated
  between 2 months and 14 years had brain potentials recorded to faces, houses and scrambled
  images.
- What was found. The newly sighted "are unable to distinguish between faces and nonfaces
  immediately after sight onset, but improve markedly in the following months". After infant
  deprivation, detection of a face is normal years later, but matching identity across a change
  of head orientation, sensitivity to the spacing of features and the composite-face effect are
  permanently reduced ("sleeper effects": abilities that normally appear after infancy fail to
  appear). The brain potential that is larger to faces than to other things in sighted people
  was equally large to all images in the congenital cataract group.
- Status: learned (face against non-face); needs early experience (spacing-based and holistic
  processing, category-specific tuning).
- Dispute. One group proposes that the late deficit comes from starting vision with high
  acuity instead of the blurred vision of a newborn; that proposal rests on a neural-network
  model and is excluded here. A 2024 experiment from the same group reports that patients whose
  pre-operative acuity was worse than a newborn's did not improve at face identification
  despite years of sight, while both patient groups improved at identifying other things.
- Bears on: no category-specific detector is needed at the start; category tuning follows from
  experience, and some relational tuning has an early window.
- References.
  - Gandhi TK, Singh AK, Swami P, Ganesh S, Sinha P (2017). Emergence of categorical face
    perception after extended early-onset blindness. Proc Natl Acad Sci U S A 114:6139-6143.
    PMID 28533387. doi:10.1073/pnas.1616050114 [abstract]
  - Le Grand R, Mondloch CJ, Maurer D, Brent HP (2001). Early visual experience and face
    processing. Nature 410:890. PMID 11309606. doi:10.1038/35073749 [secondary: summarised in
    Maurer et al. 2007 and Le Grand et al. 2004]
  - Le Grand R, Mondloch CJ, Maurer D, Brent HP (2004). Impairment in holistic face processing
    following early visual deprivation. Psychol Sci 15:762-8. PMID 15482448.
    doi:10.1111/j.0956-7976.2004.00753.x [abstract]
  - Geldart S, Mondloch CJ, Maurer D, de Schonen S, Brent HP (2002). The effect of early visual
    deprivation on the development of face processing. Dev Sci 5:490-501.
    doi:10.1111/1467-7687.00242 [abstract]
  - Maurer D, Mondloch CJ, Lewis TL (2007). Sleeper effects. Dev Sci 10:40-7. PMID 17181698.
    doi:10.1111/j.1467-7687.2007.00562.x [abstract]
  - Gilad-Gutnick S, Hu HF, Dalrymple KA, Gupta P, Shah P, Ralekar C, et al., Sinha P (2024).
    Face-specific identification impairments following sight-providing treatment may be
    alleviated by an initial period of low visual acuity. Sci Rep 14:17374. PMID 39075093.
    doi:10.1038/s41598-024-67949-z [abstract]
  - Mondloch CJ, Segalowitz SJ, Lewis TL, Dywan J, Le Grand R, Maurer D (2013). The effect of
    early visual deprivation on the development of face detection. Dev Sci 16:728-42.
    PMID 24033578. doi:10.1111/desc.12065 [abstract]
  - Roder B, Ley P, Shenoy BH, Kekunnaya R, Bottari D (2013). Sensitive periods for the
    functional specialization of the neural system for human face processing. Proc Natl Acad
    Sci U S A 110:16760-5. PMID 24019474. doi:10.1073/pnas.1309963110 [abstract]

### 35. The coarse retinal map and visually guided gaze shifts survive decades without pattern vision

- What was done. People whose dense congenital cataracts had been removed after 3 to 36 years
  made gaze shifts to targets while their eyes were tracked with methods that correct for their
  involuntary eye oscillation; others had brain potentials recorded to gratings flashed in the
  four quadrants of the visual field.
- What was found. They "were able to perform visually guided gaze shifts, even when their
  blindness had lasted for decades", with latency and accuracy no worse than expected from the
  eye oscillation alone. The earliest cortical potential reversed polarity between upper and
  lower visual field as in sighted people, showing a preserved retinotopic layout, with less
  precise tuning; the next potential, from later visual areas, was reduced.
- Status: before experience (or at least independent of pattern vision): where something is
  relative to the eye, and turning the eye to it.
- Dispute: none found.
- Bears on: location relative to the agent and an orienting response to a selected location can
  be built in; the deficits after deprivation arise at later stages.
- References.
  - Zerr P, Ossandon JP, Shareef I, Van der Stigchel S, Kekunnaya R, Roder B (2020). Successful
    visually guided eye movements following sight restoration after congenital cataracts. J Vis
    20(7):3. PMID 38755792. doi:10.1167/jov.20.7.3 [abstract]
  - Sourav S, Bottari D, Kekunnaya R, Roder B (2018). Evidence of a retinotopic organization of
    early visual cortex but impaired extrastriate processing in sight recovery individuals.
    J Vis 18(3):22. PMID 29677338. doi:10.1167/18.3.22 [abstract]

### 36. Combining vision with another sense is learned from joint experience and stays adjustable

- What was done. Cats reared without visual cues: single units in the superior colliculus that
  respond to both sight and sound were recorded in adulthood. Young barn owls reared with one
  ear plugged, or wearing prisms that shift the visual field. People treated for congenital
  cataracts in both eyes after at least 5 months of deprivation, tested for audio-visual
  interaction; late-operated Ethiopian patients tested for combining seen and
  felt size.
- What was found. In dark-reared cats the two-sense units were present and responded to each
  sense alone but "were incapable of synthesizing this information". Owls corrected their sound
  localisation over weeks only if they could see, and with prisms shifted their sound
  localisation to agree with the displaced visual field. The infant-cataract patients showed
  reduced audio-visual interaction years later with normal visual performance. The late-operated
  patients came to weight vision and touch like controls within weeks to months of surgery and
  later gained the precision benefit of combining them.
- Status: learned; continuously calibrated in the owl (vision is the reference that tunes the
  other sense during development).
- Dispute. Whether early joint experience is essential: the infant-cataract data (Putzar and
  colleagues) say yes, the Ethiopian late-surgery data say that integration "can still be acquired even after
  many years of visual deprivation".
- Bears on: aligning camera, depth and lidar readings of the same region should be learned and
  kept adjustable, with one sensor serving as the spatial reference.
- References.
  - Wallace MT, Perrault TJ, Hairston WD, Stein BE (2004). Visual experience is necessary for
    the development of multisensory integration. J Neurosci 24:9580-4. PMID 15509745.
    doi:10.1523/JNEUROSCI.2535-04.2004 [abstract]
  - Knudsen EI, Knudsen PF (1985). Vision guides the adjustment of auditory localization in
    young barn owls. Science 230:545-8. PMID 4048948. doi:10.1126/science.4048948 [abstract]
  - Putzar L, Goerendt I, Lange K, Rosler F, Roder B (2007). Early visual deprivation impairs
    multisensory interactions in humans. Nat Neurosci 10:1243-5. PMID 17873871.
    doi:10.1038/nn1978 [abstract]
  - Senna I, Andres E, McKyton A, Ben-Zion I, Zohary E, Ernst MO (2021). Development of
    multisensory integration following prolonged early-onset visual deprivation. Curr Biol
    31:4879-4885. PMID 34534443. doi:10.1016/j.cub.2021.08.060 [abstract]

### 37. Very long deprivation of both eyes from birth can leave an animal or person unable to use vision at all

- What was done. Four infant monkeys had both eyelids closed through the first year and were
  followed for a year after opening; a man had 30 years of deprivation by cataracts and a year
  of rehabilitation; compare the Indian children operated after 8 to 17 years (section 31) and
  the adult operated at 46 after blindness from 3.5 years (section 29).
- What was found. The monkeys "remained severely visually handicapped": they could detect a
  moving spot of light in a dark room and the movement of large things, but kept bumping into
  things and explored by touch; in a visual association area only 40 percent of unit groups
  responded to vision and 20 percent responded only during active touching. The man showed signs
  of recovery in tests and never used vision in daily life. The Indian children, in contrast,
  gained useful vision, and the adult kept normal motion and colour perception but did not
  recover three-dimensional form, thing or face recognition in more than ten years.
- Status: needs early experience (for anything beyond detecting motion and light), with large
  unexplained variation between cases.
- Dispute: how much late recovery is possible; the monkey and older human cases are far more
  pessimistic than the recent child cohorts. Residual pre-operative vision and age at surgery
  differ between them.
- Bears on: what survives total deprivation is the most likely innate core: detecting change
  and motion, and locating it.
- References.
  - Carlson S (1990). Visually guided behavior of monkeys after early binocular visual
    deprivation. Int J Neurosci 50:185-94. PMID 2265896. doi:10.3109/00207459008987171
    [abstract]
  - Hyvarinen J, Carlson S, Hyvarinen L (1981). Early visual deprivation alters modality of
    neuronal responses in area 19 of monkey cortex. Neurosci Lett 26:239-43. PMID 7322437.
    doi:10.1016/0304-3940(81)90139-7 [abstract]
  - Carlson S, Hyvarinen L, Raninen A (1986). Persistent behavioural blindness after early
    visual deprivation and active visual rehabilitation: a case report. Br J Ophthalmol
    70:607-11. PMID 3741828. doi:10.1136/bjo.70.8.607 [abstract]
  - Huber et al. 2015 (section 29) [fulltext]

### 38. Capacity to hold seen images and reliance on colour after late sight onset

- What was done. Twelve congenitally blind individuals aged 8 to 22 were given an
  image-memorisation task repeatedly after surgery. Ten late-sighted children named things in
  colour and grey-scale photographs months or years after surgery.
- What was found. Visual memory capacity was poor soon after surgery and improved over months,
  reaching the level of controls with matched acuity at one year. Removing colour "markedly
  reduced their recognition performance", which it does not do in normally sighted children.
- Status: learned (capacity grows with experience). The colour finding shows that which
  channels a learner relies on depends on which channels were informative when learning began.
- Dispute: both papers also contain simulations, which are excluded here.
- Bears on: capacity limits on what is held at once need not be fixed constants, and channels
  that are sharp from the start get over-weighted.
- References.
  - Gupta P, Shah P, Gutnick SG, Vogelsang M, Vogelsang L, Tiwari K, Gandhi T, Ganesh S, et al.
    (2022). Development of visual memory capacity following early-onset and extended blindness.
    Psychol Sci 33:847-858. PMID 35533319. doi:10.1177/09567976211056664 [abstract; model
    excluded]
  - Vogelsang M, Vogelsang L, Gupta P, Gandhi TK, Shah P, Swami P, Gilad-Gutnick S, Ben-Ami S,
    et al. (2024). Impact of early visual experience on later usage of color cues. Science
    384:907-912. PMID 38781366. doi:10.1126/science.adk9587 [abstract; model excluded]

---

# Developmental order

Ages are postnatal unless stated. "At first light" means the first exposure after dark rearing.

Before any visual experience
- Macaque, 8 days before term to birth, reared in darkness: eye-specific columns, patch and
  stripe patterns formed (Horton and Hocking 1996). Newborn: retinotopic layout across the
  visual system (Arcaro and Livingstone 2017).
- Mouse, before eye opening (first 10 days or so): spontaneous retinal waves travel through the
  visual system; for a few days their direction mimics forward optic flow (Ackman 2012; Ge
  2021).
- Macaque, 2 days: adult-like ocular dominance and normal response properties; 3 to 4 weeks
  with lids closed from birth: ordered orientation columns (Wiesel and Hubel 1974).
- Kitten, 8 days to 3 weeks, eyes closed or dark-reared: a minority of orientation-selective
  units and orientation maps (Fregnac and Imbert 1978; Crair 1998).
- Mouse, eye opening (about day 13): orientation and direction selectivity present, also after
  dark rearing (Rochefort 2011; Hoy and Niell 2015).
- Zebrafish larva, soon after retinal fibres reach the tectum: tectal direction and size
  selectivity without patterned vision; at 74 to 81 hours after fertilisation: vestibulo-ocular
  reflex in dark-reared larvae (Niell and Smith 2005;
  Easter and Nicola 1997).
- Chick, hatched in darkness, first exposure in the first 1 to 2 days: approach to jointed,
  speed-changing or self-started motion; escape from an expanding disc (Vallortigara 2005;
  Rosa-Salva 2016; Mascalzoni 2010; Hebert 2019).
- Chick, kid, lamb, first day: avoidance of a visible drop-off (Walk and Gibson 1961, by
  secondary report).
- Rabbit, at first light after 7 months of darkness: optokinetic following at two thirds gain
  (Collewijn 1977).

Within days of the start of vision
- Macaque, day 6: disparity-sensitive units in adult proportion (Chino 1997).
- Ferret, a few days after eye opening (which is at about one month): direction selectivity
  appears;
  hours of viewing a moving grating are enough to start it (Li 2006; Li 2008).
- Chick, days 1 to 7: learns the first moving thing seen, with colour bound to shape and with
  tolerance to viewpoint, if the image changes slowly and smoothly; separates it from the
  background if it moved; searches behind an occluder within the first days (Wood 2013, 2014,
  2016; Wood and Wood 2016, 2021; Prasad 2019).
- Human infant treated for cataract at 1 week to 9 months: acuity at newborn level in the
  first minutes, better after 1 hour (Maurer 1999).
- Newly sighted child or adolescent, first 48 hours: regions moving together are grouped;
  static regions are not; seen shape is not matched to felt shape; Ponzo and Muller-Lyer
  choices match those of sighted children (Ostrovsky 2009; Held 2011; Gandhi 2015).
- Newly sighted child, first 30 minutes to 2 days: accurate reaching; touch-to-sight matching
  by the second day (Chen 2016).
- Newly sighted patients, minutes after patch removal: dot figure of a walking human identified
  (Ben-Ami 2022, two patients).

Weeks: the early window
- Kitten, weeks 3 to 5: selective units must now be driven by patterned vision or they are
  lost; direction bias can be set by the direction seen (peak before week 4 to 5); from week 4
  to weeks 6 to 8, closing one eye for 3 to 4 days shifts the cortex to the other eye; window
  closed by about 3 months (Hubel and Wiesel 1970; Daw and Wyatt 1976; Pettigrew 1974).
- Kitten, weeks 5 to 6: binocular depth thresholds improve rapidly (Timney 1981).
- Kitten, after about 30 to 63 hours of self-produced movement in the light: visually guided
  paw placement and drop-off avoidance (Held and Hein 1963, by secondary report).
- Ferret, weeks 5 to 7: proportion of orientation-selective units rises from about 25 to about
  75 percent; direction selectivity reaches adult level about 2 weeks after eye opening
  (Chapman and Stryker 1993; Li 2006).
- Mouse, critical period (about the fourth and fifth weeks): preferred orientation through the two eyes
  becomes matched (Wang 2010). Third week: escape from an expanding disc becomes more frequent,
  and needs light (Narushima 2022).
- Rat, days 14 to 60: complex cells need temporally continuous input (Matteucci and Zoccolan
  2020). Days 17 to 45: receptive fields shrink 5 to 6 fold and acuity doubles (Fagiolini 1994).
- Macaque, day 35 onward with the hand first visible: reaching improves over 10 hours of
  watching the hand (Held and Bauer 1967).
- Human, first months: the short sensitive period for coherent-motion thresholds; deprivation
  beyond 5 to 6 months leaves lasting deficits in illusory-contour search and audio-visual
  interaction (Ellemberg 2002; Putzar 2007).

Months to years
- Macaque, 90 days to 1 year reared without seeing faces: no preferential looking at faces, no
  face regions, normal regions for hands and scenes (Arcaro 2017); or, in another study,
  preference for faces intact after 6 to 24 months (Sugita 2008).
- Macaque, first year under monochromatic light: colour matching trainable, colour constancy
  severely deficient (Sugita 2004).
- Newly sighted, months after surgery: face against non-face learned; visual memory capacity
  grows to matched-control level by 1 year; acuity and contrast sensitivity keep improving
  (Gandhi 2017; Gupta 2022; Kalia 2014).
- Newly sighted, 10 to 18 months: static grouping cues become usable (Ostrovsky 2009).
- Newly sighted, 1 year: still no use of shading, occlusion or illusory contours (McKyton
  2015); shape through a slit learned later than 6 months (Orlov 2021).
- Infant-cataract patients, tested at 9 to 38 years: permanent deficits in high spatial
  frequency, coherent motion, spacing-based and holistic face processing, stereopsis, and
  symmetry of optokinetic following; detection of the jointed dot walker spared (Maurer 2007;
  Tytla 1993; Lewis 1989; Hadad 2012).

Throughout life
- Adult macaque: position tolerance of temporal-cortex units altered within 1 hour by changed
  temporal contiguity (Li and DiCarlo 2008). Adult human: the same, behaviourally (Cox 2005;
  Wallis and Bulthoff 2001).
- Chick from hatching to day 8, and by extension adults of many species: pecking recalibrates
  to prisms with an after-effect (Rossi 1968).
- Barn owl, juvenile: sound localisation recalibrated to the visual field (Knudsen and Knudsen
  1985).
- Adult cat: no effect of a year of monocular closure, and no loss from 135 days of darkness
  apart from occasional eye oscillation (Hubel and Wiesel 1970; Harris and Cynader 1981).

---

# Unverified or dropped

Could not be confirmed beyond the bibliographic record (no abstract, full text not obtained)
- Walk RD, Gibson EJ, Tighe TJ (1957), Science 126:80-1, PMID 13442652. The usual statement that
  dark-reared rats avoided the deep side on first exposure as well as light-reared rats is from
  memory; web summaries contradict one another. Not used as a finding.
- Walk RD, Gibson EJ (1961), Psychol Monogr 75(15). Used only through two reviews that describe
  it; the exact ages (first day) and counts are not confirmed.
- Nealey SM, Riley DA (1963), Am J Psychol 76:329-32, PMID 13937831, and Tees RC (1974), J Comp
  Physiol Psychol 86:300-8, PMID 4811555. Titles indicate loss and recovery of depth
  discrimination in dark-reared rats; results not read.
- Shinkman PG (1963), J Comp Physiol Psychol 56:410-4, PMID 13977332, and Tallarico RB (1961),
  Percept Mot Skills 12:259-262. Titles indicate depth choice by day-old and newly hatched
  chicks; results not read.
- Schiff W (1965), Psychol Monogr 79(11):1-26, PMID 14341230. Usually cited for avoidance of an
  expanding silhouette in dark-reared chicks and other species; not read. Replaced by Hebert et
  al. 2019.
- Held R, Hein A (1963). Used through a teaching summary that reproduces the result table; the
  numbers (10 pairs, 3 hours a day, 63 hours) come from that summary.
- Walk RD, Shepherd JD, Miller DR (1988). Used only through three papers that cite it as a
  challenge to Held and Hein; its own numbers were not read.
- Hubel DH, Wiesel TN (1963) and (1965), and Wiesel TN, Hubel DH (1963). No abstracts; used
  through their own later abstracts and a review. The squint result is from memory.
- Blakemore C, Cooper GF (1970). No abstract; known here only as one of the reports that
  Stryker and Sherk 1975 re-examined; its rearing details (hours per day, months) are not
  confirmed and are not stated above.
- Hein A, Held R, Gower EC (1970), PMID 5493257; Hein A, Gower EC, Diamond RM (1970),
  PMID 5493258; Hein A, Diamond RM (1972), PMID 4649181. Kitten studies of which visual
  exposure is needed for the elicited and the guided parts of placing; no abstracts; not used.
- Riesen AH (1947), Science 106:107-8, PMID 17741054. Chimpanzees reared in darkness; no
  abstract; not used.
- Regal DM, Boothe R, Teller DY, Sackett GP (1976), Vision Res 16:523-30, PMID 821251.
  Dark-reared monkeys; no abstract; not used.
- Cynader M, Mitchell DE (1980), J Neurophysiol 43:1026-40, PMID 7359175. Prolonged sensitivity
  to monocular closure in dark-reared cats; no abstract; the point is carried by Mower et al.
  1983.
- Hess EH (1956), Sci Am 195:71-81. Often cited for chicks failing to adapt pecking to prisms;
  not read; contradicted by Rossi 1968, which was read.
- Hershberger W (1970). No abstract; used through two later animal studies that describe it.
- Vallortigara G, Regolin L (2006). No abstract; used through later papers.
- Johnson MH, Bolhuis JJ, Horn G (1985), Anim Behav 33:1000-6. Not in PubMed; the point is
  carried by Bolhuis, Johnson and Horn 1985, which was read.
- Lea SEG, Slater AM, Ryan CME (1996), Infant Behav Dev 19:501-4. Chicks and partly occluded
  rods; no abstract; not used.
- Older single cases and compilations of sight restoration (von Senden 1932, Valvo 1971,
  Ackroyd, Humphrey and Warrington 1974, PMID 4592530): not read; not used.
- Fine I et al. (2003). Only a one-sentence teaser is public; details are from two later papers
  by the same group that were read in full.
- Le Grand R et al. (2001). No abstract; details from the same group's 2004 and 2007 abstracts.

Excluded because the content is a computational model
- Vogelsang L, Gilad-Gutnick S, Ehrenberg E, Yonas A, Diamond S, Held R, Sinha P (2018).
  Potential downside of high initial visual acuity. Proc Natl Acad Sci U S A 115:11333-11338.
  PMID 30322940. The evidence is a convolutional neural network trained on blurred images.
  Dropped entirely.
- Model components of Vogelsang et al. 2024, Gupta et al. 2022, Orlov et al. 2026, Attinger et
  al. 2017, Ko et al. 2013 and Ye et al. 2021 were set aside; only their experiments are
  reported.
- Zohary E, Harari D, Ullman S, et al. (2022). Gaze following requires early visual experience.
  Proc Natl Acad Sci U S A 119:e2117184119. PMID 35549552. The experiment (late-operated
  patients do not follow eye gaze) is outside the scope of a perception stage and the
  explanation is an unsupervised-learning model. Not used.
- Smith GB, Hein B, Whitney DE, Fitzpatrick D, Kaschube M (2018), Nat Neurosci 21:1600-1608,
  PMID 30349107. Spontaneous cortical activity predicts later orientation columns in ferrets;
  the paper leans on a circuit model. Not used.
- The computational papers from the laboratory that runs the chick controlled-rearing chambers
  were not consulted; only its animal experiments are cited.

Read but left out as peripheral to an egocentric perception stage
- McKyton A, Ben-Zion I, Zohary E (2018), Psychol Sci 29:304-310, PMID 29231786: newly sighted
  children show less automatic imitation of seen hand actions 2 years after surgery.
- Guerreiro MJS, Putzar L, Roder B (2016), Curr Biol 26:3096-3100, PMID 27746025, and Saenz M
  et al. (2008), J Neurosci 28:5141-8, PMID 18480270: after early blindness the visual motion
  area also responds to moving sounds, and this persists after sight is restored.
- Sackett GP (1966), Science 154:1468-73, PMID 4958618: monkeys reared in isolation react to
  pictures of threatening monkeys from 2.5 months. A top-down ("innate releasing mechanism")
  account of a social signal; outside scope.
- Larsch J, Baier H (2018), Curr Biol 28:3523-3532, PMID 30393036: zebrafish reared in
  isolation approach dots that move with the speed profile of fish swim bouts. Supports
  section 19 in another species; contains a multi-agent model, which is excluded.
- Bardi L, Regolin L, Simion F (2011, 2014), PMID 22213905 and PMID 24099548: 2-day-old human
  newborns look longer at jointed dot motion and at its upright version. Newborn studies belong
  to another note in this series.
