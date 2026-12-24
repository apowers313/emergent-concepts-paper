# Adult empirical psychology of category formation (bottom-up, human experiments only)

File: research/abstraction-grouping/30-adult-empirical.md
Angle: what makes two things candidates for grouping in ADULT humans, as shown by
experiments; what drove the grouping in each study (feature overlap, shared parts,
shared motor program/use, shared goal role, causal/functional link); and what each
study says about grouping things that look different but are used or behave the
same (the author's terrain case: walls, floors, corridors, corners, blanks).

Constraint honored: no machine-learning, Bayesian, connectionist, or cognitive-
architecture models are cited or used. Several of the papers below contain a
modelling section next to the human data; in every such case only the human
result is reported and the modelling part is noted as excluded.

Verification legend
- VERIFIED-FULLTEXT: I read the full article text (PDF extracted locally).
- VERIFIED-ABSTRACT: I read the publisher/PubMed/Europe PMC/OpenAlex abstract
  or a full-text review that describes the experiment in detail.
- UNVERIFIED: existence confirmed by a bibliographic record only; content
  reported from a secondary description or from my memory and should be checked
  before being cited in the paper.

Search note: the WebSearch quota for this session ran out after the first
round of searches, so the second half of the work was done with WebFetch, direct
PDF downloads (curl + PyMuPDF text extraction), and the Europe PMC, OpenAlex and
Semantic Scholar metadata APIs. No system notice about model change, content
block, or restriction appeared; this is a tool quota, not a safety stop.

--------------------------------------------------------------------------------

## 1. Rosch and Mervis (1975): categories sit where attributes co-occur

Rosch, E. and Mervis, C. B. (1975). Family resemblances: Studies in the internal
structure of categories. Cognitive Psychology, 7(4), 573-605.
URL: http://matt.colorado.edu/teaching/categories/rm75.pdf  (VERIFIED-FULLTEXT)

Task. Exp 1: 400 undergraduates listed attributes (1.5 min per item) for 20
members each of six superordinate categories (furniture, vehicle, weapon, fruit,
vegetable, clothing). Each attribute was weighted by the number of the 20 items
it occurred in; an item's family-resemblance score was the sum of its attribute
weights. Exp 3 did the same for pictures of members of six basic-level
categories (car, truck, airplane, chair, table, lamp). Exps 2 and 4 measured
overlap with contrasting categories. Exps 5-6 used artificial letter-string
categories with controlled family-resemblance structure.

Findings (in my words, with numbers).
- Spearman correlations between family-resemblance rank and independently rated
  prototypicality: furniture .88, vehicle .92, weapon .94, fruit .85, vegetable
  .84, clothing .91 (Exp 1). At the basic level (Exp 3): car .94, truck .84,
  airplane .88, chair .81, table .88, lamp .69.
- Overlap with contrast categories is a separate, negative determinant: for 15
  chair and 15 car pictures, prototypicality correlated -.67 (chairs) and -.86
  (cars) with attribute overlap with contrast categories (Exp 4).
- Exp 5 (artificial categories, 30 subjects): items with higher within-category
  family resemblance were learned faster, verified faster, and rated more
  prototypical (learning F(2,9)=4.56, RT F(2,9)=5.16, prototypicality
  F(2,9)=9.24). Exp 6: adding a contrast category that overlapped some items
  restructured a previously flat category: errors 7.1/9.4/12.6, RT 909/986/1125
  ms, prototypicality 5.3/3.4/1.8 for low/medium/high overlap.
- The authors state explicitly that family resemblance is a descriptive
  principle, not a processing model, and that it is a DISTRIBUTIONAL property
  (spread of an attribute across members and across contrast categories), not
  raw attribute frequency.

What drove the grouping. Overlap of listed attributes within the group, minus
overlap with neighbouring groups. The attributes were whatever adults list:
parts, materials, uses, behaviours. Nothing in the method presupposes which
attribute types count.

Relevance to terrain. The measure is agnostic to modality: if "blocks my
movement" is an attribute that walls, corners and closed doors share and floors
lack, it counts exactly like "has legs". The 1975 data cannot say whether such
behavioural attributes are weighted differently from visual ones because they
were pooled.

Excluded: a closing paragraph discusses Reed's (1972) prototype-matching model;
not used.

--------------------------------------------------------------------------------

## 2. Rosch, Mervis, Gray, Johnson and Boyes-Braem (1976): the basic level is where attributes, MOTOR PROGRAMS, and shapes converge

Rosch, E., Mervis, C. B., Gray, W. D., Johnson, D. M., and Boyes-Braem, P.
(1976). Basic objects in natural categories. Cognitive Psychology, 8(3),
382-439.
URL: https://www.cns.nyu.edu/~msl/courses/2223/Readings/Rosch-CogPsych1976.pdf
(VERIFIED-FULLTEXT)

Stimuli: nine taxonomies, three levels each (e.g. furniture > chair > kitchen
chair; vehicle > car > sports car; tree > oak > white oak).

Exp 1, attributes (200 undergraduates, 1.5 min per item; attribute kept if
listed by >= 6 of 20 subjects). Judge-amended counts of attributes common to
all members, superordinate / basic / subordinate: musical instrument 1/8.3/8.7,
fruit 7/12.3/13.7, tool 3/8.3/9.5, clothing 3/8.3/9.7, furniture 3/8.7/9.2,
vehicle 3/10.0/12.0 (raw tallies similar). Basic > superordinate: t(5)=10.07,
p<.001; the gain from basic to subordinate was significantly smaller,
t(5)=6.43. Attributes listed for superordinates were mostly general functional
statements (7 of 10); the jump at the basic level was in nouns (parts) and
adjectives. A check with two subjects listing attributes for 20 physically
present exemplars of each basic object reproduced the name-elicited lists
almost exactly (every judge-amended attribute reappeared; about one extra
attribute per item).

Exp 2, MOTOR MOVEMENTS (200 protocols). Subjects were told to "write down the
muscle movements that you make when you use or interact with that object", in
sequence, after a pantomime demonstration. Raters coded the movements by body
part and position in the sequence and counted movements described in common
(criterion: listed by enough subjects). Number of motor movements in common,
superordinate / basic / subordinate (nonbiological taxonomies): musical
instrument 0/16.7/16.2, fruit 4/21.3/20.5, tool 2/19.2/18.0, clothing
2/19.0/19.2, furniture 1/11.7/12.3, vehicle 1/18.0/18.2. Basic >
superordinate: t(5)=14.19, p<.001; subordinate vs basic: t(5)=.92, ns.
Specificity count (all movements listed, in common or not; Table 4): the
column order in my text extraction of Table 4 was ambiguous, so I report only
the text's statements: the count was significantly greater for basic than for
superordinate objects (t(5)=11.93, p<.001), and subordinate means were lower
than basic-level means for both nonbiological and biological taxonomies
(differences not significant). Validation: naive
models actually performed the actions with real objects and observers
described what they saw; for 3 of 4 actions every imagined movement reappeared,
with on average 2.7 finer-grained additions to about 19 original ones.
Conclusion in the authors' words (paraphrased): superordinates have few if any
motor movements that can be made to the category as a whole; basic-level
categories receive descriptions of many specific movements made to all members;
subordinates add nothing.

Exps 3-4, shape. Outline tracings of objects were normalised for size and
orientation and the ratio of overlapping to non-overlapping area computed.
Within-basic-level overlap exceeded within-superordinate overlap in 15 of 16
comparisons (Wilcoxon p<.001); within-subordinate overlap exceeded within-basic
in 5 of 6 (t(5)=2.91, p<.05) but by a far smaller margin. Averaged outlines of
two members of one basic category were identified (basic name) 78% of the time;
averaged outlines of two different basic objects from one superordinate were
identified as the superordinate at chance once the individual objects were
unrecognisable. So there is no visual "average furniture"; there is an average
chair.

Biological taxonomies. For these subjects (undergraduates) the hypothesised
superordinates tree, fish, bird behaved as the basic level on every measure
(attributes, movements, shape); oak/maple/birch behaved as subordinates. The
authors add an informant, a former airplane mechanic, whose attribute lists,
MOTOR PROGRAMS (working on engines), and canonical views (undersides) placed the
basic level for airplanes one level lower than for other subjects. Their point:
the level at which attributes, movements, and shapes cluster shifts with what
the person has done with the objects.

Exps 8-9, children's sorting (relevant here only as a bridge). With basic-level
sets (four shoes, four chairs, four cars, four faces) 3-year-olds (oddity task)
and kindergartners (free sort) sorted like adults; only superordinate sets
showed the usual developmental trend. The authors refuse to ask whether
children sort by form or by function, saying these factors are not independent
in real objects and that children are probably learning the co-occurrence
contingencies of the environment.

General discussion, a caveat that matters for the terrain case. Footnote 4:
for objects used abstractly, "the hand motions made with respect to a rectangle
of paper are not the functions of a negotiable check"; the overall look of an
object and the motor programs for using it need not co-occur with its
attributes and functions. And: very small objects with common attributes and
motor programs might not share shape.

What drove the grouping. Three converging measures: shared listed attributes,
shared sequences of motor movements made to the objects, shared outline shape.
The paper's claim is that in the concrete world these covary, and the basic
level is where the covariation is maximal.

Relevance to terrain. This is the strongest adult evidence that the movements
a person makes toward objects are a first-class basis of grouping, measured
independently of appearance. For terrain, the relevant "motor program" is the
locomotion outcome: walls and corners stop the body, floors and corridors carry
it. Rosch et al would predict that if walls/corners share a movement profile
(stop, turn) and floors/corridors share another (proceed), those groups will be
psychologically real even if the shape overlap is low, because the motor
measure and the shape measure are separate operations; but they would also
predict that the level at which "terrain" becomes basic is where movement
profiles, attributes and appearance all cluster, which they may not for a
superordinate like terrain (which would be superordinate-like: few shared
attributes, few shared movements).

Excluded: nothing model-based in this paper.

--------------------------------------------------------------------------------

## 3. Tversky and Hemenway (1984): parts are what basic-level categories differ by, and parts face both ways (appearance and function)

Tversky, B. and Hemenway, K. (1984). Objects, parts, and categories. Journal of
Experimental Psychology: General, 113(2), 169-193.
URL: https://www.tc.columbia.edu/faculty/bt2158/faculty-profile/files/4_Tversky_Hemenway_Objectspartsandcategories.pdf
(VERIFIED-FULLTEXT)

Study 1 (reanalysis of Rosch et al 1976 norms plus new biological norms,
Stanford students and staff). Fraction of listed attributes that are parts:
objects, superordinate 20%, basic 64%, subordinate 60% (raw); biological,
superordinate 25%, basic 70%, subordinate 46% (raw). Parts are also listed
EARLY at the basic level (71% of basic-level parts in the first half of output
vs 48-53% at other levels). The steep rise in attributes from superordinate to
basic is entirely a rise in parts.

Study 2 (10 subjects circled which attributes are parts, over Rosch and Mervis
1975 norms for 20 members each of clothing, furniture, vehicles, weapons, and
new norms for 20 animals and 6 plants). Median number of sibling basic
categories sharing an attribute, parts vs non-parts: clothing 3 vs 5,
furniture 1 vs 2, vehicles 3 vs 6, weapons 1 vs 2.5; animals 2.5 vs 4, plants
2.5 vs 3; t(3)=5.14, p<.01. So basic-level siblings SHARE non-part attributes
(materials, functions, locations) and DIFFER by parts. Yet family-resemblance
scores computed on parts alone and on non-parts alone correlated equally with
typicality.

Study 3 (40 subjects, 10 subordinates each of chair, table, shirt, pants).
Subordinates share parts and differ on non-part attributes (colour, material,
size, style).

Part-goodness study (15 subjects, 7-point scale). Interclass agreement .21-.66;
goodness correlated with frequency of mention (7 of 12 significant). The best
parts (seat of chair, legs of pants, blade of saw, keys of piano) are at once
the most perceptually salient and the most functionally important; the worst
(gas, screws, plastic for lamp; root, stem, dirt for lettuce) are neither.
Essential parts (a chair without a seat is not a chair) beat optional ones
(stuffing, radio). The authors note the two factors are so intercorrelated in
real objects that they did not try to separate them, and that part names are
ambiguous between a perceptual segment and a functional role (seat, handle,
blade). Developmental aside: children notice perceptually salient parts before
functionally significant but small ones; functional significance requires
seeing the object in use or in motion, whereas perceptual properties are
available from a static view.

What drove the grouping. Shared parts, where parts are defined by the informant
and turn out to be perceptual-and-functional units.

Relevance to terrain. Terrain elements are not decomposable into parts in this
sense (a wall segment has no seat or handle), which is one reason they would
not form basic-level categories by these criteria. Their functional attribute
("blocks", "carries") is more like the superordinate-level functional
statements ("for transporting") that adults listed for vehicles: shared by
members that look different. That fits terrain being a superordinate-style
grouping held together by function rather than a basic-level grouping held
together by parts and shape.

--------------------------------------------------------------------------------

## 4. Free sorting and unsupervised category construction: what adults do when nobody tells them the categories

### 4a. Medin, Wattenmaker and Hampson (1987)

Medin, D. L., Wattenmaker, W. D., and Hampson, S. E. (1987). Family
resemblance, conceptual cohesiveness, and category construction. Cognitive
Psychology, 19(2), 242-279. DOI 10.1016/0010-0285(87)90012-0.
URL: https://pubmed.ncbi.nlm.nih.gov/3581758/  (UNVERIFIED for details: no
abstract is available from PubMed, Europe PMC, or OpenAlex; ScienceDirect
refused the fetch. The core finding is restated in the verified abstracts of
Lassaline and Murphy 1996 and Milton and Wills 2004, quoted below, and in the
Semantic Scholar auto-summary.)

Finding as restated by Lassaline and Murphy (1996, abstract, VERIFIED): in
category-construction studies "subjects rarely construct family resemblance
categories. Instead, they divide objects into categories using a single
dimension." Semantic Scholar auto-summary of the 1987 paper: people abandon
unidimensional sorting in favour of sorting by correlated properties
especially when the properties can be causally connected, and when conceptual
knowledge makes interproperty relationships salient, family-resemblance sorting
becomes fairly common. My recollection of the seven experiments (UNVERIFIED):
the stimuli were cards describing items on four binary dimensions; adults
overwhelmingly split them on one dimension; family-resemblance sorts appeared
when the four properties could be read as consequences of one underlying cause
or trait (e.g. properties of a person all pointing to one personality
disposition), or when subjects were told the items came from two groups whose
properties were linked.

What drove the grouping. Left alone, a single salient feature. Family
resemblance emerged only when the features were bound by a causal or
functional link the subject could see.

Relevance to terrain. The bare feature-overlap principle of Section 1 is NOT
what adults spontaneously use when constructing categories from scratch; they
pick one dimension. Terrain grouping would therefore not arise from overall
visual similarity of walls, corners and floors (they have little), nor from
one visual dimension. It would need a binding link, and "what happens to my
movement here" is exactly the kind of causal link this literature says pulls
adults off the single visual dimension.

### 4b. Lassaline and Murphy (1996): making people infer property-to-property relations first flips the sort

Lassaline, M. E. and Murphy, G. L. (1996). Induction and category coherence.
Psychonomic Bulletin and Review, 3(1), 95-99. DOI 10.3758/BF03210747.
URL: https://link.springer.com/article/10.3758/BF03210747
(VERIFIED-ABSTRACT; details from the full-text Markman and Ross 2003 review.)

Task. Before sorting, half the subjects answered induction questions about the
stimuli ("If the vehicle has bench seats, what kind of top does it have?"), the
other half answered frequency questions ("How many vehicles have a
non-convertible top?") that required looking at the same properties. Then all
sorted.

Result. Family-resemblance sorts: .54 vs .17 (Exp 1), .54 vs .15 (Exp 2);
single-dimension sorts: .21 vs .50 and .38 vs .69. Merely having predicted one
property from another turned the sorting basis from a single dimension into
correlated structure.

Relevance. Grouping follows what the person has had to PREDICT. A learner that
has been predicting "can I move there" from local features would, on this
evidence, sort terrain by the correlated cluster that supports that
prediction rather than by a single visual dimension.

### 4c. Regehr and Brooks (1995) and Milton and Wills (2004): the single-dimension bias depends on how items are presented and how spatially integrated their features are

Regehr, G. and Brooks, L. R. (1995). Category organization in free
classification: The organizing effect of an array of stimuli. Journal of
Experimental Psychology: Learning, Memory, and Cognition, 21(2), 347-363.
DOI 10.1037/0278-7393.21.2.347. (UNVERIFIED: existence confirmed via OpenAlex;
no abstract retrievable. Reported content is from Milton and Wills' abstract
and my memory: when items are shown all at once in an array, adults sort by
one dimension; when they are handed one at a time and must decide where each
goes sequentially, family-resemblance sorting becomes common.)

Milton, F. and Wills, A. J. (2004). The influence of stimulus properties on
category construction. Journal of Experimental Psychology: Learning, Memory,
and Cognition, 30(2), 407-415. PMID 14979814. (VERIFIED-ABSTRACT.) The
sequential procedure does not always produce family-resemblance sorts; sort
strategy is sensitive to subtle stimulus properties; spatially SEPARABLE
stimuli (features in distinct locations) evoke more family-resemblance sorts
than spatially integrated ones. The authors read the family-resemblance
sorting as an analytic (feature-by-feature) strategy.

Relevance. Overall-similarity grouping in adults is fragile and procedural; it
is helped when features are separately inspectable and items are met one at a
time (as they are during locomotion).

### 4d. Ashby, Queller and Berretty (1999): without feedback, adults are stuck on one dimension

Ashby, F. G., Queller, S., and Berretty, P. M. (1999). On the dominance of
unidimensional rules in unsupervised categorization. Perception and
Psychophysics, 61(6), 1178-1199. PMID 10497436.
URL: https://pubmed.ncbi.nlm.nih.gov/10497436/  (VERIFIED-ABSTRACT via PubMed
efetch.)

Task. Stimuli varied on two separable dimensions; observers were told there
were two categories, that perfect accuracy was possible, and got 800 trials
with no trial-by-trial feedback. When the true boundary was on one dimension
every observer learned it and became optimal. When the true boundary was
diagonal (needed both dimensions) NO observer became optimal; each used some
unidimensional rule. With feedback, all observers learned the diagonal
boundary.

Relevance. Unsupervised adult grouping of continuous perceptual dimensions is
one-dimensional; integrating two visual dimensions requires an outcome signal.
For terrain, the outcome signal (movement succeeded or was blocked) is
available; visual similarity alone would not integrate.

### 4e. Love (2002): unsupervised learning favours linear (single-feature) structures

Love, B. C. (2002). Comparing supervised and unsupervised category learning.
Psychonomic Bulletin and Review, 9(4), 829-835. PMID 12613690.
URL: https://link.springer.com/article/10.3758/BF03196342  (VERIFIED-ABSTRACT.)

Human result only. Using the six Shepard-Hovland-Jenkins structures, incidental
and intentional unsupervised learners favoured linear category structures over
compact non-linear ones (unlike supervised learners). Intentional unsupervised
learning was more rule-like than incidental but no more accurate, and applying
the knowledge was more laborious. Excluded: the paper's own modelling.

### 4f. Pothos et al (2011): when adults are told to use both dimensions, they group by cluster TIGHTNESS, not separation

Pothos, E. M., Perlman, A., Bailey, T. M., Kurtz, K., Edwards, D. J., Hines,
P., and McDonnell, J. V. (2011). Measuring category intuitiveness in
unconstrained categorization tasks. Cognition, 121(1), 83-100.
URL: https://openaccess.city.ac.uk/id/eprint/1976/1/Pothos%20et%20al%20%202011%20Category%20intuitiveness%207%20cognition.pdf
(VERIFIED-FULLTEXT.)

Task. 169 Swansea students free-sorted nine stimulus sets of schematic spider-
like shapes varying in body length and leg length (both lengths, 40-80 mm;
similarity ratings from 30 other subjects confirmed the intended 2-D space).
Instructions stressed both dimensions equally; use as many groups as natural,
similar items together. Sets: two clusters, three clusters, five clusters,
unequal clusters, spread-out clusters, poor two clusters (only a linear gap),
random, embedded cluster in noise. Dependent measure: frequency of the single
most common partition (over 1100 distinct partitions were produced in all).

Result. Frequency of the preferred partition was predicted almost entirely by
within-cluster spread (standardised beta -.98), with between-cluster
separation .19, size balance -.16, number of clusters .02 (R^2=.97). Tight
clusters were grouped consistently even with five of them; a well-separated
but spread-out pair was not (8 subjects) versus 17 for a set with only a
linear gap. Three- and five-cluster partitions required both dimensions, so
there was no unidimensional bias under these instructions. Excluded: the
paper's comparison of formal models.

Relevance. Where adults do group by overall similarity, tightness (low
within-group variability) matters far more than distance from neighbours. A
candidate terrain group is a good visual cluster only if its members are
tightly alike; walls of one texture are, but walls and corners and floors are
not.

--------------------------------------------------------------------------------

## 5. Artifacts: naming versus perceived similarity (Malt and colleagues)

Malt, B. C., Sloman, S. A., Gennari, S., Shi, M., and Wang, Y. (1999). Knowing
versus naming: Similarity and the linguistic categorization of artifacts.
Journal of Memory and Language, 40(2), 230-262.
URL: https://www.lehigh.edu/~bcm0/bcm0/published_pdfs/knowing_naming%20JML1999.pdf
(VERIFIED-FULLTEXT.)

Task. 60 photographed containers (bottles, jars, jugs, tubs, cans). 76 English,
50 Chinese, and 53 Spanish speakers named each; other subjects from each group
sorted the objects three ways: overall similarity, physical similarity only,
functional similarity only.

Results.
- Naming diverged strongly: English used 7 dominant names (jar 19, bottle 16,
  container 15, can 5, jug 3, ...), Chinese 5 (one name covered 40 objects:
  13 English bottles, 8 containers, 19 jars), Spanish 15. Cross-language
  correlations of name-similarity matrices: English-Chinese .35, English-
  Spanish .54, Chinese-Spanish .55; English and Chinese each explain only
  10-12% of the other's variance.
- Sorting converged: overall-similarity sorts correlated .91-.94 across groups
  (split-half within group .89); physical .82-.89; functional .55-.79. A
  cultural-consensus factor analysis found NO group difference for overall
  sorts, small differences for physical and functional sorts, and large
  differences for naming.
- Naming correlated only moderately with any sort, and functional sorts did no
  better than physical sorts at separating the name categories in the MDS
  plots. The authors say this is inconsistent with the view that shared
  function is the crucial determinant of artifact category membership, and
  that names must be shaped by history and convention beyond similarity.

Related: Malt, B. C. and Johnson, E. C. (1992). Do artifact concepts have
cores? Journal of Memory and Language, 31, 195-217 (UNVERIFIED; existence
confirmed via OpenAlex). My recollection: objects with the right function but
odd physical form were often not accepted as members of the artifact category,
i.e. function alone did not define membership.

Relevance to terrain. Adults' NAMING of artifacts is not a clean read-out of
either physical or functional similarity, and their spontaneous overall-
similarity judgments are remarkably universal and mostly physical-plus-
functional at once. So a lexical category like "terrain" or "wall" in a
language should not be taken as evidence of how the underlying similarity
space is organised; the sorting data are the better guide, and they show
appearance and function jointly.

--------------------------------------------------------------------------------

## 6. Perceptual learning: category use creates and sharpens features (Goldstone)

Goldstone, R. L. (1994). Influences of categorization on perceptual
discrimination. Journal of Experimental Psychology: General, 123(2), 178-200.
PMID 8014612. URL: https://pubmed.ncbi.nlm.nih.gov/8014612/ (VERIFIED-ABSTRACT.)
Four experiments; adults learned one of four categorisation regimes over
stimuli varying on two dimensions (my recollection: size and brightness of
squares, which are separable; saturation and brightness, which are integral),
then did same/different discrimination with d' measured. Acquired
distinctiveness: sensitivity rose for pairs that straddled the learned
category boundary on the relevant dimension. Acquired equivalence (lower
sensitivity for items grouped together) appeared once, only for separable
dimensions, and never within the category-relevant dimension.

Goldstone, R. L. (2000). Unitization during category learning. Journal of
Experimental Psychology: Human Perception and Performance, 26(1), 86-112.
PMID 10696607. (VERIFIED-ABSTRACT.) Five experiments; categorisation required
attending either one component or a conjunction of five components of a
doodle-like stimulus. The conjunctive task became much easier with practice
(a new perceptual unit formed); no such gain for single-component tasks or for
conjunctions whose components could not be unitised. Unitisation depended on
component organisation, contiguity, proximity, and number.

Goldstone, R. L., Lippa, Y., and Shiffrin, R. M. (2001). Altering object
representations through category learning. Cognition, 78(1), 27-43.
PMID 11062321. (VERIFIED-ABSTRACT.) Objects grouped together became rated more
similar and objects grouped apart less similar (similarity ratings and
psychophysical discrimination). A new method compared each object's similarity
to a NEUTRAL object: the results show both a label-based judgment bias
(mostly for objects in different categories) and a genuine change in the
objects' representations (mostly for objects in the same category).

Goldstone, R. L. and Steyvers, M. (2001). The sensitization and
differentiation of dimensions during category learning. Journal of
Experimental Psychology: General, 130(1), 116-139. PMID 11293456.
(VERIFIED-ABSTRACT.) Arbitrary dimensions were made by morphing photographs of
faces. Transfer between categorisations showed both selective attention to
learned dimensions and, unexpectedly, learning to ISOLATE one dimension from
another (dimension differentiation), the latter only for highly integral,
spatially overlapping dimensions.

What drove the grouping and what it did to features. Categorisation demands
(which pairs must be told apart, which need not) reshaped perception: borders
became sharper, co-occurring components fused into units, and co-categorised
objects came to be represented as more alike. The direction of causation here
runs from grouping to features, not only from features to grouping.

Relevance to terrain. If walls and corners are grouped because they share an
outcome, this literature predicts their visual representations will drift
toward each other (acquired equivalence within a category is weak, but
same-category similarity rises), and that features distinguishing passable
from impassable will be sharpened. It also warns that unitisation requires
contiguity and proximity of components; a "terrain" feature would form from
co-occurring local components, not from scattered ones.

Excluded: the analytic response-time model in Goldstone 2000 Exp 5 is a
measurement device, not a theory; it is not used here.

--------------------------------------------------------------------------------

## 7. Similarity is respects-dependent and is fixed by the comparison itself

Medin, D. L., Goldstone, R. L., and Gentner, D. (1993). Respects for
similarity. Psychological Review, 100(2), 254-278.
URL: https://pages.ucsd.edu/~scoulson/203/medin.pdf  (VERIFIED-FULLTEXT.)

New experiments reported (University of Michigan undergraduates):
- Exp 1 (24 subjects, 21 picture triplets). An ambiguous figure B was compared
  with A or with C; subjects listed commonalities and differences. B's
  interpretation on the critical dimension (three vs four prongs, 2-D vs 3-D)
  followed its comparison partner: properties of A or C were "borrowed" to
  describe B. For unambiguous features the opposite held: distinctive features
  were mentioned more than shared ones.
- Exp 2 (36 subjects, 17 word pairs). "How similar is X to Y?" versus "Y to
  X?": the listed common properties were biased toward the base (second) term
  (368 vs 312 features where judges agreed; Z=2.16). "Both found on farms" was
  listed more for dogs-to-cows than cows-to-dogs.
- Exp 3 (63 subjects, 38 phrase sets). Presenting a third item changed which
  of two items was more similar to a standard: black-white rose from 2.2 to
  4.0 when red was present; sunrise-sunset vs sunrise-sunbeam reversed
  (4.6/5.2 alone vs 6.4/5.7 together).

What drove the grouping. The respects (which features count) are not given in
advance; they are set by what is being compared with what, and by the base of
the comparison. Shared relations and alignable differences carry weight that
raw feature counts miss (this is the alignment point developed further in
Lassaline and Murphy 1998, below).

Related human results on alignment:
- Lassaline, M. E. and Murphy, G. L. (1998). Alignment and category learning.
  JEP:LMC, 24(1), 144-160. PMID 9438956. (VERIFIED-ABSTRACT.) Within a
  category, feature matches on the SAME dimension helped learning more than
  matches on different dimensions; across categories, same-dimension matches
  hurt more.
- Yamauchi, T. and Markman, A. B. (2000). Learning categories composed of
  varying instances. Memory and Cognition, 28(1), 64-78. PMID 10714140.
  (VERIFIED-ABSTRACT.) When each feature was drawn with several different
  instances (as real wings vary), classification learners failed, inference
  learners succeeded, and learners allowed to COMPARE stimuli side by side
  succeeded: a common description of varying instances emerges from aligning
  them.

Relevance to terrain. Whether a wall and a corner are "similar" is
undetermined until a respect is fixed; comparison against a floor (the
contrast) fixes the respect "impassable". Grouping candidates are therefore
generated by contrasts present in the scene, not by a global similarity
metric. Alignment results also say varying instances (walls of different
textures) become one description when they are compared under a shared
prediction task.

Excluded: the theoretical framework and any process claims; only the three
experiments and the two alignment studies are used.

--------------------------------------------------------------------------------

## 8. Category use: what a category is FOR changes what gets encoded (Markman, Ross, Yamauchi, Chin-Parker)

Markman, A. B. and Ross, B. H. (2003). Category use and category learning.
Psychological Bulletin, 129(4), 592-613. PMID 12848222.
URL: http://matt.colorado.edu/teaching/categories/mr3.pdf  (VERIFIED-FULLTEXT;
a review; only the human experiments it describes are reported below, and its
discussion of Anderson's rational model is excluded.)

### 8a. Inference learning versus classification learning

Yamauchi, T. and Markman, A. B. (1998). Category learning by inference and
classification. Journal of Memory and Language, 39(1), 124-148.
DOI 10.1006/jmla.1998.2566. (UNVERIFIED-ABSTRACT; existence confirmed via
OpenAlex; details from the Markman and Ross review.) Stimuli: five-feature
family-resemblance categories. Classification learners see an item and predict
its label; inference learners see the label plus four features and predict the
fifth. Exp 2 blocks-to-criterion: inference-first order 7.9 + 7.8 = 15.7
blocks; classification-first 9.2 + 12.5 = 21.7 blocks. Having learned by
inference made later classification easy; the reverse did not hold.

Anderson, A. L., Ross, B. H., and Chin-Parker, S. (2002). A further
investigation of category learning by inference. Memory and Cognition, 30(1),
119-128. PMID 11958345. (VERIFIED-ABSTRACT + review.) Inference learners
classified SINGLE features better than classification learners (.84 vs .72;
Exp 2 .92 vs .70) but full items worse (.62 vs .84; .76 vs .88). Classification
learners were better on old than new equally-typical items (.88 vs .81);
inference learners showed no old/new effect (.73 vs .72), i.e. they held a
prototype-like summary, not exemplars.

Chin-Parker, S. and Ross, B. H. (2002). The effect of category learning on
sensitivity to within-category correlations. Memory and Cognition, 30(3),
353-362. PMID 12061756. (VERIFIED-ABSTRACT + review.) Employee-file
descriptions with two features perfectly correlated within each category.
Prediction test (given one value, pick its correlated partner): classification
learners at chance; inference learners 71% (Exp 1), 81% (Exp 2).

Chin-Parker, S. and Ross, B. H. (2004). Diagnosticity and prototypicality in
category learning. JEP:LMC, 30(1), 216-226. PMID 14736308.
(VERIFIED-ABSTRACT + review.) Bug-like stimuli with two non-diagnostic
dimensions shared by both prototypes. Classification learners' typicality
ratings tracked only the diagnostic features; inference learners weighted
diagnostic and non-diagnostic features about equally.

Hoffman, A. B. and Rehder, B. (2010). The costs of supervised classification.
JEP:General, 139(2), 319-340. PMID 20438254. (VERIFIED-ABSTRACT.)
Classification learners were worse than inference learners at drawing NEW
distinctions not part of training; eye movements showed a narrower attention
profile and learned inattention to features that had been irrelevant.

### 8b. Ross: using a category for a further decision changes which features are central to it

Ross, B. H. (1997). The use of categories affects classification. Journal of
Memory and Language, 37(2), 240-267. DOI 10.1006/jmla.1997.2515.
(UNVERIFIED-ABSTRACT; existence confirmed via OpenAlex; details from the
Markman and Ross review.) Exp 1: two fictional diseases, each with four
perfectly predictive symptoms; each disease has two treatments. On each trial
the learner classifies the patient, gets feedback, then chooses a treatment,
gets feedback. Half of each disease's symptoms also predicted the treatment
(relevant-use), half did not (irrelevant-use). Single-symptom classification
after learning: irrelevant-use symptoms 80% correct, relevant-use 96%,
although both were equally predictive of the disease. Relevant-use symptoms
were also generated more and judged as having been seen more often (they had
not). Same effect with probabilistic symptoms and with a non-treatment use.
Exps 6-7 ("spy decoding"): messages carried letters (which identified the spy)
and numbers; each spy's decoding formula exercised a different numerical
relation, though ALL messages satisfied both relations. On number-only test
messages, 79% of classifications followed the relation the learner had used
for that spy. Relations that were not diagnostic became diagnostic because
they were what the category had been used for.

Ross, B. H. (1999). Postclassification category use. JEP:LMC, 25(3), 743-757.
(UNVERIFIED-ABSTRACT; details from the review.) The effect held when
classification was learned first and use added later (.68), vanished when the
learner did not know which spy's message was being decoded (.48), and
returned when the category was merely activated incidentally during use
(.69). Ross (2000, described in the review) found the same for
postclassification disease/treatment learning (.76 irrelevant vs .90 relevant;
.58 vs .80 when the disease was simply told).

### 8c. Communication as a category use

Markman, A. B. and Makin, V. S. (1998). Referential communication and category
acquisition. JEP:General, 127(4), 331-354. PMID 9857492. (VERIFIED-ABSTRACT.)
Pairs who had to refer to objects for each other converged on the same
category structures and focused on commonalities and on differences related to
those commonalities.

What drove the grouping in this whole section. What the learner had to DO with
the category: predict a missing feature, choose a treatment, decode a message,
refer for a partner. Features that served the use became central, were
remembered as more frequent, and were used later to classify, even when they
were not diagnostic at all during learning.

Relevance to terrain. This is the adult evidence closest to the author's
position that abstraction should be fed by transformations, not only by
appearance. If the organism's use of terrain categories is "predict whether I
can move there", then by these results the features that support that
prediction will come to define the categories, non-diagnostic visual features
will be de-weighted (classification-style) or retained (inference-style)
depending on the task, and a relation like "blocks motion" that is true of
several visually different things will be incorporated into their shared
representation because it is what the category was used for (Ross 1997
Exp 6-7 is the cleanest analogue: a relation shared by everything became the
category's relation because the category's use exercised it).

--------------------------------------------------------------------------------

## 9. Goal-derived categories: grouping by role in a goal (Barsalou)

Barsalou, L. W. (1983). Ad hoc categories. Memory and Cognition, 11(3),
211-227. PMID 6621337. DOI 10.3758/BF03196968.
URL: https://link.springer.com/article/10.3758/BF03196968  (VERIFIED-ABSTRACT
from the search-engine abstract and from Barsalou's own 2010 encyclopedia
entry, https://barsaloulab.org/Online_Articles/2010-Barsalou-Cambridge_Encyc-ad_hoc_categories.pdf,
VERIFIED-FULLTEXT; the 1983 PDF itself was not opened -- core.ac.uk returned
403/522, Springer required a cookie login.)

Findings. Categories such as "things to take from a burning house", "things to
sell at a garage sale", "ways to escape being killed by the Mafia" are not
well established in memory: their members do not prime one another and the
category is not apparent without the context; but once constructed they show
graded typicality structure as strong as common taxonomic categories. The
members share no appearance (a photo album, a child, a cat, money) and are
grouped solely by their role in the goal.

Barsalou, L. W. (1985). Ideals, central tendency, and frequency of
instantiation as determinants of graded structure in categories. JEP:LMC,
11(4), 629-654. PMID 2932520. (VERIFIED-ABSTRACT.) In goal-derived categories,
typicality is predicted by closeness to an IDEAL (for "things to eat on a diet",
zero calories) and by frequency of instantiation, NOT by central tendency
(family resemblance); in common taxonomic categories central tendency also
predicts. Exp 2 showed that both central tendency and ideals causally change
graded structure and that which one governs a given category depends on
context.

Ross, B. H. and Murphy, G. L. (1999). Food for thought: Cross-classification
and category organization in a complex real-world domain. Cognitive
Psychology, 38(4), 495-553. PMID 10334879. (VERIFIED-ABSTRACT.) Adults organise
foods simultaneously by taxonomic kind (vegetables, meats) and by script
category (breakfast foods, snacks). Sortings were dominated by taxonomic
categories but script categories influenced them; in similarity ratings and
speeded priming, script categories were less accessible than taxonomic ones
but more than novel ad hoc categories; each kind supported different
inductions.

Chrysikou, E. G. (2006). When shoes become hammers: Goal-derived
categorization training enhances problem-solving performance. JEP:LMC, 32(4),
935-942. (UNVERIFIED; cited in Barsalou's 2010 entry as showing that people
rapidly organise objects into ad hoc categories that support problem solving,
e.g. "objects that serve as platforms".)

What drove the grouping. The role an item can play in achieving a goal,
scored against an ideal value on the goal-relevant dimension. Appearance plays
no part.

Relevance to terrain. "Things I can walk on" and "things that stop me" are
goal-derived categories in Barsalou's sense: their typicality would be graded
by an ideal (fully passable; fully blocking), not by resemblance to an average
member. Barsalou's data also say such categories start out context-bound and
poorly established, and become entrenched only with repeated use, which is a
developmental prediction: an early terrain grouping should be transient and
situation-specific before it becomes a stable concept. Ross and Murphy show
adults keep BOTH a taxonomic organisation (by kind/appearance) and a script
organisation (by situation of use) over the same items, so "terrain by
outcome" need not replace "wall by look".

--------------------------------------------------------------------------------

## 10. Function and background-knowledge effects on object categorisation (used only for their bottom-up-usable parts)

These studies all give adults verbal "knowledge" or function labels, so they
are partly top-down. The usable part is what they show about how a physically
identical stimulus is grouped once a function is attached.

Lin, E. L. and Murphy, G. L. (1997). Effects of background knowledge on object
categorization and part detection. JEP:HPP, 23(4), 1153-1169.
(VERIFIED-ABSTRACT via OpenAlex.) Adults learned novel line-drawn objects with a
stated function (different groups got different functions for the SAME
drawings). Test items were consistent or inconsistent with the assigned
function. Function affected categorisation in an untimed task, under speeded
instructions, under a response deadline, and even at 50 ms exposure followed
by a mask. In part-detection tasks, subjects were more likely to notice a
missing part when that part was critical to the assigned function than when it
was not. Usable finding: the same shape is grouped differently, and its parts
are seen differently, depending on what it is for; and the function effect is
fast enough to operate at perceptual time scales.

Murphy, G. L. and Allopenna, P. D. (1994). The locus of knowledge effects in
concept learning. JEP:LMC, 20(4), 904-919. PMID 8064251. (VERIFIED-ABSTRACT.)
Categories whose features hung together under a common theme (an "arctic
vehicle": thick insulation, treads, runs on ice) were learned faster than
categories of equally meaningful but unrelated features; features from one
domain but unrelated were no easier than arbitrary ones. Usable finding:
features that are mutually predictable because they follow from one use are
grouped more readily than features that merely co-occur.

Kaplan, A. S. and Murphy, G. L. (2000). Category learning with minimal prior
knowledge. JEP:LMC, 26(4), 829-846. PMID 10946366. (VERIFIED-ABSTRACT.) Even one
knowledge-related feature per exemplar among five rote features sped learning,
and the rote features were still learned. Murphy and Kaplan (2000, QJEP-A,
PMID 11131823): knowledge helped even when a few exemplars contradicted it,
provided the contradictions were not salient.

Wisniewski, E. J. and Medin, D. L. (1994). On the interaction of theory and
data in concept learning. Cognitive Science, 18(2), 221-281.
(VERIFIED-ABSTRACT via OpenAlex.) Children's drawings sorted into two groups;
when the groups were labelled meaningfully ("done by creative children") adults
searched for abstract features that fit the label; when labelled neutrally they
searched for simple distinguishing features. Usable finding: with no label,
adults default to simple concrete distinguishing features.

Ahn, W. (1998). Why are different features central for natural kinds and
artifacts? The role of causal status in determining feature centrality.
Cognition, 69(2), 135-178. PMID 9894403. (VERIFIED-ABSTRACT.) Across real
natural kinds and artifacts (Exps 1-2) and in artificial categories where
causal status was manipulated (Exps 3-4), features that were CAUSES of other
features were more central to category membership than their effects; the
old finding that function matters for artifacts and composition for natural
kinds was explained by which feature is upstream. Usable finding: adults weight
a feature by how much it causes the object's other features/behaviours. (The
causal-status hypothesis itself is a theoretical claim; only the correlations
and manipulations are used.)

Wattenmaker, W. D., Dewey, G. I., Murphy, T. D., and Medin, D. L. (1986).
Linear separability and concept learning: Context, relational properties, and
concept naturalness. Cognitive Psychology, 18(2), 158-194. PMID 3709107.
(UNVERIFIED: no abstract retrievable; Semantic Scholar summary says four
experiments found a strong interaction between abstract category structure
and the knowledge applied to it. My recollection: the same feature
structures were easy or hard depending on whether the cover story made the
features add up, e.g. traits summing to "honest".)

Relevance to terrain, as a group. Attaching an outcome to a shape reorganises
grouping and even part detection quickly; features that flow from one use
cohere; causes are weighted over effects. For terrain the "cause" is the
surface's effect on locomotion, which these results say adults would treat as
more central than colour or texture once it is known.

--------------------------------------------------------------------------------

## 11. Cross-cultural ethnobiology: perceptual gestalts, and where behaviour and ecology enter

Berlin, B., Breedlove, D. E., and Raven, P. H. (1973). General principles of
classification and nomenclature in folk biology. American Anthropologist,
75(1), 214-242. (VERIFIED-ABSTRACT via OpenAlex, abstract is a one-paragraph
summary only.) Berlin, B. (1992). Ethnobiological Classification. Princeton
University Press. (UNVERIFIED book; not opened.) The claim these sources make,
as I recall it: across unrelated languages, the most numerous and most
psychologically salient named plant and animal categories are at the
"generic" rank (oak, robin), which are said to be recognised as perceptual
gestalts (overall form), and which correspond closely to scientific genera or
species; life-form categories above them (tree, bird) are fewer and defined by
gross morphology and habit. The ethnographers' evidence is largely
lexical-taxonomic; Rosch et al 1976 explicitly criticise it for supporting
"natural groupings" only by mention of a few correlated attributes, and their
own attribute and motor data placed the basic level for US undergraduates at
the life-form level (tree, bird), not the generic level.

Boster, J. S., Berlin, B., and O'Neill, J. P. (1986). The correspondence of
Jivaroan to scientific ornithology. American Anthropologist, 88(3), 569-583.
(VERIFIED-ABSTRACT via OpenAlex.) Aguaruna and Huambisa Jivaro informants
identified prepared bird specimens; their pattern of DISAGREEMENTS (which
species they confused) matched the scientific pattern of resemblance among the
birds, and the strength of that correspondence tracked the evolutionary
relatedness of the birds. The grouping signal here is perceptual resemblance
of the specimens.

Boster, J. S. (1987). Agreement between biological classification systems is
not dependent on cultural transmission. American Anthropologist, 89(4),
914-920. DOI 10.1525/aa.1987.89.4.02a00100. (UNVERIFIED for content: existence
confirmed via OpenAlex; no abstract. Secondary description, from the Bailenson
et al 2002 paper found in search: American undergraduates with no knowledge of
the birds, Jivaro informants, and ornithologists all sorted unfamiliar bird
specimens into groups that agreed substantially with each other and with
scientific taxonomy, so the agreement rests on perceived resemblance rather
than on shared culture.)

Lopez, A., Atran, S., Coley, J. D., Medin, D. L., and Smith, E. E. (1997). The
tree of life: Universal and cultural features of folkbiological taxonomies and
inductions. Cognitive Psychology, 32(3), 251-295.
URL: https://sites.lsa.umich.edu/satran/wp-content/uploads/sites/330/2015/10/lopez_et_al.pdf
(VERIFIED-FULLTEXT.) Only the bottom-up sorting findings are used.

Task. 12 rural Michigan undergraduates and 12 Itzaj Maya adults (Peten,
Guatemala) sorted NAME CARDS of 40 (US) or 42 (Itzaj) local mammals into
groups that "go together by nature", then successively merged and split the
groups; justifications were recorded. Name cards were used deliberately to
avoid biasing toward visual attributes.

Findings.
- Both cultures showed strong within-culture consensus and both taxonomies
  correlated with scientific taxonomy, driven by genus and family groupings.
- Americans: a two-dimensional scaling explained 98% of variance, dimensions
  size and ferocity; a ONE-dimensional solution explained 93%, and 71% of that
  dimension was body weight. All 12 Americans cited size similarity in
  justifications. Domesticity was a secondary criterion.
- Itzaj: two dimensions explained only 81%; one dimension 56%, of which size
  explained 16%. Ecological justifications (behaviour, habitat, diet) averaged
  5.5 per Itzaj participant vs 2.8 per American, and were far more specific
  ("sleeps in the hollows of trees during the day and snores loudly" vs
  "flies"). Itzaj formed 10.67 groups just below the top level vs 3.83 for
  Americans (t(22)=3.52).
- Concrete cases of grouping by behaviour/ecology over appearance or
  scientific kind: FOX grouped with CAT and other felines ("like cats, they eat
  chicken, opossums and pigeons"), not with coyote and dog as Americans did;
  monkeys, kinkajous, squirrels and raccoons grouped as ARBOREAL mammals across
  three scientific orders; pocket mouse and rat together because both are
  village animals; otter isolated as the only aquatic mammal; tapir with cow
  rather than horse because its meat is eaten like cow's and its hoofprints
  look like cow's (utility plus morphology). Anteater and tayra were grouped
  by shared black-and-tan markings (appearance).
- The Itzaj arboreal group was independently confirmed by asking which
  animals interact with which plants, never asking about animals directly.

Medin, D. L., Lynch, E. B., Coley, J. D., and Atran, S. (1997). Categorization
and reasoning among tree experts: Do all roads lead to Rome? Cognitive
Psychology, 32(1), 49-96. (UNVERIFIED for content; existence confirmed via
OpenAlex. My recollection: taxonomists sorted trees by scientific family,
landscape workers by landscape utility and growth habit, maintenance workers
by a mixture; the expert's use of the trees shaped the sort.)

What drove the grouping. Where informants know the organisms only from
appearance (specimens, undergraduates), grouping follows perceptual
resemblance and is cross-culturally shared. Where informants have interacted
with the animals over a lifetime (Itzaj), the sort adds where the animal
lives, what it eats, what it does, and what it is good for, and these
considerations override both appearance (fox with cats) and body size.

Relevance to terrain. The Itzaj case is the natural-history version of the
terrain question: things that share a way of living (tree-dwelling) are
grouped across kinds that look different. The ordering across informants
(appearance-based agreement first, behaviour/ecology added with experience)
is consistent with appearance-first, behaviour-later abstraction in the same
individual, though this is a between-group inference, not a developmental
one.

--------------------------------------------------------------------------------

## 12. Adult evidence that grouping is driven by shared use, action, or outcome rather than appearance, and when appearance wins

### 12a. Evidence that use, action, or outcome drives grouping

1. Motor programs are an independent, measurable basis of the basic level.
   Rosch et al 1976 Exp 2: basic-level categories share about 12-21 specific
   movement sequences; superordinates share 0-4. The measure was taken from
   imagined and observed action, not from appearance, and it converged with
   the attribute and shape measures. An informant whose job changed his
   actions toward airplanes had a different basic level for airplanes.

2. What a category is used for becomes what it is. Ross 1997/1999: features
   that mattered for a treatment decision became more central to the disease
   (96% vs 80% single-symptom classification) despite equal diagnosticity;
   numerical relations true of every message became category-defining because
   each category's use exercised one of them (79% of number-only messages
   classified by the used relation). The effect required the category to be
   active during the use (.48 when it was not, .68-.69 when it was).

3. Predicting from one feature to another produces family-resemblance
   grouping; counting features does not. Lassaline and Murphy 1996: .54 vs
   .15-.17 family-resemblance sorts after induction vs frequency questions.
   Inference learning generally yields prototype-like, correlation-sensitive
   representations (Anderson et al 2002; Chin-Parker and Ross 2002, 2004),
   whereas classification yields diagnostic-feature representations and
   learned inattention (Hoffman and Rehder 2010).

4. Goal roles group things with no shared appearance. Barsalou 1983/1985:
   "things to take from a burning house" has graded structure as strong as
   "fruit", organised around an ideal rather than a central tendency.
   Ross and Murphy 1999: script categories (breakfast foods) coexist with
   taxonomic ones over the same items and support their own inductions.

5. Attaching an outcome or function reorganises grouping of identical
   shapes, quickly. Lin and Murphy 1997: same drawings, different assigned
   functions, different categorisation even at 50 ms; parts critical to the
   function are the ones whose absence is noticed. Ahn 1998: features that
   cause other features are weighted over their effects.

6. Lifetime interaction adds behaviour and ecology to the sort. Lopez et al
   1997: Itzaj group fox with cats by diet and habit, and arboreal mammals
   across three orders; Americans, with less interaction, sort by size.

7. Lone feature overlap is not spontaneous. Medin et al 1987; Ashby et al
   1999; Love 2002: left without feedback or a linking relation, adults split
   on one dimension and cannot integrate two continuous visual dimensions.
   A causal/functional link among the features is what pulls them into
   family-resemblance grouping.

### 12b. When appearance wins

1. Appearance wins when nothing else is available. Boster et al 1986/1987:
   people who know the birds only as specimens agree with each other and with
   scientists on resemblance groupings. Wisniewski and Medin 1994: with neutral
   labels adults search for simple concrete distinguishing features.

2. Appearance wins at the basic level for concrete objects, because there it
   is not separable from use. Rosch et al 1976 and Tversky and Hemenway 1984:
   at the basic level shape, parts, and motor programs covary, and the parts
   that carry function are the perceptually salient ones (seat, handle,
   blade). Parts, which are perceptual-and-functional, are what siblings
   differ by. Developmental note from Tversky and Hemenway: perceptual salience
   determines part parsing before functional significance does, because
   function needs the object seen in use or motion.

3. Appearance wins in spontaneous similarity sorts of artifacts, and does so
   universally. Malt et al 1999: overall-similarity sorts agreed at .91-.94
   across three languages, and functional sorts did not separate name
   categories any better than physical sorts.

4. Appearance-based grouping prefers tight clusters. Pothos et al 2011: cluster
   tightness (beta -.98) dominates separation; visually heterogeneous sets are
   not grouped consistently by looks.

5. Appearance and function are not in competition in adults' representations;
   they are cross-classified. Ross and Murphy 1999 (taxonomic dominates
   sorting, script categories still influence); Barsalou 1985 (context decides
   whether ideals or central tendency govern a category's structure).

### 12c. What this says for the terrain design question

- Walls, corners, floors, corridors and blanks have low visual overlap and no
  shared parts, so by every appearance-based criterion above (basic-level
  convergence, cluster tightness, single-dimension sorting) they would NOT be
  grouped by looks. That matches the author's concern.
- They do share a locomotion outcome, and the adult literature says such an
  outcome is sufficient for grouping (motor-program measure; category-use
  effect; goal-derived categories; function-attached categorisation), that it
  is what pulls adults off single visual dimensions (Medin et al 1987 lineage),
  and that it becomes central only when the category is active while the
  outcome occurs (Ross 1999). The relevant "use" for terrain is the prediction
  "can I move there", and inference-style use is the kind that preserves
  within-category structure (Chin-Parker and Ross) rather than stripping it to
  a diagnostic feature.
- A terrain grouping formed this way would have the profile of a superordinate
  or goal-derived category, not a basic-level one: few shared attributes, one
  shared outcome, graded by an ideal (fully passable / fully blocking), and
  initially context-bound (Barsalou 1983). "Wall" as a tight visual cluster
  would remain a basic-level concept underneath it, and adults keep both
  organisations at once (Ross and Murphy 1999).
- Ordering of bases in adults, as far as this literature can say: appearance
  first when nothing else is known (specimens, neutral labels); shared
  action/outcome as soon as the person has acted on the items or must predict
  something from them; and after long interaction, behaviour and ecology
  override appearance and size (Itzaj). None of these are developmental data
  on children; they are within-adult ordering by amount of interaction.

--------------------------------------------------------------------------------

## Exclusions and caveats

- Modelling content excluded: Pothos et al 2011 model comparisons; Love 2002
  modelling; Yamauchi, Love and Markman 2002 feature-weight modelling
  (mentioned in the Markman and Ross review); Anderson's rational model
  discussion in Markman and Ross 2003; Reed 1972 prototype model in Rosch and
  Mervis 1975; the theoretical framework of Medin, Goldstone and Gentner 1993.
- Theory-laden accounts excluded: Berlin's claims about universal generic-rank
  gestalts are cited only as pointers; essentialist and theory-theory
  framings in Ahn 1998 and Wisniewski and Medin 1994 are not used beyond the
  experimental results stated.
- Items marked UNVERIFIED (Medin, Wattenmaker and Hampson 1987 experiment
  details; Regehr and Brooks 1995; Yamauchi and Markman 1998 and Ross
  1997/1999 primary abstracts; Boster 1987; Berlin 1992; Medin, Lynch, Coley
  and Atran 1997; Malt and Johnson 1992; Chrysikou 2006; Wattenmaker et al
  1986; Goldstone 1994 stimulus dimensions) should be opened before quotation.
