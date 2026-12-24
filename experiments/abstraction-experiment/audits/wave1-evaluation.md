# Wave 1 -- Adversarial Evaluation (mission rule 6 / charter W-3, W-5)

2026-08-05. WAVE-1 ADVERSARIAL EVALUATOR. Judged against
waves/wave1-manifest.json (registered 2026-08-04, before launch) and
kpi-charter.md Section 5. Build: the gate-cleared post-repair build
(audits/gate-r3-final.md VERDICT: PASS; ledger frozen at sha256
5db0e262...9109c61). Every verdict-carrying number in this document was
either re-derived by this evaluator from retained artifacts
(audits/wave1-evaluation-recompute.py -> wave1-evaluation-recompute.txt,
PYTHONHASHSEED=0) or read from a kpi-report.md whose companion numbers
this evaluator spot-recomputed and matched exactly. Run-owner summaries
were never used as evidence (charter 2.4). ASCII only.

--------------------------------------------------------------------------
## VERDICT: WAVE 1 IS FAIL
--------------------------------------------------------------------------

ALL NINETEEN exercised Tier-1 targets FAIL at the wave grain (each
fails on at least one powered scored run); the other three targeted
Tier-1 KPIs (K15, K16, K17) are NOT-EXERCISED everywhere for want of
the W8 pair oracle and accumulate toward UNTESTED; both HEADLINE KPIs
(K7, K25) fail; multiple Section-4 counterpart pairings fail in the
same run set; four of the six scored runs were truncated at or past
the 3 h pace cap. Under charter W-2 ("PASS iff every target Tier-1
KPI is PASS on every powered scored run and no Section-4 counterpart
FAILs") the wave is FAIL.

Crucially, the failures are NOT (yet) mechanism-attributed: Section 3
traces every major failure cluster to at least one live non-mechanism
attribution (unimplemented algorithm step, ledger-filling defect,
instrument gap, or gym confound), so no DISPROVEN claim is available
from this wave. Section 4 lists the remediation routes.

--------------------------------------------------------------------------
## 1. Run disposition (what actually ran)
--------------------------------------------------------------------------

Registered: 11 launches; 6 scored as-written runs + 5 B-FLAT twins.
Actual disposition, verified from timing.jsonl / logs / process table:

| run | registered | actual | disposition |
|---|---|---|---|
| threetier s1 as-written | 100000 | 30429 | TRUNCATED at 3 h cap (SIGTERM per TRUNCATION-NOTE.md; cumulative 2.8 t/s vs the registration's 9.26 t/s worst-case floor). Scored. |
| threetier s2 as-written | 100000 | 56450 | CAP BREACH UNENFORCED: still running at 5 h 16 m elapsed (~1.8 t/s late) when THIS EVALUATOR killed it (SIGTERM, ontology dumped). The wave's poller died without enforcing the pre-registered contingency. Scored post-hoc by this evaluator. |
| threetier s1 b-flat | 100000 | 100000 | complete (twin). |
| threetier s2 b-flat | 100000 | 100000 | complete (twin). |
| gridcreatures s1 as-written | 20000 | 20000 | complete, but NO KPI pass had been run; this evaluator ran it. |
| gridcreatures s2 as-written | 20000 | 18761 | TRUNCATED at 3 h cap (SIGTERM). Scored. |
| gridcreatures s1/s2 b-flat | 20000 | 20000 | complete (twins); s1 b-flat determinism twin BYTE-IDENTICAL (cmp: events, truth, ontology) -- pure-logging discipline holds. |
| mule s1 as-written | 20000 | 20000 | complete. Scored. |
| objectworld s1 as-written | 20000 | 15753 | CAP BREACH UNENFORCED (5 h 16 m, ~0.34-0.42 t/s late); killed by this evaluator, dumped, scored post-hoc. |
| objectworld s1 b-flat | 20000 | 16641 | CAP BREACH UNENFORCED on a B-FLAT twin (~0.9 t/s avg vs the 24.7 t/s registration bound); killed by this evaluator, dumped. |

Registration wall-clock model invalidated at scale: every as-written
expected-wall basis (measured at 800-1500 ticks) was wrong by 5-30x at
15k-30k+ ticks because throughput decays with accreted structure
(Section 3, D-4). The charter-2.3 ">= 1 seed at >= 100k" row is
UNFILLED by this wave; the 100k slots must re-register.

--------------------------------------------------------------------------
## 2. Evaluator re-derivation (charter 2.4 / W-5)
--------------------------------------------------------------------------

Spot-recomputed by audits/wave1-evaluation-recompute.py with OWN
implementations of ARI (contingency form), the one-sided binomial sign
test, top-share tallies, the vacuous-level scan, the completion tally,
and the spawn invariant; artifact joins via the gate-audited RunBundle.
Every recomputed number matched the committed kpi-report.md values
exactly:

| quantity | gc-s2 | mule-s1 | tt-s1 |
|---|---|---|---|
| K3(i) top kind-grain share / world top | 0.018 / 0.616 | 0.653 / 0.500 | 0.290 / 0.167 |
| K7(i) own-ARI proj_kind | 0.0057 | 0.1599 | 0.3008 |
| K7(i) own-ARI unprojected | 0.0042 | 0.2684 | 0.2849 |
| K7(i) k-means appearance ARI | 0.627 | 1.000 | 0.800 |
| K7(iv) parent recall | 4/6 | 3/3 | 5/6 |
| K10(iii) vacuous levels (own scan) | 136 | 22 | 164 |
| K14(i) completion | 3202/5884 | 284/332 | 2219/2254 |
| K14 certified FULL MERGES | 0 | 0 | 0 |
| K14 consolidation shapes (h/d/def) | 8885/1729/919 | 365/650/7 | 3705/632/5 |
| K19(i) spawn invariant violations | 2 | 0 | 0 |
| K25 transfer cases | 5690 | (no twin) | 24 |
| K25(i) n=1 learner/twin wins | +19/-18 p=0.500 | n/a | +0/-0 (no untied pairs) |
| K25(v) inherited-provenance emissions | 0 | n/a | 0 |

Additional evaluator probes (retained in this file and the recompute
log): prediction emission provenance is NEVER written by the learner
(zero events carry the field; kpi.py defaults every emission to "own");
src/prediction.py's L4 rung is a stub comment "parent inheritance --
structurally empty until reification builds abstraction (IC-13); the
ladder falls through", while research/abstraction-mechanism-draft.md
line 33 ("Child concepts inherit the features, transforms, and
relationships") and line 441 ("Transforms inherit identically:
prediction looks up (child, context) ...") REQUIRE transform
inheritance at prediction time. See D-2.

--------------------------------------------------------------------------
## 3. Per-KPI verdict table (wave grain)
--------------------------------------------------------------------------

Verdict columns are per scored run; the wave column applies W-2 (PASS
only if PASS on every powered run). tt-s2 and ow-s1 verdicts are the
evaluator's post-hoc KPI passes on the truncated evidence (retained in
their run dirs). UP = UNDERPOWERED, PE = PRECONDITION-EMPTY, NE =
NOT-EXERCISED, TR = truncated run.

| KPI | tt-s1 (TR 30k) | tt-s2 (TR 56k) | gc-s1 (20k) | gc-s2 (TR 18.8k) | mule (20k) | ow-s1 (TR 15.8k) | WAVE |
|---|---|---|---|---|---|---|---|
| K1 novelty-tracked creation | PASS | FAIL | FAIL | FAIL | PASS | FAIL | FAIL |
| K2 context + regime assoc | UP | UP | FAIL | FAIL | FAIL | FAIL | FAIL |
| K3 no collapse | FAIL | FAIL | PASS | PASS | FAIL | FAIL | FAIL |
| K4 no explosion | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K5 individual purity | UP | FAIL | FAIL | UP | FAIL | PASS | FAIL |
| K6 kind-level landing | FAIL | FAIL | FAIL | FAIL | UP | FAIL | FAIL |
| K7 kind recovery [HEADLINE] | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K10 no spurious/stacking | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K11 exactly-once | PASS | FAIL | PASS | FAIL | PASS | PASS | FAIL |
| K12 override fidelity [T2] | NE | NE | NE | NE | NE | NE | (NE: W8 missing) |
| K14 duplicate consolidation | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K15 no sub-kind merge | NE | NE | NE | NE | NE | NE | UNTESTED (W8 missing) |
| K16 dissolution | NE | NE | NE | NE | NE | NE | UNTESTED (W8 missing) |
| K17 verdict matrix | NE | NE | NE | NE | NE | NE | UNTESTED (W8 missing) |
| K18 false-fire + under-fire | PASS | FAIL | FAIL | PASS* | PASS | PASS | FAIL |
| K19 cost bounds | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K20 convergence | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K21 churn decay | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K22 no oscillation | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| K23 prediction vs baselines | FAIL | FAIL | FAIL | FAIL | PE | FAIL | FAIL |
| K24 conditioned prediction | UP | UP | FAIL | UP | UP | UP | FAIL |
| K25 first-encounter transfer [HEADLINE] | UP | FAIL | FAIL | FAIL | NE (by design) | FAIL | FAIL |
| K28 STABLE+ACCURATE | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |

Length-robustness escalations (W-4: the longer run governs): tt-s1
(30k) passed K1(i), K5(iii), and K11(i) which tt-s2 (56k) FAILS --
K1(i) coincidence 0.089 vs null 0.092; K5(iii) individual purity trend
significantly DECREASING (MK p=0.0015); K11(i) 27 unlawful multi-holder
states. These are escalated findings, not seed noise, until shown
otherwise.

Notable single-run details behind the table:
- gc-s1 K18(iv) FAIL: 1 split/consolidate alternation on a monitored
  pair (SM-24(a) build requires zero) -- the first measured monitor
  oscillation; kills the last would-be all-run PASS.
- gc-s1 K24(iii) FAIL: the phase-independent control kind shows a
  significant conditioning effect (Fisher p=0.0318, forbidden).
- ow-s1 K25(i) PASS (+139/-77, p=0.0000): a REAL n=1 advantage vs
  B-FLAT on the resampling world -- see D-2 for why this is
  matching-side landing, not prediction-side inheritance; K25 still
  FAILs there on (iii) crossover (n=82,123) and (iv).
- ow-s1 K19(iv): open pair-monitor census slope +89.2 [57, 113.7] per
  window -- the worst monitor accumulation measured.
- K11 FAILs on gc-s2 (9 unlawful of 619 audited) and tt-s2 (27
  unlawful of 261 audited at 56k); gc-s1 audits 627 with 0 unlawful,
  tt-s1 273 with 0 at 30k. Unlawful states appear to GROW with run
  length -- see D-5.
- tt-s2 K18(iv) FAIL: 1 split/consolidate alternation (as on gc-s1) --
  two independent worlds now show the forbidden SM-24(a) oscillation.

(*) K18 in gc-s2: PASS carried by clauses (iii)/(iv), which are not
alpha-budget clauses. The F-6 guard (2 spawn-invariant violations,
recomputed) voids every alpha-BUDGET PASS in that run; K18(i) was not
scored anywhere (W8 missing), so no budget PASS was actually quoted.
With gc-s1's K18(iv) FAIL, NO Tier-1 KPI passes on every scored run.

Dedicated-wave KPIs opportunistically rendered on GC (K8 FAIL, K9 PASS,
K26 FAIL, K27 FAIL) are recorded as diagnostics; wave 1 did not register
them as targets (manifest exercises=[]).

Section-4 pairing check (from the scored reports): counterpart FAILs in
the same run set for parents-form (K10), vacuous-dissolve (K22),
monitors-fire (K22), structure-revises (K20/K21), individual-purity
(K7), prediction-wins (K23), cost-bounded (K14). The wave fails the
pairing rule independently of the per-KPI rule.

Charter-compliance findings against the wave itself:
- CV-1: K15/K16/K17 were TARGETED but the W8 pair oracle was never
  built, so they are NOT-EXERCISED everywhere -- a W-1 registration
  violation (targeted-but-uninstrumented) now accumulating toward
  UNTESTED (W-4). Same for K22(a) (W10 action-provenance) and K12 (W8).
- CV-2: K14(i)'s "starvation exceptions need the G7 audit at wave
  level" was never followed by an actual G7 audit; per charter 2.5 an
  un-audited starvation excuse is a FAIL (the verdict stands as FAIL).
- CV-3: K23(iv) on tt-s1 reports "PASS: scored on the final quarter of
  a >= 100k run" on a run truncated at 30429 -- the clause read the
  CONFIGURED length, not the observed span. KPI-harness defect; the
  clause is void for this wave (K23 remains FAIL on (i)).
- CV-4: the pace-cap poller died: three runs ran to 5 h 16 m (cap 3 h)
  and were killed by this evaluator, not by the launch discipline.
- CV-5: the wave-1 registration's expected-wall table is measured-basis
  but extrapolated far outside its measurement range; the pre-registered
  contingency triggered correctly only on tt-s1.

--------------------------------------------------------------------------
## 4. WHY -- diagnosis with attribution (charter 2.5)
--------------------------------------------------------------------------

### D-1 Consolidation shape monoculture: hoist-instead-of-merge
[attribution: ledgered-modification defect (FILL-21 fire policy +
SM-22 starved route), with an unresolved gym-confound component (D-1b)
and a residual mechanism risk -- NOT yet mechanism-attributed]

The single largest driver. Evidence chain (all recomputed):
- ZERO certified full merges in every as-written run (gc-s2 0, mule 0,
  tt-s1 0) against 332-5884 nominated true-duplicate pairs per run --
  the gate W-1 record extended from 800-1500 ticks to 18k-56k ticks.
- Consolidations fire overwhelmingly as HOIST: gc-s2 8885 hoists /
  1729 dissolutions / 919 deferred / 0 full merges; tt-s1 3705/632/5/0;
  mule 365/650/7/0.
- Channel certificates are DIVERGENT-dominated: mule 8365 DIVERGENT vs
  133 SHARED vs 478 DEAD. Under FILL-21 ("any DIVERGENT -> hoist"), the
  FIRST divergent certificate converts a duplicate pair into a parent
  node. A true-duplicate pair therefore "completes" by ADDING structure.
- Many hoists fire starved (mule consolidation timeline: starved=True
  hoists from tick 145 on), creating parents with no lifted payload --
  measured as K10(iii) vacuous levels: 136 (gc-s2), 22 (mule), 164
  (tt-s1).
- Downstream cascade, run by run: populations never shrink (K4 ii
  ratios rise; gc-s2 grew to 2925 cumulative concepts / 1704 live for 7
  kinds, 11241+ live contexts for 4 labels; tt-s1 320 concepts at 30k
  for 6 kinds; mule 258 concepts for 3 kinds); kind recovery collapses
  (K7 ARI 0.006 on gc-s2 vs its OWN B-FLAT twin's 0.363 and k-means
  0.627 -- the abstraction build is WORSE than flat, reversing nothing);
  no stationary window ever exists, so K20/K21(ii)/K22(c)/K19(ii,iii)
  chain-fail; K3 fails on tt/mule as commits concentrate under hoisted
  super-lineages (share 0.290 vs 0.167; 0.653 vs 0.500).

D-1b, the unresolved confound: are the DIVERGENT certificates TRUE
(the two streams genuinely differ) or FALSE (noise)? On GC, true
duplicates (fuzzit respawns) share traits but regime-modulated channels
(light; night-modulated motion) genuinely differ between encounter
streams sampled in different phases -- a pair monitor that scores
regime-visible channels unconditioned will HONESTLY certify DIVERGENT
on a true duplicate. SM-16 / AMD DECISION 28 define a visibility class
that exists precisely to scope such channels; whether the pair-monitor
scoring path applies it is an implementation question (probe: classify
SAME-OBJECT pairs' DIVERGENT certificates by channel and regime
schedule; REM-4). Only if certificates remain DIVERGENT after correct
conditioning AND the fire policy is fixed (REM-1/2) does D-1 escalate
to a mechanism attribution against SMD 2.8/3.1's reachable full merge.

### D-2 Inheritance is not implemented in the prediction path
[attribution: IMPLEMENTATION BUG (unimplemented algorithm step) +
instrument gap; also a FIDELITY-GATE MISS]

src/prediction.py L4: "parent inheritance -- structurally empty until
reification builds abstraction (IC-13); the ladder falls through" -- a
stub carried from the PREVIOUS campaign where no abstraction existed.
The abstraction draft REQUIRES it (line 33: children inherit "features,
transforms, and relationships"; line 441: "Transforms inherit
identically: prediction looks up (child, context) ..."). Consequently:
- ZERO inherited-provenance emissions in every run (recomputed; the
  learner never even writes the provenance field -- the W10 schema item
  "prediction emission provenance" is unimplemented, so kpi.py defaults
  every emission to "own").
- K25(v) and K23(iii-inherited) are PRECONDITION-EMPTY everywhere;
  K25(i) shows the predicted no-advantage signature on GC and
  threetier (+19/-18 on gc-s2; +4/-8 on gc-s1; 0-3 untied pairs on
  tt-s1/s2): a first-encounter individual cannot borrow its kind's
  transforms at prediction time, while the build still pays D-1's
  structural costs. This is a large component of wave-watch W-2 (the
  GC prediction deficit).
- IMPORTANT NUANCE: ow-s1 K25(i) PASSES (+139/-77, p=0.0000). A real
  n=1 advantage exists on the resampling world WITHOUT the L4 rung --
  necessarily carried by the MATCHING side (kind-level landing onto
  already-sculpted nodes / FILL-22 effective-edge reads), since zero
  inherited-provenance prediction emissions exist. So "inheriting from
  parents" partially works through matching; the prediction half is
  simply absent. K25 still FAILs on ow-s1 via (iii) late crossover
  (n=82, 123) and (iv) veteran-gap.
- Gate consequence: rule-4 fidelity ("algorithms as described or
  intentionally modified with a ledger entry") was NOT met -- the
  omission is in no ledger entry. V1 is retroactively open until this
  is fixed or ledgered.

### D-3 Context-tier population explosion on GC
[attribution: shared root with D-1 (no consolidation pressure at the
context tier) + open acquisition-trigger question -- not yet mechanism]

GC contexts grow linearly and never merge: s1 13664 live contexts at
20k, s2 11241+ at 18.8k, ~1100-1400 context_acquired per 2000 ticks
STEADY (no decay), 14354 context pair nominations -> 0 merges, 5
context consolidations, while the B-FLAT twin holds 55 contexts at
purity 0.753. K2(ii) birth coincidence FAILs (0.006 vs null 0.007 --
births track machinery, not novelty), K27(ii) anti-accretion FAILs,
K4(i-context) explodes s1's timing (13664 contexts is the dominant
structure mass). The context tier was wired at the gate (INT-FILL-9)
but its consolidation face inherited D-1's no-merge signature wholesale.

### D-4 Cost collapse: throughput ~ 1/structure
[attribution: implementation (scan cost; FILL-23 +inf descent bound =
always-exact full scan) x D-1/D-3 structure supply; plus a
config-independent base-learner component measured on the OW B-FLAT
twin. The theory makes no throughput claim (carried IC-5), but K19's
Tier-1 within-run forms fail everywhere]

- gc-s2: 9.42 -> 0.97 t/s as relationship_nodes grew to 186k and
  mean candidates scored per commit grew 111 -> 2245.
- tt-s1: window pace 18.9 -> 1.75 t/s tracking live_concepts 77 -> 320,
  relationship_nodes 254 -> 1605; cumulative 2.8 t/s vs the 9.26
  planning floor; cap fired at 30429.
- ow-s1: 0.34-0.42 t/s late; AND ITS B-FLAT TWIN fell to ~0.9 t/s
  average (registration bound 24.7 t/s) with 533 flat concepts in the
  resampling world -- so part of the cost is base-scan growth in
  population, independent of the abstraction machinery.
- K19(iv) monitor census: tt-s1 slope +17.5 [14, 20.9] per window
  (FILL-16 retirement not converging the open population); mule +10.8.

### D-5 K11 exactly-once violations, growing with run length
[attribution: implementation-bug candidate; forensics owed]

gc-s2: 9 unlawful multi-holder states of 619 audited at 18.8k; tt-s2:
27 of 261 at 56k; while gc-s1 (627 audited) and tt-s1 (273 audited at
30k) show 0. The gate's clean K11 (0 unlawful everywhere at 800-1500
ticks) does not survive scale, on two different worlds. OBS-2
(gate-r3-final) warned that K11's edge_acquired sanction does not
re-check family-unheldness; whether these are that exposure, a real
INT-MOD-1 guard regression, or a FILL-29 enumeration gap needs
per-state forensics before any charter/FILL-29 conclusion.

### D-6 Emission deaths on threetier (K23)
[attribution: base-learner/gym issue -- NOT abstraction-specific]

tt-s1 as-written: emissions DIED on curl/hx/hy/speed; the 100k B-FLAT
twins ALSO fail K23(i) (s1-bflat: died on curl/speed). A channel class
(rotational/speed) stops being emitted under both configs -- transform
lifecycle or gym predictability issue in the carried base, surfaced by
the coverage-aware clause (T-F).

### D-7 Births decoupled from novelty on GC (K1)
[attribution: downstream of D-1/D-3 churn]

gc-s2 K1(i): 1876 births, coincidence 0.060 BELOW the permuted 95th pct
0.069 -- births are machinery-driven (steady fresh_child_born from the
hoist loop), not novelty-driven. gc-s1 same verdict.

### D-8 Statistical power desert on threetier prediction KPIs
[attribution: evidence starvation (gym too easy at this grain), G7-type]

tt-s1/s2: K25(i) 0 untied pairs in 24 transfer cases (both learners at
~98.6% confirm ceiling), K24(i) no untied pairs. The discriminative
clauses cannot bite where both arms saturate. Needs harder worlds
(occlusion, W7) or richer transfer supply -- OW (5690-case-class supply
per GC) was truncated by D-4.

--------------------------------------------------------------------------
## 5. Remediation options (mission rule 6: MOTIVATION / WHY / HOW)
--------------------------------------------------------------------------

All five route classes considered (implementation fix; ledger filling;
tracked MOD; charter amendment; gym/instrument fix). Parallel groups:
{REM-1,REM-2,REM-4} (consolidation face), {REM-3} (inheritance),
{REM-5} (cost), {REM-6,REM-7} (instruments), {REM-8} (discipline/author
items), {REM-9} (power) are mutually independent and may be attempted in
parallel; REM-1/2/4 should merge into ONE re-gated build before the next
wave to keep attribution clean. NO issue is marked no-path: every
cluster has at least one untried route.

REM-1 [ledger-filling change; FILL-21 amendment] Decide consolidation
shape at FULL certification, not at first certificate.
  MOTIVATION: D-1 -- the any-DIVERGENT-fires-hoist reading turns every
    noise-or-phase DIVERGENT certificate on a true-duplicate pair into
    a structure-ADDING hoist; zero full merges ever.
  WHY IT SHOULD WORK: FILL-21's own deferral device already prices
    waiting (ARMED pairs keep earning); a true duplicate whose SHARED
    certificates complete within the same frozen 27-event clock then
    reaches the all-SHARED full-merge state that is unreachable today,
    while genuinely mixed pairs still hoist once their channel set is
    decided. This changes only the ledgered reading of SM-11's clause
    ordering -- no new mechanism (mission rule 1 compliant).
  HOW IT WORKS: PairMonitorPool._consolidation_fire waits until every
    exercised channel is certified (SHARED/DIVERGENT/DEAD) or the pair
    starves; shape = full_merge iff DIVERGENT empty and no residue,
    else hoist. Re-derive no clocks (the 27-event clock is unchanged).
    Ledger: amend FILL-21, STATUS proposed -> validated-in-wave-2.

REM-2 [ledger-filling change or tracked MOD; SM-22 route] Starved fires
must not materialize empty parents.
  MOTIVATION: D-1 -- starved hoists create parents with no lifted
    payload; 22-164 vacuous levels per run (T1 violations by
    construction), feeding K10(iii)/K16 debt and D-4 mass.
  WHY IT SHOULD WORK: a starved pair by definition lacks the evidence
    the hoist payload lift requires; deferring (stay ARMED) or closing
    without structural effect leaves the decision to the evidence
    schedule that FILL-16/FILL-21 already own. If the author reads
    SM-22's cap as REQUIRING the hoist shape, this becomes a tracked
    MOD for adopt/reject.
  HOW IT WORKS: starved branch of _consolidation_fire -> deferred
    (ARMED) with the SM-22 cap recorded, or RETIRED via FILL-16 decay;
    never a parent birth. Ledger entry with both readings surfaced.

REM-3 [implementation fix] Wire the prediction L4 parent-inheritance
rung and the W10 provenance tag.
  MOTIVATION: D-2 -- the mission's "inheriting from parents" is
    currently untestable and unwinnable: the algorithm step exists in
    the draft (AMD lines 33, 441) but not in code; K25(v)/K23(iii) are
    PRECONDITION-EMPTY campaign-wide.
  WHY IT SHOULD WORK: with L4 wired, a first-encounter member of a
    familiar kind emits its parent's pooled transforms instead of
    falling through to world-prior/persistence -- exactly the measured
    content of K25(i); provenance tagging makes the T-H counterfactual
    (K25 v) scorable so a decorative hierarchy cannot fake it.
  HOW IT WORKS: in the transform ladder after L3: walk parents nearest-
    first (alias-resolved, FILL-22 active-holder rule), pool per
    TransformType, emit with provenance="inherited"; disconfirmation of
    an inherited prediction feeds the AMD 633-640 attribution rule
    (ruling-#13 wealth). Add provenance to every prediction_emitted
    channel. This is fidelity-restoring, not a new mechanism; it must
    RE-OPEN the fidelity gate (V1) for a targeted re-audit.

REM-4 [implementation fix, theory-owned classification; else author
item] Regime-visibility conditioning in pair-monitor channel scoring.
  MOTIVATION: D-1b -- true duplicates on GC/threetier genuinely differ
    on regime-modulated channels across phases; unconditioned scoring
    honestly certifies DIVERGENT and blocks every full merge no matter
    what REM-1 does.
  WHY IT SHOULD WORK: SM-16 / AMD DECISION 28 already define the
    visibility class that scopes regime-visible channels; scoring
    identity-route pairs within-regime (or deferring those channels'
    certificates to the regime-conditioned stream) removes the phase
    confound with machinery the theory already owns.
  HOW IT WORKS: PROBE FIRST (cheap, artifacts only): classify
    SAME-OBJECT pairs' DIVERGENT certificates by channel against the
    regime sidecar; if they concentrate on regime-modulated channels,
    implement the visibility-scoped scoring; if the draft text is
    ambiguous about pair-monitor conditioning, surface as an
    author-decision item (charter D2(b)) rather than choosing silently.

REM-5 [implementation fix] Real descent bound + relationship-node
hygiene (cost).
  MOTIVATION: D-4 -- K19 fails everywhere; three cap breaches; scan
    cost tracks structure mass (candidates/commit 111 -> 2245).
  WHY IT SHOULD WORK: AMD 9.1 item 5's bound-and-verify descent is
    in-theory; FILL-23 explicitly staged it (+inf fallback "until
    Hierarchy.descent_bound is consumed"). A real B_P prunes the scan
    without changing decisions (the fill's own admissibility argument);
    fixing D-1/D-3 removes the structure supply that makes the scan
    quadratic-feeling. The OW B-FLAT collapse shows a base-scan
    component that needs profiling independent of abstraction.
  HOW IT WORKS: implement B_P from parent score bounds; verify
    decision-identity on replay probes (PYTHONHASHSEED=0, twin
    byte-identity discipline); profile the OW b-flat path separately;
    keep FILL-23's exactness guarantee for the runner-up.

REM-6 [instrument fix] Build W8 (pair oracle + vacuousness flags) and
W10 (action-provenance, prediction provenance) before the next wave.
  MOTIVATION: CV-1 -- K12, K15, K16, K17, K22(a) are unscoreable and
    accumulating toward UNTESTED, which BLOCKS the campaign VALID
    verdict (W-4) regardless of every other fix.
  WHY IT SHOULD WORK: charter Section 7 classifies W8 as a cheap
    harness-side derivation from generative specs the gyms already
    hold; W10's provenance is REM-3's logging half.
  HOW IT WORKS: harness-side module emits pair classifications
    (SAME-OBJECT / SAME-KIND above/sub-band / UNRELATED) and per-object
    divergent-channel existence per run; byte-identity twin re-proof
    afterward (instruments must stay pure-logging).

REM-7 [gym/instrument + same fixes as REM-1/2 at the context tier]
Context-tier consolidation and acquisition probe.
  MOTIVATION: D-3 -- 13k contexts vs 4 labels with zero merges is the
    context-tier copy of D-1 plus a possibly over-eager acquisition
    trigger.
  WHY IT SHOULD WORK: REM-1/2 apply tier-symmetrically (the context
    pair monitors use the same pool); the acquisition-trigger stream is
    fully journaled, so a per-event audit (which situations spawn the
    1100/2k-tick births) attributes the residual to trigger-filling vs
    world within one probe.
  HOW IT WORKS: artifact probe over context_acquired events against the
    W1 situation sidecar; then the REM-1/2 build re-run; K27(ii)/K2(ii)
    re-scored.

REM-8 [charter amendment + discipline fixes + author items]
  MOTIVATION: CV-2..CV-5 and the pending gate W-4 items.
  WHY IT SHOULD WORK: these are process defects with exact known fixes;
    none touches theory.
  HOW IT WORKS: (a) in-harness pace enforcement: the harness itself
    checkpoints at the 50k checkpoint and stops at cap (no external
    poller as single point of failure); (b) re-register the 100k slots
    with at-scale pace bases ONLY after REM-5 lands; (c) fix K23(iv) to
    score the OBSERVED span (KPI-harness defect, CV-3); (d) G7 audit
    tooling wired into K14 exception reporting (CV-2); (e) author
    adopt/reject on FILL-29 and INT-MOD-3 (carried gate W-4), plus the
    new FILL-21/SM-22 readings from REM-1/2 and the D-5 forensics
    outcome (possible FILL-29 cross-check per gate OBS-2).

REM-9 [run-length / power extension + gym design] Un-saturate the
prediction clauses.
  MOTIVATION: D-8 -- K24/K25 cannot bite on threetier at ceiling; K25's
    richest supply (OW resampling, GC respawns) was cost-truncated.
  WHY IT SHOULD WORK: charter 1.4 prescribes exactly this remedy
    (longer runs / more cases, never relaxed clauses); W7 occlusion
    verification (already work-listed) creates untied pairs by damaging
    the easy channels.
  HOW IT WORKS: after REM-5, re-run OW 20k+ and GC with twins; schedule
    the W7 occlusion check; dedicated waves W4-W6 unlock K9/K13/K26/K27
    as registered.

--------------------------------------------------------------------------
## 6. Campaign status: distance to VALID / DISPROVEN trajectory
--------------------------------------------------------------------------

Against charter 6.1 (VALID requires ALL of V1-V7):
- V1 (gate clean, no unresolved item): RETROACTIVELY OPEN -- D-2 is an
  unledgered algorithm omission the gate missed; CV-3 adds a KPI-harness
  defect. Re-gate after REM-1..5.
- V2 (every Tier-1 KPI passes the full matrix): far. This wave: ZERO
  of the 19 exercised Tier-1 targets pass all scored runs (all 19 FAIL
  at the wave grain); K15-K17 + K22(a) accumulating toward UNTESTED;
  the 100k and 4-seed rows of the 2.3 matrix are unfilled
  (truncations); three W-4 length escalations recorded (K1/K5/K11 at
  56k).
- V3 (headlines with cross-seed sign consistency): failing in the WRONG
  direction -- K7 loses to the appearance baseline on 6/6 scored runs
  (GC ARI 0.006 vs 0.627; and BELOW its own flat twin's 0.363); K25's
  prediction-side transfer is structurally impossible until REM-3
  (the one bright spot: ow-s1's matching-side +139/-77 n=1 advantage).
- V4 (K28 STABLE+ACCURATE on long runs): no run is STABLE (no T_conv
  exists anywhere) or ACCURATE.
- V5 (pairing table both-columns): fails on 7 pairings.
- V6 (length-robustness resolved, starvation G7-audited): open (CV-2,
  CV-3, truncations).
- V7 (evidence re-derived, residues reported): SATISFIED for this wave
  (recompute log retained; residues: 356+185 open pair monitors on
  gc-s2, 919 deferred consolidations, UNTESTED list above).

DISPROVEN trajectory (charter 6.2): NO mechanism is disproven by this
wave -- D1's reproduced-failure condition is met for the consolidation
and kind-recovery faces (>= 2 seeds AND >= 2 worlds, driving quantities
identified), but D2 (routes exhausted) is nowhere near met: REM-1
through REM-5 are all untried, and the D-2 omission means inheritance
was never actually tested. WARNINGS:
- If REM-1 + REM-2 + REM-4 land and true-duplicate pairs STILL never
  reach the all-SHARED state, the SMD 2.8/3.1 per-channel-certificate
  full merge becomes mechanism-suspect (the claim that the certified
  full-merge state is reachable on finite duplicate supply) -- that
  would be the first D1+D2 candidate, against
  shadow-monitor-merging-draft Section 2.8/3.1.
- If REM-3 lands and K25(i) still shows no advantage on adequate
  supply, the inheritance claim (AMD Section 1 line 33 / 441) becomes
  mechanism-suspect.
- K7's current 6/6 loss to the appearance baseline is the flat build's
  4/4 failure NOT reversed plus a regression below flat on GC --
  keep it the campaign's headline watch through the remediation round.

Stopping condition: NOT reached (neither 6.1 nor 6.2). The campaign
proceeds: remediation round (REM groups in parallel) -> re-gate ->
wave 2 re-registration.

--------------------------------------------------------------------------
## Evidence index
--------------------------------------------------------------------------

- Re-derivation: audits/wave1-evaluation-recompute.py, .txt (retained).
- Scored reports: runs/wave1-*/kpi-report.md (tt-s2, ow-s1, gc-s1
  scored post-hoc by this evaluator; their kpi-driver.log retained).
- Truncation records: runs/wave1-threetier-t100000-s1/TRUNCATION-NOTE.md;
  kill records in runs/w1-*.log (signal 15 lines); this document
  Section 1 for the three evaluator-enforced kills.
- Probes: runs/wave1-gridcreatures-t20000-s2/probe-narrative.txt,
  runs/wave1-mule-t20000-s1/wave-probes.txt.
- Determinism/purity: gc-s1 b-flat verifytwin byte-identity (cmp, this
  evaluation); prior gate twins.
- Code citations: src/prediction.py L4 stub (~line 355);
  research/abstraction-mechanism-draft.md lines 33, 441, 633-640.
