# Decision Packet: Rulings that Gate the Matching / Acquisition / Prediction Sections

2026-07-30. Eight decisions, ordered so that later ones depend on earlier ones.
Each entry: the decision, options, recommendation with reasoning, and what changes
in the tex. Once ruled, approved rulings get recorded in research/author-rulings.md
(exact text proposed in chat first) and drafting proceeds at position-paper depth.

References: SPEC = tmp/matching-clean-room/architecture-spec.md;
COMP = tmp/matching-clean-room/prior-approaches/comparison.md (conflicts C1-C7).

--------------------------------------------------------------------------
## D1. Close the novelty fork: adopt the generative-novelty argmax
(COMP C7; supersedes the CRP drafts and match-section-v2's tau_min)

DECISION: Which novelty mechanism does the paper commit to?
OPTIONS:
  (a) Generative-novelty argmax with estimated Good-Turing prior (SPEC 3.1, 5):
      match-vs-acquire = argmax over {concepts} u {novelty}; novelty = the structure
      one-shot acquisition would create; prior p_new = decayed first-attendance
      Good-Turing rate; incumbents get tempered floored usage priors.
  (b) CRP-with-concentration-theta (the canon / era-2 CRP drafts).
  (c) Typicality threshold tau_min (match-section-v2).
RECOMMENDATION: (a). It is the audited design; (b)'s theta is hand-set (the theta
review's standing concession) and its linear count prior has the demonstrated
absorption defect; (c) reintroduces a free threshold and splits novelty and
recognition into different statistical frameworks. (a) subsumes what was right in
both: self-annealing without lifetime rigidity, and self-calibration without tau_min.
TEX CHANGES: Matching subsection rewritten around the argmax + LLR; Acquisition
subsection gets "acquisition = novelty winning; the acquired structure is the
winning hypothesis's posterior"; no theta, no tau_min anywhere.
IF DEFERRED: nothing else can be drafted; this is the spine.

--------------------------------------------------------------------------
## D2. Birth counts: fold the innate Beta(1,1) into stored counts
(cures infinite disqualification; smallest possible amendment)

DECISION: Amend edge birth state so criteriality is never exactly 0 or 1.
OPTIONS:
  (a) Fold-in convention: edges are born with the innate endowment included --
      founding presence state (a,b) = (2,1), criteriality 2/3. All existing tex
      formulas (a/(a+b), 1 - a/(a+b), a+=1/b+=1) survive verbatim.
  (b) Keep raw counts, add smoothing to every formula ((a+1)/(a+b+2)) -- changes
      every displayed equation.
  (c) Keep raw (1,0) birth -- known broken (first occlusion of a new edge scores
      log 0 = -infinity; audited duplicate-spawn churn).
RECOMMENDATION: (a). One sentence in Probabilistic Edges + one line in the Edge
pseudocode init; everything else unchanged.
TEX CHANGES: Probabilistic Edges: one sentence on birth state; Appendix A Edge
class init values.
IF DEFERRED: every worked equation in the new sections is wrong at the boundary.

--------------------------------------------------------------------------
## D3. Symmetric novelty hypothesis + background nodes as first-class structure

DECISION: The novelty hypothesis is a full generative model over the (finite)
feature-type inventory: it pays absence terms at world base rates, and features
unknown to both sides cancel. This requires background statistics as first-class
graph state: per feature type, a presence base rate q_f (Beta, sculpted on every
extraction) and an innate value base measure G0_f = Uniform over the extractor's
calibrated range (never sculpted; extractor noise floors as innate endowment).
OPTIONS:
  (a) Adopt, and present the background nodes in the paper (one short paragraph;
      they also carry the rarity weighting log(crit/q_f) that replaces "most
      features in common").
  (b) Adopt mechanism, hide background nodes as implementation detail.
RECOMMENDATION: (a). The asymmetric version has an audited failure (occluded views
of familiar objects spawn duplicates: -2.5 vs +3.7 nats); and the background nodes
are load-bearing for three visible claims (rarity weighting, novelty likelihood,
seed priors) -- hiding them makes the matching text unverifiable.
TEX CHANGES: Matching subsection: the LLR equation with present/absent/unknown
cases; replace the Prediction subsection's "whichever Concept has the most features
in common" sentence with the calibrated reading; Sensory Input section gains one
sentence (extractor calibrated range + noise floor as innate endowment).
IF DEFERRED: the matching equation cannot be displayed.

--------------------------------------------------------------------------
## D4. Categorical / Dirichlet machinery (COMP C1; touches rulings #4/#7)

DECISION: Rulings #4/#7 dropped categorical value machinery altogether. The
clean-room design found categorical/Dirichlet edges load-bearing (transform
successor distributions; genuinely categorical features). Options:
  (a) Narrowly revise #4/#7: reinstate the Dirichlet value edge as the categorical
      parallel to Normal-Gamma (the tex pseudocode already carries it as TODO);
      one sentence in Probabilistic Edges, symmetrical treatment in matching.
  (b) Uphold #4/#7: continuous-only in the paper; categorical values handled via
      per-value presence edges; note as limitation.
RECOMMENDATION: (a), narrowly. The independent derivation hit the same wall the
TODO marks; per-value presence edges are workable but redundant and were never
stress-tested. If scope control matters more than completeness, (b) is defensible
for THIS paper with the limitation stated.
TEX CHANGES: (a): one sentence + un-TODO the pseudocode block. (b): remove the
TODO block or label it future work.
IF DEFERRED: transform-selection text must hedge; pseudocode keeps a dangling TODO.

--------------------------------------------------------------------------
## D5. Context membership counts vs ruling #11 (COMP C2)

DECISION: Ruling #11 removed direct Concept-Context presence edges (membership is
derived via Relationship nodes). The clean-room design added count-typed membership
evidence on Contexts ("three marbles, as usual" = +3.06 nats). Options:
  (a) Narrow amendment to #11: membership PRESENCE remains relation-derived, but a
      Context may record the COUNT of same-concept participants as ordinary
      evidence (count rungs), since pairwise relations cannot express "exactly
      three" without it.
  (b) Uphold #11 strictly: multiplicity expressed only through pooled exchangeable
      relations; drop count evidence from the paper (marbles walkthrough retold
      without the +3.06 term).
RECOMMENDATION: (a). The counting argument is real (relations are pairwise;
cardinality is not pairwise-expressible), the extension is small, and #11's
rationale (membership semantics live in relations) is preserved -- counts are not
membership edges. But this is the closest call in the packet; (b) keeps the
ruling pristine at modest cost to the marbles story.
TEX CHANGES: (a): one sentence in the Context subsection + edge-type list entry.
(b): none.
IF DEFERRED: context-matching text and the marbles sufficiency test hedge.

--------------------------------------------------------------------------
## D6. Normalization form (COMP C3; supersedes v6/v7 geometric mean)

DECISION: How candidate scores are composed.
OPTIONS:
  (a) Additive symmetric log-likelihood ratios (SPEC): per-edge terms sum; the
      richer-concept penalty is cured by symmetry (both hypotheses defined over
      the full inventory) and cancellation; enables the exact index bounds and
      the argmax algebra.
  (b) Geometric mean of log-likelihoods + opportunity gates (v6/v7 specs).
RECOMMENDATION: (a). (b) was the right patch for the raw naive-Bayes product, but
it breaks the cancellation algebra the argmax and the retrieval bounds depend on,
and the audited design never needed it once symmetry was in place. The state doc's
v6/v7 normalization passages get superseded-noted, not silently contradicted.
TEX CHANGES: none beyond D3's equation (this decision just fixes WHICH equation).
IF DEFERRED: cannot display the matching equation (same gate as D3).

--------------------------------------------------------------------------
## D7. Transform conditioning for prediction (COMP C4)

DECISION: The tex keys transforms to (Concept, Context) pairs. The prior
matching-design effort argued identity-keying blocks the gym-transfer experiment
and transforms should condition on relationship VALUES. The clean-room design
keeps (C,K) edges with a context-marginalized fallback weighted by the same
relation-valued context-match likelihood (so transfer is relation-conditioned
indirectly).
OPTIONS:
  (a) Keep (C,K) -> Transform edges as the tex has them; present the fallback
      ladder (six rungs ending in the persistence transform) as the transfer
      mechanism; state explicitly in the Prediction section that context matching
      is relation-valued, so an unfamiliar gym with familiar relation structure
      matches the familiar context family and transfers its transforms.
  (b) Re-key transforms to relation-value predicates directly (larger change to
      the tex's stated edge inventory).
RECOMMENDATION: (a). It preserves the tex's edge list, and the gym-transfer path
exists through the fallback's context-similarity weighting; (b) is a bigger
surgery whose benefit over (a) is unproven. Flag gym transfer as the experiment
that would distinguish them.
TEX CHANGES: Prediction subsection rewritten around bold argmax selection + the
fallback ladder; persistence transform named as the terminal case.
IF DEFERRED: prediction section blocked.

--------------------------------------------------------------------------
## D8. Monitors and bifurcation: how much enters the main text

DECISION: The always-on identity/context monitors (frozen-null e-processes, Ville
boundary, alpha as lifetime false-reopen rate) are the design's answer to
bold-prediction revision and to the churn objection (PRIMARY 2). Options:
  (a) One paragraph + one displayed inequality in the main text (the bet framing,
      the boundary, valence lowering it), full construction to Appendix A;
      bifurcation presented as monitor-fires -> re-arbitration -> split/reassign/
      retain, with the cat walkthrough numbers.
  (b) Prose only ("sustained prediction failure reopens identity"), all math to
      the appendix.
RECOMMENDATION: (a). The monitor inequality is the paper's second-most
citable-novel element after the generative novelty construction, it is one line,
and it directly supports the PRIMARY 2 falsifiability story. (b) underclaims.
TEX CHANGES: new short subsection (or extension of Sculpting/Acquisition) for
identity maintenance; sufficiency-test appendix gains the second-cat outcome.
IF DEFERRED: acquisition section must hedge on bifurcation.

--------------------------------------------------------------------------
## Non-gating items deliberately EXCLUDED from this packet
(needed eventually, not needed to draft at position depth)

- Disown floor (COMP C5) -- black-swan arithmetic re-check; appendix-level.
- Variant parentage (COMP C6) -- open in canon; sections can stay silent.
- Context-conditioned novelty rates (chess/house) -- proposed extension; a
  one-sentence footnote can flag it as future work.
- Encounter/episode boundary definition -- open gap; pseudocode-level.
- Context merge mechanism -- open gap; flagged in limitations.
- Scene-assignment auction layer -- implementation depth; appendix pseudocode
  can present greedy binding + repair without the LP framing.
