"""Wall-clock model inputs for wave-2 registration (REM-9 deliverable,
wave-1 CV-5 remediation input; see waves/wall-model-r5.md).

Reads timing.jsonl per-window rows (window pace + structure-mass
census) and fits, per run:  sec_per_tick = a + b * M  with
M = live_concepts + live_contexts + relationship_nodes  (the structure
mass the wave-1 evaluation showed pace tracks, D-4).

Reports per-run fit (a, b, R^2, measured M range), cumulative pace,
and cumulative wall at milestones. Ordinary least squares, numpy only.

Usage: python3 tmp/rem9-wallmodel.py <run_dir> [<run_dir> ...]
"""

import json
import os
import sys

import numpy as np


def load(run_dir):
    rows = []
    with open(os.path.join(run_dir, "timing.jsonl")) as f:
        for line in f:
            rows.append(json.loads(line))
    return rows


def fit(run_dir):
    name = os.path.basename(run_dir.rstrip("/"))
    rows = load(run_dir)
    if not rows:
        print("== %s: empty timing.jsonl" % name)
        return
    m = np.array([r["live_concepts"] + r["live_contexts"]
                  + r["relationship_nodes"] for r in rows], float)
    spt = np.array([r["seconds"] / r["window_ticks"] for r in rows])
    ticks = np.array([r["window_end_tick"] for r in rows], float)
    total_s = float(sum(r["seconds"] for r in rows))
    total_t = float(sum(r["window_ticks"] for r in rows))
    print("== %s" % name)
    print("  windows %d, ticks %d, wall %.0f s, cumulative %.2f t/s"
          % (len(rows), int(total_t), total_s, total_t / total_s))
    print("  pace first->last window: %.2f -> %.2f t/s; "
          "M (struct mass) %d -> %d"
          % (rows[0]["window_ticks"] / rows[0]["seconds"],
             rows[-1]["window_ticks"] / rows[-1]["seconds"],
             int(m[0]), int(m[-1])))
    if len(rows) >= 3:
        A = np.vstack([np.ones_like(m), m]).T
        coef, res, _, _ = np.linalg.lstsq(A, spt, rcond=None)
        a, b = float(coef[0]), float(coef[1])
        pred = A @ coef
        ss_res = float(np.sum((spt - pred) ** 2))
        ss_tot = float(np.sum((spt - spt.mean()) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
        print("  fit sec/tick = %.5f + %.3e * M   (R^2 %.3f, "
          "M in [%d, %d])" % (a, b, r2, int(m.min()), int(m.max())))
        # Mass growth rate over the measured span (per 1000 ticks).
        dm = np.polyfit(ticks, m, 1)[0] * 1000.0
        print("  mass growth ~ %.0f per 1000 ticks (linear fit over "
              "measured span)" % dm)
    print()


if __name__ == "__main__":
    for d in sys.argv[1:]:
        fit(d)
