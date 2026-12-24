# Proposal f1-blind: Population-marginal calibration of the context tier

Author: independent mechanism designer (blind track, no sight of other
proposals). 2026-07-31. ASCII only.

Target defect: OD-3 (audit-mechanism.md Finding 2.1) -- context starvation.
One effective context for four ground-truth situation types, context ARI
0.000, measured incumbent margin +172 nats early / +280 nats late against a
novelty score of -5..-9, and the downstream light-channel prediction
failure.

--------------------------------------------------------------------------
## 0. One-sentence principle

At every tier, the reserved novelty hypothesis's predictive -- and
therefore the base measure every candidate is scored against -- must be
the sculpted population marginal over that tier's ALREADY-EXPLAINED parts,
so a candidate earns credit only for evidence that discriminates it from a
typical novel member of its own tier; at the context tier this deflates
world-invariant relation structure to exactly zero and adds scene-pooled
channel edges so regime variables are visible at the tier that owns them,
letting bounded per-channel mismatches decide the same argmax that exists
today.

--------------------------------------------------------------------------
## 1. Independent diagnosis (why the argmax can never birth a context)

I re-derive the defect from the evidence rather than accept the audit's
framing wholesale, because the framing determines the fix.

The context argmax (spec 4.1) is

  S(K)    = prior + transition + sum w_count + sum_measurements w_rel
  S(nu_K) = log p_new|prev + valence

and the measured decomposition (tmp_audit_ctxterms.py, 3000-tick GC run)
is: relations +172.4 -> +280.0 nats, everything else order 1, novelty
-5.2 -> -8.6. Two structurally independent gaps produce this:

GAP A (expressiveness): the context score contains memberships and
relations only. GridCreatures' situation types differ in ambient light
(0.80 day vs 0.20 night, sigma_f = 0.02 -- a 30-sigma separation) and
noise level, and those values appear only on concept feature edges. There
is NO term in S(K) that could distinguish day from night even in
principle. The gym exposes light as a per-token channel whose true value
is the same scene-wide field on every attended token; the concept tier
absorbs it into per-kind edges that widen to cover both regimes, i.e. the
discriminating evidence is destroyed by being attributed to the wrong
tier.

GAP B (calibration): each of the ~30 pair-relation measurements per
snapshot scores

  w_rel = log[ w_e * (crit_e/q_r) * (St_e(x)/P0_r(x)) + (1-w_e) ]

with P0_r = Uniform(R_r), the innate never-sculpted value base measure
(constants ledger: "G0_f = Uniform(R_f), never sculpted"). But the
creatures stand at the same lattice distances in EVERY situation type.
The incumbent is being paid +1.7..+5 nats per measurement (audit's
measured range for log St/P0, plus ~+1 for crit/q_r) for structure that
is context-INVARIANT: it discriminates "this situation type" from "a
uniform-random smear of relation values", not from any other situation
type that could exist in this world. Summed over ~30 measurements this
manufactures the +250-nat wall out of evidence with zero discriminating
content.

Why each gap alone is unfixable on the measured numbers:

- Fixing A alone (add context-level light terms, keep Uniform base):
  a night snapshot under the day incumbent costs at most the present-gain
  floor log(1-w_e) per reading -- -2.3 nats at w_e = 0.9, -4.6 at the
  saturated 0.99 -- times ~5 attended tokens = -11.5 to -23 nats. Against
  a +250..+280 wall the incumbent still wins by >230 nats. Dead end.
- Fixing B alone (calibrate the base, add no scene terms): the wall
  deflates, S(K_inc) falls to roughly its prior (~ -0.7), which still
  beats log p_new|prev (~ -6.5). Nothing ever discriminates day from
  night, so nothing is ever born. Dead end.
- Monitor-side fixes alone: firing re-runs the same argmax; the argmax is
  the broken object. Dead end (as the audit already established).

So the mechanism must do BOTH: give the context tier eyes on regime
channels (A) and stop paying the incumbent for world-invariants (B).
The audit's counterfactual menu ("comparative/context-relative
acquisition, context features, or split-driven refinement") lists A-type
and sequential fixes; the load-bearing move here is B, which none of the
runs' instrumentation isolates because it hides inside the DENOMINATOR of
every relation term.

Why B is a principled derivation and not a counterweight: the spec's own
novelty-likelihood identity says "a fresh structure explains its trigger
exactly at background rates, so every likelihood term cancels against the
background" [D]. The cancellation is exact only if the novelty
hypothesis's predictive for the evidence IS the background measure the
incumbent's terms are divided by. Ask what the reserved context-novelty
hypothesis actually is: "an as-yet-unmodeled SITUATION TYPE composed of
already-modeled parts". Its honest predictive for a fuzzit-fuzzit
distance is not Uniform(0, 33): a new situation type does not make
creatures stop standing at lattice distances. By exchangeability over
situations, the predictive of "a typical novel situation" for any
measurement of already-modeled parts is the POPULATION MARGINAL of that
measurement over all snapshots. The concept tier is different in kind:
there the token's parts (feature values) are NOT already explained by any
lower tier -- concepts are the first structure that explains values at
all -- which is exactly why the ledger's adjudication "sculpting G0
double-counts existing structure inside the novelty hypothesis" is
correct AT THAT TIER. At the context tier the parts arrive pre-explained
(matched concepts, sculpted relation populations), and the CURRENT
construction is the one that double-counts: it credits the incumbent
context, every snapshot, forever, for structure the concept tier and the
world's physics already own. Note the spec already population-calibrates
every PRESENCE denominator at both tiers (q_f, q_C, q_dup ladders, all
sculpted); the innate-Uniform VALUE denominator at the context tier is
the single uncalibrated ratio left, and it is precisely where the
measured wall lives.

--------------------------------------------------------------------------
## 2. The mechanism

Two coupled changes, both pure structure + sculpted state, no new
constants of any kind.

### 2.1 Change B: sculpted context-tier background marginals

Extend the Background node (the same object that owns q_f, q_C, q_dup)
with context-tier VALUE marginals, sculpted on every snapshot regardless
of which context wins:

- For every pooled relation key r = (C_a, C_b, rtype) (same canonical key
  as spec 4.3 pooling): one background NG summary NG_B(r) and one
  presence Beta giving q_key(r) = the rate at which key r is measured in
  any snapshot. Born exactly per the birth table (declared novelty value
  prior + first datum -> (x, 1, 1, sigma_r^2)); updated with the verbatim
  tex NG update once per measurement, AFTER the snapshot's argmax commits
  (prequential order: score first, sculpt second); decayed by the
  existing 8.2 machinery on the snapshot clock, beta floor enforced.
- For every feature channel f: one background scene NG summary NG_B(f)
  over ALL readings of f across attended tokens in the snapshot (the
  scene marginal), same birth/update/decay/floor.

Scoring substitution (the only equation change): in every context-tier
present gain, replace the innate base density P0 by the background
predictive B, prequentially (the state B held before this snapshot):

  w_rel(x; e, r) = log[ w_e * (crit_e / q_key(r)) * (St_e(x) / B_r(x))
                        + (1 - w_e) ]

with B_r(x) = Student-t predictive of NG_B(r); before NG_B(r)'s first
datum, B_r = P0_r (the uniform limit of the declared novelty prior), so
cold start is unchanged. Absent terms use q_key(r) in place of q_r. The
novelty score is untouched: S(nu_K) = log p_new|prev + valence, and the
novelty-likelihood identity is now EXACT rather than conventional -- the
novelty hypothesis's predictive for each measurement is by definition the
population marginal, which is the denominator, so every likelihood term
cancels identically.

Deflation consequence, derived not tuned: for a context-invariant key
(measured in every snapshot, values from the same world distribution),
the incumbent's pooled edge and the background NG see the SAME data
stream, so their posteriors converge to each other: St_e/B_r -> 1 and
crit_e/q_key -> 1 (both are the same recurrence rate, both capped by the
same decay ceiling). Then

  w_rel -> log[ w_e * 1 * 1 + (1 - w_e) ] = log 1 = 0   (exactly).

The wall does not shrink because of a counterweight; it vanishes because
non-discriminating evidence scores zero by construction. Keys that ARE
context-specific (marbles-in-hand distances vs marbles-scattered; the
kitchen's stove-fridge geometry) keep a tight conditional St_e against a
broad marginal B_r and retain their full positive discrimination.

### 2.2 Change A: scene-pooled channel edges on contexts

Extend the context's edge set with SCENE CHANNEL ValueEdges: for channel
f, one pooled ValueEdge over all readings of f across attended tokens in
a snapshot of K. Justification is the same exchangeability argument that
ruling 4.3 already uses for pooled relations, one step further: within a
snapshot, the readings of one channel across tokens are exchangeable AT
THE SCENE LEVEL (the kind-specific value structure is already owned by
concept edges; what remains at scene level is the marginal distribution
of readings, and regime variables are exactly the channels whose scene
marginal shifts by situation). Formally these are the unary (single
endpoint) degenerate case of the relation machinery the tex's Context
section already aggregates, with the Context ~> Significance ValueEdge as
the existing precedent for a context-level NG over a snapshot-cadence
scalar. No concept-context membership edge is created or implied: the
edge mentions a channel type, never a concept (rulings intact).

Scoring: identical form, against the scene marginal:

  w_scene(x; e, f) = log[ w_e * (crit_e / q_scene(f)) * (St_e(x) / B_f(x))
                          + (1 - w_e) ]

summed over the snapshot's readings of f, with q_scene(f) = background
rate at which channel f appears in a snapshot at all (for light, ~1, so
the presence ratio contributes ~0 and only the value ratio
discriminates -- as it should).

  S(K) = prior + transition + sum w_count
       + sum_measurements w_rel        (now B-calibrated)
       + sum_readings   w_scene        (new term, B-calibrated)

Acquisition: birth-table row 6 (Context) gains one line -- scene channel
ValueEdges datum-seeded from the founding snapshot's readings (k readings
= k verbatim NG updates from the declared novelty value prior, so "the
acquired structure IS the winning hypothesis's posterior" stays exact
algebra). On later matched snapshots, a channel with readings but no
scene edge is acquired via the existing EDGE rung of the 5.1 ladder
(liberal, one-shot, influence bounded by w_e -- the spec's own argument
for why this is safe). Channels that turn out non-discriminating are not
a problem: their terms sit at ~0 and their provenance w_e decays below
1/2 by the existing confirmation machinery, deactivating them.

### 2.3 What does NOT change

- The COMPARISON principle: acquisition is still exactly "nu_K wins the
  same argmax"; nu_K is still the reserved hypothesis whose structure is
  what one-shot acquisition would create; no threshold test anywhere.
- Concept-tier matching: completely untouched. The concept-tier value
  base measure stays innate Uniform per the existing adjudication (and
  Section 1 gives the reason the tiers differ).
- Contexts re-match as themselves (ruling #10): unchanged -- K_act is
  still an ordinary candidate in the same argmax.
- Contexts aggregate relationships; membership derived (ruling #11):
  unchanged; the new edges are channel-typed, not concept-typed.
- The context identity monitor (4.2): no redesign. Its evidence
  increments, computed by the caller from the same scoring terms, now
  move when regimes shift, tenures end, per-tenure dedup resets, and
  alpha_s0-per-tenure becomes meaningful. The argmax fix revives the
  monitor as a corollary.
- Constants ledger: zero new constants. New entries are two [D] items:
  "context-tier base measure = sculpted population marginal (forced by
  the novelty-predictive identity at a tier whose parts are
  pre-explained)" and "scene pooling by within-snapshot exchangeability
  (the 4.3 argument, unary case)".

--------------------------------------------------------------------------
## 3. Worked example on the measured numbers: day-vs-night birth

Operating point = the audited GC run: ~14-16 pooled relation keys, ~30
measurements/snapshot, per-term value ratio log St/P0 = +1.7..+5 and
presence ratio ~+1 (total +5..9/term); prior -0.69, transition ~0.0,
count ladders +0.8; S(nu_K) = -5.2 early, -8.6 late; ~5 attended tokens;
light: day 0.80, night 0.20, ramps 12 ticks at 0.05/tick, sigma_f = 0.02,
R_f = 1.0.

Phase 0 (background maturation, first ~100 ticks, all day): NG_B for
every lattice-relation key converges onto the same posterior as the
incumbent's pooled edges (same data). NG_B(light) sees day readings:
B_light initially tight around 0.80.

Phase 1, day snapshot, incumbent K_1 (born at tick ~1):
- Relation terms: St_e/B_r ~ 1, crit/q_key ~ 1 -> each term ~ 0. The
  audited +172..+280 collapses to a finite-sample residual of order +-1
  nat TOTAL. (Sanity: even at the ceiling-violating saturated crits of
  the presence-decay bug, crit and q_key saturate together, so the
  residual stays order log(0.996/0.99) per term -- the deflation is
  robust to that bug, unlike the wall.)
- Scene light term: K_1's light edge sculpted on day snapshots: mu ~
  0.80, predictive scale floored at ~sigma_f*sqrt((kappa+1)/kappa) ~
  0.028 -> peak density ~ 0.399/0.028 ~ 14. B_light(0.80) ~ 14 too at
  this phase (background has only seen day) -> ratio ~ 1 -> ~0. Fine:
  while only one regime has ever been observed, day-ness is
  non-discriminating and scores nothing. S(K_1) ~ prior + ladders ~ +0.1,
  still > S(nu_K) = -5.2: incumbent retained, NO spurious birth.

Phase 2, first dusk (ticks 100-112, light 0.80 -> 0.20 at 2.5 sigma per
tick): at light ~ 0.72 (4 sigma from mu, ~3.7 predictive scales), K_1's
per-reading scene gain: St(0.72)/B(0.72): numerator ~ 14 * exp(-0.5 *
(0.08/0.028)^2) ~ 14 * e^{-4.1} ~ 0.24 (t tails make it slightly
fatter; Gaussian bound suffices), B still tight-day so B(0.72) is ALSO
small -- careful: early on, background and incumbent agree, ratio ~ 1,
term ~ 0, K_1 held by prior. This is correct: the very first ramp is
genuinely novel to background and incumbent alike, so the FIRST
discrimination event comes from the background updating: after the ramp
ticks sculpt NG_B(light) (5 readings/tick over 12 ticks across the value
range, then 36 night ticks at 0.20), B_light widens toward the
all-situation marginal: by the first full period NG_B(light) has ~500
readings spanning [0.18, 0.82] -> predictive location ~ 0.55, scale ~
0.30, B(x) ~ 1.0-1.3 across the range (near-uniform over the occupied
band).

Phase 3, second night onset (tick ~250): night reading x = 0.20 under
K_1 (mu 0.80, scale 0.028; 21 predictive scales away): St_e(0.20) ~
e^{-large} -> the present gain floors at log(1 - w_e). With w_e = pi ~
0.9: -2.30 per reading; 5 readings: -11.5. (At the run's saturated w_e =
0.99: -4.6 each, -23.) Full score:

  S(K_1) = prior (-0.7) + transition (~0) + ladders (+0.8)
         + relations (~0, deflated) + scene light (-11.5)
         ~ -11.4        [saturated case: ~ -22.9]
  S(nu_K) = log p_new|prev + valence ~ -6.5

  argmax: nu_K WINS by ~5 nats [~16 saturated]. K_2 is born one-shot:
  scene light edge = NG after 5 verbatim updates on ~0.20 (mu ~ 0.20,
  kappa 5, tight), relation edges datum-seeded (they will deflate to ~0
  against B forever -- harmless ballast), count rungs founded, episodic +
  action edge from K_1.

Phase 4, subsequent night ticks: K_2 scores its 5 light readings at
St(0.20)/B(0.20) ~ 14/1.2 -> ~+2.2 each after w_e and crit/q factors
(birth w_e = 1/2 gives log[0.5*14/1.2*0.67 + 0.5] ~ +1.6 each) -> +8..11
total; K_1 sits at -11; nu at -6.5. K_2 re-matches AS ITSELF (ruling
#10), sculpts, provenance rises. A stable second context exists. Context
ARI leaves 0. Transforms key to (C, K_2); the light channel's
context-conditional dynamics become predictable, closing the GC s4
prediction failure.

Phase 5, ramps: dusk values 0.3-0.7 are >3 predictive scales from BOTH
K_1 and K_2 once those are mature, while B covers the band -> both floor,
nu_K wins once mid-ramp -> a twilight context is born; young NG (small
kappa) tracks the ramp fast and its beta accumulates the ramp's spread,
widening its conditional to cover [0.2, 0.8] transitional values, so the
ramp settles into 1-2 twilight contexts rather than one per tick (see
failure mode F4 for the honest residual). Dawn revisits the same values;
the transition term (day-after vs night-after) is what distinguishes
dawn from dusk if the evidence ever warrants it; a merged "twilight" is
an acceptable 3-context tiling of the 4 ground-truth types (purity high,
ARI >> 0).

--------------------------------------------------------------------------
## 4. Non-explosion argument (one true situation type)

In a world with one situation type, EVERY channel's and key's scene
marginal equals the incumbent's conditional (same data stream), so all
value ratios -> 1 and all presence ratios -> 1: every evidence term is
exactly 0 and S(K_inc) = prior + transition ~ -0.7 + small. The novelty
side is log p_new|prev with p_new = (N1~+1)/(n~+2) DECLINING as snapshots
accumulate without acquisitions (the existing Good-Turing ledger): -5
early, monotonically toward -log(n~). Incumbent wins every snapshot by
5+ nats on the prior alone. A spurious birth requires the summed floored
scene terms to push S(K_inc) below log p_new: at w_e ~ 0.9 that needs
simultaneous >=3-sigma outliers on ~3+ of 5 readings of some channel in
one snapshot (per-reading tail ~ 3e-3, joint ~ 1e-8 per snapshot), and
the bar drops further as p_new decays. Explosion additionally requires
the junk context to keep WINNING later snapshots, but its conditional
equals the marginal (it was born from marginal-typical values plus
noise), so its evidence terms are ~0 and it loses to the incumbent's
larger prior a~; it then decays to the plasticity floor. Creation is
self-terminating for the general case by a covering argument: a birth
requires some channel's readings to sit where every existing context's
conditional AND assigns floored gain, i.e. outside the current tiling of
the occupied scene-marginal support at the resolution of the sculpted
conditional scales (never below the sigma_f floor, and widened by decay
toward within-situation spread); once the occupied support is tiled,
nu_K never wins again. The number of contexts is bounded by the world's
actual number of separated regimes, not by any constant of ours.

ObjectWorld regression: OW context births were driven by empty incumbent
scores plus priors (no shared pooled keys); deflation changes ~0-valued
terms to ~0-valued terms, so OW behavior is preserved. The
kitchen-vs-street and marbles anchors: membership/count-ladder
discrimination (q_C, q_dup) is untouched, and context-specific relation
VALUES (hand-with-marbles distances) keep tight-conditional vs
broad-marginal positive terms. The bear-in-kitchen open-world semantics
are untouched (unexplained extras still free).

--------------------------------------------------------------------------
## 5. New failure modes and how to detect them

F1. Early-credit / birth-order artifacts. While backgrounds are immature
    (first ~n_max snapshots), invariant structure still discriminates
    (B has not yet absorbed it), so early births can encode invariants;
    their evidence later deflates to ~0 and they persist on priors only.
    With NO context merge machinery (spec Sec 13 open item), they linger
    as clutter. Detect: per-term S(K) decomposition logs (the
    tmp_audit_ctxterms.py probe, kept permanently); flag contexts whose
    mean evidence-per-term trends to 0; census of low-a~ contexts;
    context_creation_rate must fall by the first few periods.
F2. Dominant-regime prior-dependence. If one situation type fills ~95%
    of snapshots, B converges toward ITS conditional and the dominant
    context's own evidence deflates toward 0 -- information-theoretically
    correct (the default regime is uninformative) but it means the
    dominant context is held mainly by its prior; combined with decay, a
    burst of outlier readings can flip single snapshots to nu. Detect:
    track the dominant context's argmax margin over time; sporadic
    births inside a stationary regime.
F3. Unimodal-marginal misfit. NG_B is unimodal; a strongly bimodal
    population marginal (day/night light) yields an over-wide B whose
    density at the modes is below the true marginal, over-paying EVERY
    matching context ~log(scale_B/scale_K) per reading at its own mode
    (mild wall rebuild, bounded by the log scale ratio, ~+2-3 nats per
    reading here -- this is what pays the correct contexts, but it also
    slightly over-pays; it cannot recreate a 250-nat wall because it is
    per-CHANNEL, not per-measurement-pair). Detect: compare per-channel
    within-context vs across-context spreads; terms that stay large for
    channels whose two spreads are equal indicate misfit.
F4. Ramp fragmentation. Fast transitional regimes (2.5 sigma/tick) may
    birth 2-3 short-tenure contexts per ramp before young scales widen;
    without context merge they accumulate slowly. Detect: census of
    contexts matched only on transition ticks (short tenures, high
    transition-term share); their count must plateau within a few
    periods. Mitigation if needed is the missing context-merge machinery
    (already an acknowledged open item, made more load-bearing here --
    flag to the author).
F5. Slow-drift regimes tracked, not split. A regime variable drifting
    slower than ~sigma per n_max snapshots is absorbed by mu-tracking
    (kappa capped by decay) in both B and the incumbent; seasonal
    regimes never separate. Detect: CUSUM-style probe on journaled mu
    updates of scene edges (sustained one-signed increments).
F6. Tier blame competition. A regime channel might be claimed at the
    concept tier first (fuzzit-day/fuzzit-night bifurcation via the
    rollup) before the context tier separates. The spec's same-tick
    discipline (6.3: context monitor processed FIRST) plus the new scene
    terms should route correlated cross-token residuals to the context;
    verify: any concept bifurcation whose halves differ only on channels
    that are near-identical across tokens within snapshots is misrouted
    blame. Detect from bifurcation records + within-snapshot
    cross-token variance of the separating channels.
F7. Prequential-order bugs (implementation hazard, not theory): scoring
    must read B's pre-snapshot state; sculpting B before the argmax
    silently deflates the founding discrimination (novelty could never
    win on a first-of-kind snapshot). Guard with a self-test: a
    scripted two-regime toy where birth must occur at the documented
    tick.

--------------------------------------------------------------------------
## 6. Implementation sketch (against tmp/gym-experiment/src/)

Estimated ~200 lines, 1-2 days, concept tier untouched.

1. background.py (class Background):
   - Add self._scene_ng: dict[str, NGSummary] (per channel) and
     self._rel_ng: dict[tuple[int,int,str], NGSummary] plus
     self._rel_presence: dict[key, BetaCount] (q_key).
   - New: log_B_scene(ftype, x), log_B_rel(key, x): NG predictive logpdf
     via edges.NGSummary.logpdf, falling back to log_p0(ftype) before
     first datum; q_key(key) with Beta(1,1) smoothing.
   - New: sculpt_scene(readings: dict[str, list[float]], pooled:
     dict[key, list[float]]) -- verbatim NG updates + presence tallies +
     beta floor; called by learner.py at snapshot close AFTER the
     context argmax and acquisition commit (prequential order, F7).
     Decay on the existing snapshot clock next to sculpt_snapshot();
     merge.py alias re-keying hook for concept-id keys.
2. graph.py (ContextNode): add scene_edges: dict[str, ValueEdge].
3. contexts.py (ContextMatcher):
   - _relation_terms: replace bg.log_p0(rtype) / bg.q_f(rtype) with
     per-measurement bg.log_B_rel(key, x) / bg.q_key(key). present_gain
     already takes lp0 per call site; pass the per-x background logpdf
     (change present_gain's lp0 argument to the per-datum value --
     edges.py:198 signature already permits this since lp0 is only used
     inside the ratio).
   - New _scene_terms(context, token_readings): pool readings per
     channel, score active scene_edges with the same present_gain
     against log_B_scene; expected-but-absent channel (edge active,
     channel unread this snapshot) takes absent_term with q_scene.
   - argmax_context: add scene term; thread token feature readings in
     (learner.py already holds the verdicts' tokens).
4. acquisition.py: context birth -- seed scene_edges with k verbatim
   updates from NGSummary.novelty_prior (one per reading); EDGE-rung
   branch for missing scene edges on matched snapshots (mirrors the
   existing missing-relation-edge branch).
5. monitors.py / ContextMonitor: no change; the caller's evidence
   increments now use the calibrated terms, so tenure-ending firings
   happen for free.
6. analysis.py: log per-term decomposition of S(K) (prior / transition /
   count / relations / scene) per window -- the standing probe for F1,
   F2, F3.
7. Regression: re-run GC 20k x 3 seeds + OW 20k; assert concept-tier
   metrics byte-identical (concept scoring untouched), context count
   3-5, context ARI >> 0, light prediction closes; one-situation ablation
   (constant light) asserts context count stays 1.

--------------------------------------------------------------------------
## 7. Author-ruling flags (required before adoption)

R-a. Context-tier base measure = sculpted population marginal. This
     scopes -- does not overturn -- the existing adjudication "G0 never
     sculpted": that ruling's double-counting rationale is tier-specific
     (Section 1), and the concept tier keeps innate Uniform. Needs an
     explicit ruling because it amends a ledger [D] entry's scope.
R-b. Scene-pooled channel ValueEdges on contexts (unary case of 4.3
     pooling; Significance edge as precedent). Needs a ruling exactly as
     4.3's pooled relations already do.
R-c. Acknowledgement that context merge (Sec 13 open item) becomes more
     load-bearing (F1, F4 cleanup path).
