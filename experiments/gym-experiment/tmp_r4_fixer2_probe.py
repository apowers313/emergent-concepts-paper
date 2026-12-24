"""Round-4 fixer-2 probe: BUG-10 concept-tier journal rollback.

Proves, against the REAL learner/monitors call sites, that a
bifurcation's journal rollback restores the incumbent's pre-chain edge
posteriors EXACTLY (scenario A), that a reassign does the same
(scenario A2), that the round-1..3 bare-descriptor keys were a silent
no-op (scenario B, the defect demonstrated at journal level), and it
QUANTIFIES the declared first-order residual when unjournaled lazy
decay interleaves with the chain's sculpts (scenario C -- decay is not
a chain sculpt and is deliberately not rolled back).

Run once from tmp/gym-experiment: python3 tmp_r4_fixer2_probe.py
ASCII only. Deterministic, no RNG.
"""

import copy

from src.interfaces import ExtractorSpec, LearnerConfig, LearnerToken, Track
from src.learner import Learner
from src import acquisition
from src.edges import BetaCount
from src.journal import Journal

FAIL = 0


def check(name, ok):
    global FAIL
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL += 1


def edge_state(edge):
    ng = None if edge.ng is None else (
        edge.ng.mu, edge.ng.kappa, edge.ng.alpha, edge.ng.beta)
    return (edge.presence.a, edge.presence.b, edge.w_e, ng,
            edge.last_touch_event)


def concept_state(c):
    return {f: edge_state(e) for f, e in sorted(c.feature_edges.items())}


def mk_learner():
    ex = [ExtractorSpec(name="hue", lo=0.0, hi=1.0, sigma_f=0.02),
          ExtractorSpec(name="size", lo=0.0, hi=10.0, sigma_f=0.1),
          ExtractorSpec(name="glow", lo=0.0, hi=1.0, sigma_f=0.02)]
    ln = Learner(ex, [], LearnerConfig())
    # Background base rates: hue/size common, glow rarer (so the escape
    # locus has something rare to found an edge on).
    for _ in range(40):
        ln.background.sculpt_token(["hue", "size"])
    for _ in range(10):
        ln.background.sculpt_token(["hue", "size", "glow"])
    return ln


def tok(hue, size, glow=None):
    f = {"hue": (True, hue), "size": (True, size)}
    if glow is not None:
        f["glow"] = (True, glow)
    return LearnerToken(features=f)


def build_committed_incumbent(ln):
    """Concept founded and matured on chain 1, then episode-committed:
    the committed state every later chain must be able to restore."""
    c = acquisition.acquire_concept(
        tok(0.2, 3.0), ln.ontology, ln.background, ln.journal, 1, 1)
    tr1 = Track(chain_id=1, concept_id=c.concept_id)
    for i, (h, s) in enumerate(
            [(0.205, 3.05), (0.198, 2.95), (0.202, 3.02), (0.2, 3.0)]):
        ln._sculpt_match(tr1, c.concept_id, tok(h, s), 2 + i)
    ln.journal.commit_episode({})
    return c


def arm_track(ln, cid, chain_id, first_tok, t0):
    trk = Track(chain_id=chain_id, concept_id=cid,
                last_features=dict(first_tok.features),
                last_tick_seen=t0, encounter_start_tick=t0)
    trk.monitor = ln._IdentityMonitor(
        chain_id, cid, ln.config.alpha_s0,
        ln.journal.committed_view(cid), ln._ledger_masses())
    ln.tracks.append(trk)
    return trk


def run_chain(ln, trk, c, toks, t0):
    """The real per-verdict sculpt path: _sculpt_match + escape-locus
    edge founding for unexplained present features (learner step 6d)."""
    for i, tk in enumerate(toks):
        un = ln._sculpt_match(trk, c.concept_id, tk, t0 + i)
        for ftype, val in un.items():
            acquisition.acquire_feature_edge(
                c, ftype, val, ln.background, ln.journal,
                trk.chain_id, t0 + i)
        trk.last_features = dict(tk.features)
        trk.last_tick_seen = t0 + i


# ---------------------------------------------------------------------
# Scenario A: BIFURCATE via the real learner fire path, frozen clock
# ---------------------------------------------------------------------
print("== A: bifurcation rollback, no interleaved decay ==")
ln = mk_learner()
c = build_committed_incumbent(ln)
cid = c.concept_id
snap = concept_state(c)
keys0 = set(c.feature_edges)
tf0 = set(c.transforms)
inst0 = [id(r) for r in c.instances]

trk = arm_track(ln, cid, 2, tok(0.8, 7.0, 0.9), 10)
# Divergent, self-consistent chain incl. a NEW present type (glow) that
# founds an escape-locus edge on the incumbent mid-chain.
run_chain(ln, trk, c, [tok(0.8, 7.0, 0.9), tok(0.803, 7.05, 0.902),
                       tok(0.798, 6.95, 0.898), tok(0.801, 7.02, 0.9),
                       tok(0.8, 7.0, 0.901)], 10)
check("A: chain founded the glow edge mid-chain",
      "glow" in c.feature_edges)
check("A: incumbent posteriors moved during the chain",
      concept_state(c) != snap)

trk.monitor.W = 50.0  # force the boundary; verdict logic is unaffected
events = []
ln._identity_monitor_boundaries(0.0, 15, events)
rearbs = [e for e in events if getattr(e, "verdict", None)]
check("A: exactly one re-arbitration fired", len(rearbs) == 1)
r = rearbs[0]
check("A: verdict is bifurcate", r.verdict == "bifurcate")
post = concept_state(c)
check("A: pre-chain edge posteriors restored EXACTLY (bitwise)",
      post == snap)
check("A: chain-founded glow edge deleted from the incumbent",
      set(c.feature_edges) == keys0)
check("A: no chain-2 instance records left on the incumbent",
      all(rec.chain_id != 2 for rec in c.instances))
check("A: committed records untouched",
      [id(rec) for rec in c.instances] == inst0)
check("A: transforms untouched", set(c.transforms) == tf0)
newc = ln.ontology.concepts.get(r.to_concept)
check("A: bifurcated concept exists and carries the chain's structure",
      newc is not None and "glow" in newc.feature_edges
      and "hue" in newc.feature_edges
      and abs(newc.feature_edges["hue"].ng.mu - 0.8) < 0.01)
check("A: journal holds no chain-2 entries after rollback",
      all(e["chain"] != 2 for e in ln.journal._entries))
check("A: no approximate NG rollbacks were needed (frozen clock)",
      ln.journal.approx_ng_rollbacks == 0)

# ---------------------------------------------------------------------
# Scenario A2: REASSIGN (same rollback path, rival branch)
# ---------------------------------------------------------------------
print("== A2: reassign rollback, no interleaved decay ==")
ln = mk_learner()
c = build_committed_incumbent(ln)
cid = c.concept_id
# A heavier rival: more attendances -> larger ledger mass/prior.
rv = acquisition.acquire_concept(
    tok(0.8, 7.0), ln.ontology, ln.background, ln.journal, 5, 3)
tr5 = Track(chain_id=5, concept_id=rv.concept_id)
for i, (h, s) in enumerate([(0.802, 7.02), (0.799, 6.98), (0.8, 7.0),
                            (0.801, 7.01), (0.798, 7.03), (0.8, 6.99)]):
    ln._sculpt_match(tr5, rv.concept_id, tok(h, s), 4 + i)
    ln.ontology.concept_ledger.on_first_binding(rv.concept_id, None)
ln.journal.commit_episode({})
snap = concept_state(c)
keys0 = set(c.feature_edges)
rv_records0 = len(rv.instances)

trk = arm_track(ln, cid, 7, tok(0.8, 7.0), 20)
# ONE-record chain: the prequential shadow scores ~0 (first occurrences
# only), so the heavier rival wins the re-arbitration argmax.
run_chain(ln, trk, c, [tok(0.8, 7.0)], 20)
trk.monitor.W = 50.0
events = []
ln._identity_monitor_boundaries(0.0, 21, events)
rearbs = [e for e in events if getattr(e, "verdict", None)]
r = rearbs[0] if rearbs else None
check("A2: verdict is reassign to the rival",
      r is not None and r.verdict == "reassign"
      and r.to_concept == rv.concept_id)
check("A2: incumbent pre-chain posteriors restored EXACTLY",
      concept_state(c) == snap and set(c.feature_edges) == keys0)
check("A2: no chain-7 records left on the incumbent",
      all(rec.chain_id != 7 for rec in c.instances))
check("A2: chain record moved to the rival",
      any(rec.chain_id == 7 for rec in rv.instances)
      and len(rv.instances) > rv_records0)

# ---------------------------------------------------------------------
# Scenario B: the round-1..3 defect, demonstrated at journal level
# ---------------------------------------------------------------------
print("== B: bare descriptor keys are a silent no-op (the defect) ==")
j = Journal()
b = BetaCount(2.0, 1.0)
pre = b.observe(True)                      # (2,1) -> (3,1)
j.record_edge(9, 42, ("feature", "hue"), pre, True)   # rounds 1-3 form
j.rollback_chain(9)
check("B: bare-key rollback restores NOTHING (a,b still (3,1))",
      (b.a, b.b) == (3.0, 1.0))
j2 = Journal()
b2 = BetaCount(2.0, 1.0)
pre2 = b2.observe(True)
j2.record_edge(9, 42, ("feature", "hue", b2), pre2, True)  # fixed form
j2.rollback_chain(9)
check("B: object-tail key rollback restores exactly ((2,1))",
      (b2.a, b2.b) == (2.0, 1.0))

# ---------------------------------------------------------------------
# Scenario C: interleaved unjournaled lazy decay (declared residual)
# ---------------------------------------------------------------------
print("== C: rollback with interleaved lazy decay ==")
ln = mk_learner()
c = build_committed_incumbent(ln)
cid = c.concept_id
snap = concept_state(c)
trk = arm_track(ln, cid, 3, tok(0.8, 7.0), 30)
toks = [tok(0.8, 7.0), tok(0.803, 7.05), tok(0.798, 6.95),
        tok(0.801, 7.02), tok(0.8, 7.0)]
for i, tk in enumerate(toks):
    ln._att_clock += 3   # decay-on-touch between the chain's sculpts
    ln._sculpt_match(trk, cid, tk, 30 + i)
    trk.last_features = dict(tk.features)
    trk.last_tick_seen = 30 + i
trk.monitor.W = 50.0
events = []
ln._identity_monitor_boundaries(0.0, 36, events)
rearbs = [e for e in events if getattr(e, "verdict", None)]
check("C: re-arbitration fired and moved the chain",
      len(rearbs) == 1 and rearbs[0].verdict in ("bifurcate", "reassign"))
post = concept_state(c)
resid = {}
for f in snap:
    a0, b0, w0, ng0, _ = snap[f]
    a1, b1, w1, ng1, _ = post[f]
    resid[f] = {
        "d_a": a1 - a0, "d_b": b1 - b0, "d_w": w1 - w0,
        "d_mu": (None if ng0 is None else ng1[0] - ng0[0]),
        "d_kappa": (None if ng0 is None else ng1[1] - ng0[1]),
    }
    print("  residual {}: {}".format(f, resid[f]))
check("C: count residual is the (unjournaled, unrolled) decay only "
      "(|d_a| < 1, negative or zero -- toward founding)",
      all(-1.0 < v["d_a"] <= 1e-9 for v in resid.values()))
check("C: floors respected after delta-inversion (a,b >= 1; kappa, "
      "alpha >= 1)",
      all(e.presence.a >= 1.0 and e.presence.b >= 1.0
          and (e.ng is None or (e.ng.kappa >= 1.0 and e.ng.alpha >= 1.0
                                and e.ng.beta > 0.0))
          for e in c.feature_edges.values()))
print("  approx_ng_rollbacks = {}".format(ln.journal.approx_ng_rollbacks))
check("C: no chain-3 records left on the incumbent",
      all(rec.chain_id != 3 for rec in c.instances))

print()
print("TOTAL: {} failure(s)".format(FAIL))
raise SystemExit(1 if FAIL else 0)
