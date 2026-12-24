"""F1-A round-3 probe: context-detector wealth trajectory across the
first GridCreatures day-night transition (dusk = gym ticks 100-112).
Runs the learner in-process (no files); prints per-tick monitor state
around phase boundaries plus every fire/rearbitration. ASCII only."""

import os
import sys

os.environ.setdefault("PYTHONHASHSEED", "0")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner

TICKS = 400

gym = build_gym("gridcreatures", TICKS)
learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                  LearnerConfig())
rng = np.random.default_rng(7)
scene = gym.reset(7)

print("tick gym_light ctx chain W n_events n_spent fam")
prev_w = None
for i in range(TICKS):
    ls, _truth = strip_and_shuffle(scene, rng)
    light = None
    for tok in ls.tokens:
        pv = tok.features.get("light")
        if pv and pv[0] and pv[1] is not None:
            light = pv[1]
            break
    out = learner.tick(ls)
    mon = learner.ctx_monitor
    interesting = (90 <= i <= 170) or any(
        e.ev in ("context_monitor_fired", "context_rearbitration",
                 "context_acquired") for e in out.events)
    if interesting and mon is not None:
        fam = {k: round(v, 2) for k, v in mon.family_wealth.items()}
        print("%4d %s ctx=%s chain=%d W=%+8.3f ev=%d spent=%d %s"
              % (i, ("%.3f" % light) if light is not None else "  -  ",
                 out.context_id, mon.chain_tag, mon.W, mon.n_events,
                 mon.n_spent, fam))
    for e in out.events:
        if e.ev in ("context_monitor_fired", "context_rearbitration",
                    "context_acquired"):
            print("      EVENT", e.ev, {
                k: (round(v, 3) if isinstance(v, float) else v)
                for k, v in e.__dict__.items()
                if k not in ("certificate", "family_wealth")})
    scene = gym.step(out.action)
print("done; contexts:",
      sorted(k for k, c in learner.ontology.contexts.items()
             if c.alias_of is None))
