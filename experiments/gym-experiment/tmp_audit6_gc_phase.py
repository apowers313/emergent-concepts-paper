"""Round-6 mechanism audit probe (item 3): the GC context lock's
phase-conditioned prediction cost, decomposed at the mechanism level.

From events.jsonl + truth.jsonl only (independent of analysis.py):
  (1) re-derive the final-quarter per-channel x phase success table
      (verifies the R6-RO-GC1-4 / analysis numbers);
  (2) emission-context census by phase: which context ids served day vs
      night emissions (the blob evidence -- same (C,K) keys straddle
      phases);
  (3) failure anatomy for the speed channel on phase-dependent kinds:
      predicted vs observed delta distributions by phase, and the share
      of night failures where the observed delta sits nearer the
      night-mode median than the emitted prediction (what a
      phase-split transform would have centered on);
  (4) per-(kind) speed transform pooling: for the top concept serving
      each phase-dependent kind, the (context,type)-keyed speed
      transforms in ontology.json -- how many distinct context keys,
      and their NG means vs the day/night observed-delta medians.
ASCII only, read-only. Usage: python3 tmp_audit6_gc_phase.py <run-id>
"""

import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")

MOVING = ("speed", "tint", "size")


def load_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def median(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else float("nan")


def main(run):
    d = os.path.join(RUNS, run)
    phase_at = {}
    kind_at = {}   # (tick, token_idx) -> kind
    for t in load_jsonl(os.path.join(d, "truth.jsonl")):
        lab = t.get("context_label") or t.get("situation") or ""
        phase_at[t["tick"]] = lab.split("-")[0] if lab else "?"
        for tok in t["tokens"]:
            kind_at[(t["tick"], tok["idx"])] = tok["object_id"].split("#")[0]
    last_tick = max(phase_at)
    q0 = last_tick - last_tick // 4

    open_em = {}          # chain -> emission event
    chain_kind = {}       # chain -> kind at last commit tick
    rows = []             # resolved channel rows
    for e in load_jsonl(os.path.join(d, "events.jsonl")):
        ev = e["ev"]
        if ev in ("match_committed", "novelty_won"):
            k = kind_at.get((e["tick"], e["token_idx"]))
            if k is not None:
                chain_kind[e["chain_id"]] = k
        elif ev == "prediction_emitted":
            open_em[e["chain_id"]] = e
        elif ev == "prediction_resolved":
            em = open_em.pop(e["chain_id"], None)
            if em is None or em["tick"] != e["tick"] - 1:
                continue
            ph = phase_at.get(em["tick"], "?")
            kd = chain_kind.get(e["chain_id"], "?")
            pred = {c["type"]: c for c in em["channels"]}
            for c in e["channels"]:
                if c["status"] == "expired":
                    continue
                pc = pred.get(c["type"])
                rows.append((e["tick"], em["tick"], ph, kd, c["type"],
                             c["status"], c.get("observed_delta"),
                             pc["predicted_delta"] if pc else None,
                             em["context_id"], em["concept_id"],
                             em["rung"]))

    fq = [r for r in rows if r[0] > q0]
    print("run", run, " resolved rows:", len(rows), " final-quarter:",
          len(fq), " (q start tick %d)" % q0)

    # (1) per-channel x phase success, final quarter
    agg = defaultdict(lambda: [0, 0])
    for r in fq:
        a = agg[(r[4], r[2])]
        a[0] += 1
        a[1] += 1 if r[5] == "confirmed" else 0
    print("-- (1) final-quarter success by channel x phase --")
    for (ch, ph), (n, c) in sorted(agg.items()):
        if ch in MOVING or n > 500:
            print("   %-8s %-6s n=%-6d success=%.3f" % (ch, ph, n, c / n))

    # (2) emission-context census by phase (speed rows, whole run)
    ctx_ph = defaultdict(Counter)
    for r in rows:
        if r[4] == "speed":
            ctx_ph[r[8]][r[2]] += 1
    both = sum(1 for k, c in ctx_ph.items()
               if len([p for p in c.values() if p >= 20]) >= 2)
    print("-- (2) contexts serving speed emissions: %d; serving BOTH "
          "phases >=20 rows: %d --" % (len(ctx_ph), both))
    for k, c in sorted(ctx_ph.items(), key=lambda kv: -sum(kv[1].values()))[:6]:
        print("   ctx %-4s %s" % (k, dict(c)))

    # (3) failure anatomy: speed on phase-dependent kinds, final quarter
    print("-- (3) speed failure anatomy (final quarter) --")
    for kd in ("skit", "snapper", "burrower", "fuzzit", "warden"):
        sub = [r for r in fq if r[3] == kd and r[4] == "speed"]
        if not sub:
            print("   %-9s no final-quarter speed rows" % kd)
            continue
        for ph in ("day", "night"):
            ss = [r for r in sub if r[2] == ph]
            if not ss:
                continue
            obs = [r[6] for r in ss]
            prd = [r[7] for r in ss if r[7] is not None]
            fails = [r for r in ss if r[5] == "failed"]
            night_mode = median([r[6] for r in ss if r[5] == "failed"]) \
                if fails else None
            nearer = 0
            if fails and night_mode is not None:
                for r in fails:
                    if r[7] is not None and abs(r[6] - night_mode) < \
                            abs(r[6] - r[7]):
                        nearer += 1
            print("   %-9s %-6s n=%-5d success=%.3f obs_med=%+.4f "
                  "pred_med=%+.4f fail_obs_med=%s "
                  "fails_nearer_fail_mode=%s"
                  % (kd, ph, len(ss),
                     sum(1 for r in ss if r[5] == "confirmed") / len(ss),
                     median(obs), median(prd),
                     ("%+.4f" % night_mode) if night_mode is not None
                     else "-",
                     ("%d/%d" % (nearer, len(fails))) if fails else "-"))

    # (4) speed-transform pooling on the concepts serving each kind
    onto = json.load(open(os.path.join(d, "ontology.json")))
    kind_concepts = defaultdict(Counter)
    for r in rows:
        if r[4] == "speed":
            kind_concepts[r[3]][r[9]] += 1
    print("-- (4) (context,type)-keyed speed transforms on top concepts --")
    for kd in ("skit", "snapper", "burrower", "fuzzit", "warden"):
        for cid, nn in kind_concepts.get(kd, Counter()).most_common(2):
            con = onto["concepts"].get(str(cid))
            if con is None:
                continue
            trs = []
            for key, tr in (con.get("transforms") or {}).items():
                if "speed" in key:
                    ng = (tr.get("channels") or {}).get("speed") or {}
                    trs.append((key, round(ng.get("mu", float("nan")), 4),
                                round(tr.get("presence", {}).get("a", 0)
                                      + tr.get("presence", {}).get("b", 0),
                                      1)))
            obs_day = median([r[6] for r in rows if r[9] == cid
                              and r[4] == "speed" and r[2] == "day"])
            obs_night = median([r[6] for r in rows if r[9] == cid
                                and r[4] == "speed" and r[2] == "night"])
            print("   %-9s concept %-4d speed-rows=%-6d day_obs_med=%+.4f "
                  "night_obs_med=%+.4f" % (kd, cid, nn, obs_day, obs_night))
            for key, mu, mass in sorted(trs, key=lambda x: -x[2])[:4]:
                print("        transform %-24s ng_mu=%+.4f mass=%.1f"
                      % (key, mu, mass))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "r6-gridcreatures-s1")
