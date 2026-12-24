"""r5s mule merge-verdict probe: replay mule seed 1 (1500 ticks) with
merge.merge_verdict and matching's novelty margin instrumented, to see
why glider per-individual/per-encounter concepts never pool.

Monkey-patch only; src/ untouched (gate stays closed). ASCII only.
NOTE (R5-A-9 lesson): gym build depends on total ticks -- replay uses
the full 1500 tick count.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("PYTHONHASHSEED", "0")

import numpy as np

from src import harness, merge
from src.interfaces import LearnerConfig, RunConfig
from src.gym_api import strip_and_shuffle

LOG = []
_orig_verdict = merge.merge_verdict


def patched_verdict(lam, p_new, valence, v0, eta):
    v = _orig_verdict(lam, p_new, valence, v0, eta)
    import math
    theta = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
    LOG.append((lam, theta, eta, v))
    return v


merge.merge_verdict = patched_verdict

# also capture the pair ids at the two concept-tier call sites by
# wrapping lambda_split_vs_pooled (called with concept objects)
PAIRLOG = []
_orig_lam = merge.lambda_split_vs_pooled


def patched_lam(a, b, background):
    val = _orig_lam(a, b, background)
    PAIRLOG.append((a.concept_id, b.concept_id, val))
    return val


merge.lambda_split_vs_pooled = patched_lam


def main():
    ticks = 1500
    gym = harness.build_gym("mule", ticks)
    config = RunConfig(gym_name="mule", gym_seed=1, harness_seed=1,
                       ticks=ticks, stage_tag="probe",
                       learner=LearnerConfig())
    from src.learner import Learner
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      config.learner)
    rng = np.random.default_rng(config.harness_seed)
    scene = gym.reset(config.gym_seed)
    tickmarks = []
    for t in range(ticks):
        learner_scene, _ = strip_and_shuffle(scene, rng)
        n_before = len(PAIRLOG)
        out = learner.tick(learner_scene)
        for i in range(n_before, len(PAIRLOG)):
            tickmarks.append(t + 1)
        scene = gym.step(out.action)
    # align: PAIRLOG entries may outnumber LOG (lambda also computed in
    # retrospective splits); report the concept-tier verdict stream with
    # pair ids where alignment holds
    print("total lambda computations: %d; verdicts logged: %d"
          % (len(PAIRLOG), len(LOG)))
    from collections import Counter
    vc = Counter(v for (_, _, _, v) in LOG)
    print("verdict census:", dict(vc))
    # pair-level summary: for each pair, count tests, lam range, eta
    # range, verdicts (join by order: verdict i <-> pair i when counts
    # match; otherwise report separately)
    if len(PAIRLOG) == len(LOG):
        pairs = {}
        for (a, b, lam), (lam2, theta, eta, v), tk in zip(
                PAIRLOG, LOG, tickmarks):
            key = (min(a, b), max(a, b))
            pairs.setdefault(key, []).append((tk, lam, theta, eta, v))
        for key in sorted(pairs):
            rows = pairs[key]
            vs = Counter(r[4] for r in rows)
            lams = [r[1] for r in rows]
            etas = [r[3] for r in rows]
            thetas = [r[2] for r in rows]
            print("pair %-9s tests=%-4d verdicts=%s lam[%8.1f..%8.1f] "
                  "theta[%5.2f..%5.2f] eta[%7.1f..%7.1f] first_t=%d last_t=%d"
                  % (key, len(rows), dict(vs), min(lams), max(lams),
                     min(thetas), max(thetas), min(etas), max(etas),
                     rows[0][0], rows[-1][0]))
    else:
        print("alignment mismatch; raw verdict tail:")
        for row in LOG[-30:]:
            print("  lam=%8.1f theta=%5.2f eta=%7.1f %s" % row)


if __name__ == "__main__":
    main()
