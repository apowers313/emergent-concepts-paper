# Current Approach vs Previous Matching Approaches

Comparison of the current audited architecture (tmp/matching-clean-room/architecture-spec.md,
2026-07-29) against all prior matching work. Companion files in this directory hold the
three detailed reviews: summary-research-canon.md (state doc v3.8, v6/v7 specs, author
rulings), summary-tmp-drafts.md (matching-math-* and match-section drafts), and
summary-matching-design.md (the tmp/matching-design 2026-07-27..29 effort).

## The lineage (four eras of one design line)

- ERA 1 -- Canonical record (design sessions -> state v3.8, v6/v7 specs, rulings #1-#11):
  CRP-with-emergent-vigilance. Novelty = born-vague competitor weighted by a hand-set
  per-stratum concentration theta. Unified spawn rule: Page CUSUM ledger vs boundary
  log(n/(theta*stakes)). Geometric-mean normalization, opportunity gates, compound
  reserve (flag F3). Open: theta under-identified (theta review), count-vs-fit
  knife-edge (worked example reversed the state doc's headline number).
- ERA 2 -- Paper-section drafts (tmp root, 07-21..25): (a) CRP MAP formulation updated
  for rulings #10/#11 (relation-based context factor); (b) match-section-v2, a deliberate
  break: typicality-threshold novelty (tau_min, an admitted free parameter), repudiating
  CRP. Left as a standing fork; no ruling adopted either.
- ERA 3 -- First clean-room effort (tmp/matching-design, 07-27..29): commit-and-repair
  spine + learned background model BG; frozen origin (bind iff score > 0); 70-revision:
  split references (learned base rates for ranking, innate flat scale for the novelty
  line), log(n)-boundary split trigger with a Ville/martingale argument, valence moved
  from increments into the boundary, base rates relocated onto Feature nodes, three
  negative results (DL-as-acquisition refuted; normalized P(k) over a growing inventory
  impossible; sign trigger unsound at 42.6% false splits). All proposals, awaiting
  rulings (Q-I..Q-III, AD1-AD18).
- ERA 4 -- Current (tmp/matching-clean-room): the audited synthesis. Generative-novelty
  argmax with learned Good-Turing novelty prior; symmetric absence accounting;
  correlation weights; frozen-null e-process monitors + re-arbitration + rollup;
  auction scene layer; exact positive-set index; six-rung prediction ladder;
  intention machinery; stability rules + merge test.

## What is the SAME (the invariant core, kept by every era)

1. Edge atom: criteriality x Student-t for present values; (1 - criteriality) for
   expected-but-absent; occlusion degrades, never disqualifies.
2. Novelty is a SCORED COMPETITOR in the same currency as recognition -- never a
   similarity cutoff. (theta*L_new in era 1; BG origin score>0 in era 3; p_new x
   generative novelty in era 4. Era 2's v2 draft is the single deviation -- tau_min --
   and eras 3 and 4 both independently rejected it again.)
3. MAP/argmax decisions with bold commitment; no maintained posterior over rivals.
4. Retrieval by inverted feature index with discriminative/rarest-channel ordering;
   bounded per-step operations; the graph is the index; forgetting = index maintenance.
5. Concept splitting driven by PREDICTION failure (behavior/transform divergence), not
   feature drift -- the cat-not-dog "killer test" conclusion from
   acquisition-matching-options.md holds in every era.
6. Split trigger = accumulator vs boundary, one straight-line evolution:
   CUSUM ledger vs log(n/(theta*stakes)) (era 1) -> log(n)/valence boundary with Ville
   argument (era 3) -> full e-process with Ville validity (era 4).
7. Valence = stakes multiplier on the novelty/spawn boundary ONLY (ruling #3/#6; era 3
   R1 proved increments-scaling destroys the false-split guarantee; era 4 keeps valence
   in the boundary B(v)).
8. Persistence/identity transform as the terminal prediction fallback (T0 -> rung L6).
9. One-shot birth centered on the founding datum with born-vague scales.
10. Feature-anchored bottom-up matching always available; context assists but cannot
    veto (bear-in-kitchen is the invariant test in every era).
11. Prediction fallback as one argmax over graded frontiers, not an if/else ladder
    (era 3's "five frontiers" ~= era 4's six rungs; near-identical composition).

## What is DIFFERENT (what era 4 changes or adds)

1. NOVELTY RATE: hand-set theta (era 1) -> free tau_min (era 2b) -> no prior at all,
   frozen origin, "learned eta_nov rejected as incoherent" (era 3) -> ESTIMATED decayed
   first-attendance Good-Turing rate p_new (era 4). This directly resolves the theta
   review's concession ("threshold location emergent, but theta hand-set" -- the
   overstated "never hand-set vigilance" claim becomes true). Note: era 3's rejection
   targeted a learned decision GATE on the score line; era 4's learned quantity is a
   PRIOR inside the argmax -- a different construction that escapes that objection.
2. USAGE PRIOR: linear n_k with the count-vs-fit knife-edge left open (era 1; the
   worked example reversed 4.6's numbers on it) -> bounded saturating base rate (era
   2b) -> TEMPERED + FLOORED attendance masses with a bounded prior gap (era 4).
   Closes the open knob: habit strength retained, but bounded so finite evidence always
   suffices, floored so forgotten concepts stay recallable.
3. SPLIT MACHINERY: era 4 adds what no prior era had: frozen-null masking
   (anti-absorption -- scoring against a live-edited incumbent provably stalls the
   trigger), the shadow challenger, flip-time re-arbitration over ALL candidates
   (anti-second-cat churn; prior eras decided provisional-vs-new only), journaled
   invertible retro-reassignment, and the encounter rollup for sub-boundary
   cross-encounter drift.
4. REFERENCE MODEL: era 3's R4 ("the central conceptual result": learned rates for
   ranking, innate flat scale for the novelty line) is substantively PRESERVED in era
   4's two-role background split -- learned presence rates q_f carry the ranking work,
   innate Uniform(range) G0 is the value-novelty reference -- but unified into ONE
   symmetric generative construction (both hypotheses defined over the full type
   inventory, absences charged to both) instead of two decision-specific references.
   Era 4 also completes era 3's absence story: BG's completion rule made score(BG)=0
   include absences; era 4 proves the symmetric charging is what prevents
   occlusion-driven duplicate spawning.
5. SCENE LAYER: new in era 4 (auction/dual-price incremental assignment, count ladders,
   ICM close repair). Prior eras handled multiple instances implicitly.
6. CORRELATED FEATURES: era 1 answered the adjacent problem (richer-concept penalty)
   with geometric-mean normalization + opportunity gates; the independence problem
   itself stayed open in every era. Era 4 answers it directly (background pairwise
   co-presence weights + reification-as-decorrelation) and ABANDONS the geometric mean
   for additive symmetric LLRs with the prepaid absence scalar B_C. Different
   normalization philosophy -- flagged below for adjudication.
7. MONITORS: era 4 formalizes the always-on identity/context/plan monitors as
   e-processes with lifetime validity under saliency-driven optional stopping. Era 3
   invoked the Ville argument for the split trigger; era 4 builds the whole
   commitment-surveillance layer on it.
8. HABIT/GOAL: era 4's intention machinery (anticipated episodic branch, INTENTION
   token, plan monitor, divergence-point vigilance) is new; no prior era addressed
   driving-to-work RECOVERY.
9. STABILITY: era 3 diagnosed the oscillator risk ("a zero-threshold trigger with merge
   repair behind it is structurally an oscillator"); era 4 designs the stabilizers
   (five stability rules, merge test with re-accounting and hysteresis, commit gating)
   and gives the (partial, honest) convergence argument.
10. NEGATIVE RESULTS RESPECTED: era 4 conforms to era 3's proofs -- no normalized P(k)
    over the growing inventory (unnormalized LLRs + argmax only), description length
    never justifies acquisition (acquisition is free at tier 1, certificate-gated at
    tier 2; MDL relegated to a lens), one-shot justified functionally.

## Conflicts requiring author adjudication (surfaced, not decided)

C1. CATEGORICAL/DIRICHLET: rulings #4/#7 dropped categorical value machinery
    altogether; the era-4 spec repeatedly flags Dirichlet/categorical machinery as
    load-bearing (successor distributions, transform channels) and lists it as a
    required extension. Either the ruling stands and era 4 must shoehorn categorical
    into presence edges (its fallback treatment), or the ruling is revisited.
C2. MEMBERSHIP MACHINERY vs RULING #11: ruling #11 removed direct Concept-Context
    presence edges (membership derived via Relationship nodes only). Era 4's context
    count-ladder rungs and "kitchen->bear membership rung" are membership-flavored
    structures on the Context. Era 4's context matching does use relation ValueEdges
    (aligned with #11), but the count/membership rungs need an explicit ruling on
    whether they are a permitted extension or a #11 violation.
C3. NORMALIZATION: era 1 v6/v7 committed to geometric-mean log-likelihood +
    opportunity gates (fixing the richer-concept penalty by averaging); era 4 uses
    additive symmetric LLRs where the penalty is fixed by symmetry + cancellation
    instead. Both are defensible; the paper must present exactly one.
C4. TRANSFORM CONDITIONING: era 3's 70 argued transforms keyed to (Concept, Context)
    IDENTITY block the gym-transfer experiment and must condition on relationship
    VALUES; era 4 keys transforms to (C,K) edges with a context-marginalized fallback
    weighted by context-match likelihood (which, since contexts are relation-defined
    per #11, conditions on relation values indirectly). Whether that indirection
    satisfies the gym-transfer requirement needs an explicit check/ruling.
C5. DISOWN FLOOR: era 3's pending proposal (cap a grossly deviant present-value
    channel's penalty at ln(1-criteriality), routing residuals to mode candidates) is
    absent from era 4, which relies on heavy Student-t tails plus escape-locus edge
    acquisition. The black-swan T10 arithmetic should be re-checked under era 4's
    numbers; if a single deviant channel can still veto a bind, the floor should be
    imported.
C6. VARIANT PARENTAGE: open in the canon (bifurcated variants parentless vs siblings
    under a parent; sits against ruling #5's inheritance). Era 4's bifurcation
    materializes the shadow without specifying a parent link -- still open.
C7. SUPERSEDED DRAFTS: match-section-v2's tau_min approach and the contrast doc's
    "v2 is current" claim are downstream artifacts with no ruling behind them; era 4
    supersedes both. The author should confirm so the stale fork is closed.

## One-line verdict

The current approach is not a departure: it is the fourth iteration of a single design
lineage, keeping the invariant core every era kept, adopting era 3's proven corrections
and negative results, and resolving the three holes every predecessor left open (the
hand-set novelty rate, the count-vs-fit knife-edge, and the absorption/second-cat churn
in splitting) -- at the cost of seven named conflicts with prior rulings/proposals that
the author must adjudicate (C1-C7).
