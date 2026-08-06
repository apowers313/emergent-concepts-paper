# Judge's clause-level K2/K9 extraction for the track-2 floor pair.
# Calls the build's own scorers (kpi.py k2_context_regime /
# k9_context_level) and prints every clause verdict + detail.
import json, sys
sys.path.insert(0, ".")
from src import kpi

for tag, rd in [("nofloor", "runs/track2-gc-t6000-s1-nofloor"),
                ("floor", "runs/track2-gc-t6000-s1-floor")]:
    bundle = kpi.RunBundle(rd)
    ctx = kpi.build_ctx(bundle) if hasattr(kpi, "build_ctx") else {}
    print("=====", tag)
    for fn in (kpi.k2_context_regime, kpi.k9_context_level):
        try:
            res = fn(bundle, ctx)
        except Exception as e:
            print("  ERROR", fn.__name__, repr(e)); continue
        print(" ", res.get("kpi"), res.get("verdict"))
        for c in res.get("clauses", []):
            print("   ", c.get("clause"), c.get("verdict"), "--",
                  c.get("detail"))
        for n in res.get("notes", []):
            print("    note:", n)
