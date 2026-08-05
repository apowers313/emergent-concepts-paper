# wave2-wallfit.py -- wave-2 registration wall planning (wall-model-r5
# Section 1 form, re-measured on the post-fix gate-r5 build per rule R-4).
# sec_per_tick(window) = a + b * M(window), M = live_concepts +
# live_contexts + relationship_nodes; OLS over 1000-tick windows.
# Projections integrate the fitted line over a linear M trajectory
# (dM/1000t from the probe's own windows). ASCII only; numpy only.
import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(BASE, "runs")


def load(run_dir):
    rows = []
    with open(os.path.join(RUNS, run_dir, "timing.jsonl")) as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def fit(run_dir):
    rows = load(run_dir)
    M = np.array([r["live_concepts"] + r["live_contexts"]
                  + r["relationship_nodes"] for r in rows], float)
    spt = np.array([r["seconds"] / r["window_ticks"] for r in rows], float)
    wall = float(sum(r["seconds"] for r in rows))
    last = rows[-1]["window_end_tick"]
    if len(rows) >= 2:
        A = np.vstack([np.ones_like(M), M]).T
        coef, res, _, _ = np.linalg.lstsq(A, spt, rcond=None)
        a, b = float(coef[0]), float(coef[1])
        pred = A @ coef
        ss_res = float(np.sum((spt - pred) ** 2))
        ss_tot = float(np.sum((spt - spt.mean()) ** 2))
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    else:
        a, b, r2 = float("nan"), float("nan"), float("nan")
    dM = (M[-1] - M[0]) / max(len(M) - 1, 1) if len(M) > 1 else 0.0
    return dict(run=run_dir, n_win=len(rows), a=a, b=b, r2=r2,
                M_lo=float(M.min()), M_hi=float(M.max()),
                dM_per_1000t=float(dM), wall_s=wall,
                last_tick=last, cum_tps=last / wall,
                spt_first=float(spt[0]), spt_last=float(spt[-1]))


def project(f, T, label, m0=None):
    """Wall for T ticks: integrate a + b*M(t), M(t) linear at the
    measured dM/1000t from M(0)=m0 (default: probe's first-window M
    minus one window's growth, floored at 0)."""
    a, b, dM = f["a"], f["b"], f["dM_per_1000t"]
    if m0 is None:
        m0 = max(f["M_lo"] - dM, 0.0)
    n_win = T / 1000.0
    m_end = m0 + dM * n_win
    m_avg = m0 + dM * n_win / 2.0
    wall = (a + b * m_avg) * T
    risk = "IN-RANGE" if m_end <= f["M_hi"] else "UNBOUNDED-RISK"
    print("  {:<44s} T={:>6d}  M_end~{:>9.0f}  wall~{:>7.0f}s"
          " ({:>5.2f} h)  {}".format(label, T, m_end, wall,
                                     wall / 3600.0, risk))
    return wall


def main():
    probes = [
        ("threetier 20k as-written", "wave2prep-threetier-t20000-s1"),
        ("threetier 2k as-written", "wave2prep-threetier-t2000-s1"),
        ("threetier-hard 2k as-written",
         "wave2prep-threetier-hard-t2000-s1"),
        ("threetier-hard 2k b-flat",
         "wave2prep-threetier-hard-t2000-s1-bflat"),
        ("gridcreatures 2k as-written",
         "wave2prep-gridcreatures-t2000-s1"),
        ("gridcreatures 2k b-flat",
         "wave2prep-gridcreatures-t2000-s1-bflat"),
        ("objectworld 2k as-written", "wave2prep-objectworld-t2000-s1"),
        ("objectworld 2k b-flat", "wave2prep-objectworld-t2000-s1-bflat"),
        ("mule 5k as-written", "wave2prep-mule-t5000-s1"),
    ]
    fits = {}
    print("== fits (sec/tick = a + b*M; OLS over 1000-tick windows) ==")
    for label, rd in probes:
        try:
            f = fit(rd)
        except FileNotFoundError:
            print("  {:<32s} MISSING".format(label))
            continue
        fits[label] = f
        print("  {:<32s} a={:+.5f} b={:.3e} R2={:5.3f} "
              "M=[{:.0f},{:.0f}] dM/1000t={:.0f} wall={:.0f}s "
              "cum={:.1f}t/s".format(label, f["a"], f["b"], f["r2"],
                                     f["M_lo"], f["M_hi"],
                                     f["dM_per_1000t"], f["wall_s"],
                                     f["cum_tps"]))
    print()
    print("== projections (linear M; cap contract 3 h = 10800 s) ==")
    tt = fits.get("threetier 20k as-written") or fits.get(
        "threetier 2k as-written")
    for T in (20000, 50000, 60000, 80000, 100000):
        project(tt, T, "threetier as-written")
    th = fits.get("threetier-hard 2k as-written")
    for T in (20000, 30000, 50000, 60000, 100000):
        project(th, T, "threetier-hard as-written (own 2k fit)")
        # wall-model r5 sec 2.2: hard may carry base threetier coeffs
        project(dict(tt, dM_per_1000t=th["dM_per_1000t"]), T,
                "threetier-hard as-written (base tt coeffs)")
    tb = fits.get("threetier-hard 2k b-flat")
    for T in (50000, 60000, 100000):
        project(tb, T, "threetier-hard b-flat")
    gc = fits.get("gridcreatures 2k as-written")
    for T in (10000, 12000, 14000, 16000, 18000, 20000):
        project(gc, T, "gridcreatures as-written")
    gb = fits.get("gridcreatures 2k b-flat")
    for T in (16000, 20000):
        project(gb, T, "gridcreatures b-flat")
    ow = fits.get("objectworld 2k as-written")
    for T in (6000, 8000, 10000, 12000, 16000, 20000):
        project(ow, T, "objectworld as-written")
    ob = fits.get("objectworld 2k b-flat")
    for T in (6000, 8000, 10000, 12000, 16000, 20000):
        project(ob, T, "objectworld b-flat")
    mu = fits.get("mule 5k as-written")
    for T in (16000, 20000, 24000, 50000):
        project(mu, T, "mule as-written")
    print()
    print("== registered-horizon projections (wave-2 matrix) ==")
    project(tt, 90000, "threetier as-written  REGISTERED")
    project(tt, 100000, "threetier as-written  (2.3 row, for record)")
    w = project(dict(tt, dM_per_1000t=th["dM_per_1000t"]), 60000,
                "threetier-hard base-coeff  REGISTERED")
    ratio = th["spt_last"] / fits["threetier 2k as-written"]["spt_last"]
    print("    hard/base window-2 pace ratio {:.2f} -> "
          "ratio-adjusted wall {:.0f}s ({:.2f} h)".format(
              ratio, w * ratio, w * ratio / 3600.0))
    project(mu, 20000, "mule as-written  REGISTERED")
    project(gc, 16000, "gridcreatures as-written  REGISTERED")
    project(gb, 16000, "gridcreatures b-flat  REGISTERED")
    project(ow, 10000, "objectworld as-written  REGISTERED")
    project(ob, 10000, "objectworld b-flat  REGISTERED")
    print()
    print("json:", json.dumps({k: fits[k] for k in fits}))


if __name__ == "__main__":
    sys.exit(main())
