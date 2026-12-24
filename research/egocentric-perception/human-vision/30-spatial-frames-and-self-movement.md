# Spatial frames of reference and self-produced movement: what exists before experience and what is built from it

This note belongs to a set of literature notes on what the human (and other animal) visual system
starts with. The set supports the design of an egocentric perception stage for a learning system
whose view moves with the agent (a small walking robot with a camera, a depth sensor and a ring
lidar). The system is meant to have a minimal innate endowment and a minimal number of mechanisms,
so evidence that something is NOT there at the start is as useful as evidence that something is.

This note covers one question: how a body-centred ("egocentric") coding of where things are comes
first, how a world-centred ("allocentric") coding develops from it, and what self-produced
movement contributes.

Terms used below.
- Body-centred (egocentric) code: a location expressed relative to the eye, head or body ("to my
  left, one step away"). It changes whenever the body moves.
- World-centred (allocentric) code: a location expressed relative to things outside the body (a
  landmark, a wall, the shape of a room). It stays the same when the body moves.
- Path integration (dead reckoning): keeping track of position or heading by adding up one's own
  turns and steps, without looking at landmarks.
- P11, P16 and so on: postnatal day 11, 16. Rat pups open their eyes at about P14 to P15 and first
  leave the nest at about P16 to P18.
- Head-direction cell: a neuron that fires when the head points one way in the horizontal plane.
  Place cell: fires when the animal is at one spot. Grid cell: fires at many spots arranged in a
  regular triangular lattice. Border (boundary) cell: fires when the animal is next to a wall or
  drop that blocks movement.
- Visual drop-off ("visual cliff"): a transparent support surface with a textured surface directly
  under it on one side and far below it on the other.
- Moving room: an enclosure whose walls and ceiling slide while the floor stays still, so the
  eyes receive the optic flow of self-movement while the body is not moving.

## Constraints honoured

1. Every finding is an empirical study of humans (newborns, infants, children, adults, blind
   people) or of animal nervous systems and animal behaviour.
2. No artificial-intelligence, machine-learning, robotics, computer-vision or computational-model
   source is cited for any claim. Where a paper reports both an experiment and a model, only the
   experiment is reported and the entry says "model excluded".
3. Findings are described bottom-up, at the level of features (a turn, a patch at a location, a
   depth difference, a wall at a distance). Where the original authors interpret a result as
   innate knowledge, the entry reports only the measurements and flags the interpretation as a
   top-down presumption.

## Verification method

Each study was looked up through the PubMed E-utilities API, and where PubMed had no record,
through Crossref, Europe PMC, OpenAlex and the ERIC database. OpenAlex stopped answering part-way
(rate limit), so later lookups used the other four. Each finding carries one of four labels:

- fulltext: the paper's full text was read (open-access copy on PubMed Central, or a PDF copy).
- abstract: the paper's own abstract was read.
- secondary: the paper exists (record confirmed) but its content was confirmed only through
  another paper's description of it.
- unverified: from memory or a search snippet only. Nothing in the numbered findings rests on an
  unverified source alone; such items are listed at the end.

Many of the classic infant papers from 1970 to 1990 have no abstract in any open database. For
those the label says exactly what was read.

## Six-sentence answer

1. The only spatial code shown to exist before any visual experience and before the animal has
   moved through the world is a heading code: rat pups have head-direction cells at P11 to P12,
   three to four days before the eyes open and while they still live in the nest, and these cells
   are unstable against the outside world but keep fixed angular relations to one another.
2. Codes for boundaries and for place are present on the rat pup's first excursions at P16 to P18
   (one to three days after eye opening), the regular metric lattice of grid cells appears about
   five days later and depends on experience with stable boundaries and on self-generated
   movement, and tying any of these codes to visual landmarks starts within a day of eye opening
   and stays dependent on experience in adults.
3. In human infants the order of location codes is eye-centred at 3 months, body-centred by about
   7 months, a landmark at the target from about 6 to 11 months, relations among landmarks from
   about 8.5 months, compensation for one's own rotation without landmarks between 4 and 19
   months, place coding from distant landmarks from about 2 years (finely only by 3.5 years), and
   adult-like combination of landmark and self-movement estimates not yet at 8 years.
4. Human newborns already couple optic flow to stepping and head posture at 3 days, but using
   side-of-field flow to control posture, cardiac acceleration and avoidance at a visual drop-off,
   and correct search after one's own displacement all appear after the onset of self-locomotion,
   and two studies that randomly assigned non-crawling infants to drive a powered cart, backed by
   studies of walker use, show that the locomotor experience causes the first two changes.
5. The stronger claim that self-produced movement is necessary (the yoked-kitten experiment) is
   contested: passively held kittens that were given something moving to watch did discriminate
   depth, and in 12-month-old infants the advantage of moving oneself disappeared when the infant
   could not keep the target location in view, so what the evidence supports is that attended,
   movement-contingent visual change is what teaches, and moving oneself is the usual way to get
   it.
6. What is learned is specific to the posture and the action used and is recalibrated throughout
   life (each new posture in infancy, and within minutes in adults when walking speed and optic
   flow are mismatched), and although adult rodents have neurons that code boundaries and items in
   body-centred coordinates, no published study says when those appear in development.

---

# Findings

Each finding gives: what was done, what was found, the status, any dispute, what it bears on in an
egocentric perception stage, the references, and how it was verified. Status uses six labels:

- before-experience: present at birth, or before any visual experience, or before the animal has
  moved through the world.
- needs-early-experience: forms only if ordinary experience is available during an early period.
- learned: shown to depend on experience, with no evidence of a limited early period.
- continuously-calibrated: adjusted by experience throughout life.
- contested: replications failed or the interpretation is disputed.
- unknown: emerges after birth, but no study separates maturation from experience.

## Part A. Rat pups: which spatial codes precede eye opening and first exploration

### 1. A heading code exists before the eyes open

What was done. Two laboratories recorded single neurons in rat pups before eye opening. Bjerknes
and colleagues recorded in pre- and parasubiculum and medial entorhinal cortex from P11 onward
(pre-eye-opening data: P11 in one rat, P12 in three, P13 in six, P14 in eight, P15 in one). Tan
and colleagues recorded in the anterodorsal thalamic nucleus and dorsal presubiculum from P12.
Pups were placed in a small arena; at this age they still spend nearly all their time in the nest
and have never explored. Bassett and colleagues later recorded thalamic head-direction ensembles
at P13 to P14 in a standard 62 cm box and in a 20 cm box.

What was found. Head-direction-tuned cells were present on the first day cells could be recorded
(P11 and P12). Before eye opening, firing rates were lower than in adults and each cell's
preferred direction drifted within a trial and changed between trials. The cells drifted together:
the angular offset between any two cells was kept from trial to trial. Bassett and colleagues
traced the drift to the heading signal turning by less than the head actually turned
(under-signalling of angular head velocity). In the 20 cm box, where the pup is always close to
corners, the proportion, tuning and stability of head-direction cells at P13 to P14 were much
higher than in the 62 cm box, and at P13 the proportion did not differ from that at P17 to P21.
Even when the code could not be stabilised, pairs of cells kept adult-like couplings over 1 to
10 seconds.

Status. before-experience (before patterned vision and before exploration).

Dispute. None about the data. The authors of all three papers interpret the result as a
"hard-wired attractor network"; that network model is excluded here. Bassett and colleagues used a
statistical decoder to read heading out of the recorded population; that is an analysis tool, and
only the recorded results are reported. Separately, Valerio and Taube (2016) found no normal
head-direction cells in adult mice born without working horizontal semicircular canals, only cells
that fired in bursts with no preferred direction, which says the code depends on the inner-ear
rotation signal.

Bears on. A heading estimate built by adding up the agent's own turns can be part of the starting
endowment; it does not need vision, it will drift, and nearby boundaries sensed without vision can
already hold it steady.

References.
- Bjerknes TL, Langston RF, Kruge IU, Moser EI, Moser MB (2015). Coherence among head direction
  cells before eye opening in rat pups. Current Biology 25(1):103-108.
  doi:10.1016/j.cub.2014.11.009. PMID 25466682.
- Tan HM, Bassett JP, O'Keefe J, Cacucci F, Wills TJ (2015). The development of the head direction
  system before eye opening in the rat. Current Biology 25(4):479-483.
  doi:10.1016/j.cub.2014.12.030. PMID 25660541.
- Bassett JP, Wills TJ, Cacucci F (2018). Self-organized attractor dynamics in the developing head
  direction circuit. Current Biology 28(4):609-615. doi:10.1016/j.cub.2018.01.010. PMID 29398220.
- Valerio S, Taube JS (2016). Head direction cell activity is absent in mice without the
  horizontal semicircular canals. Journal of Neuroscience 36(3):741-754.
  doi:10.1523/JNEUROSCI.3790-14.2016. PMID 26791205.

Verification. fulltext for the three pup studies; abstract for Valerio and Taube.

### 2. Tying the heading code to a visual landmark begins within a day of eye opening

What was done. In the same recordings (Tan and colleagues 2015), a single prominent visual cue on
the wall was rotated between trials, before and after the eyes opened. Asumbisa and colleagues
(2022) recorded thalamic head-direction cells in adult mice that go blind by about one month of
age (rd1 strain), in congenitally blind mice, and in sighted mice placed in darkness.

What was found. On the day the eyes opened the proportion of head-direction cells rose sharply
(dorsal presubiculum 17 percent the day before to 28 percent; anterodorsal thalamus 22 percent to
48 percent) and stability improved. The rotated visual cue controlled the preferred directions of
recorded ensembles within 24 hours of eye opening; the earliest example was at P15. In adult
mice, blind animals had stable heading cells anchored to odour cues, while sighted animals in the
dark had impaired tuning; blind mice that had seen for their first month had more refined tuning
than congenitally blind mice; with neither visual nor odour cues the cells kept their relations to
one another but drifted together.

Status. learned (rapidly, from the first day of patterned vision; the sense used for anchoring is
whichever is available).

Dispute. None found. No study has delayed eye opening to test whether there is a limited early
period.

Bears on. The link between the internally integrated heading and what the camera sees should be
acquired, not built in, and should work with whatever stable sensory feature is available.

References.
- Tan and colleagues (2015), as in finding 1.
- Asumbisa K, Peyrache A, Trenholm S (2022). Flexible cue anchoring strategies enable stable head
  direction coding in both sighted and blind animals. Nature Communications 13:5483.
  doi:10.1038/s41467-022-33204-0. PMID 36123333.

Verification. fulltext (Tan); abstract (Asumbisa).

### 3. In adults, a landmark controls heading and place codes only if it has been experienced as stable

What was done. Adult rats foraged in a grey cylinder with one white cue card covering 90 degrees
of the wall. Half the rats were disoriented (spun) before every training session, so the card had
no consistent relation to their internally integrated heading; half were not. Hippocampal place
cells and thalamic head-direction cells were then recorded while the card was rotated between
sessions; all rats were disoriented before recording.

What was found. The card had much weaker control over place fields and head-direction cells in
rats that had been disoriented during training. In those rats the fields often rotated relative to
the card or changed completely between sessions. Place and head-direction cells stayed tightly
coupled to each other in every session.

Status. continuously-calibrated.

Dispute. None found.

Bears on. Whether a visual feature may be used to correct the agent's heading is itself learned
from whether that feature has stayed put relative to the agent's own movement record.

Reference.
- Knierim JJ, Kudrimoti HS, McNaughton BL (1995). Place cells, head direction cells, and the
  learning of landmark stability. Journal of Neuroscience 15(3):1648-1659.
  doi:10.1523/JNEUROSCI.15-03-01648.1995. PMID 7891125.

Verification. abstract.

### 4. A boundary code is adult-like on the first days outside the nest

What was done. Bjerknes and colleagues recorded in medial entorhinal cortex of rat pups from their
first exposures to an open arena, at P16 to P18. Muessig and colleagues (2024) recorded
boundary-vector cells (cells that fire at a set distance and direction from a wall) in the
subiculum of developing and adult rats.

What was found. Border cells, which fire along a wall, had adult-like firing fields from the first
days of exposure to an open environment at P16 to P18, when grid cells were still irregular. In
the subiculum, further downstream, boundary-vector cells matured slowly. In both regions the
cells' fields depended on the shape of the enclosure from the youngest ages tested.

Status. before-experience (before experience of open space; the pups had one to three days of
vision).

Dispute. None found. Border cells have not been recorded before eye opening or in animals reared
without walls, so "before experience" means before exploration, not before all sensory input.

Bears on. A "surface that blocks movement at this distance and bearing" signal, of the kind a ring
lidar or depth sensor gives directly, is a plausible starting channel that needs no learning to
produce.

References.
- Bjerknes TL, Moser EI, Moser MB (2014). Representation of geometric borders in the developing
  rat. Neuron 82(1):71-78. doi:10.1016/j.neuron.2014.02.014. PMID 24613417.
- Muessig L, Ribeiro Rodrigues F, Bjerknes TL, Towse BW, Barry C, Burgess N, Moser EI, Moser MB,
  Cacucci F, Wills TJ (2024). Environment geometry alters subiculum boundary vector cell receptive
  fields in adulthood and early development. Nature Communications 15:982.
  doi:10.1038/s41467-024-45098-1. PMID 38302455.

Verification. abstract (both).

### 5. A place code is present at first exploration, does not need vision, and sharpens for weeks

What was done. Two laboratories recorded hippocampal and entorhinal cells in rat pups from their
first exploration of an open box. Wills and colleagues used 42 rats aged P16 to P30 (567
hippocampal pyramidal cells, 1,514 medial entorhinal cells). Langston and colleagues recorded from
about 2.5 weeks of age. Muessig and colleagues (2015) recorded 813 place cells from P14 to P30 and
201 from adults. Save and colleagues recorded place cells in rats blind from early life.

What was found. Place cells with stable fields were present at P16 to P17. Head-direction cells
were adult-like at P16. The proportion, stability and precision of place cells kept rising through
the juvenile period. In the Wills study the changes followed age; the amount of prior exposure to
the recording box had weaker effects, seen only for place-cell stability at P18 to P19 and
grid-cell stability at P22 to P30. Before weaning (P14 to P21) place fields were denser, more
stable and more accurate close to walls than in the middle of the box; after weaning they were
equally good everywhere. Rats blind from early life had place cells very like those of sighted
rats.

Status. before-experience for the existence of the code (present on first exploration, not
dependent on vision); its precision away from walls improves over the following weeks.

Dispute. The two 2010 papers agree on the order (heading, then place, then grid). Whether the
later sharpening is maturation or experience is not settled; the one analysis that separated them
found age the stronger factor.

Bears on. A coarse "I have been at this spot" signal can arise early from boundary distances and
heading alone and is most reliable next to walls; a precise position code in open space should not
be expected at the start.

References.
- Wills TJ, Cacucci F, Burgess N, O'Keefe J (2010). Development of the hippocampal cognitive map
  in preweanling rats. Science 328(5985):1573-1576. doi:10.1126/science.1188224. PMID 20558720.
- Langston RF, Ainge JA, Couey JJ, Canto CB, Bjerknes TL, Witter MP, Moser EI, Moser MB (2010).
  Development of the spatial representation system in the rat. Science 328(5985):1576-1580.
  doi:10.1126/science.1188210. PMID 20558721.
- Muessig L, Hauser J, Wills TJ, Cacucci F (2015). A developmental switch in place cell accuracy
  coincides with grid cell maturation. Neuron 86(5):1167-1173. doi:10.1016/j.neuron.2015.05.011.
  PMID 26050036.
- Save E, Cressant A, Thinus-Blanc C, Poucet B (1998). Spatial firing of hippocampal place cells
  in blind rats. Journal of Neuroscience 18(5):1818-1826.
  doi:10.1523/JNEUROSCI.18-05-01818.1998. PMID 9465006.

Verification. fulltext (Wills 2010, Muessig 2015); abstract (Langston 2010, Save 1998).

### 6. The regular metric lattice (grid cells) appears last and is missing at first in rats reared without walls or corners

What was done. Wills and colleagues (2010, 2012) and Langston and colleagues (2010) tracked grid
cells in normal pups. Ulsaker-Janke and colleagues (2023) reared rats from before birth for two to
three months inside an opaque sphere (no vertical edges, no corners, no stable reference
boundary; 10 rats), inside an opaque cube with sharp vertical walls (9 rats), or in a large
enriched cage (5 rats); a fourth group lived normally and was moved into a sphere as adults for
more than 10 weeks (4 rats). All were then recorded in a 150 cm square box over several days.

What was found. In normal pups stable grid firing first appeared at about P20 to P21, four to five
days after place and border cells, reached near-adult proportions by P22, and was adult-like in
form as soon as it appeared (P19 at the earliest). In sphere-reared rats, on the first day in the
square box 2 of 31 cells (6.5 percent) were grid cells, 0 of 21 on day 2 and 1 of 32 on day 3,
rising to 6 of 28 (21 percent) by day 7. Cube-reared rats (4 of 27 on day 1, 12 of 54 on day 2)
and enriched-cage rats (8 of 53, then 11 of 37) had grid cells from the start, as did rats placed
in the sphere only as adults. Head-direction cells were present and stable from the first day in
every group.

Status. contested.

Dispute. The data show that the lattice is absent until the animal has had some days of experience
with stable vertical boundaries, and that this experience need not come early in life. The authors
nevertheless conclude that the fast recovery is "consistent with a preconfigured
experience-independent basis for the grid pattern". Both readings fit the measurements; the
experiment cannot tell a pre-wired circuit that needs boundary input to show itself from a circuit
that is built by that input. The normal timing in pups followed age more than exposure (finding 5).

Bears on. A metric map of open space should not be assumed at the start; if one forms it should
form after, and out of, heading, boundary and movement signals, and only in a world with stable
boundaries.

References.
- Wills and colleagues (2010) and Langston and colleagues (2010), as in finding 5.
- Wills TJ, Barry C, Cacucci F (2012). The abrupt development of adult-like grid cell firing in
  the medial entorhinal cortex. Frontiers in Neural Circuits 6:21. doi:10.3389/fncir.2012.00021.
  PMID 22557949.
- Ulsaker-Janke I, Waaga T, Waaga T, Moser EI, Moser MB (2023). Grid cells in rats deprived of
  geometric experience during development. Proceedings of the National Academy of Sciences
  120(41):e2310820120. doi:10.1073/pnas.2310820120. PMID 37782787.

Verification. fulltext (Wills 2010, Ulsaker-Janke 2023); abstract (Wills 2012, Langston 2010).

### 7. The metric lattice needs the animal's own movement commands, and in mice it needs vision, at every moment

What was done. Winter and colleagues recorded grid cells and head-direction cells in adult rats
that either walked or were wheeled through the same space in a clear cart. Chen and colleagues
recorded grid cells in adult mice exploring a familiar box in complete darkness.

What was found. Passive transport abolished the grid pattern and the usual scaling of the theta
rhythm with speed, while head-direction cells kept their properties. In darkness the mouse grid
pattern was disrupted even though heading cells were largely preserved; pairs of grid cells kept
their short-term (under 1.5 s) firing relations.

Status. continuously-calibrated (the code depends on ongoing input, not only on development).

Dispute. None found for these two results.

Bears on. A copy of the movement command, not only the resulting sensory change, is needed to keep
a position estimate; being moved is not equivalent to moving.

References.
- Winter SS, Mehlman ML, Clark BJ, Taube JS (2015). Passive transport disrupts grid signals in the
  parahippocampal cortex. Current Biology 25(19):2493-2502. doi:10.1016/j.cub.2015.08.034.
  PMID 26387719.
- Chen G, Manson D, Cacucci F, Wills TJ (2016). Absence of visual input results in the disruption
  of grid cell firing in the mouse. Current Biology 26(17):2335-2342.
  doi:10.1016/j.cub.2016.06.043. PMID 27498565.

Verification. abstract (both).

### 8. Adult rodents have neurons that code boundaries and items in body-centred coordinates; when these arise is unknown

What was done. Single neurons were recorded in freely moving adult rats in the dorsomedial
striatum (Hinman and colleagues), retrosplenial cortex (Alexander and colleagues; van Wijngaarden
and colleagues), postrhinal cortex (LaChance and colleagues; Gofman and colleagues) and lateral
entorhinal cortex (Wang and colleagues).

What was found. Many cells fire when a wall is at a particular distance and bearing relative to
the animal itself ("a wall 10 cm to my left"), whatever the animal's position or heading in the
room. In retrosplenial cortex this tuning was independent of self-motion and held across different
enclosures. Postrhinal cells coded the animal's body-centred relation to the geometric centre of
the enclosure, together with its heading in room coordinates. Lateral entorhinal cells coded the body-centred bearing of items in the
enclosure, while medial entorhinal cells coded bearing in room coordinates. Postrhinal cortex held
purely body-centred boundary cells, while downstream regions held cells combining body-centred
boundary tuning with heading. In retrosplenial cortex the body-centred wall cells responded to
walls but not to free-standing items, did not need vision or whiskers, fired ahead of the animal's
next movement, and were disrupted by silencing medial entorhinal cortex (but not the reverse).

Status. unknown (all recordings are from adults).

Dispute. No published study records these cell types in pups. A search of PubMed and Europe PMC
(including preprints) found none; one conference slide deck mentions unpublished recordings after
weaning. The anatomical pathway is early: retrosplenial fibres are in the parahippocampal region
from P1 with adult-like layout and reach adult density by P12 (Sugar and Witter 2016). The
van Wijngaarden result runs against a simple "body-centred first, world-centred derived from it"
story for the retrosplenial cells, since there the body-centred wall code depended on input from
the region that holds world-centred cells. Gofman and colleagues cite theoretical models; those
are excluded.

Bears on. Storing each boundary and each item as a distance and bearing relative to the agent
matches a code that real brains use in adulthood, but the evidence does not say it is the code the
system starts with.

References.
- Hinman JR, Chapman GW, Hasselmo ME (2019). Neuronal representation of environmental boundaries
  in egocentric coordinates. Nature Communications 10:2772. doi:10.1038/s41467-019-10722-y.
  PMID 31235693.
- Alexander AS, Carstensen LC, Hinman JR, Raudies F, Chapman GW, Hasselmo ME (2020). Egocentric
  boundary vector tuning of the retrosplenial cortex. Science Advances 6(8):eaaz2322.
  doi:10.1126/sciadv.aaz2322. PMID 32128423.
- Wang C, Chen X, Lee H, Deshmukh SS, Yoganarasimha D, Savelli F, Knierim JJ (2018). Egocentric
  coding of external items in the lateral entorhinal cortex. Science 362(6417):945-949.
  doi:10.1126/science.aau4940. PMID 30467169.
- LaChance PA, Todd TP, Taube JS (2019). A sense of space in postrhinal cortex. Science
  365(6449):eaax4192. doi:10.1126/science.aax4192. PMID 31296737.
- Gofman X, Tocker G, Weiss S, Boccara CN, Lu L, Moser MB, Moser EI, Morris G, Derdikman D (2019).
  Dissociation between postrhinal cortex and downstream parahippocampal regions in the
  representation of egocentric boundaries. Current Biology 29(16):2751-2757.
  doi:10.1016/j.cub.2019.07.007. PMID 31378610.
- van Wijngaarden JB, Babl SS, Ito HT (2020). Entorhinal-retrosplenial circuits for
  allocentric-egocentric transformation of boundary coding. eLife 9:e59816.
  doi:10.7554/eLife.59816. PMID 33138915.
- Sugar J, Witter MP (2016). Postnatal development of retrosplenial projections to the
  parahippocampal region of the rat. eLife 5:e13925. doi:10.7554/eLife.13925. PMID 27008178.

Verification. abstract (all seven).

## Part B. Human infants: optic flow, posture and self-locomotion

### 9. Newborns already couple optic flow to stepping and head posture

What was done. Barbu-Roth and colleagues held 48 three-day-old newborns upright above a horizontal
surface onto which a pattern was projected: a checkerboard flowing toward the infant (the flow of
forward movement), a rotating pinwheel, or a static checkerboard, one minute each, and counted
stepping movements in the air. A second study (22 three-day-olds) compared flow toward and away
from the infant. Jouen and colleagues measured head pressure against a sensor while flow moved
past the sides of the face.

What was found. Newborns made more air steps with flow specifying forward movement (mean 8.60)
than with a static pattern (5.52) or a rotating one (5.92); the difference from static was
reliable (29 of 48 infants stepped more). In the second study, flow toward the infant gave more
steps than a static pattern, and flow away was intermediate. Jouen and colleagues are described as
finding that 3-day-olds retract the head in response to flow moving linearly past each side of
the face, for flow speeds up to 30 degrees per second.

Status. before-experience (three days after birth, before any locomotion).

Dispute. A later study (20 newborns) found that adding flow to a moving treadmill did not increase
stepping, which the authors attribute to the treadmill surface. The newborn result is a coupling
of movement to flow; it does not show that the newborn distinguishes its own movement from
movement of the scene.

Bears on. A whole-field motion signal that is read as "I am moving" and feeds posture and gait
can be a starting mechanism rather than something to learn.

References.
- Barbu-Roth M, Anderson DI, Despres A, Provasi J, Cabrol D, Campos JJ (2009). Neonatal stepping
  in relation to terrestrial optic flow. Child Development 80(1):8-14.
  doi:10.1111/j.1467-8624.2008.01241.x. PMID 19236388.
- Barbu-Roth M, Anderson DI, Despres A, Streeter RJ, Cabrol D, Trujillo M, Campos JJ, Provasi J
  (2014). Air stepping in response to optic flows that move toward and away from the neonate.
  Developmental Psychobiology 56(5):1142-1149. doi:10.1002/dev.21174. PMID 24604519.
- Barbu-Roth M, Siekerman K, Anderson DI, Donnelly A, Huet V, Goffinet F, Teulier C (2021). Can
  optic flow further stimulate treadmill-elicited stepping in newborns? Frontiers in Psychology
  12:665306. doi:10.3389/fpsyg.2021.665306. PMID 34054670.
- Jouen F, Lepecq JC, Gapenne O, Bertenthal BI (2000). Optic flow sensitivity in neonates. Infant
  Behavior and Development 23(3-4):271-284. doi:10.1016/S0163-6383(01)00044-3.

Verification. fulltext (Barbu-Roth 2009); abstract (2014, 2021); secondary (Jouen 2000, known here
only through the description in Barbu-Roth 2009 and in Uchiyama 2008).

### 10. Visual control of posture works before a posture is mastered and is re-tuned with each new posture

What was done. Bertenthal, Rose and Bai seated infants of 5, 7, 9 and 13 months on a force plate
in a moving room whose walls oscillated back and forth for 12 seconds, at several frequencies and
amplitudes. Lee and Aronson stood infants who had recently learned to stand in a moving room and
slid the walls. Butterworth and Hicks compared infants who could sit but not stand with infants
who could do both.

What was found. Seated infants' sway followed the frequency and amplitude of the wall movement,
even at 5 months before they could sit without support, and the match improved markedly over the
period when infants learn to sit. New standers swayed and even fell forward or backward as the
wall movement specified, and the authors conclude that the visual signal was more potent than the
non-visual ones. Infants who could not yet stand already used vision to stabilise sitting.

Status. continuously-calibrated (the coupling is in place early and is tuned again for each
posture).

Dispute. None found.

Bears on. The mapping from whole-field motion to body correction should exist from the start but
with gains that are adjusted whenever the body's configuration changes.

References.
- Bertenthal BI, Rose JL, Bai DL (1997). Perception-action coupling in the development of visual
  control of posture. Journal of Experimental Psychology: Human Perception and Performance
  23(6):1631-1643. doi:10.1037/0096-1523.23.6.1631. PMID 9425672.
- Lee DN, Aronson E (1974). Visual proprioceptive control of standing in human infants.
  Perception and Psychophysics 15(3):529-532. doi:10.3758/BF03199297.
- Butterworth G, Hicks L (1977). Visual proprioception and postural stability in infancy: a
  developmental study. Perception 6(3):255-262. doi:10.1068/p060255. PMID 866081.

Verification. abstract (all three). The age of Lee and Aronson's infants is not in the abstract;
a review (Anderson and colleagues 2013) describes a standing 13-month-old.

### 11. Using flow at the sides of the visual field to control posture follows self-locomotion, and locomotor training produces it

What was done. In a moving room either the whole enclosure moved or only the side walls and
ceiling moved (flow in the periphery only). Bertenthal and Bai tested 68 seated infants aged 5 to
14 months. Higgins and colleagues compared same-aged infants who crept on hands and knees, who did
not locomote but had used a wheeled walker, and who had no locomotor experience. Uchiyama and
colleagues repeated that comparison at about 8.5 months (12 creepers, 11 walker users, 11
non-locomotors) and then, in a second study, randomly assigned non-crawlers of 29 to 32 weeks to
15 days of 10 minutes driving a joystick-controlled powered cart (11 infants) or to no training
(12 infants). Postural response was the peak correlation between trunk sway and wall movement.

What was found. With side-wall flow only, 5-month-olds did not compensate and 9-month-olds did;
7-month-olds needed the whole room to move. At the same age, creepers responded to side-wall flow
more than non-locomotors (correlation 0.47 against 0.25), and walker users were intermediate
(0.39, a trend). After training, cart-driving infants rose from 0.39 to 0.52 while controls fell
from 0.39 to 0.33 (reliable interaction). When the whole room moved, the groups did not differ
(about 0.5 to 0.6 in all), so the basic response was already there.

Status. learned (caused by self-produced locomotion, including artificial locomotion).

Dispute. None found for the postural result. Infants in the cart controlled it only 9 to 26
percent of the time, so the dose of self-produced movement was small.

Bears on. Which part of the flow field signals one's own movement is learned from moving, so the
motion extractor's output should be related to the action just taken by learning, not by a fixed
rule.

References.
- Bertenthal BI, Bai DL (1989). Infants' sensitivity to optical flow for controlling posture.
  Developmental Psychology 25(6):936-945. doi:10.1037/0012-1649.25.6.936.
- Higgins CI, Campos JJ, Kermoian R (1996). Effect of self-produced locomotion on infant postural
  compensation to optic flow. Developmental Psychology 32(5):836-841.
  doi:10.1037/0012-1649.32.5.836.
- Uchiyama I, Anderson DI, Campos JJ, Witherington D, Frankel CB, Lejeune L, Barbu-Roth M (2008).
  Locomotor experience affects self and emotion. Developmental Psychology 44(5):1225-1231.
  doi:10.1037/a0013224. PMID 18793056.

Verification. fulltext (Uchiyama 2008); abstract (Higgins 1996); Bertenthal and Bai 1989 from the
ERIC database summary plus the descriptions in Uchiyama 2008 and in Bremner and colleagues 2011.

## Part C. The visual drop-off

### 12. Infants register a drop-off before they crawl, but cardiac acceleration and avoidance appear only after locomotor experience

What was done. Campos, Langer and Krowitz placed infants younger than crawling age directly on
the glass over the deep or the shallow side and recorded heart rate. Campos, Bertenthal and
Kermoian reported four studies: same-aged infants with and without crawling experience,
non-crawlers given a wheeled walker, one orthopaedically handicapped infant followed over time,
and infants who began crawling at different ages. Dahl and colleagues randomly assigned
non-crawlers of about 29 to 30 weeks to 15 days of 10 minutes driving a powered cart (12 infants)
or no training (11) and then lowered them toward each side while recording heart rate; in a second
group of 27 crawlers (mean 42 weeks) they related moving-room sway to crossing.

What was found. Before crawling, heart rate slowed over the deep side and barely changed over the
shallow side, and distress was less frequent on the deep side: the two sides were told apart
without wariness. With age held constant, crawling experience predicted wariness; walker
experience produced it; the handicapped infant showed none for as long as he could not move; and time since
crawling onset, not age, predicted avoidance. Cart-trained infants showed heart-rate acceleration
over the deep side relative to the shallow side (3.1 beats per minute) and controls did not (minus
2.1). The increase in sway coupling to side-wall flow accounted statistically for the training
effect. Among crawlers, 11 of 27 refused the deep side on both trials and stronger sway coupling
predicted refusal.

Status. learned (the wary response; the depth difference itself is registered earlier).

Dispute. Three disputes. (a) Rader, Bausano and Richards (22 infants aged 6.7 to 12.3 months) and
Richards and Rader (49 infants aged 7 to 13 months, and 40 tested at 9 or 12 months) found that
the age at which crawling began, not the amount of crawling, separated infants who crossed from
those who avoided: early crawlers crossed. They argued for maturation and against learning from
locomotion. (b) Adolph, Kretch and LoBue argue that avoidance is not fear: avoiding infants show
neutral or positive facial expressions, explore the edge, and after two weeks of crawling show
the cardiac acceleration without avoiding. (c) Walk, Shepherd and Miller note that the infant
studies lure the infant across, which measures reluctance and not depth discrimination. The
control group in Dahl's study also made fewer laboratory visits, a limitation the authors
acknowledge.

Bears on. A discontinuity in the depth channel can be delivered by the perception stage from the
start, but what that discontinuity means for the agent's own movement has to be learned from
moving.

References.
- Campos JJ, Langer A, Krowitz A (1970). Cardiac responses on the visual cliff in prelocomotor
  human infants. Science 170(3954):196-197. doi:10.1126/science.170.3954.196. PMID 5456616.
- Campos JJ, Bertenthal BI, Kermoian R (1992). Early experience and emotional development: the
  emergence of wariness of heights. Psychological Science 3(1):61-64.
  doi:10.1111/j.1467-9280.1992.tb00259.x.
- Dahl A, Campos JJ, Anderson DI, Uchiyama I, Witherington DC, Ueno M, Poutrain-Lejeune L,
  Barbu-Roth M (2013). The epigenesis of wariness of heights. Psychological Science
  24(7):1361-1367. doi:10.1177/0956797613476047. PMID 23722981.
- Rader N, Bausano M, Richards JE (1980). On the nature of the visual-cliff-avoidance response in
  human infants. Child Development 51(1):61-68. PMID 7363749.
- Richards JE, Rader N (1981). Crawling-onset age predicts visual cliff avoidance in infants.
  Journal of Experimental Psychology: Human Perception and Performance 7(2):382-387.
  doi:10.1037/0096-1523.7.2.382. PMID 6453931.
- Adolph KE, Kretch KS, LoBue V (2014). Fear of heights in infants? Current Directions in
  Psychological Science 23(1):60-66. doi:10.1177/0963721413498895. PMID 25267874.

Verification. fulltext (Dahl 2013; Adolph, Kretch and LoBue 2014); abstract (the other four).

### 13. What infants learn at an edge is tied to the posture they learned it in

What was done. Adolph tested 9-month-olds at the edge of an adjustable gap in the support
surface, once sitting (a posture they had months of practice in) and once crawling (new to them).
In a longitudinal study she tested infants on adjustable slopes from their first week of crawling
until weeks after they began to walk. Kretch and Adolph tested experienced 12-month-old crawlers
(16), novice 12-month-old walkers (17) and experienced 18-month-old walkers (18) on a real
adjustable drop-off.

What was found. Sitting, infants avoided reaching across risky gaps; crawling, the same infants
fell into risky gaps while trying to reach across. Over weeks of crawling, judgments on slopes became accurate; when the
same infants began to walk they attempted impossibly steep slopes again and had to relearn.
Experienced crawlers refused risky drop-offs; novice walkers of the same age stepped over the
edge repeatedly; experienced walkers refused.

Status. continuously-calibrated.

Dispute. On the glass-covered visual drop-off the result is the opposite. Witherington and
colleagues compared 20 experienced crawlers with 20 same-aged new walkers: the new walkers
avoided the deep side even more consistently. Burnay and colleagues (102 infants on a real
drop-off and a water edge) found that crawling experience and total locomotor experience, not
walking experience, predicted avoidance in walkers, which suggests partial carry-over. The two
camps use different apparatus (a real edge the infant can fall from against a glass-covered one),
and the disagreement is unresolved.

Bears on. Learned predictions about what a movement will do should be stored against the body
configuration and action they were learned with, and should not be assumed to carry over to a new
configuration.

References.
- Adolph KE (2000). Specificity of learning: why infants fall over a veritable cliff.
  Psychological Science 11(4):290-295. doi:10.1111/1467-9280.00258.
- Adolph KE (1997). Learning in the development of infant locomotion. Monographs of the Society
  for Research in Child Development 62(3):1-158. PMID 9394468.
- Kretch KS, Adolph KE (2013). Cliff or step? Posture-specific learning at the edge of a drop-off.
  Child Development 84(1):226-240. doi:10.1111/j.1467-8624.2012.01842.x. PMID 22906143.
- Witherington DC, Campos JJ, Anderson DI, Lejeune L, Seah E (2005). Avoidance of heights on the
  visual cliff in newly walking infants. Infancy 7(3):285-298. doi:10.1207/s15327078in0703_4.
  PMID 33430562.
- Burnay C, Cordovil R, Button C, Croft JL, Schofield M, Pereira J, Anderson DI (2021). The effect
  of specific locomotor experiences on infants' avoidance behaviour on real and water cliffs.
  Developmental Science 24(3):e13047. doi:10.1111/desc.13047. PMID 33037732.

Verification. abstract (all five).

## Part D. Frames of reference in human infancy

### 14. The first location code for action is eye-centred; a body-centred code appears between 3 and 7 months

What was done. Gilmore and Johnson gave 3-month-old and 7-month-old infants a "double-step" task:
two brief visual targets flashed in sequence, so that after looking to the first, the second is no
longer where it was on the retina. The direction of the second eye movement shows which
coordinates were used.

What was found. Seven-month-olds, like adults, aimed the second eye movement at the target's true
location, taking their own first eye movement into account. Three-month-olds tended to aim where
the second target had been on the retina, ignoring the displacement caused by their own eye
movement.

Status. unknown (not present at 3 months, present at 7 months; maturation and experience were not
separated; the authors suggest experience).

Dispute. None found. The authors state that the result goes against the view that body-centred
representations are present from birth.

Bears on. Even "location relative to the agent" is a derived code: the starting code is location
on the sensor, and correcting it for the agent's own sensor movement is acquired.

Reference.
- Gilmore RO, Johnson MH (1997). Body-centered representations for visually-guided action emerge
  during early infancy. Cognition 65(1):B1-B9. doi:10.1016/S0010-0277(97)00038-3. PMID 9455172.

Verification. abstract.

### 15. After being moved, infants of 6 to 9 months repeat the body-relative response, but not always

What was done. Several tasks share one design: the infant learns that an event occurs, or a target
is hidden, at one of two or more locations; the infant is then moved (often by 180 degrees) so
that the correct location is on the other side of the body; the first look or reach is scored.
Acredolo tested infants at 6, 11 and 16 months (four experiments, 72 infants) trained to expect an
event to their right or left and then moved so that their view was reversed. Rieser tested 6-month-olds with four doors under six conditions. Bremner and
Bryant, and Bremner, tested 9-month-olds (80 and 32 infants) reaching for a target hidden under
one of two covers. McKenzie, Day and Ihsen tested 6- and 8-month-olds who were first trained from
two different facing directions. Keating, McKenzie and Day tested 8-month-olds in a square or a
circular room, with or without a landmark at the event.

What was found. With no distinctive marking, 6-month-olds turned the way they had turned in
training, that is, to the old body-relative side (Acredolo; Rieser). Nine-month-olds who had
searched successfully on one side repeated that reach after being moved; prior searching at one
place strengthened this (Bremner). But the body-relative response was not the only code
available: 6-month-olds went to the correct door when gravity gave a reference (the infant was
tilted) and sometimes when the doors were patterned (Rieser); 6- and 8-month-olds trained from two
facing directions looked to the correct place from a third (McKenzie); 8-month-olds used both the
shape of the room and a landmark (Keating); and 9-month-olds did better after they themselves were
moved than after the hiding places were moved, and better when the two covers differed than when
the two backgrounds differed (Bremner).

Status. contested.

Dispute. Acredolo and Bremner describe a body-centred stage that gives way to a world-centred one
near the end of the first year. McKenzie and colleagues conclude that young infants "are not
exclusively limited to a fixed egocentric reference system". The difference is largely procedural:
training from a single viewpoint with a reinforced turn produces the body-relative response;
training from two viewpoints, or a distinctive marker at the target, reduces it. The underlying observation in both camps is the same: when nothing else is available
the infant repeats the response, and whether something else is used depends on how salient it is.

Bears on. When the agent moves and nothing marks the target, the default prediction is that the
target keeps its agent-relative location; correcting that default needs either a marker at the
target or a learned compensation for the agent's own movement.

References.
- Acredolo LP (1978). Development of spatial orientation in infancy. Developmental Psychology
  14(3):224-234. doi:10.1037/0012-1649.14.3.224.
- Rieser JJ (1979). Spatial orientation of six-month-old infants. Child Development
  50(4):1078-1087. doi:10.2307/1129334.
- Bremner JG, Bryant PE (1977). Place versus response as the basis of spatial errors made by
  young infants. Journal of Experimental Child Psychology 23(1):162-171.
  doi:10.1016/0022-0965(77)90082-0.
- Bremner JG (1978). Egocentric versus allocentric spatial coding in nine-month-old infants:
  factors influencing the choice of code. Developmental Psychology 14(4):346-355.
  doi:10.1037/0012-1649.14.4.346.
- McKenzie BE, Day RH, Ihsen E (1984). Localization of events in space: young infants are not
  always egocentric. British Journal of Developmental Psychology 2(1):1-9.
  doi:10.1111/j.2044-835X.1984.tb00529.x.
- Keating MB, McKenzie BE, Day RH (1986). Spatial localization in infancy: position constancy in a
  square and circular room with and without a landmark. Child Development 57(1):115-124.
  PMID 3948589.

Verification. abstract (Rieser 1979, Bremner 1978, McKenzie 1984, Keating 1986). For Acredolo 1978
only the ERIC summary and the first line of the abstract were read; the results by age come from
secondary descriptions. For Bremner and Bryant 1977 only the ERIC summary was read; the direction
of the result is confirmed by Bremner 1978.

### 16. A marker at the target is used from about 6 to 11 months; relations between two markers from about 8.5 months

What was done. Acredolo (1978) and Acredolo and Evans (1980, infants of 6, 9 and 11 months) added
a distinctive marker around the correct window. Lew, Bremner and Lefkovitch tested 96 infants of
6, 8.5 and 12 months who had to turn to a target after being moved to a new position and facing
direction; the target lay between two landmarks or in a surround with no distinctive landmarks.

What was found. Acredolo's results are described as body-relative responding at 6 months whether
or not the marker was present, correct responding at 11 months when the marker was present, and
correct responding at 16 months without it. In Lew's task 6-month-olds did poorly in both
conditions, 8.5-month-olds were reliably better with the two landmarks (and a follow-up confirmed
they used both), and 12-month-olds succeeded with or without landmarks.

Status. unknown (emerges between 6 and 12 months; the age coincides with the onset of crawling,
but these studies did not manipulate experience).

Dispute. Rieser (1979) found some marker use at 6 months, earlier than Acredolo. Lew and
colleagues present 8.5 months as earlier than previous work, which had placed relational landmark
use at the end of the first year.

Bears on. A world-centred code can be had without a map: it is the relation (distance and
direction) between the target and other tracked items, and infants begin to use such relations in
the second half of the first year.

References.
- Acredolo (1978), as in finding 15.
- Acredolo LP, Evans D (1980). Developmental changes in the effects of landmarks on infant spatial
  behavior. Developmental Psychology 16(4):312-318. doi:10.1037/0012-1649.16.4.312.
- Lew AR, Bremner JG, Lefkovitch LP (2000). The development of relational landmark use in six- to
  twelve-month-old infants in a spatial orientation task. Child Development 71(5):1179-1190.
  doi:10.1111/1467-8624.00222. PMID 11108090.

Verification. abstract (Lew 2000); secondary (Acredolo 1978 results by age; Acredolo and Evans
1980).

### 17. At 4.5 months, coding a location relative to the surroundings after being moved depends on prior experience of moving in that space

What was done. Kaufman and Needham habituated 4.5-month-olds to a display near one corner of a
table. Before the test the infant was either carried to the opposite side of the table or left in
place, and the display was either secretly moved to the diagonally opposite corner or left in
place. Looking time at test was measured (three experiments).

What was found. Infants generally looked longer when the display's real location had changed,
whether or not they themselves had been moved, and not when only its location relative to their
body had changed. In the third experiment, where infants had less experience of being moved around
the test chamber beforehand, the pattern reversed: they looked longer at a change in the
display's body-relative location.

Status. learned (within the session: the surroundings-relative response depended on experience of
moving around that particular space).

Dispute. This is the youngest age at which surroundings-relative coding after movement is claimed,
and it rests on looking time, not on search; search tasks at 6 months give the opposite picture
(finding 15). No independent replication was found.

Bears on. Seeing how the view changes while moving through a particular space is what allows a
location to be held fixed relative to that space; without that exposure the agent-relative
location is what is kept.

Reference.
- Kaufman J, Needham A (2011). Spatial expectations of young human infants, following passive
  movement. Developmental Psychobiology 53(1):23-36. doi:10.1002/dev.20484. PMID 20806293.

Verification. abstract.

### 18. Compensating for one's own rotation without landmarks improves from 4 to 19 months and is still imprecise in toddlers

What was done. Tyler and McKenzie rotated infants of 4 to 8 months to a new facing direction in a
featureless surround and recorded looking toward a learned target site. Lepecq and Lafaite
passively rotated infants of 7, 11, 14 and 19 months through six full turns inside a circular
enclosure with no markings and recorded head turning to the unseen site. Bremner and colleagues
(2011) used a rotating cylindrical room with infants of 7, 9 and 12 months and adults to set
visual flow against inner-ear rotation signals. Bremner, Knowles and Andreasen had children of
1.5 to 4 years walk 180 degrees around four hiding places they could not see during the walk.
Newcombe and colleagues tested children of 16 to 36 months searching for a buried target after
moving around a long box, with the surroundings curtained off or visible.

What was found. Localisation after rotation in a featureless surround improved between 4 and 8
months and at 8 months depended on how the infant had been trained. After passive rotation,
infants of 11, 14 and 19 months turned to the correct side, 7-month-olds did not, and only
19-month-olds turned to the correct position. Seven-month-olds followed visual flow, 9-month-olds
followed the inner-ear signal, 12-month-olds followed vision again, and infants at every age
showed some influence of both, whereas adults followed visual flow precisely. Children of 1.5 to
4 years made errors that reflected incomplete compensation for their own movement, with few errors
by 3 years. Toddlers of 16 to 36 months searched above chance after moving with the surroundings
hidden, but less accurately than when they had not moved, and this cost did not shrink with age.

Status. unknown (a gradual improvement over the first two years; no study manipulated experience
directly, but see finding 19).

Dispute. Tyler and McKenzie conclude that updating from body-movement signals works from the
second half of the first year, "contrary to earlier findings" that had found only body-relative
responding. Bremner and colleagues point out that a finely textured surround still gives visual
flow, so "no landmarks" does not mean "no vision".

Bears on. The change in a target's agent-relative location caused by the agent's own turn is
exactly a per-channel change conditioned on the action taken, and infants take more than a year
to get it right.

References.
- Tyler D, McKenzie BE (1990). Spatial updating and training effects in the first year of human
  infancy. Journal of Experimental Child Psychology 50(3):445-461.
  doi:10.1016/0022-0965(90)90080-R. PMID 2262764.
- Lepecq JC, Lafaite M (1989). The early development of position constancy in a no-landmark
  environment. British Journal of Developmental Psychology 7(4):289-306.
  doi:10.1111/j.2044-835X.1989.tb00806.x.
- Bremner JG, Hatton F, Foster KA, Mason U (2011). The contribution of visual and vestibular
  information to spatial orientation by 6- to 14-month-old infants and adults. Developmental
  Science 14(5):1033-1045. doi:10.1111/j.1467-7687.2011.01051.x.
- Bremner JG, Knowles L, Andreasen G (1994). Processes underlying young children's spatial
  orientation during movement. Journal of Experimental Child Psychology 57(3):355-376.
  doi:10.1006/jecp.1994.1017. PMID 8027705.
- Newcombe N, Huttenlocher J, Drummey AB, Wiley JG (1998). The development of spatial location
  coding: place learning and dead reckoning in the second and third years. Cognitive Development
  13(2):185-200. doi:10.1016/S0885-2014(98)90038-7.

Verification. abstract (Tyler and McKenzie 1990, Lepecq and Lafaite 1989, Bremner 1994); abstract
plus the introduction of the author manuscript (Bremner 2011); secondary (Newcombe 1998).

### 19. Self-produced locomotion improves search after one's own displacement, mostly by keeping the target location in view

What was done. Bai and Bertenthal tested 33-week-old infants who did not yet crawl (20), who
crawled on the belly (10) or who crept on hands and knees (18): a target was hidden in one of two
containers and then either the infant or the containers were rotated 180 degrees. Kermoian and
Campos tested 8.5-month-olds who did not locomote, who did not locomote but had walker
experience, or who crept, on search after a delay. Bell and Fox tested 76 eight-month-olds.
Acredolo, Adams and Goodwyn tested infants at 12 and 18 months who either moved themselves or were
guided by a parent to the far side of a transparent box holding a hidden target, with clear or
opaque sides. Schmuckler and Tsang-Tong rotated infants of 9.5 to 18 months, or the containers, in
light or in darkness. Clearfield tested novice and expert crawlers and walkers finding a hidden
goal in a large space. Yan and colleagues pooled 19 studies (1,029 children aged 4 to 144 months).

What was found. After the infant was rotated, hands-and-knees creepers found the target far more
often than non-crawlers (about 72 percent against 25 percent on the first trial, with belly
crawlers at about 30 percent); when the containers were rotated the groups did not differ.
Creepers and walker users with nine or more weeks of experience searched correctly after a delay
far more often than non-locomotors (about 76 percent against 13 percent); belly crawlers did not
benefit. Any amount of hands-and-knees experience helped in the Bell and Fox sample. At 12 months,
moving oneself gave more correct searches than being moved, and correct search went with keeping
the eyes on the target location; with opaque sides that prevented this, moving oneself no longer
helped; by 18 months infants succeeded without tracking. Search was best after the infant's own
movement in the light, and equally poor after movement in the dark or after the containers moved.
Infants with less than six weeks of crawling, or of walking, could not find the goal, and what
crawlers had learned did not carry over to walking. Across studies locomotor experience and
locomotor training improved search.

Status. learned.

Dispute. The effect of locomotor experience is robust, but what carries it is disputed. Acredolo
and colleagues conclude that "the tracking and not the active movement per se was the critical
factor". Bai and Bertenthal found that tracking predicted success but did not differ between
locomotor groups, so tracking was not the whole story. An unpublished thesis (Jewell 1999, infants
of 13 to 15 months) found no advantage of walking oneself over being wheeled. In 4- to
6-year-olds, Foreman and colleagues found that choosing the route mattered more than walking it:
children pushed in a chair who directed the route did as well as free walkers, and children led on
foot did nearly as well; only those with neither their own movement nor their own choice did
badly.

Bears on. Moving oneself helps because it makes the agent keep attending to a location through
the movement and see the view change in step with the movement; a design that tracks a selected
feature group across the agent's own movement gets the same benefit.

References.
- Bai DL, Bertenthal BI (1992). Locomotor status and the development of spatial search skills.
  Child Development 63(1):215-226. PMID 1551326.
- Kermoian R, Campos JJ (1988). Locomotor experience: a facilitator of spatial cognitive
  development. Child Development 59(4):908-917. PMID 3168629.
- Bell MA, Fox NA (1997). Individual differences in object permanence performance at 8 months:
  locomotor experience and brain electrical activity. Developmental Psychobiology 31(4):287-297.
  PMID 9413676.
- Acredolo LP, Adams A, Goodwyn SW (1984). The role of self-produced movement and visual tracking
  in infant spatial orientation. Journal of Experimental Child Psychology 38(2):312-327.
  doi:10.1016/0022-0965(84)90128-0. PMID 6491598.
- Schmuckler MA, Tsang-Tong HY (2000). The role of visual and body movement information in infant
  search. Developmental Psychology 36(4):499-510. PMID 10902701.
- Clearfield MW (2004). The role of crawling and walking experience in infant spatial memory.
  Journal of Experimental Child Psychology 89(3):214-241. doi:10.1016/j.jecp.2004.07.003.
  PMID 15501452.
- Yan JH, Thomas JR, Downing JH (1998). Locomotion improves children's spatial search: a
  meta-analytic review. Perceptual and Motor Skills 87(1):67-82. doi:10.2466/pms.1998.87.1.67.
  PMID 9760628.
- Foreman N, Foreman D, Cummings A, Owens S (1990). Locomotion, active choice, and spatial memory
  in children. Journal of General Psychology 117(2):215-233.
  doi:10.1080/00221309.1990.9921139. PMID 2366054.

Verification. abstract (all eight). The percentages for Bai and Bertenthal and for Kermoian and
Campos come from the review by Anderson and colleagues (2013, Frontiers in Psychology 4:440,
doi:10.3389/fpsyg.2013.00440), read in full text.

## Part E. Active against passive movement

### 20. The yoked-kitten result: self-produced movement, or attention to a changing scene?

What was done. Held and Hein (1963) reared ten pairs of kittens in darkness for their first 8 to
12 weeks and then gave each pair three hours a day in a patterned cylinder. In each pair one
kitten walked in a harness; its movements were transmitted mechanically to a carrier holding the
other, which therefore received equivalent visual motion without producing it. Neither could see
its own limbs. Tests were
visually guided paw placement onto an approaching surface, a blink to an approaching hand, and
choice of side on a visual drop-off. Walk, Shepherd and Miller (1988) repeated the passive
condition with 47 kittens reared in the dark to 40 days and then given three hours of light a day
for ten days: 4 walked freely, 11 were held passively in a holder with nothing to watch, 10 were
held passively facing small toy cars circling a track, 4 were held in a holder on a cart they
could drive in a circle by lifting the head onto a switch, 10 stayed in the dark, and 8 were
reared in normal light.

What was found. In Held and Hein's study every active kitten developed guided paw placement and
the blink and chose the shallow side on all 12 trials, while their passive partners had neither
response and chose sides near chance (4 to 8 shallow choices of 12). Pupil reflex, visual
pursuit of a moving target and touch-triggered paw placement were reported as normal in all
animals. Passive kittens that were then given two days of free movement in the light quickly
developed normal paw placement and drop-off behaviour. In Walk's study, on the first
test at a 47 cm drop the passive kittens averaged 7.1 shallow descents of 12, the car-watching
kittens 9.2 (reliably more, one-tailed) and the cart-driving kittens 8.0 (not reliably more);
passive and dark-reared kittens took the most test days to reach criterion. On paw placement,
visual following and the blink, the passive kittens did not differ from the two attention groups;
dark-reared kittens were slowest on everything except the blink.

Status. contested.

Dispute. Held and Hein concluded that self-produced movement with its concurrent visual feedback
is essential for visually guided behaviour. Walk and colleagues concluded that "the attention of
the kitten to the environment is important, not whether the kitten actively walks through it".
Three cautions apply to the critique: its groups were small (4 active, 4 cart), the key
difference was reliable only with a one-tailed test, and the cart group did produce its own
movement through the scene (by a head switch), so only the car-watching group is a clean test of
passive viewing. Walk and colleagues also note that work on prism adaptation in adults, which
Held had used to argue the same point, was later found to occur with passive exposure when the
person was given information about the mismatch. The same paper adds that the human infant
visual-drop-off studies (finding 12) measure reluctance to be lured across, not depth
discrimination. Hein and Held's later work narrowed their own claim (see "Supporting results").

Bears on. The requirement is not that the agent's legs move but that the agent attends to visual
change that is contingent on movement; an attention mechanism that selects the changing scene is
part of what makes self-movement instructive.

References.
- Held R, Hein A (1963). Movement-produced stimulation in the development of visually guided
  behavior. Journal of Comparative and Physiological Psychology 56(5):872-876.
  doi:10.1037/h0040546. PMID 14050177.
- Walk RD, Shepherd JD, Miller DR (1988). Attention and the depth perception of kittens. Bulletin
  of the Psychonomic Society 26(3):248-251. doi:10.3758/BF03337301.

Verification. fulltext (Walk, Shepherd and Miller 1988). Held and Hein 1963 has no abstract in
PubMed; its method and results were taken from a teaching summary of the paper and from Walk and
colleagues' description, so it is labelled secondary.

## Part F. Later development, visual experience and lifelong calibration

### 21. Path integration without vision, and whether it needs visual experience

What was done. Landau, Gleitman and Spelke led one congenitally blind child of 2.5 years, and
blindfolded sighted children and adults, from one location to each of two others and then asked
for the untravelled path between those two. Morrongiello and colleagues repeated a four-location
version with groups of sighted and congenitally blind children, coding the exact path. Rieser,
Guth and Hill asked sighted, late-blind and early-blind adults to point to remembered targets
after walking to a new position without vision, or after only imagining standing there. Loomis
and colleagues gave blindfolded sighted, late-blind and congenitally blind adults route
retracing, return-to-start and pointing tasks.

What was found. The blind child took the novel path, as did the blindfolded sighted participants.
In the larger study blind children matched sighted children on every measure except accuracy of
final position, where they were worse, and the directness of novel paths was poor enough in young
children that the authors urge caution. Walking to the new position greatly helped sighted and
late-blind adults but did not help early-blind adults, who were no better than when imagining.
Loomis and colleagues found performance poor in all groups, with differences between groups
"neither large nor consistent across tasks".

Status. contested.

Dispute. Two disputes. (a) Landau and colleagues read their result as showing that the child's
movement is guided by "knowledge of the Euclidean properties of a spatial layout" and by
"principles for making inferences"; this presumes innate geometric knowledge and is a top-down
reading. The measurement itself (one child, a path with error) was not reproduced in strength by
Morrongiello and colleagues. (b) Rieser and colleagues conclude that visual experience is needed
for updating self-to-target relations when walking without vision; Loomis and colleagues find
"little indication that spatial competence strongly depends on prior visual experience".

Bears on. Whether a movement-driven update of agent-relative locations can be learned from
movement alone, or needs the view to change during movement in order to be calibrated, is not
settled by human evidence.

References.
- Landau B, Gleitman H, Spelke E (1981). Spatial knowledge and geometric representation in a child
  blind from birth. Science 213(4513):1275-1278. doi:10.1126/science.7268438. PMID 7268438.
- Morrongiello BA, Timney B, Humphrey GK, Anderson S, Skory C (1995). Spatial knowledge in blind
  and sighted children. Journal of Experimental Child Psychology 59(2):211-233.
  doi:10.1006/jecp.1995.1010. PMID 7722435.
- Rieser JJ, Guth DA, Hill EW (1986). Sensitivity to perspective structure while walking without
  vision. Perception 15(2):173-188. doi:10.1068/p150173. PMID 3774488.
- Loomis JM, Klatzky RL, Golledge RG, Cicinelli JG, Pellegrino JW, Fry PA (1993). Nonvisual
  navigation by blind and sighted: assessment of path integration ability. Journal of
  Experimental Psychology: General 122(1):73-91. doi:10.1037/0096-3445.122.1.73. PMID 8440978.

Verification. abstract (all four). Top-down flag: yes, for the Landau interpretation.

### 22. Finding a place from distant landmarks alone comes late: about 2 years in children, about P20 in rats

What was done. Newcombe and colleagues tested children of 16 to 36 months searching for a buried
target with the surrounding room visible or curtained. Ribordy and colleagues tested children of
18 months to 5 years searching for rewards under cups spread over an open arena, with or without
local markers at the reward cups. Rudy and colleagues tested rat pups in a water tank with a
hidden platform that was either marked by a nearby cue or findable only from distant room cues.

What was found. The children's study is described as showing a relatively late emergence of place
learning from distant landmarks, with a marked difference between children of about 18 and about
24 months. In the arena, with one reward location among four and no local marker, children of 25
to 39 months succeeded and those of 18 to 23 months did not; with three reward locations among 18,
children of 25 to 42 months failed and those older than 43 months succeeded. Rat pups could use a
nearby cue at P17 but showed the first signs of using distant cues only at P20.

Status. unknown (late-emerging in both species; maturation and experience not separated).

Dispute. None about the order. The exact age for children depends on how many locations must be
told apart.

Bears on. Coding a location by its relation to several far-off features is a late and hard
achievement in both species; a marker next to the target, and one's own movement record, serve
long before it.

References.
- Newcombe and colleagues (1998), as in finding 18.
- Ribordy F, Jabes A, Banta Lavenex P, Lavenex P (2013). Development of allocentric spatial memory
  abilities in children from 18 months to 5 years of age. Cognitive Psychology 66(1):1-29.
  doi:10.1016/j.cogpsych.2012.08.001. PMID 23037305.
- Rudy JW, Stadler-Morris S, Albert P (1987). Ontogeny of spatial navigation behaviors in the rat:
  dissociation of "proximal"- and "distal"-cue-based behaviors. Behavioral Neuroscience
  101(1):62-73. doi:10.1037/0735-7044.101.1.62. PMID 3828056.

Verification. abstract (Ribordy 2013, Rudy 1987); secondary (Newcombe 1998).

### 23. Landmark and self-movement estimates are kept separate until after 8 years

What was done. Nardini and colleagues had children of 4 to 5 and 7 to 8 years and adults pick up
an item in a dark arena, walk a short path, and return it to its place, with only visual
landmarks, only their own movement record, or both available; a fourth condition shifted the
landmarks to put the two in conflict.

What was found. Adults were less variable with both sources than with either alone. Children in
both age groups were not: having both sources did not reduce their variability, and in the
conflict condition their responses followed one source or the other from trial to trial.

Status. unknown (a late change; no experience manipulation).

Dispute. None about the measurements. The paper fits two models to the conflict data (weighted
averaging and alternation) and describes adults as "nearly optimal"; model excluded.

Bears on. Early in development each location code is used on its own and they take turns; merging
them into one estimate is not something the starting system needs to do.

Reference.
- Nardini M, Jones P, Bedford R, Braddick O (2008). Development of cue integration in human
  navigation. Current Biology 18(9):689-693. doi:10.1016/j.cub.2008.04.021. PMID 18450447.

Verification. abstract. Model excluded.

### 24. Adults recalibrate the relation between their own movement and its visual result within minutes

What was done. Rieser and colleagues, across ten experiments, changed the relation between an
action and its perceptible result in adults: for example walking on a treadmill at one speed while
being pulled through the surroundings at another, so that optic flow no longer matched leg
movement. They then tested walking without vision to a previously seen target, turning in place,
and throwing.

What was found. People rapidly adjusted the calibration of walking, turning and throwing. The
adjustment carried over to other actions that serve the same purpose and produce the same
perceptible result (for example another way of moving forward) but not to unrelated actions.

Status. continuously-calibrated.

Dispute. None found.

Bears on. The learned relation between an action and the resulting change in agent-relative
locations must stay adjustable for life, and it is organised by what the action achieves, not by
which limb does it.

Reference.
- Rieser JJ, Pick HL Jr, Ashmead DH, Garing AE (1995). Calibration of human locomotion and models
  of perceptual-motor organization. Journal of Experimental Psychology: Human Perception and
  Performance 21(3):480-497. doi:10.1037/0096-1523.21.3.480. PMID 7790829.

Verification. abstract. (The "models" in the title are verbal accounts of how adjustments
generalise, not computational models.)

### 25. Placing touch in external space, and preferring a frame fixed to the surroundings, depend on early visual experience

What was done. Begum Ali and colleagues touched the feet of 4-month-old and 6-month-old infants
with the legs crossed or uncrossed and scored which foot moved. Bremner and colleagues did the
same with the hands at 6.5 and 10 months. Roeder and colleagues asked congenitally blind,
late-blind and sighted adults which hand was touched first, with hands crossed or uncrossed.
Pasqualotto and colleagues had congenitally blind, late-blind and blindfolded sighted adults learn
a room-sized regular array of items by touch and tested which reference frame their memory used.

What was found. Six-month-olds, like adults, made more errors with crossed feet, the sign that a
touch is being assigned a place in external space; 4-month-olds made no more errors crossed than
uncrossed and outperformed the older infants. Remapping across crossed hands developed between
6.5 and 10 months. Sighted and late-blind adults were impaired by crossing the hands;
congenitally blind adults were not, and were better at the judgment overall. People with visual
experience preferred a frame based on the layout of the array; congenitally blind people
preferred a frame based on their own body.

Status. needs-early-experience (visual experience in childhood).

Dispute. None found for these four studies. They concern touch and memory for layouts, not vision
itself, so they bear on where the external frame comes from, not on visual perception directly.

Bears on. A frame fixed to the surroundings is not the default; the default is a frame fixed to
the body surface, and the external frame is built from visual experience in the first months.

References.
- Begum Ali J, Spence C, Bremner AJ (2015). Human infants' ability to perceive touch in external
  space develops postnatally. Current Biology 25(20):R978-R979. doi:10.1016/j.cub.2015.08.055.
  PMID 26485368.
- Bremner AJ, Mareschal D, Lloyd-Fox S, Spence C (2008). Spatial localization of touch in the
  first year of life: early influence of a visual spatial code and the development of remapping
  across changes in limb position. Journal of Experimental Psychology: General 137(1):149-162.
  doi:10.1037/0096-3445.137.1.149. PMID 18248134.
- Roeder B, Roesler F, Spence C (2004). Early vision impairs tactile perception in the blind.
  Current Biology 14(2):121-124. PMID 14738733.
- Pasqualotto A, Spiller MJ, Jansari AS, Proulx MJ (2013). Visual experience facilitates
  allocentric spatial representation. Behavioural Brain Research 236(1):175-179.
  doi:10.1016/j.bbr.2012.08.042. PMID 22960256.

Verification. abstract (all four).

## Supporting results (not counted among the 25 findings)

A. Guided limb placement needs sight of one's own moving limb. Kittens reared without sight of
their limbs extended the forelimbs when carried toward a surface edge (a response triggered by the
approaching surface) but could not steer the paws onto the solid parts of an interrupted surface.
Infant macaques reared from birth without sight of their body parts, when one hand was exposed at
35 days, stared at it for long periods and reached poorly; reaching improved over ten hours of
seeing the hand, with little carry-over to the unexposed hand. Status: needs-early-experience for
guided reaching; the surface-triggered extension does not need it. Verified from abstracts.
- Hein A, Held R (1967). Dissociation of the visual placing response into elicited and guided
  components. Science 158(3799):390-392. doi:10.1126/science.158.3799.390. PMID 6061894.
- Held R, Bauer JA Jr (1967). Visually guided reaching in infant monkeys after restricted rearing.
  Science 155(3763):718-720. doi:10.1126/science.155.3763.718. PMID 4959671.

B. Rat pups return home directly from their first excursions. On an open table with the litter
huddle as home, pups aged 14 to 65 days made outward trips that grew longer and more winding from
P16 to P22, while return trips were always more direct and faster. The authors read the returns as
path integration; that reading was not tested by removing cues. Verified from the abstract.
- Loewen I, Wallace DG, Whishaw IQ (2005). The development of spatial capacity in piloting and
  dead reckoning by infant rats: use of the huddle as a home base for spatial navigation.
  Developmental Psychobiology 46(4):350-361. doi:10.1002/dev.20063. PMID 15832318.

C. Infants whose locomotion is delayed. A review reports seven infants with spina bifida who began
to crawl between 8.5 and 13.5 months: correct search for a hidden target rose from 14 percent of
trials before crawling to 64 percent after. Known here only through that review (Anderson and
colleagues 2013, Frontiers in Psychology 4:440, doi:10.3389/fpsyg.2013.00440); secondary.

D. Search at a previously correct location. Piaget's observation that infants of about 8 to 12
months search where a target was found before, after watching it hidden somewhere else, was
examined in a pooled analysis of the many later studies: the error depends strongly on age, on
the delay before search, and on the number of hiding places, and at every age some combination of
delay and number of places gives above-chance errors and some other combination gives accurate
search. Piaget's own book was not read for this note; verified from the abstract of the pooled
analysis.
- Wellman HM, Cross D, Bartsch K (1987). Infant search and object permanence: a meta-analysis of
  the A-not-B error. Monographs of the Society for Research in Child Development 51(3):1-67.
  PMID 3683418.

---

# Developmental order

## Rat (days after birth)

- P1 to P12: fibres from retrosplenial cortex reach the parahippocampal region with adult-like
  layout from P1 and adult density by P12 (Sugar and Witter 2016).
- P11 to P12: head-direction cells present; eyes closed; pups still in the nest; the code drifts
  against the room but the cells keep fixed offsets to one another (Bjerknes 2015; Tan 2015).
- P13 to P14: the heading code is stable in a 20 cm box with nearby corners, still before eye
  opening (Bassett 2018).
- P14 to P15: eyes open; the proportion and stability of head-direction cells jump; a visual
  landmark controls the code within 24 hours (Tan 2015).
- P16 to P18: first excursions from the nest; head-direction cells adult-like; place cells
  present; border cells adult-like; direct returns to the nest (Wills 2010; Langston 2010;
  Bjerknes 2014; Loewen 2005).
- P17: a hidden platform marked by a nearby cue can be found (Rudy 1987).
- P14 to P21: place fields more accurate near walls than in the open (Muessig 2015).
- P20: first use of distant cues to find a hidden platform (Rudy 1987).
- P20 to P22: grid cells appear and reach near-adult proportions (Wills 2010; Wills 2012).
- P22 to P30 and beyond: place-cell stability and precision continue to improve; place accuracy
  becomes uniform across the enclosure (Wills 2010; Muessig 2015).
- Later than entorhinal border cells: boundary-vector cells of the subiculum mature slowly
  (Muessig 2024).
- Adult: body-centred boundary and item cells recorded; age of first appearance unknown (Hinman
  2019; Alexander 2020; Wang 2018; LaChance 2019). Landmark control of heading depends on the
  landmark having been stable (Knierim 1995). The grid lattice needs prior experience of stable
  boundaries (Ulsaker-Janke 2023) and the animal's own movement commands (Winter 2015).

## Human (age after birth)

- 3 days: more stepping movements to optic flow specifying forward movement; head retraction to
  flow past the sides of the face (Barbu-Roth 2009; Jouen 2000).
- Before crawling: heart rate slows over the deep side of a visual drop-off; no distress (Campos
  1970).
- 3 months: eye movement targets coded on the retina, not corrected for the infant's own eye
  movement (Gilmore and Johnson 1997).
- 4 months: a touch is not yet assigned a place in external space (Begum Ali 2015).
- 4.5 months: looking time follows the surroundings-relative location of a display after being
  moved, but only with prior experience of being moved in that space (Kaufman and Needham 2011).
- 5 months: seated sway follows whole-room movement before independent sitting; no response to
  side-wall flow alone (Bertenthal, Rose and Bai 1997; Bertenthal and Bai 1989).
- 4 to 8 months: improving localisation after own rotation in a featureless surround (Tyler and
  McKenzie 1990).
- 6 months: after a 180 degree move with no marker, the trained turn is repeated; gravity or a
  marker at the target can already help (Acredolo 1978; Rieser 1979). A touch is assigned a place
  in external space (Begum Ali 2015).
- 6 to 8 months: correct looking from a new facing direction after training from two directions
  (McKenzie 1984).
- 7 months: eye movements corrected for own eye movement (Gilmore and Johnson 1997). Fifteen days
  of driving a powered cart produce postural response to side-wall flow and heart-rate
  acceleration over a drop-off (Uchiyama 2008; Dahl 2013).
- 8 to 8.5 months: room shape and a landmark at the target are both used (Keating 1986); the
  relation between two landmarks is used (Lew 2000). With hands-and-knees or walker experience:
  correct search after own 180 degree displacement and after a delay (Bai and Bertenthal 1992;
  Kermoian and Campos 1988); postural response to side-wall flow (Higgins 1996); wariness at a
  drop-off after some weeks of crawling (Campos 1992).
- 9 months: a successful reach is repeated after being moved unless the covers differ (Bremner
  and Bryant 1977; Bremner 1978). Gaps avoided when sitting, not when crawling (Adolph 2000).
  Side-wall flow alone drives seated posture (Bertenthal and Bai 1989).
- 6.5 to 10 months: touch remapped across crossed hands (Bremner 2008).
- 11 months: a marker at the target supports correct turning after being moved (Acredolo 1978);
  correct side, but not correct position, after passive rotation with no landmarks (Lepecq and
  Lafaite 1989).
- 12 months: target found after displacement with or without landmarks (Lew 2000); moving oneself
  beats being moved only if the target location can be kept in view (Acredolo, Adams and Goodwyn
  1984); experienced crawlers refuse a risky real drop-off, new walkers step over it (Kretch and
  Adolph 2013), although new walkers avoid the glass-covered drop-off (Witherington 2005).
- About 13 months (age from a review, not from the abstract): new standers are toppled by wall
  movement (Lee and Aronson 1974).
- 16 months: correct turning after being moved without any marker (Acredolo 1978). From 16 to 36
  months: above-chance search after own movement with surroundings hidden, with a constant cost
  (Newcombe 1998).
- 18 months: correct search after own movement without visually tracking the location (Acredolo,
  Adams and Goodwyn 1984); experienced walkers refuse a risky drop-off (Kretch and Adolph 2013).
- 19 months: correct position after passive rotation with no landmarks (Lepecq and Lafaite 1989).
- About 2 years: one location among four found from distant landmarks alone (Ribordy 2013;
  Newcombe 1998).
- 3 years: few errors after walking 180 degrees around unseen hiding places (Bremner 1994).
- 3.5 years: three locations among 18 found from distant landmarks alone (Ribordy 2013).
- 4 to 6 years: choosing one's own route matters more for later search than walking it (Foreman
  1990).
- 4 to 8 years: having both landmarks and one's own movement record does not reduce variability
  (Nardini 2008).
- Adult: both sources combined (Nardini 2008); walking recalibrated to changed optic flow within
  minutes (Rieser 1995); without early vision, touch is not remapped to external space and a
  body-based frame is preferred (Roeder 2004; Pasqualotto 2013).

---

# Unverified or dropped

## Confirmed to exist, content known only at second hand or from memory

- Held R, Hein A (1963), the yoked-kitten study. PubMed has no abstract. Method and results in
  finding 20 come from a teaching summary and from the description in Walk, Shepherd and Miller
  (1988). The statement that passive kittens recovered after two days of free movement in the
  light is in the teaching summary, which attributes it to a subgroup of two kittens; the original
  was not read.
- Acredolo LP (1978). Only the ERIC summary and the first line of the abstract ("6, 11, and 16 mo
  ... 4 experiments with 72 Ss") were read. The results by age are from secondary descriptions.
- Acredolo LP, Evans D (1980). Secondary only (6, 9 and 11 months; four landmark conditions).
- Bremner JG, Bryant PE (1977). ERIC summary only (eighty 9-month-olds).
- Bertenthal BI, Bai DL (1989). ERIC summary (68 infants aged 5 to 14 months) plus two secondary
  descriptions.
- Jouen F, Lepecq JC, Gapenne O, Bertenthal BI (2000). No abstract in any open database; known
  from Barbu-Roth and colleagues (2009) and Uchiyama and colleagues (2008).
- Lee DN, Aronson E (1974). Abstract read. The sample size and the proportion of trials with a
  response are from memory and are not stated above; the age (about 13 months) is from the review
  by Anderson and colleagues (2013).
- Newcombe N and colleagues (1998). Publisher page refused automated access; content from search
  results quoting the abstract and from later papers. The often-quoted figure of 21 or 22 months
  for the first use of distant landmarks is from memory and is given above only as "about 2
  years".
- Campos JJ, Anderson DI, Telzrow R (2009), infants with spina bifida. Secondary, through
  Anderson and colleagues (2013).
- Piaget J (1954, original 1937), The Construction of Reality in the Child. Not read; represented
  by the pooled analysis of Wellman, Cross and Bartsch (1987).

## Claims from memory that could not be confirmed and are NOT used above

- That dark-reared rats avoid the deep side of a visual drop-off on first exposure to light, and
  that chicks and goat kids do so within a day of birth (Walk RD, Gibson EJ, Tighe TJ 1957,
  Science 126:80-81, PMID 13442652; Walk RD, Gibson EJ 1961, Psychological Monographs 75(15):1-44,
  doi:10.1037/h0093827; Gibson EJ, Walk RD 1960, Scientific American 202:64-71, PMID 13827949).
  The records exist, none has an abstract, and the full texts were not obtained. If true this
  would be a before-experience result for those species; it needs checking before it is relied
  on. The only rearing result on this point that was verified is that dark-reared kittens were
  the slowest group in Walk, Shepherd and Miller (1988).
- That infants in Beijing whose locomotion was delayed showed delayed search (Tao and Dong,
  unpublished; cited in Anderson and colleagues 2013). Unpublished; dropped.
- A reported null effect of crawling experience on spatial orientation (McComas and Field 1984).
  No record found; dropped.
- Hein A, Held R, Gower EC (1970), Journal of Comparative and Physiological Psychology
  73(2):181-187, PMID 5493257, and Held R, Bossom J (1961), same journal 54:33-37, PMID 13713069.
  Records exist without abstracts; not used.
- Recordings of body-centred boundary cells in rat pups after weaning, mentioned as work in
  progress on a conference slide. Unpublished; not used. This leaves the developmental status of
  body-centred boundary coding unknown (finding 8).
- Jewell DT (1999), an unpublished thesis reporting no advantage of active over passive movement
  at 13 to 15 months. Mentioned in the dispute under finding 19 and marked there as unpublished.

## Confirmed to exist but abstracts not obtained; not used for any claim

- Landau B, Spelke E, Gleitman H (1984). Spatial knowledge in a young blind child. Cognition
  16(3):225-260. PMID 6541105. (The 1981 Science report of the same work was used.)
- Landau B, Spelke E (1988). Geometric complexity and object search in infancy. Developmental
  Psychology 24:512-521.
- Rieser JJ, Rider EA (1991). Young children's spatial orientation with respect to multiple
  targets when walking without vision. Developmental Psychology 27(1):97-107.
  doi:10.1037/0012-1649.27.1.97.
- Acredolo LP (1979). Laboratory versus home: the effect of environment on the 9-month-old
  infant's choice of spatial reference system. Developmental Psychology 15(6):666-667.
  doi:10.1037/0012-1649.15.6.666.
- Richards JE, Rader N (1983). Affective, behavioral, and avoidance responses on the visual cliff:
  effects of crawling onset age, crawling experience, and testing age. Psychophysiology
  20(6):633-641. PMID 6657851.

## Excluded as computational models or model-based interpretation

- The continuous-attractor network account of head-direction cells, which Bjerknes (2015), Tan
  (2015) and Bassett (2018) use to interpret their recordings. Only the recordings are reported.
- The weighted-averaging and alternation models and the "nearly optimal" description in Nardini
  and colleagues (2008). Only the variability and conflict measurements are reported.
- The theoretical models of body-centred to world-centred transformation cited by Gofman and
  colleagues (2019) and by Alexander and colleagues (2020). Only the recordings are reported.
- The encoding-error model of path integration by Loomis and colleagues (2001 review). Not cited
  for any claim.
- A book chapter that applies ideal-observer models to the development of balance and navigation
  (Nardini and Cowie 2012). Not used.
