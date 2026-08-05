"""Score wave-1 run wave1-objectworld-t20000-s1 against the wave-1
manifest registration (charter W-1/F-8): manifest-frozen clocks,
alpha_e, target KPI set, b-flat twin, resampling flag. Single-run
scope because this launcher owns exactly one manifest run; the wave
verdict is assembled later by the wave evaluator.

Usage: PYTHONHASHSEED=0 python3 tmp/kpi-score-w1-ow-s1.py
"""
import json
import os
import sys

BASE = "/home/apowers/Projects/emergent-concepts-paper/experiments/abstraction-experiment"
sys.path.insert(0, BASE)

from src import kpi

MANIFEST = os.path.join(BASE, "waves", "wave1-manifest.json")
RUN_DIR_REL = "runs/wave1-objectworld-t20000-s1"


def main():
    man = kpi.load_manifest(MANIFEST)
    violations = kpi.validate_manifest(man)
    print("manifest violations:", violations or "none")

    rspec = next(r for r in man["runs"] if r["run_dir"] == RUN_DIR_REL)
    run_dir = os.path.join(BASE, rspec["run_dir"])
    b_flat = (os.path.join(BASE, rspec["b_flat_dir"])
              if rspec.get("b_flat_dir") else None)
    ctx = {
        "alpha_e": man.get("alpha_e", kpi.ALPHA_E),
        "clocks": man.get("derived_clocks", kpi.derive_clock_register()),
        "b_flat_dir": b_flat,
        "resampling": rspec.get("resampling", False),
        "exercises_context": "context" in man.get("exercises", []),
    }
    targets = list(man.get("target_kpis", []))
    scored = kpi.score_run(run_dir, ctx, targets)
    pair = kpi.pairing_check(scored["results"], targets)

    out_path = os.path.join(run_dir, "kpi-report.md")
    kpi.render_report(None, [scored], out_path)
    print("report:", out_path)
    print()
    for kid in sorted(scored["results"], key=lambda k: int(k[1:])):
        res = scored["results"][kid]
        print("{}: {} ({})".format(kid, res["verdict"], res["title"]))
    print()
    print("pairing check (Section 4):")
    for p in pair:
        print(json.dumps(p))


if __name__ == "__main__":
    main()
