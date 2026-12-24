# Adversarial Review of final-report.md

2026-08-05. ADVERSARIAL REPORT REVIEWER, independent of the report's
author. Two axes, per the review commission: (1) ACCURACY -- claims
spot-verified against the retained evidence base (registry.md, the
wave-1/wave-2 evaluations, the decisive full-merge verdict, the
modification ledger, gate audits, and run artifacts under runs/,
including direct recounts of events.jsonl where audit documents
disagreed); (2) THE AUTHOR'S REPORT SPECIFICATION (self-containment,
narrative examples, why-not-how, ledger completeness, decision-
readiness). ASCII only.

VERDICT: NOT APPROVED AS-IS. Two major accuracy findings (both
fixable with one-sentence edits; neither flips any section verdict),
plus minor issues listed below. Everything else checked out --
including the two claims most at risk of overclaim (the full-merge
attribution and the ledger's completeness), which the report handles
correctly.

--------------------------------------------------------------------------
## 1. ACCURACY -- claims spot-verified (16 checks)
--------------------------------------------------------------------------

VERIFIED CORRECT (claim -> evidence):

1. FULL-MERGE ATTRIBUTION (the commission's sharpest check). The
   report does NOT overclaim the cure routes: Section 2.4 states the
   merges fired "with the cure-round fixes DISABLED, and even on the
   previous wave's unfixed build", and attributes two waves of zeros
   to supply at the monitor grain plus the tier-leak defect --
   exactly decisive-fullmerge-verdict.md Sections 1.3/6 ("the wave-2
   mechanism AS WRITTEN reaches the certified full merge when the
   world supplies the monitor-grain evidence"). The report also
   incorporates the evaluator's Section-5 correction: the early-
   DIVERGENT cut 181 -> 74 is credited to the familiarity floor
   (route c), and W3R-FILL-1's own effect is called "marginal"
   (Section 4.3, INT-FILL-7 entry). Compliant.
2. Merge census: 2/2 pairs on both seeds, ticks 69/78 (s1) and
   37/119 (s2); per-stream counts 27-43 vs the ~27 clock; all six
   merges within-kind; zero cross-kind -> verdict Section 1.2 table,
   exactly.
3. Transfer numbers: mule 33.7 pct inherited emissions, ow 34.8
   rising to 59 pct; inherited tier beats the appearance baseline on
   three worlds (mule +5858/-1330); ow n=1 win +52/-13 p=0.0000
   refuted by the counterfactual +49/-31 p=0.0283; late crossover
   fails on all four twinned runs -> wave2-evaluation.md Sections 2
   and 4.4, exactly. The 349-of-576 first-tick inherited-provenance
   figure -> FILL-36 confirmation record (rem3 gridcreatures run).
4. Guard record: zero above-band destructive merges on every powered
   run (K15), and zero sub-kind-dirty merges on all six supplyproven
   merges -> wave-2 table row K15 + verdict Section 1.2.
5. Formation blocker attribution: zero parents at 94,641/60,000
   observed ticks; 58/58 starved deferrals at the 8k re-check;
   starvation proven INTERNAL by the G7 world-supply audit (supply
   >= the 27-event clock on 143-152 pairs per threetier run);
   residual blocker = commit-routing under the SM-22/FILL-33 cap ->
   wave-2 4.1/4.2, verdict Section 3, registry Q-2. The report's
   framing ("no longer a certificate problem... the blocker is
   upstream") matches the most recent audit. (But see MAJOR-2 on the
   "against zero before" clause.)
6. Flood numbers: 1,400-1,500 births per 2k non-decaying (measured
   1388-1532), 11,000-12,000 live contexts (11,507/12,230), 80-92
   pct mid-spell (80.8-91.7), median 9 births per stationary spell,
   9 consolidations vs 12,068 births, ~13 pct population reduction
   from the attempted remediation, ~12x the situation rate (~11-13.5
   births per situation instance) -> wave-2 4.3 + registry Q-3/R-1
   probe. (See MINOR-5 on the p-value quoted.)
7. Dissolution/verdict-layer: false dissolutions 60-619 vs budgets
   under 40 (619 vs 38.4 = 16-fold; 106 vs 0.86; 85 vs 0.92; 60 vs
   3.1); modal outcome attrition for every ground-truth class; 21
   zero-fresh-evidence reversals worst run; recall failures (mule
   0/2, gc-s2 19/192); ~1,400 dissolutions per regime-world run
   (1404/1416); attribution left open pending forensics -> wave-2
   4.5 and Section 3 table, exactly.
8. Record-route wrongness: cross-kind spurious parents 99 vs 38.4
   and 31 vs 3.1; depth 5-9 vs true 2 (wave-2's "1+1"); projection
   ARI 0.028 vs flat 0.159 on mule; appearance baseline wins 14/14
   across both waves -> wave-2 4.2 / K7 row / registry.
9. Exactly-once: zero unlawful states on all eight wave-2 runs incl.
   94.6k/60k; wave-1's 9 and 27 apparent violations traced entirely
   to two audit-side enumeration gaps (un-journaled devolve-to-last-
   child; unsanctioned re-hoist founding) -> K11 8/8, REM8-FILL-1 +
   FILL-29 AMENDMENT forensics. The narrative example (parent born
   t55680, seven channels hoisted over ~700 ticks) matches the D-5
   forensics record (node 512, t55680 -> t56376).
10. One-sided certificates: 2,690 in one run, some with an empty
    stream (mule-s1 pair (5,9) f:hy at n_a=0/n_b=7, tick 16); the
    floor kills the class 197 -> 0 on the ablation instrument ->
    wave-2 4.1 + verdict 1.5, exactly.
11. Dedup re-arm: SHARED 110 -> 191, starved fires halved (19 -> 8)
    -> verdict 1.5, exactly.
12. Cost: 5x on the worst world (OW b-flat 13.07 -> 64.97 t/s at
    matched windows), threetier 3x faster at 3x span (8.82 vs 2.8
    t/s), decision-identity proven for the descent bound and the
    journal/context repairs, in-harness cap closed the external-kill
    class, 100k row missed by 5.4 pct (94,641) -> MOD-5/MOD-6/
    FILL-23 records + wave-2 Section 1.
13. Emission deaths: curl died tick 16,625, three more channels at
    54,869; escape acquisition unreachable for ~90k ticks; repair
    eliminated died channels on both configs -> FILL-37 record,
    exactly.
14. Context matching face: regime association passes both GC seeds
    (first time), own-context recall + monopoly guard hold, 62/162
    post-hoist predecessor re-elections, conditioned prediction
    +843/-340 p=0.0000 on threetier-hard -> wave-2 K2(i)/K9/K24
    rows, exactly. (But see MAJOR-1 on the flat-twin comparison.)
15. Selector amendment effects: premature hoists ~9000/run -> at
    most 2; vacuous levels 22-164 -> 0 on six of eight runs ->
    wave-2 4.2 / K10 row.
16. Untested list: re-hoisting plant world (W6/K13) never built --
    correctly the first debt named in Section 3.7 ("the probe world
    that plants a late-shared channel"); occlusion list computed but
    never run; wall/latency variants unrun; scene-only regimes
    declared untestable -> registry Untested/blocked, exactly.

### MAJOR-1 (accuracy): "the flat learner measurably fails" regime
### association -- contradicted by the artifacts

Section 2.5 claims: "committed contexts associate with the true
day/night regime classes significantly above a block-permutation
null -- the flat learner measurably fails this." The retained twin
KPI reports show the OPPOSITE: the B-FLAT twins PASS the same clause
-- wave-2 gc-s1-bflat K2(i) PASS (chi2=2645.8, block-perm p=0.0001),
wave-2 gc-s2-bflat K2(i) PASS (chi2=1941.1, p=0.0001), and even the
wave-1 gc-s1-bflat twin passes (chi2=2121.4, p=0.0001). The context
tier is part of the base learner and works identically under B-FLAT,
so this is expected -- but the report converts a shared pass into a
differential win for the mechanism under test. No audit document
asserts a flat-twin failure on this clause. FIX: delete or invert
the clause (the honest statement is that the association is a
BASE-learner win the abstraction build preserves); nothing else in
Section 2.5 needs to move.

### MAJOR-2 (accuracy): "certificates flow in volume (503 SHARED /
### 507 DIVERGENT on that world, against zero before)" -- the
### "against zero before" is contradicted by the artifacts

Section 3.1 (repeating decisive-fullmerge-verdict.md's "vs wave-2
zero" and registry R8's "vs wave-2's zero"): wave-2's base-threetier
runs were NOT certificate-free. Recounted directly from events.jsonl
by this reviewer: wave2-threetier-s2 carries 1950 DIVERGENT / 551
SHARED / 61 DEAD pair-channel certificates (678 of them, 62 SHARED,
within the first 8,000 ticks -- the matched horizon of the cure-round
re-check), and wave2-threetier-t100000-s1 carries 1582 / 563 / 69.
wave2-evaluation.md 4.2 itself records "certificates 1950 DIVERGENT /
551 SHARED (s2)". The true delta at matched horizon is a ~8x rise in
SHARED yield (62 -> 503) and a rebalanced SHARED/DIVERGENT ratio --
strong, and fully sufficient for the section's conclusion (the
blocker moved from certificates to routing; 58/58 fires still
starve) -- but "against zero before" is false, and the two evidence
documents (wave-2 evaluation vs decisive verdict) conflict on it, a
conflict a self-contained report should have surfaced rather than
inherited. FIX: replace "against zero before" with the measured
before/after SHARED counts.

### Minor accuracy findings

- MINOR-1: Section 2.4's compressed sentence "merged 2 of 2
  true-duplicate pairs on both seeds -- and did so with the
  cure-round fixes DISABLED, and even on the previous wave's unfixed
  build" overstates the control coverage: the routes-off control ran
  on seed 1 only (w3fix-supplyproven-t2000-s1-roff; w3cure-...-s1-
  roff), and the pre-fix build on seed 2 merged 1 of 2 (the
  tier-leak-blocked pair). The report explains the blocked pair
  three sentences later, so the substance is present, but the
  sentence as written implies a 2x2 control matrix that does not
  exist.
- MINOR-2: Section 2.4's narrative example says the seed-1 tick-69
  fire terminalized at "roughly 27 events per stream"; the measured
  minimum stream count at that fire was 37 (the report's own 27-43
  bracket, stated correctly elsewhere, covers it).
- MINOR-3: Section 2.2 claims zero above-band destructive merges
  "across every scored run of every wave"; wave 1 had no pair oracle
  (K15 NOT-EXERCISED), so the wave-1 half of that claim rests on
  "zero destructive merges of any kind occurred", not on classified
  above-band counts. True, but the instrumentation asymmetry should
  be visible. Likewise the guard-pair narrative's specific assertion
  that "the monitors certified its differing channels DIVERGENT" is
  plausible but not directly evidenced in any audit document (the
  never-merged half is).
- MINOR-4: The executive summary says "Nine decisions gate the next
  step"; Section 4.9 lists ten numbered items (item 10, the tier
  filter, is a recommend-adopt defect repair, which may be why it
  was excluded -- but the count mismatch will read as an error).
- MINOR-5: Section 3.2 quotes the birth-adjacency positive control
  at "p < 0.0001"; that is the wave-1 probe figure (registry R-1,
  both seeds). The wave-2 re-run of the same probe gave p =
  0.0018-0.0054 (wave-2 4.3). Still significant -- the claim's
  substance stands -- but the report quotes only the stronger of two
  measurements of the same quantity.
- MINOR-6: Section 3.1's narrative example blends two runs: the
  ninety-thousand-tick zero-parent record is wave-2 tt-s1 (94,641
  ticks), while the "fifty flat concepts" and 58/58-deferral figures
  are from the 8,000-tick cure-build re-check. The blend is
  rhetorically effective but attributes the 8k census to the 90k
  run.

--------------------------------------------------------------------------
## 2. THE AUTHOR'S SPECIFICATION
--------------------------------------------------------------------------

- WHAT WORKS, CLEARLY STATED: yes. Section 1's headline positive and
  Section 2's six sub-sections each open with the claim tested and
  close with WHY. The bottom-line "instruments vs supply chains"
  compression is decision-grade.
- ISSUES RANKED WITH DESCRIPTION / NARRATIVE EXAMPLE / NEXT STEPS:
  Sections 3.1-3.5 fully comply -- each has a labeled NARRATIVE
  EXAMPLE that is genuinely illustrative (the waltzer commit-routing
  story, the nine-births-before-dawn flood, the eaten-creature
  orphaned monitor, the head-start-becomes-handicap hatchling, the
  grass/creature fabricated lineage), and next steps are split
  issue-side vs theory-side. DEVIATION: Sections 3.6 and 3.7 are
  ranked as priorities 6 and 7 but carry no labeled NARRATIVE
  EXAMPLE and no NEXT STEPS structure (3.6 embeds a concrete example
  -- the dying rotation channel -- and inline theory recommendations;
  3.7 is a debt list whose next steps live in Section 5). A literal
  spec reading flags both; content-wise only the missing structure,
  not the substance, is absent. MINOR.
- SELF-CONTAINMENT: strong for a document this dense -- KPI numbers
  are eliminated, mechanisms are glossed at first use, worlds are
  described functionally ("the regime world (creatures under a
  day/night light cycle)"). Residual gaps a no-context reader will
  hit: "carried" (meaning: code carried over from the previous
  campaign) is used repeatedly in Section 4 without definition;
  "sculpting", "escape locus" (partially glossed only in 3.6),
  "the draft" / "the notes" (which documents?), and "flat twin" /
  "flat learner" (a twin run with the hierarchy tier disabled --
  inferable, never stated) are undefined. MINOR, but worth one
  definitions pass over Section 4.
- WHY-NOT-HOW: observed. Sections 2 and 3 explain causes and
  consequences; measurement machinery appears only where it carries
  a decision (e.g. the G7 supply audit proving starvation internal).
  Section 4 is necessarily mechanism-adjacent; it stays at the
  decision surface.
- LEDGER COMPLETENESS (mission rule 1): COMPLETE. Checked one-to-one
  against modification-ledger.md: all entries with STATUS !=
  rejected are represented -- FILL-1..37 (incl. the FILL-21 and
  FILL-23 amendments, FILL-25/26/27 renumbered series), MOD-1..6,
  INT-FILL-1..9, INT-MOD-1..3, REM8-FILL-1..3 (incl. the FILL-29
  AMENDMENT folded into the FILL-29 entry), REM6-FILL-1/2 (incl. the
  evict->adopt fresh-evidence gap finding), W3R-FILL-1..5,
  W3R-GYM-1, W3R-FIX-1. No entry in the ledger is marked rejected,
  and the report says so. Entry IDs are preserved for decision
  recording. NOTE: the INT-MOD-3 entry (formerly INT-FILL-3, the
  SM-15 virtual-shadow realization) is represented only by its
  flagged modification face (the birth-fire arbitration shortcut);
  the non-flagged realization details are omitted -- acceptable,
  since the shortcut is the decision surface.
- DECISION-READINESS: good. Section 4.9 gathers every decision with
  stakes and cross-references; recommendations are given where the
  campaign has evidence and withheld where it does not (FILL-33 and
  W3R-FILL-3/4/5 are correctly presented as the author's readings,
  with measurements attached, not as adopted facts). The one
  blocking-priority ruling (starved-fire cap / commit-routing) is
  correctly isolated as the highest-leverage item.

--------------------------------------------------------------------------
## 3. Disposition
--------------------------------------------------------------------------

NOT APPROVED pending two edits: (1) remove or invert the Section 2.5
flat-learner-fails-regime-association clause (artifacts show the
flat twins PASS the clause on every checked run); (2) replace
Section 3.1's "against zero before" with the measured wave-2
certificate counts (62 SHARED / 613 DIVERGENT in the matched first
8k ticks; 551-563 SHARED per full run), surfacing that the wave-2
evaluation and the decisive verdict disagree on this number. Neither
edit moves any section's conclusion. The minors are at the report
author's discretion; MINOR-1 and MINOR-4 are the ones most likely to
trip the author.

==========================================================================
# REVIEW PASS 2 -- verification of the major fixes
==========================================================================

2026-08-05, same adversarial reviewer. Scope: confirm the two majors
from pass 1 are fixed, re-checked against the evidence base (not
against the pass-1 text alone); full re-read of the revised report for
regressions; spot-check of the minors.

## MAJOR-1 (Section 2.5 flat-learner regime-association claim): FIXED,
## VERIFIED

The offending clause ("the flat learner measurably fails this") is
gone. The revised text states the association is "a BASE-learner
strength, not a differential win: the flat twin ... passes the same
association clause, and the abstraction build preserves it intact",
and defines "flat twin" at first use. Re-verified against the retained
twin KPI reports directly (not the pass-1 text): runs/wave2-
gridcreatures-t16000-s1-bflat/kpi-report.md K2(i) PASS (chi2=2645.8,
block-perm p=0.0001) and runs/wave2-gridcreatures-t16000-s2-bflat/
kpi-report.md K2(i) PASS (chi2=1941.1, p=0.0001). The revised sentence
is exactly what the artifacts support. Note the composite K2 top-line
differs between twin seeds (s1 PASS, s2 FAIL on the birth clauses);
the report correctly claims only the (i) association clause.

## MAJOR-2 (Section 3.1 "against zero before"): FIXED, VERIFIED

"Against zero before" is gone. The revised text quotes measured
before/after counts and explicitly surfaces the conflict between the
two evidence documents. Independently recounted from events.jsonl for
this pass:

- w3cure-threetier-t8000-s1-rabcde: 503 SHARED / 507 DIVERGENT --
  matches the report exactly (and the identical w3fix twin).
- wave2-threetier-s2-as-written, first 8,000 ticks: 62 SHARED / 613
  DIVERGENT (3 DEAD) -- matches the report's quoted "before" exactly;
  full span 551 SHARED / 1950 DIVERGENT / 61 DEAD.
- wave2-threetier-t100000-s1: full span 563 SHARED / 1582 DIVERGENT /
  69 DEAD -- the report's "551-563 SHARED ... over their whole spans"
  bracket is exact.
- The surfaced conflict is real on both sides: decisive-fullmerge-
  verdict.md line 200 says "vs wave-2 zero"; wave2-evaluation.md line
  323 records "certificates 1950 DIVERGENT / 551 SHARED". The report
  sides with the recount and says so. Correct handling.

## Minors from pass 1: all addressed

Spot-checked in the revised text: MINOR-1 (Section 2.4 now states the
control coverage exactly -- routes-off on seed 1 only; pre-fix build
2/2 on s1, 1/2 on s2 with the tier-leak pair explained); MINOR-2 (the
narrative example now says 37 events at the fire, inside the 27-43
bracket); MINOR-3 (wave-1's missing pair oracle is noted, and the
guard-pair narrative now marks the DIVERGENT-certificate route as
consistent-but-not-isolated); MINOR-4 ("Ten decisions", and Section
4.9 lists ten); MINOR-5 (both flood-probe p-values quoted); MINOR-6
(the 8k census is now attributed to the cure-build re-check, split
from the 90k run). The spec-structure deviation is closed (3.6 and
3.7 now carry labeled NARRATIVE EXAMPLE and NEXT STEPS), and the
Section 4 vocabulary paragraph defines "the draft", "the notes",
"carried", and "escape locus"; the INT-MOD-3 entry now notes its
non-flagged realization context.

## New findings in this pass

- MINOR-7 (new, trivial): Section 3.1's "before" figure (62 SHARED /
  613 DIVERGENT, first 8k ticks) is from the SEED-2 pre-cure run,
  while the cure re-check it is compared against ran on seed 1, whose
  pre-cure first-8k count is 51 SHARED / 483 DIVERGENT (recounted this
  pass). Both pre-cure seeds tell the same story (51-62 SHARED -> 503,
  an 8-10x rise), so the conclusion is untouched; if the author wants
  the strictly seed-matched sentence, it is "51 -> 503 on seed 1".
  (Pass 1's suggested fix supplied the 62/613 number, so this is the
  reviewer's refinement, not a report error.)
- No regressions found in the full re-read; ledger completeness
  re-confirmed unchanged (Sections 4.1-4.8 still carry every
  non-rejected entry with IDs preserved).

## Disposition

APPROVED. Both majors are fixed with evidence-verified numbers, the
minors are addressed, and the only residual item (MINOR-7) is a
seed-labeling refinement that moves no conclusion.
