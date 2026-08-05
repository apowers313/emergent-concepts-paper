# Wave-2 run-owner analysis probe for runs/wave2-mule-t20000-s1.
# Read-only over retained artifacts (events.jsonl, timing.jsonl,
# ontology.json). Output: runs/wave2-mule-t20000-s1/wave-probes.txt
# Run with PYTHONHASHSEED=0. ASCII only. Diagnostic narrative only --
# verdicts come from src.kpi (charter 2.4: run-owner summaries are
# never evidence).
import json
import os
import sys
import collections

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "wave2-mule-t20000-s1")
OUT = os.path.join(RUN, "wave-probes.txt")
WIN = 2500

lines = []


def p(s=""):
    lines.append(s)
    print(s)


def main():
    events_path = os.path.join(RUN, "events.jsonl")
    # streaming tallies
    consol = collections.Counter()          # (tier, shape, starved)
    consol_timeline = []                    # (tick, tier, shape, starved)
    hoists = []                             # (tick, tier, parent_id)
    dissolutions = []                       # (tick, tier, parent, child)
    devolves = 0
    cert = collections.Counter()            # (state)
    cert_half = collections.Counter()       # (half, state)
    div_small = 0                           # DIVERGENT certified at <=12 events
    div_onesided = 0                        # DIVERGENT with one empty stream
    div_ticks_small = []
    nominated = collections.Counter()       # window -> n
    reopens = 0
    closed = collections.Counter()          # reason
    emis_prov = collections.Counter()       # provenance -> channel emissions
    emis_prov_q = collections.Counter()     # (quarter, provenance)
    rung = collections.Counter()            # primary rung of emission
    first_emit_inherited = 0
    first_emit_chains = set()
    chains_seen = set()
    ctx_acq = collections.Counter()         # window -> n
    struct_win = collections.Counter()      # (window, ev)
    last_tick = 0
    merge_test = collections.Counter()

    with open(events_path) as f:
        for line in f:
            e = json.loads(line)
            ev = e.get("ev")
            t = e.get("tick", 0)
            if t > last_tick:
                last_tick = t
            w = t // WIN
            if ev == "consolidation_fired":
                key = (e["tier"], e["shape"], bool(e.get("starved")))
                consol[key] += 1
                consol_timeline.append(
                    (t, e["tier"], e["shape"], bool(e.get("starved"))))
            elif ev == "hoist":
                hoists.append((t, e.get("tier"), e.get("parent_id")))
                struct_win[(w, "hoist")] += 1
            elif ev == "dissolution":
                dissolutions.append((t, e.get("tier"), e.get("parent_id"),
                                     e.get("child_id")))
                struct_win[(w, "dissolution")] += 1
                if e.get("devolved_parent_id") is not None:
                    devolves += 1
            elif ev == "pair_channel_certified":
                st = e["state"]
                cert[st] += 1
                cert_half[(0 if t <= 10000 else 1, st)] += 1
                if st == "DIVERGENT":
                    na, nb = e.get("n_events_a", 0), e.get("n_events_b", 0)
                    if na + nb <= 12:
                        div_small += 1
                        if len(div_ticks_small) < 12:
                            div_ticks_small.append(
                                (t, e.get("a_id"), e.get("b_id"),
                                 e.get("channel"), na, nb))
                    if na == 0 or nb == 0:
                        div_onesided += 1
            elif ev == "pair_nominated":
                nominated[w] += 1
                if e.get("reopen_count", 0) > 0:
                    reopens += 1
            elif ev == "pair_monitor_closed":
                closed[e.get("reason")] += 1
            elif ev == "prediction_emitted":
                rung[e.get("rung")] += 1
                q = min(3, t * 4 // max(last_tick, 20000))
                ch_first = None
                inh = False
                for ch in e.get("channels", []):
                    prov = ch.get("provenance", "own")
                    emis_prov[prov] += 1
                    emis_prov_q[(q, prov)] += 1
                    if prov == "inherited":
                        inh = True
                cid = e.get("chain_id")
                if cid is not None and cid not in chains_seen:
                    chains_seen.add(cid)
                    if inh:
                        first_emit_chains.add(cid)
            elif ev == "context_acquired":
                ctx_acq[w] += 1
            elif ev == "merge_test":
                merge_test[(e.get("verdict"), e.get("tier"))] += 1
            elif ev in ("adoption", "eviction", "channel_hoisted",
                        "fresh_child_born", "override_born",
                        "override_retired", "bifurcation",
                        "rearbitration", "novelty_won"):
                struct_win[(w, ev)] += 1

    p("== wave2-mule-t20000-s1 run-owner probe ==")
    p("last_tick %d (configured 20000)" % last_tick)
    p("")

    p("== Qa: consolidation shape census (tier, shape, starved) ==")
    full_merges = 0
    for (tier, shape, starved), n in sorted(consol.items()):
        p("  %s:%s%s = %d" % (tier, shape,
                              " [starved]" if starved else "", n))
        if shape == "full_merge":
            full_merges += n
    p("  CERTIFIED FULL MERGES: %d" % full_merges)
    fm = [c for c in consol_timeline if c[2] == "full_merge"]
    for c in fm[:20]:
        p("    full_merge at tick %d tier %s starved=%s" %
          (c[0], c[1], c[3]))
    p("  consolidation timeline (first 15): %s" %
      consol_timeline[:15])
    p("  consolidation timeline (last 10): %s" %
      consol_timeline[-10:])
    halves = collections.Counter()
    for (t, tier, shape, sv) in consol_timeline:
        halves[(0 if t <= 10000 else 1, tier, shape)] += 1
    p("  by half: %s" % dict(halves))
    p("")

    p("== pair monitors ==")
    p("  nominated per %d-tick window: %s" %
      (WIN, [nominated.get(i, 0) for i in range(0, 20000 // WIN)]))
    p("  reopens (FILL-5, reopen_count>0 nominations): %d" % reopens)
    p("  closed reasons: %s" % dict(closed))
    p("  channel certifications: %s" % dict(cert))
    p("  by half: %s" % dict(cert_half))
    p("  DIVERGENT certified at n_a+n_b<=12: %d ; one-sided (a or b empty): %d"
      % (div_small, div_onesided))
    p("  early-DIVERGENT samples (tick,a,b,channel,na,nb): %s" %
      div_ticks_small)
    p("  merge_test verdicts: %s" % dict(merge_test))
    p("")

    p("== Qb: hierarchy formation timeline ==")
    ch = [h for h in hoists if h[1] == "concept"]
    cx = [h for h in hoists if h[1] == "context"]
    p("  concept-tier hoists: %d, first at tick %s, last at %s" %
      (len(ch), ch[0][0] if ch else None, ch[-1][0] if ch else None))
    p("  context-tier hoists: %d, first at tick %s" %
      (len(cx), cx[0][0] if cx else None))
    p("  dissolutions: %d (%d devolve-emitting); first 5: %s" %
      (len(dissolutions), devolves, dissolutions[:5]))
    p("  hoists per window: %s" %
      [sum(1 for h in hoists if h[0] // WIN == i)
       for i in range(0, 20000 // WIN)])
    p("  dissolutions per window: %s" %
      [sum(1 for d in dissolutions if d[0] // WIN == i)
       for i in range(0, 20000 // WIN)])

    timing = []
    with open(os.path.join(RUN, "timing.jsonl")) as f:
        seen = set()
        for line in f:
            r = json.loads(line)
            if r["window_end_tick"] in seen:
                continue
            seen.add(r["window_end_tick"])
            timing.append(r)
    p("  concept_parents by 1000-tick window: %s" %
      [r["concept_parents"] for r in timing])
    p("  context_parents by window: %s" %
      [r["context_parents"] for r in timing])
    p("  live_concepts by window: %s" %
      [r["live_concepts"] for r in timing])
    p("  live_contexts by window: %s" %
      [r["live_contexts"] for r in timing])

    onto_path = os.path.join(RUN, "ontology.json")
    if os.path.exists(onto_path):
        o = json.load(open(onto_path))
        cons = o.get("concepts", {})
        parents = set()
        for cid, c in cons.items():
            pl = c.get("parent_link")
            if pl:
                parents.add(pl.get("parent_id"))
        live_parents = [pid for pid in parents if str(pid) in cons]
        p("  END STATE: %d live concepts; %d distinct parent ids "
          "referenced; %d of them live" %
          (len(cons), len(parents), len(live_parents)))
        ctxs = o.get("contexts", {})
        cparents = set()
        for cid, c in ctxs.items():
            pl = c.get("parent_link")
            if pl:
                cparents.add(pl.get("parent_id"))
        p("  END STATE contexts: %d live; %d parent ids referenced" %
          (len(ctxs), len(cparents)))
    p("")

    p("== inheritance (FILL-36/W10) ==")
    tot = sum(emis_prov.values())
    p("  channel emissions by provenance: %s (total %d)" %
      (dict(emis_prov), tot))
    if tot:
        p("  inherited share: %.4f" %
          (emis_prov.get("inherited", 0) / tot))
    p("  by quarter (q, prov): %s" % dict(emis_prov_q))
    p("  primary rung census: %s" % dict(rung))
    p("  chains with inherited channels on FIRST emission: %d / %d" %
      (len(first_emit_chains), len(chains_seen)))
    p("")

    p("== context tier ==")
    p("  context_acquired per window: %s" %
      [ctx_acq.get(i, 0) for i in range(0, 20000 // WIN)])
    p("  (live_contexts trajectory above)")
    p("")

    p("== structural events per %d-tick window ==" % WIN)
    evs = sorted(set(k[1] for k in struct_win))
    p("  win " + " ".join(evs))
    for i in range(0, 20000 // WIN):
        p("  %d " % i + " ".join(
            str(struct_win.get((i, ev), 0)) for ev in evs))
    p("")

    p("== cost vs wall model (r5: sec/tick = a + b*M, "
      "M = live_concepts + live_contexts + relationship_nodes; "
      "mule fit a=-0.04886 b=7.670e-04; planned wall 7839 s) ==")
    a, b = -0.04886344434400373, 0.0007669697082491399
    tot_wall = 0.0
    p("  win_end  M  spt_actual  spt_model  tps")
    for r in timing:
        M = (r["live_concepts"] + r["live_contexts"]
             + r["relationship_nodes"])
        spt = r["seconds"] / r["window_ticks"]
        tot_wall += r["seconds"]
        p("  %6d %5d  %8.4f  %8.4f  %6.2f" %
          (r["window_end_tick"], M, spt, max(a + b * M, 0.0),
           r["ticks_per_sec"]))
    p("  total wall (sum of windows): %.0f s (planned 7839 s, "
      "cap 10800 s)" % tot_wall)
    p("  live_transforms by window: %s" %
      [r["live_transforms"] for r in timing])
    p("  relationship_nodes by window: %s" %
      [r["relationship_nodes"] for r in timing])

    with open(OUT, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\nwritten: " + OUT)


if __name__ == "__main__":
    sys.exit(main())
