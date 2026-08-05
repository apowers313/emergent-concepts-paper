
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
