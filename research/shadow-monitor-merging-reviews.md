# Shadow Monitors for Merging -- Adversarial Reviews

Reviews of research/shadow-monitor-merging-draft.md, pass-numbered.
Each pass re-derives the mathematics independently, checks every quoted
measured figure against the audited campaign record, and checks
consistency against author rulings #10-#13, the identity-monitor
architecture, and the existing abstraction/consolidation design draft.
ASCII only.

==========================================================================
## PASS 1 (2026-08-04)
==========================================================================

VERDICT: NOT APPROVED. The direction is strong, the empirical grounding
is accurately quoted, the ruling compliance is genuine, and the
document is well written for the author -- but the mathematical core
has one definitional fault that invalidates several headline claims as
stated, the recommended shadow form breaks the document's own central
anti-merge case for young pairs, the day/night no-re-merge argument
does not use the monitor's own arithmetic, two of the three promised
verdicts have no constructed instrument, and one context-tier cure
contradicts the document's own mutuality requirement. All are fixable
within the design's own idiom; none requires abandoning the direction.
Six major findings, then minors, then what was verified correct.

--------------------------------------------------------------------------
### MAJOR 1. The band as defined makes the directional nulls (almost)
### empty; the Ville certificate does not attach where the draft
### claims it; "differences at or above the band never fire" is false
--------------------------------------------------------------------------

Section 2.3 defines the band as "the running mean of |d| over strictly
past events" -- the UNCENTERED mean absolute differential. Section 2.6
then computes with "the mean absolute deviation of the CENTERED
differential" (0.798 sd). These are the same quantity only at drift
zero. The difference is not cosmetic; it decides what the null
contains.

Under the 2.3 definition, Delta_t converges to E|d|. For every law,
E|d| >= E[d], with equality if and only if d is one-signed almost
surely. So the null of W_plus, "E[d | past] >= Delta_t at all times",
is satisfied only by laws in which A out-predicts B on essentially
EVERY single event. Any noise -- one occlusion blip where B scores
better -- takes the law out of the null. Consequences, each re-derived
numerically (exact Gaussian E|d| for standardized drift rho, unit
sd[d], boundary 6.91):

  rho = 0.5    gap E|d|-E[d] = 0.396   growth 0.078   t* ~ 100 events
  rho = 0.798  gap 0.241                growth 0.029   t* ~ 240 events
  rho = 1.0    gap 0.167                growth 0.014   t* ~ 500 events
  rho = 1.743  gap 0.033                growth 5.4e-4  t* ~ 13,000

(a) "Differences at or above the band never fire" (2.6) is false: a
pair AT the band fires W_plus in ~240 events; even the 3.2
opposite-behavior pair (rho = 1.74) fires it in ~13,000 events. The
expected payoff E[Delta_t - d] = E|d| - E[d] is strictly positive for
every noisy law; W_plus grows under ALL of them, only at varying
rates. The band chases the drift.

(b) The 3.2 claim "the directional null is TRUE, so W_plus has
nonpositive expected growth" is false: E[d] = 6.1 < E|d| = 6.22, the
null is false, expected growth is +5.4e-4. What actually protects the
3.2 pair is ONE corner, the guard: m_B ~ -4.3 (recomputed; the draft
says -3.8) makes the null of W_0B true, so Ville applies THROUGH THE
GUARD. "Two independent blocking corners" is one blocking corner plus
one slow leak.

(c) Therefore the declared error rate protects exactly the pairs for
which at least one guard null is true -- i.e. pairs where one side
fails to beat the fallback. A genuinely different pair where BOTH
sides beat the fallback (mild behavioral divergence on a channel with
a strong shared margin -- precisely the day/night regime-channel
regime, and any fine-sensor channel with log(R/s) large) sits in NO
null, gets NO Ville bound, and consolidates at the gap rate above.
The honest statement is: hard exclusion comes only from the guards;
everything else is growth-rate separation (0.318/event for
interchangeable vs 1e-2..5e-4 for band-scale differences), a
timescale argument, not an error-rate argument.

THE FIX exists inside the draft's own idiom: pin the band to the
CENTERED mean absolute deviation -- the running mean of |d - dbar|
with dbar the running mean of d (both previsible). Then "drift >=
band" is a satisfiable null (any rho >= 0.798 law is in it), W_plus
is a genuine supermartingale there, "at or above the band never
fires" becomes true, and the 2.6 arithmetic is unchanged at drift
zero. Section 2.3's text, SM-2, and every claim in 2.6/3.2 must then
be restated on the centered definition; the notes' own 7.4
(band 0.896 at rho = 0.5, t* ~ 110) and the draft's 2.6 formula
((0.798-rho)^2/2, t* ~ 170) currently disagree because one inflates
the band under drift and the other does not -- the draft quotes
"~110-170" spanning its own inconsistency. Note the centered fix
changes the declared semantics slightly: sub-band merges become
SLOWER than the uncentered arithmetic suggests, and the aggregate
dilution problem of MAJOR 3 remains.

--------------------------------------------------------------------------
### MAJOR 2. The recommended prequential overlay (SM-4) destroys the
### opposite-behavior anti-case for young pairs; the worked 3.2
### numbers silently assume a shadow that does not learn
--------------------------------------------------------------------------

Section 2.1 adopts the prequential overlay: B's shadow is seeded from
B's committed state and UPDATES BY ORDINARY SCULPTING on every
stream_A event it scores. Section 3.2 then computes B's margin on
stream_A as -3.8 nats/event -- the margin of B's COMMITTED predictive
(mu_B = -0.14 scoring truth +0.14). But the overlay does not hold
that predictive: sculpting from kappa_B ~ small, the overlay's mean
moves to the stream it is scored on. Worked: B young (kappa = 5,
mu = -0.14) scoring stream_A (truth +0.14, s = 0.08): after n events
mu_overlay = (5*(-0.14) + 0.14n)/(5+n) -- within ~20 events the
overlay tracks +0.08..+0.10 and its margin over fallback turns
POSITIVE; the per-event differential decays like 1/n; the cumulative
anti-equivalence evidence is the bounded cold-start gap ("a few nats
total", the draft's own words in the other direction). So for a
YOUNG-YOUNG pair with genuine 3.5-sigma behavioral separation:

  - W_plus/W_minus: drift decays to ~0, both grow at ~0.3/event after
    the transient;
  - guards: both overlays beat fallback once tracking (margins ~+1.8);
  - all four corners clear in ~40 events per stream: the pair the
    draft says "MUST NOT merge" CONSOLIDATES.

The 3.2 protections all evaporate under the adopted shadow form: (1)
nonpositive W_plus growth -- gone once the overlay tracks (and wrong
anyway, MAJOR 1); (2) guard collapse -- gone (the overlay beats
fallback); (3) challenge-death bookkeeping -- unconstructed (MAJOR 4).
The measured mimic kind (appearance-identical, behavior-distinct) at
young age is exactly this case: the monitor would merge it, and the
split machinery would then have to re-split it -- a new churn cycle at
~t* period, the disease this document exists to cure, reintroduced at
the young ages where F14 motivated the overlay.

What actually protects mature pairs is SCULPTING INERTIA: a mature
committed state (kappa in the hundreds) cannot track a foreign stream
within the firing horizon, so the mature-incumbent-vs-young-child and
mature-mature cases keep persistent differentials. That load-bearing
role of kappa is stated NOWHERE in the draft, and it fails exactly for
young-young pairs. The frozen alternative walls young true duplicates
(the measured ~+10-nat founding-grain artifact); the overlay merges
young true sub-kinds. NEITHER pole works; this is a genuine open
design trade (overlay with an inertia floor? frozen for behavior
channels, overlay for features? a minimum-age gate priced in
evidence?) that must be surfaced in SM-4 as a dilemma with the trade
stated, not adopted as a recommendation whose failure case is
unrecorded. The draft's 3.2 must be re-worked under whichever form is
adopted -- as written its numbers are computed under the form the
draft rejects.

--------------------------------------------------------------------------
### MAJOR 3. The day/night no-re-merge argument (4.4 Phase 2) does not
### use the monitor's own arithmetic, and by that arithmetic the
### divergent channels plausibly sit BELOW the band
--------------------------------------------------------------------------

Phase 2 argues: divergent regime channels contribute "roughly 3-24
nats of differential per cycle AGAINST equivalence... The differential
is not a mean-zero walk... The hover verdict CANNOT fire, forever."
Cumulative signed nats per cycle is not a quantity the construction
consults. The wealths bet band-relative, per event. Three defects:

(a) AGGREGATE DILUTION. The pair-level differential mixes many
shared-relational events (drift ~0, small |d|) with few regime events
(drift ~0.5-1). Shared events inflate the band/variance without
adding drift, so the aggregate standardized drift is far below 0.798
and the aggregate four-wealth verdict CAN fire. Worked at the draft's
own magnitudes (say 20 regime events at +0.75 and 50 shared events at
|d| ~ 0.1 per cycle per stream): aggregate drift ~0.21/event, band
~0.29/event, growth ~0.02/event -> the pair-level verdict fires
within a few hundred events, i.e. a handful-to-tens of cycles. This
is the draft's own 2.8 trap (ii) (compensating/diluting channels)
operating at the aggregate level; per-channel certificates were
introduced to cure exactly this, but Phase 2 stakes its conclusion on
the aggregate differential anyway.

(b) THE REGIME CHANNELS THEMSELVES MAY BE SUB-BAND. For Gaussian
value channels, cross-prediction on the home stream gives drift
k^2/2 and sd[d] = k at separation k*sigma, so rho = k/2: drift of
0.5-1 nat/event corresponds to rho ~ 0.5-0.7 -- BELOW 0.798. Under
the draft's own declared semantics ("sub-band persistent differences
ARE consolidated, priced by time"), the day/night regime channels
consolidate in a few hundred channel events. Only if the regime
outcomes are sharply bimodal (sleep vs move: near-one-signed d, rho
large) are they above-band. The draft never computes rho for the
regime channels; the conclusion currently rests on a quantity
(cumulative nats) the instrument ignores. This must be worked: the
answer is genre-dependent, and for the measured world (night-movers
at speed ~0 by day) it is probably favorable -- but that is a
computation the draft owes, not a "cannot fire, forever".

(c) WHAT ACTUALLY BLOCKS FULL MERGE is the execution rule: at a
pair-level fire, regime channels are not certified SHARED (their
per-channel wealths lag or never cross), so execution is HOIST WITH
OVERRIDES -- which is Phase 4's correct outcome arriving by a route
the draft does not acknowledge (a "spurious" pair-level fire followed
by rescue-by-partition). The protection should be attributed where it
lives: OPEN-defaults-to-override and the all-exercised-SHARED
condition on full merge. And the residual leak must be stated: under
the uncentered band (MAJOR 1) even a sharply divergent channel
certifies SHARED on long horizons; whether monitor decay (2.9)
outruns that leak is exactly the kind of clock question the draft
elsewhere flags -- here it is load-bearing and unflagged.

Phase 2's genuinely correct piece -- two duplicate night contexts
merge at ~30 events -- verifies (drift ~0, band ~0.27, scale-free
rate). The asymmetry claim ("the same instrument separates the two
cases") survives in a weaker, timescale-and-execution form; the
"forever" claim does not.

--------------------------------------------------------------------------
### MAJOR 4. Challenge-death and DIVERGENT certification have no
### constructed instrument; the monitor's closure rule is undefined
--------------------------------------------------------------------------

The draft promises three long-run outcomes (1.2), per-channel states
SHARED/DIVERGENT/OPEN (2.8), and lifecycle closure on "directional
fire" (2.9, SM-13: "challenge death is a verdict"). But the only
constructed tests are the four wealths, and each of them REJECTS a
corner of "materially different or useless". None of them certifies
"A materially better here":

  - W_minus crossing rejects "B materially better" -- but W_minus
    also crosses on every interchangeable pair (it is one of the four
    required for consolidation). Its crossing cannot mean "challenge
    dead" without an additional rule distinguishing "W_minus crossed,
    W_plus lagging" from "both en route" -- and no such rule with
    declared semantics is given. Any rule of the form "W_minus
    crossed while W_plus below X" introduces X.
  - The 2.8 DIVERGENT state ("its directional wealth cleared the
    boundary (one side materially better here)") conflates
    not-(B-better) with A-better. In 2.4's anti-case the thing that
    actually fires fast is the GUARD collapse, which is a different
    event (and wealth decay toward zero is not a stopping verdict
    with an error rate either -- an e-process near zero may recover).
  - Under the centered-band fix of MAJOR 1, a genuine divergence
    instrument IS constructible (bet d - Delta_t against the null
    "E[d|past] <= +Delta_t"; grows exactly when drift exceeds the
    band) -- the symmetric completion the draft needs and never
    builds. Under the uncentered definition it is impossible
    (drift > E|d| is unsatisfiable), which may be why it is absent.

Until this instrument exists: challenge-death "certificates" (1.2,
5) are unbacked; the DIVERGENT rows of the execution rule (2.8) and
of the day/night and sub-kind walkthroughs have no defined trigger;
and monitor closure (2.9) is undefined, which matters because an
unclosed monitor keeps leaking toward consolidation at the MAJOR-1
gap rate. This needs its own register entry; SM-10 and SM-13
currently assert the states and the verdict without the test.

--------------------------------------------------------------------------
### MAJOR 5. The context-tier monopoly cure contradicts the draft's
### own mutual per-stream requirement
--------------------------------------------------------------------------

Section 5 (monopoly face): "the deposed predecessor still SCORES as
runner-up on the monopolist's tenures... True duplicate -> hover ->
consolidate (the abandoned predecessor folds in)". But under monopoly
the predecessor takes NO commits -- stream_B is EMPTY -- and SM-5
requires all four wealths over the boundary ON BOTH STREAMS. The
draft's own Section 7.2 states the consequence: "a rare structure's
stream starves its quadruple and the min never fires." The monopoly
face is the extreme of that case (zero, not rare), so the advertised
cure cannot fire by the document's own rule. The accretion face is
fine (commits spread across blobs); the monopoly face needs either an
honest downgrade ("the monitor does not cure serial monopoly; the
hoist path may, if some rule supplies stream_B") or a principled
one-sided variant for zero-traffic members -- which must then survive
the 2.4 opposite-values anti-case that motivated mutuality, and the
fresh-evidence rule (the predecessor's only stream is its
pre-deposition history). As written, Section 5 sells a verdict the
construction cannot reach.

--------------------------------------------------------------------------
### MAJOR 6. The WHEN/WHAT boundary leaves the record wall a way back
### in: can the retained three-way arbitration return "keep separate"
### at an equivalence fire?
--------------------------------------------------------------------------

Section 6.1 retains "the one-shot exact re-arbitration over the
retained record (unchanged)" as the WHAT, and says the existing
three-way record comparison "survives as this arbitration -- its
parent-with-children hypothesis becomes the middle verdict evaluated
when an equivalence monitor fires". The three-way comparison's verdict
set is {separate, pooled, parent-with-children}. If, at an
equivalence fire on the measured true-duplicate pair, the arbitration
re-scores the retained records, then the +160-nat behavioral wall --
which lives in those records -- votes again, H_sep wins, and the
monitor's verdict is overridden by exactly the snapshot evidence the
whole design exists to dethrone. That is the 6.2 disagreement loop
(one mechanism certifies what another erases) reborn at the
trigger/arbitration seam, and it would also hollow out the 3.1
headline ("the record wall never enters") and the 3.4 DECISION-16
resolution ("stored behavioral summaries stop being sameness evidence
at all" -- not if arbitration still scores them). The split side is
explicitly allowed this override (re-arbitration can RETAIN against a
fired monitor); the draft never says whether the merge side is.

Required pin, either way: (a) at an equivalence fire the record
algebra chooses only AMONG consolidation shapes (merge vs hoist vs
partition detail, seeded by the per-channel certificates) and cannot
return "separate" -- in which case say so and say why the asymmetry
with the split side is principled (the monitor's per-channel
certificates already did the sep-vs-pool work on forward evidence);
or (b) it can return "separate" -- in which case the wall immunity
claims must be withdrawn and the churn analysis redone. Related
wording gap: Section 8's SUPERSEDED list names the merge and
dissolution triggers but not the existing design's HOIST trigger
(H_part winning the record comparison at co-activation), which
SM-1(a)'s "no snapshot comparison ever fires a structural revision"
also supersedes; the conservative-alternative sentence implies this
but the list does not state it.

--------------------------------------------------------------------------
### MINOR FINDINGS
--------------------------------------------------------------------------

m1. PER-CHANNEL ALPHA ACCOUNTING. SM-7 budgets per opened MONITOR,
but 2.8 lets per-channel certificates carry structural consequences
(early hoist on certified-SHARED excess wealth; override placement),
and channels multiply tests per monitor. Either the linear accounting
should count channel certificates, or the early-hoist path should be
scoped to the pair-level boundary. Currently the family-wise claim
undercounts.

m2. BAND STALENESS. The band accumulator is a running mean over all
past events with no decay/window stated. A young pair's noisy
transient (which SM-4's own cold-start argument guarantees) inflates
the band permanently; a matured pair's later drift of half the STALE
band can be many multiples of its CURRENT fluctuation and still
merge. The self-measured-scale idiom needs its clock stated (the
draft's own 7.5 decay discussion covers wealth, not the band), and
this interacts with the open absence-clock ruling. Not in the
register.

m3. GUARD-DEAD CHANNELS. A channel where BOTH margins fail (both
structures equally wrong -- e.g. a shared stale belief) is exercised
but can never certify SHARED; 2.8 enumerates only
SHARED/DIVERGENT/OPEN. Presumably it rides as OPEN and defaults to
override, blocking full merge of true duplicates that share a wrong
belief -- conservative and probably right, but it is a fourth de
facto state and the execution rule should name it.

m4. INTERNAL ARITHMETIC INCONSISTENCY at rho = 0.5: 2.6's formula
gives ~170 events, the notes' band-inflated version ~110, and 3.2
quotes "~110-170". One definition, one number (see MAJOR 1; under
the centered fix the answer is ~170).

m5. 3.2's guard margin: recomputed -4.33, quoted "~-3.8". Immaterial
to any conclusion; correct it or state the fallback convention that
yields -3.8.

m6. 4.5 presents the no-scene-channel birth route ("firing lands
within the first night tenure or two") with the same voice as the
verified results; the verified prototype USED scene channels. Label
the no-scene-channel case as derived, not measured.

m7. SM-12 (hover required on every context key) is circular at the
context tier: the channels of a context pair are keyed by the very
contexts under adjudication. The concept-tier form is fine; the
context-tier form needs its own statement or an explicit exemption.

m8. OVERLAY AGING. The overlay accumulates kappa as it scores; a
long-lived pair monitor's overlay becomes as sluggish as any mature
structure, and if the world shifts mid-monitor the overlay's matured
state manufactures divergence -- the ripeness disease relocated into
monitor state. Does the overlay decay on the 2.9 schedule with the
rest of the monitor state? Unstated.

m9. EARLY-HOIST CURRENCY BRIDGE (2.8/SM-11): "certified excess
wealth exceeds the node price" spends realized e-process wealth --
a post-selection maximal statistic measuring evidence against a null
-- as if it were expected structural saving in ledger nats. Both are
nats; they are not the same nats. The draft flags this in 7.7 for
adversarial review but ADOPTS it in SM-11; it should be an
alternative pending justification, or justified (e.g. via the
regret/savings reading of the mixture wealth).

m10. 3.1's "current predictives nearly identical (say mu_A = +0.138,
mu_B = +0.141)" is an illustrative assumption; the audited record
gives the wall in record-nats, not current posterior means. The
immunity claim inherits the assumption (the draft's own fallback --
override-then-dissolve where churn left real posterior differences --
covers the gap, but the flagship case should be labeled illustrative).

--------------------------------------------------------------------------
### VERIFIED CORRECT (re-derived or checked against the audited record)
--------------------------------------------------------------------------

v1. Min-of-e-processes against a union null is valid at level alpha
with no budget split (any law in the union makes one component a
supermartingale; the min is pointwise below it; Ville). Correct, and
correctly the reason the four-wealth construction needs no internal
alpha division.

v2. The scale-free rate: at drift 0 the centered band is 0.798 sd,
growth (0.798)^2/2 = 0.318 nats/event, and 0.318t - 0.5 ln t = 6.91
gives t* ~ 27. Verified. Guard growth ~1.8 nats/event and 4-6-event
crossings verified. The duplicate-night-contexts arithmetic (band
~0.27, ~30 events) verified.

v3. The true-duplicate worked case (3.1): E[d] ~ +2e-4, sd[d] =
0.0375, band ~0.030, margins +1.80 -- all verified; consolidation at
~27-30 events per stream follows.

v4. Both-beat-fallback anti-case (2.4): margins ~-10.7 at the stated
setup; guard exclusion valid (this null IS satisfiable). Verified.

v5. Mutual per-stream requirement (SM-5): the pooled-differential
anti-case (+6.1/-6.1 canceling) is real and the per-stream form is
the correct cure. Verified.

v6. Measured figures quoted accurately throughout: the +160..+162-nat
behavioral wall vs -70.6 feature pro-merge; age-0 behavior +0..+3.3
nats; ~+10-nat young feature anti-pooling; the +172..+280-nat context
wall vs -5..-9 novelty; 0.17-0.31 night-motion cost with 82-87
percent failure clustering; birth in ~300 ticks in every seed at
wealth 8.6-10.2 vs boundary 6.91; 33-44 (79 long-horizon) blob
contexts, zero merges; 1-3 live contexts / purity ~0.2 monopoly; 9/12
reabsorbed bifurcation children, two at exactly zero; strict-reading
supply cap ~13 vs ~27 needed, ~30x reading divergence. All match the
final report and the F1 evaluation record.

v7. Dusk-birth arithmetic (4.4 Phase 1) matches the independently
audited prototype evaluation: incumbent floor -1.1..-4.6 per bucket,
shadow increments +2.0..+5.5, crossing in 2-4 dusk buckets,
re-arbitration margin +12..+20 (the record also carries a
conservative unmodeled drift, W ~ -3..-6 by first dusk, which delays
but does not prevent the first-dusk fire -- worth one honest clause).

v8. Rulings: #10 preserved (contexts re-match as themselves; the tier
port keeps assignment intact); #11 preserved (streams built from
relations/transforms; membership derived; scene channels honestly
gated on SM-16); #12 preserved with the two open degrees of freedom
correctly identified (firing is not birth; birth is the reserved-mass
comparison winning at re-arbitration); #13 extended, not contradicted,
with the tex amendment explicitly flagged. Valence enters only through
the reused boundary shift (consistent with rulings #3/#6).

v9. No tuned thresholds found: the band is self-measured (modulo
MAJOR 1's definitional pin), alpha_e and the node price are reuses,
nomination is structural (top-two per co-activation event), lifecycle
has no timeout, and the encounter-boundary dependency is declared
binding rather than papered over (SM-9 matches the D5 evidence
exactly). The one borderline construction is m9's currency bridge.

v10. Readability: self-contained, definitions inline at first use, no
experiment code names, no bare cross-references (Section 8's pointers
into the existing abstraction design summarize what they use), ASCII
throughout, and the decision register covers the choices it knows
about. The register gaps are those induced by the findings above
(challenge-death/DIVERGENT instrument; band estimator and its clock;
overlay aging; the arbitration-veto pin; per-channel alpha; the
guard-dead state).

--------------------------------------------------------------------------
### WHAT PASS 2 SHOULD CHECK AFTER REVISION
--------------------------------------------------------------------------

1. The centered-band restatement: that every worked number and every
"never fires" claim is re-derived under one pinned estimator, and
that the new DIVERGENT/challenge-death instrument (constructible
under the centered band) carries declared error semantics and a
register entry.
2. The SM-4 resolution: whichever shadow form is chosen, the 3.2
anti-case re-worked under THAT form, the young-young genuine-pair
case explicitly priced, and the kappa-inertia dependence stated
wherever it is load-bearing.
3. The day/night Phase 2 re-worked in the monitor's own quantities
(per-channel rho for the regime channels, aggregate dilution
acknowledged, protection attributed to the execution rule), plus the
decay-vs-leak race stated.
4. The monopoly face downgraded or given a construction that survives
the mutuality anti-case.
5. The arbitration-veto pin (MAJOR 6) made explicit in Section 6 and
in the Section 8 supersession list.

==========================================================================
## PASS 2 (2026-08-04)
==========================================================================

VERDICT: NOT APPROVED. The revision is a large genuine improvement: all
six pass-1 majors were addressed, the centered band is now correctly
pinned and its arithmetic verifies, the distinctness instrument
(SM-21) exists and carries declared semantics, the monopoly cure is
honestly rebuilt on a registered relaxation (SM-22), and the
arbitration-veto seam is pinned (SM-23). The measured figures remain
accurately quoted, ruling compliance holds, and the document reads
well. But re-deriving the revision's own constructions end to end
surfaces four new problems, each in territory the revision itself
created: the execution rule is not total and its headline timing
conflates two clocks that differ by the channel count; the split
side's band-free null and the merge side's banded null OVERLAP on
sub-band real differences, producing a designed perpetual
split/consolidate oscillation in a stationary world (the churn
disease relocated, and the hysteresis claim false as stated); the
theory's own forgetting can flip a starved pair from slow-absorption
into a spurious distinctness certificate (worked below), contradicting
Section 7.5 and gating the monopoly cure on an unruled clock; and the
lifetime no-re-merge guarantee for day/night does not survive the
document's own nomination plus lifecycle rules, because nothing damps
serial re-nomination of permanent runner-up pairs. All four are
fixable inside the design's idiom; all four need author-facing
decisions that are missing from the register.

--------------------------------------------------------------------------
### MAJOR 1. Two clocks conflated: the pair-level trigger fires ~27
### POOLED events, but full merge needs ~27 events PER CHANNEL; the
### execution rule has no defined outcome for an all-OPEN ledger
--------------------------------------------------------------------------

The pair-level consolidation trigger is the aggregate quadruple: ~27
deduplicated events per stream, POOLED ACROSS ALL CHANNELS (2.6). But
full merge requires every exercised channel's OWN min-of-four to have
crossed (2.8), and each per-channel certificate is its own e-process
with the same 6.91-nat boundary and the same ~27-event clock -- now
counted in THAT CHANNEL'S events. Under the theory's deduplication a
channel yields one to two events per encounter, so:

  - the AGGREGATE trigger fires after ~27 events pooled over C
    channels, i.e. after roughly 27/C encounters -- for a
    many-channel pair, a handful of encounters or fewer;
  - per-channel SHARED certification takes ~27 events IN EACH
    CHANNEL, i.e. roughly 15-30 ENCOUNTERS per stream, regardless of
    C (channels accumulate in parallel, one event each per
    encounter).

Consequences, each verified against the draft's own text:

(a) THE TYPICAL FIRST FIRE READS AN ALL-OPEN LEDGER. At the moment
the aggregate quadruple crosses, most channels have seen only a few
events and hold no certificate. Section 2.8's execution cases are
"ALL exercised channels SHARED -> full merge" and "SHARED nonempty,
DIVERGENT or OPEN nonempty -> hoist". SHARED EMPTY has no case. SM-11
says "hoist otherwise", which for an empty SHARED set founds a parent
holding NO pooled channels -- a node price paid for a vacuous parent.
So 2.8 and SM-11 disagree, and the disagreement lands exactly on the
most common configuration at first firing. SM-23 sharpens the corner:
keep-separate is excluded from the arbitration's verdict set, so at
an all-OPEN fire the design FORCES a structural edit it has no
per-channel basis for. The natural resolution -- adjudication defers
until the certificate ledger is nonempty, or the per-channel
certificates are the real gate and the pair-level crossing only
prioritizes -- is a design change the author must rule on; it is not
in the register. Note the tension: "defer until certificates exist"
is operationally keep-separate-for-now, which SM-23's wording
currently forbids; the pin needs to distinguish "keep separate as a
VERDICT" (rightly excluded -- the wall must not veto) from "no edit
yet, evidence still accruing" (necessary).

(b) THE HEADLINE TIMINGS ARE WRONG FOR FULL MERGE. 3.1's flagship
verdict line -- "consolidation after ~30 deduplicated events on each
stream -- a handful of encounters" -- is true of the aggregate
TRIGGER only. The flagship pair carries feature channels plus
transform channels; full merge waits for per-channel certification:
~15-30 encounters per stream, roughly 5x "a handful". Same conflation
in 4.4 Phase 2: "two DUPLICATE night contexts ... certify SHARED
everywhere and merge after ~30 context events, a few cycles" -- at
one to two dedup events per channel per tenure and one night tenure
per cycle, SHARED-everywhere takes ~15-30 CYCLES, an order of
magnitude above "a few". The conclusions survive (the merges happen,
and the per-encounter parallelism means the encounter count does not
grow with channel count); the quoted times do not. Restate every
timing claim in the encounter/tenure clock and say which clock each
number is on.

--------------------------------------------------------------------------
### MAJOR 2. The split null and the merge null overlap on sub-band
### real differences: a stationary world can drive a perpetual
### split/consolidate oscillation; the hysteresis claim is false as
### stated, and the churn disease is partially RELOCATED, not cured
--------------------------------------------------------------------------

The equivalence side declares an interval null: differences below the
self-measured band consolidate, priced by time (2.3, 3.2's "honest
boundary case": rho = 0.5 merges in ~170 events). The identity/split
side has NO band: its challenger mixture accumulates against ANY
persistent out-prediction, with the same 6.91 boundary. These two
nulls overlap on the whole range 0 < rho < 0.798, and in that range
the two instruments issue OPPOSITE verdicts on the same pair, both
correctly by their own declared semantics. Worked at rho = 0.5
(sub-population separation 1 sigma, the draft's own boundary case):

  - MERGE: consolidation fires in ~215 events per stream (my
    re-derivation with the mixture cost; see minor 1) and, once
    per-channel certificates accrue, execution is full merge (the
    divergent channel is sub-band, so it certifies SHARED -- no
    override survives to carry the difference).
  - RE-SPLIT: the merged structure's committed predictive is the
    pooled law (scale ~1.118 s). A tracked instance from one
    sub-population feeds its identity monitor a PURE stream; the
    empty-seeded prequential shadow converges to the pure
    sub-population law and out-predicts the pooled incumbent at
    KL ~ 0.112 nats/event -- crossing 6.91 in ~80-100 pure events
    (with rollup across encounters, as designed). Re-arbitration over
    the retained record sees the real difference; the split executes;
    floored replay re-founds the separated children.
  - RE-MERGE: the children are live-committed at the separated means;
    cross-scoring gives rho = 0.5 again; consolidation fires again in
    ~215 events. Cycle period ~300-500 events, forever, in a world
    that never changes.

Every verdict in the loop is TRUE under its instrument's null, so
every alpha spend is legitimate and the fresh-evidence rule is
satisfied on every turn -- the loop is not an error cascade, it is a
DESIGNED disagreement between two instruments with different
resolution scales. Three textual casualties:

  (a) 2.9's hysteresis claim "sustained oscillation requires the
      WORLD to keep reversing" is false: a stationary sub-band
      difference suffices.
  (b) 2.9's "a right split accrues directional wealth instead" is
      false in the overlap zone: a right-but-sub-band split accrues
      CONSOLIDATION wealth and is folded back.
  (c) The T-6 churn cure (6.2) is genuine for artifact children
      (the empty-record zero-comparison loop is closed structurally
      -- verified below) but the churn is RELOCATED for real
      sub-band structure, at a slower period and with journaled
      certificates. The draft's 7.7 flags continuous-drift
      band-then-merge churn as undemonstrated; this is the sharper,
      stationary version, and it is derivable, not speculative.

The fix space is a genuine author decision and belongs in the
register: give the split side the same band (bifurcation requires
ABOVE-band divergence -- changes the split side's declared semantics;
would not have blocked any measured wanted split, e.g. the mimic at
rho ~ 1.74); or make consolidation certificates load-bearing against
re-splits (a split of a certified-merged structure must show
above-terminal-band divergence -- certificate-aware nulls); or accept
and declare the oscillation as the priced behavior of the overlap
zone (in which case 2.9's hysteresis paragraph must be rewritten and
the cost surfaced). Until one is chosen, "the T-6 churn is cured" is
only true outside the overlap zone.

--------------------------------------------------------------------------
### MAJOR 3. Forgetting can flip a starved pair from slow absorption
### into a spurious distinctness certificate; 7.5 claims the opposite
### resolution; the monopoly cure races an unruled clock
--------------------------------------------------------------------------

Under ruling #6, forgetting decays effective evidence toward the
plasticity floor while learned means never decay: a starved member's
predictive WIDENS at fixed mean. Section 7.5 says the neglected-member
case "resolves by absorption toward the live member -- the theory's
forgetting doing its job". Re-derive it: let the starved member B's
predictive scale widen by factor r relative to the live member A's,
both means correct. On the live stream:

  E[d] = ln r - (1 - 1/r^2)/2        sd[d] = 0.707 (1 - 1/r^2)

  r = 1.5: rho = 0.33 (sub-band)     r = 2.0: rho = 0.60 (sub-band)
  r = 2.5: rho = 0.84 (ABOVE band)   r = 3.0: rho = 1.04 (ABOVE band)

So MODERATE decay (r < ~2.4) gives sub-band drift: the hover verdict
is merely slowed (the (0.798-rho)^2/2 clock), and absorption fires
late -- 7.5's story, degraded. But decay BEYOND ~2.4x widening puts
the pair inside the distinctness instrument's firing zone: D_plus
crosses on the live stream, and -- if the mirror side ever gets
events -- the pair earns a CHALLENGE-DEATH certificate ("materially
different") manufactured entirely by the learner's own forgetting, on
a pair that never differed about the world. Consequences:

  (a) 7.5's stated resolution ("absorption") is instrument-
      inconsistent for the heavy-decay regime; decay pushes AWAY from
      the hover, not toward it. The paragraph must state the race:
      absorption wins only if the live stream supplies the ~27-plus
      events before decay widens the starved side past ~2.4x.
  (b) The Section 5 monopoly cure inherits the race: the deposed
      predecessor is exactly a decaying starved member, and SM-22's
      reversible absorb requires the hover corners on the live
      stream. Whether the cure is reachable depends on decay rate vs
      tenure cadence -- both governed by the open absence-clock
      ruling. The draft flags the clock as open but sells the cure
      unconditionally ("the monopoly breaks in both branches");
      condition it.
  (c) This is the ripeness disease's residue in the new design: a
      verdict that depends on AGE-UNDER-NEGLECT rather than on the
      world. It is much smaller than the record wall (bounded,
      reversible-capped under SM-22, and journaled per 7.5's
      evidence-plus-decay note) but it is the same genus, and the
      draft's claim to have dissolved the trilemma (3.4) should
      carry this footnote.

--------------------------------------------------------------------------
### MAJOR 4. The lifetime no-re-merge guarantee for day/night does
### not survive serial re-nomination: nothing damps re-opening a
### monitor on a pair with a standing distinctness certificate
--------------------------------------------------------------------------

The task the commission set -- does the instrument that births
day/night provably not re-merge them -- is answered in 4.4 Phase 2
with a PER-MONITOR guarantee: on near-deterministic regime channels
the directional null is true and a false SHARED is a
probability-alpha_e event by Ville. Correct per monitor (verified).
But work the lifecycle: day and night (and, after the Phase 4 hoist,
the sibling children) are each other's runner-up on essentially EVERY
scene forever, so the co-activation rule re-nominates them at every
closure. Challenge death closes a monitor in ~15-20 events;
re-nomination is immediate and legitimate ("fresh alpha on evidence
accrued after the closure" -- day/night generate fresh co-activation
evidence every cycle). So the pair carries an essentially
always-open, serially-reopened monitor for the agent's whole life,
and the declared error accounting (monitors opened x 3 x alpha) is
LINEAR IN LIFETIME for this one pair. Consequences:

  (a) A destructive false merge needs the divergent channels falsely
      SHARED within one monitor life: probability <= alpha_e^k for k
      independent divergent channels. For day/night proper, k is the
      whole phase-dependent-motion family -- the joint probability is
      negligible and the practical answer is "no re-merge". But the
      draft's own dusk-vs-dawn pair diverges on ONE channel (the
      delta channel, 4.4 Phase 4): k = 1, so lifetime expected false
      destructive merges = (reopenings) x alpha_e -- order one after
      ~1000 reopenings, i.e. a plausible lifetime event. The healing
      path exists (re-birth at the next dusk) but a destructive edit
      that recurs at a computable lifetime rate deserves to be
      stated, and single-override-channel siblings identified as the
      weak class.
  (b) The perpetual monitor itself is an unbounded standing cost that
      2.9's COST paragraph does not cover: "consolidation verdicts
      REMOVE nodes, so a storm consumes its own fuel" is true of
      duplicate storms and false of CORRECTLY-DISTINCT permanent
      sibling pairs, whose monitors burn forever without ever
      removing anything.
  (c) The in-idiom fix space needs a register entry: a standing
      distinctness certificate gates re-nomination (re-open only on
      evidence inconsistent with the certificate -- a directional
      pre-filter, no new constant); or per-pair geometric alpha
      spending; or accept and declare the linear lifetime
      accounting with the k = 1 exposure named. None is present;
      SM-8/SM-13 currently re-nominate unconditionally.

--------------------------------------------------------------------------
### MINOR FINDINGS
--------------------------------------------------------------------------

m1. The rho = 0.5 clock is quoted as "~170 events" (2.6, 3.2) from
6.91/0.0444 ~ 156 rounded up, but the draft's own convention includes
the (1/2) log t mixture cost (it is included in the t* ~ 27
headline); with it the number is ~215. Same-order, conclusion
unchanged; use one convention.

m2. 4.4 Phase 1 says pre-dusk wealth "drifts slightly negative"; the
audited prototype record puts the unmodeled day-drift deficit at
W ~ -3..-6 nats by first dusk, which adds 1-2 buckets to the quoted
2-4-bucket crossing (still first-dusk; the measured firings at
8.6-10.2 confirm). Quantify the clause -- pass 1 (v7) asked for this
and the revision's wording still understates a measured quantity.

m3. Band initialization is unstated: the centered-MAD accumulator has
no defined value on the first events (dbar_0, Delta_0), and the
directional nulls are data-dependent -- "E[d|past] >= Delta_t at ALL
times" -- so early-life behavior of Delta_t decides whether genuinely
above-band pairs are inside their null from the start (transient
band inflation can put an above-band law briefly OUTSIDE the null,
leaking bounded early wealth). 2.5 floors the variance accumulator;
2.3 needs the parallel statement for the band (floor at the
noise-floor scale, or start the wealths only when the band
accumulator is seeded). One sentence; belongs in SM-2.

m4. DEAD-state semantics (2.8): rejecting "E[m_A|past] >= 0"
certifies A materially WORSE than fallback, not "no better"; a
channel where both sides sit exactly AT fallback level never
certifies DEAD and rides OPEN forever (conservative, fine). The
wording "both sides certified NO better than fallback" overstates
what the mirror e-processes can certify.

m5. The global-mixture endpoint (2.9): "the ledger-mass-weighted
average of e^(min-wealth) ... (an average of e-values is an e-value)"
-- true for previsible fixed weights at a stopping time, but a
TIME-VARYING mass-weighted average of e-processes is not
automatically an anytime-valid e-process. Unadopted, but the
parenthetical reads as a proof; flag it as requiring construction
before anyone adopts it.

m6. Channel-multiplicity alpha (pass-1 m1, partially addressed): a
false per-channel SHARED certificate changes the EXECUTED SHAPE (a
genuinely divergent channel pooled into the parent with no override)
yet is excluded from the declared family-wise bound on the grounds
that certificates are "arbitration inputs". With C exercised channels
the realized error rate on executed shapes scales with C.
Reversibility caps the damage (the un-merge path exists via
child-dissolution), but SM-7 should say the bound covers firing
families only and shape errors scale with channel count.

m7. The band multiplier is a convention doing work: Delta = 1.0 x
(centered MAD) is not tuned from data, but the choice of multiplier 1
(rather than 0.5 or 2) fixes where the Ville-protected zone begins
(rho >= 0.798) and the 27-event headline. SM-2 owns band-relativity
but not the unit choice; one sentence ("the band is one
self-measured fluctuation unit by convention; the multiplier is the
one arbitrary-looking constant in the family, and it is a semantic
choice -- what counts as material -- not a fitted quantity") would
make the no-tuning claim exact.

m8. A fourth long-run outcome exists and is unnamed: an ASYMMETRIC
divergent pair -- A materially better at home (above band on
stream_A), B only sub-band better at home -- reaches no verdict:
consolidation is blocked by the stream_A directional null, challenge
death by D_minus never crossing on stream_B, cross-fire by nothing
foreign-firing. The monitor closes only by decay retirement. This is
conservative and lifecycle-defined, but 1.2's "three long-run
outcomes" and 7.2 should name it (it is the generic outcome for
mild-but-real one-sided differences, likely common).

m9. The interval-null time quantifier: firing rejects "materially
different AT ALL TIMES", so the certificate is "no time-uniform
material difference", which is weaker than 2.2's prose "any
persistent predictive difference ... is smaller than Delta" if
persistent is read as "from some point on". A pair different only in
a finished early burst is outside all four nulls and can consolidate
-- which is the intended anytime semantics (and 7.1 covers the regime
case), but the certificate language should state the quantifier.

--------------------------------------------------------------------------
### VERIFIED CORRECT (re-derived independently this pass)
--------------------------------------------------------------------------

v1. The centered band fix is correctly executed everywhere I checked:
2.3 pins the centered MAD with previsible accumulators on the edge
decay schedule; the uncentered variant is recorded as rejected WITH
the pass-1 numbers (~240 events at-band, ~13,000 for the 3.2 pair --
both match my re-derivation); no stale "never fires" language
survives in the draft (2.6 now correctly says bounded-by-Ville, and
the notes files' older claims are superseded exploration material).

v2. Worked numbers re-derived and confirmed: hover growth 0.318
nats/event, t* = 27 with mixture cost; distinctness growth 0.444 at
rho = 1.74, crossing ~19 events (draft: 15-20); 3.2's E[d] = 6.13,
sd[d] = 3.5, rho = 1.75, m_A = +1.80, m_B = -4.33 (draft: ~-4.3,
pass-1 m5 fixed); 3.1's drift ~2e-4, band ~0.030, margins +1.80,
~27-30 events; the 2.3 Gaussian drift/fluctuation identity; the
graded-channel conversion (0.5-1 nat/event -> rho ~ 0.5-0.71);
duplicate night contexts rho ~ 0.17, ~30-45 events. Exception: the
rho = 0.5 clock (minor 1).

v3. The union-null min construction and its alpha claim remain valid;
the two-stream requirement (min over eight) is valid by the same
argument. The distinctness verdict's false-crossing bound (an
interchangeable law makes BOTH D nulls true; requiring both crossings
keeps level alpha) is correct. Live-committed cross-scoring is
previsible, hence valid; the two rejected poles' anti-cases (frozen
walls young duplicates on founding grain; overlay merges the young
mimic in ~40 events) both check out, and the young-true-duplicate
case under live-committed scoring is genuinely benign (truth sits
near the founding midpoint, so rho ~ 0 even while the means are
founding-noise-separated -- the +10-nat wall was a record artifact
and does not reappear as forward drift).

v4. The equally-bad trap is excluded in the forms that matter:
junk-junk by the guards (margins ~-10 nats, verified); equally-wrong-
but-informative pairs certify SHARED, which is the declared
interchangeability semantics doing its job, not a trap; per-channel
guards catch channel-level junk (DEAD); at-fallback channels ride
OPEN (conservative; minor 4). Mutual per-stream testing blocks the
opposite-predictions cancellation. The one guard-shaped residue is
minor 4's wording.

v5. Optional stopping and saliency: anytime validity via Ville is
correctly claimed; nomination at stopping times correctly handled
(conditional validity, cost booked in the monitor count); the
attended-stream scope caveat matches the identity monitors' declared
gap, symmetric as stated.

v6. Pass-1 fix tracking: MAJOR 1 fixed (centered band, restated
throughout); MAJOR 2 fixed by a genuinely new third option
(live-committed cross-scoring), with 3.2 reworked under the adopted
form; MAJOR 3 fixed (Phase 2 now concedes the aggregate fire and
attributes protection to per-channel execution; regime-channel rho
computed both for the near-deterministic and graded families, with
the sub-band graded case owned); MAJOR 4 fixed (SM-21 constructs
D_plus/D_minus with declared error semantics and register entry);
MAJOR 5 fixed (SM-22 registered relaxation with reversibility cap;
the 2.4 anti-case survives it -- an opposite-predicting starved
member drifts directionally on the live stream and licenses
nothing); MAJOR 6 fixed (SM-23, with the split-side asymmetry
argued; the Section 8 supersession list now names the hoist
trigger). Minors: m2, m3, m5, m6, m7, m8, m9, m10 fixed; m1
partially (see minor 6 above); m4 partially (see minor 1 above).

v7. The empirical quotes remain accurate against the audited record:
+160..+162-nat behavioral wall vs -70.6 feature pro-merge; +0..+3.3
newborn behavior; ~+10-nat young anti-pooling; +172..+280-nat
context wall vs -5..-9 novelty; 0.17-0.31 prediction cost, 82-87
percent clustering; birth ~300 ticks in every seed at wealth 8.6-10.2
vs boundary 6.91; 33-44/79 blob contexts, zero merges; 1-3 contexts,
purity ~0.2 monopoly; 9/12 reabsorbed, two at exactly zero; ~30x
dedup reading divergence with the strict-reading supply cap below the
~27 needed. The 6.2 churn-cure argument for ARTIFACT children is
correct and structural (no snapshot sweep exists to erase a newborn;
the empty-record zero-comparison cannot recur because no comparison
runs outside a monitor fire).

v8. Rulings: #10, #11, #12, #13 all preserved as in pass 1; the
revision's new machinery (SM-21, SM-22, SM-23) touches none of them.
No new tuned constants entered with the revision: the distinctness
instruments reuse the band and betting form; SM-22 is a licensing
cap, not a threshold; the DEAD state reuses the guard form. The two
honest residues are minor 7 (the band's unit multiplier, a semantic
convention) and the declared band-relative certificate.

v9. Readability holds: self-contained, definitions inline, no
experiment code names, no bare cross-references, ASCII clean
(verified by scan), register entries carry their recommendations and
rejected alternatives with the worked anti-cases summarized inline.

--------------------------------------------------------------------------
### WHAT PASS 3 SHOULD CHECK AFTER REVISION
--------------------------------------------------------------------------

1. The two-clock repair: execution rule total (SHARED-empty case
defined, 2.8 and SM-11 agreeing), the defer-vs-forced-edit tension
with SM-23 resolved explicitly, and every timing claim labeled with
its clock (events vs encounters/tenures).
2. The overlap-zone ruling: whichever coherence rule is chosen
between the band-free split null and the banded merge null, re-derive
the rho = 0.5 lifecycle under it and confirm the stationary
oscillation is either closed or declared and priced; rewrite the 2.9
hysteresis paragraph accordingly.
3. The decay-race statement in 7.5 and Section 5: the r ~ 2.4
flip worked into the text, the monopoly cure conditioned on the
absence-clock ruling, and SM-22's certificate annotated with the
decay caveat.
4. The re-nomination damping decision: register entry present, the
k = 1 (single-override-channel) exposure named, and the perpetual-
monitor cost added to 2.9's COST paragraph.
5. Minors 1-9, especially the band initialization sentence (m3) and
the SM-7 scope sentence (m6).

==========================================================================
## PASS 3 (2026-08-04)
==========================================================================

VERDICT: NOT APPROVED. The revision is again genuinely responsive: all
four pass-2 majors are correctly repaired (two clocks separated and the
execution rule made total; the split/merge null overlap registered as
SM-24 with the stationary oscillator worked; the decay-flip registered
as SM-25 with the widening table matching my re-derivation; re-nomination
damping registered as SM-26 with the k = 1 exposure named), and all nine
pass-2 minors are fixed. The document is honest about every hard
question the commission set: the day/night pair is held apart by
per-channel structure with the lifetime caveat owned, the churn cure is
correctly scoped to the measured artifact class with the sub-band
residue registered, the ripeness residue is named and registered, and
the hover-forever states are admitted rather than papered over. But
re-deriving the betting construction's VALIDITY -- not just its
arithmetic, which passes 1 and 2 verified conditionally on the growth
formula -- shows that the central clock claim and the central validity
claim cannot both be true of one instrument against the null as stated:
the ~27-event scale-free firing time is achievable only if the interval
null is silently restricted to a model-scoped law family, and against
the nonparametric null the draft actually declares, every equivalence-
family clock inflates by roughly the channel's range-to-noise ratio.
And the WHEN/WHAT boundary still has one undefined seam with a worked
bad outcome: nothing says whether the per-channel certificate ledger or
the retained-record arbitration has precedence over consolidation
SHAPE, and on the flagship true-duplicate pair the two disagree by
construction. Two majors, six minors; both majors are fixable inside
the design's idiom, and each needs a register entry the author must
rule on.

--------------------------------------------------------------------------
### MAJOR 1. The betting form is invalid against the stated null at
### the claimed growth rate; valid versions are range-limited, so the
### ~27-event scale-free clock and the nonparametric Ville guarantee
### cannot coexist -- the null's scope is an unregistered author choice
--------------------------------------------------------------------------

Section 2.5 (and SM-3) claims: Robbins's normal mixture over lambda
with the running empirical variance, "the range bound c enters only
the empirical-Bernstein correction for the gap between true and
estimated variance", and (2.1) c "never sets the firing time". The
worked clocks all use the oracle growth E[X]^2 / (2 Var[X]) -- 0.318
nats/event at hover, hence t* ~ 27. Passes 1 and 2 verified that
ARITHMETIC. This pass checked the construction's validity against the
null it declares, and it does not hold.

(a) THE COUNTEREXAMPLE. The null H_plus is "E[d | past] >= Delta_t"
over ALL laws on the (bounded) event space -- nothing in 2.2-2.5
restricts it further. Take the contaminated law Q = (1 - eps) P_0 +
eps delta_{d = c}, where P_0 is the interchangeable truth (drift 0,
scale sd[d]) and c is the largest per-event differential any
observation can realize. With eps = Delta/c, Q's conditional drift is
exactly Delta: Q is IN the null (on its boundary). Under Q, at the
oracle bet lambda* = Delta/Var[d] (3.1 units: lambda* ~ 21), one
betting factor has expectation

  E_Q[ exp(lambda (Delta_t - d) - lambda^2 V/2) ]
    ~ (1 - eps) e^{lambda Delta} + eps e^{lambda (Delta - c)}
    ~ 0.93 x e^{0.63} ~ 1.75  >>  1.

The wealth process is not a supermartingale under this null law -- it
grows exponentially under a member of its own null, so the "false
consolidation is a probability-alpha_e event by Ville" claim fails
against the null as stated. The empirical variance does not save
this: before the rare atom is ever seen, the variance accumulator
sits at the body's scale and the bet is at oracle aggressiveness.
Restoring validity requires exactly the constraint the draft says it
avoids -- lambda bounded by ~1/c (equivalently the Bernstein
1/(1 - c lambda) inflation) -- and that constraint caps the growth.

(b) THE CAP IS INFORMATION-THEORETIC, NOT AN ARTIFACT. No valid
e-process can beat inf over null laws Q of KL(truth || Q) per event.
The contamination above shows that infimum is at most
-log(1 - Delta/c) ~ Delta/c nats/event: an adversarial null member
puts eps = Delta/c of its mass at the extreme differential and is
otherwise indistinguishable from the interchangeable truth. So
against the nonparametric null, the hover clock is at best

  t* ~ 6.91 x c / Delta   events per stream,

not 6.91 / 0.318. Worked at the draft's own magnitudes: for the
flagship true-duplicate pair, the PAIR-SPECIFIC realized range (the
sup over observations of |l_A - l_B|, computable previsibly from the
two committed predictives; ~0.4-0.5 nats for those near-identical
predictives) gives growth <= ~0.07 nats/event and t* ~ 100-110 per
stream -- 4x the headline. Using the document's own c (2.1: capped by
the log base-measure ratio, ~5 nats for a value channel) gives
growth <= ~0.006 and t* ~ 1100 -- 40x. For Gaussian mean-gap pairs
the pair-specific ratio c_pair/sd[d] equals the channel's
RANGE-TO-NOISE ratio, independent of the gap -- so the honest
inflation factor is a channel property (~12 at noise 0.08 on a unit
range; larger for finer sensors), and the clock is NOT scale-free:
it carries exactly the channel dependence the scale-free claim
denies. The other clocks inflate too, by the same mechanism: the
guard wealths (margin 1.8, c ~ 4.6-5: eps ~ 0.28, growth ~ 0.33)
clear in ~21 events, not "4-6 / a handful"; the 3.2 distinctness
clock at the theory's score-clipping cap becomes ~21-25 events (its
large drift protects it best); the rho = 0.5 sub-band merge slows
less (~1.8x). The near-worst hit is the hover clock itself -- the
verdict this document exists to add.

(c) WHAT SURVIVES AND WHAT MUST CHANGE. Validity (alpha discipline,
optional stopping, the union-null min construction, mutual streams,
per-channel logic) survives untouched -- with constrained bets every
Ville claim is right. The BIRTH direction survives at its measured
clocks: its wealth is a pure likelihood ratio of previsible
predictors (challenger mixture vs frozen incumbent), which is a
martingale under the null with no betting parameter and no range
penalty -- the verified ~300-tick day/night birth and the 3-6-bucket
dusk arithmetic are unaffected. What must change is every
equivalence-family timing claim and every argument that RACES an
equivalence clock against another clock: the trigger "arms after
roughly thirty agreement events" (2.6), the "~27 events per channel"
full-merge clock and its "~15-30 encounters" (2.8, 3.1, 4.4), the
encounter-boundary argument's "about a dozen events -- BELOW the ~27
needed" (2.7; the conclusion strengthens, the numbers change), the
SM-24 oscillator periods, and the SM-25 decay race (absorption now
needs ~4x more live-stream events before the widening crosses the
band -- the race gets materially harder to win, which feeds Section
5's monopoly cure).

(d) THE REGISTER ENTRY THE AUTHOR OWES. Three coherent resolutions:
(i) MODEL-SCOPED NULL -- declare the directional and guard nulls over
laws whose conditional differential is sub-Gaussian at the measured,
floored fluctuation scale (the theory's own predictive family
satisfies this; adversarial atom-mixtures are excluded by
declaration). Keeps t* ~ 27 and all worked numbers; the price is an
honestly narrower guarantee, parallel to the already-declared
attended-stream scope of 2.5 -- and it must be DECLARED, because
sameness verdicts scoped to "laws my model family can express" is a
semantics the author must own, not a footnote. (ii) NONPARAMETRIC
NULL, PAIR-SPECIFIC RANGE -- keep the null as stated, bet with the
previsible pair-specific range bound sup_o |l_A(o) - l_B(o)| (small
exactly for the near-duplicate pairs the instrument most needs to
fire on), and re-derive every clock at the range-limited rate
(inflation = the channel's range-to-noise ratio). Fully honest,
strictly slower, no longer scale-free. (iii) Both, labeled: model-
scoped clocks as the expected behavior, nonparametric bounds as the
worst case. Whichever is chosen, SM-3's sentence "the range bound ...
never sets the firing time" and 2.1's equivalent must be corrected:
under (ii) it is false, and under (i) it is true only because the
null was narrowed.

--------------------------------------------------------------------------
### MAJOR 2. Shape authority at an equivalence fire is claimed by two
### different mechanisms; on the flagship pair they disagree by
### construction, and one admissible reading re-parks the record wall
### as a permanent shape veto
--------------------------------------------------------------------------

Two passages assign the choice among consolidation shapes to
different deciders, and no precedence rule exists:

  - 2.8 / SM-11: execution READS THE PER-CHANNEL LEDGER, and "full
    merge iff all exercised channels SHARED and nothing outside the
    exercised support" -- an iff, leaving no discretion;
  - 6.1(2) / SM-23: at an equivalence fire "the one-shot exact
    re-arbitration over the retained record (unchanged)" decides the
    WHAT, and "the arbitration selects the consolidation SHAPE --
    full merge, hoist-with-overrides, or parent-with-children" --
    the three-way record comparison surviving as this arbitration,
    with certificates as a SEED (a seed is not a constraint).

SM-23 pins only the keep-separate corner. It does not say what
happens when the ledger certifies all-SHARED but the re-scored
retained records -- where the +160-nat behavioral wall LIVES,
regardless of how similar the current posteriors are -- rank the
anti-pooled shape highest. Under the 6.1 reading the arbitration may
lawfully answer parent-with-children at every fire: the certified
full merge executes as a parent with two VACUOUS children (no
DIVERGENT or OPEN channels to hold as overrides); the child-vs-parent
dissolution monitor (3.3) then hovers essentially immediately; its
fire consults the record again; the wall votes anti-pooled again;
the children persist. Result: the wall, demoted from trigger to
shape-voter, keeps the true-duplicate pair permanently un-merged one
level down -- the exact parked parent-with-two-spurious-children
configuration the existing design's DECISION 16 complains of, and
3.1's headline ("the +160-nat wall never enters"), 3.4's resolution
("stored behavioral summaries stop being sameness evidence at all"),
and the 6.2 churn closure are all overstated under this reading.
Under the other reading (SM-11's iff binds), the record has NO shape
freedom on certified support -- but then 6.1's "selects the shape"
and "re-arbitration over the retained record (unchanged)" are wrong
as written.

Required pin, one paragraph plus a register amendment: per-channel
CERTIFICATES BIND the arbitration on their channels -- SHARED
channels pool, DIVERGENT channels stay overrides, and the record's
shape freedom covers exactly the uncertified residue (OPEN channels,
unexercised committed support, founding detail and partition detail
within a hoist). That is the same WHEN/WHAT logic the draft already
uses to justify SM-23's asymmetry with the split side (the monitor
has already done the sep-vs-pool work on forward evidence, channel
by channel), extended from the keep-separate corner to the whole
shape choice. Without it, the wall immunity headline rests on an
unstated precedence rule; with it, 6.1(2)'s "unchanged" must be
qualified.

--------------------------------------------------------------------------
### MINOR FINDINGS
--------------------------------------------------------------------------

m1. SM-25's parenthetical "(previsible, so validity holds; the mean
still decays as ruled)" contradicts ruling #6 (forgetting decays
effective evidence; learned MEANS NEVER decay) and the draft's own
7.5 ("decay widens a predictive at FIXED mean (ruling #6)"). Intended
meaning is presumably "the committed predictive itself still widens
as ruled; only the cross-scoring copy freezes its width". As written,
the register -- the author-facing artifact -- misstates a ruling.

m2. The 0.798 constants are Gaussian-differential figures presented
as universal. The band self-measures the actual centered MAD, which
is 0.798 sd only when d is Gaussian (true for mean-gap pairs, where d
is linear in the observation). For the decay-widening case d is
linear in z^2: MAD/sd = 0.684, so the band sits lower and the SM-25
flip point lands nearer r ~ 2.1-2.2 than the quoted ~2.4; presence-
channel differentials are two-point laws with p-dependent ratios.
The construction is unaffected (that is what self-measurement is
for); the universal statements ("the Ville zone begins at rho >=
0.798", growth "0.318 nats/event -- INDEPENDENT of the channel's
scale", the SM-2 unit sentence) should be labeled as Gaussian-shape
reference figures, and SM-25's threshold re-quoted.

m3. 4.4 Phase 1's "boundary crossed in 3-6 dusk buckets total" does
not cover its own worst corner: at the low increment (2.0 nats per
bucket) with the high pre-dusk deficit (-6 nats), repayment plus
crossing needs ~6.5-7 buckets. Still comfortably first-dusk (~12
dusk ticks), so the conclusion stands; widen the range or state the
corner.

m4. Band seed units are unstated: the band accumulators live in NATS
(they average |d - dbar|), but SM-2 seeds them "at the channel's
noise-floor scale", which is in channel units. The translation (the
MAD of d implied when the pair separation equals the channel noise
floor? a nat-valued floor?) needs one sentence, else the seed is
undefined dimensionally.

m5. One surviving instance of the two-clock conflation pass 2 fixed
elsewhere: 2.9's hysteresis paragraph says a wrongly-split true
duplicate "is honestly reversed ONCE, over ~t* fresh deduplicated
events" -- t* is the TRIGGER clock; the destructive reversal itself
waits on the per-channel clock (~t* events per exercised channel,
per SM-11). State the clock, as 3.1 and 4.4 now do.

m6. 2.4's "a false distinctness requires two independent false
crossings" -- the two D crossings are driven by the same world and
are not independent; the alpha bound holds anyway because P(both
cross) <= P(either crosses) <= alpha under an interchangeable law
(both nulls true). Drop "independent"; claim only the union bound,
which is all SM-26's k = 1 arithmetic uses.

--------------------------------------------------------------------------
### VERIFIED CORRECT (re-derived independently this pass)
--------------------------------------------------------------------------

v1. Pass-2 fix tracking, all four majors: MAJOR 1 fixed -- 2.8 now
separates the pooled trigger clock from the per-channel certificate
clock, TOTALITY defines the all-OPEN fire as arm-and-defer, SM-11
and 2.8 agree, the SM-23 tension is resolved by distinguishing
verdict from deferral in both places, and 3.1/4.4 restate their
timings on the right clocks (subject to pass-3 MAJOR 1's rescaling).
MAJOR 2 fixed -- SM-24 registers the overlap oscillator with the
rho = 0.5 cycle worked (my re-derivation: pooled scale 1.118 s, KL
0.1116 nats/event, re-split ~62 pure events plus shadow cold-start,
consistent with the quoted ~80-100), three options stated, 2.9's
hysteresis paragraph rewritten with its honest limit, and 6.2's
churn-closure claim correctly scoped to the measured artifact class.
MAJOR 3 fixed -- 7.5 now derives the flip (widening table r = 1.5 /
2.0 / 2.5 / 3.0 -> rho 0.33 / 0.60 / 0.84 / 1.04 re-derived and
confirmed, modulo m2's shape point), SM-25 registers the discharge
options, and the monopoly cure is conditioned on the decay race.
MAJOR 4 fixed -- SM-26 registers damping with the linear-alpha
lifetime arithmetic (k = 1: order-one expected false merges over
~1000 reopenings -- confirmed), 4.4 Phase 2 carries the caveat, and
7.3/COST own the permanent-runner-up residue. Pass-2 minors m1-m9:
all fixed (convention unified at ~215; dusk deficit quantified at
-3..-6 with repayment; band seeding in SM-2; DEAD mirrors correctly
worded with the at-fallback OPEN case; global-mixture validity
flagged as unproven with frozen-weight candidate; SM-7 scope
declared; band multiplier owned as a unit choice; asymmetric
divergence named in 1.2/7.2; time-uniform quantifier stated in 2.2).

v2. Oracle arithmetic re-derived and confirmed (all conditional on
MAJOR 1's resolution (i), i.e. these are the model-scoped rates):
hover growth 0.318, t* = 27 with mixture cost; rho = 0.5 -> 0.0444,
t ~ 215; distinctness at rho = 1.75 -> 0.444, t ~ 19; 3.1's E[d]
~ 2e-4, sd[d] = 0.0375, band 0.030, margins +1.80; 3.2's E[d] =
6.125, sd[d] = 3.5, rho = 1.75, m_A = +1.80, m_B = -4.33; the 2.3
Gaussian drift/fluctuation identity; the graded-channel conversion
(0.5-1 nat -> rho 0.5-0.71); the centered-vs-uncentered rejection
numbers (~240 at-band, ~13,000 for the 3.2 pair).

v3. Structural validity claims: the union-null min construction (no
internal budget split) and its two-stream extension; live-committed
cross-scoring previsible, hence valid, with both rejected poles'
anti-cases checking out; nomination-at-stopping-times conditional
validity with cost booked in the monitor count; the distinctness
both-crossing alpha bound (modulo m6's wording); monitor-state decay
as previsible shrinkage preserving supermartingale validity.

v4. The commissioned hard questions, honestly resolved: day/night
birth-then-no-destructive-remerge holds via per-channel DIVERGENT
certificates on the near-deterministic regime channels with the
sub-band graded case and the limiting all-sub-band world owned, and
the lifetime exposure honestly delegated to SM-26; the birth
direction is a pure likelihood ratio and keeps its verified clocks
regardless of MAJOR 1; the churn cure is correctly scoped (artifact
class closed structurally; sub-band residue -> SM-24); the ripeness
disease is resolved for stored summaries with the two honest
residues named (decay-confounded distinctness -> SM-25; young pairs
certify at the sculpting rate under SM-4); hover-forever states are
admitted (asymmetric divergence named; sparse-traffic and
never-co-activating limits declared).

v5. Rulings #10-#13 preserved as in passes 1-2; the new machinery
(SM-24, SM-25, SM-26, the totality rule) touches none of them; the
one ruling-wording defect is m1 (a misstatement, not a design
violation). No tuned thresholds: every boundary is a declared rate,
a reused constant, a self-measured scale, or an owned unit
convention; the early-hoist wealth-as-currency bridge remains
correctly PENDING, not adopted.

v6. Readability and hygiene: ASCII clean (scanned); no experiment
code names; no bare cross-references (the one file reference is the
sanctioned companion-document statement); definitions inline at
first use; measured figures quoted consistently with the audited
values verified in passes 1 and 2 (spot-checked against the pass-2
v7 list: +160-nat wall vs -70 pro-merge, +0..+3 newborn behavior,
+172..+280 vs -5..-9 context wall, 0.17-0.31 cost with 82-87
percent clustering, ~300-tick birth at wealth 8.6-10.2 vs 6.91,
33-44/79 blob contexts, monopoly purity ~0.2, 9/12 reabsorbed with
two at zero, ~30x dedup divergence -- all unchanged in the draft).

--------------------------------------------------------------------------
### WHAT PASS 4 SHOULD CHECK AFTER REVISION
--------------------------------------------------------------------------

1. The null-scope register entry (MAJOR 1): whichever resolution is
chosen, confirm the betting-form section no longer claims oracle
growth against the nonparametric null; if (i), confirm the
model-scoped declaration is explicit in 2.2/2.5 and SM-3 and that
the certificate language says what family the verdict is scoped to;
if (ii), re-derive every clock (trigger, per-channel, guards,
distinctness, SM-24 periods, SM-25 race, Section 5 cadences) at the
range-limited rates and re-check every race and "handful" claim.
2. The shape-precedence pin (MAJOR 2): certificates bind on
certified support; 6.1(2)'s "unchanged" qualified; the vacuous-
children cycle explicitly closed; 3.1/3.4 headlines re-checked
against the pinned rule.
3. Minors m1-m6, especially the SM-25 ruling-wording fix (m1) and
the Gaussian-shape labeling (m2).

==========================================================================
## PASS 4 (2026-08-04)
==========================================================================

VERDICT: NOT APPROVED -- one major issue, three minors. The pass-3
repairs are genuine and correctly executed: the null-scope problem is
now a fully registered author choice (SM-3) with an explicit
convention ("every clock quoted is a reading-(i) clock"), the
contamination counterexample and both inflated clocks re-derive at the
quoted magnitudes, the certificate-precedence pin (SM-23) closes the
vacuous-children re-parking of the record wall, and all six pass-3
minors are fixed (each re-verified below, including the chi-square
MAD/sd = 0.684 figure and the r ~ 2.1-2.2 flip point, which I
re-derived exactly). The commissioned hard questions are now answered
honestly end to end: day/night birth-then-no-destructive-remerge holds
per-channel with the lifetime exposure delegated to SM-26; the churn
closure is correctly scoped to the measured artifact class; the
ripeness residues are named; the hover-forever states are admitted.
But the one place the sub-band churn residue is supposed to be
dischargeable -- the SM-24 coherence ruling -- does not survive
re-derivation: option (b) is ill-defined as stated, contradicts
SM-23's own precedence clause, and does not exclude the oscillator it
claims to exclude; and option (a) silently destroys the split side's
pure-likelihood-ratio validity, importing the SM-3 problem into the
one instrument the draft celebrates as untouched by it. Since 2.9,
3.2, and 6.2 all lean on "under (a) or (b) stationary-world
oscillation is excluded by construction", this is a major defect in an
author-facing register entry, not a wording slip.

--------------------------------------------------------------------------
### MAJOR 1. SM-24's two closure options are both unsound as stated:
### (b) is ill-defined, contradicts SM-23, and fails to exclude the
### oscillator; (a) breaks the split side's validity; the claim
### "under (a) or (b) oscillation is excluded by construction" does
### not hold for either
--------------------------------------------------------------------------

The stationary sub-band oscillator (2.9, worked at rho = 0.5:
consolidate ~215, re-split ~80-100, repeat) is real -- I re-derived
the cycle and both periods. The draft's discharge is SM-24, and 2.9
and SM-24 both state: "(a) or (b) exclude stationary-world
oscillation by construction". Neither branch of that sentence
survives scrutiny.

(A) OPTION (b) HOIST-FLOOR -- "a consolidation whose evidence is
sub-band everywhere executes as hoist only, never destructive merge,
so the 're-split' is just overrides that never dissolve" -- has three
independent defects:

  (i) IT CONTRADICTS SM-23 BY CONSTRUCTION. A sub-band pair
      consolidates precisely BY certifying SHARED channel by channel
      (that is what the hover crossing at rho < 0.798 is). SM-23's
      precedence clause -- added in this same revision -- says SHARED
      certificates BIND: "an all-SHARED no-residue ledger admits
      exactly one shape -- full merge -- and the arbitration cannot
      answer parent-with-children there." The rho = 0.5 worked pair
      reaches exactly that ledger. SM-24(b) orders hoist-only on the
      same configuration where SM-23 orders full-merge-only. The two
      register entries cannot both be ratified as written, and the
      draft nowhere notices the collision.
  (ii) THE PREDICATE IS NOT CERTIFIABLE. "Evidence sub-band
      everywhere" is supposed to distinguish a nonzero-but-sub-band
      drift from a truly zero drift -- but no finite evidence
      distinguishes drift 0 from drift epsilon; that is the exact
      impossibility 2.2 invokes to justify interval nulls in the
      first place. Every consolidation's evidence is "sub-band" (the
      hover verdict is the certificate that it is); read literally,
      (b) makes ALL consolidations hoist-only and true duplicates
      never fully merge -- contradicting the flagship 3.1 verdict
      (full merge in ~15-30 encounters), 4.4's duplicate-night-
      context merge, and SM-23. Any operational repair ("terminal
      |dbar| above X but below band") introduces X -- a threshold,
      in the one document that bans them.
  (iii) EVEN GRANTED, IT DOES NOT EXCLUDE THE OSCILLATOR. Suppose
      (b) is read as "all consolidations execute as hoist; full
      merge only via subsequent child dissolution" (the only
      well-defined reading I can construct). Under SM-23 the
      SHARED-certified channels must POOL into the parent, so
      nothing carries the sub-band difference as an override -- the
      claim "overrides that never dissolve" is false because there
      ARE no overrides; the children are vacuous. Each child's
      committed state still sits at its own mean, 0.5 sigma from
      the pooled parent: the child-vs-parent dissolution monitor
      (3.3) sees rho' ~ 0.25 -- sub-band -- and hovers at growth
      (0.798 - 0.25)^2/2 ~ 0.15 nats/event, crossing in ~50 events.
      Dissolution is the draft's own "sanctioned path completing
      hoist into merge" (SM-11 verbatim), so the destructive merge
      completes through the back door, the merged structure
      mispredicts at KL ~ 0.11, the re-split fires, and the
      oscillator returns with ~50 events of added period. The only
      way to stop it is to hoist-floor DISSOLUTION too -- which
      (b) never states, and which would park permanent vacuous
      children under every sub-band pair: the parent-with-two-
      spurious-children configuration that this document elsewhere
      treats as the DECISION-16 disease (3.4, 6.1, SM-23 all argue
      against exactly this parked shape). So under (b) the cycle is
      either delayed or converted into the parked configuration;
      it is not excluded.

(B) OPTION (a) BAND-SHARE -- "consolidation-born structures pass the
pair's terminal band Delta to the split side as the challenger's
required margin" -- is arithmetically effective (at rho = 0.5 the
re-split drift ~0.112 nats/event sits far below the terminal band
~0.8 nats, so the re-split is blocked; verified) but has an unstated
validity cost. The split side's wealth is currently a pure likelihood
ratio -- the property 2.5 and SM-3 celebrate ("an e-process under its
null by construction, with no betting form, no band") and lean on to
keep the birth direction's verified clocks. A required margin changes
the null from "the incumbent's law" to "any law where the
challenger's edge is at most Delta" -- and exp(sum(d_i - Delta)) is
NOT a supermartingale under E[d | past] <= Delta (Jensen: one factor
has expectation e^{E[d] - Delta + O(Var)} which exceeds 1 for any
noisy law near the margin). Making the margined split wealth valid
requires exactly the betting-form-plus-null-scope machinery of 2.5,
with its own SM-3 choice and its own clock inflation under the
nonparametric reading -- on the split side, whose pure-LR status the
draft's SM-3 entry explicitly contrasts as unaffected. Choosing (a)
therefore re-opens the split side's validity and clocks; the register
entry must say so, else the author ratifies (a) believing it is free.

(C) CONSEQUENCE FOR THE DRAFT'S CLAIMS. 2.9's and SM-24's "(a) or
(b) exclude stationary-world oscillation by construction" is false
for (b) and unpriced for (a); 3.2's "the reversible-hoist route is
option (b) of that ruling" inherits (b)'s incoherence; 1.2's scope
note and 6.2's closure statement ("that residue is discharged by the
coherence ruling SM-24") promise a discharge the register cannot
currently deliver. The honest current state is: option (c) (accept
and journal the cycle) is the only well-defined option as written;
(a) is repairable at a stated validity price; (b) needs either a
certifiable predicate plus an explicit SM-23 amendment plus a
dissolution rule, or withdrawal. The oscillator section itself is
correct and honestly worked -- the defect is confined to the
discharge options and the "excluded by construction" claim.

--------------------------------------------------------------------------
### MINOR FINDINGS
--------------------------------------------------------------------------

m1. THE GUARD CLOCK IS A READING-(ii) NUMBER WEARING THE READING-(i)
CONVENTION, AND ITS DERIVATION SENTENCE IS ARITHMETICALLY WRONG.
2.5's guard correction says "a betting wealth cannot collect the raw
margin -- only the standardized-squared betting rate, ~0.33
nats/event at the worked standardized margin -- so the guards clear
in ~21 events", repeated in 2.6 and 3.1 ("the capped betting rate").
Re-derive the worked margin: a Gaussian predictive at s = 0.08
scoring its own population against the uniform fallback gives
m = 2.30 - z^2/2, so E[m] = 1.80 but Var[m] = Var[z^2/2] = 0.5 --
the standardized margin is 1.80/0.707 ~ 2.5, the reading-(i)
betting rate is E^2/(2V) ~ 3.2 nats/event, and the guards clear in
~3-6 events including the mixture cost (close to the "4-6" of the
earlier drafts the correction overturned, by coincidence of
1.8 ~ sqrt(2 x 3.2 x 0.5)). The quoted 0.33/~21 is the
range-capped nonparametric rate (eps ~ E[m]/c ~ 0.3, growth
~ -ln(1-eps)) -- i.e. a reading-(ii) figure -- inside a document
whose stated convention is that every quoted clock is reading-(i).
No conclusion flips: the guards are never the binding clock under
either reading (3-6 < 27 under (i); 21 < 100-110 under (ii)), and
"slightly ahead" stays true. But the sentence as written misstates
the standardized margin by ~3x and violates the document's own
clock convention; either exhibit the variance convention that
yields a standardized margin of 0.81, or restate the guard clock as
~3-6 events under reading (i) with ~21 as the reading-(ii) figure.

m2. THE DUPLICATE-NIGHT-CONTEXT PER-CHANNEL CLOCK IS UNDERSTATED.
4.4 Phase 2's duplicate pair (posteriors 0.20 vs 0.21 at predictive
scale 0.03) has k ~ 0.33, rho ~ 0.17 -- not 0 -- so the SHARED
certification rate is (0.798 - 0.17)^2/2 ~ 0.20 nats/event and the
per-channel clock is ~38 events with the mixture cost, not the
quoted "~27 events per channel". Same order, conclusion unchanged
(the merge completes over tens of cycles either way); pass 2
verified this case at "30-45 events" and the draft kept the rho = 0
figure. Restate or drop the parenthetical precision.

m3. THE BAND SEED'S SCALE IS AMBIGUOUS AT NOMINATION. SM-2 seeds the
band accumulators at "0.798 x floor/s nats" with s "the predictive
scale". At nomination the two members generally hold DIFFERENT
predictive scales (that is much of what founding noise is), and the
seed does not say which s -- A's, B's, the coarser, or the pooled.
One clause fixes it (the conservative choice is the larger scale,
which gives the smaller seed band); as written the seed is
underdetermined in exactly the young-pair regime it exists for.

--------------------------------------------------------------------------
### VERIFIED CORRECT (re-derived independently this pass)
--------------------------------------------------------------------------

v1. Pass-3 fix tracking, both majors. MAJOR 1 (null scope): SM-3 now
owns the validity gap with the contaminated-member counterexample
stated in the register itself; 2.5 derives it in text; the
reading-(i) convention is declared once and used consistently
(modulo m1 above); 2.6's headline is scoped to its null reading;
2.1's old "never sets the firing time" is replaced by the honest
either/or; the certificate-declaration requirement is present for
reading (i); the races-must-be-re-derived warning covers SM-24,
SM-25, Sections 4-5, and 2.7. I re-derived the counterexample
independently: in 3.1 units (Delta = 0.030, Var = 0.0014,
lambda* ~ 21), the contaminated null member's one-event factor is
(1-eps) e^{lambda Delta} ~ 1.75-1.88 at the pair-specific range --
the wealth grows under its own null; the claim fails exactly as
stated. The information-theoretic cap re-derives: t* ~ 6.91 c/Delta
gives ~100 events at pair range c ~ 0.43 and ~1150 at c ~ 5,
matching the quoted 100-110 and ~1100. The birth direction's
exemption is correct: its wealth is a per-event likelihood ratio of
a previsible (possibly time-varying) mixture predictive against the
frozen incumbent, which is a nonnegative martingale under the null
regardless of weight evolution, with no betting parameter -- I
checked that evolving ledger-mass weights are harmless HERE (each
factor has conditional expectation 1 for any previsible mixture),
unlike the 2.9 global average of accumulated wealths, which the
draft correctly keeps flagged as unproven. MAJOR 2 (shape
precedence): SM-23 now carries both clauses; certificates bind on
certified support; the record's freedom is scoped to
OPEN/unexercised residue, DEAD routing, and founding detail; the
all-SHARED corner admits full merge only; the vacuous-children
cycle is explicitly closed at equivalence fires and dissolution
fires; 6.1(2)'s "unchanged" is now "unchanged in FORM; bounded in
AUTHORITY"; 3.1 and 3.4 state their dependency on the pin. The
asymmetry argument with the split side stands.

v2. Pass-3 minors m1-m6, all fixed and re-verified: SM-25 now
correctly states ruling #6 (means never decay; width freezes for
cross-scoring only); the Gaussian-shape ownership note in 2.6 is
present and correct -- I re-derived MAD/sd for the chi-square
differential: E|z^2 - 1| = 0.968, sd = sqrt(2), ratio 0.684
exactly as quoted, and the SM-25 flip point moves to r ~ 2.15-2.2
(ln r - (1 - 1/r^2)/2 over 0.707(1 - 1/r^2) crosses 0.684 between
r = 2.1 and 2.2), matching the re-quoted "~2.1-2.2x"; the dusk
worst corner is now "3-7 buckets" and re-derives ((6 + 6.91)/2.0 ~
6.5); the band seed has its nats translation (0.798 x floor/s --
dimensionally consistent via the 2.3 identity sd[d] = separation/
scale, modulo m3's ambiguity); 2.9's hysteresis paragraph now
carries both clocks; 2.4 drops the independence claim and uses only
P(both) <= P(either) <= alpha, which is valid.

v3. Core arithmetic re-derived from scratch: hover growth 0.318 and
t* ~ 27 (0.318 x 27 - 0.5 ln 27 = 6.94); rho = 0.5 clock ~215
(0.0444 x 215 - 0.5 ln 215 = 6.86); distinctness at the 3.2 pair
rho = 1.75, growth 0.447, crossing ~19-20 (draft: 20-25, includes
variance-estimation cost); 3.1's E[d] ~ 2e-4, sd[d] = 0.0375, band
0.030, margins +1.80; 3.2's E[d] = 6.125 (0.28 x 0.14/0.0064),
sd[d] = 3.5, m_B = -4.33 (including the +1 variance term in
E[z_B^2] = 13.25); the graded-channel conversion rho = k/2 (E[d] =
k^2/2, sd[d] = k), so 0.5-1 nat/event -> rho 0.5-0.7, correctly
below band; the uncentered-band rejection numbers (~240 at-band,
~13,000 for 3.2); SM-26's k = 1 arithmetic (order-one expected
false merges over ~1000 reopenings at alpha_e = 1e-3); the 2.9
global-mixture tax (+ln 100 = 4.6 nats -> t* ~ 42). All match.

v4. The commissioned questions at pass-4 standard: (i) day/night
no-destructive-remerge -- the near-deterministic regime channels
(+2..+4.6 nats/event, low fluctuation, rho far above band, bounded
two-point differentials so genuinely sub-Gaussian at measured scale
-- the model-scope caveat does NOT bite here) carry Ville-protected
DIVERGENT certificates; full merge is excluded while any stands;
the graded sub-band channels and the all-sub-band limiting world
are owned; the rare-extreme differential class that reading (i)
cannot exclude is declared in 2.5(i) -- and the day/night regime
signature (per-tenure recurring flips) is not of that class.
(ii) The equally-bad trap: junk-junk killed by guards (margins ~-10
verified); opposite-behavior killed by mutual streams; compensating
channels killed per-channel; both-useless channels routed DEAD;
at-fallback channels ride OPEN. All four forms covered.
(iii) T-6 churn: artifact class closed structurally (no snapshot
sweep exists); sub-band residue correctly delegated -- but the
delegation target is defective (MAJOR 1). (iv) Hover-forever:
asymmetric divergence named as the fourth state; starvation routed
through SM-22's reversibility cap; sparse-traffic honestly open.
(v) Ripeness: stored summaries demoted everywhere; the two residues
(SM-25 decay-confounded distinctness, SM-4 sculpting-rate pricing
for young pairs) named and registered; no shadow-private aging
state exists under live-committed scoring.

v5. Measured figures re-spot-checked against the audited campaign
record this pass: the +160..+162-nat behavioral wall vs -70.6
feature pro-merge; context wall +172..+280 nats vs constant -5..-9
novelty score; birth within ~300 ticks in every seed at wealth
8.6-10.2 vs the 6.91 boundary; 0.17-0.31 absolute night-motion
prediction cost with 82-87 percent failure clustering; 33-44 blob
contexts (79 long-horizon) for 4 situation types with zero merges;
serial-monopoly purity ~0.2; 9/12 bifurcation children reabsorbed.
All match the record verbatim.

v6. Rulings: #10 (contexts re-match as themselves; the tier port
adds a fire outcome, does not touch assignment), #11 (streams from
relations/transforms, membership derived, scene channels gated on
SM-16), #12 (firing is not birth; birth is the reserved-mass
comparison winning at re-arbitration -- inside the ruling's two
open degrees of freedom), #13 (extended to the family with the tex
amendment flagged as an amendment), and #6 (decay widens at fixed
mean -- correctly quoted in 7.5 and SM-25 after the pass-3 fix).
No violations. No tuned thresholds outside MAJOR 1's (b) predicate:
every boundary is a declared rate, a reused constant, a
self-measured scale, or an owned unit convention; the early-hoist
bridge remains correctly PENDING.

v7. Hygiene: ASCII clean (scanned); no experiment code names; no
bare cross-references (the companion-document pointer in the
preamble is the sanctioned one); definitions inline at first use;
the register's 26 entries each carry recommendation or option set
with rejected alternatives argued. Readability for the author
holds throughout; Sections 1-2 remain self-contained.

--------------------------------------------------------------------------
### WHAT PASS 5 SHOULD CHECK AFTER REVISION
--------------------------------------------------------------------------

1. The SM-24 repair (MAJOR 1): option (b) either withdrawn or given
a certifiable predicate PLUS an explicit SM-23 interaction rule PLUS
a dissolution-side statement (and the vacuous-children/parked-
configuration consequence owned); option (a) annotated with the
split-side validity cost (margined split wealth needs a betting form
and its own null-scope choice; pure-LR status and verified clocks no
longer carry over); the "(a) or (b) exclude oscillation by
construction" sentences in 2.9 and SM-24 rescoped to whatever
survives; 3.2's option-(b) pointer and 6.2's discharge promise
re-checked against the repaired entry.
2. The guard-clock relabel (m1): one consistent derivation, each
figure tagged with its null reading.
3. m2 and m3: the duplicate-context clock restated; the seed scale
pinned.

==========================================================================
## PASS 5 (2026-08-04)
==========================================================================

VERDICT: APPROVED -- zero major issues, six minors. The pass-4 repairs
are genuine and correctly executed, and this pass's independent
re-derivation of the full arithmetic (every worked clock recomputed
numerically under the document's own mixture-cost convention), the
validity constructions, the commissioned hard questions, ruling
compliance, the no-thresholds discipline, register completeness, and
hygiene found nothing that invalidates a headline claim, contradicts a
ruling, introduces a threshold, or misprices a register recommendation.
The six minors are one-or-two-sentence repairs each: two arithmetic
figures off by ~15-45 percent with no conclusion changed (one of them
introduced by pass 4's own review, corrected below), three statement
gaps (per-channel band ownership, the per-channel SHARED stream
quantifier, reversibility wording under band-share), and one
convention-ownership sentence. None blocks author ratification; all
should be fixed in the next editing touch.

--------------------------------------------------------------------------
### PASS-4 FIX TRACKING (all verified)
--------------------------------------------------------------------------

MAJOR 1 (SM-24) is correctly repaired. Option (b) hoist-floor is now
REJECTED in both 2.9 and SM-24 with all three pass-4 findings
incorporated: the uncertifiable sub-band predicate (the 2.2
impossibility, with the read-literally consequence that it denies full
merge to true duplicates against 3.1/4.4), the head-on SM-23
contradiction (all-SHARED-admits-full-merge-only vs hoist-only on the
same configuration), and the failure to exclude the oscillator (SHARED
channels pool under SM-23, the vacuous children dissolve through the
sanctioned 3.3 path -- rho' ~ 0.25 re-derived: child mean 0.5 s from
the pooled parent at parent scale 1.118 s gives k' = 0.447, rho' =
0.224 -- restarting the cycle; flooring dissolution parks the
DECISION-16 configuration). Option (a) band-share now carries the
sound construction (the D_plus banded betting e-process run IN PLACE
OF the pure-LR challenger wealth on consolidation-born structures,
with the Jensen argument stated against the naive
margin-inside-the-LR form -- correct: exp(sum(d_i - Delta)) is not a
supermartingale under E[d | past] <= Delta) and the declared price
(the split side acquires the betting form and SM-3's null-scope
choice on consolidation-born structures; pure-LR status and verified
clocks scoped to structures without a consolidation certificate --
also correctly cross-imported into 2.5 and SM-3). The "excluded by
construction" sentence is correctly rescoped ("under (a) ... at the
stated scoping price; under (c) it is priced but real; no third
closure survived review"), 3.2's old option-(b) pointer is gone
(replaced by the honest band-share-or-oscillate caveat), 6.2's
discharge promise now names band-share at its stated price with the
(c) fallback, and 1.2's scope note matches. The band-share
oscillator-exclusion arithmetic verifies: re-split drift ~0.11
nats/event against terminal band ~0.798 nats (rho = 0.5 pair:
separation 1 sigma gives sd[d] = 1, band = 0.798) -- deep inside the
banded null.

Pass-4 minors: m1 fixed -- the guard clock is restated at the
reading-(i) rate with the derivation exhibited (E[m] = 1.80, Var[m] =
0.5, standardized margin ~2.5, rate ~3.2 nats/event; my recomputation:
raw crossing ~2-3 events, so the quoted ~3-6 with variance-estimation
cost is right), and the old 0.33/~21 figure is correctly relabeled as
the reading-(ii) mislabel it was. m2 addressed -- the duplicate-
night-context case now uses rho ~ 0.17 and growth ~0.20 nats/event
(both correct) -- but the clock quoted from pass 4's own review is
itself arithmetically wrong; see minor 1 below (the error is pass 4's,
faithfully transcribed). m3 fixed -- the seed scale is pinned to the
LARGER of the two members' committed predictive scales, and the
conservative direction verifies: larger s gives a smaller seed band,
a smaller band slows consolidation and widens the Ville-protected
directional nulls, so the choice errs against false merges.

--------------------------------------------------------------------------
### MINOR FINDINGS
--------------------------------------------------------------------------

m1. THE DUPLICATE-NIGHT-CONTEXT CLOCKS ARE MISQUOTED UNDER THE
DOCUMENT'S OWN CONVENTION. 4.4 Phase 2 quotes "~38 events per channel
with the mixture cost, the trigger arming within ~30 pooled events"
for the rho ~ 0.17 duplicate pair. Solving g*t - 0.5 ln t = 6.91 at
g = (0.798 - 0.17)^2 / 2 ~ 0.199 gives t* ~ 44 -- for BOTH clocks
(every channel of this pair sits at rho ~ 0.17, so the pooled trigger
differential does too; the ~27-30 figure is the rho = 0 headline,
which this pair is not at). The ~38 comes from pass 4's m2, which was
itself off (0.20 x 38 - 0.5 ln 38 = 5.78, short of 6.91); the fault
is the reviewer's, now corrected: quote ~44-45 for both, or "about
forty-five". Same section, same genus: the hoist-floor rejection's
vacuous-children dissolution clock "~50 events" at growth 0.15 is
~46 raw but ~60 under the stated mixture-cost convention. No
conclusion moves (the merge still completes over tens of cycles; the
oscillator still restarts under (b)); the document's convention
("every clock includes the mixture cost") should be applied to its
own numbers.

m2. PER-CHANNEL BAND OWNERSHIP IS UNSTATED. The per-channel wealths
(2.8, SM-21 "same betting form and band") need per-channel band
accumulators self-measured on that channel's own events -- the 4.4
Phase 2 arithmetic presumes exactly this (regime-channel rho is
computed against the channel's own fluctuation, not against a
pair-level aggregate band diluted or inflated by other channels'
events) -- but no sentence says the band accumulators exist per
channel, and 2.9's COST paragraph counts only "the band accumulators"
alongside the twelve pair-level wealth scalars. Consequential
ambiguity downstream: SM-24(a) passes "the pair's terminal band" to
the split side, which for a multi-channel structure is underdetermined
(pair-level aggregate vs the challenged channel's own terminal band;
the oscillator arithmetic that justifies band-share is per-channel).
One sentence in 2.8 (each exercised channel keeps its own band
accumulators, same construction, same seed rule), one COST clause, and
one word in SM-24(a) (the PER-CHANNEL terminal band) close it.

m3. THE PER-CHANNEL SHARED CERTIFICATE NEEDS ITS STREAM QUANTIFIER
STATED. 2.8 defines SHARED as "its own min-of-four cleared the
boundary" without saying ON BOTH STREAMS. The pair-level collision
this could cause is already precluded elsewhere (SM-5: destructive
consolidation ALWAYS requires both streams; SM-22 licenses only
reversible edits on a starved pair), but the per-channel definition
is the input to SM-23's precedence clause ("an all-SHARED no-residue
ledger admits full merge only"), and if one-stream certificates could
compose an all-SHARED ledger on a starved pair, SM-23 would order the
full merge SM-22 forbids. Add the both-streams qualifier to the
SHARED definition (and, for symmetry, state whether DEAD's mirrors
are per-stream or pooled), so the two register entries cannot be read
into collision.

m4. REVERSIBILITY WORDING VS BAND-SHARE, AND THE FROZEN BAND'S CLOCK.
2.3's caveat says sub-band persistent differences are consolidated
"(priced, slowly, reversibly -- worked in 3.3)" and 3.2 says "the
hoist path keeps the edit reversible". Under SM-24(a) -- the
recommended option -- the entire point of band-share is that reversal
of a sub-band consolidation then requires ABOVE-terminal-band
evidence: reversibility becomes conditional on the world developing a
difference the pair's certified resolution can see. Qualify both
sentences ("reversible at ordinary prices under SM-24(c); under
SM-24(a), reversal requires above-terminal-band divergence"). Related
statement gap: the inherited terminal band is the one frozen-forever
scalar in a family where every other statistic decays or is a
declared constant -- state that it is a certificate constant, not a
decaying statistic, and note the semantic coherence check that makes
freezing tolerable (for mean-gap differentials drift k^2/2 and
fluctuation k move together, so drift-below-the-frozen-nat-band
approximately coincides with current-sub-band unless the
differential's fluctuation scale drifts materially post-merge --
sharpening predictives RAISE drift faster than fluctuation, so real
differences escape the frozen band as evidence accrues).

m5. THE COST ACCOUNTING OMITS THE DEAD MIRRORS. 2.9 counts "twelve
wealth scalars (six per stream)"; 2.8's DEAD certification adds two
mirror e-processes (against E[m_A | past] >= 0 and E[m_B | past] >=
0) wherever they run. If the mirrors run per channel only (the
natural reading -- DEAD is a per-channel state), say so and count
them under the per-channel line; if they also run at pair level, the
twelve is fourteen.

m6. SM-26(b)'S GEOMETRIC RATIO IS AN UNOWNED CONVENTION. The document
owns the band multiplier (1.0 x centered MAD) as a declared unit
choice precisely so the no-tuning claim is exact; SM-26(b)'s
"alpha_e * 2^-i" contains the same species of constant (the ratio
1/2, fixing the lifetime budget at 2 alpha_e) without the ownership
sentence. One clause ("the halving ratio is a declared convention,
not a fitted quantity; any fixed ratio r < 1 bounds the budget at
alpha_e/(1-r)") makes the claim exact there too.

--------------------------------------------------------------------------
### VERIFIED CORRECT (re-derived independently this pass)
--------------------------------------------------------------------------

v1. THE WORKED TRUE-DUPLICATE (MULE) NUMBERS, END TO END: E[d] =
(mu_A - mu_B)(mu* - midpoint)/s^2 ~ 2e-4 nats at the stated
posteriors; sd[d] = 0.003/0.08 = 0.0375; band 0.798 x 0.0375 =
0.030; margins E[m] = ln(1/(0.08 sqrt(2 pi))) - 1/2 + ln 2 = +1.80;
hover growth 0.318, trigger t* = 26.9 (numerically solved with
mixture cost); guards at rate E^2/2V = 3.24 nats/event, raw crossing
~2-3 events (quoted 3-6 with estimation cost -- conservative, fine);
full merge on the per-channel clock ~27 events per exercised channel,
~15-30 encounters at 1-2 dedup events per channel per encounter. The
wall-immunity argument holds under its two declared dependencies (the
illustrative near-identity assumption, labeled; the SM-23 precedence
pin, stated in-text).

v2. THE DAY/NIGHT LIFECYCLE NUMBERS, END TO END. Phase 1: worst
corner (6 + 6.91)/2.0 ~ 6.5 -> "3-7 dusk buckets" correct;
re-arbitration margin +12..+20 consistent with the audited prototype
record (verified birth ~300 ticks, every seed, wealth 8.6-10.2 vs
6.91). Phase 2: near-deterministic regime channels at +2..+4.6
nats/event with low fluctuation sit far above band, are bounded
two-point differentials genuinely sub-Gaussian at their measured
scale (the reading-(i) caveat does not bite), and carry
Ville-protected DIVERGENT certificates; graded channels convert at
rho = k/2 to 0.5-0.7, correctly owned as sub-band; the mixed ledger
routes to hoist-with-overrides under 2.8, full merge excluded while
any DIVERGENT certificate stands; the limiting all-sub-band world is
owned as the declared band-relative semantics; the lifetime exposure
is correctly delegated to SM-26 (k = 1 arithmetic re-verified:
order-one expected false destructive merges over ~1000 reopenings at
alpha_e = 1e-3, geometric option bounding it at 2 alpha_e). Phases
3-4 consistent with the record and the hoist arithmetic. The same
instrument that births the pair does not destructively re-merge it,
for the worked world, with the honest limits stated.

v3. VALIDITY AND ALPHA DISCIPLINE. The interval null is correctly
motivated (point-null complement-interior empty); the six-wealth
union-null min construction needs no internal budget split (any null
law makes one component a supermartingale; min is below it; Ville);
the two-stream requirement extends it validly; the distinctness
both-crossing bound uses only P(both) <= P(either) <= alpha (no
independence claimed); optional stopping is covered by Ville under
the DECLARED null scope, with nomination-at-stopping-times booked in
the monitor count and the attention/saliency gap declared
symmetrically with the identity monitors; alpha across pairs is
linear per firing family (SM-7) with the certificate-shape residue
declared out-of-bound, and lifetime accumulation under re-nomination
owned by SM-26. The SM-3 contamination counterexample re-derives
exactly (3.1 units: lambda* ~ 21, factor 0.93 e^0.63 ~ 1.75 > 1),
as do the reading-(ii) clocks (6.91 c/Delta: ~100 at pair range
0.43, ~1150 at c = 5). The interval width is genuinely
tuning-free-modulo-owned-conventions: self-measured centered MAD,
declared 1.0 multiplier, seeded at the noise-floor translation with
the conservative scale choice, decaying on the ordinary schedule --
the multiplier and seed are declared unit choices doing declared
work, which is the exact standard the document sets for itself.

v4. THE EQUALLY-BAD TRAP, ALL FORMS: junk-junk killed by the guards
(margins ~-10 nats re-verified); opposite-predictions killed by
mutual per-stream testing (+6.1/-6.1 cancellation blocked); 
compensating channels killed by per-channel certificates;
both-useless channels routed DEAD and excluded from all-SHARED in
both directions; at-fallback channels ride OPEN (conservative);
equally-wrong-but-informative pairs certify SHARED, which is the
declared interchangeability semantics, not a trap. Covered.

v5. RIPENESS AND CHURN. No shadow-private aging state exists under
live-committed cross-scoring (SM-4/SM-6); the two named residues
(SM-25 decay-confounded distinctness, with the chi-square flip point
re-verified at r ~ 2.15-2.2; SM-4 sculpting-rate pricing for young
pairs) are registered with discharge options; the T-6 churn class is
closed structurally for the measured artifact class (no snapshot
sweep exists; the empty-record zero comparison cannot recur) with
the sub-band residue honestly delegated to a now-sound SM-24. The
oscillator arithmetic re-verifies (consolidate ~216, re-split ~62
pure events plus cold start, KL 0.1116 at pooled scale 1.118 s).
Hover-forever is honestly resolved: asymmetric divergence named as
the fourth long-run state closing only by decay retirement;
starvation routed through SM-22's reversibility cap; sparse-traffic
and never-co-activating limits declared open.

v6. CONSISTENCY AND COMPLETENESS. Rulings #10, #11, #12, #13 (and
#6 in the decay sections) preserved as verified in passes 1-4; the
pass-4 repair touches none of them. The retained existing-design
machinery (inheritance, founding replay, acquisition ladder,
adoption/eviction, re-accounting plus SM-14) is depended on without
contradiction; the trigger-vs-founding division carries the SM-23
precedence pin so the two deciders cannot disagree on certified
support; the supersession list names merge, dissolution, and hoist
triggers plus DECISION 16. The context tier is designed to the
concept tier's standard (tenure-grain nomination, the three measured
faces each worked, SM-15/16/17 registered). Costs are bounded
without cap constants (traffic-proportional, storm-consumes-fuel
scoped to consolidating pairs, SM-26 residue owned) modulo the m2/m5
accounting sentences. The register's 26 entries cover every
author-facing choice found in five passes; no threshold hides
anywhere (m6 is an ownership sentence, not a tuned constant).

v7. HYGIENE. ASCII clean (scanned); no experiment code names
(scanned); the one file reference is the sanctioned companion-
document statement; definitions inline at first use; measured
figures spot-checked again against the audited record (+160-nat wall
vs -70 pro-merge; +0..+3 newborn behavior; +172..+280 context wall
vs -5..-9; 0.17-0.31 cost, 82-87 percent clustering; ~300-tick birth
at 8.6-10.2 vs 6.91; 33-44/79 blob contexts, zero merges; monopoly
purity ~0.2; 9/12 reabsorbed, two at zero; ~30x dedup divergence) --
all match.

--------------------------------------------------------------------------
### DISPOSITION
--------------------------------------------------------------------------

APPROVED for author review. The six minors above are editorial-scale
repairs (two number corrections, three statement gaps, one ownership
clause); none affects any register recommendation, any headline
claim, or any ruling. The document is ready for the author to walk
the SM register; the binding external dependency remains the
encounter-boundary ruling (SM-9), which the document correctly
declares rather than assumes.

==========================================================================
## Pass 5 minor-fix application (2026-08-04)
==========================================================================

All six pass-5 minors applied to the draft, minimally, with no register
recommendation, headline claim, or ruling touched. Dispositions:

m1 FIXED. 4.4 Phase 2 duplicate-night-context clocks corrected under
the document's own mixture-cost convention: at rho ~ 0.17 (growth
~0.20 nats/event) both the per-channel clock and the pooled trigger
now quote ~44-45 events (replacing the erroneous ~38 and ~30), with
the note that every channel of that pair sits at rho ~ 0.17 so the
pooled differential is not at the rho = 0 headline. The hoist-floor
rejection's vacuous-children dissolution clock is now ~60 events
(mixture cost included) in both 2.9(b) and SM-24, replacing ~46-raw
"~50". Verified no conclusion depends on the old numbers: the merge
still completes over tens of cycles, and the option-(b) oscillator
still restarts.

m2 FIXED. 2.8 now states that each exercised channel carries its own
band accumulators (centered-MAD pair of 2.3, self-measured on that
channel's own events, same construction and seed rule), so per-channel
wealths bet against per-channel bands; 2.9 COST counts them under the
per-channel line; 2.9(a) and SM-24(a) now pass the challenged
channel's OWN terminal band (per-channel, not the pair-level
aggregate) to the split side for multi-channel structures.

m3 FIXED. 2.8's SHARED definition now carries the both-streams
qualifier (a channel is SHARED only when its min-of-four clears on
BOTH streams), with the note that a starved pair can therefore never
compose an all-SHARED ledger -- precluding the SM-23 full-merge /
SM-22 reversibility-cap collision. DEAD's stream quantifier stated
for symmetry: mirrors pool across streams (one-place facts).

m4 FIXED. 2.3's "reversibly" and 3.2's "keeps the edit reversible"
both qualified: reversal at ordinary prices under SM-24(c) only;
under the recommended SM-24(a) band-share, reversing a sub-band
consolidation requires above-terminal-band evidence. 2.9(a) (and
SM-24(a) in brief) now states the inherited terminal band is a
FROZEN certificate constant -- the one non-decaying scalar -- with
the mean-gap coherence argument for why freezing is tolerable
(drift k^2/2 and fluctuation k move together; sharpening predictives
raise drift faster than fluctuation, so real differences escape the
frozen band).

m5 FIXED. 2.9 COST now includes the DEAD-certification mirror
e-processes of 2.8 and states they run per channel only, never at
pair level (pair-level count stays twelve; per-channel line carries
the six wealths plus the two mirrors plus the channel's band
accumulators).

m6 FIXED. SM-26(b)'s geometric ratio now carries the ownership
clause: the halving ratio is a declared convention, not a fitted
quantity; any fixed ratio r < 1 bounds the lifetime budget at
alpha_e/(1-r) -- owned exactly as SM-2 owns the band multiplier.
