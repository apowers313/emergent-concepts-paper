# Mechanism audit, round 3: did the new machinery do what its design claims? (adversarial auditor, 2026-08-01)

Scope: the round-3 run matrix (OW 20k s1/s3; GC 20k s1/s2/s3, GC 50k s4),
post BUG-6 localization (R3-F1), BUG-7 gym filter (OW-11), BUG-9 verdict fix
(IC-32 rev), R3-L1/L2/M2 plumbing activations, and the F1-A context detector
(IC-F1-1..20). Every claim below was re-derived from run artifacts
(events.jsonl / truth.jsonl / metrics.jsonl / ontology.json / report.md) or
source under src/, via probes written for this audit:

  tmp_audit3_gc.py     per-GC-run: detector fires/verdicts/family wealth,
                       fire-transition alignment, argmax margins, context
                       ARI windows, merge-pair kind composition, wrong-kind
                       commit rates, chain lengths (outputs runs/audit3-gc-*.json)
  tmp_audit3_ow.py     per-OW-run: novelty-per-individual, redundant-spawn
                       forensics, p_new|X trajectories, kind mixing,
                       monitor/bifurcation kinds, context-tier trends
                       (outputs runs/audit3-ow-*.json)
  inline probes        z_mix recomputation from dumps; phantom-context-id
                       scans; stale member-ladder key census; alias-chain
                       resolution tests; independent rerun of
                       tmp_r3_f1a_dusktrace.py (runs/audit3-dusktrace-rerun.log)

Classification key (as rounds 1-2):
  (a) implementation bug   (b) staged-out machinery   (c) architectural

All six runs completed their configured ticks (detached launches worked; no
truncation). Headline: TWO NEW implementation bugs found (BUG-11, BUG-12
below), both at the concept-merge -> context-tier boundary; they contaminate
exactly the runs/windows where F1-A and A-3 look worst, so several
architecture-level verdicts must stay conditional.

==========================================================================
## 1. NEW DEFECT, HEADLINE: cross-tier alias resolution (BUG-11, class a)
==========================================================================

`Ontology.resolve()` (graph.py:557) follows the CONCEPT alias table, and
context-tier code passes CONTEXT ids through it:

  learner.py:777   ctx_id = self.ontology.resolve(ctx_id)
                       if ctx_id in self.ontology.contexts else ctx_id
  contexts.py:198  prev_id = self.ontology.resolve(previous_context)
  contexts.py:282,292,765-767  (prev-context and successor resolution)
  monitors.py rearbitrate_context: k0 = ontology.resolve(monitor.context_id)

Concept and context ids are allocated by SEPARATE counters both starting at
1, so numeric collisions are guaranteed. The learner.py:777 guard is
self-defeating: it applies concept-resolution exactly when the winning
context id IS a real context node. When a concept whose id collides with a
live context id gets merged away, the committed context id is silently
rewritten to the concept's merge survivor id -- a context id that may not
exist ("phantom") or may be a DIFFERENT real context.

Evidence chain (GC s1):
- Concept alias chains at dump: concept 3 -> 27, 9/10/16 -> 24, 13 -> 26
  (verified by walking alias_of).
- context_matched commits to ids 24/26/27 -- ids that were NEVER minted as
  contexts (next_context_id = 21, context nodes = 1..20, no
  context_acquired events for them): 2280 of 19981 commits (11.4%),
  first at tick 11475 -- immediately after the tick-10829 mega-merge
  (fuzzit 12910-commit + 14368-commit concepts), which aliased concepts
  9/10.
- Downstream state damage, all verified in artifacts: transform_acquired
  and prediction_emitted keyed to (C, 27) (13.8k events); episodic
  successor edges written toward phantom ids; phantom registrations in
  BOTH ledgers (concept_ledger.contexts and context_ledger.structures
  hold entries 24/26/27 -- the latter inflates the context-tier Z);
  concept-tier localization mass attributed to phantom labels
  (concept_ledger.contexts["27"].n_x = 29.8 at dump while the REAL day
  incumbent ctx3 holds n_x = 0.00); and since
  ontology.contexts.get(phantom) is None, ALL context sculpting is
  silently skipped on phantom-commit ticks -- the incumbent stops
  learning while remaining tenured.
- Temporal alignment: GC s1's windowed context ARI collapses exactly at
  window 10 (0.876 in w9 -> 0.085 in w10; the 10829 merge is in w10) and
  never durably recovers; the run ends in a detector storm (64 fires in
  the last 2k ticks, all-reassign, on late-born replacement contexts 15
  and 17 -- see Section 2).

Per-run direct contamination (context_matched commits to nonexistent
context ids; UNDERCOUNT -- resolution onto a real-but-wrong context id is
invisible to this test):

  gc s1: 2280/19981 (11.4%, ids 24/26/27, first 11475)
  gc s2:  718/19977 (3.6%, 4 ids, first 8339)
  gc s3:    1/19996 (0.0%)
  gc s4: 2165/49987 (4.3%, 5 ids, first 6898)
  ow s1:   52/19867 (0.3%)   ow s3: 81/19853 (0.4%)

The natural experiment: GC s3, the ONE seed with near-zero collisions, is
also the ONE seed that meets the F1-A cure criteria (5 contexts for 4
phase types, window ARI mostly > 0.5, fires falling to 0, no storm).
Seeds s1/s2 (11.4%/3.6% contamination) are the seeds whose context tier
degrades late. This is strong evidence that the GC late-run context churn
is BUG-driven, not architectural.

Classification: (a), squarely an integration defect of the round-3 wiring
(the resolve-on-commit line and the monitor's k0 are new; the contexts.py
call sites predate round 3 but only became load-bearing when merges of
low-id concepts began landing at scale). Fix shape: separate
resolve_context() over context alias space (currently contexts never
alias, so the correct operation is the identity), never the concept table.

==========================================================================
## 2. NEW DEFECT: merges never re-key context-tier references (BUG-12, a)
==========================================================================

apply_merge (merge.py:340) aliases the absorbed CONCEPT and pools its
edges/transforms into the survivor, but touches nothing at the context
tier. ContextNode.member_ladders and pooled relation_edges stay keyed by
the dead concept id forever. The context argmax resolves the SNAPSHOT's
concept ids to survivors (contexts.py:93), so after a merge:

  - the incumbent context's ladder for the absorbed id scores the
    expected-but-absent penalty EVERY snapshot (the member "departed"),
  - the survivor id has no ladder in old contexts -> unscored (open
    world), so the incumbent loses its strongest member terms,
  - pooled relation edges keyed (old_id, old_id', rel) can never match a
    resolved observation key again -- permanent absence penalties plus
    re-acquisition through the escape locus.

Census at dump (GC s1): the long-lived incumbents hold mostly dead keys
-- ctx3: 12 of 21 member keys stale, ctx4: 11/17, ctx5: 10/19 (with 297-461
pooled relation edges keyed accordingly); late-born contexts hold 0 stale
keys. So every big concept merge structurally erodes exactly the oldest,
best-established contexts, and the F1-A detector then reads the erosion as
evidence (member_dep/member_arr are ALWAYS scored per IC-F1-14): fire ->
reassign/birth -> fresh context with fresh keys outcompetes the rotted
incumbent -> late-run context banding. In OW, with 188-216 merges plus
160-165 concept bifurcations per run continuously re-keying the concept
population, context membership rots continuously -- a standing pressure
toward zero-overlap births (Section 6).

Classification: (a) against the spec's own alias semantics (spec 8.3:
absorbed node becomes an alias; references are supposed to follow it --
the implementation resolves live observations but not stored keys).
Pre-existing in rounds 1-2 but invisible: round-2 GC had ~1 effective
context and the A-2 lock; round-2's context argmax was dominated by the
(buggy) relation presence term. F1-A made membership load-bearing again.
Fix shape: re-key (or resolve-on-read) member_ladders, relation_edges,
and any (C, K) transform keys on merge/bifurcation.

==========================================================================
## 3. F1-A detector verification (task 1)
==========================================================================

VERDICT: the mechanism works as designed where the two bugs above do not
poison it; the GC lock (A-2, round-2's +278..+345-nat wall, 1 effective
context, ARI 0.000 always) is BROKEN in every seed.

(i) Birth-by-bifurcation, per GC run (context_rearbitration verdict =
bifurcate, post-birth commits of the new context in parentheses):

  s1: tick 47  -> ctx4 (7149 commits)    s2: tick 7  -> ctx3 (99)
  s3: tick 23  -> ctx3 (4676)            s4: ticks 24, 276 -> ctx3 (251),
                                             ctx5 (29428)

The day/night split that round 2 proved unreachable by ~340-380 nats is
born via the detector within the first ~300 ticks in every seed, and the
born context becomes a heavily used incumbent. Certificates carry
s_shadow > s_incumbent (e.g. s1: 82.4 vs 54.0; s4 t276: 301.4 vs 62.2).

(ii) Shared-evidence cancellation ("is the wall absent from W?"): YES.
Fires land at W just above the 6.91 boundary (per-run medians 8.6-10.2,
p10 7.2-7.4, max 29.2) with n_events median ~58, while the incumbent's
ARGMAX advantage at the same epoch is 27-42 nats median (and s_incumbent
over the chain record at re-arbitration runs 6-206 nats). If the
incumbent's standing advantage entered the wealth, no fire could sit at
W ~ 7-10 after ~58 events. The independent dusk-trace rerun
(runs/audit3-dusktrace-rerun.log, seed 7, 400 ticks) shows the shape
directly: W drifts mildly negative under a fitting null (the bounded
per-event mixture tax), swings tens of nats negative during phase ramps
while the ARGMAX (part A scene terms) does snapshot-cadence re-routing,
and a genuine refinement fire lands at W = 7.84 (n=159) with reassign
2 -> 3, then a birth at t267. Family-wealth decomposition sums to W
(verified on fire events) and is led by scene (+7.5 s1, +2.7 s2, +3.4
s4 mean) and relation (+2.7..+6.3) families -- scene channels are doing
the discriminating work the design added them for. The transform-outcome
family is mean-negative at fires (-3.9 s1, -1.4 s4): IC-F1-15's known
bounded drag, confirmed, not blocking.

Caveat on the wall's disappearance: round 2's +278..+345-nat wall was
itself largely the q_f(rel) unit bug (IC-F1-7); the fixed argmax margin
is 27-42 nats (GC). So F1-A's cancellation is verified against a ~30-60
nat true wall, not a ~300-nat one; in OW the (legitimate) incumbent
margin is still 119-169 nats median and fires still land at boundary
scale there too (Section 6), which is the stronger cancellation test.

(iii) False-fire rate in steady state: LOW where clean. Retain verdicts
(fires the record then rejects) far from any truth transition: s1 4,
s2 2, s3 2, s4 1 over whole runs; second-half retains: 0 in all four GC
runs. GC s4 (50k) is the best steady-state view: fires fall 15/5/3/3 in
the first 8k to ~0-1 per 2k after tick 20k (3 fires total in the last
25k ticks). GC s3: 2-4 per 2k falling to 0. The DETECTOR STORMS in s1
(64 fires, last 2k) and s2 (50 in first 2k; 42+16 in last 4k) are
reassign-flapping between late-born duplicate contexts on the two
contaminated seeds -- BUG-11/12 territory plus the deliberately deferred
context-merge backstop (IC-F1-20(v)); every storm verdict is reassign,
zero retain, i.e. the monitor is correctly reporting that near-duplicate
rivals outscore the rotted incumbent.

(iv) Cure criteria (registry F1-A), honest scorecard on GC:
  - 3-6 stable contexts: s3 YES (5); s4 borderline (15 acquired, most
    tenure in 2-3); s1 NO (20), s2 NO (24) -- both contaminated seeds.
  - ctx ARI > 0.5 non-decreasing: s3 mostly (windows 0.43-0.92, end
    0.56); s4 settles ~0.5-0.65; s1/s2 collapse mid-run (bug windows).
  - light-channel >= persistence: NOT met numerically in any seed --
    but the margin is now 0.981-0.985 vs a saturated 1.000 baseline
    (round 2: 0.912-0.953), i.e. the context-conditional prediction gap
    closed from ~4-9 points to ~1.5-1.9 points against a ceiling
    baseline. Materially improved, technically failing.
  - detector fires falling: s3/s4 YES; s1/s2 NO (storms).
  - no OW context explosion: NO (Section 6).
Overall: the mechanism is validated (births happen, cancellation works,
false fires rare); the two clean-ish seeds pass; the failure modes that
remain are attributable to BUG-11/BUG-12 and the missing context-merge
backstop, not to the detector construction itself.

==========================================================================
## 4. BUG-6 localization verification (task 2) -- the churn treadmill is dead
==========================================================================

p_new|X vs global p_new: verified live in the dumps (per-context masses
present; invariant sum_C a~_{C,X} = n~_X holds exactly on every context
checked). OW active contexts price recall locally at p_new|X 0.006-0.10
in mass-bearing contexts vs global p_new 0.43 (s1 end); GC global p_new
sits at 0.011-0.013 all run (round 1: 0.99, round 2 OW: 0.485).

Redundant-spawn kill, OW (the round-2 A-1 headline was ~3 novelty wins
per attended individual, 66-70% of spawns redundant):

  run    novelty  distinct    per attended  redundant  redundant
         total    individuals individual    spawns     fraction
  ow s1  805      1383        0.58          24         3.0%
  ow s3  852      1431        0.60          26         3.1%

Per SPAWNED individual: 1.031 in both runs (781/826 individuals ever
spawn; max spawns for one object 3-4 vs round-2 24-32). The residual 24-26
redundant spawns per run have median re-attendance gap 2 ticks, median
occlusion 0.2, and lose by 0.9-1.9 nats median -- the declared spec-8.2
gap-16 floor at trace levels. About half are absorbed by merge within 1
tick. Creation totals fell 4177-4722 -> 805-852 (5x) and merges
2371-2740 -> 188-216 (the treadmill's supply vanished).

Attribution split (round-2 OW-11 warned ~26% of the reduction belongs to
the BUG-7 gym filter, not the learner): even crediting BUG-7 its full
quarter, the per-individual novelty rate fell ~5x; the 2k-tick A/B in
R3-F3 (localization on, BUG-7 already in) plus the margin arithmetic
(localization is worth ~2-4.5 nats at the bar vs measured ~1-nat losses)
confirm the localization did the heavy lifting. Spec 8.2 mechanism (i)
does what the spec claims.

TWO honest caveats, both author-facing:
- Horizon: per-context masses decay on the SHARED global attendance
  clock (IC-16), so a context inactive for ~100 events (~15 OW ticks;
  less than one GC phase) loses ALL local mass -- GC's day incumbent
  holds n_x = 0.00 at dump while the currently active label holds ~30.
  8.2(i) as built protects only within-tenure recall; cross-tenure
  in-context recall still pays the global bar. The global saturation is
  unchanged underneath (OW: 99.2% of concepts at the a_eff = 1.00
  floor, global p_new 0.43 at end).
- What replaced churn is ABSORPTION (Section 5): localization makes
  incumbents with local mass cheap, and the cheapest local incumbent
  hoovers up starved views instead of letting them spawn.

==========================================================================
## 5. A-1 residual, A-3, and the new absorption economy (tasks 3, 4)
==========================================================================

A-1 (churn): RESOLVED by spec machinery. What keeps OW's EXPLOSION /
UNUSABILITY verdict lines failing is no longer re-acquisition: creation
now tracks the WORLD's new-individual arrival rate (~40-55/1k, flat, vs
individuals arriving throughout), final concepts 778-803 for 1383-1431
individuals (ratio 0.56 -- below 1 for the first time), candidates/tick
43 -> 770 tracking N, throughput decaying accordingly. That is A-6 (no
kind tier bounds N in an individual-resampling world) plus ~20% of final
concepts minted by monitor bifurcations. A-1 should be closed in the
registry; the OW failure modes transfer cleanly to A-6's ledger entry.

THE NEW DOMINANT QUALITY DEFECT (flagged by R3-F3 at 2k, now measured at
20k): absorption. Wrong-kind commit rate RISES within-run in OW (s1 by
quarter: 7.4/15.0/29.4/8.6%; s3: 5.5/13.1/13.0/28.6%), 50-53 concepts
per run hold >=200 commits at <90% purity, and the top concept is a
8105-9183-commit three-kind blob (pebble/grazer/boulder; grazer/pebble/
bush). Overall commit purity fell 0.974 (round 2) -> 0.849. The concept
monitors partially police it -- 160-165 fires/run, spread over all
quarters and 13 kinds, 99% bifurcate verdicts -- so the system now
oscillates absorb -> bifurcate instead of spawn -> merge. GC shows the
same mechanism at lower amplitude (wrong-kind by quarter 7-25%).

A-3 (consolidation): the round-2 statement "merge correctly refuses
same-kind morph pairs; consolidation impossible" NO LONGER HOLDS.
Same-kind BIG-STORE merges now pass Lambda in every GC seed (s1 9, s2
19, s3 10, s4 24 same-kind merges, including fuzzit pairs at 12910+14368
and 18979+51811 commits, warden and grass pairs in the thousands), and
kind ARI now BEATS appearance k-means on two seeds (s1 0.620 vs 0.592;
s4-50k 0.653 vs 0.581, windows trending UP within-run), roughly ties on
s2 (0.508 vs 0.558), and loses on s3 (0.297 vs 0.588). What changed is
assignment-side: localization + the R3-M2 relation-term fix + the
first-ever activation of priming (R3-L1) pool morph records into shared
concepts, so the 64-record stores that Lambda compares are no longer
morph-pure. The SAME contamination cuts the other way: CROSS-KIND
big-store merges now also pass (s3: snapper+fuzzit at 4346+10867 and
740+5294 commits; s2: fuzzit+snapper 1715+1678, skit+fuzzit 64+3937) --
absorb -> contaminate stores -> Lambda favors pooling -> merge locks the
contamination in. s3's regression below its round-2 ARI (0.297 vs
0.382) is exactly these cross-kind merges. So: consolidation is now
REACHABLE (A-3's "impossible" claim retired); kind recovery is
seed-sensitive and gated on the absorption defect, not on merge
machinery. A-6 still owns the OW denominator.

Classification of the absorption complex: (c)-conditional with an
author-facing component. The driving terms are the spec's own localized
prior (rich-get-richer in a~_{C,X}) plus broad-edge attractor states;
but the specific localized-prior FORMULA is a [C]-class implementation
choice (R3-F1: Dirichlet smoothing, pseudo-count 2, no local floor)
because the spec names localization without writing the per-structure
form. The BUG-6 spec tension (3.1 global vs 8.2(i)/E4 local) already
sits with the author; the absorption evidence should travel with it.

==========================================================================
## 6. Context tier in OW: explosion worsened; attribution entangled (task 6)
==========================================================================

OW context census: 392-397 acquired for 6 situation types (round 2:
139-144), of which 245-264 are DETECTOR bifurcation births and ~130-150
argmax zero-overlap births (round-2 rate, unchanged); births flat at
~35-47 per 2k all run; detector fires 1206-1445 per run, flat-to-spiky
(not falling); verdicts 596-853 reassign / 346-347 retain / 245-264
bifurcate; 84-88 effective contexts in the last quarter, top share
0.056-0.082; headline context ARI 0.043-0.055 vs round-2's 0.115 --
WORSE on every count. The blueprint's own cure criterion ("no context
explosion in OW") FAILS as run.

Attribution, honestly: three confounds keep this from being a clean
architectural conviction of F1-A --
  (i)  BUG-12 pressure is maximal in OW: 188-216 merges + 160-165
       concept bifurcations per run continuously invalidate every
       context's member/relation keys, driving both zero-overlap argmax
       births and detector member evidence.
  (ii) BUG-11 direct contamination is small (0.3-0.4% phantom commits)
       but the real-but-wrong-context arm is unmeasurable from
       artifacts.
  (iii) The context tier has NO merge backstop (deferred by design,
       IC-F1-20(v)), so every near-duplicate born by (i) persists.
What IS fairly chargeable to F1-A now: the detector converts membership
rot into BIRTHS at ~13/1k ticks steadily, where round 2's argmax alone
churned at ~7/1k -- the detector is an amplifier on whatever identity
noise the concept tier emits. Re-judge after BUG-11/BUG-12 are fixed and
a context-merge backstop exists; until then the OW face of A-2 stays
OPEN with "F1-A insufficient alone" recorded.

==========================================================================
## 7. A-4 monitors: engagement is real; the round-2 "tax" claim was wrong (task 5)
==========================================================================

AUDIT CORRECTION (against round-2-audit-mechanism.md Section 5, and
against R3-F3's "log Z_mix tax collapsed with the small ontology"): the
concept-tier monitor's mixture normalizer has NEVER been log(Z+2). LC-8
(round 1) derives challenger masses as exp(prior_weight(C)) --
NORMALIZED tempered shares, which sum to (1 - p_new). So z_mix =
3 - p_new in [2.5, 3.0] regardless of ontology size. Recomputed from the
round-3 dumps: GC s1 z_mix = 2.987 (tax 1.09 nats/event), OW s1 z_mix =
2.572 (tax 0.95). The round-2 audit read the monitors.py docstring
("full commit-time population mass") and the dumped ledger Z, not the
code; its claim of an 8.12-nat, ontology-growing evidence tax -- the
core of A-4's "quantitative architectural limitation" -- is FALSE as
implemented. (Whether LC-8's normalized masses are what spec 6.1 MEANS
by "commit-time population at frozen ledger masses" is a real spec
question -- raw masses would give the growing tax the round-2 audit
assumed -- so this lands on the author as a reading to confirm, and the
registry A-4 text needs rewriting either way. The CONTEXT detector, by
contrast, uses raw masses m_j = a_eff+1 over episodic successors only,
IC-F1-9/10.)

With the tax at ~1 nat, the round-2 starvation must be re-attributed to
chain length and evidence supply, and round 3 confirms exactly that:
OW chains now run median 2-3 but p90 64-76 commits (round 2: ~10-16;
BUG-7 removed the evidence-free tokens that fragmented tracks), and OW
fires jumped 14 -> 160-165 per run at W median 11.4-12.2, spread over
all four quarters, verdicts 99% bifurcate. In GC, chains stay median-2 /
p90 15-17 (tracking continuity ~0.4 unchanged) and fires stay at 2-5 --
GC's monitor silence is chain-length starvation, not tax.

Mimic/grazer (the designed behavior-only stress): materially moved but
still not cleanly validated. 12-18 shared mimic+grazer concepts exist;
24-28 fires land on mimic- or grazer-majority chains; bifurcation kinds
include grazer 23 and mimic 1-5 (round 2: zero of either). BUT the
shared concepts are appearance-mixed blobs (e.g. s3 c945: grazer 1713 /
pebble 1695 / bush 1646), so these fires cannot be certified as
behavior-driven rather than absorption-appearance-driven. The mule-style
long-chain stress gym remains the decisive test. rollup_fired stayed 0
in GC; OW had rollup/split activity via the bifurcation path only.

==========================================================================
## 8. Classification table and verdict summary
==========================================================================

  F1-A detector       WORKS AS DESIGNED where uncontaminated: day/night
                      context born by bifurcation <300 ticks in all 4 GC
                      seeds; fires at boundary scale (W med 8.6-10.2 vs
                      incumbent argmax advantage 27-42 nats -- shared
                      evidence cancels); steady-state false fires ~0
                      (s4: 3 fires in last 25k). Storms on s1/s2 are
                      bug-fed reassign-flapping, all-reassign, zero
                      retain. Cure criteria fully met only on s3 (the
                      near-zero-contamination seed).
  BUG-11 (NEW, a)     Cross-tier resolve: concept alias table applied to
                      context ids (learner.py:777, contexts.py:198/282/
                      292/765, monitors.py k0). Phantom/wrong context
                      commits: 11.4%/3.6%/0.0%/4.3% of GC s1/s2/s3/s4,
                      0.3-0.4% OW (undercount). Explains GC late-run
                      context ARI collapse + storms; poisons ledgers,
                      transforms keyed to phantoms, localization mass.
  BUG-12 (NEW, a)     Merge/bifurcation never re-key context member
                      ladders / pooled relation edges (GC s1 incumbents:
                      10-12 of 17-21 member keys dead). Permanent
                      absence penalties + membership rot -> zero-overlap
                      births + detector member evidence; maximal in OW.
  BUG-6 localization  VERIFIED (b -> done): novelty per attended
                      individual 3.0 -> 0.58-0.60; redundant spawns 3%
                      of novelty wins (was 66-70%); invariant holds;
                      p_new|X ~ 0.01-0.10 in-context vs 0.43 global.
                      A-1 churn CLOSED. Caveats: shared-clock horizon
                      makes protection within-tenure only (author-
                      facing); absorption replaced churn.
  ABSORPTION (NEW,    Wrong-kind commits rise within-run (OW quarters to
  c-conditional)      28.6-29.4%; purity 0.974 -> 0.849); 50-53 mixed
                      blob concepts per OW run; monitors counter with
                      160+ bifurcations (99% bifurcate). In GC it
                      contaminates 64-record stores -> CROSS-KIND
                      big-store merges (s3's ARI regression). Needs a
                      design pass on the localized-prior form ([C]
                      choice) + the BUG-6 spec tension; author-facing.
  A-3 consolidation   "Impossible" RETIRED: same-kind big-store merges
                      pass in every GC seed; kind ARI beats k-means on
                      s1 (0.620 vs 0.592) and s4-50k (0.653 vs 0.581,
                      rising); ties s2; loses s3 via cross-kind merges.
                      Seed-sensitive, gated on absorption, not on merge
                      machinery. A-6 still owns OW's denominator.
  A-4 monitors        Round-2 tax claim CORRECTED: z_mix = 3 - p_new
                      (~1 nat/event, scale-free) in ALL rounds; LC-8
                      normalized masses. Starvation = chain length +
                      dedup. OW now fires 160-165/run (chains p90
                      64-76); GC still 2-5 (chains med 2). Mimic channel
                      moved (mimic/grazer fires exist) but not certified
                      behavior-driven; mule gym still needed. Registry
                      A-4 text must be rewritten.
  A-2                 GC lock CURED at the mechanism level (births
                      happen, margins 27-42 nats post IC-F1-7). GC
                      stability blocked by BUG-11/12 on 3 of 4 seeds.
                      OW face WORSE (392-397 contexts, ARI 0.04-0.06,
                      fires flat): detector amplifies concept-tier
                      identity noise; no context merge backstop.
                      Re-judge post-fix; F1-A alone is insufficient for
                      the OW face.
  A-5, A-6            A-5 stays dormant (p_new 0.10-0.43, theta_m 0.8-
                      2.3, merges modest and mostly deliberate). A-6
                      unchanged and now owns ALL of OW's EXPLOSION/
                      UNUSABILITY failures (concepts track individuals,
                      candidates 43 -> 770/tick, O(N) scan).

Required next steps, in order:
  1. Fix BUG-11 (context-id resolution namespace) -- small, surgical;
     and BUG-12 (re-key context references on merge/bifurcation).
     Rerun GC s1/s2 and OW; only then re-judge F1-A stability and the
     OW context face architecturally.
  2. Registry edits: close A-1 (cured by spec 8.2(i), evidence here);
     retire A-3's impossibility claim, re-scope to absorption-gated
     kind recovery; REWRITE A-4 (tax claim false; starvation = chain
     length); record BUG-11/BUG-12; record the absorption complex as
     the new dominant OW quality defect.
  3. Author-facing bundle: (i) BUG-6 spec tension + localized-prior
     form + absorption evidence; (ii) shared-clock horizon (8.2(i)
     protects within-tenure only); (iii) LC-8 normalized-vs-raw monitor
     masses (spec 6.1 reading); (iv) the five standing F1-A ruling asks
     (IC-F1-20), now plus context merge as a required backstop
     (IC-F1-20(v)) given the OW banding evidence.
  4. Mule-style long-chain gym for the behavior-only bifurcation
     certificate (A-4's remaining open channel).
  5. Candidate BUG-10 (concept-tier inert journal rollback, IC-F1-11)
     remains unexamined at the concept tier and should be scheduled --
     concept REASSIGN/BIFURCATE "conjugate downdating" has never
     actually restored state in any round.
