"""Round-8 D5 dedup-arm supply probe (r7 probe + --dedup pass-through): run a gym in-process with
per-event identity-monitor logging (the tmp_r6_mi_wealth_replay.py
monkey-patch pattern; PURE LOGGING, no behavior change, no RNG), then
summarize the monitor evidence SUPPLY:
  - event-key kind census (round 6: {"feature": ...} only -- BUG-14);
  - per-chain n_events histogram and its relation to chain length
    (round 6: frozen at 3-7 regardless of length, all on birth tick);
  - behavior-event share and tick spread.

BUG-16 discipline: launch with PYTHONHASHSEED=0 exported in the PARENT
environment (setting it in-process does not pin the current
interpreter). The script refuses to run otherwise.

Usage: PYTHONHASHSEED=0 python3 tmp_r8_monitor_probe.py <gym> <ticks> <run-id> <dedup>
ASCII only.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

if os.environ.get("PYTHONHASHSEED") != "0":
    sys.exit("ERROR: export PYTHONHASHSEED=0 in the parent environment "
             "(BUG-16); refusing to run with an unpinned hash seed.")

from src import harness  # noqa: E402
from src import monitors  # noqa: E402
from src import learner as learner_mod  # noqa: E402

GYM = sys.argv[1] if len(sys.argv) > 1 else "mule-insight"
TICKS = sys.argv[2] if len(sys.argv) > 2 else "800"
RUN_ID = sys.argv[3] if len(sys.argv) > 3 else "r8-%s-%s-probe" % (GYM, TICKS)
DEDUP = sys.argv[4] if len(sys.argv) > 4 else "per-bucket"
OUT = os.path.join(HERE, "runs", RUN_ID, "wealth.jsonl")

_state = {"tick": 0, "fh": None}
_orig_update = monitors.IdentityMonitor.update
_orig_tick = learner_mod.Learner.tick


def patched_update(self, event_key, null_ll, alt_lls):
    n_before = self.n_events
    _orig_update(self, event_key, null_ll, alt_lls)
    if self.n_events != n_before and _state["fh"] is not None:
        _state["fh"].write(json.dumps({
            "tick": _state["tick"], "chain": self.chain_id,
            "concept": self.concept_id, "key": list(event_key),
            "null_ll": null_ll, "W": self.W,
            "n_events": self.n_events}) + "\n")


def patched_tick(self, scene):
    _state["tick"] += 1
    return _orig_tick(self, scene)


monitors.IdentityMonitor.update = patched_update
learner_mod.Learner.tick = patched_tick


def summarize():
    rows = [json.loads(l) for l in open(OUT)]
    kinds = {}
    for r in rows:
        k = r["key"][0].split("#")[0]
        kinds[k] = kinds.get(k, 0) + 1
    # Chain lengths from the run's own events.jsonl (match_committed).
    ev_path = os.path.join(HERE, "runs", RUN_ID, "events.jsonl")
    chain_len = {}
    for line in open(ev_path):
        e = json.loads(line)
        if e.get("ev") == "match_committed":
            c = e["chain_id"]
            chain_len[c] = chain_len.get(c, 0) + 1
    per_chain = {}
    first_tick = {}
    last_tick = {}
    behav = {}
    for r in rows:
        c = r["chain"]
        per_chain[c] = max(per_chain.get(c, 0), r["n_events"])
        first_tick.setdefault(c, r["tick"])
        last_tick[c] = r["tick"]
        if r["key"][0].startswith("behavior"):
            behav[c] = behav.get(c, 0) + 1
    hist = {}
    for c, n in per_chain.items():
        hist[n] = hist.get(n, 0) + 1
    print("PROBE SUMMARY run=%s gym=%s ticks=%s dedup=%s" % (RUN_ID, GYM, TICKS, DEDUP))
    print("event-key kind census:", json.dumps(kinds, sort_keys=True))
    print("monitors seen: %d; n_events histogram: %s" % (
        len(per_chain),
        json.dumps({str(k): v for k, v in sorted(hist.items())})))
    print("chains with >=1 behavior event: %d / %d" % (
        len(behav), len(per_chain)))
    multi_tick = sum(1 for c in per_chain
                     if last_tick[c] > first_tick[c])
    print("monitors with events on >1 tick (round 6: 0): %d" % multi_tick)
    # Supply-vs-length relation: bucket chains by commit length.
    buckets = [(1, 9), (10, 49), (50, 199), (200, 10**9)]
    print("chain-length bucket -> mean monitor n_events "
          "(chains with a logged monitor):")
    for lo, hi in buckets:
        sel = [per_chain[c] for c in per_chain
               if lo <= chain_len.get(c, 0) <= hi]
        if sel:
            print("  len %d-%s: n=%d mean_events=%.2f max=%d" % (
                lo, str(hi) if hi < 10**9 else "+", len(sel),
                sum(sel) / len(sel), max(sel)))
        else:
            print("  len %d-%s: n=0" % (lo, str(hi) if hi < 10**9 else "+"))


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    _state["fh"] = open(OUT, "w")
    try:
        harness.main(["--gym", GYM, "--ticks", TICKS, "--seed", "1",
                      "--config", "as-written", "--dedup", DEDUP,
                      "--run-id", RUN_ID])
    finally:
        _state["fh"].close()
    summarize()


if __name__ == "__main__":
    main()
