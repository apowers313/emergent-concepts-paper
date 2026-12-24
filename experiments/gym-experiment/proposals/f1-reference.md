# Proposal f1-reference: Residual-Stream Context Bifurcation
# (fixing the reference class of the context-acquisition comparison)

Designer: independent (f1, "reference class" orientation).
Target defect: OD-3 context starvation (audit-mechanism.md Section 2).
Status: proposal for registry entry; needs author ruling on two points
flagged at the end.

--------------------------------------------------------------------------
## 1. Principle
--------------------------------------------------------------------------

An acquisition comparison is fair only when both hypotheses are asked to
PREDICT THE SAME EVIDENCE STREAM. The context argmax of spec 4.1 violates
this: the incumbent context is scored on every membership and relation
measurement against the innate background (a sum that grows by +5..+9
nats per measurement, ~30 measurements per snapshot), while the reserved
novelty hypothesis is never asked to predict anything (its likelihood is
identically 0 by the cancellation construction) and enters as a constant
prior in -5..-9. The comparison therefore answers the question "does
K_inc beat a WORLD-GENERIC snapshot?" -- which K_inc wins by an amount
proportional to total evidence volume -- when the acquisition-relevant
question is "does K_inc beat THE STRUCTURE ACQUISITION WOULD CREATE, on
the evidence where the two DIFFER?" For situation types that share the
incumbent's spatial signature (day vs night), the two hypotheses agree on
every membership and relation term; the honest comparison between them is
therefore carried entirely by the residual stream -- the resolutions the
committed context is actually asked to predict (context-conditional
transform outcomes, relation re-measurements, count outcomes) -- where
shared structure cancels POINTWISE and the score difference is O(number
of discriminating observations), not O(all observations).

Concretely: keep the 4.1 argmax exactly as it is, in its assignment role
(it is correct Bayes for "which existing structure, if any, does this
snapshot instantiate?", and it is the working birth route when membership
overlap is near zero -- ObjectWorld's context births prove that arm
functions). Move context birth UNDER OVERLAP to the machinery the spec
already builds for exactly this reference-class problem one level down:
the Section 6 frozen-null e-process with a prequential shadow challenger
and flip-time re-arbitration (RETAIN / REASSIGN / BIFURCATE). The context
identity monitor of 4.2 is today a crippled stub of that machinery (no
shadow, no transform-outcome evidence, per-tenure dedup, firing re-runs
the blind argmax). This proposal completes it. Acquisition remains a
COMPARISON against a reserved novelty hypothesis -- the binding ruling --
with WHAT is compared (predictive residuals, not absolute state
evidence), the EVIDENCE (per-snapshot resolutions), the GRANULARITY
(sequential over the tenure, not one snapshot), and the CONSTRUCTION
(prequential one-shot-seeded novelty predictive vs frozen incumbent) all
changed within the latitude the ruling leaves open.

No new constants. Every quantity below reuses a ledger entry: alpha_s0,
v0, the birth table, the 6.1 mixture normalizer conventions (virtual mass
1), rho_ret/n_max, and "zero is a monitor's starting wealth" [D].

--------------------------------------------------------------------------
## 2. Why the argmax cannot be repaired in place (and should not be)
--------------------------------------------------------------------------

Two independent facts, both visible in the OD-3 numbers:

(a) Reference-class asymmetry. S(K_inc) is a sum of evidence terms
against the background; S(nu_K) has no evidence terms. Any repair that
lets nu_K "score its own likelihood" collapses by coherent Bayes: the
marginal likelihood of a fresh context integrates its parameters over the
base measure G0, and that integral IS the background predictive -- the
spec's cancellation is exact algebra, not a bug. A prequential variant
(nu_K seeded on the first measurement of each pooled key, scoring the
rest) narrows the measured +172..+280 margin to roughly +100..+150 (the
incumbent still wins the first measurement of each of ~14-16 keys by
+5..+9 and the later ones by ~1 nat of predictive-scale advantage), still
unreachable. The margin shrinks but does not close, because:

(b) Evidence-set blindness, which is the deeper defect: given ONLY
memberships and relations, day and night ARE the same situation. The
measured relation values recur identically; no fair scoring of that
evidence can ever prefer a second context, because the evidence genuinely
does not discriminate. The discriminating observations exist in the
architecture -- they are the context-conditional prediction failures on
the light channel that the audit measures (GC s4 "PREDICTION FAILURE on
['light']", concentrated on dusk/dawn ramp ticks) -- but they flow only
into concept-level transform ledgers and monitors, never into any
comparison that can birth a context.

So the fix must (i) run the comparison on an evidence stream that CAN
discriminate, and (ii) construct both sides so the comparison stays fair
as evidence volume grows. Both are supplied by the Section 6 species: the
frozen incumbent and the predictable challengers score the SAME
resolutions, so shared structure contributes ~0 per term no matter how
much of it there is, and only differential predictive success moves
wealth. That is the reference-class cure in one sentence.

--------------------------------------------------------------------------
## 3. The mechanism: the context change detector
--------------------------------------------------------------------------

### 3.1 Evidence events

At each snapshot t of the tenure of K_act, the evidence set E_t is the
set of RESOLUTIONS the committed context participated in during that
snapshot -- everything the architecture already computes (7.3: one
computation, two ledgers; no new measurement is introduced):

  (T) each committed transform outcome for a transform keyed
      (C, K_act): observed delta d of delta-type tau on a matched
      instance of C;
  (R) each pooled relation measurement x on a pooled key r that K_act
      carries an active relation ValueEdge for;
  (C) the member count k_C per member concept with a ladder in K_act.

Deduplication (replaces 4.2's per-tenure rule, which the audit proved
freezes wealth in a never-ending tenure): outcome-type events (T), (R),
(C) are distinct outcomes per snapshot -- the dedup key includes the
snapshot index, exactly as concept-level R4 treats each ENCOUNTER as
fresh. The context-level encounter is the snapshot; a tenure is the
analog of a chain, not of an encounter. Presence-type events (first
arrival/departure of a member type) keep the per-tenure key. Within a
snapshot, dwell dedup applies as in 6.1: one increment per (event kind,
type) per snapshot.

Correlation weights: the 3.2 construction applies uniformly, as the spec
already declares for "transform-surprise increments in monitors": weights
from the co-change counters for (T), from the pair counters for (R). This
is what prevents five tokens sharing one ambient light channel from
paying five times (worked example below).

### 3.2 Hypotheses

NULL = K_act FROZEN at chain start (chain = the current detector segment,
Section 3.3): a copy of the scoring state of K_act's ladders, relation
ValueEdges, and all transforms keyed (*, K_act). Masking per 6.1: journal
overlays acquired during the current episode are excluded from the null.

CHALLENGER MIXTURE (all components predictable; weights frozen at chain
start; virtual mass 1 each for the last three, per the ledger's
one-additional-candidate convention):

  (S1) episodic successors K' of K_act, weighted by their frozen
       transition masses a_(act,K') -- these predict with their OWN
       ladders, relation edges, and (*, K') transforms;
  (S2) the TENURE SHADOW: a virtual context seeded empty at chain start
       and grown prequentially from the tenure's own snapshot record --
       scores each event under its current state (background for first
       occurrences), then updates by ordinary sculpting. Identical to
       6.1(ii) one level up. Catches cumulative sub-boundary drift.
  (S3) the RESEED NOVELTY HYPOTHESIS N_t: the structure one-shot context
       acquisition would have created at snapshot t-1, evaluated on
       snapshot t. Its predictive for a key is the birth-table posterior
       seeded on snapshot t-1's data alone: relation keys and transform
       delta-types carry St with df 2, location = the t-1 datum, one-shot
       predictive scale^2 = 2*sigma^2 (4*sigma_f^2 for deltas, birth
       table rows 2 and 4); counts carry the one-shot ladder (rungs at
       (2,1)); keys unseen at t-1 score at the base measure. This is THE
       reserved novelty hypothesis, honestly asked to predict for the
       first time -- and because it is rebuilt each snapshot from the
       previous one, it adapts to a regime switch in exactly one
       snapshot, which the matured tenure shadow (kappa ~ n_max) cannot.
       It is previsible (uses only past data), so validity is untouched.
  (S4) the background M0 (innate base measures), mass 1.

### 3.3 Wealth update, restart, and firing

Per event o in E_t, each hypothesis X scores r_X(o) = log ratio against
the background using 3.1 semantics (features/relations) and the smoothed
transform predictive crit*St_T + (1-crit)*bg (behavior), correlation-
weighted -- the 6.1 increment construction verbatim. Wealth:

  inc_t = sum over o in E_t of
          { log[ (sum_{K'} m_K' e^{r_K'(o)} + e^{r_S2(o)} + e^{r_S3(o)}
                  + 1) / Z_mix ]  -  r_null(o) }

  Z_mix = sum over successors of m_K'  +  3        (frozen at chain start)

  W_t   = max(0, W_{t-1}) + inc_t                  (restart at zero)

  FIRE when W_t >= B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)).

The max(0, .) restart is the one structural addition relative to 6.1, and
it is forced by the difference between a chain (finite, ends at episode
close) and a tenure (potentially unbounded): without it, the mean-negative
drift of a correct incumbent (Jensen: E_null[e^inc] <= 1, so
E_null[inc] < 0, measured order -0.1..-0.5 per snapshot) buries the
detector arbitrarily deep before the first regime boundary arrives, which
is precisely how the audit found wealth frozen at -0.36 forever. Each
zero-crossing ends one detector chain and starts a new one, with the null
REFROZEN from K_act's current committed state (predictable: the refreeze
uses only past data; it also cures null staleness over long tenures).
The restart value 0 is [D]: "zero is a monitor's starting wealth" -- the
same derivation the ledger already records for W_end. No new constant.

Guarantee, honestly scoped: within any one chain, Ville gives
P(fire | frozen null adequate) <= alpha_s0. Across chains this is the
standard e-detector composition from sequential analysis: alpha is spent
per chain, exactly as 6.2 already declares for restarts after RETAIN ("k
firings <= k*alpha"). The adversarial worst case is one chain per
snapshot, giving false-alarm frequency <= alpha_s0 per snapshot; the
typical case is enormously better because a firing requires +B(v) of
mean-negative increments (diffusion estimate below). The same
misspecification caveat as 6.2 applies: a badly-sculpted young context
fires more often than alpha_s0; the RETAIN arm absorbs those cheaply.

### 3.4 Firing: flip-time re-arbitration, context edition

On fire, assemble the tenure record R* = the journaled snapshots of the
CURRENT CHAIN (bounded by the chain length and the retention horizon;
journal.py already retains snapshot records to episode commit), locate
the flip time t* = the snapshot achieving the running-sum minimum (the
chain start; the exact 6.3 flip-time construction), and score, exactly
and from scratch over the suffix R*[t*..t]:

  Cand  = {K_act frozen} union {episodic successors}
          union SlowPathRetrieve(R*)      (concept->context index keyed
                                           on the suffix's memberships)
          union {suffix shadow}           (fold-in of the suffix record)
  S(X)  = log(mass_X) + sum over o in suffix of r_X(o)
  X*    = argmax S

  1. X* = existing context K'  -> REASSIGN: the suffix's snapshots are
     re-journaled to K' (exact conjugate downdating of K_act, replay into
     K'), the transition edge K_act -> K' is sculpted at t*, tenure of K'
     begins. This is how the SECOND night gets recognized instead of
     spawning night_2.
  2. X* = suffix shadow -> BIFURCATE: materialize the shadow as a new
     context K_new by birth-table fold-in over the suffix snapshots:
     count-ladder rungs from the suffix counts, pooled relation
     ValueEdges sculpted over the suffix measurements, transforms keyed
     (C, K_new) seeded from the suffix deltas, episodic + action edge
     K_act -> K_new at t*, Significance edge if a signal is present.
     Certificate (5.3 analog): the suffix advantage >= B(v) nats on real
     data before the structure existed.
  3. X* = K_act -> RETAIN, with the 6.3 anti-absorption backstop: events
     where the shadow out-predicted the frozen null stay instance-only;
     detector restarts at 0 with the refrozen null.

Same-tick discipline is unchanged (6.3): the context detector is
processed FIRST, before concept identity chains -- one context switch can
turn many member-level failing terms positive at once.

The 4.1 argmax is untouched. Its DECISION rule keeps both existing birth
arms (nu_K wins under low overlap; concept matched with no context). The
new route only ADDS births in the high-overlap regime the argmax is
structurally blind to, and its REASSIGN arm plus the sculpted transition
edges are what eventually let the plain argmax switch contexts on its own
(transition term, Section 4 below).

--------------------------------------------------------------------------
## 4. Worked example: day vs night in GridCreatures, measured magnitudes
--------------------------------------------------------------------------

Setup from the audit: single incumbent K1; per snapshot ~5 tokens, ~30
pooled relation measurements over ~14-16 keys, each worth +5..+9 nats in
the argmax; S(K1) = +172 early, +280 late; S(nu_K) = -5..-9. Ambient
light channel: sigma_f = 0.02 (normalized range 1.0), delta noise floor
sigma_d = sqrt(2)*0.02 = 0.028; day light ~ 1.0, night ~ 0.1, dusk ramp
delta ~ -0.045/tick over ~20 ticks. The incumbent's blended light-delta
transform (mostly-zero deltas, ~10 percent ramp ticks in its history) has
mu ~ -0.005 and mature predictive scale ~ 0.014.

What the ARGMAX sees (unchanged): S(K1) ~ +250 >> S(nu_K) ~ -8. K1 is
retained every snapshot. Correct for assignment; blind for birth. Under
the old design the story ends here: 1 context, ARI 0.000.

What the DETECTOR sees:

- Day snapshots (regime matches the frozen null): membership and relation
  terms -- the +172..+280 that swamped the argmax -- contribute ~0 to
  inc_t, because the tenure shadow and the reseed hypothesis predict the
  same recurring lattice distances the frozen null predicts; the log
  mixture ratio per such event is O(0.1) and mean-negative. inc_t ~ -0.3
  to -0.5 per snapshot; W pins at 0 via the restart. THIS is the
  reference-class cure visible in numbers: 30 measurements of shared
  structure move the comparison by ~-0.4, not +250.

- First dusk ramp tick: both the frozen null and the reseed hypothesis
  (seeded on the last day snapshot) mispredict the first ramp delta about
  equally; inc ~ +0.3 (the reseed's wider df-2 predictive is hurt
  slightly less). The reseed now carries the ramp delta.

- Subsequent ramp ticks: observed delta -0.045.
    r_null: frozen St at (mu -0.005, scale 0.014): z ~ 2.9, log density
      ~ -0.86; delta base density = 1/(2*R) = 0.5; r_null = -0.86 -
      log(0.5) = -0.17.
    r_S3 (reseed, seeded on the previous ramp delta): St df2, location
      -0.045, one-shot scale 2*sigma_f = 0.04; typical z ~ 1, density
      0.193/0.04 = 4.8; r_S3 = log(4.8/0.5) = +2.27.
    inc per resolution = log[(e^{-0.17} + e^{2.27} + 1)/3] - (-0.17)
      = log(11.5/3) + 0.17 = +1.51.
  Five tokens share the one ambient channel; the 3.2 co-change weights
  make the bundle pay ~one member: ~+1.5 per snapshot.

- Boundary: B(0) = log(1/1e-3) = 6.91. Wealth crosses at ramp tick ~5 of
  20 -- the detector FIRES during the FIRST dusk. (Steady night snapshots
  also sustain positive drift if night noise magnitudes differ from the
  day-fit frozen scales -- e.g. frozen scale 0.014 vs true night noise
  0.03 gives ~+0.7 per resolution -- so even a world with no ramp, only a
  noise-regime switch, fires within ~10 night snapshots.)

- Re-arbitration on the suffix (the ramp snapshots since t* = last
  zero-crossing, i.e. the last day snapshot): no existing successor
  predicts the ramp; the suffix shadow (fold-in of the ramp snapshots)
  carries a light-delta transform at mu = -0.045 and beats the frozen K1
  by >= 6.91 on the suffix -> BIFURCATE. K2 is born: same count rungs and
  relation edges as the suffix showed (identical to K1's -- honest:
  the situations share spatial structure), transforms keyed (C, K2) with
  the ramp dynamics, episodic edge K1 --(dusk)--> K2.

- Night, dawn, and the second day: the tenure of K2 proceeds; when the
  ramp ends and steady night dynamics violate K2's frozen ramp transform,
  the detector fires again; re-arbitration over that suffix births
  K3 = night (or RETAINs and re-sculpts if the record prefers one
  dusk+night context -- either outcome is coherent; ground truth has 4
  types and the discriminating dynamics differ, so 4 contexts emerge over
  a few cycles). At the SECOND dusk, the challenger mixture contains K2
  as an episodic successor: the detector fires and REASSIGNS to K2 -- no
  duplicate is ever created, and each reassignment sculpts the
  K1 -> K2 transition edge.

- Steady state: after ~10 cycles the transition masses at dusk give
  log P_trans(K2 | K1, dusk-action) ~ log(10/12) vs escape log(1/12): a
  ~+4.7-nat swing on a comparison whose membership and relation terms TIE
  (identical structure), and whose prior gap is bounded by Delta_max =
  3.92. The plain 4.1 argmax now switches contexts at dusk BY ITSELF;
  detector firings fall toward the alpha_s0 floor. Context ARI rises
  from 0.000 toward 1; the light channel is predicted by (C, K_dusk) and
  (C, K_night) transforms, curing the GC s4 light prediction failure.

--------------------------------------------------------------------------
## 5. Non-explosion in a one-situation world
--------------------------------------------------------------------------

Layered, no counterweights:

1. Validity. Every challenger is previsible and the normalizer is the
   frozen full mixture mass, so E_null[e^inc | past] <= 1 (the 6.1
   argument verbatim): within a chain, P(false fire) <= alpha_s0 by
   Ville. Increments from confirmed shared structure are mean-negative;
   a false fire needs +6.91 of them. Diffusion estimate at drift -0.3,
   per-snapshot spread ~1.0: crossing probability per chain
   ~ exp(-2*0.3*6.91) ~ 1.6e-2; the formal per-chain bound is 1e-3.
   In a 50k-tick run with O(10^2..10^3) chains this is a handful of
   REOPENINGS, not births, because:
2. Firing is not birth. Re-arbitration replays the whole suffix; a
   shadow that merely tracked noise must beat the incumbent on
   EVERYTHING in the suffix, including all the structure the incumbent
   predicts well -- the same reason 6.2 calls misspecification firings
   cheap and self-limiting. RETAIN is the overwhelmingly common verdict
   under a correct incumbent.
3. A false birth self-quarantines. A spurious K2 ties K1 on state
   evidence, loses the bounded ledger prior (Delta_max) and the
   transition term at every subsequent snapshot, never re-matches,
   decays to the plasticity floor.
4. Backstop (flagged as the one new dependency): context merge. The spec
   already lists contexts' missing merge machinery as an open stability
   item (Section 13); this proposal raises its priority from "open" to
   "required backstop", reusing 8.3 one level up with the same
   theta_m = log(1/p_new) -- no new constant. The realized later-merge
   rate of bifurcated contexts is also the declared empirical audit of
   alpha_s0 (ledger), which this mechanism finally makes measurable at
   the context level.

Note what does NOT happen: ObjectWorld's working birth route (argmax arm
under near-zero overlap) is untouched, and GC's incumbent keeps winning
the argmax every snapshot exactly as before -- the mechanism adds no
pressure on the assignment decision itself.

--------------------------------------------------------------------------
## 6. New failure modes and how to detect them
--------------------------------------------------------------------------

1. Regime-tracking churn under autocorrelated dynamics. If a single true
   situation has random-walk-like channel dynamics, the reseed
   hypothesis ("predict tomorrow from today, one-shot") chronically
   out-predicts ANY stationary frozen null -- the null is genuinely
   misspecified -- and the detector fires repeatedly, potentially
   birthing contexts keyed to noise regimes. Detect: context_creation_
   rate not falling; bifurcated contexts whose (C,K) transforms drift
   into overlap; later-merge rate of context bifurcations >> alpha_s0.
   Mitigation path if observed: L5 world-marginal delta statistics
   (currently staged out) would let the null carry drift, shrinking the
   reseed's edge.
2. Boundary ping-pong. At regime boundaries (dusk assigned alternately
   to day-context and dusk-context across cycles), REASSIGN churn smears
   transition counts and delays argmax self-switching. Detect: context
   switch rate and detector fire rate per 1000 snapshots not falling;
   persistent high entropy of P_trans at fixed phase points.
3. Fragmentation of continuous regime families. Worlds with a continuum
   of dynamical regimes (weather-like) birth a context per
   distinguishable regime. Correct under the theory's own semantics but
   unbounded without merge/abstraction. Detect: many contexts with
   near-identical relation structure differing in a single transform;
   context count scaling with regime resolution.
4. Unmonitored sub-boundary drift into the incumbent. Refreezing the
   null at each zero-crossing means slow legitimate drift is absorbed
   silently; the context level lacks the terminal-wealth commit gating
   of 6.3. Detect: monotone growth of beta/predictive scale on the
   incumbent's relation and transform edges (the D4 signature one level
   up). Fix if observed: port terminal-wealth gating to chain ends.
5. Cross-level double spending. Transform outcomes now feed both concept
   identity monitors and the context detector; a concept-level defect
   (bad kind split) can present as context change. Validity is per-
   monitor so guarantees hold, but attribution can be wrong. Same-tick
   discipline (context first) already arbitrates the race; detect
   residual confusion by auditing correlated firing timestamps across
   levels.
6. Journal growth. Chains that run long between zero-crossings need
   their snapshot records retained to fire-time for suffix replay;
   bounded by the retention horizon, but in GC the 500-tick episode
   valve (audit 5.3) currently sets the journal cadence -- the detector
   inherits that arbitrariness until the episode-boundary gap (spec gap
   7) is ruled on. Detect: suffix truncation events at re-arbitration.

--------------------------------------------------------------------------
## 7. Implementation sketch (days, not weeks)
--------------------------------------------------------------------------

All learner-side, no gym or harness changes; concept-level matching path
untouched.

- src/contexts.py: replace ContextMonitor with ContextChangeDetector.
  State: frozen-null copy (ladders, relation edges, (*,K_act) transform
  posteriors -- a dict of small tuples, refrozen on restart), frozen
  successor masses + Z_mix, tenure-shadow state (same node dataclasses,
  virtual), reseed cache (previous snapshot's pooled values, counts,
  per-(C,tau) deltas), running sum, running min + argmin snapshot index
  (flip time), W, chain id. Methods: update(E_t) computing inc_t from
  the four component families via edges.present_gain/absent_term and
  prediction._logpdf (reused); fired(v, v0); restart(). ~150 lines.
- src/learner.py: at snapshot close, after the 4.1 commit, assemble E_t
  (the transform resolutions are already produced by Predictor.resolve
  -- 7.3's one computation; pipe the (track, tau, d) triples; relation
  measurements and counts already exist in the context-matching inputs)
  and call detector.update; on fired(), call a new
  rearbitrate_context() implementing Section 3.4 against journal
  suffixes. ~120 lines.
- src/acquisition.py: generalize acquire_context (row 6) to fold-in over
  a list of journaled snapshots instead of one (a loop of the existing
  tex updates over the suffix). ~40 lines.
- src/journal.py: tag snapshot-close records with (chain id, snapshot
  index) so the suffix R*[t*..t] is retrievable; reuse
  rollback_chain/replay for REASSIGN downdating. ~30 lines.
- src/monitors.py: factor the 6.1 increment helper for reuse. ~10 lines.
- Metrics: log detector wealth, chain lengths, fire/retain/reassign/
  bifurcate counts per 1000 snapshots; context ARI per window.

Presence-decay fix (audit 5.2) should land first, as it caps the frozen
null's crits at the n_max ceiling the increments assume.

--------------------------------------------------------------------------
## 8. Constants accounting and constraint compliance
--------------------------------------------------------------------------

- alpha_s0: reused; spending changes from per-tenure (proven degenerate
  under eternal tenure) to per-chain, which is the convention 6.2
  already declares for concept monitors ("k firings <= k*alpha").
- v0, valence form: reused unchanged (boundary B(v)).
- Restart at 0: [D] "zero is a monitor's starting wealth" (ledger).
- Reseed/shadow/background virtual mass 1: the existing convention.
- Reseed hypothesis state: the birth table verbatim; no new prior.
- No thresholds, no counterweights, no normalization constants: the
  fairness-as-volume-grows property comes from both sides predicting
  the same stream, not from any per-term rescaling.
- COMPARISON ruling: preserved -- birth still happens only when the
  reserved novelty hypothesis (the shadow, which IS the structure
  acquisition would create, per 6.3's own semantics and 5.3's
  certificate) wins a comparison.
- Ruling #10 (contexts re-match as themselves): preserved -- the argmax
  is untouched; the detector adjudicates identity, never assignment.
- Ruling #11 (contexts aggregate Relationship nodes; membership derived):
  preserved -- no new edge species on contexts; the evidence stream uses
  existing (C,K)-keyed transforms and relation/count structure.
- No categorization-literature machinery: only e-processes, likelihood
  ratios, and CUSUM-style restarts (sequential analysis), all of which
  Section 6 already uses.

AUTHOR RULINGS NEEDED:
1. Context-level bifurcation/reassign as a first-class acquisition route
   (extends 6.3 one level up; today 4.2 says firing "never evicts").
2. Context merge (8.3 one level up) promoted from open item to required
   backstop of this mechanism.

--------------------------------------------------------------------------
## 9. Registry entry suggestion
--------------------------------------------------------------------------

Family (mathematical idea): sequential prequential-residual comparison --
replace the absolute-evidence argmax as the birth gate under hypothesis
overlap with an anytime-valid likelihood-ratio change detector (frozen
incumbent vs predictable challenger mixture containing the one-shot
novelty posterior), where shared evidence cancels pointwise and alpha is
spent per detector chain.
