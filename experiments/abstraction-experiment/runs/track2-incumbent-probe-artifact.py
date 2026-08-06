# TRACK-2 (closeout) incumbent probe, part A -- ARTIFACT-ONLY half of
# the W2R-7 one-afternoon probe (final-report 3.2 "score the incumbent
# at each birth tick"; wave-2 evaluation W2R-7 "probe the incumbent's
# score at birth ticks").
#
# The wave-2 artifacts journal no scores on context_acquired, so this
# half establishes the STRUCTURAL cold-start signature from the
# artifacts alone: at every context birth, WHO was the incumbent (the
# active context of the previous snapshot -- each tick carries exactly
# one context event, context_matched or context_acquired), HOW OLD it
# was (ticks since its own birth), and HOW LONG its tenure had run.
# The cold-start hypothesis (final-report 3.2): the flood is a chain of
# cold newborns displacing each other -- incumbents at mid-spell births
# should be overwhelmingly ticks-old, not spell-old.
#
# The SCORE half (part B) runs on a fresh 2k instrumented artifact
# (additive logging fields on context_acquired; see
# track2-incumbent-probe-instrumented.py).
#
# Conventions: wave-2 artifacts only; PYTHONHASHSEED=0; numpy only;
# no tuned thresholds -- age bands reported as a spectrum.

import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
RUNS = [
    ("gc-s1", os.path.join(BASE, "wave2-gridcreatures-t16000-s1")),
    ("gc-s2", os.path.join(BASE, "wave2-gridcreatures-s2-as-written")),
]


def load_context_timeline(run_dir):
    """tick -> (context_id, kind) for the one context event per tick,
    plus birth tick per context id (one-shot and monitor routes)."""
    timeline = {}
    born_at = {}
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            if ('"context_acquired"' not in line
                    and '"context_matched"' not in line
                    and '"context_birth_by_monitor"' not in line):
                continue
            rec = json.loads(line)
            ev = rec.get("ev")
            if ev == "context_acquired":
                timeline[rec["tick"]] = (rec["context_id"], "birth")
                born_at.setdefault(rec["context_id"], rec["tick"])
            elif ev == "context_matched":
                timeline[rec["tick"]] = (rec["context_id"], "match")
            elif ev == "context_birth_by_monitor":
                born_at.setdefault(rec["context_id"], rec["tick"])
    return timeline, born_at


def load_sidecar(run_dir):
    ticks = {}
    with open(os.path.join(run_dir, "truth_sidecar.jsonl")) as f:
        for line in f:
            rec = json.loads(line)
            ticks[rec["tick"]] = rec
    return ticks


def summarize(label, ages):
    if not ages:
        print("  %s: (none)" % label)
        return
    a = np.array(sorted(ages))
    bands = [(1, 1), (2, 2), (3, 5), (6, 20), (21, 100), (101, 10**9)]
    parts = []
    for lo, hi in bands:
        n = int(((a >= lo) & (a <= hi)).sum())
        tag = ("%d" % lo) if lo == hi else (
            "%d-%s" % (lo, "inf" if hi > 10**8 else hi))
        parts.append("age %s: %d (%.1f%%)" % (tag, n, 100.0 * n / len(a)))
    print("  %s: n=%d median=%d p90=%d max=%d" % (
        label, len(a), int(np.median(a)),
        int(np.percentile(a, 90)), int(a.max())))
    print("    " + "; ".join(parts))


def main():
    print("TRACK-2 incumbent probe, part A (artifact-only)")
    print("PYTHONHASHSEED=%s" % os.environ.get("PYTHONHASHSEED"))
    print()
    for name, run_dir in RUNS:
        timeline, born_at = load_context_timeline(run_dir)
        side = load_sidecar(run_dir)
        all_ticks = sorted(timeline)
        spell_of = {t: side[t]["situation_instance"]
                    for t in sorted(side)}
        spell_start = {}
        for t in sorted(side):
            si = spell_of[t]
            if si not in spell_start:
                spell_start[si] = t

        print("== %s  (run %s) ==" % (name, os.path.basename(run_dir)))
        births = [t for t in all_ticks if timeline[t][1] == "birth"]
        print("context events: %d ticks, %d births, %d matches"
              % (len(all_ticks), len(births),
                 len(all_ticks) - len(births)))

        inc_age_all, inc_age_mid, inc_age_bnd = [], [], []
        inc_tenure_mid = []
        active = None
        active_since = None
        n_no_incumbent = 0
        n_incumbent_born_prev = 0  # incumbent itself born on its tick
        for t in all_ticks:
            cid, kind = timeline[t]
            if kind == "birth":
                if active is None or active not in born_at:
                    n_no_incumbent += 1
                else:
                    age = t - born_at[active]
                    tenure = t - active_since
                    inc_age_all.append(age)
                    mid = (t in spell_of
                           and t - spell_start[spell_of[t]] > 1)
                    if mid:
                        inc_age_mid.append(age)
                        inc_tenure_mid.append(tenure)
                    else:
                        inc_age_bnd.append(age)
                    prev = timeline.get(t - 1)
                    if prev is not None and prev[1] == "birth":
                        n_incumbent_born_prev += 1
            if cid != active:
                active_since = t
            active = cid
        print("births with no aged incumbent (start / unborn id): %d"
              % n_no_incumbent)
        print("births whose incumbent was ITSELF born on the previous "
              "tick: %d (%.1f%%)"
              % (n_incumbent_born_prev,
                 100.0 * n_incumbent_born_prev / max(1, len(births))))
        summarize("incumbent age at ALL births", inc_age_all)
        summarize("incumbent age at MID-SPELL births (>=2 past spell "
                  "start)", inc_age_mid)
        summarize("incumbent age at boundary-adjacent births",
                  inc_age_bnd)
        summarize("incumbent TENURE length at mid-spell births",
                  inc_tenure_mid)
        print()
    print("done")


if __name__ == "__main__":
    sys.exit(main())
