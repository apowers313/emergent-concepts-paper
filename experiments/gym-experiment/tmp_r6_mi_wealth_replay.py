"""Round-6 instrumented replay: mule-insight 20k seed 1 with per-event
identity-monitor wealth logging (round-5 monkey-patch-replay precedent,
e.g. tmp_r5s_mule_mergeprobe.py). PURE LOGGING -- no behavior change, no
RNG use; determinism is verified afterwards by comparing events.jsonl
sha256 against the headline run.

Writes runs/<run-id>/wealth.jsonl: one line per IdentityMonitor event
  {"tick", "chain", "concept", "key", "W", "n_events"}
plus {"birth": true, ...} lines at monitor creation and a final summary.
Usage: python3 tmp_r6_mi_wealth_replay.py            ASCII only.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# Must be pinned BEFORE importing src.harness so main() does not re-exec
# (which would drop the patches).
os.environ["PYTHONHASHSEED"] = "0"

from src import harness  # noqa: E402
from src import monitors  # noqa: E402
from src import learner as learner_mod  # noqa: E402

RUN_ID = "r6-mi-wealth-replay-s1"
OUT = os.path.join(HERE, "runs", RUN_ID, "wealth.jsonl")

_state = {"tick": 0, "fh": None}

_orig_update = monitors.IdentityMonitor.update
_orig_init = monitors.IdentityMonitor.__init__
_orig_tick = learner_mod.Learner.tick


def patched_init(self, chain_id, concept_id, alpha_s0, committed_view,
                 ledger_masses):
    _orig_init(self, chain_id, concept_id, alpha_s0, committed_view,
               ledger_masses)
    if _state["fh"] is not None:
        _state["fh"].write(json.dumps({
            "birth": True, "tick": _state["tick"], "chain": chain_id,
            "concept": concept_id, "z_mix": self.z_mix,
            "alpha_s0": alpha_s0}) + "\n")


def patched_update(self, event_key, null_ll, alt_lls):
    n_before = self.n_events
    _orig_update(self, event_key, null_ll, alt_lls)
    if self.n_events != n_before and _state["fh"] is not None:
        _state["fh"].write(json.dumps({
            "tick": _state["tick"], "chain": self.chain_id,
            "concept": self.concept_id,
            "key": list(event_key), "null_ll": null_ll,
            "W": self.W, "n_events": self.n_events}) + "\n")


def patched_tick(self, scene):
    _state["tick"] += 1
    return _orig_tick(self, scene)


monitors.IdentityMonitor.__init__ = patched_init
monitors.IdentityMonitor.update = patched_update
learner_mod.Learner.tick = patched_tick


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    _state["fh"] = open(OUT, "w")
    try:
        harness.main(["--gym", "mule-insight", "--ticks", "20000",
                      "--seed", "1", "--run-id", RUN_ID])
    finally:
        _state["fh"].close()
    print("wealth log written:", OUT)


if __name__ == "__main__":
    main()
