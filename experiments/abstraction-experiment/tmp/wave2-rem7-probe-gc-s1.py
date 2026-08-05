# REM-7(b) artifact probe -- context_acquired vs the W1 situation sidecar
# (gate-r5 REMEDIATE R-1; wave-1 D-3 / REM-7 work order second half).
#
# QUESTION: the ~1100-1400 context births per 2k ticks on wave-1
# gridcreatures -- are they WORLD-DRIVEN (coincident with generative
# situation change: tenure boundaries, new situation instances/types,
# regime switches) or TRIGGER-FILLING (fired mid-spell while the
# generative situation is unchanged, i.e. the acquisition trigger keeps
# winning against the machinery's own failure to re-elect an incumbent)?
#
# Inputs: wave-1 artifacts only (charter 2.4 -- events.jsonl +
# truth_sidecar.jsonl of runs/wave1-gridcreatures-t20000-s{1,2}).
# Conventions: FILL-26 statistical seed default_rng(harness_seed +
# 20260804), 10k draws (charter 2.2); PYTHONHASHSEED=0; numpy only.
# No tuned thresholds: the boundary-adjacency windows {0, +1, +2} are
# reported as a descriptive spectrum (0 = same tick as the generative
# boundary; +1 covers the learner's one-snapshot commit lag under
# FILL-1; +2 shown for robustness); the attribution verdict is stated
# at every window, not at a chosen one.

import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = [
    ("wave2-gc-s1", os.path.join(BASE, "runs", "wave2-gridcreatures-t16000-s1")),
]
_OLD_RUNS = [
    ("gc-s1", os.path.join(BASE, "runs", "wave1-gridcreatures-t20000-s1")),
    ("gc-s2", os.path.join(BASE, "runs", "wave1-gridcreatures-t20000-s2")),
]
N_DRAWS = 10000
SEED_OFFSET = 20260804  # FILL-26


def load_births(run_dir):
    """Context-tier birth ticks by species (one-shot vs monitor route)."""
    acquired, by_monitor = [], []
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            if '"context_acquired"' not in line and \
               '"context_birth_by_monitor"' not in line:
                continue
            rec = json.loads(line)
            if rec.get("ev") == "context_acquired":
                acquired.append(rec["tick"])
            elif rec.get("ev") == "context_birth_by_monitor":
                by_monitor.append(rec["tick"])
    return acquired, by_monitor


def load_sidecar(run_dir):
    ticks = {}
    with open(os.path.join(run_dir, "truth_sidecar.jsonl")) as f:
        for line in f:
            rec = json.loads(line)
            ticks[rec["tick"]] = rec
    return ticks


def main():
    print("REM-7(b) context-acquisition attribution probe")
    print("PYTHONHASHSEED=%s  draws=%d  seed=harness_seed+%d (FILL-26)"
          % (os.environ.get("PYTHONHASHSEED"), N_DRAWS, SEED_OFFSET))
    print()
    for name, run_dir in RUNS:
        cfg = json.load(open(os.path.join(run_dir, "config.json")))
        hseed = cfg["harness_seed"]
        acquired, by_monitor = load_births(run_dir)
        side = load_sidecar(run_dir)
        all_ticks = sorted(side)
        t_lo, t_hi = all_ticks[0], all_ticks[-1]
        span = t_hi - t_lo + 1

        # ---- world-side situation supply ----
        types_seen, inst_seen = set(), set()
        first_type_ticks, first_inst_ticks, boundary_ticks = [], [], []
        regime_switch_ticks = []
        prev_regime = None
        for t in all_ticks:
            rec = side[t]
            if rec.get("tenure_boundary"):
                boundary_ticks.append(t)
            st, si = rec["situation_type"], rec["situation_instance"]
            if st not in types_seen:
                types_seen.add(st)
                first_type_ticks.append(t)
            if si not in inst_seen:
                inst_seen.add(si)
                first_inst_ticks.append(t)
            rc = rec.get("regime_class")
            if prev_regime is not None and rc != prev_regime:
                regime_switch_ticks.append(t)
            prev_regime = rc
        # A world-side "situation event" tick: anything that changes the
        # generative situation -- tenure boundary, new instance (spell
        # start), new type, or regime switch. (Instance starts and
        # boundaries coincide by FILL-10(b); union kept for honesty.)
        world_event_ticks = sorted(set(boundary_ticks)
                                   | set(first_inst_ticks)
                                   | set(first_type_ticks)
                                   | set(regime_switch_ticks))
        wev = np.zeros(span, dtype=bool)
        for t in world_event_ticks:
            wev[t - t_lo] = True

        births = np.array(sorted(acquired + by_monitor), dtype=int)
        n_b = len(births)
        print("== %s  (run %s) ==" % (name, os.path.basename(run_dir)))
        print("observed span: ticks %d..%d (%d ticks)" % (t_lo, t_hi, span))
        print("context births: %d one-shot (context_acquired) + %d "
              "monitor-route = %d total" % (len(acquired), len(by_monitor),
                                            n_b))
        # rate per 2k window
        rates = []
        for lo in range(t_lo, t_hi + 1, 2000):
            hi = min(lo + 2000, t_hi + 1)
            rates.append(int(((births >= lo) & (births < hi)).sum()))
        print("births per 2k-tick window: %s" % rates)
        print("world situation supply: %d types, %d instances (spells), "
              "%d tenure boundaries, %d regime switches, %d distinct "
              "world-event ticks"
              % (len(types_seen), len(inst_seen), len(boundary_ticks),
                 len(regime_switch_ticks), len(world_event_ticks)))
        print("births per world situation instance: %.1f  "
              "(a world-driven learner needs ~1 per new instance)"
              % (n_b / max(1, len(inst_seen))))

        # ---- per-birth attribution at windows 0, +1, +2 ----
        # A birth at tick t is world-adjacent at window w iff some world
        # situation event occurred in [t-w, t].
        rng = np.random.default_rng(hseed + SEED_OFFSET)
        for w in (0, 1, 2):
            adj = np.zeros(span, dtype=bool)
            for off in range(0, w + 1):
                idx = np.flatnonzero(wev) + off
                idx = idx[idx < span]
                adj[idx] = True
            n_adj = int(adj[births - t_lo].sum())
            frac = n_adj / n_b if n_b else 0.0
            # permutation null: birth ticks resampled uniformly over the
            # observed span (births carry no world information under the
            # null), same count, 10k draws; one-sided upper p.
            null = np.empty(N_DRAWS)
            for d in range(N_DRAWS):
                bt = rng.integers(0, span, size=n_b)
                null[d] = adj[bt].sum() / n_b
            p = float((null >= frac).mean())
            exp = float(null.mean())
            print("window +%d: %d/%d births world-adjacent (%.3f); "
                  "chance %.3f; one-sided p(frac >= obs) = %.4f"
                  % (w, n_adj, n_b, frac, exp, p))
            print("           -> MID-SPELL (trigger-filling) residue at "
                  "+%d: %d births (%.1f%%)"
                  % (w, n_b - n_adj, 100.0 * (n_b - n_adj) / n_b))

        # ---- births inside stationary spells ----
        # spell id per tick from situation_instance; births grouped by
        # the spell they land in, EXCLUDING each spell's first w=1 ticks.
        spell_of = {}
        for t in all_ticks:
            spell_of[t] = side[t]["situation_instance"]
        spell_start = {}
        for t in all_ticks:
            si = spell_of[t]
            if si not in spell_start:
                spell_start[si] = t
        interior = [int(b) for b in births
                    if b in spell_of and b - spell_start[spell_of[b]] > 1]
        per_spell = {}
        for b in interior:
            per_spell[spell_of[b]] = per_spell.get(spell_of[b], 0) + 1
        counts = sorted(per_spell.values())
        if counts:
            print("interior (>= 2 ticks past spell start) births: %d "
                  "across %d spells; per-spell median %d, max %d"
                  % (len(interior), len(per_spell),
                     counts[len(counts) // 2], counts[-1]))
        # per situation type
        by_type = {}
        for b in births:
            st = side[int(b)]["situation_type"] if int(b) in side else "?"
            by_type[st] = by_type.get(st, 0) + 1
        print("births by situation type: %s"
              % {k: by_type[k] for k in sorted(by_type)})
        tick_share = {}
        for t in all_ticks:
            st = side[t]["situation_type"]
            tick_share[st] = tick_share.get(st, 0) + 1
        print("tick share by situation type: %s"
              % {k: tick_share[k] for k in sorted(tick_share)})
        print()
    print("done")


if __name__ == "__main__":
    sys.exit(main())
