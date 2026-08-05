"""ThreeTier DOUBLE-WALL variant (KPI charter W4: >= 2 wall-size
variants of the regime world, scaled shared-signature magnitude, for
K26(iii) wall cancellation).

A GYM VARIANT (world constants only, mule-insight pattern): the same
ThreeTier world (src/gyms/threetier.py) with the breeze's shared
signature DOUBLED -- stride boost 0.016 = 8 sigma_f on the speed
channel instead of the base 4 sigma_f. Every other constant identical.

CLI: python3 -m src.harness --gym threetier-walldouble ...

ASCII only. Python 3.10. numpy only.
"""

from __future__ import annotations

from .threetier import ThreeTierGym

# World-constant overrides ONLY (never learner knobs).
WALLDOUBLE_OVERRIDES: dict = {
    "breeze_scale": 2.0,
}


def make_gym(total_ticks: int = 30000) -> ThreeTierGym:
    """IC-22 gym-discovery factory. No run-length dependent world
    parameter; total_ticks is accepted and ignored."""
    return ThreeTierGym(dict(WALLDOUBLE_OVERRIDES))
