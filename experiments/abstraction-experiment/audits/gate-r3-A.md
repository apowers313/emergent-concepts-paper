# Fidelity Gate R3 -- Auditor A: Ontology, Base Theory, Abstraction Mechanism

Date: 2026-08-04. Scope per gate assignment: (1) node/edge species live in
the int1 ontology dumps; (2) abstraction math vs the abstraction draft
(AMD); (3) inheritance single-counting end-to-end and the K11 root cause;
(4) algorithms (matching factorization, descent, acquisition ladder,
encounter arbitration, re-accounting); (5) unledgered drift.

Method: code inspection of src/ (merge.py, hierarchy.py, matching.py,
acquisition.py, learner.py, edges.py, graph.py, contexts.py), the int1
run artifacts (events.jsonl, ontology.json, kpi-report.md), a
purpose-written K11 probe replaying the kpi.py audit against the
gridcreatures-800-s1 dump, and the module self-tests (merge, hierarchy,
acquisition, matching -- all re-run at audit time, 0 failures).
Implementers' summaries were used only as pointers, never as evidence.

VERDICT: FAIL (one blocking unledgered algorithmic omission at the
context tier; everything else verified conformant or ledgered). The
blocking item is cheaply remediable (wire one call site or ledger the
narrowing with an author-visible declaration); details in Section 5.

--------------------------------------------------------------------------
## 1. Node and edge species (rule 4, first clause)

Checked in the int1 dumps (primary: int1-gridcreatures-t800-s1, the
richest run; cross-checked mule/objectworld/threetier s1).

| Species | Where verified | Live? |
|---|---|---|
| Concepts | ontology.json concepts (177 in GC s1) | YES |
| FeatureGroups / ConceptInstances | carried token/track + InstanceRecord representation; concepts[].instances (e.g. 64 records on concept 1) | YES (carried realization) |
| Features (Concept->Feature ValueEdges) | concepts[].feature_edges: presence Beta + NG + w_e | YES |
| Contexts | ontology.json contexts (414 in GC s1) | YES |
| Relationship nodes (ruling #11 placement) | relationships (8611 in GC s1) carry the NG; contexts[].relation_edges carry the presence Beta on the Context-to-Relationship aggregation + rel_id. Beta on aggregation, NG on Relationship: CORRECT placement | YES |
| Transforms (Concept,Context)-keyed | concepts[].transforms keyed "<ctx>\|<type>" (e.g. "58\|speed"), presence Beta + per-channel NG | YES |
| Presence/value edges, tex update equations | edges.py BetaCount.observe (a'=a+1 / b'=b+1); NGSummary.update mu'=(k mu+x)/(k+1), k'=k+1, a'=a+1/2, b'=b+(k/(k+1))(x-mu)^2/2, plus the spec 8.1 beta floor (carried, declared) | YES, verbatim + declared floor |
| Episodic timeline | timeline.entries (703 in GC s1) with context_id, in_action, before/after adjacency | YES |
| Valence / Significance | contexts[].significance set on 37 GC-s1 contexts (ruling #6: contexts only) | YES |
| Inheritance links | concepts[].parent_link (94 in GC s1) + child_ids (45 parents); (2,1) founding, sculpting-exempt (no observe path touches parent_link.presence) | YES (concept tier) |
| Override edges | children's own feature_edges under a parent; 155 override_born / 19 override_retired events | YES |
| Kind-level record stores | concepts[].kind_records (919 records in GC s1); read by subtree_records, P_c, D_i | YES |
| Context-tier kind structures | contexts[].parent_link / child_ids / kind_tenures: ZERO in every int1 dump | code present, NEVER EXERCISED (see Section 5, DEV-1) |
| Scene edges (FILL-9: NOT admitted) | contexts[].scene_edges / scene_delta_edges empty in all as-written dumps; acquire_scene_edge gated to --config prototype | conformant (inert carried prototype) |

Event-species cross-check (GC s1 events.jsonl): hoist 86, channel_hoisted
139, devolve 231, override_born 155, override_retired 19, adoption 12,
eviction 17, dissolution 53, fresh_child_born 79, pair_nominated 941,
pair_channel_certified 1884, consolidation_fired 267, challenge_died 12,
context_birth_by_monitor 8. All concept-tier abstraction species are
exercised. At the CONTEXT tier only pair_nominated (129),
pair_channel_certified (29), and pair_monitor_closed (73, ALL
reason=retired) exist -- no context hoist/adoption/dissolution/eviction
anywhere in the battery.

## 2. Abstraction math vs the draft

- THREE-WAY MARGINALS (AMD 2.2): merge.ml_record_channel computes the
  per-channel Beta(1,1) beta-binomial presence marginal plus the exact
  prequential value chain from the declared novelty prior (birth row then
  verbatim floored updates); ml_sep = ml_a + ml_b, ml_pool over the
  concatenated sorted record sets. Same algebra feeds the three-way test,
  P_c, and D_i (one form, as the draft requires). Record-tier channel
  keys "f:<type>"/"t:<type>" are FILL-11 (ledgered).
- H_PART PLACEMENT MARGINAL (FILL-6 / DECISION 2): s_part_ml sums
  logsumexp(ml_pool, ml_sep) - log 2 per channel -- the marginal, not the
  argmax. Partition SHARED iff ml_pool >= ml_sep (AMD 2.4). Verified.
- NODE PRICING (AMD 2.3): price = log(1/p_new) - log(1+|v|/v0) from the
  tier's own ledger; S_pool = ML + price, S_part = ML - price; S_adopt =
  ML_part with no price for root-parent pairs (AMD 5.3); self-test
  asserts S_adopt = S_part + price dominance. Verified.
- VERDICT + HYSTERESIS (AMD 2.3/7.2): three per-boundary self-measured
  EtaAccumulators per pair (running mean absolute increment, never
  shared); incumbent (sep) retained inside its dead zones;
  third-place-incumbent near-tie resolves to the reversible verdict
  (part/adopt over pool). Verified in three_way_comparison.
- FOUNDING-STATE REPLAYS (AMD 2.4 pinned): sequential_floored_replay =
  birth row then verbatim floored tex updates in record order; used by
  apply_hoist (parent NG), apply_channel_hoist, override birth,
  apply_devolve/apply_eviction refounds. Presence founded a=1+presents,
  b=1+absents from the pooled tally. Children's shared edges removed by
  journaled moves with exercised inverses (self-test: rollback restores
  the pre-hoist dump exactly). Provenance weight / decay stamps / live-
  store transform pooling are FILL-12; ladder and successor store-grain
  simplifications are FILL-13 (both ledgered).
- CONSERVED APPORTIONMENT (MOD-1, ledgered): graph.py
  apportion_to_parent halves each child's decayed global and per-context
  a~ mass into the parent; totals preserved (asserted in the merge.py
  self-test); INT-MOD-2 removes the unpaired N1~ hold at hoist birth
  (crash reproduced/fixed/re-run, ledgered).
- HYSTERESIS SELF-MEASUREMENT: one construction everywhere
  (EtaAccumulator); P_c cadence bound to the encounter boundary by
  INT-FILL-2 (ledgered) after the measured per-tick degeneration.
- EVICTION PRECEDENCE (AMD 5.3): MembershipAdvantage.evict_licensed
  (M_i < -eta); hierarchy.dissolution_blocked consulted by the pool's
  dissolution executor (learner.py line ~1594) and _maybe_evict runs at
  encounter close before any dissolution evaluation. M_i accrues only
  while the channel is inherited (born_before check), deficits retained
  across birth, resumes on retirement -- AMD 4.4 rules (a) and (b)
  verified in _dispatch_w_over.
- DISSOLUTION COMPARISON (AMD 6): dissolution_statistic sums over the
  child's OWN channels [ml_sep(child vs siblings-through-P) - ml_pool],
  parent kind-store on the sibling side, child never inside the
  comparison union; child-unique channels priced against the background
  law; D_i over RECORDS only (edge state and M_i never enter); licensed
  iff D_i < price - eta; destructive execution only via the certified
  monitor route (FILL-2/FILL-17). Self-tests: divergent child not
  licensed (D_i=25.3), never-diverged child licensed (D_i=0), parent
  below two children devolves to last child (DECISION 10).
- LEAVE-ONE-OUT NULL (DECISION 6): sufficient-statistic inversion, exact
  absent decay interleaving -- MOD-2, ledgered; None when the child is
  the whole chain.

## 3. Inheritance single-counting end-to-end + K11 root cause

SINGLE-COUNTING VERIFIED:
- Effective-structure walk: matching.effective_active_edges takes own
  active edges, then nearest ACTIVE ancestor holder per channel
  (first-holder-wins; an override SHADOWS the ancestor edge -- a channel
  is scored at exactly one node per lineage). FILL-22 (w_e >= 1/2
  holders) ledgered.
- Factorization: Matcher._child_llr_delta computes LLR(child) =
  LLR(parent) + sum over the child's OWN active channels of
  [term_child - term_parent], term_parent = 0 when no ancestor actively
  holds -- the AMD 4.1 subtraction form; one parent evaluation shared by
  siblings; no channel enters twice.
- Sculpt routing: Hierarchy.sculpt_target lands each committed
  observation on the most specific existing edge holder, once (AMD 4.3/8);
  INT-MOD-1 (ledgered) closes the devolved-channel re-acquisition war so
  a family-held channel cannot grow a second home at the kind.
- Records: instances live on their owner; kind commits land once in
  kind_records; subtree_records is a read-time lazy union (nothing
  copied); hoist copies no records; dissolution folds once with the
  ledger decrement.

K11 ROOT CAUSE (gridcreatures-800-s1, 7 unlawful multi-holder states in
the re-run battery; 4 in the earlier log): LAWFUL BEHAVIOR, not a
fidelity bug. The kpi.py audit was replayed against the dump and every
flagged state traced through events.jsonl:

- All flagged configurations are SIBLING/COUSIN tops each holding an own
  edge with NO ancestor holder anywhere above them (probe printed no
  ancestor co-holder; all flagged edges have w_e ~ 1.0).
- Their origins are three AMD-sanctioned mechanisms:
  (a) DEVOLVE to the carriers (AMD 7.1): e.g. tick 433 "devolve parent 41
      channel f:elong receiving_children [42, 103]" -- exactly the final
      dump's tops {42, 103} on elong/size/texture under root 41. Devolve
      to multiple carriers produces multi-holder siblings BY
      CONSTRUCTION.
  (b) OVERRIDE-set channels at hoist founding (AMD 2.4: "P holds NO edge;
      the children's edges are untouched") on ground-truth-shared
      channels whose evidence lawfully two-chains at founding grain (AMD
      2.3's honest timing) -- e.g. the tick-243 hoist of parent 67 lists
      f:size/f:texture as override channels.
  (c) Fresh-child births founding overrides from the birth record (AMD
      5.2 / MOD-4) -- nodes 131/133/138 (created_by=fresh_child).
- The integration log's suspected source -- channels founded at children
  under an INACTIVE (w_e < 1/2) ancestor holder that later reactivates
  (the FILL-22 read-through) -- is DISCONFIRMED by the dump: no flagged
  lineage contains any ancestor holder, active or inactive.
- The mismatch is in the charter's B4 lawful-state enumeration ("exactly
  one holder, or one holder plus children holding override edges"),
  which omits the zero-parent-holder multi-child configurations that AMD
  2.4 and 7.1 explicitly produce. kpi.py implements the charter
  faithfully; the charter is narrower than the theory. Evidence
  DOUBLE-COUNTING was separately checked and does not occur (the walk
  and sculpt_target read/write one holder per lineage regardless).
  Recorded as DEV-3 for the wave evaluators; K11(i) FAILs of this shape
  should not be read as implementation violations.

## 4. Algorithms

- MATCHING FACTORIZATION: verified (Section 3); no double count.
- BOUND-AND-VERIFY DESCENT (AMD 9.1 item 5): Hierarchy.descent_bound
  builds B_P from state-independent caps (Student-t peak at the beta
  floor, base measure, q_f replaced by its retention-cap lower bound
  1/(1+n_max)); cache invalidated on override birth/retirement; the
  matcher prunes a parent's children only when parent + B_P < the
  SECOND-best weight (runner-up grain preserved for co-activation);
  +inf fallback (FILL-23, ledgered) keeps the scan decision-identical.
- ACQUISITION-AS-NEW-CHILD LADDER (AMD 5.1/DECISION 8/26): ESCAPE_LADDER
  = edge < transform < fresh-child concept < concept < fresh-child
  context < root context (self-test asserts the order); fresh-child rung
  scored log p_new_P + LLR(P;g) + valence with the per-parent localized
  novelty sub-ledger (ledger dump "parents" section live: p_new_under).
- ENCOUNTER ARBITRATION (AMD 5.2 / MOD-4): token grain commits at the
  kind through the encounter journal; at the FILL-1 boundary (track
  death / episode close) hierarchy.arbitrate_encounter compares existing
  children (override margins over the record, track continuity as
  tie-break), P, and fresh child (log p_new_P + prequential shadow +
  valence, caller-supplied); ties never write into a child; fresh-child
  win founds the child with overrides where the record clears the
  birth-grain 4.4 band, routes the founding record to the child (never
  sculpting P's shared edges), registers the localized sub-ledger, and
  fires the SM-8 near-spawn nomination. MOD-4's four narrowings are
  ledgered. Bifurcation newborns attach as siblings with the record
  folded at birth (attach_bifurcation_sibling; DECISION 12).
- RE-ACCOUNTING LIST (AMD 7.3 + 10.7): every executor runs inside a
  StructureTransaction with per-item checklist marks and an exercised
  inverse (self-tests roll back to byte-identical dumps); transform
  re-keying via _move_transforms_of_type; monitor moves (item 6/SM-14)
  queued and applied via pool.on_structure_moved after verdicts();
  ledger snapshots restored on rollback; hysteresis/provenance per pair.
  Item 1 marked N/A (full-scan matcher, no index) -- consistent with the
  carried reference matcher.

## 5. Deviations (rule: in the ledger or a violation)

DEV-1 [BLOCKING, REMEDIATE, unledgered] CONTEXT-TIER RECORD ROUTE
ABSENT. AMD Section 10 binds Sections 2-8 verbatim one tier up, and
FILL-2 (ledgered) has reversible record verdicts (hoist/adopt) execute
from the AMD record comparisons -- which the concept tier does
(learner._record_route at near-spawn and confusion). At the context tier
the learner NEVER calls merge.three_way_comparison(tier="context")
(_record_route hardcodes "concept"; the context co-activation,
near-spawn, and tenure-runner-up call sites only nominate to the
PairMonitorPool; the only context-tier record test in the tick loop is
the carried two-way context_merge_test, gated to --config prototype).
Consequence, measured: all 73 GC-s1 context-pair monitors close
reason=retired (FILL-16 decay) before any consolidation fire; ZERO
context-tier hoists/adoptions/dissolutions in all 12 battery runs;
context inheritance links, kind_tenures, SK founding moves (including
the FILL-13 ladder/successor branches in apply_hoist) are dead at run
scale while the context population grows 414-444 (the dominant
K4/K10/K28 failure signature per the integration log). merge.py fully
supports tier="context" and is self-tested, so this is a WIRING
omission, not missing machinery -- but it is an algorithmic narrowing of
the mechanism under test (the author's central "Concepts (or Contexts)"
direction) and it is in no ledger entry. Remediate by wiring the
context-tier record route at the 10.3 call sites (smallest change), or
by a ledger entry declaring the narrowing -- with the warning that waves
run under the narrowing will test context abstraction ONLY through pool
consolidation, which measurably never matures inside these run lengths.

DEV-2 [MINOR, REMEDIATE, unledgered, latent] RELATIONSHIP-NODE ALIAS PIN
UNIMPLEMENTED. AMD 10.2's species pin: on each shared relation channel
the children's Relationship nodes pool into ONE node and "the retired
nodes become aliases, so concept-side references follow the alias".
merge.apply_hoist's agg: branch pools the value law then
ontology.drop_relationship(eb.rel.rel_id) -- the Relationship store has
no alias table (graph.py drop_relationship pops outright; only Concepts
and Contexts alias). The transaction undo restores the node, so
journaling is intact, but any retained rel_id reference would dangle
rather than follow. Latent today (context hoist unreachable, DEV-1) but
becomes live the moment DEV-1 is remediated. Ledger it or implement
relationship aliasing.

DEV-3 [MINOR, LEDGER] K11(i) FLAGS LAWFUL STATES. Root-caused in
Section 3: the charter's B4 lawful-state enumeration omits the
zero-parent-holder sibling configurations that AMD 2.4 (override-set
founding), 7.1 (devolve to carriers), and 5.2 (fresh-child override
birth) lawfully produce; kpi.py implements the charter faithfully. The
integration log's inactive-ancestor hypothesis is disconfirmed. No
implementation drift; record so wave evaluations read K11(i) failures of
this shape as charter-vs-theory mismatch, not bookkeeping corruption.
(The single-counting probes that B4 also names -- retired copies
receiving sculpting, double-counted observations -- were checked
independently and are clean.)

DEV-4 [MINOR, LEDGER] OVERRIDE-BIRTH FOUNDING w_e. learner
._found_override founds the override edge with the inherited holder's
CURRENT w_e (and apply_channel_hoist reuses the pooled w_e for
overrides it founds). AMD 4.4 pins the NG/presence founding replay but
is silent on the override's provenance weight; FILL-12 covers hoist
founding only. A small filling in the FILL-12 family -- add it to that
ledger entry.

No other unledgered drift found: every other examined behavior traces to
the tex/spec verbatim, to an AMD prescription, or to an existing ledger
entry (FILL-1/2/6/7/11/12/13/22/23/24, MOD-1/2/4, INT-FILL-1..8,
INT-MOD-1/2 were each spot-verified in code as accurately describing
what is implemented).

## 6. Bottom line

The concept-tier abstraction mechanism is implemented faithfully to the
draft at the level of math, founding states, single-counting, and
algorithms, with every deviation ledgered and self-tested; the K11 gate
signal is a false alarm. The gate FAILS on exactly one item: the
context tier's record-route omission (DEV-1) is an unledgered
modification of the mechanism the campaign exists to test, and the run
evidence shows its consequence directly (zero context consolidation
anywhere in the battery). Remediate DEV-1 (wire or ledger, with the
stated warning), add ledger entries for DEV-2/DEV-4, record DEV-3, and
this auditor's lane is PASS on re-check.
