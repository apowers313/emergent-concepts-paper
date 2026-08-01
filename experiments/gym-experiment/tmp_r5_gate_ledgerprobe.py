"""Gate probe (round 5 pass 1): does concept/context acquisition
double-call AttendanceLedger.on_created (acquisition.py birth-table
call + learner.py LC-4 call), inflating N1~ and resetting att?

ASCII only.
"""

import sys
sys.path.insert(0, ".")

import numpy as np

from src.graph import AttendanceLedger

calls = {"created": {}, "binding": {}}
LEDGERS = {}

_orig_created = AttendanceLedger.on_created
_orig_binding = AttendanceLedger.on_first_binding


def created(self, sid):
    tag = LEDGERS.get(id(self), "?")
    calls["created"][(tag, sid)] = calls["created"].get((tag, sid), 0) + 1
    return _orig_created(self, sid)


def binding(self, sid, ctx_id):
    tag = LEDGERS.get(id(self), "?")
    calls["binding"][(tag, sid)] = calls["binding"].get((tag, sid), 0) + 1
    return _orig_binding(self, sid, ctx_id)


AttendanceLedger.on_created = created
AttendanceLedger.on_first_binding = binding

from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.learner import Learner
from src.interfaces import LearnerConfig

gym = build_gym("gridcreatures", 300)
scene = gym.reset(11)
learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                  LearnerConfig())
LEDGERS[id(learner.ontology.concept_ledger)] = "con"
LEDGERS[id(learner.ontology.context_ledger)] = "ctx"

rng = np.random.default_rng(7)
for _ in range(300):
    learner_scene, _truth = strip_and_shuffle(scene, rng)
    out = learner.tick(learner_scene)
    scene = gym.step(out.action)

multi = {k: v for k, v in calls["created"].items() if v > 1}
print("structures with on_created called more than once: %d of %d"
      % (len(multi), len(calls["created"])))
for k in sorted(multi)[:12]:
    print("  ", k, "on_created x%d, on_first_binding x%d"
          % (multi[k], calls["binding"].get(k, 0)))
unbound = [k for k in calls["created"]
           if calls["binding"].get(k, 0) == 0]
print("created structures with NO founding on_first_binding: %d "
      "(expected: only rollup trial spawns, which found no binding)"
      % len(unbound))

led = learner.ontology.concept_ledger
print("concept ledger: n1_tilde=%.3f p_new=%.3f n_structures=%d "
      "n_live_concepts=%d"
      % (led._n1_now(), led.p_new(), len(led._structures),
         len(learner.ontology.live_concepts())))
cled = learner.ontology.context_ledger
print("context ledger: n1_tilde=%.3f p_new=%.3f n_structures=%d "
      "n_contexts=%d"
      % (cled._n1_now(), cled.p_new(), len(cled._structures),
         len(learner.ontology.contexts)))

# Structural demonstration independent of the run: one acquisition path.
# Post-R5-G-1-fix expectation: acquire_concept alone touches NO ledger
# state (learner.py owns all calls, LC-4); the learner's on_created then
# on_first_binding produce exactly one N1~ unit (held) and att=1.
from src.graph import Ontology
from src.journal import Journal
from src import acquisition
from src.background import Background
from src.interfaces import LearnerToken, ExtractorSpec

bg = Background([ExtractorSpec(name="hue", lo=0.0, hi=1.0,
                               sigma_f=0.02)], [])
onto = Ontology()
j = Journal()
tok = LearnerToken(features={"hue": (True, 0.5)})
c = acquisition.acquire_concept(tok, onto, bg, j, 1, 1)
print("after acquire_concept alone: ledger entry exists=%s n1_tilde=%.3f"
      % (c.concept_id in onto.concept_ledger._structures,
         onto.concept_ledger._n1_now()))
onto.concept_ledger.on_created(c.concept_id)  # the learner's LC-4 call
ent = onto.concept_ledger._structures[c.concept_id]
print("after learner-side on_created: att=%d n1_held=%s n1_tilde=%.3f"
      % (ent["att"], ent["n1_held"], onto.concept_ledger._n1_now()))
onto.concept_ledger.on_first_binding(c.concept_id, None)  # founding bind
ent = onto.concept_ledger._structures[c.concept_id]
print("after learner-side founding on_first_binding: att=%d n1_held=%s "
      "n1_tilde=%.3f n_tilde=%.3f"
      % (ent["att"], ent["n1_held"], onto.concept_ledger._n1_now(),
         onto.concept_ledger._n_now()))
