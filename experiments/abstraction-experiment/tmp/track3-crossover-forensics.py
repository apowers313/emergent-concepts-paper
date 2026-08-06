# Track 3(b) late-crossover forensics (final-report 3.4) on wave-2
# twinned runs.  Splits per-case success curves by provenance and by
# holder (inherited-source) kind purity; tests the three suspects:
#   (i)  handoff -- own-provenance rows degrade after override births
#   (ii) wrong parents -- deficit concentrated under impure holders
#   (iii) resampling -- inherited tier bad from the first encounter
# Read-only over run artifacts; reuses the KPI joins.
import os
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

from src.kpi import (RunBundle, learner_pred_outcomes,  # noqa: E402
                     _first_resolved_by_case)
from src import analysis as an  # noqa: E402

PAIRS = [
    ("runs/wave2-objectworld-t10000-s1", "runs/wave2-objectworld-s1-b-flat"),
    ("runs/wave2-gridcreatures-t16000-s1",
     "runs/wave2-gridcreatures-t16000-s1-bflat"),
]

BUCKETS = [(1, 1), (2, 5), (6, 20), (21, 80), (81, 10 ** 9)]


def bucket_of(n):
    for lo, hi in BUCKETS:
        if lo <= n <= hi:
            return "%d-%s" % (lo, hi if hi < 10 ** 9 else "inf")
    return "?"


def cases_of(bundle):
    kind_first, cases = {}, {}
    for obj, spans in sorted(bundle.encounters.items(),
                             key=lambda kv: kv[1][0][0]):
        kd = bundle.attendance["kind_of"][obj]
        t0 = spans[0][0]
        if kd in kind_first and kind_first[kd] < t0:
            cases[obj] = t0
        kind_first[kd] = min(kind_first.get(kd, t0), t0)
    return cases


def run(run_dir, twin_dir):
    print("=" * 72)
    print("RUN %s vs %s" % (run_dir, twin_dir))
    b = RunBundle(os.path.join(BASE, run_dir))
    tw = RunBundle(os.path.join(BASE, twin_dir))
    moving = set(an.persistence_baseline(b.run_dir)["moving_channels"])
    cases = cases_of(b)
    learner = learner_pred_outcomes(b)
    t_out = learner_pred_outcomes(tw)
    l_cases = _first_resolved_by_case(learner, cases, moving)
    t_cases = _first_resolved_by_case(t_out, cases, moving)
    print("  transfer cases: %d  moving channels: %s"
          % (len(cases), sorted(moving)))

    # -- paired per-n curve (K25(iii) grain) + provenance split -------
    paired = defaultdict(lambda: [0, 0, 0, 0])  # bucket -> a,b,onlya,onlyb
    prov_curve = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    twin_curve = defaultdict(lambda: [0, 0])
    for obj in cases:
        lr, tr = l_cases.get(obj, []), t_cases.get(obj, [])
        for i in range(max(len(lr), len(tr))):
            bk = bucket_of(i + 1)
            if i < len(lr):
                _, chn, ok, prov = lr[i]
                pc = prov_curve[bk][prov or "own"]
                pc[0] += int(ok)
                pc[1] += 1
            if i < len(tr):
                tc = twin_curve[bk]
                tc[0] += int(tr[i][2])
                tc[1] += 1
            if i < len(lr) and i < len(tr):
                a, c = lr[i][2], tr[i][2]
                row = paired[bk]
                row[0] += int(a)
                row[1] += int(c)
                row[2] += int(a and not c)
                row[3] += int(c and not a)
    print("  paired curve (treated vs flat twin), per encounter-index "
          "bucket:")
    for lo, hi in BUCKETS:
        bk = bucket_of(lo)
        a, c, n01, n10 = paired[bk]
        tot = prov_curve[bk]
        n_tot = sum(v[1] for v in tot.values())
        if n_tot == 0:
            continue
        print("   n=%-7s treated %5d ok / twin %5d ok "
              "(treated-only-ok %4d vs twin-only-ok %4d)"
              % (bk, a, c, n01, n10))
        for prov in sorted(tot):
            ok, n = tot[prov]
            print("      %-10s %6d rows, success %.3f"
                  % (prov, n, ok / float(n)))
        tok, tn = twin_curve[bk]
        if tn:
            print("      twin-all   %6d rows, success %.3f"
                  % (tn, tok / float(tn)))

    # -- (ii) holder purity: inherited emissions by holder ------------
    # holder purity = fraction of the holder's inherited-provenance
    # resolved rows (all objects) whose object kind == the holder's
    # modal kind.  Deficit concentration = late-bucket success under
    # impure vs pure holders.
    kind_of = b.attendance["kind_of"]
    hold_rows = defaultdict(list)  # holder -> [(obj_kind, ok, n_idx)]
    idx_of = {}
    for obj in cases:
        for i, (tick, chn, ok, prov) in enumerate(l_cases.get(obj, [])):
            idx_of[(tick, obj, chn)] = i + 1
    for (tick, obj, chn), v in learner.items():
        if v.get("provenance") != "inherited":
            continue
        h = v.get("holder_id")
        if h is None:
            continue
        hold_rows[h].append((kind_of.get(obj, "?"), v["ok"],
                             idx_of.get((tick, obj, chn))))
    pure_late = [0, 0]
    impure_late = [0, 0]
    n_pure = n_impure = 0
    for h, rows in hold_rows.items():
        kinds = defaultdict(int)
        for kd, _, _ in rows:
            kinds[kd] += 1
        modal = max(kinds.values())
        purity = modal / float(len(rows))
        late = [(ok) for _, ok, ni in rows if ni is not None and ni > 5]
        tgt = pure_late if purity >= 0.9 else impure_late
        if purity >= 0.9:
            n_pure += 1
        else:
            n_impure += 1
        tgt[0] += sum(late)
        tgt[1] += len(late)
    print("  (ii) inherited emissions by holder purity (>=0.9 modal "
          "kind = pure): %d pure / %d impure holders" % (n_pure, n_impure))
    for name, (ok, n) in (("pure", pure_late), ("impure", impure_late)):
        if n:
            print("      late (n>5) inherited success under %-6s "
                  "holders: %.3f (%d rows)" % (name, ok / float(n), n))

    # -- (i) handoff: own-provenance success around override births ---
    ov_births = defaultdict(list)  # (concept, chan) -> [ticks]
    for ev in b.events:
        if ev["ev"] == "override_born" and ev.get("tier") == "concept":
            ch = ev["channel"]
            ch = ch[2:] if ch.startswith("t:") else ch
            ov_births[(ev["child_id"], ch)].append(ev["tick"])
    # need emitting concept per resolved row: rebuild from events
    emit_concept = {}
    open_c = {}
    for ev in b.events:
        if ev["ev"] == "prediction_emitted":
            open_c[ev["chain_id"]] = ev["concept_id"]
        elif ev["ev"] == "prediction_resolved":
            cid = open_c.pop(ev["chain_id"], None)
            if cid is not None:
                for ch in ev["channels"]:
                    emit_concept[(ev["tick"], ch["type"])] = cid
    pre = [0, 0]
    post = [0, 0]
    for (tick, obj, chn), v in learner.items():
        if v.get("provenance") != "own":
            continue
        cid = emit_concept.get((tick, chn))
        if cid is None:
            continue
        births = ov_births.get((cid, chn))
        if not births:
            continue
        first_b = min(births)
        tgt = post if tick >= first_b else pre
        tgt[0] += int(v["ok"])
        tgt[1] += 1
    print("  (i) own-provenance success on override-born (concept, "
          "channel) pairs:")
    for name, (ok, n) in (("before birth", pre), ("after birth", post)):
        if n:
            print("      %-13s %.3f (%d rows)" % (name, ok / float(n), n))
    # inherited success on the SAME (concept,channel) before the birth
    inh_pre = [0, 0]
    inh_post = [0, 0]
    for (tick, obj, chn), v in learner.items():
        if v.get("provenance") != "inherited":
            continue
        cid = emit_concept.get((tick, chn))
        if cid is None or (cid, chn) not in ov_births:
            continue
        first_b = min(ov_births[(cid, chn)])
        tgt = inh_post if tick >= first_b else inh_pre
        tgt[0] += int(v["ok"])
        tgt[1] += 1
    for name, (ok, n) in (("inh before", inh_pre),
                          ("inh after", inh_post)):
        if n:
            print("      %-13s %.3f (%d rows)" % (name, ok / float(n), n))
    # override birth timing: evidence_n at birth
    ev_ns = [ev.get("evidence_n", 0) for ev in b.events
             if ev["ev"] == "override_born"
             and ev.get("tier") == "concept"]
    if ev_ns:
        ev_ns.sort()
        print("      override births n=%d, evidence_n p10/p50/p90: "
              "%d / %d / %d" % (len(ev_ns), ev_ns[len(ev_ns) // 10],
                                ev_ns[len(ev_ns) // 2],
                                ev_ns[9 * len(ev_ns) // 10]))

    # -- (iii) provenance mix over run phase (all resolved rows) ------
    span = b.span
    phase = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for (tick, obj, chn), v in learner.items():
        q = min(3, int(4 * (tick - 1) / max(span, 1)))
        pc = phase[q][v.get("provenance") or "own"]
        pc[0] += int(v["ok"])
        pc[1] += 1
    tw_phase = defaultdict(lambda: [0, 0])
    for (tick, obj, chn), v in t_out.items():
        q = min(3, int(4 * (tick - 1) / max(span, 1)))
        tw_phase[q][0] += int(v["ok"])
        tw_phase[q][1] += 1
    print("  (iii) success by run quarter and provenance (ALL rows):")
    for q in range(4):
        row = phase[q]
        parts = []
        for prov in sorted(row):
            ok, n = row[prov]
            parts.append("%s %.3f (%d)" % (prov, ok / float(n), n))
        tok, tn = tw_phase[q]
        tws = " | twin %.3f (%d)" % (tok / float(tn), tn) if tn else ""
        print("      Q%d: %s%s" % (q + 1, "; ".join(parts), tws))


for rd, td in PAIRS:
    run(rd, td)
