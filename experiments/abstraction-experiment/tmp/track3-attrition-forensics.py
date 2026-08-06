# Track 3(a) per-event attrition forensics on wave-2 artifacts.
# Why is the modal monitor closure member_dead/retired instead of a
# verdict?  Classify decay pacing vs nomination timing vs lifecycle
# events not feeding the pool.  Read-only over events.jsonl.
import json
import os
import sys
from collections import Counter, defaultdict

RUNS = sys.argv[1:] or [
    "runs/wave2-gridcreatures-t16000-s1",
    "runs/wave2-threetier-t100000-s1",
    "runs/wave2-mule-t20000-s1",
]
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pct(n, d):
    return "%.1f%%" % (100.0 * n / d) if d else "n/a"


def forensicate(run):
    path = os.path.join(BASE, run, "events.jsonl")
    # live[(tier, a, b)] = episode dict; closed = list of episodes
    live = {}
    closed = []
    n_open = 0

    def key(e):
        return (e["tier"], e["a_id"], e["b_id"])

    def skey(e):
        return (e["tier"], min(e["a_id"], e["b_id"]),
                max(e["a_id"], e["b_id"]))

    with open(path) as f:
        for line in f:
            ev = line[:40]
            if '"pair_' not in ev and '"consolidation_fired"' not in ev:
                continue
            e = json.loads(line)
            t = e["ev"]
            if t == "pair_nominated":
                n_open += 1
                ep = {"nom": e["tick"], "route": e["route"],
                      "reopen": e["reopen_count"],
                      "diss": e.get("dissolution_monitor", False),
                      "certs": [], "armed": None, "armed_starved": None,
                      "exec_fired": []}
                live[key(e)] = ep
                live.setdefault(skey(e), ep)
            elif t == "pair_channel_certified":
                ep = live.get(key(e)) or live.get(skey(e))
                if ep is not None:
                    ep["certs"].append((e["tick"], e["channel"],
                                        e["state"]))
            elif t == "consolidation_fired":
                ep = live.get(key(e)) or live.get(skey(e))
                if ep is not None:
                    if e["shape"] == "deferred":
                        if ep["armed"] is None:
                            ep["armed"] = e["tick"]
                            ep["armed_starved"] = e["starved"]
                    else:
                        ep["exec_fired"].append((e["tick"], e["shape"]))
            elif t == "pair_monitor_closed":
                ep = live.pop(key(e), None)
                if ep is None:
                    ep = live.pop(skey(e), None)
                else:
                    live.pop(skey(e), None)
                if ep is None:
                    ep = {"nom": None, "route": "?", "reopen": 0,
                          "diss": False, "certs": [], "armed": None,
                          "armed_starved": None, "exec_fired": []}
                ep["close"] = e["tick"]
                ep["reason"] = e["reason"]
                ep["tier"] = e["tier"]
                ep["na"] = e["n_events_a"]
                ep["nb"] = e["n_events_b"]
                closed.append(ep)

    print("=" * 72)
    print("RUN %s" % run)
    print("  nominations %d  closures %d  still-open %d"
          % (n_open, len(closed), n_open - len(closed)))
    for tier in ("concept", "context"):
        eps = [ep for ep in closed if ep["tier"] == tier]
        if not eps:
            continue
        print("-- tier %s: %d closures" % (tier, len(eps)))
        by_reason = Counter(ep["reason"] for ep in eps)
        for r, n in by_reason.most_common():
            print("   %-16s %6d  (%s)" % (r, n, pct(n, len(eps))))
        ret = [ep for ep in eps if ep["reason"] == "retired"]
        if not ret:
            continue
        one = [ep for ep in ret if (ep["na"] == 0) != (ep["nb"] == 0)]
        two = [ep for ep in ret if ep["na"] > 0 and ep["nb"] > 0]
        print("   RETIRED anatomy (n=%d):" % len(ret))
        print("     one-sided (SM-22 starved shape): %d (%s)"
              % (len(one), pct(len(one), len(ret))))
        print("     two-sided:                       %d (%s)"
              % (len(two), pct(len(two), len(ret))))
        armed = [ep for ep in ret if ep["armed"] is not None]
        armed_nstarved = [ep for ep in armed if not ep["armed_starved"]]
        print("     ARMED at retirement (boundary-crossed, deferred): "
              "%d (%s); of these non-starved %d"
              % (len(armed), pct(len(armed), len(ret)),
                 len(armed_nstarved)))
        certd = [ep for ep in ret if ep["certs"]]
        print("     >=1 channel certificate at retirement: %d (%s)"
              % (len(certd), pct(len(certd), len(ret))))
        allc = Counter()
        for ep in ret:
            st = Counter(s for (_, _, s) in ep["certs"])
            if not ep["certs"]:
                allc["no_certs"] += 1
            elif st.get("DIVERGENT", 0) == 0 and st.get("SHARED", 0) > 0:
                allc["all_shared"] += 1
            elif st.get("SHARED", 0) == 0 and st.get("DIVERGENT", 0) > 0:
                allc["all_divergent"] += 1
            else:
                allc["mixed"] += 1
        print("     cert signature at retirement: %s" % dict(allc))
        lt = sorted(ep["close"] - ep["nom"] for ep in ret
                    if ep["nom"] is not None)
        if lt:
            print("     lifetime ticks p10/p50/p90: %d / %d / %d"
                  % (lt[len(lt) // 10], lt[len(lt) // 2],
                     lt[9 * len(lt) // 10]))
        gap = sorted(ep["close"] - max(c[0] for c in ep["certs"])
                     for ep in ret if ep["certs"])
        if gap:
            print("     close - last-cert tick p50/p90: %d / %d"
                  % (gap[len(gap) // 2], gap[9 * len(gap) // 10]))
        ev_tot = sorted(ep["na"] + ep["nb"] for ep in ret)
        print("     scored events at close p10/p50/p90: %d / %d / %d"
              % (ev_tot[len(ev_tot) // 10], ev_tot[len(ev_tot) // 2],
                 ev_tot[9 * len(ev_tot) // 10]))
        # member_dead tick honesty
        md = [ep for ep in eps if ep["reason"] == "member_dead"]
        md0 = [ep for ep in md if ep["close"] == 0]
        if md:
            print("   MEMBER_DEAD: %d, logged with tick==0: %d (%s)"
                  % (len(md), len(md0), pct(len(md0), len(md))))
        # churn: reopen counts
        ro = Counter(ep["reopen"] for ep in eps)
        print("   reopen_count histogram (all closures): %s"
              % dict(sorted(ro.items())))


for run in RUNS:
    forensicate(run)
