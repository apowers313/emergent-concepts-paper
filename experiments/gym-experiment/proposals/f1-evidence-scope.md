# Proposal f1-evidence-scope: Scene-Channel Evidence + Prequential Refinement Birth

Designer: independent (f1). Target defect: OD-3 (context acquisition
unreachability; 1 effective context for 4 ground-truth situation types,
context ARI 0.000, downstream light-prediction failure).

Status of this document: mechanism proposal for the registry. No spec,
tex, or research/ file has been edited. All constants used below are
already in the Section 11 ledger or are measured extractor properties.

--------------------------------------------------------------------------
## 0. The defect, restated as two separable holes
--------------------------------------------------------------------------

The measured facts (audit-mechanism.md, OD-3):

  S(K_inc) = +172 nats early, +280 late; 100 percent of the margin is
  the pairwise relation-value sum (~30 measurements x +5..+9 nats each).
  S(nu_K) = log p_new|prev + valence = -5..-9, declining.
  Birth requires S(K_inc) < S(nu_K). Day/night differ only in scene-level
  channels (light, noise) that appear NOWHERE in S(K). The context
  monitor is inert: firing re-runs the same argmax, and per-tenure
  dedup exhausts its evidence set inside a tenure that never ends.

This is TWO holes, and they must be fixed together because neither fix
alone can work:

HOLE 1 (evidence scope): the context comparison cannot SEE the
discriminating channels even in principle. Light lives on concept
feature edges; the context score is memberships + relations only.

HOLE 2 (comparison granularity): even with the discriminating channels
in scope, the snapshot-level argmax provably cannot birth a refinement.
Proof from the spec's own bounds: every present-evidence term in 3.1 is
bounded below by log(1 - w_e) >= -4.6 nats (at w_e = 0.99). GridCreatures
has two scene channels (light, noise). So putting them into S(K) moves
the incumbent by at worst -9.2 nats: +280 - 9.2 = +271 >> -8 = S(nu_K).
No placement of scene evidence in a SNAPSHOT-level score can close a
+170..+280 nat gap with a handful of bounded terms, because the gap is
built from evidence the true refinement SHARES with the incumbent (the
same creatures really are at the same distances at night). The
comparison must be restructured so that shared evidence CANCELS and only
discriminating evidence accumulates.

The architecture already contains exactly this restructuring -- for
concepts. The D4 cure (spec Section 6: frozen-null e-process, shadow
challenger, flip-time re-arbitration, encounter rollup) exists because
the concept-level argmax has the same property: a mature incumbent's
matched score can never lose to static novelty on a single sighting, so
identity doubt is accumulated sequentially and adjudicated over the full
record. OD-3 is the D4 absorption defect one level up, and the spec's
own Section 4 slogan ("same machinery one level up") was applied to
matching but NOT to the monitor-bifurcation-rollup channel: 4.2's
context monitor has no shadow, and its firing routes back to the 4.1
argmax instead of to a 6.3-style re-arbitration. This proposal completes
the port, plus the evidence-scope extension that gives the ported
machinery something to discriminate on.

--------------------------------------------------------------------------
## 1. Principle
--------------------------------------------------------------------------

Shared evidence must cancel: score the reserved context-novelty
hypothesis prequentially on the tenure's own record (a shadow context
that learns as it goes), where every channel both hypotheses explain
contributes only a bounded mixture tax and only discriminating channels
accumulate wealth -- and widen the context evidence scope so that
snapshot-global channels enter the context tier as context-scoped
ValueEdges (the tex's Context ~> Significance species generalized),
because a comparison cannot discriminate on evidence it never sees.

Both acquisition routes remain comparisons against a reserved generative
novelty hypothesis (binding ruling): the 4.1 snapshot argmax keeps nu_K
unchanged (it is the correct instrument for near-zero-overlap situations,
which ObjectWorld confirms works), and the new refinement route decides
via the 6.3 flip-time argmax in which, per the spec's own words,
"novelty enters as the shadow" -- the shadow IS exactly the structure
one-shot acquisition would create, evaluated on the record instead of on
one snapshot. No threshold test replaces any comparison; the monitor
boundary decides only WHEN to reopen (already sanctioned at the concept
tier), never WHAT to acquire.

--------------------------------------------------------------------------
## 2. Part I -- evidence scope: scene channels in the ontology
--------------------------------------------------------------------------

### 2.1 Where scene-level channels live

A channel is SCENE-LEVEL iff its extractor yields one measurement per
snapshot that attention does not bind to any token locus. This is a
property of the extractor -- part of the innate endowment, like sigma_f
and R_f, classification [D: measured] -- not a learned or hand-tagged
label. (In the current GridCreatures gym, light is stamped onto every
token as a per-token channel; the gym should emit it once per snapshot
as a scene measurement. That is the gym conforming to its own fiction --
ambient light is not a property of a creature.)

Ontology placement: a scene-level channel f gets

  Context ~> SceneChannel_f     (a ValueEdge)

generalizing the tex's already-sanctioned sculpted edge species
"Context ~> Significance" -- a context-level ValueEdge over a scalar
snapshot signal, datum-seeded per birth-table row 2 and sculpted by the
verbatim tex update. Significance is the existing precedent that a
context may carry a learned distribution over a snapshot-global scalar;
scene channels are the same species with a sensory rather than affective
signal. This does NOT violate the aggregation ruling: no
concept-context membership edge is created; concept membership remains
derived via relations; the context aggregates one more edge species
alongside its relationship nodes.

Equivalent reading (author may prefer it): a distinguished SCENE
PARTICIPANT -- the snapshot itself -- whose unary "ambient" relations
the context aggregates as ordinary Relationship nodes. The mathematics
below is identical under either reading; only the node bookkeeping
differs. Both are offered; the Significance-generalization is primary
because it introduces no fictitious participant.

Background side: per scene channel, a scene background node B^s_f --
presence Beta(1,1) sculpted once per snapshot (q^s_f), value base
measure G0 = Uniform(R_f), never sculpted -- exactly the row-1 birth
semantics. Pair counters (3.2, E2) extend to scene x scene and
scene x relation-key pairs so correlation weights cover the new terms.

### 2.2 Scoring construction (snapshot argmax, 4.1 extended)

Add to S(K), with identical 3.1 semantics:

  S(K) += sum over scene channels f observed with value x_f of
            w^s_f * G^s_e(x_f)

  G^s_e(x) = log[ w_e * (crit_e / q^s_f) * (St_e(x) / P0_f(x)) + (1 - w_e) ]

where St_e is the Student-t predictive of K's SceneChannel_f edge, P0_f
= 1/R_f (uniform density), w_e its provenance weight, and w^s_f the
3.2 correlation weight computed over the co-present scene channels and
relation keys. Expected-but-absent scene edges score the exact O_e of
3.1. Acquisition of a missing scene edge on a matched context is the
EDGE rung of the 5.1 ladder ("match succeeded but the snapshot contains
scene measurements with no edge on K -> edge, one-shot, journaled") --
liberal, safe, influence bounded by w_e.

Novelty side: UNCHANGED. The cancellation that makes the novelty
likelihood identically 0 holds for scene terms by the same algebra: the
fresh context's prior predictive on channel f is presence at q^s_f and
value at P0_f, term-for-term equal to the background denominator.

Two properties worth stating:

- For a channel present every snapshot, crit_e ~ q^s_f ~ 1, so the
  presence ratio contributes ~0: the presence of ambient light is
  correctly uninformative; only the learned VALUE distribution
  discriminates. A one-situation world therefore gets one broad scene
  edge and zero discrimination pressure from this extension.
- These terms are what let two EXISTING contexts with identical
  relational structure be told apart at snapshot cadence (Section 5.4
  below computes the day/night re-match arithmetic). They are necessary
  for re-match and for monitor evidence. By the Hole-2 bound they are
  NOT sufficient for birth -- that is Part II's job.

--------------------------------------------------------------------------
## 3. Part II -- birth: the context tier gets the full Section 6 channel
--------------------------------------------------------------------------

### 3.1 Context chains (the unit that restarts)

The concept-tier machinery is built on chains that END (encounters);
4.2's context monitor was ported without an ending, which is exactly why
per-tenure dedup exhausted and wealth froze at -0.36 forever. Define:

  CONTEXT CHAIN = one committed context spell intersected with one
  episode: a chain ends at tenure end (reassign/switch) OR at episode
  commit, whichever comes first.

At each chain start: the null is (re)frozen at K_act's last COMMITTED
state (this is not new freedom -- it is 6.1's masking rule verbatim:
"the null is the last committed state", and commits happen at episode
close); the shadow re-seeds empty; W restarts at 0; alpha_s0 is spent
per chain (amending the ledger's "spent per context tenure", which is
vacuous under eternal tenure; k chains <= k*alpha, stated honestly
exactly as 6.2 states it for restarts). Chain-unit dependence on the
episode boundary inherits declared open gap 7 -- flagged, not tuned.

This single definition cures the two staleness pathologies of eternal
tenure: a null frozen at tick 0 (degenerate) and a shadow with
kappa ~ n_max that can no longer represent "new sub-situation".

### 3.2 The e-process (6.1 ported, with the context substitutions)

NULL: K_act frozen at chain start, journal overlays masked (6.1).

CHALLENGER MIXTURE (predictable, weights and Z_mix frozen at chain
start): episodic successors of K_act at their tempered ledger masses
m_j = (a~_j + 1); the SHADOW -- a virtual context seeded empty, scoring
each event under its current state (background for first occurrences)
then updating by ordinary sculpting, virtual mass 1; the background
itself, virtual mass 1. Z_mix = sum_j m_j + 2, the full-population rule
of 6.1 (in GC today: no successors, Z_mix = 2, log Z_mix = 0.69 -- note
the concept-tier log-Z scale-honesty problem the audit flagged is MILD
here because the context population is small by construction).

EVIDENCE EVENTS, per chain, deduplicated: (a) first membership arrival/
departure per member concept; (b) first resolution per relation key,
plus one further increment per key when the outcome moves to a delta
bucket not already scored this chain (6.1(b) verbatim); (c) scene-
channel and relation VALUE readings: first reading per key, plus one
further increment per key when the value moves to a sigma_f-scaled
bucket not already scored this chain.

Rule (c) is the one generalization this proposal makes to 6.1's dedup:
the value-bucket refresh. It is the same principle as (b) applied to
levels instead of deltas -- "distinct surprises still accumulate; dwell
contributes exactly once": a value that has MOVED to a new level is a
distinct surprise; a value sitting still is one. The bucket width is
the extractor's own granularity (sigma_f / Delta_f, [D: measured]), the
same granularity (b) already uses for delta buckets -- no new constant.
Without (c), a slow ramp is invisible: its per-tick delta is sub-noise
(0.025 per tick against sigma_f = 0.02, ~1 deduped delta-bucket event),
and the LEVEL, where the evidence actually lives, would score exactly
once per chain (+2.7 nats, under every boundary). This is not a
context-specific patch; it repairs the same blindness for concept-tier
slow drifts and should be adopted at both tiers.

PRE-COMMIT SPENDING (the context reading of 6.1's "pre-commit features
are spent evidence"): every key resolved in the snapshot that commits
the chain is spent -- it chose the null -- and updates the shadow
without scoring. In GC all ~14-16 pooled relation keys resolve every
snapshot, so the whole relational readout is spent at chain start and
the monitor does NOT begin each chain with a -100 nat first-occurrence
hole. Spent evidence returns at re-arbitration, as at the concept tier.

INCREMENT per event o (6.1 verbatim, correlation-weighted):

  W += w_corr(o) * ( log[ (sum_j m_j e^{r_j(o)} + e^{r_sh(o)} + 1) / Z_mix ]
                     - r_K0(o) )

with r_X(o) the 3.1-semantics log-ratio of hypothesis X against
background (scene and relation values through their Student-t
predictives; membership events through the count-ladder terms), and
w_corr from the pair counters (3.2's "applied uniformly to monitor
increments"). Validity: E_null[e^increment] <= 1 under the frozen
normalizer rules of 6.1; Ville applies; FIRE at

  W >= max(0, log(1/alpha_s0) - log(1 + |v|/v0))     (6.2 unchanged)

Core arithmetic of the cure, stated once: on a channel the shadow has
learned to parity (r_sh ~ r_K0 = r), the increment is
log[(e^r + 1)/Z_mix] - r ~ -log Z_mix + log(1 + e^{-r}) ~ -0.69 in GC,
BOUNDED REGARDLESS OF r. The +5..+9 nats per shared relation
measurement that build the incumbent's +280 static margin enter this
comparison as at most a -0.69 bounded tax per deduped event. Shared
evidence cancels; the +170..+280 nat wall is simply not present in the
instrument that decides birth.

### 3.3 Firing: flip-time re-arbitration (6.3 ported)

On firing, assemble the chain's full record R (all snapshot events since
chain start, including spent pre-commit evidence, which returns here)
and score exactly, from scratch:

  Cand = {K0 frozen} u {episodic successors} u {IndexRetrieve(R)}
         u {shadow}
  S(X) = log(m_X) + sum over o in R of r_X(o);   X* = argmax S

1. X* = existing context K' -> REASSIGN: tenure ends, K' becomes K_act,
   K0's chain-tagged journal overlays are downdated exactly, R replays
   into K' with ordinary sculpting, K' takes the ledger attendance.
   This is how dawn returns the agent to the day context with NO new
   structure, and how a wrongly-rematched night snapshot gets refiled
   to an existing night context instead of spawning a duplicate.
2. X* = shadow -> BIFURCATE: materialize the shadow as a new Context
   node -- born as the prequential posterior of the record (richer than
   birth-table row 6: pooled relation edges with kappa ~ record length,
   count ladders, scene edges, episodic + action edge from the
   predecessor), with the 5.3 certificate: it out-predicted the frozen
   incumbent by >= log(1/alpha_s(v)) nats on real data before existing
   as structure. Same journal cleanup of K0.
3. X* = K0 -> RETAIN, with the anti-absorption backstop of 6.3: events
   where the shadow out-predicted the frozen null stay instance-only;
   monitor restarts.

Same-tick discipline is unchanged (context first -- already the rule).
Contexts re-match as themselves afterward (ruling #10): the bifurcated
context is an ordinary node in the 4.1 argmax, discriminated at
snapshot cadence by the Part I scene terms.

### 3.4 The robust route: the context rollup (6.5 ported)

Chains bounded by episodes may end sub-boundary (a gentle dusk inside a
short episode). Port 6.5 unchanged: at chain end, terminal wealth W_end
rolls into a per-context e-process,

  W_K += log[ (1 - p_new|X) + p_new|X * e^{W_end} ]

(hedge weight = the reused novelty prior, [D], no new constant).
Crossing log(1/alpha_s0) triggers the RETROSPECTIVE SPLIT TEST of 6.5:
the 8.3 merge machinery run in reverse over the context's retained
snapshot records, partition seeded by positive-terminal-wealth chains
vs the rest, split iff Lambda > theta_m + eta (existing boundary), new
context materialized by record replay with the population-level
certificate. This is the mule-among-horses channel, and day-vs-night is
literally the context-tier mule: recurring, sub-boundary-per-encounter,
high-share discriminating evidence. Fixation condition (ledger):
share * (e^{W_end} - 1) > 1.

--------------------------------------------------------------------------
## 4. Worked example: day-vs-night in GridCreatures, measured magnitudes
--------------------------------------------------------------------------

Operating point (from the gym source and the audit): light range
R_f = 1.0, sigma_f = 0.02 (gridcreatures.py channel table); day plateau
~0.85, night ~0.10, dusk ramp ~30 ticks; a second scene channel (noise)
with similar geometry; incumbent margin +172..+280 nats, all relations;
S(nu_K) = -5..-9; ~14-16 pooled relation keys, ~30 measurements per
snapshot at +5..+9 nats each; alpha_s0 = 1e-3 (boundary 6.91 nats);
Z_mix = 2 (one context, no successors); GC lattice quantization: dist
1.0, speed 1.0 (waivers).

### 4.0 Why the static argmax still keeps one context per snapshot --
### correctly

At any single night snapshot, S(K_inc) with scene terms ~ +280 - (two
bounded wrong-value terms, >= -4.6 each) ~ +271 >> S(nu_K) ~ -8. The
snapshot argmax keeps K_inc, AND THAT IS THE RIGHT ANSWER to the
question it asks ("is this snapshot better explained by K_inc than by a
context drawn fresh from background?" -- yes, overwhelmingly: the
spatial structure is genuinely shared). Birth is not this argmax's job;
no bounded evidence-scope fix could make it so (Hole 2 bound). The
snapshot argmax's new job is discrimination among existing contexts
(4.4 below); birth goes through the chain machinery.

### 4.1 Within-chain route: the first dusk

Chain commits mid-day (episode commit): null = K_inc frozen with its
light SceneChannel edge sculpted over previous cycles, predictive
~ Student-t(mu = 0.5, scale = 0.35) (diurnal spread; beta accumulates
the day/night squared deviations). Pre-commit spending covers the full
relational readout: no first-occurrence hole; W starts near 0.

Day phase drift (null-conforming): spatial value/delta bucket events.
Deltas live in ~3 lattice buckets per key ({-1,0,+1}), values in ~10;
shadow reaches parity within a few snapshots (kappa small, values
recur), so each event costs ~ -0.69 (the Z_mix tax), correlation-
weighted by w_corr ~ 1/(1 + 13 x 0.5) ~ 0.13 (the ~14 keys are one
spatial configuration -- this is 3.2's design intent made load-bearing
again). Cumulative day drift: roughly (-30..-100) x 0.13 ~ -4..-13
over the chain, mostly early (buckets exhaust).

Dusk ramp: light traverses 0.85 -> 0.10; at sigma_f granularity that is
~35 value buckets, each a deduped event under rule (c). Early-ramp
buckets score ~0 (0.4 is unsurprising under scale 0.35: St(0.4)/P0
~ 1.1). From |x - 0.5| > ~1 scale unit the increments turn positive;
by the night plateau: r_K0(0.10) = log[0.99 x St_0.5,0.35(0.10) + 0.01]
= log(0.99 x 0.595 + 0.01) = -0.51; shadow after 3 night-level readings
has NG ~ (0.10, 3, 3, floored), predictive scale ~ 0.023, St(0.10)
~ 16.4, r_sh = log(0.99 x 16.4 + 0.01) = +2.79; increment =
log[(e^{2.79} + 1)/2] - (-0.51) = +2.67. Summing over the ~12 buckets
past one scale unit at a rising +1..+2.7 each: light alone ~ +20; noise
similar; light-noise correlation (rho0+ ~ 0.7) weights each at ~0.59:
scene total ~ +24.

Sup-W ~ -4..-13 + 24 ~ +11..+20 > 6.91: FIRES during the ramp or early
night. Compare the status quo: wealth frozen at -0.36 forever.

### 4.2 Flip-time re-arbitration -> BIFURCATE

Record R = the chain (mid-day commit through early night). Scores:
spatial relations -- shadow at parity minus early-maturity deficit,
net ~ -3..0 vs K0; scene channels -- shadow beats the frozen null by
+2..+3 on each of the ~24 scored level events ~ +55; mass gap
log(m_K0 + 1) - log(1) <= Delta_max = 3.92 (ledger). No existing rival
discriminates. S(shadow) - S(K0) ~ +48..+55: BIFURCATE. K_night is
born as the materialized shadow: pooled relation edges near-mature
(kappa ~ chain length), count ladders from the record, light edge
(0.10, tight), noise edge, episodic dusk edge from K_day. Certificate:
>= 6.91 nats of out-prediction on real data.

### 4.3 Rollup route (if the within-chain route falls short)

Suppose gentler geometry caps sup-W at +3 (sub-boundary) and chains end
at episode commits. Night-straddling chains (share ~ 0.5 of chains in a
day-cycle world) end with W_end ~ +3: rollup factor log(0.98 + 0.02 x
e^3) = +0.32 (at p_new|X = 0.02); day-only chains cost log(1 - p_new)
~ -0.02. Fixation condition: 0.5 x (e^3 - 1) = 9.6 > 1 -- robustly
positive drift, +0.30 per chain-pair; W_K crosses 6.91 after ~46 chains
(~23 day cycles at 2 chains/cycle; GC runs contain 40-100 episodes).
Retrospective split test: seed = snapshots of positive-W_end chains
(night-heavy) vs rest; the conjugate Lambda is dominated by the
light/noise marginals (bimodal vs split-unimodal: whole nats per
retained snapshot); split clears theta_m + eta; K_night born by record
replay. Either route ends with the same structure; the rollup is the
guarantee, the within-chain route is the fast path.

### 4.4 Post-birth re-match, and the no-churn pattern

Second night, snapshot argmax: S(K_night) - S(K_day) = relations
(replayed record, near-parity: -3..0) + count ladders (~0) + scene
(light +2.6 vs -0.5, noise same, correlation-weighted: ~ +3.7) + prior
gap (>= -3.92, less once a~_night > 1) + transition (dusk edge exists
from birth: ~0 or positive). Net ~ -3..+3: honestly marginal on the
first re-encounter. The backstop is exactly 6.4's second-cat pattern
one level up: if K_day wins the night snapshot, its chain monitor
re-accumulates the same +2.4/bucket scene evidence, fires within the
ramp, and re-arbitration now finds the EXISTING K_night in Cand --
r_{K_night} beats both the frozen K_day and the younger shadow on the
record -> REASSIGN, no duplicate, K_night's ledger mass grows. Third
night: K_night wins on sight. Churn is one extra flip on early
re-encounters, bounded by the same argument that bounds it for cats.

--------------------------------------------------------------------------
## 5. Non-explosion in a one-true-situation world
--------------------------------------------------------------------------

Four independent guards, all existing machinery:

1. e-process validity: increments satisfy E_null[e^inc] <= 1 under the
   6.1 normalizer rules (frozen full-population Z_mix; unmaterialized
   components only understate wealth). Ville: P(within-chain fire)
   <= alpha_s0 = 1e-3 per chain; a 20k-tick GC run has ~40-80 chains ->
   expected false fires ~ 0.04-0.08 per run.
2. Even a lucky fire RETAINS: at re-arbitration the shadow must beat
   the incumbent on the ENTIRE record -- including all the relational
   structure the incumbent fits at maturity (the shadow pays its
   learning-curve deficit there) -- plus the mass gap. One-situation
   data give it nothing to win with.
3. The rollup drifts DOWN under the null: W_end is almost surely
   negative for adequate chains, each contributing ~ log(1 - p_new)
   ~ -0.02; the fixation condition requires a RECURRING positive-
   terminal subpopulation, which noise cannot supply.
4. The scene terms themselves create no pressure: presence part ~0
   (crit ~ q ~ 1); a one-situation world sculpts one unimodal scene
   edge whose value term is +2..+3 FOR the incumbent and exactly 0 for
   novelty (base-measure cancellation). Rearrangement-heavy worlds are
   untouched relative to status quo: the nu_K route is unchanged, and
   ObjectWorld's working context acquisition (fresh rosters, ~0
   overlap) behaves identically.

Constants audit -- nothing new: value-bucket width = sigma_f/Delta_f
[D: measured, the granularity 6.1(b) already uses]; alpha_s0 [F,
existing, now spent per chain -- amended spending unit, declared];
Z_mix rule [D, 6.1]; rollup hedge = p_new [D, reused]; split boundary
theta_m + eta [D, existing 8.3]; correlation weights [D under the
equicorrelation model, existing]; chain unit inherits the open episode
boundary (gap 7) -- a declared open dependency, not a tuned number.

--------------------------------------------------------------------------
## 6. Ruling compliance
--------------------------------------------------------------------------

- COMPARISON ruling: both routes decide by argmax against a reserved
  generative novelty hypothesis. Snapshot route: nu_K, unchanged.
  Refinement route: the shadow in the 6.3 flip argmax ("novelty enters
  as the shadow" -- spec text), which is exactly the structure one-shot
  acquisition would create, scored on the record. The rollup's split
  test is the 8.3 comparison run in reverse. The monitor boundary
  decides WHEN to reopen, never WHAT to acquire -- the same division
  the author already accepted at the concept tier (5.1's ladder line:
  "cross-time identity failing (monitor fires) -> re-arbitration").
- Ruling #10 (contexts re-match as themselves): strengthened -- born
  contexts are ordinary re-matchable nodes, and tenures now actually
  END, which re-matching as oneself presupposes.
- Aggregation ruling: no concept-context membership edges; membership
  stays derived via relations; SceneChannel edges parallel the tex's
  sanctioned Context ~> Significance ValueEdge (or, equivalently, unary
  relations of a distinguished scene participant -- author's choice).
- No categorization-literature import: the mathematics is sequential
  analysis (test martingales, Ville's inequality) and conjugate
  likelihood ratios, all already in the spec.

--------------------------------------------------------------------------
## 7. New failure modes, and how to detect them
--------------------------------------------------------------------------

1. CONTINUUM BANDING. A world with smooth, non-recurring drift in a
   scene channel (no discrete situation types) can bifurcate contexts
   along the continuum: each chain's shadow fits the local level,
   fires, splits. The retrospective-split Lambda guards the rollup
   route (a continuum partition gains little marginal likelihood), but
   the within-chain route can still band, and contexts currently have
   NO merge machinery (spec 4.2's own open item) to repair it. This
   proposal makes that gap load-bearing: the 8.3 merge port to
   contexts (near-spawn test partner = the flip-time runner-up, same
   rule as concepts) should ship as companion work. DETECT:
   context_creation_rate not falling; pairwise scene-edge predictive
   overlap between contexts high (same statistic the merge test uses).
2. DRIFT-BUDGET INSENSITIVITY. The value-bucket refresh (rule c) makes
   null-adequate wandering channels COST wealth (~ -0.69 per new
   bucket, correlation-weighted). This cannot ratchet false fires
   (increments under the null have negative drift by construction) but
   it can bury genuine evidence in high-entropy worlds: chains whose
   negative budget exceeds the discriminating gain never fire and must
   fall back to the rollup. DETECT: log per-chain drift decomposition
   by channel; W_end distributions clustered deep-negative while
   context ARI stays 0 indicates the budget is eating the signal.
3. CROSS-TIER DOUBLE COUNTING. If a scene channel also leaks into
   token extractors (as light does in the current GC gym), the same
   world event is scored at both tiers. The two argmaxes are separate
   decisions so no validity break, but context-tier evidence is
   inflated. DETECT: rho0 rows between scene channels and member
   feature types (requires the extended pair counters); fix the gym to
   emit scene channels once per snapshot.
4. EPISODE-BOUNDARY COUPLING. Chain = tenure x episode inherits IC-1's
   500-tick valve in single-context worlds (audit finding 5.3). If
   episodes greatly exceed the situation dwell time, the shadow sees
   both phases and W_end deflates (the shadow becomes the mixture);
   if episodes are much shorter than a dusk, per-chain evidence
   shrinks and the rollup carries everything (slower, still sound).
   DETECT: W_end distribution as a function of episode/cycle-length
   ratio; sensitivity run varying the valve.
5. EARLY-LIFE FALSE FIRES (misspecification channel, 6.2's declared
   gap 3, now also at the context tier): young contexts fire above
   alpha_s0; each firing costs one re-arbitration and normally
   RETAINS. Self-limiting, but a throughput cost. DETECT: context
   monitor fire rate should fall with context age/tenure count.
6. FIRST-RE-ENCOUNTER FLIP CHURN. Single-channel discrimination
   (+2.6) does not clear the worst-case prior gap (Delta_max = 3.92),
   so early re-encounters may initially mis-match and correct via
   REASSIGN (Section 4.4). Bounded, but real work. DETECT: context
   reassign count per re-encounter, should fall to ~0 as ledger mass
   accumulates.

--------------------------------------------------------------------------
## 8. Implementation sketch (against tmp/gym-experiment/src)
--------------------------------------------------------------------------

Every piece mirrors an existing concept-tier function in this codebase;
this is a port, not new engineering. Estimated effort: days.

- gyms/gridcreatures.py: move light (and add noise) from the per-token
  channel table to a per-snapshot scene dict; gym_api.ExtractorSpec
  gains binding = "token" | "scene" ([D: innate endowment]).
- background.py (Background): scene-channel presence counters and
  q_s(ftype) alongside q_f; extend the pair counters behind
  rho0_plus/token_weights to scene x scene and scene x relation keys.
- contexts.py (ContextNode / ContextMatcher): scene_edges dict of
  ValueEdge on the context node; argmax_context adds the G^s_e terms
  via the existing _edge_terms helper; _relation_terms untouched.
- acquisition.py: acquire_scene_edge sibling of acquire_relation_edge
  (5.1 edge rung, birth-table row 2); acquire_context seeds scene
  edges datum-first (row 6 extension).
- contexts.py (ContextMonitor): replace the flat per-tenure
  accumulator with the monitors.IdentityMonitor construction (frozen
  null at chain start via the journal's committed-state masking;
  shadow = a virtual ContextNode grown by the ordinary sculpt path;
  mixture over episodic successors + shadow + background with frozen
  Z_mix; dedup sets keyed (kind, key, bucket) implementing rules
  (a)/(b)/(c); pre-commit spending = the committing snapshot's keys).
- learner.py: chain lifecycle -- close the context chain at episode
  commit or tenure end; roll W_end into a new ContextRollup mirroring
  monitors.ConceptRollup; reset null/shadow/W.
- monitors.py: rearbitrate_context mirroring rearbitrate() and
  _materialize_from_records() with ContextNode substitutions; retain
  backstop reuses the shadow-favored-channel journal tags.
- merge.py: retrospective split for contexts reuses the existing
  reverse-merge Lambda path that ConceptRollup firing uses.
- journal.py: context sculpts already journaled for rollback; tag
  entries with chain id (mirrors chain-tagged concept overlays).
- analysis.py / harness metrics: context_monitor fire rate, context
  reassign/bifurcate counts, W_end histograms, per-channel drift
  decomposition, pairwise scene-edge overlap.

Concept-level matching is untouched: scene channels are snapshot-bound
and never enter token scoring; all changes are additive at the context
tier plus the (recommended, separable) value-bucket dedup refresh at
the concept tier.

--------------------------------------------------------------------------
## 9. Author rulings this proposal requires
--------------------------------------------------------------------------

1. Context ~> SceneChannel ValueEdge species (generalization of the
   tex's Context ~> Significance), or the equivalent distinguished
   scene participant reading -- placement of snapshot-global channels
   in the ontology.
2. The full Section 6 channel at the context tier: context chains
   (tenure x episode), shadow challenger, flip-time re-arbitration
   with retain/reassign/bifurcate, context rollup with retrospective
   split; alpha_s0 spending amended from per-tenure to per-chain.
3. The value-bucket dedup refresh (rule c) as a generalization of
   6.1(b), at both tiers.
4. Context merge machinery (8.3 port) promoted from open item to
   required companion -- this proposal makes it load-bearing against
   continuum banding.
