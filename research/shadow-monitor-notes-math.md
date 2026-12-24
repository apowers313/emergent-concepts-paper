# Equivalence-Monitor Mathematics -- Working Notes (Explorer A)

Status: exploratory working notes for the shadow-monitor (equivalence
monitor) direction the author commissioned 2026-08-04. DRAFT discipline:
no tuned thresholds anywhere; every author-facing choice is a numbered
entry in the decision register (Section 13). ASCII only. Self-contained:
every construction used is defined inline; nothing here requires opening
another document.

These notes develop the MATHEMATICS of firing on sustained equivalence.
A companion document (the adversarial draft) will carry the full design;
this file is the derivation record.

--------------------------------------------------------------------------
## 0. The object under construction, in one paragraph
--------------------------------------------------------------------------

The theory already has IDENTITY MONITORS: for a matched instance, an
always-on sequential test (an e-process: a nonnegative wealth process
whose expectation cannot grow under its null hypothesis, so that by
Ville's inequality the probability it EVER crosses log(1/alpha) under
the null is at most alpha) accumulates prequential evidence that
something else out-predicts the committed structure. When wealth crosses
the boundary, identity is reopened (re-arbitration; split/reassign).
That machinery fires only on DIFFERENCE. The proposal is its symmetric
completion: for a nominated pair of structures (two Concepts, or two
Contexts, or a child against its parent's inherited structure), let each
one SHADOW-PREDICT the other's observation stream and accumulate the
per-observation predictive log-loss differential. Three long-run
outcomes: the differential drifts in favor of one side (the existing
monitors' territory -- challenge dies, or reassign/split); or it HOVERS
AT ZERO WHILE BOTH SIDES BEAT THE FALLBACK PREDICTOR. The third outcome
is sustained predictive interchangeability -- the theory's own
definition of sameness -- and the problem solved in these notes is how a
sequential test can FIRE on it, validly, with no tuned constants, and
what executes when it fires (full merge vs hoist-with-overrides).

--------------------------------------------------------------------------
## 1. Setting and notation
--------------------------------------------------------------------------

A nominated pair (A, B): two structures of the same tier. Each has
committed edge state (Beta presence counts; Normal-Gamma value laws with
posterior-predictive Student-t densities; transform outcome statistics
keyed by context). Observations arrive on two attributed streams:

  stream_A = the deduplicated evidence events of instances committed to A
  stream_B = the deduplicated evidence events of instances committed to B

"Deduplicated" means the theory's existing evidence-event rule applied
unchanged: per encounter, the first binding of each feature or
relationship type counts once; for behavior, the first resolution of
each transform type counts once, plus at most one further increment per
type when the outcome changes to a value bucket (bin of
distinguishably-different outcomes, width = the coarser of the channel's
quantization step and its noise floor) not already scored this
encounter. Dwell on a constant behavior contributes exactly ONE event
regardless of duration. Section 8 treats what this rule means in the
equivalence direction.

For an event o on either stream, three log predictive scores:

  l_A(o) = log predictive density/mass assigned to o by A's structure
  l_B(o) = same, by B's structure (shadow-predicting when o is on
           stream_A, and vice versa)
  l_0(o) = same, by the fallback (the background/base-measure predictor
           that matching already prices novelty against: innate base
           rates for presence, base measure 1/R_f for values)

Derived per-event quantities:

  d(o)   = l_A(o) - l_B(o)        the DIFFERENTIAL
  m_A(o) = l_A(o) - l_0(o)        A's MARGIN over fallback
  m_B(o) = l_B(o) - l_0(o)        B's MARGIN over fallback

All three are bounded: every per-event log-ratio in the theory is
floored below by log(1 - crit) (occlusion never disqualifies; no
infinities) and capped above by the log of the base-measure ratio at
the sensor's resolution (order log(R_f / sigma_f), about +3.9 nats at
the declared R_f/sigma_f = 50). Write c for the derived per-event range
bound of d; c is COMPUTED from these declared floors and caps, not
tuned. Nothing below depends on c except a fallback validity bound
(Section 5) and it never sets the firing time in the healthy regime.

SHADOW FORM (register entry E4). When B scores stream_A, which state
does it use? Two candidates:

  (a) FROZEN: B's committed posterior predictive, frozen at nomination
      (the identity monitors' convention for their null).
  (b) PREQUENTIAL OVERLAY: a virtual copy of B, seeded from B's
      committed state at nomination, that scores each stream_A event
      under its current state and then updates by ordinary sculpting --
      never committing anything. (Prequential = predictive-sequential:
      each datum scored by the posterior over the data before it; the
      same shadow species the identity monitors already grow, except
      seeded from B instead of empty.)

Recommendation: (b). Reason, previewed here and worked in 7.5: young
structures differ by founding noise; a frozen young posterior is
unfairly separated from a duplicate by its own one-datum cold start,
while a prequential overlay pays the cold-start once (the standard
(1/2) log n Occam gap) and then tracks -- so the equivalence claim
becomes "B's structure, allowed to keep learning as any live structure
would, predicts A's population as well as A does", which is the
interchangeability the theory means. Both forms are previsible
(computable from strictly-past data), so validity (Section 5) holds
either way.

--------------------------------------------------------------------------
## 2. Why sameness must be an interval null
--------------------------------------------------------------------------

An e-process can only ever CERTIFY REJECTION of its null. A test that
fires on sameness must therefore put DIFFERENCE in the null: the firing
event is "non-equivalence is rejected". But the point hypothesis
"the drift of d is exactly zero" has an empty complement-interior: no
finite evidence can distinguish drift 0 from drift epsilon for every
epsilon, so a test whose null is "drift != 0" can never accumulate
wealth -- there are null distributions arbitrarily close to the truth.
The classical resolution is the interval null (two one-sided tests,
TOST): fix a band of half-width Delta and reject the composite null

  H_neq : |E[d_t | past]| >= Delta      (a material difference exists)

Firing then certifies: "any persistent predictive difference between A
and B is smaller than Delta." The whole no-tuning question concentrates
in one place: where does Delta come from? Section 3. Everything else --
the two one-sided e-processes, the min construction, the guard -- is
forced once the interval null is accepted (Section 4).

This is also the honest semantics of the verdict: the theory's sameness
("predictive interchangeability") is not "identical parameters"; it is
"no difference the predictions can resolve". The interval null is not a
concession to statistics; it is the definition, formalized.

--------------------------------------------------------------------------
## 3. The band Delta: anchored, not tuned
--------------------------------------------------------------------------

### 3.1 The anchor: the differential's own fluctuation scale

Adopted construction (register E1): Delta_t is the SELF-MEASURED
fluctuation scale of the differential itself --

  Delta_t = running mean of |d(o_1)|, ..., |d(o_{t-1})|
            (strictly past events only, so Delta_t is previsible),

i.e. "a persistent difference smaller than one typical fluctuation of
the differential". This is the same self-measured-scale idiom the
theory already uses for its hysteresis dead zones (the merge dead zone
eta is the running mean absolute per-encounter increment of the score
difference it guards). No new constant enters; the band is a measured
property of the pair.

Why this anchor is the right one, and not merely a convenient one: the
fluctuation of d measures the pair's RESOLUTION. For two Gaussian
predictives with means mu_A, mu_B and common scale s scoring data
x ~ N(mu*, s):

  d(x) = (mu_A - mu_B)/s^2 * (x - (mu_A + mu_B)/2)
  E[d] = (mu_A - mu_B)(mu* - (mu_A + mu_B)/2)/s^2
  sd[d] = |mu_A - mu_B| / s                                   ... (3.1)

The drift and the fluctuation carry the SAME factor |mu_A - mu_B|/s: a
pair whose predictives are close has both a small drift and a small
fluctuation, in proportion. Anchoring Delta to sd[d] therefore makes
the equivalence question SCALE-FREE -- "is the standardized drift small
relative to 1" -- which is exactly what makes the firing time
dimension-free in Section 6.

### 3.2 Rejected alternatives (recorded so they do not recur)

(i) Posterior-standard-error anchor ("the difference of means is within
their standard errors", Delta_t from the Normal-Gamma states'
sqrt(beta/(alpha*kappa))). REJECTED: as evidence accumulates kappa grows
without bound, the anchor shrinks to zero, and equivalence becomes
unreachable for any pair with any microscopic true difference --
including differences far below sensor resolution. Worse, sd[d] does
NOT shrink with kappa (it is set by |mu_A - mu_B|/s, equation 3.1), so
the test's power collapses while its noise does not. The anchor must
live at the PREDICTIVE scale, not the parameter scale.

(ii) Fixed fraction of the predictive scale (e.g. "means within one
sigma_f"). REJECTED: the fraction is a tuned constant by another name.

(iii) The per-event range bound c. REJECTED: c is a worst-case cap,
orders of magnitude above the typical fluctuation; a band of width c
would merge nearly everything.

### 3.3 The previsibility caveat, stated honestly

Delta_t depends on the data. The null actually tested is therefore
"E[d_t | past] >= Delta_t along the realized previsible band
trajectory". This is a well-defined composite null (the supermartingale
argument in Section 5 needs only per-step previsibility), but the
CERTIFICATE is band-relative: the verdict reads "no persistent
difference larger than the pair's own measured resolution", not "no
difference larger than a pre-registered epsilon". Two honest options if
the author wants a fixed certificate: freeze the band once its running
estimate stabilizes (introduces a stabilization rule -- a constant), or
report the terminal Delta value inside the verdict certificate
(recommended: the certificate already records wealth; add the band).
[Register E1 covers the anchor; the freeze question is part of it.]

--------------------------------------------------------------------------
## 4. The four-wealth construction
--------------------------------------------------------------------------

### 4.1 Two one-sided tests, one min

Split H_neq into its two one-sided components and run one e-process
against each:

  W_plus  : wealth against H_plus  : E[d_t | past] >= +Delta_t
            (A is materially better; bets on Delta_t - d_t)
  W_minus : wealth against H_minus : E[d_t | past] <= -Delta_t
            (B is materially better; bets on d_t + Delta_t)

CLAIM (union validity): min(W_plus, W_minus) is a valid e-process
against H_neq = H_plus UNION H_minus. Proof: let P be any law in
H_neq. Then P lies in H_plus or in H_minus; say H_plus. W_plus is a
nonnegative supermartingale under P with W_plus(0) = 1 (Section 5), and
min(W_plus, W_minus) <= W_plus pointwise, so

  P( exists t : min >= 1/alpha ) <= P( exists t : W_plus >= 1/alpha )
                                 <= alpha        (Ville).

No Bonferroni correction, no shared-alpha bookkeeping inside the pair:
the min IS the union test at level alpha.

### 4.2 The both-beat-fallback guard: equally wrong is not equivalent

Two junk structures that both predict badly have d hovering at zero for
free. The verdict must therefore also reject "at least one of the pair
is no better than the fallback". Same union trick, two more one-sided
wealths:

  W_0A : wealth against H_0A : E[m_A,t | past] <= 0   (A useless)
  W_0B : wealth against H_0B : E[m_B,t | past] <= 0   (B useless)

(standard one-sided e-processes betting on the margins m_A, m_B; these
need no band -- "better than fallback at all" is the correct null,
because the fallback is the theory's own zero point for structure).

THE CONSOLIDATION VERDICT fires when

  min( W_plus, W_minus, W_0A, W_0B ) >= log(1/alpha_e)        ... (4.1)

Firing rejects the four-way union null

  "A materially better" or "B materially better"
  or "A no better than fallback" or "B no better than fallback",

whose complement is exactly "interchangeable, and both carry real
predictive content". One alpha is spent per verdict; the min
construction keeps the union valid with no internal budget split (same
argument as 4.1, now over four components).

Worked guard check (the equally-wrong pair): both structures predict a
channel at mu = 0.5, scale s = 0.08, while the truth sits at 0.9;
fallback is the base measure 1/R_f = 0.5 on the unit range. Each event:
z = (0.9 - 0.5)/0.08 = 5, so l_A = l_B ~ log(4.99) - 12.5 = -10.9,
margins m_A = m_B ~ -10.2 nats. d hovers at 0 (W_plus, W_minus would
fire), but W_0A and W_0B have drift -10.2 nats/event: they collapse
toward zero wealth and (4.1) never fires. The guard is not a patch; it
is two more corners of the same union null.

### 4.3 Mutual shadowing: the differential must be scored per stream

A subtle and load-bearing point. Suppose the pair's events were pooled
into ONE differential over both streams. Consider two structures whose
only difference is a motion channel: A predicts curl +0.14, B predicts
curl -0.14, common noise scale 0.08 (a 3.5-sigma separation; the
must-NOT-merge case). On stream_A events, d ~ +6.1 nats/event (below);
on stream_B events, d ~ -6.1. If the streams are balanced, the POOLED
drift is ZERO: a pooled-differential test would see a hovering d.
(For this flagship case the fallback guard still blocks the merge --
4.4 below -- but asymmetric variants exist where a pooled margin also
averages positive. The pooled construction is structurally wrong, not
merely risky.)

Therefore: equivalence is tested as MUTUAL one-sided interchangeability,
per stream. Keep the four wealths of (4.1) separately on stream_A and
on stream_B (eight wealths per pair; each stream's quadruple tests "on
this population, the two structures are interchangeable and both
useful"), and fire the consolidation verdict only when BOTH streams'
minima clear the boundary. Equivalently: B must predict A's population
as well as A does, AND A must predict B's population as well as B does.
This is the mathematical form of "equally predict the same concept"
in the author's commission. [Adopted, with the argument recorded;
register E6 notes the pooled form as rejected.]

### 4.4 The flagship anti-case, worked (must NOT merge)

Opposite-rotation pair: mu_A = +0.14, mu_B = -0.14, s = 0.08,
truth on stream_A = +0.14. Per stream_A event, by (3.1):

  E[d] = (0.28 / 0.0064) * (0.14 - 0) = 43.75 * 0.14 = +6.1 nats/event
  sd[d] = 0.28 / 0.08 = 3.5 nats

W_plus tests the null "E[d] >= Delta_t" with Delta_t self-measuring to
about mean|d| ~ 6.1: the null is TRUE (drift +6.1 >= band), so W_plus
has nonpositive expected log-growth and never crosses. min never fires:
no merge, ever, with probability >= 1 - alpha_e of never falsely firing.
Meanwhile B's margin on stream_A: l_B at z = 3.5 is 1.61 - 6.13 = -4.5,
so m_B ~ -3.8 nats/event -- W_0B collapses too (a second independent
block), and the DIRECTIONAL bookkeeping (the existing monitor family's
territory) registers B's challenge on stream_A as dead within ~2 events.
The pair rests at separate, correctly, through three independent
mechanisms, none of them a threshold.

--------------------------------------------------------------------------
## 5. Betting form and validity
--------------------------------------------------------------------------

### 5.1 The supermartingale increments

Take W_plus on one stream (the other three are symmetric). Let
X_t = Delta_t - d(o_t) (previsible band minus realized differential).
Under any law in H_plus, E[X_t | past] <= 0. A betting e-process:

  W_plus(t) = sum over previsible bets:  product_{i<=t}
              exp( lambda_i X_i - phi_i(lambda_i) )

where phi_i is a previsible regret/variance term making each factor
have conditional expectation <= 1 under every null law. Two
parameter-free instantiations (register E2):

(a) RANGE-BOUNDED (Hoeffding) FALLBACK. With |X_t| <= c + Delta_t (the
    derived range bound), exp(lambda X_t - lambda^2 (c+Delta_t)^2 / 2)
    is a valid factor for every lambda. Always valid; hopelessly slow
    when the realized fluctuation is far below the range bound (see
    5.2) -- kept only as the validity backstop.

(b) VARIANCE-ADAPTIVE (empirical-Bernstein / normal-mixture). Use the
    self-normalized mixture over lambda (Robbins's normal mixture): with
    S_t = sum X_i and V_t = a previsible variance accumulator (running
    empirical variance of past X_i, floored by the same noise-floor
    discipline every edge obeys),

      W_plus(t) = log integral over lambda of
                  exp( lambda S_t - lambda^2 V_t / 2 ) dPi(lambda)
                = (S_t)^2 / (2 (V_t + v_0)) - (1/2) log(V_t/v_0 + 1)
                  (Pi = mean-zero normal with previsible scale v_0 =
                   the first variance estimate; closed form)

    plus the empirical-Bernstein correction term for the gap between
    true conditional variance and its estimate, which is bounded using
    the range bound c (this is where c enters, and ONLY here). The
    construction is standard sequential analysis; every quantity in it
    is either measured (S_t, V_t) or derived (c). Nothing is tuned.

The mixture over lambda removes the last free parameter: no learning
rate, no fixed bet size. Its price is the (1/2) log V_t term -- a few
nats at firing scale -- accounted in the worked numbers below.

### 5.2 Why variance adaptivity is mandatory, not a refinement

True-duplicate pair (the must-merge case, full working in 7.1):
sd[d] = 0.0375 nats, band ~ 0.03 nats, range bound c ~ 4+ nats. The
optimal log-growth of the equivalence bet is ~ Delta^2 / (2 sd[d]^2)
~ 0.31 nats/event (Section 6). The range-bounded form (a) achieves
~ Delta^2 / (2 c^2) ~ 3e-5 nats/event: crossing 6.91 nats would take
~2e5 events. The variance-adaptive form (b) achieves the 0.31 rate:
~27 events. The difference between a mechanism that exists and one
that does not is exactly the difference between betting against the
worst-case range and betting against the measured fluctuation. (This
mirrors the band-anchor argument of 3.2(iii): the range bound is a
validity device, never a scale.)

### 5.3 Validity under optional stopping, nomination, and saliency

- OPTIONAL STOPPING / CONTINUATION: each wealth is a nonnegative
  supermartingale under its null; Ville's inequality bounds the
  probability of EVER crossing, at any data-dependent stopping time.
  Monitoring may pause, resume, or be consulted at arbitrary times.
- DATA-DEPENDENT NOMINATION: a pair monitor opens at a stopping time
  (co-activation nominates the pair). A supermartingale restarted at 1
  at a stopping time is a supermartingale conditionally on the
  nomination event, so per-monitor validity is unaffected. What
  nomination DOES inflate is the family-wise count of monitors ever
  opened -- Section 9.
- SALIENCY SELECTION: events enter only when attention scores them.
  As with the identity monitors, the guarantee is model-scoped: the
  null is "on the ATTENDED, deduplicated stream, the committed
  predictives differ materially / do not beat fallback". Attention
  policies correlated with the differential can bias the realized error
  rate; this is the same declared gap the split-side monitors carry,
  now symmetric.
- PREVISIBLE BAND: Delta_t and V_t use strictly-past events only; each
  factor's conditional expectation bound holds per step, so the product
  argument is unaffected by the band being data-dependent (3.3 states
  the certificate-semantics cost).

--------------------------------------------------------------------------
## 6. The scale-free firing time (the headline result)
--------------------------------------------------------------------------

Let the pair be truly equivalent on the monitored channel: drift of d
is ~0, fluctuation sd[d] = sigma_d (any value). The self-measured band
converges to Delta = E|d| = sigma_d * sqrt(2/pi) ~ 0.798 * sigma_d
(mean absolute deviation of a centered normal). The equivalence bet's
optimal expected log-growth per event:

  g = (Delta - 0)^2 / (2 sigma_d^2) = (0.798)^2 / 2 ~ 0.318 nats/event

INDEPENDENT OF sigma_d. The sigma_d factors cancel because the band is
anchored to the fluctuation itself (3.1). With boundary log(1/alpha_e)
= 6.91 nats (alpha_e = 1e-3) and the mixture cost ~ (1/2) log t:

  t* solves  0.318 t - 0.5 ln t = 6.91   =>   t* ~ 27 events.

HEADLINE: for a truly interchangeable pair, each one-sided equivalence
wealth crosses a 1e-3 boundary after roughly THIRTY deduplicated events
per stream -- at any channel scale, for any pair, with no constant
anywhere in the mechanism. (The guard wealths W_0A, W_0B grow at the
pair's realized margin over fallback -- typically 1-2 nats/event, see
7.1 -- and clear the boundary in a handful of events; they are never
the binding clock for a genuinely useful pair.)

The same cancellation gives the general rate for a pair with true
standardized drift rho = E[d]/sigma_d, 0 <= rho < 0.798:

  g(rho) = (0.798 - rho)^2 / 2   for the slow side,

so sub-resolution differences (rho < 0.798) still merge, later: e.g.
rho = 0.5 gives g = 0.044, t* ~ 170 events -- the mechanism prices
small differences with time instead of a cutoff (worked in 7.4).
Differences at or above the band (rho >= 0.798) never fire.

--------------------------------------------------------------------------
## 7. Worked cases
--------------------------------------------------------------------------

Throughout: alpha_e = 1e-3, boundary 6.91 nats; channel noise s = 0.08
on a unit-range continuous behavior channel (curl of motion); fallback
density 1/R = 0.5 on the two-unit signed range; Gaussian predictives at
mature kappa (Student-t corrections are second-order here and noted
where they matter).

### 7.1 True duplicates MUST merge: mu_A = +0.138, mu_B = +0.141

The empirically measured flagship: two structures of one true kind,
whose retained-RECORD comparison shows a +160-nat behavioral
anti-pooling wall (Section 7.6 dissects why), but whose current
predictives are nearly identical.

Per stream event (truth mu* ~ 0.14):

  E[d]  = (0.003/0.0064) * (0.14 - 0.1395) ~ +0.0002 nats  (negligible)
  sd[d] = 0.003 / 0.08 = 0.0375 nats
  band  Delta -> 0.798 * 0.0375 ~ 0.030 nats
  margins m_A ~ m_B ~ E[log N(x; mu, s)] - log 0.5
        = (1.607 - 0.5) + 0.693 = +1.80 nats/event

Wealth growth: W_plus and W_minus each ~0.31 nats/event (Section 6),
crossing at t* ~ 27 events per stream; W_0A, W_0B at 1.80 nats/event,
crossing in ~4-6 events. VERDICT: consolidation fires after ~30
deduplicated events on each stream -- a handful of encounters. The
+160-nat record wall never enters: the monitor scores forward
predictions only, and the forward predictives differ by 0.003 at noise
0.08. This is the case the record-based comparison provably cannot
merge and the equivalence monitor merges routinely.

### 7.2 Opposite rotation MUST NOT merge: +0.14 vs -0.14

Worked in 4.4: standardized separation 3.5 sigma; on each stream the
directional null is true (drift +6.1 nats/event >= band ~6.1), W_plus
stalls below 1 in expectation, AND the shadow's margin is -3.8
nats/event so the guard wealth collapses. Probability of a false
consolidation ever firing: <= 1e-3 by Ville, with two independent
blocking corners. The pair separates directionally within ~2 events.

### 7.3 Equally wrong MUST NOT merge

Worked in 4.2: hovering d, margins -10.2 nats/event, guard corners
collapse, verdict unreachable. "Both beat the fallback" is exactly the
clause that makes hovering-at-zero mean interchangeability rather than
shared uselessness.

### 7.4 Sub-resolution persistent difference (the honest boundary case)

True drift 0.5 * sigma_d (a real difference, half the pair's
resolution). Band self-measures to E|d| for a N(0.5, 1) standardized
differential: ~0.896 sigma_d. Slow-side growth (0.896-0.5)^2/2 ~ 0.078
nats/event -> t* ~ 110 events; fast side ~(1.4)^2/2 ~ 0.97 -> ~8
events. The pair merges after ~110 events. The per-observation
predictive cost of that merge is ~rho^2/2 = 0.125 * sigma_d^2 in
squared standardized units -- below what the pair's own predictions can
resolve, and the hoist path (Section 10) keeps the edit reversible.
This is the priced, declared behavior of an interval null: differences
below resolution are consolidated, slowly, and can be re-split by the
existing directional machinery if they later matter.

### 7.5 Young duplicates and the cold start (why the shadow is
### prequential, register E4)

Two newborn structures founded one datum apart: x_A0 = 0.10,
x_B0 = 0.20 on a channel with s = 0.08 (founding values 1.25 sigma
apart -- ordinary founding noise). Frozen shadows would hold these
one-datum predictives forever: standardized separation ~1.25/sqrt(2)
(one-shot predictive scale sqrt(2)*s, heavy-tailed Student-t with
df 2), drift comparable to the band -- the pair would hover NEAR the
band edge and equivalence would be slow or blocked by founding luck.
Prequential overlays instead each pay a bounded cold start: scoring n
stream events, the cumulative extra loss of B's overlay relative to A's
own continuation is the difference of two prequential chains on the
same data ~ the one-datum term, a few nats TOTAL (not per event), after
which both overlays track the common truth and d hovers with
sd[d] -> |mu_A(t) - mu_B(t)|/s -> small. The band self-measures the
early transient into Delta (slightly widening it), and the verdict
fires after the usual ~30 post-transient events. The empirical record
that motivated this: young same-kind duplicates were refused pooling on
feature evidence alone (retained-record comparisons find real
differences between young stores at fold-in grain, ~+10 nats
anti-pooling at age 0, while newborn behavior contributes only +0..+3
nats). Forward cross-prediction is insensitive to fold-in-grain
artifacts because both sides predict the same future readings; the
founding noise is paid once and forgotten. The equivalence monitor is
therefore precisely the missing young-duplicate pooling channel.

### 7.6 Anatomy: why the record wall exists and why the monitor is
### immune

The measured wall: on a true-duplicate pair, transform-outcome
statistics accumulated under the learner's own earlier churn (splits,
reassignments, asymmetric commit histories) diverge between the two
retained records; a snapshot merge test that re-scores the pooled vs
separate RECORDS pays that historical divergence in full (+160 nats
anti-pooling), even while feature evidence votes pro-merge (-70 nats)
and the CURRENT predictives are nearly identical (7.1). The record
comparison re-litigates the learner's own past mistakes forever; the
wall GROWS with pair age (anti-pooling contributions were measured
monotone in age) so surviving infancy un-merged means permanent
un-mergeability. The equivalence monitor never reads the record
retrospectively: history enters only through the current committed
posteriors (which the churn may have left nearly identical, as
measured) and through forward events. Where churn HAS left genuinely
different posteriors on some channel, that channel shows a real forward
directional drift -- and the per-channel machinery (Section 10) puts it
in the override set instead of blocking the whole merge, with
dissolution (Section 11) completing the merge later as sculpting washes
the polluted posteriors toward the shared truth. The wall degrades from
"permanent block" to "an override channel with a decay path".

--------------------------------------------------------------------------
## 8. Deduplication, dwell, and the encounter boundary
--------------------------------------------------------------------------

### 8.1 The rule applies unchanged, and symmetrically

Equivalence evidence events ARE the existing deduplicated event stream
-- the same (kind, type, value-bucket)-per-encounter events the
identity monitors score; the pair monitor consumes the journal's event
stream and adds no second extraction. Being equally right about a
constant behavior for 500 ticks running is therefore ONE equivalence
increment (one transform type, one bucket, one encounter) -- the dwell
honesty the split side already enforces, now symmetric: agreement
cannot ratchet a merge any more than a sustained single miss can
ratchet a split. A NEW encounter re-arms every key (the rule is
per-encounter), and that re-arm is honest in the equivalence direction
for the same reason it is on the split side: separate encounters are
separate draws from the population the structures claim to predict.

### 8.2 What sustained equivalence is made of

t* ~ 30 events per stream (Section 6) therefore means, in world terms:
about thirty DISTINGUISHABLE agreement events per direction -- distinct
feature bindings, distinct outcome buckets, or repeated buckets across
distinct encounters. A pair living in a monotonous world accrues a
handful of events per encounter and consolidates across encounters; a
pair exercising many channels can consolidate within few encounters.
The monitor is persistent (attached to the pair, not to a chain), so
accumulation across encounters needs no separate rollup transform: the
same four wealths simply continue, and optional-stopping validity
(5.3) covers the gaps.

### 8.3 Where the open encounter-boundary question bites, hard

The evidence rule presumes an encounter BOUNDARY, and the theory has
not yet ruled what ends an encounter. The split-side measurements
showed the two candidate readings of the dedup clause diverge only
when encounters never end (near-immortal tracking): the strict reading
(one further increment per type per encounter, total) caps a monitor's
lifetime evidence at ~a dozen events regardless of duration; the
per-bucket reading grows with distinguishable outcome shapes. The
equivalence direction inherits this dependence in its sharpest form:
t* ~ 30 events is REACHABLE under bounded encounters (re-arms supply
events) and UNREACHABLE under one immortal encounter with strict dedup
(hard cap ~13 events < 27 needed: the consolidation verdict can never
fire on a truly identical pair). The equivalence monitor therefore
does not merely prefer a ruled encounter boundary -- its firing
guarantee is CONDITIONAL on encounters ending. This adds independent
weight to ruling the encounter boundary (the option already identified
as the real open item on the split side), and the same ruling
discharges both directions at once. [Register E7.]

### 8.4 Support scope: the verdict certifies what was exercised

Dedup also bounds the CLAIM. A pair that agreed on the five buckets
ever visited is certified interchangeable ON THE VISITED SUPPORT.
Channels carrying committed structure that never produced a monitored
event contribute no wealth either way. The execution rule (Section 10)
therefore treats unexercised structure conservatively (default to
override -- the reversible placement), and the verdict certificate
records the exercised support alongside the wealths and the band.
[Register E5.]

--------------------------------------------------------------------------
## 9. Alpha budgeting across many pairs
--------------------------------------------------------------------------

Per-monitor validity is Section 5; the family-wise question is how many
pair monitors are ever opened. With N structures there are O(N^2)
pairs, but nomination (co-activation: both members of the pair active
in the same recognition competition) opens only a data-selected subset.
Three accounting schemes, none tuned (register E3):

(i) LINEAR, DECLARED: spend alpha_e per opened monitor, alpha_e =
    alpha_s0 (the ledger's existing lifetime false-split rate,
    REUSED -- the symmetric completion spends the same constant on
    false merges that the split side spends on false splits; no new
    entry in the constants ledger). Family-wise false-consolidation
    expectation <= (number of monitors ever opened) * alpha_s0, stated
    honestly, exactly as the split side states its k-restarts <=
    k*alpha accounting.

(ii) GLOBAL MIXTURE, SELF-BUDGETING: one consolidation e-process
    W_cons = log of the ledger-mass-weighted average of e^{min-wealth}
    over all open pair monitors (an average of e-values is an e-value;
    the mixture weights are the commit-time tempered ledger masses,
    previsible, the same weighting the challenger mixtures already
    use). One alpha total, ever; the price is a mixture tax ~ log
    (number of weighted pairs) added to each pair's effective boundary
    -- at 100 nominated pairs, +4.6 nats, moving t* from ~27 to ~42
    events. Firing identifies the argmax pair.

(iii) PER-STRUCTURE BUDGET: each structure carries one alpha spread
    over its nominated partners by co-activation mass (a middle road;
    bookkeeping heavier, bounds per-structure rather than global
    error).

Recommendation: (i) for the draft (it is the split side's own
discipline mirrored), with (ii) recorded as the principled endpoint if
pair count ever becomes the dominant error term. Re-nomination after a
verdict (a merged pair later re-split, or a died challenge re-raised)
spends alpha again and must re-earn wealth from 1 -- the fresh-evidence
rule, identical to the split side's restart accounting.

--------------------------------------------------------------------------
## 10. Firing: what executes (merge vs hoist-with-overrides)
--------------------------------------------------------------------------

### 10.1 Per-channel wealth is kept alongside the aggregate

Every wealth in (4.1) is a sum of per-event increments, and every event
belongs to one CHANNEL (a feature type's presence+value, a relationship
type's presence+value, or a transform type under a context key). Keep
the four wealths PER CHANNEL as well as in aggregate (the identity
monitors already keep per-component wealths as hints; here they are
load-bearing). Then at any time each exercised channel is in exactly
one of three certified states:

  SHARED    : the channel's own min-of-four cleared the boundary
              (interchangeable and useful on this channel)
  DIVERGENT : the channel's directional wealth cleared the boundary
              (one side materially better on this channel)
  OPEN      : neither certificate yet

Without the per-channel resolution the mechanism would fall into the
old two-way trap: one genuinely divergent channel (flee vs approach)
holds the AGGREGATE differential off zero forever, equivalence never
fires, and the pair rests at fully-separate -- discarding the
appearance channels' certified interchangeability. Per-channel
certificates are what turn the monitor from a merge test into an
ABSTRACTION test.

### 10.2 The execution rule

When the pair-level verdict fires, or when the certified-shared set
grows past the structural price (below), execute:

  - ALL exercised channels SHARED, and no committed structure outside
    the exercised support  ->  FULL MERGE: one structure absorbs the
    other, journaled and invertible, with the existing merge
    re-accounting discipline (ledger masses summed; instance records
    and episodic references re-linked; every move an exact-inverse
    journal entry).
  - SHARED nonempty, DIVERGENT or OPEN nonempty  ->  HOIST WITH
    OVERRIDES: found a parent holding the certified-SHARED channels'
    pooled state; A and B become children keeping their DIVERGENT and
    OPEN channels as overrides. Founding states are the sequential
    floored replay of the pooled observations under the declared
    priors -- the same founding algebra the existing abstraction
    design specifies (the acquired structure is the winning
    hypothesis's posterior, computed by the verbatim sculpting update
    datum by datum with the beta floor enforced at each step). OPEN
    channels default to override: the reversible placement (a hoist
    can be completed into a merge later by dissolution at ordinary
    evidence prices; a merge destroys the two chains an un-merge would
    need). [Register E5, E10.]
  - Structural price: a hoist creates one node (parent) net of nothing
    destroyed; a merge destroys one. The node price is the same
    structural currency everything else pays: log(1/p_new), shifted by
    valence exactly as the novelty boundary is. The execution
    condition for a hoist ahead of the full pair verdict is that the
    certified-SHARED channels' accumulated excess wealth (wealth above
    each channel's boundary -- realized, certified predictive saving)
    exceeds the node price. No new constant: the comparison is
    evidence-vs-price in the ledger's own units. [Register E10.]

### 10.3 The commissioned selector, worked

Pair equal on appearance, divergent on one behavior channel: hue and
size channels each certify SHARED after ~30 events (7.1 arithmetic);
the flee-vs-approach transform channel shows drift >> band on both
streams and certifies DIVERGENT within a few events (4.4 arithmetic).
Execution: hoist -- parent holds hue and size (pooled, floored replay);
children keep their behavior transforms as overrides. This is exactly
the author's abstraction vision selected BY the differential structure,
with no partition search: the partition is read off which per-channel
certificates fired.

### 10.4 Hysteresis and the churn bound

The measured churn defect on the split side: a monitor-certified
newborn was re-absorbed by the snapshot merge sweep (often at its
first test, sometimes at evidence identically zero because a mid-chain
newborn holds no folded records). Under the equivalence family that
loop is structurally closed:

  - There is no snapshot sweep. Merge fires ONLY through the pair
    monitor -- the generalization of the split side's rule that splits
    fire only through monitors.
  - A just-split pair's re-nomination opens an equivalence monitor
    whose null (material difference) was JUST certified by the split's
    own boundary crossing; consolidation must be re-earned over ~t*
    fresh deduplicated events (Section 6), during which a wrong split
    is honestly reversed ONCE, and a right split accrues directional
    wealth instead.
  - Each reversal spends alpha and requires fresh evidence; an
    oscillation of period < t* events is impossible by construction,
    and sustained oscillation requires the evidence stream itself to
    keep reversing -- in which case the world, not the mechanism, is
    oscillating.

Hysteresis therefore needs no separate dead-zone constant in this
family: the boundary crossing (6.91 nats) plus the re-earn time (~30
events per reversal) IS the hysteresis, in both directions.

--------------------------------------------------------------------------
## 11. The grand symmetry, and the two commissioned context cases
--------------------------------------------------------------------------

### 11.1 One monitor family, three exits

Every structural revision becomes a verdict of one prequential monitor
species, and NO structural revision fires from a snapshot record
comparison:

  monitored pair                exit: directional      exit: equivalence
  ---------------------------   --------------------   ------------------
  (incumbent, empty shadow)     split / context birth  challenge dies
   = the existing identity/      (shadow wins;           (shadow adds
   context monitor               re-arbitration)         nothing: verdict
                                                        "incumbent
                                                         adequate", spend
                                                         nothing further)
  (structure A, structure B)    reassign pressure /    MERGE or HOIST
   = the new pair monitor        rivalry resolved        (this document)
  (child local, parent          override born          child DISSOLVES
   inherited) = the override     (child diverges)       (child redundant;
   stream read as a pair                                 completes hoist
                                                         into true merge)

The third row is worth stating: the existing override-divergence test
already accumulates W_over = log pred_local - log pred_inherited per
committed observation. That is a one-sided differential. Completing it
with the band, the reverse side, and the fallback guard makes CHILD
DISSOLUTION an equivalence verdict -- "the child's own structure and
the parent's inherited structure are predictively interchangeable on
the child's stream, and both beat fallback" -- rather than a separate
mechanism. Birth, split, merge, hoist, dissolve, and challenge-death
are then six verdicts of one family, all anytime-valid, all
threshold-free, all spending the same declared alphas.

### 11.2 Does this solve the original day/night context formulation?

The commissioned question. Two halves:

(a) DETECTION (the context that could not be born). The measured wall:
a second situation-kind sharing its spatial signature with the
incumbent could not be acquired by the snapshot comparison -- the
incumbent's relation-value sum (+172..+280 nats, all of it evidence
BOTH hypotheses explain equally) buried the reserved hypothesis's
constant score, provably, for any snapshot construction. The verified
cure was a prequential shadow-context challenger: an empty-seeded
virtual context grown on the tenure's own record, scored in a mixture
against the incumbent frozen at tenure commit, so that shared evidence
cancels pointwise (the +250 nats appear on both sides of each
increment and contribute only a bounded mixture tax) while the
discriminating channels (scene-level light value and its tick-to-tick
delta) accumulate; it fired at wealth 8.6-10.2 against the 6.91
boundary and birthed the second context within ~300 ticks in every
tested seed. In the language of these notes, that mechanism is the
FIRST ROW of the table: the (incumbent, shadow) pair's DIRECTIONAL
exit. The equivalence monitor does not replace it -- it is the same
species, and the unified family adopts it as the context-birth path.
What the equivalence side ADDS to that formulation is the missing exit:
under the old construction a challenge that never fired simply lingered
(or was killed by a restart clock); now a shadow whose differential
hovers at zero while the incumbent beats fallback gets a certified
"adds nothing" verdict -- challenge death with the same validity as
every other verdict, and no timeout constant.

(b) CONSOLIDATION (the contexts that should not stay plural). The
directional birth path, run under drift or across cycles, was measured
to over-produce: duplicate night contexts born on successive cycles,
and the snapshot merge backstop then OVER-merged (it re-absorbed the
genuinely distinct night context at its first test -- the same
snapshot-comparison failure in the opposite direction). The equivalence
monitor is the principled replacement for that backstop. Worked, at
the measured magnitudes: two duplicate night contexts with scene-light
posteriors 0.20 vs 0.21 at predictive scale ~0.03: sd[d] ~ 0.33,
drift ~ 0, band ~ 0.27 -- scale-free arithmetic gives ~0.31 nats/event,
merged after ~30 deduplicated context events (a few cycles). Day vs
night: light separation ~0.6 at scale ~0.03 -- drift enormous, band
matches it, directional corners hold, NEVER merged (and the guard
holds because each context beats fallback on its own tenures). Dusk vs
dawn -- the pair the original formulation could not even represent:
identical light LEVELS (that channel certifies SHARED), opposite
light DELTAS (3.3 sigma apart: that channel certifies DIVERGENT) --
the per-channel execution rule of 10.2 produces a HOIST: a "twilight"
situation-kind holding the shared level structure, with dusk and dawn
as children overriding on the delta channel. The mechanism does not
just survive the day/night world; it generates its situation-kind
hierarchy, by the same arithmetic as the concept tier, with zero
context-specific machinery.

--------------------------------------------------------------------------
## 12. Open problems (honest register)
--------------------------------------------------------------------------

1. BAND SEMANTICS. The certificate is band-relative (3.3): "no
   difference larger than the pair's measured resolution". Sub-band
   persistent differences are consolidated on a timescale ~1/g(rho)
   (7.4). Priced and reversible, but the author should own the
   semantics: the theory merges what its predictions cannot
   distinguish.
2. ENCOUNTER BOUNDARY DEPENDENCE. The firing guarantee is conditional
   on encounters ending (8.3). Under immortal encounters with strict
   deduplication the consolidation verdict is unreachable even for
   identical pairs. Shared open item with the split side; this
   direction makes it binding.
3. STREAM IMBALANCE. Mutual shadowing needs events on BOTH streams; a
   rare structure's stream starves its quadruple and the min never
   fires (conservative, but a rare genuine duplicate stays unmerged
   indefinitely). No principled cross-stream substitute identified yet
   that preserves the 4.3 argument.
4. NOMINATION COVERAGE. Co-activation nominates pairs that compete in
   recognition; true duplicates that never co-activate (disjoint
   niches) are never nominated. Same coverage gap the abstraction
   trigger already carries; the monitor does not widen or close it.
5. SELECTION EFFECTS ON STREAMS. Committed streams are themselves
   selected by matching (events go to the winner). For near-duplicates
   the assignment is near-random and harmless; for asymmetric pairs
   the selection correlates with the differential. Declared, like the
   saliency caveat; not yet bounded.
6. HEAVY-TAILED DIFFERENTIALS. The variance-adaptive form's
   correction term uses the range bound c; channels whose differential
   is dominated by rare large increments (young Student-t predictives,
   df 2) push the empirical variance up and slow firing (never
   invalidating it). Quantified only anecdotally in 7.5.
7. CORRELATED CHANNELS. Per-channel certificates treat channels as
   separately adjudicable; correlated channels double-certify the same
   underlying agreement. The split side applies correlation weights
   from co-change counters uniformly with a declared validity caveat;
   the same move ports here, with the same caveat, and the same
   unfinished honesty.
8. AGGREGATE-VS-CHANNEL FIRING. 10.2's early-hoist condition (excess
   shared wealth vs node price) mixes certified wealth with the
   structural currency; the exchange rate is principled (both are
   nats) but the construction deserves adversarial review before it is
   trusted.
9. CONTEXT-TIER EVENT SPARSITY. Context-tier events arrive at
   snapshot/tenure cadence, not token cadence; t* ~ 30 events may span
   many cycles for slow regimes. The rollup-style accumulation is
   automatic (persistent monitor), but latency in slow worlds is
   unmeasured.

--------------------------------------------------------------------------
## 13. Decision register (every author-facing choice, numbered)
--------------------------------------------------------------------------

E1. BAND ANCHOR. Adopted here: self-measured running mean absolute
    differential (previsible), the theory's existing hysteresis idiom;
    certificate records the terminal band. Alternatives: freeze the
    band after stabilization (needs a stabilization rule);
    posterior-standard-error anchor (REJECTED, 3.2(i), with argument).
E2. BETTING FORM. Adopted here: variance-adaptive normal-mixture /
    empirical-Bernstein supermartingale (parameter-free given measured
    variance; range bound c only in the correction term). Alternative:
    range-bounded Hoeffding (always valid, uselessly slow, 5.2).
E3. ALPHA ACCOUNTING ACROSS PAIRS. (i) alpha_s0 reused per opened
    monitor, linear declared accounting (recommended -- mirrors the
    split side); (ii) global ledger-mass mixture, one alpha ever,
    +log(#pairs) boundary tax; (iii) per-structure budgets.
E4. SHADOW FORM. Prequential overlay seeded from the committed state
    (recommended; makes young duplicates mergeable, 7.5) vs frozen
    committed predictive (the split-side null convention; unfairly
    separates newborns by founding noise).
E5. UNEXERCISED-CHANNEL DEFAULT AT EXECUTION. Override (reversible,
    recommended) vs presence-statistics pooling (reads snapshot state,
    violates monitor purity).
E6. STREAM CONDITIONING. Mutual per-stream quadruples (adopted;
    REQUIRED by the opposite-rotation case, 4.3) -- pooled-stream
    differential recorded as rejected.
E7. DEDUP RE-ARM AND THE ENCOUNTER BOUNDARY. The pair monitor uses the
    existing per-encounter deduplication unchanged (adopted); its
    firing guarantee is conditional on bounded encounters -- this
    direction VOTES for ruling the encounter boundary, and inherits
    whatever the author rules there.
E8. MONITOR LIFECYCLE. A pair monitor closes on: equivalence fire
    (executed), directional fire (handled by the existing
    re-arbitration family), or structural death of a member. No
    timeout; challenge death is itself an equivalence verdict (11.1).
E9. SCOPE OF REPLACEMENT. Recommended: the equivalence family REPLACES
    the snapshot record-comparison merge test entirely ("all
    structural revisions fire through monitors"), which retires the
    measured record-wall and churn defects by construction (7.6,
    10.4). Conservative alternative: coexistence, with the snapshot
    test demoted to a nomination heuristic (never a verdict).
E10. EXECUTION SELECTOR. Full merge iff all exercised channels certify
    SHARED and no structure lies outside exercised support; hoist when
    SHARED is nonempty and its excess certified wealth exceeds the
    node price log(1/p_new) (valence-shifted); OPEN defaults per E5;
    dissolution (the child-vs-parent equivalence monitor) is the
    sanctioned path that later completes a hoist into a true merge.

--------------------------------------------------------------------------
## 14. Relation to the existing abstraction design (one paragraph)
--------------------------------------------------------------------------

The existing abstraction design (kept as-is) fires its three-way
sep/pool/part verdict from closed-form marginal likelihoods over the
pair's RETAINED RECORDS, and it honestly records two consequences it
cannot cure: matured behavioral record evidence walls off true
duplicates permanently (its own flagship analysis shows the wall
re-routed into override sets, "a better failure shape, not a fix", with
the behavioral-evidence treatment left as an explicit author decision),
and its dead zones must be maintained per pair per boundary. These
notes' mechanism replaces the FIRING instrument (snapshot record
comparison -> forward prequential differentials) while REUSING that
design's execution algebra unchanged: the founding states (sequential
floored replay), the inheritance semantics, the re-accounting and
journaling discipline, and the reversibility preference. Under the
replacement, the behavioral-evidence decision largely dissolves rather
than being answered: record walls never enter a forward differential,
maturity needs no discount, and what churn actually broke shows up --
correctly -- as forward directional evidence on the affected channel,
handled by override-then-dissolve.
