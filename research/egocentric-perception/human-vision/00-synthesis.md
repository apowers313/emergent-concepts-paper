# Egocentric visual perception: what is innate in humans and animals, and the smallest innate set for the robot experiments

**Superseded on 2026-12-17.** A systematic survey replaced these conclusions: see `../human-vision-survey/00-synthesis.md`, section 5, for what changed.

File: research/egocentric-perception/human-vision/00-synthesis.md
Date: 2026-12-15; revised 2026-12-17 (regions, parallax, coordinates, decisions 1 and 8)

Sources. The literature notes in this directory (10- to 85-), their citation-check tables (90- to
93-verify.md) and the table of checked findings built from them (95-checked-findings.md). Where a
finding carries a correction, the corrected version is used.

Scope. Every finding is an empirical result from human infants, children, adults or patients, or
from animals. No AI method, machine-learning or robotics algorithm, or computational model is cited
or drawn on. Sources that presume pre-existing kinds of thing are used only for their experimental
result.

Reading aids. F and G numbers are entry ids in 95-checked-findings.md, given with the study as
(First author, Year). F entries were fact-checked. G entries were researched once and not
independently checked; each use says "unchecked". "Newborn" means minutes to days of seeing, never
zero. "Not in the checked evidence" means the table has no entry on the point.

Words used throughout. A sample is one reading of a sensor array (one pixel, or several pooled). A
region is a connected set of samples, and its Extent is how many. A locus is where a region sits on
its sensor array: Column and Row, or the same place as angles from the centre of the view, Bearing
(positive to the right) and Elevation (positive upward). Range is distance in metres. Yaw is own
rotation about the vertical axis. A tick is one observation. FeatureGroup, Concept, Context,
Transform, Abstraction and reification are the paper's terms. The platform is the software the
prediction experiments run on, and the endowment is its list of what is built in. A lane is one
sensor's own stream of candidates, with its own selection budget. Burn-in is the platform's
calibration period before a run, in which values are measured from observed frames. A declared value
is one stated in the endowment and recorded with each run, neither derived nor tuned. The identity
ruling is the author's ruling that handing the learner a ready-made identity for each thing is a
cheat; by the same reasoning so is any ready-made thing, kind, label, mask or pose.

---------------------------------------------------------------------------

## 1. The answer in one page

The evidence supports a small start: an ordered sensor array, coarse signals for contrast, contour
orientation and change, two signals of own rotation, and selection and binding of the most
conspicuous region. Nearly everything spatial arrives later, mostly from experience where the cause
was tested; for several items the cause is unknown or disputed.

The smallest innate set ("newborn" means minutes to days of seeing):

| Item | What it computes, with an example | Evidence | Platform: keep, change or new |
|---|---|---|---|
| 1. Ordered sample array per sensor | A fixed place and fixed neighbours for every sample: Column 212, Row 96 | Strong, without vision: mice (F103, Feldheim 2000), people blind from birth (F106, Striem-Amit 2015) | Change: a sensor position, not a world cell |
| 2. Raw value per sample | Luminance 140, Red 150 | Newborns: strong for luminance, weak for colour (F1, Brown 1986; Adams 1994) | Change |
| 3. Coarse contour orientation | A luminance step with Orientation 45 degrees | Strong in animals reared without patterned vision (F114, Wiesel 1974); coarse in newborns (F3, Slater 1988) | New; replaces line runs |
| 4. Unsigned change per sample | Luminance 90 to 140, noise 5: Change 10 | Newborns look longer at a moving pattern than a still one, whatever its direction (F26, Slater 1985) | Keep |
| 5. Contrast with adjacent samples, for salience | Luminance 140 beside 90: Contrast 10 | Newborns look longer at patterned than plain surfaces (F2, Fantz 1963) | New; static places score 0 today |
| 6. Regions | 340 connected alike samples make one region, Extent 340; so do connected samples that changed while their surround did not | Weak, and early in seeing, not before it (F188, Farroni 2000; F184, Ostrovsky 2009); kept for tractability | Change |
| 7. Selection and binding | The region with the largest contrast or change wins; the values at its locus bind into one FeatureGroup | Selection: strong in newborns (F152, Goren 1975). Binding: one newborn study (F4, Slater 1991) | Change |
| 8. Link across ticks | Same region if it overlaps where it was; Column 212 to 210 gives Column -2 | Design necessity; not in the checked evidence at the start | Change |
| 9. Own-rotation signal | Yaw +10 degrees this tick, from the inertial sensor | Precedes vision (F14, Weissman 1989; F84, Collewijn 1977); its strength needs vision (F139, Harris 1981a) | New |
| 10. Whole-image shift | The one displacement the whole image shares: Bearing -10 everywhere | The following reflex precedes vision (F27, Kremenitzer 1979; F84); using it on a body-fixed camera is a design translation | New |
| 11. Copy of the gait command | motor = turn-right | Design necessity; when the route forms is untested (adult electric fish: F127, Bell 1981) | Keep, at the sensor origin |

Metric range is not in the set: depth from two views is absent at birth and arrives at about 16
weeks (F16, Held 1980).

Not there at the start, with the cause where it was tested:

- The size of the image change for each own movement: command and result experienced together (mice:
  F129, Attinger 2017; infants: F61, Uchiyama 2008).
- Correcting a remembered place for own movement (6 to 7 months; F20, Gilmore 1997), and the
  direction of motion of a region not being followed (6 to 13 weeks; F28, Wattam-Bell 1991): cause
  unknown.
- Joining co-moving regions across a gap: 2 to 4 months, with own scanning of both; disputed at
  birth (F19, Johnson 2008).
- Static grouping by alignment and overlap: 10 to 18 months of seeing, in three people given sight
  late (F94, Ostrovsky 2009).
- What a drop in depth means: self-controlled travel (F62, Dahl 2013).

Innate on the platform, not there at the start in the evidence:

- Kept, as design necessities: relations between held regions; inhibition of return (disputed at
  birth, reliable at 3 to 6 months; F159, Clohessy 1991); capacity limits, as declared values (about
  1 item is held at 4 to 6.5 months, not 4 new and 8 tracked; F164, Ross-Sheehy 2003); location
  never counting as evidence about what a thing is.
- Dropped: keeping an unseen track alive, gained in infants from minutes of watching the whole
  path (F44, Johnson 2003); onsets outranking every other change (adults only; F167, Yantis 1984).

Ten decisions and some smaller choices are the author's (section 9). The largest: whether the robot
gets range, and whether the whole-image shift is removed before change detection and tracking.

---------------------------------------------------------------------------

## 2. What exists before visual experience

"Before visual experience" is established in three ways: animals reared in darkness or with closed
lids, recordings made before the eyes open, and people blind from birth. Human newborn results come
after minutes to days of seeing and are marked as such.

**An ordered map per sensor.** In mice, graded molecular labels set a coarse map of visual space and
spontaneous retinal activity in the first postnatal week sharpens it; whether that activity
instructs the map or merely permits it is disputed (F103; Feldheim 2000). In humans, 11 adults blind
from birth, and adults born without eyes, show the same centre-to-edge, left-to-right and
upper-to-lower organisation of visual cortex as sighted adults (F106; Striem-Amit 2015; Bock 2015).
Inputs from the two eyes occupy separate territories without vision: macaques delivered early and
kept in darkness had columns in the adult pattern (F119; Horton 1996). So where a signal sits on its
sensor, and which sensor it came from, are given.

**Coarse luminance contrast, weak colour.** Newborns resolve about 0.69 cycles per degree (F1; Brown
1986) and need about 50 percent contrast to detect a grating of 0.06 to 0.10 cycles per degree (119
newborns; F1; Brown 2015). With a patch of 10.5 by 17.5 degrees, 74 percent of newborns responded to
red, 36 to green, 25 to yellow and 14 to blue (F1, correction; Adams 1994). Infants kept from
patterned input by cataract start at the newborn level whatever their age and improve measurably
within one hour (F172; Maurer 1999). The newborn eye is a coarse, nearly uniform sensor: its central
receptors are 7.5 micrometres wide against 2 at 45 months (F171; Yuodelis 1986).

**Contour orientation.** In kittens with lids closed from birth, 90 of 98 cortical cells were
selective for orientation (F114; Sherk 1976), and macaques lid-closed from birth had an ordered
progression of orientation preference at 3 to 4 weeks (F114; Wiesel 1974). In ferrets, spontaneous
cortical activity 10 days before eye opening already predicts the later orientation map (F115; Smith
2018). Human newborns habituated to a grating tilted 45 degrees then look longer at its mirror
image, and tell static orientations apart when old and new are side by side but not one after the
other; no orientation-specific evoked potential is found at birth (F3; Slater 1988). The channel
needs input to last: in kittens it deteriorates under deprivation continued past 3 weeks (F116;
Crair 1998).

**Change, without direction except in reflex following.** Newborns look longer at a moving pattern
than at the same pattern still, and do not respond to a reversal of its direction of rotation (F26;
Slater 1985). At 3 to 5 weeks infants tell moving from static at 10 degrees per second or more and
do not tell opposite directions apart at any speed from 1 to 43 degrees per second; at 6 to 8 weeks
they do for adjacent regions, not for uniform left against right (F5; Wattam-Bell 1996a, 1996b). The
evoked response to a reversal of direction appears at a median of 74 days (F28; Wattam-Bell 1991).
The absence holds for looking tasks only: reflex following goes in the direction of the field from
birth (F26, correction). Whether the onset needs experience is unknown in humans; extra weeks of
vision did not advance it in preterm infants (F5, disagreement line). Species disagree. Ferret
cortex needs seen motion in an early window, and that experience matures weak biases already present
(F29, F112; Li 2008a). Mouse cortex has direction selectivity after dark rearing (F110; Rochefort
2011). Macaque cells are direction-biased at 6 days, less sensitive than adult cells (F28,
disagreement line).

**Two reflexes that hold the image steady.** First, rotation evokes compensating eye movements in 20
newborns; the study gives no newborn gain and reports immature dynamics (F14; Weissman 1989). In
darkness at 1 to 4 months the gain (eye speed over head speed) is 1.03 (F14, correction; Finocchio
1991). Second, newborns follow a drifting striped field at every speed to 40 degrees per second,
matching its speed up to 25 (F6, F27; Kremenitzer 1979). Rabbits kept in total darkness for 7 months
show the following response at first light at about two thirds of normal speed, and counter-rotation
at one third of normal amplitude (F84; Collewijn 1977). The strength is set by vision: dark-reared
cats stay at a gain of about 0.3 that later vision cannot change (F139; Harris 1981a, 1981b), and
people blind from birth show no convincing counter-rotation (F139; Sherman 1986). Through one eye,
following is one-sided until about 5 months (F7; Naegele 1982). Adults wearing left-right reversing
prisms fall to about 25 percent of normal gain within a week (F15; Gonshor 1976). The mechanisms
precede vision; their gain is set, and kept, by the image slip that remains.

**A heading signal from own turning (rats only).** Rat pups have head-direction cells at postnatal
day 11 to 12, three to four days before the eyes open. Preferred directions drift against the room
but keep fixed offsets to one another, and a visual landmark controls them within 24 hours of eye
opening (F51, F151, F52; Tan 2015). Cells that fire along a wall are present on first exploration at
day 16 to 18, after 1 to 3 days of open eyes (F54; Bjerknes 2014).

**Whole-image flow coupled to stepping.** Held above a projected surface, 48 newborns of mean age 93
hours made 8.6 stepping movements per minute when the pattern flowed as in forward travel, 5.5 when
it was static and 5.9 when it rotated (F37; Barbu-Roth 2009). A later study found the coupling not
clearly specific to the direction of travel (F37, disagreement line).

**Orienting to the most conspicuous region.** Infants under 5 days look longer at patterned than
plain surfaces (F2; Fantz 1963). Within 3 days they turn the eyes to a peripheral onset, sooner if
the central pattern has gone off (F2). At a median age of 9 minutes, 40 newborns turned eyes and
head to follow a moving high-contrast pattern (F152; Goren 1975). Infants whose visual cortex is
destroyed or absent still fix and follow (F153; Dubowitz 1986), so the reflex needs no recognition
stage behind it. Spontaneous newborn looking follows image size (F17; Slater 1990a).

**Binding and storage.** Newborns familiarised with two patterns, each one colour at one
orientation, look longer at a pattern that swaps the pairing (F4; Slater 1991). A novelty preference
acquired through one eye shows through the other, which rules out adaptation of the sensor (F4).
This follows minutes of exposure, not one glance.

**Regions.** The evidence is early in visual experience, not before it. Newborns treat separate
elements of like lightness as a group (F188; Farroni 2000). Three people aged 7, 13 and 29, tested 2
weeks to 3 months after treatment for blindness from birth, reported every region of uniform
luminance or hue as a separate item (two overlapping squares were three items) and counted correctly
once the shapes moved independently (F184, F93; Ostrovsky 2009). Newborns shown a patch textured
like its background and visible only through step-like motion afterwards treated its shape as
familiar (F178; Valenza 2007; one laboratory). Against uniform regions as the human unit:
3-month-olds treat two touching surfaces as one even when they differ in colour, texture and outline
(F189; Kestenbaum 1987). In the same study they treated two surfaces as separate when there was a gap
in depth between them, even when one overlapped the other fully in the image. Two further studies
from overlapping authors agree: looking at 3 months and reaching at about 5 months (Spelke 1989), and
reaching at 5 months (von Hofsten 1985); both also show splitting by separate movement. Which depth
cue the infants used is not stated, and no newborn test was found.

**Disputed, and not counted.**

- Inhibition of return in newborns rests on two papers from one laboratory that could not be read;
  the checked table says not to build on them (F11, F158; Valenza 1994).
- Longer looking at a patch expanding on a collision course (17.3 against 12.8 seconds, 20 newborns)
  is unreplicated; defensive blinks came on 18 of 480 presentations (F30; Orioli 2018).
- A bias to follow a top-heavy arrangement of dark blobs has two positive reports and one negative
  (F21; Goren 1975).
- Chicks hatched in darkness approach a patch that changes speed or starts moving without contact
  (F89; Mascalzoni 2010). In human newborns a preference for speed change appeared only after
  habituation (F10, disagreement line).
- After seeing one shape at several distances, newborns prefer a shape of different real size (F36;
  Slater 1990a). This is unreplicated and at odds with a null result at 6 to 20 weeks.
- Macaque cortex has an adult share of cells sensitive to the offset between the two eyes' images at
  day 6, after 6 days of seeing (F80; Chino 1997).

---------------------------------------------------------------------------

## 3. What is not there at the start, and how it arrives

Ages are the first appearance on the task named. A driver is given only where experience was
manipulated or differed between groups; elsewhere the order is known and the cause is not. The last
column names the mechanism of the paper that would have to do the learning. Gap numbers refer to
section 8.

| Human age | What arrives | Driver | Paper mechanism that would have to learn it |
|---|---|---|---|
| Within 1 hour of first patterned input (infants treated for cataract) | Finer grain (F172; Maurer 1999) | Patterned input is necessary (F172); in infants born early the pace follows age since conception, running slightly ahead (F1, correction) | None: nothing sharpens an extractor (gap 2) |
| 6 to 13 weeks | Direction of motion of a region not being followed, first relative to its neighbour and at slow speeds (F5, Wattam-Bell 1996b; F28, Wattam-Bell 1991) | Unknown in humans | None needed for tracked regions: the Transform's delta is signed |
| 2 to 3.5 months | Gaze shifts ahead to the next place in a regular alternation, within minutes (F13, F161; Haith 1988). Gaze lag behind an oscillating pattern falls from 170 to 70 ms by 3 months; gaze leads at 5 months (F45; von Hofsten 1996, 1997) | The regularity just seen | Transforms and prediction |
| 2 to 4 months | Leaving a held pattern when another appears (F155; Atkinson 1992) | Use contributes: preterm infants are ahead until about 16 weeks (F155, disagreement line; Hunnius 2008) | None: the selection policy is fixed (gap 6) |
| 2 to 4 months | Two co-moving regions on either side of an occluding region treated as one (F19, F180) | In 20 infants of 58 to 97 days it went with scanning of both regions, not with age (F19; Johnson 2008). Disputed at birth: not with smooth motion (Slater 1990b, known through later papers), yes with step-like motion, and with an ordinary display, in one laboratory (Valenza 2006; F41, correction) | Additive reification, which the paper names but does not specify (gap 5) |
| 3 to 6 months | Reliable inhibition of return (F159; Clohessy 1991) | Not tested | None |
| 10 to 19 weeks | Depth from two views (section 5) | Disputed | Not applicable |
| 16 weeks | Own passive displacement discounted before regions are grouped by motion (F150; Kellman 1987; one study) | Not tested | Transforms conditioned on own movement (gap 1) |
| 12 to 20 weeks | Gaze arrives ahead of a patch that passes behind an occluding region: almost never at 7 weeks, on 49 percent of passes at 16 to 20 weeks. Two minutes of the unoccluded path lifts 4-month-olds from 20 to 36 percent; the gain is gone after 30 minutes (F44 and its correction; Johnson 2003) | Seeing the whole path | A Transform that keeps predicting while the region is unseen |
| 3-4 to 6-7 months | A remembered place corrected for own eye movement (F20; Gilmore 1997) | Unknown: experience or maturation | A Transform conditioned on the action copy (gap 1) |
| 4.5 months | A region seen once alone is afterwards split out of a larger static region (F42; Needham 1998) | One prior view | None: no route from Concepts back to region formation (gap 4) |
| 4.5, 7.5, 11.5 months | Outline and extent, then pattern, then colour used to tell two things apart; colour months earlier once it has predicted an event (F47; Wilcox 1999) | Shown for colour, by training | Sculpting of a Concept's feature edges |
| About 6.5 to 7 months in infants; 10 to 18 months after late sight onset | Static grouping by alignment, junctions and overlap (F42, F94, F185; Ostrovsky 2009). Little recovery within a year in another patient group (F186; McKyton 2015) | Seeing, shown only in the people given sight late and untested in infants; motion-defined groups work first | None (gap 4) |
| 4 to 6.5 months, then 10 to 14 months, then adulthood | Items held at once: about 1, then 3, then about 4 (F164, Ross-Sheehy 2003; F165, Feigenson 2005; F163, Pylyshyn 1988) | Unknown; the limit counts groups (F48, disagreement line) | None: capacities are constants (gap 6) |
| About 8.5 months | Flow at the sides of the view used as a sign of own movement; fear at a visible drop in depth | Self-controlled travel, by random assignment to 15 days of it (F61, Uchiyama 2008; F62, Dahl 2013) | Transforms conditioned on the gait command; a valence signal |
| 8.5 months | A hidden place found from its relation to two landmarks (F66; Lew 2000) | Unknown | Relations in a Context |
| Adulthood (humans and monkeys) | Gains that link own movement to its sensed result are re-tuned (F140, Gonshor 1976; F128, Brooks 2015; F141, Martin 1996; F74, Rieser 1995) | Leftover error, within tens of movements to weeks | Sculpting; calibrated constants must stay adjustable |

Three drivers are established by manipulation: patterned input, a regularity just seen, and
self-controlled travel. In the travel study, infants who crept swayed with moving side walls more
than same-aged infants who did not (correlation .47 against .25). Non-crawlers randomly given 15
days of 10 minutes driving themselves in a powered cart rose from .39 to .52, while controls went
from .39 to .33 (F39, F61; Uchiyama 2008). Over a visible drop the trained infants' heart rate rose
by 3.1 beats per minute and the controls' fell by 2.1 (F62; Dahl 2013). What travel teaches is tied
to the posture it was learned in: 9-month-olds who avoid a risky gap when sitting go into it when
crawling (F63; Adolph 2000).

Whether the learner must move itself is disputed. Kittens carried passively through the same scene
as a walking partner failed depth-guided tasks (F70; Held 1963), but passively held kittens given
something moving to watch chose the shallow side of a drop more often (F70; Walk 1988; numbers
unchecked). The supported claim is narrower: attended visual change that is contingent on movement
is what teaches. Monkeys first shown an own limb at 35 days reach poorly and improve over 10 hours
of watching it (F23, F50; Held 1967).

---------------------------------------------------------------------------

## 4. The frame of reference and own movement

**Location is first held in sensor coordinates.** In a task with two targets flashed in sequence, 3-
to 4-month-olds aim their second eye movement at where the second target was on the retina, ignoring
their own first eye movement; 6- to 7-month-olds aim at its true place (F20, F64, F134, F157;
Gilmore 1997). This is one group's result, unreplicated and reported as a tendency ("more often"),
and experience was not manipulated. Adults still hold attention natively in eye coordinates: after
an eye movement, facilitation stays at the old retinal place for 100 to 200 ms, and memory for a
world-fixed place loses precision with each eye movement while memory for a retinal place does not
(F133; Golomb 2008).

**Other frames come later.** A place is held by its relation to two landmarks at 8.5 months, not at
6 (F66; Lew 2000). Compensation for own rotation without landmarks improves from 4 to 8 months, and
after passive rotation only 19-month-olds turn to the correct position (F68; Lepecq 1989). A place
is found from distant landmarks alone from about 25 months (F72; Ribordy 2013). Landmarks and the
record of own movement give no joint gain in precision at 4 to 8 years (F73; Nardini 2008). In rats
the order is heading before the eyes open, wall and place signals on first exploration, and a
regular metric lattice last. Rats reared without walls or corners had almost none of the lattice on
first exposure to a square enclosure (2 of 31 cells), though the normal onset age is disputed (F56;
Ulsaker-Janke 2023). An external frame is not the default for touch either: it needs vision after
early infancy (F75, correction).

What follows for the platform. A region's locus is its place on its own sensor array. Its egocentric
location is the relation between the body's own FeatureGroup, at the sensor origin, and the region:
Bearing +12 degrees, and Range 2.00 m if range is granted. A world-fixed fact is a relation between
two held regions: Bearing difference +20 degrees before and after a turn. The paper's "egocentric
and allocentric frames" are one relation mechanism with a different pair of members. No map is built
in, and no evidence asks for one.

**Signals of own movement that precede visual experience.** Two have evidence: a non-visual signal
of own rotation and the response that follows motion of the whole image (both in section 2). A third
is assumed here: a route that carries a copy of the movement command into sensory pathways. Evidence
on when that route forms is thin. In adult electric fish the command evokes a response opposite to
the input the fish's own discharge causes, and that response changes when the input changes (F127;
Bell 1981). In rats of 8 to 10 days feedback from waking limb movements is gated, origin untested
(F130; Tiriac 2014). Newborn humans in their first day turn the mouth less toward a touch on the
cheek from their own limb than toward one from outside (G12; Rochat 1997; unchecked). What the route
predicts is learned wherever that was tested.

**What is learned about the visual consequences.** The amount. Mice whose only visual experience was
image flow coupled to their own running developed cortical responses to a halt of flow during
running; mice reared with uncoupled flow did not (F88, F129; Attinger 2017). Reading those responses
as prediction errors is disputed (F88, disagreement line; Muzzu 2021); the dependence on coupled
rearing stands. When a load halved the head movement a command produced, monkey vestibular neurons
first responded as if the movement were external, then relearned in about 24 trials (F128; Brooks
2015). Which part of the flow means own movement is learned by self-controlled travel (F61; Uchiyama
2008). No entry shows the sign of the mapping being acquired in development: it is fixed in newts
and fish with a rotated eye, origin untested (F126; Sperry 1950), and in adult humans a reversed
mapping is the slowest thing to relearn (F142; Linden 1999).

**Telling self-caused image change from change in the world, by age.**

- Newborn. For rotation, the two reflexes counter part of the image shift instead of predicting it.
  How large a part at birth is not in the checked evidence: no newborn gain is reported (F14;
  Weissman 1989). To the extent the reflex gain is right, a newborn turned 10 degrees does not
  receive Bearing -10 on every region.
- 16 weeks. Infants moved passively in a chair around a stationary display look at it as little as
  stationary infants look at a stationary display, look more at a surface that really moves even
  when it does not shift relative to them, and join two visible regions only when the regions really
  move (F40, F150, F181; Kellman 1987). They did not move themselves, so a copy of a command cannot
  be the source; inertial and whole-image signals must be. This is one study, from 1987.
- 6 to 7 months. A remembered place is corrected for own eye movement (F20).
- About 8.5 months, after self-controlled travel. Flow at the sides of the view counts as own
  movement (F61).
- Adults. A displacement of a target made during an own eye movement is detected only when large,
  yet one third of a degree is detected if the target is absent for 50 to 300 ms after the eye
  lands. The authors read this as a visible scene being taken as stationary and re-found first, with
  the command copy as the fallback (F136; Deubel 1996). A patch's motion is seen with the image-wide
  flow pattern taken out (F147; Warren 2009). When the scene is sparse, a non-visual rotation signal
  is needed to judge heading (F144; Royden 1992). Visual landmarks and the record of own movement
  give no joint gain in precision at 4 to 8 years (F146; Nardini 2008).

What follows for the learner. Rotation can be handled at the start, by the whole-image shift, on the
visible view only. Translation cannot. At 4 to 6 months evoked responses are largest for uniform
translation and do not single out expansion (F145; Gilmore 2007), and infants of 3 to 6 months tell
two headings apart only when they differ by more than about 22 degrees (F38; Gilmore 2004). The
image change that a forward step causes must be learned, and section 8 explains why the paper's
Transforms cannot yet hold it.

---------------------------------------------------------------------------

## 5. Depth and range

The order in which depth cues become usable in humans, and what each needs:

| Cue | First usable | What it needs, and how firm it is |
|---|---|---|
| A coarse distance signal, enough to rescale image size | Newborn, after one session of seeing one shape at several distances (F36; Slater 1990a) | Unreplicated, with a null result at 6 to 20 weeks. Which cue supplies it is not in the checked evidence |
| Motion at a boundary: texture covered and uncovered | 2 months for a region's edge (F32; Johnson 2002), with one laboratory reporting a motion-defined shape at birth (F32, correction; Valenza 2007); 5 months for reaching to the nearer side (F182; Granrud 1984) | Relative motion in the image |
| Offset between two views | Absent at birth; first at a mean of 16 weeks, range 10 to 19 (F16, F34; Held 1980); 8 weeks by one looking method (F16, disagreement line) | Two aligned sensors, and concordant input to keep it (F81; Crawford 1984). What sets the onset is disputed: time since birth (preterm 4.07 months, term 3.78; F34; Jando 2012) or age since conception (F34, disagreement line; Weinacht 1999) |
| Own sideways movement (motion parallax) | Registered as image motion tied to own movement at 3.5 months (von Hofsten 1992); as depth at 16 weeks (F33; Nawrot 2009); used to choose the nearer of two regions at 6 months (Condry 2013) | Rises with age together with smooth pursuit (F33). Earlier onset in other species is disputed: see below |
| Static cues in one image: overlap, shadow, perspective | 5 to 7 months, disputed (F35; Yonas 1978) | The cues least recovered after early blindness (F97; McKyton 2015) |
| What a drop in depth means for own movement | The drop is registered before crawling (heart rate slows); fear and avoidance come only after weeks of self-controlled travel (F62; Dahl 2013) | Own travel, shown by random assignment |

Two facts from other species qualify this. The raw comparison of two views is wired early: macaque
cortex has an adult share of offset-sensitive cells at day 6, weeks before the animal uses them
(F80, F122; Chino 1997). And animals that walk on their first day stay off the deep side of a
visible drop within hours of first light, while dark-reared kittens walk onto it (F86; Walk 1961;
the original reports could not be read).

Motion parallax before visual experience (added 2026-12-17; these studies are not in the checked
table; each was read in full or in abstract as marked in the references).

- For. Dark-reared chicks of 24 hours chose the shallow side of a drop when image size was equated
  and parallax was presumably the only cue left, and chose at random when parallax was removed and
  only image size differed. The authors concluded that parallax is an innate cue and image size is
  not (Gibson and Walk 1960, as reported by Shinkman 1962). Newly hatched mantises judge distance
  from the image shift their own side-to-side head movement makes (Poteser 1995). In 250 chicks of 6
  to 24 hours, parallax without a solid-looking surface was sufficient for choosing the shallow side
  (Somervill 1971). One-eyed chicks avoided drops as well as two-eyed ones, with larger head
  movements (Hayashibe 1975).
- Against. Shinkman (1962) repeated the chick test, 24 hours old and dark-reared, removing the other
  cues one at a time. With both eyes 80 percent of first choices were shallow (25 trials); with one
  eye, 88 percent (8 trials); with one eye and focusing blocked by a drug, leaving parallax as the
  main cue, 54 percent (13 trials), which is chance, although 68 percent of the time was spent on
  the shallow side. He concluded that focusing is an innate cue and that the case for parallax is
  doubtful. The samples are too small to carry either conclusion: 7 of 8 against 7 of 13 is not a
  reliable difference (Fisher exact p = 0.17), and most chicks gave two trials each. Dark-reared rats
  showed no preference for either side in one later study (Saeki 1979), against the original report
  that they did (Walk 1957).
- Unclear. Chicks of 25 to 35 hours reared in dim light avoided a drop marked by parallax alone in
  30, 65 or 85 percent of cases, depending on how visible the surface pattern was (20 chicks in each
  condition; Tsuji 1974).

So some depth signal precedes visual experience in a species that walks on its first day, and
day-old chicks probably use parallax. Whether they do so before any visual experience is unsettled,
because the studies that favour it did not all establish darkness before testing. In humans nothing
found shows it before 3.5 months. Von Hofsten
(1992) add that reading distance from parallax needs a record of own movement and some calibration.

What follows for a robot whose depth camera and lidar deliver metric range directly:

1. Metric range at the first tick is more than any human start, though day-old chicks reared in the
   dark have some depth signal (Shinkman 1962). Either option below that grants it
   is a departure from the evidence and should be declared as one.
2. On the wording of the identity ruling (handing the learner a ready-made identity, thing, kind,
   label, mask or pose is a cheat) it is not a cheat so long as only the sensor's own array crosses
   the boundary: a range reading per sample is a measurement at a place, not a thing, a mask, a
   label or a pose. Applying the ruling is the author's call. One caution: in a simulator the range
   image is drawn from the scene's geometry, so a step from 1.60 m to 2.40 m is exact, and regions
   formed on range would trace each surface exactly. That is close to a mask.
3. A missing reading is an absent feature. The robot's depth camera is valid from 0.30 to 3.00 m;
   outside that, "no reading" is neither a value nor a change. The paper already allows for this: an
   expected feature that is absent lowers a match and never disqualifies it.

The options:

- Withhold range. Closest to the human start. Depth would then have to come from paired changes of
  Extent and Bearing under own movement, and nothing shows the paper's mechanisms can do that.
- Range as a third coordinate of the locus. It enters the Context as the body-to-region relation
  (Range 2.00 m) and its per-tick change (Range -0.25 m). It never forms regions and never counts as
  evidence about what a region is. Real size becomes a learned relation: Extent +15 together with
  Range -0.25 m on one tracked region. Recommended, with a range-blind comparison arm.
- Range also forms regions. This gives edges at steps in distance from the first tick, where in
  infants depth from two views is absent until about 16 weeks (F16; Held 1980), and in simulation it
  comes close to a mask.

In every option what range means is learned: Range to the surface ahead falls by 0.25 m per forward
step until a step produces no change. The grid-world learner's rate of predicting a step into a wall
does not fall with experience, so this cannot be assumed to work.

---------------------------------------------------------------------------

## 6. What this means for the platform's innate endowment

The platform defines the endowment as extractor set, calibrated ranges, noise floors, relation
vocabulary and attention lanes. Item by item:

| Today | Verdict | Change, and why |
|---|---|---|
| Locus is a cell of a world map | Change | A place on the sensor array (Column, Row). The human start is sensor coordinates, on one unreplicated study at 3 to 4 months (F20; Gilmore 1997) |
| Locations are binding-only: they decide what is bound and tracked and never count as evidence | Keep, relabel | Necessary on a body-fixed camera, where a 10-degree turn changes every region's Bearing by 10. But it is an innate given and not a finding: in rats, cells tolerant to position fail to develop without temporally continuous input (F82; Matteucci 2020), and in adult monkeys that tolerance is rewritten within an hour (F83; Li 2008b) |
| Segmenter: connected cells of identical character and colour | Change | Connected samples alike within measured noise; one partition per sensor, on luminance and colour together. Label it a unit kept for tractability: the evidence is weak and F189 (Kestenbaum 1987) stands against it |
| (none) | Add | A second, overlapping family of candidates: connected samples that changed while their surround did not (F178; Valenza 2007; one laboratory). It yields nothing when everything changes |
| Line-run family | Remove | A grid artefact; the orientation channel replaces it |
| Evidence channels: character, colour | Change | Luminance, colour bands and orientation, continuous, in noise units |
| Extent is not a channel | Change | At least a delta channel (Extent +15). Whether it is evidence: decision 9 |
| Change extractor | Keep | Continuous. Computed after the whole-image shift if decision 2 goes that way |
| Motion pairing: a vacated cell matched to a newly filled one | Demote | No looking task shows the direction of a single region registered at the start (F5, Wattam-Bell 1996a; F26, Slater 1985); only the whole-image following reflex is signed from birth (F27; Kremenitzer 1979). The sign comes from subtracting a tracked region's loci |
| Delta channels dx, dy with values -1, 0, +1 | Demote to continuous | Column and Row deltas, plus Range and Extent deltas |
| Relations: distance, 9-way direction, change in distance | Change | Per-axis differences and their per-tick changes (Bearing +20 degrees, Range +0.80 m). One distance number needs a hand-supplied rule joining degrees to metres; a 9-way direction is only the signs of the differences. No entry shows a relation between two held regions in use before experience; the earliest on record is direction of motion against a neighbouring region at 6 to 8 weeks (F5; Wattam-Bell 1996b). Relations stay as a design necessity |
| Motor FeatureGroup at the agent's cell | Change | It sits at the sensor origin and gains the Yaw reading and the whole-image shift |
| Salience is change only; static places score 0 | Change | Add contrast: newborns select among static patterns (F2; Fantz 1963) |
| Onsets and offsets rank above every change | Remove | Shown in adults only (F167; Yantis 1984). An onset is a change like any other. A sample that entered the view through own movement has no previous value and competes on contrast only (a definition; not in the checked evidence) |
| Ties broken in row-major order | Remove | In a camera image this means "top-left first" |
| Inhibition of return keyed to a place | Change | Keyed to the tracked region (decision 7) |
| Caps: 4 new bindings, 8 tracked | Keep as declared values, relabel | These are adult end points and not starting values (F163, Pylyshyn 1988; F164, Ross-Sheehy 2003). Values: decision 6 |
| Tracking gate: a region may re-attach within 1 cell for each tick since it was last seen | Remove | It was forced by deltas of -1, 0, +1. Overlap replaces it and needs no constant |
| An unseen track is suspended, rolled forward, and by default stays where it was | Demote | Persistence out of sight is learned (F44; Johnson 2003). A track ends when its region is not found, unless a learned Transform is predicting it; a track that leaves through the edge of the view ends. After Yaw +10 the last sensor locus is wrong by 10 degrees, so re-attaching on locus alone records false Transforms |
| A track dies at the arena edge | Remove | There is no arena |
| Lanes: map, motor | Change | One lane per sensor array, plus the body lane. Separate sensors keep separate maps (F119; Horton 1996) |
| Noise floors declared (half a cell; zero confusion) | Demote to measured | Burn-in |
| Lattice, palette and templates discovered in burn-in | Remove for the camera | A camera image has no exact recurrence to discover |
| Endowment declared once per world | Keep | One fixed endowment. Switching abilities on by stage would turn "cause unknown" into "matures by itself" and add a schedule that nothing in the theory learns |
| (none) | Add | Orientation channel, own-rotation reading, whole-image shift |

Every constant, and where its value would come from:

| Constant | Source of its value |
|---|---|
| Sample spacing | The sensor's own |
| Working grain (samples pooled into one) | A declared value, as the caps are. The evidence says that a coarse, uniform array is enough and gives one anchor: newborn grain of about 0.69 cycles per degree (F1, Brown 1986; F171, Yuodelis 1986), which is about 1.4 samples per degree. It must not be fitted to the workstation: one recording has to give the same regions on any machine |
| Tick | Regions linked at every sensor frame; a Transform recorded once per command (decision 8) |
| Noise of each channel | Measured in burn-in, with body and scene still |
| Span of each channel | Smallest and largest values seen in burn-in |
| "Alike" limit for regions, and "changed" limit for a sample | Derived from noise and span: a difference counts as alike when it is more probable as two readings of one value than as two unrelated values in the span. With luminance noise 5 over 0 to 255 this is about 16 units; with range noise 0.02 m over the depth camera's 2.70 m, about 0.08 m. With zero noise it reduces to today's "identical value" |
| Salience of a region | Contrast and change in noise units, counted only over samples beyond the limit, so a still region scores 0 from noise whatever its Extent. Larger regions scoring higher fits newborn looking, which follows image size (F17; Slater 1990a) |
| Number of orientation steps | From measured noise: the platform's existing rules take one step to be twice the noise, and admit a continuous channel only when its span is at least eight times the noise. Newborns separate a 45-degree tilt from its mirror image (F3; Slater 1988) |
| New bindings per selection | 1: winner-take-all read literally |
| Selections per tick; tracked regions | Declared values (decision 6), never "as many as fit in the tick" |
| Link across ticks | No constant: at least one shared sample |
| Return time for inhibition of return | No constant: release on change |
| Whole-image shift | No gain constant: it is measured from the image, in samples. How it is computed is not in the checked evidence |
| Yaw to image shift; command to image shift; their sign | Not constants: learned Transforms on the body's FeatureGroup, kept adjustable (F140; Gonshor 1976). No entry shows the sign being acquired in development (F126; Sperry 1950), so learning it is a design choice |
| Depth-to-colour registration | A declared given, or a gap (decision 4) |
| Burn-in length | The existing rule: it ends when nothing new has appeared for a stretch as long as the recency window, a constant the platform already has |
| Motor alphabet | The gait command set |

Burn-in should measure noise and span, and nothing else. A tracking gate or a range of deltas cannot
come from burn-in, because each could be read only from displacements that a tracker already holding
those values can see. Registration between sensors and the gains of own movement are what the
evidence classes as learned and kept adjustable (F100, Wallace 2004; F140, Gonshor 1976); calling
them calibration would add a second learner outside the theory.

---------------------------------------------------------------------------

## 7. What this means for the robot experiments

Robot facts used here come from the environment survey beside this directory
(research/egocentric-perception/environments/00-options.md): a depth camera of 640 by 400 samples
over 71 by 46 degrees, valid from 0.30 to 3.00 m, at 5 to 15 frames per second; a 2-D lidar ring
covering 360 degrees; and the action set that survey takes as the target, forward 0.25 m, turn left
10 degrees and turn right 10 degrees, with the robot's stock walking command taking about 1 second
per step. For readable numbers the examples pool samples to 1 degree, so the view is 71 by 46
samples, Bearing is the Column offset from the centre, and positive is to the right.

**The extractor set, per sensor.**

- Colour camera. Per sample: Luminance, Red, Green, Blue; Change against the previous tick; Contrast
  with adjacent samples; Orientation where there is a luminance step. Per region: the mean of each
  value, its border orientations, its Extent and its locus. Automatic exposure and white balance
  should be off. They change every sample's value with no change in the scene, and white balance
  hands over a colour normalisation that needed experience in the one rearing study on the point
  (F99; Sugita 2004; unreplicated). One unchecked entry points the other way for exposure: the
  pupil's reflex to light is present in every infant by 35 weeks from conception (G22; Robinson
  1990; unchecked).
- Depth camera. Per sample: Range, or nothing. Under the recommended option a region of the colour
  array takes one Range value from its own samples, as the third coordinate of its locus. No regions
  are formed on range.
- 2-D lidar. An ordered ring of range samples whose index is a Bearing. Range is its only value, so
  its units could only be runs of alike range (samples 40 to 75 at Range 1.9 to 2.1 m make one run,
  Extent 36): region formation on range, with no human counterpart. If admitted it is its own lane
  with its own FeatureGroups, not bound to camera regions (decision 3).
- Inertial sensor. The rotation rate over the tick: Yaw +10 degrees. Roll and pitch rates are
  readings of the same kind. Gravity and linear acceleration as starting signals are not in the
  checked evidence. Fused orientation, odometry and position are finished computations and stay
  outside the learner; a pose is a hand-over of the kind the identity ruling excludes.
- Gait command. A copy of the command just issued: motor = forward, turn-left or turn-right.

**What one tick's FeatureGroups contain.**

1. The body's FeatureGroup, at the sensor origin: motor, Yaw, and the whole-image shift.
2. One FeatureGroup per attended region. Evidence channels: Luminance, Red, Green, Blue,
   Orientation. Not evidence: the locus (Bearing, Elevation, Range) and Extent.
3. Relations in the Context: body to region (Bearing, Elevation, Range) for each held region, and
   region to region as per-axis differences.
4. For each tracked region, a Transform holding the per-tick change of every channel, of the locus,
   of Extent and of its relations.

**Worked example 1: a turn of 10 degrees to the right.** At tick t two regions are held. Region A:
Luminance 140, Red 150, Extent 55, at Bearing +12, Elevation -4, Range 2.00 m. Region B: Luminance
90, Red 60, Extent 340, at Bearing -8, Elevation +2, Range 2.80 m. The relation A to B is Bearing
+20, Elevation -6, Range -0.80 m. The command turn-right is issued.

At tick t+1 every static region sits 10 degrees further left. A strip 10 degrees wide has left the
view on the left, and a strip of never-seen content 10 degrees wide (14 percent of the view) has
entered on the right.

- The body's FeatureGroup reads motor = turn-right, Yaw +10, whole-image shift Bearing -10.
- With the shift removed before linking (decision 2, recommended): A is expected at +12 - 10 = +2
  and is found there; B is found at -18. Their Transforms read Bearing 0, Range 0, Extent 0,
  Luminance 0, and the relation A to B is unchanged at Bearing +20. The turn is recorded once, on
  the body's Concept, in a Context holding motor = turn-right: Yaw +10, whole-image shift -10. That
  is one Transform on one Concept, and the next turn tests it.
- A region that moved by itself shows up as the remainder. Region C moves 2 degrees left during the
  turn: its raw change is Bearing -12 and its change after the shift is Bearing -2.
- With the shift recorded but not removed: A and B each record Bearing -10, every Concept needs its
  own copy of the same Transform, and a region first met during a turn has none.
- With no shift at all: region A, 5 degrees wide, lands 10 degrees from where it was, shares no
  sample with its old place, and its link ends. If another region now covers Bearing +10 to +14 the
  link goes to it and a false Transform such as Bearing 0, Red -90 is recorded.
- The entering strip has no previous values: no change score, and it competes on contrast.
- On a 360-degree lidar ring the same turn only rotates the sample order by 10 samples. Nothing
  leaves and nothing enters.

**Worked example 2: a step of 0.25 m forward.** No single shift fits the image, so the body's
FeatureGroup reads motor = forward, Yaw 0, whole-image shift 0. Three static cases:

- Region E at Bearing +20, Range 2.00 m, Extent 55: Bearing +2.8, Extent +15, Range -0.23 m in a
  straight line (-0.25 m if the camera reports distance along its viewing axis).
- Region D at Bearing +20, Range 0.50 m: Bearing +17.9, Extent times 3.2, and a new range of 0.28 m.
  Its centre is now at Bearing +37.9, outside the 35.5 degrees the camera sees to each side, and below
  the 0.30 m limit, so this region is lost. At 1.00 m the change is Bearing +6.4, and the region stays.
- Two regions at Bearing +10 and +25, both at Range 1.00 m: 15.0 degrees apart before, 19.5 after. A
  relation between two held static regions is unchanged by a turn but not by a step.

The learner can record, for E's Concept in a Context holding motor = forward, the Transform Bearing
+2.8, Range -0.23, Extent +15. It predicts correctly only when the same Concept recurs at nearly the
same Bearing and Range. A region at Bearing +20 and 1.00 m, under the same command, changes Bearing
more than twice as much (+6.4). The
rule that covers both depends on each region's own locus and not on its Concept: gap 1 in section 8.

The step also strains the link. At one view per command, E keeps its overlap link only if it is
wider than about 2.6 degrees. The 0.25 m step is a simulator default. The robot's stride is at most
0.065 m per one-second step, so 0.25 m takes about 4 to 6 steps and 19 to 94 frames. One stride of
0.065 m moves E by Bearing +0.7 and Range -0.06 m, and one frame moves it by much less than the
"changed" limit of section 6. Linking frame by frame is easy; a change recorded per frame would be
lost in noise. Both facts bear on decision 8.

The coordinates matter as much as the size of the step. A depth image reports distance from the camera
plane (the simulator documents this; the robot's camera is unchecked), which is Forward and not
straight-line Range. In that reading a step is one shared change, -0.25 m for every still region, with
no conversion. Only the sideways coordinate, Right, has to be computed from Forward and Bearing. A
turn is shared in Bearing and uneven in Forward. If the turn is removed first (decision 2), every still
region reads Forward -0.25 and Right 0 after a step, a turn, or both. This assumes a camera on the
turning axis: mounted 0.10 m ahead of it, a 10-degree turn reads -12.0 at 0.50 m and -10.5 at 2.00 m.

**Conditions for the experiments.**

- Only sensor arrays, the raw rotation rate and the command copy cross the boundary. No masks,
  poses, identifiers, kind labels, fused orientation or map.
- No flat-colour rendering. A surface drawn in one exact colour turns (Red 150, Green 90, Blue 60)
  into an identity token: the cheat named in the identity ruling, by another route. Use scanned real
  surfaces or recordings, and a real sensor's measured noise, since every "measured" limit in
  section 6 follows from it.
- Recordings carry no command copy. They can exercise items 1 to 10 of the innate set, and they
  correspond to the passively moved infant at 16 weeks (F150; Kellman 1987). They cannot teach what
  the learner's own commands do, which in humans needs self-controlled travel (F61, Uchiyama 2008;
  F62, Dahl 2013).
- In head-camera recordings at home, infants of 1 to 3 months have one recurring kind of pattern,
  close (mostly within 2 feet) and from very few sources, in view for about 15 minutes of each
  waking hour, and their frames are more often high in contrast with few edges (F173; Jayaraman
  2015). Ordering the learner's input that way is a choice about input, not about the endowment.
- The robot's own legs may be in view, as regions that move with every gait command. The link
  between an own limb and its seen movement is learned by watching it (F50; Held 1967). The same
  Transforms apply; nothing special is added.
- Nothing here repairs the known failure in the grid worlds, where the next Location of a region
  that moves by itself is predicted at chance. Humans get that from the regularity just seen, within
  minutes, from 2 to 3.5 months (F13, F161; Haith 1988). With rotation removed, static regions will
  score "no change" correctly by default, so a Location score pooled over all regions would rise
  while movers are predicted no better. Movers should be scored separately.

---------------------------------------------------------------------------

## 8. Gaps in the theory this exposes

The first six are things that arrive after the start in humans or animals, from experience where
that was tested, and for which the paper has no mechanism, or only a named one. The last three are
places where an egocentric view strains a definition.

1. **A rule that holds for every region whatever its Concept, and depends on the region's own
   locus.** Mice acquire the visual result of own movement from coupled experience (F129; Attinger
   2017). Human infants discount own displacement at 16 weeks while passively moved (F150; Kellman
   1987) and correct a remembered place by 6 to 7 months (F20; Gilmore 1997), cause untested in
   both, and they tune which flow means own movement by travel (F61; Uchiyama 2008). The paper holds
   Transforms per Concept in a Context, as point-value deltas, and says that a newly acquired
   Concept with no Transforms yields no prediction. One 0.25 m step changes Bearing by +2.8 for a
   region at 2.00 m and +6.4 for one of the same Concept at 1.00 m, both starting at Bearing +20. The
   locus is binding-only, so a Transform cannot be conditioned on it. Holding locations in metres
   removes this dependence on place (section 7) but not the separate learning for each Concept. Abstraction across Concepts that predict alike is the only
   candidate, and it is untested; the grid-world result gives no sign that it works.
2. **Nothing creates, sharpens or re-weights an extractor channel from input.** Grain improves
   within an hour of patterned input (F172; Maurer 1999). Orientation tuning decays without input
   (F116; Crair 1998). In ferrets direction selectivity matures only with visual input in an early
   window (F112; Li 2008a). The paper fixes the extractor set. Burn-in is the platform's only
   precedent, and it runs once.
3. **Nothing registers two sensor arrays.** Two maps of one space are aligned by activity they
   share, before vision when a shared source exists (F104; Triplett 2009), and stay aligned only
   with concordant input (F81; Crawford 1984). Through the two eyes, preferred orientation differs
   by about 28 degrees until shared vision aligns it (F121; Chang 2020). Between senses, people
   newly given sight could not pick out by sight a shape just felt and could within days (F95; Held
   2011; the reading is disputed), and cats reared without visual cues do not combine sight and
   sound (F100; Wallace 2004). The paper binds by co-location and has no mechanism that learns
   co-location.
4. **No route from learned Concepts back to region formation.** At 4.5 months a region seen once
   alone is afterwards split out of a larger static region (F42; Needham 1998), and people newly
   given sight came to use static grouping after 10 to 18 months (F185; Ostrovsky 2009). The paper
   sets learned influences on selection aside.
5. **Joining separated regions that move together is named but not specified.** Additive reification
   says parts that keep the same relation and the same Transforms become one Concept. The evidence
   adds two constraints: joining went with scanning of both regions, in one sample (F19; Johnson
   2008), and the shared change must be a displacement, since 4-month-olds do not join regions that
   only flash or change colour together (F180; Jusczyk 1999).
6. **Nothing grows a capacity or changes the selection policy.** Items held grow from about 1 to
   about 4 (F164, Ross-Sheehy 2003; F165, Feigenson 2005). Leaving a held pattern under competition
   arrives at 2 to 4 months and use contributes (F155; Atkinson 1992). Four-month-olds learn within
   a session to stop turning to a cue that predicts a target on the other side (F156; Johnson 1995).
   The evidence points to grouping as the route: 14-month-olds exceed three when the array splits
   into groups (F48, disagreement line).
7. **A Context cannot recur under own movement as defined.** The paper makes a new Context whenever
   a relation changes. In an egocentric view the body-to-region Bearing and Range of every held
   region change on every tick of own movement. Humans hold such mappings per effector and per kind
   of movement and select between them by situation; two calibrations were kept for more than 27
   months (F141; Martin 1996). How a Context is matched across own movement is not specified.
8. **Timing is fixed.** Which signals count as one moment starts permissive in infants, who notice a
   sight and a sound out of step only at 350 to 450 ms against 65 to 112 ms in adults (G18;
   Lewkowicz 1996; unchecked), and the window narrows into adolescence. Adults shift what they judge
   simultaneous after minutes of a fixed lag, and after adapting to a delayed result of a key press
   they see an undelayed result as coming before the press (G19; Fujisaki 2004; Stetson 2006;
   unchecked). The paper has one tick. This gap leans only on unchecked entries.
9. **No valence signal is declared for the robot.** Learning what a drop in depth means (F62; Dahl
   2013) presupposes one.

---------------------------------------------------------------------------

## 9. Decisions for the author

**1. Does the robot get metric range, and where does it enter?**

- Options: (a) withhold it; (b) a third coordinate of the locus, used for relations only; (c) also
  in region formation.
- Evidence: day-old chicks reared in the dark choose the shallow side of a drop (Shinkman 1962), but
  no human start includes metric range, and depth from two views arrives at about 16 weeks
  (F16; Held 1980). A coarse distance signal at birth rests on one unreplicated study (F36; Slater
  1990a). Nothing checked shows that early range harms learning. For (c): at 3 months a gap
  in depth separates two surfaces while a difference in colour or texture does not (F189;
  Kestenbaum 1987). Against (c): that is 3 months of seeing, not the start, and in simulation it
  approaches a mask.
- Recommendation: (b), declared as a departure beyond the human start, with a range-blind arm. That
  arm can test for depth from parallax only if a sideways command is added, and the paper has nothing
  that turns the size of a change into a distance for a region seen for the first time.
- Within (b), which coordinates: Bearing with straight-line Range, or Bearing with Forward and Right in
  metres. Recommendation: run both on the same data, after the turn is removed. If only metres works,
  the coordinates were the obstacle; if neither works, the obstacle is that each Concept learns the
  same thing separately. Against calling metres innate: no human evidence. For: chicks use the metric
  shape of an enclosure however their cage was shaped (Chiandetti 2008).

**2. What is done with the whole-image shift?**

- Options: (a) nothing; (b) report it on the body's FeatureGroup only; (c) also remove it before
  change detection and before linking regions across ticks, on the visible view only.
- Evidence: the following reflex and counter-rotation precede vision (F27, Kremenitzer 1979; F84,
  Collewijn 1977), and in the newborn they act before any feature is extracted, by turning the eye.
  A perceptual discount is shown only at 16 weeks (F150; Kellman 1987) and in adults (F136, Deubel
  1996; F147, Warren 2009). The gain is not given (F139; Harris 1981a). Without (c) a 10-degree jump
  ends the link of every region narrower than 10 degrees, and the learner starts below the human
  start. Against (c): change, regions, selection and tracking all come to rest on one new
  computation whose method is a design invention.
- Recommendation: (c), recorded as a translation of an eye reflex to a fixed camera. Record the
  remainder as each region's change, and the shift once on the body's FeatureGroup, beside Yaw.
  Expect leftover slip. Pitch, roll and bounce of a legged gait are not covered and not in the
  checked evidence.

**3. Is the lidar in the first experiments?**

- Options: (a) out; (b) its own lane, not registered to the camera; (c) registered to the camera.
- Evidence: there is no human counterpart. The nearest entries are cells that fire at a wall on
  first exploration in rat pups, dependence on vision untested (F54; Bjerknes 2014), and a map of a
  ring of contact sensors that follows the sensor array itself in newborn mice (G13; Van der Loos
  1973; unchecked).
- Recommendation: (a) first, then (b). It is the cleanest place to study turning, because nothing
  leaves a 360-degree ring.

**4. May factory registration of depth to colour be used?**

- Options: (a) accept it as a declared given; (b) require the learner to acquire it, which no
  mechanism does (gap 3).
- Evidence: within one sense, registration forms before vision from shared activity (F104; Triplett
  2009), an adult share of two-eye cells is present after 2 days of seeing (F122; Wiesel 1974), and
  it survives only with concordant input (F81; Crawford 1984). Even so, the two eyes' preferred
  orientations start about 28 degrees apart and need shared vision to align (F121; Chang 2020).
  Between senses the record is disputed (F95, Held 2011; F24).
- Recommendation: (a) for the one device, stated as a departure; do not extend it to the lidar.

**5. How does a region carry orientation?**

- Options: (a) leave orientation out; (b) take it on the region's border, for example the share of
  border samples at each orientation step (the number of steps comes from measured noise, section
  6).
- Evidence: after position, orientation is the best-supported built-in feature (F114; Wiesel 1974),
  coarse in newborns (F3; Slater 1988). It belongs to a contour; a uniform region has none inside.
  How a region carries it is not in the checked evidence.
- Recommendation: (b). Without it two regions equal in luminance, colour and Extent but different in
  outline are the same to the learner.

**6. What are the capacity values?**

- Options: (a) keep 4 new and 8 tracked; (b) 1 new binding per selection, with the number of
  selections per tick and the tracked cap as declared values; (c) 1 new and 1 tracked.
- Evidence: no newborn value exists. About 1 isolated item is held at 4 to 6.5 months, in a task
  that may overstate (F12, F164; Ross-Sheehy 2003); 3 at 10 to 14 months (F165; Feigenson 2005);
  adults track up to 5 of 10 (F163; Pylyshyn 1988). These count separated items, not uniform
  regions, and the limit counts groups (F48, disagreement line). With one tracked region no relation
  between two external regions exists.
- Recommendation: (b), labelled as declared values. Keep 8 tracked as the default so that relations
  are exercised, and run 1 as an arm.

**7. What form does inhibition of return take?**

- Options: (a) keyed to a place; (b) keyed to the tracked region and released when that region
  changes; (c) dropped.
- Evidence: at birth it is disputed, and it is reliable at 3 to 6 months (F159; Clohessy 1991). In
  adults the tag attaches to places in a scene that stays on (F160; Klein 1999). A tag that travels
  with a region is not in the checked evidence. On a body-fixed camera a tag keyed to a sensor place
  no longer sits on the same region after any own movement.
- Recommendation: (b), as a carry-over the paper asks for, with a note that the evidence does not
  place it at the start.

**8. How many frames per gait command?**

- Options: (a) one view per command, so consecutive views differ by 10 degrees or 0.25 m; (b) every
  sensor frame is a tick, 5 to 15 per one-second gait step; (c) link regions at every frame, and record
  one Transform per command.
- Evidence: chicks learned to recognise a shape across views only when its image changed slowly and
  smoothly (F82; Wood 2016). Newborn pursuit keeps pace to 19 degrees per second (F27; Kremenitzer
  1979).
- Recommendation: (c). Frame-rate linking keeps narrow regions from being lost, and a change per
  command is large enough to rise above the noise. Under (b) the changes shrink and the spread across
  one patch of space stays about 2 to 1, so nothing is gained in learning. (c) also matches the paper's
  timeline, which advances when relations change and not at regular intervals. In a stepped simulator,
  render the views in between.

**9. Is Extent evidence about what a region is?**

- Options: (a) a delta channel only; (b) also matching evidence.
- Evidence: newborn looking follows image size (F17; Slater 1990a), and outline and extent are the
  first surface features used to tell two things apart, at 4.5 months (F47; Wilcox 1999). But Extent
  changes with own approach exactly as position does.
- Recommendation: (a), revisited once range is in.

**10. Where does a rule that is true of every region live (gap 1)?**

- Options: (a) on the body's Concept; (b) reached by Abstraction across Concepts; (c) a new place in
  the theory that lets a Transform depend on a region's own locus.
- Evidence: infants discount own displacement by 16 weeks while passively moved (F150; Kellman
  1987). Whether that is learned was not tested, and the evidence does not say how it is done.
- Recommendation: a theory decision. With decision 2(c) the turn already sits on the body's Concept
  as one Transform; the forward step is the open case and the first thing to test.

**11. Smaller choices, each with a recommended default.**

- An innate turn toward the selected region. Among the best-supported reflexes (F152, Goren 1975;
  F153, Dubowitz 1986), but it is action selection, and on a body-fixed camera it needs the learned
  mapping from command to image shift. Leave it out of perception.
- A summed heading. Present before vision in rat pups (F51; Tan 2015). Leave it out: next-tick
  prediction does not need it.
- Salience that reads prediction results, so that only unpredicted change draws selection. Support
  is thin (F150; Kellman 1987) and the paper sets it aside. Leave it out.
- Unseen tracks. End them (section 6). This reverses a rule the platform's specification settled
  deliberately: suspend an unseen track, do not end it.

---------------------------------------------------------------------------

## 10. Where the evidence is disputed or silent

Disputed:

- Whether seen motion instructs direction selectivity or only permits it, and whether the human
  onset at 6 to 13 weeks needs experience at all (F5, Wattam-Bell 1996a; F29 and F112, Li 2008a).
- What sets the onset of depth from two views: time since birth (F34; Jando 2012) or age since
  conception (F34, disagreement line; Weinacht 1999).
- Whether newborns join co-moving regions across a gap (F41; Valenza 2006 against Slater 1990b and
  Johnson 2008).
- Inhibition of return at birth (F158; Valenza 1994).
- Whether the learner must move itself (F70; Held 1963 against Walk 1988).
- Whether people given sight late ever acquire static grouping (F94, Ostrovsky 2009, against F186,
  McKyton 2015).
- Whether pooling local motions into one whole-image direction survives early deprivation: a deficit
  (F194; Ellemberg 2002), or intact pooling with impaired selection (F98; Orlov 2026). This bears
  directly on the whole-image shift.
- Whether the responses of coupled-reared mice are prediction errors (F88; Attinger 2017 against
  Muzzu 2021).

Silent (not in the checked evidence):

- A newborn value for how many regions are held, and any capacity counted in regions.
- How the whole-image following response is computed, and how content that enters the view through
  own movement is scored.
- Pitch, roll and bounce of a walking body; gravity and linear acceleration as starting signals.
- Any human counterpart of a ring of range readings, and how a missing reading is treated.
- Whether any starting limit (coarse grain, no range, one held item) helps learning. The order of
  arrival is known; a benefit of that order is not.
- When signals for which side owns an edge (F196; Zhou 2000), enhancement inside a figure (F197;
  Lamme 1995) and body-centred coding of walls (F58; LaChance 2019) first appear. All are adult
  findings.
- Which species is the model. The human schedule belongs to a species that does not travel for about
  8 months; the robot travels at its first tick. Animals that walk on day one avoid a visible drop
  within hours of first light (F86; Walk 1961), and chicks that had never seen overhead motion ran
  from a fast-expanding overhead patch on first exposure to it (F85; Hebert 2019).
- The 34 G entries were researched once and not independently checked. Nothing in the innate set
  rests on one.

---------------------------------------------------------------------------

## 11. References

Taken from the notes files in this directory. A letter after a year (1990a, 1990b) separates two
papers cited above under the same surname and year. "Model in the paper excluded" means only the
human or animal result is used. "Not read directly" means the notes know the paper through later
papers. Studies named above only by an entry id and its correction or disagreement line are listed
in the notes file that the checked table names for that entry.

- Adams RJ, Courage ML, Mercer ME (1994). Systematic measurement of human neonatal color vision.
  Vision Res 34(13):1691-1701. PMID 7941376.
  https://pubmed.ncbi.nlm.nih.gov/7941376/
- Adolph KE (2000). Specificity of learning: why infants fall over a veritable cliff. Psychological
  Science 11(4):290-295. PMID 11273387.
  https://pubmed.ncbi.nlm.nih.gov/11273387/
- Atkinson J, Hood B, Wattam-Bell J, Braddick O (1992). Changes in infants' ability to switch visual
  attention in the first three months of life. Perception 21:643-653. PMID 1488267.
  https://pubmed.ncbi.nlm.nih.gov/1488267/
- Attinger A, Wang B, Keller GB (2017). Visuomotor coupling shapes the functional development of
  mouse visual cortex. Cell 169:1291-1302. PMID 28602353. [model in the paper excluded]
  https://pubmed.ncbi.nlm.nih.gov/28602353/
- Barbu-Roth M, Anderson DI, Despres A, Provasi J, Cabrol D, Campos JJ (2009). Neonatal stepping in
  relation to terrestrial optic flow. Child Development 80(1):8-14. PMID 19236388.
  https://pubmed.ncbi.nlm.nih.gov/19236388/
- Bell CC (1981). An efference copy which is modified by reafferent input. Science 214:450-453. PMID
  7291985.
  https://pubmed.ncbi.nlm.nih.gov/7291985/
- Bjerknes TL, Moser EI, Moser MB (2014). Representation of geometric borders in the developing rat.
  Neuron 82(1):71-78. PMID 24613417.
  https://pubmed.ncbi.nlm.nih.gov/24613417/
- Bock AS, Binda P, Benson NC, Bridge H, Watkins KE, Fine I (2015). Resting-state retinotopic
  organization in the absence of retinal input and visual experience. J Neurosci 35:12366-12382.
  PMID 26354906.
  https://pubmed.ncbi.nlm.nih.gov/26354906/
- Brooks JX, Carriot J, Cullen KE (2015). Learning to expect the unexpected: rapid updating in
  primate cerebellum during voluntary self-motion. Nat Neurosci 18:1310-1317. PMID 26237366.
  https://pubmed.ncbi.nlm.nih.gov/26237366/
- Brown AM, Yamamoto M (1986). Visual acuity in newborn and preterm infants measured with grating
  acuity cards. Am J Ophthalmol 102:245-253. PMID 3740187.
  https://pubmed.ncbi.nlm.nih.gov/3740187/
- Brown AM, Lindsey DT, Cammenga JG, Giannone PJ, Stenger MR (2015). The contrast sensitivity of the
  newborn human infant. Invest Ophthalmol Vis Sci 56(1):625-632. PMID 25564453.
  https://pubmed.ncbi.nlm.nih.gov/25564453/
- Chang JT, Whitney D, Fitzpatrick D (2020). Experience-dependent reorganization drives development
  of a binocularly unified cortical representation of orientation. Neuron 107:338-350. PMID
  32428433.
  https://pubmed.ncbi.nlm.nih.gov/32428433/
- Chiandetti C, Vallortigara G (2008). Is there an innate geometric module? Effects of experience with
  angular geometric cues on spatial re-orientation based on the shape of the environment. Anim Cogn
  11:139-146. PMID 17629754. [abstract read; used for its result only]
  https://pubmed.ncbi.nlm.nih.gov/17629754/
- Chino YM, Smith EL, Hatta S, Cheng H (1997). Postnatal development of binocular disparity
  sensitivity in neurons of the primate visual cortex. Journal of Neuroscience 17(1):296-307. PMID
  8987756.
  https://pubmed.ncbi.nlm.nih.gov/8987756/
- Clohessy AB, Posner MI, Rothbart MK, Vecera SP (1991). The development of inhibition of return in
  early infancy. J Cogn Neurosci 3:345-350. PMID 23967814.
  https://pubmed.ncbi.nlm.nih.gov/23967814/
- Collewijn H (1977). Optokinetic and vestibulo-ocular reflexes in dark-reared rabbits. Exp Brain
  Res 27:287-300. PMID 301828.
  https://pubmed.ncbi.nlm.nih.gov/301828/
- Condry K, Yonas A (2013). Six-month-old infants use motion parallax to direct reaching in depth.
  Infant Behav Dev 36(2):238-244. PMID 23454425. [abstract read]
  https://pubmed.ncbi.nlm.nih.gov/23454425/
- Crair MC, Gillespie DC, Stryker MP (1998). The role of visual experience in the development of
  columns in cat visual cortex. Science 279:566-570. PMID 9438851.
  https://pubmed.ncbi.nlm.nih.gov/9438851/
- Crawford ML, Smith EL, Harwerth RS, von Noorden GK (1984). Stereoblind monkeys have few binocular
  neurons. Invest Ophthalmol Vis Sci 25:779-81. PMID 6735641.
  https://pubmed.ncbi.nlm.nih.gov/6735641/
- Dahl A, Campos JJ, Anderson DI, Uchiyama I, Witherington DC, Ueno M, Poutrain-Lejeune L,
  Barbu-Roth M (2013). The epigenesis of wariness of heights. Psychological Science 24(7):1361-1367.
  PMID 23722981.
  https://pubmed.ncbi.nlm.nih.gov/23722981/
- Deubel H, Schneider WX, Bridgeman B (1996). Postsaccadic target blanking prevents saccadic
  suppression of image displacement. Vision Res 36:985-996. PMID 8736258. [model in the paper
  excluded]
  https://pubmed.ncbi.nlm.nih.gov/8736258/
- Dubowitz LM, Mushin J, De Vries L, Arden GB (1986). Visual function in the newborn infant: is it
  cortically mediated? Lancet 1:1139-1141. PMID 2871388.
  https://pubmed.ncbi.nlm.nih.gov/2871388/
- Ellemberg D, Lewis TL, Maurer D, Brar S, Brent HP (2002). Better perception of global motion after
  monocular than after binocular deprivation. Vision Research 42(2):169-179. PMID 11809471.
  https://pubmed.ncbi.nlm.nih.gov/11809471/
- Fantz RL (1963). Pattern vision in newborn infants. Science 140:296-297. PMID 17788054.
  https://pubmed.ncbi.nlm.nih.gov/17788054/
- Farroni T, Valenza E, Simion F, Umilta C (2000). Configural processing at birth: evidence for
  perceptual organisation. Perception 29(3):355-372. PMID 10889944.
  https://pubmed.ncbi.nlm.nih.gov/10889944/
- Feigenson L, Carey S (2005). On the limits of infants' quantification of small object arrays.
  Cognition 97(3):295-313. PMID 16260263.
  https://pubmed.ncbi.nlm.nih.gov/16260263/
- Feldheim DA, Kim YI, Bergemann AD, Frisen J, Barbacid M, Flanagan JG (2000). Genetic analysis of
  ephrin-A2 and ephrin-A5 shows their requirement in multiple aspects of retinocollicular mapping.
  Neuron 25:563-574. PMID 10774725.
  https://pubmed.ncbi.nlm.nih.gov/10774725/
- Finocchio DV, Preston KL, Fuchs AF (1991). Infant eye movements: quantification of the
  vestibulo-ocular reflex and visual-vestibular interactions. Vision Res 31(10):1717-1730. PMID
  1767493.
  https://pubmed.ncbi.nlm.nih.gov/1767493/
- Fujisaki W, Shimojo S, Kashino M, Nishida S (2004). Recalibration of audiovisual simultaneity. Nat
  Neurosci 7(7):773-8. PMID 15195098.
  https://pubmed.ncbi.nlm.nih.gov/15195098/
- Gibson EJ, Walk RD (1960). The "visual cliff". Sci Am 202:64-71. PMID 13827949. [not read directly]
  https://pubmed.ncbi.nlm.nih.gov/13827949/
- Gilmore RO, Johnson MH (1997). Body-centered representations for visually-guided action emerge
  during early infancy. Cognition 65(1):B1-B9. PMID 9455172.
  https://pubmed.ncbi.nlm.nih.gov/9455172/
- Gilmore RO, Baker TJ, Grobman KH (2004). Stability in young infants' discrimination of optic flow.
  Developmental Psychology 40(2):259-270. PMID 14979765.
  https://pubmed.ncbi.nlm.nih.gov/14979765/
- Gilmore RO, Hou C, Pettet MW, Norcia AM (2007). Development of cortical responses to optic flow.
  Visual Neuroscience 24(6):845-856. PMID 18093371.
  https://pubmed.ncbi.nlm.nih.gov/18093371/
- Golomb JD, Chun MM, Mazer JA (2008). The native coordinate system of spatial attention is
  retinotopic. J Neurosci 28:10654-10662. PMID 18923041.
  https://pubmed.ncbi.nlm.nih.gov/18923041/
- Gonshor A, Melvill Jones G (1976). Extreme vestibulo-ocular adaptation induced by prolonged
  optical reversal of vision. J Physiol 256:381-414. PMID 16992508.
  https://pubmed.ncbi.nlm.nih.gov/16992508/
- Goren CC, Sarty M, Wu PY (1975). Visual following and pattern discrimination of face-like stimuli
  by newborn infants. Pediatrics 56(4):544-549. PMID 1165958.
  https://pubmed.ncbi.nlm.nih.gov/1165958/
- Granrud CE, Yonas A, Smith IM, Arterberry ME, Glicksman ML, Sorknes AC (1984). Infants'
  sensitivity to accretion and deletion of texture as information for depth at an edge. Child
  Development 55(4):1630-1636. PMID 6488967.
  https://pubmed.ncbi.nlm.nih.gov/6488967/
- Haith MM, Hazan C, Goodman GS (1988). Expectation and anticipation of dynamic visual events by
  3.5-month-old babies. Child Dev 59:467-479. PMID 3359865.
  https://pubmed.ncbi.nlm.nih.gov/3359865/
- Harris LR, Cynader M (1981a). The eye movements of the dark-reared cat. Exp Brain Res 44:41-56.
  PMID 7274362.
  https://pubmed.ncbi.nlm.nih.gov/7274362/
- Harris LR, Cynader M (1981b). Modification of the balance and gain of the vestibulo-ocular reflex
  in the cat. Exp Brain Res 44:57-70. PMID 7274363.
  https://pubmed.ncbi.nlm.nih.gov/7274363/
- Hayashibe K, Tsuji K, Hara M (1975). Chick's avoidance of visual pitfalls under monocularized condition. Jpn Psychol
  Res 17(2):87-90. [abstract read]
  https://doi.org/10.4992/psycholres1954.17.87
- Hebert M, Versace E, Vallortigara G (2019). Inexperienced preys know when to flee or to freeze in
  front of a threat. Proc Natl Acad Sci U S A 116:22918-22920. PMID 31659039.
  https://pubmed.ncbi.nlm.nih.gov/31659039/
- Held R, Hein A (1963). Movement-produced stimulation in the development of visually guided
  behavior. Journal of Comparative and Physiological Psychology 56(5):872-876. PMID 14050177. [not
  read directly]
  https://pubmed.ncbi.nlm.nih.gov/14050177/
- Held R, Bauer JA Jr (1967). Visually guided reaching in infant monkeys after restricted rearing.
  Science 155(3763):718-720. PMID 4959671.
  https://pubmed.ncbi.nlm.nih.gov/4959671/
- Held R, Birch E, Gwiazda J (1980). Stereoacuity of human infants. Proceedings of the National
  Academy of Sciences USA 77(9):5572-5574. PMID 6933571.
  https://pubmed.ncbi.nlm.nih.gov/6933571/
- Held R, Ostrovsky Y, de Gelder B, Gandhi T, Ganesh S, Mathur U, Sinha P (2011). The newly sighted
  fail to match seen with felt. Nat Neurosci 14(5):551-553. PMID 21478887.
  https://pubmed.ncbi.nlm.nih.gov/21478887/
- Horton JC, Hocking DR (1996). An adult-like pattern of ocular dominance columns in striate cortex
  of newborn monkeys prior to visual experience. J Neurosci 16:1791-1807. PMID 8774447.
  https://pubmed.ncbi.nlm.nih.gov/8774447/
- Hunnius S, Geuze RH, Zweens MJ, Bos AF (2008). Effects of preterm experience on the developing
  visual system: a longitudinal study of shifts of attention and gaze in early infancy. Dev
  Neuropsychol 33(4):521-35. PMID 18568902.
  https://pubmed.ncbi.nlm.nih.gov/18568902/
- Jando G, Miko-Barath E, Marko K, Hollody K, Torok B, Kovacs I (2012). Early-onset binocularity in
  preterm infants reveals experience-dependent visual development in humans. Proceedings of the
  National Academy of Sciences USA 109(27):11049-11052. PMID 22711824.
  https://pubmed.ncbi.nlm.nih.gov/22711824/
- Jayaraman S, Fausey CM, Smith LB (2015). The faces in infant-perspective scenes change over the
  first year of life. PLoS One 10:e0123780. PMID 26016988.
  https://pubmed.ncbi.nlm.nih.gov/26016988/
- Johnson MH (1995). The inhibition of automatic saccades in early infancy. Dev Psychobiol
  28:281-291. PMID 7672460.
  https://pubmed.ncbi.nlm.nih.gov/7672460/
- Johnson SP, Mason U (2002). Perception of kinetic illusory contours by two-month-old infants.
  Child Development 73(1):22-34. PMID 14717241.
  https://pubmed.ncbi.nlm.nih.gov/14717241/
- Johnson SP, Amso D, Slemmer JA (2003). Development of object concepts in infancy: evidence for
  early learning in an eye-tracking paradigm. Proceedings of the National Academy of Sciences USA
  100(18):10568-10573. PMID 12939406.
  https://pubmed.ncbi.nlm.nih.gov/12939406/
- Johnson SP, Davidow J, Hall-Haro C, Frank MC (2008). Development of perceptual completion
  originates in information acquisition. Developmental Psychology 44(5):1214-1224. PMID 18793055.
  https://pubmed.ncbi.nlm.nih.gov/18793055/
- Jusczyk PW, Johnson SP, Spelke ES, Kennedy LJ (1999). Synchronous change and perception of object
  unity: evidence from adults and infants. Cognition 71(3):257-288. PMID 10476606.
  https://pubmed.ncbi.nlm.nih.gov/10476606/
- Kellman PJ, Gleitman H, Spelke ES (1987). Object and observer motion in the perception of objects
  by infants. Journal of Experimental Psychology: Human Perception and Performance 13(4):586-593.
  PMID 2965750.
  https://pubmed.ncbi.nlm.nih.gov/2965750/
- Kestenbaum R, Termine N, Spelke ES (1987). Perception of objects and object boundaries by
  3-month-old infants. British Journal of Developmental Psychology 5(4):367-383.
  doi:10.1111/j.2044-835X.1987.tb01073.x.
  https://doi.org/10.1111/j.2044-835X.1987.tb01073.x
- Klein RM, MacInnes WJ (1999). Inhibition of return is a foraging facilitator in visual search.
  Psychol Sci 10:346-352. doi:10.1111/1467-9280.00166.
  https://doi.org/10.1111/1467-9280.00166
- Kremenitzer JP, Vaughan HG, Kurtzberg D, Dowling K (1979). Smooth-pursuit eye movements in the
  newborn infant. Child Dev 50:442-448. PMID 487885.
  https://pubmed.ncbi.nlm.nih.gov/487885/
- LaChance PA, Todd TP, Taube JS (2019). A sense of space in postrhinal cortex. Science
  365(6449):eaax4192. PMID 31296737.
  https://pubmed.ncbi.nlm.nih.gov/31296737/
- Lamme VAF (1995). The neurophysiology of figure-ground segregation in primary visual cortex.
  Journal of Neuroscience 15(2):1605-1615. PMID 7869121.
  https://pubmed.ncbi.nlm.nih.gov/7869121/
- Lepecq JC, Lafaite M (1989). The early development of position constancy in a no-landmark
  environment. British Journal of Developmental Psychology 7(4):289-306.
  doi:10.1111/j.2044-835X.1989.tb00806.x.
  https://doi.org/10.1111/j.2044-835X.1989.tb00806.x
- Lew AR, Bremner JG, Lefkovitch LP (2000). The development of relational landmark use in six- to
  twelve-month-old infants in a spatial orientation task. Child Development 71(5):1179-1190. PMID
  11108090.
  https://pubmed.ncbi.nlm.nih.gov/11108090/
- Lewkowicz DJ (1996). Perception of auditory-visual temporal synchrony in human infants. J Exp
  Psychol Hum Percept Perform 22(5):1094-106. PMID 8865617.
  https://pubmed.ncbi.nlm.nih.gov/8865617/
- Li Y, Van Hooser SD, Mazurek M, White LE, Fitzpatrick D (2008a). Experience with moving visual
  stimuli drives the early development of cortical direction selectivity. Nature 456(7224):952-956.
  PMID 18946471.
  https://pubmed.ncbi.nlm.nih.gov/18946471/
- Li N, DiCarlo JJ (2008b). Unsupervised natural experience rapidly alters invariant object
  representation in visual cortex. Science 321:1502-7. PMID 18787171.
  https://pubmed.ncbi.nlm.nih.gov/18787171/
- Linden DE, Kallenbach U, Heinecke A, Singer W, Goebel R (1999). The myth of upright vision. A
  psychophysical and functional imaging study of adaptation to inverting spectacles. Perception
  28:469-481. PMID 10664787.
  https://pubmed.ncbi.nlm.nih.gov/10664787/
- Martin TA, Keating JG, Goodkin HP, Bastian AJ, Thach WT (1996). Throwing while looking through
  prisms. II. Specificity and storage of multiple gaze-throw calibrations. Brain 119:1199-1211. PMID
  8813283.
  https://pubmed.ncbi.nlm.nih.gov/8813283/
- Mascalzoni E, Regolin L, Vallortigara G (2010). Innate sensitivity for self-propelled causal
  agency in newly hatched chicks. Proc Natl Acad Sci U S A 107:4483-5. PMID 20160095.
  https://pubmed.ncbi.nlm.nih.gov/20160095/
- Matteucci G, Zoccolan D (2020). Unsupervised experience with temporal continuity of the visual
  environment is causally involved in the development of V1 complex cells. Sci Adv 6:eaba3742. PMID
  32523998. [model in the paper excluded]
  https://pubmed.ncbi.nlm.nih.gov/32523998/
- Maurer D, Lewis TL, Brent HP, Levin AV (1999). Rapid improvement in the acuity of infants after
  visual input. Science 286:108-110. PMID 10506555.
  https://pubmed.ncbi.nlm.nih.gov/10506555/
- McKyton A, Ben-Zion I, Doron R, Zohary E (2015). The limits of shape recognition following late
  emergence from blindness. Current Biology 25(18):2373-2378. PMID 26299519.
  https://pubmed.ncbi.nlm.nih.gov/26299519/
- Muzzu T, Saleem AB (2021). Feature selectivity can explain mismatch signals in mouse visual
  cortex. Cell Rep 37:109772. PMID 34610298.
  https://pubmed.ncbi.nlm.nih.gov/34610298/
- Naegele JR, Held R (1982). The postnatal development of monocular optokinetic nystagmus in
  infants. Vision Research 22(3):341-346. PMID 7090188.
  https://pubmed.ncbi.nlm.nih.gov/7090188/
- Nardini M, Jones P, Bedford R, Braddick O (2008). Development of cue integration in human
  navigation. Current Biology 18(9):689-693. PMID 18450447.
  https://pubmed.ncbi.nlm.nih.gov/18450447/
- Nawrot E, Mayo SL, Nawrot M (2009). The development of depth perception from motion parallax in
  infancy. Attention, Perception and Psychophysics 71(1):194-199. PMID 19304609.
  https://pubmed.ncbi.nlm.nih.gov/19304609/
- Needham A, Baillargeon R (1998). Effects of prior experience on 4.5-month-old infants' object
  segregation. Infant Behavior and Development 21(1):1-24. doi:10.1016/S0163-6383(98)90052-2.
  https://doi.org/10.1016/S0163-6383(98)90052-2
- Orioli G, Filippetti ML, Gerbino W, Dragovic D, Farroni T (2018). Trajectory discrimination and
  peripersonal space perception in newborns. Infancy 23(2):252-267. PMID 29541001.
  https://pubmed.ncbi.nlm.nih.gov/29541001/
- Orlov T, Ben-Zion I, Zohary E (2026). Global motion deficits following early visual deprivation
  reflect impaired attention allocation rather than poor information integration. Curr Biol (in
  press at the time of this survey). PMID 43025420. [model in the paper excluded]
  https://pubmed.ncbi.nlm.nih.gov/43025420/
- Ostrovsky Y, Meyers E, Ganesh S, Mathur U, Sinha P (2009). Visual parsing after recovery from
  blindness. Psychological Science 20(12):1484-1491. PMID 19891751.
  https://pubmed.ncbi.nlm.nih.gov/19891751/
- Poteser M, Kral K (1995). The significance of head movements in distance discrimination in praying
  mantis larvae. J Exp Biol 198:2127-2137. PMID 9320039. [abstract read]
  https://pubmed.ncbi.nlm.nih.gov/9320039/
- Pylyshyn ZW, Storm RW (1988). Tracking multiple independent targets: evidence for a parallel
  tracking mechanism. Spat Vis 3:179-197. PMID 3153671. [model in the paper excluded]
  https://pubmed.ncbi.nlm.nih.gov/3153671/
- Ribordy F, Jabes A, Banta Lavenex P, Lavenex P (2013). Development of allocentric spatial memory
  abilities in children from 18 months to 5 years of age. Cognitive Psychology 66(1):1-29. PMID
  23037305.
  https://pubmed.ncbi.nlm.nih.gov/23037305/
- Rieser JJ, Pick HL Jr, Ashmead DH, Garing AE (1995). Calibration of human locomotion and models of
  perceptual-motor organization. Journal of Experimental Psychology: Human Perception and
  Performance 21(3):480-497. PMID 7790829.
  https://pubmed.ncbi.nlm.nih.gov/7790829/
- Robinson J, Fielder AR (1990). Pupillary diameter and reaction to light in preterm neonates. Arch
  Dis Child 65(1 Spec No):35-8. PMID 2306132.
  https://pubmed.ncbi.nlm.nih.gov/2306132/
- Rochat P, Hespos SJ (1997). Differential rooting response by neonates: evidence for an early sense
  of self. Early Dev Parent 6:105-112. doi:10.1002/(SICI)1099-0917(199709/12)6:3/4<105::AID-EDP150>3.0.CO;2-U. [not read directly]
  https://doi.org/10.1002/(SICI)1099-0917(199709/12)6:3/4%3C105::AID-EDP150%3E3.0.CO;2-U
- Rochefort NL, Narushima M, Grienberger C, Marandi N, Hill DN, Konnerth A (2011). Development of
  direction selectivity in mouse cortical neurons. Neuron 71(3):425-432. PMID 21835340.
  https://pubmed.ncbi.nlm.nih.gov/21835340/
- Ross-Sheehy S, Oakes LM, Luck SJ (2003). The development of visual short-term memory capacity in
  infants. Child Dev 74:1807-1822. PMID 14669897.
  https://pubmed.ncbi.nlm.nih.gov/14669897/
- Royden CS, Banks MS, Crowell JA (1992). The perception of heading during eye movements. Nature
  360:583-585. PMID 1461280.
  https://pubmed.ncbi.nlm.nih.gov/1461280/
- Saeki Y (1979). Modification of rats' visual cliff behavior by visual experience. Ann Anim Psychol
  29(1). doi:10.2502/janip1944.29.1. [results and abstract read]
  https://doi.org/10.2502/janip1944.29.1
- Sherk H, Stryker MP (1976). Quantitative study of cortical orientation selectivity in visually
  inexperienced kitten. J Neurophysiol 39:63-70. PMID 1249604.
  https://pubmed.ncbi.nlm.nih.gov/1249604/
- Sherman KR, Keller EL (1986). Vestibulo-ocular reflexes of adventitiously and congenitally blind
  adults. Invest Ophthalmol Vis Sci 27:1154-1159. PMID 3487529.
  https://pubmed.ncbi.nlm.nih.gov/3487529/
- Shinkman PG (1962). Visual depth discrimination in day-old chicks. Doctoral dissertation,
  University of Michigan. [results and conclusions read]
  https://doi.org/10.7302/15836
- Slater A, Morison V, Town C, Rose D (1985). Movement perception and identity constancy in the
  new-born baby. British Journal of Developmental Psychology 3:211-220.
  doi:10.1111/j.2044-835x.1985.tb00974.x.
  https://doi.org/10.1111/j.2044-835x.1985.tb00974.x
- Slater A, Morison V, Somers M (1988). Orientation discrimination and cortical function in the
  human newborn. Perception 17:597-602. PMID 3249667.
  https://pubmed.ncbi.nlm.nih.gov/3249667/
- Slater A, Mattock A, Brown E (1990a). Size constancy at birth: newborn infants' responses to
  retinal and real size. Journal of Experimental Child Psychology 49(2):314-322. PMID 2332727.
  https://pubmed.ncbi.nlm.nih.gov/2332727/
- Slater A, Morison V, Somers M, Mattock A, Brown E, Taylor D (1990b). Newborn and older infants'
  perception of partly occluded objects. Infant Behavior and Development 13(1):33-49.
  doi:10.1016/0163-6383(90)90004-R. [not read directly]
  https://doi.org/10.1016/0163-6383(90)90004-R
- Slater A, Mattock A, Brown E, Burnham D, Young A (1991). Visual processing of stimulus compounds
  in newborn infants. Perception 20(1):29-33. PMID 1945730.
  https://pubmed.ncbi.nlm.nih.gov/1945730/
- Smith GB, Hein B, Whitney DE, Fitzpatrick D, Kaschube M (2018). Distributed network interactions
  and their emergence in developing neocortex. Nat Neurosci 21:1600-1608. PMID 30349107. [model in
  the paper excluded]
  https://pubmed.ncbi.nlm.nih.gov/30349107/
- Somervill JW (1971). Motion parallax in the visual cliff situation. Percept Mot Skills 32:43-53.
  PMID 5548091. [abstract read]
  https://pubmed.ncbi.nlm.nih.gov/5548091/
- Spelke ES, von Hofsten C, Kestenbaum R (1989). Object perception in infancy: interaction of spatial
  and kinetic information for object boundaries. Dev Psychol 25:185-196. [abstract read; used for its
  result only]
  https://doi.org/10.1037/0012-1649.25.2.185
- Sperry RW (1950). Neural basis of the spontaneous optokinetic response produced by visual
  inversion. J Comp Physiol Psychol 43:482-489. PMID 14794830.
  https://pubmed.ncbi.nlm.nih.gov/14794830/
- Stetson C, Cui X, Montague PR, Eagleman DM (2006). Motor-sensory recalibration leads to an
  illusory reversal of action and sensation. Neuron 51(5):651-9. PMID 16950162.
  https://pubmed.ncbi.nlm.nih.gov/16950162/
- Striem-Amit E, Ovadia-Caro S, Caramazza A, Margulies DS, Villringer A, Amedi A (2015). Functional
  connectivity of visual cortex in the blind follows retinotopic organization principles. Brain
  138:1679-1695. PMID 25869851.
  https://pubmed.ncbi.nlm.nih.gov/25869851/
- Sugita Y (2004). Experience in early infancy is indispensable for color perception. Curr Biol
  14:1267-71. PMID 15268857.
  https://pubmed.ncbi.nlm.nih.gov/15268857/
- Tan HM, Bassett JP, O'Keefe J, Cacucci F, Wills TJ (2015). The development of the head direction
  system before eye opening in the rat. Current Biology 25(4):479-483. PMID 25660541.
  https://pubmed.ncbi.nlm.nih.gov/25660541/
- Tiriac A, Del Rio-Bermudez C, Blumberg MS (2014). Self-generated movements with "unexpected"
  sensory consequences. Curr Biol 24:2136-2141. PMID 25131675.
  https://pubmed.ncbi.nlm.nih.gov/25131675/
- Triplett JW, Owens MT, Yamada J, Lemke G, Cang J, Stryker MP, Feldheim DA (2009). Retinal input
  instructs alignment of visual topographic maps. Cell 139:175-185. PMID 19804762.
  https://pubmed.ncbi.nlm.nih.gov/19804762/
- Tsuji K, Hayashibe K, Hara M (1974). A further study on chick's avoidance of visual pitfalls: an
  analysis of the cues in visual depth perception. Jpn Psychol Res 16(3):126-131. [read]
  https://doi.org/10.4992/psycholres1954.16.126
- Uchiyama I, Anderson DI, Campos JJ, Witherington D, Frankel CB, Lejeune L, Barbu-Roth M (2008).
  Locomotor experience affects self and emotion. Developmental Psychology 44(5):1225-1231. PMID
  18793056.
  https://pubmed.ncbi.nlm.nih.gov/18793056/
- Ulsaker-Janke I, Waaga T, Waaga T, Moser EI, Moser MB (2023). Grid cells in rats deprived of
  geometric experience during development. Proceedings of the National Academy of Sciences
  120(41):e2310820120. PMID 37782787.
  https://pubmed.ncbi.nlm.nih.gov/37782787/
- Valenza E, Simion F, Umilta C (1994). Inhibition of return in newborn infants. Infant Behav Dev
  17(3):293-302. doi:10.1016/0163-6383(94)90009-4. [not read directly]
  https://doi.org/10.1016/0163-6383(94)90009-4
- Valenza E, Leo I, Gava L, Simion F (2006). Perceptual completion in newborn human infants. Child
  Development 77(6):1810-1821. PMID 17107462.
  https://pubmed.ncbi.nlm.nih.gov/17107462/
- Valenza E, Bulf H (2007). The role of kinetic information in newborns' perception of illusory
  contours. Developmental Science 10(4):492-501. PMID 17552938.
  https://pubmed.ncbi.nlm.nih.gov/17552938/
- Van der Loos H, Woolsey TA (1973). Somatosensory cortex: structural alterations following early
  injury to sense organs. Science 179(4071):395-8. PMID 4682966.
  https://pubmed.ncbi.nlm.nih.gov/4682966/
- von Hofsten C, Spelke ES (1985). Object perception and object-directed reaching in infancy. J Exp
  Psychol Gen 114(2):198-212. PMID 3159829. [abstract read; used for its result only]
  https://pubmed.ncbi.nlm.nih.gov/3159829/
- von Hofsten C, Kellman P, Putaansuu J (1992). Young infants' sensitivity to motion parallax. Infant
  Behav Dev 15:245-264. [abstract and discussion read]
  https://doi.org/10.1016/0163-6383(92)80026-Q
- von Hofsten C, Rosander K (1996). The development of gaze control and predictive tracking in young
  infants. Vision Research 36(1):81-96. PMID 8746245.
  https://pubmed.ncbi.nlm.nih.gov/8746245/
- von Hofsten C, Rosander K (1997). Development of smooth pursuit tracking in young infants. Vision
  Research 37(13):1799-1810. PMID 9274766.
  https://pubmed.ncbi.nlm.nih.gov/9274766/
- Walk RD, Gibson EJ, Tighe TJ (1957). Behavior of light- and dark-reared rats on a visual cliff.
  Science 126:80-81. PMID 13442652. [not read directly]
  https://pubmed.ncbi.nlm.nih.gov/13442652/
- Walk RD, Gibson EJ (1961). A comparative and analytical study of visual depth perception. Psychol
  Monogr 75(15):1-44. doi:10.1037/h0093827. [not read directly]
  https://doi.org/10.1037/h0093827
- Walk RD, Shepherd JD, Miller DR (1988). Attention and the depth perception of kittens. Bulletin of
  the Psychonomic Society 26(3):248-251. doi:10.3758/BF03337301. [not read directly]
  https://doi.org/10.3758/BF03337301
- Wallace MT, Perrault TJ, Hairston WD, Stein BE (2004). Visual experience is necessary for the
  development of multisensory integration. J Neurosci 24:9580-4. PMID 15509745.
  https://pubmed.ncbi.nlm.nih.gov/15509745/
- Warren PA, Rushton SK (2009). Optic flow processing for the assessment of object movement during
  ego movement. Curr Biol 19:1555-1560. PMID 19699091.
  https://pubmed.ncbi.nlm.nih.gov/19699091/
- Wattam-Bell J (1991). Development of motion-specific cortical responses in infancy. Vision
  Research 31(2):287-297. PMID 2017889.
  https://pubmed.ncbi.nlm.nih.gov/2017889/
- Wattam-Bell J (1996a). Visual motion processing in one-month-old infants: preferential looking
  experiments. Vision Research 36(11):1671-1677. PMID 8759467.
  https://pubmed.ncbi.nlm.nih.gov/8759467/
- Wattam-Bell J (1996b). Visual motion processing in one-month-old infants: habituation experiments.
  Vision Research 36(11):1679-1685. PMID 8759468.
  https://pubmed.ncbi.nlm.nih.gov/8759468/
- Weinacht S, Kind C, Monting JS, Gottlob I (1999). Visual development in preterm and full-term
  infants: a prospective masked study. Invest Ophthalmol Vis Sci 40(2):346-353. PMID 9950592.
  https://pubmed.ncbi.nlm.nih.gov/9950592/
- Weissman BM, DiScenna AO, Leigh RJ (1989). Maturation of the vestibulo-ocular reflex in normal
  infants during the first 2 months of life. Neurology 39:534-538. PMID 2927678.
  https://pubmed.ncbi.nlm.nih.gov/2927678/
- Wiesel TN, Hubel DH (1974). Ordered arrangement of orientation columns in monkeys lacking visual
  experience. J Comp Neurol 158:307-318. PMID 4215829. [not read directly]
  https://pubmed.ncbi.nlm.nih.gov/4215829/
- Wilcox T (1999). Object individuation: infants' use of shape, size, pattern, and color. Cognition
  72:125-166. PMID 10553669.
  https://pubmed.ncbi.nlm.nih.gov/10553669/
- Wood JN, Wood SM (2016). The development of newborn object recognition in fast and slow visual
  worlds. Proc Biol Sci 283:20160166. PMID 27097925.
  https://pubmed.ncbi.nlm.nih.gov/27097925/
- Yantis S, Jonides J (1984). Abrupt visual onsets and selective attention: evidence from visual
  search. J Exp Psychol Hum Percept Perform 10:601-621. PMID 6238122.
  https://pubmed.ncbi.nlm.nih.gov/6238122/
- Yonas A, Cleaves WT, Pettersen L (1978). Development of sensitivity to pictorial depth. Science
  200:77-79. PMID 635576.
  https://pubmed.ncbi.nlm.nih.gov/635576/
- Yuodelis C, Hendrickson A (1986). A qualitative and quantitative analysis of the human fovea
  during development. Vision Res 26:847-855. PMID 3750868.
  https://pubmed.ncbi.nlm.nih.gov/3750868/
- Zhou H, Friedman HS, von der Heydt R (2000). Coding of border ownership in monkey visual cortex.
  Journal of Neuroscience 20(17):6594-6611. PMID 10964965.
  https://pubmed.ncbi.nlm.nih.gov/10964965/
