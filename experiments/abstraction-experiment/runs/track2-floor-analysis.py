# TRACK-2 (closeout) before/after analysis for the TRK2-FILL-1
# incumbent floor -- gc 6k seed 1, floor off vs on.
#
# Reports, per run (rem7 probe conventions -- FILL-26 statistical seed
# default_rng(harness_seed + 20260804), 10k draws, windows +0/+1/+2
# reported as a spectrum, no tuned thresholds):
#   - context births (one-shot + monitor route) and per-2k-window rates
#   - world situation supply; births per situation instance
#   - world-adjacency at +0/+1/+2 with permutation p (POSITIVE CONTROL:
#     the excess over chance must SURVIVE the floor)
#   - mid-spell residue share (the Track-2 bar quantity)
#   - birth deferrals (context_birth_deferred) and their evidence stats
#   - part B of the W2R-7 incumbent probe (TRK2-LOG-1 fields): at each
#     one-shot birth, the incumbent's evidence-only terms and the
#     nu-vs-incumbent score gap -- the cold-start artifact score half
#   - final live context population (born - dissolved at the tier).

import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
RUNS = [
    ("floor OFF (before)", os.path.join(BASE, "track2-gc-t6000-s1-nofloor")),
    ("floor ON  (after)", os.path.join(BASE, "track2-gc-t6000-s1-floor")),
]
N_DRAWS = 10000
SEED_OFFSET = 20260804  # FILL-26


def load_events(run_dir, tags):
    out = {tag: [] for tag in tags}
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            for tag in tags:
                if '"%s"' % tag in line:
                    rec = json.loads(line)
                    if rec.get("ev") == tag:
                        out[tag].append(rec)
                    break
    return out


def load_sidecar(run_dir):
    ticks = {}
    with open(os.path.join(run_dir, "truth_sidecar.jsonl")) as f:
        for line in f:
            rec = json.loads(line)
            ticks[rec["tick"]] = rec
    return ticks


def main():
    print("TRACK-2 floor before/after analysis (gc 6k s1)")
    print("PYTHONHASHSEED=%s  draws=%d  seed=harness_seed+%d (FILL-26)"
          % (os.environ.get("PYTHONHASHSEED"), N_DRAWS, SEED_OFFSET))
    print()
    for name, run_dir in RUNS:
        cfg = json.load(open(os.path.join(run_dir, "config.json")))
        hseed = cfg["harness_seed"]
        evs = load_events(run_dir, (
            "context_acquired", "context_birth_by_monitor",
            "context_birth_deferred", "context_matched", "dissolution"))
        side = load_sidecar(run_dir)
        all_ticks = sorted(side)
        t_lo, t_hi = all_ticks[0], all_ticks[-1]
        span = t_hi - t_lo + 1

        acquired = [r["tick"] for r in evs["context_acquired"]]
        by_mon = [r["tick"] for r in evs["context_birth_by_monitor"]]
        births = np.array(sorted(acquired + by_mon), dtype=int)
        n_b = len(births)
        defers = evs["context_birth_deferred"]

        print("== %s  (run %s) ==" % (name, os.path.basename(run_dir)))
        print("context births: %d one-shot + %d monitor-route = %d; "
              "deferrals: %d" % (len(acquired), len(by_mon), n_b,
                                 len(defers)))
        rates = []
        for lo in range(t_lo, t_hi + 1, 2000):
            hi = min(lo + 2000, t_hi + 1)
            rates.append(int(((births >= lo) & (births < hi)).sum()))
        print("births per 2k-tick window: %s" % rates)

        # world-side situation supply (rem7 form)
        types_seen, inst_seen = set(), set()
        first_inst, first_type, bnd, rsw = [], [], [], []
        prev_regime = None
        for t in all_ticks:
            rec = side[t]
            if rec.get("tenure_boundary"):
                bnd.append(t)
            st, si = rec["situation_type"], rec["situation_instance"]
            if st not in types_seen:
                types_seen.add(st)
                first_type.append(t)
            if si not in inst_seen:
                inst_seen.add(si)
                first_inst.append(t)
            rc = rec.get("regime_class")
            if prev_regime is not None and rc != prev_regime:
                rsw.append(t)
            prev_regime = rc
        world_ticks = sorted(set(bnd) | set(first_inst) | set(first_type)
                             | set(rsw))
        wev = np.zeros(span, dtype=bool)
        for t in world_ticks:
            wev[t - t_lo] = True
        print("world situation supply: %d types, %d instances, %d "
              "world-event ticks; births per instance: %.2f; world "
              "instance rate per 2k: %.0f"
              % (len(types_seen), len(inst_seen), len(world_ticks),
                 n_b / max(1, len(inst_seen)),
                 2000.0 * len(inst_seen) / span))

        rng = np.random.default_rng(hseed + SEED_OFFSET)
        for w in (0, 1, 2):
            adj = np.zeros(span, dtype=bool)
            for off in range(0, w + 1):
                idx = np.flatnonzero(wev) + off
                idx = idx[idx < span]
                adj[idx] = True
            n_adj = int(adj[births - t_lo].sum()) if n_b else 0
            frac = n_adj / n_b if n_b else 0.0
            null = np.empty(N_DRAWS)
            for d in range(N_DRAWS):
                bt = rng.integers(0, span, size=max(1, n_b))
                null[d] = adj[bt].sum() / max(1, n_b)
            p = float((null >= frac).mean())
            exp = float(null.mean())
            print("window +%d: %d/%d world-adjacent (%.3f); chance "
                  "%.3f; one-sided p = %.4f; MID-SPELL residue %.1f%%"
                  % (w, n_adj, n_b, frac, exp, p,
                     100.0 * (n_b - n_adj) / max(1, n_b)))

        # part B: TRK2-LOG-1 incumbent scores at one-shot births
        inc_ev = [r["incumbent_evidence"] for r in evs["context_acquired"]
                  if r.get("incumbent_evidence") is not None]
        gaps = [r["score_novelty"] - r["incumbent_score"]
                for r in evs["context_acquired"]
                if r.get("incumbent_score") is not None
                and r.get("score_novelty") is not None]
        if inc_ev:
            a = np.array(inc_ev)
            print("incumbent evidence-only terms at births (part B): "
                  "n=%d, median %.2f nats, frac >= 0: %.1f%%"
                  % (len(a), float(np.median(a)),
                     100.0 * float((a >= 0).mean())))
        if gaps:
            g = np.array(gaps)
            print("s_nu - incumbent FULL score at births: median %.2f "
                  "nats (positive = prior-mass displacement)"
                  % float(np.median(g)))
        if defers:
            d = np.array([r["incumbent_evidence"] for r in defers])
            print("deferral incumbent evidence: median %.2f nats, "
                  "min %.2f" % (float(np.median(d)), float(d.min())))
            dt = np.array([r["tick"] for r in defers])
            drates = []
            for lo in range(t_lo, t_hi + 1, 2000):
                hi = min(lo + 2000, t_hi + 1)
                drates.append(int(((dt >= lo) & (dt < hi)).sum()))
            print("deferrals per 2k window: %s" % drates)

        # context population from the ontology dump
        onto = json.load(open(os.path.join(run_dir, "ontology.json")))
        ctxs = onto.get("contexts", {})
        if isinstance(ctxs, dict):
            live = sum(1 for v in ctxs.values()
                       if not v.get("alias_of"))
            print("final context population (non-alias): %d" % live)
        print()
    print("done")


if __name__ == "__main__":
    sys.exit(main())
