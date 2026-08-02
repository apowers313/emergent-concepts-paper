"""Round-6 mechanism audit probe: instrumented replay of the mule
headline run (r6-mule-20k-s1) to decompose the re-encounter novelty wins
(mission item 5: prior starvation vs likelihood, with numbers).

Monkey-patch-replay precedent: tmp_r6_mi_wealth_replay.py (pure logging,
no behavior change, no RNG use). Patches Matcher.interpretations to dump
EVERY interpretation's component decomposition (prior / llr / priming /
count / relations / w_id; novelty p_new components) for every token in
the window ticks 11900-14100 -- the span containing all 7 re-encounter
novelty wins of the headline run (ticks 12079-13876).

Replay runs the identical CLI to tick 14100 only (prefix determinism is
verified afterwards by diffing events.jsonl against the headline run's
first 14100 ticks). Writes runs/r6a-mule-decomp-replay/decomp.jsonl.
ASCII only. Usage: python3 tmp_audit6_mule_decomp_replay.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# Pin BEFORE importing src.harness so main() does not re-exec (which
# would drop the patches).
os.environ["PYTHONHASHSEED"] = "0"

from src import harness  # noqa: E402
from src import matching  # noqa: E402
from src import learner as learner_mod  # noqa: E402

RUN_ID = "r6a-mule-decomp-replay"
TICKS = 14100
WIN_LO, WIN_HI = 11900, 14100
OUT = os.path.join(HERE, "runs", RUN_ID, "decomp.jsonl")

_state = {"tick": 0, "tok": 0, "fh": None}

_orig_interps = matching.Matcher.interpretations
_orig_tick = learner_mod.Learner.tick


def patched_interpretations(self, token, weights, tracks,
                            fast_path_concepts, anchored, relations,
                            valence):
    out, n_scored = _orig_interps(self, token, weights, tracks,
                                  fast_path_concepts, anchored,
                                  relations, valence)
    t = _state["tick"]
    if WIN_LO <= t <= WIN_HI and _state["fh"] is not None:
        rows = []
        for i in out:
            rows.append({
                "kind": i.kind, "w": i.weight, "cid": i.concept_id,
                "track": i.track_id,
                "comp": {k: v for k, v in (i.components or {}).items()},
            })
        _state["fh"].write(json.dumps({
            "tick": t, "call_idx": _state["tok"],
            "active_ctx": self._active_context_id,
            "interps": rows}) + "\n")
    _state["tok"] += 1
    return out, n_scored


def patched_tick(self, scene):
    _state["tick"] += 1
    _state["tok"] = 0
    return _orig_tick(self, scene)


matching.Matcher.interpretations = patched_interpretations
learner_mod.Learner.tick = patched_tick


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    _state["fh"] = open(OUT, "w")
    try:
        harness.main(["--gym", "mule", "--ticks", str(TICKS),
                      "--seed", "1", "--run-id", RUN_ID])
    finally:
        _state["fh"].close()
    print("decomp log written:", OUT)


if __name__ == "__main__":
    main()
