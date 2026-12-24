# Neuroscience of category formation: what the brain groups by

File: research/abstraction-grouping/20-neuroscience.md
Angle: neuroscience of category formation in humans and in animal models of
human mechanisms. Experiments only. No computational, Bayesian, network, or
architecture models are cited; where a paper mixes a human/animal experiment
with a model, only the experimental result is reported and the modelling part
is noted as excluded.

Method note. Every entry below was resolved through the Europe PMC record
(title, authors, venue, PMID/PMCID, DOI, abstract) and, where a PMC or
publisher full text was openable, the specific numbers were read from the
full text. Publisher pages at science.org, nature.com, jneurosci.org and
cell.com returned HTTP 403 in this session, so full-text numbers come from the
PMC copies. Entries whose numbers come from the abstract only are marked
"abstract only". Nothing is cited that I could not resolve to a record.
The session's web-search quota ran out near the end (a tool quota, not a
model restriction); the last few checks were done through Europe PMC and PMC
full-text fetches instead.

Vocabulary used below: IT = inferior temporal cortex (monkey), hIT = human IT,
PFC = prefrontal cortex, MTL = medial temporal lobe, ATL = anterior temporal
lobe, LOTC = lateral occipitotemporal cortex.

---------------------------------------------------------------------------

## 1. Grouping by temporal continuity of appearance (unsupervised, ventral stream)

The single strongest causal line of evidence on what makes two retinal
patterns "the same thing": if they follow each other continuously in time,
the ventral stream fuses them, with no reward, no task, and no label.

### 1.1 Li and DiCarlo 2008 (monkey IT, single units)
- Li N, DiCarlo JJ (2008). Unsupervised natural experience rapidly alters
  invariant object representation in visual cortex. Science 321:1502-1507.
  PMID 18787171, PMC3307055. https://pmc.ncbi.nlm.nih.gov/articles/PMC3307055/
  (full text read)
- Species/method: 2 macaques, 101 single IT neurons plus 10 multi-unit sites.
  Monkeys free-viewed; when they saccaded to an object at one peripheral
  position ("swap" position, +3 or -3 deg) the object was replaced by a
  different object during the saccade. At the other position ("non-swap")
  identity stayed stable. No reward tied to the objects, no attentional cue.
- Finding: IT neurons' preference between the two objects at the swap
  position declined by about 5.6 spikes/s per 400 swap exposures, versus
  0.6 spikes/s at the non-swap position (p = 0.005). The change was specific
  to the retinal position where the identity swap occurred, grew with more
  exposure, and was significant in single neurons after about 1 hour.
- What is grouped by: temporal contiguity of retinal images across a
  saccade. Timescale: minutes to 1-2 hours.

### 1.2 Li and DiCarlo 2010 (monkey IT; size tolerance)
- Li N, DiCarlo JJ (2010). Unsupervised natural visual experience rapidly
  reshapes size-invariant object representation in inferior temporal cortex.
  Neuron 67:1062-1075. PMID 20869601, PMC2946943. (abstract only)
- Finding: the same identity-swap exposure applied across changes in object
  size (not position) reshaped IT size tolerance by a quantitatively similar
  amount; the effect also occurred when the object changed size dynamically
  with no eye movement, and the exposure could build new tolerance for
  objects the neurons had not previously treated as the same.
- What is grouped by: temporal contiguity, generalised across the transform
  (position, size). Timescale: hours.

### 1.3 Li and DiCarlo 2012 (monkey IT; reward not needed)
- Li N, DiCarlo JJ (2012). Neuronal learning of invariant object
  representation in the ventral visual stream is not dependent on reward.
  J Neurosci 32:6611-6620. PMID 22573683, PMC3367428. (abstract only)
- Finding: the tolerance-reshaping proceeded at the same rate regardless of
  reward magnitude and regardless of whether reward co-occurred with the
  images, even in a task that did not require the monkey to engage with the
  objects. The ventral stream uses all visual experience to decide which
  images are equivalent; reward does not gate it.

### 1.4 Cox, Meier, Oertelt and DiCarlo 2005 (human psychophysics)
- Cox DD, Meier P, Oertelt N, DiCarlo JJ (2005). 'Breaking'
  position-invariant object recognition. Nat Neurosci 8:1145-1147.
  PMID 16116453. https://www.nature.com/articles/nn1519 (abstract only;
  publisher page redirected to a login wall)
- Finding: human adults were exposed to a world in which particular objects
  systematically changed identity during the blindness that accompanies eye
  movements. Afterwards they confused exactly those objects, and only across
  the retinal positions where the swap had occurred. Position invariance is
  not fixed; it tracks the temporal statistics of the environment.
- What is grouped by: temporal contiguity across saccades. Timescale: one
  session (hours).

### 1.5 Wallis and Bulthoff 2001 (human psychophysics, faces)
- Wallis G, Bulthoff HH (2001). Effects of temporal association on
  recognition memory. Proc Natl Acad Sci USA 98:4800-4804. PMID 11287633,
  PMC31914. https://pmc.ncbi.nlm.nih.gov/articles/PMC31914/ (full text read)
- Method: 10 observers (Exp. I) watched 36 sequences of a rotating head in
  which the identity morphed from person A at the frontal view to person B at
  the profile view; each sequence was seen twice, 300 ms per frame, forward
  and reverse. Test: same/different judgments on frontal-profile pairs of
  unmorphed faces.
- Finding: pairs of different people whose views had been temporally linked in
  training were judged "same person" more often than control pairs
  (F(1,9) = 8.85, p = 0.016). Exp. III: when the same frames were shown in
  scrambled order (same faces, same total exposure, no smooth rotation) the
  effect vanished (F(1,9) = 0.008). Temporal association therefore needs the
  sequence to be spatially smooth as well as temporally adjacent.
- What is grouped by: spatiotemporal continuity. Timescale: minutes.

### 1.6 Kakaei, Aleshin and Braun 2021 (human behaviour)
- Kakaei E, Aleshin S, Braun J (2021). Visual object recognition is
  facilitated by temporal community structure. Learn Mem 28:148-152.
  PMID 33858967, PMC8054675. (abstract only)
- Finding: when unfamiliar objects were presented in sequences where mutually
  predictive objects formed clusters ("communities"), adults learned to
  recognise the objects faster, and the order in which objects became
  familiar followed the community structure.

---------------------------------------------------------------------------

## 2. Grouping by temporal pairing and co-occurrence (temporal lobe and MTL)

Beyond continuous motion, the temporal lobe links items that reliably
appear near each other in time, whether or not they look alike.

### 2.1 Miyashita 1988 (monkey anterior ventral temporal cortex)
- Miyashita Y (1988). Neuronal correlate of visual associative long-term
  memory in the primate temporal cortex. Nature 335:817-820. PMID 3185711.
  (abstract only)
- Finding: after monkeys had repeatedly seen 100 coloured fractal patterns in
  a fixed serial order in a working-memory task, single neurons in anterior
  ventral temporal cortex that were selective for a few patterns tended to be
  selective for patterns that had been neighbours in the training sequence,
  i.e. selectivity came to reflect the imposed stimulus-stimulus association
  rather than visual similarity. Timescale: weeks of training.

### 2.2 Sakai and Miyashita 1991 (monkey anterior temporal cortex)
- Sakai K, Miyashita Y (1991). Neural organization for the long-term memory of
  paired associates. Nature 354:152-155. PMID 1944594. (abstract only)
- Finding: monkeys trained on arbitrary picture pairs developed two neuron
  types: "pair-coding" neurons that responded to both members of a learned
  pair, and "pair-recall" neurons that ramped up during the delay when the
  partner of their preferred picture was the cue. Single neurons acquire
  selectivity for unrelated patterns through associative training.

### 2.3 Messinger, Squire, Zola and Albright 2001 (monkey TE and perirhinal)
- Messinger A, Squire LR, Zola SM, Albright TD (2001). Neuronal
  representations of stimulus associations develop in the temporal lobe
  during learning. Proc Natl Acad Sci USA 98:12239-12244. PMID 11572946,
  PMC59829. (abstract only)
- Finding: recording while monkeys learned new stimulus pairs, many neurons
  in area TE and perirhinal cortex came to give more similar responses to the
  two paired stimuli, and the time course of that convergence paralleled the
  behavioural learning curve. Timescale: within-session learning.

### 2.4 Meyer and Olson 2011 (monkey IT; passive exposure)
- Meyer T, Olson CR (2011). Statistical learning of visual transitions in
  monkey inferotemporal cortex. Proc Natl Acad Sci USA 108:19401-19406.
  PMID 22084090, PMC3228439. https://pmc.ncbi.nlm.nih.gov/articles/PMC3228439/
  (full text read)
- Method: 2 macaques passively fixated while six image pairs were shown in a
  fixed order, each pair more than 800 times (13 or 42 days). Reward depended
  only on fixation, never on the images.
- Finding: 81 IT neurons; the population response to a second image was much
  larger when it followed an unexpected first image than when it followed its
  trained predecessor (p = 1.5e-11); 33 of 81 neurons showed this
  individually. IT neurons learn which image predicts which by exposure alone.
- What is grouped by: temporal succession statistics. Timescale: weeks of
  passive exposure.

### 2.5 Schapiro, Kustner and Turk-Browne 2012 (human MTL, high-res fMRI)
- Schapiro AC, Kustner LV, Turk-Browne NB (2012). Shaping of object
  representations in the human medial temporal lobe based on temporal
  regularities. Curr Biol 22:1622-1627. PMID 22885059, PMC3443305.
  (abstract only)
- Finding: adults watched a continuous stream of objects containing hidden
  pairs (A reliably followed by B). Comparing each object's activity pattern
  before and after exposure, perirhinal cortex, parahippocampal cortex,
  subiculum, CA1 and CA2/3/DG all increased the representational similarity of
  the paired objects; most regions did so bidirectionally, CA2/3/DG in a
  forward (predictive) direction. Timescale: one session.

### 2.6 Turk-Browne, Scholl, Chun and Johnson 2009 (human fMRI)
- Turk-Browne NB, Scholl BJ, Chun MM, Johnson MK (2009). Neural evidence of
  statistical learning: efficient detection of visual regularities without
  awareness. J Cogn Neurosci 21:1934-1945. PMID 18823241, PMC2773825.
  (abstract only)
- Finding: structured versus unstructured shape sequences, with an unrelated
  cover task, produced responses in striatum and MTL and larger responses in
  object-selective LOC; learning signals appeared early in familiarisation and
  were dissociable from later explicit familiarity.

---------------------------------------------------------------------------

## 3. Category training reshapes feature selectivity: IT versus PFC

When a category is imposed by feedback, IT sharpens the features that matter
for the boundary but keeps encoding graded similarity; the explicit
category boundary appears in PFC.

### 3.1 Sigala and Logothetis 2002 (monkey anterior IT)
- Sigala N, Logothetis NK (2002). Visual categorization shapes feature
  selectivity in the primate temporal cortex. Nature 415:318-320.
  PMID 11797008. (abstract only; publisher page behind login)
- Method: monkeys categorised two parametric stimulus sets (schematic faces,
  fish), each varying on four features; only two of the four were diagnostic
  for the trained category boundary. Single-unit recording in anterior IT.
- Finding: neurons were more selective for the diagnostic features than for
  the non-diagnostic ones. The exact percentage of diagnostic-selective versus
  non-diagnostic-selective neurons could not be read from the abstract
  (UNVERIFIED numbers; the direction of the effect is verified).
- What is grouped by: task-relevant visual features after feedback training.
  Timescale: months of training.

### 3.2 De Baene, Ons, Wagemans and Vogels 2008 (monkey IT, before/after)
- De Baene W, Ons B, Wagemans J, Vogels R (2008). Effects of category learning
  on the stimulus selectivity of macaque inferior temporal neurons.
  Learn Mem 15:717-727. PMID 18772261. https://doi.org/10.1101/lm.1040508
  (abstract only; full text page returned 403)
- Method: parameterised shapes varying on two dimensions; monkeys trained to
  categorise along one dimension, counterbalanced across animals; IT recorded
  before and after training.
- Finding: training increased selectivity specifically for the
  category-relevant dimension and slightly raised the ratio of within-category
  to between-category response similarity along that dimension; the effects
  were small and only visible once pre-existing selectivity was factored out.
  The authors conclude that category-related changes mainly occur downstream
  of IT.

### 3.3 Freedman, Riesenhuber, Poggio and Miller 2001 (monkey lateral PFC)
- Freedman DJ, Riesenhuber M, Poggio T, Miller EK (2001). Categorical
  representation of visual stimuli in the primate prefrontal cortex.
  Science 291:312-316. PMID 11209083. (abstract only)
- Finding: monkeys categorised morphed "cat"/"dog" images with a precisely
  defined boundary. Lateral PFC neurons reflected the category, not the
  graded shape; when the same images were reassigned to new categories and
  the monkey retrained, PFC activity followed the new boundary.
  The modelling component of this group's work is excluded here.

### 3.4 Freedman, Riesenhuber, Poggio and Miller 2003 (monkey ITC vs PFC)
- Freedman DJ, Riesenhuber M, Poggio T, Miller EK (2003). A comparison of
  primate prefrontal and inferior temporal cortices during visual
  categorization. J Neurosci 23:5235-5246. PMID 12832548, PMC6741148.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6741148/ (full text read)
- Method: 525 PFC and 443 ITC neurons, 2 monkeys, delayed match-to-category
  with the cat/dog morphs.
- Finding: during the stimulus, more ITC (27%) than PFC (17%) neurons were
  category-sensitive, but ITC neurons' responses tracked shape similarity
  (stimuli near the boundary treated as similar to each other regardless of
  side); PFC neurons showed a larger category index (0.105 vs 0.062 in the
  sample period, 0.136 vs 0.081 in the delay) and more category-sensitive
  cells during the delay (18% vs 9%). In short: ITC = graded visual
  similarity with sharpened relevant features; PFC = the learned boundary.
  The model comparison in the paper is excluded.

---------------------------------------------------------------------------

## 4. The untrained similarity structure of IT: what drives it

Without any training, IT population responses already cluster objects. The
question relevant to us is how much of this is raw visual similarity.

### 4.1 Kiani, Esteky, Mirpour and Tanaka 2007 (monkey IT populations)
- Kiani R, Esteky H, Mirpour K, Tanaka K (2007). Object category structure in
  response patterns of neuronal population in monkey inferior temporal
  cortex. J Neurophysiol 97:4296-4309. PMID 17428910. (abstract only)
- Finding: >600 IT neurons, >1000 images, passive fixation. Population
  responses clustered animate vs inanimate; animate split into bodies, hands,
  faces; faces split primate vs non-primate, then human vs monkey; bodies of
  humans, birds and four-limbed animals clustered separately from fish,
  reptiles and insects. The structure was carried by weakly as well as
  strongly responding cells.

### 4.2 Kriegeskorte et al. 2008 (monkey IT single units and human IT fMRI)
- Kriegeskorte N, Mur M, Ruff DA, Kiani R, Bodurka J, Esteky H, Tanaka K,
  Bandettini PA (2008). Matching categorical object representations in
  inferior temporal cortex of man and monkey. Neuron 60:1126-1141.
  PMID 19109916, PMC3143574. https://pmc.ncbi.nlm.nih.gov/articles/PMC3143574/
  (full text read)
- Finding: the same 92 object photographs; 674 monkey IT neurons and 4 human
  subjects (316 hIT voxels). Both species' dissimilarity structures showed
  animate vs inanimate as the top split, with faces and bodies as
  sub-clusters; monkey-human correlation r = 0.49 (p < 0.0001). Early visual
  cortex showed almost no category boundary effect (2-7 percentile points vs
  36 in IT), and none of several low-level image-similarity measures
  reproduced the clustering. (The HMAX comparison is a model and is excluded;
  the point retained is that simple pixel/silhouette similarity does not
  explain IT clusters.)

### 4.3 Konkle and Oliva 2012 (human ventral cortex, real-world size)
- Konkle T, Oliva A (2012). A real-world size organization of object
  responses in occipitotemporal cortex. Neuron 74:1114-1124. PMID 22726840,
  PMC3391318. https://pmc.ncbi.nlm.nih.gov/articles/PMC3391318/ (full text)
- Finding: 22 adults; big-in-the-world objects (cars, pianos) vs small ones
  (strawberries, paperclips) shown at identical retinal size (9 x 9 deg).
  Medial ventral cortex (parahippocampal) preferred big objects, lateral
  (occipitotemporal sulcus, LO) preferred small ones, in 9-12 of 12 subjects;
  preferences survived changes in retinal size and were 1.5-1.7x for the
  preferred size. Imagery activated the regions only when objects were
  imagined at their typical size, so the authors read the axis as covariance
  of real-world size with shape and typical eccentricity, not abstract size.

### 4.4 Long, Yu and Konkle 2018 (human fMRI; unrecognisable "texforms")
- Long B, Yu CP, Konkle T (2018). Mid-level visual features underlie the
  high-level categorical organization of the ventral stream.
  Proc Natl Acad Sci USA 115:E9015-E9024. PMID 30171168, PMC6156638. (full
  text read; the deep-network analysis in the paper is EXCLUDED, only the
  fMRI result is used)
- Finding: 16 adults viewed synthesised "texforms" that keep coarse texture
  and form but cannot be recognised. These unrecognisable stimuli evoked the
  same animacy map (r = 0.74 with the map from intact images) and a weaker
  size map (r = 0.41) across the whole ventral stream. A large part of the
  animate/inanimate and big/small organisation is explained by coarse shape
  and texture statistics, without recognition.

### 4.5 Proklova, Kaiser and Peelen 2016 (human fMRI; shape-matched pairs)
- Proklova D, Kaiser D, Peelen MV (2016). Disentangling representations of
  object shape and object category in human visual cortex: the
  animate-inanimate distinction. J Cogn Neurosci 28:680-692. PMID 26765944.
  (abstract only)
- Finding: animate and inanimate objects individually matched for shape and
  low-level features (e.g. snake vs rope). Visual dissimilarity (measured by
  visual-search times) predicted neural dissimilarity across visual cortex,
  but several more anterior clusters still separated animate from inanimate
  after visual dissimilarity was regressed out. Visual similarity is not the
  whole story in anterior ventral cortex.

### 4.6 Bracci and Op de Beeck 2016 (human fMRI; shape x category factorial)
- Bracci S, Op de Beeck H (2016). Dissociations and associations between
  shape and category representations in the two visual pathways.
  J Neurosci 36:432-444. PMID 26758835, PMC6602035. (abstract only)
- Finding: 54 images crossing shape with category. Both streams carried both
  dimensions, with shape dominating posteriorly and category anteriorly.
  Ventral areas' category dimension was animacy; dorsal areas' category
  dimension was object ACTION properties.

### 4.7 Mahon, Anzellotti, Schwarzbach, Zampini and Caramazza 2009 (blind adults)
- Mahon BZ, Anzellotti S, Schwarzbach J, Zampini M, Caramazza A (2009).
  Category-specific organization in the human brain does not require visual
  experience. Neuron 63:397-405. PMID 19679078, PMC2743253. (full text read)
- Data used: 3 congenitally blind adults judging the size of spoken words for
  animals vs tools/nonmanipulable objects showed the same medial (nonliving)
  vs lateral (animal) preference in ventral cortex as sighted controls.
- Excluded: the authors interpret this as innate domain-specific constraints;
  that interpretation is a top-down premise and is not adopted here. The
  usable datum is narrower: the medial/lateral split can be driven by
  non-visual input (words), so visual similarity cannot be its only feeder.

### 4.8 Deen et al. 2017 (awake infant fMRI, 4-6 months)
- Deen B, Richardson H, Dilks DD, Takahashi A, Keil B, Wald LL, Kanwisher N,
  Saxe R (2017). Organization of high-level visual cortex in human infants.
  Nat Commun 8:13995. PMID 28072399, PMC5234071. (abstract only)
- Finding: 4-6-month-old infants already show regions preferring faces and
  scenes in the adult locations, but the detailed response profiles and
  multi-category patterns differ from adults and are refined later.
  (Reported as a developmental timestamp; the paper is agnostic on
  mechanism.)

---------------------------------------------------------------------------

## 5. Grouping by relation to the body, action, and context of use

### 5.1 Bracci and Peelen 2013 (human fMRI; four experiments)
- Bracci S, Peelen MV (2013). Body and object effectors: the organization of
  object representations in high-level visual cortex reflects body-object
  interactions. J Neurosci 33:18247-18258. PMID 24227734, PMC6619748.
  (abstract only)
- Finding: the hand-selective region of left LOTC responded to "object
  effectors" (hammers, combs, rackets: objects that extend the body) more
  than to graspable objects, act-on objects, or instruments; multivoxel
  similarity in left LOTC was predicted by how strongly objects were rated as
  controlled by and extending the body. High-level visual cortex partly groups
  objects by how they relate to the body in action.

### 5.2 Peelen and Caramazza 2012 (human fMRI; ATL)
- Peelen MV, Caramazza A (2012). Conceptual object representations in human
  anterior temporal cortex. J Neurosci 32:15728-15736. PMID 23136412,
  PMC6621609. (abstract only)
- Finding: objects crossed on where they are used (kitchen vs garage) and how
  they are used (rotate vs squeeze). Information about both dimensions rose
  from posterior to anterior ventral temporal cortex, peaking in the temporal
  pole; perceptual properties were carried posteriorly. ATL groups objects by
  use-context and action, abstracted from appearance.

### 5.3 Murata, Gallese, Luppino, Kaseda and Sakata 2000 (monkey AIP)
- Murata A, Gallese V, Luppino G, Kaseda M, Sakata H (2000). Selectivity for
  the shape, size, and orientation of objects for grasping in neurons of
  monkey parietal area AIP. J Neurophysiol 83:2580-2601. PMID 10805659.
  (abstract only)
- Finding: of 132 grasp-related AIP neurons, 77% were visually responsive;
  multidimensional scaling of moderately selective object neurons showed they
  grouped objects by shared geometric features relevant to grasp (flat, round,
  elongated), and non-object visual neurons grouped by hand grip rather than
  object shape. Parietal cortex groups objects by the action they afford.

---------------------------------------------------------------------------

## 6. Hippocampal-entorhinal learning of co-occurrence and transition structure

### 6.1 Schapiro, Rogers, Cordova, Turk-Browne and Botvinick 2013 (human)
- Schapiro AC, Rogers TT, Cordova NI, Turk-Browne NB, Botvinick MM (2013).
  Neural representations of events arise from temporal community structure.
  Nat Neurosci 16:486-492. PMID 23416451, PMC3749823. (full text read;
  the paper's network model is EXCLUDED, only behaviour and fMRI are used)
- Method: 15 abstract shapes randomly assigned to a graph with three
  five-node communities; a random walk on the graph produced the sequence, so
  every transition had equal probability. Shapes in a community were not
  visually similar and did not invite labels. Exposure: 35 min (1400
  stimuli at 1.5 s).
- Finding: Exp. 1 (n = 30) and Exp. 2 (n = 10): participants marked event
  boundaries at community transitions more than elsewhere (t(29) = 2.27;
  t(9) = 2.30, both p < 0.05), including on Hamiltonian paths where every
  transition was novel. Exp. 3 (fMRI, n = 20): activity patterns for
  same-community shapes were more similar than for different-community
  shapes in left IFG/insula, left ATL and left STG (p < 0.05 corrected).
- What is grouped by: shared temporal neighbourhood (co-occurrence
  community), with visual similarity deliberately removed. Timescale: 35 min.

### 6.2 Schapiro, Turk-Browne, Norman and Botvinick 2016 (human hippocampus)
- Schapiro AC, Turk-Browne NB, Norman KA, Botvinick MM (2016). Statistical
  learning of temporal community structure in the hippocampus.
  Hippocampus 26:3-8. PMID 26332666, PMC4715493. (full text read)
- Finding: 20 adults, same community design. Bilateral hippocampus showed
  greater within- than across-community pattern similarity (t(19) = 2.15,
  p = 0.045), with a left CA1 effect (t(19) = 2.60, p = 0.018, not surviving
  Bonferroni). Hippocampus coupled more with medial PFC at community
  boundaries and more with left IFG inside communities.

### 6.3 Garvert, Dolan and Behrens 2017 (human entorhinal/hippocampal)
- Garvert MM, Dolan RJ, Behrens TEJ (2017). A map of abstract relational
  knowledge in the human hippocampal-entorhinal cortex. eLife 6:e17086.
  PMID 28448253, PMC5407855. https://pmc.ncbi.nlm.nih.gov/articles/PMC5407855/
  (full text read; the successor-representation modelling is EXCLUDED)
- Method: 23 fMRI participants (26 more behavioural). 12 objects on a hidden
  graph; day 1: 12 blocks of about 133 presentations each (about 1600 total,
  2 s each), each object followed only by its graph neighbours; participants
  were never told, and none reported noticing any structure.
- Finding: on day 2, fMRI adaptation in bilateral entorhinal cortex scaled
  with graph distance between successive objects (left p = 0.001, right
  p = 0.0005); reaction times in the behavioural group also scaled with graph
  proximity (t(25) = 2.77, p = 0.01). The entorhinal-hippocampal system
  builds a map of which objects follow which, from exposure alone, without
  awareness. Timescale: one day of exposure, measured the next day.

---------------------------------------------------------------------------

## 7. Concept cells in the human MTL and their association-based responses

### 7.1 Quiroga, Reddy, Kreiman, Koch and Fried 2005
- Quian Quiroga R, Reddy L, Kreiman G, Koch C, Fried I (2005). Invariant
  visual representation by single neurons in the human brain.
  Nature 435:1102-1107. PMID 15973409. (abstract only)
- Finding: in epilepsy patients, some MTL neurons fired selectively to very
  different pictures of one person, landmark or object, and in some cases to
  the written name. A sparse, explicit, invariant code at the level of the
  individual concept.

### 7.2 Ison, Quian Quiroga and Fried 2015 (rapid association)
- Ison MJ, Quian Quiroga R, Fried I (2015). Rapid encoding of new memories by
  individual neurons in the human brain. Neuron 87:220-230. PMID 26139375,
  PMC4509714. https://pmc.ncbi.nlm.nih.gov/articles/PMC4509714/ (full text)
- Method: 14 patients, 613 units (hippocampus 138, entorhinal 117, amygdala
  194, parahippocampal 164). A person's photo was composited onto a landmark
  and shown a few times.
- Finding: behavioural learning took a median of 2 trials. Of 51 visually
  responsive units, 21 (41%) became "pair-coding": a neuron that fired to the
  person began firing to the landmark alone (mean increase 281%; one neuron
  +230% after a single presentation), specifically for the paired landmark
  and not other items (p < 1e-13 vs chance). Pair-coding units were found in
  hippocampus (60% of responsive cells there), entorhinal (57%),
  parahippocampal (38%) and amygdala (40%).
- What is grouped by: co-occurrence in a single episode. Timescale: one to a
  few presentations.

### 7.3 De Falco, Ison, Fried and Quian Quiroga 2016 (long-term associations)
- De Falco E, Ison MJ, Fried I, Quian Quiroga R (2016). Long-term coding of
  personal and universal associations underlying the memory web in the human
  brain. Nat Commun 7:13408. PMID 27845773, PMC5116073. (full text read)
- Finding: 49 patients, 99 sessions, 550 responsive units; 261 responded to
  more than one concept. When a neuron responded to two concepts they were
  usually related (patients' own 0-10 relatedness ratings, and a web
  co-occurrence score): probability of a neuron firing to both of two highly
  associated concepts about 4%, for weakly associated pairs under 1%
  (single units p < 0.005; multi-units p < 1e-5). MTL neurons carry durable
  associations that were never trained in the lab.

### 7.4 Quian Quiroga 2012 (review of the above)
- Quian Quiroga R (2012). Concept cells: the building blocks of declarative
  memory functions. Nat Rev Neurosci 13:587-597. PMID 22760181.
  (abstract only; review, used only as a pointer to the experiments above)

---------------------------------------------------------------------------

## 8. Grouping by shared outcome, reward, or response (striatum, hippocampus, PFC)

### 8.1 McKenzie et al. 2014 (rat hippocampus CA1/CA3 ensembles)
- McKenzie S, Frank AJ, Kinsky NR, Porter B, Riviere PD, Eichenbaum H (2014).
  Hippocampal representation of related and opposing memories develop within
  distinct, hierarchically organized neural schemas. Neuron 83:202-215.
  PMID 24910078, PMC4082468. https://pmc.ncbi.nlm.nih.gov/articles/PMC4082468/
  (full text read)
- Method: rats learned that object A was rewarded and B not in context 1,
  reversed in context 2; then a new pair C/D with the same structure.
- Finding: ensemble similarity was hierarchical: highest for events with the
  same reward valence at the same position, then opposite valence at the same
  position, then different positions in one context, and anti-correlated
  across contexts. Different objects that shared reward valence were
  represented more alike than the same object across contexts where its
  valence differed (same item/same position r = 0.25; different items with
  shared valence r = 0.08 but above the opposite-valence baseline,
  d' = 0.34, p < 0.0001).
- What is grouped by: shared outcome and place, above perceptual identity.
  Timescale: days of training.

### 8.2 Hampson, Pons, Stanford and Deadwyler 2004 (monkey hippocampus)
- Hampson RE, Pons TP, Stanford TR, Deadwyler SA (2004). Categorization in the
  monkey hippocampus: a possible mechanism for encoding information into
  memory. Proc Natl Acad Sci USA 101:3184-3189. PMID 14978264, PMC365764.
  (full text read)
- Finding: 4 monkeys, delayed match-to-sample with 500-600 clip-art images per
  session. 49 hippocampal neurons fired to a category of images sharing a
  feature (people, a colour, a shape). Different monkeys' cells picked
  different features from the same images, and firing was higher on correct
  than error trials. The hippocampus extracts the feature the animal is using
  to solve the task, and which feature is idiosyncratic.

### 8.3 Pasupathy and Miller 2005 (monkey striatum vs PFC time course)
- Pasupathy A, Miller EK (2005). Different time courses of learning-related
  activity in the prefrontal cortex and striatum. Nature 433:873-876.
  PMID 15729344. (abstract only)
- Finding: during conditional association learning (arbitrary cue -> saccade
  direction, rewarded), striatal activity changed rapidly and almost
  bistably, while PFC changed slowly in step with behaviour; pre-saccadic
  activity moved earlier in striatum but not PFC. Rewarded associations are
  first identified by the basal ganglia.

### 8.4 Antzoulatos and Miller 2011 (monkey striatum vs PFC in category learning)
- Antzoulatos EG, Miller EK (2011). Differences between neural activity in
  prefrontal cortex and striatum during learning of novel abstract
  categories. Neuron 71:243-249. PMID 21791284, PMC3253019.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC3253019/ (full text read)
- Method: each day monkeys learned two new dot-pattern categories mapped to
  left/right saccades for reward; 344 PFC and 256 striatal neurons.
- Finding: with few exemplars (stimulus-response phase) striatum predicted the
  saccade earlier (rise 131 ms vs 822 ms in PFC); as exemplars multiplied and
  the animal had to generalise, PFC predicted the category-linked saccade
  earlier (254 ms vs 476 ms) and carried more early-trial information
  (1.96 vs 1.16). Striatum learns specific item->response links; PFC
  abstracts the category across items that share a response.
- What is grouped by: shared rewarded response. Timescale: within one
  session (tens of trials).

### 8.5 Seger and Cincotta 2005 (human caudate, fMRI)
- Seger CA, Cincotta CM (2005). The roles of the caudate nucleus in human
  classification learning. J Neurosci 25:2941-2951. PMID 15772354,
  PMC6725143. (abstract only)
- Finding: learning to classify visual stimuli as predicting "rain" or "sun"
  with feedback. Body/tail of caudate and putamen activity rose as
  stimulus-outcome contingencies were learned; head of caudate and ventral
  striatum tracked feedback and fell over trials; hippocampal activity tracked
  positive feedback but correlated negatively with successful classification.

### 8.6 Seger and Miller 2010 (review, used as a pointer only)
- Seger CA, Miller EK (2010). Category learning in the brain. Annu Rev
  Neurosci 33:203-219. PMID 20572771, PMC3709834. (full text read)
- Content used: summarises fast reward-gated striatal plasticity versus slow
  cortical plasticity; the Poldrack et al. 2001 human finding of early MTL
  activity giving way to basal ganglia activity in probabilistic
  classification (not independently verified here: UNVERIFIED as a separate
  citation). The review contains no experiment defining categories purely by
  shared outcome with perceptual similarity removed; the McKenzie 2014 rat
  result above is the closest such evidence found.

---------------------------------------------------------------------------

## 9. Two human category-learning systems: feedback timing dissociations

These are behavioural experiments in adults; they are included because they
show that at least one human category-learning route depends on an outcome
signal arriving promptly after the response, which is the signature of a
reward-driven rather than similarity-driven grouping.

### 9.1 Maddox, Ashby and Bohil 2003 (delayed feedback)
- Maddox WT, Ashby FG, Bohil CJ (2003). Delayed feedback effects on rule-based
  and information-integration category learning. J Exp Psychol Learn Mem
  Cogn 29:650-662. PMID 12924865. (abstract only; the model-based strategy
  analyses in the paper are EXCLUDED, only the accuracy result is used)
- Finding: delaying feedback after each response left rule-based (single
  verbalisable dimension) learning intact but reduced accuracy in
  information-integration learning (categories requiring several dimensions
  to be combined pre-verbally).

### 9.2 Maddox, Ashby, Ing and Pickering 2004 (disrupted feedback processing)
- Maddox WT, Ashby FG, Ing AD, Pickering AD (2004). Disrupting feedback
  processing interferes with rule-based but not information-integration
  category learning. Mem Cognit 32:582-591. PMID 15478752. (abstract only)
- Finding: a memory-scanning task placed immediately after the feedback
  impaired rule-based learning (fewer learners, slower to criterion) but not
  information-integration learning; a 2.5 s gap before the distractor
  removed the impairment.

### 9.3 Nomura et al. 2007 (fMRI of the two tasks)
- Nomura EM, Maddox WT, Filoteo JV, Ing AD, Gitelman DR, Parrish TB,
  Mesulam MM, Reber PJ (2007). Neural correlates of rule-based and
  information-integration visual category learning. Cereb Cortex 17:37-43.
  PMID 16436685. (abstract only)
- Finding: successful rule-based categorisation was associated with anterior
  MTL activity; successful information-integration categorisation with caudate
  body activity.

---------------------------------------------------------------------------

## 10. When generalisation across instances happens: consolidation and sleep

### 10.1 Tse et al. 2007 (rat schema; hippocampal lesions)
- Tse D, Langston RF, Kakeyama M, Bethus I, Spooner PA, Wood ER, Witter MP,
  Morris RGM (2007). Schemas and memory consolidation. Science 316:76-82.
  PMID 17412951. (full text read from an openly hosted PDF)
- Method: rats learned six flavour-place paired associates in an arena, six
  trials per session, sessions 48 h apart; 13-14 sessions, about a month.
- Finding: rats with hippocampal lesions before training never learned.
  Once the six-pair "schema" existed, two new pairs were learned in a single
  trial each and retained 24 h later. Hippocampal lesions made 48 h after
  that single trial spared the new pairs, but lesions 3 h after did not
  (Group x Delay F = 15.77, p < 0.005). Rats trained in a room where the
  flavour-place mapping changed every two sessions ("inconsistent schema")
  showed no such learning. The original schema itself took about a month to
  build and lesioned animals could not build a new spatial schema.
- What is grouped by: consistent flavour-place co-occurrence. Timescale:
  weeks to build the framework; then hours to assimilate a new instance.

### 10.2 Tse et al. 2011 (rat prelimbic cortex)
- Tse D, Takeuchi T, Kakeyama M, Kajii Y, Okuno H, Tohyama C, Bito H,
  Morris RGM (2011). Schema-dependent gene activation and memory encoding in
  neocortex. Science 333:891-895. PMID 21737703. (abstract only)
- Finding: learning new pairs against an existing schema strongly
  up-regulated immediate-early genes in prelimbic medial PFC, and blocking
  that region prevented both new learning and recall of recently
  consolidated pairs.

### 10.3 Ellenbogen, Hu, Payne, Titone and Walker 2007 (human relational inference)
- Ellenbogen JM, Hu PT, Payne JD, Titone D, Walker MP (2007). Human relational
  memory requires time and sleep. Proc Natl Acad Sci USA 104:7723-7728.
  PMID 17449637, PMC1863467. (full text read)
- Finding: 56 adults learned five premise pairs hiding a chain
  A>B>C>D>E>F. Premise retention was >85% in all groups, but inference on
  novel pairs was at chance (52%) after 20 min and >75% after 12 h or 24 h;
  for the most distant pair (B>E), 12 h with sleep gave 93% vs 69-70% after
  12 h awake (p = 0.03), with no rise in confidence.

### 10.4 Durrant, Taylor, Cairney and Lewis 2011 (human statistical abstraction)
- Durrant SJ, Taylor C, Cairney S, Lewis PA (2011). Sleep-dependent
  consolidation of statistical learning. Neuropsychologia 49:1322-1331.
  PMID 21335017. (abstract only)
- Finding: adults exposed to probabilistically structured tone sequences
  improved more at recognising new sequences with the same structure after a
  night's sleep than after equal daytime wake, and after a nap than after no
  nap; improvement correlated with the amount of slow-wave sleep.

### 10.5 Lutz, Diekelmann, Hinse-Stern, Born and Rauss 2017 (gist over a year)
- Lutz ND, Diekelmann S, Hinse-Stern P, Born J, Rauss K (2017). Sleep supports
  the slow abstraction of gist from visual perceptual memories. Sci Rep
  7:42950. PMID 28211489, PMC5314355. (abstract only)
- Finding: visual DRM-style lists; after 10 h, sleep improved item memory but
  not gist; after one year, only subjects who had slept right after encoding
  retained gist knowledge, while item memory was gone.

### 10.6 Tompary and Davachi 2017 (human hippocampus and mPFC over a week)
- Tompary A, Davachi L (2017). Consolidation promotes the emergence of
  representational overlap in the hippocampus and medial prefrontal cortex.
  Neuron 96:228-241. PMID 28957671, PMC5630271. (abstract only)
- Finding: trial-unique associations that shared features with other trials
  were represented as overlapping in hippocampus and medial PFC only at a
  one-week retrieval, not immediately; the more a memory's pattern reflected
  the shared structure, the less it reinstated its unique episode.

### 10.7 Zeithamova, Dominick and Preston 2012 (human integration during encoding)
- Zeithamova D, Dominick AL, Preston AR (2012). Hippocampal and ventral medial
  prefrontal activation during retrieval-mediated learning supports novel
  inference. Neuron 75:168-179. PMID 22794270, PMC3398403. (abstract only)
- Finding: when encoding an event that shared an element with an earlier one,
  reinstatement of the earlier event (hippocampus with ventral medial PFC)
  predicted later ability to infer the indirect relation. Overlapping
  elements are the trigger for integration.

### 10.8 Gomez, Bootzin and Nadel 2006 (15-month-old infants)
- Gomez RL, Bootzin RR, Nadel L (2006). Naps promote abstraction in
  language-learning infants. Psychol Sci 17:670-674. PMID 16913948.
  (abstract only)
- Finding: 15-month-olds familiarised with an artificial language 4 h before
  test; those who napped in between generalised the abstract first-last
  dependency to new strings, those who stayed awake showed only memory for the
  specific strings.

### 10.9 Friedrich, Wilhelm, Born and Friederici 2015 (9-16-month-old infants)
- Friedrich M, Wilhelm I, Born J, Friederici AD (2015). Generalization of word
  meanings during infant sleep. Nat Commun 6:6004. PMID 25633407, PMC4316748.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4316748/ (full text read)
- Finding: 90 infants heard pseudo-words paired either with one object or with
  eight similar exemplars of a category. ERPs showed that before the delay
  infants had only the specific object-word links. About 1.5 h later, nappers
  (n = 44; about 45 min of sleep, 76% slow-wave) showed an N400 effect for
  NEW category exemplars, i.e. they generalised the word to the category;
  the wake group (n = 46) neither generalised nor retained. Generalisation
  correlated with spindle-band EEG power (r = -0.51, p = 0.001) at all ages.
- Developmental note: this is the earliest age at which a neural signature
  of grouping exemplars into a labelled category after a delay has been shown.

### 10.10 Lewis and Durrant 2011 (review/proposal; not primary data)
- Lewis PA, Durrant SJ (2011). Overlapping memory replay during sleep builds
  cognitive schemata. Trends Cogn Sci 15:343-351. PMID 21764357.
  (abstract only)
- Status: a theoretical proposal (overlapping replay strengthens shared
  elements). It is listed here only as the pointer that led to the
  experiments in 10.3-10.5; its mechanism is not adopted as evidence.

---------------------------------------------------------------------------

## 11. The anterior temporal lobe as a convergence zone (patient evidence)

### 11.1 Patterson, Nestor and Rogers 2007 (review; patient evidence only used)
- Patterson K, Nestor PJ, Rogers TT (2007). Where do you know what you know?
  The representation of semantic knowledge in the human brain. Nat Rev
  Neurosci 8:976-987. PMID 18026167. (abstract only)
- Used: the description of semantic dementia (bilateral ATL atrophy) in which
  conceptual knowledge erodes across every modality of testing while
  perception, episodic route memory and other cognition are relatively
  spared (the "what are those things?" sheep example). The hub-and-spoke
  network model in the review is EXCLUDED.

### 11.2 Bozeat et al. 2003 (semantic dementia drawings)
- Bozeat S, Lambon Ralph MA, Graham KS, Patterson K, Wilkin H, Rowland J,
  Rogers TT, Hodges JR (2003). A duck with four legs: investigating the
  structure of conceptual knowledge using picture drawing in semantic
  dementia. Cogn Neuropsychol 20:27-47. PMID 20957563. (abstract only)
- Finding: six patients drawing named objects lost distinctive features
  first; artefacts became box-like, and animals gained incorrect features that
  are shared across the domain (a duck with four legs). Intruded features were
  most often ones shared across many concepts. As the ATL degrades, concepts
  collapse toward what is shared and lose what is distinctive.

### 11.3 Lambon Ralph and Patterson 2008 (over- and under-generalisation)
- Lambon Ralph MA, Patterson K (2008). Generalization and differentiation in
  semantic memory: insights from semantic dementia. Ann N Y Acad Sci
  1124:61-76. PMID 18400924. (abstract only)
- Finding: semantic dementia produces both over-generalisation (treating
  atypical members as if they were typical, extending labels too widely) and
  under-generalisation across verbal and non-verbal tasks and everyday
  behaviour, irrespective of input modality.

### 11.4 Pobric, Jefferies and Lambon Ralph 2007 (rTMS in healthy adults)
- Pobric G, Jefferies E, Lambon Ralph MA (2007). Anterior temporal lobes
  mediate semantic representation: mimicking semantic dementia by using rTMS
  in normal participants. Proc Natl Acad Sci USA 104:20137-20141.
  PMID 18056637, PMC2148435. (abstract only)
- Finding: low-frequency rTMS over the ATL of healthy adults slowed picture
  naming and word comprehension but not equally demanding non-semantic tasks,
  reproducing the semantic dementia pattern transiently.

---------------------------------------------------------------------------

## 12. Excluded, or used only in part

- Bao, She, McGill, Tsao 2020 (Nature 581:103-108, PMID 32494012): the
  "object space" axes are derived from a deep network, so the paper is
  EXCLUDED apart from the bare observation that macaque IT contains several
  anatomically clustered networks with graded, not categorical, tuning.
- Hong, Yamins, Majaj, DiCarlo 2016 (Nat Neurosci 19:613-622): the IT
  population also encodes position, size and pose more explicitly than
  earlier areas; the model half is EXCLUDED and the datum is only noted.
- Isik, Leibo, Poggio 2012 (Front Comput Neurosci): a model of the
  temporal-association results; EXCLUDED entirely.
- Fleming and Storrs 2019: modelling review; EXCLUDED entirely.
- Schapiro 2013, Garvert 2017, Long 2018, Maddox 2003, Freedman 2001/2003,
  Kriegeskorte 2008: human/animal results used, model components excluded,
  as flagged in each entry.
- Mahon 2009: data used, "innate domain constraints" interpretation
  excluded, as flagged.
- Simons et al. 2001 (PET, semantic vs perceptual recognition memory) and
  the Hodges 1992 semantic dementia case series were resolved but add
  nothing beyond section 11 and are not cited as evidence.

---------------------------------------------------------------------------

## 13. Timescale table

| Basis of grouping | System | Species | Timescale to first measurable effect |
|---|---|---|---|
| Temporal continuity of appearance across a transform | IT | macaque, human | minutes to 1 h (Li 2008; Cox 2005; Wallis 2001) |
| Episode co-occurrence (person + place) | MTL concept cells | human | 1-2 presentations (Ison 2015) |
| Pair co-occurrence in a stream | MTL cortex, hippocampus | human | one session (Schapiro 2012) |
| Temporal community | hippocampus, IFG, ATL | human | 35 min (Schapiro 2013, 2016) |
| Transition graph | entorhinal | human | 1 day, tested next day (Garvert 2017) |
| Serial or paired association | anterior IT, perirhinal | macaque | days to weeks (Messinger 2001; Miyashita 1988; Meyer 2011) |
| Shared rewarded response | striatum then PFC | macaque | tens of trials (Antzoulatos 2011; Pasupathy 2005) |
| Shared reward valence at a place | hippocampus CA1/CA3 | rat | days (McKenzie 2014) |
| Task-relevant feature sharpening | IT | macaque | months of feedback training (Sigala 2002; De Baene 2008) |
| Explicit category boundary | lateral PFC | macaque | months (Freedman 2001, 2003) |
| Generalisation across overlapping instances | hippocampus + mPFC | human | 12 h to 1 week, sleep helps (Ellenbogen 2007; Tompary 2017) |
| Assimilating a new instance into an existing structure | hippocampus -> neocortex | rat | weeks to build, then 48 h per new item (Tse 2007) |
| Label generalisation to new exemplars | infant cortex (ERP) | human 9-16 mo | one nap, about 1.5 h (Friedrich 2015) |

---------------------------------------------------------------------------

## 14. What the brain groups by, ranked by the strength of the human/animal evidence

Ranking criterion: causal manipulation beats correlation; single-neuron plus
behaviour beats either alone; convergence across species and labs beats a
single study. Each line names the basis, the strength, and the caveat.

1. Temporal continuity of appearance (things that flow into one another in
   time become one thing). STRONGEST. Causal in monkey IT single units with
   no reward or task (Li and DiCarlo 2008, 2010, 2012), causal in human
   perception (Cox 2005; Wallis and Bulthoff 2001), effect within an hour,
   specific to the exact position/size where the swap occurred, and requires
   spatiotemporal smoothness (scrambled sequences do nothing). Caveat: shown
   for identity across viewpoint/position/size, i.e. binding views of one
   object, not for binding two different objects into a class.

2. Co-occurrence and temporal proximity (things that appear together or
   next to each other become linked, regardless of appearance). STRONG.
   Human single neurons after one or two exposures (Ison 2015), durable
   untrained associations in the same cells (De Falco 2016), human MTL and
   hippocampal pattern convergence after one session (Schapiro 2012, 2016),
   community-based grouping of visually unrelated shapes in 35 min
   (Schapiro 2013), entorhinal maps of a hidden transition graph (Garvert
   2017), and monkey temporal-lobe pair-coding neurons (Miyashita 1988;
   Sakai and Miyashita 1991; Messinger 2001; Meyer and Olson 2011). Caveat:
   this links items into an associative web; whether the link is "same kind"
   or merely "goes with" is not settled by these data, though the community
   experiments show behaviour treats the cluster as a unit (event boundaries).

3. Shared outcome, reward, or response (things that lead to the same result
   are grouped). STRONG for trained animals and adults, less direct for
   untrained grouping. Rat hippocampal ensembles code shared reward valence
   above object identity (McKenzie 2014); monkey striatum learns item ->
   response first and PFC then abstracts the category over items sharing a
   response (Antzoulatos and Miller 2011; Pasupathy and Miller 2005);
   monkey PFC carries the learned boundary and follows re-mapping (Freedman
   2001, 2003); human caudate tracks stimulus-outcome contingencies (Seger
   and Cincotta 2005; Nomura 2007) and one human learning route degrades when
   the outcome signal is delayed even by seconds (Maddox 2003). Caveat: every
   one of these used an experimenter-imposed outcome; none shows animals
   spontaneously grouping items by self-discovered consequences.

4. Visual feature similarity, especially mid-level shape and texture
   statistics. STRONG as the default organisation of IT, but CORRELATIONAL
   and partly non-visual. Untrained IT populations cluster animate/inanimate,
   face/body, big/small in both species (Kiani 2007; Kriegeskorte 2008;
   Konkle and Oliva 2012); unrecognisable texforms reproduce most of the
   animacy map (Long 2018). Caveats: (a) shape-matched pairs still separate
   by category anteriorly (Proklova 2016; Bracci and Op de Beeck 2016);
   (b) the medial/lateral split appears from spoken words in congenitally
   blind adults (Mahon 2009), so it is fed by more than vision; (c) category
   training changes IT only modestly and along the trained dimension (De
   Baene 2008; Sigala 2002), the boundary itself lives in PFC.

5. Relation to the body, action and context of use. MODERATE (adult fMRI,
   correlational, several converging studies). LOTC groups objects by how
   much they extend the body (Bracci and Peelen 2013); dorsal stream's
   category axis is action (Bracci and Op de Beeck 2016); ATL patterns
   separate objects by where and how they are used, independent of
   appearance (Peelen and Caramazza 2012); monkey AIP neurons group objects
   by graspable geometry (Murata 2000). Caveat: no causal manipulation and
   no developmental time course.

6. Offline consolidation as the gate on WHEN grouping across instances
   becomes available. STRONG as a timing result, in rats, adults and
   infants: inference across overlapping pairs needs hours and is boosted by
   sleep (Ellenbogen 2007); shared structure appears in hippocampus/mPFC
   only after a week (Tompary 2017); statistical abstraction tracks slow-wave
   sleep (Durrant 2011); gist outlives items only with post-encoding sleep
   (Lutz 2017); a new item joins an existing structure within 48 h but not
   3 h (Tse 2007); 9-16-month-olds generalise a label to new exemplars only
   after a nap (Friedrich 2015; Gomez 2006 for 15-month-olds). Caveat: these
   say when, not by which similarity.

7. Convergence in the ATL as the locus where the above bases are merged.
   MODERATE-STRONG from patients and rTMS, but it identifies a place, not a
   grouping rule: ATL degradation removes distinctive features and leaves
   shared ones (Bozeat 2003; Lambon Ralph and Patterson 2008); transient ATL
   disruption slows naming and comprehension selectively (Pobric 2007).

Developmental order, as far as neuroscience shows it: face/scene-preferring
cortex is in place by 4-6 months but refined later (Deen 2017); temporal
continuity learning and co-occurrence learning are documented in adults and
adult monkeys and there is no infant single-neuron evidence; label
generalisation across exemplars after sleep is present by 9-16 months
(Friedrich 2015); outcome-based and rule-based routes are documented only in
adults and trained monkeys. The neuroscience literature therefore does not
by itself fix the order in which the bases appear; the developmental file
must carry that.

Two observations that bear directly on the author's "terrain" question
(walls, corners, floors, corridors, blanks abstracting into one parent with
discoverable transforms such as walls block movement and floors permit it):
(i) the only grouping bases with causal, unsupervised, fast evidence are
temporal continuity and co-occurrence, neither of which needs visual
similarity; (ii) grouping by shared consequence is well documented in
hippocampus, striatum and PFC but always under an imposed outcome signal, and
where outcome and identity compete the rat hippocampus sides with outcome
(McKenzie 2014).
