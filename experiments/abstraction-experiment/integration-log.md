
## IMPL-5 gym ground truth landed (2026-08-04)

Files: src/sidecars.py (new), src/gyms/threetier.py (new; the W2b
3-level world), src/gyms/threetier_wallhalf.py / threetier_walldouble.py
(new; W4 wall variants), src/harness.py (sidecar wiring + --config
b-flat, W9), proposals/gym-hierarchy.md (design record), ledger FILL-10.

TWIN PROOF (W10 pure logging): on an isolated snapshot of the tree,
gridcreatures 800 ticks seed 1 with the SidecarWriter active vs
no-op'd: events.jsonl, truth.jsonl, ontology.json byte-IDENTICAL
(cmp); sidecar runs additionally produce hierarchy_truth.json,
truth_sidecar.jsonl, regime.jsonl, duplicates.jsonl. (A naive
before/after comparison against the live tree is NOT valid evidence
right now: other implementers are landing graph.py etc. in parallel;
the snapshot twin is the controlled proof.)

Self-tests (both run clean):
  python3 -m src.gyms.threetier  -- determinism; excursion/separation
    bounds; molt lineage; t* ~ 26.9 from 0.318t - 0.5 ln t = 6.91;
    guard case E[d] = +6.125, sd[d] = 3.50, m_B = -4.34 (notes-math
    4.4 re-derived from world constants); founding-grain savings
    shape +1.83 / speed +1.61 > 3.0-nat price; breeze speed shift
    +4.0 sigma_f with control families unmoved.
  python3 -m src.sidecars  -- mule template reproduces the guard pair
    (curl 3.49 noise units, appearance shared); GC fuzzit hue 6.4;
    threetier 10 templates over 3 levels; 900-tick streaming pass:
    all three novelty classes, molt duplicate-respawns, tier2
    recurrences, rotation re-encounters, wall modulation figures.

Harness smokes from the snapshot: threetier 800 (as-written learner),
threetier-wallhalf 450 (wall-0.5x, speed modulation 2.0 sigma),
mule --config b-flat 800 (config_mode recorded "b-flat").
NOTE for IMPL-4: learner.py currently maps any mode != "prototype" to
the as-written path, so "b-flat" runs the carried learner (correct W9
semantics TODAY); once abstraction/pair monitors land, learner.py must
key the disables off mode == "b-flat", and dump_ontology must stop
re-deriving the mode label (it currently reports "as-written").

## INTEGRATOR: tick-loop wiring + small-run debug (2026-08-04)

All five implementer drops wired into one learner tick loop
(architecture.md Section 2). Files touched: src/learner.py (the
integration surface), src/merge.py (apply_adoption / apply_eviction --
declared in interfaces.py Section 19 but missing from the IMPL-2 drop).
Ledger: INT-FILL-1..8, INT-MOD-1.

WIRED (all gated off under --config b-flat):
- PairMonitorPool instantiated with the executor hook (FILL-2 routing):
  consolidation hoist -> merge.apply_hoist(fired_by="monitor") on the
  certificate partition; full merge -> carried apply_merge /
  apply_context_merge, survivor by ledger mass (INT-FILL-6);
  dissolution -> merge.apply_dissolution behind the AMD 5.3 eviction-
  precedence check (hierarchy.dissolution_blocked). SM-14 moves are
  queued during verdicts() and applied after it returns (the pool is
  mid-iteration when the executor runs).
- Cross-scoring feeds (SM-4/SM-6): feature presence/absence + resolved
  transform outcomes at the concept tier, member/relation events at the
  context tier, all through effective structure, deduplicated by the
  pool per FILL-1 encounter (INT-FILL-5). FILL-5/19 reopen-screen
  drift fed from the same differentials.
- AMD 4.4/4.5 attribution split: learner._dispatch_w_over keeps one
  OverrideAccumulator per (child, channel) with a prequential local
  NG and the MOD-2 leave-one-out inherited null; birth founds the
  override by pinned replay, retirement removes it and nominates the
  dissolution monitor. M_i fed the negated increments while inherited;
  eviction evaluated at encounter close (merge.apply_eviction).
- Record route (Stage B): near-spawn and confusion call sites run
  merge.three_way_comparison via PairStateRegistry; part -> apply_hoist,
  adopt -> apply_adoption, pool -> logged pressure executed=False
  (FILL-2); ancestor pairs -> dissolution nomination. Behind the
  INT-FILL-1 familiarity floor.
- P_c placement checks at encounter boundary with fresh-evidence
  reversal licensing (INT-FILL-2); devolve / channel-hoist executors.
- Tenure machinery: TenureBirthMonitor per chain (SM-15) with the
  ShadowContext-realized virtual shadow (INT-FILL-3), fire ->
  re-arbitration incl. BIRTH (ContextBirthByMonitor events);
  TenureRollup fold at tenure close (SM-17); TenureRecord retention at
  R4 grain (INT-FILL-8); FILL-8 tenure runner-up nomination,
  deduplicated per tenure. Bifurcation newborns attach as siblings
  (attach_bifurcation_sibling, AMD DECISION 12) and nominate
  split_children pairs.

INTEGRATION-DISCOVERED DEFECTS (fixed, measured on gridcreatures 300):
1. Tick-2 hoists on singleton records (cold-start price ~ 0):
   INT-FILL-1 familiarity floor. First record hoist now tick 10 with
   two-encounter evidence on both sides.
2. Devolve/re-hoist oscillator, 11-16 flips per (parent, channel):
   two causes -- per-tick P_c cadence degenerated the AMD 7.2 eta
   (INT-FILL-2), and the carried escape ladder re-acquired devolved
   channels at the kind, fighting the devolve executor (INT-MOD-1,
   the AMD 8 exactly-once guard). Churn max 16 -> 3; concept
   population 45 -> 15 at tick 300.
3. IMPL-2 drop had no apply_adoption/apply_eviction (interfaces
   Section 19 declares both; "adopt" verdicts and M_i eviction were
   dead ends). Implemented in merge.py per INT-FILL-4.

KNOWN OPEN OBSERVATIONS for the fidelity gate / waves (not integration
breaks): no certified full merge fires in 300-800 ticks (FILL-21
defers SHARED+OPEN ledgers; duplicate completion K14 is a wave
question); context population grows at individual-grain rosters until
context-tier consolidation accrues; pool monitor population is
bounded by decay retirement (FILL-16) but sits in the low hundreds on
gridcreatures smokes.

## INTEGRATOR: small-run battery results (2026-08-04, runs/int1-*)

Battery: gridcreatures 800 (s1, s2), objectworld 800 (s1, s2), mule
1000 (s1, s2), threetier 1500 (s1, s2); B-FLAT twins on gridcreatures
s1 and threetier s1; determinism twins on the same two. Post-INT-MOD-2
(the threetier tick-1251 ledger crash is fixed; battery re-run from
scratch). battery2.log / battery2-post.log in runs/ are the drivers'
logs.

GATE RESULTS:
- End-to-end completion: 12/12 runs, no crash, zero NaN/Infinity in
  any events.jsonl.
- Determinism: gridcreatures-800-s1 and threetier-1500-s1 twins are
  byte-IDENTICAL on events.jsonl, truth.jsonl, ontology.json.
- B-FLAT twins run the carried learner exactly: zero hierarchy/pair
  events; gridcreatures 800 b-flat reproduces the carried-tree
  population (7 concepts / 14 contexts, 11 novelty wins).
- Hierarchy where warranted: hoists land over same-kind individuals
  (threetier 15/15, mule 12/12 known, gridcreatures 51/79,
  objectworld 3/4 known); cold-start threetier's FIRST hoist is tick
  1003 (>> the 200-tick bar), objectworld 112/500, mule 145/152,
  gridcreatures 10/32 (behind the INT-FILL-1 two-encounter floor).
- Equivalence monitors nominate and accrue on every as-written run
  (nominations 54-941; consolidation fires 1-267; challenge deaths
  and certified channels present on the richer worlds).
- No verdict storms: per-(parent, channel) devolve churn max 7 over
  800 ticks (was 16 per 300 pre-fix); monitor population bounded by
  decay retirement.
- Analysis + KPI render with real numbers on all four worlds
  (report.md + kpi-report.md in the four s1 run dirs; one kpi.py
  defect found and fixed at integration: B-APP assumed every truth
  channel exists at t and t+1, which ObjectWorld's kind-changing
  HATCH violates -- channels now score only when present both ticks).

KEY NUMBERS (as-written runs; concepts/contexts at end; pred =
prediction-channel confirm rate):
  gridcreatures-800-s1: 104c/414x, 86 hoist, 12 adopt, 53 diss,
    17 evict, 155 override births, pred 57.5% (b-flat 61.9%)
  gridcreatures-800-s2: 139c/444x, 103 hoist, pred 56.3%
  objectworld-800-s1: 89c/2x, 20 hoist, pred 69.4%   (s2: 65c/3x, 65.1%)
  mule-1000-s1: 38c/3x, 13 hoist, pred 75.1%          (s2: 38c/3x, 79.3%)
  threetier-1500-s1: 33c/1x, 15 hoist, pred 98.6% (= b-flat 98.6%)
    (s2: 19c/1x, 1 hoist, 98.8%)

OPEN FINDINGS FOR THE FIDELITY GATE / WAVES (not integration blocks):
1. GRIDCREATURES POPULATION GROWTH: with FILL-2 withholding
   destructive record merges, GC grows to 104-139 concepts and
   414-444 contexts by tick 800 (carried learner: 7/14). The concept
   tier is partly the intended individuals-under-kinds structure, but
   no certified FULL MERGE ever fires (FILL-21 defers SHARED+OPEN
   ledgers; consolidation fires execute as hoists), so duplicate
   completion (K14) and context-tier consolidation never land in
   800-1500 ticks. Context rosters at individual grain then mint
   near-duplicate contexts freely. This is the dominant K4/K10/K28
   failure signature in the KPI reports.
2. Prediction: the abstraction build UNDERPERFORMS its own b-flat
   twin on gridcreatures (57.5% vs 61.9%) and matches it on threetier
   (98.6%); mule/objectworld have no twin in this battery.
3. K11(i) reports 4 unlawful multi-holder lineage-channels on
   gridcreatures-800-s1 (K11 PASSES on mule and objectworld);
   suspected source: channels founded at children while an ancestor
   holder is INACTIVE (w_e < 1/2, the FILL-22 read-through), which
   later reactivates. Not yet root-caused.
4. threetier remains slow (~10-25 ticks/s late-run; the 1500-tick run
   takes ~10 min); budget accordingly for waves.
5. kpi tier-1 verdicts on the s1 runs are recorded in each run dir's
   kpi-report.md (most tier-1 KPIs FAIL at this pre-gate stage; K3
   no-collapse and K18 pass on several worlds, K11 passes on
   mule/objectworld, K24 passes on objectworld).

## GATE-R3 REPAIR pass (2026-08-04)

All REMEDIATE items of audits/gate-r3-A.md and gate-r3-B.md fixed;
ledger entries INT-FILL-9, FILL-28..31 plus the NUMBERING REPAIR note
(KPI series FILL-10/11/12 -> FILL-25/26/27) record every change.

- DEV-1 FIXED (wired, not ledger-narrowed): learner._record_route now
  serves both tiers; AMD 10.3 call sites live -- co-activation pairs
  (winner+runner-up beat context novelty) collect per episode and run
  the context-tier record route at episode commit; acquisition
  near-spawn tests the newborn against the founding-scene runner-up
  once and nominates it (INT-FILL-9). apply_adoption gained the
  context branch (INT-FILL-4 addendum). Measured
  (runs/rep1-gridcreatures-t800-s1, seed 1): 21 context hoists, 4
  context adoptions, 538 context-tier record tests, 45 context
  parent links, 3 context consolidation fires; contexts 414 -> 347.
  DECISION CHANGES EXPECTED AND OBSERVED (fidelity fix): concept-tier
  counts also shift (87 hoists, 46 dissolutions vs 86/53).
- DEV-2 FIXED: RelationshipNode.alias_of + Ontology.
  alias_relationship/resolve_relationship; abstraction executors
  alias pooled-away Relationship nodes instead of dropping (FILL-28);
  125 aliased nodes exercised on the smoke. Carried context-merge
  drops untouched (b-flat byte-equivalence).
- B-1 / K11 RESOLVED per gate-A's root-cause: kpi K11(i) now audits
  the AMD-lawful enumeration with STRICT provenance -- every
  multi-top holder must trace to a journaled origin (devolve /
  hoist-override and hoist-parent shared founding / fresh-child birth
  override / channel-hoist / override_born / carried edge_acquired);
  FILL-29 flags the charter amendment for the author. Recheck on the
  int1 artifacts: 0 unlawful anywhere (GC s1 7/7 provenance-lawful,
  threetier s1 27/27); the previous NOT-FIXED K11 entry is closed --
  the flagged states were lawful AMD behavior, the FILL-22
  inactive-holder hypothesis stays disconfirmed.
- B-2 FIXED: K25(iv) implements C6(iv) -- veteran = same-kind
  individuals attended before the case, phase window = the case's
  first ground-truth encounter span, paired one-sided sign test on
  per-case deficit differences; dead code removed (FILL-30).
- B-3 FIXED: K25(iii) n-cap removed (data-owned depth); K6 population
  checks A5's unfamiliar-individual/familiar-kind conditions
  explicitly (L-KIND 187 / MISROUTE 7 unchanged, denominator 256 ->
  254); K6(iv) is the per-individual resolution fraction with the
  individual-pure-own-node arm (FILL-31). Verdicts changed where the
  charter form differs (int1 GC s1: K11 FAIL -> PASS; K6(iv) and
  K25(iii)/(iv) re-judged under the charter forms).
- B-4/B-5/B-6/B-7 FIXED in the ledger: series renumbered with mapping
  note and code citations updated (plus four pre-existing miscited
  bare numbers corrected); FILL-1..9 statuses -> implemented;
  B-APP truth-stream input declared in FILL-27; INT-FILL-3
  reclassified INT-MOD-3. DEV-4 added to FILL-12 (first series).
- HEALTH: all module self-tests pass (merge, hierarchy, acquisition,
  matching, shadow_monitors 26/26, kpi --self-test 17); smokes
  rep1-gridcreatures-t800-s1 (800 ticks) and rep1-threetier-t1500-s1
  (1500 ticks, 33c/1x, no crash) complete with zero NaN/Infinity;
  b-flat smoke (rep1-gc300-s1-bflat) runs the carried learner with
  zero hierarchy/pair/context-tier events; determinism twin
  rep1-gridcreatures-t800-s1-twin is byte-IDENTICAL on events.jsonl,
  truth.jsonl, ontology.json. MergeTestEvent gained an additive
  default-valued `tier` field (documented in interfaces.py).
