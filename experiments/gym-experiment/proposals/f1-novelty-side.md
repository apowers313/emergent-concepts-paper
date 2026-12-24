# Proposal f1-novelty-side: The Fully-Generative Context Novelty Hypothesis
# (shadow-context bifurcation on residual scene evidence)

Author: independent mechanism designer (worked alone; did not read other
f1-* proposals). Target defect: OD-3 context acquisition unreachability
(audit-mechanism.md Finding 2.1). ASCII only.

--------------------------------------------------------------------------
## 0. One-sentence principle

A novelty hypothesis that shares structure with the incumbent must be
constructed so it INHERITS the shared structure -- then the comparison the
author's ruling requires runs on the residual evidence where the two
hypotheses actually differ, instead of being buried under hundreds of nats
of evidence both sides explain equally well.

--------------------------------------------------------------------------
## 1. Diagnosis: the novelty side is under-constructed, not under-priced

The orientation question -- "what is the analogous fully generative
CONTEXT novelty hypothesis, what does it get to claim, and what would it
score?" -- has a sharp answer, and the answer exposes the defect as a
MISSING ARM, not a wrong number.

At the concept level the architecture has TWO birth paths, both of which
are comparisons against a reserved novelty hypothesis:

  (i)  The per-token argmax (3.1). Novelty = the row-5 one-shot structure.
       Its likelihood cancels to 0 against background by the symmetric
       construction. It wins when the token is genuinely unlike every
       incumbent (the bear). This is the right granularity for
       zero-overlap novelty.

  (ii) The identity monitor + flip-time re-arbitration (6.1-6.3). Novelty
       = the SHADOW: "a virtual concept seeded empty and grown
       prequentially from this entity's own record". It wins when the
       entity SHARES most structure with the incumbent but out-predicts it
       on the residual (the cat inside dog). Crucially, because the shadow
       is grown on the same record, every term the incumbent explains well
       the shadow also explains well -- shared structure CANCELS in the
       incumbent-vs-shadow comparison, and the decision is carried by the
       few channels that differ (flee, hiss, claw), accumulated
       sequentially by an e-process until they clear log(1/alpha_s(v)).

The context level has only path (i). Spec 4.1's nu_K is the row-6 empty
seed whose likelihood cancels to background; its score is the constant
log p_new|prev in -5..-9, while the incumbent's relation sum -- collected
identically in EVERY situation type -- is +172..+280 nats and extensive in
snapshot size. Day-vs-night is exactly the cat-inside-dog case one level
up: nearly all structure shared, discrimination confined to a residual
channel. Path (i) is the WRONG GRANULARITY for that case by design (one
snapshot indistinguishable from the incumbent's distribution genuinely is
not evidence for a new situation type -- the argmax answering "incumbent"
per snapshot is CORRECT Bayes on the evidence it sees). The defect is that
path (ii) is missing: spec 4.2's context monitor has a challenger mixture
of "episodic successors + nu_K" -- the empty nu_K again, no shadow -- its
evidence set (memberships and relations only) contains no term that can
discriminate the day/night axis even in principle, its firing merely
re-runs the same argmax, and per-tenure dedup freezes it in an eternal
tenure (measured: wealth frozen at -0.36 from tick ~200).

So: do not fight the +250-nat margin with a counterweight (that is a tuned
constant by another name). Remove the +250 nats from the comparison by
making the context novelty hypothesis fully generative in the same sense
the concept-level shadow already is -- it gets to claim everything
record-replay acquisition would create, which includes all the shared
relation structure -- and widen the context evidence so the residual
(scene-level channels) exists at the context level at all. The spec
already declares this construction for concepts: "Bifurcated concepts are
born differently: they are the materialized SHADOW (the prequential replay
of the entity's record) -- richer than row 5" (5.2). This proposal is that
sentence, one level up.

The mechanism has three coupled parts. Parts A and B create and score the
residual evidence; part C is the birth path.

--------------------------------------------------------------------------
## 2. Part A: scene-channel edges on Contexts (evidence completion)

WHAT. A Context carries, in addition to member count ladders and pooled
relation ValueEdges, per-feature-type SCENE edges:

  - Context ~> SceneValue(f):  a ValueEdge over the snapshot's pooled
    reading of feature type f across attended members (birth-table row 2
    verbatim: presence (2,1), NG = (x, 1, 1, sigma_f^2)).
  - Context ~> SceneDelta(f):  a ValueEdge over the tick-to-tick delta of
    the pooled reading (birth-table row 4 verbatim: NG =
    (d, 1, 1, 2*sigma_f^2), base measure Uniform(2*R_f)).

The pooled reading x_f(snapshot) is the mean of the attended tokens'
readings of type f, ONE datum per (type, snapshot) -- this is rule R4's
"one sample per tracked instance per encounter" applied at the context's
natural encounter cadence (the snapshot), and it is spec 4.3's pooling
construction (same-concept instances are exchangeable; pool into one edge
population) extended from pairwise relations to unary features. It creates
NO Concept-Context membership edge: the edge is keyed by feature TYPE, not
by concept, so the binding ruling (contexts aggregate Relationship nodes;
concept membership derived via relations only) is untouched.

Tex license: the sculpted-relationship list already contains
Context ~> Significance as a ValueEdge, and spec 4.1 makes it "an ordinary
ValueEdge" on the context. SceneValue/SceneDelta are the same species
generalized from the valence signal to all scene-level signals.
[AUTHOR-RULING-REQUIRED, flagged in Section 8.]

SCORING (snapshot argmax, 3.1 semantics verbatim). Add to S(K) in 4.1:

  S(K) += sum over types f with a scene edge e on K of
            G_e(x_f)  = log[ w_e * (crit_e/q_sf) * (St_e(x_f)/P0_f(x_f))
                             + (1 - w_e) ]           if f pooled-present
            O_e       = log[ 1 - w_e*(crit_e - q_sf)/(1 - q_sf) ]
                                                     if f pooled-absent
        + the same two forms for SceneDelta edges over d_f.

q_sf is the scene-level background rate of type f (a per-type counter on
the existing scene-level Background machinery, sculpted every snapshot --
the exact analog of q_C in 4.1; birth row 1 verbatim). Types unknown to
both K and nu_K cancel exactly as in 3.1 (open-world semantics preserved:
a novel scene channel is free until an edge exists). Acquisition of scene
edges is the escape-locus EDGE rung verbatim (5.1): "match succeeded, but
the snapshot contains pooled measurements with no edge on K -> EDGE(S),
one-shot, journaled, provenance-weighted; no test: liberal acquisition is
safe because influence is bounded by w_e."

WHY PART A CANNOT FIX OD-3 ALONE (honesty): every present-gain term is
bounded below by log(1 - w_e). A night snapshot scores at worst about
-4.6 nats against the incumbent's mature day-centered light edge --
against a +250 margin, the argmax still commits to the incumbent, and
SHOULD. Part A's roles are (1) to make the discriminating evidence exist
where the monitor of part B can see it, and (2) to make a bifurcated
sibling context RE-MATCHABLE afterwards (ruling #10): once day and night
contexts both exist, their relation terms cancel between them and the
scene terms (about +5 vs about -4.6 on light, i.e. a ~10-nat swing) plus
the learned transition term pick the right one per snapshot. Without part
A, a born night context could never win the argmax against day, and the
ruling that contexts re-match as themselves would be violated by
construction.

--------------------------------------------------------------------------
## 3. Part B: the shadow-context challenger in the tenure monitor

Replace the context monitor's challenger construction (4.2) with the full
6.1 species, verbatim substitutions:

  NULL       = the active context K_act FROZEN AT TENURE COMMIT (masked
               against uncommitted overlays, exactly 6.1's committed-state
               masking).
  CHALLENGER = predictable mixture of
     (i)   all other contexts, weighted by commit-time tempered ledger
           masses (a~_j + 1), lazily materialized via the concept->context
           and scene-key indexes;
     (ii)  the SHADOW CONTEXT: a virtual context seeded EMPTY at tenure
           commit and grown prequentially from this tenure's own
           deduplicated snapshot record -- ladders, pooled relation edges,
           scene value and scene delta edges, each event scored under its
           current state (background for first occurrences) then updated
           by ordinary sculpting; virtual mass 1;
     (iii) the scene-level background itself, virtual mass 1.
  Z_mix      = sum over contexts j != K_act of (a~_j + 1) + 2, frozen at
               tenure commit (6.1's normalizer rule, unchanged).

  EVIDENCE EVENTS, dedup key = (kind, type, VALUE BUCKET of width
  Delta_f): member arrivals/departures, relation resolutions, and (new,
  from part A) scene value and scene delta resolutions. The bucket term
  is not a new rule: it is 6.1's own re-arm clause -- "at most one further
  increment per type when the outcome CHANGES to a delta bucket not
  already scored this encounter" -- applied verbatim at the context level.
  IC-11's (kind, type)-only key is what froze the monitor; the spec's
  change-bucket clause un-freezes it with no new constant (Delta_f is [D],
  measured, and already appears in the ledger).

  WEALTH per event o:
    W += log[ (sum_j m_j e^{r_j(o)} + e^{r_shadow(o)} + 1) / Z_mix ]
         - r_Kact-frozen(o)
  with each r_X the 3.1/4.1 log-ratio against the scene background,
  bounded below by log(1 - crit) -- no infinities, negative expected drift
  under an adequate null (the 6.1 validity argument transfers unchanged
  because the construction is unchanged).

  FIRE at W >= B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)) -- the
  SAME alpha_s0 the ledger already assigns to the context monitor, spent
  per tenure. No new constants anywhere in part B.

Why the shadow now carries the day/night signal: the shadow updates ONLY
on scored (dedup-passed) events, so its kappa on the light edge stays
small (a handful of events per tenure) and it re-centers within 1-2
events of a regime change -- a fast tracker by construction, not by a
tuned learning rate -- while the null is frozen at the committed day
state. During stationary stretches shadow and null agree and increments
hover at the -log Z_mix tax (negative drift, Ville-safe). During a regime
change the frozen null pays log(1-crit) per new bucket while the shadow
tracks, and wealth grows by several nats per bucket.

--------------------------------------------------------------------------
## 4. Part C: firing -> three-way re-arbitration; BIFURCATE births the
##            context

Firing no longer "re-runs the argmax of 4.1". It runs the 6.3 flip-time
re-arbitration, verbatim substitutions:

  Record R = the tenure's retained, DEDUPLICATED snapshot events (the
             same (kind, type, bucket) keys the monitor scored, with their
             stored values; retention bounded by the instance-retention
             horizon -- an inherited dependency, not a new constant).
  Cand     = {K_act frozen} u {contexts retrieved on ALL of R: membership,
             relation, and scene keys} u {shadow context}
  S(X)     = log(mass_X) + sum over o in R of r_X(o)
             (mass = a~+1 for incumbents, 1 for the shadow)
  Decision = argmax S:
    X* = K_act        -> RETAIN, with the 6.3 anti-absorption backstop:
                         events where the shadow out-predicted the frozen
                         null commit instance-only; monitor restarts with
                         the enriched shadow persisted.
    X* = rival K'     -> SWITCH: tenure ends, K' becomes active (episodic
                         + action edge from K_act), journal reassigns the
                         tenure tail exactly as 6.3 reassigns a chain.
    X* = shadow       -> BIFURCATE: materialize the shadow as a new
                         Context -- its ladders, pooled relation edges,
                         and scene edges ARE the replay of R (the 5.2
                         "born differently" rule one level up); episodic +
                         action edge from K_act; ledger attendance and N1~
                         increment (the novelty ledger sees a real birth);
                         tenure ends; K_act is byte-identical to its
                         pre-tenure committed state on the channels the
                         shadow won (instance-only commits).

This IS the required comparison against a reserved novelty hypothesis:
the reserved hypothesis is the shadow -- fully generative, "exactly the
structure acquisition would create", scored on the same evidence as every
incumbent by the same r_X semantics -- and the decision is an argmax in
which it participates. What changed is WHAT the novelty hypothesis gets to
claim (the whole tenure record, hence all shared structure), WHAT evidence
is compared (residual after cancellation, including scene channels), and
AT WHAT granularity (sequential, tenure-scale, with an e-process deciding
WHEN the comparison is run). All three degrees of freedom are the ones the
constraint list explicitly leaves open. Births through this path carry the
5.3 certificate: the challenger out-predicted the frozen incumbent by at
least log(1/alpha_s(v)) nats on real data before the structure existed.

The snapshot argmax of 4.1 is kept UNCHANGED (plus part A's terms) as the
zero-overlap birth path -- the measured behavior that ObjectWorld contexts
spawn correctly on fresh rosters is preserved, because that path never
depended on overlapping incumbents.

--------------------------------------------------------------------------
## 5. Worked example: day-vs-night in GridCreatures, measured magnitudes

Gym facts (gridcreatures.py): light = 0.80 for 100 ticks (day), linear
ramp to 0.20 over 12 ticks (dusk), 0.20 for 36 ticks (night), ramp back
over 12 ticks (dawn). sigma_light = 0.02, R = 1.0, so day-night
separation is 30 sigma and each dusk tick moves ~0.046 = 2.3 sigma (every
ramp tick is a fresh Delta_f bucket). Measured incumbent margin: S(K_inc)
= +172 nats early, +280 late, 100 percent of it the relation-value sum;
S(nu_K) = -5..-9. alpha_s0 = 1e-3 -> boundary 6.91 nats at zero valence.
rho_ret = 0.99 -> n_max = 100, crit ceiling 0.990, mature bounded penalty
log(1-crit) ~ -4.6.

Tick-by-tick from a cold start with the mechanism installed:

1. First day snapshot founds K1: relations, ladders, and scene edges
   light = (0.80, 1, 1, 4e-4), light-delta = (0.0, 1, 1, 8e-4). Every
   day snapshot: argmax gives S(K1) ~ +172 (relations, measured) + scene
   terms (light at 0.80 scores +2.3 fresh, ~+5 mature); K1 wins, tenure
   continues, sculpting proceeds. Monitor: the light value key scores ONCE
   (bucket 0.80), then dedup holds; increments from repeated structure are
   spent; W drifts slightly negative (the -log Z_mix tax; Z_mix = 2 here,
   so the tax is 0.69 total, not per-event -- with no rivals the
   stationary increments are ~0). This reproduces the healthy quiet day.

2. Dusk tick 1 (light 0.754): new bucket -> re-arm. Null K1 (frozen):
   z = (0.80-0.754)/0.028 ~ 1.6, r_null ~ +1.4 still fine. Shadow: first
   scored light event after its founding day event; r_shadow ~ +1.5.
   Increment ~ log[(e^1.5+1)/2] - 1.4 ~ -0.4. Nothing happens. Correct:
   one slightly-dim reading is not a new situation.

3. Dusk ticks 3-6 (light 0.66 -> 0.52): each a new bucket. Null: z = 5-10
   at scale 0.028 -> St density collapses -> r_null -> log(1-crit): -1.1
   fresh (crit 2/3 on day 1), approaching -4.6 mature (crit 0.99 after
   many days). Shadow: mu re-centers each event with weight 1/(kappa+1),
   kappa ~ 2-4, and beta absorbs the ramp deviations, so it tracks with
   heavy tails: r_shadow stays ~+1..+2.5. Per-bucket increment:
     W += log[(e^{r_sh} + 1)/2] - r_null
        ~ (+0.9) - (-1.1 .. -4.6)  =  +2.0 (young) .. +5.5 (mature).
   Boundary 6.91 is crossed after 2-4 dusk buckets -- i.e. the monitor
   FIRES DURING THE FIRST DUSK IT EVER SEES (and, if deployed mid-run on
   the locked-in ontology, during the first dusk after deployment: there
   the incumbent's light edge is a broad bimodal blob with scale ~0.3-0.4,
   r_null ~ -0.2, r_shadow ~ +2.6 once the shadow tightens onto the
   current regime, increment ~ +2.2/bucket, fire in ~3-4 buckets).

4. Re-arbitration over the dedup'd tenure record. The +172..+280
   relation-value nats appear on BOTH sides -- the shadow's pooled
   relation edges were founded on the same lattice distances -- and cancel
   to within ~1 nat per key (young shadow scale vs mature incumbent
   scale). Residual: the day-light key favors K1 by ~+0.5..+2; each dusk
   light key favors the shadow by ~+3..+7; the incumbent's mass prior is
   worth at most log(n_max+1) = 4.6 nats (the tempered-prior bound).
   With 4+ dusk keys scored, S(shadow) - S(K1) ~ +12 .. +20 > 0:
   BIFURCATE. K2 is born as the materialized shadow: same members, same
   relations, light edge centered on the current ramp/night values, delta
   edge centered on the ramp slope, episodic edge K1 -> K2, certificate
   >= 6.91 nats. The eternal tenure ENDS (this alone un-freezes the
   monitor for all future tenures, restores real episode boundaries in
   GC -- audit finding 5.3 -- and re-arms alpha per tenure).

5. Night: K2's plastic scene edges absorb the settle to 0.20 (RETAIN on
   any early fire), or a further split separates ramp from steady night --
   either endpoint is consistent with ground truth refinement. Dawn: the
   night-side monitor fires on the rising ramp; re-arbitration retrieval
   (scene key: light near 0.80) finds K1 -- an EXISTING rival with mass --
   and S(K1) > S(shadow) on the dawn-end record: SWITCH, not a birth.
   This is the second-cat pattern one level up: once the cycle's contexts
   exist, firings resolve to reassignment and the birth rate falls to
   zero. Dusk vs dawn (identical light distributions, opposite deltas)
   separate on the SceneDelta edge: -0.046 vs +0.046 at delta scale 0.028
   is a 3.3-sigma separation, several nats per snapshot in both the
   monitor and the argmax -- the machinery that splits them is the same
   one, fed by the delta channel. Steady state: ~4 contexts for 4
   ground-truth phases; per-snapshot discrimination = scene terms (~10-nat
   swing on light between day and night contexts) + learned transitions;
   context ARI rises from 0.000 toward 1.0; the light prediction failure
   (0.994 vs baseline, concentrated on ramp ticks) is repaired because
   transforms are keyed (C, K) and K now varies with the phase.

--------------------------------------------------------------------------
## 6. Why this does not explode contexts in a one-situation world

1. The e-process guarantee transfers unchanged: with frozen commit-time
   weights and the full-population normalizer, E_null[e^increment] <= 1,
   so by Ville P(the monitor ever fires during a tenure | the committed
   context is an adequate predictor) <= alpha_s0 = 1e-3. In a stationary
   world the scene channels are exactly what the incumbent's edges
   predict; the shadow never sustains an advantage; wealth has negative
   drift. Expected spurious firings: one per ~1000 tenures.
2. Firing is not birth. A spurious fire re-arbitrates over the WHOLE
   dedup'd record, where the shadow must beat the incumbent on everything
   the incumbent got right PLUS its mass prior (up to 4.6 nats). Under an
   adequate incumbent the verdict is RETAIN (the 6.2 misspecification
   argument: cheap, self-limiting, restarts against a better-sculpted
   null). Births additionally require the >= log(1/alpha_s(v))-nat
   certificate of real out-prediction.
3. The dedup construction removes dwell-time inflation by design (R4):
   sitting in an unchanging scene contributes one increment per key per
   tenure, regardless of duration -- a 20k-tick single-situation run
   accrues a bounded, small evidence set and then goes quiet, exactly the
   measured pre-fix behavior minus the lock-in.
4. The zero-overlap path (4.1 argmax) is unchanged, so worlds like
   ObjectWorld keep their current context behavior.
5. No new constants exist to mis-tune: the mechanism reuses alpha_s0
   (already assigned to the context monitor in the ledger), Delta_f
   (measured, already in R4's change-bucket clause), virtual mass 1
   (declared convention), and n_max/Delta_max (derived from rho_ret).
   The constants ledger gains zero entries.

Growth-rate summary (the 8.5 asymmetry, one level up): for genuinely
distinct situation types the shadow's advantage grows linearly in
re-armed residual events (a ramp delivers ~12 per cycle); for identical
situations the advantage is bounded and negative in expectation. Splits
fire only through monitors (R5), with certificates.

--------------------------------------------------------------------------
## 7. New failure modes, and how to detect them

1. CONTINUOUS-DRIFT SPLITTING. A world whose scene channel drifts slowly
   and monotonically (seasons, not days) has no discrete situation types,
   but frozen-null-per-tenure will legitimately certify splits along the
   drift axis -> a chain of contexts, unbounded because context MERGE does
   not exist (spec Section 13 open gap; this proposal widens exposure to
   it). Detect: context_creation_rate per 1000 ticks not falling;
   pairwise scene-edge distances between sibling contexts below the theta_m
   merge bar. Mitigation (required follow-up): generalize 8.3 merge to
   contexts -- the machinery (theta_m = log(1/p_new) - valence, novelty
   re-accounting) is level-agnostic.
2. TENURE FLAPPING AT BOUNDARIES. Near a ramp midpoint, sibling contexts
   tie on relations and near-tie on scene terms; argmax switching can
   oscillate for a few ticks per transition, churning transition edges and
   episode boundaries. Detect: tenure-length histogram vs ground-truth
   phase durations; switch-rate spikes localized to ramp ticks are benign,
   uniform flapping is not.
3. QUANTIZATION-CADENCE DEPENDENCE. Re-arm granularity is Delta_f
   buckets. A coarse extractor (Delta_f >> sigma_f, violating the declared
   assumption) or a step change faster than snapshot cadence delivers few
   re-armed events, delaying splits (never preventing them: night's steady
   0.20 is itself one new bucket per tenure, so wealth still accrues
   across retained tenures). Detect: monitor wealth time series against
   harness ground-truth situation-switch ticks; median fire latency.
4. RECORD-HORIZON TRUNCATION. An eternal-day tenure whose record outlives
   instance retention re-arbitrates on the retained suffix only; if the
   suffix is all-anomaly the shadow's advantage is overstated (honest
   partial rollback, 6.3, inherited). Detect: fraction of context
   re-arbitrations whose record hit the retention horizon; their
   retain/bifurcate ratio vs untruncated ones.
5. VALENCE PANIC SPLITS. B(v) clamps at 0 for |v| >= v0*(1/alpha_s0 - 1);
   a terrified agent bifurcates contexts on the first positive increment
   (declared concept-level behavior, now inherited by contexts). Detect:
   correlation of context births with valence spikes; the later-merge rate
   of panic-born contexts estimates the realized alpha empirically.
6. SCENE-EDGE POLLUTION. Pooled unary scene edges over heterogeneous
   member channels (hue pooled across kinds) are broad and add noisy
   terms to S(K); influence is bounded by w_e and the pooled scale, but
   they consume edges and journal entries. Detect: scene-edge w_e
   distribution (polluted edges deactivate below 1/2, as D9 intends);
   count of active scene edges per context stabilizing.
7. CONCEPT-SIDE RESIDUE. Concepts keep their own per-token light feature
   edges, which remain broad/bimodal after the context split (concept
   feature sculpting is context-independent). Harmless to matching
   (bounded, low-weight terms) but a standing decorrelation target for
   8.4 reification. Detect: beta growth on concept light edges should
   stall post-split (their assignments stop being surprising).

--------------------------------------------------------------------------
## 8. Implementation sketch (against tmp/gym-experiment/src, days scale)

- contexts.py
  * Context node: add scene_edges: dict[ftype -> ValueEdge] and
    scene_delta_edges: dict[ftype -> ValueEdge].
  * ContextMatcher.argmax_context: add the part-A scene terms (one pooled
    reading per type per snapshot; 3.1 G_e/O_e forms; q_sf from
    background). ~40 lines next to _relation_terms.
  * ContextMonitor: replace the scalar accumulate-only hook with the 6.1
    species: frozen-null snapshot of K_act at tenure commit (reuse the
    journal masking the IdentityMonitor already uses), shadow-context
    state (see below), mixture wealth update with commit-frozen Z_mix,
    dedup key extended from (kind, type) to (kind, type, bucket) where
    bucket = round(value / Delta_f). The bucket extension is the one-line
    change that un-freezes IC-11.
- monitors.py
  * Factor the shadow pattern (_score_shadow / _materialize_from_records /
    rearbitrate) into level-agnostic helpers; add ShadowContext (ladders +
    pooled relation edges + scene edges, sculpt-on-scored-event) and
    rearbitrate_context() returning RETAIN | SWITCH(K') | BIFURCATE with
    the 6.3 cleanup semantics (instance-only commits on shadow-won
    channels for RETAIN; journal reassign for SWITCH; materialize + ledger
    attendance + episodic edge + tenure end for BIFURCATE).
- background.py: per-type scene background node (q_sf counters + the
  existing per-type base measures reused); sculpted once per snapshot.
- acquisition.py: escape-locus EDGE rung extended to scene channels of a
  matched context (one-shot ValueEdge founding, birth rows 2/4).
- learner.py: at snapshot close, feed the monitor the dedup'd events
  (member arrivals/departures, relation resolutions, scene value/delta
  resolutions); on fire, run rearbitrate_context() FIRST in the same-tick
  discipline (already the spec'd order); a tenure end commits the episode
  journal (replacing the 500-tick valve as GC's de facto episode
  boundary).
- Concept-level matching is untouched: no change to 3.1 scoring, tracks,
  identity monitors, or transforms. Prediction changes only in that K now
  varies, which is the point.

Author-ruling flags to record (per project rules, proposals only -- the
author decides): (i) Context ~> SceneValue/SceneDelta ValueEdges as a
species generalizing the tex's Context ~> Significance edge; (ii) unary
pooling of member readings (4.3 pooling extended from pairs to types);
(iii) context bifurcation as a second birth path -- the sequential form of
the same reserved-novelty comparison, mirroring the ruling that already
blesses concept bifurcation; (iv) the (kind, type, bucket) dedup key as
the context-level reading of 6.1's change-bucket re-arm clause.
