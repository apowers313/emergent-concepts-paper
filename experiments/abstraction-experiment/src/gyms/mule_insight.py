"""MuleYard IN-VIEW variant "mule-insight" (round 6, R6-C-6).

A GYM VARIANT (world constants only, per author directive 5 -- no
mechanism change): the same MuleYard world (src/gyms/mule.py; proposal
proposals/gym-mule.md, variant section), with the POPULATION SET EQUAL
TO THE ATTENDED CAPACITY so that NO individual ever leaves the attended
set. Population 8 = m_att 8:

  - 6 gliders (3 clockwise + 3 counter-clockwise -- the hidden 50/50
    behavioral split stays populated with >= 2, in fact 3, individuals
    per behavioral sub-kind);
  - 1 pulser, 1 drifter (kind diversity retained so matching still has
    cross-kind contrast);
  - every other world constant (channels, noise, anchors, appearance
    lattice, curl ambiguity calibration) identical to the original.

With population == m_att the rotating window always contains the whole
population: the attention machinery is unchanged but rotation becomes a
no-op, every individual is attended on every tick, chains persist for
hundreds-to-thousands of commits, and the R5-S-4 re-encounter-after-
absence regime (localization horizon / re-encounter recall) never
arises. This is the IN-VIEW certification instrument for ruling #13's
behavior-only bifurcation: the kind can pool and stay pooled without
ever crossing the recall question that blocks the ORIGINAL mule gym --
which stays available as-is, documenting that failure (R5-S-4).

CLI: python3 -m src.harness --gym mule-insight ... (the harness maps
the dash to this module name, R6-C-6).

ASCII only. Python 3.10. numpy only.
"""

from __future__ import annotations

from .mule import MuleYardGym

# World-constant overrides ONLY (never learner knobs).
INSIGHT_OVERRIDES: dict = {
    "n_gliders": 6,
    "n_pulsers": 1,
    "n_drifters": 1,
}


def make_gym(total_ticks: int = 30000) -> MuleYardGym:
    """IC-22 gym-discovery factory. No run-length dependent world
    parameter; total_ticks is accepted and ignored."""
    return MuleYardGym(dict(INSIGHT_OVERRIDES))
