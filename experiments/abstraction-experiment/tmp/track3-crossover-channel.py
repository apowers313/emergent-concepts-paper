# Track 3(b) follow-up: channel-controlled comparison of treated
# own/inherited emissions vs the flat twin on the SAME (tick, object,
# channel) rows -- removes channel-mix and phase confounds entirely.
# Also: per-channel scale calibration of own vs twin emissions.
import os
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)

from src.kpi import RunBundle, learner_pred_outcomes  # noqa: E402

PAIRS = [
    ("runs/wave2-objectworld-t10000-s1", "runs/wave2-objectworld-s1-b-flat"),
    ("runs/wave2-gridcreatures-t16000-s1",
     "runs/wave2-gridcreatures-t16000-s1-bflat"),
]


def scales_and_status(bundle):
    """(tick, chn) -> (pred_scale, provenance, holder) from emissions
    joined to resolutions; plus per-row |obs - pred|."""
    open_p = {}
    rows = {}
    for ev in bundle.events:
        if ev["ev"] == "prediction_emitted":
            open_p[ev["chain_id"]] = {c["type"]: c
                                      for c in ev.get("channels", [])}
        elif ev["ev"] == "prediction_resolved":
            em = open_p.pop(ev["chain_id"], {})
            for ch in ev["channels"]:
                if ch["status"] == "expired":
                    continue
                e = em.get(ch["type"], {})
                rows[(ev["tick"], ev["chain_id"], ch["type"])] = {
                    "ok": ch["status"] == "confirmed",
                    "prov": e.get("provenance", "own"),
                    "scale": e.get("pred_scale"),
                    "pred": e.get("predicted_delta"),
                    "obs": ch.get("observed_delta"),
                }
    return rows


for rd, td in PAIRS:
    print("=" * 72)
    print("RUN %s" % rd)
    b = RunBundle(os.path.join(BASE, rd))
    tw = RunBundle(os.path.join(BASE, td))
    a_out = learner_pred_outcomes(b)
    t_out = learner_pred_outcomes(tw)
    shared = set(a_out) & set(t_out)
    print("  matched rows: %d" % len(shared))
    # per channel x treated-provenance: treated vs twin success on the
    # exact same rows
    cell = defaultdict(lambda: [0, 0, 0])  # (chn, prov) -> a_ok, t_ok, n
    for k in shared:
        tick, obj, chn = k
        prov = a_out[k].get("provenance") or "own"
        c = cell[(chn, prov)]
        c[0] += int(a_out[k]["ok"])
        c[1] += int(t_out[k]["ok"])
        c[2] += 1
    print("  channel x provenance (matched rows; treated vs twin):")
    for (chn, prov) in sorted(cell):
        a_ok, t_ok, n = cell[(chn, prov)]
        if n < 200:
            continue
        flag = " <<<" if (t_ok - a_ok) > 0.01 * n else ""
        print("   %-12s %-10s n=%6d treated %.3f twin %.3f%s"
              % (chn, prov, n, a_ok / float(n), t_ok / float(n), flag))
    # scale calibration: |obs| vs emitted scale for own rows, per chn
    a_rows = scales_and_status(b)
    t_rows = scales_and_status(tw)
    stat = defaultdict(lambda: [0.0, 0.0, 0])  # (chn, src) ->
    for rows, src in ((a_rows, "treated-own"), (t_rows, "twin")):
        for (tick, chain, chn), v in rows.items():
            if src == "treated-own" and v["prov"] != "own":
                continue
            if v["scale"] is None or v["obs"] is None:
                continue
            err = abs((v["obs"] or 0.0) - (v["pred"] or 0.0))
            s = stat[(chn, src)]
            s[0] += err
            s[1] += v["scale"]
            s[2] += 1
    print("  scale calibration (mean |obs-pred| vs mean emitted "
          "scale):")
    for (chn, src) in sorted(stat):
        e, sc, n = stat[(chn, src)]
        if n < 200:
            continue
        print("   %-12s %-12s n=%6d mean-err %.4f mean-scale %.4f "
              "ratio %.2f" % (chn, src, n, e / n, sc / n,
                              (e / n) / (sc / n + 1e-12)))
