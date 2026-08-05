# Wave-2 run-owner analysis: runs/wave2-threetier-t100000-s1
# Read-only over retained artifacts (events.jsonl, timing.jsonl).
# PYTHONHASHSEED=0. ASCII only. Run-owner summaries are never evidence
# (charter 2.4) -- this is descriptive telemetry for the evaluator;
# verdicts come from src.kpi.
import json
import sys
import collections

RUN = "runs/wave2-threetier-t100000-s1"

# ---- wall model (wave2-manifest launch_matrix, threetier 100k slot) ----
WALL_A = 0.00935          # s/tick
WALL_B = 2.512e-05        # s/tick per M
WALL_EXPECTED = 10213.0   # s
M_FIT_LO, M_FIT_HI = 163, 1532

def main():
    # ---------- timing ----------
    windows = []
    with open(RUN + "/timing.jsonl") as f:
        for line in f:
            windows.append(json.loads(line))
    last = windows[-1]
    observed = last["window_end_tick"]
    total_secs = sum(w["seconds"] for w in windows)
    print("== SPAN / COST ==")
    print("observed span: %d ticks in %d windows; wall %.0f s (%.2f h); "
          "cum %.2f t/s" % (observed, len(windows), total_secs,
                            total_secs / 3600.0, observed / total_secs))
    print("expected wall (manifest): %.0f s; ratio observed/expected %.2f"
          % (WALL_EXPECTED, total_secs / WALL_EXPECTED))
    print("window pace first/last: %.1f -> %.2f t/s"
          % (windows[0]["ticks_per_sec"], last["ticks_per_sec"]))
    # wall-model residuals: predicted sec/tick = a + b*M per window
    print("tick  t/s   M      conc  ctx   cparents xparents  pred_t/s  obs/pred")
    for w in windows:
        if w["window_end_tick"] % 10000 == 0 or w is last:
            m = (w["live_concepts"] + w["live_contexts"]
                 + w["relationship_nodes"])
            pred = 1.0 / (WALL_A + WALL_B * m)
            print("%6d %6.2f %6d %5d %5d %6d %8d %9.2f %8.2f"
                  % (w["window_end_tick"], w["ticks_per_sec"], m,
                     w["live_concepts"], w["live_contexts"],
                     w["concept_parents"], w["context_parents"],
                     pred, w["ticks_per_sec"] / pred))
    # first parent appearance in telemetry
    first_cp = next((w["window_end_tick"] for w in windows
                     if w["concept_parents"] > 0), None)
    first_xp = next((w["window_end_tick"] for w in windows
                     if w["context_parents"] > 0), None)
    print("first window with concept_parents>0: %s; context_parents>0: %s"
          % (first_cp, first_xp))
    print("end: concepts=%d contexts=%d concept_parents=%d "
          "context_parents=%d transforms=%d relnodes=%d"
          % (last["live_concepts"], last["live_contexts"],
             last["concept_parents"], last["context_parents"],
             last["live_transforms"], last["relationship_nodes"]))
    # context trajectory by quarter
    q = max(1, observed // 4)
    print("== CONTEXT TRAJECTORY (live_contexts at quarter marks) ==")
    for mark in (q, 2 * q, 3 * q, observed):
        w = min(windows, key=lambda w: abs(w["window_end_tick"] - mark))
        print("  tick %6d: live_contexts %d, context_parents %d"
              % (w["window_end_tick"], w["live_contexts"],
                 w["context_parents"]))

    # ---------- events ----------
    shape_census = collections.Counter()   # (tier, shape, starved)
    hoists = []                            # (tick, tier, parent_id)
    dissolutions = []                      # (tick, tier)
    devolves = []
    prov = collections.Counter()           # provenance -> channel count
    first_inherited_tick = None
    births = collections.Counter()         # ev -> count
    ctx_acq_ticks = []
    n_lines = 0
    with open(RUN + "/events.jsonl") as f:
        for line in f:
            n_lines += 1
            e = json.loads(line)
            ev = e.get("ev")
            if ev == "prediction_emitted":
                for ch in e.get("channels", []):
                    p = ch.get("provenance", "MISSING")
                    prov[p] += 1
                    if p == "inherited" and first_inherited_tick is None:
                        first_inherited_tick = e["tick"]
            elif ev == "consolidation_fired":
                shape_census[(e.get("tier"), e.get("shape"),
                              bool(e.get("starved")))] += 1
            elif ev == "hoist":
                hoists.append((e["tick"], e.get("tier"),
                               e.get("parent_id")))
            elif ev == "dissolution":
                dissolutions.append((e["tick"], e.get("tier")))
            elif ev == "devolve":
                devolves.append((e["tick"], e.get("tier")))
            elif ev in ("novelty_won", "fresh_child_born",
                        "context_acquired", "context_birth_by_monitor"):
                births[ev] += 1
                if ev.startswith("context"):
                    ctx_acq_ticks.append(e["tick"])
    print("== EVENTS (%d lines) ==" % n_lines)
    print("births:", dict(births))
    print("== CONSOLIDATION SHAPE CENSUS (tier, shape, starved) ==")
    fm_total = 0
    for (tier, shape, starved), c in sorted(shape_census.items()):
        print("  %-8s %-12s starved=%-5s %6d" % (tier, shape, starved, c))
        if shape == "full_merge":
            fm_total += c
    print("CERTIFIED FULL MERGES (all tiers): %d" % fm_total)

    print("== HIERARCHY FORMATION TIMELINE ==")
    for tier in ("concept", "context"):
        hs = [t for (t, tr, p) in hoists if tr == tier]
        ds = [t for (t, tr) in dissolutions if tr == tier]
        dv = [t for (t, tr) in devolves if tr == tier]
        print("  %s tier: hoists=%d (first tick %s, last %s), "
              "dissolutions=%d, devolves=%d"
              % (tier, len(hs), hs[0] if hs else None,
                 hs[-1] if hs else None, len(ds), len(dv)))
        # formation vs teardown by half
        h = observed // 2
        print("    halves: hoists %d/%d, dissolutions %d/%d"
              % (sum(1 for t in hs if t <= h),
                 sum(1 for t in hs if t > h),
                 sum(1 for t in ds if t <= h),
                 sum(1 for t in ds if t > h)))

    print("== PREDICTION PROVENANCE (channel emissions) ==")
    tot = sum(prov.values())
    for p, c in prov.most_common():
        print("  %-10s %10d  (%.4f)" % (p, c, c / tot if tot else 0.0))
    print("first inherited-provenance emission tick: %s"
          % first_inherited_tick)

if __name__ == "__main__":
    sys.exit(main())
