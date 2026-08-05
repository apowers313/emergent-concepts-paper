# Fidelity Gate R3 -- Auditor B

2026-08-04. Scope: shadow-monitor family, gyms/baselines, KPI
implementations, ledger hygiene (mission-brief rule 4). Method: every
claim below verified from code and run artifacts directly -- self-tests
re-run, comparisons and KPI numbers recomputed by this auditor's own
scripts -- never from implementers' summaries. ASCII only.

VERDICT: FAIL (one blocking item, B-1; the shadow-monitor family itself,
the gyms, and the B-FLAT twin all PASS their checks).

--------------------------------------------------------------------------
## 1. Shadow-monitor family vs research/shadow-monitor-merging-draft.md
--------------------------------------------------------------------------

Verified in src/shadow_monitors.py (read in full) plus the monitors.py /
learner.py extensions. Self-test re-run by this auditor: 26/26 checks
pass (python3 -m src.shadow_monitors).

CONFORMS:

- SIX WEALTH STREAMS (SMD 2.4/SM-21): StreamWealths carries exactly
  W_plus, W_minus, W_0A, W_0B (the TOST quadruple + both-beat-fallback
  guards), D_plus, D_minus, per stream; consolidation = min-of-four over
  the boundary on BOTH streams (no internal alpha split); challenge
  death = both home D crossings; cross-fire = foreign D crossing.
  Payoff signs match 2.4/2.5 exactly (W_plus: band - d; D_plus:
  d - band; guards unbanded).
- DEAD MIRRORS (SMD 2.8): per channel ONLY (ChannelLedgerEntry
  .dead_mirror_a/b betting -m_A/-m_B, pooled across both streams); no
  pair-level mirrors, so the pair-level count is twelve wealth scalars
  as the COST paragraph states. DEAD excluded from all-SHARED in both
  directions and routed as override.
- PER-CHANNEL BAND ACCUMULATORS (SMD 2.3/2.8/SM-2/SM-10): each
  exercised channel holds its own per-stream BandAccumulator fed by its
  OWN events; per-channel wealths bet against per-channel bands, never
  the pair aggregate. Centering is previsible (deviation against the
  pre-update running mean); band read BEFORE observe (previsible);
  decay on RHO_RET = 0.99, the edge schedule. Seed rule = 0.798 x
  floor/scale with the larger-scale tie-break (band_seed()); FILL-15
  pseudo-event mixing as ledgered; INT-FILL-7 zero seeds at tick-loop
  call sites as ledgered.
- BETTING FORM (SMD 2.5/FILL-3/MOD-3): variance-adaptive Robbins
  mixture, HALF-normal (lambda >= 0) per MOD-3 -- the notes' two-sided
  closed form is indeed invalid for one-sided nulls and the correction
  is ledgered with the validity argument; FILL-14 five-payoff cold
  start as ledgered. Realized trigger clock (median 56 events over 7
  seeds vs the draft's ~27 expected-growth figure) is declared inside
  FILL-14 -- represented, not silent drift.
- DEDUP/DWELL (SMD 2.7 + FILL-1): (stream, channel, bucket) keys,
  re-armed per FILL-1 encounter per stream; dwell honesty confirmed by
  self-test (10 constant observations = 1 event; new encounter re-arms
  every key). The per-bucket grammatical reading matches the carried
  R8-C-1 default; under FILL-1's bounded encounters the readings
  coincide per SMD 2.7.
- ALPHA BUDGET (SM-7): alpha_e = 1e-3 reused (the lifetime false-split
  rate); accounting per opened monitor per firing family, families = 2
  while early-hoist stays PENDING (it is NOT implemented, correctly);
  alpha_budget() reports the declared linear bound.
- NOMINATION/LIFECYCLE/STARVATION (SM-8/SM-13/SM-22/SM-14): learner
  call site nominates at most the top-two pair per co-activation event,
  gated on winner AND runner-up beating the flat reserved rung
  (FILL-24); near-spawn, split-children, tenure runner-ups (dedup per
  tenure) wired; ancestor pairs route to the dissolution monitor
  (FILL-17: child-stream-alone verdict basis, ledgered). Closure set
  is total (consolidated / challenge_dead / cross_fired / member_dead /
  retired); FILL-16 decay retirement below one effective event; SM-14
  on_structure_moved follows aliases or retires MEMBER_DEAD
  atomically (self-tested). Starved pairs (SM-22) license hoist only
  (self-tested); FILL-20/FILL-21 selector completions as ledgered
  (mixed pair -> hoist with the DIVERGENT certificate surviving
  dilution; SHARED+OPEN fires ARM and defer; full merge only on
  all-certified no-residue -- all self-tested).
- VIRTUAL-SHADOW BIRTH (SMD 4.1-4.2/SM-15/SM-17): VirtualShadowState is
  seeded EMPTY, grown prequentially, scratch under its monitor's
  lifecycle; FIRST occurrence of a channel returns exactly the
  background price (score 0.0 log-ratio) and only then grows -- the
  wealth increment therefore excludes shared terms by construction:
  on shared channels the shadow converges to the incumbent's posterior
  and the increment collapses to the bounded mixture tax
  (log(num/z_mix) - null_ll with the shadow inside num). Self-test
  confirms the quiet-day deficit stays bounded (-8.5 nats at this
  dedup grain, vs the draft's -3..-6 which omits the first-sight
  channel payment -- explained in the test, acceptable) and dusk birth
  fires within 7 buckets. TenureBirthMonitor wealth is a pure LR (no
  betting form, no band) as SMD 4.1 requires; z_mix = rival mass + 2
  (shadow and background at virtual mass 1). learner._feed_tenure_birth
  (INT-FILL-3) grows the shadow on every event but scores wealth only
  on null-covered keys -- the ledgered species rule. TenureRollup
  (SM-17) hedges by reused novelty mass; self-tested.
- VERDICT ROUTING (FILL-2 -- destructive edits ONLY via certification).
  Grepped every apply_merge / apply_context_merge / apply_dissolution
  call site in the tree:
    learner._pair_executor (1597/1636/1644): certificate-gated, the
      only executor the pool calls -- COMPLIANT.
    learner 2826 (confusion-route apply_merge): reachable only when
      b_flat or the hierarchy module is absent -- the carried-theory
      path; in as-written mode the site routes to _record_route, which
      logs the destructive "pool" verdict as pressure executed=False
      (reason destructive_pressure_fill2) -- COMPLIANT.
    learner 2934 (rollup-route apply_merge): absorbs the just-
      materialized trial concept after a rollup MONITOR fire -- the
      carried split-side machinery deciding WHAT inside a monitor
      firing (SMD 6.1); it never destroys established structure
      without a monitor fire -- COMPLIANT.
    context_merge_test (2845): fed only from prototype-gated sites
      (not self.as_written) or the detector bifurcate path; the int1
      as-written runs contain zero context-merge events -- COMPLIANT.
  No bypass found. FILL-4 band-share verified in monitors.py: the
  banded D_plus BETTING e-process runs IN PLACE OF the pure-LR
  challenger on certificate-carrying structures (never a margin
  subtracted inside a pure LR); default path byte-equivalent when no
  certificate (self-tested: banded_wealth is None).

--------------------------------------------------------------------------
## 2. Gyms and sidecar ground truth
--------------------------------------------------------------------------

- HONESTY: SidecarWriter consumes the generative GymScene harness-side
  only (harness.py 337), writes run_dir files, imports no learner code,
  consumes no RNG; the learner receives only strip_and_shuffle output.
  IMPL-5's snapshot twin proof (writer active vs no-op'd byte-identical
  events/truth/ontology) is credible, and this auditor's own b-flat
  comparison (Section 3) independently confirms the harness pipeline
  reproduces the carried baseline byte-for-byte at the event level.
  Gym modules never import gym_api/harness/analysis/learner (verified
  in threetier.py header + imports).
- THREETIER (W2b): read against proposals/gym-hierarchy.md and the
  module. GENUINELY 3 levels -- individual < kind < super-kind, 12
  individuals / 6 kinds / 3 super-kinds -- with shared structure AT
  EACH level: super-kind-exact shape+speed (dynamics families),
  kind-exact hue (plus the orbiter curl +/-0.14 = 3.5 sigma guard pair
  embedded at kind grain), individual-divergent size and walker curl
  sign. Self-test re-run by this auditor: passes, and re-derives the
  document anchors from world constants (t* = 26.9; guard case
  E[d] = +6.125, sd = 3.50; founding-grain savings +1.83/+1.61 vs
  3-nat price; breeze +4 sigma_f with controls unmoved). The sidecar
  self-test re-run: 10 hierarchy-truth levels over 3 tiers, all three
  novelty classes, molt duplicate-respawns, rotation re-encounters.
- FILL-10 (first series) sidecar derivation conventions are ledgered
  and implemented in sidecars.py as stated.

--------------------------------------------------------------------------
## 3. Baselines: B-FLAT, B-APP, B-PERS
--------------------------------------------------------------------------

- B-FLAT IS EXACTLY THE CARRIED PRIOR THEORY -- VERIFIED DIRECTLY.
  Diff-level argument: contexts.py, edges.py, prediction.py,
  journal.py, background.py are 0-line diffs vs gym-experiment/src;
  every modified carried file gates its new behavior on b_flat /
  hierarchy flags (spot-verified at all destructive and matching call
  sites; monitors.py extension defaults to the unchanged pure-LR path).
  Byte-comparison evidence, RECOMPUTED BY THIS AUDITOR: config diff of
  runs/baseline-smoke-gc800-s1 (the pre-implementation carried-tree
  twin, itself cmp-verified against the gym-experiment tree) vs
  runs/int1-gridcreatures-t800-s1-bflat shows only mode labels; after
  stripping ONLY the architect's documented additive default-valued
  schema fields, ALL 15,265 event lines are IDENTICAL and truth.jsonl
  is byte-identical. Event census of the b-flat run shows zero
  hierarchy/pair/tenure-birth event types; config_mode = "b-flat" is
  recorded (the IMPL-5 dump_ontology label concern is moot -- the
  config records the mode; learner.py keys all disables off
  mode == "b-flat").
- B-APP (Lens C 0.3 + FILL-12): online k-means, k = true kind count,
  sigma_f-unit scaling, first-k deterministic init, tick-order
  assignment, per-(cluster, channel) running mean delta accumulated
  AFTER prediction (previsible), residual scored by the carried
  confirm form; the ObjectWorld HATCH both-ticks fix is sound. CAVEAT
  (B-6 below): it clusters and scores on truth.jsonl GENERATIVE values
  rather than the noisy attended stream the learner sees --
  baseline-favoring (conservative against the learner), but not stated
  in FILL-12.
- B-PERS: carried persistence machinery, unchanged file.

--------------------------------------------------------------------------
## 4. KPI spot-verification (recomputed from runs/int1-gridcreatures-
##    t800-s1 artifacts)
--------------------------------------------------------------------------

- K11 (lineage, B4): this auditor reimplemented the holder audit
  independently from ontology.json + hierarchy_truth.json and
  REPRODUCED the report exactly: 15 multi-holder lineage-channels
  audited, 7 UNLAWFUL (e.g. root 141 with 8-9 sibling non-override
  holders of "size"/"elong"/"texture"/"limbs"; root 41 with 2). The
  K11 FAIL is real and confirmed from artifacts -- see B-1.
  Implementation narrowings vs B4: audits feature_edges only, treats
  any descendant holder as a lawful override (no journaled-override
  provenance check), final dump only; clause (ii) honestly
  NOT-EXERCISED (no invariant-probe events in non-debug builds).
- K6 (misroute detector, A5): population and classification recomputed
  from bundle primitives with this auditor's own classifier written
  from the A5 text: L-KIND 187 and MISROUTE 7 match the report
  exactly; L-KIND rate 0.736 vs reported 0.730 -- the 2-commit gap is
  a population leak (first-glimpse commits of already-familiar
  individuals enter the denominator as OTHER, outside A5's stated
  population; conservative direction, negligible here). Clause (iv)
  approximates A5(d): global fresh_child_born counts (min-capped)
  stand in for the per-individual resolution fraction and the
  individual-pure-own-node arm is omitted -- see B-3.
- K25 (transfer, C6): clause (i) recomputed -- 261 transfer cases, 60
  paired at n=1 on moving channels, 2 learner-wins vs 2 bflat-wins =
  4 untied pairs, matching the reported UNDERPOWERED verdict. Clause
  (ii) B-APP/B-PERS pairing and (v)/(vi) match the charter form.
  DEVIATIONS: clause (iv) does NOT implement C6(iv) -- see B-2; clause
  (iii) caps n at 5 where the charter says "at no n" (unledgered
  constant) -- see B-3.

--------------------------------------------------------------------------
## 5. Ledger hygiene
--------------------------------------------------------------------------

- FORMAT: every FILL/MOD/INT-* entry carries MOTIVATION / WHY IT
  SHOULD WORK / HOW IT WORKS / STATUS per the mission format. Complete.
- NUMBERING COLLISION (must repair, B-4): the ledger contains TWO
  entries each named FILL-10, FILL-11, and FILL-12 -- the
  sidecars/abstraction-core series (gym ground-truth conventions;
  record-tier channel keys; hoist founding details) and the
  KPI-implementer series (derived-clock arithmetic; analysis-side
  ground-truth conventions; B-APP determinism). The integrator noted
  the collision and self-numbered INT-*, but the six colliding entries
  themselves are still ambiguous cross-reference targets (code
  comments cite bare "FILL-10"/"FILL-12" in sidecars.py, kpi.py,
  merge.py). Repair: renumber the KPI series (e.g. KPI-FILL-1..3 or
  FILL-25..27) and update citations.
- STATUS STALENESS (B-5): FILL-1..9 still read STATUS: proposed though
  all are implemented and load-bearing in the audited build (FILL-2
  routing, FILL-4 band-share etc. verified above).
- CLASSIFICATION (B-7): INT-FILL-3's birth-fire arbitration selects
  the winner by LARGEST ACCRUED COMPONENT WEALTH, where SMD 4.1
  specifies a one-shot re-arbitration over the full retained record
  (incumbent frozen, rivals at ledger masses, the shadow). The
  realization is disclosed inside the entry, but it modifies the
  described algorithm rather than filling an open register item --
  should be reclassified MOD (author attention) or argued equivalent.
- UNLEDGERED DRIFT FOUND: the K25(iv) form (B-2), the K25 n-cap and
  K6(iv) approximations (B-3), and the B-APP truth-stream input (B-6).
  No unledgered drift found in the monitor family, executors, gyms, or
  baselines themselves.

--------------------------------------------------------------------------
## Findings (ranked)
--------------------------------------------------------------------------

B-1 [BLOCKING, REMEDIATE] K11 exactly-once violation is real and
  unresolved: 7 unlawful multi-holder lineage-channel states on
  int1-gridcreatures-t800-s1, independently recomputed from artifacts
  (integration log NOT-FIXED list; suspected FILL-22 inactive-holder
  read-through interacting with child-side founding). This is
  unledgered BEHAVIORAL drift from the AMD exactly-once discipline
  (mission rule 4: algorithms as described or intentionally modified),
  and K11 is charter-absolute. Root-cause and fix (or ledger as an
  intentional, argued modification) before waves.

B-2 [MAJOR, REMEDIATE] K25(iv) does not implement C6(iv): the
  implementation compares ALL post-first-tick predictions of transfer
  cases (not n=1), against ALL non-case objects (not veteran SAME-KIND
  at the SAME run phase), with a bare g_l < g_t comparison (charter:
  "significantly smaller"); contains dead code (lr/first). A Tier-1
  HEADLINE KPI clause whose verdicts do not follow the charter
  (mission rule 2). Fix the population, restriction, and test.

B-3 [MINOR, REMEDIATE] Charter-fidelity gaps in KPI clauses: K25(iii)
  caps n at 5 ("at no n"; unledgered constant); K6(iv) substitutes
  global fresh-child counts for A5(d)'s per-individual resolution
  fraction and omits the individual-pure-own-node arm; K6 population
  admits already-familiar individuals as OTHER (2/256 here). Fix or
  ledger each as an analysis-side FILLING.

B-4 [MINOR, REMEDIATE] Ledger numbering collision: duplicate FILL-10,
  FILL-11, FILL-12 entries across two implementer series; bare-number
  citations in code are ambiguous. Renumber one series and update
  citations.

B-5 [MINOR, LEDGER] STATUS hygiene: FILL-1..9 remain "proposed" though
  implemented; update to implemented (and later validated-in-wave-X).

B-6 [MINOR, LEDGER] B-APP consumes generative truth values rather than
  the attended noisy stream (baseline-favoring, conservative); declare
  in the FILL-12 (KPI series) entry.

B-7 [MINOR, LEDGER] INT-FILL-3's component-wealth fire arbitration
  deviates from SMD 4.1's record re-arbitration; reclassify as MOD or
  record the equivalence argument.

GATE: FAIL on B-1 (with B-2 required before any wave whose verdict
reads K25). Everything else in this auditor's scope conforms or is
ledgered. Re-audit scope after remediation: K11 recompute on a fresh
battery, K25(iv) code review, ledger renumbering check.
