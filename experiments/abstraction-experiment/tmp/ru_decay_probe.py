"""Probe: is the perf record decaying? Track perf sums + att clock."""
import sys
sys.path.insert(0, ".")
from src.harness import build_gym, strip_and_shuffle
from src.interfaces import LearnerConfig
from src.learner import Learner
import numpy as np

TICKS = 120
gym = build_gym("supplyproven", TICKS)
cfg = LearnerConfig(routes="abcde", consolidation="runnerup")
ln = Learner(gym.extractor_registry(), gym.relation_registry(), cfg)
rng = np.random.default_rng(1)
scene = gym.reset(1)
for t in range(TICKS):
    ls, _ = strip_and_shuffle(scene, rng)
    out = ln.tick(ls)
    scene = gym.step(out.action)
    if t % 20 == 0 or t == TICKS - 1:
        pool = ln.pair_pool
        for k, ru in sorted(pool.ru_monitors.items()):
            if ru.tier != "concept":
                continue
            tot = {c: [round(v, 2) for v in p] for c, p in ru.perf.items()}
            print(t, ln._att_clock, k, "n_eff=%.2f" % ru.n_eff, tot)
        print("--")
