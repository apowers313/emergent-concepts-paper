# TRK3 twin proof: current build (routes abcde, no f) vs the R8 build
# run w3fix-gridcreatures-t4000-s1-rabcde.  Expected diffs ONLY:
#   1. pair_monitor_closed lines: TRK3-LOG-1 additive fields
#      (last_event_tick, n_eff) + TRK3-FIX-1 real tick on member_dead.
#   2. context-birth event lines: TRK2-LOG-1 additive incumbent fields
#      (the parallel track-2 logging entry, ledgered separately).
# Every other line must be byte-identical, in order.
import json
import sys

OLD = ("/home/apowers/Projects/emergent-concepts-paper/experiments/"
       "abstraction-experiment/runs/w3fix-gridcreatures-t4000-s1-rabcde/"
       "events.jsonl")
NEW = ("/home/apowers/Projects/emergent-concepts-paper/experiments/"
       "abstraction-experiment/runs/trk3-twin-gc-t4000-s1-rabcde/"
       "events.jsonl")

TRK3_FIELDS = {"last_event_tick", "n_eff"}

fails = 0
n_closure = n_md_tick = n_ctx = n_ident = 0
with open(OLD) as fo, open(NEW) as fn:
    for i, (lo, ln) in enumerate(zip(fo, fn), 1):
        if lo == ln:
            n_ident += 1
            continue
        eo, en = json.loads(lo), json.loads(ln)
        if eo.get("ev") == en.get("ev") == "pair_monitor_closed":
            n_closure += 1
            core_o = {k: v for k, v in eo.items()}
            core_n = {k: v for k, v in en.items()
                      if k not in TRK3_FIELDS}
            if eo.get("reason") == "member_dead":
                # TRK3-FIX-1: tick may now be real
                if core_n.get("tick") != core_o.get("tick"):
                    n_md_tick += 1
                    core_n["tick"] = core_o["tick"]
            if core_o != core_n:
                fails += 1
                if fails < 5:
                    print("LINE %d closure mismatch beyond additive "
                          "fields:\n  old %s\n  new %s"
                          % (i, lo.strip(), ln.strip()))
        elif eo.get("ev") == en.get("ev") and "context" in eo.get(
                "ev", ""):
            # TRK2-LOG-1 additive incumbent fields (parallel track)
            n_ctx += 1
            core_n = {k: v for k, v in en.items() if k in eo}
            if core_n != eo:
                fails += 1
                if fails < 5:
                    print("LINE %d context event mismatch beyond "
                          "additive fields:\n  old %s\n  new %s"
                          % (i, lo.strip(), ln.strip()))
        else:
            fails += 1
            if fails < 8:
                print("LINE %d unexpected diff:\n  old %s\n  new %s"
                      % (i, lo.strip()[:200], ln.strip()[:200]))

no = sum(1 for _ in open(OLD))
nn = sum(1 for _ in open(NEW))
print("old lines %d, new lines %d" % (no, nn))
if no != nn:
    fails += 1
    print("LINE COUNT MISMATCH")
print("identical lines: %d" % n_ident)
print("closure lines differing (additive/tick only): %d" % n_closure)
print("member_dead lines with repaired tick: %d" % n_md_tick)
print("context lines with TRK2-LOG-1 additive fields: %d" % n_ctx)
print("TWIN PROOF: %s (%d failures)"
      % ("PASS" if fails == 0 else "FAIL", fails))
sys.exit(1 if fails else 0)
