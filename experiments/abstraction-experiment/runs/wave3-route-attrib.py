"""wave3-route-attrib.py -- per-route attribution numbers on the
wave-2 Q-1 driving quantities (mule/GC rotation-world face).

Per run dir, reports the exact quantities the wave-2 evaluation named:
  - early terminal DIVERGENT certificates at n_a+n_b <= 12 (rem124 /
    wave-2 driver);
  - PEER one-sided certificates (one stream empty; the tick-16
    n_a=0/n_b=7 exhibit class), dissolution-view ones listed apart
    (FILL-17 lawfully exempt);
  - starved vs unstarved consolidation fires (the internal-starvation
    face);
  - certificate totals and certified full merges.

Usage: python3 wave3-route-attrib.py RUN_DIR [RUN_DIR ...]
ASCII only. Read-only over run artifacts.
"""

import collections
import json
import os
import sys


def probe(rd):
    cfg = json.load(open(os.path.join(rd, "config.json")))
    routes = cfg.get("routes", "")
    diss = set()
    early_div = 0
    peer_one = 0
    diss_one = 0
    certs = collections.Counter()
    shapes = collections.Counter()
    merges = 0
    for line in open(os.path.join(rd, "events.jsonl")):
        e = json.loads(line)
        ev = e["ev"]
        if ev == "pair_nominated" and e.get("dissolution_monitor"):
            diss.add((e["tier"], e["a_id"], e["b_id"]))
        elif ev == "pair_channel_certified":
            certs[e["state"]] += 1
            na, nb = e.get("n_events_a", -1), e.get("n_events_b", -1)
            k = (e["tier"], e["a_id"], e["b_id"])
            is_diss = k in diss or e["a_id"] > e["b_id"]
            if e["state"] == "DIVERGENT" and 0 <= na and 0 <= nb \
                    and na + nb <= 12 and not is_diss:
                early_div += 1
            if na == 0 or nb == 0:
                if is_diss:
                    diss_one += 1
                else:
                    peer_one += 1
        elif ev == "consolidation_fired":
            shapes[e["shape"] + ("/starved" if e.get("starved")
                                 else "")] += 1
            if e["shape"] == "full_merge":
                merges += 1
    print("%-38s routes=%-6r  earlyDIV<=12ev %-4d  peer-one-sided %-3d "
          "(diss-view %d)" % (os.path.basename(rd), routes, early_div,
                              peer_one, diss_one))
    print("   certs %s" % dict(certs))
    print("   shapes %s   CERTIFIED FULL MERGES %d" % (dict(shapes),
                                                       merges))


if __name__ == "__main__":
    for rd in sys.argv[1:]:
        probe(rd)
