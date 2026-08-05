"""FIXER-5 smoke: score a COMPLETE small run with the repaired harness
and print verdicts + the K11/K14/K23 clause details, WITHOUT writing
into the run dir (committed evidence stays untouched). Complete runs
must be unchanged by the observed-span fix (span == configured).

Usage: PYTHONHASHSEED=0 python3 tmp/rem8-fix5-smoke.py <run_dir> [twin]
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))

from src import kpi  # noqa: E402


def main():
    run_dir = sys.argv[1].rstrip("/")
    ctx = {}
    if len(sys.argv) > 2:
        ctx["b_flat_dir"] = sys.argv[2].rstrip("/")
    scored = kpi.score_run(run_dir, ctx)
    for kid in sorted(scored["results"], key=lambda k: int(k[1:])):
        res = scored["results"][kid]
        print("{}: {} ({})".format(kid, res["verdict"], res["title"]))
    for kid in ("K11", "K14", "K23"):
        res = scored["results"].get(kid)
        if not res:
            continue
        print("--- {} clauses".format(kid))
        for c in res["clauses"]:
            print("  ({}) {}: {}".format(c["clause"], c["verdict"],
                                         c["detail"]))


if __name__ == "__main__":
    main()
