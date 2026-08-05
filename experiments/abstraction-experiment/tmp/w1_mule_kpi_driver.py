# Score wave1-mule-t20000-s1 against the wave-1 manifest registration
# (charter W-1/F-8): manifest-frozen clocks, alpha_e, target set, and
# the Section-4 pairing check -- ctx built exactly as kpi.score_wave
# builds it for this run spec. Single-run slice of the wave scoring;
# the wave evaluator re-derives (charter 2.4). ASCII only.
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
from src import kpi  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(BASE, "waves", "wave1-manifest.json")
RUN_ID = "wave1-mule-t20000-s1"

man = kpi.load_manifest(MAN)
violations = kpi.validate_manifest(man)
print("manifest W-1/F-8 violations:", violations or "none")

rspec = next(r for r in man["runs"]
             if r["run_dir"].endswith(RUN_ID))
run_dir = os.path.join(BASE, "runs", RUN_ID)
ctx = {
    "alpha_e": man.get("alpha_e", kpi.ALPHA_E),
    "clocks": man.get("derived_clocks", kpi.derive_clock_register()),
    "b_flat_dir": (os.path.join(BASE, rspec["b_flat_dir"])
                   if rspec.get("b_flat_dir") else None),
    "resampling": rspec.get("resampling", False),
    "exercises_context": "context" in man.get("exercises", []),
}
targets = list(man.get("target_kpis", []))
scored = kpi.score_run(run_dir, ctx, targets)
pair = kpi.pairing_check(scored["results"], targets)

out_path = os.path.join(run_dir, "kpi-report.md")
kpi.render_report(None, [scored], out_path)
print("report:", out_path)
for kid in sorted(scored["results"], key=lambda k: int(k[1:])):
    res = scored["results"][kid]
    print("{}: {} ({})".format(kid, res["verdict"], res["title"]))
print()
print("== Section-4 pairing check ==")
for p in pair:
    print(json.dumps({k: v for k, v in p.items()}, default=str))
