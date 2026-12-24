# Approach-Family Registry

Grouped by mathematical idea. Status: ACTIVE | BLOCKED | SUPERSEDED | SUCCEEDED.
Every variant tried gets an entry with run evidence. Blocked routes are only
reopened for a materially new mechanism, invariant, or construction.

## F0. Baseline: spec-faithful generative-novelty argmax
- Mechanism: symmetric LLR scoring vs Feature-node base rates; Good-Turing
  reserved mass; fold-in births; per-instance e-process monitors; (C,K)-keyed
  transforms with six-rung fallback; smallest-structure-first acquisition.
- Status: CAMPAIGN CLOSED (round 9, 2026-08-02) -- final verdict MIXED,
  recorded in final-report.md (executive summary = its Section 7).
  Proven reading-independently on the compliant build: individual-level
  concept spine (no collapse/explosion, creation falls), acquisition by
  reserved-mass comparison incl. clean re-encounter recall, prediction
  beats channel-matched persistence at 20k, zero tuned thresholds.
  Failed as written: kind-level recovery on all 4 compliant GC seeds
  (merge deficit; anatomy in round 9: F13 behavioral age-wall + F14
  feature-side young-duplicate refusals), context tier on the
  directive-6 criterion, consolidation family (transforms/contexts/
  timeline/resampling concepts -> quadratic wall cost), ruling-#13
  certification structurally unreachable (not refuted). Further runs
  BLOCKED on author rulings D1-D5 (author-decision-sheet.md) and the
  F1-F14 follow-up items; untested cells: strict GC 50k, post-fix OW.
- Evidence (round 1, 2026-07-31; audits/ dir):
  - GridCreatures (valid, complete 20k/50k runs): concept spine mostly healthy
    (23-31 concepts for 7 kinds, falling creation rate, prediction 0.978, speed
    channel beats persistence 0.897 vs 0.573, 50-60 ticks/sec). FAILS: kind ARI
    0.175-0.319 loses to appearance k-means 0.581-0.592 and WORSENS with length
    (fragmentation without consolidation); context lock (1 effective context
    for 4 situation types, context ARI 0.000).
  - ObjectWorld: ALL runs truncated at ~3.1-3.8k of 20k-50k ticks (O(N^2)
    ledger-Z bug + concept explosion 1280-1346 concepts for ~230-280
    individuals, 82% redundant churn driven by the eta merge bug). All OW
    mission questions UNANSWERED, not failed, until bugs fixed and reruns done.
- Implementation bugs found (round 1, being fixed in round 2):
  BUG-1 eta merge bug: one global Hysteresis instead of spec 8.3 per-pair
    Lambda/eta; disabled the merge backstop; drove the p_new 0.56->0.99
    explosion feedback loop. learner.py:112.
  BUG-2 O(N^2) matching: AttendanceLedger._Z recomputed per candidate
    (graph.py:194-200); spec 6.1 says incrementally maintained.
  BUG-3 presence counts never decay (spec 8.2/R1 violated; only NG decayed).
  BUG-4 analysis.py verdicts: truncation-blind window grid (false EXPLOSION:OK),
    COLLAPSE verdict actually detects fragmentation, no coverage checks.
  BUG-5 harness: nondeterministic summation order (unpinned hash seed) in OW;
    scrambled run-matrix labels; no ontology dump on truncation; orphan dirs.
- Test-design ruling (validity auditor, OD-1): fair explosion denominator =
  distinct individuals attended (primary) + true kinds as abstraction-target
  reference; rate clause over last NONEMPTY windows, gated on full coverage.

### Round-2 evidence (2026-08-01; audits/round2-audit-*.md)
- All 5 round-1 bugs verified fixed in-artifact: merges 2371-2740/OW run (57%
  of births absorbed), p_new off the ceiling (0.09-0.55), OW completes 20k,
  honest coverage-gated verdicts.
- GC sub-verdict MIXED: all four mission failure modes PASS (20-23 concepts,
  creation falling, prediction 0.91-0.94, flat throughput through 50k); speed
  beats persistence every seed; BUT kind ARI 0.165-0.382 loses to k-means
  0.558-0.588 every seed (A-3) and context lock unchanged (A-2, margin now
  growing ~+70 nats/10k ticks).
- OW sub-verdict FAILURE post-bugfix: explosion confirmed (concepts EXCEED
  distinct individuals, ratio 1.14-1.45; creation RISING; ~2.96-3.38 novelty
  wins per individual, drift kinds dominate churn); unusability (candidates
  70 -> ~1950, throughput -> ~2.9 t/s); PLUS context-tier EXPLOSION (139-144
  contexts / 6 situation types) -- A-2 is TWO-FACED (lock in GC, churn in OW).
- Planted stresses: spinner late-novelty PASSES all seeds (novelty channel
  alive after prior decay); mimic behavior-only bifurcation NOT EXERCISED --
  confusion now present (17-26% shared tokens) yet ZERO mimic bifurcations
  (A-4 starvation confirmed at full scale).
- NEW round-2 items:
  BUG-6 (class-b stage-out with first-order effect): per-context concept-tier
    PRIOR LOCALIZATION (spec 8.2 mechanism (i) / E4) never built -- matching
    prices all candidates with GLOBAL (p_new, Z); p_new saturates ~0.5 vs ~1%
    true novelty, floors incumbent priors, sustains the OW churn treadmill.
    Spec is internally tense (3.1 writes global Z; 8.2(i)/E4 promise
    localization) -- AUTHOR-FACING spec tension.
  BUG-7 (gym validity): OW attention emits fully-occluded ZERO-FEATURE tokens;
    26% of probed redundant spawns were evidence-free views the argmax must
    hand to novelty. Fix at gym/attention level.
  BUG-8: 15.8% of OW merges are cross-kind (fresh 1-record spawns pooled into
    wrong-kind neighbors; purity impact mild).
  BUG-9 (analysis IC-32): aggregate baseline clause compares mismatched
    channel mixes; per-channel rows are the fair test.
- A-5 downgraded to DORMANT/WATCH. A-1 churn is CONDITIONAL on BUG-6 until
  localization is built and OW re-measured (round 3).

### Round-3 evidence (2026-08-01; audits/round3-audit-*.md)
- BUG-6 localization VERIFIED: OW churn treadmill dead (novelty wins/individual
  3.0 -> 0.58-0.60; redundant spawns 66-70% -> 3%; creation flat; p_new off the
  ceiling; EXPLOSION verdict OK; concepts/individuals 0.56). A-1 CLOSED.
- F1-A VERIFIED where uncontaminated: day/night context born by bifurcation
  within ~300 ticks in ALL GC seeds; shared-evidence cancellation confirmed
  (incumbent wall 27-42 nats absent from W; fires at W 8.6-10.2 vs 6.91
  boundary); round-2 GC lock broken every seed. Seed s3 (uncontaminated by
  BUG-11) MEETS the cure criteria; s1/s2 late-run context churn traced to
  BUG-11 phantom commits (11.4%/3.6%) -- bug-driven, NOT architectural.
- Kind ARI beats appearance k-means for the FIRST time: GC s1 0.620 vs 0.592,
  s4-50k 0.653 vs 0.581 (rising within-run); channel-matched prediction beats
  persistence in ALL SIX runs; OW bold share 12% -> 75-81% at 0.97 success.
- OW context tier WORSENED (392-397 contexts / 6 types): detector births with
  NO context-merge backstop; conditional on BUG-11/12; backstop (IC-F1-20(v))
  promoted to REQUIRED.
- GC s4 50k is the first single artifact consistent with the full mission
  criterion; claim does not yet survive the seed matrix.
- NEW BUGS: BUG-11 cross-tier alias resolution (concept alias table applied to
  context ids; phantom/wrong-context commits; drives GC late churn). BUG-12
  concept merges/bifurcations never re-key context-tier member ladders /
  pooled relations / (C,K) transform keys (erodes oldest contexts, feeds
  detector false evidence). BUG-10 (candidate, confirmed silent): concept-tier
  journal rollback a no-op in all rounds. Hygiene: r3-ow-20k-s2 completed but
  never analyzed. Analysis: UNUSABILITY clause ignores context-tier fires;
  light-channel criterion nearly unwinnable as built (transition ticks need
  separate scoring).
- ROUND-2 AUDIT CORRECTION: the "-log Z_mix grows with ontology mass" monitor
  tax does NOT exist in code (normalized challenger masses; z_mix = 3 - p_new
  ~ 1 nat/event, all rounds). A-4 starvation re-attributed to CHAIN LENGTH
  (GC chains median 2 commits under ~0.4 tracking continuity). OW monitors now
  engage (160-165 fires/run, first rollup/splits). Raw-vs-normalized mixture
  masses = genuine open spec reading (AUTHOR-FACING).
- NEW DEFECT (conditional, author-facing): ABSORPTION COMPLEX -- localized
  priors are rich-get-richer in a~_{C,X}; broad-edge attractor concepts absorb
  starved views (wrong-kind commits to ~29% late; purity 0.974 -> 0.849);
  contaminated stores flip merge Lambda into cross-kind big-store merges.
  Rests on the localized-prior FORM (spec names localization, writes no
  per-structure formula). Re-measure after BUG-11/12.
- NEW (author-facing): LOCALIZATION HORIZON -- per-context masses decay on the
  shared global attendance clock; a context inactive ~100 events loses all
  local mass; cross-tenure in-context recall unprotected.

### Round-4 (truncated) + protocol change (2026-08-01)
- Author directives adopted (see mission-brief.md AUTHOR DIRECTIVES): small runs
  first; blocking adversarial tex-consistency gate before launches; fidelity
  failures (episodic timeline, ruling-#11 relationships) must be remediated and
  prior experiments re-run. Round-4's run/audit phases were cancelled as
  invalidated; its fix phase landed and verified:
- BUG-10/11/12 FIXED and proven (bitwise-exact journal rollback; zero phantom
  commits; zero stale keys). Context-merge backstop works in OW (live contexts
  -57% at 3k) but OVER-MERGES in GC: bifurcation-born night context absorbed at
  its first deferred test (inheritance-dominated store; systematic re-lock
  across seeds) -- principled fix in round 5 (post-birth fresh evidence /
  certificate-respecting Lambda).
- NEW BUG-13 (found in verification): monitors.rearbitrate scored incumbent AND
  rivals STRUCTURELESS (committed_view dict treated as Concept) in every round
  -- re-arbitration verdicts were prior-vs-shadow contests (explains the
  99%-bifurcate mix). Fix in round 5.
- MULE GYM built + calibrated (proposals/gym-mule.md): per-tick-ambiguous curl
  channel, chains median 140 / p90 708 commits, appearance k-means 0.500 on the
  hidden split -- the ruling-#13 certification instrument.
- Round 5 = fidelity remediation round: R1 ruling-#11 RelationshipNodes
  (membership derived, NG on relationship, Beta on aggregation), R2 episodic
  timeline (ordered, successor stats derived, lossy-reconstruction probe),
  BUG-13 + re-lock fixes, then GATE -> SMALL RUNS -> full matrix -> audits.
  All prior run conclusions are provisional until re-derived on this build.
- GATE pass 1 (2026-08-01): FAIL on R5-G-1 -- attendance-ledger DOUBLE
  ACCOUNTING at every birth since round 1 (acquisition/monitors/merge called
  on_created/on_first_binding AND the learner repeated them; N1~ +2 per birth
  with one unremovable unit, founding n~ +2; p_new -- the ruling-#12 reserved
  mass -- inflated at both tiers in proportion to birth rate). REMEDIATED
  same day (R5-GR-1..4): learner.py is now the SOLE ledger-call owner (LC-4
  as written; rearbitrate/rearbitrate_context sites moved learner-side),
  birth = one atomic on_created + founding on_first_binding pair (E4), and
  the dead escape_locus tier-3/4 rungs aligned (R5-G-2). Probe: 0/10 double
  counts (was 10/10). Small-run matrix re-run clean on the fixed build
  (r5d-*): OW churn indicators improve (concepts 146 -> 115, eff contexts
  36 -> 15, monitor fires 38 -> 4, creation now falling), GC same family,
  seed-dependent context count. EVERY p_new-derived number from rounds 1-5c
  is biased evidence; re-derive from r5d-or-later runs. GATE PASS 2
  (2026-08-01, audits/tex-gate-round5-pass2.md): PASS -- R5-G-1/2 verified
  fixed by probe; all primitives re-verified on the landed build; two new
  minors recorded (R5-G2P-1/2, both waiver-class); launch cleared on the
  build at src/ mtimes 13:02-13:29; any later src/ change re-opens the gate.

### Round-5 evidence (2026-08-01; the fidelity-remediated build)
- Remediations LANDED and gate-verified: ruling-#11 RelationshipNodes (NG on
  relationship, Beta on aggregation, derived membership), episodic timeline
  (ordered, successor stats derived, lossy-reconstruction probe), BUG-13 fix
  (re-arbitration now scores real structure), GC first-commit re-lock fix.
- TEX GATE: PASS on pass 2 (audits/tex-gate-round5-pass2.md) with 12 recorded
  waiver candidates (see author-decision-sheet.md D4).
- SMALL-RUN GATE: plumbing 100% clean (zero phantoms/stale keys/NaN; byte-
  identical determinism x3 gyms; timeline+relationship dumps well-formed).
  BLOCKED the large matrix on two behavioral items, both author-facing:
  (1) mule kind not pooled -- re-encounters after absence win novelty
  (re-encounter recall / localization horizon, decision D3) and record-based
  Lambda cannot re-pool (per-individual lattice); ruling-#13 certification
  premise unavailable until ruled. (2) GC seed-1 day/night blob -- the
  R5-A-13 store-Lambda residual (decision D1) + q_r clock starvation
  (decision D2); seed 2 survives but night context starves (soft re-lock).
- STATUS: iteration paused AWAITING AUTHOR RULINGS D1-D4 in
  author-decision-sheet.md. No further large runs until ruled (they would
  need re-running after any ruling).

### Round-6 evidence (2026-08-02; the theory-as-written headline round)
Audits: audits/round6-audit-{metrics,mechanism}.md. As-written config verified
in all 10 headline runs (zero invented-mechanism events). Per-mechanism:
- PREDICTION: PROVEN as mechanism (beats channel-matched persistence in every
  comparable run, all seeds; bold L1 share 0.93-1.00).
- MATCHING: CONDITIONAL -- proven in persistent-individual worlds (GC 9-13
  concepts / 7 kinds, 4 seeds, no collapse/explosion); resampling world (OW)
  cost-unusable as written (linear scan, candidates 41->422+; all OW runs
  truncated at 3h; TF-3/A-6).
- ACQUISITION: CONDITIONAL -- reserved-mass comparison works (creation falls
  every complete run; mule re-encounter novelty only 4.5%); context tier
  shows BOTH failure faces (GC accelerating blob accumulation 33-44 ctx / 4
  labels, births never fall; OW SERIAL BLOB MONOPOLY 1-3 ctx / 6 labels,
  predecessors abandoned -- NOT explosion; re-scoped).
- CONTEXT TIER AS WRITTEN: DISPROVEN on the directive-6 criterion, with the
  measured cost: night speed prediction 0.58-0.69 vs day 0.86-0.90 (loss
  0.17-0.31, stable to 50k); burrower at/below persistence floor; phase-flat
  control unaffected. Mechanism proven: blob contexts straddle phases so
  (C,K) transforms pool bimodal deltas; 82-87% of night failures cluster on a
  learnable-but-unlearned night mode.
- RULING #13: NOT CERTIFIED, NOT REFUTED -- structurally unreachable as
  written: (a) pooled-kind premise never forms (per-individual concepts,
  0/8 pooled, both MI seeds); (b) monitor supply dedup-frozen (3-7 events
  per chain regardless of length; one +7.8-nat intra-tick transient shows
  the machinery is sharp, the SUPPLY is starved); (c) BUG-14.
- D3 FRAMING REVISED (T-5, instrumented replay, decision-identical): the
  round-5 "prior starvation / localization horizon" explanation of mule
  re-encounter churn is NOT supported -- incumbent priors were healthy
  (-2.6..-4.0 nats). Real drivers: spec 4.3 COUNT-LADDER charge on pooled
  concepts (a +-6-nat swing term), per-tick ambiguity, joint-binding track
  loss, and a transient p_new|X ratchet; 4/5 newborns near-spawn-merged the
  SAME tick (assignment churn, not discovery). At 20k the catastrophic churn
  does NOT reproduce; stable residue = 3.08 duplicate concepts/individual
  that nothing consolidates.
- NEW BUGS: BUG-14 (substantive): identity monitors never receive
  behavioral/transform evidence (spec 6.1 R4(b)/6.3/6.4/7.3(b) and ruling
  #13's own evidence definition violated; recorded round 4 as audit material,
  never fixed, missed by both gates) -- invalidates the "zero confounds"
  starvation certificate; fix + mule reruns required before any monitor
  conclusion. BUG-15 (logging): confusion/rollup-route MergeEvents ship
  zeroed lam/theta_m/eta. BUG-16 (probe infra): replay monkey-patches must
  export PYTHONHASHSEED=0 in the parent env. AN-1: UNUSABILITY verdict blind
  to transform-registry/wall cost (mule 39,704 transforms, solo-verified
  throughput 32.7->9.3 t/s by 8k, clause read OK).
- NEW LEDGER ITEM A-7 (transform-tier consolidation gap, T-1/TF-4): spec 5.1
  births a rival transform per failed channel resolution; nothing merges or
  retires them (~2/tick forever; GC rising 296->671/1k). The transform-tier
  sibling of the context tier's missing-merge open item.
- A-4 RE-SCOPED: "dedup-frozen supply + BUG-14 missing behavior feed";
  re-test after BUG-14 fix.
- TF-7: GC s4 wall-cost anomaly UNRESOLVED (confounded by box contention);
  clean-box rerun required before any structural claim.
- Kind-baseline claim seed-fragile as written (beats k-means 3/4 GC seeds).
- Full-mission single-run claim rests on GC s4 alone; does not survive the
  seed matrix (each seed fails a different clause).

### Round-7 evidence (2026-08-02; BUG-14 fix + compliant-build reruns)
Audit: audits/round7-audit.md. Gate PASS with R7-G-1..4 waivers.
- BUG-14 fix REAL: behavioral evidence now feeds identity monitors (census
  behavior 22.8k-44.6k vs round-6 feature-only; supply GROWS with chain
  length, corr 0.709; monitors accrue beyond birth tick 249/265 and 632/666
  vs round-6 ZERO). The full fire -> re-arbitrate -> bifurcate -> merge chain
  executed end-to-end for the FIRST time (MI: 56 fires, 12 bifurcations).
  A-4 dedup-freeze face GONE -- conditional on R7-G-1 (below).
- MULE ABSENCE: re-encounter novelty churn CURED post-fix (0/155 vs 7/155);
  duplicates now low-mass residue (glider top-share 0.883 vs 0.380). T-5
  defused in-world (not refuted; matching formula unchanged). New face:
  bifurcation can strand zero-commit live concepts nothing retires.
- RULING #13: STILL NOT CERTIFIED, NOT REFUTED. Blockers sharpened:
  premise/signal disjunction (mule pools without a separable signal; MI has
  the signal but individuates from tick 1); T-6 (below); R7-G-1; plus a
  monitor-honesty note: fires exceed the alpha budget ~200x on correctly
  bound chains -- fires measure MODEL MISFIT, not identity error; the
  retain/reassign verdicts do the disposal work (spec 6.2 scopes the
  guarantee to an adequate null).
- TF-7 RESOLVED: ARCHITECTURAL, family-level -- on a verified-idle box GC
  50k decayed 189 -> 14.2 t/s (13.3x) with FLAT matching candidates; wall
  cost correlates 0.85-0.90 with every cumulative unconsolidated mass
  (transforms, relationship ledger, timeline, contexts). The
  missing-consolidation family (A-7 transforms + context blobs + timeline)
  is the driver; finer attribution needs per-phase timing.
- R7-A-1 (MAJOR EVIDENCE-STATUS FINDING): every round-6 "PROVEN" verdict was
  measured on the non-spec-compliant (BUG-14) build. The first compliant GC
  50k run -- the only formally clean round-6 seed -- FAILS four verdicts
  (FRAGMENTATION 16/7 inv-purity 0.406; PREDICTION below persistence on
  light+speed, 0.982 -> 0.907; UNUSABILITY fires not falling; BASELINE ARI
  0.226 vs 0.581). The spec-6 machinery, once actually fed per spec, is in
  tension with concept-spine stability in persistent-individual worlds
  (mule speed regression = same churn signature). Round-6 GC/OW headline
  rows SUPERSEDED pending the compliant seed matrix (round 8).
- NEW T-6: bifurcate-then-reabsorb churn -- 6.3 re-arbitration certifies a
  split on record evidence the 8.3 merge test then cannot see (newborns hold
  zero folded records; Lambda over empty set = 0); 9/12 MI bifurcation
  children reabsorbed. Whether a TRUE sub-kind child would survive the merge
  sweep is untested.
- NEW BLOCKING AUTHOR DECISION R7-G-1 (-> decision sheet D5): spec 6.1
  R4(b)'s dedup sentence has two grammatical readings; ~98% of all monitor
  supply flows through the implemented per-bucket reading; the strict
  reading restores round-6 starvation. Everything monitor-related is
  conditional on it. Round 8 runs BOTH readings for a data-informed ruling.

### Round-8 evidence (2026-08-02; the D5 two-arm comparison + compliant GC seed matrix)
Audit: audits/round8-audit.md. Gate PASS on both arms (tex-gate-round8.md;
both readings of spec 6.1 R4(b) certified faithful). Arms: GC s1-s3 20k
per-bucket; GC s1 strict (the controlled pair); MI s1 strict; mule s1
strict; the round-7 mule/MI runs are the per-bucket arm for those gyms
and r7-gc-50k-s4-solo the 50k per-bucket row. All numbers audit-re-derived
from artifacts (tmp_r8_audit_verify.py, tmp_r8_audit_diffdecisions.py).
- D5 DECISION-IDENTITY (headline): on GC s1 the two readings are
  DECISION-IDENTICAL -- all 16,105 structural decision events and all
  119,918 match/context commitments equal between arms (only ~5e-3-nat
  match-score jitter via the licensed W_end/rollup channels; no argmax
  flip). D5 bites ONLY in long-encounter regimes: MI 4 vs 56 fires
  (supply 711 hard-capped at 13/monitor, flat vs chain length, vs
  22,802 growing to max 974); mule 13 vs 36 fires, 4 vs 12
  bifurcations. Strict MI reproduces the round-6 spine EXACTLY (novelty
  ticks, per-concept commit multisets). D5's encounter-boundary
  confound CONFIRMED by data; the audit reads the real open item as
  the ENCOUNTER BOUNDARY (D5 option (c)).
- R7-A-1 CLOSED AS SEED-GENERAL AND READING-INDEPENDENT: the
  structural face (kind-ARI collapse + inverse-purity erosion)
  reproduces on ALL 4 compliant GC seeds -- ARI r6 -> r8:
  0.680->0.190 (s1), 0.582->0.363 (s2), 0.511->0.258 (s3),
  0.684->0.226 (s4/50k) vs flat k-means 0.558-0.592. The s1 strict
  arm fails IDENTICALLY (decision-identity), so the destabilization
  belongs to the BUG-14-FIXED BUILD, not the per-bucket reading; the
  D5 ruling cannot cure it. Prediction face is s4/50k-specific
  (s1 speed floor-grazing 0.579 vs 0.573; s3 moving-tick success
  halved 0.704 -> 0.398; s2 undamaged, best GC pred this seed has had).
- MECHANISM SHARPENED: the verified common driver is a MERGE DEFICIT,
  not monitor-fire churn -- fires do not lead metric declines on any
  20k seed (lead corr ~0; s1 has FEWER fires than r6 with windowed
  purity RISING); merges collapse per seed (35->22, 40->33, 43->16)
  against near-flat novelty. r6's cleanup was dominated by 0.0-lambda
  confusion/rollup merges (26/35, 34/40, 35/43) the compliant build
  refuses (r8: zero 0.0-lambda merges; first r6-vs-r8 divergence on s1
  is a refused near-spawn merge at t71, long before any fire). Booked
  T-7 (candidate): behavioral outcomes in the 8.3 evidence space act
  anti-pooling on young same-kind duplicates. Direct proof needs
  refused-merge logging (round 9, logging only -- merge refusals are
  not currently evented).
- MULE STRICT (r8-mule-20k-s1-strict; recorded R8-AUD-1): re-encounter
  novelty tick list IDENTICAL to per-bucket (recall is
  reading-independent); spine slightly cleaner (10 eff / 12
  individuals, ARI 0.426 vs 0.333); BUT speed emission DIES after Q1
  (3,507 emissions in ticks 1-5000, ZERO after; pb emitted 18,746
  across the run) -- the strict "PREDICTION OK" is an artifact (AN-3).
  Neither reading yields a healthy mule speed channel: pb =
  emitted-but-losing (0.916 vs 0.943), strict = not-emitted-at-all.
- NEW ANALYSIS DEFECTS (no new learner-code bugs): AN-2 -- UNUSABILITY
  fire clause has no minimum-mass guard (MI strict FAILS on 4 total
  fires where r6 passed the identical spine with 0). AN-3 -- PREDICTION
  verdict blind to emission coverage. Fix both before quoting final
  verdict tables.
- FINAL HEADLINE TABLE (audit sec 3, mirrored in final-report-draft.md
  2.5): D5 selects ONLY the monitor tier's character in long-encounter
  regimes (live-but-churning vs quiet-but-inert); individual-level
  spine, acquisition, context tier, prediction-at-20k, OW cost, and
  the ruling-#13 blockers are all measured reading-independent.
  Materially untested cell: strict GC 50k (the s4 prediction-collapse
  test). Round-6 GC/OW row supersession CONFIRMED.

### Round-9 evidence (2026-08-02; T-7 verdict, instrument fixes, campaign close)
Audit: audits/round9-audit.md. Logging/analysis-only round (zero learner
decision changes, byte-identity proven at 800-tick twin AND full 20k
scale on all three instrumented runs: r9-gc-20k-s1,
gridcreatures-s3-t20000-20260802-203632, mule-s1-t20000-20260802-203657).
- T-7 VERDICT: PARTIAL -- the round-8 entry ("behavioral outcomes act
  anti-pooling on YOUNG same-kind duplicates") is REWORDED as follows.
  Confirmed: behavioral evidence in the 8.3 space is near-universally
  anti-pooling in SIGN on GC (96.5%/96.7% of same-kind refused tests,
  s1/s3; only 40.9% on mule); it singly caused the s1
  divergence-initiating refusal (t71 CONFUSION-route fuzzit pair (5,1):
  transform +43.8..+44.4 nats sole deciding term, feature PRO-merge
  -7.99..-2.83; r6 merged it); at established age it is a PERMANENT
  wall (mule (6,12): transform +160..+162 vs feature -70.6 from age
  ~1300). Refuted/re-scoped: NOT the newborn-age mechanism (first
  refusals feature-decided on 42-43/43 GC pairs, 20/20 s3 near-spawn;
  transform-deciding absent below age 32 s1 / 1024 s3 / 512 mule);
  NOT the s3 trigger (streams identical through decision-event 2,798;
  first divergence t468 is a MATCHING commit flip); minority decider
  overall (12.8%/8.7%/2.9% of same-kind refusals). The deficit's bulk
  is FEATURE-side refusal of genuinely similar young duplicates --
  a matching/acquisition-side phenomenon. Report items: F13
  (age-monotone behavioral wall) + F14 (feature-side young-duplicate
  refusals + matching divergence channel), final-report.md sec 4.
- Instrument fixes LANDED and audit-verified: AN-2 (statistical
  UNUSABILITY fire clause, R9-AN2-1) and AN-3 (emission-coverage-aware
  PREDICTION, R9-AN3-1); round-8 strict dirs re-analyzed (R9-REAN-1):
  MI-strict UNUSAB FAIL->OK (artifact retired); mule-strict PRED
  OK->FAIL (speed AND hx DIED); MI-strict PRED OK but hy DIED (quote
  as 2 wins / 1 dead); mule-strict UNUSAB OK->FAIL (detector flat).
  Mule emission death is arm-independent (pb hx dead too; shape/size
  die both arms, verdict-neutral).
- NEW minor analysis defect AN-2b (OPEN): the AN-2 power guard is
  ineffective at the margin -- the clause can FAIL on 5-6 total fires
  where no reachable outcome could pass; correct guard requires
  P(X <= 1) < 0.05 (n >= 7 at equal exposures). No quoted verdict
  rests on it alone (r9 GC s1's 5-fire monitor sub-clause is forced
  independently by its detector clause at n = 944).
- COMPARABILITY CAVEAT: UNUSABILITY/PREDICTION rows are NOT comparable
  across clause versions; four dirs still carry old-clause reports
  (r8-gridcreatures-s2-per-bucket, r8-strict-gc-20k-s1, r7-mi-20k-s1,
  r7-gc-50k-s4-solo) -- marked [old-clause] wherever quoted.
- Round-8 audit correction (cosmetic): the s1 t71 first-divergence
  event is CONFUSION-route, not near-spawn.
- No learner-code bugs found; T-7 instrument site coverage complete
  for the concept tier; lam_families summed to Lambda on all 32,656
  non-deferred events.
- CAMPAIGN CLOSED: final-report.md is the author-facing deliverable
  (final-report-draft.md kept as history). F0 status line updated
  above; iteration blocked on author rulings D1-D5 / F1-F14.

## Architectural-defect ledger (design-level; no tuned counterweights allowed)

- A-2 CONTEXT ACQUISITION: GC lock face CURED by F1-A (round 3, verified);
  GC late-run churn = BUG-11, not architecture. OW explosion face OPEN,
  conditional on BUG-11/12 fixes + the REQUIRED context-merge backstop
  (IC-F1-20(v)). Original round-1 finding, for history:
  Driving quantity identified: incumbent context score grows O(m^2 x
  relation-types) per snapshot via the pairwise relation-value sum (+172->+280
  nats measured) while S(nu_K) = log p_new|prev stays -5..-9; situation types
  sharing the spatial signature (day vs night) can never birth a second
  context; context score carries no scene-level discriminating term; context
  monitor cannot cure it (re-runs same argmax; per-tenure dedup freezes wealth
  at -0.36 in an endless tenure). Independent design exploration OPEN (F1.x).
- A-1 novelty re-acquisition churn: CLOSED round 3 (cured by spec 8.2(i)
  prior localization + BUG-7 gym fix; novelty wins/individual 3.0 -> 0.58).
- A-3 fragmentation without consolidation: impossibility claim RETIRED round
  3 (same-kind big-store merges pass; kind ARI beats k-means 2/4 GC runs).
  Re-scoped: absorption-gated kind recovery, seed-fragile. Watch: gc-s4
  terminal window-ARI dip; s3 cross-kind big-store merges from contaminated
  stores.
- A-5 merge-boundary procyclicality: theta_m = log(1/p_new) -> 0 exactly when
  p_new -> 1 (brake weakest during spawn bursts; spec 8.3 gap 1 declared
  unanalyzed). Status: OPEN EMPIRICAL QUESTION after BUG-1 fix.
- A-6 no kind tier operationalized: individuals correctly never merge; spec
  6.3's "recovered by abstraction/hoisting" not operationalized anywhere; in
  individual-resampling worlds N grows without bound. AUTHOR-FACING: either an
  abstraction-tier mechanism or an explicit scope ruling.
- A-4 monitor evidence starvation + undeclared monitor-side scale honesty:
  every 6.1 evidence event pays -log Z_mix (grows with ontology mass); with
  short chains monitors almost never reach the boundary; rollup/split channel
  unreachable; mimic behavior-only bifurcation UNTESTED (runs died early; also
  gyms present little sub-kind pressure -- a mule-style stress gym is needed).
  Status: RE-TEST AFTER BUGFIX + STRESS GYM.

## Round/variant families

- F1 (context-acquisition mechanisms): 4 independent blind designers +
  adversarial evaluation complete 2026-07-31. Proposals in proposals/f1-*.md,
  evaluation in proposals/f1-evaluation.md.
  - F1-A (WINNER): Sequential prequential-residual comparison -- port the
    concept-tier Section 6 bifurcation machinery to the context tier. Keep the
    4.1 argmax for assignment and zero-overlap birth; refinement-type births
    happen via a frozen-null e-process whose challenger mixture contains a
    prequential shadow context inheriting shared structure, so shared evidence
    cancels pointwise (the +250-nat incumbent wall never enters the birth
    decision); firing -> flip-time re-arbitration; birth = shadow winning THAT
    argmax (ruling #12 comparison preserved). Plus scene-level channels as
    context-scoped ValueEdges so the comparison can see regime variables.
    THREE of four independent designers converged on this family
    (f1-novelty-side > f1-evidence-scope > f1-reference per evaluator).
    Status: ACTIVE -- implementation gated on round-2 bugfix landing +
    re-baseline. Cure criteria: GC 20k x 3 seeds -> 3-6 stable contexts,
    context ARI > 0.5 non-decreasing, light-channel prediction >= persistence,
    detector fires falling over time, no context explosion in OW.
  - F1-B (fallback, ranked 2nd): population-marginal calibration -- novelty
    predictive at each tier = sculpted population marginal over the tier's
    already-explained parts (context-invariant evidence scores exactly 0);
    birth stays in the snapshot argmax. Genuinely different math; simplest
    build; decisive limit: birth must be won within ONE snapshot (fails
    weak-separation and dynamics-only regimes). Its per-term S(K)
    decomposition probe should be adopted regardless.
  - Known open holes inherited: spec 6.1 bucket width undefined (recorded as
    implementation choice, not claimed as ruled); five author-ruling asks
    listed in f1-evaluation.md (scene edges, bifurcation birth route, alpha
    per chain, bucket width, merge backstop).

- F2 (kind/abstraction tier): CLOSED BY AUTHOR SCOPE RULING 2026-08-01 --
  "kind acquisition" is part of ABSTRACTION, not acquisition; in scope for the
  theory, OUT of scope for this experiment. Do not implement; do not relaunch.
  The four blind design proposals (proposals/f2-*.md) are retained as
  theory-side material only; adjudication was stopped before evaluation.
  Notable for the author: all four designers independently converged on kind
  birth as a THIRD VERDICT of the spec-8.3 merge arbitration (full pool vs
  separate vs partial pool = parent with shared structure + overriding
  children). Consequence for verdicts: OW FRAGMENTATION-vs-kinds and
  linear-scan UNUSABILITY are re-scoped to REPORTED PHENOMENA (they measure
  out-of-scope machinery); in-scope explosion checks use the OD-1 individuals
  denominator.

## Blocked-route ledger

- Kind/abstraction tier (any mechanism): OUT OF EXPERIMENT SCOPE by author
  ruling 2026-08-01. Not blocked on merit; blocked on scope. Reopen only if
  the author widens scope.
