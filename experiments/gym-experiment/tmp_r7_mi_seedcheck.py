"""Round-7 MULE-INSIGHT seed pre-check (R6-MI-4(c) anomaly; round-6
mechanism audit item 2(e); tex-gate-round7 launch condition 3).

The mule appearance lattice assigns per-individual hue/size offsets in
RNG-PERMUTED order so they carry no sub-kind information BY DESIGN --
but a particular permutation can accidentally align the offsets with
the hidden cw/ccw split (round-6 seed 2: hue alone separated the
sub-kinds, within-glider k-means purity 1.000). Certification seeds
must therefore pass an appearance-lattice check BEFORE launch.

For each candidate seed (1, 3, 4, 5, ...; 2 is the known-bad seed) this
probe instantiates the mule-insight gym, resets it, reads the six
gliders' noiseless appearance traits (hue, size, shape -- the same
"true" values the round-6 cert probe's k-means consumed), and reports:

  (a) round-6-replica k-means: k=2, single init with
      np.random.default_rng(0), identical code path to
      tmp_r6_mi20k_cert_probe.py section 8 (per-individual rows;
      token-level rows are these rows repeated equally, which leaves
      k-means unchanged);
  (b) best-separation k-means: max sub-kind purity over 50 restarts
      (adversarial: if ANY k-means solution separates, appearance
      separates);
  (c) per-channel linear separability: does sorting by any single
      channel put all cw on one side of all ccw (the exact seed-2
      defect: hue alone separated)?

PASS criterion (design premise, R6-MI-4(c)): purity ~0.5 -- concretely,
replica purity <= 0.667 AND best-restart purity <= 0.667 AND no single
channel linearly separates. (With 3+3 individuals and k=2 the
achievable purities are 0.5 / 0.667 / 0.833 / 1.0; 0.5-0.667 is the
chance band, 0.833+ means the lattice leaks the split.)

The FIRST passing candidate seed is the round-7 certification seed.

Usage: python3 tmp_r7_mi_seedcheck.py [seed ...]
ASCII only. numpy only.
"""

import sys
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from src.gyms import mule_insight  # noqa: E402


def kmeans(data, k, rng, iters=50):
    """Replica of tmp_r6_mi20k_cert_probe.py kmeans."""
    cent = data[rng.choice(len(data), k, replace=False)].copy()
    for _ in range(iters):
        d = ((data[:, None, :] - cent[None, :, :]) ** 2).sum(-1)
        lab = d.argmin(1)
        for j in range(k):
            if (lab == j).any():
                cent[j] = data[lab == j].mean(0)
    return lab


def purity(lab, ref):
    from collections import Counter
    n = 0
    ref = np.asarray(ref)
    for j in set(lab.tolist()):
        n += Counter(ref[lab == j].tolist()).most_common(1)[0][1]
    return n / len(ref)


def check_seed(seed):
    gym = mule_insight.make_gym()
    gym.reset(seed)
    rows, subs = [], []
    for o in gym._objs.values():
        if o.kind == "glider":
            rows.append([o.hue, o.size, o.shape])
            subs.append(o.sublabel)
    x = np.asarray(rows)
    subs = np.asarray(subs)

    # (a) round-6-replica single init
    lab = kmeans(x, 2, np.random.default_rng(0))
    p_replica = purity(lab, subs)

    # (b) best separation over 50 restarts
    p_best = 0.0
    for r in range(50):
        lab_r = kmeans(x, 2, np.random.default_rng(1000 + r))
        p_best = max(p_best, purity(lab_r, subs))

    # (c) per-channel linear separability
    sep_channels = []
    for ci, cname in enumerate(("hue", "size", "shape")):
        v = x[:, ci]
        cw = v[subs == "glider-cw"]
        ccw = v[subs == "glider-ccw"]
        if cw.max() < ccw.min() or ccw.max() < cw.min():
            sep_channels.append(cname)

    ok = (p_replica <= 0.667 + 1e-9 and p_best <= 0.667 + 1e-9
          and not sep_channels)
    print("seed %2d: replica-purity %.3f  best-restart-purity %.3f  "
          "linear-sep channels %s  -> %s"
          % (seed, p_replica, p_best,
             sep_channels if sep_channels else "none",
             "PASS" if ok else "FAIL"))
    for i in np.argsort(subs):
        print("    %-10s hue %.3f size %.3f shape %.3f"
              % (subs[i], x[i, 0], x[i, 1], x[i, 2]))
    return ok


def main():
    cands = [int(a) for a in sys.argv[1:]] or [1, 3, 4, 5, 6, 7, 8]
    chosen = None
    for s in cands:
        if check_seed(s) and chosen is None:
            chosen = s
    print("known-bad control (seed 2, expect FAIL):")
    check_seed(2)
    print("CHOSEN SEED: %s" % chosen)


if __name__ == "__main__":
    main()
