# The sampling front end in human vision: orienting, release of gaze, return-avoidance, anticipation, how many things at once, what draws gaze, the immature retina, and what a young human's own view actually contains

## Why this note exists

The learner described in emergent-concepts.tex has so far been tested only in grid worlds seen from
above. The next step is egocentric vision: a camera view that moves with the agent. This note
covers one part of the question "what does the human visual system start with": the SAMPLING front
end, meaning what gets selected for processing at all, and what the view from a young human's own
head actually contains. The architecture already has saliency with inhibition of return,
winner-take-all selection, a limit of about 4 new bindings per tick and about 8 tracked feature
groups, tracking across ticks, a copy of the last action, and learned per-channel transforms. The
key question for this note is: how much of "selecting one thing" is done by a built-in attention
mechanism, and how much by the body simply bringing one thing close?

## Constraints honoured

1. Evidence is restricted to empirical studies of humans (newborns, infants, children, adults,
   patients, visually deprived people) and of animal nervous systems and animal behaviour.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is used. Several eye-tracking papers contain both human data and a saliency-map or other
   model analysis; only the human data are reported and the entry says "model excluded".
3. Accounts are bottom-up. Where a study was framed in terms of innate face templates, "object
   files", "object concepts" or other pre-labelled wholes, only its experimental result is used, it
   is restated at the level of features (a patch moves, a patch is hidden by another patch, one
   region fills more of the image), and the entry is marked TOP-DOWN FRAMING FLAGGED.

Wording note: the head-camera literature speaks of "toys", "faces" and "hands". Here these are the
experimenters' coding categories for image regions, kept only because the numbers are counts of
those regions. No claim is made that the infant has such categories.

## Verification method

Every paper was looked up in PubMed (NCBI E-utilities esearch and efetch) and its abstract read.
Papers PubMed does not index were looked up in Crossref, which returned an abstract for some.
Where a free full text existed in PubMed Central it was retrieved and the passages reporting the
numbers quoted here were read. OpenAlex, Semantic Scholar and Europe PMC refused or timed out, and
publisher pages (Elsevier, APA) refused automated access, so most papers in Infant Behavior and
Development before 2003 could not be read beyond their bibliographic record. Labels:

- [fulltext]   the open full text was retrieved and the passages giving the facts here were read
- [abstract]   the published abstract was read (PubMed or Crossref record)
- [secondary]  no abstract could be obtained; the content is confirmed only through another
               paper's description, which is named
- [unverified] the bibliographic record was confirmed but the content could not be confirmed;
               such papers are listed at the end and no number is quoted from them

Numbers are quoted only from text that was actually read.

## Six-sentence answer for this angle

1. At birth the sampling front end is small and largely subcortical: a retina-ordered map turns the
   eyes and head toward a high-contrast, moving or newly appearing patch in the periphery, turns
   sooner if the currently fixated patch has gone off, and (in two newborn studies whose result is
   disputed) is biased against going straight back to the place just looked at; the eye at this age
   is close to a low-resolution, nearly uniform sensor (about 0.7 cycles per degree, central cone
   packing under half the adult value), not a sharp narrow centre.
2. Not present at birth, and arriving over roughly the first half year: easy release of gaze while
   the fixated patch stays on (hard at 1 to 2 months, easy by about 4 months), reliable
   return-avoidance in cueing tasks (3 to 6 months, tied to being able to aim a saccade), looking
   ahead to where something will appear (learned within minutes, from about 2 to 3.5 months),
   predictive tracking across an occluding patch (3 to 6 months, improved by two minutes of
   exposure), and coding a target's place relative to the body rather than the retina (4 to 7
   months).
3. The number of things held at once starts at about one (4 to 6.5 months), reaches about three by
   10 to 14 months, and reaches the adult figure of about four only around 10 to 12 years; the
   adult figure is itself not a fixed number of slots but ranges from one to eight with speed and
   spacing, with about two per visual half-field.
4. From birth, gaze is drawn by contrast edges, onsets and motion; from about 3 months to adulthood
   a growing share of gaze goes to learned content, and in adult natural behaviour nearly every
   fixation goes to whatever the current action needs, with gaze kept near the centre of the
   head-centred view and the head doing most of the pointing.
5. In recorded infant views the reduction to "one thing" is done largely by the body and by other
   people rather than by an internal filter: before reaching, the view is dominated by a few close,
   frontal faces and by sparse high-contrast edges; at 12 to 24 months the toddler's own hands (and
   the parent's) bring one thing close so that it fills several times more of the image than
   anything else and hides the rest (1.4 of about 5 things on a table were in the head-camera view;
   one thing dominated 30% of toddler frames against 8% of parent frames), and the head is moved
   closer and then held still for the length of a long look.
6. So the built-in part of "selecting one thing" can be kept minimal (orient to salient change,
   release when the fixated patch goes away, a short-lived bias against return), with proximity
   produced by the agent's own movement doing most of the isolating, and with release under
   competition, prediction, body-centred location, capacity above one and content-driven priority
   all treated as developmental products; the caveat is that home views with nothing being handled
   stay cluttered (a median of 8 nameable things per frame at 8 to 10 months), so proximity
   isolates one thing only while something is being held or approached.

---

# Part A. Orienting and its control

## 1. Reflexive turning of eyes and head toward a peripheral or moving patch is present at birth

What was done. (a) 40 human newborns, median age 9 minutes, were shown a slowly moving patterned
board; the angle through which eyes and head followed was scored (Goren et al. 1975). Replicated in
the first hour of life in two hospitals, then followed to 5 months with a different technique
(Johnson et al. 1991). (b) Newborns' eye movements to a single moving target and to a moving
striped field were recorded by electro-oculography (Kremenitzer et al. 1979). (c) Newborns tested
three times in the first month, seated with head free, during visual pursuit; eye and head
rotation recorded (Bloch and Carchon 1992). (d) Infants in the first 3 days of life made saccades
from a central flashing light to a peripheral target (a patterned patch, or a flashing light at 20
or 30 deg); the central light either went off 500 ms before the target ("gap") or stayed on
("overlap") (Farroni et al. 1999).

What was found. Newborns turn eyes and head to follow a moving patterned stimulus within minutes
of birth; the turn was larger for a face-like arrangement of dark features than for scrambled
arrangements of the same features or a blank, and that difference declined during the second
month. Smooth pursuit
occurred in all alert newborns but for under 15% of viewing time, with eye speed rising linearly up
to a target speed of 19 deg/s and failing above 32 deg/s; full-field following (optokinetic
nystagmus) worked up to 40 deg/s. Eyes and head were directionally coupled by 2 weeks and the lag
between them shrank between 2 and 4 weeks. Saccadic reaction time to a peripheral light was
shorter when the fixated light had already gone off (the gap effect) in three of four experiments.
Saccades in the first two months fall short of the target and are followed by corrective saccades
(Aslin and Salapatek 1975, known here only through later descriptions).

Status. (a) Present at birth, before any appreciable visual experience.

Dispute. The larger turn for one arrangement of features is the origin of the "innate face template"
claim; that framing is TOP-DOWN FRAMING FLAGGED. At feature level the robust part is: a moving,
high-contrast, patterned stimulus in the periphery elicits an eye and head turn in the first hour.
Goren et al. had been "controversial and largely ignored" until the 1991 replication.

References.
- Goren CC, Sarty M, Wu PY (1975). Visual following and pattern discrimination of face-like stimuli
  by newborn infants. Pediatrics 56:544-549. PMID 1165958 [abstract]
- Johnson MH, Dziurawiec S, Ellis H, Morton J (1991). Newborns' preferential tracking of face-like
  stimuli and its subsequent decline. Cognition 40:1-19. doi:10.1016/0010-0277(91)90045-6.
  PMID 1786670 [abstract]
- Kremenitzer JP, Vaughan HG, Kurtzberg D, Dowling K (1979). Smooth-pursuit eye movements in the
  newborn infant. Child Dev 50:442-448. doi:10.2307/1129421. PMID 487885 [abstract]
- Bloch H, Carchon I (1992). On the onset of eye-head coordination in infants. Behav Brain Res
  49:85-90. doi:10.1016/s0166-4328(05)80197-4. PMID 1388805 [abstract]
- Farroni T, Simion F, Umilta C, Dalla Barba B (1999). The gap effect in newborns. Dev Sci
  2:174-186. doi:10.1111/1467-7687.00066 [abstract, Crossref]
- Aslin RN, Salapatek P (1975). Saccadic localization of visual targets by the very young human
  infant. Percept Psychophys 17:293-302. doi:10.3758/bf03203214 [secondary: described in Kulke,
  Atkinson and Braddick 2015, full text read]

## 2. The newborn's orienting does not need visual cortex (human patients)

What was done. (a) Premature infants with ultrasound-documented destruction of occipital cortex,
including one with complete absence of visual cortex, were examined for visual following and visual
evoked responses up to about 48 weeks postmenstrual age (Dubowitz et al. 1986). (b) Two infants who
had one whole cerebral hemisphere removed in the first year, including striate and extrastriate
visual cortex, were tested with single conspicuous targets in the half-field opposite the lesion
and with optokinetic stimulation (Braddick et al. 1992). (c) Normal adults, one eye covered,
detected peripheral signals after uninformative peripheral cues in the temporal or nasal half-field
(Rafal et al. 1991). (d) Infants from birth to 6 months, one eye covered, were shown a 3 or 6 deg
flashing light at 15 to 120 deg in the temporal and nasal fields (Lewis and Maurer 1992).

What was found. "Reasonably normal visual behaviour" in the neonatal period despite gross cortical
destruction; evoked responses became asymmetrical only around 2 months. Targets in the cortically
blind half-field elicited fixations in both hemispherectomised infants, while binocular optokinetic
following was markedly asymmetrical. In adults both the benefit and the cost of a peripheral cue
were larger in the temporal half-field, which has the more direct projection to the midbrain. In
infants the detectable field grew from the centre outward and the nasal field lagged the temporal.

Status. (a) Present before experience; the pathway from retina to midbrain suffices for the turn.

Dispute. Johnson (1990) reviewed the older claim (Bronson 1974) that early visually guided
behaviour is wholly subcortical and replaced it with a graded account in which layers of primary
visual cortex mature in sequence; newborns show some abilities that the purely subcortical account
does not predict. Braddick et al. show that one behaviour long assumed subcortical (optokinetic
following) is not adequately supported without cortex. So "subcortical at birth" holds for the
orienting turn, not for everything a newborn does.

References.
- Dubowitz LM, Mushin J, De Vries L, Arden GB (1986). Visual function in the newborn infant: is it
  cortically mediated? Lancet 1:1139-1141. doi:10.1016/s0140-6736(86)91847-7. PMID 2871388
  [abstract]
- Braddick O, Atkinson J, Hood B, Harkness W, Jackson G, Vargha-Khadem F (1992). Possible
  blindsight in infants lacking one cerebral hemisphere. Nature 360:461-463.
  doi:10.1038/360461a0. PMID 1448169 [abstract]
- Rafal R, Henik A, Smith J (1991). Extrageniculate contributions to reflex visual orienting in
  normal humans: a temporal hemifield advantage. J Cogn Neurosci 3:322-328.
  doi:10.1162/jocn.1991.3.4.322. PMID 23967811 [abstract]
- Lewis TL, Maurer D (1992). The development of the temporal and nasal visual fields during
  infancy. Vision Res 32:903-911. doi:10.1016/0042-6989(92)90033-f. PMID 1604859 [abstract]
- Johnson MH (1990). Cortical maturation and the development of visual attention in early infancy.
  J Cogn Neurosci 2:81-95. doi:10.1162/jocn.1990.2.2.81. PMID 23972019 [abstract; a review and
  maturational hypothesis, not a computational model]

## 3. The midbrain map that drives the turn is already organised in the newborn monkey

What was done. Single neurons were recorded in the superior colliculus of newborn rhesus monkeys
(Wallace et al. 1997). In adult monkeys the frontal eye field, the superior colliculus or both
were removed and saccades to visual targets measured (Schiller et al. 1980, 1987).

What was found. Newborn collicular neurons had larger receptive fields and longer latencies than
adult neurons but were already arranged in a well-ordered map of visual space with the adult
over-representation of the central 10 deg; they had surround inhibition, preferred a MOVING
stimulus and had adult-like speed selectivity. The authors contrast this with the immaturity of
newborn visual cortex and with the newborn cat colliculus, which is less mature. In adults,
removing the colliculus permanently abolished the fastest (about 100 ms) saccades; removing the
frontal eye field alone gave only temporary deficits; removing both left the animal unable to
fixate targets accurately at all. Visually triggered saccades thus run through two parallel
routes, and the fast reflexive one is collicular.

Status. (a) Present at birth in a primate. Species caveat: in the kitten the same structure is
immature at birth, so "ready at birth" is a primate finding.

References.
- Wallace MT, McHaffie JG, Stein BE (1997). Visual response properties and visuotopic
  representation in the newborn monkey superior colliculus. J Neurophysiol 78:2732-2741.
  doi:10.1152/jn.1997.78.5.2732. PMID 9356422 [abstract]
- Schiller PH, True SD, Conway JL (1980). Deficits in eye movements following frontal eye-field and
  superior colliculus ablations. J Neurophysiol 44:1175-1189. doi:10.1152/jn.1980.44.6.1175.
  PMID 6778974 [abstract]
- Schiller PH, Sandell JH, Maunsell JH (1987). The effect of frontal eye field and superior
  colliculus lesions on saccadic latencies in the rhesus monkey. J Neurophysiol 57:1033-1049.
  doi:10.1152/jn.1987.57.4.1033. PMID 3585453 [abstract]

## 4. Releasing gaze from a patch that stays on: hard at 1 to 2 months, easy by about 4 months

What was done. Infants fixated a central stimulus; a peripheral target then appeared while the
central one either disappeared ("non-competition") or stayed ("competition"). Ages: 1 versus 3
months (Atkinson et al. 1992, four experiments, targets set near each age's contrast threshold); 2,
3 and 4 months (Johnson, Posner and Rothbart 1991); 3 and 4 months, N = 94 (Frick et al. 1999); 67
infants from 1 to 9 months with a remote eye tracker (Kulke et al. 2015); 10 infants seen six times
from 6 to 26 weeks (Hunnius et al. 2006). Visual field extent was measured by kinetic perimetry in
77 infants as neonates, 4-week-olds or 8-week-olds with a 6 deg central sphere present (Schwartz et
al. 1987).

What was found. With the central stimulus still on, both the direction and the latency of the first
eye movement were disrupted at both ages, significantly more at 1 month. When the target appeared
in one of two peripheral windows 1-month-olds made more direction errors; with two identical
peripheral targets 1-month-olds were slowed, whereas 3-month-olds were faster than with a single
target. Only the 4-month group could readily leave an attractive
central stimulus. Disengagement was significantly faster in infants over 4 months than in younger
ones; failures to shift within 5 s ("sticky fixation") were under 2% of trials overall and occurred
mostly in the youngest infants under competition. Longer-looking infants were slower to disengage
only when the central stimulus stayed on. Neonates showed LARGER measured visual fields than 4- and
8-week-olds, which the authors attribute to the older infants' stronger hold on the central target:
the hold on a fixated patch grows after birth and peaks at 1 to 2 months before release becomes
easy. In 3- to 6-month-olds a peripheral stimulus was localised less often during sustained
attention to the central one, indexed by heart-rate deceleration (Richards 1997).

Status. Not present at birth in its mature form; emerges between 2 and 4 months. Whether it needs
visual experience or only time has not been tested (no deprivation study was found), so the status
under rule 5 is "unknown: postnatal, cause not established". Compare section 1: release when the
fixated patch goes OFF is present at birth.

Dispute. The standard interpretation is maturation of cortical control over the midbrain (Atkinson
et al. 1992; Johnson 1990). Hunnius et al. (2006) found that scanning within a stimulus matured
slightly earlier than gaze shifting and that the two were not positively associated within
infants. Cortical markers lag behaviour: 6-month-olds show the behavioural gap effect but lack the
pre-saccadic potentials seen in adults; a pre-saccadic spike potential is first seen at 12 months
(Csibra et al. 1998, 2000). Disengagement keeps speeding up between 7 and 14 months in typically
developing infants (implied by the comparison groups in Elsabbagh et al. 2013).

References.
- Atkinson J, Hood B, Wattam-Bell J, Braddick O (1992). Changes in infants' ability to switch
  visual attention in the first three months of life. Perception 21:643-653.
  doi:10.1068/p210643. PMID 1488267 [abstract]
- Johnson MH, Posner MI, Rothbart MK (1991). Components of visual orienting in early infancy:
  contingency learning, anticipatory looking, and disengaging. J Cogn Neurosci 3:335-344.
  doi:10.1162/jocn.1991.3.4.335. PMID 23967813 [abstract]
- Frick JE, Colombo J, Saxon TF (1999). Individual and developmental differences in disengagement
  of fixation in early infancy. Child Dev 70:537-548. doi:10.1111/1467-8624.00039.
  PMID 10368908 [abstract]
- Kulke L, Atkinson J, Braddick O (2015). Automatic detection of attention shifts in infancy: eye
  tracking in the fixation shift paradigm. PLoS One 10:e0142505.
  doi:10.1371/journal.pone.0142505. PMID 26625161 [fulltext]
- Hunnius S, Geuze RH, van Geert P (2006). Associations between the developmental trajectories of
  visual scanning and disengagement of attention in infants. Infant Behav Dev 29:108-125.
  doi:10.1016/j.infbeh.2005.08.007. PMID 17138266 [abstract]
- Schwartz TL, Dobson V, Sandstrom DJ, van Hof-van Duin J (1987). Kinetic perimetry assessment of
  binocular visual field shape and size in young infants. Vision Res 27:2163-2175.
  doi:10.1016/0042-6989(87)90130-1. PMID 3447364 [abstract]
- Richards JE (1997). Peripheral stimulus localization by infants: attention, age, and individual
  differences in heart rate variability. J Exp Psychol Hum Percept Perform 23:667-680.
  doi:10.1037//0096-1523.23.3.667. PMID 9180040 [abstract]
- Csibra G, Tucker LA, Johnson MH (1998). Neural correlates of saccade planning in infants: a
  high-density ERP study. Int J Psychophysiol 29:201-215. doi:10.1016/s0167-8760(98)00016-6.
  PMID 9664228 [abstract]
- Csibra G, Tucker LA, Volein A, Johnson MH (2000). Cortical development and saccade planning: the
  ontogeny of the spike potential. Neuroreport 11:1069-1073.
  doi:10.1097/00001756-200004070-00033. PMID 10790884 [abstract]
- Elsabbagh M, Fernandes J, Webb SJ, Dawson G, Charman T, Johnson MH (2013). Disengagement of
  visual attention in infancy is associated with emerging autism in toddlerhood. Biol Psychiatry
  74:189-194. doi:10.1016/j.biopsych.2012.11.030. PMID 23374640 [abstract]
- Hood BM, Atkinson J (1993). Disengaging visual attention in the infant and adult. Infant Behav
  Dev 16:405-422. doi:10.1016/0163-6383(93)80001-O [secondary: its paradigm and the 2 to 3 month
  end of sticky fixation are described in Kulke et al. 2015]
- Stechler G, Latz E (1966). Some observations on attention and arousal in the human infant. J Am
  Acad Child Psychiatry 5:517-525. doi:10.1016/s0002-7138(09)62098-7 [secondary: "obligatory
  attention" at 1 to 2 months as described in Valenza, Otsuka, Bulf et al. 2015, PLoS One, PMC4569357]

## 5. Withholding the reflexive turn is learned within a session by 4 months

What was done. 4-month-olds saw trials in which a peripheral cue predicted that a colourful moving
target would appear on the OPPOSITE side (Johnson 1995), with a control experiment in which cue and
target were unrelated. 2-, 3- and 4-month-olds were given a central cue that predicted the side of
a target (Johnson, Posner and Rothbart 1991). 80 three-month-olds watched an alternating picture
sequence (Wentworth and Haith 1998).

What was found. Over trials, 4-month-olds came to look less at the peripheral cue; the decline did
not occur when the cue predicted nothing, so it was not habituation to a dull stimulus. Only the
4-month group learned the central-cue contingency. Three-month-olds "quickly learned to inhibit a
prepotent tendency" to repeat the saccade that had just succeeded.

Status. (c) Learned, within minutes, from an innate reflexive start; the capacity to learn it is
not evident before about 3 to 4 months.

References.
- Johnson MH (1995). The inhibition of automatic saccades in early infancy. Dev Psychobiol
  28:281-291. doi:10.1002/dev.420280504. PMID 7672460 [abstract]
- Johnson, Posner and Rothbart (1991), as in section 4 [abstract]
- Wentworth N, Haith MM (1998). Infants' acquisition of spatiotemporal expectations. Dev Psychol
  34:247-257. doi:10.1037//0012-1649.34.2.247. PMID 9541777 [abstract]

## 6. A target's place is coded relative to the retina first, relative to the body only by 6 to 7 months

What was done. The double-step saccade task: two targets are flashed in succession and gone before
the first saccade starts, so the second saccade is correct only if the eye displacement caused by
the first is taken into account. Tested in 3- and 7-month-olds (Gilmore and Johnson 1997, Cognition)
and in infants from 4 to 6 months (Gilmore and Johnson 1997, Psychol Sci).

What was found. Seven-month-olds, like adults, aimed the second saccade in body-centred
coordinates. Three-month-olds aimed it at the target's retinal position and did not correct for
their own first eye movement. At 4 months responses were retinocentric; by 6 months body-centred
responses were more frequent. The authors conclude that body-centred representations for action
"are not present from birth but emerge, probably through experience".

Status. (c) Learned or at least postnatally constructed from a simpler innate start (a
retina-ordered map); emerges between 4 and 7 months. The role of experience is the authors'
inference, not a tested manipulation.

References.
- Gilmore RO, Johnson MH (1997). Body-centered representations for visually-guided action emerge
  during early infancy. Cognition 65:B1-B9. doi:10.1016/s0010-0277(97)00038-3. PMID 9455172
  [abstract]
- Gilmore RO, Johnson MH (1997). Egocentric action in early infancy: spatial frames of reference
  for saccades. Psychol Sci 8:224-230. doi:10.1111/j.1467-9280.1997.tb00416.x [abstract, Crossref]

---

# Part B. Inhibition of return (a bias against looking back where one has just looked)

## 7. Return-avoidance in newborns after an overt eye movement

What was done. Newborns in the first days of life (24 newborns of about 50 hours in the second
study) saw a cue on one side; after it was removed, two identical targets appeared, one on each
side; the direction and latency of the first eye movement were scored. In the second study viewing
was monocular with the cue at 15 deg, so that the cue fell in the temporal or the nasal half-field.

What was found. Eye movements went more often, and with shorter latency, to the side that had NOT
been cued. The bias was stronger when the cue had been in the temporal half-field, the side with
the more direct retina-to-midbrain projection. The first paper notes that the effect appeared only
when the infant had actually shifted gaze to the cue.

Status. Contested. The authors' claim is (a) present in the first days of life.

Dispute. The same lab group that defined the effect in adults found it developing only between 3
and 6 months (section 8). Later reviews phrase the newborn result as "sometimes documented in the
first days of life". The reconciliation offered in the literature is that the effect follows a
completed, accurately aimed eye movement: newborns were tested after overt shifts to nearby cues,
3-month-olds failed at 30 deg where their saccades fall short. No independent replication of the
newborn result was found in this search.

References.
- Valenza E, Simion F, Umilta C (1994). Inhibition of return in newborn infants. Infant Behav Dev
  17:293-302. doi:10.1016/0163-6383(94)90009-4 [secondary: the abstract was seen only as a
  search-engine summary of the University of Padova repository record; also described in Lundwall
  2023, Front Psychol 14:1206045, PMID 37680236, and in Markant et al. 2013, PMC4034391]
- Simion F, Valenza E, Umilta C, Dalla Barba B (1995). Inhibition of return in newborns is
  temporo-nasal asymmetrical. Infant Behav Dev 18:189-194. doi:10.1016/0163-6383(95)90048-9
  [secondary: same route]

## 8. Return-avoidance in cueing tasks appears between 3 and 6 months and depends on being able to aim a saccade

What was done. Infants of 3, 4, 6, 12 and 18 months and adults were cued to one side and then
offered both sides (Clohessy et al. 1991). Three-month-olds were tested with targets at 10 deg and
at 30 deg, and 3- and 6-month-olds with targets varying in place and in pattern (Harman et al.
1994). Infants of 2, 4 and 6 months (and 7 months in a second experiment) were tested with
different cue-to-target intervals (Johnson and Tucker 1996). Infants of 14, 20 and 26 weeks were
cued without an eye movement to the cue while scalp potentials were recorded (Richards 2000).
Children of 5 to 10 years and 11 to 17 years did a manual localisation version (MacPherson et al.
2003).

What was found. The effect "develops rapidly between 3 and 6 months, in conjunction with the
ability to program eye movements to specific locations". Three-month-olds showed it at 10 deg but
not at 30 deg. At 2 months cue effects were weak; at 4 months a target 200 ms after the cue was
reached faster at the cued place and a target 700 ms after it was reached slower; at 6 months only
the slowing was seen. The amount of return-avoidance after a covert shift grew from 14 to 26 weeks.
In the manual task 5- to 10-year-olds showed no return-avoidance unless a second cue pulled
attention back to the centre, while 11- to 17-year-olds showed the adult pattern. In 9-month-olds,
patterns shown at a place favoured over a just-avoided place were encoded better (Markant and Amso
2013).

Status. Postnatal emergence at 3 to 6 months in these tasks; under rule 5 "unknown" as to cause
(maturation of saccade control is the stated account; no deprivation test). Together with section 7
the overall status of the mechanism is contested.

Dispute. See section 7. The child data show the effect is not a fixed reflex: whether it appears
depends on whether attention has left the cued place, which young children do slowly.

References.
- Clohessy AB, Posner MI, Rothbart MK, Vecera SP (1991). The development of inhibition of return in
  early infancy. J Cogn Neurosci 3:345-350. doi:10.1162/jocn.1991.3.4.345. PMID 23967814
  [abstract]
- Harman C, Posner MI, Rothbart MK, Thomas-Thrapp L (1994). Development of orienting to locations
  and objects in human infants. Can J Exp Psychol 48:301-318. doi:10.1037/1196-1961.48.2.301.
  PMID 8069287 [abstract]
- Johnson MH, Tucker LA (1996). The development and temporal dynamics of spatial orienting in
  infants. J Exp Child Psychol 63:171-188. doi:10.1006/jecp.1996.0046. PMID 8812042 [abstract]
- Richards JE (2000). Localizing the development of covert attention in infants with scalp
  event-related potentials. Dev Psychol 36:91-108. PMID 10645747 [abstract]
- MacPherson AC, Klein RM, Moore C (2003). Inhibition of return in children and adolescents. J Exp
  Child Psychol 85:337-351. doi:10.1016/s0022-0965(03)00104-8. PMID 12906846 [abstract]
- Markant J, Amso D (2013). Selective memories: infants' encoding is enhanced in selection via
  suppression. Dev Sci 16:926-940. doi:10.1111/desc.12084. PMID 24118717 [abstract]

## 9. What return-avoidance depends on: the midbrain eye-movement pathway, a prepared saccade, and a scene that stays put

What was done and found.
- Normal adults: an eccentric signal first speeds, then slows, responses at its place. The slowing
  was stronger in the temporal half-field, was NOT produced by a central arrow that moved attention
  without an eye-movement plan, and WAS produced by merely preparing a saccade (Rafal et al. 1989).
- A patient with a lesion of the superior colliculus showed a complete absence of the effect, a
  disrupted gap effect and abnormal reflexive saccades, all resolving with treatment (Sereno et al.
  2006). Earlier patient work (midbrain degeneration; a unilateral collicular lesion) is known here
  only through later descriptions (Posner et al. 1985; Sapir et al. 1999).
- Monkeys doing the saccade version: collicular neurons responded less to a target at a previously
  cued place and the reduction predicted saccade latency, but the neurons were not themselves
  inhibited (electrical stimulation there evoked FASTER saccades), so the colliculus expresses a
  reduction that arises upstream (Dorris et al. 2002).
- Archer fish, which have no layered cortex, show the effect when shooting at targets (Gabay et al.
  2013).
- Adults searching a cluttered picture were slower to find a probe placed near a recently fixated
  place, but only while the picture stayed on; when the picture was removed the slowing vanished.
  Saccades just before the probe were biased away from recently fixated regions (Klein and MacInnes
  1999; MacInnes and Klein 2003).

Status. Under rule 5 "unknown": these are adult, patient and animal findings and do not date the
mechanism. They show it is tied to the old midbrain eye-movement circuit that is functional at
birth in primates (section 3), which is consistent with, but does not prove, presence before
experience.

Dispute. Where the inhibition is generated is disputed: the colliculus is necessary in patients yet
is not the site of inhibition in the monkey recordings.

References.
- Rafal RD, Calabresi PA, Brennan CW, Sciolto TK (1989). Saccade preparation inhibits reorienting
  to recently attended locations. J Exp Psychol Hum Percept Perform 15:673-685.
  doi:10.1037//0096-1523.15.4.673. PMID 2531204 [abstract]
- Sereno AB, Briand KA, Amador SC, Szapiel SV (2006). Disruption of reflexive attention and eye
  movements in an individual with a collicular lesion. J Clin Exp Neuropsychol 28:145-166.
  doi:10.1080/13803390590929298. PMID 16448982 [abstract]
- Dorris MC, Klein RM, Everling S, Munoz DP (2002). Contribution of the primate superior
  colliculus to inhibition of return. J Cogn Neurosci 14:1256-1263.
  doi:10.1162/089892902760807249. PMID 12495530 [abstract]
- Gabay S, Leibovich T, Ben-Simon A, Henik A, Segev R (2013). Inhibition of return in the archer
  fish. Nat Commun 4:1657. doi:10.1038/ncomms2644. PMID 23552072 [abstract]
- Klein RM, MacInnes WJ (1999). Inhibition of return is a foraging facilitator in visual search.
  Psychol Sci 10:346-352. doi:10.1111/1467-9280.00166 [abstract, Crossref]
- MacInnes JW, Klein RM (2003). Inhibition of return biases orienting during the search of complex
  scenes. ScientificWorldJournal 3:75-86. doi:10.1100/tsw.2003.03. PMID 12806122 [abstract]
- Posner MI, Rafal RD, Choate LS, Vaughan J (1985). Inhibition of return: neural basis and
  function. Cogn Neuropsychol 2:211-228. doi:10.1080/02643298508252866 [secondary: described in
  Dennis et al. 2008, PMC2593155, and Possin et al. 2009, PMC2696984]
- Sapir A, Soroker N, Berger A, Henik A (1999). Inhibition of return in spatial attention: direct
  evidence for collicular generation. Nat Neurosci 2:1053-1054. doi:10.1038/15977. PMID 10570480
  [secondary: PubMed has no abstract; described in the same two papers]

---

# Part C. Looking ahead

## 10. Anticipatory eye movements to a regular sequence are learned within minutes from about 2 to 3.5 months

What was done. One eye was video-recorded while 3.5-month-olds watched 30 pictures appear for 700
ms each, either alternating left and right with a fixed 1,100 ms gap or at irregular places and
times; nothing the infant did affected the display (Haith et al. 1988). 80 three-month-olds
watched an alternating sequence and 10 an irregular one (Wentworth and Haith 1998). 96
three-month-olds watched pictures at three places in regular or random order (Wentworth et al.
2002). 13 infants were tested monthly from 2 to 9 months and at 12 months (Canfield et al. 1997).
Infants of 2, 3 and 4 months were compared (Johnson, Posner and Rothbart 1991).

What was found. With the alternating sequence, reaction times fell from the first 3 to 5 pictures
and stayed faster than for the irregular sequence; infants who saw the regular sequence second made
significantly more looks to the next place before the picture appeared. Gaze shifts during the gaps
occurred on 48% of trials; at first they repeated the saccade that had just found a picture, and
over the session repetition fell while alternating and anticipatory shifts rose. The irregular
group showed no such change. Regular spacing and a predictive picture content each raised
anticipation. The 4-month group made more than twice as many anticipatory looks as the 2- and
3-month groups. Across 2 to 12 months the percentage of anticipations "showed little lawful
change" while the minimum saccadic reaction time (133 ms) did not change and the latency to
anticipate fell linearly. Expectations for regular sequences are also reported at 2 to 3 months
(Canfield and Haith 1991, known here only through a later description that does not give the
breakdown by age or sequence type).

Status. (c) Learned from experience, within a session of one to two minutes, without any reward or
control over the display. The earliest age at which the learning shows is 2 to 3.5 months.

Dispute. Reported rates depend on the latency cut-off used to call a look anticipatory; Canfield et
al. argue the traditional cut-off inflates anticipation after 5 months. Johnson, Amso and Slemmer
(2003, section 11) found that 4-month-olds made "anticipatory" looks on 22% of trials even when
the place of reappearance was random.

References.
- Haith MM, Hazan C, Goodman GS (1988). Expectation and anticipation of dynamic visual events by
  3.5-month-old babies. Child Dev 59:467-479. doi:10.2307/1130325. PMID 3359865 [abstract]
- Wentworth and Haith (1998), as in section 5 [abstract]
- Wentworth N, Haith MM, Hood R (2002). Spatiotemporal regularity and interevent contingencies as
  information for infants' visual expectations. Infancy 3:303-321.
  doi:10.1207/S15327078IN0303_2. PMID 33451215 [abstract]
- Canfield RL, Smith EG, Brezsnyak MP, Snow KL (1997). Information processing through the first
  year of life: a longitudinal study using the visual expectation paradigm. Monogr Soc Res Child
  Dev 62(2):1-145. PMID 9353949 [abstract; the monograph's variable-criterion model is excluded]
- Johnson, Posner and Rothbart (1991), as in section 4 [abstract]
- Canfield RL, Haith MM (1991). Young infants' visual expectations for symmetric and asymmetric
  stimulus sequences. Dev Psychol 27:198-208. doi:10.1037/0012-1649.27.2.198 [secondary:
  described in Romberg, Saffran and Aslin 2013, Front Psychol, PMC3578736]

## 11. Predictive pursuit and arriving first at the far edge of an occluding patch: 3 to 6 months, and trainable in two minutes

What was done. Eye and head movements were recorded while infants tracked an oscillating target or
field: at 1, 2 and 3 months (von Hofsten and Rosander 1996); at 2, 3 and 5 months with sinusoidal
or constant-speed motion at 0.2 or 0.4 Hz (1997); from 7 to 21 weeks with the target hidden for 0.3
s at the centre or 0.7 s at a turning point (Rosander and von Hofsten 2004); at 16 to 20 weeks with
occluder width, frequency and amplitude varied to give hidden durations of 0.20 to 1.66 s (von
Hofsten et al. 2007). 48 four-month-olds and 32 six-month-olds watched a patch move behind a box
and re-emerge; some 4-month-olds first saw the same motion with no box for 2 minutes (Johnson, Amso
and Slemmer 2003). Twenty infants were followed from 6 to 12 months with a target on a circular
path hidden for 500 to 4,000 ms (Gredeback and von Hofsten 2004). Six-month-olds saw a target that
changed direction behind the occluder (Kochukhova and Gredeback 2007).

What was found. Between 1 and 3 months the lag of gaze behind the target fell from 170 to 70 ms.
Smooth-pursuit gain rose mainly up to 3 months; by 5 months the eye LED a sinusoidal target. At
the central occluder performance went "from almost total ignorance" at 7 weeks to consistent
arrival ahead of the target; this began at around 12 weeks, and from around 5 months took the
target's changing speed into account; learning within a 20 s trial was strong but did not carry
over between trials. At 16 to 20 weeks gaze reached the exit side before the target on 49% of
passages, and the timing scaled with the hidden duration, not with time since disappearance or
occluder width alone. In the box task 4-month-olds anticipated on about 32% of first trials,
falling to about 14% by the fifth; when the exit place was random they still "anticipated" on 22%
of trials, so much of the 4-month figure is chance. Six-month-olds anticipated reliably more. Two
minutes of watching the unoccluded motion raised 4-month-olds to the 6-month level and the gain
transferred to a different motion direction. At 6 months a linear path was predicted from the
first passage (about two thirds correct); a novel turn was predicted after two passages and
remembered 24 hours later.

Status. (c) Learned from experience; the starting point is reactive pursuit that lags the target.

Dispute. Several of these papers describe the result as evidence for an "object representation"
that persists while hidden. At feature level the result is that gaze timing is governed by the
moving patch's speed and the width of the patch that hides it. The authors of the training study
argue explicitly against innate knowledge and for learning from seeing things pass behind other
things.

References.
- von Hofsten C, Rosander K (1996). The development of gaze control and predictive tracking in
  young infants. Vision Res 36:81-96. doi:10.1016/0042-6989(95)00054-4. PMID 8746245 [abstract]
- von Hofsten C, Rosander K (1997). Development of smooth pursuit tracking in young infants.
  Vision Res 37:1799-1810. doi:10.1016/s0042-6989(96)00332-x. PMID 9274766 [abstract]
- Rosander K, von Hofsten C (2004). Infants' emerging ability to represent occluded object motion.
  Cognition 91:1-22. doi:10.1016/s0010-0277(03)00166-5. PMID 14711489 [abstract]
- von Hofsten C, Kochukhova O, Rosander K (2007). Predictive tracking over occlusions by
  4-month-old infants. Dev Sci 10:625-640. doi:10.1111/j.1467-7687.2007.00604.x. PMID 17683347
  [abstract]
- Johnson SP, Amso D, Slemmer JA (2003). Development of object concepts in infancy: evidence for
  early learning in an eye-tracking paradigm. Proc Natl Acad Sci USA 100:10568-10573.
  doi:10.1073/pnas.1630655100. PMID 12939406 [fulltext]
- Gredeback G, von Hofsten C (2004). Infants' evolving representations of object motion during
  occlusion: a longitudinal study of 6- to 12-month-old infants. Infancy 6:165-184.
  doi:10.1207/s15327078in0602_2. PMID 33430535 [abstract]
- Kochukhova O, Gredeback G (2007). Learning about occlusion: initial assumptions and rapid
  adjustments. Cognition 105:26-46. doi:10.1016/j.cognition.2006.08.005. PMID 17026976 [abstract]

---

# Part D. How many things at once

## 12. Adults: about four, but the number is not fixed

What was done and found.
- Tracking moving items: adults followed up to 5 of 10 identical randomly moving items; in a
  second study arranged so that one-at-a-time scanning could reach at most about 40% accuracy they
  reached 87% (Pylyshyn and Storm 1988).
  Tracking survives brief full occlusion provided the item disappears and reappears gradually along
  a fixed edge, and fails if it shrinks away and regrows (Scholl and Pylyshyn 1999).
- The limit depends on speed: at slow speeds up to 8 items can be tracked, and at high speeds only
  1 (Alvarez and Franconeri 2007). Two targets cannot be tracked at speeds at which one can
  (Holcombe and Chen 2012). With item spacing held constant, large changes of speed and duration
  did not change performance, leading those authors to argue that crowding between items is the
  root limit (Franconeri et al. 2010).
- The limit is separate for the left and right half-fields: twice as many targets are tracked when
  split between the halves as when all are in one half (Alvarez and Cavanagh 2005).
- Selecting static places: 2 to 3 when selection must be precise, 6 to 7 when it can be coarse
  (Franconeri, Alvarez and Enns 2007).
- Short-term retention across a blank: about 4 colours or orientations, and equally 4 items each
  carrying four features (16 features in all) (Luck and Vogel 1997); from 1.6 for shaded cubes to
  4.4 for colours, with an upper bound of 4 to 5 (Alvarez and Cavanagh 2004).

Status. Contested as to its nature. The typical figure of 4 is replicated; whether it is a fixed
number of pointers, a divisible resource, or a by-product of spacing is disputed (fixed limit:
Pylyshyn and Storm; resource: Alvarez and Franconeri, Holcombe and Chen; spacing: Franconeri et
al.). No evidence on innateness comes from adults.

References.
- Pylyshyn ZW, Storm RW (1988). Tracking multiple independent targets: evidence for a parallel
  tracking mechanism. Spat Vis 3:179-197. doi:10.1163/156856888x00122. PMID 3153671 [abstract;
  the paper's indexing model is excluded]
- Scholl BJ, Pylyshyn ZW (1999). Tracking multiple items through occlusion: clues to visual
  objecthood. Cogn Psychol 38:259-290. doi:10.1006/cogp.1998.0698. PMID 10090804 [abstract]
- Alvarez GA, Franconeri SL (2007). How many objects can you track? Evidence for a
  resource-limited attentive tracking mechanism. J Vis 7(13):14. doi:10.1167/7.13.14.
  PMID 17997642 [abstract]
- Holcombe AO, Chen WY (2012). Exhausting attentional tracking resources with a single fast-moving
  object. Cognition 123:218-228. doi:10.1016/j.cognition.2011.10.003. PMID 22055340 [abstract]
- Franconeri SL, Jonathan SV, Scimeca JM (2010). Tracking multiple objects is limited only by
  object spacing, not by speed, time, or capacity. Psychol Sci 21:920-925.
  doi:10.1177/0956797610373935. PMID 20534781 [abstract]
- Alvarez GA, Cavanagh P (2005). Independent resources for attentional tracking in the left and
  right visual hemifields. Psychol Sci 16:637-643. doi:10.1111/j.1467-9280.2005.01587.x.
  PMID 16102067 [abstract]
- Franconeri SL, Alvarez GA, Enns JT (2007). How many locations can be selected at once? J Exp
  Psychol Hum Percept Perform 33:1003-1012. doi:10.1037/0096-1523.33.5.1003. PMID 17924803
  [abstract]
- Luck SJ, Vogel EK (1997). The capacity of visual working memory for features and conjunctions.
  Nature 390:279-281. doi:10.1038/36846. PMID 9384378 [abstract]
- Alvarez GA, Cavanagh P (2004). The capacity of visual short-term memory is set both by visual
  information load and by number of objects. Psychol Sci 15:106-111.
  doi:10.1111/j.0963-7214.2004.01502006.x. PMID 14738517 [abstract]

## 13. Infants: one item at 4 to 6.5 months, several by 8 to 13 months

What was done. Two streams of 1 to 6 coloured squares blinked on and off side by side; in one
stream a random square changed colour at each reappearance. Looking longer at the changing stream
shows the colours were retained across the blank (Ross-Sheehy et al. 2003; ages 4 to 13 months).
Variants: colour and place swapped rather than a new colour, 6.5 to 12.5 months, N = 144 (Oakes et
al. 2006); a single 517 ms exposure of two squares, 317 ms blank, then one changed, with eye
tracking, 6 and 8 months, N = 76 (Oakes et al. 2013); complex patterned items, N = 105 (Kwon et al.
2014). Hiding tasks: two shapes hidden one after another behind separate screens and one revealed
as the wrong shape (Kaldy and Leslie 2005, 6.5 months; Kibbe and Leslie 2011, 6 months; 2013, 9 and
12 months). Six-month-olds and adults watched sound-and-picture events at two places that then
moved (Richardson and Kirkham 2004).

What was found. The youngest infants preferred the changing stream only when it held ONE square;
older infants did so with up to 4 (the abstract says only "older"; the groups are remembered as 10
and 13 months). At 6.5 months infants could not retain which colour was
where for 300 ms; at 7.5 months they could, as well as 12.5-month-olds. In the single-exposure task
8-month-olds detected the change and 6-month-olds did not, unless the two squares were the same
colour, in which case 6-month-olds succeeded: holding one feature value is possible at 6 months,
holding two separately is not. Doubling exposure time did not help 6-month-olds. In hiding tasks
6.5-month-olds retained the shape of only the LAST item hidden; they noticed when the earlier one
vanished altogether but not when its shape changed. At 9 months shape was retained with two hiding
places but not three; at 12 months with three. Six-month-olds bound sound-and-picture events to
the places where they occurred and followed those places when they moved.

Status. Postnatal growth from one to about three or four between 6 and 12 months; under rule 5
"unknown" as to cause. The authors point to the timing coinciding with parietal maturation; no
study separates maturation from experience.

Dispute. Counts differ by what is asked: "something is there" survives for about three places when
"which features are there" survives for one (Kibbe and Leslie). Whether infant capacity really
reaches 3 to 4 by one year or is over-estimated by looking tasks is disputed by child studies
(section 15), which find 2 to 3 at age 3 to 4.

References.
- Ross-Sheehy S, Oakes LM, Luck SJ (2003). The development of visual short-term memory capacity in
  infants. Child Dev 74:1807-1822. doi:10.1046/j.1467-8624.2003.00639.x. PMID 14669897 [abstract]
- Oakes LM, Ross-Sheehy S, Luck SJ (2006). Rapid development of feature binding in visual
  short-term memory. Psychol Sci 17:781-787. doi:10.1111/j.1467-9280.2006.01782.x.
  PMID 16984295 [abstract]
- Oakes LM, Baumgartner HA, Barrett FS, Messenger IM, Luck SJ (2013). Developmental changes in
  visual short-term memory in infancy: evidence from eye-tracking. Front Psychol 4:697.
  doi:10.3389/fpsyg.2013.00697. PMID 24106485 [fulltext]
- Kwon MK, Luck SJ, Oakes LM (2014). Visual short-term memory for complex objects in 6- and
  8-month-old infants. Child Dev 85:564-577. doi:10.1111/cdev.12161. PMID 24003841 [abstract]
- Kaldy Z, Leslie AM (2005). A memory span of one? Object identification in 6.5-month-old infants.
  Cognition 97:153-177. doi:10.1016/j.cognition.2004.09.009. PMID 16226561 [abstract]
- Kibbe MM, Leslie AM (2011). What do infants remember when they forget? Location and identity in
  6-month-olds' memory for objects. Psychol Sci 22:1500-1505. doi:10.1177/0956797611420165.
  PMID 22095976 [abstract]
- Kibbe MM, Leslie AM (2013). What's the object of object working memory in infancy? Unraveling
  'what' and 'how many'. Cogn Psychol 66:380-404. doi:10.1016/j.cogpsych.2013.05.001.
  PMID 23770623 [abstract]
- Richardson DC, Kirkham NZ (2004). Multimodal events and moving locations: eye movements of
  adults and 6-month-olds reveal dynamic spatial indexing. J Exp Psychol Gen 133:46-62.
  doi:10.1037/0096-3445.133.1.46. PMID 14979751 [abstract]

## 14. A ceiling of three hidden items from 10 to 20 months, shared with untrained monkeys (TOP-DOWN FRAMING FLAGGED)

What was done. Pieces of food were dropped one at a time into two opaque containers and 10- and
12-month-olds crawled to one (Feigenson et al. 2002). Items were hidden in a box and 12- to
14-month-olds reached in; how long they kept searching after retrieving some shows how many they
took to be inside (Feigenson and Carey 2003, 2005). The same task at 18, 20, 22 and 24 months
(Barner et al. 2007). Variants with grouping cues at 14 months (Feigenson and Halberda 2008) and 7
months (Moher et al. 2012), and with four items that differed in appearance at 13 months (Zosh and
Feigenson 2015). Over 200 free-ranging rhesus monkeys watched apple slices placed in two containers
(Hauser et al. 2000). One piece was visibly split in two before hiding (Cheries et al. 2008).

What was found. Infants chose the larger of 1 versus 2 and 2 versus 3 but were at chance for 3
versus 4, 2 versus 4, 3 versus 6 and even 1 versus 4. In search they kept exact track of 1, 2 or 3
hidden items but failed with 4, treating 4 as no more than 1. The failure at 1 versus 4 persisted
at 18 and 20 months and ended at 22 to 24 months. With spatial, featural or verbal grouping cues
14-month-olds exceeded three; 7-month-olds remembered three only when spatial and featural grouping
cues coincided. With four DIFFERENT-looking items 13-month-olds no longer lost everything, but
still held no more than about three. Monkeys succeeded at 1 versus 2, 2 versus 3, 3 versus 4 and 3
versus 5 and failed at 4 versus 5, 4 versus 6, 4 versus 8 and 3 versus 8. When one piece was split
in two in view, infants lost track of the quantities.

Status. Under rule 5 "unknown" as to origin. The ceiling of about three is present by 10 months,
stable to about 20 months, and found in another primate without training.

Dispute. These authors explain the ceiling by "object files", a presumed built-in unit; that is a
top-down presumption and is not adopted here. At feature level: about three separately located
bounded patches can be kept track of while hidden; a fourth causes loss of all of them when the
patches look alike; grouping lets more be kept. Total surface area, not count, governed the choice
when pieces differed in size (Feigenson et al. 2002).

References.
- Feigenson L, Carey S, Hauser M (2002). The representations underlying infants' choice of more:
  object files versus analog magnitudes. Psychol Sci 13:150-156. doi:10.1111/1467-9280.00427.
  PMID 11933999 [abstract]
- Feigenson L, Carey S (2003). Tracking individuals via object-files: evidence from infants'
  manual search. Dev Sci 6:568-584. doi:10.1111/1467-7687.00313 [abstract, Crossref]
- Feigenson L, Carey S (2005). On the limits of infants' quantification of small object arrays.
  Cognition 97:295-313. doi:10.1016/j.cognition.2004.09.010. PMID 16260263 [abstract]
- Barner D, Thalwitz D, Wood J, Yang SJ, Carey S (2007). On the relation between the acquisition
  of singular-plural morpho-syntax and the conceptual distinction between one and more than one.
  Dev Sci 10:365-373. doi:10.1111/j.1467-7687.2007.00591.x. PMID 17444976 [abstract]
- Feigenson L, Halberda J (2008). Conceptual knowledge increases infants' memory capacity. Proc
  Natl Acad Sci USA 105:9926-9930. doi:10.1073/pnas.0709884105. PMID 18626025 [abstract]
- Moher M, Tuerk AS, Feigenson L (2012). Seven-month-old infants chunk items in memory. J Exp
  Child Psychol 112:361-377. doi:10.1016/j.jecp.2012.03.007. PMID 22575845 [abstract]
- Zosh JM, Feigenson L (2015). Array heterogeneity prevents catastrophic forgetting in infants.
  Cognition 136:365-380. doi:10.1016/j.cognition.2014.11.042. PMID 25543889 [abstract]
- Hauser MD, Carey S, Hauser LB (2000). Spontaneous number representation in semi-free-ranging
  rhesus monkeys. Proc Biol Sci 267:829-833. doi:10.1098/rspb.2000.1078. PMID 10819154 [abstract]
- Cheries EW, Mitroff SR, Wynn K, Scholl BJ (2008). Cohesion as a constraint on object persistence
  in infancy. Dev Sci 11:427-432. doi:10.1111/j.1467-7687.2008.00687.x. PMID 18466376 [abstract]

## 15. Children: the adult figure is reached slowly, at about 10 to 12 years

What was done. Children tracked 1 to 4 targets among 8 identical items for 6 s, moving or
stationary: 4-, 5- and 6.5-year-olds, 12 per age (O'Hearn et al. 2005). Tracking of 1 to 4 targets
at 6, 8, 10 and 12 years and in adults (Trick et al. 2005, known here through a later paper's
description). Tracking of targets each paired with a rotating distractor, 6 to 8 years and adults
(Blankenship et al. 2020). Tracking and two other attention tasks from 7 to 17 years and in adults
(Dye and Bavelier 2010). Colour change detection at 5, 7 and 10 years (Riggs et al. 2006) and at 3
to 7 years (Simmering 2012).

What was found. Four-year-olds got worse as target number rose; only 5 of 12 located all of three
moving targets on half the trials and 3 of 12 all of four, against 12 of 12 and 8 of 12
five-year-olds. Six- and 8-year-olds reliably tracked up to 2, 10-year-olds up to 3, 12-year-olds
and adults up to 4. With paired distractors, tracking of two became reliable at 7 years and
improved between 6 and 8. The number trackable developed on a different schedule from the spatial
spread and the recovery time of attention, and was higher in children who played action video
games. Retention across a blank roughly doubled between 5 and 10 years, reaching the adult 3 to 4
(Riggs et al.); in another study it was 2 to 3 items at 3 to 4 years and 3 to 4 items at 5 to 7
years (Simmering).

Status. Slow postnatal growth over a decade; under rule 5 "unknown" as to cause. The video-game
difference is correlational evidence that practice matters.

Dispute. Infant looking tasks suggest 3 to 4 items by 10 to 13 months (section 13) while child
tasks find 2 to 3 items at 3 to 4 years; Simmering states that how the two relate is unresolved.
The two child retention studies disagree about age 5 (about half adult versus nearly adult).
Tracking estimates depend on task and scoring: with paired distractors every age group from 6
years was above chance with up to four targets (Blankenship et al.), against two targets at 8
years in the earlier study.

References.
- O'Hearn K, Landau B, Hoffman JE (2005). Multiple object tracking in people with Williams
  syndrome and in normally developing children. Psychol Sci 16:905-912.
  doi:10.1111/j.1467-9280.2005.01635.x. PMID 16262778 [fulltext]
- Blankenship TL, Strong RW, Kibbe MM (2020). Development of multiple object tracking via
  multifocal attention. Dev Psychol 56:1684-1695. doi:10.1037/dev0001064. PMID 32614210
  [fulltext]
- Trick LM, Jaspers-Fayer F, Sethi N (2005). Multiple-object tracking in children: the "Catch the
  Spies" task. Cogn Dev 20:373-387. doi:10.1016/j.cogdev.2005.05.009 [secondary: described in
  Blankenship et al. 2020]
- Dye MW, Bavelier D (2010). Differential development of visual attention skills in school-age
  children. Vision Res 50:452-459. doi:10.1016/j.visres.2009.10.010. PMID 19836409 [abstract]
- Riggs KJ, McTaggart J, Simpson A, Freeman RP (2006). Changes in the capacity of visual working
  memory in 5- to 10-year-olds. J Exp Child Psychol 95:18-26. doi:10.1016/j.jecp.2006.03.009.
  PMID 16678845 [abstract]
- Simmering VR (2012). The development of visual working memory capacity during early childhood.
  J Exp Child Psychol 111:695-707. doi:10.1016/j.jecp.2011.10.007. PMID 22099167 [abstract]

---

# Part E. What draws gaze

## 16. Contrast edges, pattern, onsets and motion draw gaze from the first days of life and still do in adults

What was done and found.
- Infants under 5 days old looked more at black-and-white patterned surfaces than at plain coloured
  ones (Fantz 1963).
- Infants of 7 to 21 weeks turned toward a small moving bar among 27 static bars; even at 7 weeks
  the turn was weakened when static competing bars were concentrated on the opposite side
  (Dannemiller 2000).
- Three-month-olds' saccade latency to a single odd item (a plus among Ls) did not change as the
  number of items went from 1 to 8, exactly as in adults; infants were simply slower overall (Adler
  and Orprecio 2006).
- Newborn monkey collicular neurons prefer moving stimuli (section 3).
- Adults viewing photographs: the image patches they fixated had higher contrast and more edge
  content than patches they did not; luminance and colour discriminated poorly; fixated places were
  more distinctive at high spatial frequencies (Tatler et al. 2005; Reinagel and Zador 1999, who
  also found neighbouring points less correlated at fixated places).
- Adults in search tasks: an item that appears abruptly, or that starts to move, translates or
  looms, is found with priority although it is irrelevant; a receding item is not (Yantis and
  Jonides 1984; Franconeri and Simons 2003; Abrams and Christ 2006).
- Adults viewing unedited video of real places: gaze of different viewers clusters on regions of
  high flicker and on people, more than for still pictures; a task instruction reduces this (Smith
  and Mital 2013). On natural outdoor video up to about 80% of 54 viewers looked at the same region
  at some moments but agreement was usually much lower, and was significantly lower than for
  professionally cut film (Dorr et al. 2010).
- On a screen adults' first response to a new picture is to look at its centre, whatever the
  distribution of features in the picture (Tatler 2007).

Status. (a) Present at birth for pattern and contrast (human newborns) and for motion (newborn
monkey midbrain neurons; human infants by 7 weeks, the youngest tested in the verified studies).

Dispute. Whether motion alone or only the ONSET of motion captures gaze in adults is argued between
the Franconeri and the Abrams groups. The screen-centre bias does not carry over to moving about in
the world (section 19).

References.
- Fantz RL (1963). Pattern vision in newborn infants. Science 140:296-297.
  doi:10.1126/science.140.3564.296. PMID 17788054 [abstract]
- Dannemiller JL (2000). Competition in early exogenous orienting between 7 and 21 weeks. J Exp
  Child Psychol 76:253-274. doi:10.1006/jecp.1999.2551. PMID 10882475 [abstract]
- Adler SA, Orprecio J (2006). The eyes have it: visual pop-out in infants and adults. Dev Sci
  9:189-206. doi:10.1111/j.1467-7687.2006.00479.x. PMID 16472320 [abstract]
- Tatler BW, Baddeley RJ, Gilchrist ID (2005). Visual correlates of fixation selection: effects of
  scale and time. Vision Res 45:643-659. doi:10.1016/j.visres.2004.09.017. PMID 15621181
  [abstract]
- Reinagel P, Zador AM (1999). Natural scene statistics at the centre of gaze. Network 10:341-350.
  PMID 10695763 [abstract]
- Yantis S, Jonides J (1984). Abrupt visual onsets and selective attention: evidence from visual
  search. J Exp Psychol Hum Percept Perform 10:601-621. doi:10.1037//0096-1523.10.5.601.
  PMID 6238122 [abstract]
- Franconeri SL, Simons DJ (2003). Moving and looming stimuli capture attention. Percept
  Psychophys 65:999-1010. doi:10.3758/bf03194829. PMID 14674628 [abstract]
- Abrams RA, Christ SE (2006). Motion onset captures attention: a rejoinder to Franconeri and
  Simons (2005). Percept Psychophys 68:114-117. doi:10.3758/bf03193661. PMID 16617835 [abstract]
- Smith TJ, Mital PK (2013). Attentional synchrony and the influence of viewing task on gaze
  behavior in static and dynamic scenes. J Vis 13(8):16. doi:10.1167/13.8.16. PMID 23863509
  [abstract]
- Dorr M, Martinetz T, Gegenfurtner KR, Barth E (2010). Variability of eye movements when viewing
  dynamic natural scenes. J Vis 10(10):28. doi:10.1167/10.10.28. PMID 20884493 [abstract]
- Tatler BW (2007). The central fixation bias in scene viewing: selecting an optimal viewing
  position independently of motor biases and image feature distributions. J Vis 7(14):4.
  doi:10.1167/7.14.4. PMID 18217799 [abstract]

## 17. In the first weeks gaze settles on a single prominent feature; scanning across several features arrives by 2 to 3 months

What was done. Ten infants were assessed repeatedly from 2 to 14 weeks with a corneal-reflection
system while viewing static, moving or flickering geometric figures (Bronson 1990), and about 50
half-minute assessments were made from 6 to 13 weeks (Bronson 1994). Six 1-month-olds and six
2-month-olds viewed three real faces (Maurer and Salapatek 1976). Ten infants viewed a moving face
and a moving abstract pattern six times between 6 and 26 weeks (Hunnius and Geuze 2004, Infancy).
Infants of 14 to 151 days scanned simple figures or textured patterns (Hainline et al. 1984).
Twenty-two 3-month-olds did a search task and a task with a moving rod whose middle was hidden
(Amso and Johnson 2006; also Johnson et al. 2008).

What was found. At the youngest ages scanning was often unrelated to where the contours were, and
when a figure was attended the infant "typically centered their regard on a single prominent
feature". With age saccades went more consistently to contours, moved between features, and became
more accurate; a FLICKERING stimulus sent scanning back to the younger pattern. From 6 to 13 weeks
an initially salience-led choice of saccade targets was increasingly replaced by what Bronson
calls volitional choice. One-month-olds looked away from the stimulus most of the time and, when on
it, fixated a limited part of the outer contour; 2-month-olds fixated inner features. With MOVING
stimuli there was no outer-edge effect even at 6 weeks, and scanning stabilised only after 18
weeks. Three-month-olds who searched efficiently for a single odd item, and those whose scanning
went to the visible moving parts, were the ones who treated the two visible rod pieces as
connected.

Status. The single-feature capture is present in the first weeks; the broadening emerges at 2 to 3
months; under rule 5 "unknown" as to whether experience is needed.

Dispute. The "outer contour only at 1 month" effect was found with static stimuli and not with
moving ones (Hunnius and Geuze). Hainline et al. attribute slower infant saccades to the low
interest of simple figures rather than to immaturity.

References.
- Bronson GW (1990). Changes in infants' visual scanning across the 2- to 14-week age period. J
  Exp Child Psychol 49:101-125. doi:10.1016/0022-0965(90)90051-9. PMID 2303772 [abstract]
- Bronson GW (1994). Infants' transitions toward adult-like scanning. Child Dev 65:1243-1261.
  doi:10.1111/j.1467-8624.1994.tb00815.x. PMID 7982349 [abstract]
- Maurer D, Salapatek P (1976). Developmental changes in the scanning of faces by young infants.
  Child Dev 47:523-527. doi:10.2307/1128813. PMID 1269319 [abstract]
- Hunnius S, Geuze RH (2004). Developmental changes in visual scanning of dynamic faces and
  abstract stimuli in infants: a longitudinal study. Infancy 6:231-255.
  doi:10.1207/s15327078in0602_5. PMID 33430528 [abstract]
- Hainline L, Turkel J, Abramov I, Lemerise E, Harris CM (1984). Characteristics of saccades in
  human infants. Vision Res 24:1771-1780. doi:10.1016/0042-6989(84)90008-7. PMID 6534000
  [abstract]
- Amso D, Johnson SP (2006). Learning by selection: visual search and object perception in young
  infants. Dev Psychol 42:1236-1245. doi:10.1037/0012-1649.42.6.1236. PMID 17087555 [abstract]
- Johnson SP, Davidow J, Hall-Haro C, Frank MC (2008). Development of perceptual completion
  originates in information acquisition. Dev Psychol 44:1214-1224. doi:10.1037/a0013215.
  PMID 18793055 [abstract]

## 18. From 3 months to adulthood a growing share of gaze goes to particular content, and different viewers increasingly look at the same place

What was done. Eye movements were recorded while viewers watched video: an animated film at 3, 6
and 9 months (14, 14 and 12 infants) and in adults (Frank et al. 2009); a 60 s puppet-and-person
clip at 6, 9, 12 and 24 months and in adults, six per age (Franchak et al. 2016); 19.5 minutes of
the same programme in 62 one-year-olds, four-year-olds and adults (Kirkorian et al. 2012). Search
arrays containing one face region among other pictures at 4, 6 and 8 months, N = 117 (Kwon et al.
2016). Sixteen still photographs viewed from 4 months to 24 years (Amso et al. 2014).

What was found. The proportion of time on face regions rose significantly across every age step
from 3 months to adults. In the second study it was .22 at 6 months, .18 at 9 months, .39 at 12
months, .42 at 24 months and .66 in adults. Agreement between viewers on where to look rose with
age (the spread of fixation places fell significantly between 3 and 6 months and again between 9
months and adults; one-year-olds' fixations formed more clusters than four-year-olds' and adults'
fewer). After a cut to a new shot four-year-olds and adults went to the screen centre; one-year-olds
did not, and needed several seconds to settle. At 6 and 8 months infants looked first and longest
at the face region whatever the competition; at 4 months only when there were just two items and
the competitor was weak. The proportion of face regions looked at within the first second of a
photograph rose after the first year. Model excluded: each of these papers also fits a saliency-map
model; those analyses are not used.

Status. Contested. A postnatal, gradual rise in content-driven looking is solid; its cause is not.

Dispute. Newborn studies (section 1) are read by some as showing an innate pull toward a face-like
arrangement; in cluttered moving scenes that pull is weak at 3 months and takes a year to dominate.
Frank et al. list three candidate causes without deciding: a growing tendency to look at that
content, growing coupling of sound and sight, and growing ability to suppress other conspicuous
regions (section 4). In the real world the picture differs again: 9-month-olds carried down a
corridor looked at people on 45% of the frames in which people were in view (their mothers 17%),
yet 12-month-olds in free play looked at the caregiver's face under 5% of the time (section 20).

References.
- Frank MC, Vul E, Johnson SP (2009). Development of infants' attention to faces during the first
  year. Cognition 110:160-170. doi:10.1016/j.cognition.2008.11.010. PMID 19114280 [fulltext;
  model excluded]
- Franchak JM, Heeger DJ, Hasson U, Adolph KE (2016). Free viewing gaze behavior in infants and
  adults. Infancy 21:262-287. doi:10.1111/infa.12119. PMID 27134573 [fulltext; model excluded]
- Kirkorian HL, Anderson DR, Keen R (2012). Age differences in online processing of video: an eye
  movement study. Child Dev 83:497-507. doi:10.1111/j.1467-8624.2011.01719.x. PMID 22288510
  [fulltext]
- Kwon MK, Setoodehnia M, Baek J, Luck SJ, Oakes LM (2016). The development of visual search in
  infancy: attention to faces versus salience. Dev Psychol 52:537-555. doi:10.1037/dev0000080.
  PMID 26866728 [abstract; model excluded]
- Amso D, Haas S, Markant J (2014). An eye tracking investigation of developmental change in
  bottom-up attention orienting to faces in cluttered natural scenes. PLoS One 9:e85701.
  doi:10.1371/journal.pone.0085701. PMID 24465653 [abstract; model excluded]

## 19. In natural behaviour gaze goes where the current action needs it, the head does most of the pointing, and gaze stays near the centre of the head-centred view

What was done and found.
- Adults making tea with a head-mounted eye tracker: gaze was always close to the thing being
  handled and "very few fixations were irrelevant to the task"; the first fixation on a thing led
  the first sign of handling it by 0.56 s, and gaze left for the next thing 0.61 s before the
  current handling ended; each act took about 3.3 s and about 7 fixations (Land et al. 1999).
  Adults making a sandwich showed the same just-in-time pattern plus planning over a few seconds in
  a frame independent of eye position (Hayhoe et al. 2003).
- Adults walking in a real environment: gaze patterns followed the learned probabilities of events
  in that environment, that is, gaze was allocated in advance on the basis of learned statistical
  structure (Jovancevic-Misic and Hayhoe 2009; the paper's reinforcement-learning framing is
  excluded).
- Adults walking outdoors versus watching the same walk as video: in the real walk eye position
  was more centred in the head and places near the horizon were selected with HEAD movements; close
  pedestrians were looked at less than on video (Foulsham et al. 2011). In free exploration eye and
  head movements co-occurred more than chance and the natural retinal input was continuously moving
  (Einhauser et al. 2007). When searching rather than just walking, the wider spread of gaze came
  mainly from the head, not the eyes (Franchak et al. 2021).
- Nine-month-olds carried facing forward by their mothers (15 pairs, judging from the reported
  degrees of freedom), both wearing eye trackers: gaze was
  tightly clustered around the centre of the head-centred view, more so in infants (horizontal
  spread 7.8 deg in infants, 11.8 deg in mothers; vertical 6.6 and 7.2 deg); infants used head
  turns to look sideways and kept the eyes aligned with the head. There was NO bias toward the
  centre of the corridor. Mother and infant looked at the very same thing on only 12% of frames
  (Kretch and Adolph 2015; saliency-map analysis excluded).
- Children and adults crossing a cluttered room often stepped over obstacles without fixating
  them; adults fixated obstacles less often than children (Franchak and Adolph 2010). Six 14-month-olds in free play
  fixated the target before 88.5% of reaches and before 71.9% of steps onto obstacles, compared
  with 59% in 4- to 8-year-olds and 32% in adults in the earlier study (Franchak et al. 2011).

Status. (d) Calibrated continuously: where gaze goes is set by the current action and by learned
regularities of the surroundings, and the reliance on central fixation for guiding movement
declines with practice from infancy to adulthood.

References.
- Land M, Mennie N, Rusted J (1999). The roles of vision and eye movements in the control of
  activities of daily living. Perception 28:1311-1328. doi:10.1068/p2935. PMID 10755142
  [abstract]
- Hayhoe MM, Shrivastava A, Mruczek R, Pelz JB (2003). Visual memory and motor planning in a
  natural task. J Vis 3:49-63. doi:10.1167/3.1.6. PMID 12678625 [abstract]
- Jovancevic-Misic J, Hayhoe M (2009). Adaptive gaze control in natural environments. J Neurosci
  29:6234-6238. doi:10.1523/JNEUROSCI.5570-08.2009. PMID 19439601 [abstract; model framing
  excluded]
- Foulsham T, Walker E, Kingstone A (2011). The where, what and when of gaze allocation in the lab
  and the natural environment. Vision Res 51:1920-1931. doi:10.1016/j.visres.2011.07.002.
  PMID 21784095 [abstract]
- Einhauser W, Schumann F, Bardins S, Bartl K, Boning G, Schneider E, Konig P (2007). Human
  eye-head co-ordination in natural exploration. Network 18:267-297.
  doi:10.1080/09548980701671094. PMID 17926195 [abstract]
- Franchak JM, McGee B, Blanch G (2021). Adapting the coordination of eyes and head to differences
  in task and environment during fully-mobile visual exploration. PLoS One 16:e0256463.
  doi:10.1371/journal.pone.0256463. PMID 34415981 [abstract]
- Kretch KS, Adolph KE (2015). Active vision in passive locomotion: real-world free viewing in
  infants and adults. Dev Sci 18:736-750. doi:10.1111/desc.12251. PMID 25438618 [fulltext; model
  excluded]
- Franchak JM, Adolph KE (2010). Visually guided navigation: head-mounted eye-tracking of natural
  locomotion in children and adults. Vision Res 50:2766-2774. doi:10.1016/j.visres.2010.09.024.
  PMID 20932993 [abstract]
- Franchak JM, Kretch KS, Soska KC, Adolph KE (2011). Head-mounted eye tracking: a new method to
  describe infant looking. Child Dev 82:1738-1750. doi:10.1111/j.1467-8624.2011.01670.x.
  PMID 22023310 [fulltext]

---

# Part F. The sensor

## 20. Receptor density: a coarse central specialisation exists before birth, but the narrow high-resolution centre is built after birth over about four years

What was done. Human retinas were sectioned and measured from 22 weeks of gestation to adulthood
(Hendrickson and Yuodelis 1984; Yuodelis and Hendrickson 1986; Hendrickson et al. 2012, 33 eyes);
both eyes of a full-term infant who died at 8 days (Abramov et al. 1982); eight adult retinas
mapped whole (Curcio et al. 1990; ganglion cells in six, Curcio and Allen 1990); pigtail macaque
retinas from 2 weeks before birth to adulthood (Packer et al. 1990).

What was found. Human. At 22 fetal weeks the future centre is identifiable as a region containing
only cones. One week after birth there is a shallow pit, all cell layers still lie across it, and
the central cones are thick, one cell deep, with very short outer segments; the immature region
covers about 5 deg. Central cone width falls from 7.5 micrometres at 5 days to 2 micrometres at 45
months. The rod-free zone narrows from over 1,000 micrometres before birth to the adult 650 to 700
micrometres by 45 months, because cones migrate INWARD after birth. Central cone packing rises from
18 cones per 100 micrometres at 1 week to 42 in the adult. The pit looks mature by 15 months; zone
width and cone width are adult at 45 months, but outer-segment length and packing density are
still only half adult at 45 months; central inner and outer segments only match peripheral ones in
length at 15 months and are four times longer by 13 years.
Adult: 4.6 million cones and 92 million rods; peak central cone density averages 199,000 per square
millimetre (100,000 to 324,000 between individuals) and is ten times lower 1 mm away; about 0.7 to
1.5 million ganglion cells, with enough near the centre for each central cone to have its own lines
to the brain. Macaque. Two weeks before birth the future centre already has the higher cone
density, the horizontal streak and the rod ring; after birth peak density rises fivefold, from
43,000 to 210,000 per square millimetre, by migration of existing receptors, not by birth or death
of cells, and the distribution is not mature until 1 to 5 years.

What a narrow high-resolution centre implies (stated as a consequence of the anatomy, not as a
further finding). The adult eye can resolve fine detail only where it points, so detail is gathered
one place at a time by moving gaze; the newborn eye has much less of this property, so at birth
there is little resolution to be gained by pointing accurately, which fits the short, inaccurate,
feature-captured looking of sections 1 and 17. Newborn optokinetic following drifts in the
direction of field motion, which Kremenitzer et al. (section 1) read as deficient central vision.

Status. (a) The coarse central specialisation is present before birth (human and macaque). The
steep adult gradient forms postnatally by cell migration; none of the anatomical papers read tests
whether that migration needs visual input, so that part is "unknown".

References.
- Yuodelis C, Hendrickson A (1986). A qualitative and quantitative analysis of the human fovea
  during development. Vision Res 26:847-855. doi:10.1016/0042-6989(86)90143-4. PMID 3750868
  [abstract]
- Hendrickson AE, Yuodelis C (1984). The morphological development of the human fovea.
  Ophthalmology 91:603-612. doi:10.1016/s0161-6420(84)34247-6. PMID 6462623 [abstract]
- Abramov I, Gordon J, Hendrickson A, Hainline L, Dobson V, LaBossiere E (1982). The retina of the
  newborn human infant. Science 217:265-267. doi:10.1126/science.6178160. PMID 6178160 [abstract]
- Hendrickson A, Possin D, Vajzovic L, Toth CA (2012). Histologic development of the human fovea
  from midgestation to maturity. Am J Ophthalmol 154:767-778. doi:10.1016/j.ajo.2012.05.007.
  PMID 22935600 [abstract]
- Curcio CA, Sloan KR, Kalina RE, Hendrickson AE (1990). Human photoreceptor topography. J Comp
  Neurol 292:497-523. doi:10.1002/cne.902920402. PMID 2324310 [abstract]
- Curcio CA, Allen KA (1990). Topography of ganglion cells in human retina. J Comp Neurol
  300:5-25. doi:10.1002/cne.903000103. PMID 2229487 [abstract]
- Packer O, Hendrickson AE, Curcio CA (1990). Development redistribution of photoreceptors across
  the Macaca nemestrina (pigtail macaque) retina. J Comp Neurol 298:472-493.
  doi:10.1002/cne.902980408. PMID 2229476 [abstract]

## 21. Resolution and the usable visual field improve only with patterned visual input

What was done. Grating acuity in newborns with acuity cards, 174 tests (Brown and Yamamoto 1986);
by evoked potentials in 197 infants from 1 to 53 weeks (Norcia and Tyler 1985); central 4 deg
versus an 8 to 16 deg surround in 39 infants from 10 to 39 weeks (Allen et al. 1996); peripheral
acuity by preferential looking from 2 to 11 months (Sireteanu et al. 1994). Field extent with a
flashing light from birth to 6 months (Lewis and Maurer 1992) and with two methods in 180 children
from 3.5 to 30 months (Dobson et al. 1998). Three-month-olds discriminated patterns shown in the
periphery (Maurer and Lewis 1979). DEPRIVATION: 28 infants who had had no patterned input because
of dense cataracts were tested within minutes of first focused input, at ages from 1 week to 9
months (Maurer et al. 1999); 46 children treated for a dense cataract in one or both eyes were
tested for sensitivity at 20 deg nasal and 30 deg temporal and compared with normal 7- to
9-year-olds and adults (Bowering et al. 1993).

What was found. Newborn behavioural acuity is about 0.69 cycles per degree (roughly 20/866) and
improves 0.46 octaves per month around term. By evoked potentials it is about 4.5 cycles per degree
in the first month and about 20 at 8 to 13 months. Central acuity is about 2.3 times peripheral
throughout 10 to 39 weeks and both improve. Peripheral acuity is still below adult at one year.
The field grows from the centre outward, nasal lagging temporal, and nears adult size at about 17
months with moving targets and 30 months with static ones. Three-month-olds discriminate grossly
different figures out to 30 deg and subtler inner differences out to 10 deg. Deprived infants'
acuity at first exposure "was no better than that of normal newborns" whatever their age, and
improved measurably after as little as ONE HOUR of patterned input. Deprived children had lasting
losses of peripheral sensitivity at both tested places.

Status. (b) Needs ordinary patterned visual input: time alone does not improve acuity, and early
deprivation leaves lasting peripheral loss. The starting level (newborn acuity) is (a).

Dispute. Behavioural and evoked-potential acuity differ by a factor of three to five at 1 month
(Norcia and Tyler state this themselves). Model excluded: the analyses that attribute newborn
acuity to receptor spacing and optics (Banks and Bennett 1988; Candy, Crowell and Banks 1998) are
ideal-observer models and are not used.

References.
- Brown AM, Yamamoto M (1986). Visual acuity in newborn and preterm infants measured with grating
  acuity cards. Am J Ophthalmol 102:245-253. doi:10.1016/0002-9394(86)90153-4. PMID 3740187
  [abstract]
- Norcia AM, Tyler CW (1985). Spatial frequency sweep VEP: visual acuity during the first year of
  life. Vision Res 25:1399-1408. doi:10.1016/0042-6989(85)90217-2. PMID 4090273 [abstract]
- Allen D, Tyler CW, Norcia AM (1996). Development of grating acuity and contrast sensitivity in
  the central and peripheral visual field of the human infant. Vision Res 36:1945-1953.
  doi:10.1016/0042-6989(95)00257-x. PMID 8759434 [abstract]
- Sireteanu R, Fronius M, Constantinescu DH (1994). The development of visual acuity in the
  peripheral visual field of human infants: binocular and monocular measurements. Vision Res
  34:1659-1671. doi:10.1016/0042-6989(94)90124-4. PMID 7941374 [abstract]
- Lewis and Maurer (1992), as in section 2 [abstract]
- Dobson V, Brown AM, Harvey EM, Narter DB (1998). Visual field extent in children 3.5-30 months
  of age tested with a double-arc LED perimeter. Vision Res 38:2743-2760.
  doi:10.1016/s0042-6989(97)00437-9. PMID 9775323 [abstract]
- Maurer D, Lewis TL (1979). Peripheral discrimination by three-month-old infants. Child Dev
  50:276-279. PMID 446212 [abstract]
- Maurer D, Lewis TL, Brent HP, Levin AV (1999). Rapid improvement in the acuity of infants after
  visual input. Science 286:108-110. doi:10.1126/science.286.5437.108. PMID 10506555 [abstract]
- Bowering ER, Maurer D, Lewis TL, Brent HP (1993). Sensitivity in the nasal and temporal
  hemifields in children treated for cataract. Invest Ophthalmol Vis Sci 34:3501-3509.
  PMID 8258506 [abstract]

---

# Part G. What a young human's own view contains (head-mounted cameras and head-mounted eye trackers)

Method caveat for the whole part. A head camera records where the head points, not where the eyes
point; its field (70 to 90 deg in these studies) is far narrower than the roughly 180 deg visual
field; several studies were run in an all-white room with three toys, which removes clutter by
design. Samples are small (5 to 45 children) with very many frames each.

## 22. The mix of what is in view shifts over the first two years: a few close frontal faces and sparse edges first, hands acting on things later, and the floor or the room depending on posture

What was done. Head cameras were worn at home during ordinary activity: 22 infants of 1 to 11
months, over 100 hours, one frame sampled every 5 s and hand-coded by four coders (Jayaraman et al.
2015); 36 infants of 1 to 24 months, plus a whole-day time-sampling study of 84 infants (Jayaraman
et al. 2017); 51 infants of 1 to 15 months, 232 hours (Jayaraman and Smith 2019); 34 infants of 1
to 24 months, 143 hours, 103,383 coded frames (Fausey et al. 2016); 10 infants of 3 to 13 weeks and
10 adults, 25,000 frames each, measured for edge density, edge orientation and contrast (Anderson
et al. 2024). Caregivers of 3-, 6-, 9- and 12-month-olds reported body position by text message
over a week (Franchak 2019). Thirty 13-month-olds crawled or walked down a path wearing an eye
tracker (Kretch et al. 2014); 12-month-olds and caregivers both wore eye trackers in free play in a
large room (Franchak et al. 2018).

What was found.
- Faces. For the youngest infants a face was in view about 15 minutes of each waking hour, for the
  oldest about 5. The faces came from few people (a mean of 8 identities per infant), and the share
  belonging to the one, two or three most frequent people was highest in the youngest. Under 3 months more than 60% of faces were within 2
  feet, a distance chosen by the authors as that at which the iris is resolvable at newborn acuity.
  More than half showed both eyes at all ages. People were in view equally often at all ages (a
  face or hand in 27% of frames in one corpus; any body part for about 24 minutes per hour in
  another), so the decline is specific to faces: 65% of views of a
  person contained a face at 2 months or younger, 25% after 18 months. In 1- to 3-month-olds faces
  also stayed in view in longer unbroken runs.
- Hands. Faces declined and hands increased linearly with age, with a middle period in which the
  two were similarly frequent (the crossover age is shown only in a figure that was not read). 92% of hands in view were other people's (the camera was aimed so as to miss
  the infant's own hands near the body); 76% of hands in view were touching something and 48% were
  holding something, at all ages.
- Edges. 27% of young infants' frames against 15% of adults' frames combined high contrast with
  few edges in few orientations; over 80% of those infant frames showed windows, doors, walls or
  light fixtures.
- Posture. Young infants are mostly held, supine or reclined; older ones sit and stand. At 13
  months, on a quarter of crawling steps the view contained only floor; the caregiver's face was in
  view on 44% of crawlers' steps against 89% of walkers'; the highest visible point was 66 cm for
  crawlers and 135 cm for walkers; crawlers looked at the floor on 54% of frames, walkers 29%. In
  free play at 12 months infants looked at toys 37.5% of the time and at the caregiver's face 4.7%,
  less when either partner's posture made it effortful.

Status. This is a description of input, not a mechanism; under rule 5 "unknown / not applicable".
It is produced by caregiving practice, infant posture and (for the edge statistics) probably by
the infant's own early preference for high-contrast simple patterns (section 16).

Dispute. All of the home data come from one county in the United States. Two later studies of the
same question measured faces and hands with an automatic pose detector rather than human coders;
they report the same direction of change with more hands in view than hand-coding found (Long et
al. 2022, two papers). Because the measuring instrument there is a neural network they are listed
only as corroboration and may be dropped under rule 2.

References.
- Jayaraman S, Fausey CM, Smith LB (2015). The faces in infant-perspective scenes change over the
  first year of life. PLoS One 10:e0123780. doi:10.1371/journal.pone.0123780. PMID 26016988
  [fulltext]
- Jayaraman S, Fausey CM, Smith LB (2017). Why are faces denser in the visual experiences of
  younger than older infants? Dev Psychol 53:38-49. doi:10.1037/dev0000230. PMID 28026190
  [fulltext]
- Jayaraman S, Smith LB (2019). Faces in early visual environments are persistent not just
  frequent. Vision Res 157:213-221. doi:10.1016/j.visres.2018.05.005. PMID 29852210 [abstract]
- Fausey CM, Jayaraman S, Smith LB (2016). From faces to hands: changing visual input in the first
  two years. Cognition 152:101-107. doi:10.1016/j.cognition.2016.03.005. PMID 27043744 [fulltext]
- Anderson EM, Candy TR, Gold JM, Smith LB (2024). An edge-simplicity bias in the visual input to
  young infants. Sci Adv 10:eadj8571. doi:10.1126/sciadv.adj8571. PMID 38728400 [fulltext]
- Franchak JM (2019). Changing opportunities for learning in everyday life: infant body position
  over the first year. Infancy 24:187-209. doi:10.1111/infa.12272. PMID 32677202 [abstract]
- Kretch KS, Franchak JM, Adolph KE (2014). Crawling and walking infants see the world
  differently. Child Dev 85:1503-1518. doi:10.1111/cdev.12206. PMID 24341362 [fulltext]
- Franchak JM, Kretch KS, Adolph KE (2018). See and be seen: infant-caregiver social looking
  during locomotor free play. Dev Sci 21:e12626. doi:10.1111/desc.12626. PMID 29071760 [fulltext]
- Long BL, Kachergis G, Agrawal K, Frank MC (2022). A longitudinal analysis of the social
  information in infants' naturalistic visual experience using automated detections. Dev Psychol
  58:2211-2229. doi:10.1037/dev0001414. PMID 36227287 [abstract; automated detector, see Dispute]
- Long BL, Sanchez A, Kraus AM, Agrawal K, Frank MC (2022). Automated detections reveal the social
  information in the changing infant view. Child Dev 93:101-116. doi:10.1111/cdev.13648.
  PMID 34787894 [abstract; automated detector, see Dispute]

## 23. At 12 to 24 months, holding brings one thing close so that it fills the view and hides the rest

What was done. Toddlers and a parent played with small toys at a table while wearing head cameras
(and in later studies eye trackers); the image area of each toy in each frame was measured, and who
was holding what was coded. Five 18-month-olds, 16 toys available, 90 deg camera (Yoshida and Smith
2008, experiment 2). Ten children of 17 to 19 months, three toys at a time, white room, 70 deg
cameras on child and parent recording 10 frames a second (Smith, Yu and Pereira 2011). Six
children of 17 to 20 months and twelve of 16 to 25 months, where the parent also named the toys and
learning of the names was tested afterward (Yu and Smith 2012; Pereira et al. 2014). Five toddlers
at home, 3,866 frames (Suanda et al. 2019). Seventeen infants of 11 to 15 months and 36 of 11 to 13
months with eye trackers on infant and parent (Yu and Smith 2013, 2016); 51 toddlers of 11 to 24
months (Yu and Smith 2017).

What was found.
- Number in view. With on average 4.95 toys on the table, 1.39 were in the child's head-camera
  view. The authors give three reasons: one thing is nearer than the others and blocks them; the
  child brings the attended thing to the body's midline and leans the head forward; the parent puts
  one thing directly in front of the child.
- Size and dominance. Toys took up three times as much of the child's image as of the parent's (15%
  against 5%). One toy was at least twice the combined size of the others on 30% of child frames
  and 8% of parent frames. On 30% of child frames that contained any toy, it was the ONLY toy in
  view. Over 60% of toy images in the child view exceeded 10% of the camera field; over 60% in the
  parent view were below 10%. The dominating toy changed 19.2 times a minute in the child view and
  7.8 in the parent view; the parent view stably held all three toys at similar small sizes.
- Hands as the cause. When any toy was in the child's view the child was holding one on 72% of
  frames. The dominating toy was in the child's hands 54% of the time, in the parent's 23%, and
  resting on the table near the child 24%. In the 2008 study the child's own hands were acting on
  something in 51% of frames, somebody's hands in over 80%, and the parent's face was in view in
  6%. At home a toy's image size rose from about 2% to about 4.8% of the field at the moment the
  toddler took hold of it; the largest thing in view averaged 8.4% of the field when the toddler
  held something, 5.7% when only the parent did, and 2.7% when nobody did, against about 1% or less
  for the other things in each case.
- Other people's hands. Over 60% of head turns to a new thing were immediately preceded by a parent
  hand action on that thing. One-year-olds looked at the parent's face 12% of the time and at the
  toys 62%; parent and infant ended up looking at the same thing by each watching the other's
  HANDS, not eyes. Infant looks lasted about 2 s; looks of 3 s or more lasted 5.3 s when the parent
  was also looking at the same thing and 4.4 s when not.
- Consequence for learning. In naming events that were followed by the child knowing the name, the
  named toy filled 6.3% of the child's image on average; in naming events not followed by learning
  it filled 3.9 to 4.1%.
  Infants were already holding the to-be-learned toy 4 s before the naming. At home, named things
  averaged 5.2% of the field against 1.4% for the rest, and this was a product of handling in
  general, not of naming moments. Adults shown the most ambiguous naming moments learned the names
  from the child's-view recordings but not from a tripod view (Yurovsky et al. 2013).

Status. (c) Learned, in the sense that it depends on acquired reaching, holding and sitting skill;
it is not a visual mechanism at all but a consequence of short arms and of handling. Sitting
infants of 5 to 7 months already look at what they hold more than when lying (Soska and Adolph
2014). At birth the only related finding is that newborns resist a pull on the wrist to keep an arm
up when they can see it (van der Meer et al. 1995).

Dispute. The laboratory studies remove clutter (white room, three toys); the at-home study found
the same pattern with five toddlers. The 30% and 8% figures depend on the chosen threshold ("twice
the combined size"). Head-camera size is not gaze; the authors say so, and section 24 covers gaze.

References.
- Yoshida H, Smith LB (2008). What's in view for toddlers? Using a head camera to study visual
  experience. Infancy 13:229-248. doi:10.1080/15250000802004437. PMID 20585411 [fulltext]
- Smith LB, Yu C, Pereira AF (2011). Not your mother's view: the dynamics of toddler visual
  experience. Dev Sci 14:9-17. doi:10.1111/j.1467-7687.2009.00947.x. PMID 21159083 [fulltext]
- Yu C, Smith LB (2012). Embodied attention and word learning by toddlers. Cognition 125:244-262.
  doi:10.1016/j.cognition.2012.06.016. PMID 22878116 [fulltext]
- Pereira AF, Smith LB, Yu C (2014). A bottom-up view of toddler word learning. Psychon Bull Rev
  21:178-185. doi:10.3758/s13423-013-0466-4. PMID 23813190 [fulltext]
- Suanda SH, Barnhart M, Smith LB, Yu C (2019). The signal in the noise: the visual ecology of
  parents' object naming. Infancy 24:455-476. doi:10.1111/infa.12278. PMID 31551663 [fulltext]
- Yu C, Smith LB (2013). Joint attention without gaze following: human infants and their parents
  coordinate visual attention to objects through eye-hand coordination. PLoS One 8:e79659.
  doi:10.1371/journal.pone.0079659. PMID 24236151 [fulltext]
- Yu C, Smith LB (2016). The social origins of sustained attention in one-year-old human infants.
  Curr Biol 26:1235-1240. doi:10.1016/j.cub.2016.03.026. PMID 27133869 [fulltext]
- Yu C, Smith LB (2017). Hand-eye coordination predicts joint attention. Child Dev 88:2060-2078.
  doi:10.1111/cdev.12730. PMID 28186339 [fulltext]
- Yurovsky D, Smith LB, Yu C (2013). Statistical word learning at scale: the baby's view is
  better. Dev Sci 16:959-966. doi:10.1111/desc.12036. PMID 24118720 [abstract]
- Soska KC, Adolph KE (2014). Postural position constrains multimodal object exploration in
  infants. Infancy 19:138-161. doi:10.1111/infa.12039. PMID 24639621 [abstract]
- van der Meer AL, van der Weel FR, Lee DN (1995). The functional significance of arm movements in
  neonates. Science 267:693-695. doi:10.1126/science.7839147. PMID 7839147 [abstract]

## 24. The head, not just the eye, does the selecting: gaze stays near the head's midline, and a long look is made by moving the head closer and then holding it still

What was done. Ten infants of 18 to 24 months looked at or reached for targets while head-camera
direction and independently judged eye direction were compared frame by frame (Yoshida and Smith
2008, experiment 1). Forty-five infants of mean age 14 months played with three same-sized toys
wearing an eye tracker, and 30 of them a head motion sensor (Mendez et al. 2024). Seventeen
12-month-olds in free mobile play wore an eye tracker and the position of each toy in the field of
view was coded (Luo and Franchak 2020). See also Kretch and Adolph (2015) in section 19.

What was found. During looks, head and eyes were on the same target in 87% of frames; the mismatch
arose because the eyes led the head by about 412 ms. In 12-month-olds toys were more centred and
less spread in the field of view while being looked at, in every posture. At 14 months the visual
size of the looked-at toy began to rise about 66 ms before a long look started and stayed raised
until just after it ended; head speed fell by about 30% during the look compared with the 2 s
before and after; the largest single toy image reached 28 deg. The authors conclude that the size
advantage does not CAUSE the look (it barely precedes it) but is created and held by the infant's
own head control.

Status. The tight coupling of eye and head direction is present by 2 weeks (section 1). The use of
head approach and head stilling to keep one thing large is documented at 12 to 14 months; whether
it is learned has not been tested, so under rule 5 "unknown".

References.
- Yoshida and Smith (2008), as in section 23 [fulltext]
- Mendez AH, Yu C, Smith LB (2024). Controlling the input: how one-year-old infants sustain visual
  attention. Dev Sci 27:e13445. doi:10.1111/desc.13445. PMID 37665124 [fulltext]
- Luo C, Franchak JM (2020). Head and body structure infants' visual experiences during mobile,
  naturalistic play. PLoS One 15:e0242009. doi:10.1371/journal.pone.0242009. PMID 33170881
  [fulltext]

## 25. When nothing is being handled the view stays cluttered, but a very few things are in view again and again

What was done. Eight infants of 8.5 to 10.5 months wore head cameras at home; 147 mealtimes were
sampled every 5 s to give 5,775 frames; four adult coders each named up to five things in each
frame, so at most 20 distinct things could be recorded per frame (Clerkin et al. 2017). A second
corpus of 87 mealtimes from infants of 7 to 11 months added the words spoken (Clerkin and Smith
2022). Adults (N = 156) searched for a named toy in 968 frames from one-year-olds' head cameras
(Anderson et al. 2022).

What was found. A median of 8 distinct nameable things per frame (mean 7.94, SD 2.73). Of 745
distinct kinds of thing, more than 75% appeared in 25 frames or fewer, while 7 kinds (under 1%)
each appeared in more than 1,000 of the 5,775 frames and made up 33% of all instances. The 15 most
frequent kinds all have names that are among the first learned. In the second corpus the ten most
often seen kinds were in view in 83% of mealtimes while their names were heard in 8% of mealtimes.
In the search study a toy was found faster when it was nearer the centre of the frame, larger, and
had fewer other things immediately around it, and toys that an infant or parent had just placed had
those properties more than toys that happened to be there (the saliency-map part is excluded).

Status. A description of input, not a mechanism; under rule 5 "unknown / not applicable".

Dispute. The clutter count is capped by the coding method (at most five reports from each of four
coders), so 8 is a floor on what is nameable in view, not a measure of what the infant registers.
Mealtime in a high chair is one context; it was chosen because it recurs several times a day.

References.
- Clerkin EM, Hart E, Rehg JM, Yu C, Smith LB (2017). Real-world visual statistics and infants'
  first-learned object names. Philos Trans R Soc Lond B Biol Sci 372:20160055.
  doi:10.1098/rstb.2016.0055. PMID 27872373 [fulltext]
- Clerkin EM, Smith LB (2022). Real-world statistics at two timescales and a mechanism for infant
  learning of object names. Proc Natl Acad Sci USA 119:e2123239119.
  doi:10.1073/pnas.2123239119. PMID 35482916 [fulltext; the proposed mechanism is not used]
- Anderson EM, Seemiller ES, Smith LB (2022). Scene saliencies in egocentric vision and their
  creation by parents and infants. Cognition 229:105256. doi:10.1016/j.cognition.2022.105256.
  PMID 35988453 [abstract; model excluded]

---

# The key question: built-in attention mechanism, or the body bringing one thing close?

Evidence for a built-in selector, and how small it is. What is demonstrably in place at birth is a
turn of eyes and head toward one conspicuous peripheral patch (section 1), run by a midbrain map
that is ordered at birth in a primate (section 3) and works without cortex (section 2), with faster
release when the fixated patch goes off (section 1). A bias against immediate return is reported at
birth but disputed (sections 7 and 8). That is the whole of the innate selector the evidence
supports. It selects ONE place at a time by construction, because the eyes can only point one way.

Evidence that the rest is not built in. Release under competition (2 to 4 months), learned
suppression of the reflex (4 months), anticipation (2 to 3.5 months, learned in minutes),
prediction across occlusion (3 to 6 months, trainable in 2 minutes), body-centred target coding (4
to 7 months), holding more than one item (after 6.5 months), and content-driven priority (3 months
to adulthood) all appear after birth, and several are shown to be learned within a session.

Evidence that the body does the isolating. Where it has been measured (12 to 24 months, table play
and home play), the view is reduced from about 5 things to about 1.4 not by an internal filter but
by nearness: the handled thing is 3 to 8 times larger in the image than anything else and hides
the others, the child is holding something on about 70% of frames with anything in view, and the
head is brought closer and stilled for the length of a look (sections 23 and 24). Before reaching,
caregivers and posture do the equivalent job: one close frontal face, or a wall, window or light
fixture, fills the view of an eye that cannot resolve anything far or fine anyway (sections 20 to
22). Adults do the opposite: their view is broad and stable with everything small, and they select
with eye movements.

What the body does not do. Between those two regimes, and whenever nothing is in the hands, the
view is cluttered (section 25); there the built-in orienting, the capacity limit and learned
priority have to do the work, and no study read here measures how well they do it at 8 to 10
months. The honest division is therefore: one innate orienting reflex that picks one place; the
body (own hands, own head, and other people) supplying most of the isolation of one THING during
the first two years; and everything else in "attention" arriving by development and learning.

---

# Developmental order

Ages are those at which the result was first shown in the studies read, with the task in brackets.

- 22 weeks of gestation (human, anatomy): the future centre of the retina is identifiable as a
  cones-only region.
- 2 weeks before birth (macaque, anatomy): higher cone density at the future centre, horizontal
  streak and rod ring already present.
- Birth, primate (newborn rhesus, single-unit recording): ordered midbrain map of visual space,
  expanded centre, surround inhibition, preference for moving stimuli.
- 9 minutes to 1 hour after birth (human, following a moving board): eyes and head turn to follow
  a moving patterned stimulus.
- First 3 days (human, saccade latency): saccades to lights at 20 and 30 deg; faster when the
  fixated light went off 500 ms earlier.
- About 2 days (human, cue then two targets): bias away from the just-cued side [disputed,
  secondary].
- Under 5 days (human, looking time): more looking at patterned than plain surfaces.
- First week (human): smooth pursuit present but under 15% of the time, up to about 19 deg/s;
  full-field following to 40 deg/s; behavioural acuity about 0.7 cycles per degree; central cones
  7.5 micrometres wide, one cell deep.
- 2 weeks (human, corneal reflection; electro-oculography): gaze settles on one prominent feature
  or ignores contours; eye and head directionally coupled.
- 1 month (human): fixates a limited part of an outer contour of a static pattern; slowed and
  misdirected by two competing targets; great difficulty leaving a central stimulus that stays on;
  a face in view about 15 minutes per waking hour, mostly within 2 feet, from a few people.
- 4 to 8 weeks (human, perimetry): measured field smaller than at birth, attributed to a stronger
  hold on the central target ("obligatory" fixation peaks at 1 to 2 months).
- 7 weeks (human): turning to a small moving bar is weakened by static competitors on the other
  side; no anticipation of a briefly hidden moving target.
- 2 months (human): inner features of a pattern scanned; weak cueing effects; anticipation of the
  simplest alternation reported [secondary].
- 1 to 3 months (human): gaze lag behind a moving field falls from 170 to 70 ms.
- 3 months (human): a second target now speeds rather than slows the turn; an odd item is found as
  fast among 8 as alone; gaps between alternating pictures filled with gaze shifts on 48% of trials
  and reaction times faster than for irregular sequences (3 to 3.5 months); return-avoidance at 10
  deg but not 30 deg; second of two saccades aimed by retinal position only; anticipation at an
  occluder begins (about 12 weeks); share of gaze on face regions in video is low and viewers
  disagree.
- 4 months (human): easy release from a central stimulus that stays on; reflexive turn to a cue
  suppressed after training; side predicted from a central cue; speeding at 200 ms and slowing at
  700 ms after a cue; gaze reaches the exit side of an occluder first on 49% of passages (16 to 20
  weeks); 2 minutes of unoccluded viewing raises anticipation to the 6-month level.
- 4 to 6.5 months (human, change detection; hiding): one item retained; the feature of only the
  last-hidden item retained.
- 5 months (human): the eye leads a sinusoidally moving target; anticipation takes changing speed
  into account; reaching while sitting begins (as stated in Franchak et al. 2011).
- 5 to 7 months (human): more looking at a held thing when sitting than when lying.
- 6 months (human): return-avoidance robust, including after covert shifts; adult-type pre-saccadic
  brain potentials still absent; straight paths behind an occluder predicted from the first
  passage, a novel turn after two; events bound to places that then moved; share of gaze on the
  face region in video .22.
- 6 to 7 months (human, double-step saccades): second saccade aimed in body-centred coordinates.
- 7.5 to 8 months (human): colour bound to place across 300 ms; two different items retained from
  a single half-second exposure.
- 8 to 10 months (human, home mealtimes): median of 8 nameable things per head-camera frame; 7
  kinds of thing make up a third of all instances.
- 9 months (human): shape retained for two hidden items, not three; carried infants look at people
  on 45% of frames with people in view; horizontal spread of gaze about 8 deg around the head's
  midline.
- 10 to 14 months (human): up to 3 to 4 items in change detection; exactly 1, 2 or 3 hidden items
  tracked, 4 not; a face in view about 5 minutes per waking hour.
- 12 months (human): pre-saccadic spike potential first seen; shape retained for three hidden
  items; in free play the caregiver's face is looked at under 5% of the time and toys 37.5%.
- 13 months (human): crawlers see only floor on a quarter of steps; walkers see the room.
- 14 months (human): head moved closer and held still during long looks; reach targets fixated
  before 88.5% of reaches.
- 17 to 24 months (human, head camera): one handled thing dominates 30% of frames; 1.4 of about 5
  things in view; names learned when the named thing fills about 6% of the image.
- 15 months (human, anatomy): the central pit looks mature.
- 18 to 20 months (human): still fail to tell 4 hidden items from 1; succeed at 22 to 24 months.
- 3 to 4 years (human): 2 to 3 items retained across a blank; 4-year-olds mostly fail to track 3
  or 4 moving targets.
- 45 months (human, anatomy): rod-free zone and cone width adult; cone packing and outer-segment
  length still half adult.
- 5 to 6.5 years (human): 3 to 4 moving targets tracked by most children at 5; retention about
  half the adult level at 5 in one study, 3 to 4 items at 5 to 7 years in another.
- 6 to 8 years (human): 2 moving targets reliably tracked; no return-avoidance in a manual task
  unless attention is pulled back to centre (5 to 10 years).
- 10 years (human): 3 moving targets [secondary]; retention at the adult 3 to 4 items.
- 11 to 17 years (human): adult time course of return-avoidance in the manual task; 4 moving
  targets by 12 [secondary].
- Adult (human): about 4 tracked (1 at high speed, 8 at low speed, about 2 per half-field); about
  4 items retained; peak cone density about 199,000 per square millimetre falling tenfold within
  1 mm; nearly all fixations in everyday tasks on what the current action needs, about 0.6 s ahead
  of the hand.

---

# Unverified or dropped

## Bibliographic record confirmed, content not confirmed (no number is quoted from these)

- Hood BM, Atkinson J (1993). Disengaging visual attention in the infant and adult. Infant Behav
  Dev 16:405-422. doi:10.1016/0163-6383(93)80001-O. Used only as described by Kulke et al. 2015.
- Hood BM (1993). Inhibition of return produced by covert shifts of visual attention in 6-month-old
  infants. Infant Behav Dev 16:245-254. doi:10.1016/0163-6383(93)80020-9. Title only.
- Butcher PR, Kalverboer AF, Geuze RH (1999). Inhibition of return in very young infants: a
  longitudinal study. Infant Behav Dev 22:303-319. doi:10.1016/s0163-6383(99)00013-2.
- Butcher PR, Kalverboer AF, Geuze RH (2000). Infants' shifts of gaze from a central to a
  peripheral stimulus: a longitudinal study of development between 6 and 26 weeks. Infant Behav Dev
  23:3-21. doi:10.1016/s0163-6383(00)00031-x.
- Matsuzawa M, Shimojo S (1997). Infants' fast saccades in the gap paradigm and development of
  visual attention. Infant Behav Dev 20:449-455. doi:10.1016/s0163-6383(97)90035-7.
- Hunnius S, Geuze RH (2004). Gaze shifting in infancy: a longitudinal study using dynamic faces
  and abstract stimuli. Infant Behav Dev 27:397-416. doi:10.1016/j.infbeh.2004.02.003.
- Valenza et al. (1994) and Simion et al. (1995): see section 7; their abstracts were seen only as
  a search-engine summary of a university repository record that refused direct access.
- Stechler and Latz (1966), Aslin and Salapatek (1975), Posner et al. (1985), Sapir et al. (1999),
  Canfield and Haith (1991), Trick et al. (2005): used only as described by the later papers named
  beside each reference.
- Salapatek P, Kessen W (1966). Visual scanning of triangles by the human newborn. J Exp Child
  Psychol 3:155-167. doi:10.1016/0022-0965(66)90090-7. PubMed has no abstract; not used.
- Kessen W, Salapatek P, Haith M (1972). The visual response of the human newborn to linear
  contour. J Exp Child Psychol 13:9-20. doi:10.1016/0022-0965(72)90003-3. No abstract; not used.
- Harris P, MacFarlane A (1974). The growth of the effective visual field from birth to seven
  weeks. J Exp Child Psychol 18:340-348. doi:10.1016/0022-0965(74)90113-1; and Macfarlane A,
  Harris P, Barnes I (1976). Central and peripheral vision in early infancy. J Exp Child Psychol
  21:532-538. doi:10.1016/0022-0965(76)90080-1. No abstracts; not used. These are the classic
  sources for the size of the newborn's effective field with and without a central stimulus.
- Wentworth N, Haith MM (1992). Event-specific expectations of 2- and 3-month-old infants. Dev
  Psychol 28:842-850. doi:10.1037/0012-1649.28.5.842. Not read.
- Rochat P (1989). Object manipulation and exploration in 2- to 5-month-old infants. Dev Psychol
  25:871-884. doi:10.1037/0012-1649.25.6.871. Not read; it would date when held things are first
  brought before the eyes.
- von Hofsten C (1982). Eye-hand coordination in the newborn. Dev Psychol 18:450-461. Not found in
  PubMed or Crossref during this search.
- Needham A, Barrett T, Peterman K (2002). A pick-me-up for infants' exploratory skills. Infant
  Behav Dev 25:279-295. doi:10.1016/s0163-6383(02)00097-8. Not read; a replication dispute is
  remembered but was not checked, so it is left out.
- Dannemiller JL (2005), "Motion popout in selective visual orienting at 4.5 but not at 2 months
  in human infants", Infancy: not found in PubMed under that title; not used.
- Smith LB, Yu C, Yoshida H, Fausey CM (2015). Contributions of head-mounted cameras to studying
  the visual environments of infants and young children. J Cogn Dev 16:407-419.
  doi:10.1080/15248372.2014.933430. Review; not read.
- Dobson V, Teller DY (1978), Mohn and van Hof-van Duin (1986), Volkmann and Dobson (1976), Lewis,
  Maurer and Kay (1978), Slater and Findlay (1975): no abstracts obtainable; not used.
- Yoshida and Smith (2008) and Clerkin et al. (2017): the PubMed Central API withheld the text;
  the article pages were downloaded instead and the quoted numbers checked against that text.

## Excluded as computational models, machine learning or computer vision (rule 2)

- Banks MS, Bennett PJ (1988), J Opt Soc Am A 5:2059-2079, and Candy TR, Crowell JA, Banks MS
  (1998), Vision Res 38:3857-3870: ideal-observer analyses of newborn acuity. Not used.
- The saliency-map analyses inside Frank et al. (2009), Franchak et al. (2016), Kretch and Adolph
  (2015), Kwon et al. (2016), Amso et al. (2014), Anderson et al. (2022), van Renswoude et al.
  (2019, Infancy 24:693-717) and Helo et al. (2014, Vision Res 103:83-91). The first six papers'
  human data are used; the last two were dropped because their main result is the model fit.
- Einhauser W, Spain M, Perona P (2008), J Vis 8(14):18, and Henderson JM, Hayes TR (2017), Nat
  Hum Behav 1:743-747: results are comparisons against a saliency model. Not used.
- Tatler BW, Hayhoe MM, Land MF, Ballard DH (2011), J Vis 11(5):5: a review organised around what
  saliency models fail to explain and proposing reward-based models. Not used; the human studies it
  rests on (Land, Hayhoe) are cited directly.
- Ross-Sheehy S, Schneegans S, Spencer JP (2015), Infancy 20:467-506: infant cueing data fitted
  with a dynamic neural field model. Not used.
- The "FINST" indexing model in Pylyshyn and Storm (1988) and in Trick and Pylyshyn (1994, Psychol
  Rev 101:80-102); the variable-criterion model in Canfield et al. (1997); the reinforcement-
  learning framing in Jovancevic-Misic and Hayhoe (2009). Only the experiments are used.
- Head-camera papers whose contribution is training or testing a learning system on infant video
  (for example the conference papers by Bambach, Crandall, Smith and Yu) were not searched for or
  used. Borjon et al. (2018, J Vis Exp, doi:10.3791/58445) is a recording protocol and was not
  used. Sullivan et al. (2021, Open Mind 5:20-29, doi:10.1162/opmi_a_00039) describes a public
  head-camera video corpus from three children aged 6 to 32 months; it reports no finding and is
  noted only as a data source.
- Long et al. (2022, two papers): human recordings measured with an automatic pose detector. Listed
  in section 22 as corroboration only; drop them if the rule is read strictly.

## Services that could not be used

OpenAlex and Semantic Scholar returned "too many requests" for every query; Europe PMC did not
respond; Elsevier, APA and the University of Padova repository refused automated access.
