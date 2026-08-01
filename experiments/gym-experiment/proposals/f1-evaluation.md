# F1 Adversarial Evaluation: four context-acquisition proposals (OD-3 / A-2)

Evaluator: adversarial, independent. 2026-07-31. ASCII only.
Inputs: mission-brief.md, registry.md, audits/audit-mechanism.md (OD-3 =
Finding 2.1), architecture-spec.md Sections 4/6/11, all four proposals in
full, src/ (contexts.py, monitors.py, journal.py, gyms/gridcreatures.py),
research/author-rulings.md (rulings #10, #11, #12).

Ground-truth facts used to check every worked example (verified against
gyms/gridcreatures.py source, not the proposals' claims): light = 0.80 for
100 ticks (day), linear ramp 0.80 -> 0.20 over 12 ticks at -0.05/tick
(dusk), 0.20 for 36 ticks (night), ramp back over 12 ticks (dawn);
sigma_light = 0.02, range 1.0 (30-sigma day/night separation, 2.5 sigma
per ramp tick); light is stamped per-token (5 attended tokens share one
field); there is NO separate ambient-noise channel (night raises hue
occlusion/noise only). Measured defect magnitudes (audit 2.1): S(K_inc)
= +172 -> +280 nats, 100 percent relation-value sum; S(nu_K) = -5..-9;
context monitor wealth frozen at -0.36; OW contexts spawn iff membership
overlap ~ 0.

==========================================================================
## 1. FAMILY GROUPING (by mathematical idea, not wording)
==========================================================================

Despite four different registry-line wordings, there are exactly TWO
mathematical families:

FAMILY A -- Sequential prequential-residual comparison (Section 6 ported
to the context tier). Members: f1-reference, f1-novelty-side,
f1-evidence-scope. All three make the identical central move: keep the
4.1 snapshot argmax as the assignment instrument and the zero-overlap
birth arm; move refinement-type birth to an anytime-valid e-process whose
NULL is the incumbent context FROZEN at chain start and whose challenger
mixture contains a PREQUENTIAL novelty hypothesis grown from the tenure's
own record; because both sides predict the same stream, shared evidence
contributes only a bounded mixture tax per event (log[(e^r + rest)/Z] - r
~ -log Z for r large, REGARDLESS of r) while discriminating events
accumulate; firing triggers 6.3 flip-time re-arbitration
(RETAIN/REASSIGN/BIFURCATE) and birth = the shadow winning that argmax.
Three blind designers converged on this construction independently --
that convergence is itself evidence the construction is the natural one
the spec already implies ("same machinery one level up", 5.2's "bifurcated
concepts are born differently: they are the materialized SHADOW", verified
at spec line 1037).

Within-family variants (real but not family-splitting):
  - Evidence stream: f1-reference = (C,K)-keyed transform outcomes +
    relations + counts, NO new edge species; f1-novelty-side and
    f1-evidence-scope add scene-channel ValueEdges (value and, in
    novelty-side, delta) so the context tier can see regime channels.
  - Chain unit / alpha spending: f1-reference = CUSUM restart at every
    zero crossing (weakest accounting, worst case one chain/snapshot);
    f1-novelty-side = per tenure (tenures now actually end);
    f1-evidence-scope = tenure intersect episode (cleanest bound).
  - Dedup: reference = per-snapshot outcome events; the other two =
    (kind, key, value-bucket) re-arm.
  - f1-evidence-scope alone ports the 6.5 rollup (cross-chain
    accumulation) and states pre-commit spending explicitly.

FAMILY B -- Population-marginal recalibration of the static argmax.
Member: f1-blind. Different mathematics: keep birth at snapshot
granularity, but replace the innate-Uniform value base measure in every
context-tier ratio with a sculpted prequential population marginal
(background NG per pooled key and per scene channel), so that
context-invariant evidence scores exactly 0 (St_e/B -> 1, crit/q_key ->
1) and the +250-nat wall never exists; add scene-pooled edges so a
regime snapshot can floor the incumbent below log p_new and let nu_K win
the EXISTING argmax.

The two families are orthogonal and in principle composable, but must
not be co-deployed in one rerun (iteration discipline: one mechanism per
verdict).

==========================================================================
## 2. PER-PROPOSAL ADVERSARIAL FINDINGS
==========================================================================

### 2.1 f1-reference (Residual-Stream Context Bifurcation)

(1) MATH. The central cancellation identity is correct and verified:
shared-structure events with r_sh ~ r_null = r contribute
log[(1+e^{-r})/Z_mix]-ish bounded taxes, so the measured +250 enters the
detector as ~-0.4/snapshot, not +250. The ramp arithmetic (r_S3 = +2.27,
inc ~ +1.5/snapshot after correlation collapse, fire at ramp tick ~5)
recomputes correctly. ERRORS FOUND: gym facts wrong (claims light 1.0/0.1,
ramp ~20 ticks at -0.045; truth 0.80/0.20, 12 ticks at -0.05) --
immaterial to the conclusion; the "night noise 0.03 vs frozen 0.014"
claim is invented (gym light noise is 0.02 flat; night differs
behaviorally, not in light noise); the diffusion estimate (1.6e-2 per
chain) EXCEEDS its own formal Ville bound (1e-3) -- sloppy heuristic,
the e-process bound governs, but it shows the numbers were not checked
against each other.

(2) SMUGGLED CONSTANTS. Restart-at-zero is defensibly [D] ("zero is a
monitor's starting wealth"). The real near-smuggle is the S3 reseed
hypothesis: one-shot context acquisition (spec 4.1 fresh-context list)
does NOT seed transforms, so "the structure acquisition would have
created at t-1" quietly includes transform predictives it would not
create -- S3 is functionally a one-lag persistence (AR(1)) challenger
under the novelty hypothesis's name. Construction is parameter-free and
previsible (validity intact), but it is a new hypothesis species, not a
reuse, and it is the direct source of failure mode 1 (autocorrelated
dynamics make ANY stationary null lose to it chronically).

(3) RULINGS. Comparison ruling: preserved (birth = shadow wins flip-time
argmax; ruling #12 explicitly leaves the context construction open).
Ruling #11: preserved (no new edge species at all). Ruling #10: WEAKEST
of the family -- the born K2 has relations/ladders IDENTICAL to K1 and
no scene terms, so the 4.1 argmax cannot distinguish them per snapshot;
re-match rests entirely on the sculpted transition term, and until
transitions mature every situation change needs a detector fire +
REASSIGN. Compliant only in steady state; fragile in worlds where
transitions are not context-signature-bearing.

(4) NON-EXPLOSION. Layered argument is sound (Ville per chain; fire is
not birth; false births self-quarantine; merge backstop). But the CUSUM
zero-crossing chain gives the family's weakest alpha accounting (worst
case alpha per snapshot, declared). Continuum-drift banding risk is real
and shared family-wide; context merge becomes load-bearing.

(5) DAMAGE. Concept matching untouched; transform resolutions dual-fed
(7.3's one computation). Cross-tier double-spending flagged and
arbitrated by the existing same-tick discipline. Acceptable.

(6) IMPLEMENTABILITY. ~350 lines against existing mirrors; the frozen
copy of all (*,K_act) transform posteriors and journal suffix replay are
the heavy parts. Days-scale: yes.

VERDICT: sound core, two honest unique strengths (transform-outcome
evidence covers dynamics-only regimes; per-snapshot outcome scoring
never dedup-exhausts), but the weak re-match story and the AR(1)-flavored
reseed make it the wrong PRIMARY variant.

### 2.2 f1-novelty-side (shadow-context bifurcation + scene edges)

(1) MATH. The ONLY proposal whose worked example matches the gym source
exactly (0.80/0.20, 12/36 ticks, sigma 0.02, 30-sigma separation, 2.3
sigma per ramp tick). The dusk arithmetic recomputes: r_null falls from
+1.4 to log(1-crit) in -1.1..-4.6, r_shadow tracks at +1..+2.5,
increments +2.0..+5.5 per bucket, boundary 6.91 crossed in 2-4 dusk
buckets -- fires during the first dusk. Re-arbitration margin: relation
nats cancel both sides to ~1 nat/key; residual scene keys +3..+7 each;
incumbent mass prior bounded by log(n_max+1) = 4.6. HOLES FOUND:
(a) "the light value key scores ONCE (bucket 0.80), then dedup holds"
is wrong as written: bucket width Delta_f <= sigma_f (the declared
assumption) means buckets FINER than noise, so stationary noise re-arms
a handful of bucket events per tenure. The sign of the error is AGAINST
firing (each such event is mean-negative, W ~ -3..-6 by first dusk),
and the fire still happens (needs ~+11 instead of +6.91, 3-5 dusk
buckets) -- the conclusion survives its own unmodeled drift, which I
verified by recomputation. (b) Re-arbitration runs over the DEDUPLICATED
record, not the full record; this quietly shrinks the incumbent's
legitimate maturity advantage (~0.2-1 nat/key x 14-16 keys). Defensible
as R4-at-tenure-cadence, but it should be stated as a choice, and the
worst-case incumbent deficit (+3..+15 nats) thins the claimed +12..+20
bifurcation margin. The boundary certificate still guarantees the
discriminating evidence is real.

(2) SMUGGLED CONSTANTS. One genuine hole, inherited not invented: spec
6.1's "delta bucket" width is UNDEFINED in the spec itself (verified,
spec lines 778/1105). The proposal fills it with Delta_f and calls it
[D]; the honest statement is that the re-arm granularity is a
load-bearing width the SPEC left open, and the implementation must
record its choice (recommend max(Delta_f, sigma_f)) as an implementation
choice, not claim it pre-existed. It is not a similarity threshold and
it modulates evidence RATE, not decisions, so it passes the bar --
narrowly.

(3) RULINGS. Comparison: preserved (birth = shadow wins the 6.3 argmax;
5.2 precedent verbatim one level up). Ruling #11: preserved -- scene
edges are keyed by feature TYPE, never by concept; no membership edge.
Ruling #10: BEST of the family -- the born context is discriminable at
snapshot cadence by ~10 nats of scene terms plus transitions, and the
SceneDelta edge is the only proposed instrument that separates dusk from
dawn (identical light levels, opposite deltas, 3.3 sigma apart in delta).
Scene edges need an author ruling; the Context ~> Significance ValueEdge
precedent (spec 4.1, verified line 860) is genuine.

(4) NON-EXPLOSION. e-process validity transfers (construction unchanged);
firing is not birth; dedup bounds per-tenure evidence at #keys x
#buckets (~50 worst case per key -- bounded); zero-overlap path
untouched (OW preserved). Residual: no cross-chain accumulation, so a
regime whose discriminating evidence is below bucket resolution per
tenure never splits (no rollup) -- declared acceptable residual;
continuum-drift banding shared family-wide, merge port flagged.

(5) DAMAGE. Concept tier untouched; scene terms in S(K) are bounded by
the log(1-w_e) floor so assignment is never destabilized (their own
honest Part-A-cannot-fix-it-alone bound). Prediction improves via (C,K)
keying. Tenures ending also un-breaks GC's episode structure (audit
5.3) -- a free second cure.

(6) IMPLEMENTABILITY. All mirrors exist in src/monitors.py
(IdentityMonitor, _score_shadow, _materialize_from_records,
rearbitrate) -- verified. Scene edges + monitor replacement + level-
agnostic rearbitrate: days-scale, no gym change, no harness change.

VERDICT: the strongest single proposal. Exact facts, correct math (its
two holes are conservative or declared), best ruling #10 compliance,
unique dusk/dawn instrument, moderate scope.

### 2.3 f1-evidence-scope (scene evidence + full Section 6 channel + rollup)

(1) MATH. The structural analysis is the sharpest of the four: the
Hole-2 impossibility bound (every present term floored at log(1-w_e), so
NO snapshot-level evidence placement can close a +170..+280 gap -- at
most ~-9.2 nats from two channels) is correct and is the cleanest proof
that Family B-style static fixes need the floor-crossing regime to work.
The core cancellation arithmetic (-log Z_mix bounded tax regardless of
r) is stated once and correctly. BUT the worked example is built on
WRONG gym facts: day 0.85 / night 0.10 (truth 0.80/0.20), dusk ramp ~30
ticks (truth 12), and a SECOND scene channel "noise" that does not exist
in the gym (night raises hue occlusion, not an ambient noise channel).
The claimed scene total ~+24 (two channels, correlation-weighted 0.59)
is therefore overstated; recomputed on true facts with one channel at
weight ~1: scene ~ +12..+20 against day drift -4..-13, sup-W ~ +7..+16.
Still crosses 6.91 for most seeds, but the margin is roughly half what
is advertised and seed-marginal at the low end. The rollup arithmetic
(fixation 0.5*(e^3 - 1) = 9.6 > 1, cross after ~46 chains) is correct
and is the proposal's unique contribution: a GUARANTEE route for gentle
geometry that novelty-side lacks entirely and reference only partially
covers (CUSUM keeps positive drift but a chain that ends sub-boundary
still discards it).

(2) SMUGGLED CONSTANTS. Same inherited bucket-width hole as
novelty-side (declared more honestly: "the granularity (b) already
uses" -- except (b)'s granularity is itself undefined in the spec).
Chain = tenure x episode imports IC-1's 500-tick valve as chain cadence
in single-context worlds -- inherited arbitrariness, flagged by the
proposal itself. Nothing tuned.

(3) RULINGS. Same compliance profile as novelty-side, with the LARGEST
ruling surface (4 rulings: scene edges, full Section 6 port including
rollup, value-bucket rule at BOTH tiers, merge port). The
both-tiers value-bucket recommendation touches concept-tier monitor
behavior -- marked separable, and it must stay out of the first rerun
or the verdict is confounded.

(4) NON-EXPLOSION. The most complete argument (four guards including the
rollup's null-drift analysis). Same continuum-banding residual.

(5) DAMAGE. INTERNAL CONTRADICTION CAUGHT: the implementation sketch
moves light OFF the token channel table (gym change to scene binding)
AND asserts "concept-tier metrics byte-identical" in its own regression
step 7. Both cannot hold: removing a token channel changes concept
matching inputs. The contradiction is resolvable (keep per-token light
and pool at the context tier, which its own "equivalent reading"
permits), but as written the plan would either change the environment
under test mid-experiment or fail its own regression gate.

(6) IMPLEMENTABILITY. Largest scope of the four (monitor port + rollup +
retrospective split + gym change + both-tier dedup change). "Days" is
optimistic; realistically the longest, and the gym change adds a
test-validity argument the audit round would have to re-litigate.

VERDICT: best structural analysis and the only guarantee route
(rollup + pre-commit spending are genuinely valuable), dragged down by a
worked example on wrong facts, a self-contradictory regression plan,
and scope creep.

### 2.4 f1-blind (population-marginal calibration + scene-pooled edges)

(1) MATH. The deflation identity is correct and robust: for
context-invariant keys the incumbent's pooled edge and the background NG
see the same stream, posteriors converge, St_e/B -> 1, crit/q_key -> 1,
w_rel -> log 1 = 0 exactly -- the wall vanishes by construction, not by
counterweight, and I verified the claim that this survives the
presence-decay bug (crit and q_key saturate together). The birth
arithmetic recomputes: night snapshot floors the incumbent's light term
at 5 x log(1-w_e) ~ -11.5 (w_e 0.9), S(K_1) ~ -11.4 < S(nu_K) ~ -6.5,
nu_K wins. Two errors found, both non-fatal: (a) B_light after one
period is NOT "near-uniform, B(x) ~ 1.0-1.3" -- a pooled NG with
kappa ~ 800 is near-Gaussian scale ~0.28, density ~0.46 at the night
mode (their own F3 flag, understated in the example) -- but the birth
does not depend on B's night density, only on the incumbent flooring,
so the conclusion holds; (b) by their own arithmetic the birth fires on
the FIRST night (the incumbent floors regardless of B's maturity), and
mid-first-dusk a twilight context births BEFORE night -- the Phase 3
"second night" placement is inconsistent with Phase 2/5, and the actual
cold-start sequence is messier (a young plastic twilight context can
absorb night onset and migrate). End state 3-4 contexts, ARI >> 0:
plausibly still achieved.

STRUCTURAL LIMITS (the decisive findings): birth must be won WITHIN ONE
SNAPSHOT against log p_new using floored terms. (i) The power scales
with the number of redundant readings of the discriminating field: with
5 per-token light readings, -11.5 clears -6.5; with a true scene-bound
channel (ONE reading per snapshot -- exactly what this proposal's F-vals
imply the gym should emit), -2.3 clears nothing, and the route is dead.
The mechanism therefore depends on the very per-token stamping its
diagnosis calls a tier-attribution error. (ii) Weakly separated regimes
(few sigma, terms ~ -0.3/reading) can NEVER accumulate to a birth.
(iii) Dynamics-only regimes (same levels, different motion -- GC's
actual behavioral phase differences) never floor a blended incumbent
whose conditional ~ the marginal, so they never birth. Family A covers
all three; Family B cures exactly the many-sigma, many-reading case --
which happens to be the measured GC case, so it DOES cure OD-3 as
measured, but not OD-3 as a class.

(2) SMUGGLED CONSTANTS. None. The base-measure substitution is
prequential, parameter-free, and makes the novelty-likelihood identity
exact. This is the cleanest constants story of the four.

(3) RULINGS. Comparison ruling: EXACTLY preserved -- same argmax, same
nu_K, no monitor involvement in birth (strongest compliance of the
four). Rulings #10/#11: preserved (born contexts re-match on scene
terms; edges are channel-typed). BUT: it amends the ledger's [D]
adjudication "G0_f = Uniform(R_f), never sculpted" via a tier-scoping
argument. The argument is genuinely principled (at the context tier the
parts arrive pre-explained, so the reserved hypothesis's honest
predictive IS the population marginal; ruling #12 explicitly leaves the
reserved hypothesis's predictive open), and it is the best theoretical
observation in any of the four proposals -- but re-scoping an
adjudicated [D] entry is the heaviest author-facing ask here, heavier
than adding a construction.

(4) NON-EXPLOSION. Sound: one-situation worlds give all-zero terms,
prior wins by 5+ nats; spurious birth needs ~3 simultaneous many-sigma
outliers (~1e-8/snapshot); junk contexts have conditional ~ marginal,
score ~0, lose on prior, decay. The covering argument (contexts bounded
by separated regimes, not by any constant) is correct. F2 caveat: under
ledger decay p_new floors around 1/(n_max+2), keeping the nu bar at
~ -4.6 forever -- slightly easier spurious birth than the example's
-6.5, still requiring joint outliers. Fine for Gaussian noise; glitchy
sensors would leak junk contexts, quarantined but unmergeable (no
context merge).

(5) DAMAGE. Concept tier truly untouched (no gym change needed --
per-token pooling); the ContextMonitor code untouched and revived as a
corollary. The unimodal-B overpay (F3, +2-3 nats/reading at the modes)
mildly re-inflates matching contexts' scores -- bounded per channel,
cannot rebuild the wall. Cleanest damage profile of the four.

(6) IMPLEMENTABILITY. Simplest by a wide margin: ~200 lines, background
NGs + one scoring substitution + scene edges; the F7 prequential-order
self-test and the per-term S(K) decomposition logging are the best test
artifacts proposed anywhere in this round.

VERDICT: elegant, cheap, cures the measured instance; structurally
incapable of curing the defect class (weak separation, single-reading
channels, dynamics-only regimes). Right answer as a fallback and as a
source of two ideas that should survive regardless (the per-term
decomposition probe; the tier-scoping observation for the author).

==========================================================================
## 3. RANKING
==========================================================================

1. FAMILY A (sequential prequential-residual comparison): f1-novelty-side
   > f1-evidence-scope > f1-reference.
   Wins because it is the only family that cures OD-3 as a CLASS:
   evidence accumulates sequentially, so arbitrarily weak, slow, or
   dynamics-borne regime differences reach the boundary; shared evidence
   cancels pointwise with no counterweight; it is the spec's own Section
   6 construction one level up (minimum new mathematics, maximum
   precedent); it preserves all three binding rulings, with ruling #10
   satisfied at snapshot cadence when scene edges are included; the
   concept-tier mirrors already exist in src/. Three independent
   convergent derivations. Residual risks are shared, declared, and
   detectable (continuum banding -> context merge becomes load-bearing;
   bucket-width choice must be recorded as an implementation choice, not
   claimed as [D]).

2. FAMILY B (population-marginal calibration): f1-blind.
   Correct on the measured numbers, simplest to build, strongest
   comparison-ruling compliance -- but birth confined to snapshot
   granularity fails weak-separation, single-reading, and dynamics-only
   regimes, its power depends on redundant per-token readings, and it
   amends an adjudicated [D] ledger entry. Keep as the fallback if
   Family A's implementation stalls, and adopt its per-term S(K)
   decomposition logging immediately regardless.

ALL-FAILED? NO. Family A survives adversarial review; Family B survives
as a scoped cure of the measured instance.

==========================================================================
## 4. IMPLEMENTATION PLAN -- Family A (primary)
==========================================================================

Spine = f1-novelty-side; two grafts from f1-evidence-scope (chain unit +
pre-commit spending); one graft from f1-reference (transform-outcome
evidence events). Explicitly EXCLUDED from the first rerun: the rollup
port (6.5), the context merge port (8.3), any concept-tier dedup change,
any gym change. Each exclusion is a registry line, not silent.

ORDERING GATE: land the round-2 bugfixes first (BUG-1 per-pair eta,
BUG-2 incremental Z, BUG-3 presence decay -- decay caps crit at the
n_max ceiling the increment bounds assume) and re-baseline. This
mechanism must be judged against a valid baseline.

Step 1 -- scene evidence (graph.py, contexts.py, background.py,
acquisition.py):
  - ContextNode: scene_edges: dict[ftype -> ValueEdge] and
    scene_delta_edges: dict[ftype -> ValueEdge].
  - Pooled reading x_f = mean over attended tokens of channel f, one
    datum per (type, snapshot); pooled delta d_f likewise. No gym
    change; no membership edge (type-keyed).
  - ContextMatcher.argmax_context adds, with 3.1 semantics:
      G_e(x) = log[w_e*(crit_e/q_sf)*(St_e(x)/P0_f(x)) + (1-w_e)]
      O_e    = log[1 - w_e*(crit_e - q_sf)/(1 - q_sf)]
    for scene value and delta edges; q_sf = per-type scene presence
    counter on Background, sculpted each snapshot (row-1 semantics).
  - acquisition.py: acquire_scene_edge (5.1 EDGE rung, birth rows 2/4);
    row-6 context birth seeds scene edges from the founding snapshot.

Step 2 -- the detector (contexts.py, monitors.py):
  - Replace ContextMonitor with the 6.1 species. NULL = frozen copy at
    chain start of K_act's ladders, relation edges, scene edges, and
    (*, K_act) transform posteriors, journal overlays masked.
    CHALLENGERS = episodic successors at frozen masses (a~_j + 1) +
    prequential shadow context (virtual mass 1) + background (mass 1);
    Z_mix = sum m_j + 2, frozen.
  - Evidence events per snapshot: (a) member arrival/departure per
    concept; (b) relation resolutions per pooled key; (c) scene
    value/delta resolutions; (d) transform outcomes for (C, K_act) keys
    (triples already produced by prediction resolve -- pipe them).
    Dedup key = (kind, key, bucket), bucket = round(x / max(Delta_f,
    sigma_f)); RECORD the width as an implementation choice filling spec
    6.1's undefined bucket (do not claim it as [D]).
  - Increment: W += w_corr(o) * (log[(sum_j m_j e^{r_j(o)} +
    e^{r_sh(o)} + 1)/Z_mix] - r_null(o)); FIRE at
    W >= max(0, log(1/alpha_s0) - log(1 + |v|/v0)).
  - CHAIN = current tenure intersect episode; ends at fire-resolution,
    tenure end, or episode commit; on end: refreeze null from committed
    state, reseed shadow, W := 0; alpha_s0 spent per chain (declared
    amendment of the ledger's per-tenure line). PRE-COMMIT SPENDING:
    every key resolved in the chain-opening snapshot is spent (updates
    the shadow, scores nothing).

Step 3 -- firing (monitors.py, journal.py, acquisition.py):
  - rearbitrate_context(record) mirroring rearbitrate():
    Cand = {K_act frozen} u {successors} u {index retrieval on the
    record's membership/relation/scene keys} u {shadow};
    S(X) = log(mass_X) + sum_o r_X(o) over the chain's dedup'd record
    (record this single-event-per-key choice explicitly).
    REASSIGN -> journal downdate of K_act's chain-tagged overlays,
    replay into K', episodic + action edge, tenure switch.
    BIFURCATE -> materialize shadow (ladders, relation edges, scene
    edges, (C, K_new) transform seeds from record deltas), episodic +
    action edge, ledger attendance + N1~, 5.3 certificate logged.
    RETAIN -> shadow-won events instance-only, restart.
  - journal.py: chain-id tags on context sculpts (mirrors chain-tagged
    concept overlays).
  - Same-tick discipline unchanged: context detector first.

Step 4 -- instrumentation (analysis.py, harness metrics):
  - Per-window: detector fire rate, retain/reassign/bifurcate counts,
    chain-length and W_end histograms, per-event-family wealth
    decomposition (adopt f1-blind's per-term S(K) decomposition probe
    permanently), context count / creation rate / ARI.

Author-ruling asks to record (proposals only; author decides):
(i) scene value/delta ValueEdges on contexts (Significance precedent);
(ii) context-tier bifurcation/reassign as a first-class acquisition
route (4.2 currently says firing never evicts); (iii) alpha per chain;
(iv) bucket width as implementation choice; (v) context merge (8.3 one
level up) promoted to required backstop -- scheduled as follow-up, not
in the first rerun.

WHAT THE RERUN MUST SHOW to declare OD-3 cured:
  - GC 20k, >= 3 seeds: context count stabilizes at 3-6 for the 4
    ground-truth phase types (creation rate falling to ~0 after ~5
    periods); context ARI leaves 0.000 and reaches > 0.5, non-decreasing
    with run length; the s4 light-channel prediction FAIL clears (light
    success >= its persistence baseline); detector fires fall after
    cycle ~3 with the retain/reassign share rising and bifurcations
    stopping (no per-cycle birth of duplicate night contexts --
    REASSIGN must be observed doing its job); wealth decomposition
    confirms day snapshots contribute bounded negative drift (order
    -0.1..-0.7 per event), i.e. the cancellation claim measured, not
    assumed.
  - GC one-situation ablation (constant light): context count stays 1;
    total fires consistent with the alpha accounting; zero bifurcations.
  - OW 20k (post-bugfix): context births on fresh rosters preserved;
    no new context churn (creation rate falling); concept-tier metrics
    unchanged within seed noise vs the post-bugfix baseline.
  - Cost: matching + detector cost per tick bounded (no O(N^2) return).
FAILURE CRITERIA (declare the mechanism failed, not the theory): fire
rate not falling; bifurcate count growing linearly (banding); context
ARI stuck at 0 with W_end distributions deep-negative (drift budget
eating signal -- then and only then port the 6.5 rollup, which is the
declared escalation path).

## 5. Fallback plan -- Family B (only if A stalls)

f1-blind Sections 2 and 6 as written (1-2 days): background NG_B per
pooled key and per channel + q_key/q_sf, prequential scoring order
(score, then sculpt -- guard with its F7 two-regime self-test), scene
edges, per-term decomposition logging. Must first obtain the R-a ruling
(tier-scoped amendment of "G0 never sculpted"). Success criteria: same
GC/OW/ablation battery; additionally verify no birth occurs when the
discriminating channel is restricted to one reading per snapshot -- if
that check fails in a gym variant, the class limitation is confirmed
empirically and Family A remains required.
