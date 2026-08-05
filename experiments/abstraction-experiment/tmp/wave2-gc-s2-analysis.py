# Wave-2 run-owner analysis probe: wave2-gridcreatures-s2-as-written
# (gridcreatures, seed 2, 16000 ticks, as-written; manifest slot
# runs/wave2-gridcreatures-t16000-s2 launched under the task-directed
# run-id wave2-gridcreatures-s2-as-written).
# Run with PYTHONHASHSEED=0. Output is a run-owner narrative; the
# adversarial evaluator re-derives everything from artifacts (charter 2.4).
import json
import os
import sys
import collections

RUN = sys.argv[1] if len(sys.argv) > 1 else (
    "runs/wave2-gridcreatures-s2-as-written")
W = 2000  # census window (ticks)

# Wall model r5 for gridcreatures as-written (waves/wave2-manifest.json):
WALL_A = 0.03180
WALL_B = 3.727e-06
EXPECTED_WALL = 7465.0
WAVE1_DM_PER_1000 = 14574.0


def windows(t):
    return t // W


def main():
    ev_counts = collections.Counter()
    consol = collections.Counter()          # (tier, shape, starved)
    cert = collections.Counter()            # (tier?, state) per channel cert
    hoists = []                             # (tick, tier, fired_by)
    dissolutions = []                       # (tick, tier)
    devolves = []
    ctx_acq_by_win = collections.Counter()
    concept_acq_by_win = collections.Counter()
    full_merges = []
    prov_counts = collections.Counter()     # provenance per emitted channel
    prov_by_quarter = collections.Counter() # (quarter, provenance)
    rung_counts = collections.Counter()
    first_emit_chains = {}                  # chain_id -> has inherited on first emission
    last_tick = 0
    spawn_pairs_per_event = collections.Counter()

    path = os.path.join(RUN, "events.jsonl")
    with open(path) as f:
        for line in f:
            e = json.loads(line)
            ev = e.get("ev")
            ev_counts[ev] += 1
            t = e.get("tick", 0)
            last_tick = max(last_tick, t)
            if ev == "consolidation_fired":
                consol[(e.get("tier"), e.get("shape"),
                        bool(e.get("starved")))] += 1
                if e.get("shape") == "full_merge":
                    full_merges.append(e)
            elif ev == "pair_channel_certified":
                cert[(e.get("tier", "?"), e.get("state",
                      e.get("certificate", "?")))] += 1
            elif ev == "hoist":
                hoists.append((t, e.get("tier"), e.get("fired_by")))
            elif ev == "dissolution":
                dissolutions.append((t, e.get("tier")))
            elif ev == "devolve":
                devolves.append(t)
            elif ev == "context_acquired":
                ctx_acq_by_win[windows(t)] += 1
            elif ev == "fresh_child_born":
                concept_acq_by_win[windows(t)] += 1
            elif ev == "prediction_emitted":
                q = min(3, t * 4 // max(1, last_tick or 1))
                chs = e.get("channels", [])
                inh = False
                for c in chs:
                    p = c.get("provenance", "own")
                    prov_counts[p] += 1
                    if p == "inherited":
                        inh = True
                rung_counts[e.get("rung")] += 1
                cid = e.get("chain_id")
                if cid is not None and cid not in first_emit_chains:
                    first_emit_chains[cid] = inh

    obs = last_tick
    print("== RUN:", RUN)
    print("observed last tick:", obs)
    print()
    print("== EVENT CENSUS ==")
    for k, v in ev_counts.most_common():
        print("  {:8d} {}".format(v, k))

    print()
    print("== CONSOLIDATION SHAPES (tier, shape, starved) ==")
    for k in sorted(consol):
        print("  {} : {}".format(k, consol[k]))
    print("CERTIFIED FULL MERGES:",
          sum(v for (tier, shape, s), v in consol.items()
              if shape == "full_merge"))
    for e in full_merges[:20]:
        print("  full_merge:", json.dumps(e)[:300])

    print()
    print("== CHANNEL CERTIFICATES ==")
    for k in sorted(cert):
        print("  {} : {}".format(k, cert[k]))

    print()
    print("== HIERARCHY TIMELINE ==")
    c_hoists = [t for (t, tier, fb) in hoists if tier == "concept"]
    x_hoists = [t for (t, tier, fb) in hoists if tier == "context"]
    fired_by = collections.Counter(fb for (t, tier, fb) in hoists)
    print("first concept-tier hoist tick:",
          min(c_hoists) if c_hoists else None)
    print("first context-tier hoist tick:",
          min(x_hoists) if x_hoists else None)
    print("hoists by fired_by:", dict(fired_by))
    per_win = collections.Counter()
    for (t, tier, fb) in hoists:
        per_win[(windows(t), tier)] += 1
    dis_win = collections.Counter()
    for (t, tier) in dissolutions:
        dis_win[(windows(t), tier)] += 1
    dev_win = collections.Counter(windows(t) for t in devolves)
    print("window  hoists(concept/context)  dissol(concept/context)  devolves")
    for w in range(windows(obs) + 1):
        print("  [{:5d}-{:5d}) {:5d} {:5d}   {:5d} {:5d}   {:5d}".format(
            w * W, (w + 1) * W,
            per_win.get((w, "concept"), 0), per_win.get((w, "context"), 0),
            dis_win.get((w, "concept"), 0), dis_win.get((w, "context"), 0),
            dev_win.get(w, 0)))

    print()
    print("== ACQUISITION PER {}-TICK WINDOW ==".format(W))
    print("window  context_acquired  fresh_child_born")
    for w in range(windows(obs) + 1):
        print("  [{:5d}-{:5d}) {:6d} {:6d}".format(
            w * W, (w + 1) * W, ctx_acq_by_win.get(w, 0),
            concept_acq_by_win.get(w, 0)))

    print()
    print("== PREDICTION PROVENANCE ==")
    tot = sum(prov_counts.values())
    for k, v in prov_counts.most_common():
        print("  {:10s} {:8d}  ({:.4f})".format(str(k), v,
                                                v / max(1, tot)))
    print("rungs:", dict(rung_counts))
    n_first_inh = sum(1 for v in first_emit_chains.values() if v)
    print("chains w/ inherited channels on FIRST emission: {}/{}".format(
        n_first_inh, len(first_emit_chains)))

    print()
    print("== TIMING vs WALL MODEL (r5: s/t = a + b*M) ==")
    print("win_end  t/s  live_conc  live_ctx  rel_nodes  conc_par  ctx_par"
          "  M  pred_s/t  act_s/t")
    tpath = os.path.join(RUN, "timing.jsonl")
    tot_sec = 0.0
    rows = []
    if os.path.exists(tpath):
        with open(tpath) as f:
            for line in f:
                r = json.loads(line)
                rows.append(r)
                # seconds is PER-WINDOW (ticks_per_sec = window_ticks/seconds)
                tot_sec += r.get("seconds", 0.0)
        for r in rows:
            M = (r.get("live_concepts", 0) + r.get("live_contexts", 0)
                 + r.get("relationship_nodes", 0))
            act = r["seconds"] / max(1, r["window_ticks"])
            print("  {:6d} {:6.2f} {:7d} {:7d} {:9d} {:6d} {:6d} {:9d}"
                  " {:8.4f} {:8.4f}".format(
                      r["window_end_tick"], r["ticks_per_sec"],
                      r.get("live_concepts", 0), r.get("live_contexts", 0),
                      r.get("relationship_nodes", 0),
                      r.get("concept_parents", 0),
                      r.get("context_parents", 0), M,
                      WALL_A + WALL_B * M, act))
        if rows:
            print("cumulative wall seconds (sum of windows): {:.1f}".format(
                tot_sec))
            print("expected (manifest):", EXPECTED_WALL)
            dM = ((rows[-1].get("live_concepts", 0)
                   + rows[-1].get("live_contexts", 0)
                   + rows[-1].get("relationship_nodes", 0))
                  - (rows[0].get("live_concepts", 0)
                     + rows[0].get("live_contexts", 0)
                     + rows[0].get("relationship_nodes", 0))) / max(
                1, (rows[-1]["window_end_tick"]
                    - rows[0]["window_end_tick"]) / 1000.0)
            print("measured dM per 1000 ticks: {:.0f} (wave-1 basis {:.0f})"
                  .format(dM, WAVE1_DM_PER_1000))

    print()
    print("== ONTOLOGY END-STATE ==")
    opath = os.path.join(RUN, "ontology.json")
    if os.path.exists(opath):
        with open(opath) as f:
            onto = json.load(f)
        if isinstance(onto, dict):
            for key in sorted(onto.keys()):
                v = onto[key]
                if isinstance(v, list):
                    print("  {}: {} entries".format(key, len(v)))
                elif isinstance(v, (int, float, str)):
                    print("  {}: {}".format(key, v))
    print()
    print("TRUNCATION-NOTE.md present:",
          os.path.exists(os.path.join(RUN, "TRUNCATION-NOTE.md")))


if __name__ == "__main__":
    main()
