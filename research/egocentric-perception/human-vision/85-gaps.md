# What the first eight notes left out: other senses, the body, time, constancy, self-calibration and natural experiments

Date of this survey: 2026-12-15.

## Why this note exists

A learner is being designed that builds concepts from perceptual features with as little built in as
possible. Its perception is about to change from a fixed overhead map to a view that moves with the
agent (a camera, a depth sensor and a ring lidar on a small walking robot). Eight earlier notes in
this folder ask what the human visual system starts with: newborn vision (10), the first-year
timetable for depth, motion and segmentation (20), body-centred and world-centred spatial coding
(30), deprivation and controlled rearing (40), wiring before the eyes open (50), telling self-caused
image change from change in the world (60), orienting and attention (70) and mid-level segmentation
(80).

This note is the completeness check on those eight. It asks what a designer who must choose the
smallest set of built-in mechanisms would still be missing, and fills each real gap to the same
standard. The gaps found were:

1. Evidence from a second sense that has the same problem as an eye on a moving, growing body:
   locating a sound with two ears.
2. How an infant finds out which sensory changes it controls.
3. What is known about the body from touch and from movement before and outside vision.
4. Time: how fast the system can tell two moments apart, what counts as "at the same time", and how
   its own delays are handled.
5. Lightness and colour constancy, and gain control.
6. How the optics and the alignment of the two eyes are kept calibrated as the head grows.
7. Species that are born more mature than humans, and infants born early, used as natural
   experiments on "experience or age".
8. Published results that cut against a status given in the earlier notes.

Topics the earlier notes already cover are not repeated here. In particular the newborn turn of the
eyes toward a sound, prism adaptation of reaching, the owl whose sound localisation follows displaced
vision, the infant who detects that a display follows its own leg movements at 5 months, limb twitches
in sleeping newborn rats, face-like patterns shown to fetuses, and the onset of binocular function in
preterm infants are all in notes 10, 40, 50 and 60 and are only referred to.

## Constraint honoured

1. Only empirical studies of humans (fetuses, newborns, infants, children, adults, patients, blind
   and sight-restored people) and of animal nervous systems and animal behaviour are used.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is used. Where a paper contains both an experiment and a model or a theoretical framework,
   only the experiment is reported and the entry says "model excluded". Two secondary descriptions
   that turned up only in modelling papers were discarded (see the last section).
3. Accounts are bottom-up. Where a source is framed around innate kinds ("animacy", "face area",
   "sense of self"), only the measured result is reported, at the level of features, and the entry
   says "Top-down framing in the source: yes".

## Verification method

Every paper was looked up on 2026-12-15 through the PubMed E-utilities API, with Crossref and PubMed
Central full text as fallbacks. Labels:

- [abstract]: the authors' abstract was read.
- [fulltext excerpt]: passages of the open full text in PubMed Central were read as well.
- [secondary]: the paper exists in the index but has no abstract there; its result is confirmed only
  through the abstract or full text of another, named paper.
- [unverified]: exists in the index; the result stated rests on memory. Used only in the last
  section.

Statuses: "before experience" (present at birth or before the relevant experience), "needs early
experience" (ordinary experience in an early period is required to form or keep it), "learned",
"continuously calibrated" (adjusted throughout life), "contested", "unknown".

## Six-sentence answer for this angle

1. What is in place before the relevant experience is small and general: an ordered map for each
   sense (the body surface is mapped in cortex in infants born early and scanned at 32 to 36
   weeks of gestational age), reflex gain control
   (the pupil light reflex appears between 30 and 35 weeks), coding of lightness as a local ratio
   (4-month-olds, and newly sighted children on their first tests), a coarse turn toward a sound,
   habituation (fetuses at 30 weeks), and a rule that strengthens whichever own action is followed by
   a sensory change (newborn humans, 1-day-old rats).
2. The calibration of every sensor to the body is not built in and never finishes: eye length is
   steered by image blur, eye alignment by whether the two images agree, sound direction by the
   values the growing head actually produces, and adults re-learn each of these in minutes to weeks.
3. "What I control" is learned in minutes from contingency alone, first as whole-body activity (2
   months) and only later as one specific limb (3 to 4 months), and whether a 3-month-old predicts
   the outcome or merely repeats what worked is disputed.
4. Time has a fast early part and a slow part that takes years: flicker is detected at near-adult
   rates by 2 months, but successive states can be told apart only at about 1 per second at 15
   months, the window for calling a sight and a sound simultaneous is 4 to 5 times wider in infants
   than in adults and narrows into adolescence, and the point of simultaneity shifts within minutes
   in adults.
5. Natural experiments say that maps follow age since conception while control follows experience
   (infants born early are no faster at map maturation but are faster at releasing gaze and at
   following gaze), and that a preference seen "at hatching" can depend on what the embryo heard
   from itself.
6. Three results cut against statuses in the earlier notes: dark-hatched chicks match a felt surface
   to a seen one at first sight (newly sighted humans do not), regions of higher visual cortex that
   respond selectively to one class of input are found in people blind from birth (face-deprived
   monkeys lack them), and blind-reared owls keep a sound map that is correct on average, so vision
   sharpens that map more than it creates it.

---

# Findings

Each entry gives what was done, what was found, the status, any dispute, what it bears on in an
egocentric perception stage, and the references.

## A. A second sense with the same problem: locating a sound with two ears on a growing head

The ear has no map of space at the receptor. Direction must be computed from the difference in
arrival time and level between the two ears and from the filtering of the outer ear, and all three
change as the head grows. This is the same problem as a camera, a depth sensor and a lidar whose
mounting geometry is not known in advance, so it is a direct test of how much registration is built
in.

### 1. A slow turn toward a sound is present at birth, fades at 1 to 3 months and returns at 4 to 5 months

- What was done. 21 human newborns, held by an experimenter and kept alert, heard a continuous
  sound 90 degrees to one side (Muir and Field 1979). The same response was filmed monthly to 3 months (Field et al. 1980) and
  cross-sectionally with a rattle in 104 infants from 3 days to 7 months, with a second test in
  which the same sound came from two loudspeakers 5 ms apart, which adults hear as one sound at the leading speaker
  (Muir, Clifton and Clarkson 1989).
- What was found. Most newborns turned the head toward the sound, slowly (median 2.5 s to start, 5.5
  s to finish). The turn was reliable at birth and at 1 month, dropped at 2 months and came back by 3
  to 5 months. Newborns did not respond to the two-speaker version; correct responses to it began at
  the age when the turn returned.
- Status: before experience for the coarse left-or-right turn. The later, faster response that also
  handles two sources is a different mechanism that appears at 4 to 5 months; whether it needs
  experience is unknown.
- Dispute. The authors read the dip as a hand-over from a subcortical to a cortical pathway; the data
  do not exclude a simple loss of interest.
- Bears on: an innate orienting reflex can be coarse (side only) and need not share the map that
  later perception uses. The same two-stage picture as for gaze in note 70.
- References.
  - Muir D, Field J (1979). Newborn infants orient to sounds. Child Dev 50(2):431-6. PMID 487883.
    [abstract]
  - Field J, Muir D, Pilon R, Sinclair M, Dodwell P (1980). Infants' orientation to lateral sounds
    from birth to three months. Child Dev 51(1):295-8. PMID 7363744. [abstract]
  - Muir DW, Clifton RK, Clarkson MG (1989). The development of a human auditory localization
    response: a U-shaped function. Can J Psychol 43(2):199-216. PMID 2486495.
    doi:10.1037/h0084220 [abstract]

### 2. The cue values that mean "30 degrees left" change as the head grows, and precision keeps improving for years

- What was done. Head and outer-ear dimensions and the resulting acoustic cues were measured from
  birth to adulthood in cats (from 1.3 weeks) and guinea pigs (a species born with open ears and
  working hearing). Human head circumference and distance between the ears were charted across
  infancy (Clifton et al. 1988). Human infants of 16, 20 and 28 weeks were tested for the smallest
  detectable difference in arrival time between the ears, and infants of 6, 12 and 18 months and
  children of 18 months and 5 years for the smallest detectable change in the direction of a sound.
- What was found. In the guinea pig the head grew by 87 percent and the outer ear by 48 percent,
  reaching adult size at about 8 weeks; the largest level difference between the ears doubled, from
  about 15 dB at birth to about 30 dB in adults, and the spectral notches moved from about 17 kHz to
  about 12 kHz. In the cat the arrival-time and level cues kept changing until 16 to 22 weeks, when
  head and ear growth stopped. Human infants at 16 to 28 weeks already detected arrival-time
  differences of 50 to 75 microseconds with no change across that age range, although their
  precision in locating a real sound source was still improving; the authors conclude that
  sensitivity to the raw cue is not the limit and that what develops is combining the cues and
  calibrating their changing values. Precision improved from 6 to 18 months and again from 18 months
  to 5 years to adulthood.
- Status: continuously calibrated through the growth period. The raw cue detectors are early; the
  mapping from cue value to direction cannot be fixed in advance because its correct values change.
- Dispute. None about the measurements. That infants recalibrate (as opposed to simply improving) is
  an inference from the acoustics; no human infant experiment has altered the cues.
- Bears on: sensor registration. Location relative to the agent should be computed through a mapping
  that is adjusted from experience, since the correct mapping depends on body geometry.
- References.
  - Tollin DJ, Koka K (2009). Postnatal development of sound pressure transformations by the head
    and pinnae of the cat: binaural characteristics. J Acoust Soc Am 126(6):3125-36.
    PMID 20000926. doi:10.1121/1.3257234 [abstract]
  - Anbuhl KL, Benichoux V, Greene NT, Brown AD, Tollin DJ (2017). Development of the head, pinnae,
    and acoustical cues to sound location in a precocial species, the guinea pig (Cavia porcellus).
    Hear Res 356:35-50. PMID 29128159. doi:10.1016/j.heares.2017.10.015 [abstract]
  - Ashmead DH, Davis DL, Whalen T, Odom RD (1991). Sound localization and sensitivity to
    interaural time differences in human infants. Child Dev 62(6):1211-26. PMID 1786711. [abstract]
  - Morrongiello BA, Rocca PT (1990). Infants' localization of sounds within hemifields: estimates
    of minimum audible angle. Child Dev 61(4):1258-70. PMID 2209194. [abstract]
  - Litovsky RY (1997). Developmental changes in the precedence effect: estimates of minimum audible
    angle. J Acoust Soc Am 102(3):1739-45. PMID 9301051. doi:10.1121/1.420106 [abstract]
  - Clifton RK, Gwiazda J, Bauer JA, Clarkson MG, Held RM (1988). Growth in head size during
    infancy: implications for sound localization. Dev Psychol 24(4):477-483.
    doi:10.1037/0012-1649.24.4.477 [secondary: no abstract in any index; cited for the growth of
    head size and ear separation in infancy in Ashmead et al. 1991 and in the full text of King,
    Bajo and Bizley 2007, PMC7116512]

### 3. A map of sound direction forms without vision but needs localisable sounds in a short window; vision then sharpens and aligns it

- What was done. Guinea pigs were reared from birth in white noise coming from all directions, or
  put into it for limited periods. Ferrets had both eyelids closed from before natural eye opening
  until adulthood. Nine barn owls were raised with the eyelids closed and one was born without eyes.
  Single units were then mapped in the midbrain (superior colliculus or optic tectum), and the owls'
  head turns to sounds were measured.
- What was found. Noise-reared guinea pigs formed no map of sound direction at all: receptive fields
  were large and unordered, although thresholds, frequency tuning and the frequency map were normal.
  Noise confined to days 26 to 30 after birth was enough to prevent the map; normal rearing to day 30
  protected it. Lid-sutured ferrets still had normally oriented maps of both azimuth and elevation
  with normal spatial tuning of single units, but with abnormal layout, more units with two
  preferred directions, and poor alignment with the visual map above. Blind-reared owls localised
  less precisely, especially in elevation, but with no systematic bias ("on average properly
  calibrated"); in the tectum the elevation map was stretched in five of seven birds and partly
  upside down in two.
- Status: needs early experience of the sense itself (localisable sounds, in a window of a few
  days in the guinea pig). Vision is not needed for a crude, correctly oriented map; it is needed
  for precision and for registration with the visual map.
- Dispute. Note 40 reports the owl result that sound localisation follows displaced vision and
  summarises vision as "the reference that tunes the other sense". The blind-rearing results limit
  that: without vision the map is noisier and mis-registered, not absent and not biased.
- Bears on: registration between sensors. Each sensor can form its own ordered map from its own
  input statistics; a second sensor is needed to align two maps, not to create either.
- References.
  - Withington-Wray DJ, Binns KE, Dhanjal SS, Brickley SG, Keating MJ (1990). The maturation of the
    superior collicular map of auditory space in the guinea pig is disrupted by developmental
    auditory deprivation. Eur J Neurosci 2(8):693-703. PMID 12106287.
    doi:10.1111/j.1460-9568.1990.tb00459.x [abstract]
  - King AJ, Carlile S (1993). Changes induced in the representation of auditory space in the
    superior colliculus by rearing ferrets with binocular eyelid suture. Exp Brain Res
    94(3):444-55. PMID 8359258. doi:10.1007/BF00230202 [abstract]
  - Knudsen EI, Esterly SD, du Lac S (1991). Stretched and upside-down maps of auditory space in
    the optic tectum of blind-reared owls; acoustic basis and behavioral correlates. J Neurosci
    11(6):1727-47. PMID 2045884. doi:10.1523/JNEUROSCI.11-06-01727.1991 [abstract]

### 4. Reared with one ear plugged, animals learn the abnormal cue values, by two separate routes, and keep both calibrations

- What was done. Barn owls were raised with one ear plugged and the plug was removed at different
  ages. Ferrets were raised with one ear plugged from the onset of hearing, with brief periods of
  normal hearing, and tested with narrow-band and broad-band sounds; single units were recorded in
  primary auditory cortex. Rats had one ear reversibly closed as infants, juveniles or adults.
- What was found. When the plug came out the owls made large systematic errors, which shows that
  they had adjusted to the plugged cues, and they recovered at a rate that fell with age; recovery
  stopped at 38 to 42 weeks. Owls
  that had had a short period of normal hearing early recovered quickly even when unplugged after
  that age. Plug-reared ferrets localised far better with the plug than normally reared ferrets
  given a plug. They did it in two ways: for broad-band sounds they relied more on the outer-ear
  spectral cue of the open ear, which the plug had not changed (re-weighting), and for narrow-band
  sounds, where that cue cannot be used, the level difference preferred by cortical units had
  itself shifted toward the open ear, by a median of 10 dB in one hemisphere and 20 dB in the
  other (re-mapping). The re-weighting vanished as soon as normal hearing was
  restored and returned with the plug, so two calibrations were held at once and selected by
  context. In rats, closing one ear distorted binaural tuning in cortex only when done in early
  critical periods.
- Status: needs early experience for the binaural tuning (a critical period); learned for the
  mapping from cue to direction; two mappings can coexist.
- Dispute. Owls were long thought to adapt only by re-mapping and mammals only by re-weighting; the
  2015 ferret study shows both in one species.
- Bears on: learned transforms conditioned on context. A changed sensor is handled either by
  shifting weight to an unchanged channel or by re-learning the changed channel, and the old
  mapping is kept, indexed by context.
- References.
  - Knudsen EI, Knudsen PF, Esterly SD (1984). A critical period for the recovery of sound
    localization accuracy following monaural occlusion in the barn owl. J Neurosci 4(4):1012-20.
    PMID 6716128. doi:10.1523/JNEUROSCI.04-04-01012.1984 [abstract]
  - Keating P, Dahmen JC, King AJ (2013). Context-specific reweighting of auditory spatial cues
    following altered experience during development. Curr Biol 23(14):1291-9. PMID 23810532.
    doi:10.1016/j.cub.2013.05.045 [abstract]
  - Keating P, Dahmen JC, King AJ (2015). Complementary adaptive processes contribute to the
    developmental plasticity of spatial hearing. Nat Neurosci 18(2):185-7. PMID 25581359.
    doi:10.1038/nn.3914 [abstract; fulltext excerpt, PMC4338598]
  - Popescu MV, Polley DB (2010). Monaural deprivation disrupts development of binaural
    selectivity in auditory midbrain and cortex. Neuron 65(5):718-31. PMID 20223206.
    doi:10.1016/j.neuron.2010.02.019 [abstract]

### 5. Adults re-learn sound direction in minutes to weeks, and the old mapping survives

- What was done. Adult humans wore moulds that changed the shape of both outer ears, or of one, for
  weeks. Adult humans and adult ferrets wore a plug in one ear for days. Adult humans wore lenses
  that shrank the visual scene to half size for 2 to 3 days. Adult humans and two macaques were
  exposed for 20 to 60 minutes to a light and a sound that came on together but 8 degrees apart.
- What was found. With new outer ears, elevation was at first almost unlocatable and returned to
  normal over several weeks; when the moulds came out, localisation with the person's own ears was
  immediately normal, so the new mapping had been added, not written over the old one. With one ear
  plugged, humans and ferrets recovered over about a week, but only with regular practice at
  localising (all trials on one day gave no gain), and ferrets recovered without vision and without
  error feedback. Half-size vision compressed sound localisation within the part of space covered
  by the lenses. After 20 to 30 minutes of a displaced light, sounds alone were heard shifted by
  about the same angle, for tens of minutes, in humans and in macaques.
- Status: continuously calibrated.
- Dispute. Whether a teacher signal is needed: vision teaches in the lens and displaced-light
  studies, but ferrets re-learned a plugged ear with neither vision nor reward for accuracy.
- Bears on: learned transforms and registration. A mapping can be re-learned from use alone, several
  mappings can be stored, and a second sensor that disagrees pulls the first within minutes.
- References.
  - Hofman PM, Van Riswick JG, Van Opstal AJ (1998). Relearning sound localization with new ears.
    Nat Neurosci 1(5):417-21. PMID 10196533. doi:10.1038/1633 [abstract]
  - Van Wanrooij MM, Van Opstal AJ (2005). Relearning sound localization with a new ear. J Neurosci
    25(22):5413-24. PMID 15930391. doi:10.1523/JNEUROSCI.0850-05.2005 [abstract]
  - Kumpik DP, Kacelnik O, King AJ (2010). Adaptive reweighting of auditory localization cues in
    response to chronic unilateral earplugging in humans. J Neurosci 30(14):4883-94.
    PMID 20371808. doi:10.1523/JNEUROSCI.5488-09.2010 [abstract]
  - Kacelnik O, Nodal FR, Parsons CH, King AJ (2006). Training-induced plasticity of auditory
    localization in adult mammals. PLoS Biol 4(4):e71. PMID 16509769.
    doi:10.1371/journal.pbio.0040071 [abstract]
  - Zwiers MP, Van Opstal AJ, Paige GD (2003). Plasticity in human sound localization induced by
    compressed spatial vision. Nat Neurosci 6(2):175-81. PMID 12524547. doi:10.1038/nn999
    [abstract; the paper's recruitment model excluded]
  - Recanzone GH (1998). Rapidly induced auditory plasticity: the ventriloquism aftereffect. Proc
    Natl Acad Sci U S A 95(3):869-75. PMID 9448253. doi:10.1073/pnas.95.3.869 [abstract]
  - Woods TM, Recanzone GH (2004). Visually induced plasticity of auditory spatial perception in
    macaques. Curr Biol 14(17):1559-64. PMID 15341742. doi:10.1016/j.cub.2004.08.059 [abstract]

### 6. People blind from birth: better at some sound-location tasks, much worse at others

- What was done. Early-blind and sighted adults pointed to single sounds in the horizontal plane
  with two ears or one (Lessard et al. 1998); located sounds in azimuth and elevation in background
  noise (Zwiers et al. 2001); or judged whether the middle of three successive sounds was nearer
  the first or the third (Gori et al. 2014).
- What was found. Totally blind people located single sounds as well as or better than sighted
  people and, unlike them, could do it with one ear. In noise, azimuth was the same in both groups
  but elevation failed much earlier in the blind. On the three-sound task congenitally blind
  thresholds were on average 4.2 times those of sighted people and half the group were at chance,
  while simple localisation and the same judgment made in time were normal.
- Status: contested as a whole; resolved by task. Direction from the two-ear difference cues
  calibrates without vision; elevation from outer-ear cues and the metric relation between several
  locations appear to need vision.
- Dispute. As stated; the three papers are usually cited against each other.
- Bears on: relation channels (the distance between two tracked groups). A single location relative
  to the body can be had from one sense alone; a metric relation between locations seems to need a
  sense that lays several locations out at once.
- References.
  - Lessard N, Pare M, Lepore F, Lassonde M (1998). Early-blind human subjects localize sound
    sources better than sighted subjects. Nature 395(6699):278-80. PMID 9751055.
    doi:10.1038/26228 [abstract]
  - Zwiers MP, Van Opstal AJ, Cruysberg JR (2001). A spatial hearing deficit in early-blind humans.
    J Neurosci 21(9):RC142. PMID 11312316. doi:10.1523/JNEUROSCI.21-09-j0002.2001 [abstract]
  - Gori M, Sandini G, Martinoli C, Burr DC (2014). Impairment of auditory spatial localization in
    congenitally blind human subjects. Brain 137(Pt 1):288-93. PMID 24271326.
    doi:10.1093/brain/awt311 [abstract]

## B. Finding out what one controls

Note 60 reports one study of this kind (5-month-olds look longer at a video of legs that does not
follow their own). The wider literature below shows that the underlying rule is present at birth
and is not specific to vision.

### 7. From the first day an action that is followed by a sensory change is produced more often

- What was done. Human newborns sucked on a non-nutritive nipple; one pattern of sucking turned on
  a recording of the mother's voice, another pattern turned on another woman's voice. One-day-old
  rat pups could push the snout up into either of two paddles that differed in odour and position;
  one delivered a small infusion of milk.
- What was found. The newborns "learned how to produce the mother's voice and produced it more
  often". The rat pups learned to probe the paddle that gave milk.
- Status: before experience for the rule (strengthen the action that was followed by the change);
  what is learned with it is acquired within one session.
- Dispute. None on the result. The human study is framed as bonding, which is not used here.
- Bears on: the copy of the action that joins the context, and learned transforms. A learner that
  records "action just taken" beside "channel changed" has the whole of this mechanism; nothing
  specific to a sense or an effector needs to be built in.
- References.
  - DeCasper AJ, Fifer WP (1980). Of human bonding: newborns prefer their mothers' voices. Science
    208(4448):1174-6. PMID 7375928. doi:10.1126/science.7375928 [abstract]
  - Johanson IB, Hall WG (1979). Appetitive learning in 1-day-old rat pups. Science
    205(4404):419-21. PMID 451612. doi:10.1126/science.451612 [abstract]

### 8. At 2 to 4 months a seen change that follows a limb movement is learned in minutes, first as whole-body activity and later as one limb

- What was done. An overhead mobile was tied by a ribbon to one ankle or one wrist of infants of 2
  to 4 months so that it moved in proportion to their movement; control infants saw the same
  motion not tied to their own. Other 3-month-olds had to hold a knee past a set angle to move the
  mobile. Infants of 5 to 12 weeks sucked on a dummy that brought a silent film into focus, or in
  another condition blurred it. Infants of 4, 6 and 8 months had a display on a screen tied to the
  activity of one arm.
- What was found. Kick rate rose to two or three times baseline within the first minutes when the
  mobile was contingent (the absence of a rise in the non-contingent controls is as remembered
  from the 1969 paper, which has no abstract). Three-month-olds had forgotten after about 8 days,
  but showed no forgetting at 2 or 4 weeks if shown the moving mobile briefly the day before the
  test. With the wrist
  tether, 2-month-olds increased movement of all four limbs, 3-month-olds of both arms, and
  4-month-olds of the tethered arm alone. Three-month-olds discovered the specific knee angle, by
  kicking more or by holding a posture. Sucking rose when it cleared the picture but did not fall
  when it blurred the picture: the infants could add an action to get a result but not withhold
  one. Between 4 and 8 months arm-specific responding was present with no further age trend.
  Infants born before 33 weeks kicked both legs equally and showed no leg-specific change.
- Status: learned. The order is general to specific: "some movement of mine does this" comes before
  "this limb does this".
- Dispute. Whether the 2-month-old's whole-body increase is learning about control or general
  arousal by a moving display; the non-contingent control groups argue against arousal alone.
- Bears on: conditioning transforms on the action. Credit is first assigned to activity as a whole
  and is then narrowed to the effector whose activity best predicts the change. Withholding is
  harder than adding.
- References.
  - Rovee CK, Rovee DT (1969). Conjugate reinforcement of infant exploratory behavior. J Exp Child
    Psychol 8(1):33-9. PMID 5804591. doi:10.1016/0022-0965(69)90025-3 [secondary: no abstract;
    result as described in the full text of Sen and Gredeback 2021, Front Syst Neurosci,
    PMC7956955]
  - Rovee-Collier CK, Sullivan MW, Enright M, Lucas D, Fagen JW (1980). Reactivation of infant
    memory. Science 208(4448):1159-61. PMID 7375924. doi:10.1126/science.7375924 [abstract]
  - Watanabe H, Taga G (2006). General to specific development of movement patterns and memory for
    contingency between actions and events in young infants. Infant Behav Dev 29(3):402-22.
    PMID 17138294. doi:10.1016/j.infbeh.2006.02.001 [abstract]
  - Angulo-Kinzler RM, Ulrich B, Thelen E (2002). Three-month-old infants can select specific leg
    motor solutions. Motor Control 6(1):52-68. PMID 11842270. doi:10.1123/mcj.6.1.52 [abstract]
  - Kalnins IV, Bruner JS (1973). The coordination of visual observation and instrumental behavior
    in early infancy. Perception 2(3):307-14. PMID 4794126. doi:10.1068/p020307 [abstract, read in
    the publisher record]
  - Jacquey L, Popescu ST, Vergne J, Fagard J, Esseily R, O'Regan K (2020). Development of body
    knowledge as measured by arm differentiation in infants: from global to local? Br J Dev Psychol
    38(1):108-124. PMID 31705684. doi:10.1111/bjdp.12309 [abstract]
  - Heathcock JC, Bhat AN, Lobo MA, Galloway JC (2005). The relative kicking frequency of infants
    born full-term and preterm during learning and short-term and long-term memory periods of the
    mobile paradigm. Phys Ther 85(1):8-18. PMID 15623358. [abstract]

### 9. When the contingency is switched off: a burst of the action in most infants, a neural mismatch response in only some

- What was done. Infants of 2 to 8 months learned to pull a ribbon to turn on a picture and a
  sound, and the link was then cut (Lewis et al. 1990). Infants of 3 to 4.5 months moved a limb to
  produce a sight and a sound while EEG was recorded, and the link was then cut (Zaadnoordijk et
  al. 2020). Limb and mobile motion of 3- to 4-month-olds were recorded continuously (Sloan et al.
  2023).
- What was found. When the outcome stopped, pulling increased and facial expression changed. Only a
  subgroup of the 3- to 4.5-month-olds showed an EEG mismatch response when the expected effect
  failed to appear, and that subgroup showed the stronger, limb-specific burst of movement; the
  authors conclude that prediction of the outcome "is only beginning to emerge at this age". In
  the continuous recordings the coupling between infant and mobile could appear abruptly, not
  gradually, and periods of stillness were part of it.
- Status: contested. That the action is strengthened is not in doubt (entry 8). Whether a
  3-month-old holds a prediction of the outcome, which is what a learned transform is, is shown in
  some infants and not others.
- Dispute. Zaadnoordijk and colleagues argue that increased responding alone, the classic measure,
  does not show prediction. Sloan and colleagues interpret the abrupt onset through a dynamical
  framework (framework excluded here).
- Bears on: the difference between repeating what worked and predicting the next-tick change. The
  infant data say the first precedes the second by weeks.
- References.
  - Lewis M, Alessandri SM, Sullivan MW (1990). Violation of expectancy, loss of control, and anger
    expressions in young infants. Dev Psychol 26(5):745-751. doi:10.1037/0012-1649.26.5.745
    [secondary: no abstract in any index; described by the same group in the full text of Lewis,
    Sullivan and Kim 2015, Dev Psychol, PMC4602370]
  - Zaadnoordijk L, Meyer M, Zaharieva M, Kemalasari F, van Pelt S, Hunnius S (2020). From movement
    to action: an EEG study into the emerging sense of agency in early infancy. Dev Cogn Neurosci
    42:100760. PMID 32072933. doi:10.1016/j.dcn.2020.100760 [abstract]
  - Sloan AT, Jones NA, Kelso JAS (2023). Meaning from movement and stillness: signatures of
    coordination dynamics reveal infant agency. Proc Natl Acad Sci U S A 120(39):e2306732120.
    PMID 37722059. doi:10.1073/pnas.2306732120 [abstract; framework excluded]

## C. The body before and outside vision

### 10. An ordered map of the body surface exists in cortex before term, and the body's own movements drive it

- What was done. 35 healthy preterm infants of 32 to 36 weeks after the last menstrual period had
  wrists, ankles and mouth stimulated during functional imaging. EEG was recorded with movement
  monitoring in preterm infants of 29 to 31 weeks. Connectivity between limb regions was measured
  in 400 preterm and term infants of 32 to 45 weeks. Somatosensory cortex was recorded in newborn
  rats. Evoked potentials to touch of hands and feet were recorded at 7 months.
- What was found. Wrist, ankle and mouth each activated a distinct place in the adult arrangement.
  At 29 to 31 weeks a spontaneous hand or foot movement was followed by a burst of fast
  oscillation over the matching part of cortex, and touching the hand or foot evoked the same
  burst. In newborn rats local bursts were triggered, place for place, by spontaneous muscle
  twitches. The connectivity between limb regions matured with age since conception "more than age
  of birth", that is, earlier exposure to the world outside the womb did not speed it.
- Status: before experience for the layout of the map (and before any visual experience). The
  activity that refines it is self-generated movement, before birth.
- Dispute. None on the layout. That the movement-driven bursts are needed to refine the map is the
  authors' proposal; no human experiment removes them.
- Bears on: an ordered map per sensor can be assumed as a starting structure; note 50 reaches the
  same conclusion for the retina. The teaching signal for the body map is the system's own
  movement.
- References.
  - Dall'Orso S, Steinweg J, Allievi AG, Edwards AD, Burdet E, Arichi T (2018). Somatotopic mapping
    of the developing sensorimotor cortex in the preterm human brain. Cereb Cortex
    28(7):2507-2515. PMID 29901788. doi:10.1093/cercor/bhy050 [abstract]
  - Milh M, Kaminska A, Huon C, Lapillonne A, Ben-Ari Y, Khazipov R (2007). Rapid cortical
    oscillations and early motor activity in premature human neonate. Cereb Cortex 17(7):1582-94.
    PMID 16950867. doi:10.1093/cercor/bhl069 [abstract]
  - Khazipov R, Sirota A, Leinekugel X, Holmes GL, Ben-Ari Y, Buzsaki G (2004). Early motor activity
    drives spindle bursts in the developing somatosensory cortex. Nature 432(7018):758-61.
    PMID 15592414. doi:10.1038/nature03132 [abstract]
  - Dall'Orso S, Arichi T, Fitzgibbon SP, Edwards AD, Burdet E, Muceli S (2022). Development of
    functional organization within the sensorimotor network across the perinatal period. Hum Brain
    Mapp 43(7):2249-2261. PMID 35088920. doi:10.1002/hbm.25785 [abstract]
  - Saby JN, Meltzoff AN, Marshall PJ (2015). Neural body maps in human infants: somatotopic
    responses to tactile stimulation in 7-month-olds. Neuroimage 118:74-8. PMID 26070263.
    doi:10.1016/j.neuroimage.2015.05.097 [abstract]

### 11. Before birth, movements of the hand to the face become shaped by their target, and the mouth comes to open before the hand arrives

- What was done. Eight fetuses were filmed by ultrasound at 14, 18 and 22 weeks and the paths of
  hand movements to the mouth and to the eye were measured. Fifteen fetuses were filmed at 24, 28,
  32 and 36 weeks and the order of mouth opening and hand contact was scored.
- What was found. By 22 weeks the speed profile of a hand movement depended on where it was going
  (mouth or eye). The share of mouth openings that came before the touch rose by about 8 percent
  per week from 24 to 36 weeks, and the share that came after it fell by about 3 percent per week.
- Status: learned, before birth and without vision. A prediction of the sensory result of one's own
  movement is acquired from self-generated experience alone.
- Dispute. Maturation of the motor pathway could produce the same trend; the studies cannot
  separate it from practice. The word "intentional" in the first paper is interpretation.
- Bears on: learned transforms conditioned on own action do not need vision or an external world;
  the body's own movement and touch are enough to start them.
- References.
  - Zoia S, Blason L, D'Ottavio G, Bulgheroni M, Pezzetta E, Scabar A, Castiello U (2007). Evidence
    of early development of action planning in the human foetus: a kinematic study. Exp Brain Res
    176(2):217-26. PMID 16858598. doi:10.1007/s00221-006-0607-3 [abstract]
  - Reissland N, Francis B, Aydin E, Mason J, Schaal B (2014). The development of anticipation in
    the fetus: a longitudinal account of human fetal mouth movements in reaction to and
    anticipation of touch. Dev Psychobiol 56(5):955-63. PMID 24752616. doi:10.1002/dev.21172
    [abstract]

### 12. Touch from one's own hand is treated differently from touch by something else at birth; finding a felt spot on the body takes another year and a half

- What was done. Newborns in the first day were scored for the rooting response (head turn with
  mouth opening) when their own hand touched the cheek and when an experimenter's finger did
  (Rochat and Hespos 1997). Four infants were filmed weekly from 3 weeks to about 2 months, and
  others every two weeks from birth to 6 months, lying awake with nothing to do. 78 infants of 7
  to 21 months had a small vibrating target stuck to the head or arm.
- What was found. Newborns rooted more to the external touch than to their own. In the first two
  months infants made up to 200 contacts with their body or the surface in a 5-minute session,
  across as many as 18 areas. Over 6 months the places touched moved from head and trunk to hips,
  legs and feet, and the contact changed from the back of the hand to the palm to grasping.
  Reaching accurately to the vibrating target improved steadily from 7 to 21 months.
- Status: before experience for discounting self-produced touch (one study, secondary); learned for
  locating a felt point on the body with the hand.
- Dispute. The newborn result is cited widely but its abstract is not in any index and it was read
  only through later descriptions; hand-to-face contact in the womb (entry 11) means that the
  newborn is not inexperienced in this. Top-down framing in the source: yes ("sense of self").
- Bears on: telling self-caused input from other input. The cheapest available signal is the copy
  of the action: a touch that coincides with one's own movement is treated as expected. Note 60
  reports the same gating in newborn rats.
- References.
  - Rochat P, Hespos SJ (1997). Differential rooting response by neonates: evidence for an early
    sense of self. Early Dev Parent 6:105-112. [secondary: no abstract in any index; result as
    described in the full text of Gallagher 2017, Front Psychol, PMC5609435, and in the publisher
    summary]
  - DiMercurio A, Connell JP, Clark M, Corbetta D (2018). A naturalistic observation of spontaneous
    touches to the body and environment in the first 2 months of life. Front Psychol 9:2613.
    PMID 30619012. doi:10.3389/fpsyg.2018.02613 [abstract]
  - Thomas BL, Karl JM, Whishaw IQ (2014). Independent development of the reach and the grasp in
    spontaneous self-touching by human infants in the first 6 months. Front Psychol 5:1526.
    PMID 25620939. doi:10.3389/fpsyg.2014.01526 [abstract]
  - Leed JE, Chinn LK, Lockman JJ (2019). Reaching to the self: the development of infants' ability
    to localize targets on the body. Psychol Sci 30(7):1063-1073. doi:10.1177/0956797619850168
    [abstract, read in the Crossref record]

### 13. A ring of contact sensors in the rat: the map is laid out at birth by the periphery, self-movement drives it within days, active sensing starts at about 12 days

The rat's whiskers are the nearest biological analogue of a ring of short-range distance sensors.

- What was done. Single whiskers of newborn mice were damaged and the cortex examined at 12 to 43
  days. Rats of 3 to 6 days were recorded during sleep. Cortical activity was recorded in newborn
  rats alone, with littermates, or with the whisker nerve cut. 963 high-speed videos of rats from
  day 1 to day 21 were scored.
- What was found. The cortical cluster ("barrel") for a damaged whisker never formed: the
  periphery instructs the map in the first days. Whiskers twitched rapidly in sleep and each twitch
  was followed by a burst in the matching part of thalamus and cortex. Self-produced whisker
  movements and passive touches from littermates drove the cortex about equally, and together gave
  three times the activity of the nerve-cut animal. Before day 11 whiskers moved only with head
  turns; rhythmic two-sided whisking appeared at days 11 to 13 with forward locomotion, and
  adjusting the whisk on contact kept developing to at least day 18.
- Status: before experience for the map layout (set by the sensor array itself, in an early
  window); learned or late-maturing for active control of the sensor.
- Dispute. None on these results.
- Bears on: the lidar ring. An ordered map of a ring of range sensors needs only the neighbour
  relations of the sensors; using it actively (moving to sample) comes later and with locomotion.
- References.
  - Van der Loos H, Woolsey TA (1973). Somatosensory cortex: structural alterations following early
    injury to sense organs. Science 179(4071):395-8. PMID 4682966.
    doi:10.1126/science.179.4071.395 [abstract]
  - Tiriac A, Uitermarkt BD, Fanning AS, Sokoloff G, Blumberg MS (2012). Rapid whisker movements in
    sleeping newborn rats. Curr Biol 22(21):2075-80. PMID 23084988. doi:10.1016/j.cub.2012.09.009
    [abstract]
  - Akhmetshina D, Nasretdinov A, Zakharov A, Valeeva G, Khazipov R (2016). The nature of the
    sensory input to the neonatal rat barrel cortex. J Neurosci 36(38):9922-32. PMID 27656029.
    doi:10.1523/JNEUROSCI.1781-16.2016 [abstract]
  - Grant RA, Mitchinson B, Prescott TJ (2012). The development of whisker control in rats in
    relation to locomotion. Dev Psychobiol 54(2):151-68. PMID 22231841. doi:10.1002/dev.20591
    [abstract]

### 14. Children born without a working balance organ hold the head up and walk late, but do both

- What was done. Children with malformed semicircular canals were followed through development
  (Kaga 1999). 89 children of 20 to 97 months with profound deafness had three tests of the balance
  organ, and the ages at which they first held the head up and walked alone were taken from records
  (Inoue et al. 2013).
- What was found. Head control and walking were "seriously delayed" in the first 2 to 3 years, and
  were then all achieved before school age; at 6 years balance with the eyes closed was still poor
  in the worse cases. Children with abnormal results on the balance tests reached both milestones
  significantly later than those with normal results, and the delay was greatest when all three
  tests were abnormal.
- Status: learned compensation. The inertial sense speeds the development of posture and
  locomotion but is not required; vision, touch and joint sense substitute, slowly.
- Dispute. The second study is retrospective.
- Bears on: the inertial sensor on the robot. It is a shortcut to a stable frame, not a
  precondition; the same frame can be learned from the other senses at greater cost.
- References.
  - Kaga K (1999). Vestibular compensation in infants and children with congenital and acquired
    vestibular loss in both ears. Int J Pediatr Otorhinolaryngol 49(3):215-24. PMID 10519701.
    doi:10.1016/s0165-5876(99)00206-2 [abstract]
  - Inoue A, Iwasaki S, Ushio M, Chihara Y, Fujimoto C, Egami N, Yamasoba T (2013). Effect of
    vestibular dysfunction on the development of gross motor function in children with profound
    hearing loss. Audiol Neurootol 18(3):143-51. PMID 23392310. doi:10.1159/000346344 [abstract]

### 15. A range sense that humans are not born using can be learned in ten weeks at any age

- What was done. Two blind people skilled at locating silent surfaces from the echoes of their own
  mouth clicks were scanned while listening to recordings of their clicks with and without the
  echoes. Twelve blind and fourteen sighted adults were trained in click echolocation for 10 weeks
  and scanned before and after.
- What was found. In the experts the echoes activated primary visual cortex and not auditory
  cortex; in the person blind from early life the activity was greater for surfaces on the
  opposite side of space, as for vision. After training, echoes produced more activity in primary
  visual cortex in blind and sighted trainees alike.
- Status: learned.
- Dispute. None on the result; what the visual-cortex activity computes is not established.
- Bears on: the depth sensor and lidar. Range to surfaces is not a channel the human system starts
  with, yet once a signal that carries it is available it is learned quickly and is routed to the
  cortex that holds the spatial map.
- References.
  - Thaler L, Arnott SR, Goodale MA (2011). Neural correlates of natural human echolocation in
    early and late blind echolocation experts. PLoS One 6(5):e20162. PMID 21633496.
    doi:10.1371/journal.pone.0020162 [abstract]
  - Norman LJ, Hartley T, Thaler L (2024). Changes in primary visual and auditory cortex of blind
    and sighted adults following 10 weeks of click-based echolocation training. Cereb Cortex
    34(6):bhae239. PMID 38897817. doi:10.1093/cercor/bhae239 [abstract]

## D. Time

### 16. Detecting that something flickers is near adult level by 2 months; the response delay of cortex falls steeply over the first 6 months

- What was done. Preferential looking to flickering fields or moving gratings at 2, 3 and 4 months;
  evoked potentials to flicker from 1 to 64 Hz in 77 infants from birth to 9 months; latency of the
  evoked potential to a reversing checkerboard in 161 infants from 3 weeks to 2 years.
- What was found. The highest flicker rate that infants prefer to a steady field reaches the adult
  value (about 55 Hz) by 2 months. Sensitivity to slower flicker is still changing: it peaked at 1
  to 2 Hz at 2 months, 4 Hz at 3 months and 8 Hz at 4 months, and for luminance gratings the shape
  of the curve was adult-like at 3 to 4 months. The evoked-potential measure showed little change
  in the first month, rapid gain from about 1 to 6 months and a slow approach to adult values
  after 5 months. The delay of the first cortical response fell rapidly in the first 6 months.
  Across vertebrate species the highest detectable flicker rate is higher in smaller animals and
  in those with higher metabolic rates.
- Status: before experience or early maturing for the upper limit; the delay and the tuning mature
  over months. No study separates maturation from experience here.
- Dispute. The behavioural and the evoked-potential timetables differ (2 months against 5 to 9
  months), as often happens between the two methods.
- Bears on: the tick. The raw rate at which change can be registered is a property of the sensor
  and its wiring, is high from early on, and differs between species; it is a parameter of the
  body, not something learned.
- References.
  - Regal DM (1981). Development of critical flicker frequency in human infants. Vision Res
    21(4):549-55. PMID 7269331. doi:10.1016/0042-6989(81)90100-0 [secondary: no abstract; result
    as described in the abstract of Rasengane et al. 1997 and the full text of Farzin et al. 2011,
    PMC3250226]
  - Rasengane TA, Allen D, Manny RE (1997). Development of temporal contrast sensitivity in human
    infants. Vision Res 37(13):1747-54. PMID 9274761. doi:10.1016/s0042-6989(96)00300-8
    [abstract]
  - Dobkins KR, Anderson CM, Lia B (1999). Infant temporal contrast sensitivity functions (tCSFs)
    mature earlier for luminance than for chromatic stimuli: evidence for precocious magnocellular
    development? Vision Res 39(19):3223-39. PMID 10615492. doi:10.1016/s0042-6989(99)00020-6
    [abstract]
  - Apkarian P (1993). Temporal frequency responsivity shows multiple maturational phases:
    state-dependent visual evoked potential luminance flicker fusion from birth to 9 months. Vis
    Neurosci 10(6):1007-18. PMID 8257658. doi:10.1017/s0952523800010117 [abstract]
  - McCulloch DL, Skarf B (1991). Development of the human visual system: monocular and binocular
    pattern VEP latency. Invest Ophthalmol Vis Sci 32(8):2372-81. PMID 2071348. [abstract]
  - Healy K, McNally L, Ruxton GD, Cooper N, Jackson AL (2013). Metabolic rate and body size are
    linked with perception of temporal information. Anim Behav 86(4):685-696. PMID 24109147.
    doi:10.1016/j.anbehav.2013.06.018 [abstract]

### 17. Telling successive states apart is ten times slower in infants than detecting that they flicker

- What was done. Infants of 6 to 15 months were eye-tracked in a four-choice looking task in which
  finding the target required telling apart the two phases of a flickering patch, at different
  flicker rates. In a
  separate study children of 5 to 7 years and adults saw two displays separated by a variable blank
  and searched for a target visible only if the two were fused, or one visible only if they were
  seen as separate.
- What was found. The infants detected fast flicker without difficulty but could separate the
  individual states only at about 1 alternation per second at 15 months, against about 10 per
  second (about 50 ms per state) in adults. The interval over which two displays fuse into one was
  68 ms in 5- to 7-year-olds and 73 ms in adults, with no age trend.
- Status: unknown cause; slow to mature. Reached between 15 months and 5 years.
- Dispute. The infant result comes from one laboratory and one method.
- Bears on: the tick and the binding step. There are two rates: a fast one at which change is
  registered and a slower one at which a state can be individuated and bound. In infants the
  second is about 1 per second, so a coarse tick for binding is biologically ordinary; the adult
  fusion window of about 70 ms is the nearest human measure of "one moment".
- References.
  - Farzin F, Rivera SM, Whitney D (2011). Time crawls: the temporal resolution of infants' visual
    attention. Psychol Sci 22(8):1004-10. PMID 21712505. doi:10.1177/0956797611413291 [abstract;
    fulltext excerpt, PMC3250226]
  - Freschl J, Melcher D, Kaldy Z, Blaser E (2019). Visual temporal integration windows are
    adult-like in 5- to 7-year-old children. J Vis 19(7):5. PMID 31287859. doi:10.1167/19.7.5
    [abstract]

### 18. The window for treating a sight and a sound as one event starts wide, needs early two-eyed vision to narrow, and can still be narrowed by training in adults

- What was done. Infants and adults were habituated to a disc that bounced with a sound at each
  bounce and were then tested with the sound early or late. People of 6 to 23 years judged whether
  a flash and a beep were simultaneous. Adults were trained on that judgment with feedback. People
  born with dense cataract in one or both eyes, removed after a mean of 4.4 months, made the same
  judgment for sight with sound and for sight with touch.
- What was found. Infants noticed the mismatch only when the sound led by 350 ms or lagged by 450
  ms; adults at 65 ms and 112 ms. The window went on narrowing into adolescence. Training narrowed
  it by about 40 percent in adults. The cataract patients were less precise for sight with sound,
  and after deprivation of both eyes their pattern "did not match any stage in typical
  development", yet for sight with touch they were normal.
- Status: needs early experience (for sight with sound) and continuously calibrated. The starting
  state is a wide window.
- Dispute. None on the direction of the results.
- Bears on: binding and the context. Which signals count as belonging to the same tick is not a
  fixed constant: it starts permissive and is tightened by experience, separately for each pair of
  senses.
- References.
  - Lewkowicz DJ (1996). Perception of auditory-visual temporal synchrony in human infants. J Exp
    Psychol Hum Percept Perform 22(5):1094-106. PMID 8865617. doi:10.1037//0096-1523.22.5.1094
    [abstract]
  - Hillock-Dunn A, Wallace MT (2012). Developmental changes in the multisensory temporal binding
    window persist into adolescence. Dev Sci 15(5):688-96. PMID 22925516.
    doi:10.1111/j.1467-7687.2012.01171.x [abstract]
  - Powers AR, Hillock AR, Wallace MT (2009). Perceptual training narrows the temporal window of
    multisensory binding. J Neurosci 29(39):12265-74. PMID 19793985.
    doi:10.1523/JNEUROSCI.3501-09.2009 [abstract]
  - Chen YC, Lewis TL, Shore DI, Maurer D (2017). Early binocular input is critical for development
    of audiovisual but not visuotactile simultaneity perception. Curr Biol 27(4):583-589.
    PMID 28190731. doi:10.1016/j.cub.2017.01.009 [abstract]

### 19. The point of "now" between two senses, and between an action and its result, shifts within minutes

- What was done. Adults were exposed for several minutes to a flash and a sound at a fixed lag.
  Adults pressed a key that produced a flash after a fixed added delay. Adults did a visually
  guided movement task with the sight of their own movement delayed. Children of 2, 3 and 4 years
  saw themselves on video live or delayed by 1 or 2 seconds, in a version of the mark test (a
  sticker placed covertly on the child).
- What was found. After exposure to a lag, the lag judged simultaneous moved toward it. After
  adapting to a delayed flash, a flash that came sooner than expected after the key press was
  often seen as coming before the press. Performance under delayed visual feedback improved with
  practice. Three-year-olds reached for the sticker with live video and with a 1-second delay but
  not with a 2-second delay, unless they had earlier experience of the delayed video.
- Status: continuously calibrated.
- Dispute. None on these results.
- Bears on: the pairing of the action copy with the change it caused. The delay between an action
  and its sensory result is learned as an expected offset and can be re-learned; an outcome that
  arrives outside the expected offset is not attributed to the action.
- References.
  - Fujisaki W, Shimojo S, Kashino M, Nishida S (2004). Recalibration of audiovisual simultaneity.
    Nat Neurosci 7(7):773-8. PMID 15195098. doi:10.1038/nn1268 [abstract]
  - Stetson C, Cui X, Montague PR, Eagleman DM (2006). Motor-sensory recalibration leads to an
    illusory reversal of action and sensation. Neuron 51(5):651-9. PMID 16950162.
    doi:10.1016/j.neuron.2006.08.006 [abstract]
  - Cunningham DW, Billock VA, Tsou BH (2001). Sensorimotor adaptation to violations of temporal
    contiguity. Psychol Sci 12(6):532-5. PMID 11760144. doi:10.1111/1467-9280.d01-17 [abstract]
  - Miyazaki M, Hiraki K (2006). Delayed intermodal contingency affects young children's
    recognition of their current self. Child Dev 77(3):736-50. PMID 16686798.
    doi:10.1111/j.1467-8624.2006.00900.x [abstract]

### 20. Compensation for the system's own delay begins in the retina for moving patches; what this does to perception is disputed

- What was done. Populations of ganglion cells were recorded in isolated retina (salamander and
  rabbit, as remembered from the paper; the abstract does not name the species) while a bar moved
  across. Population responses were recorded in cat primary visual cortex,
  and single and multi-unit responses in awake macaque primary visual cortex, to a moving bar and
  to the same bar flashed in place. Human adults judged the position of a moving patch at the
  instant of a flash.
- What was found. A flash drives the retina after 30 to 100 ms, yet the peak of population
  activity for a moving bar travelled near the bar's leading edge, not behind it, over a wide
  range of speeds. In cat cortex the time to peak was about 16 ms shorter for motion than for a
  flash; in macaque cortex the latency was shorter for moving bars across speeds, directions and
  luminances. Human adults see the moving patch ahead of an aligned flash.
- Status: unknown developmental status (no study in young animals or infants was found). In the
  adult the retinal part is a property of the circuit, not of learning.
- Dispute. Three accounts of the human effect exist: extrapolation of the motion (Nijhawan 1994),
  a shorter delay for moving than flashed stimuli (Whitney and Murakami 1998), and assignment of
  the position after the event from the following 80 ms (Eagleman and Sejnowski 2000). The cortical
  recordings support the second. Model excluded for the retinal paper, which also derives the
  effect from known retinal mechanisms.
- Bears on: the motion extractor and next-tick prediction. For a moving feature group the sensor
  itself already reports a position advanced toward where the group is now; a predictive transform
  need not be asked to undo sensor delay as well.
- References.
  - Berry MJ, Brivanlou IH, Jordan TA, Meister M (1999). Anticipation of moving stimuli by the
    retina. Nature 398(6725):334-8. PMID 10192333. doi:10.1038/18678 [abstract; model excluded]
  - Jancke D, Erlhagen W, Schoner G, Dinse HR (2004). Shorter latencies for motion trajectories
    than for flashes in population responses of cat primary visual cortex. J Physiol 556(Pt
    3):971-82. PMID 14978201. doi:10.1113/jphysiol.2003.058941 [abstract]
  - Subramaniyan M, Ecker AS, Patel SS, Cotton RJ, Bethge M, Pitkow X, Berens P, Tolias AS (2018).
    Faster processing of moving compared with flashed bars in awake macaque V1 provides a neural
    correlate of the flash lag illusion. J Neurophysiol 120(5):2430-2452. PMID 30365390.
    doi:10.1152/jn.00792.2017 [abstract]
  - Eagleman DM, Sejnowski TJ (2000). Motion integration and postdiction in visual awareness.
    Science 287(5460):2036-8. PMID 10720334. doi:10.1126/science.287.5460.2036 [abstract]
  - Nijhawan R (1994). Motion extrapolation in catching. Nature 370(6487):256-7. PMID 8035873.
    doi:10.1038/370256b0 [secondary: no abstract; position as described in Eagleman and Sejnowski
    2000]
  - Whitney D, Murakami I (1998). Latency difference, not spatial extrapolation. Nat Neurosci
    1(8):656-7. PMID 10196580. doi:10.1038/3659 [secondary: no abstract; position as described in
    Eagleman and Sejnowski 2000 and Subramaniyan et al. 2018]

### 21. A blink is a self-caused blackout, and the loss of sensitivity is tied to the command that closes the lid

- What was done. Light was delivered to the retina of adult humans by a route that bypasses the
  eyelids (through the roof of the mouth, as remembered from the paper), before, during and after
  voluntary blinks, and during lid closing and lid opening separately. In two macaques 103 single units in four visual areas were recorded when a
  stimulus appeared or vanished by flash, by darkening of the whole scene, by a saccade, or by a
  blink.
- What was found. Sensitivity to the bypass light fell during a blink although the light reaching
  the retina was unchanged, so the loss is neural. It was almost as large for closing the eyes and
  keeping them closed, and small for opening them: it goes with the closing command. Most cortical
  units responded in the same way to an onset or offset however it was produced.
- Status: unknown developmental status (adult data only). The mechanism is a copy of the motor
  command, as for saccades in note 60.
- Dispute. Since early visual cortex responds alike to self-caused and external blackouts, where
  the discounting happens is not settled.
- Bears on: frames in which the sensor is blanked by the agent's own action (a dropped frame, a
  leg crossing the camera). The biological solution is to mark the interval from the command, not
  to analyse the image.
- References.
  - Volkmann FC, Riggs LA, Moore RK (1980). Eyeblinks and visual suppression. Science
    207(4433):900-2. PMID 7355270. doi:10.1126/science.7355270 [abstract]
  - Volkmann FC, Riggs LA, Ellicott AG, Moore RK (1982). Measurements of visual suppression during
    opening, closing and blinking of the eyes. Vision Res 22(8):991-6. PMID 7135861.
    doi:10.1016/0042-6989(82)90035-9 [abstract]
  - Gawne TJ, Martin JM (2002). Responses of primate visual cortical neurons to stimuli presented
    by flash, saccade, blink, and external darkening. J Neurophysiol 88(5):2178-86.
    PMID 12424259. [abstract]

## E. Gain, lightness and colour

Note 40 reports that monkeys reared for a year under single-wavelength light can tell colours apart
but cannot keep a surface colour constant when the light changes. The human infant data below were
missing.

### 22. Reflex gain control is present before term; adaptation to the light level is immature at 7 weeks and improves by 12

- What was done. Pupil diameter and its response to light were examined in 50 preterm neonates.
  The smallest detectable increment of light was measured against backgrounds spanning five log
  units in infants of 7 to 12 weeks.
- What was found. The pupil light reflex was absent in every neonate below 30 weeks of gestational
  age, appeared gradually after that, and was present in all by 35 weeks. Infant thresholds rose
  less steeply with background level than adult thresholds, and the slope increased quickly
  between 7 and 12 weeks.
- Status: before experience for the reflex (it follows gestational age and appears before term);
  early maturing for adaptation, cause unknown.
- Dispute. None found.
- Bears on: evidence channels. Normalising a channel to the prevailing level is a reflex-level
  operation that is present from the start; full proportional scaling comes in the first three
  months.
- References.
  - Robinson J, Fielder AR (1990). Pupillary diameter and reaction to light in preterm neonates.
    Arch Dis Child 65(1 Spec No):35-8. PMID 2306132. doi:10.1136/adc.65.1_spec_no.35 [abstract]
  - Dannemiller JL, Banks MS (1983). The development of light adaptation in human infants. Vision
    Res 23(6):599-609. PMID 6612999. doi:10.1016/0042-6989(83)90065-2 [abstract]

### 23. Lightness is coded as a ratio to the surround at 4 months and in newly sighted children on first test; constancy under a change of illumination holds only when the scene contains a white reference

- What was done. Four-month-olds were familiarised with a grey disc in a brighter surround and
  tested after the surround was dimmed; or with grey paper shapes on a white or a black background
  under one illumination and tested under another. Children blind from birth with treatable
  cataract were shown, soon after surgery, two patches of equal luminance, one on a dark and one on
  a light background.
- What was found. The infants treated as "the same" the disc that kept the same ratio to its
  surround, with the same small departure from an exact ratio that adults show. With a white
  background they preferred the patch with a new reflectance after the illumination changed
  (constancy); with a black background they showed no preference; when the background changed they
  followed the ratio. The newly sighted children were "immediately" susceptible to the
  brightness-contrast illusion, and adult tests in the same paper place the computation before the
  two eyes' signals are combined.
- Status: before experience for ratio (contrast) coding of lightness. Lightness constancy across
  illumination is partial at 4 months and rides on the ratio; nothing is known before 4 months.
- Dispute. None on the results. This contrasts with shading, overlap and illusory contours, which
  note 40 reports as still absent a year after sight onset: the ratio is a local computation and
  those are not.
- Bears on: evidence channels and "connected regions of equal feature value". A lightness channel
  should be defined relative to its surround, not as a raw sensor value; that much can be built in
  and gives most of constancy for free.
- References.
  - Chien SH, Palmer J, Teller DY (2003). Infant lightness perception: do 4-month-old infants
    follow Wallach's ratio rule? Psychol Sci 14(4):291-5. PMID 12807399.
    doi:10.1111/1467-9280.14411 [abstract]
  - Chien SH, Palmer J, Teller DY (2005). Achromatic contrast effects in infants: adults and
    4-month-old infants show similar deviations from Wallach's ratio rule. Vision Res
    45(22):2854-61. PMID 16081126. doi:10.1016/j.visres.2004.07.035 [abstract]
  - Chien SH, Bronson-Castain K, Palmer J, Teller DY (2006). Lightness constancy in 4-month-old
    infants. Vision Res 46(13):2139-48. PMID 16427110. doi:10.1016/j.visres.2005.11.027
    [abstract]
  - Sinha P, Crucilla S, Gandhi T, Rose D, Singh A, Ganesh S, Mathur U, Bex P (2020). Mechanisms
    underlying simultaneous brightness contrast: early and innate. Vision Res 173:41-49.
    PMID 32464426. doi:10.1016/j.visres.2020.04.012 [abstract]

### 24. Colour constancy is immature at 4 months and detectable at 4.5 months under tight control

- What was done. 45 four-month-olds were familiarised with a coloured surface and tested with or
  without a change of illuminant. Infants of 4.5 months were shown patterns on a screen simulating
  coloured papers under one illuminant, then under a bluer or a yellower one, with one patch left
  physically unchanged; the luminance contrast was set for each infant.
- What was found. At 4 months the familiar colour was recognised after an illuminant change in
  some conditions and not others; the authors conclude that constancy "operates immaturely". At
  4.5 months infants preferred the patch whose light had not changed, that is, they treated it as
  the surface that had changed colour, under both illuminant shifts.
- Status: needs early experience (from the monkey rearing study in note 40); in human infants it
  is emerging at 4 to 5 months, with no test of what drives it.
- Dispute. The two infant studies differ in method and in conclusion. A third (Dannemiller 1989,
  9 and 20 weeks) is cited in later work as showing immature constancy; its details could not be
  verified.
- Bears on: a colour channel such as Red. The raw value is given; treating it as a surface
  property under changing light is acquired in the first months and should not be assumed.
- References.
  - Dannemiller JL, Hanko SA (1987). A test of color constancy in 4-month-old human infants. J Exp
    Child Psychol 44(2):255-67. PMID 3668474. doi:10.1016/0022-0965(87)90033-6 [abstract]
  - Yang J, Kanazawa S, Yamaguchi MK, Kuriki I (2013). Investigation of color constancy in
    4.5-month-old infants under a strict control of luminance contrast for individual participants.
    J Exp Child Psychol 115(1):126-36. PMID 23419408. doi:10.1016/j.jecp.2012.11.013 [abstract]
  - Dannemiller JL (1989). A test of color constancy in 9- and 20-week-old human infants following
    simulated illuminant changes. Dev Psychol 25(2):171-184. doi:10.1037//0012-1649.25.2.171
    [secondary: no abstract in any index; cited as evidence of immature constancy in the full text
    of Woods and Wilcox 2010, Dev Psychol, PMC3743671]

## F. The optics and the alignment of the eyes calibrate themselves from the image

### 25. The length of the eye is steered by image blur, locally and inside the eye itself

- What was done. Chicks were raised wearing lenses that put the image in front of or behind the
  retina, or translucent covers over half of the retina, some after the optic nerve had been cut.
  Infant monkeys wore spectacle lenses of positive or negative power, or had one eyelid closed.
  Eight human infants whose eyelid had been closed from birth by disease were measured. 222 normal
  human infants were measured at 3 and 9 months.
- What was found. Chick eyes grew longer behind negative lenses and shorter behind positive ones,
  each eye separately, in the direction that cancelled the lens. Covering half the retina made
  only that half of the eye elongate, and this still happened with the optic nerve cut. Monkey
  eyes compensated for lenses of both signs over a limited range. Lid closure produced a long,
  short-sighted eye in monkeys and in the human infants. In normal infants long-sightedness and
  its spread both fell between 3 and 9 months (+2.16 to +1.36 dioptres), in proportion to how far
  the eye lengthened.
- Status: continuously calibrated through the growth period; needs early experience in the sense
  that without a patterned image the calibration runs away.
- Dispute. None on the animal results. In humans the evidence is the lid-closure cases plus the
  correlational infant data.
- Bears on: the cheapest known example of self-calibration. One local error signal (is the image
  sharp here) drives one slow adjustment, with no model of the world and no brain. A sensor
  parameter that growth will change is better regulated like this than fixed.
- References.
  - Schaeffel F, Glasser A, Howland HC (1988). Accommodation, refractive error and eye growth in
    chickens. Vision Res 28(5):639-57. PMID 3195068. doi:10.1016/0042-6989(88)90113-7 [abstract]
  - Wallman J, Gottlieb MD, Rajaram V, Fugate-Wentzek LA (1987). Local retinal regions control
    local eye growth and myopia. Science 237(4810):73-7. PMID 3603011.
    doi:10.1126/science.3603011 [abstract]
  - Troilo D, Gottlieb MD, Wallman J (1987). Visual deprivation causes myopia in chicks with optic
    nerve section. Curr Eye Res 6(8):993-9. PMID 3665562. doi:10.3109/02713688709034870
    [abstract]
  - Hung LF, Crawford ML, Smith EL (1995). Spectacle lenses alter eye growth and the refractive
    status of young monkeys. Nat Med 1(8):761-5. PMID 7585177. doi:10.1038/nm0895-761 [abstract]
  - Smith EL, Hung LF (1999). The role of optical defocus in regulating refractive development in
    infant monkeys. Vision Res 39(8):1415-35. PMID 10343811. doi:10.1016/s0042-6989(98)00229-6
    [abstract]
  - Wiesel TN, Raviola E (1977). Myopia and eye enlargement after neonatal lid fusion in monkeys.
    Nature 266(5597):66-8. PMID 402582. doi:10.1038/266066a0 [secondary: no abstract; result as
    described in Hoyt et al. 1981 and in the full text of Stambolian 2013, PMC4136757]
  - Hoyt CS, Stone RD, Fromer C, Billson FA (1981). Monocular axial myopia associated with neonatal
    eyelid closure in human infants. Am J Ophthalmol 91(2):197-200. PMID 7468734.
    doi:10.1016/0002-9394(81)90173-2 [abstract]
  - Mutti DO, Mitchell GL, Jones LA, Friedman NE, Frane SL, Lin WK, Moeschberger ML, Zadnik K
    (2005). Axial growth and changes in lenticular and corneal power during emmetropization in
    infants. Invest Ophthalmol Vis Sci 46(9):3074-80. PMID 16123404. doi:10.1167/iovs.04-1040
    [abstract]

### 26. The two eyes are not aligned at birth; alignment is acquired in the first months and is lost for good if the two images disagree for 12 weeks

Note 10 gives the infant timetable of alignment and convergence. Missing there was the evidence on
what sets it.

- What was done. 214 infants were observed by their mothers, who were trained eye-movement
  clinicians, from birth. Infant monkeys wore prism goggles from the first day that made the two
  eyes' images disagree, for 3 to 24 weeks.
- What was found. Brief misalignments of the eyes were common in the first 2 months, were most
  frequent at or just before the first attempts at convergence, and almost never became a
  permanent squint. In monkeys, 3 weeks of disagreeing images gave a squint that recovered fully;
  12 to 24 weeks gave a constant inward squint with loss of the cortical connections that join the
  two eyes' signals, poor depth from two eyes, asymmetric pursuit and drifting gaze, graded by the
  duration.
- Status: needs early experience (agreement between the two images, in a window).
- Dispute. None on the monkey result; how the monkey weeks map onto human months is the authors'
  estimate.
- Bears on: registration of two cameras, or of camera and depth sensor. The signal that aligns
  them is simply whether their two images of the same region agree; alignment is the result of
  that signal, not a precondition for it.
- References.
  - Horwood A (2003). Neonatal ocular misalignments reflect vergence development but rarely become
    esotropia. Br J Ophthalmol 87(9):1146-50. PMID 12928285. doi:10.1136/bjo.87.9.1146 [abstract]
  - Tychsen L (2007). Causing and curing infantile esotropia in primates: the role of decorrelated
    binocular input. Trans Am Ophthalmol Soc 105:564-93. PMID 18427630. [abstract]
  - Wong AM, Foeller P, Bradley D, Burkhalter A, Tychsen L (2003). Early versus delayed repair of
    infantile strabismus in macaque monkeys: I. ocular motor effects. J AAPOS 7(3):200-9.
    PMID 12825061. doi:10.1016/s1091-8531(03)00014-4 [abstract]

### 27. Alignment, the size of each eye's movements and the meaning of convergence all stay adjustable in adults

- What was done. Adults and children of 3 to 6 years wore a prism in front of one eye. Adults wore
  spectacles of unequal power in the two eyes for 8 hours, and one man had worn them for 40 years.
  Monkeys wore prisms that demanded a different alignment in different directions of gaze. Adults
  wore mirror spectacles that doubled the effective separation of the eyes for 30 minutes, or
  pointed at near targets under such mirrors with and without sight of the hand. The distance
  between the pupils was charted in 1311 people from 1 month to 19 years.
- What was found. The resting alignment of the eyes shifted toward the prism during a short period
  of wear, as much in young children as in adults. Each eye's saccades changed size separately to
  suit unequal spectacles: after 40 years almost fully for vertical and 40 to 75 percent for
  horizontal movements, after 8 hours fully in one of three people and about 40 percent in the
  other two, and the change persisted with one eye covered. Monkeys learned an alignment that varied with gaze
  direction. After doubled eye separation, resting convergence had shifted and things looked
  farther away; with sight of the hand the mapping from convergence to distance itself was
  recalibrated, with an after-effect twice as large; the mapping from disparity to depth did not
  reliably change. The separation of the pupils grows throughout childhood.
- Status: continuously calibrated.
- Dispute. Whether disparity-to-depth scaling itself adapts (the 1990 study found it did not after
  30 minutes; an older 1963 report that it does was not verified).
- Bears on: any distance estimate from two viewpoints. The baseline between the eyes changes with
  growth, so the mapping from angle to distance is kept right by the seen result of one's own
  reach, which is the same teacher note 60 reports for prism adaptation.
- References.
  - Wu Y, Sreenivasan V, Babinsky EE, Candy TR (2016). Adaptation of horizontal eye alignment in
    the presence of prism in young children. J Vis 16(10):6. PMID 27548084. doi:10.1167/16.10.6
    [abstract]
  - North RV, Henson DB (1992). The effect of orthoptic treatment upon the vergence adaptation
    mechanism. Optom Vis Sci 69(4):294-9. PMID 1565430. doi:10.1097/00006324-199204000-00007
    [abstract; a review by the authors of their own experiments]
  - Erkelens CJ, Collewijn H, Steinman RM (1989). Asymmetrical adaptation of human saccades to
    anisometropic spectacles. Invest Ophthalmol Vis Sci 30(6):1132-45. PMID 2732028. [abstract]
  - Oohira A, Zee DS (1992). Disconjugate ocular motor adaptation in rhesus monkey. Vision Res
    32(3):489-97. PMID 1604836. doi:10.1016/0042-6989(92)90241-a [abstract]
  - Fisher SK, Ciuffreda KJ (1990). Adaptation to optically-increased interocular separation under
    naturalistic viewing conditions. Perception 19(2):171-80. PMID 2235285. doi:10.1068/p190171
    [abstract]
  - Priot AE, Laboissiere R, Sillan O, Roumes C, Prablanc C (2010). Adaptation of egocentric
    distance perception under telestereoscopic viewing within reaching space. Exp Brain Res
    202(4):825-36. PMID 20198365. doi:10.1007/s00221-010-2188-4 [abstract]
  - MacLachlan C, Howland HC (2002). Normal values and standard deviations for pupil diameter and
    interpupillary distance in subjects aged 1 month to 19 years. Ophthalmic Physiol Opt
    22(3):175-82. PMID 12090630. doi:10.1046/j.1475-1313.2002.00023.x [abstract]

## G. Natural experiments: animals born mature, embryos, and infants born early

### 28. A chick hatched in the dark picks at first sight the surface texture it has only felt

- What was done. Chicks were hatched and kept in darkness, given 24 hours of contact with either
  smooth or bumpy surfaces, and then, at their first exposure to light, offered a choice between a
  visibly smooth and a visibly bumpy stimulus.
- What was found. Chicks that had felt smooth surfaces approached the visibly smooth stimulus
  significantly more than chicks that had felt bumpy ones.
- Status: before experience, in this species and for this one feature (surface roughness).
- Dispute. This is the opposite of the human result in note 40, where children whose sight was
  restored could not at first match a seen shape to a felt one and learned to within days. The two
  differ in species (mobile at hatching against helpless at birth), in the feature (texture
  against shape) and in the response (approach against explicit matching). One study; no
  replication yet. Top-down framing in the source: yes ("objects", "supra-modal").
- Bears on: whether a feature measured by two sensors needs a learned dictionary between them. For
  a feature that both sensors report in the same terms (spatial roughness) the link may come for
  free; for shape in humans it does not.
- References.
  - Versace E, Freeland L, Emmerson MG (2024). First-sight recognition of touched objects shows
    that chicks can solve Molyneux's problem. Biol Lett 20(4):20240025. PMID 38565149.
    doi:10.1098/rsbl.2024.0025 [abstract]

### 29. Dark-hatched chicks approach a patch that moves upward in preference to one that moves downward

- What was done. Chicks hatched in darkness were given, as their first visual experience, a choice
  between a stimulus moving upward and one moving downward; a control tested for avoidance of
  downward motion.
- What was found. They consistently approached the upward-moving stimulus, and the control showed
  this was not avoidance of the downward one.
- Status: before experience (precocial bird). This adds one more entry to the list in note 40 of
  unlearned approach biases toward certain kinds of motion (motion that starts by itself, changes
  speed, or is jointed).
- Dispute. One study. Top-down framing in the source: yes (the authors read upward motion as a cue
  to "animacy" and call the bias a "gravity prior").
- Bears on: saliency weights. An innate bias can be a weighting on a direction of motion in a
  gravity-aligned frame; it does not need a concept behind it.
- References.
  - Bliss L, Vasas V, Freeland L, Roach R, Ferre ER, Versace E (2023). A spontaneous gravity prior:
    newborn chicks prefer stimuli that move against gravity. Biol Lett 19(2):20220502.
    PMID 36750178. doi:10.1098/rsbl.2022.0502 [abstract]

### 30. A preference present "at hatching" can depend on what the embryo heard from itself, and on the order in which the senses switch on

- What was done. Duck embryos were prevented from hearing their own and their siblings' calls
  before hatching, or were played an embryonic call at the normal rate of 4 notes per second or at
  other rates. Quail embryos were given patterned light in the 24 to 36 hours before hatching
  (patterned light does not normally reach the embryo), or extra recordings of embryonic calls.
- What was found. The duckling's selective response to the maternal call at 4 notes per second
  develops in the embryo before it has heard anything, but is lost after hatching unless the
  embryo hears the embryonic call at that same rate; other rates neither kept nor changed it.
  Quail given light early no longer showed the normal preference for their species' maternal call
  at 24 and 48 hours and needed sound and sight together earlier than normal. Quail given extra
  embryonic sound kept normal hearing preferences and showed visual preferences earlier.
- Status: needs early experience, of a self-generated and prenatal kind.
- Dispute. None on the results. Their weight for vision is by analogy: the corresponding visual
  case, internally generated retinal activity before eye opening, is in note 50.
- Bears on: how "present at first exposure" should be read everywhere in these notes. It shows
  that the ability did not need the external world; it does not show that it needed no input. It
  also argues for bringing sensors on line one at a time, each when the previous one has
  organised.
- References.
  - Gottlieb G (1980). Development of species identification in ducklings: VI. Specific embryonic
    experience required to maintain species-typical perception in ducklings. J Comp Physiol
    Psychol 94(4):579-87. PMID 7410623. doi:10.1037/h0077691 [abstract]
  - Lickliter R (1990). Premature visual stimulation accelerates intersensory functioning in
    bobwhite quail neonates. Dev Psychobiol 23(1):15-27. PMID 2340954.
    doi:10.1002/dev.420230103 [abstract]
  - Lickliter R, Stoumbos J (1991). Enhanced prenatal auditory experience facilitates
    species-specific visual responsiveness in bobwhite quail chicks (Colinus virginianus). J Comp
    Psychol 105(1):89-94. PMID 2032460. doi:10.1037/0735-7036.105.1.89 [abstract]

### 31. Habituation, with memory over minutes and weeks, is working ten weeks before birth

- What was done. 93 fetuses of 30 to 38 weeks were given a repeated vibration with sound through
  the mother's abdomen until they stopped responding; the test was repeated 10 minutes later and,
  for those first tested at 30 to 36 weeks, again at 38 weeks.
- What was found. The fetuses habituated at every age tested, with no trend across 30 to 38
  weeks. They habituated faster on the repeat 10 minutes later from 30 weeks onward, and those
  first tested at 34 weeks habituated faster 4 weeks later.
- Status: before experience (of vision), and not specific to a sense.
- Dispute. None found.
- Bears on: the decline of response to an unchanging input, on which inhibition of return and
  novelty preference rest. It can be treated as a general property of the learner present from the
  start, not a visual mechanism. Note 10 reports the same for newborn vision.
- References.
  - Dirix CE, Nijhuis JG, Jongsma HW, Hornstra G (2009). Aspects of fetal learning and memory.
    Child Dev 80(4):1251-8. PMID 19630906. doi:10.1111/j.1467-8624.2009.01329.x [abstract]

### 32. Infants born early: maps and acuity follow age since conception; release of gaze, tracking and gaze following follow time since birth

Notes 10, 20 and 50 already use preterm infants for acuity, contrast sensitivity and the onset of
binocular function. The studies below extend the comparison to attention and control.

- What was done. Healthy preterm and full-term infants were tested repeatedly over the first 6
  months on shifting gaze from a central patch to a peripheral one, with the central patch either
  removed or left on. 109 low-risk infants born before 31 weeks were examined at 35 and 40 weeks.
  Preterm infants were compared with newborns of the same age since conception on pattern
  preference and acuity. Preterm 7-month-olds were compared with full-term 7-month-olds and
  full-term 4-month-olds on following another's direction of gaze.
- What was found. Until about 16 weeks after term, preterm infants were faster at releasing gaze
  from a patch that stayed on; for simple shifts with nothing to release there was no difference.
  At term-equivalent age preterm infants were more mature than newborns in eye movements and in
  vertical and arc tracking, but not in other items. Pattern preference and acuity matched age
  since conception up to 36 weeks, and at 40 weeks preterm infants did somewhat worse than
  full-term newborns. Preterm 7-month-olds followed gaze like full-term 7-month-olds, not like
  full-term infants matched for age since conception. (In entry 10, body-map connectivity followed
  age since conception; in entry 8, preterm infants were slower, not faster, at limb-specific
  contingency learning.)
- Status: mixed, and informative for that reason. Spatial resolution and maps: maturational
  (before experience). Releasing gaze, smooth tracking, following gaze: learned or at least
  experience-accelerated.
- Dispute. The authors of the gaze-release study note that it contradicts the earlier view that
  only early-maturing subcortical functions benefit from extra weeks of vision. Prematurity also
  carries medical risk, which could mask gains.
- Bears on: which parts of an attention stage to build in. The limits of the sensor are given; the
  policy for moving it (when to let go of the current target, how to follow) is tuned by use. The
  earlier notes list release of gaze as status unknown; this is evidence that experience matters
  for it.
- References.
  - Hunnius S, Geuze RH, Zweens MJ, Bos AF (2008). Effects of preterm experience on the developing
    visual system: a longitudinal study of shifts of attention and gaze in early infancy. Dev
    Neuropsychol 33(4):521-35. PMID 18568902. doi:10.1080/87565640802101508 [abstract]
  - Ricci D, Cesarini L, Romeo DM, Gallini F, Serrao F, Groppo M, De Carli A, et al. (2008). Visual
    function at 35 and 40 weeks' postmenstrual age in low-risk preterm infants. Pediatrics
    122(6):e1193-8. PMID 19047222. doi:10.1542/peds.2008-1888 [abstract]
  - Morante A, Dubowitz LM, Leven M, Dubowitz V (1982). The development of visual function in
    normal and neurologically abnormal preterm and fullterm infants. Dev Med Child Neurol
    24(6):771-84. PMID 7152141. doi:10.1111/j.1469-8749.1982.tb13698.x [abstract]
  - Pena M, Arias D, Dehaene-Lambertz G (2014). Gaze following is accelerated in healthy preterm
    infants. Psychol Sci 25(10):1884-92. PMID 25125427. doi:10.1177/0956797614544307 [abstract]

## H. Two further results that cut against statuses in the earlier notes

### 33. Regions of higher visual cortex that respond to one class of input and not others exist in people who have never seen

- What was done. Fourteen people blind from birth, some born without eyes, heard sounds from four
  classes while scanned; others explored solid models by hand. Infants of 2 to 9 months viewed
  four classes of picture in a scanner with a purpose-built head coil. Macaques were scanned
  repeatedly from 1 month to 2 years.
- What was found. In the blind, ventral temporal cortex gave distinguishable response patterns to
  the four classes, in places that predicted the patterns for the matching visual classes in
  sighted people, and a region of the lateral fusiform gyrus responded selectively to one class
  explored by hand. Infants of 2 to 9 months had selective responses in the adult locations. In
  macaques some functional organisation was present at 1 month and the selective patches emerged
  over the first year, by a fall in response to non-preferred images.
- Status: contested. Note 50 gives "selective patches in higher visual cortex" as learned, on the
  evidence that monkeys reared without seeing faces lack the corresponding patches.
- Dispute. Location without visual experience (blind humans) against no selectivity without the
  relevant experience (deprived monkeys). A reading that fits both: the place is fixed in advance
  by its connections and by the map of the visual field, and what it becomes selective for is
  filled in by whatever structured input arrives, visual or not. Top-down framing in the source:
  yes (the classes are faces, bodies, scenes and things).
- Bears on: little for a first perception stage, which works below this level. It is recorded so
  that "learned" for higher-level selectivity is not read as "arises anywhere".
- References.
  - van den Hurk J, Van Baelen M, Op de Beeck HP (2017). Development of visual category selectivity
    in ventral visual cortex does not require visual experience. Proc Natl Acad Sci U S A
    114(22):E4501-E4510. PMID 28507127. doi:10.1073/pnas.1612862114 [abstract]
  - Ratan Murty NA, Teng S, Beeler D, Mynick A, Oliva A, Kanwisher N (2020). Visual experience is
    not necessary for the development of face-selectivity in the lateral fusiform gyrus. Proc Natl
    Acad Sci U S A 117(37):23011-23020. PMID 32839334. doi:10.1073/pnas.2004607117 [abstract]
  - Kosakowski HL, Cohen MA, Takahashi A, Keil B, Kanwisher N, Saxe R (2022). Selective responses
    to faces, scenes, and bodies in the ventral visual pathway of infants. Curr Biol
    32(2):265-274.e5. PMID 34784506. doi:10.1016/j.cub.2021.10.064 [abstract]
  - Livingstone MS, Vincent JL, Arcaro MJ, Srihasam K, Schade PF, Savage T (2017). Development of
    the macaque face-patch system. Nat Commun 8:14897. PMID 28361890. doi:10.1038/ncomms14897
    [abstract]

### 34. Noticing a changed pairing of shape and colour: present at 1 month, lost at 2 months, back at 3

- What was done. Infants of 1, 2 and 3 months were habituated to two coloured shapes and tested
  with the colours exchanged between the shapes; eye movements were recorded.
- What was found. One-month-olds detected the exchanged pairing, 2-month-olds did not, 3-month-olds
  did. At 2 months the pattern of looking changed sharply: the tendency to stay on one fixated
  shape disappeared and repeated back-and-forth saccades between the two shapes appeared.
- Status: contested as to mechanism. Note 10 reports storage of a feature conjunction at birth as
  before experience. This result agrees for the first month but shows that the early ability does
  not grow smoothly into the later one.
- Dispute. The authors propose two different bases: at 1 month a conjunction stored during a long
  stay on one item, at 3 months conjunctions built by moving gaze between items.
- Bears on: binding under a capacity limit. Binding the channels of one fixated group is available
  from the start; keeping two bound groups apart while attention moves between them is a later and
  separate achievement.
- References.
  - Taga G, Ikejiri T, Tachibana T, Shimojo S, Soeda A, Takeuchi K, Konishi Y (2002). Visual feature
    binding in early infancy. Perception 31(3):273-86. PMID 11954690. doi:10.1068/p3167
    [abstract]

---

# What this adds for the choice of built-in mechanisms

Stated as consequences of the findings above, not as design decisions.

1. One general learning rule covers "what do I control". It is present on the first day in humans
   and rats, works for any action and any sensory change, and is refined from whole-body to
   single-effector over months (entries 7, 8). It is the same thing as conditioning a learned
   change on the copy of the action just taken. No finding here calls for a separate, built-in
   detector of self-caused change beyond that copy; the copy also accounts for the discounting of
   self-touch (entry 12) and of the blink (entry 21).
2. Registration between sensors, and between a sensor and the body, is in no case fixed in
   advance. Each sense forms its own ordered map from its own input (entries 3, 10, 13); maps are
   then aligned by the agreement of their signals (entries 3, 5, 26) and kept aligned for life
   (entries 5, 27), with old mappings retained and selected by context (entries 4, 5). The minimal
   built-in set is an ordered map per sensor plus an error signal for disagreement.
3. A slowly changing sensor parameter is best regulated by a local error signal, as eye length is
   by blur (entry 25).
4. Time needs two rates and one learned offset. Change is registered fast from the start (entry
   16). States are individuated and bound far more slowly in infants, about once per second (entry
   17). What counts as simultaneous starts as a wide window that experience narrows (entry 18),
   and the expected delay between an action and its result is learned and re-learned (entry 19).
5. Lightness as a ratio to the surround can be built in (entry 23); surface colour under changing
   light cannot be assumed (entry 24, with note 40).
6. Range to surfaces, which the robot gets directly, is not a starting channel in humans, is
   learned in weeks when a signal carries it (entry 15), and the map of a ring of range sensors
   needs only the neighbour relations of the sensors (entry 13).
7. An inertial sense is a shortcut, not a precondition (entry 14).
8. "Present at first exposure" means "did not need the outside world", not "needed no input"
   (entries 11, 30).

---

# Areas searched that yielded nothing solid, and items not verified

- Lightness or colour constancy before 4 months: no study found.
- Development in infants or young animals of the delay compensation in entry 20 and of the blink
  suppression in entry 21: no study found. Both are adult findings.
- Human infant experiments that alter the acoustic cues to sound direction (the infant counterpart
  of entries 4 and 5): none found.
- Perceptual thresholds of the balance organ in newborns: nothing beyond the reflexes already in
  notes 10 and 60.
- Hand watching at 2 to 3 months. White BL, Castle P, Held R (1964), Child Dev 35:349-64, PMID
  14163542, exists but has no abstract, and the only description found was in a neural-network
  modelling paper, which is not an admissible source. Not used.
- Cruze WW (1935), "Maturation and learning in chicks", J Comp Psychol 19(3):371-409,
  doi:10.1037/h0063532. Remembered as showing that chicks kept in the dark and hand-fed peck more
  accurately with age even without practice, and need practice for full accuracy. Exists in
  Crossref; no abstract and no describing paper found. [unverified] Not used.
- Siqueland ER, Lipsitt LP (1966), "Conditioned head-turning in human newborns", J Exp Child
  Psychol 3(4):356-76, PMID 5961518. Remembered as operant strengthening of head turning in
  newborns. No abstract; the one description found says only that newborns turn the head.
  [unverified] Not used; entry 7 rests on other studies.
- Rochat P, Morgan R (1995), Dev Psychol 31(4):626-636, doi:10.1037/0012-1649.31.4.626. Infants of
  3 to 5 months shown a live view of their own legs beside a spatially altered view looked at the
  two differently; confirmed only in outline through the full text of Zaadnoordijk, Besold and
  Hunnius 2019 (PMC6511607). The direction and conditions of the effect could not be verified, so
  it is not used as an entry.
- Wallach H, Moore ME, Davidson L (1963), Am J Psychol 76:191-204, PMID 13998574. Remembered as
  showing that the depth seen from a given disparity changes after exposure to conflicting motion
  cues. No abstract. [unverified] Mentioned once in entry 27 as an unverified opposing report.
- The OpenAlex index was unavailable on the day (shared daily quota exhausted); PubMed, Crossref,
  Semantic Scholar and PubMed Central were used instead.
