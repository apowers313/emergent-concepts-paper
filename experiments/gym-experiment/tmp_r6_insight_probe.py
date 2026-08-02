"""Round 6 probe: mule-insight world-level sanity (R6-C-6).

Checks, over 3000 ticks seed 7:
  - population is 8 and the attended set is the WHOLE population on
    every tick (no individual ever leaves the attended set);
  - glider split populated: 3 cw + 3 ccw individuals;
  - curl calibration unchanged (per-tick ambiguous, chain mean
    decisive) -- same assertions as the original smoke;
  - determinism: identical seed => identical 400-tick trace.

Run: python3 tmp_r6_insight_probe.py
"""

import math

import numpy as np

from src.gyms.mule_insight import make_gym


def run(seed=7, ticks=3000):
    gym = make_gym()
    scene = gym.reset(seed)
    curls = {}
    trace = []
    att_all = True
    for t in range(ticks + 1):
        ids = {o.object_id for o in scene.objects}
        if ids != set(gym._objs.keys()):
            att_all = False
        for oid, st in gym._objs.items():
            if st.mover and t > 0:
                curls.setdefault(oid, []).append(st.curl_true)
        if t <= 400:
            trace.append((scene.tick,
                          tuple(sorted(o.object_id for o in scene.objects)),
                          len(scene.relations),
                          round(sum(v for st in scene.true_state.values()
                                    for v in st.values()), 9)))
        if t < ticks:
            scene = gym.step(None)
    return gym, curls, trace, att_all


gym, curls, trace, att_all = run()
print("population:", len(gym._objs), sorted(gym._objs.keys()))
assert len(gym._objs) == 8 == gym.cfg["m_att"]
cw = [o for o in gym._objs.values() if o.sublabel == "glider-cw"]
ccw = [o for o in gym._objs.values() if o.sublabel == "glider-ccw"]
print("glider split: %d cw, %d ccw" % (len(cw), len(ccw)))
assert len(cw) == 3 and len(ccw) == 3
print("attended set == whole population every tick:", att_all)
assert att_all
for oid in sorted(curls):
    m = float(np.mean(curls[oid]))
    s = float(np.std(curls[oid]))
    print("  %-14s curl mean %+.3f sd %.3f" % (oid, m, s))
    if oid.startswith("glider-cw"):
        assert m < -0.09 and 0.05 < s < 0.15
    if oid.startswith("glider-ccw"):
        assert m > 0.09 and 0.05 < s < 0.15
_, _, trace2, _ = run(ticks=400)
assert trace == trace2, "determinism FAILED"
print("determinism: identical seed => identical trace")
print("insight probe OK")
