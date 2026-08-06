"""Probe RU-VAR-1 state on supplyproven in-process (read-only)."""
import sys
sys.path.insert(0, ".")
from src.harness import build_gym, strip_and_shuffle
from src.interfaces import LearnerConfig
from src.learner import Learner
import numpy as np

TICKS = int(sys.argv[1]) if len(sys.argv) > 1 else 400
gym = build_gym("supplyproven", TICKS)
cfg = LearnerConfig(routes="abcde", consolidation="runnerup")
ln = Learner(gym.extractor_registry(), gym.relation_registry(), cfg)
rng = np.random.default_rng(1)
scene = gym.reset(1)
for t in range(TICKS):
    ls, _ = strip_and_shuffle(scene, rng)
    out = ln.tick(ls)
    scene = gym.step(out.action)
pool = ln.pair_pool
print("ru monitors:")
for k, ru in pool.ru_monitors.items():
    print(" ", k, "state", ru.state, "events", ru.events,
          "encounters", len(ru.encounters), "W", round(ru.im.W, 3))
    for ch, p in sorted(ru.perf.items()):
        print("     ", ch, "n", p[0], "rival_sum", round(p[1], 2),
              "own_sum", round(p[2], 2))
print("refuted:", pool.ru_refuted)
print("ru eval states:")
for key, st in ln.ru_pair_states._pairs.items():
    print(" ", key, "prev_diffs", {a: round(b, 3) for a, b in st._prev_diffs.items()},
          "etas", round(st.eta_sep_pool.eta(), 3), round(st.eta_sep_part.eta(), 3),
          round(st.eta_pool_part.eta(), 3))
