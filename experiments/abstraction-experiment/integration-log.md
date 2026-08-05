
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
