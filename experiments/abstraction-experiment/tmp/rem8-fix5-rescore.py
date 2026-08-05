"""FIXER-5 confirmation: re-score a wave-1 run with the repaired KPI
harness (CV-3 observed-span windows, CV-2 G7 audit in K14, D-5 K11
sanction/alias fixes), using EXACTLY the wave-1 manifest registration
context (frozen clocks, twin pairing, target set) as score_wave builds
it. Writes kpi-report-rem8-fix.md NEXT TO (never over) the committed
wave-1 kpi-report.md.

Usage: PYTHONHASHSEED=0 python3 tmp/rem8-fix5-rescore.py <run_dir>
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))

from src import kpi  # noqa: E402


def main():
    run_dir = sys.argv[1].rstrip("/")
    man = kpi.load_manifest("waves/wave1-manifest.json")
    rspec = next(r for r in man["runs"]
                 if r["run_dir"].rstrip("/") == run_dir)
    ctx = {
        "alpha_e": man.get("alpha_e", kpi.ALPHA_E),
        "clocks": man.get("derived_clocks",
                          kpi.derive_clock_register()),
        "b_flat_dir": rspec.get("b_flat_dir"),
        "resampling": rspec.get("resampling", False),
        "exercises_context": "context" in man.get("exercises", []),
    }
    targets = list(man.get("target_kpis", []))
    scored = kpi.score_run(run_dir, ctx, targets)
    pair = kpi.pairing_check(scored["results"], targets)
    out_path = os.path.join(run_dir, "kpi-report-rem8-fix.md")
    kpi.render_report(None, [{"spec": rspec,
                              "results": scored["results"],
                              "pairings": pair}], out_path)
    print("written:", out_path)
    for kid in sorted(scored["results"], key=lambda k: int(k[1:])):
        res = scored["results"][kid]
        print("{}: {}".format(kid, res["verdict"]))


if __name__ == "__main__":
    main()
