# Mechanism audit, round 2: bug vs architecture (adversarial auditor, 2026-08-01)

Scope: the round-2 run matrix (OW seeds 1-4, GC seeds 2-4, post BUG-1/2/3
fixes), re-examined against the registry ledger items A-1..A-6 and BUG-3.
Every claim verified from run artifacts (events.jsonl / truth.jsonl /
ontology.json / report.md), source under src/, or a probe written for this
audit:

  tmp_audit2_churn.py        spawns/merges/p_new/theta_m per window; live
                             concepts per individual (A-1, A-5)
  tmp_audit2_spawnwhy.py     merge same/cross-object; redundant-spawn gap
                             and score analysis; match margins (A-1)
  tmp_audit2_mergekind.py    merge-pair kind composition (A-1, A-3)
  tmp_audit2_summary.py      context margins, monitor wealth, ledger state,
                             presence maxima (A-2, A-4, BUG-3)
  tmp_audit2_gcmergetest.py  instrumented GC run: every merge test with
                             pair kinds, Lambda, theta_m, eta (A-3)
  tmp_audit2_owspawnview.py  instrumented OW run: feature count of the
                             views that trigger spawns (A-1)
  tmp_audit_merge_r2.py      round-1-mirror eta probe (BUG-1 verification)

Classification key (as round 1):
  (a) implementation bug   (b) staged-out machinery   (c) architectural

Run-validity note: OW s1 (19564/20000), s2 (19751/20000) and s4
(19728/50000) were SIGTERM-truncated by the session wall clock, with clean
ontology dumps (R2-H2). ow-20k-s3-r2 completed 20000/20000 and is the
primary OW evidence. All three GC runs completed. The truncated OW runs
agree with s3 on every quantity measured below (numbers given), so no
conclusion here rests on a truncated span, and none of the round-1
BUG-4-style verdict blindness recurs (coverage gating verified present in
every report).

==========================================================================
## 1. BUG-1 verification, then A-1: re-acquisition churn after the fix
==========================================================================

BUG-1 IS FIXED, at the test level and at run scale. Round-1-mirror probe
(tmp_audit_merge_r2.py, 1200-tick OW, seed 1):

                          round 1 (global eta)   round 2 (per-pair eta)
  near-spawn tests               391                    334
  merge-eligible (Lam<theta)      68                     45
  suppressed by eta               68 (all)                0
  merges applied                   ~0                     45
  final p_new                    0.99                   0.396

At run scale (ow-20k-s3-r2, complete): 2522 merges applied; every applied
merge used eta = 0 (fresh pair, MM-20 convention); merge-event eta > 0
count = 0 across all four quarters. The re-accounting negative feedback
the spec claims (8.3 "converts the novelty-rate loop from a ratchet into
negative feedback") is measurably working: p_new ended at 0.485 (round 1:
0.99), N1~/n~ = 47.6/98.2, and windowed p_new never exceeded 0.56.

A-1 headline numbers (concepts per distinct individual):

  run          live concepts  individuals  ratio   spawns  redundant
  ow s3 (20k)      1669          1470      1.135    4177   2768 (66.3%)
  ow s1 (19.6k)    1990          1410      1.411    4722   3327 (70.5%)
  ow s2 (19.8k)    1974          1405      1.405    4335   2947 (68.0%)
  ow s4 (19.7k)    1974          1365      1.446    4438   3086 (69.5%)

So: round 1's ~5 concept nodes per individual is now 1.14-1.45 LIVE
concepts per individual (2.8-3.3 spawns per individual, but 57-60% of all
spawn nodes are aliased away by merge). Objects with >1 live concept:
26-32% (max 9-16 per object). The spine "one concept per individual" is
roughly restored; the residual is the churn floor analyzed next.

WHAT THE RESIDUAL CHURN IS (evidence chain, ow-20k-s3-r2):

1. It is NOT re-appearance-after-absence: 63.1% of redundant spawns occur
   with gap <= 1 tick since the object was last attended (median gap 1,
   p90 2, only 0.04% with gap > 100). The object is in front of the
   learner, already conceptized, and novelty still wins the argmax.

2. The trigger is FEATURE-POOR VIEWS. Instrumented 2500-tick OW probe
   (tmp_audit2_owspawnview.py): views that produce redundant spawns carry
   median 3 features (26% carry ZERO features, 31% carry 0-1), vs median
   6 for committed matches and median 6 for genuinely-new-object spawns.
   A zero-feature token gives every incumbent only absence penalties plus
   the prior, while novelty scores log p_new (~ -0.7 at p_new ~ 0.5), so
   the generative-novelty hypothesis wins every evidence-free view by
   construction.

3. The margin of loss is SMALL: mean best_existing_score at redundant
   spawns is -1.6 to -1.9 nats (per quarter, stable) vs score_novelty
   ~ -0.8; the incumbent loses by ~1 nat. Committed-match margins are
   simultaneously huge (median ~20 nats, p10 ~8, stable across quarters):
   the ontology separates well-observed views perfectly (purity 0.974)
   and loses only the starved views at the bar.

4. The bar the incumbent must clear is spec 8.2's scale-honesty bar
   bar(C) = log[p_new * Z / ((1-p_new)(a~_C+1))], and at run end it is
   7.37 nats for the MEDIAN incumbent (measured from the dumped ledger:
   p_new 0.485, Z 3360, median a_eff = 1.00). Why a_eff = 1.00: the
   ledger decay clock is GLOBAL attendance events (spec E4 "n~, N1~, a~
   all decay per attendance event on the global attendance clock" --
   implementation verified faithful, IC-19b/IC-16), and OW commits ~6.6
   attendance events per tick over ~230 concurrently-live individuals,
   so the 1/(1-rho_ret) = 100-event horizon spans ~15 ticks -- shorter
   than almost every individual's revisit interval. Result (dumped
   ledger, 1669 structures): a_eff p25/median/p75 = 1.00/1.00/1.00, max
   7.48; median lifetime attendances per live structure = 1; 851/1669
   still hold singleton mass. Every incumbent in OW is permanently at
   the plasticity floor of the assignment prior, and Good-Turing over a
   100-event window reports p_new ~ 0.5 forever (the same statistic in
   GC: a_eff ~ 10-11.5, att in the thousands, N1~ = 0.0, p_new = 0.010
   -- GC sits inside the horizon, OW blows past it).

5. The rate RISES because Z grows with live N: mean candidates scored
   grew 69.8 -> 1633.5 (linear in N), Z ended at 3360 (log Z 8.12), and
   redundant spawns per committed match grew 0.9% (q1) -> 3.4% (q4)
   while the view-LLR distribution stayed stationary (match margins
   flat). bar(C) rose ~3-4 nats over the run (log Z growth plus the
   p_new log-odds shift), moving the bar up through the fixed tail of
   occluded-view LLRs. This is the EXPLOSION: FAIL verdict's "creation
   rate 126 -> 308 per window" -- a treadmill (spawn -> same-tick merge),
   not a ratchet: 98.1% of merges absorb a same-tick fresh spawn, ~89%
   of redundant spawns are absorbed immediately, and net live growth
   runs at ~100/window vs ~64-89 genuinely new individuals/window.

CLASSIFICATION of the A-1 residual -- three separable parts:

  (i) (b) STAGED-OUT SPEC MACHINERY, previously UNRECORDED: per-context
      prior localization. Spec 8.2 names, as damage-bounding mechanism
      (i) for exactly this churn: "per-context ledgers (E4) localize the
      prior, so IN-CONTEXT recall pays the local log Z_X, which stays
      small", and E4 declares "per-context ledgers with hierarchical
      smoothing localize the novelty rate". The implementation carries
      per-context masses ONLY for the N1/n novelty-rate smoothing
      (graph.py p_new_in_context, consumed solely by the CONTEXT-tier
      argmax in contexts.py); the CONCEPT-tier scan prices every
      candidate with the GLOBAL (p_new, Z) (matching.py interpretations
      -> graph.py scan_state/prior_weight_at). No IC entry records this
      omission (IC-19e covers only where N1~_X mass lives). Estimated
      first-order effect: an in-context Z_X (episode roster scale,
      ~10^2) vs global Z = 3360 is worth ~2-2.5 nats, and an in-context
      p_new|X far below the global 0.485 is worth ~2 more -- against a
      measured median loss of ~1 nat at redundant spawns. Implementing
      the spec's own mechanism plausibly flips the majority of the
      residual churn to recalls. The 63% gap<=1 redundant spawns are
      by definition in-context re-encounters, i.e. exactly the case the
      spec says localization protects. NOTE the spec is internally
      tense here: the 3.1 scoring equation writes the global Z; 8.2(i)
      and E4 promise localization. Flag for the spec author; but as an
      experiment-fidelity matter this is missing spec machinery, not an
      architectural verdict.
 (ii) (c) ARCHITECTURAL, DECLARED: the churn floor itself. Spec 8.2
      declares it as gap 16: "out-of-context re-encounters of
      feature-poor floored structures in very large ontologies route
      through spawn+merge rather than direct recall", with the honest
      addendum in 8.5 that the spawn-rate invariant converges to the
      world rate PLUS this floor. Round 2 measured that floor in OW at
      ~200-300 spawns/1000 ticks and RISING with log N, because (A-6,
      unchanged) nothing above the concept tier bounds N in an
      individual-resampling world. The a_eff = 1.00 / p_new = 0.485
      saturation is the same phenomenon stated ledger-side: the
      100-attendance-event horizon is world-size-independent, so in any
      world where concurrent-population x revisit-interval exceeds it,
      the Good-Turing statistics go memoryless and the bar sits high.
      This is a real scaling property of the architecture as specified
      (rho_ret is a spec constant, [F] framework-level), and it cannot
      be re-judged until (i) is implemented, because the spec claims
      (i) bounds precisely this damage.
(iii) TEST-DESIGN: zero-feature tokens. 26% of the probe's redundant
      spawns had NO features at all -- the gym emits fully-dropped views
      as attended tokens, and the learner (faithfully) has no rule for
      declining an evidence-free token. Whether attention should present
      such tokens is a gym/validity question (OD-class), not a learner
      defect; fixing it removes ~a quarter of the churn at the source.

Also measured (new, minor): 15.8% of ow-s3 merges are CROSS-KIND (398 of
2522; tmp_audit2_mergekind.py) -- a 1-record fresh spawn pools with
anything nearby, so near-spawn absorption under occlusion sometimes lands
in the wrong kind's concept. Purity stays 0.974, so the pollution is mild;
noted as a consequence of testing at minimal evidence (the spec's designed
near-spawn timing), class (c)-minor, monitor-recoverable in principle.

==========================================================================
## 2. A-5: procyclicality -- did a spawn burst outrun the merge brake?
==========================================================================

ANSWER: NO. The round-1 ratchet (p_new 0.56 -> 0.99, theta_m -> 0.01,
merges impossible) did NOT recur. Tracked per 1000-tick window over
ow-20k-s3-r2 (tmp_audit2_churn.py):

  window   spawns  merges  merge/spawn  p_new(mean)  theta_m
     0       144      42      0.29        0.256       1.361
     5       208     136      0.65        0.298       1.211
    10       255     171      0.67        0.360       1.020
    15       289     191      0.66        0.441       0.819
    18       381     260      0.68        0.558       0.584   <- burst
    19       343     242      0.71        0.448       0.804

theta_m stayed in [0.58, 1.81]; windowed p_new never exceeded 0.56; the
merge yield held at 0.65-0.71 through the largest spawn windows; eta on
applied merges was 0 in all quarters (fresh pairs); merge-event Lambda
medians stayed clearly below theta (-3.2 to -7.5). The spec's
self-termination story (re-accounting pulls p_new back) holds at the
p_new level.

THE HONEST RESIDUAL: the equilibrium the negative feedback settles into
is a HIGH-CHURN equilibrium in OW, and it drifts upward with N. p_new is
held at ~0.45-0.56 not by world novelty (~1% of attendance events are
genuinely first attendances of new individuals) but by the churn itself
plus the Good-Turing horizon saturation of Section 1.4 above; that
simultaneously keeps novelty cheap (log p_new ~ -0.7) and the merge brake
soft (theta_m ~ 0.6-0.8, vs 4.6 in GC where p_new = 0.010). So the
procyclical coupling (spec 8.3 gap 1) is real but DAMPED -- it no longer
ratchets; it biases the steady state. Classification: (c) conditional,
same driving terms as Section 1 (bar(C) and theta_m share the p_new
saturation); re-judge after the per-context localization lands.

==========================================================================
## 3. A-3: is merge consolidating interchangeable individuals in GC?
==========================================================================

ANSWER: NO -- and, decisively, it now CANNOT be blamed on the merge
machinery. The machinery demonstrably works: instrumented 5000-tick GC
run (tmp_audit2_gcmergetest.py): 202 merge tests ran (14 near-spawn, 188
at episode commits -- 15-25 confusion pairs per commit, so confusion
recording is live), 7 merge-eligible, 6 merged, only 1 eta-suppressed.
The shipped runs' low merge counts (GC s2/s3/s4: 7/11/27) are decisions,
not blockage.

Why consolidation does not happen: same-kind concept pairs are held apart
by Lambda itself. Measured on the probe's 79 same-kind tests: NON-merged
same-kind Lambda min -8.1, p25 +81, median +173, p75 +280, max +553
(fuzzit-fuzzit pairs +40..+155; warden-warden +28..+302), against
theta_m <= 4.6. The parallel concepts per kind are MORPH clusters with
genuinely different appearance statistics over their 64-record stores;
log ML_split - log ML_pooled says split, by 1-2 orders of magnitude more
than the structural price log(1/p_new). Merging them would be a merge-test
ERROR under the spec's own statistic. Final probe census: 14 live concepts
= {snapper 4, warden 3, fuzzit 2, rock 2, skit 2, grass 1} for 6 kinds
seen -- multiple stable morph-concepts per kind, none merge-eligible.

Kind ARI vs k-means (from the run reports): s2 0.228 vs 0.558, s3 0.382
vs 0.588, s4 (50k) 0.165 vs 0.581. Still loses on every run, and still
WORSENS with run length (50k is the worst) as more morph concepts
accumulate (purity 0.876-0.887 stays high; inverse purity 0.337-0.526).

CLASSIFICATION: (c) ARCHITECTURAL, now cleanly isolated from BUG-1: the
concept tier individuates at morph granularity; the 8.3 merge is the
correct tool for duplicates and is correctly refusing morph pairs; the
missing operation is the ABSTRACTION TIER (A-6: spec 6.3's "recovered by
abstraction/hoisting", operationalized nowhere). Kind-level clustering
cannot emerge from any mechanism present in the build. A-6 remains
AUTHOR-FACING exactly as the registry states.

==========================================================================
## 4. A-2: context lock -- confirmed unchanged, margins quantified
==========================================================================

No design change landed (F1-A is gated on this re-baseline); confirmed
unchanged and slightly WORSE than round 1's 3k-tick probe numbers.

GridCreatures (4 situation types day/dusk/night/dawn): every run has
exactly 2 context nodes, both born in the startup transient (ticks 1 and
2, before ladders/relations found), and ONE effective context thereafter
(reports: "1 contexts, ARI 0.000"; late re-match rate 1.000). Incumbent
margin S(K_win) - S(nu_K) per quarter (tmp_audit2_summary.py):

  gc s3 (20k):  median 278 -> 319 -> 337 -> 345 nats (p10 223 -> 309)
  gc s2 (20k):  median 275 -> 317 -> 334 -> 342
  gc s4 (50k):  median 310 -> 350 -> 368 -> 378 (max 492)

i.e. the +172..+280 wall measured in round 1 keeps growing with sculpted
relation mass; a second context remains unreachable by ~340-380 nats at
20k-50k ticks. Context monitor fired 3-4 times per run and re-committed
the same incumbent each time (the 4.2 monitor re-runs the same argmax --
inert under eternal tenure, as round 1 established).

ObjectWorld shows the OTHER arm (spec open gap 2, context churn): 139
contexts acquired in 20k ticks (s3; 99 effective in the report, ARI 0.115
against 6 situation types), because fresh episode rosters give the
incumbent ~0 membership overlap and nu_K wins on the prior. Both arms
together reconfirm round 1's mechanism statement: context acquisition
fires if and only if membership overlap is near zero -- starvation under
overlap, churn under roster turnover. Classification: (c) CONFIRMED
ARCHITECTURAL (registry A-2 stands; F1-A remains the active cure path).

Downstream: GC prediction verdicts fail exactly on the context-conditional
channels (s3 'tint' 0.919 final-quarter vs 0.951 first; s4 'light' 0.912
vs 0.953) -- single-context transforms cannot represent day/night dynamics.

==========================================================================
## 5. A-4: monitors -- starvation confirmed under the designed stress
==========================================================================

Fire counts (whole runs): GC s2/s3/s4 = 0/1/4 concept-monitor fires, OW
s3 = 14 (all 14 rearbitrations -> bifurcate; fired at W ~ 14.2 vs
boundary 6.91). rollup_fired = 0 and split = 0 in every run, as round 1.

Wealth distributions (dumped W_C over live concepts):
  gc s3: min -64.96, median -4.13, max -0.04; fraction > 0: 0.000
  gc s4: min -89.95, median -12.22, max -0.09; fraction > 0: 0.000
  ow s3: min -199.83, median -0.90, max +3.36; fraction > 0: 0.007

The -log Z_mix evidence tax is log(Z+2) = 4.85-4.86 (GC) and 8.12 (OW,
GREW from round 1's 7.9 with the ontology). No concept's rollup wealth
ever reached the 6.91 boundary (OW max 3.36); in GC wealth only drifts
down. The monitor-side scale-honesty tax (undeclared in the spec,
flagged round 1) is still the binding constraint, and in OW it now grows
with the Section-1 churn (Z tracks N).

MIMIC BIFURCATION (the designed sub-kind stress, gym O2: mimic is
appearance-identical to grazer, behavior-distinct): ATTEMPTED never,
SUCCEEDED never. tmp_audit2_mimic.py on ow-20k-s3-r2: 20 concepts carry
substantial mixed mimic+grazer instance mass (e.g. concept 2980: 88
mimic / 89 grazer; 2382: 244/108; 134: 88/68) -- exactly the mule-regime
concepts spec 6.5 targets. Concept-monitor fires on mimic or grazer
chains: ZERO (all 14 fires were pebble/drifter/bush/boulder/darter --
appearance-driven, not behavior-driven). All 20 mixed concepts ended with
W_C in [-16.4, -0.5], i.e. not merely short of the boundary but NEGATIVE:
behavior-only divergence never overcame the 8.12-nat per-event tax plus
per-encounter dedup (~10-16 events per chain). Round 1 called this
channel "untested regime"; round 2 upgrades it: the regime IS present in
the gym and the channel does not engage. Classification: (c)
quantitative -- the 6.1 wealth construction pays -log Z_mix per evidence
event while the informative (behavioral) increments are a few nats;
with chains this short the boundary is unreachable for behavior-only
splits. This is now a MEASURED architectural limitation, not an absence
of evidence. (The gyms still lack a pure sub-kind stress with long
chains; a mule-gym would sharpen the magnitude, not the sign.)

==========================================================================
## 6. BUG-3: presence decay -- fixed; counts bounded at the horizon
==========================================================================

Verified from ontology dumps (tmp_audit2_summary.py), against the
1/(1-rho_ret) = 100 ceiling and LC-17's multiplicity bound (equilibrium
= same-event multiplicity x 100, m_att x n_max):

  run       feature a   transform a   ladder rung a   pooled relation a
  gc s2       144.6        126.4          61.7            109.4
  gc s3       286.8        671.8          84.3            253.4
  gc s4      249.1        463.0          67.9            210.2   (50k!)
  ow s3       302.7        198.2         159.6            350.3

Round 1's lifetime accumulation (GC rung-1 a = 12125 at 20k and growing)
is gone: the 50k run's maxima are the SAME magnitude as the 20k runs',
i.e. horizon-bounded, not lifetime-bounded. Ladder rungs (touched at most
once per snapshot per rung) sit at/below ~100 in GC as the pure ceiling
predicts; multi-instance sites (feature edges of concepts with several
instances per snapshot, pooled relations covering several pairs, shared
transforms touched by several chains) sit at small-integer multiples of
100, which is LC-17's declared equilibrium, not residual growth.
BUG-3: FIXED. Open remainder, recorded in LC-15 and repeated here for the
ledger: episodic successor counts, the context Significance edge, and
transform delta-channel NGs are still undecayed (same R1 gap class,
declared out of the registered bug's scope; none is load-bearing in these
gyms).

==========================================================================
## 7. Prediction and baseline notes (context for the verdict lines)
==========================================================================

- OW s3 PREDICTION FAILURE: FAIL (6/10 moving channels below persistence)
  decomposes as: L6 persistence = 330333 of 374010 scored channels (88%);
  L1 carries 37902 at only 0.739 success. Transforms are keyed (C, K) and
  both keys churn (1669 concepts x 99 effective contexts), so learned
  transforms never mature -- this is Section 1's churn surfacing in
  prediction, not an independent defect.
- GC prediction stays healthy where context does not matter (s2: 0/3
  channels below baseline) and fails exactly on context-conditional
  channels (Section 4).
- BASELINE NOT BEATEN (kind ARI vs appearance k-means) on all runs is
  Section 3's granularity mismatch: the learner clusters at
  individual/morph tier, k-means is handed k = true kinds. The verdict is
  fair per the mission metric but its cure is A-6, not matching.

==========================================================================
## 8. Verdict summary and classification table
==========================================================================

  BUG-1 (eta merge)    FIXED, verified test-level (45/45 eligible merges
                       land, 0 suppressed) and run-level (2522 merges,
                       p_new 0.485 vs round-1 0.99).
  BUG-2 (O(N^2) Z)     FIXED in effect: OW runs now reach 19.6k-20k ticks;
                       remaining slowdown is O(N) scan times growing N
                       (= A-1/A-6), per R2-V2.
  BUG-3 (presence)     FIXED; counts horizon-bounded incl. at 50k; LC-15
                       remainder (successors/significance/delta-NGs) open.
  A-1 residual churn   MIXED: (b) per-context prior localization of spec
                       8.2(i)/E4 NOT IMPLEMENTED at the concept tier
                       (unrecorded stage-out; measured median loss at
                       redundant spawns ~1 nat vs ~4 nats of localization
                       headroom) + (c) declared churn floor (spec gap 16;
                       bar(C) = 7.37 nats measured, a_eff floored at 1.00
                       by the global-clock horizon) + test-design
                       zero-feature tokens (26% of probe redundant
                       spawns). NOT closable as architectural until (b)
                       is built.
  A-5 procyclicality   Ratchet CURED (theta_m in [0.58, 1.81], merge
                       yield 0.65-0.71 through bursts, eta 0 on fresh
                       pairs). Residual (c): churn+horizon hold p_new at
                       ~0.5, softening theta_m and cheapening novelty at
                       once; equilibrium churn rises with log N.
  A-3 GC consolidation (c) CONFIRMED: merge machinery works and correctly
                       refuses same-kind morph pairs (Lambda +81..+553 vs
                       theta_m 4.6); kind tier does not exist (A-6);
                       ARI still loses to k-means and worsens with length.
  A-2 context lock     (c) CONFIRMED UNCHANGED: margin 274->345 nats
                       (20k), 310->378 (50k), 1 effective context in GC;
                       OW churns 139 contexts / 6 situation types
                       (ARI 0.115). F1-A remains the cure path.
  A-4 monitors         (c) CONFIRMED and UPGRADED: mimic/grazer mixed
                       concepts exist (20 of them) and the
                       behavior-divergence channel never fires (all W_C
                       negative under the log Z_mix = 8.12 tax); rollup/
                       split unreachable in all runs.
  A-6 kind tier        UNCHANGED, AUTHOR-FACING; now the sole owner of
                       the OW explosion denominator question AND the GC
                       baseline losses.
  New this round       (c)-minor: 15.8% cross-kind near-spawn merges
                       (1-record Lambda is weak); test-design: gym emits
                       zero-feature attended tokens.

Required next steps, in order:
  1. Implement per-context concept-tier prior localization (spec 8.2
     mechanism (i) / E4): per-context a~/Z masses and p_new|X in the
     matching scan's prior term. This is spec machinery, not tuning; it
     is the spec's own designated cure for the measured ~1-nat losses.
     Record the 3.1-vs-8.2 tension for the spec author.
  2. Decide the zero-feature-token question at the gym/validity level
     (attention should arguably not emit evidence-free tokens; if it
     does, record the learner's spawn-on-empty as intended).
  3. Re-run OW; only then re-judge EXPLOSION / UNUSABILITY / A-5
     equilibrium churn architecturally.
  4. Proceed with F1-A for A-2 (this audit adds urgency: the wall grows
     ~ +70 nats per 10k ticks).
  5. A-6 and the monitor tax (Section 5) go to the author: both are now
     measured, not conjectured -- the concept tier tracks individuals/
     morphs by design, and behavior-only sub-kind splitting cannot reach
     its boundary under the current wealth construction.
