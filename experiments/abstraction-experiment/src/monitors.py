"""monitors.py -- identity e-process, flip-time re-arbitration, rollup
(spec 6.1-6.5; arch module monitors.py; interfaces.py Section 14).

Public surface (binding contract): IdentityMonitor, rearbitrate,
ConceptRollup. Everything else is a private helper.

IMPL-3 extensions (additive; the spec-6 identity monitors are intact
and the default path is unchanged -- twin-proof safe):
  (a) FILL-4 / SM-24(a) BAND-SHARE: challenges against consolidation-
      born structures (those carrying a ConsolidationCertificate) run
      the banded D_plus BETTING e-process (shadow_monitors.BettingWealth
      with the certificate's FROZEN per-channel terminal band as the
      required margin) IN PLACE OF the pure-LR challenger wealth --
      never a margin subtracted inside a pure likelihood ratio (Jensen;
      SMD 2.9/SM-24). Enabled by passing terminal_bands (the FILL-4
      certificate lookup) to IdentityMonitor; None = pure LR as today.
  (b) AMD 4.5 / DECISION 14 attribution helper attribute_resolution():
      disconfirmation of an INHERITED prediction feeds W_over (IMPL-1);
      disconfirmation of an OVERRIDE (own structure) feeds the identity
      monitor; fallback-rung resolutions feed neither. The learner
      (IMPL-4) computes the split and dispatches on this rule.

Sibling learner modules (edges.py) are imported LAZILY inside functions
so that `import src.monitors` succeeds during the parallel staged build;
at runtime the canonical edges.py implementations are used for all
conjugate math (see implementation-choices.md, monitors.py/merge.py
entries MM-1..MM-12).
"""

from __future__ import annotations

import math
from typing import Any, Optional

from .interfaces import (
    Background,
    Bifurcation,
    Concept,
    InstanceRecord,
    Journal,
    Ontology,
    Rearbitration,
    Track,
)

# IC-7 instance-retention horizon (LearnerConfig.retained_cap default);
# rearbitrate has no config handle, so the default is cited here (MM-8).
_RETAINED_CAP = 64


def _edges():
    """Lazy sibling import (MM-1): the conjugate math lives in edges.py."""
    from . import edges
    return edges


# =========================================================================
# IdentityMonitor -- the per-chain e-process (spec 6.1-6.2)
# =========================================================================


class IdentityMonitor:
    """Per-chain e-process (spec 6.1): null = concept frozen at commit
    (committed state, ALL uncommitted overlays masked -- the caller
    computes null_ll against committed_view); challengers = commit-time
    population at frozen ledger masses + shadow (virtual mass 1) +
    background (virtual mass 1); Z_mix = full commit-time population
    mass + 2. Per-encounter dedup rule R4 applied on event_key.

    alt_lls key convention (MM-2): "shadow" = the prequential shadow's
    log-ratio; "background" = the background's log-ratio (0 by
    definition, may be omitted); any other key = str(concept_id) of a
    materialized rival. Rivals absent from the frozen commit-time mass
    table (created after commit) contribute 0 to the numerator --
    conservative per spec 6.1 rule (i).
    """

    def __init__(self, chain_id: int, concept_id: int, alpha_s0: float,
                 committed_view: Any, ledger_masses: dict[int, float],
                 terminal_bands: "Optional[dict[str, float]]" = None) -> None:
        # FILL-4 band-share (additive, default None = unchanged): the
        # committed structure's ConsolidationCertificate terminal
        # per-channel bands, frozen constants. Channels the certificate
        # never exercised carry band 0 (the betting form with no
        # margin).
        self.terminal_bands = terminal_bands
        self.banded_wealth: Any = None
        if terminal_bands is not None:
            from .shadow_monitors import BettingWealth  # lazy sibling
            self.banded_wealth = BettingWealth()
        self.chain_id = chain_id
        self.concept_id = concept_id
        self.alpha_s0 = alpha_s0
        self.committed_view = committed_view
        # Frozen at commit (spec 6.1): m_j = a~_j + 1 for all j != C0.
        self.ledger_masses: dict[int, float] = {
            int(k): float(v) for k, v in ledger_masses.items()
            if int(k) != concept_id
        }
        # Z_mix = sum over ALL rivals + 2 (shadow + background), frozen.
        self.z_mix = sum(self.ledger_masses.values()) + 2.0
        self.W = 0.0
        self.n_events = 0
        # Per-component wealths, retrieval hints only (spec 6.1).
        self.component_wealth: dict[str, float] = {}
        self._scored: set[tuple[str, str]] = set()  # R4 dedup
        self._shadow_signs: dict[str, int] = {}     # channel -> net sign
        # BUG-14 fix (round 7): caller-side R4(b) bookkeeping for
        # BEHAVIORAL increments (spec 6.1: first resolution of each
        # transform type per encounter, plus outcome-change increments
        # to unscored delta buckets). Lives on the monitor so it resets
        # with every re-arm (fresh commitment = fresh encounter dedup),
        # exactly like _scored. The learner writes these; update() only
        # sees the resulting distinct keys (its documented contract).
        self.behavior_buckets: dict[str, set[int]] = {}  # ttype -> scored
        self.behavior_last: dict[str, int] = {}          # ttype -> last

    def update(self, event_key: tuple[str, str], null_ll: float,
               alt_lls: dict[str, float]) -> None:
        """Wealth update per spec 6.1, deduplicated by event_key (R4).
        The caller encodes the one-extra-increment-on-outcome-change rule
        by passing a distinct key for the change event."""
        if event_key in self._scored:
            return
        self._scored.add(event_key)
        # Numerator: background (mass 1, r = 0 unless supplied) + shadow
        # (mass 1) + materialized rivals at frozen commit-time masses.
        num = math.exp(alt_lls.get("background", 0.0))
        shadow_r = alt_lls.get("shadow", 0.0)
        num += math.exp(shadow_r)
        for key, r in alt_lls.items():
            if key in ("shadow", "background"):
                continue
            mass = self.ledger_masses.get(int(key), 0.0)
            num += mass * math.exp(r)
        increment = math.log(num) - math.log(self.z_mix) - null_ll
        self.W += increment
        if self.banded_wealth is not None:
            # FILL-4: bet the SAME challenger increment against the
            # channel's frozen terminal band (the D_plus form of SMD
            # 2.4 with the inherited band, SM-24(a)).
            band = self.terminal_bands.get(event_key[1], 0.0)
            self.banded_wealth.bet(increment - band)
        self.n_events += 1
        for key, r in alt_lls.items():
            self.component_wealth[key] = (
                self.component_wealth.get(key, 0.0) + (r - null_ll))
        # Per-event shadow-vs-null sign, per channel (spec 6.3 gating).
        channel = event_key[1]
        if shadow_r > null_ll:
            sign = 1
        elif shadow_r < null_ll:
            sign = -1
        else:
            sign = 0
        self._shadow_signs[channel] = self._shadow_signs.get(channel, 0) + sign

    def boundary(self, valence: float, v0: float) -> float:
        """B(v) = max(0, log(1/alpha_s0) - log(1 + |v|/v0)) (spec 6.2)."""
        return max(0.0, math.log(1.0 / self.alpha_s0)
                   - math.log(1.0 + abs(valence) / v0))

    def fired(self, valence: float, v0: float) -> bool:
        if self.banded_wealth is not None:
            # FILL-4: on certificate-carrying structures the banded
            # betting wealth IS the challenger wealth; the pure-LR W
            # remains observable state but never fires (SM-24(a) scope).
            w = self.banded_wealth.log_wealth
        else:
            w = self.W
        b = self.boundary(valence, v0)
        if b <= 0.0:
            # Clamp endpoint (spec 6.2): fires on the first POSITIVE
            # increment, not on the starting wealth of 0 (MM-3).
            return w > 0.0
        return w >= b

    def terminal_wealth(self) -> float:
        """W_end: wealth after the last resolved evidence event; no
        synthetic evidence for disappearance (IC-18)."""
        return self.W

    def shadow_favored_channels(self) -> list[str]:
        """Channels whose net shadow-vs-null sign over the encounter's
        deduplicated events favors the shadow (spec 6.3; MM-4)."""
        return [c for c, s in sorted(self._shadow_signs.items()) if s > 0]


def attribute_resolution(provenance: str) -> str:
    """AMD 4.5 / DECISION 14 attribution rule under inheritance: one
    failure feeds exactly one accumulator. Returns
      "w_over"   -- the prediction came from an INHERITED channel
                    (provenance "inherited"): evidence about PLACEMENT,
                    feeds W_over(child, channel) via IMPL-1;
      "identity" -- the child's OWN edge/transform predicted
                    (provenance "own"): feeds the ruling-#13 identity
                    monitor exactly as today;
      "none"     -- fallback-ladder rungs (provenance "fallback"): no
                    committed structure testified, neither accumulator.
    The learner (IMPL-4) reads PredictedChannel.provenance and
    dispatches on this rule."""
    if provenance == "inherited":
        return "w_over"
    if provenance == "own":
        return "identity"
    return "none"


# =========================================================================
# Chain-record assembly and scoring (spec 6.3; private helpers)
# =========================================================================


def _chain_records(concept: Concept, track: Track,
                   tick: int) -> list[InstanceRecord]:
    """The chain's full record R: retained instance records tagged with
    this chain (instance-first writes, spec 6.3), in tick order. Falls
    back to a single record synthesized from the track's last observation
    when retention holds none (MM-5)."""
    records = sorted(
        (r for r in concept.instances if r.chain_id == track.chain_id),
        key=lambda r: r.tick)
    if not records:
        records = [InstanceRecord(
            tick=track.last_tick_seen, chain_id=track.chain_id,
            features=dict(track.last_features))]
    return records


def _record_events(records: list[InstanceRecord]) -> list[tuple[str, str, Any]]:
    """Enumerate the FULL record's evidence events in tick order (spec
    6.3: exact rescore of the full record; pre-commit features return
    here). Each InstanceRecord is one instance-first write, already
    per-encounter deduplicated under R4 at write time, so every record
    contributes each of its bound feature types and transform outcomes
    once (MM-5) -- this is what lets the shadow turn cross-encounter
    self-consistency into score, per the spec 6.4 arithmetic."""
    events: list[tuple[str, str, Any]] = []
    for rec in records:
        for ftype, (present, value) in rec.features.items():
            if present:
                events.append(("feature", ftype, value))
        for ttype, delta in rec.transform_outcomes.items():
            events.append(("transform", ttype, delta))
    return events


def _transform_ratio(concept: Any, ttype: str, delta: float,
                     background: Background) -> float:
    """Behavior log-ratio vs background: smoothed transform predictive
    crit*St + (1-crit)*bg over bg (spec 6.1). Concept-marginal: the
    strongest (largest a+b) transform of the type across contexts is
    scored (MM-6). The outcome key names both the transform type and its
    delta channel (MM-7)."""
    best = None
    for tr in getattr(concept, "transforms", {}).values():
        # Match the SEMANTIC type: same-type rivals carry discriminated
        # dict keys (IG-4).
        if tr.transform_type != ttype:
            continue
        if best is None or (tr.presence.a + tr.presence.b) > (
                best.presence.a + best.presence.b):
            best = tr
    if best is None:
        return 0.0  # unknown-to-both cancels (spec 3.1 semantics)
    ng = best.channels.get(ttype)
    if ng is None and len(best.channels) == 1:
        ng = next(iter(best.channels.values()))
    if ng is None:
        return 0.0
    try:
        log_bg = background.log_p0_delta(ttype)
        sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
    except KeyError:
        return 0.0
    crit = best.presence.crit()
    log_st = ng.logpdf(delta, sigma_d)
    return (math.log(crit * math.exp(log_st) + (1.0 - crit) * math.exp(log_bg))
            - log_bg)


def _score_concept(concept: Any, events: list[tuple[str, str, Any]],
                   background: Background) -> float:
    """sum over o in R of r_X(o) for an existing concept X, spec 3.1
    semantics for features and the smoothed predictive for behavior
    (spec 6.3). Types unknown to X score 0 (cancel against background)."""
    ed = _edges()
    s = 0.0
    for kind, ftype, val in events:
        if kind == "feature":
            edge = getattr(concept, "feature_edges", {}).get(ftype)
            if edge is None or edge.w_e < 0.5:
                continue  # non-edge / inactive: cancels (spec 3.1)
            s += ed.present_gain(edge, val, background.q_f(ftype),
                                 background.log_p0(ftype),
                                 background.sigma_f(ftype))
        else:
            s += _transform_ratio(concept, ftype, val, background)
    return s


def _score_shadow(events: list[tuple[str, str, Any]],
                  background: Background) -> float:
    """Prequential shadow score (spec 6.1/6.3): a virtual concept seeded
    empty, scoring each event under its current state (background -- r =
    0 -- for first occurrences), then updating by ordinary sculpting."""
    ed = _edges()
    s = 0.0
    feat: dict[str, Any] = {}
    tfs: dict[str, tuple[Any, Any]] = {}  # ttype -> (BetaCount, NGSummary)
    for kind, ftype, val in events:
        if kind == "feature":
            edge = feat.get(ftype)
            if edge is None:
                ng = None
                if val is not None:
                    ng = ed.NGSummary.birth(val, background.sigma_f(ftype))
                feat[ftype] = ed.ValueEdge(
                    presence=ed.BetaCount(2.0, 1.0), ng=ng,
                    w_e=background.pi_f(ftype))
                continue  # first occurrence scores at background: r = 0
            s += ed.present_gain(edge, val, background.q_f(ftype),
                                 background.log_p0(ftype),
                                 background.sigma_f(ftype))
            edge.presence.observe(True)
            if edge.ng is not None and val is not None:
                edge.ng.update(val, background.sigma_f(ftype))
        else:
            state = tfs.get(ftype)
            try:
                log_bg = background.log_p0_delta(ftype)
                sigma_d = math.sqrt(2.0) * background.sigma_f(ftype)
            except KeyError:
                continue
            if state is None:
                tfs[ftype] = (ed.BetaCount(2.0, 1.0),
                              ed.NGSummary.birth(val, sigma_d))
                continue  # first occurrence: r = 0
            presence, ng = state
            crit = presence.crit()
            log_st = ng.logpdf(val, sigma_d)
            s += (math.log(crit * math.exp(log_st)
                           + (1.0 - crit) * math.exp(log_bg)) - log_bg)
            presence.observe(True)
            ng.update(val, sigma_d)
    return s


def _materialize_from_records(records: list[InstanceRecord],
                              ontology: Ontology, background: Background,
                              cls: type, tick: int,
                              parent_id: int) -> Concept:
    """Materialize a concept from instance records (spec 6.3 bifurcation,
    5.2 note: the summaries ARE the replay of R). Presence per birth-table
    row 2: (1,1) + presence/absence tally over the records; NG chained by
    birth + verbatim updates in tick order. Transforms are founded under
    the context-unknown key -1 because records carry no context (MM-7)."""
    ed = _edges()
    new_id = ontology.new_concept_id()
    concept = cls(concept_id=new_id)
    concept.provenance = "split"
    concept.provenance_counterpart = parent_id
    concept.provenance_tick = tick
    n = len(records)
    ftypes = sorted({f for r in records for f, (p, _v) in r.features.items() if p})
    for ftype in ftypes:
        n_pres = 0
        values: list[float] = []
        for rec in records:
            present, val = rec.features.get(ftype, (False, None))
            if present:
                n_pres += 1
                if val is not None:
                    values.append(val)
        ng = None
        if values:
            ng = ed.NGSummary.birth(values[0], background.sigma_f(ftype))
            for x in values[1:]:
                ng.update(x, background.sigma_f(ftype))
        concept.feature_edges[ftype] = ed.ValueEdge(
            presence=ed.BetaCount(1.0 + n_pres, 1.0 + (n - n_pres)),
            ng=ng, w_e=background.pi_f(ftype))
    ttypes = sorted({t for r in records for t in r.transform_outcomes})
    for ttype in ttypes:
        deltas = [r.transform_outcomes[ttype] for r in records
                  if ttype in r.transform_outcomes]
        try:
            sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
        except KeyError:
            continue
        ng = ed.NGSummary.birth(deltas[0], sigma_d)
        for d in deltas[1:]:
            ng.update(d, sigma_d)
        tr = _transform_cls()(transform_type=ttype)
        tr.presence = ed.BetaCount(1.0 + len(deltas), 1.0)
        tr.channels = {ttype: ng}
        concept.transforms[(-1, ttype)] = tr
    ontology.concepts[new_id] = concept
    return concept


def _transform_cls() -> type:
    """Transform dataclass: pure data, defined in interfaces (graph.py
    re-uses it); imported here to construct materialized transforms."""
    from .interfaces import Transform
    return Transform


def _replay_into(concept: Concept, records: list[InstanceRecord],
                 background: Background, journal: Journal,
                 chain_id: int) -> None:
    """Replay R into a concept with ordinary sculpting (spec 6.3
    REASSIGN), journaled invertibly: present features fold into existing
    edges or found row-2 edges (that IS one-shot edge acquisition on
    match); active edges absent from a record take the absence update
    (8.1); transform outcomes fold under the context-unknown key (MM-7)."""
    ed = _edges()
    cid = concept.concept_id
    for rec in records:
        m_inst = len(concept.instances)
        for ftype, (present, val) in rec.features.items():
            if not present:
                continue
            edge = concept.feature_edges.get(ftype)
            if edge is None:
                ng = None
                if val is not None:
                    ng = ed.NGSummary.birth(val, background.sigma_f(ftype))
                concept.feature_edges[ftype] = ed.ValueEdge(
                    presence=ed.BetaCount(2.0, 1.0 + m_inst), ng=ng,
                    w_e=background.pi_f(ftype))
                journal.record_created(chain_id, cid)
            else:
                # BUG-10 fix (round 4): mutated state object appended to
                # the edge key so rollback is real (IC-F1-11 defect;
                # descriptor heads unchanged for committed_view).
                pre_p = edge.presence.observe(True)
                journal.record_edge(chain_id, cid,
                                    ("feature", ftype, "presence",
                                     edge.presence),
                                    pre_p, True)
                if val is not None and edge.ng is not None:
                    pre_ng = edge.ng.update(val, background.sigma_f(ftype))
                    journal.record_edge(chain_id, cid,
                                        ("feature", ftype, "value",
                                         edge.ng),
                                        pre_ng, val)
        for ftype, edge in concept.feature_edges.items():
            present, _val = rec.features.get(ftype, (False, None))
            if present:
                continue
            pre_p = edge.presence.observe(False)
            journal.record_edge(chain_id, cid,
                                ("feature", ftype, "presence",
                                 edge.presence), pre_p, False)
        for ttype, delta in rec.transform_outcomes.items():
            try:
                sigma_d = math.sqrt(2.0) * background.sigma_f(ttype)
            except KeyError:
                continue
            key = (-1, ttype)
            tr = concept.transforms.get(key)
            if tr is None:
                for k, cand in concept.transforms.items():
                    if cand.transform_type == ttype:   # IG-4
                        key, tr = k, cand
                        break
            if tr is None:
                tr = _transform_cls()(transform_type=ttype)
                tr.presence = ed.BetaCount(2.0, 1.0)
                tr.channels = {ttype: ed.NGSummary.birth(delta, sigma_d)}
                concept.transforms[(-1, ttype)] = tr
                journal.record_created(chain_id, cid)
            else:
                pre_p = tr.presence.observe(True)
                journal.record_edge(chain_id, cid,
                                    ("transform", ttype, "presence",
                                     tr.presence),
                                    pre_p, True)
                ng = tr.channels.get(ttype)
                if ng is not None:
                    pre_ng = ng.update(delta, sigma_d)
                    journal.record_edge(chain_id, cid,
                                        ("transform", ttype, "value", ng),
                                        pre_ng, delta)


# =========================================================================
# rearbitrate -- flip-time re-arbitration (spec 6.3)
# =========================================================================


def _committed_ng(ng: Any, pre_state: Any) -> Any:
    """Frozen NG copy for the committed view, overridden to a journaled
    4-tuple pre-state when one exists (the contexts._copy_ng convention
    one tier down; BUG-13 fix, round 5)."""
    ed = _edges()
    if isinstance(pre_state, tuple) and len(pre_state) == 4:
        return ed.NGSummary(mu=pre_state[0], kappa=pre_state[1],
                            alpha=pre_state[2], beta=pre_state[3])
    if ng is None:
        return None
    return ed.NGSummary(mu=ng.mu, kappa=ng.kappa, alpha=ng.alpha,
                        beta=ng.beta)


class FrozenConceptView:
    """BUG-13 fix (round 5): the committed-state view of a CONCEPT for
    monitor-null scoring and re-arbitration.

    journal.committed_view returns a {"created", "pre"} MASK DICT, not a
    Concept; rounds 1-4 passed that dict straight to _score_concept,
    whose getattr(dict, "feature_edges", {}) read {} -- so the incumbent
    AND every rival scored STRUCTURELESS (prior_weight only) at every
    concept-tier re-arbitration, making the verdict a prior-vs-shadow
    contest instead of a structure contest (R4-F2-4). This class mirrors
    contexts.FrozenContextView one tier down: LIVE structure with the
    journal's earliest pre-states overriding (masking) uncommitted
    overlays (spec 6.1 committed-state masking), and structures FOUNDED
    this episode (creation entries, pre None) dropped.

    Masking key conventions (concept-tier write-site census, round 5):
      feature edges   ("feature", ftype)                 pre None: created
                      ("feature", ftype, "presence")     Beta 2-tuple
                      ("feature", ftype, "ng"|"value")   NG 4-tuple
                      ("feature", ftype, "w_e")          float
      transforms      ("transform", ctx, ttype)          pre None: created
                      ("transform_debit", ctx, sem)      Beta 2-tuple
                      ("transform_presence", ctx, sem, ch)  Beta 2-tuple
                      ("transform_ng", ctx, sem, ch)     NG 4-tuple
                      ("transform", sem, "presence")     Beta 2-tuple
                      ("transform", sem, "value")        NG 4-tuple
    Presence precedence follows FrozenContextView: debit pre is the
    earliest, then the sculpt pre, then the replay pre (best effort).
    Known residual, recorded honestly: a concept CREATED this episode by
    acquire_concept has no per-edge creation entries, so its founding
    structure appears committed here (the "created" flag cannot
    distinguish concept birth from edge founding -- _replay_into records
    created with the concept id)."""

    def __init__(self, concept: Any, view: Any) -> None:
        ed = _edges()
        pre = view["pre"] if isinstance(view, dict) else {}
        self.concept_id = concept.concept_id
        self.feature_edges: dict[str, Any] = {}
        for ftype, edge in concept.feature_edges.items():
            if pre.get(("feature", ftype), "absent") is None:
                continue  # founded this episode: no committed state
            a, b = edge.presence.a, edge.presence.b
            p_pre = pre.get(("feature", ftype, "presence"))
            if isinstance(p_pre, tuple):
                a, b = p_pre
            ng_pre = pre.get(("feature", ftype, "ng"))
            if not isinstance(ng_pre, tuple):
                ng_pre = pre.get(("feature", ftype, "value"))
            w_pre = pre.get(("feature", ftype, "w_e"))
            w_e = w_pre if isinstance(w_pre, float) else edge.w_e
            self.feature_edges[ftype] = ed.ValueEdge(
                presence=ed.BetaCount(a, b),
                ng=_committed_ng(edge.ng, ng_pre), w_e=w_e)
        self.transforms: dict[Any, Any] = {}
        tcls = _transform_cls()
        for tkey, tr in concept.transforms.items():
            if pre.get(("transform",) + tuple(tkey), "absent") is None:
                continue  # founded this episode
            a, b = tr.presence.a, tr.presence.b
            sem = tr.transform_type
            ctxk = tkey[0]
            d_pre = pre.get(("transform_debit", ctxk, sem))
            p_pre = None
            for ch in sorted(tr.channels):
                cand = pre.get(("transform_presence", ctxk, sem, ch))
                if isinstance(cand, tuple):
                    p_pre = cand
                    break
            r_pre = pre.get(("transform", sem, "presence"))
            if isinstance(d_pre, tuple):
                a, b = d_pre       # best effort: debit pre is earliest
            elif isinstance(p_pre, tuple):
                a, b = p_pre
            elif isinstance(r_pre, tuple):
                a, b = r_pre
            channels: dict[str, Any] = {}
            for ch, ng in tr.channels.items():
                ng_pre = pre.get(("transform_ng", ctxk, sem, ch))
                if not isinstance(ng_pre, tuple):
                    ng_pre = pre.get(("transform", sem, "value"))
                frozen = _committed_ng(ng, ng_pre)
                if frozen is not None:
                    channels[ch] = frozen
            ft = tcls(transform_type=sem)
            ft.presence = ed.BetaCount(a, b)
            ft.channels = channels
            self.transforms[tkey] = ft


def rearbitrate(track: Track, ontology: Ontology, background: Background,
                journal: Journal, tick: int) -> Rearbitration:
    """One-shot exact rescore of the full chain record against the
    incumbent frozen (committed view), all live rivals (fresh retrieval =
    reference full scan, IC-5), and the prequential shadow; verdict
    REASSIGN / BIFURCATE / RETAIN with journal cleanup (spec 6.3).
    Priors from the ledger: concepts at prior_weight (= log mass up to a
    common normalizer), the shadow at log p_new (MM-9). Side effects: on
    reassign/bifurcate the chain's records move and track.concept_id is
    updated; track.monitor is cleared on every verdict and the caller
    re-arms it (monitor restart, MM-10). On bifurcate the Bifurcation
    event is attached as the private attribute _bifurcation_event
    (MM-11). AttendanceLedger MUTATIONS (on_created for the bifurcation
    winner, on_first_binding for the re-bound chain) are the LEARNER's,
    per verdict (LC-4; R5-G-1 fix) -- this function only READS the
    ledger (priors, p_new)."""
    c0_id = ontology.resolve(track.concept_id)
    c0_live = ontology.concepts[c0_id]
    # BUG-13 fix (round 5): committed_view returns a mask DICT; wrap it
    # into a real committed-structure view (rounds 1-4 scored the dict,
    # i.e. NO structure -- prior-only incumbents and rivals, R4-F2-4).
    committed = FrozenConceptView(c0_live, journal.committed_view(c0_id))
    records = _chain_records(c0_live, track, tick)
    events = _record_events(records)
    ledger = ontology.concept_ledger
    p_new = ledger.p_new()

    s_incumbent = (ledger.prior_weight(c0_id)
                   + _score_concept(committed, events, background))
    s_shadow = math.log(p_new) + _score_shadow(events, background)

    best_rival_id: Optional[int] = None
    best_rival_score = -math.inf
    for rival in ontology.live_concepts():
        rid = rival.concept_id
        if rid == c0_id:
            continue
        # Rivals score their LIVE structure (spec 6.3 "fresh retrieval";
        # the context tier's LiveContextView convention). Only the
        # INCUMBENT null is frozen/masked -- it is the structure this
        # chain's own overlays sit on (BUG-13 fix, round 5).
        s = ledger.prior_weight(rid) + _score_concept(rival, events,
                                                      background)
        if s > best_rival_score:
            best_rival_score = s
            best_rival_id = rid

    monitor_w = track.monitor.W if track.monitor is not None else 0.0

    if (best_rival_id is not None and best_rival_score >= s_incumbent
            and best_rival_score >= s_shadow):
        # 1. REASSIGN (spec 6.3): rollback this chain's overlays, replay
        # R into the rival with ordinary sculpting, link the instances;
        # ledger attendance for the rival is the learner's (LC-4).
        journal.rollback_chain(track.chain_id)
        c0_live.instances = [r for r in c0_live.instances
                             if r.chain_id != track.chain_id]
        target = ontology.concepts[ontology.resolve(best_rival_id)]
        _replay_into(target, records, background, journal, track.chain_id)
        target.instances.extend(records)
        del target.instances[:-_RETAINED_CAP]
        track.concept_id = target.concept_id
        track.monitor = None
        return Rearbitration(
            tick=tick, chain_id=track.chain_id, verdict="reassign",
            from_concept=c0_id, to_concept=target.concept_id,
            s_incumbent=s_incumbent, s_winner=best_rival_score,
            s_shadow=s_shadow)

    if s_shadow > s_incumbent:
        # 2. BIFURCATE (spec 6.3): materialize the shadow as the new
        # concept -- its summaries are the replay of R -- with the 5.3
        # certificate; same cleanup of C0. Ledger birth accounting
        # (on_created + founding on_first_binding) is the learner's
        # (LC-4).
        journal.rollback_chain(track.chain_id)
        c0_live.instances = [r for r in c0_live.instances
                             if r.chain_id != track.chain_id]
        new_c = _materialize_from_records(records, ontology, background,
                                          type(c0_live), tick, c0_id)
        new_c.instances = list(records[-_RETAINED_CAP:])
        track.concept_id = new_c.concept_id
        track.monitor = None
        certificate = (
            "challenger out-predicted the frozen incumbent on the chain "
            "record before the concept existed (spec 5.3): S_shadow "
            "%.3f > S_incumbent %.3f; monitor wealth %.3f nats at firing"
            % (s_shadow, s_incumbent, monitor_w))
        rearb = Rearbitration(
            tick=tick, chain_id=track.chain_id, verdict="bifurcate",
            from_concept=c0_id, to_concept=new_c.concept_id,
            s_incumbent=s_incumbent, s_winner=s_shadow, s_shadow=s_shadow)
        rearb._bifurcation_event = Bifurcation(  # MM-11
            tick=tick, chain_id=track.chain_id, parent_concept=c0_id,
            new_concept=new_c.concept_id, certificate=certificate)
        return rearb

    # 3. RETAIN (spec 6.3): the anti-absorption backstop (shadow-favored
    # events stay instance-only) is enacted at episode commit via the
    # journal's shadow signs and terminal-wealth gating; the monitor
    # restarts at 0 (caller re-arms, MM-10). Nothing is erased.
    track.monitor = None
    return Rearbitration(
        tick=tick, chain_id=track.chain_id, verdict="retain",
        from_concept=c0_id, to_concept=c0_id,
        s_incumbent=s_incumbent, s_winner=s_incumbent, s_shadow=s_shadow)


# =========================================================================
# rearbitrate_context -- F1-A round 3: flip-time re-arbitration at the
# context tier (spec 6.3 ported one level up; f1-evaluation.md step 3)
# =========================================================================


def _ctx():
    """Lazy sibling import: the context-tier views/scoring live in
    contexts.py (no cycle: contexts never imports monitors)."""
    from . import contexts
    return contexts


def _replay_context_record(node: Any, record: list[tuple], ontology,
                           background: Background, journal: Journal,
                           chain_tag: int) -> None:
    """Replay a context chain's deduplicated record into an existing
    context with ordinary sculpting (spec 6.3 REASSIGN one level up),
    journaled invertibly under the NEW chain tag. Missing structure is
    founded at the birth rows (that IS one-shot edge acquisition on
    match). Event convention: contexts.py module header."""
    ed = _edges()
    kid = node.context_id
    for kind, key, value in record:
        if kind in ("member_arr", "member_dep"):
            cid = ontology.resolve(key)
            ladder = node.member_ladders.get(cid)
            if not ladder:
                if kind == "member_dep":
                    continue  # nothing to found on a departure
                node.member_ladders[cid] = [ed.BetaCount(2.0, 1.0)]
                journal.record_edge(chain_tag, kid, ("rung", cid, 1),
                                    None, None)
                continue
            pre = ladder[0].observe(kind == "member_arr")
            journal.record_edge(chain_tag, kid,
                                ("ladder", cid, 1, ladder[0]), pre,
                                kind == "member_arr")
        elif kind == "relation":
            from .acquisition import acquire_relation_edge
            acquire_relation_edge(node, key, value, background, journal,
                                  chain_tag, 0, ontology=ontology)
        elif kind in ("scene", "scene_delta"):
            is_delta = kind == "scene_delta"
            edges = (node.scene_delta_edges if is_delta
                     else node.scene_edges)
            edge = edges.get(key)
            sigma = background.sigma_f(key)
            if is_delta:
                sigma = math.sqrt(2.0) * sigma
            if edge is None:
                from .acquisition import acquire_scene_edge
                acquire_scene_edge(node, key, value, is_delta, background,
                                   journal, chain_tag, 0)
                continue
            pre_p = edge.presence.observe(True)
            journal.record_edge(chain_tag, kid,
                                (kind, key, "presence", edge.presence),
                                pre_p, True)
            if edge.ng is not None:
                pre_ng = edge.ng.update(value, sigma)
                journal.record_edge(chain_tag, kid,
                                    (kind, key, "ng", edge.ng),
                                    pre_ng, value)
        elif kind == "transform":
            cid, chtype = key
            concept = ontology.concepts.get(ontology.resolve(cid))
            if concept is None:
                continue
            try:
                sigma_d = math.sqrt(2.0) * background.sigma_f(chtype)
            except KeyError:
                continue
            tkey = (kid, chtype)
            tr = concept.transforms.get(tkey)
            if tr is None:
                for k2, cand in concept.transforms.items():
                    if k2[0] == kid and chtype in cand.channels:
                        tkey, tr = k2, cand
                        break
            if tr is None:
                tr = _transform_cls()(transform_type=chtype)
                tr.presence = ed.BetaCount(2.0, 1.0)
                tr.channels = {chtype: ed.NGSummary.birth(value, sigma_d)}
                concept.transforms[(kid, chtype)] = tr
                journal.record_edge(chain_tag, concept.concept_id,
                                    ("transform", kid, chtype), None, value)
            else:
                pre_p = tr.presence.observe(True)
                journal.record_edge(
                    chain_tag, concept.concept_id,
                    ("transform_presence", kid, tr.transform_type, chtype,
                     tr.presence), pre_p, True)
                ng = tr.channels.get(chtype)
                if ng is not None:
                    pre_ng = ng.update(value, sigma_d)
                    journal.record_edge(
                        chain_tag, concept.concept_id,
                        ("transform_ng", kid, tr.transform_type, chtype,
                         ng), pre_ng, value)


def _materialize_context_from_shadow(shadow: Any, ontology,
                                     tick: int, parent_id: int,
                                     background: Any = None) -> Any:
    """BIFURCATE materialization (spec 5.2 'born differently' one level
    up): the new Context IS the shadow's prequentially grown state --
    1-rung member ladders (multiplicity bookkeeping, R5-R1),
    RelationshipNodes minted from the shadow's relation edges (ruling
    #11: NG value law on the registered node, Beta presence on the
    aggregation), scene value/delta edges moved directly; (C, K_new)
    transform seeds from the shadow's per-(concept, channel) states
    (f1-evaluation.md step 3). Deeper count rungs re-acquire later
    through the ordinary escape locus (IC-F1-12)."""
    from .graph import ContextNode, RelAggregation
    kid = ontology.new_context_id()
    node = ContextNode(context_id=kid)
    # Action-provenance tag one level up (spec E8; round 4): supports
    # the context-merge fresh-evidence rule (a split-created pair is
    # never near-spawn tested against its parent).
    node.provenance = "split"
    node.provenance_counterpart = parent_id
    node.provenance_tick = tick
    for cid, counts in shadow.ladders.items():
        rid = ontology.resolve(cid)
        node.member_ladders.setdefault(rid, [counts])
    # Round 5 R1: shadow relation ValueEdges become first-class
    # RelationshipNodes + aggregation edges (ruling #11). Keys are
    # already canonical (min, max, rtype); args re-resolve through the
    # concept alias table at materialization.
    for key in sorted(shadow.relation_edges, key=str):
        ve = shadow.relation_edges[key]
        ra = ontology.resolve(key[0])
        rb = ontology.resolve(key[1])
        nk = (min(ra, rb), max(ra, rb), key[2])
        if nk in node.relation_edges:
            continue  # alias collision: first wins (deterministic order)
        rel = ontology.new_relationship(nk[2], (nk[0], nk[1]), ve.ng)
        # R5-R1b base-rate counter: the shadow measured this relation
        # (presence.a - 1) times during the chain; the q_r clamp
        # (m <= opportunities) keeps the young node's rate honest.
        rel.m_meas = max(1.0, ve.presence.a - 1.0)
        if background is not None:
            rel.birth_S = background.n_snapshots()
        node.relation_edges[nk] = RelAggregation(
            rel=rel, presence=ve.presence, w_e=ve.w_e,
            last_touch_event=ve.last_touch_event)
    node.scene_edges = dict(shadow.scene_edges)
    node.scene_delta_edges = dict(shadow.scene_delta_edges)
    ontology.contexts[kid] = node
    for (cid, chtype), (presence, ng) in sorted(
            shadow.transforms.items(),
            key=lambda kv: (kv[0][0], kv[0][1])):
        concept = ontology.concepts.get(ontology.resolve(cid))
        if concept is None:
            continue
        tr = _transform_cls()(transform_type=chtype)
        tr.presence = presence
        tr.channels = {chtype: ng}
        concept.transforms[(kid, chtype)] = tr
    return node


def rearbitrate_context(monitor: Any, ontology, background: Background,
                        journal: Journal, tick: int, new_chain_tag: int):
    """PROTOTYPE (round 6, R6-C-2): the F1-A context-tier
    re-arbitration / detector BIRTH route -- called by the learner only
    under --config prototype. In as-written config the spec 4.2 monitor
    fires into a re-run of the 4.1 argmax and this function is never
    reached. One-shot exact rescore of the context chain's deduplicated
    record (single event per (kind, key, bucket) -- recorded choice
    IC-F1-13)
    against the incumbent FROZEN at chain start, every live rival
    context (reference full scan = the index-retrieval superset, IC-5
    one level up), and the prequential shadow replayed from empty.
    Verdict REASSIGN / BIFURCATE / RETAIN with journal cleanup (spec 6.3
    substitutions per f1-evaluation.md step 3). Priors mirror
    monitors.rearbitrate (MM-9): incumbents at ledger prior_weight, the
    shadow at log p_new(context ledger).

    Side effects here: journal rollback of the fired chain's overlays
    and, per verdict, record replay into the rival / shadow
    materialization. Tenure bookkeeping (episodic + action edge,
    active-context switch, episode commit, fresh chain) AND all
    AttendanceLedger mutations (on_created for a bifurcation birth,
    on_first_binding for the new tenure) are the LEARNER's (it owns
    that state; LC-4, R5-G-1 fix). Returns a ContextRearbitration
    event record."""
    from .interfaces import ContextRearbitration
    ctxmod = _ctx()
    record = list(monitor.record)
    # BUG-11 fix (round 4): the fired CONTEXT id resolves through the
    # context alias table, never the concept table (the round-3 k0
    # site silently rewrote context ids after concept mega-merges).
    k0 = ontology.resolve_context(monitor.context_id)
    ledger = ontology.context_ledger
    p_new = ledger.p_new()

    s_incumbent = (ledger.prior_weight(k0)
                   + sum(ctxmod.score_event(monitor.frozen, o, background)
                         for o in record))
    s_shadow = (math.log(p_new)
                + ctxmod.ShadowContext.replay_score(record, background))

    best_rival: Optional[int] = None
    best_rival_score = -math.inf
    for kid, node in sorted(ontology.contexts.items()):
        if node.alias_of is not None or kid == k0:
            continue
        view = ctxmod.LiveContextView(node, ontology)
        s = (ledger.prior_weight(kid)
             + sum(ctxmod.score_event(view, o, background) for o in record))
        if s > best_rival_score:
            best_rival_score = s
            best_rival = kid

    if (best_rival is not None and best_rival_score >= s_incumbent
            and best_rival_score >= s_shadow):
        # REASSIGN: downdate K_act's chain-tagged overlays, replay the
        # record into K' with ordinary sculpting; ledger attendance for
        # K' is the LEARNER's (LC-4; R5-G-1 fix), which also switches
        # the tenure and commits the episode.
        journal.rollback_chain(monitor.chain_tag)
        target = ontology.contexts[best_rival]
        _replay_context_record(target, record, ontology, background,
                               journal, new_chain_tag)
        return ContextRearbitration(
            tick=tick, chain_id=monitor.chain_tag, verdict="reassign",
            from_context=k0, to_context=best_rival,
            s_incumbent=s_incumbent, s_winner=best_rival_score,
            s_shadow=s_shadow)

    if s_shadow > s_incumbent:
        # BIFURCATE: the new Context IS the materialized shadow, with
        # the spec 5.3 certificate; same cleanup of K_act's chain
        # overlays. Ledger N1~ + founding attendance (a real birth) are
        # the LEARNER's (LC-4; R5-G-1 fix).
        journal.rollback_chain(monitor.chain_tag)
        node = _materialize_context_from_shadow(monitor.shadow, ontology,
                                                tick, k0, background)
        certificate = (
            "shadow context out-predicted the frozen incumbent on the "
            "chain record before the context existed (spec 5.3): "
            "S_shadow %.3f > S_incumbent %.3f; monitor wealth %.3f nats "
            "over %d events at firing"
            % (s_shadow, s_incumbent, monitor.W, monitor.n_events))
        rearb = ContextRearbitration(
            tick=tick, chain_id=monitor.chain_tag, verdict="bifurcate",
            from_context=k0, to_context=node.context_id,
            s_incumbent=s_incumbent, s_winner=s_shadow,
            s_shadow=s_shadow, certificate=certificate)
        # Private attrs (MM-11 pattern; not serialized): the strongest
        # rival at this re-arbitration is by construction the most
        # confusable existing context -- the near-spawn merge partner
        # for the detector birth route (round 4, IC-F1-20(v)).
        rearb._best_rival_id = best_rival
        rearb._best_rival_score = best_rival_score
        return rearb

    # RETAIN: the anti-absorption backstop is enacted by terminal-wealth
    # commit gating on the chain tag at episode commit (whole-chain
    # granularity, mirroring the concept tier's recorded choice); the
    # learner starts a fresh chain against the committed null.
    return ContextRearbitration(
        tick=tick, chain_id=monitor.chain_tag, verdict="retain",
        from_context=k0, to_context=k0,
        s_incumbent=s_incumbent, s_winner=s_incumbent, s_shadow=s_shadow)


# =========================================================================
# ConceptRollup -- cross-encounter accumulation (spec 6.5)
# =========================================================================


class ConceptRollup:
    """Per-concept e-process over completed chains (spec 6.5):
    W_C += log[(1 - p_new) + p_new * e^{W_end}], hedge weight = the
    reused commit-time novelty prior. Firing (same boundary form as 6.2,
    alpha spent per firing) triggers the retrospective split test in
    merge.py (merge._retrospective_split, MM-12), seeded by the
    positive-terminal-wealth chains noted via _note_chain."""

    def __init__(self) -> None:
        self._pos_chains: dict[int, set[int]] = {}

    def accrue(self, concept: Concept, w_end: float, p_new: float) -> None:
        concept.W_C += math.log((1.0 - p_new) + p_new * math.exp(w_end))

    def fired(self, concept: Concept, alpha_s0: float, valence: float,
              v0: float) -> bool:
        b = max(0.0, math.log(1.0 / alpha_s0)
                - math.log(1.0 + abs(valence) / v0))
        if b <= 0.0:
            return concept.W_C > 0.0  # clamp endpoint, as in 6.2 (MM-3)
        return concept.W_C >= b

    # -- private split-test seed bookkeeping (MM-12): interfaces.py's
    # accrue() carries no chain_id, so the partition seed of spec 6.5
    # ("instances of positive-terminal-wealth encounters") is noted here.

    def _note_chain(self, concept_id: int, chain_id: int,
                    w_end: float) -> None:
        if w_end > 0.0:
            self._pos_chains.setdefault(concept_id, set()).add(chain_id)

    def _seed_chains(self, concept_id: int) -> set[int]:
        return set(self._pos_chains.get(concept_id, set()))
