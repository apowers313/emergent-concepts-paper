# Fidelity Gate R3 -- Final Consolidated Verdict (pass 2)

2026-08-04. Gate consolidator, second pass, per mission-brief rule 4.
Inputs: audits/gate-r3-A.md, audits/gate-r3-B.md, the GATE-R3 REPAIR
pass (integration-log.md, final section), modification-ledger.md, src/,
and the runs/int1-* and runs/rep1-* artifacts. Every previously-
REMEDIATE item was re-verified by this consolidator from code and
artifacts -- re-derived, re-run, or independently recomputed -- never
taken from the repairer's summary. ASCII only.

--------------------------------------------------------------------------
## VERDICT: PASS -- experiments may launch.
--------------------------------------------------------------------------

Rule-4 basis for the PASS:

- ONTOLOGY COMPLETENESS: no node or edge species omitted. Auditor A's
  species table stands, and the one species-level gap it found -- the
  context-tier kind structures present in code but never exercised
  (DEV-1) -- is now exercised: rep1-gridcreatures-t800-s1 shows 21
  context hoists, 4 context adoptions, 3 context consolidation fires,
  538 context-tier record tests, 45 context parent links, contexts
  414 -> 347 (all recomputed from events.jsonl/ontology.json by this
  consolidator, matching the repair report exactly).
- MATH/STATISTICS: as represented or intentionally modified with a
  ledger entry (auditor A's Section 2 verification stands; no new math
  entered in the repair beyond the ledgered FILL-28..31 / INT-FILL-9).
- ALGORITHMS: as described or intentionally modified with a ledger
  entry. The one unledgered algorithmic narrowing (DEV-1) is wired,
  not narrowed; every other repair change is ledgered.
- LEDGER: clean and complete -- no duplicate IDs (verified by grep over
  entry headings), every entry in mission format with STATUS current,
  code citations updated (kpi.py cites FILL-25/26/27; the only
  remaining old-number strings are "formerly" annotations).

--------------------------------------------------------------------------
## Verified dispositions of the pass-1 REMEDIATE items
--------------------------------------------------------------------------

DEV-1 (A, BLOCKING) context-tier record route absent -- FIXED, verified
  in code and artifacts. learner._record_route now takes tier= and
  serves both tiers (learner.py ~1684); the AMD 10.3 call sites are
  live: co-activation pairs collect into _ctx_confusions (2113, 2684)
  and route at episode commit (_commit_episode 2884-2888,
  tier="context"), acquisition near-spawn tests the newborn once
  (2158-2166); apply_adoption gained the context branch (INT-FILL-4
  addendum). Measured consequences reproduced from rep1 artifacts (see
  above). Concept-tier decision shifts (87 hoists / 46 dissolutions vs
  86/53) are the expected consequence of a fidelity fix, not drift.
  Ledger: INT-FILL-9.

DEV-2 (A, minor) relationship-node alias pin -- FIXED, verified.
  RelationshipNode.alias_of + Ontology.alias_relationship /
  resolve_relationship (graph.py 1118-1145); the abstraction executors
  (apply_hoist agg, apply_adoption agg, dissolution and devolve context
  folds -- merge.py 2245, 2632, 3002, 3137) alias with journaled
  inverses. The two remaining drop_relationship call sites (merge.py
  574, 1341) are inside _rekey_context_references / apply_context_merge
  -- the CARRIED context-merge machinery FILL-28 explicitly retains for
  b-flat byte-equivalence. 125 aliased relationship nodes counted in
  the rep1 ontology dump. Ledger: FILL-28.

B-1 (B, BLOCKING) K11 exactly-once violation -- RESOLVED per gate-A's
  root cause, verified independently. This consolidator reimplemented
  the holder audit AND the FILL-29 provenance attribution from scratch
  against ontology.json + hierarchy_truth.json + events.jsonl:
  int1-gridcreatures-t800-s1 reproduces exactly 15 multi-holder
  lineage-channel groups, 7 multi-top, 0 unlawful -- every top traces
  to a journaled sanctioned origin (dominant origins: devolve 27,
  hoist-shared 12, hoist-override 9, fresh-child 11); threetier s1
  27/27 lawful (all hoist-override); mule/objectworld no multi-top
  states; rep1 GC 6/6 lawful. The pass-1 disagreement between auditors
  is closed: B confirmed the STATES are real, A proved they are
  AMD-lawful (2.4 / 5.2 / 7.1), and the repair amends the analysis
  side, not the mechanism. kpi.k11_exactly_once re-run end-to-end on
  copied artifacts: K11 PASS, identical numbers to the committed
  int1 kpi-report.md. Ledger: FILL-29, explicitly flagged as a CHARTER
  AMENDMENT (B4 lawful-state enumeration) for the author. DEV-3 is
  thereby recorded.

B-2 (B, MAJOR) K25(iv) not C6(iv) -- FIXED, verified against the
  charter text (kpi-proposals/stability.md C6). kpi.k25_transfer(iv)
  now computes per-case deficits with veterans = same-kind individuals
  first attended BEFORE the case, restricted to the case's own first
  ground-truth encounter span, and judges "significantly smaller" by
  the paired one-sided sign test over per-case deficit differences;
  dead code removed. Ledger: FILL-30.

B-3 (B, minor) charter-fidelity gaps -- FIXED, verified in code:
  K25(iii) iterates every data-owned n (cap removed); K6 population
  now checks the A5 conditions explicitly at the commit tick
  (individual unfamiliar AND kind familiar); K6(iv) is the
  per-individual resolution fraction with both arms (chain-attributed
  fresh_child_born OR individual-pure own modal node), first vs last
  quarter, decline forbidden. Ledger: FILL-30/FILL-31.

B-4 ledger numbering collision -- FIXED, verified: KPI series
  renumbered FILL-25/26/27 with a mapping note; no duplicate entry IDs
  remain; kpi.py cites the new numbers; four pre-existing miscited
  bare numbers corrected in code per the NUMBERING REPAIR note.

B-5 status staleness -- FIXED: FILL-1..9 read "implemented" with the
  gate-R3 verification note.

B-6 B-APP truth-stream input -- LEDGERED: declared inside FILL-27 as a
  conservative (baseline-favoring) input narrowing.

B-7 INT-FILL-3 classification -- FIXED: reclassified INT-MOD-3 with
  the deviation from SMD 4.1 stated in the entry and flagged for the
  author's adopt/reject decision.

DEV-4 override-birth founding w_e -- LEDGERED: added to FILL-12 (first
  series) as the same max-pooling family.

--------------------------------------------------------------------------
## Health re-verification (this consolidator, at verdict time)
--------------------------------------------------------------------------

- Module self-tests re-run: merge 0 failures, hierarchy 0, acquisition
  PASS, matching PASS, shadow_monitors 26/26, kpi --self-test 17
  checks OK.
- Determinism: rep1-gridcreatures-t800-s1 vs -twin byte-IDENTICAL on
  events.jsonl, truth.jsonl, ontology.json (cmp).
- B-FLAT purity POST-repair: rep1-gc300-s1-bflat vs the carried-tree
  baseline (baseline-smoke-gc800-s1, ticks 1-300): 6031/6031 events
  structurally identical modulo the documented additive default-valued
  schema fields (checked recursively at all depths); truth.jsonl
  byte-identical; zero hierarchy/pair/context-tier events in the
  b-flat run.
- Zero NaN/Infinity in the rep1 event streams; rep1-threetier
  completes 1500 ticks (33 concepts / 1 context), no crash.
- KPI harness runs end-to-end on the repaired code against the int1
  artifacts; all 28 KPIs render.

Minor observations recorded for the wave evaluators (non-blocking):

OBS-1 [informational] The committed int1 kpi-report.md K11 detail
  string differs from current code output by a wording tweak only
  (verdicts and all numbers identical); reports rendered after the
  final phrasing edit will differ textually.
OBS-2 [LEDGER-hygiene suggestion] FILL-29's sanctioned-origin list
  says "edge_acquired at a family-unheld channel", but
  kpi.k11_exactly_once sanctions ANY feature edge_acquired event
  without re-checking family-unheldness -- the condition is enforced
  upstream by the INT-MOD-1 guard in the learner, so a regression of
  THAT guard would not be caught by K11 through this route. On the
  present artifacts the exposure is small (2 of the 15 lawful tops
  rest solely on edge_acquired provenance). A one-sentence
  clarification in FILL-29, or a family-held cross-check in the
  audit, would close the gap; not gate-blocking because the KPI is
  analysis-side and FILL-29 is already flagged for the author.

--------------------------------------------------------------------------
## Open NON-fidelity issues transferring to the waves
--------------------------------------------------------------------------

These are performance/behavior questions the gate does NOT block on
(rule 4 covers fidelity); the waves exist to answer them.

W-1 NO-FULL-MERGE SIGNATURE. Zero certified full merges in every
  as-written run, before and after the repair (rep1 GC consolidation
  shapes: hoist 95 concept + 2 context, dissolution 53, deferred 34;
  no full_merge shape anywhere). FILL-21 defers SHARED+OPEN ledgers,
  so duplicate completion (K14) never lands in 800-1500 ticks and
  near-duplicate populations accumulate -- the dominant K4/K10/K28
  failure signature. The context tier improved with DEV-1 wired
  (contexts 414 -> 347 on GC s1) but populations remain far above the
  carried learner's (7 concepts / 14 contexts). Wave question: do
  full merges mature on longer runs, or is FILL-21's deferral (or the
  monitor clocks) the binding constraint?

W-2 B-FLAT PREDICTION DEFICIT. The abstraction build underperforms
  its own b-flat twin on gridcreatures -- 57.5% vs 61.9% channel
  confirm rate -- IDENTICALLY pre- and post-repair (rep1: 57.50%);
  threetier is at parity (98.6% = twin). K23/K25/K28 are at risk
  until the deficit is explained (candidate suspects for wave
  design: hierarchy-routed commits scoring through less-sculpted
  parents; population dilution of per-node evidence).

W-3 PERFORMANCE BUDGET. Measured harness rates at rep1/int1:
  gridcreatures 800 ticks at ~18-22 ticks/s, threetier at ~21-30
  ticks/s (late-run slowdown; int1 logged ~10-25 t/s late). Long
  waves (5k-20k ticks) on threetier-class worlds need detached
  setsid launches with polling, per-run budgets of tens of minutes
  to hours, and the KPI/analysis pass budgeted separately (it
  re-reads full event streams).

W-4 CHARTER AMENDMENTS PENDING AUTHOR REVIEW. FILL-29 (K11 B4
  lawful-state enumeration) and INT-MOD-3 (birth-fire arbitration by
  component wealth vs SMD 4.1 record re-arbitration) are ledgered
  modifications awaiting the author's adopt/reject; wave verdicts
  that turn on K11(i) or tenure-birth arbitration should cite them.

--------------------------------------------------------------------------
## Bottom line
--------------------------------------------------------------------------

Both pass-1 blocking items are genuinely fixed and independently
re-verified; every pass-1 REMEDIATE item is closed in code or ledger;
the ledger is complete, consistently numbered, and current; b-flat
purity, determinism, and all self-tests hold on the repaired tree.
Per mission-brief rule 4 the fidelity gate is PASS: experiment waves
may launch, carrying W-1..W-4 into wave design and evaluation.
