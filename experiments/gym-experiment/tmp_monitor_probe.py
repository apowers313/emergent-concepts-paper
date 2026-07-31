"""Integration probe 3: are the monitor / merge / rollup paths live?

Harness-side diagnostic. Runs the real learner and reports, per tick
block: how many chains hold a monitor, the distribution of monitor
wealth, the rollup wealths W_C, and how many near-spawn merge tests ran.

Usage: python3 tmp_monitor_probe.py [gym] [ticks]
"""
from __future__ import annotations

import sys

import numpy as np

from src import merge as merge_mod
from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner


def main() -> None:
    gym_name = sys.argv[1] if len(sys.argv) > 1 else "objectworld"
    ticks = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    gym = build_gym(gym_name, ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    calls = {"near_spawn": 0, "lambda": 0}
    real_near = merge_mod.near_spawn_test
    real_lambda = merge_mod.lambda_split_vs_pooled

    def near(*a, **kw):
        calls["near_spawn"] += 1
        return real_near(*a, **kw)

    def lam(*a, **kw):
        calls["lambda"] += 1
        return real_lambda(*a, **kw)

    merge_mod.near_spawn_test = near
    merge_mod.lambda_split_vs_pooled = lam
    learner._merge.near_spawn_test = near
    learner._merge.lambda_split_vs_pooled = lam

    for i in range(ticks):
        lscene, _truth = strip_and_shuffle(scene, rng)
        out = learner.tick(lscene)
        scene = gym.step(out.action)
        if (i + 1) % (ticks // 4) == 0:
            ws = []
            for tr in learner.tracks:
                mon = getattr(tr, "monitor", None)
                if mon is not None:
                    try:
                        ws.append(mon.terminal_wealth())
                    except Exception as exc:      # diagnostic only
                        ws.append(float("nan"))
                        print("  monitor error:", exc)
            rw = [c.W_C for c in learner.ontology.concepts.values()
                  if getattr(c, "alias_of", None) is None]
            ctxw = getattr(learner.ctx_monitor, "W", None)
            print("tick %5d  tracks=%d monitors=%d wealth=%s"
                  % (i + 1, len(learner.tracks), len(ws),
                     ["%+.2f" % w for w in ws]))
            print("            W_C nonzero=%d max=%.3f min=%.3f  ctxW=%s"
                  % (sum(1 for w in rw if abs(w) > 1e-12),
                     max(rw) if rw else 0.0, min(rw) if rw else 0.0,
                     ctxw))
            print("            merge calls:", calls,
                  " concepts=%d contexts=%d"
                  % (len(learner.ontology.live_concepts()),
                     len(learner.ontology.contexts)))


if __name__ == "__main__":
    main()
