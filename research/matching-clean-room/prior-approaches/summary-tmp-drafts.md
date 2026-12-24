# Prior Approach Review: tmp Root-Level Matching Drafts

Source: tmp/matching-math-original-verbatim.md, matching-math-four-types.md,
matching-math-relation-based.md, matching-section-outline.md,
matching-section-example.md, match-section-v2.md, matching_worked_example.py,
conversations/matching-design-conversation4.md. Reviewed 2026-07-29. ASCII only.

## 1. Core approach and math (pre-v2 drafts)

Matching as deterministic MAP assignment under a CRP-style posterior, likelihoods
built entirely from the paper's probabilistic-edge machinery.

Per-edge likelihood atom (Student-t predictive, df=2alpha,
scale^2=beta(kappa+1)/(kappa*alpha)):

    ell_e = p_e * St(x_f;...)   observed value edge
    ell_e = p_e                 observed presence-only edge
    ell_e = 1 - p_e             expected-but-absent (occlusion)

Concept fit naive-Bayes: L_k^F = prod ell_e (in logs). Concept posterior = CRP
competition with a reserved novelty row:

    P(k|O,c) = n_k * ctx_{k|c} * L_k^F / (sum_j n_j * ctx_{j|c} * L_j^F + theta * L_*^F)

L_*^F = born-vague seed centered on the observation ("never impressed, never
shocked") = fixed floor. Decision: argmax; if the theta-term wins, hand to
Acquisition. Vigilance emergent (Bayes-factor model comparison), no tuned threshold;
density-vs-density is the only unit-invariant acquire criterion. Match confidence =
winner's posterior mass, reported but never thresholded.

Context matching mirrors it: L_c = prod over measurable relations of p_r * St(d_r;...)
x prod over unmeasurable relations of (1-p_r); P(c|S) = n_c*L_c /
(sum n_c'*L_c' + theta_ctx * L_*^ctx). Context factor ctx_{k|c} three cases:
(i) geometry measurable -> product of p_r * St(d(x_O,x_partner);...);
(ii) expected but nothing measurable -> noisy-OR 1 - prod(1-p_r);
(iii) no relations involving k -> context-indexed novelty reserve
rho_c = theta/(n_c+theta), softened to exactly 1 (neutral) in later drafts.
Free-energy reading: every type is argmin of F_k = -(log n_k + sum log ell_e).
Only real constant: theta (defended as a per-agent trait dial via Anderson coupling
probability / Gershman-Sanborn latent-cause literature).

## 2. Evolution across the files

- matching-math-original-verbatim.md: four match types -- concept-by-features,
  concept-by-context via direct pi_{k|c} = a_ck/(a_ck+b_ck) presence edge, context
  recognition (membership + relation products), prediction-to-outcome over Transform
  value edges.
- matching-math-four-types.md: LaTeX of same + scope decision (author 2026-07-24):
  Matching section covers only concept matching and context recognition; type 4
  deferred to Prediction. Types 1+2 merged (pi_{k|c} absorbed as prior reweighting).
- matching-math-relation-based.md (post ruling #11): pi_{k|c} removed; replaced by the
  three-case ctx_{k|c}; L_c membership product replaced by pure relation product
  (missing participant priced via 1-p_r of its now-unmeasurable relations). Staged
  algorithm introduced (agreed 2026-07-24).
- matching-section-outline.md: full section plan post-rulings #10/#11: placement,
  symbol table, merged posterior, inference stance (deterministic MAP; "CRP-style
  prior" the honest phrase; Anderson 1991 / Kulis & Jordan 2012 as MAP precedent;
  Neal 2000 rejected on bounded-operation grounds), staged algorithm, behavior table,
  cleanup checklist.
- matching-section-example.md: polished paper prose of the same.
- match-section-v2.md (2026-07-25): DELIBERATE BREAK -- "surprise-driven, no CRP."
  Keeps s_k = pi_k * ctx_{k|c} * L_k but demotes pi_k to a bounded saturating base
  rate. Match-vs-acquire = absolute unit-free typicality: per-edge
  tau_e = St(x_f)/St(mu_e) = [1 + t_e^2/nu_e]^{-(nu_e+1)/2} (self-calibrating: young
  edges tolerant, mature strict); T_k* = geometric mean of tau_e; acquire iff
  T_k* < tau_min(c) -- a single interpretable threshold (predictive-interval level),
  modulated only by valence. Explicitly repudiates CRP: "No category-count prior,
  concentration parameter, or reserved-mass term appears anywhere." So the drafts
  contain TWO mutually exclusive novelty mechanisms: emergent-vigilance CRP (no free
  threshold, but theta) vs typicality threshold (no theta, but tau_min admitted free).

## 3. Cross-cutting handling

- Occlusion: uniformly the 1-p term; never disqualifies; same at context level.
- Context: tilts, rescues, breaks ties, localizes novelty -- never vetoes feature
  evidence (bear test). Anchor rule: context matching never runs before one bottom-up
  feature-anchored resolution. Ruling #10: matching re-activates the same Context
  node; kinds form above by abstraction.
- Prediction linkage (deferred but specified): same machinery over Transform value
  edges; -log St approximates half the precision-weighted prediction error; two
  confidences (match vs prediction) distinct. v2 adds a pooling asymmetry: recognition
  pools by geometric mean (black swan does not spawn -- appearance is not identity);
  prediction forks on the single most-violated forecast (cat-not-dog spawns one-shot
  -- behavior is identity); recognition-by-prediction coasting with change-blindness
  as a falsifiable signature.
- Multiple instances: implicit only.
- Scalability: bounded-operation axiom -- inverted feature index, rarest-channel
  posting intersection, two-hop context retrieval, staged algorithm (Stage C
  context-scoped, Stage B broad; Stage-C novelty escalates, Stage-B novelty acquires;
  exactly two rungs, structurally terminating), saliency caps participants ~5-10.
  Stated cost of Stage C: context-consistent misperception (red ball as tomato),
  presented as a falsifiable prediction, repaired by prediction violations.

## 4. The worked example (matching_worked_example.py)

Computes the pre-v2 CRP math: marble n=40 / ball n=200 / grape n=15, four value
channels + one presence channel, theta=2, born-vague baseline. Conclusion: with
faithful edge-level fits, marble's fit advantage (hundreds-fold, driven by tight size
and hardness edges) dwarfs ball's 5x count advantage -- "faithful edges make FIT win,"
diverging from the state doc's stipulated numbers where count made ball win. This is
the numeric knife-edge behind the open count-vs-fit knob.

## 5. conversations/matching-design-conversation4.md distinct positions (2026-07-27..29 transcript)

(a) Reframe: matching optimizes speed + bold commitment; correctness lives in the
predict-verify-repair loop (commit-and-repair spine; runner-up links; proposed ruling
text included). (b) One scoring question everywhere, scored relative to a learned
background model BG whose base rates replace all thresholds -- refined: base rates
should live on Feature nodes. (c) Prediction resolution as the acquisition oracle
(argmax verdict over {as-predicted, persistence, alternative transform, rebind,
background} names which structure to acquire). (d) Disown floor capping a deviant
channel's veto at ln(1-criteriality) (else a black swan can never bind SWAN, ~-57
nats). (e) Measured: diagnosticity (learned base rates) load-bearing under occlusion
(20.7% vs 5.3% accuracy); discriminative-ranking and generative-novelty jobs want
OPPOSITE references (learned vs flat innate) and must be split; earlier split trigger
unsound (fix: log(n)-nat threshold, valence moved onto it); feature side invalid
(Fido becomes his own species); one-shot needs functional justification; NEGATIVE
RESULT: normalized probability over an emergent growing concept inventory is provably
impossible in general.

## 6. Distinctive commitments and open problems

Committed: read-only MATCH routing to Sculpt/Acquire; Student-t atom; occlusion as
1-p; relation-mediated contexts (#11); context tilts never vetoes; bounded operations;
no Dirichlet/categorical; theta never written alpha. Open: count-vs-fit; naive-Bayes
independence; rich-structure penalty (mean log-likelihood remedy); marginal-likelihood
approximation; Stage-C false accepts; and the largest unresolved fork --
CRP-with-emergent-vigilance vs v2 typicality-threshold -- which the matching-design
effort superseded with a third (background-relative) framing.
